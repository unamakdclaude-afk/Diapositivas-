#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
motor.py - Motor ligero de videos «papel recortado 3D» (sin Blender).

Python + Pillow + numpy dibujan cada fotograma; ffmpeg los codifica (H.264, yuv420p).
Pensado para el video de <= 30 s que cierra cada exposición (ver README.md y
conocimiento/flujo-video-papel.md).

Uso rápido:
    python3 motor.py ejemplos/sinanpe.json salida.mp4                # video completo
    python3 motor.py ejemplos/sinanpe.json salida.mp4 --hoja hoja.jpg  # + hoja de contacto
    python3 motor.py ejemplos/sinanpe.json --previa 1.5,6,14          # solo PNG de esos segundos

Qué ofrece la biblioteca:
    - textura de papel (grano + fibras + manchas suaves), borde blanco de recorte,
      grosor/extrusión falsa en 3D, sombra suave que crece con la «altura» de la pieza;
    - animaciones: «popup» (se despliega de plano a vertical con perspectiva real),
      «barrido» (sale de detrás, para flechas), «caida» (cae y aterriza) y «escala»;
    - cámara con deriva lenta, giro leve y parallax (el fondo se mueve menos);
    - piezas listas: tarjeta de paso numerada, flecha de papel, etiqueta de ejemplo,
      pestaña + tira de título, íconos de papel, mapa del Perú simplificado (silueta propia);
    - tipos de escena: «portada», «proceso» (2-5 pasos con flechas) y «cierre».
Paleta por defecto: «Grafito y bosque» (Daniel, 2026-12-15). Sin azul vivo, rojo,
granate, naranja, ámbar, dorado ni amarillo: color_prohibido() los rechaza.
"""
from __future__ import annotations

import argparse
import colorsys
import io
import json
import math
import os
import subprocess
import sys
import time
from multiprocessing import get_context
from pathlib import Path

import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont

RAIZ = Path(__file__).resolve().parents[2]
DIR_FUENTES = RAIZ / "conocimiento" / "tipografia" / "source-sans-3"
W, H, FPS = 1920, 1080, 30
MARGEN = 90          # margen del lienzo para que la cámara se mueva sin mostrar bordes
PARALLAX_FONDO = 0.4  # el fondo se mueve al 40 % de lo que se mueve la cámara
DUR_MAX = 30.0

LANCZOS = Image.Resampling.LANCZOS
BILINEAR = Image.Resampling.BILINEAR
BICUBIC = Image.Resampling.BICUBIC

# --------------------------------------------------------------------------------------
# Paleta «Grafito y bosque» (conocimiento/tipografia/README.md)
# --------------------------------------------------------------------------------------
COLORES = {
    "papel": "#F4F2EC",      # fondo
    "papel2": "#ECE8DF",     # fondo, segundo tono
    "papel3": "#E2DDD1",     # colinas del fondo
    "crema": "#F7F5EF",      # tarjetas claras
    "blanco": "#FFFFFF",
    "grafito": "#1E1E1E",    # títulos
    "texto": "#222222",
    "pizarra": "#4A4F55",    # texto secundario / piezas neutras
    "gris": "#5A5A5A",
    "bosque": "#2F5D46",     # acento principal
    "salvia": "#7E9C83",     # secundario (relleno, sin texto blanco encima)
    "oliva": "#5E6E2A",      # secundario
    "lomas": "#3D6B4F",
    "mar": "#3F6B66",        # mar: verde azulado apagado (nunca azul vivo)
    "violeta": "#5B4B8A",    # rara vez
    "roca": "#7B7D78",       # gris roca
    "roca_osc": "#5C5E5A",
}
SOMBRA_RGB = (34, 33, 30)


def rgb(c):
    """'#RRGGBB', nombre de la paleta o tupla -> (r, g, b)."""
    if isinstance(c, (tuple, list)):
        return tuple(int(v) for v in c[:3])
    c = COLORES.get(c, c).lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def mezcla(c1, c2, f):
    a, b = rgb(c1), rgb(c2)
    return tuple(round(a[i] * (1 - f) + b[i] * f) for i in range(3))


def tinte(c, f):
    """Aclara hacia blanco (f=0 igual, f=1 blanco)."""
    return mezcla(c, (255, 255, 255), f)


def oscuro(c, f):
    """Oscurece hacia negro."""
    return mezcla(c, (0, 0, 0), f)


def color_prohibido(c):
    """True si el color es naranja/ámbar/dorado/amarillo/coral/terracota, rojo o azul vivo."""
    r, g, b = [v / 255 for v in rgb(c)]
    h, s, v = colorsys.rgb_to_hsv(r, g, b)
    hue = h * 360
    if v < 0.18 or s < 0.30:
        return False                      # neutros, papeles y grafitos
    if 8 <= hue <= 70 and s > 0.35:
        return True                       # naranja, ámbar, dorado, ocre, amarillo, coral
    if (hue < 8 or hue > 335) and s > 0.40:
        return True                       # rojo, granate
    if 195 <= hue <= 245 and s > 0.35:
        return True                       # azul (el mar va en verde azulado #3F6B66)
    return False


def validar_colores(*cols):
    for c in cols:
        if c and color_prohibido(c):
            raise ValueError(f"Color prohibido por la paleta: {c} (ver conocimiento/tipografia/README.md)")


# --------------------------------------------------------------------------------------
# Easing
# --------------------------------------------------------------------------------------
def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def ease_out_cubic(u):
    u = clamp(u)
    return 1 - (1 - u) ** 3


def ease_in_cubic(u):
    u = clamp(u)
    return u ** 3


def ease_in_out(u):
    u = clamp(u)
    return 4 * u ** 3 if u < 0.5 else 1 - (-2 * u + 2) ** 3 / 2


def ease_out_back(u, c1=1.45):
    u = clamp(u)
    c3 = c1 + 1
    return 1 + c3 * (u - 1) ** 3 + c1 * (u - 1) ** 2


# --------------------------------------------------------------------------------------
# Letra
# --------------------------------------------------------------------------------------
PESOS = {"Regular": "SourceSans3-Regular.ttf", "Italica": "SourceSans3-It.ttf",
         "Semibold": "SourceSans3-Semibold.ttf", "Bold": "SourceSans3-Bold.ttf",
         "Black": "SourceSans3-Black.ttf"}
_FUENTES = {}


def fuente(peso="Regular", tam=40):
    k = (peso, int(tam))
    if k not in _FUENTES:
        _FUENTES[k] = ImageFont.truetype(str(DIR_FUENTES / PESOS[peso]), int(tam))
    return _FUENTES[k]


def ancho_texto(txt, f):
    return f.getlength(txt)


def envolver(txt, f, ancho):
    """Reparte palabras en líneas que quepan en `ancho`. Respeta '\\n'. None si una palabra no cabe."""
    lineas = []
    for parrafo in txt.split("\n"):
        actual = ""
        for pal in parrafo.split():
            prueba = (actual + " " + pal).strip()
            if ancho_texto(prueba, f) <= ancho:
                actual = prueba
            else:
                if not actual or ancho_texto(pal, f) > ancho:
                    return None
                lineas.append(actual)
                actual = pal
        lineas.append(actual)
    return lineas


def equilibrar(lineas, f):
    """Reparte las mismas palabras en el mismo número de líneas, lo más parejas posible
    (evita viudas como «la» sola en una línea)."""
    if len(lineas) < 2 or any("\n" in l for l in lineas):
        return lineas
    pal = " ".join(lineas).split()
    n, L = len(pal), len(lineas)
    if n > 14:
        return lineas
    import itertools
    mejor, costo_m = lineas, None
    for cortes in itertools.combinations(range(1, n), L - 1):
        partes = [" ".join(pal[a:b]) for a, b in zip((0,) + cortes, cortes + (n,))]
        anchos = [ancho_texto(p, f) for p in partes]
        costo = (max(anchos), sum((max(anchos) - a) ** 2 for a in anchos))
        if costo_m is None or costo < costo_m:
            mejor, costo_m = partes, costo
    return mejor


def ajustar(txt, peso, ancho, alto, tam_max, tam_min=22, interlineado=1.06, castigo=0.85):
    """Mayor tamaño que entra en la caja, prefiriendo pocas líneas (cada línea extra sobre 2
    «cuesta» un 15 % de tamaño). Devuelve (fuente, líneas, alto_de_línea)."""
    mejor = None
    for tam in range(int(tam_max), int(tam_min) - 1, -1):
        f = fuente(peso, tam)
        lin = envolver(txt, f, ancho)
        if lin is None:
            continue
        lh = tam * interlineado
        if lh * (len(lin) - 1) + tam * 0.98 <= alto:
            nota = tam * castigo ** max(0, len(lin) - 2)
            if mejor is None or nota > mejor[0]:
                mejor = (nota, f, lin, lh)
    if mejor:
        _, f, lin, lh = mejor
        return f, equilibrar(lin, f), lh
    f = fuente(peso, tam_min)
    return f, envolver(txt, f, 10 ** 6) or [txt], tam_min * interlineado


def escribir(sprite, txt, caja, peso="Bold", tam=48, color="grafito", alinear="centro",
             vertical="centro", tam_min=22, interlineado=1.06):
    """Escribe texto ajustado dentro de `caja`=(x, y, w, h) en coordenadas lógicas del sprite."""
    x, y, w, h = caja
    f, lin, lh = ajustar(txt, peso, w, h, tam, tam_min, interlineado)
    asc, desc = f.getmetrics()
    tam_real = f.size
    total = lh * (len(lin) - 1) + tam_real * 0.98
    y0 = y + (h - total) / 2 if vertical == "centro" else y
    d = ImageDraw.Draw(sprite.img)
    for i, l in enumerate(lin):
        yy = sprite.oy + y0 + i * lh - (asc - tam_real * 0.80)  # alinea la altura de mayúsculas
        if alinear == "centro":
            xx, anc = sprite.ox + x + w / 2, "ma"
        elif alinear == "derecha":
            xx, anc = sprite.ox + x + w, "ra"
        else:
            xx, anc = sprite.ox + x, "la"
        d.text((xx, yy), l, font=f, fill=rgb(color), anchor=anc)
    return f.size


# --------------------------------------------------------------------------------------
# Textura de papel
# --------------------------------------------------------------------------------------
_TEX = None
_SEMILLA = [0]


def _normalizar(a):
    a = a - a.mean()
    return a / (a.std() + 1e-6)


def textura():
    """Mapa multiplicador ~1.0 (2048x2048, sin costuras) con grano, fibras y manchas."""
    global _TEX
    if _TEX is not None:
        return _TEX
    rng = np.random.default_rng(11)
    n = 1024
    fino = rng.normal(0, 1, (n, n)).astype(np.float32)
    fino = np.asarray(Image.fromarray((fino * 30 + 128).clip(0, 255).astype(np.uint8))
                      .filter(ImageFilter.GaussianBlur(0.7)), np.float32)
    manchas = rng.normal(0, 1, (7, 7)).astype(np.float32)
    manchas = np.asarray(Image.fromarray((manchas * 40 + 128).clip(0, 255).astype(np.uint8))
                         .resize((n, n), BICUBIC), np.float32)
    fib = Image.new("L", (n, n), 128)
    d = ImageDraw.Draw(fib)
    for _ in range(700):
        x, y = rng.uniform(0, n, 2)
        ang = rng.uniform(0, math.pi)
        largo = rng.uniform(6, 34)
        tono = int(128 + rng.choice([-1, 1]) * rng.uniform(15, 40))
        d.line([(x, y), (x + largo * math.cos(ang), y + largo * math.sin(ang))], fill=tono, width=1)
    fib = np.asarray(fib.filter(ImageFilter.GaussianBlur(0.6)), np.float32)
    t = 1 + 0.012 * _normalizar(fino) + 0.009 * _normalizar(manchas) + 0.008 * _normalizar(fib)
    t = t.astype(np.float32)
    _TEX = np.block([[t, t[:, ::-1]], [t[::-1, :], t[::-1, ::-1]]])  # espejo: sin costuras
    return _TEX


def trozo_textura(w, h):
    T = textura()
    n = T.shape[0]
    if w > n or h > n:
        reps = (h // n + 1, w // n + 1)
        T = np.tile(T, reps)
    _SEMILLA[0] += 1
    rng = np.random.default_rng(1000 + _SEMILLA[0])
    x = int(rng.integers(0, T.shape[1] - w + 1))
    y = int(rng.integers(0, T.shape[0] - h + 1))
    return T[y:y + h, x:x + w]


# --------------------------------------------------------------------------------------
# Sprites de papel
# --------------------------------------------------------------------------------------
class Sprite:
    """Imagen RGBA + origen lógico (ox, oy): dónde empieza la forma dentro de la imagen
    (la imagen es más grande por el borde, el grosor y la sombra)."""

    def __init__(self, img, ox=0, oy=0, w=None, h=None):
        self.img, self.ox, self.oy = img, ox, oy
        self.w = w if w is not None else img.width - 2 * ox
        self.h = h if h is not None else img.height - 2 * oy


def mascara(w, h, dibujo, ss=3, base=None):
    """Máscara L suavizada. `dibujo(d, P, k)`: d=ImageDraw, P(pts)->escala puntos, k=escala.
    Si `base` (p. ej. 200) se da, las coordenadas van en una caja de base x base*h/w unidades."""
    k = ss * (w / base if base else 1)
    img = Image.new("L", (int(w * ss), int(h * ss)), 0)
    d = ImageDraw.Draw(img)

    def P(pts):
        return [(x * k, y * k) for x, y in pts]

    dibujo(d, P, k)
    return img.resize((int(w), int(h)), LANCZOS)


def rect_redondeado(w, h, r=16, irregular=0.0, semilla=0):
    """Rectángulo de esquinas apenas redondeadas (papel cortado a tijera)."""
    def dib(d, P, k):
        d.rounded_rectangle([0, 0, w * k - 1, h * k - 1], radius=r * k, fill=255)
    m = mascara(w, h, dib)
    return m


def poligono(w, h, pts, jitter=1.2, semilla=0):
    """Máscara de un polígono (coordenadas en píxeles) con un temblor leve de corte a mano."""
    rng = np.random.default_rng(semilla)
    pts = [(x + rng.uniform(-jitter, jitter), y + rng.uniform(-jitter, jitter)) for x, y in pts]

    def dib(d, P, k):
        d.polygon(P(pts), fill=255)
    return mascara(w, h, dib)


def recorte(masc, color, borde=7, grosor=6, color_borde="blanco", luz=0.045):
    """Pieza de papel: relleno con textura + borde blanco de recorte + grosor 3D falso.
    `masc` es una máscara L del tamaño lógico. Devuelve Sprite."""
    w, h = masc.size
    pad = borde + grosor + 4
    Wt, Ht = w + 2 * pad, h + 2 * pad
    m = Image.new("L", (Wt, Ht), 0)
    m.paste(masc, (pad, pad))
    if borde > 0:
        ext = m.filter(ImageFilter.GaussianBlur(borde * 0.9)).point(
            lambda v: 0 if v < 30 else min(255, (v - 30) * 12))
        ext = ImageChops.lighter(ext, m)
    else:
        ext = m
    lado = Image.new("L", (Wt, Ht), 0)
    for k in range(1, grosor + 1):
        lado = ImageChops.lighter(lado, ImageChops.offset(ext, round(k * 0.35), k))
    Am = np.asarray(m, np.float32) / 255
    Ae = np.asarray(ext, np.float32) / 255
    Al = np.asarray(lado, np.float32) / 255
    T = trozo_textura(Wt, Ht)
    yy, xx = np.mgrid[0:Ht, 0:Wt].astype(np.float32)
    luzmapa = 1 + luz * (1 - (xx / Wt + yy / Ht))      # más claro arriba-izquierda
    TL = (T * luzmapa)[..., None]

    def capa(c):
        return np.asarray(rgb(c), np.float32)[None, None, :] * TL

    cb = color_borde if borde > 0 else color
    out = capa(oscuro(cb, 0.30)) * Al[..., None]          # canto (grosor), premultiplicado
    a = Al.copy()
    if borde > 0:
        # sombra finita del papel de color sobre el borde blanco (capas reales)
        sh = np.asarray(ImageChops.offset(m, 1, 2).filter(ImageFilter.GaussianBlur(1.6)), np.float32) / 255
        borde_rgb = capa(cb) * (1 - 0.20 * (sh * (1 - Am))[..., None])
        out = borde_rgb * Ae[..., None] + out * (1 - Ae[..., None])
        a = Ae + a * (1 - Ae)
    out = capa(color) * Am[..., None] + out * (1 - Am[..., None])
    a = Am + a * (1 - Am)
    rgbu = out / np.maximum(a[..., None], 1e-4)
    arr = np.dstack([rgbu.clip(0, 255), a[..., None] * 255]).astype(np.uint8)
    return Sprite(Image.fromarray(arr, "RGBA"), pad, pad, w, h)


def tinta(masc, color):
    """Impresión plana sobre el papel (líneas, detalles): sin borde, grosor ni sombra."""
    img = Image.new("RGBA", masc.size, rgb(color) + (0,))
    img.putalpha(masc)
    return Sprite(img, 0, 0)


def _sombra_mascara(alpha, radio):
    """Desenfoque barato: reduce, desenfoca y vuelve a escalar. Devuelve (L, desplazamiento)."""
    s = 4 if radio >= 6 else 2
    sw, sh = max(1, alpha.width // s), max(1, alpha.height // s)
    peq = alpha.resize((sw, sh), BILINEAR)
    pad = int(radio / s * 2.3) + 2
    big = Image.new("L", (sw + 2 * pad, sh + 2 * pad), 0)
    big.paste(peq, (pad, pad))
    big = big.filter(ImageFilter.GaussianBlur(max(0.5, radio / s)))
    up = big.resize((big.width * s, big.height * s), BILINEAR)
    return up, -pad * s


def componer(base, hijos):
    """Pega sprites hijos sobre `base` (coordenadas lógicas de la base) con sombra corta.
    hijos: lista de (sprite, x, y) o (sprite, x, y, con_sombra)."""
    cajas = [(-base.ox, -base.oy, base.img.width - base.ox, base.img.height - base.oy)]
    for hj in hijos:
        s, x, y = hj[0], hj[1], hj[2]
        cajas.append((x - s.ox - 8, y - s.oy - 8, x - s.ox + s.img.width + 12, y - s.oy + s.img.height + 14))
    x0 = math.floor(min(c[0] for c in cajas)); y0 = math.floor(min(c[1] for c in cajas))
    x1 = math.ceil(max(c[2] for c in cajas)); y1 = math.ceil(max(c[3] for c in cajas))
    lien = Image.new("RGBA", (x1 - x0, y1 - y0), (0, 0, 0, 0))
    lien.alpha_composite(base.img, (int(-base.ox - x0), int(-base.oy - y0)))
    for hj in hijos:
        s, x, y = hj[0], hj[1], hj[2]
        con_sombra = hj[3] if len(hj) > 3 else True
        px, py = int(round(x - s.ox - x0)), int(round(y - s.oy - y0))
        if con_sombra:
            m, off = _sombra_mascara(s.img.getchannel("A"), 3)
            capa = Image.new("RGBA", m.size, SOMBRA_RGB + (0,))
            capa.putalpha(m.point(lambda v: int(v * 0.38)))
            lien.alpha_composite(capa, (max(0, px + off + 2), max(0, py + off + 4)))
        lien.alpha_composite(s.img, (px, py))
    return Sprite(lien, -x0, -y0, base.w, base.h)


# --------------------------------------------------------------------------------------
# Piezas prediseñadas
# --------------------------------------------------------------------------------------
def _ic(S, capas):
    """Ícono de papel a partir de capas [(tipo, color, dibujo)], tipo 'papel' o 'tinta'.
    Las coordenadas de `dibujo` van en una caja de 200x200."""
    base = Sprite(Image.new("RGBA", (S, S), (0, 0, 0, 0)), 0, 0, S, S)
    hijos = []
    for tipo, color, dib in capas:
        m = mascara(S, S, dib, base=200)
        if tipo == "tinta":
            hijos.append((tinta(m, color), 0, 0, False))
        else:
            hijos.append((recorte(m, color, borde=0, grosor=2, luz=0.03), 0, 0, True))
    return componer(base, hijos)


def icono(nombre, S, c):
    """Íconos de papel (no genéricos): expediente, personas, lupa, decreto, arbol, edificio,
    casa, etapas, documento, montana, celular, mapa, datos (= capas). `c` = color de la tarjeta (para detalles)."""
    CR, CR2, BL = "crema", mezcla("papel3", "salvia", 0.15), "blanco"
    det = mezcla(c, "blanco", 0.25)
    if nombre == "expediente":
        return _ic(S, [
            ("papel", CR2, lambda d, P, k: d.polygon(P([(16, 46), (78, 46), (92, 62), (184, 62), (184, 172), (16, 172)]), fill=255)),
            ("papel", BL, lambda d, P, k: d.polygon(P([(40, 26), (158, 20), (166, 150), (48, 156)]), fill=255)),
            ("tinta", det, lambda d, P, k: [d.line(P([(60, 50 + i * 20), (142, 46 + i * 20)]), fill=255, width=int(7 * k)) for i in range(4)]),
            ("papel", CR, lambda d, P, k: d.polygon(P([(10, 98), (190, 98), (178, 182), (22, 182)]), fill=255)),
        ])
    if nombre == "personas":
        def fig(cx, cy, r, ancho):
            def dib(d, P, k):
                d.ellipse(P([(cx - r, cy - r), (cx + r, cy + r)]), fill=255)
                d.pieslice(P([(cx - ancho, cy + r + 8), (cx + ancho, cy + r + 8 + 2 * ancho)]), 180, 360, fill=255)
            return dib
        return _ic(S, [
            ("papel", CR2, fig(52, 62, 22, 36)),
            ("papel", CR2, fig(148, 62, 22, 36)),
            ("papel", CR, fig(100, 70, 27, 44)),
        ])
    if nombre == "lupa":
        return _ic(S, [
            ("papel", "roca_osc", lambda d, P, k: d.line(P([(112, 112), (180, 180)]), fill=255, width=int(30 * k))),
            ("papel", tinte(c, 0.55), lambda d, P, k: d.ellipse(P([(38, 38), (126, 126)]), fill=255)),
            ("papel", CR, lambda d, P, k: (d.ellipse(P([(18, 18), (146, 146)]), fill=255),
                                         d.ellipse(P([(38, 38), (126, 126)]), fill=0))),
        ])
    if nombre in ("decreto", "documento"):
        capas = [
            ("papel", BL, lambda d, P, k: d.polygon(P([(42, 14), (140, 14), (162, 36), (162, 186), (42, 186)]), fill=255)),
            ("tinta", det, lambda d, P, k: [d.line(P([(62, 52 + i * 22), (142, 52 + i * 22)]), fill=255, width=int(7 * k)) for i in range(4)]),
        ]
        if nombre == "decreto":
            capas.append(("papel", oscuro(c, 0.25), lambda d, P, k: (
                d.polygon(P([(120, 150), (106, 196), (124, 186), (134, 198), (140, 152)]), fill=255),
                d.polygon(P([(146, 150), (152, 198), (162, 186), (178, 196), (166, 150)]), fill=255),
                d.ellipse(P([(110, 118), (176, 184)]), fill=255))))
            capas.append(("tinta", tinte(c, 0.55), lambda d, P, k: d.ellipse(P([(124, 132), (162, 170)]), outline=255, width=int(5 * k))))
        return _ic(S, capas)
    if nombre == "arbol":
        return _ic(S, [
            ("papel", CR2, lambda d, P, k: d.ellipse(P([(30, 168), (170, 194)]), fill=255)),
            ("papel", "roca_osc", lambda d, P, k: d.polygon(P([(90, 110), (110, 110), (114, 184), (86, 184)]), fill=255)),
            ("papel", tinte("salvia", 0.15), lambda d, P, k: (d.ellipse(P([(48, 18), (152, 122)]), fill=255),
                                                             d.ellipse(P([(20, 64), (96, 138)]), fill=255),
                                                             d.ellipse(P([(104, 64), (180, 138)]), fill=255))),
            ("papel", tinte("salvia", 0.45), lambda d, P, k: d.ellipse(P([(72, 40), (128, 96)]), fill=255)),
        ])
    if nombre == "edificio":
        return _ic(S, [
            ("papel", CR2, lambda d, P, k: d.rectangle(P([(14, 166), (186, 188)]), fill=255)),
            ("papel", CR, lambda d, P, k: d.rectangle(P([(26, 150), (174, 168)]), fill=255)),
            ("papel", BL, lambda d, P, k: [d.rectangle(P([(x - 10, 80), (x + 10, 152)]), fill=255) for x in (46, 81, 119, 154)]),
            ("papel", CR, lambda d, P, k: d.rectangle(P([(24, 64), (176, 82)]), fill=255)),
            ("papel", CR2, lambda d, P, k: d.polygon(P([(18, 66), (100, 18), (182, 66)]), fill=255)),
        ])
    if nombre == "casa":
        return _ic(S, [
            ("papel", CR, lambda d, P, k: d.rectangle(P([(40, 92), (160, 184)]), fill=255)),
            ("papel", oscuro(c, 0.3), lambda d, P, k: d.polygon(P([(20, 102), (100, 28), (180, 102)]), fill=255)),
            ("papel", oscuro(c, 0.2), lambda d, P, k: d.rectangle(P([(86, 128), (114, 184)]), fill=255)),
            ("papel", tinte(c, 0.55), lambda d, P, k: d.rectangle(P([(124, 112), (148, 136)]), fill=255)),
            ("papel", CR2, lambda d, P, k: d.ellipse(P([(14, 176), (186, 196)]), fill=255)),
        ])
    if nombre == "etapas":
        return _ic(S, [
            ("papel", CR2, lambda d, P, k: d.rectangle(P([(16, 132), (72, 184)]), fill=255)),
            ("papel", CR, lambda d, P, k: d.rectangle(P([(72, 94), (128, 184)]), fill=255)),
            ("papel", BL, lambda d, P, k: d.rectangle(P([(128, 56), (184, 184)]), fill=255)),
            ("tinta", det, lambda d, P, k: [d.line(P([(x, y), (x + 9, y + 10), (x + 26, y - 10)]), fill=255, width=int(7 * k))
                                            for x, y in ((32, 156), (88, 120), (144, 82))]),
            ("papel", "roca_osc", lambda d, P, k: d.line(P([(156, 58), (156, 10)]), fill=255, width=int(6 * k))),
            ("papel", oscuro(c, 0.2), lambda d, P, k: d.polygon(P([(158, 10), (192, 22), (158, 36)]), fill=255)),
        ])
    if nombre == "montana":
        return _ic(S, [
            ("papel", "roca", lambda d, P, k: d.polygon(P([(10, 180), (80, 40), (150, 180)]), fill=255)),
            ("papel", "roca_osc", lambda d, P, k: d.polygon(P([(70, 180), (135, 70), (194, 180)]), fill=255)),
            ("papel", BL, lambda d, P, k: d.polygon(P([(80, 40), (98, 76), (86, 70), (74, 82), (62, 76)]), fill=255)),
        ])
    if nombre == "celular":   # celular/GPS con formulario y alfiler (registro en campo)
        pin = oscuro(c, 0.10)

        def dib_pin(d, P, k):
            d.ellipse(P([(80, 44), (120, 84)]), fill=255)
            d.polygon(P([(83, 72), (100, 112), (117, 72)]), fill=255)
        return _ic(S, [
            ("papel", "roca_osc", lambda d, P, k: d.rounded_rectangle(P([(54, 8), (146, 192)]), radius=16 * k, fill=255)),
            ("papel", CR, lambda d, P, k: d.rectangle(P([(64, 26), (136, 166)]), fill=255)),
            ("tinta", tinte(c, 0.45), lambda d, P, k: [d.line(P([(76, y), (124, y)]), fill=255, width=int(7 * k)) for y in (130, 148)]),
            ("papel", pin, dib_pin),
            ("tinta", CR, lambda d, P, k: d.ellipse(P([(92, 56), (108, 72)]), fill=255)),
            ("tinta", CR2, lambda d, P, k: d.ellipse(P([(92, 172), (108, 186)]), fill=255)),
        ])
    if nombre == "mapa":      # mapa plegado en tres paños con ruta y puntos
        return _ic(S, [
            ("papel", CR, lambda d, P, k: d.polygon(P([(12, 44), (72, 26), (72, 176), (12, 194)]), fill=255)),
            ("papel", CR2, lambda d, P, k: d.polygon(P([(72, 26), (128, 44), (128, 194), (72, 176)]), fill=255)),
            ("papel", CR, lambda d, P, k: d.polygon(P([(128, 44), (188, 26), (188, 176), (128, 194)]), fill=255)),
            ("tinta", det, lambda d, P, k: [d.line(P([(a, b), (a2, b2)]), fill=255, width=int(6 * k))
                                            for (a, b, a2, b2) in ((28, 160, 46, 140), (58, 128, 78, 116), (92, 110, 110, 96), (124, 86, 140, 70))]),
            ("papel", oscuro(c, 0.10), lambda d, P, k: [d.ellipse(P([(x - 11, y - 11), (x + 11, y + 11)]), fill=255)
                                                     for x, y in ((40, 92), (100, 150), (160, 120))]),
            ("papel", oscuro(c, 0.25), lambda d, P, k: (d.ellipse(P([(138, 30), (176, 68)]), fill=255),
                                                     d.polygon(P([(141, 58), (157, 96), (173, 58)]), fill=255))),
        ])
    if nombre in ("datos", "capas"):   # capas SIG apiladas (base de datos geográfica)
        def rombo(y):
            return lambda d, P, k: d.polygon(P([(100, y - 36), (188, y), (100, y + 36), (12, y)]), fill=255)
        return _ic(S, [
            ("papel", CR2, rombo(146)),
            ("papel", CR, rombo(108)),
            ("papel", BL, rombo(70)),
            ("papel", oscuro(c, 0.10), lambda d, P, k: [d.ellipse(P([(x - 10, y - 10), (x + 10, y + 10)]), fill=255)
                                                     for x, y in ((70, 66), (112, 56), (126, 80))]),
        ])
    # ---- energía (turbina eólica, 2026-12-22) ----
    if nombre == "rotor":     # rotor espiral de Arquímedes visto de frente, sobre su poste
        cx, cy, R = 100, 86, 84
        capas = [("papel", "roca_osc", lambda d, P, k: d.polygon(P([(95, 86), (105, 86), (110, 196), (90, 196)]), fill=255))]
        for j, col in enumerate((det, "salvia", tinte("salvia", 0.5))):
            pts = _lobulo_espiral(cx, cy, R, 120 * j - 90, barrido=235, r0=0.30)
            capas.append(("papel", col, lambda d, P, k, pts=pts: d.polygon(P(pts), fill=255)))
        capas.append(("papel", oscuro(c, 0.15), lambda d, P, k: d.ellipse(P([(cx - 15, cy - 15), (cx + 15, cy + 15)]), fill=255)))
        return _ic(S, capas)
    if nombre == "viento":    # tres corrientes de aire onduladas con punta
        def onda(y0, x0, x1, amp):
            def dib(d, P, k):
                pts = [(x, y0 + amp * math.sin((x - x0) / 22)) for x in range(x0, x1 + 1, 4)]
                d.line(P(pts), fill=255, width=int(16 * k), joint="curve")
                xe, ye = pts[-1]
                d.polygon(P([(xe - 4, ye - 20), (xe + 26, ye), (xe - 4, ye + 20)]), fill=255)
            return dib
        return _ic(S, [
            ("papel", CR2, onda(48, 10, 140, 9)),
            ("papel", BL, onda(100, 30, 166, 9)),
            ("papel", CR, onda(152, 6, 124, 9)),
        ])
    if nombre == "motor":     # motor DC de juguete (cuerpo, tapa, eje y bornes)
        return _ic(S, [
            ("papel", "roca_osc", lambda d, P, k: d.line(P([(160, 100), (196, 100)]), fill=255, width=int(12 * k))),
            ("papel", BL, lambda d, P, k: [d.rectangle(P([(10, y), (34, y + 14)]), fill=255) for y in (72, 114)]),
            ("papel", CR, lambda d, P, k: d.rounded_rectangle(P([(28, 46), (150, 154)]), radius=26 * k, fill=255)),
            ("tinta", det, lambda d, P, k: [d.line(P([(x, 52), (x, 148)]), fill=255, width=int(7 * k)) for x in (62, 82)]),
            ("papel", CR2, lambda d, P, k: d.rounded_rectangle(P([(140, 70), (166, 130)]), radius=8 * k, fill=255)),
        ])
    if nombre == "led":       # LED de 5 mm apagado (cúpula, reborde y dos patas)
        apagado = mezcla("papel3", "roca", 0.25)
        return _ic(S, [
            ("papel", "roca_osc", lambda d, P, k: (d.line(P([(84, 120), (84, 194)]), fill=255, width=int(9 * k)),
                                                   d.line(P([(116, 120), (116, 176)]), fill=255, width=int(9 * k)))),
            ("papel", apagado, lambda d, P, k: (d.ellipse(P([(56, 6), (144, 94)]), fill=255),
                                                d.rectangle(P([(56, 50), (144, 116)]), fill=255))),
            ("papel", oscuro(apagado, 0.08), lambda d, P, k: d.rectangle(P([(46, 108), (154, 126)]), fill=255)),
            ("tinta", tinte(apagado, 0.6), lambda d, P, k: d.line(P([(76, 40), (76, 96)]), fill=255, width=int(10 * k))),
        ])
    if nombre == "polaridad":   # bornes + y − que se intercambian
        def signo(cx, mas):
            def dib(d, P, k):
                d.line(P([(cx - 20, 108), (cx + 20, 108)]), fill=255, width=int(9 * k))
                if mas:
                    d.line(P([(cx, 88), (cx, 128)]), fill=255, width=int(9 * k))
            return dib
        return _ic(S, [
            ("papel", CR, lambda d, P, k: d.ellipse(P([(14, 70), (90, 146)]), fill=255)),
            ("papel", CR2, lambda d, P, k: d.ellipse(P([(110, 70), (186, 146)]), fill=255)),
            ("tinta", oscuro(c, 0.10), signo(52, True)),
            ("tinta", oscuro(c, 0.10), signo(148, False)),
            ("papel", BL, lambda d, P, k: (d.arc(P([(44, 18), (156, 118)]), 200, 330, fill=255, width=int(11 * k)),
                                           d.polygon(P([(132, 20), (160, 40), (128, 56)]), fill=255))),
            ("papel", BL, lambda d, P, k: (d.arc(P([(44, 98), (156, 198)]), 20, 150, fill=255, width=int(11 * k)),
                                           d.polygon(P([(68, 196), (40, 176), (72, 160)]), fill=255))),
        ])
    if nombre == "acople":    # eje del motor unido al eje del rotor con un manguito firme
        return _ic(S, [
            ("papel", "roca_osc", lambda d, P, k: d.line(P([(70, 100), (198, 100)]), fill=255, width=int(20 * k))),
            ("papel", CR, lambda d, P, k: d.rounded_rectangle(P([(2, 36), (82, 164)]), radius=20 * k, fill=255)),
            ("tinta", det, lambda d, P, k: [d.line(P([(x, 44), (x, 156)]), fill=255, width=int(7 * k)) for x in (30, 50)]),
            ("papel", BL, lambda d, P, k: d.rounded_rectangle(P([(104, 58), (164, 142)]), radius=12 * k, fill=255)),
            ("tinta", det, lambda d, P, k: [d.ellipse(P([(x - 9, 91), (x + 9, 109)]), fill=255) for x in (120, 148)]),
        ])
    if nombre == "poleas":    # multiplicador: polea grande -> polea chica con correa
        return _ic(S, [
            ("papel", "roca_osc", lambda d, P, k: (d.polygon(P([(62, 40), (158, 70), (158, 130), (62, 160)]), fill=255),
                                                   d.ellipse(P([(2, 40), (122, 160)]), fill=255),
                                                   d.ellipse(P([(128, 70), (188, 130)]), fill=255))),
            ("papel", CR, lambda d, P, k: d.ellipse(P([(12, 50), (112, 150)]), fill=255)),
            ("papel", BL, lambda d, P, k: d.ellipse(P([(137, 79), (179, 121)]), fill=255)),
            ("tinta", det, lambda d, P, k: (d.ellipse(P([(50, 88), (74, 112)]), fill=255),
                                            d.ellipse(P([(151, 93), (165, 107)]), fill=255))),
        ])
    if nombre == "multimetro":   # multímetro con pantalla, perilla y puntas
        return _ic(S, [
            ("papel", "roca_osc", lambda d, P, k: (d.line(P([(82, 176), (60, 198)]), fill=255, width=int(8 * k)),
                                                   d.line(P([(118, 176), (140, 198)]), fill=255, width=int(8 * k)))),
            ("papel", CR2, lambda d, P, k: d.rounded_rectangle(P([(46, 4), (154, 184)]), radius=16 * k, fill=255)),
            ("papel", BL, lambda d, P, k: d.rectangle(P([(60, 20), (140, 70)]), fill=255)),
            ("tinta", det, lambda d, P, k: [d.line(P([(x, 32), (x, 58)]), fill=255, width=int(7 * k)) for x in (82, 100, 118)]),
            ("papel", CR, lambda d, P, k: d.ellipse(P([(72, 86), (128, 142)]), fill=255)),
            ("tinta", det, lambda d, P, k: d.line(P([(100, 114), (118, 94)]), fill=255, width=int(7 * k))),
            ("papel", oscuro(c, 0.10), lambda d, P, k: [d.ellipse(P([(x - 9, 156), (x + 9, 174)]), fill=255) for x in (82, 118)]),
        ])
    return icono("documento", S, c)


def _lobulo_espiral(cx, cy, R, ang0, barrido=210, n=36, r0=0.22):
    """Álabe del rotor de Arquímedes visto de frente: lóbulo en espiral que nace en el eje."""
    pts = [(cx, cy)]
    for i in range(n + 1):
        f = i / n
        r = R * (r0 + (1 - r0) * f)
        a = math.radians(ang0 + barrido * f)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def rotor_papel(R, colores=("bosque", "salvia", None), eje="pizarra"):
    """Rotor espiral de Arquímedes grande (3 álabes de papel con borde blanco) para hacerlo girar.
    Devuelve un Sprite cuadrado de 2R x 2R centrado en el eje."""
    c1, c2, c3 = colores
    c3 = c3 or mezcla(c1, c2, 0.5)
    validar_colores(c1, c2, c3, eje)
    D = 2 * R
    base = Sprite(Image.new("RGBA", (D, D), (0, 0, 0, 0)), 0, 0, D, D)
    hijos = []
    for j, col in enumerate((c1, c2, c3)):
        pts = _lobulo_espiral(R, R, R * 0.97, 120 * j - 90)
        hijos.append((recorte(poligono(D, D, pts, jitter=0.8, semilla=j), col, borde=5, grosor=4), 0, 0, True))
    h = int(R * 0.22)
    hub = recorte(mascara(h, h, lambda d, P, k: d.ellipse([0, 0, h * k - 1, h * k - 1], fill=255)), eje, borde=4, grosor=4)
    hijos.append((hub, R - h / 2, R - h / 2, True))
    return componer(base, hijos)


def onda_viento(largo, alto=46, amp=16, per=210, color=None, semilla=0, fase=0.0):
    """Tira de papel ondulada (corriente de aire) con punta de flecha suave."""
    color = color or mezcla("salvia", "papel", 0.45)
    H2 = alto + 2 * amp + 4

    def yc(x):
        return H2 / 2 + amp * math.sin(2 * math.pi * x / per + fase)
    xs = list(range(0, int(largo - alto) + 1, 6))
    sup = [(x, yc(x) - alto * 0.32) for x in xs]
    inf = [(x, yc(x) + alto * 0.32) for x in reversed(xs)]
    xp = xs[-1]
    punta = [(xp, yc(xp) - alto * 0.5), (largo, yc(xp)), (xp, yc(xp) + alto * 0.5)]
    pts = sup + punta + inf
    return recorte(poligono(largo, int(H2), pts, jitter=0.6, semilla=semilla), color, borde=5, grosor=4)


def tarjeta_paso(n, texto, nota, nombre_icono, color, w, h):
    """Tarjeta de papel de color: número, ícono de papel, texto blanco grande y nota opcional."""
    card = recorte(rect_redondeado(w, h, r=14), color, borde=7, grosor=8)
    S = int(min(w * 0.56, h * 0.40))
    ic = icono(nombre_icono, S, color)
    zona_y = h * 0.50
    alto_txt = h * (0.31 if nota else 0.42)
    escribir(card, texto, (16, zona_y, w - 32, alto_txt), "Bold", 46, "blanco", tam_min=30)
    if nota:
        escribir(card, nota, (14, zona_y + alto_txt + 6, w - 28, h * 0.12), "Semibold", 30, "crema", tam_min=22)
    if n is None:          # tarjeta sin número (p. ej., productos que no son pasos)
        return componer(card, [(ic, (w - S) / 2, 26)])
    D = 76
    badge = recorte(mascara(D, D, lambda d, P, k: d.ellipse([0, 0, D * k - 1, D * k - 1], fill=255)), "crema", borde=5, grosor=5)
    escribir(badge, str(n), (0, 2, D, D), "Black", 50, color)
    return componer(card, [(ic, (w - S) / 2, 26), (badge, -26, -26)])


def flecha(largo, alto=100, color="salvia", semilla=0):
    """Flecha de papel grande (cuerpo + punta)."""
    cuerpo = alto * 0.44
    punta = alto * 0.66
    pts = [(0, (alto - cuerpo) / 2), (largo - punta, (alto - cuerpo) / 2), (largo - punta, 0),
           (largo, alto / 2), (largo - punta, alto), (largo - punta, (alto + cuerpo) / 2), (0, (alto + cuerpo) / 2)]
    return recorte(poligono(largo, alto, pts, jitter=1.0, semilla=semilla), color, borde=6, grosor=6)


def etiqueta_ejemplo(titulo, detalle=None, color="pizarra", rotulo="Ejemplo"):
    """Etiqueta colgante de papel (con agujero) para el ejemplo real."""
    f1, f2, f0 = fuente("Bold", 56), fuente("Regular", 36), fuente("Semibold", 30)
    anc = max(ancho_texto(titulo, f1), ancho_texto(detalle or "", f2), ancho_texto(rotulo, f0))
    h = 190 if detalle else 136
    w = int(anc + 110)
    et = recorte(rect_redondeado(w, h, r=14), color, borde=7, grosor=7)
    escribir(et, rotulo, (54, 20, w - 90, 34), "Semibold", 30, tinte(color, 0.72), alinear="izq", tam_min=24)
    escribir(et, titulo, (54, 56, w - 90, 62), "Bold", 56, "blanco", alinear="izq", tam_min=36)
    if detalle:
        escribir(et, detalle, (54, 126, w - 90, 44), "Regular", 36, "crema", alinear="izq", tam_min=26)
    c1 = cinta(150, 44, -9)
    c2 = cinta(150, 44, 8)
    return componer(et, [(c1, -112, -30, False), (c2, w - 40, -32, False)])


def cinta(w=150, h=44, giro=-8, color=None):
    """Cinta adhesiva de papel (washi) semitransparente con extremos dentados."""
    color = color or mezcla("salvia", "papel", 0.55)
    pts = [(0, 0)]
    for i in range(1, 6):
        pts.append((w - (6 if i % 2 else 0), h * i / 6))
    pts += [(w, h), (0, h)]
    for i in range(5, 0, -1):
        pts.append((6 if i % 2 else 0, h * i / 6))
    s = recorte(poligono(w, h, pts, jitter=0.6, semilla=w + h), color, borde=0, grosor=0, luz=0.0)
    img = s.img.rotate(giro, resample=BICUBIC, expand=True)
    img.putalpha(img.getchannel("A").point(lambda v: int(v * 0.86)))
    dx, dy = (img.width - s.img.width) / 2, (img.height - s.img.height) / 2
    return Sprite(img, s.ox + dx, s.oy + dy, w, h)


def pestana(texto, color, alto=96, tam=52):
    f = fuente("Bold", tam)
    w = int(ancho_texto(texto, f) + 70)
    p = recorte(rect_redondeado(w, alto, r=10), color, borde=6, grosor=6)
    escribir(p, texto, (0, 0, w, alto), "Bold", tam, "blanco")
    return p


def tira_titulo(texto, alto=96, tam=58, color_texto="grafito", fondo="crema"):
    f = fuente("Bold", tam)
    w = int(ancho_texto(texto, f) + 96)
    t = recorte(rect_redondeado(w, alto, r=8), fondo, borde=6, grosor=6)
    escribir(t, texto, (40, 0, w - 64, alto), "Bold", tam, color_texto)
    return t


def nota_fuente(texto, tam=28):
    f = fuente("Regular", tam)
    w = int(ancho_texto(texto, f) + 40)
    s = recorte(rect_redondeado(w, int(tam * 1.7), r=4), "crema", borde=4, grosor=3)
    escribir(s, texto, (0, 0, w, int(tam * 1.7)), "Regular", tam, "gris", tam_min=tam)
    return s


# --------------------------------------------------------------------------------------
# Mapa del Perú simplificado (silueta aproximada propia, trazada a mano en lon/lat)
# --------------------------------------------------------------------------------------
PERU_SILUETA = [
    (-80.30, -3.40), (-80.05, -4.30), (-79.45, -4.55), (-79.05, -5.00), (-78.70, -4.55), (-78.35, -3.45),
    (-77.85, -2.95), (-76.65, -2.57), (-75.55, -1.55), (-75.25, -0.95), (-75.20, -0.10), (-74.40, -0.85),
    (-73.60, -1.30), (-72.95, -2.40), (-71.80, -2.15), (-70.90, -2.40), (-70.40, -3.80), (-69.95, -4.25),
    (-70.70, -4.40), (-71.90, -4.55), (-72.85, -5.15), (-73.25, -6.10), (-73.75, -7.35), (-73.95, -7.75),
    (-73.60, -8.50), (-73.00, -9.40), (-72.35, -9.50), (-72.15, -10.00), (-71.35, -9.95), (-70.60, -9.50),
    (-70.55, -11.00), (-69.60, -10.95), (-68.70, -12.55), (-68.95, -13.40), (-69.15, -14.30), (-69.25, -14.80),
    (-68.90, -15.20), (-69.25, -15.80), (-69.10, -16.25), (-69.50, -16.70), (-69.65, -17.30), (-69.50, -17.55),
    (-70.37, -18.35), (-70.95, -17.95), (-71.34, -17.64), (-72.00, -17.05), (-72.70, -16.65), (-73.50, -16.20),
    (-74.50, -15.60), (-75.20, -15.15), (-75.90, -14.40), (-76.30, -13.80), (-76.50, -13.00), (-76.90, -12.40),
    (-77.20, -11.90), (-77.65, -11.00), (-78.20, -10.00), (-78.70, -9.00), (-79.10, -8.20), (-79.60, -7.30),
    (-79.95, -6.80), (-80.85, -6.10), (-81.15, -5.70), (-81.05, -5.10), (-81.33, -4.65), (-80.85, -3.95),
]


class MapaPeru:
    def __init__(self, alto=840):
        lons = [p[0] for p in PERU_SILUETA]
        lats = [p[1] for p in PERU_SILUETA]
        self.lon0, self.lat0 = min(lons) - 0.1, max(lats) + 0.1
        self.esc = alto / (self.lat0 - (min(lats) - 0.1))
        self.kx = self.esc * math.cos(math.radians(10))
        self.w = int((max(lons) + 0.1 - self.lon0) * self.kx)
        self.h = alto

    def px(self, lon, lat):
        return ((lon - self.lon0) * self.kx, (self.lat0 - lat) * self.esc)

    def costa_x(self, lat):
        """x (en px del mapa) de la costa a una latitud dada (interpolada)."""
        i0 = PERU_SILUETA.index((-70.37, -18.35))
        costa = sorted(PERU_SILUETA[i0:] + [PERU_SILUETA[0]], key=lambda p: p[1])
        lon = float(np.interp(lat, [p[1] for p in costa], [p[0] for p in costa]))
        return self.px(lon, lat)[0]

    def mascara(self):
        pts = [self.px(*p) for p in PERU_SILUETA]
        return mascara(self.w, self.h, lambda d, P, k: d.polygon(P(pts), fill=255))


# --------------------------------------------------------------------------------------
# Piezas animadas
# --------------------------------------------------------------------------------------
class Pieza:
    """Una pieza de papel en la escena.
    x, y: posición de la forma en reposo (coordenadas 1920x1080).
    modo: 'popup' | 'barrido' | 'caida' | 'escala'.  entra/dur: inicio y duración de la entrada.
    sale/dur_sale: salida (None = se queda).  altura: cuánto «flota» (sombra).  prof: parallax (1 = normal)."""

    def __init__(self, sprite, x, y, entra=0.0, dur=0.6, modo="popup", sale=None, dur_sale=0.45,
                 z=0, altura=1.0, prof=1.0, giro=0.0):
        self.s, self.x, self.y = sprite, x, y
        self.entra, self.dur, self.modo = entra, dur, modo
        self.sale, self.dur_sale = sale, dur_sale
        self.z, self.altura, self.prof = z, altura, prof
        self._sombra_reposo = None
        self.giro = giro            # grados por segundo (p. ej., un rotor que gira); 0 = quieto
        if giro:
            # recentra la imagen en el centro lógico de la forma para girarla sobre su eje
            cx, cy = sprite.ox + sprite.w / 2, sprite.oy + sprite.h / 2
            r = int(math.ceil(max(cx, cy, sprite.img.width - cx, sprite.img.height - cy))) + 2
            img = Image.new("RGBA", (2 * r, 2 * r), (0, 0, 0, 0))
            img.alpha_composite(sprite.img, (int(round(r - cx)), int(round(r - cy))))
            self.s = Sprite(img, r - sprite.w / 2, r - sprite.h / 2, sprite.w, sprite.h)

    def _girada(self, t):
        ang = -self.giro * max(0.0, t - self.entra)
        return self.s.img.rotate(ang, resample=BICUBIC)

    # posición de la imagen completa en reposo
    @property
    def X(self):
        return self.x - self.s.ox

    @property
    def Y(self):
        return self.y - self.s.oy

    def _pintar_sombra(self, lienzo, img, px, py, lift, cache=False):
        r = 5 + 13 * self.altura * lift
        if cache and self._sombra_reposo is not None:
            m, off = self._sombra_reposo
        else:
            m, off = _sombra_mascara(img.getchannel("A"), r)
            op = 0.34 * (0.55 + 0.45 * clamp(lift))
            m = m.point(lambda v: int(v * op))
            if cache:
                self._sombra_reposo = (m, off)
        dx = 9 * self.altura * lift + 2
        dy = 14 * self.altura * lift + 3
        x0, y0 = int(px + off + dx), int(py + off + dy)
        lienzo.paste(SOMBRA_RGB, (x0, y0, x0 + m.width, y0 + m.height), m)

    def dibujar(self, lienzo, t, ox, oy):
        if t < self.entra:
            return
        fase, u = "reposo", 1.0
        if self.sale is not None and t >= self.sale:
            u = (t - self.sale) / self.dur_sale
            if u >= 1:
                return
            fase = "sale"
        elif t < self.entra + self.dur:
            fase, u = "entra", (t - self.entra) / self.dur
        X, Y = self.X + ox, self.Y + oy
        img = self._girada(t) if self.giro else self.s.img
        if fase == "reposo":
            self._pintar_sombra(lienzo, img, X, Y, 1.0, cache=not self.giro)
            lienzo.paste(img, (int(round(X)), int(round(Y))), img)
            return
        getattr(self, "_" + self.modo)(lienzo, img, X, Y, fase, u)

    # ---- modos -------------------------------------------------------------------
    def _popup(self, lienzo, img, X, Y, fase, u):
        if fase == "entra":
            ang = (math.pi / 2) * ease_out_back(u, 1.5)
            alfa = clamp(u / 0.18)
        else:
            ang = (math.pi / 2) * (1 - ease_in_cubic(u))
            alfa = 1 - clamp((u - 0.65) / 0.35)
        w, h = img.size
        sa, ca = math.sin(ang), math.cos(ang)
        alto_p = h * sa + 0.16 * h * ca                    # altura proyectada (cámara algo elevada)
        esc_sup = 1 / (1 + 0.30 * ca)                       # el borde superior se aleja: más angosto
        base = Y + h
        cx = X + w / 2
        dst = [(cx - w * esc_sup / 2, base - alto_p), (cx + w * esc_sup / 2, base - alto_p), (X + w, base), (X, base)]
        bx0 = math.floor(min(p[0] for p in dst)); by0 = math.floor(min(p[1] for p in dst))
        bx1 = math.ceil(max(p[0] for p in dst)); by1 = math.ceil(max(p[1] for p in dst))
        bw, bh = max(1, bx1 - bx0), max(1, by1 - by0)
        dloc = [(p[0] - bx0, p[1] - by0) for p in dst]
        src = [(0, 0), (w, 0), (w, h), (0, h)]
        coef = _coef_perspectiva(dloc, src)
        luzf = 0.80 + 0.20 * clamp(sa)
        im = img
        if luzf < 0.995:
            r, g, b, a = im.split()
            lut = [int(v * luzf) for v in range(256)]
            im = Image.merge("RGBA", (r.point(lut), g.point(lut), b.point(lut), a))
        out = im.transform((bw, bh), Image.Transform.PERSPECTIVE, coef, BILINEAR)
        if alfa < 0.999:
            out.putalpha(out.getchannel("A").point(lambda v: int(v * alfa)))
        self._pintar_sombra(lienzo, out, bx0, by0, clamp(sa) * alfa)
        lienzo.paste(out, (bx0, by0), out)

    def _barrido(self, lienzo, img, X, Y, fase, u):
        f = ease_out_cubic(u) if fase == "entra" else 1 - ease_in_cubic(u)
        cw = int(img.width * f)
        if cw < 2:
            return
        out = img.crop((0, 0, cw, img.height))
        self._pintar_sombra(lienzo, out, X, Y, 1.0)
        lienzo.paste(out, (int(round(X)), int(round(Y))), out)

    def _cortina(self, lienzo, img, X, Y, fase, u):
        """Se revela de arriba hacia abajo (cintas que bajan, flujos que caen)."""
        f = ease_out_cubic(u) if fase == "entra" else 1 - ease_in_cubic(u)
        ch = int(img.height * f)
        if ch < 2:
            return
        out = img.crop((0, 0, img.width, ch))
        self._pintar_sombra(lienzo, out, X, Y, 1.0)
        lienzo.paste(out, (int(round(X)), int(round(Y))), out)

    def _caida(self, lienzo, img, X, Y, fase, u):
        if fase == "entra":
            e = ease_out_back(u, 1.2)
            dy, lift, alfa = -170 * (1 - e), 1 + 2.2 * clamp(1 - e), clamp(u / 0.25)
        else:
            e = ease_in_cubic(u)
            dy, lift, alfa = -90 * e, 1 + 1.5 * e, 1 - e
        out = img
        if alfa < 0.999:
            out = img.copy()
            out.putalpha(out.getchannel("A").point(lambda v: int(v * alfa)))
        self._pintar_sombra(lienzo, out, X, Y, lift * alfa)
        lienzo.paste(out, (int(round(X)), int(round(Y + dy))), out)

    def _escala(self, lienzo, img, X, Y, fase, u):
        if fase == "entra":
            s, alfa = max(0.05, ease_out_back(u, 1.7)), clamp(u / 0.2)
        else:
            s, alfa = 1 - 0.5 * ease_in_cubic(u), 1 - clamp(u)
        w, h = max(1, int(img.width * s)), max(1, int(img.height * s))
        out = img.resize((w, h), BILINEAR)
        if alfa < 0.999:
            out.putalpha(out.getchannel("A").point(lambda v: int(v * alfa)))
        px, py = X + (img.width - w) / 2, Y + (img.height - h) / 2
        self._pintar_sombra(lienzo, out, px, py, s * alfa)
        lienzo.paste(out, (int(round(px)), int(round(py))), out)


def _coef_perspectiva(dst, src):
    """Coeficientes PERSPECTIVE de Pillow: para cada punto de salida (dst) -> punto de entrada (src)."""
    A, B = [], []
    for (x, y), (X, Y) in zip(dst, src):
        A.append([x, y, 1, 0, 0, 0, -X * x, -X * y]); B.append(X)
        A.append([0, 0, 0, x, y, 1, -Y * x, -Y * y]); B.append(Y)
    return tuple(np.linalg.solve(np.array(A, float), np.array(B, float)))


# --------------------------------------------------------------------------------------
# Escenas, cámara y fondo
# --------------------------------------------------------------------------------------
class Escena:
    def __init__(self, dur, piezas):
        self.dur = dur
        self.piezas = sorted(piezas, key=lambda p: p.z)


def programar_salida(piezas, dur, inicio=None, escalon=0.025):
    """Todas las piezas sin salida propia se pliegan al final de la escena (en orden inverso)."""
    inicio = dur - 0.62 if inicio is None else inicio
    pend = [p for p in piezas if p.sale is None]
    for i, p in enumerate(sorted(pend, key=lambda p: -p.z)):
        p.sale = inicio + i * escalon
        p.dur_sale = min(0.45, dur - p.sale - 0.02)


def fondo_papel(ancho, alto, color="papel"):
    """Mesa de papel: textura, viñeta muy suave y colinas de papel recortado abajo."""
    T = trozo_textura(ancho, alto)
    yy, xx = np.mgrid[0:alto, 0:ancho].astype(np.float32)
    r = np.sqrt(((xx - ancho / 2) / (ancho / 2)) ** 2 + ((yy - alto / 2) / (alto / 2)) ** 2)
    vin = 1 - 0.045 * np.clip(r - 0.55, 0, None) ** 1.5
    arr = np.asarray(rgb(color), np.float32)[None, None, :] * (T * vin)[..., None]
    img = Image.fromarray(arr.clip(0, 255).astype(np.uint8), "RGB").convert("RGBA")
    # colinas de papel (dos capas) en el borde inferior
    pie = alto - (alto - H) / 2           # borde inferior de la pantalla (en coords del fondo)
    for i, (col, base_y, amp, per, fase) in enumerate([("papel2", pie - 92, 22, 900, 0.5),
                                                       ("papel3", pie - 48, 16, 620, 2.0)]):
        pts = [(0, alto)]
        for x in range(0, ancho + 41, 40):
            pts.append((x, base_y + amp * math.sin(2 * math.pi * x / per + fase) + 10 * math.sin(x / 97)))
        pts.append((ancho, alto))
        m = poligono(ancho, alto, pts, jitter=0.6, semilla=i)
        col_s = recorte(m, col, borde=0, grosor=3, luz=0.02)
        sm, off = _sombra_mascara(col_s.img.getchannel("A"), 10)
        capa = Image.new("RGBA", sm.size, SOMBRA_RGB + (0,))
        capa.putalpha(sm.point(lambda v: int(v * 0.18)))
        img.alpha_composite(capa, (max(0, off - col_s.ox + 4), max(0, off - col_s.oy - 6)))
        img.alpha_composite(col_s.img, (0, 0), (col_s.ox, col_s.oy))
    return img.convert("RGB")


def camara(t, amp=1.0):
    """Deriva lenta y continua (sin saltos entre escenas): desplazamiento, zoom y giro leve."""
    x = amp * 26 * math.sin(2 * math.pi * t / 15 + 0.3)
    y = amp * 11 * math.sin(2 * math.pi * t / 10.5 + 1.1)
    z = 1.018 + amp * 0.012 * math.sin(2 * math.pi * t / 12 + 0.5)
    g = amp * 0.32 * math.sin(2 * math.pi * t / 13.5 + 2.0)
    return x, y, z, g


class Video:
    def __init__(self, escenas, color_fondo="papel", amp_camara=1.0, musica=None):
        self.escenas = escenas
        self.dur = sum(e.dur for e in escenas)
        if self.dur > DUR_MAX + 1e-6:
            raise ValueError(f"El guion dura {self.dur:.1f} s; máximo {DUR_MAX:.0f} s")
        self.amp = amp_camara
        self.musica = musica
        self.P = 60
        self.CW, self.CH = W + 2 * MARGEN, H + 2 * MARGEN
        self.fondo = fondo_papel(self.CW + 2 * self.P, self.CH + 2 * self.P, color_fondo)
        self.n = int(round(self.dur * FPS))

    def escena_en(self, t):
        acc = 0.0
        for e in self.escenas:
            if t < acc + e.dur:
                return e, t - acc
            acc += e.dur
        return self.escenas[-1], self.escenas[-1].dur - 1e-3

    def fotograma(self, t):
        esc, tl = self.escena_en(t)
        cx, cy, z, g = camara(t, self.amp)
        bx = int(round(self.P - (1 - PARALLAX_FONDO) * cx))
        by = int(round(self.P - (1 - PARALLAX_FONDO) * cy))
        lienzo = self.fondo.crop((bx, by, bx + self.CW, by + self.CH))
        for p in esc.piezas:
            p.dibujar(lienzo, tl, MARGEN + (1 - p.prof) * cx, MARGEN + (1 - p.prof) * cy)
        rad = math.radians(g)
        a, b = math.cos(rad) / z, -math.sin(rad) / z
        d, e = math.sin(rad) / z, math.cos(rad) / z
        ccx, ccy = self.CW / 2 + cx, self.CH / 2 + cy
        coef = (a, b, ccx - a * W / 2 - b * H / 2, d, e, ccy - d * W / 2 - e * H / 2)
        return lienzo.transform((W, H), Image.Transform.AFFINE, coef, BILINEAR)


# --------------------------------------------------------------------------------------
# Tipos de escena (guion -> piezas)
# --------------------------------------------------------------------------------------
def escena_portada(cfg):
    """Título grande sobre mapa de papel (opcional) con mar, montañas y alfiler."""
    dur = cfg.get("dur", 3)
    acento = cfg.get("acento", "bosque")
    validar_colores(acento)
    piezas = []
    mapa_cfg = cfg.get("mapa")
    x_titulo = 200
    if mapa_cfg:
        mp = MapaPeru(alto=mapa_cfg.get("alto", 820))
        mx, my = mapa_cfg.get("x", 250), mapa_cfg.get("y", 150)
        tierra = mapa_cfg.get("color", mezcla("salvia", "papel", 0.30))
        # mar: tres capas de papel con borde ondulado que siguen la costa
        mar = mapa_cfg.get("mar", "mar")
        validar_colores(mar)
        for i, (f, off) in enumerate([(0.62, 70), (0.40, 0), (0.12, -70)]):
            pts = [(0, -40)]
            for yv in range(-40, H + 81, 30):
                lat = mp.lat0 - (yv - my) / mp.esc
                xc = mx + mp.costa_x(lat)
                pts.append((xc + off + 18 * math.sin(yv / 55 + i), yv))
            pts.append((0, H + 80))
            w_m = int(max(p[0] for p in pts) + 70)
            pts_loc = [(p[0] + 60, p[1] + 40) for p in pts]
            s = recorte(poligono(w_m, H + 120, pts_loc, jitter=0.8, semilla=20 + i), tinte(mar, f), borde=0, grosor=4)
            piezas.append(Pieza(s, -60, -40, entra=0.0 + 0.08 * i, dur=0.55, modo="barrido", z=-10 + i, altura=0.4, prof=0.75))
        smapa = recorte(mp.mascara(), tierra, borde=9, grosor=10)
        piezas.append(Pieza(smapa, mx, my, entra=0.05, dur=0.65, z=0, altura=0.9))
        for j, (lon, lat, tam) in enumerate(mapa_cfg.get("montanas", [])):
            ic = icono("montana", tam, "roca")
            px, py = mp.px(lon, lat)
            piezas.append(Pieza(ic, mx + px - tam / 2, my + py - tam * 0.9, entra=0.35 + 0.07 * j, dur=0.5, z=1 + j * 0.01, altura=0.5))
        alf = mapa_cfg.get("alfiler")
        if alf:
            px, py = mp.px(alf["lon"], alf["lat"])
            D = 58
            def dib_pin(d, P, k):
                d.ellipse(P([(0, 0), (D, D)]), fill=255)
                d.polygon(P([(D * 0.18, D * 0.72), (D / 2, D * 1.55), (D * 0.82, D * 0.72)]), fill=255)
                d.ellipse(P([(D * 0.32, D * 0.32), (D * 0.68, D * 0.68)]), fill=0)
            pin = recorte(mascara(D, int(D * 1.6), dib_pin), acento, borde=5, grosor=5)
            piezas.append(Pieza(pin, mx + px - D / 2, my + py - D * 1.55, entra=0.85, dur=0.5, modo="caida", z=3, altura=0.8))
            if alf.get("texto"):
                tag = tira_titulo(alf["texto"], alto=66, tam=40)
                piezas.append(Pieza(tag, mx + px + D * 0.7, my + py - D * 1.45, entra=1.0, dur=0.45, modo="escala", z=3, altura=0.6))
        x_titulo = mx + mp.w + 110
    fig = cfg.get("figura")
    if fig and fig.get("tipo", "turbina") == "turbina":
        # turbina de Arquímedes de papel que gira, sobre su poste, con corrientes de viento
        R = fig.get("radio", 250)
        cx, cy = fig.get("x", 470), fig.get("y", 400)
        suelo = fig.get("suelo", 960)
        cols = fig.get("colores", ["bosque", "salvia", None])
        for i, (yy, largo, fase) in enumerate(fig.get("viento", [])):
            ov = onda_viento(largo, semilla=i, fase=fase * 1.7)
            piezas.append(Pieza(ov, fig.get("x_viento", 110), yy, entra=0.05 + 0.12 * i, dur=0.7, modo="barrido",
                                z=-5 + i * 0.1, altura=0.35, prof=0.85))
        poste = recorte(poligono(80, suelo - cy, [(26, 0), (54, 0), (68, suelo - cy), (12, suelo - cy)], semilla=4),
                        fig.get("color_poste", "pizarra"), borde=6, grosor=6)
        piezas.append(Pieza(poste, cx - 40, cy, entra=0.0, dur=0.5, z=0, altura=0.6))
        rot = rotor_papel(R, tuple(cols))
        piezas.append(Pieza(rot, cx - R, cy - R, entra=0.2, dur=0.6, z=1, altura=1.0, giro=fig.get("giro", 50)))
        x_titulo = cfg.get("x_titulo", cx + R + 130)
    # tarjeta de título
    tw = W - x_titulo - 90
    th = cfg.get("alto_titulo", 470)
    tarj = recorte(rect_redondeado(tw, th, r=12), "crema", borde=8, grosor=9)
    escribir(tarj, cfg["titulo"], (60, 50, tw - 120, th * 0.58), "Black", 108, "grafito", alinear="izq", tam_min=60, interlineado=1.0)
    if cfg.get("subtitulo"):
        escribir(tarj, cfg["subtitulo"], (60, 50 + th * 0.62, tw - 120, th * 0.24), "Semibold", 54, acento, alinear="izq", tam_min=34)
    ty = (H - th) / 2 - 20
    piezas.append(Pieza(tarj, x_titulo, ty, entra=0.3, dur=0.6, z=5, altura=1.0))
    programar_salida(piezas, dur)
    return Escena(dur, piezas)


def escena_proceso(cfg):
    """Pasos numerados (2-5) conectados por flechas de papel + etiqueta del ejemplo real."""
    dur = cfg.get("dur", 8)
    color = cfg.get("color", "bosque")
    c_flecha = cfg.get("color_flecha", "salvia")
    c_ej = cfg.get("color_ejemplo", "pizarra")
    validar_colores(color, c_flecha, c_ej)
    pasos = cfg["pasos"]
    numerar = cfg.get("numerar", True)        # False: tarjetas sin número (productos, no pasos)
    con_flechas = cfg.get("flechas", True)    # False: sin flechas entre tarjetas
    n = len(pasos)
    assert 2 <= n <= 5, "Un proceso lleva de 2 a 5 pasos"
    piezas = []
    # título: pestaña de color + tira crema
    pest = pestana(cfg.get("etiqueta", ""), color) if cfg.get("etiqueta") else None
    tira = tira_titulo(cfg["titulo"])
    tot = (pest.w - 14 if pest else 0) + tira.w
    x0 = (W - tot) / 2
    yb = cfg.get("y_titulo", 58)
    if pest:
        piezas.append(Pieza(pest, x0, yb, entra=0.12, dur=0.5, modo="caida", z=11, altura=0.7))
        piezas.append(Pieza(tira, x0 + pest.w - 14, yb, entra=0.0, dur=0.5, z=10, altura=0.6))
    else:
        piezas.append(Pieza(tira, x0, yb, entra=0.0, dur=0.5, z=10, altura=0.6))
    # tarjetas
    gap = cfg.get("separacion", 100 if con_flechas else 64)
    usable = cfg.get("ancho_util", 1700 if n == 5 else 1720)
    cw = int(min(400, (usable - (n - 1) * gap) / n))
    ch = cfg.get("alto_tarjeta", 372)
    x_ini = (W - (n * cw + (n - 1) * gap)) / 2
    yc = 236
    intervalo = clamp((dur - 3.4) / n, 0.6, 1.1)
    t0 = 0.45
    for i, p in enumerate(pasos):
        tx = x_ini + i * (cw + gap)
        ti = t0 + i * intervalo
        card = tarjeta_paso(i + 1 if numerar else None, p["texto"], p.get("nota"), p.get("icono", "documento"), color, cw, ch)
        piezas.append(Pieza(card, tx, yc, entra=ti, dur=0.58, z=20 + i, altura=1.0))
        if i < n - 1 and con_flechas:
            fl = flecha(gap + 56, 104, c_flecha, semilla=i)
            piezas.append(Pieza(fl, tx + cw - 28, yc + ch / 2 - 52, entra=ti + 0.42, dur=0.4, modo="barrido", z=15 + i, altura=0.6))
    t_fin = t0 + (n - 1) * intervalo + 0.58
    ej = cfg.get("ejemplo")
    if ej:
        et = etiqueta_ejemplo(ej["titulo"], ej.get("detalle"), c_ej, ej.get("rotulo", "Ejemplo"))
        piezas.append(Pieza(et, (W - et.w) / 2, cfg.get("y_ejemplo", 712), entra=t_fin + 0.15, dur=0.55, modo="caida", z=40, altura=0.9))
    if cfg.get("fuente"):
        nf = nota_fuente(cfg["fuente"])
        piezas.append(Pieza(nf, W - nf.w - cfg.get("margen_fuente", 70), cfg.get("y_fuente", 1000), entra=t_fin + 0.4, dur=0.4, modo="escala", z=41, altura=0.3))
    programar_salida(piezas, dur)
    return Escena(dur, piezas)


def escena_cierre(cfg):
    """Mensaje final (dos líneas) en tarjeta grande + franja de pie."""
    dur = cfg.get("dur", 4)
    acento = cfg.get("acento", "bosque")
    validar_colores(acento)
    piezas = []
    tw, th = 1480, 430
    tx, ty = (W - tw) / 2, 190
    tarj = recorte(rect_redondeado(tw, th, r=12), "crema", borde=8, grosor=9)
    S = 300
    xt = 70
    hijos = []
    if cfg.get("icono"):
        circ = recorte(mascara(S, S, lambda d, P, k: d.ellipse([0, 0, S * k - 1, S * k - 1], fill=255)), acento, borde=0, grosor=5)
        ic = icono(cfg["icono"], int(S * 0.74), acento)
        hijos = [(circ, 60, (th - S) / 2), (ic, 60 + S * 0.13, (th - S) / 2 + S * 0.11)]
        xt = 60 + S + 60
    elif cfg.get("rotor"):   # en vez de ícono: rotor de papel que gira dentro del círculo
        circ = recorte(mascara(S, S, lambda d, P, k: d.ellipse([0, 0, S * k - 1, S * k - 1], fill=255)), acento, borde=0, grosor=5)
        hijos = [(circ, 60, (th - S) / 2)]
        xt = 60 + S + 60
        R = int(S * 0.40)
        rot = rotor_papel(R, ("crema", tinte("salvia", 0.25), "blanco"), eje="pizarra")
        piezas.append(Pieza(rot, tx + 60 + S / 2 - R, ty + th / 2 - R, entra=0.5, dur=0.55, z=11, altura=0.5,
                            giro=cfg.get("giro", 40)))
    escribir(tarj, cfg["linea1"], (xt, 60, tw - xt - 60, th * 0.44), "Bold", 84, acento, alinear="izq", tam_min=50)
    if cfg.get("linea2"):
        escribir(tarj, cfg["linea2"], (xt, 60 + th * 0.48, tw - xt - 60, th * 0.34), "Semibold", 62, "grafito", alinear="izq", tam_min=40)
    if hijos:
        tarj = componer(tarj, hijos)
    piezas.append(Pieza(tarj, tx, ty, entra=0.0, dur=0.65, z=10, altura=1.0))
    if cfg.get("pie"):
        f = fuente("Bold", 50)
        pw = int(ancho_texto(cfg["pie"], f) + 140)
        pie = recorte(rect_redondeado(pw, 112, r=8), "grafito", borde=7, grosor=7)
        escribir(pie, cfg["pie"], (0, 0, pw, 112), "Bold", 50, "blanco")
        piezas.append(Pieza(pie, (W - pw) / 2, 760, entra=0.75, dur=0.55, modo="caida", z=12, altura=0.8))
    if cfg.get("salida", False):
        programar_salida(piezas, dur)
    return Escena(dur, piezas)


def _luminancia(c):
    r, g, b = [v / 255 for v in rgb(c)]
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def escena_criticidad(cfg):
    """Mapa de papel ilustrativo (costa, río, puntos por banda) + panel de pesos con barras
    + fichas de bandas. Pensado para «matriz de criticidad» o cualquier índice ponderado."""
    dur = cfg.get("dur", 8)
    color = cfg.get("color", "bosque")
    c_barra = cfg.get("color_barra", color)
    validar_colores(color, c_barra)
    bandas = cfg.get("bandas", [])
    col_banda = {b["nombre"]: b.get("color", color) for b in bandas}
    validar_colores(*col_banda.values())
    piezas = []
    # título (igual que en «proceso»)
    yb = cfg.get("y_titulo", 90)
    pest = pestana(cfg["etiqueta"], color) if cfg.get("etiqueta") else None
    tira = tira_titulo(cfg["titulo"])
    tot = (pest.w - 14 if pest else 0) + tira.w
    x0 = (W - tot) / 2
    if pest:
        piezas.append(Pieza(pest, x0, yb, entra=0.12, dur=0.5, modo="caida", z=11, altura=0.7))
    piezas.append(Pieza(tira, x0 + (pest.w - 14 if pest else 0), yb, entra=0.0, dur=0.5, z=10, altura=0.6))
    y_cuerpo = yb + 130
    # ---------------- mapa ----------------
    mc = cfg.get("mapa", {})
    mx, mw = mc.get("x", 110), mc.get("ancho", 780)
    my, mh = y_cuerpo, mc.get("alto", 740)
    mar = mc.get("mar", "mar")
    tierra = mc.get("tierra", mezcla("papel3", "salvia", 0.22))
    validar_colores(mar, tierra)
    base = recorte(rect_redondeado(mw, mh, r=10), tinte(mar, 0.10), borde=8, grosor=9)
    hijos = []

    def F(pts):
        return [(fx * mw, fy * mh) for fx, fy in pts]
    costa = F(mc.get("costa", []))
    if costa:
        m_tierra = poligono(mw, mh, costa, jitter=1.0, semilla=5)
        hijos.append((recorte(m_tierra, tierra, borde=0, grosor=5, luz=0.03), 0, 0, True))
        if mc.get("calles", True):     # trama urbana tenue (solo decorativa), recortada a la tierra
            rng = np.random.default_rng(3)
            m_calles = Image.new("L", (mw, mh), 0)
            dc = ImageDraw.Draw(m_calles)
            for i in range(-6, 16):
                xx = i * 62 + rng.uniform(-6, 6)
                dc.line([(xx, 0), (xx + mh * 0.35, mh)], fill=255, width=3)
            for j in range(0, 16):
                yy = j * 58 + rng.uniform(-6, 6)
                dc.line([(0, yy), (mw, yy - mw * 0.18)], fill=255, width=3)
            m_in = m_tierra.filter(ImageFilter.MinFilter(9))
            hijos.append((tinta(ImageChops.multiply(m_calles, m_in), tinte(tierra, 0.30)), 0, 0, False))
    rio = F(mc.get("rio", []))
    if rio:
        m_rio = mascara(mw, mh, lambda d, P, k: d.line(P(rio), fill=255, width=int(13 * k), joint="curve"))
        hijos.append((recorte(m_rio, tinte(mar, 0.25), borde=0, grosor=2, luz=0.0), 0, 0, False))
    if mc.get("mar_texto"):
        bx, by, bw, bh = mc.get("caja_mar_texto", [0.03, 0.36, 0.32, 0.14])
        escribir(base, mc["mar_texto"], (bx * mw, by * mh, bw * mw, bh * mh), "Semibold", 40, tinte(mar, 0.78), tam_min=28)
    if mc.get("norte", True):     # flecha del norte de papel
        D = 64
        nort = recorte(mascara(D, int(D * 1.3), lambda d, P, k: d.polygon(P([(D / 2, 0), (D, D * 1.3), (D / 2, D), (0, D * 1.3)]), fill=255)),
                       "crema", borde=0, grosor=3)
        hijos.append((nort, 34, 30, True))
        lbl = Sprite(Image.new("RGBA", (D + 20, 50), (0, 0, 0, 0)), 0, 0, D + 20, 50)
        escribir(lbl, "N", (0, 0, D + 20, 50), "Bold", 40, "crema")
        hijos.append((lbl, 24, 30 + D * 1.3 + 8, False))
    smapa = componer(base, hijos)
    piezas.append(Pieza(smapa, mx, my, entra=0.15, dur=0.65, z=0, altura=0.9))
    # puntos (aparecen uno a uno)
    pts = mc.get("puntos", [])
    t_pts = 1.0
    paso = min(0.11, 1.6 / max(1, len(pts)))
    D = mc.get("diam_punto", 40)
    for i, (fx, fy, banda) in enumerate(pts):
        c = col_banda.get(banda, color)
        dot = recorte(mascara(D, D, lambda d, P, k: d.ellipse([0, 0, D * k - 1, D * k - 1], fill=255)), c, borde=5, grosor=4)
        piezas.append(Pieza(dot, mx + fx * mw - D / 2, my + fy * mh - D / 2, entra=t_pts + i * paso, dur=0.4, modo="escala", z=2 + i * 0.01, altura=0.5))
    for j, r in enumerate(mc.get("rotulos", [])):
        tag = tira_titulo(r["texto"], alto=r.get("alto", 62), tam=r.get("tam", 38))
        piezas.append(Pieza(tag, mx + r["x"] * mw, my + r["y"] * mh, entra=0.7 + 0.12 * j, dur=0.45, modo="escala", z=4, altura=0.6))
    if mc.get("nota"):
        nf = nota_fuente(mc["nota"])
        piezas.append(Pieza(nf, mx + mw - nf.w - 26, my + mh - 74, entra=1.4, dur=0.4, modo="escala", z=5, altura=0.3))
    # ---------------- panel de pesos ----------------
    px = mx + mw + 70
    pw = W - px - cfg.get("margen_derecho", 100)
    crits = cfg.get("criterios", [])
    fila = 72
    ph = 120 + fila * len(crits) + 20
    panel = recorte(rect_redondeado(pw, ph, r=12), "crema", borde=8, grosor=9)
    escribir(panel, cfg.get("panel_titulo", ""), (44, 30, pw - 88, 60), "Bold", 50, "grafito", alinear="izq", tam_min=34)
    col_txt = int(pw * 0.46)
    col_pct = 120
    barra_max = pw - 44 - col_txt - 60 - col_pct
    pmax = max([c["peso"] for c in crits] or [1])
    for i, c in enumerate(crits):
        yy = 120 + i * fila
        escribir(panel, c["texto"], (44, yy, col_txt, fila - 12), "Semibold", 36, "grafito", alinear="izq", tam_min=26)
        escribir(panel, f'{c["peso"]} %', (pw - 44 - col_pct, yy, col_pct, fila - 12), "Bold", 40, c_barra, alinear="derecha", tam_min=30)
    piezas.append(Pieza(panel, px, my, entra=0.5, dur=0.6, z=6, altura=0.9))
    t_bar = 1.2
    for i, c in enumerate(crits):
        bw = max(30, int(barra_max * c["peso"] / pmax))
        bar = recorte(rect_redondeado(bw, 40, r=6), c_barra, borde=4, grosor=4)
        piezas.append(Pieza(bar, px + 44 + col_txt + 10, my + 120 + i * fila + 8, entra=t_bar + 0.28 * i, dur=0.45, modo="barrido", z=7, altura=0.4))
    t_fin = t_bar + 0.28 * max(0, len(crits) - 1) + 0.45
    # ---------------- fichas de bandas ----------------
    if bandas:
        gap = 26
        bw = (pw - gap * (len(bandas) - 1)) / len(bandas)
        bh = cfg.get("alto_bandas", 128)
        by = my + ph + 34
        for i, b in enumerate(bandas):
            c = b.get("color", color)
            ctxt = "grafito" if _luminancia(c) > 0.45 else "blanco"
            ch = recorte(rect_redondeado(int(bw), bh, r=10), c, borde=7, grosor=7)
            escribir(ch, b["texto"], (14, 12, bw - 28, bh * 0.48), "Bold", 52, ctxt, tam_min=32)
            escribir(ch, b.get("rango", ""), (14, 14 + bh * 0.50, bw - 28, bh * 0.36), "Semibold", 40, ctxt, tam_min=28)
            piezas.append(Pieza(ch, px + i * (bw + gap), by, entra=t_fin + 0.15 + 0.18 * i, dur=0.5, modo="caida", z=8, altura=0.8))
        t_fin += 0.15 + 0.18 * (len(bandas) - 1) + 0.5
        y_fuente = by + bh + 40
    else:
        y_fuente = my + ph + 40
    if cfg.get("fuente"):
        nf = nota_fuente(cfg["fuente"])
        piezas.append(Pieza(nf, px + pw - nf.w, cfg.get("y_fuente", y_fuente), entra=t_fin + 0.2, dur=0.4, modo="escala", z=9, altura=0.3))
    programar_salida(piezas, dur)
    return Escena(dur, piezas)


def _bezier(p0, p1, p2, p3, n=48):
    out = []
    for i in range(n + 1):
        u = i / n
        a, b, c, d = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u ** 2 * (1 - u), u ** 3
        out.append((a * p0[0] + b * p1[0] + c * p2[0] + d * p3[0], a * p0[1] + b * p1[1] + c * p2[1] + d * p3[1]))
    return out


def _pieza_poligono(pts, color, borde=6, grosor=6, semilla=0):
    """Recorta un polígono en coordenadas de pantalla. Devuelve (sprite, x, y)."""
    x0, y0 = math.floor(min(p[0] for p in pts)), math.floor(min(p[1] for p in pts))
    x1, y1 = math.ceil(max(p[0] for p in pts)), math.ceil(max(p[1] for p in pts))
    loc = [(p[0] - x0, p[1] - y0) for p in pts]
    return recorte(poligono(max(2, x1 - x0), max(2, y1 - y0), loc, jitter=0.6, semilla=semilla), color,
                   borde=borde, grosor=grosor), x0, y0


def _tarjeta_etapa(texto, valor, nota, nombre_icono, color, w, h):
    """Tarjeta crema: ícono a la izquierda; nombre, valor grande y nota a la derecha."""
    card = recorte(rect_redondeado(w, h, r=12), "crema", borde=7, grosor=8)
    S = int(h * 0.68)
    ic = icono(nombre_icono, S, color)
    xt = S + 44
    escribir(card, texto, (xt, 16, w - xt - 22, 46), "Semibold", 38, "pizarra", alinear="izq", tam_min=28)
    escribir(card, valor, (xt, 64, w - xt - 22, 80), "Black", 80, color, alinear="izq", tam_min=48)
    if nota:
        escribir(card, nota, (xt, 150, w - xt - 22, 36), "Regular", 29, "gris", alinear="izq", tam_min=24)
    return componer(card, [(ic, 22, (h - S) / 2)])


def escena_flujo(cfg):
    """Cadena de energía (Sankey de papel): una banda que adelgaza etapa por etapa; lo que se pierde
    baja en cintas grises con su causa. Valores en `magnitud` (misma unidad): el grosor es proporcional."""
    dur = cfg.get("dur", 8)
    color = cfg.get("color", "bosque")
    c_perd = cfg.get("color_perdida", "roca")
    validar_colores(color, c_perd)
    etapas, perdidas = cfg["etapas"], cfg.get("perdidas", [])
    n = len(etapas)
    assert 2 <= n <= 4, "Un flujo lleva de 2 a 4 etapas"
    piezas = []
    yb = cfg.get("y_titulo", 90)
    pest = pestana(cfg["etiqueta"], color) if cfg.get("etiqueta") else None
    tira = tira_titulo(cfg["titulo"])
    tot = (pest.w - 14 if pest else 0) + tira.w
    x0 = (W - tot) / 2
    if pest:
        piezas.append(Pieza(pest, x0, yb, entra=0.12, dur=0.5, modo="caida", z=11, altura=0.7))
    piezas.append(Pieza(tira, x0 + (pest.w - 14 if pest else 0), yb, entra=0.0, dur=0.5, z=10, altura=0.6))
    # geometría de la banda
    xi, xf = cfg.get("x_ini", 150), cfg.get("x_fin", 1770)
    yt = cfg.get("y_banda", 470)
    G, gmin = cfg.get("grosor", 230), cfg.get("grosor_min", 8)
    m0 = float(etapas[0]["magnitud"])
    gros = [max(gmin, G * float(e["magnitud"]) / m0) for e in etapas]
    sw = (xf - xi) / n
    y_perd = cfg.get("y_perdida", 760)
    # altura común de los rótulos de pérdida (todas las flechas terminan a la misma altura)
    y_rot = 0
    for i in range(min(n - 1, len(perdidas))):
        w = gros[i] - gros[i + 1]
        yc = yt + gros[i + 1] + w / 2
        D = max(w / 2 + 60, 90)
        y_rot = max(y_rot, max(y_perd, yc + D + 20) + max(30, w * 0.35))
    paso = cfg.get("paso", 1.1)
    cw, ch = int(min(500, sw - 50)), cfg.get("alto_tarjeta", 200)
    for i, e in enumerate(etapas):
        t_i = 0.35 + i * paso
        a, b = xi + i * sw, xi + (i + 1) * sw
        g = gros[i]
        if i == 0:      # cola con muesca
            pts = [(a, yt), (b + 3, yt), (b + 3, yt + g), (a, yt + g), (a + min(60, g * 0.35), yt + g / 2)]
        else:
            pts = [(a - 3, yt), (b, yt), (b, yt + g), (a - 3, yt + g)]
        if i == n - 1:  # punta de flecha al final
            ph = max(22, g * 0.45)
            pts = [(a - 3, yt), (b - ph * 1.2, yt), (b - ph * 1.2, yt - ph), (b, yt + g / 2),
                   (b - ph * 1.2, yt + g + ph), (b - ph * 1.2, yt + g), (a - 3, yt + g)]
        s, px, py = _pieza_poligono(pts, color, semilla=30 + i)
        piezas.append(Pieza(s, px, py, entra=t_i + 0.2, dur=0.6, modo="barrido", z=5 - i * 0.1, altura=0.5))
        card = _tarjeta_etapa(e["texto"], e["valor"], e.get("nota"), e.get("icono", "documento"), color, cw, ch)
        piezas.append(Pieza(card, a + (sw - cw) / 2, yt - ch - 34, entra=t_i, dur=0.55, z=20 + i, altura=1.0))
        # pérdida entre la etapa i y la i+1
        if i < n - 1 and i < len(perdidas):
            w = gros[i] - gros[i + 1]
            if w > 2:
                xs = b
                yc = yt + gros[i + 1] + w / 2
                D = max(w / 2 + 60, 90)
                ah = max(30, w * 0.35)
                yL = y_rot - ah
                cen = _bezier((xs - 4, yc), (xs + 0.55 * D, yc), (xs + D, yc + 0.45 * (yL - yc)), (xs + D, yL))
                A, B = [], []
                for k in range(len(cen)):
                    p, q = cen[max(0, k - 1)], cen[min(len(cen) - 1, k + 1)]
                    dx, dy = q[0] - p[0], q[1] - p[1]
                    L = math.hypot(dx, dy) or 1
                    nx, ny = -dy / L, dx / L
                    A.append((cen[k][0] + nx * w / 2, cen[k][1] + ny * w / 2))
                    B.append((cen[k][0] - nx * w / 2, cen[k][1] - ny * w / 2))
                xe = xs + D
                cabeza = [(xe - w / 2 - 22, yL), (xe, yL + ah), (xe + w / 2 + 22, yL)]
                pts_l = A + cabeza + B[::-1]
                s, px, py = _pieza_poligono(pts_l, c_perd, semilla=50 + i)
                tl = t_i + 0.8
                piezas.append(Pieza(s, px, py, entra=tl, dur=0.6, modo="cortina", z=4 - i * 0.1, altura=0.5))
                pe = perdidas[i]
                lw, lh = pe.get("ancho", 400), pe.get("alto", 104)
                et = recorte(rect_redondeado(lw, lh, r=10), cfg.get("color_rotulo", "pizarra"), borde=6, grosor=6)
                escribir(et, pe["texto"], (20, 8, lw - 40, lh - 16), "Bold", 38, "blanco", tam_min=28)
                lx = min(max(xe - lw / 2 + pe.get("dx", 0), MARGEN + 10), W - MARGEN - 10 - lw)
                piezas.append(Pieza(et, lx, y_rot + 16, entra=tl + 0.45, dur=0.45, modo="escala", z=30, altura=0.7))
    t_fin = 0.35 + (n - 1) * paso + 0.8
    sello = cfg.get("sello")
    if sello:
        D = sello.get("diam", 250)
        c_s = sello.get("color", color)
        validar_colores(c_s)
        sp = recorte(mascara(D, D, lambda d, P, k: d.ellipse([0, 0, D * k - 1, D * k - 1], fill=255)), c_s, borde=7, grosor=7)
        escribir(sp, sello["titulo"], (20, D * 0.24, D - 40, D * 0.30), "Black", 66, "blanco", tam_min=40)
        if sello.get("texto"):
            escribir(sp, sello["texto"], (30, D * 0.56, D - 60, D * 0.24), "Semibold", 30, "crema", tam_min=22)
        piezas.append(Pieza(sp, sello["x"], sello["y"], entra=t_fin + 0.2, dur=0.55, modo="escala", z=35, altura=0.9))
    if cfg.get("fuente"):
        nf = nota_fuente(cfg["fuente"])
        piezas.append(Pieza(nf, W - nf.w - cfg.get("margen_fuente", 100), cfg.get("y_fuente", 930), entra=t_fin + 0.5,
                            dur=0.4, modo="escala", z=41, altura=0.3))
    programar_salida(piezas, dur)
    return Escena(dur, piezas)


def escena_medidor(cfg):
    """Lo medido frente a lo que hace falta: figura grande a la izquierda (p. ej., LED apagado)
    y 1-3 barras de papel cuya longitud total es la meta y cuyo relleno es lo logrado."""
    dur = cfg.get("dur", 6.5)
    color = cfg.get("color", "bosque")
    validar_colores(color)
    piezas = []
    yb = cfg.get("y_titulo", 90)
    pest = pestana(cfg["etiqueta"], color) if cfg.get("etiqueta") else None
    tira = tira_titulo(cfg["titulo"])
    tot = (pest.w - 14 if pest else 0) + tira.w
    x0 = (W - tot) / 2
    if pest:
        piezas.append(Pieza(pest, x0, yb, entra=0.12, dur=0.5, modo="caida", z=11, altura=0.7))
    piezas.append(Pieza(tira, x0 + (pest.w - 14 if pest else 0), yb, entra=0.0, dur=0.5, z=10, altura=0.6))
    y0 = yb + 160
    alto_total = cfg.get("alto_cuerpo", 630)
    # figura
    fg = cfg.get("figura", {})
    fx, fw = cfg.get("x_figura", 130), cfg.get("ancho_figura", 470)
    card = recorte(rect_redondeado(fw, alto_total, r=12), "crema", borde=8, grosor=9)
    S = int(min(fw - 100, alto_total * 0.58))
    ic = icono(fg.get("icono", "led"), S, color)
    if fg.get("texto"):
        escribir(card, fg["texto"], (30, 60 + S + 20, fw - 60, alto_total - S - 110), "Bold", 56, "grafito", tam_min=36)
    card = componer(card, [(ic, (fw - S) / 2, 50)])
    piezas.append(Pieza(card, fx, y0, entra=0.3, dur=0.6, z=5, altura=1.0))
    # medidores
    meds = cfg["medidores"]
    px = fx + fw + 60
    pw = W - px - cfg.get("margen_derecho", 130)
    gap = 44
    ph = (alto_total - gap * (len(meds) - 1)) / len(meds)
    tw_x, tw = 50, pw - 100
    t = 0.55
    for i, m in enumerate(meds):
        py = y0 + i * (ph + gap)
        panel = recorte(rect_redondeado(pw, int(ph), r=12), "crema", borde=8, grosor=9)
        escribir(panel, m["titulo"], (tw_x, 26, tw * 0.52, 60), "Bold", 50, "grafito", alinear="izq", tam_min=34)
        if m.get("nota"):
            escribir(panel, m["nota"], (tw_x + tw * 0.50, 34, tw * 0.50, 46), "Semibold", 32, "pizarra", alinear="derecha", tam_min=24)
        pista = recorte(rect_redondeado(tw, 72, r=10), mezcla("papel3", "roca", 0.15), borde=5, grosor=4)
        if m.get("texto_max"):
            escribir(panel, m["texto_max"], (tw_x + tw * 0.45, 206, tw * 0.55, 56), "Bold", 46, "grafito", alinear="derecha", tam_min=30)
        panel = componer(panel, [(pista, tw_x, 112)])
        piezas.append(Pieza(panel, px, py, entra=t, dur=0.6, z=6 + i, altura=0.9))
        frac = clamp(float(m["valor"]) / float(m["maximo"]))
        fw_ = max(30, int(tw * frac))
        rell = recorte(rect_redondeado(fw_, 72, r=10), color, borde=5, grosor=4)
        piezas.append(Pieza(rell, px + tw_x, py + 112, entra=t + 0.65, dur=0.8, modo="barrido", z=8 + i, altura=0.4))
        if m.get("texto_valor"):
            f = fuente("Black", 52)
            lw = int(ancho_texto(m["texto_valor"], f) + 60)
            lab = recorte(rect_redondeado(lw, 76, r=8), color, borde=6, grosor=6)
            escribir(lab, m["texto_valor"], (0, 0, lw, 76), "Black", 52, "blanco", tam_min=34)
            piezas.append(Pieza(lab, px + tw_x, py + 200, entra=t + 1.35, dur=0.45, modo="escala", z=9 + i, altura=0.7))
        t += cfg.get("paso", 1.1)
    t_fin = t
    if cfg.get("fuente"):
        nf = nota_fuente(cfg["fuente"])
        piezas.append(Pieza(nf, W - nf.w - cfg.get("margen_fuente", 130), cfg.get("y_fuente", y0 + alto_total + 30),
                            entra=t_fin, dur=0.4, modo="escala", z=41, altura=0.3))
    programar_salida(piezas, dur)
    return Escena(dur, piezas)


TIPOS = {"portada": escena_portada, "proceso": escena_proceso, "cierre": escena_cierre,
         "criticidad": escena_criticidad, "flujo": escena_flujo, "medidor": escena_medidor}


def construir(guion):
    escenas = [TIPOS[e["tipo"]](e) for e in guion["escenas"]]
    return Video(escenas, guion.get("fondo", "papel"), guion.get("camara", 1.0), guion.get("musica"))


# --------------------------------------------------------------------------------------
# Render en paralelo + ffmpeg
# --------------------------------------------------------------------------------------
_VIDEO = None


def _trabajo(i):
    return _VIDEO.fotograma(i / FPS).tobytes()


def renderizar(video, salida, crf=22, preset="medium", procesos=None):
    global _VIDEO
    _VIDEO = video
    salida = Path(salida)
    salida.parent.mkdir(parents=True, exist_ok=True)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-"]
    musica = video.musica
    if musica:  # gancho opcional: música libre (CC0/CC BY) con fundido final
        m = musica if isinstance(musica, dict) else {"archivo": musica}
        vol = m.get("volumen", 0.6)
        cmd += ["-i", str(m["archivo"]), "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "160k",
                "-af", f"volume={vol},afade=t=in:d=0.6,afade=t=out:st={video.dur - 1.5:.2f}:d=1.5", "-shortest"]
    cmd += ["-c:v", "libx264", "-preset", preset, "-crf", str(crf), "-tune", "animation",
            "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-t", f"{video.dur:.3f}", str(salida)]
    t0 = time.time()
    ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    procesos = procesos or os.cpu_count() or 2
    with get_context("fork").Pool(procesos) as pool:
        for k, datos in enumerate(pool.imap(_trabajo, range(video.n), chunksize=4)):
            ff.stdin.write(datos)
            if k % 90 == 0:
                print(f"  fotograma {k}/{video.n}  ({time.time() - t0:.0f} s)", flush=True)
    ff.stdin.close()
    ff.wait()
    if ff.returncode != 0:
        raise RuntimeError("ffmpeg falló")
    return time.time() - t0


def hoja_contacto(video_mp4, salida, tiempos, columnas=5, ancho=576):
    """Extrae fotogramas con ffmpeg y arma una hoja con el segundo de cada uno."""
    fotos = []
    for t in tiempos:
        r = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", str(video_mp4),
                            "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"], capture_output=True, check=True)
        fotos.append(Image.open(io.BytesIO(r.stdout)).convert("RGB"))
    alto = int(ancho * 9 / 16)
    filas = math.ceil(len(fotos) / columnas)
    hoja = Image.new("RGB", (columnas * (ancho + 16) + 16, filas * (alto + 56) + 16), rgb("papel2"))
    d = ImageDraw.Draw(hoja)
    for i, (t, f) in enumerate(zip(tiempos, fotos)):
        x = 16 + (i % columnas) * (ancho + 16)
        y = 16 + (i // columnas) * (alto + 56)
        hoja.paste(f.resize((ancho, alto), LANCZOS), (x, y))
        d.text((x, y + alto + 8), f"{t:.1f} s", font=fuente("Semibold", 30), fill=rgb("grafito"))
    hoja.save(salida, quality=88)


def main():
    ap = argparse.ArgumentParser(description="Video de papel recortado 3D a partir de un guion JSON")
    ap.add_argument("guion")
    ap.add_argument("salida", nargs="?")
    ap.add_argument("--previa", help="segundos separados por coma: guarda PNG en vez de video")
    ap.add_argument("--dir-previa", default=None)
    ap.add_argument("--hoja", help="ruta .jpg de hoja de contacto (tras el render)")
    ap.add_argument("--tiempos", help="segundos para la hoja de contacto (por defecto 10 repartidos)")
    ap.add_argument("--crf", type=int, default=22)
    ap.add_argument("--preset", default="medium")
    a = ap.parse_args()
    guion = json.loads(Path(a.guion).read_text(encoding="utf-8"))
    t0 = time.time()
    video = construir(guion)
    print(f"Guion: {len(video.escenas)} escenas, {video.dur:.1f} s, {video.n} fotogramas (preparado en {time.time() - t0:.1f} s)")
    if a.previa:
        carpeta = Path(a.dir_previa or ".")
        carpeta.mkdir(parents=True, exist_ok=True)
        for t in [float(x) for x in a.previa.split(",")]:
            ruta = carpeta / f"previa_{t:05.2f}.png"
            video.fotograma(t).save(ruta)
            print("  ", ruta)
        return
    if not a.salida:
        ap.error("falta la ruta de salida .mp4")
    seg = renderizar(video, a.salida, crf=a.crf, preset=a.preset)
    mb = Path(a.salida).stat().st_size / 1e6
    print(f"Listo: {a.salida}  ({video.dur:.1f} s, {mb:.1f} MB, render {seg:.0f} s)")
    if a.hoja:
        if a.tiempos:
            tiempos = [float(x) for x in a.tiempos.split(",")]
        else:
            tiempos = [round(video.dur * (i + 0.5) / 10, 2) for i in range(10)]
        hoja_contacto(a.salida, a.hoja, tiempos)
        print("Hoja de contacto:", a.hoja)


if __name__ == "__main__":
    main()
