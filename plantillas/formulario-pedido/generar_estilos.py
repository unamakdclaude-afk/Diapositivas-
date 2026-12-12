"""Genera las vistas previas de los estilos del formulario (una diapositiva de ejemplo por estilo).
Uso: python3 generar_estilos.py <carpeta_fuentes_fontsource> <carpeta_salida>
Las fuentes se bajan con: npm pack @fontsource/<nombre> (poppins, lora, montserrat, merriweather, source-sans-3, oswald).
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

FONTS, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
FOTOS = os.path.join(REPO, "proyectos/prueba-monitoreo-agua/material-de-apoyo/fotos-wikimedia")
UNI = os.environ.get("UNI", "unam")  # unam | ucsg
if UNI == "ucsg":
    LOGO = Image.open(os.path.join(REPO, "conocimiento/referencias-de-estilo/logos/ucsg/logo_UCSG.png")).convert("RGBA")
    SELLO = Image.open(os.path.join(REPO, "conocimiento/referencias-de-estilo/logos/ucsg/logo_facultad_ciencias_salud.png")).convert("RGBA")
else:
    LOGO = Image.open(os.path.join(REPO, "conocimiento/referencias-de-estilo/logos/logo_UNAM.png")).convert("RGBA")
    SELLO = Image.open(os.path.join(REPO, "conocimiento/referencias-de-estilo/logos/sello_Ingenieria_Ambiental.png")).convert("RGBA")
W, H = 960, 540

def font(fam, w=700, size=30):
    if size <= 13:  # notas y créditos: fuente con todos los acentos (š, ł, etc.)
        return ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", size - 1)
    f = os.path.join(FONTS, fam, "files", f"{fam}-latin-{w}-normal.woff")
    if not os.path.exists(f): f = os.path.join(FONTS, fam, "files", f"{fam}-latin-400-normal.woff")
    return ImageFont.truetype(f, size)

FOTO_MAP = {}
if UNI == "ucsg":  # contenido médico de ejemplo
    FOTO_MAP = {"sucia.jpg": "rm.jpg", "portada.jpg": "tc.jpg", "muestreo.jpg": "eco.jpg"}
    FOTOS_MED = os.environ.get("FOTOS_MED", os.path.join(REPO, "plantillas/formulario-pedido/fotos_medicina"))

def foto(name, w, h, focus=(0.5, 0.5)):
    ruta = os.path.join(FOTOS_MED, FOTO_MAP[name]) if name in FOTO_MAP else os.path.join(FOTOS, name)
    im = Image.open(ruta).convert("RGB"); sw, sh = im.size; r = w / h
    if sw / sh > r:
        nw = int(sh * r); x0 = int((sw - nw) * focus[0]); im = im.crop((x0, 0, x0 + nw, sh))
    else:
        nh = int(sw / r); y0 = int((sh - nh) * focus[1]); im = im.crop((0, y0, sw, y0 + nh))
    return im.resize((w, h), Image.LANCZOS)

def logos(img, y=8, h=58, white_bg=True, x=24):
    l = LOGO.copy(); l.thumbnail((200, h)); img.paste(l, (x, y), l)
    if SELLO is not None:
        s = SELLO.copy(); s.thumbnail((200, h)); img.paste(s, (W - 24 - s.width, y), s)
    else:  # UCSG: nombre al lado del emblema
        d = ImageDraw.Draw(img)
        d.text((x + l.width + 10, y + h / 2 - 18), "Universidad Católica de Santiago de Guayaquil", font=font("source-sans-3", 700, 15), fill="#8a1c2b")
        d.text((x + l.width + 10, y + h / 2 + 2), "Facultad de Ciencias de la Salud · Medicina", font=font("source-sans-3", 400, 14), fill="#555555")

def wrap(d, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    lines.append(cur); return lines

def texto(d, xy, text, f, fill, maxw, gap=1.15):
    x, y = xy
    for ln in wrap(d, text, f, maxw):
        d.text((x, y), ln, font=f, fill=fill); y += int(f.size * gap)
    return y

TITULO = "Los coliformes superan el ECA en dos de tres puntos"
LINEAS = ["P1  Puente: 20 NMP/100 mL · cumple", "P2  Desembocadura: 3 500 · no cumple", "P3  Playa: 2 400 · no cumple"]
CRED = {"sucia.jpg": "Silwal (2021), CC BY-SA 4.0", "portada.jpg": "Erfil (2012), CC BY-SA 4.0", "muestreo.jpg": "Cirosantilli2 (2019), CC BY-SA 4.0"}
if UNI == "ucsg":
    TITULO = "La hidrocefalia se confirma con imágenes"
    LINEAS = ["RM  Sagital T1: masa en la placa tectal", "TC  Ventrículos laterales dilatados", "LAB  Estudios complementarios"]
    CRED.update({"sucia.jpg": "Jto410 (2013), CC BY-SA 3.0", "portada.jpg": "Vendiš (2022), CC BY-SA 4.0", "muestreo.jpg": "NIOSH (2003), dominio público"})
    if os.environ.get("ECO_REAL"):
        LINEAS[2] = "ECO  Transfontanelar en lactantes"; CRED["muestreo.jpg"] = "Saddala (2007), CC BY-SA 3.0"
def nota(*fs): return "Nota. Datos de ejemplo. Fotografía: " + "; ".join(CRED[f] for f in fs) + "."

def base(bg):
    img = Image.new("RGB", (W, H), bg); return img, ImageDraw.Draw(img)

def clasico(nombre, bg, titulo_col, texto_col, acento, ftit, ftxt, header="blanco", foto_n="sucia.jpg", serif_tit=False):
    img, d = base(bg)
    if header == "blanco":
        d.rectangle([0, 0, W, 76], fill="#ffffff"); logos(img); d.line([0, 76, W, 76], fill="#c8d3dc", width=2)
    else:
        d.rectangle([0, 0, W, 76], fill=header); logos(img)
    ft = font(ftit, 700, 38); fx = font(ftxt, 400, 23); fb = font(ftxt, 700, 23); fn = font(ftxt, 400, 12)
    y = texto(d, (40, 100), TITULO, ft, titulo_col, 470)
    img.paste(foto(foto_n, 400, 380), (W - 440, 104))
    y += 30
    for ln in LINEAS:
        k, v = ln.split("  ", 1); d.text((40, y), k, font=fb, fill=acento); texto(d, (40 + max(52, int(d.textlength(k, font=fb)) + 12), y), v, fx, texto_col, 360); y += 64
    d.text((40, H - 40), nota(foto_n), font=fn, fill=texto_col)
    return img

def editorial():
    img, d = base("#ffffff")
    img.paste(foto("sucia.jpg", 440, H), (0, 0))
    logos(img, 14, 58, x=470) if SELLO is None else None
    if SELLO is not None:
        l = LOGO.copy(); l.thumbnail((200, 58)); s = SELLO.copy(); s.thumbnail((200, 58))
        img.paste(l, (470, 14), l); img.paste(s, (W - 24 - s.width, 14), s)
    ft = font("lora", 700, 38); fx = font("source-sans-3", 400, 21); fb = font("source-sans-3", 700, 21)
    y = texto(d, (470, 100), TITULO, ft, "#1a1a1a", 450, 1.1); y += 16
    for ln in LINEAS:
        k, v = ln.split("  ", 1); d.text((470, y), k, font=fb, fill="#b23a1e"); d.text((520, y), v, font=fx, fill="#333333"); y += 38
    d.text((470, H - 40), nota("sucia.jpg"), font=font("source-sans-3", 400, 12), fill="#555555")
    return img

def tecnico():
    img, d = base("#ffffff")
    d.rectangle([0, 0, W, 76], fill="#ffffff"); logos(img); d.line([0, 76, W, 76], fill="#222222", width=2)
    ft = font("montserrat", 700, 32); fx = font("montserrat", 400, 17); fn = font("montserrat", 400, 12)
    texto(d, (40, 88), TITULO, ft, "#111111", 880)
    for i, (n, ln) in enumerate(zip(["muestreo.jpg", "sucia.jpg", "portada.jpg"], LINEAS)):
        x = 40 + i * 300
        img.paste(foto(n, 280, 230), (x, 175))
        d.ellipse([x + 10, 185, x + 50, 225], fill="#e0603a"); d.text((x + 20, 191), str(i + 1), font=font("montserrat", 700, 22), fill="#ffffff")
        texto(d, (x, 418), ln.split("  ", 1)[1], fx, "#222222", 280)
    d.text((40, H - 34), nota("muestreo.jpg", "sucia.jpg", "portada.jpg"), font=fn, fill="#555555")
    return img

def banda(nombre, bg, banda_col, titulo_col, texto_col, acento, ftit, ftxt):
    img, d = base(bg)
    d.rectangle([0, 0, W, 76], fill="#ffffff"); logos(img)
    d.rectangle([0, 76, W, 150], fill=banda_col)
    ft = font(ftit, 700, 32); texto(d, (40, 94), TITULO, ft, titulo_col, 880)
    fx = font(ftxt, 400, 23); fb = font(ftxt, 700, 23)
    img.paste(foto("sucia.jpg", 400, 330), (W - 440, 170))
    y = 190
    for ln in LINEAS:
        k, v = ln.split("  ", 1); d.text((40, y), k, font=fb, fill=acento); texto(d, (40 + max(52, int(d.textlength(k, font=fb)) + 12), y), v, fx, texto_col, 360); y += 70
    d.text((40, H - 40), nota("sucia.jpg"), font=font(ftxt, 400, 12), fill=texto_col)
    return img

ESTILOS = [
    ("sobrio", lambda: clasico("sobrio", "#ffffff", "#1f3864", "#222222", "#1f3864", "poppins", "poppins")),
    ("oceano", lambda: clasico("oceano", "#f2f8fc", "#00578f", "#14202c", "#00578f", "montserrat", "montserrat", foto_n="portada.jpg")),
    ("noche", lambda: clasico("noche", "#0d1b2a", "#ffffff", "#dbe6f0", "#7fd1ff", "poppins", "poppins", header="#ffffff")),
    ("bosque", lambda: clasico("bosque", "#ffffff", "#1b5e20", "#222222", "#2e7d32", "source-sans-3", "source-sans-3", foto_n="portada.jpg")),
    ("tierra", lambda: clasico("tierra", "#faf7f2", "#5d4037", "#2b2420", "#8d6e63", "merriweather", "source-sans-3")),
    ("hueso", lambda: clasico("hueso", "#fffef7", "#0e4768", "#1e1e1e", "#0e4768", "poppins", "poppins")),
    ("editorial", editorial),
    ("granate", lambda: banda("granate", "#ffffff", "#8e1b2c", "#ffffff", "#222222", "#8e1b2c", "oswald", "source-sans-3")),
    ("tecnico", tecnico),
    ("lila", lambda: clasico("lila", "#f0eefc", "#3f3a8c", "#1f1d3a", "#5b52c7", "poppins", "poppins")),
    ("turquesa", lambda: banda("turquesa", "#ffffff", "#0f7c8c", "#ffffff", "#1d2b2e", "#0f7c8c", "montserrat", "montserrat")),
    ("industrial", lambda: banda("industrial", "#263238", "#f2b705", "#1a1a1a", "#eceff1", "#f2b705", "oswald", "source-sans-3")),
]

# ---------- temáticos nuevos (2026-12-12) ----------
import math, random

def motivo_curvas(d, col, x0=0, y0=0, w=W, h=H, n=9):
    """Curvas de nivel (cartografía)."""
    for k in range(n):
        cx, cy, r = x0 + w * 0.82, y0 + h * 0.85, 60 + k * 42
        d.arc([cx - r * 1.4, cy - r, cx + r * 1.4, cy + r], 180, 300, fill=col, width=2)

def motivo_cuadricula(d, col, paso=24, y0=76):
    for x in range(0, W, paso): d.line([x, y0, x, H], fill=col)
    for y in range(y0, H, paso): d.line([0, y, W, y], fill=col)

def motivo_olas_arena(d, col):
    for k in range(4):
        y = H - 22 - k * 9
        d.line([(x, y + 4 * math.sin(x / 40 + k)) for x in range(0, W, 6)], fill=col, width=2)

def tematico(fondo, tit, txt, acento, ftit, ftxt, foto_n="sucia.jpg", banda=None, banda_txt=None, motivo=None, mcol=None):
    img, d = base(fondo)
    if motivo == "cuadricula": motivo_cuadricula(d, mcol)
    d.rectangle([0, 0, W, 76], fill="#ffffff"); logos(img)
    if banda:
        d.rectangle([0, 76, W, 150], fill=banda)
        texto(d, (40, 94), TITULO, font(ftit, 700, 32), banda_txt, 880); y = 190; fy = 170; fh = 330
    else:
        d.line([0, 76, W, 76], fill="#c8d3dc", width=2)
        y = texto(d, (40, 100), TITULO, font(ftit, 700, 38), tit, 470) + 30; fy = 104; fh = 380
    if motivo == "curvas": motivo_curvas(d, mcol)
    if motivo == "olas": motivo_olas_arena(d, mcol)
    img.paste(foto(foto_n, 400, fh), (W - 440, fy))
    fx = font(ftxt, 400, 23); fb = font(ftxt, 700, 23)
    for ln in LINEAS:
        k, v = ln.split("  ", 1); d.text((40, y), k, font=fb, fill=acento); texto(d, (40 + max(52, int(d.textlength(k, font=fb)) + 12), y), v, fx, txt, 360); y += 64 if not banda else 70
    d.text((40, H - 40), nota(foto_n), font=font(ftxt, 400, 12), fill=txt)
    return img

ESTILOS += [
    ("desierto", lambda: tematico("#ffffff", "#7a5c2e", "#2b2418", "#b07d2b", "montserrat", "source-sans-3", banda="#d9c49a", banda_txt="#3e2f16", motivo="olas", mcol="#e6d6b3")),
    ("lomas", lambda: tematico("#eef2ef", "#3d5a47", "#1f2a23", "#5f7f6a", "nunito", "nunito", foto_n="portada.jpg")),
    ("aire", lambda: tematico("#eaf4fc", "#1565c0", "#1b2733", "#1e88e5", "nunito", "nunito", foto_n="portada.jpg")),
    ("solar", lambda: tematico("#ffffff", "#263238", "#263238", "#f9a825", "montserrat", "montserrat", banda="#f9a825", banda_txt="#1a1a1a")),
    ("reciclaje", lambda: tematico("#ffffff", "#2e3b2f", "#222222", "#7cb342", "nunito", "nunito", banda="#455a64", banda_txt="#ffffff")),
    ("laboratorio", lambda: tematico("#ffffff", "#283593", "#1c1f33", "#00acc1", "source-sans-3", "source-sans-3", foto_n="muestreo.jpg", motivo="cuadricula", mcol="#eef1fa")),
    ("cartografia", lambda: tematico("#f6f7f2", "#2f4f4f", "#1f2a2a", "#c0392b", "merriweather", "source-sans-3", foto_n="portada.jpg", motivo="curvas", mcol="#d7dccd")),
    ("glaciar", lambda: tematico("#f5fafd", "#1f3b4d", "#1a2a33", "#4a90a4", "montserrat", "montserrat", foto_n="portada.jpg", banda="#4a90a4", banda_txt="#ffffff")),
    ("agricola", lambda: tematico("#ffffff", "#556b2f", "#25291c", "#c9a227", "merriweather", "source-sans-3", foto_n="portada.jpg")),
    ("salud", lambda: tematico("#ffffff", "#212121", "#212121", "#c62828", "montserrat", "source-sans-3", banda="#eceff1", banda_txt="#b71c1c")),
]

# ---------- informales ----------
def pizarra():
    img, d = base("#2f4f3a")
    d.rectangle([0, 0, W, H], outline="#7a5230", width=14)
    d.rectangle([14, 14, W - 14, 84], fill="#2f4f3a"); d.rectangle([24, 18, 110 if SELLO is not None else 460, 78], fill="#f4f1e8")
    if SELLO is not None: d.rectangle([W - 96, 18, W - 24, 78], fill="#f4f1e8")
    logos(img, 21, 54)
    ft = font("caveat", 700, 50); fx = font("caveat", 400, 32)
    y = texto(d, (44, 96), TITULO, ft, "#f4f1e8", 480, 1.0) + 16
    for ln in LINEAS:
        k, v = ln.split("  ", 1); fk = font("caveat", 700, 32); d.text((44, y), k, font=fk, fill="#ffd54f"); texto(d, (max(96, 58 + int(d.textlength(k, font=fk))), y), v, fx, "#f4f1e8", 380, 1.0); y += 70
    ph = foto("sucia.jpg", 380, 300); fr = Image.new("RGB", (396, 316), "#f4f1e8"); fr.paste(ph, (8, 8)); img.paste(fr, (W - 440, 120))
    d.text((44, H - 46), nota("sucia.jpg"), font=font("nunito", 400, 12), fill="#cfd8cc")
    return img

def cuaderno():
    img, d = base("#ffffff")
    for y in range(110, H, 34): d.line([0, y, W, y], fill="#cfe0f5")
    d.line([70, 76, 70, H], fill="#f08a8a", width=2)
    d.rectangle([0, 0, W, 76], fill="#ffffff"); logos(img)
    ft = font("patrick-hand", 400, 46); fx = font("patrick-hand", 400, 28)
    y = texto(d, (88, 92), TITULO, ft, "#1a3a8a", 440, 1.0) + 20
    for ln in LINEAS:
        k, v = ln.split("  ", 1); d.text((88, y), k, font=fx, fill="#c62828"); texto(d, (max(134, 100 + int(d.textlength(k, font=fx))), y), v, fx, "#222222", 340, 1.0); y += 68
    ph = foto("muestreo.jpg", 330, 300); fr = Image.new("RGB", (350, 360), "#ffffff"); fr.paste(ph, (10, 10))
    fr = fr.rotate(3, expand=True, fillcolor="#ffffff"); img.paste(fr, (W - 410, 110))
    d.rectangle([W - 300, 100, W - 220, 122], fill="#f6e58d")
    d.text((88, H - 36), nota("muestreo.jpg"), font=font("nunito", 400, 12), fill="#555555")
    return img

def pop():
    img, d = base("#ffd23f")
    d.rectangle([0, 0, W, 76], fill="#ffffff"); logos(img)
    ft = font("bebas-neue", 400, 64); fx = font("nunito", 700, 23)
    y = texto(d, (40, 92), TITULO.upper(), ft, "#111111", 470, 0.95) + 20
    for ln in LINEAS:
        k, v = ln.split("  ", 1); kw = int(d.textlength(k, font=fx)); d.rectangle([40, y + 2, 52 + kw, y + 30], fill="#111111"); d.text((46, y + 2), k, font=fx, fill="#ffd23f"); texto(d, (max(92, 64 + kw), y), v, fx, "#111111", 360); y += 64
    ph = foto("sucia.jpg", 390, 380); d.rectangle([W - 446, 110, W - 34, 502], fill="#111111"); img.paste(ph, (W - 440, 116))
    d.text((40, H - 34), nota("sucia.jpg"), font=font("nunito", 400, 12), fill="#333333")
    return img

def polaroid():
    img, d = base("#e9e1d3")
    d.rectangle([0, 0, W, 76], fill="#ffffff"); logos(img)
    ft = font("caveat", 700, 48); fx = font("nunito", 400, 20)
    texto(d, (40, 86), TITULO, ft, "#3b2f2a", 880, 1.0)
    for i, (n, ln, rot) in enumerate(zip(["muestreo.jpg", "sucia.jpg", "portada.jpg"], LINEAS, [-4, 2, -2])):
        ph = foto(n, 250, 200); fr = Image.new("RGB", (270, 290), "#ffffff"); fr.paste(ph, (10, 10))
        fd = ImageDraw.Draw(fr); texto(fd, (14, 218), ln.split("  ", 1)[1], font("caveat", 700, 24), "#333333", 245, 1.0)
        fr = fr.convert("RGBA").rotate(rot, expand=True, resample=Image.BICUBIC)
        img.paste(fr, (30 + i * 305, 175), fr)
    d.text((40, H - 30), nota("muestreo.jpg", "sucia.jpg", "portada.jpg"), font=font("nunito", 400, 12), fill="#4a3f38")
    return img

def smurf():
    img, d = base("#0b0f14")
    for y in range(80, H, 4): d.line([0, y, W, y], fill="#0e141b")
    d.rectangle([0, 0, W, 76], fill="#ffffff"); logos(img)
    ft = font("jetbrains-mono", 700, 32); fx = font("jetbrains-mono", 400, 19)
    d.text((40, 96), "> diagnostico --hidrocefalia" if UNI == "ucsg" else "> analisis --rio osmore", font=fx, fill="#39ff14")
    y = texto(d, (40, 128), TITULO, ft, "#4fc3f7", 470, 1.15) + 22
    for ln in LINEAS:
        k, v = ln.split("  ", 1); d.text((40, y), "[" + k + "]", font=font("jetbrains-mono", 700, 19), fill="#39ff14"); texto(d, (104, y), v, fx, "#d8f3ff", 360); y += 58
    ph = foto("sucia.jpg", 400, 360); d.rectangle([W - 444, 110, W - 36, 478], outline="#4fc3f7", width=3); img.paste(ph, (W - 440, 114))
    d.text((40, H - 34), nota("sucia.jpg"), font=font("jetbrains-mono", 400, 11), fill="#7fa7b8")
    return img

ESTILOS += [("pizarra", pizarra), ("cuaderno", cuaderno), ("pop", pop), ("polaroid", polaroid), ("smurf", smurf)]

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import disenos_extra
NUEVOS_UNAM, NUEVOS_UCSG = disenos_extra.instalar(globals())
if UNI == "ucsg":  # 10 diseños para Medicina: 5 formales + 5 informales
    todos = dict(ESTILOS + NUEVOS_UNAM + NUEVOS_UCSG)
    ESTILOS = ESTILOS + NUEVOS_UNAM + NUEVOS_UCSG  # mismos 50 diseños (+3 propios), solo cambian logo e imágenes
else:
    ESTILOS += NUEVOS_UNAM

import layouts_tematicos  # distribuciones variadas para los 21 temáticos
TEM = dict(layouts_tematicos.instalar(globals()))
ESTILOS = [(k, TEM.get(k, fn)) for k, fn in ESTILOS]

solo = set(sys.argv[3:])
for clave, fn in ESTILOS:
    if solo and clave not in solo: continue
    fn().save(os.path.join(OUT, f"estilo_{clave}.jpg"), quality=80)
    print("ok", clave)
