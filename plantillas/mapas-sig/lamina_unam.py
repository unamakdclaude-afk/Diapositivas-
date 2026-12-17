"""Lámina de mapa con rótulo UNAM (modelo de la universidad, mejorado; Daniel, 2026-12-17).

Modelo original: conocimiento/referencias-de-estilo/modelo_mapa_rotulo_unam.jpg (mapa principal con grilla UTM en el
marco, dos mapas de ubicación a la derecha, leyenda y rótulo inferior con logo, título, elaborado por, docente,
curso, escala, proyección y número de lámina).
Mejoras: paleta «Grafito y bosque» (sin azul/amarillo/naranja saturados), Source Sans 3, coordenadas con espacio de
miles, ubicación en cadena (Perú → departamento → zona), norte y escala numérica + gráfica dentro de la leyenda,
fuente de datos y fecha dentro del rótulo.

Uso:
    import lamina_unam as L
    L.lamina(salida_png, extension=(x0, x1, y0, y1), dibujar=func_ax, leyenda=[...], rotulo={...},
             zona_xy=(x, y), departamento="MOQUEGUA", provincia="ILO")
`dibujar(ax)` pinta el mapa principal en UTM 19S (EPSG:32719) o el CRS indicado.
Leyenda: lista de tuplas (tipo, estilo, texto); tipo ∈ {"punto", "linea", "area", "rect"}.
"""
import math
from pathlib import Path
import numpy as np
import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, FancyArrow
from matplotlib.lines import Line2D
from PIL import Image
import hacer_mapa as hm

hm.registrar_fuente()
REPO = hm.REPO
LOGO = REPO / "conocimiento" / "referencias-de-estilo" / "logos" / "logo_UNAM.png"
PAPEL = "#FFFFFF"; GRIS = "#5A5A5A"; LINEA = "#4A4F55"; FINA = "#C9CCC4"
TIERRA = "#F1EEE6"; RESALTE = "#2F5D46"; MAR = "#DCE4E0"


def _miles(v):
    return f"{v:,.0f}".replace(",", " ")


def grilla_utm(ax, paso, x0, x1, y0, y1, tam=8.5):
    """Etiquetas de coordenadas UTM en los cuatro lados del marco, como en el modelo UNAM, y cruces en el mapa."""
    xs = np.arange(math.ceil(x0 / paso) * paso, x1, paso)
    ys = np.arange(math.ceil(y0 / paso) * paso, y1, paso)
    ax.set_xticks(xs); ax.set_yticks(ys)
    ax.set_xticklabels([_miles(v) for v in xs], fontsize=tam, color=GRIS)
    ax.set_yticklabels([_miles(v) for v in ys], fontsize=tam, color=GRIS, rotation=90, va="center")
    ax.tick_params(top=True, right=True, labeltop=True, labelright=True, length=4, width=0.6, color=LINEA, pad=2)
    for lab in ax.get_yticklabels(which="both"):
        lab.set_rotation(90)
    ax.grid(True, color="white", lw=0.5, alpha=0.55, zorder=30)


def _ubicacion_peru(ax, departamento):
    paises = hm.cargar_paises().to_crs(32719)
    dist = hm.cargar_distritos(); deps = hm.departamentos(dist).to_crs(32719)
    peru = deps.dissolve()
    x0, y0, x1, y1 = peru.total_bounds; pad = 120000
    ax.set_facecolor(MAR)
    paises.plot(ax=ax, color="#E4E1D9", edgecolor="white", lw=0.4)
    deps.plot(ax=ax, color=TIERRA, edgecolor="#B9B4A8", lw=0.35)
    deps[deps.departamento == departamento].plot(ax=ax, color=RESALTE, edgecolor=RESALTE, lw=0.6)
    for nombre, (lx, ly) in {"Ecuador": (0.20, 0.94), "Colombia": (0.62, 0.95), "Brasil": (0.86, 0.62),
                             "Bolivia": (0.88, 0.25), "Chile": (0.80, 0.04), "Océano\nPacífico": (0.12, 0.40)}.items():
        ax.text(lx, ly, nombre, transform=ax.transAxes, fontsize=8, color=GRIS, ha="center", va="center",
                style="italic" if "Océano" in nombre else "normal")
    ax.text(0.47, 0.55, "PERÚ", transform=ax.transAxes, fontsize=10, fontweight="bold", color=hm.GRAFITO, ha="center")
    ax.set_xlim(x0 - pad, x1 + pad); ax.set_ylim(y0 - pad, y1 + pad)


def _ubicacion_departamento(ax, departamento, provincia, zona_xy):
    nombre = departamento.lower().replace(" ", "_")
    d = gpd.read_file(Path(hm.DATOS_POR_DEFECTO) / "perugeopkg" / "geo" / f"dep_{nombre}.gpkg").to_crs(32719)
    prov = d.dissolve("provincia").reset_index()
    ax.set_facecolor(MAR)
    prov.plot(ax=ax, color=TIERRA, edgecolor="#9C978B", lw=0.6)
    prov[prov.provincia == provincia].plot(ax=ax, color=RESALTE, edgecolor=RESALTE, lw=0.6)
    for _, r in prov.iterrows():
        p = r.geometry.representative_point()
        ax.text(p.x, p.y, r.provincia.title(), fontsize=8.5, ha="center", va="center",
                color="white" if r.provincia == provincia else hm.GRAFITO, fontweight="bold")
    if zona_xy:
        ax.scatter([zona_xy[0]], [zona_xy[1]], s=28, facecolor="white", edgecolor=hm.GRAFITO, lw=1.2, zorder=5)
    ax.text(0.03, 0.97, departamento.title(), transform=ax.transAxes, fontsize=10, fontweight="bold", va="top", color=hm.GRAFITO)
    x0, y0, x1, y1 = prov.total_bounds; px, py = (x1 - x0) * 0.06, (y1 - y0) * 0.06
    ax.set_xlim(x0 - px, x1 + px); ax.set_ylim(y0 - py, y1 + py)


def _sin_ejes(ax):
    ax.set_xticks([]); ax.set_yticks([]); ax.set_aspect("equal"); ax.set_xlabel(""); ax.set_ylabel("")
    for s in ax.spines.values():
        s.set_edgecolor(LINEA); s.set_linewidth(0.8)


def _escala_redonda(n):
    base = [1000, 1250, 2000, 2500, 5000, 7500, 10000, 15000, 20000, 25000, 50000, 75000, 100000, 150000, 200000,
            250000, 500000, 750000, 1000000]
    return min(base, key=lambda b: abs(b - n))


def lamina(salida, extension, dibujar, leyenda, rotulo, zona_xy=None, departamento="MOQUEGUA", provincia="ILO",
           paso_grilla=None, ancho=11.0, alto=7.8, dpi=300, escala_km=None):
    x0, x1, y0, y1 = extension
    fig = plt.figure(figsize=(ancho, alto), facecolor=PAPEL)
    # marco exterior
    fig.add_artist(Rectangle((0.008, 0.01), 0.984, 0.98, transform=fig.transFigure, fill=False, ec=hm.GRAFITO, lw=1.4))
    # --- mapa principal (deja espacio para las etiquetas UTM)
    ax = fig.add_axes([0.045, 0.262, 0.625, 0.69])
    ax.set_facecolor(MAR)
    dibujar(ax)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel(""); ax.set_ylabel("")
    paso = paso_grilla or _escala_redonda((x1 - x0) / 5)
    grilla_utm(ax, paso, x0, x1, y0, y1)
    for s in ax.spines.values():
        s.set_edgecolor(hm.GRAFITO); s.set_linewidth(1.0)
    # escala numérica (aprox., a tamaño de impresión de la lámina)
    fig.canvas.draw()
    bb = ax.get_window_extent().transformed(fig.dpi_scale_trans.inverted())
    denom = _escala_redonda((x1 - x0) / (bb.width * 0.0254))
    # --- columna derecha: ubicación + leyenda
    a1 = fig.add_axes([0.70, 0.655, 0.285, 0.315]); _ubicacion_peru(a1, departamento); _sin_ejes(a1)
    a1.set_title("Ubicación nacional", fontsize=9.5, color=GRIS, loc="left", pad=3)
    a2 = fig.add_axes([0.70, 0.36, 0.285, 0.255]); _ubicacion_departamento(a2, departamento, provincia, zona_xy); _sin_ejes(a2)
    a2.set_title("Ubicación regional", fontsize=9.5, color=GRIS, loc="left", pad=3)
    al = fig.add_axes([0.70, 0.262, 0.285, 0.085]); al.set_xlim(0, 1); al.set_ylim(0, 1); al.axis("off")
    al.add_patch(Rectangle((0, 0), 1, 1, fill=False, ec=LINEA, lw=0.8))
    al.text(0.04, 0.86, "LEYENDA", fontsize=9.5, fontweight="bold", color=hm.GRAFITO, va="center")
    for i, (tipo, est, txt) in enumerate(leyenda[:4]):
        cx = 0.04 + (i // 2) * 0.52; cy = 0.56 - (i % 2) * 0.34
        if tipo == "punto":
            al.scatter([cx + 0.03], [cy], s=40, **est)
        elif tipo == "linea":
            al.add_line(Line2D([cx, cx + 0.07], [cy, cy], **est))
        else:
            al.add_patch(Rectangle((cx, cy - 0.09), 0.07, 0.18, **est))
        al.text(cx + 0.1, cy, txt, fontsize=8.5, va="center", color=hm.GRAFITO)
    # norte en el mapa (esquina sup. izq., sobre fondo blanco)
    ax.add_patch(Rectangle((0.015, 0.83), 0.06, 0.15, transform=ax.transAxes, fc="white", ec=LINEA, lw=0.6, zorder=40))
    ax.add_patch(FancyArrow(0.045, 0.85, 0, 0.08, width=0.008, head_width=0.03, head_length=0.04, transform=ax.transAxes,
                            length_includes_head=True, color=hm.GRAFITO, zorder=41))
    ax.text(0.045, 0.945, "N", transform=ax.transAxes, ha="center", va="bottom", fontsize=11, fontweight="bold", zorder=41)
    # escala gráfica (esquina inf. der., sobre fondo blanco)
    km = escala_km or _escala_redonda((x1 - x0) / 4) / 1000
    w = km * 1000 / (x1 - x0)
    ax.add_patch(Rectangle((0.97 - w - 0.03, 0.02), w + 0.055, 0.085, transform=ax.transAxes, fc="white", ec=LINEA, lw=0.6, zorder=40))
    for k in range(4):
        ax.add_patch(Rectangle((0.97 - w + k * w / 4, 0.035), w / 4, 0.018, transform=ax.transAxes,
                               fc=hm.GRAFITO if k % 2 == 0 else "white", ec=hm.GRAFITO, lw=0.6, zorder=41))
    for k, v in ((0, "0"), (4, (f"{km:g} km" if km >= 1 else f"{km * 1000:g} m"))):
        ax.text(0.97 - w + k * w / 4 - (0.012 if k else 0), 0.06, v, transform=ax.transAxes, ha="center", va="bottom", fontsize=8.5, zorder=41)
    # --- rótulo
    _rotulo(fig, rotulo, f"1:{_miles(denom)} (impresa en A4 horizontal)")
    Path(salida).parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(salida, dpi=dpi, facecolor=PAPEL)
    fig.savefig(str(salida).replace(".png", "_150dpi.png"), dpi=150, facecolor=PAPEL)
    plt.close(fig)
    print("Guardado:", salida)


def _celda(fig, x, y, w, h, etiqueta, valor, tam=10.5, negrita=True, centro=False):
    fig.add_artist(Rectangle((x, y), w, h, transform=fig.transFigure, fill=False, ec=LINEA, lw=0.7))
    fig.text(x + 0.006, y + h - 0.008, etiqueta, fontsize=7.5, color=GRIS, va="top")
    fig.text(x + (w / 2 if centro else 0.006), y + h * 0.36, valor, fontsize=tam, fontweight="bold" if negrita else "normal",
             color=hm.GRAFITO, va="center", ha="center" if centro else "left")


def _rotulo(fig, r, escala):
    x, y, w, h = 0.02, 0.025, 0.96, 0.165
    fig.add_artist(Rectangle((x, y), w, h, transform=fig.transFigure, fill=False, ec=hm.GRAFITO, lw=1.2))
    # logo
    lw_ = 0.085
    fig.add_artist(Rectangle((x, y), lw_, h, transform=fig.transFigure, fill=False, ec=LINEA, lw=0.7))
    if LOGO.exists():
        la = fig.add_axes([x + 0.008, y + 0.02, lw_ - 0.016, h - 0.04]); la.imshow(Image.open(LOGO)); la.axis("off")
    cx = x + lw_; num_w = 0.085; cw = w - lw_ - num_w
    # fila 1: título (franja verde)
    th = h * 0.36
    fig.add_artist(Rectangle((cx, y + h - th), cw, th, transform=fig.transFigure, fc=RESALTE, ec=LINEA, lw=0.7))
    fig.text(cx + cw / 2, y + h - th / 2, r.get("titulo", "").upper(), fontsize=12.5, fontweight="bold", color="white",
             ha="center", va="center")
    # filas 2-3: datos
    fh = (h - th) / 2; c1 = cw * 0.40; c2 = cw * 0.30; c3 = cw - c1 - c2
    _celda(fig, cx, y + fh, c1, fh, "Elaborado por", r.get("elaborado", ""), tam=9.5)
    _celda(fig, cx + c1, y + fh, c2, fh, "Curso", r.get("curso", ""))
    _celda(fig, cx + c1 + c2, y + fh, c3, fh, "Fecha", r.get("fecha", ""))
    _celda(fig, cx, y, c1, fh, "Docente", r.get("docente", ""), tam=9.5)
    _celda(fig, cx + c1, y, c2, fh, "Escala", escala, tam=9.5)
    _celda(fig, cx + c1 + c2, y, c3, fh, "Proyección", r.get("proyeccion", "WGS 84 / UTM zona 19 Sur (EPSG:32719)"), tam=8.5)
    # número de lámina
    nx = cx + cw
    fig.add_artist(Rectangle((nx, y), num_w, h, transform=fig.transFigure, fill=False, ec=LINEA, lw=0.7))
    fig.text(nx + 0.006, y + h - 0.008, "Lámina", fontsize=7.5, color=GRIS, va="top")
    fig.text(nx + num_w / 2, y + h * 0.42, r.get("lamina", "01"), fontsize=30, fontweight="bold", color=hm.GRAFITO,
             ha="center", va="center")
    if r.get("fuente"):
        fig.text(0.022, 0.196, "Fuente: " + r["fuente"], fontsize=7.5, color=GRIS, va="bottom", ha="left", wrap=True)
