"""Mapas del deck v2 «afiche chicha». Uso: python3 mapas_chicha.py <carpeta de salida>"""
import sys, os
A = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f"{A}/../.."); REPO = os.path.abspath(f"{P}/../.."); SAL = sys.argv[1]
sys.path.insert(0, f"{REPO}/plantillas/mapas-sig")
import esri_imagen as ESRI, hacer_mapa as hm, numpy as np, matplotlib.pyplot as plt, matplotlib.patheffects as pe
from matplotlib import font_manager as fm
from matplotlib.patches import FancyArrowPatch, Rectangle, Polygon
from matplotlib.path import Path as MP
SH = fm.FontProperties(fname=f"{P}/material-de-apoyo/fuentes/shrikhand-400.ttf"); BA = fm.FontProperties(fname=f"{P}/material-de-apoyo/fuentes/barlow-700.ttf")
K, Y, F, L, T = "#0B0B0D", "#FFE500", "#FF2D92", "#B4FF1F", "#19E3CB"
def h(n, c=K): return [pe.withStroke(linewidth=n, foreground=c)]
# 1. zonas, a sangre
ext = (251075, 251835, 8049868, 8050295.5)
fig = plt.figure(figsize=(13.333, 7.5)); ax = fig.add_axes([0, 0, 1, 1]); img, e = ESRI.mosaico_utm(ext[0], ext[2], ext[1], ext[3], zoom=17, res=.3)
ax.imshow(np.clip(255 * (img / 255.) ** .85, 0, 255).astype("uint8"), extent=e, interpolation="lanczos")
def rot(t, x, y, c, px=None, s=30):
    if px: ax.annotate("", xy=px, xytext=(x, y), arrowprops=dict(arrowstyle="-|>", mutation_scale=26, color=c, lw=4, shrinkA=s * (1.3 if "\n" in t else .8), shrinkB=0, path_effects=h(8)), zorder=8)
    ax.text(x, y, t, ha="center", va="center", color=c, fontproperties=SH, fontsize=s, path_effects=h(8), zorder=9, linespacing=.92)
rot("Océano Pacífico", 251215, 8050035, "white", s=26); rot("Laguna", 251466, 8050205, Y, (251493, 8050118), 38); rot("Cauce", 251345, 8050085, T, (251437, 8050104), 38)
rot("Playa", 251452, 8049965, L, s=38); rot("Río arriba\ndel puente", 251740, 8050130, F, (251580, 8050088), 38)
rot("Puente de autos", 251690, 8050222, "white", (251570, 8050222), 20); rot("Puente del tren", 251700, 8049985, "white", (251592, 8050030), 20)
for x, y, n, dx, dy in ((251456, 8050085, "E-1", -2, -17), (251536, 8050066, "E-2", 4, -17)): ax.plot(x, y, "^", ms=21, color=F, mec="white", mew=2.5, zorder=10); rot(n, x + dx, y + dy, "white", s=21)
for k in range(2): ax.add_patch(Rectangle((251708 + k * 50, 8049893), 50, 5, fc="white" if k else K, ec="white", lw=1.5, zorder=9))
for v in (0, 50, 100): ax.text(251708 + v, 8049901, f"{v}" + (" m" if v == 100 else ""), color="white", fontproperties=BA, fontsize=17, ha="center", va="bottom", path_effects=h(4))
ax.add_patch(Polygon([(251664, 8049921), (251655, 8049893), (251664, 8049900), (251673, 8049893)], fc="white", ec=K, zorder=9)); ax.text(251664, 8049884, "N", color="white", fontproperties=BA, fontsize=20, ha="center", va="center", path_effects=h(4))
ax.set_xlim(ext[0], ext[1]); ax.set_ylim(ext[2], ext[3]); ax.axis("off"); fig.savefig(f"{SAL}/mapa_zonas_chicha.jpg", dpi=170, pil_kwargs=dict(quality=90)); plt.close(fig)
# 2. ruta del rayador (coordenadas referenciales de la v1), fondo transparente
pa = hm.cargar_paises(); fig = plt.figure(figsize=(5, 5.65)); ax = fig.add_axes([0, 0, 1, 1])
pa.plot(ax=ax, color="#2B2B33", edgecolor="#0B0B0D", lw=1.2)
pa[pa.apply(lambda r: any(str(v) in ("Peru", "PER", "Perú") for v in r.drop("geometry")), axis=1)].plot(ax=ax, color=F, edgecolor=K, lw=1.5)
pts = [(-71.9, -11.9), (-72.75, -16.65), (-71.85, -17.12)]; q = dict(arrowstyle="-|>", mutation_scale=28, lw=5, color=Y, zorder=5)
ax.add_patch(FancyArrowPatch(pts[0], pts[1], connectionstyle="arc3,rad=.18", shrinkA=8, shrinkB=8, **q)); ax.add_patch(FancyArrowPatch(pts[1], pts[2], connectionstyle="arc3,rad=.15", shrinkA=5, shrinkB=5, **q))
ax.add_patch(FancyArrowPatch(path=MP([(-71.8, -17.2), (-71.45, -17.95), (-70.62, -18.15), (-70.5, -18.9), (-70.42, -19.5), (-70.38, -20.0), (-70.38, -20.5)], [1, 4, 4, 4, 4, 4, 4]), **q))
for (x, y), t, dx, dy, ha in ((pts[0], "Río Manu:\naquí se marcó", .4, 0, "left"), (pts[1], "Camaná", -.3, -.05, "right"), (pts[2], "Mejía", -.3, -.4, "right")):
    ax.plot(x, y, "o", ms=12, color=Y, mec=K, mew=2, zorder=6); ax.text(x + dx, y + dy, t, fontproperties=BA, color="white", fontsize=20, ha=ha, va="center", path_effects=h(4), zorder=7, linespacing=.95)
ax.plot(-71.34, -17.64, "o", ms=20, color=L, mec=K, mew=3, zorder=8); ax.text(-70.9, -17.5, "Ilo", fontproperties=SH, fontsize=36, color=L, va="center", path_effects=h(6), zorder=8)
for t, x, y in (("Perú", -74.6, -13.4), ("Bolivia", -68.3, -15.6), ("Chile", -69.3, -20.1)): ax.text(x, y, t, fontproperties=BA, fontsize=16, color="white", ha="center", alpha=.85)
ax.set_xlim(-76.3, -67.0); ax.set_ylim(-20.8, -10.7); ax.set_aspect(1 / .965); ax.axis("off"); fig.savefig(f"{SAL}/ruta_rayador_chicha.png", dpi=200, transparent=True)
