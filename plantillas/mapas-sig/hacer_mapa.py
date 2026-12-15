#!/usr/bin/env python3
"""Mapas SIG reales para diapositivas (paleta «Grafito y bosque», letra Source Sans 3).

Uso (desde la raíz del repo):
    pip install geopandas matplotlib
    python3 plantillas/mapas-sig/hacer_mapa.py descargar            # baja los datos (~45 MB) a ~/.cache/mapas-sig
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
from matplotlib.patches import ConnectionPatch, Patch, FancyArrow, Rectangle  # noqa: E402
import pandas as pd  # noqa: E402
from shapely.geometry import Point, box  # noqa: E402

REPO = Path(__file__).resolve().parents[2]
DATOS_POR_DEFECTO = Path(os.environ.get("MAPAS_SIG_DATOS", Path.home() / ".cache" / "mapas-sig"))

# ---------------------------------------------------------------- fuentes de datos (fijadas a una versión)
PERUGEOPKG_COMMIT = "dde38f172e62292723a5567d413c3ced9f75f9d9"  # PaulESantos/perugeopkg, 2024-04-01
PERUGEOPKG_RAW = f"https://raw.githubusercontent.com/PaulESantos/perugeopkg/{PERUGEOPKG_COMMIT}/"
NATURAL_EARTH_RAW = "https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/"
NE_ARCHIVOS = ["ne_10m_admin_0_countries.geojson"]
# Departamentos con límite completo (para mapas de detalle). Agregar aquí los que haga falta, en minúsculas y sin tildes
# tal como aparecen en metadata_peru_gpkg.csv de perugeopkg (p. ej. "la_libertad", "madre_de_dios").
DEPARTAMENTOS_DETALLE = ["moquegua", "tacna", "arequipa", "puno"]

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
    for d in DEPARTAMENTOS_DETALLE:  # límites completos (nan_peru está simplificado)
        _bajar(PERUGEOPKG_RAW + f"geo/dep_{d}.gpkg", datos / "perugeopkg" / "geo" / f"dep_{d}.gpkg")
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
    es_rnsiipg = archivos.archivo.str.match(r"rn_(islas?|islote|punta)_")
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


def cargar_departamentos_detalle(datos, nombres):
    """Departamentos con límite completo (archivos dep_<nombre>.gpkg de perugeopkg), disueltos a un polígono."""
    partes = [gpd.read_file(Path(datos) / "perugeopkg" / "geo" / f"dep_{n}.gpkg") for n in nombres]
    return departamentos(pd.concat(partes, ignore_index=True))


def departamentos(distritos):
    d = distritos[["departamento", "geometry"]].copy()
    d["geometry"] = d.geometry.make_valid().buffer(0)
    return d.dissolve("departamento").reset_index()


def cargar_paises(datos=DATOS_POR_DEFECTO):
    return gpd.read_file(Path(datos) / "natural-earth" / "ne_10m_admin_0_countries.geojson")[["NAME_ES", "ADM0_A3", "geometry"]]


# ---------------------------------------------------------------- elementos cartográficos
def escala_grafica(ax, x0, y0, largo_km, tramos=4, alto=None, color=PIZARRA, tam=12, etiqueta_media=True):
    """Escala gráfica en un mapa proyectado en metros; (x0, y0) = esquina inferior izquierda."""
    alto = alto or largo_km * 1000 * 0.04
    paso = largo_km * 1000 / tramos
    for i in range(tramos):
        ax.add_patch(Rectangle((x0 + i * paso, y0), paso, alto, facecolor=color if i % 2 == 0 else "white",
                               edgecolor=color, linewidth=0.8, zorder=20))
    for i in ((0, tramos // 2, tramos) if etiqueta_media else (0, tramos)):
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
        lw = borde * (2.5 if nivel == "privada" else 1)  # las ACP son pequeñas: borde más grueso para que se vean
        normal.plot(ax=ax, facecolor=col, edgecolor=col, linewidth=lw, zorder=z)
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
    for ax in fig.axes:  # geopandas pone «Easting [metre]» en los ejes proyectados
        ax.set_xlabel("")
        ax.set_ylabel("")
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
    # Volcán Huaynaputina: Global Volcanism Program, Smithsonian (volcán 354030): 16.608 S, 70.85 W. [SIN VERIFICAR: no se
    # pudo abrir la fuente en la sesión del 2026-12-15; revisar]. Es solo la marca referencial de la propuesta de ACR (n.º 2).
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
    ax = fig.add_axes([0.01, 0.115, 0.98, 0.875])
    xmin, ymin, xmax, ymax = dep.total_bounds
    alto = (ymax - ymin) * 1.05
    ancho = alto * 0.98 / 0.875  # mismo aspecto que los ejes
    x1 = xmax + 270e3  # espacio a la derecha para el nombre de Bolivia
    marco(ax, x1 - ancho, x1, ymin - alto * 0.035, ymin - alto * 0.035 + alto)

    vecinos.plot(ax=ax, facecolor=VECINOS, edgecolor="white", linewidth=0.6, zorder=1)
    gpd.GeoSeries([peru], crs=UTM18S).plot(ax=ax, facecolor=TIERRA, edgecolor="none", zorder=2)
    dep.boundary.plot(ax=ax, color=LINEA, linewidth=0.45, zorder=3)
    dibujar_anp(ax, anp, UTM18S, simplificar_m=300, borde=0.35)
    gpd.GeoSeries([peru], crs=UTM18S).boundary.plot(ax=ax, color=PIZARRA, linewidth=0.8, zorder=9)

    # países y océano
    for nombre, lon, lat in (("ECUADOR", -78.6, -1.2), ("COLOMBIA", -72.4, -1.0), ("BRASIL", -69.2, -7.6),
                             ("CHILE", -69.4, -18.45)):
        x, y = _proy(lon, lat, UTM18S)
        ax.text(x, y, nombre, ha="center", va="center", fontsize=12, color=SECUNDARIO, zorder=12)
    ax.text(ax.get_xlim()[1] - 15e3, _proy(-68, -13.4, UTM18S)[1], "BOLIVIA", ha="right", va="center", fontsize=12,
            color=SECUNDARIO, zorder=12)
    x, y = _proy(-80.6, -8.6, UTM18S)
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
                     "UTM 18S, WGS 84. Elaboración propia. Listado oficial SERNANP al 06-06-2025: 77 nacionales "
                     "(incl. 8 zonas reservadas), 34 ACR y 141 ACP = 252.", tam=10)
    guardar(fig, salida, "mapa_peru_anp")
    return n


# ================================================================ MAPA 2: Moquegua y los casos de Ilo
def mapa_moquegua_casos(datos, salida):
    crs = UTM19S
    anp = cargar_anp(datos)
    # límites detallados (nan_peru está simplificado: la costa de Ilo sale recta)
    det = cargar_departamentos_detalle(datos, ["moquegua", "tacna", "arequipa", "puno"]).to_crs(crs)
    paises = cargar_paises(datos)
    vecinos = paises[paises.ADM0_A3 != "PER"].clip(box(-75, -22, -65, -12)).to_crs(crs)
    moq = det[det.departamento == "MOQUEGUA"]

    fig = plt.figure(figsize=(6.5, 6.5))
    pos_ax = [0.01, 0.085, 0.98, 0.905]
    ax = fig.add_axes(pos_ax)
    alto = 300e3
    ancho = alto * (pos_ax[2] / pos_ax[3])
    cx, cy = _proy(-71.33, -17.03, crs)
    marco(ax, cx - ancho / 2, cx + ancho / 2, cy - alto / 2, cy + alto / 2)

    vecinos.plot(ax=ax, facecolor=VECINOS, edgecolor="white", linewidth=0.8, zorder=1)
    det.plot(ax=ax, facecolor=VECINOS, edgecolor="white", linewidth=1.2, zorder=2)
    moq.plot(ax=ax, facecolor=TIERRA, edgecolor="none", zorder=3)
    dibujar_anp(ax, anp, crs, simplificar_m=30, borde=0.4)
    moq.boundary.plot(ax=ax, color=GRAFITO, linewidth=1.3, zorder=9)

    def tx(eje, lon, lat, texto, **kw):
        x, y = _proy(lon, lat, crs)
        est = dict(ha="center", va="center", fontsize=12, color=SECUNDARIO, zorder=12)
        est.update(kw)
        eje.text(x, y, texto, **est)

    def burbuja(eje, x, y, k, color, tam=20):
        eje.text(x, y, str(k), ha="center", va="center", fontsize=tam, fontweight="bold", color=color, zorder=26,
                 bbox=dict(boxstyle="circle,pad=0.2", facecolor=PAPEL, edgecolor=color, linewidth=1.6))

    tx(ax, -70.72, -16.98, "MOQUEGUA", fontsize=15, fontweight="bold", color=GRAFITO)
    tx(ax, -72.15, -16.35, "AREQUIPA")
    tx(ax, -69.98, -16.78, "PUNO")
    tx(ax, -70.35, -17.95, "TACNA")
    tx(ax, -71.75, -15.86, "RN Salinas y Aguada Blanca", color=BOSQUE, fontweight="bold",
       bbox=dict(boxstyle="round,pad=0.15", facecolor=PAPEL, edgecolor="none", alpha=0.85))
    tx(ax, -70.02, -17.74, "ACR Vilacota\nMaure", color=VIOLETA, fontweight="bold")
    tx(ax, -72.45, -16.80, "Océano\nPacífico", fontsize=13, style="italic")

    x, y = _proy(*PUNTOS["moquegua"], crs)
    ax.plot(x, y, "s", ms=5.5, mfc=GRAFITO, mec="white", mew=0.8, zorder=22)
    ax.text(x + 4e3, y - 3e3, "Moquegua", ha="left", va="top", fontsize=12, color=GRAFITO, zorder=22)

    # 2: propuesta de ACR Huaynaputina–Pasto Grande (sin límites oficiales publicados → punto referencial)
    x, y = _proy(*PUNTOS["huaynaputina"], crs)
    ax.plot(x, y, "^", ms=10, mfc=PIZARRA, mec="white", mew=0.8, zorder=22)
    burbuja(ax, x - 15e3, y + 8e3, 2, VIOLETA)
    ax.text(x, y - 7e3, "Volcán Huaynaputina", ha="center", va="top", fontsize=12, color=PIZARRA, zorder=22)

    # recuadro del detalle de Ilo
    (dx0, dy0), (dx1, dy1) = _proy(-71.48, -17.80, crs), _proy(-71.25, -17.585, crs)
    ax.add_patch(Rectangle((dx0, dy0), dx1 - dx0, dy1 - dy0, fill=False, edgecolor=GRAFITO, linewidth=1.1, zorder=25))

    # ---- detalle de Ilo (en el océano, abajo a la izquierda)
    pos_in = [0.035, 0.11, 0.40, 0.40]
    axi = fig.add_axes(pos_in)
    w = dx1 - dx0
    h = w * (pos_in[3] / pos_in[2])
    mx, my = (dx0 + dx1) / 2, (dy0 + dy1) / 2
    marco(axi, mx - w / 2, mx + w / 2, my - h / 2, my + h / 2)
    for sp in axi.spines.values():
        sp.set_linewidth(1.3)
        sp.set_edgecolor(GRAFITO)
    det.plot(ax=axi, facecolor=TIERRA, edgecolor="none", zorder=1)
    dibujar_anp(axi, anp, crs, simplificar_m=0, borde=0.6)
    axi.set_xlim(mx - w / 2, mx + w / 2)
    axi.set_ylim(my - h / 2, my + h / 2)

    pc = anp[anp.archivo == "rn_punta_coles"].to_crs(crs).geometry.union_all()
    c = pc.centroid
    burbuja(axi, c.x - 6.5e3, c.y + 1.0e3, 1, BOSQUE, tam=22)
    axi.text(c.x - 6.5e3, c.y - 1.6e3, "Punta Coles", ha="center", va="top", fontsize=13, color=BOSQUE,
             fontweight="bold", zorder=24)

    x, y = _proy(*PUNTOS["ilo"], crs)
    axi.plot(x, y, "o", ms=9, mfc=PIZARRA, mec="white", mew=1.3, zorder=23)
    burbuja(axi, x + 3.3e3, y - 0.4e3, 3, PIZARRA, tam=22)
    axi.text(x + 3.3e3, y - 3.0e3, "Ilo", ha="center", va="top", fontsize=14, fontweight="bold", color=GRAFITO,
             zorder=24)

    x, y = _proy(*PUNTOS["osmore"], crs)
    axi.plot(x, y, "o", ms=9, mfc=GRAFITO, mec="white", mew=1.3, zorder=23)
    burbuja(axi, x - 5.0e3, y + 0.6e3, 4, GRAFITO, tam=22)
    axi.text(x - 2.0e3, y - 1.9e3, "Desembocadura\ndel río Osmore", ha="right", va="top", fontsize=12,
             color=GRAFITO, zorder=24)
    for (xa, ya), (xb, yb) in (((dx0, dy1), (1, 1)), ((dx0, dy0), (1, 0))):  # líneas recuadro → detalle
        fig.add_artist(ConnectionPatch(xyA=(xa, ya), coordsA=ax.transData, xyB=(xb, yb), coordsB=axi.transAxes,
                                       color=GRAFITO, linewidth=0.7, zorder=24))
    axi.text(0.97, 0.03, "Detalle: Ilo", transform=axi.transAxes, ha="right", va="bottom", fontsize=12,
             fontweight="bold", color=GRAFITO, zorder=30)
    ex0, ey0 = axi.get_xlim()[1] - 6.6e3, axi.get_ylim()[1] - 2.6e3
    escala_grafica(axi, ex0, ey0, 5, tramos=2, alto=0.35e3, tam=12, etiqueta_media=False)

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
    escala_grafica(ax, ax.get_xlim()[1] - ancho * 0.40, y0 + alto * 0.035, 50, tramos=2, alto=2.2e3)
    flecha_norte(ax, ax.get_xlim()[1] - ancho * 0.06, y0 + alto * 0.04, alto * 0.06)
    nota_fuente(fig, "Fuente: SERNANP (vía perugeopkg, 01-04-2024, CC BY-SA 4.0); límites: INEI; Natural Earth; "
                     "puntos: Wikimedia Commons/Wikidata y Smithsonian GVP. 2 = ubicación referencial "
                     "(propuesta sin límites publicados). UTM 19S.", tam=10)
    guardar(fig, salida, "mapa_moquegua_casos")


# ================================================================ MAPA 3: los 33 sitios de la RNSIIPG
def mapa_rnsiipg(datos, salida):
    crs = UTM18S
    anp = cargar_anp(datos)
    r = anp[anp.archivo.str.match(r"rn_(islas?|islote|punta)_")].copy()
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
    aspecto = (0.54 * 12) / (0.915 * 6.75)  # ancho/alto de los ejes en pulgadas
    ancho = max((xmax - xmin) * 1.75, (ymax - ymin) * 1.12 * aspecto)  # deja sitio a las etiquetas (oeste)
    alto = ancho / aspecto
    izq = xmin - ancho * 0.30
    cy = (ymin + ymax) / 2 - alto * 0.01
    marco(ax, izq, izq + ancho, cy - alto / 2, cy + alto / 2)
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
    ax.text(0.17, 0.20, "Océano\nPacífico", transform=ax.transAxes, ha="center", va="center", fontsize=13,
            style="italic", color=SECUNDARIO)
    x, y = _proy(-73.2, -9.0, crs)
    ax.text(x, y, "PERÚ", ha="center", va="center", fontsize=15, fontweight="bold", color=PIZARRA, zorder=12)
    x0, y0 = ax.get_xlim()[0], ax.get_ylim()[0]
    escala_grafica(ax, x0 + ancho * 0.05, y0 + alto * 0.04, 200, tramos=2, alto=9e3, etiqueta_media=False)
    flecha_norte(ax, x0 + ancho * 0.08, ax.get_ylim()[1] - alto * 0.13, alto * 0.065)

    # lista al costado (números del mapa → nombre del sitio)
    fig.text(0.585, 0.965, "Reserva Nacional Sistema de Islas,\nIslotes y Puntas Guaneras (RNSIIPG)",
             fontsize=15, fontweight="bold", color=GRAFITO, va="top", linespacing=1.05)
    fig.text(0.585, 0.865, "33 sitios (22 islas e islotes, 11 puntas) en 25 sectores",
             fontsize=12, color=SECUNDARIO, va="top")
    filas = list(zip(r.codigo, r.clave))
    nombres = anp[anp.archivo.str.match(r"rn_(islas?|islote|punta)_")].drop_duplicates("archivo")
    nombre_de = dict(zip(nombres.archivo.str[3:], nombres.nombre))
    cortos = {", Isla Huampanú e Isla Mazorca": ",\nI. Huampanú e I. Mazorca", " e Islotes Palominos": "\ne Islotes Palominos",
              " Norte, Centro y Sur": " N., C. y S.", " Norte y Guañape Sur": " N. y S."}
    mitad = math.ceil(len(filas) / 2)
    linea = 0.0305  # alto de una línea de 12 pt en fracción de figura (6,75 in)
    for col in (0, 1):
        x = 0.585 + col * 0.215
        y = 0.80
        for cod, clave in filas[col * mitad:(col + 1) * mitad]:
            es_coles = cod == "33"
            nombre = nombre_de.get(clave, clave)
            for k, v in cortos.items():
                nombre = nombre.replace(k, v)
            fig.text(x, y, cod, fontsize=12, fontweight="bold", color=BOSQUE if es_coles else PIZARRA, va="top")
            fig.text(x + 0.045, y, nombre, fontsize=12, color=BOSQUE if es_coles else GRAFITO, va="top",
                     linespacing=1.0, fontweight="bold" if es_coles else "normal")
            y -= linea * (nombre.count("\n") + 1) + 0.022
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
