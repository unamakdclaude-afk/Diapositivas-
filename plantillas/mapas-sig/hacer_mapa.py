#!/usr/bin/env python3
"""Mapas SIG reales para diapositivas (paleta «Grafito y bosque», letra Source Sans 3).

Uso (desde la raíz del repo):
    pip install geopandas matplotlib
    python3 plantillas/mapas-sig/hacer_mapa.py descargar            # baja los datos (~40 MB) a ~/.cache/mapas-sig
    python3 plantillas/mapas-sig/hacer_mapa.py peru_anp      --salida <carpeta>
    python3 plantillas/mapas-sig/hacer_mapa.py moquegua_casos --salida <carpeta>
    python3 plantillas/mapas-sig/hacer_mapa.py rnsiipg       --salida <carpeta>
    python3 plantillas/mapas-sig/hacer_mapa.py todos         --salida <carpeta>

Cada mapa se guarda en PNG a 300 dpi (<nombre>.png) y a 150 dpi (<nombre>_150dpi.png).
Fuentes y licencias de cada capa: ver FUENTES (abajo) y el README.md de esta carpeta.
Para otro tema: copiar una de las funciones mapa_* y cambiar capas, extensión y puntos (ver README.md).
"""
import argparse
import csv
import io
import math
import os
import sys
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

import geopandas as gpd
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Patch, FancyArrow, Rectangle  # noqa: E402
import pandas as pd  # noqa: E402
from shapely.geometry import Point, box  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
DATOS_POR_DEFECTO = Path(os.environ.get("MAPAS_SIG_DATOS", Path.home() / ".cache" / "mapas-sig"))

# ---------------------------------------------------------------- fuentes de datos (fijadas a una versión)
PERUGEOPKG_COMMIT = "dde38f172e62292723a5567d413c3ced9f75f9d9"  # PaulESantos/perugeopkg, 2024-04-01
PERUGEOPKG_RAW = f"https://raw.githubusercontent.com/PaulESantos/perugeopkg/{PERUGEOPKG_COMMIT}/"
NATURAL_EARTH_RAW = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"
NE_ARCHIVOS = ["ne_10m_admin_0_countries.geojson"]

FUENTES = {
    "anp": "SERNANP, límites de ANP, ACR, ACP y zonas reservadas; copia en GeoPackage de "
           "github.com/PaulESantos/perugeopkg (commit dde38f1, 01-04-2024), licencia CC BY-SA 4.0",
    "limites": "INEI, límites distritales (vía perugeopkg, CC BY-SA 4.0)",
    "paises": "Natural Earth 1:10 m (dominio público)",
}

# ---------------------------------------------------------------- estilo «Grafito y bosque»
PAPEL = "#F5F4F0"
GRAFITO = "#1E1E1E"
PIZARRA = "#4A4F55"
SECUNDARIO = "#5A5A5A"
BOSQUE = "#2F5D46"      # ANP de administración nacional
VIOLETA = "#5B4B8A"     # ACR (regional)
SALVIA = "#7E9C83"      # ACP (privada)
MAR = "#DDE5E1"
TIERRA = "#FBFAF7"      # Perú
VECINOS = "#E7E5DF"     # países vecinos / departamentos de contexto
LINEA = "#C9CCC4"
COLOR_NIVEL = {"nacional": BOSQUE, "regional": VIOLETA, "privada": SALVIA}

UTM18S = "EPSG:32718"
UTM19S = "EPSG:32719"


def registrar_fuente():
    """Registra Source Sans 3 (conocimiento/tipografia/source-sans-3/) en matplotlib."""
    carpeta = REPO / "conocimiento" / "tipografia" / "source-sans-3"
    ttfs = sorted(carpeta.glob("*.ttf"))
    for ttf in ttfs:
        font_manager.fontManager.addfont(str(ttf))
    familia = "Source Sans 3" if ttfs else "DejaVu Sans"
    if not ttfs:
        print("AVISO: no se encontró Source Sans 3; se usa DejaVu Sans", file=sys.stderr)
    plt.rcParams.update({
        "font.family": familia, "font.size": 12, "text.color": GRAFITO,
        "axes.edgecolor": PIZARRA, "figure.facecolor": PAPEL, "savefig.facecolor": PAPEL,
    })


# ---------------------------------------------------------------- descarga
def _bajar(url, destino):
    destino = Path(destino)
    if destino.exists() and destino.stat().st_size > 0:
        return destino
    destino.parent.mkdir(parents=True, exist_ok=True)
    partes = urllib.parse.urlsplit(url)
    url = urllib.parse.urlunsplit(partes._replace(path=urllib.parse.quote(partes.path)))
    with urllib.request.urlopen(url, timeout=120) as r:
        datos = r.read()
    destino.write_bytes(datos)
    return destino


def descargar(datos=DATOS_POR_DEFECTO):
    """Baja las capas (no se guardan en el repo: pesan ~40 MB)."""
    datos = Path(datos)
    meta = _bajar(PERUGEOPKG_RAW + "metadata_anp.csv", datos / "perugeopkg" / "metadata_anp.csv")
    filas = list(csv.DictReader(io.open(meta, encoding="utf-8")))
    print(f"Bajando {len(filas)} ANP de perugeopkg ...")
    for i, f in enumerate(filas, 1):
        nombre = f["download_path"].rsplit("/", 1)[-1]
        _bajar(PERUGEOPKG_RAW + "anp/" + nombre, datos / "perugeopkg" / "anp" / nombre)
        if i % 50 == 0:
            print(f"  {i}/{len(filas)}")
    _bajar(PERUGEOPKG_RAW + "geo/nan_peru.gpkg", datos / "perugeopkg" / "geo" / "nan_peru.gpkg")
    for ne in NE_ARCHIVOS:
        _bajar(NATURAL_EARTH_RAW + ne, datos / "natural-earth" / ne)
    print("Datos listos en", datos)


# ---------------------------------------------------------------- carga de capas
def _nivel(prefijo):
    return {"acp": "privada", "acr": "regional"}.get(prefijo, "nacional")


def cargar_anp(datos=DATOS_POR_DEFECTO):
    """Todas las ANP en un GeoDataFrame con columnas: archivo, prefijo, nivel, nombre, zona_reservada, geometry."""
    carpeta = Path(datos) / "perugeopkg" / "anp"
    if not carpeta.exists():
        sys.exit(f"Faltan datos en {carpeta}. Ejecutar primero: hacer_mapa.py descargar")
    partes = []
    for f in sorted(carpeta.glob("*.gpkg")):
        g = gpd.read_file(f)
        prefijo = f.stem.split("_")[0]
        col = next((c for c in ("anp_nombre", "acr_nomb", "acp_nomb", "zr_nomb") if c in g.columns), None)
        nombre = g[col].dropna().iloc[0] if col and g[col].notna().any() else f.stem
        g = g[["geometry"]].copy()
        g["archivo"], g["prefijo"], g["nivel"], g["nombre"] = f.stem, prefijo, _nivel(prefijo), nombre
        g["zona_reservada"] = prefijo == "zr"
        partes.append(g)
    anp = gpd.GeoDataFrame(pd.concat(partes, ignore_index=True), crs="EPSG:4326")
    anp["geometry"] = anp.geometry.make_valid()
    return anp


def contar_anp(anp):
    """Cuenta áreas (no polígonos). Las 25 piezas de la RN Sistema de Islas, Islotes y Puntas Guaneras = 1 área."""
    archivos = anp.drop_duplicates("archivo").copy()
    es_rnsiipg = archivos.archivo.str.match(r"rn_(isla|islote|punta)_")
    archivos.loc[es_rnsiipg, "archivo"] = "rn_sistema_islas_islotes_puntas_guaneras"
    archivos = archivos.drop_duplicates("archivo")
    nac = archivos[archivos.nivel == "nacional"]
    return {
        "nacional": len(nac), "zonas_reservadas": int(nac.zona_reservada.sum()),
        "regional": int((archivos.nivel == "regional").sum()),
        "privada": int((archivos.nivel == "privada").sum()), "total": len(archivos),
    }


def cargar_distritos(datos=DATOS_POR_DEFECTO):
    return gpd.read_file(Path(datos) / "perugeopkg" / "geo" / "nan_peru.gpkg")


def departamentos(distritos):
    d = distritos[["departamento", "geometry"]].copy()
    d["geometry"] = d.geometry.make_valid().buffer(0)
    return d.dissolve("departamento").reset_index()


def cargar_paises(datos=DATOS_POR_DEFECTO):
    return gpd.read_file(Path(datos) / "natural-earth" / "ne_10m_admin_0_countries.geojson")[["NAME_ES", "ADM0_A3", "geometry"]]


# ---------------------------------------------------------------- elementos cartográficos
def escala_grafica(ax, x0, y0, largo_km, tramos=4, alto=None, color=PIZARRA, tam=12):
    """Escala gráfica en un mapa proyectado en metros; (x0, y0) = esquina inferior izquierda."""
    alto = alto or largo_km * 1000 * 0.04
    paso = largo_km * 1000 / tramos
    for i in range(tramos):
        ax.add_patch(Rectangle((x0 + i * paso, y0), paso, alto, facecolor=color if i % 2 == 0 else "white",
                               edgecolor=color, linewidth=0.8, zorder=20))
    for i in (0, tramos // 2, tramos):
        km = largo_km * i / tramos
        txt = f"{km:g}" + (" km" if i == tramos else "")
        ax.text(x0 + i * paso, y0 + alto * 1.6, txt, ha="center", va="bottom", fontsize=tam, color=color, zorder=20)


def flecha_norte(ax, x, y, largo, color=PIZARRA, tam=14):
    ax.add_patch(FancyArrow(x, y, 0, largo, width=largo * 0.08, head_width=largo * 0.32, head_length=largo * 0.42,
                            length_includes_head=True, color=color, zorder=20))
    ax.text(x, y + largo * 1.08, "N", ha="center", va="bottom", fontsize=tam, fontweight="bold", color=color, zorder=20)


def nota_fuente(fig, texto, tam=10, y=0.012):
    fig.text(0.02, y, texto, ha="left", va="bottom", fontsize=tam, color=SECUNDARIO, wrap=True)


def marco(ax, xmin, xmax, ymin, ymax):
    ax.set_xlim(xmin, xmax)
    ax.set_ylim(ymin, ymax)
    ax.set_aspect("equal")
    ax.set_facecolor(MAR)
    ax.set_xticks([])
    ax.set_yticks([])
    for s in ax.spines.values():
        s.set_edgecolor(PIZARRA)
        s.set_linewidth(0.8)


def dibujar_anp(ax, anp, crs, simplificar_m=0, borde=0.25):
    a = anp.to_crs(crs)
    if simplificar_m:
        a["geometry"] = a.geometry.simplify(simplificar_m)
    for nivel, z in (("nacional", 5), ("regional", 6), ("privada", 7)):
        sub = a[a.nivel == nivel]
        if sub.empty:
            continue
        col = COLOR_NIVEL[nivel]
        normal = sub[~sub.zona_reservada]
        normal.plot(ax=ax, facecolor=col, edgecolor=col, linewidth=borde, zorder=z)
        zr = sub[sub.zona_reservada]
        if not zr.empty:  # zonas reservadas: mismo verde, con trama
            zr.plot(ax=ax, facecolor=TIERRA, edgecolor=col, linewidth=borde, hatch="////", zorder=z)
    return a


def etiquetas_en_columna(ax, xy, textos, normal, separacion, desplazamiento, estilos=None):
    """Coloca etiquetas desplazadas en la dirección `normal` (p. ej. hacia el mar) y las separa a lo largo
    de la costa para que no se encimen; une cada etiqueta con su punto mediante una línea fina."""
    nx, ny = normal
    n = math.hypot(nx, ny)
    nx, ny = nx / n, ny / n
    ux, uy = -ny, nx  # dirección a lo largo de la costa
    s = [(x * ux + y * uy, i) for i, (x, y) in enumerate(xy)]
    s.sort()
    pos = [v for v, _ in s]
    for k in range(1, len(pos)):
        pos[k] = max(pos[k], pos[k - 1] + separacion)
    corr = (sum(v for v, _ in s) - sum(pos)) / len(pos)  # recentrar
    pos = [p + corr for p in pos]
    for k in range(1, len(pos)):
        pos[k] = max(pos[k], pos[k - 1] + separacion)
    for (s0, i), s1 in zip(s, pos):
        x, y = xy[i]
        lx = x + nx * desplazamiento + ux * (s1 - s0)
        ly = y + ny * desplazamiento + uy * (s1 - s0)
        est = dict(fontsize=12, color=PIZARRA)
        if estilos and estilos[i]:
            est.update(estilos[i])
        ax.plot([x, lx], [y, ly], color=LINEA if est.get("color") != BOSQUE else BOSQUE, lw=0.7, zorder=14)
        ha = "right" if nx < 0 else "left"
        ax.text(lx, ly, textos[i], ha=ha, va="center", zorder=21, **est)


def guardar(fig, salida, nombre):
    salida = Path(salida)
    salida.mkdir(parents=True, exist_ok=True)
    fig.savefig(salida / f"{nombre}.png", dpi=300)
    fig.savefig(salida / f"{nombre}_150dpi.png", dpi=150)
    plt.close(fig)
    print("Guardado:", salida / f"{nombre}.png", "y", f"{nombre}_150dpi.png")


def _proy(lon, lat, crs):
    p = gpd.GeoSeries([Point(lon, lat)], crs="EPSG:4326").to_crs(crs).iloc[0]
    return p.x, p.y


# ---------------------------------------------------------------- puntos verificados (lon, lat)
PUNTOS = {
    # Ilo (ciudad): Wikimedia Commons, Category:Ilo (Wikidata Q1000341); coincide con Natural Earth (-17.640, -71.340).
    "ilo": (-71.33055556, -17.64861111),
    # Desembocadura del río Osmore: Wikimedia Commons, Category:Osmore River (Wikidata Q9072019).
    "osmore": (-71.342582, -17.62225),
    # Moquegua (ciudad): Natural Earth populated places 1:10 m.
    "moquegua": (-70.939996, -17.189973),
    # Volcán Huaynaputina: Global Volcanism Program, Smithsonian (volcán 354030): 16.608 S, 70.85 W.
    "huaynaputina": (-70.85, -16.608),
}

# Códigos SERNANP de los 33 sitios de la RN Sistema de Islas, Islotes y Puntas Guaneras (campo anp_codi
# RN13.01 ... RN13.33 del servicio SERNANP peru_sernanp_0102, copiado en github.com/unimauro/observatorio-ambiental-peruano).
RNSIIPG_CODIGOS = {
    "isla_lobos_de_tierra": "1", "islas_lobos_de_afuera": "2", "islas_macabí": "3",
    "islas_guañape_norte_y_guañape_sur": "4–5", "isla_chao": "6", "islote_corcovado": "7", "isla_santa": "8",
    "punta_culebras": "9", "punta_colorado": "10", "punta_la_litera": "11", "islote_don_martín": "12",
    "punta_salinas_isla_huampanú_e_isla_mazorca": "13–15", "islote_grupo_de_pescadores": "16",
    "islas_cavinzas_e_islotes_palominos": "17–18", "islas_pachacamac": "19", "isla_asia": "20",
    "isla_chincha_norte_centro_y_sur": "21–23", "isla_ballestas_norte_centro_y_sur": "24–26",
    "punta_lomitas": "27", "punta_san_juan": "28", "punta_lomas": "29", "punta_atico": "30",
    "punta_la_chira": "31", "punta_hornillos": "32", "punta_coles": "33",
}


# ================================================================ MAPA 1: Perú con todas las ANP
def mapa_peru_anp(datos, salida):
    anp = cargar_anp(datos)
    n = contar_anp(anp)
    dist = cargar_distritos(datos)
    dep = departamentos(dist).to_crs(UTM18S)
    peru = dep.dissolve().geometry.iloc[0]
    paises = cargar_paises(datos)
    vecinos = paises[paises.ADM0_A3 != "PER"].clip(box(-90, -25, -60, 8)).to_crs(UTM18S)

    fig = plt.figure(figsize=(6.5, 6.5))
    ax = fig.add_axes([0.01, 0.085, 0.98, 0.905])
    xmin, ymin, xmax, ymax = dep.total_bounds
    alto = (ymax - ymin) * 1.04
    ancho = alto * 0.98 / 0.905  # mismo aspecto que los ejes
    x1 = xmax + 40e3
    marco(ax, x1 - ancho, x1, ymin - alto * 0.02, ymin - alto * 0.02 + alto)

    vecinos.plot(ax=ax, facecolor=VECINOS, edgecolor="white", linewidth=0.6, zorder=1)
    gpd.GeoSeries([peru], crs=UTM18S).plot(ax=ax, facecolor=TIERRA, edgecolor="none", zorder=2)
    dep.boundary.plot(ax=ax, color=LINEA, linewidth=0.45, zorder=3)
    dibujar_anp(ax, anp, UTM18S, simplificar_m=300, borde=0.35)
    gpd.GeoSeries([peru], crs=UTM18S).boundary.plot(ax=ax, color=PIZARRA, linewidth=0.8, zorder=9)

    # países y océano
    for nombre, lon, lat in (("ECUADOR", -78.6, -1.2), ("COLOMBIA", -72.4, -1.0), ("BRASIL", -69.6, -7.6),
                             ("BOLIVIA", -68.9, -14.6), ("CHILE", -69.6, -18.35)):
        x, y = _proy(lon, lat, UTM18S)
        ax.text(x, y, nombre, ha="center", va="center", fontsize=12, color=SECUNDARIO, zorder=12)
    x, y = _proy(-80.0, -8.4, UTM18S)
    ax.text(x, y, "Océano\nPacífico", ha="center", va="center", fontsize=13, style="italic", color=SECUNDARIO)

    # Ilo, para enlazar con el caso
    x, y = _proy(*PUNTOS["ilo"], UTM18S)
    ax.plot(x, y, "o", ms=6, mfc=GRAFITO, mec="white", mew=1.0, zorder=22)
    ax.text(x - 25e3, y - 8e3, "Ilo", ha="right", va="top", fontsize=13, fontweight="bold", color=GRAFITO, zorder=22)

    # leyenda (en el océano)
    manejos = [
        Patch(facecolor=BOSQUE, edgecolor=BOSQUE, label=f"Nacional (SERNANP): {n['nacional']}"),
        Patch(facecolor=TIERRA, edgecolor=BOSQUE, hatch="////", label=f"  de ellas, zonas reservadas: {n['zonas_reservadas']}"),
        Patch(facecolor=VIOLETA, edgecolor=VIOLETA, label=f"Regional (ACR): {n['regional']}"),
        Patch(facecolor=SALVIA, edgecolor=SALVIA, label=f"Privada (ACP): {n['privada']}"),
    ]
    ley = ax.legend(handles=manejos, loc="lower left", bbox_to_anchor=(0.015, 0.135), fontsize=12,
                    title=f"Áreas naturales protegidas: {n['total']}", title_fontsize=13, frameon=True,
                    facecolor=PAPEL, edgecolor=LINEA, framealpha=0.95, handlelength=1.6, borderpad=0.7,
                    labelspacing=0.45, alignment="left")
    ley.get_title().set_fontweight("bold")
    ley.set_zorder(30)

    x0, y0 = ax.get_xlim()[0], ax.get_ylim()[0]
    escala_grafica(ax, x0 + ancho * 0.04, y0 + alto * 0.05, 400, tramos=4, alto=14e3)
    flecha_norte(ax, x0 + ancho * 0.07, ax.get_ylim()[1] - alto * 0.17, alto * 0.07)

    nota_fuente(fig, "Fuente: SERNANP, límites de ANP (copia en GeoPackage de github.com/PaulESantos/perugeopkg, "
                     "versión del 01-04-2024, CC BY-SA 4.0); límites: INEI; países: Natural Earth. "
                     "UTM 18S, WGS 84. Elaboración propia.", tam=10)
    guardar(fig, salida, "mapa_peru_anp")
    return n


# ================================================================ MAPA 2: Moquegua y los casos de Ilo
def mapa_moquegua_casos(datos, salida):
    crs = UTM19S
    anp = cargar_anp(datos)
    dist = cargar_distritos(datos)
    dep = departamentos(dist).to_crs(crs)
    paises = cargar_paises(datos)
    vecinos = paises[paises.ADM0_A3 != "PER"].clip(box(-75, -22, -65, -12)).to_crs(crs)
    moq = dep[dep.departamento == "MOQUEGUA"]
    ilo_prov = dist[(dist.departamento == "MOQUEGUA") & (dist.provincia == "ILO")].to_crs(crs)

    fig = plt.figure(figsize=(6.5, 6.5))
    ax = fig.add_axes([0.01, 0.075, 0.98, 0.915])
    bx = moq.total_bounds
    cx, cy = (bx[0] + bx[2]) / 2, (bx[1] + bx[3]) / 2
    alto = (bx[3] - bx[1]) * 1.22
    ancho = alto * 0.98 / 0.915
    cx -= ancho * 0.06
    cy -= alto * 0.02
    marco(ax, cx - ancho / 2, cx + ancho / 2, cy - alto / 2, cy + alto / 2)

    vecinos.plot(ax=ax, facecolor=VECINOS, edgecolor="white", linewidth=0.8, zorder=1)
    dep.plot(ax=ax, facecolor=VECINOS, edgecolor="white", linewidth=1.0, zorder=2)
    moq.plot(ax=ax, facecolor=TIERRA, edgecolor="none", zorder=3)
    dibujar_anp(ax, anp, crs, simplificar_m=30, borde=0.4)
    moq.boundary.plot(ax=ax, color=GRAFITO, linewidth=1.3, zorder=9)

    def tx(lon, lat, texto, **kw):
        x, y = _proy(lon, lat, crs)
        est = dict(ha="center", va="center", fontsize=12, color=SECUNDARIO, zorder=12)
        est.update(kw)
        ax.text(x, y, texto, **est)

    tx(-70.80, -16.95, "MOQUEGUA", fontsize=15, fontweight="bold", color=GRAFITO)
    tx(-71.55, -16.20, "AREQUIPA")
    tx(-70.15, -16.15, "PUNO")
    tx(-70.30, -17.80, "TACNA")
    tx(-71.85, -17.55, "Océano\nPacífico", fontsize=13, style="italic")
    tx(-71.20, -16.30, "RN Salinas y\nAguada Blanca", fontsize=12, color=BOSQUE, ha="left")
    tx(-69.95, -17.38, "ACR Vilacota\nMaure", fontsize=12, color=VIOLETA)

    # ciudad de Moquegua
    x, y = _proy(*PUNTOS["moquegua"], crs)
    ax.plot(x, y, "s", ms=5, mfc=GRAFITO, mec="white", mew=0.8, zorder=22)
    ax.text(x + 5e3, y - 3e3, "Moquegua", ha="left", va="top", fontsize=12, color=GRAFITO, zorder=22)

    def numero(x, y, k, color, dx=0, dy=0, tam=20):
        ax.plot(x, y, "o", ms=8, mfc=color, mec="white", mew=1.2, zorder=23)
        ax.text(x + dx, y + dy, str(k), ha="center", va="center", fontsize=tam, fontweight="bold", color=color,
                zorder=24, bbox=dict(boxstyle="circle,pad=0.18", facecolor=PAPEL, edgecolor=color, linewidth=1.4))

    # 2: propuesta de ACR Huaynaputina–Pasto Grande (sin límites oficiales publicados → punto referencial)
    x, y = _proy(*PUNTOS["huaynaputina"], crs)
    ax.plot(x, y, "^", ms=9, mfc=PIZARRA, mec="white", mew=0.8, zorder=22)
    numero(x, y, 2, VIOLETA, dx=-17e3, dy=8e3)
    ax.text(x + 6e3, y - 4e3, "Volcán\nHuaynaputina", ha="left", va="top", fontsize=12, color=PIZARRA, zorder=22)

    # recuadro del detalle de Ilo
    dx0, dx1 = _proy(-71.47, -17.77, crs), _proy(-71.27, -17.575, crs)
    ax.add_patch(Rectangle((dx0[0], dx0[1]), dx1[0] - dx0[0], dx1[1] - dx0[1], fill=False, edgecolor=GRAFITO,
                           linewidth=1.0, zorder=25))

    # ---- detalle de Ilo (recuadro en el océano)
    axi = fig.add_axes([0.035, 0.105, 0.43, 0.40])
    marco(axi, dx0[0], dx1[0], dx0[1], dx1[1])
    for s in axi.spines.values():
        s.set_linewidth(1.2)
        s.set_edgecolor(GRAFITO)
    dep.plot(ax=axi, facecolor=TIERRA, edgecolor="none", zorder=1)
    ilo_prov.boundary.plot(ax=axi, color=LINEA, linewidth=0.6, zorder=2)
    dibujar_anp(axi, anp, crs, simplificar_m=0, borde=0.6)

    pc = anp[anp.archivo == "rn_punta_coles"].to_crs(crs).geometry.union_all()
    px, py = pc.representative_point().x, pc.representative_point().y
    axi.text(px - 2.2e3, py - 2.6e3, "1", ha="center", va="center", fontsize=22, fontweight="bold", color=BOSQUE,
             zorder=24, bbox=dict(boxstyle="circle,pad=0.18", facecolor=PAPEL, edgecolor=BOSQUE, linewidth=1.4))
    axi.text(px + 1.4e3, py - 3.4e3, "Punta Coles", ha="left", va="center", fontsize=12, color=BOSQUE, zorder=24)

    x, y = _proy(*PUNTOS["ilo"], crs)
    axi.plot(x, y, "o", ms=8, mfc=PIZARRA, mec="white", mew=1.2, zorder=23)
    axi.text(x + 3.4e3, y - 1.6e3, "3", ha="center", va="center", fontsize=22, fontweight="bold", color=PIZARRA,
             zorder=24, bbox=dict(boxstyle="circle,pad=0.18", facecolor=PAPEL, edgecolor=PIZARRA, linewidth=1.4))
    axi.text(x + 5.6e3, y - 1.6e3, "Ilo", ha="left", va="center", fontsize=13, fontweight="bold", color=GRAFITO, zorder=24)

    x, y = _proy(*PUNTOS["osmore"], crs)
    axi.plot(x, y, "o", ms=8, mfc=GRAFITO, mec="white", mew=1.2, zorder=23)
    axi.text(x - 2.6e3, y + 1.4e3, "4", ha="center", va="center", fontsize=22, fontweight="bold", color=GRAFITO,
             zorder=24, bbox=dict(boxstyle="circle,pad=0.18", facecolor=PAPEL, edgecolor=GRAFITO, linewidth=1.4))
    axi.text(x - 2.6e3, y + 3.6e3, "Desembocadura\ndel Osmore", ha="center", va="bottom", fontsize=12,
             color=GRAFITO, zorder=24)
    escala_grafica(axi, dx0[0] + 1.0e3, dx0[1] + 1.0e3, 5, tramos=2, alto=0.35e3, tam=12)
    ax.text(0.03, 0.515, "Detalle: Ilo", transform=ax.transAxes, fontsize=12, fontweight="bold", color=GRAFITO,
            zorder=30)

    # leyenda
    manejos = [
        Patch(facecolor=BOSQUE, edgecolor=BOSQUE, label="ANP nacional"),
        Patch(facecolor=VIOLETA, edgecolor=VIOLETA, label="ACR (regional)"),
        Patch(facecolor=SALVIA, edgecolor=SALVIA, label="ACP (privada)"),
        Line2D([], [], color=GRAFITO, lw=1.3, label="Límite de Moquegua"),
    ]
    ley = ax.legend(handles=manejos, loc="upper right", fontsize=12, frameon=True, facecolor=PAPEL,
                    edgecolor=LINEA, framealpha=0.95, borderpad=0.6, labelspacing=0.4)
    ley.set_zorder(30)
    x0, y0 = ax.get_xlim()[0], ax.get_ylim()[0]
    escala_grafica(ax, ax.get_xlim()[1] - ancho * 0.36, y0 + alto * 0.035, 50, tramos=2, alto=2.2e3)
    flecha_norte(ax, ax.get_xlim()[1] - ancho * 0.06, y0 + alto * 0.04, alto * 0.06)
    nota_fuente(fig, "Fuente: SERNANP (vía perugeopkg, 01-04-2024, CC BY-SA 4.0); INEI; Natural Earth; "
                     "puntos: Wikimedia Commons/Wikidata y Smithsonian GVP. 2 = ubicación referencial "
                     "(propuesta sin límites publicados). UTM 19S.", tam=10)
    guardar(fig, salida, "mapa_moquegua_casos")


# ================================================================ MAPA 3: los 33 sitios de la RNSIIPG
def mapa_rnsiipg(datos, salida):
    crs = UTM18S
    anp = cargar_anp(datos)
    r = anp[anp.archivo.str.match(r"rn_(isla|islote|punta)_")].copy()
    r["clave"] = r.archivo.str[3:]
    faltan = set(RNSIIPG_CODIGOS) - set(r.clave)
    if faltan:
        print("AVISO: sin polígono para", faltan, file=sys.stderr)
    r = r.to_crs(crs).dissolve("clave").reset_index()
    r["codigo"] = r.clave.map(RNSIIPG_CODIGOS)
    r["orden"] = r.codigo.str.split("–").str[0].astype(int)
    r = r.sort_values("orden").reset_index(drop=True)
    dist = cargar_distritos(datos)
    dep = departamentos(dist).to_crs(crs)
    peru = dep.dissolve().geometry.iloc[0]
    paises = cargar_paises(datos)
    vecinos = paises[paises.ADM0_A3 != "PER"].clip(box(-90, -25, -60, 8)).to_crs(crs)

    fig = plt.figure(figsize=(12, 6.75))
    ax = fig.add_axes([0.01, 0.075, 0.54, 0.915])
    xmin, ymin, xmax, ymax = r.total_bounds
    alto = (ymax - ymin) * 1.10
    ancho = alto * (0.54 * 12) / (0.915 * 6.75)
    cy = (ymin + ymax) / 2
    x1 = xmax + ancho * 0.30
    marco(ax, x1 - ancho, x1, cy - alto / 2, cy + alto / 2)
    vecinos.plot(ax=ax, facecolor=VECINOS, edgecolor="white", linewidth=0.6, zorder=1)
    gpd.GeoSeries([peru], crs=crs).plot(ax=ax, facecolor=TIERRA, edgecolor=PIZARRA, linewidth=0.7, zorder=2)
    dep.boundary.plot(ax=ax, color=LINEA, linewidth=0.4, zorder=3)
    r.plot(ax=ax, facecolor=BOSQUE, edgecolor=BOSQUE, linewidth=0.6, zorder=6)

    cent = [(g.centroid.x, g.centroid.y) for g in r.geometry]
    for (x, y), cod in zip(cent, r.codigo):
        es_coles = cod == "33"
        ax.plot(x, y, "o", ms=7 if es_coles else 4.5, mfc=BOSQUE, mec="white", mew=0.8, zorder=15)
    estilos = [dict(fontsize=15, fontweight="bold", color=BOSQUE) if c == "33" else None for c in r.codigo]
    sep = alto / (0.915 * 6.75) * 0.205  # ~0,2 in entre etiquetas
    etiquetas_en_columna(ax, cent, list(r.codigo), normal=(-0.83, -0.56), separacion=sep,
                         desplazamiento=ancho * 0.11, estilos=estilos)
    x, y = _proy(-79.2, -15.6, crs)
    ax.text(x, y, "Océano Pacífico", ha="center", va="center", fontsize=13, style="italic", color=SECUNDARIO)
    x, y = _proy(-73.2, -9.0, crs)
    ax.text(x, y, "PERÚ", ha="center", va="center", fontsize=15, fontweight="bold", color=PIZARRA, zorder=12)
    x0, y0 = ax.get_xlim()[0], ax.get_ylim()[0]
    escala_grafica(ax, x0 + ancho * 0.05, y0 + alto * 0.04, 200, tramos=2, alto=9e3)
    flecha_norte(ax, x0 + ancho * 0.08, ax.get_ylim()[1] - alto * 0.13, alto * 0.065)

    # lista al costado
    fig.text(0.585, 0.955, "Reserva Nacional Sistema de Islas, Islotes y Puntas Guaneras",
             fontsize=15, fontweight="bold", color=GRAFITO, va="top")
    fig.text(0.585, 0.905, "33 sitios en 25 sectores; cada uno con 2 millas de mar alrededor",
             fontsize=12, color=SECUNDARIO, va="top")
    filas = list(zip(r.codigo, r.clave))
    nombres = anp[anp.archivo.str.match(r"rn_(isla|islote|punta)_")].drop_duplicates("archivo")
    nombre_de = dict(zip(nombres.archivo.str[3:], nombres.nombre))
    mitad = math.ceil(len(filas) / 2)
    for k, (cod, clave) in enumerate(filas):
        col, fila = divmod(k, mitad)
        x = 0.585 + col * 0.21
        y = 0.845 - fila * 0.058
        es_coles = cod == "33"
        c = BOSQUE if es_coles else GRAFITO
        fig.text(x, y, cod, fontsize=12, fontweight="bold", color=BOSQUE if es_coles else PIZARRA, va="top")
        nombre = nombre_de.get(clave, clave)
        nombre = nombre.replace(", Isla Huampanú e Isla Mazorca", ",\nHuampanú y Mazorca")
        nombre = nombre.replace(" e Islotes Palominos", " y\nPalominos").replace(" Norte, Centro y Sur", " N., C. y S.")
        nombre = nombre.replace(" Norte y Guañape Sur", " N. y S.")
        fig.text(x + 0.042, y, nombre, fontsize=12, color=c, va="top", linespacing=1.0,
                 fontweight="bold" if es_coles else "normal")
    nota_fuente(fig, "Fuente: SERNANP, límites de la RNSIIPG (vía github.com/PaulESantos/perugeopkg, 01-04-2024, CC BY-SA 4.0); "
                     "numeración: códigos SERNANP RN13.01–RN13.33; límites: INEI; países: Natural Earth. UTM 18S. Elaboración propia.",
                tam=10)
    guardar(fig, salida, "mapa_rnsiipg")


MAPAS = {"peru_anp": mapa_peru_anp, "moquegua_casos": mapa_moquegua_casos, "rnsiipg": mapa_rnsiipg}


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("que", choices=["descargar", "todos", *MAPAS])
    p.add_argument("--datos", default=str(DATOS_POR_DEFECTO), help="carpeta de datos descargados")
    p.add_argument("--salida", default=".", help="carpeta donde guardar los PNG")
    a = p.parse_args()
    if a.que == "descargar":
        descargar(a.datos)
        return
    registrar_fuente()
    for nombre, fn in MAPAS.items():
        if a.que in ("todos", nombre):
            res = fn(a.datos, a.salida)
            if res:
                print("Conteo de áreas en los datos:", res)


if __name__ == "__main__":
    main()
