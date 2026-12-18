"""Lámina de mapa con rótulo UNAM, con maquetación de ArcGIS Pro (Daniel, 2026-12-17: «que sea creíble, ArcGIS Pro»).

Modelo de la universidad: conocimiento/referencias-de-estilo/modelo_mapa_rotulo_unam.jpg.
Lo que la hace parecer de ArcGIS Pro:
- letra Arial (Liberation Sans, de métricas iguales) en negro;
- doble marco (borde de página + marco del mapa);
- coordenadas UTM en los cuatro lados, con marcas hacia afuera;
- rosa de los vientos;
- barra de escala alternada en metros o kilómetros;
- leyenda en recuadro;
- fondo World Imagery de Esri (`esri_imagen.py`).

A la derecha van dos mapas de ubicación con un recuadro de la zona; abajo, el rótulo en tabla, como en el modelo.

Uso:
    import lamina_unam as L
    L.lamina(salida_png, extension=(x0, x1, y0, y1), dibujar=func_ax, leyenda=[...], rotulo={...},
             zona_xy=(x, y), departamento="MOQUEGUA", provincia="ILO")
Leyenda: tuplas (tipo, estilo, texto), con tipo ∈ {"punto", "linea", "area"}.
"""
import math
from pathlib import Path
import numpy as np
import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Rectangle, Polygon as MPoly
from matplotlib.lines import Line2D
import matplotlib.patheffects as pe
from PIL import Image
import hacer_mapa as hm

REPO = hm.REPO
LOGO = REPO / "conocimiento" / "referencias-de-estilo" / "logos" / "logo_UNAM.png"
NEGRO = "#000000"; GRIS = "#404040"
TIERRA = "#F2EFE9"; VECINO = "#E1DED6"; MAR = "#D6E2E6"; RESALTE = "#5E8F6E"; BORDE = "#6E6E6E"


def fuente_arial():
    for f in ("LiberationSans-Regular.ttf", "LiberationSans-Bold.ttf", "LiberationSans-Italic.ttf", "LiberationSans-BoldItalic.ttf"):
        p = Path("/usr/share/fonts/truetype/liberation") / f
        if p.exists():
            font_manager.fontManager.addfont(str(p))
    fam = "Liberation Sans" if any("Liberation Sans" in f.name for f in font_manager.fontManager.ttflist) else "DejaVu Sans"
    plt.rcParams.update({"font.family": fam, "font.size": 9, "text.color": NEGRO, "axes.edgecolor": NEGRO,
                         "figure.facecolor": "white", "savefig.facecolor": "white"})


fuente_arial()
HALO = [pe.withStroke(linewidth=2.6, foreground="black")]
HALO_B = [pe.withStroke(linewidth=2.6, foreground="white")]


def _miles(v):
    return f"{v:,.0f}".replace(",", " ")


def grilla_utm(ax, paso, x0, x1, y0, y1, tam=7.5):
    xs = np.arange(math.ceil(x0 / paso) * paso, x1, paso)
    ys = np.arange(math.ceil(y0 / paso) * paso, y1, paso)
    ax.set_xticks(xs); ax.set_yticks(ys)
    ax.set_xticklabels([_miles(v) for v in xs], fontsize=tam)
    ax.set_yticklabels([_miles(v) for v in ys], fontsize=tam, rotation=90, va="center")
    ax.tick_params(direction="out", top=True, right=True, labeltop=True, labelright=True, length=5, width=0.8, pad=1.5)
    for lab in ax.get_yticklabels():
        lab.set_rotation(90)
    for x in xs:  # cruces de la cuadrícula (como la «grilla de medidas» de ArcGIS)
        for y in ys:
            ax.plot([x - paso * 0.04, x + paso * 0.04], [y, y], color="white", lw=0.7, zorder=30)
            ax.plot([x, x], [y - paso * 0.04, y + paso * 0.04], color="white", lw=0.7, zorder=30)


def rosa_vientos(fig, cx, cy, r):
    """Rosa de los vientos de 4 puntas (estilo ArcGIS), en coordenadas de figura."""
    ax = fig.add_axes([cx - r, cy - r * 1.4, 2 * r, 2 * r * 1.4]); ax.set_xlim(-1.4, 1.4); ax.set_ylim(-1.4, 1.4)
    ax.set_aspect("equal"); ax.axis("off")
    for ang in (90, 0, 270, 180):
        a = math.radians(ang); l, w = 1.0, 0.22
        tip = (l * math.cos(a), l * math.sin(a))
        izq = (w * math.cos(a + math.pi / 2), w * math.sin(a + math.pi / 2))
        der = (w * math.cos(a - math.pi / 2), w * math.sin(a - math.pi / 2))
        ax.add_patch(MPoly([(0, 0), tip, izq], closed=True, fc=NEGRO, ec=NEGRO, lw=0.6))
        ax.add_patch(MPoly([(0, 0), tip, der], closed=True, fc="white", ec=NEGRO, lw=0.6))
    for t, (x, y) in {"N": (0, 1.22), "S": (0, -1.25), "E": (1.25, 0), "O": (-1.27, 0)}.items():
        ax.text(x, y, t, ha="center", va="center", fontsize=9 if t == "N" else 7, fontweight="bold")


def barra_escala(fig, x, y, ancho_fig, metros, tramos=4, alto=0.008):
    """Barra alternada blanco/negro con etiquetas; `metros` = longitud total representada."""
    km = metros >= 1000
    for k in range(tramos):
        fig.add_artist(Rectangle((x + k * ancho_fig / tramos, y), ancho_fig / tramos, alto, transform=fig.transFigure,
                                 fc=NEGRO if k % 2 == 0 else "white", ec=NEGRO, lw=0.6))
    for k in range(tramos + 1):
        v = metros * k / tramos
        fig.text(x + k * ancho_fig / tramos, y + alto + 0.004, f"{v / 1000:g}" if km else f"{v:g}", ha="center", va="bottom", fontsize=7)
    fig.text(x + ancho_fig + 0.006, y, "Kilómetros" if km else "Metros", fontsize=7, va="bottom")


def _ubicacion_peru(ax, departamento):
    paises = hm.cargar_paises().to_crs(32719)
    deps = hm.departamentos(hm.cargar_distritos()).to_crs(32719)
    peru = deps.dissolve(); x0, y0, x1, y1 = peru.total_bounds; pad = 150000
    ax.set_facecolor(MAR)
    paises.plot(ax=ax, color=VECINO, edgecolor="white", lw=0.4)
    deps.plot(ax=ax, color=TIERRA, edgecolor="#A8A59D", lw=0.3)
    deps[deps.departamento == departamento].plot(ax=ax, color=RESALTE, edgecolor=NEGRO, lw=0.6)
    for nombre, (lx, ly) in {"ECUADOR": (0.22, 0.93), "COLOMBIA": (0.62, 0.95), "BRASIL": (0.86, 0.60),
                             "BOLIVIA": (0.88, 0.27), "CHILE": (0.82, 0.04), "OCÉANO\nPACÍFICO": (0.13, 0.38)}.items():
        ax.text(lx, ly, nombre, transform=ax.transAxes, fontsize=6, color=GRIS, ha="center", va="center",
                style="italic" if "OCÉANO" in nombre else "normal")
    ax.text(0.47, 0.56, "PERÚ", transform=ax.transAxes, fontsize=8, fontweight="bold", ha="center")
    ax.set_xlim(x0 - pad, x1 + pad); ax.set_ylim(y0 - pad, y1 + pad)


def _ubicacion_departamento(ax, departamento, provincia, recuadro):
    nombre = departamento.lower().replace(" ", "_")
    d = gpd.read_file(Path(hm.DATOS_POR_DEFECTO) / "perugeopkg" / "geo" / f"dep_{nombre}.gpkg").to_crs(32719)
    prov = d.dissolve("provincia").reset_index()
    ax.set_facecolor(MAR)
    prov.plot(ax=ax, color=TIERRA, edgecolor=BORDE, lw=0.5)
    prov[prov.provincia == provincia].plot(ax=ax, color=RESALTE, edgecolor=NEGRO, lw=0.6)
    for _, r in prov.iterrows():
        p = r.geometry.representative_point()
        ax.text(p.x, p.y, r.provincia.title().replace("Sanchez", "Sánchez"), fontsize=6.5, ha="center", va="center",
                fontweight="bold", path_effects=HALO_B)
    if recuadro:
        rx0, rx1, ry0, ry1 = recuadro
        ax.add_patch(Rectangle((rx0, ry0), rx1 - rx0, ry1 - ry0, fill=False, ec=NEGRO, lw=1.2, zorder=6))
    x0, y0, x1, y1 = prov.total_bounds; px, py = (x1 - x0) * 0.06, (y1 - y0) * 0.06
    ax.set_xlim(x0 - px, x1 + px); ax.set_ylim(y0 - py, y1 + py)


def _marco(ax, lw=1.0):
    ax.set_xticks([]); ax.set_yticks([]); ax.set_xlabel(""); ax.set_ylabel(""); ax.set_aspect("equal")
    for s in ax.spines.values():
        s.set_edgecolor(NEGRO); s.set_linewidth(lw)


def lamina(salida, extension, dibujar, leyenda, rotulo, zona_xy=None, departamento="MOQUEGUA", provincia="ILO",
           paso_grilla=None, escala_m=None, recuadro_ubicacion=None, ancho=11.69, alto=8.27, dpi=300):
    """Lámina A4 horizontal (11,69 × 8,27 in)."""
    x0, x1, y0, y1 = extension
    fig = plt.figure(figsize=(ancho, alto))
    fig.add_artist(Rectangle((0.012, 0.016), 0.976, 0.968, transform=fig.transFigure, fill=False, ec=NEGRO, lw=1.6))
    # --- marco del mapa principal
    mx, my, mw, mh = 0.045, 0.262, 0.64, 0.675
    fig.add_artist(Rectangle((0.024, 0.235), 0.682, 0.737, transform=fig.transFigure, fill=False, ec=NEGRO, lw=0.9))
    ax = fig.add_axes([mx, my, mw, mh])
    dibujar(ax)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel(""); ax.set_ylabel("")
    paso = paso_grilla or 10 ** math.floor(math.log10((x1 - x0) / 4))
    grilla_utm(ax, paso, x0, x1, y0, y1)
    for s in ax.spines.values():
        s.set_edgecolor(NEGRO); s.set_linewidth(1.2)
    fig.canvas.draw()
    bb = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    denom = (x1 - x0) / (bb.width * 0.0254)
    denom = int(round(denom / 500) * 500) if denom < 20000 else int(round(denom / 5000) * 5000)
    # --- columna derecha
    cx0, cw = 0.716, 0.26
    fig.add_artist(Rectangle((cx0, 0.655), cw, 0.317, transform=fig.transFigure, fill=False, ec=NEGRO, lw=0.9))
    a1 = fig.add_axes([cx0 + 0.008, 0.662, cw - 0.016, 0.278]); _ubicacion_peru(a1, departamento); _marco(a1, 0.6)
    fig.text(cx0 + 0.012, 0.958, "MAPA DE UBICACIÓN NACIONAL", fontsize=7, fontweight="bold", va="top")
    fig.add_artist(Rectangle((cx0, 0.39), cw, 0.257, transform=fig.transFigure, fill=False, ec=NEGRO, lw=0.9))
    a2 = fig.add_axes([cx0 + 0.008, 0.397, cw - 0.016, 0.218])
    _ubicacion_departamento(a2, departamento, provincia, recuadro_ubicacion); _marco(a2, 0.6)
    fig.text(cx0 + 0.012, 0.633, f"MAPA DE UBICACIÓN REGIONAL – {departamento}", fontsize=7, fontweight="bold", va="top")
    # leyenda + norte + escala
    fig.add_artist(Rectangle((cx0, 0.235), cw, 0.147, transform=fig.transFigure, fill=False, ec=NEGRO, lw=0.9))
    fig.text(cx0 + 0.01, 0.372, "LEYENDA", fontsize=8.5, fontweight="bold", va="top")
    al = fig.add_axes([cx0 + 0.008, 0.29, cw * 0.62, 0.068]); al.set_xlim(0, 1); al.set_ylim(0, 1); al.axis("off")
    for i, (tipo, est, txt) in enumerate(leyenda[:4]):
        cy = 0.88 - i * 0.25
        if tipo == "punto":
            al.scatter([0.06], [cy], s=30, **est)
        elif tipo == "linea":
            al.add_line(Line2D([0.0, 0.12], [cy, cy], **est))
        else:
            al.add_patch(Rectangle((0.0, cy - 0.09), 0.12, 0.18, **est))
        al.text(0.17, cy, txt, fontsize=7.5, va="center")
    rosa_vientos(fig, cx0 + cw * 0.83, 0.322, 0.03)
    largo = escala_m or (10 ** math.floor(math.log10((x1 - x0) / 3)))
    barra_escala(fig, cx0 + 0.012, 0.248, mw * largo / (x1 - x0), largo)
    # --- rótulo
    _rotulo(fig, rotulo, f"1:{_miles(denom)}")
    Path(salida).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(salida, dpi=dpi)
    fig.savefig(str(salida).replace(".png", "_150dpi.png"), dpi=150)
    plt.close(fig)
    print("Guardado:", salida)


def _celda(fig, x, y, w, h, etiqueta, valor, tam=9, italica=True, centro=True):
    fig.add_artist(Rectangle((x, y), w, h, transform=fig.transFigure, fill=False, ec=NEGRO, lw=0.7))
    fig.text(x + 0.004, y + h - 0.006, etiqueta, fontsize=5.8, color=GRIS, va="top")
    fig.text(x + (w / 2 if centro else 0.006), y + h * 0.4, valor, fontsize=tam, style="italic" if italica else "normal",
             va="center", ha="center" if centro else "left")


def _rotulo(fig, r, escala):
    x, y, w, h = 0.024, 0.028, 0.952, 0.192
    fig.add_artist(Rectangle((x, y), w, h, transform=fig.transFigure, fill=False, ec=NEGRO, lw=1.1))
    lw_ = 0.09
    fig.add_artist(Rectangle((x, y), lw_, h, transform=fig.transFigure, fill=False, ec=NEGRO, lw=0.7))
    if LOGO.exists():
        la = fig.add_axes([x + 0.008, y + 0.02, lw_ - 0.016, h - 0.04]); la.imshow(Image.open(LOGO)); la.axis("off")
    cx = x + lw_; num_w = 0.085; cw = w - lw_ - num_w
    th = h * 0.30
    fig.add_artist(Rectangle((cx, y + h - th), cw, th, transform=fig.transFigure, fill=False, ec=NEGRO, lw=0.7))
    fig.text(cx + cw / 2, y + h - th / 2, r.get("titulo", "").upper(), fontsize=11, style="italic", fontweight="bold",
             ha="center", va="center")
    fh = (h - th) / 3; c1 = cw * 0.46; c2 = cw * 0.28; c3 = cw - c1 - c2
    _celda(fig, cx, y + 2 * fh, c1, fh, "Elaborado por:", r.get("elaborado", ""), tam=8)
    _celda(fig, cx + c1, y + 2 * fh, c2, fh, "Curso:", r.get("curso", ""))
    _celda(fig, cx + c1 + c2, y + 2 * fh, c3, fh, "Fecha:", r.get("fecha", ""))
    _celda(fig, cx, y + fh, c1, fh, "Docente:", r.get("docente", ""))
    _celda(fig, cx + c1, y + fh, c2, fh, "Escala:", escala)
    _celda(fig, cx + c1 + c2, y + fh, c3, fh, "Proyección:", r.get("proyeccion", "WGS 84 / UTM Zona 19S"))
    _celda(fig, cx, y, cw, fh, "Fuente:", r.get("fuente", ""), tam=6.3, italica=False, centro=False)
    nx = cx + cw
    fig.add_artist(Rectangle((nx, y), num_w, h, transform=fig.transFigure, fill=False, ec=NEGRO, lw=0.7))
    fig.text(nx + 0.004, y + h - 0.006, "Lámina:", fontsize=5.8, color=GRIS, va="top")
    fig.text(nx + num_w / 2, y + h * 0.45, r.get("lamina", "01"), fontsize=30, fontweight="bold", ha="center", va="center")
