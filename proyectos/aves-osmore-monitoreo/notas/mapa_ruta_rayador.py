"""Mapa: paradas del rayador negro marcado en el río Manu (Davenport et al., 2016) y ubicación de Ilo.
Coordenadas referenciales (WGS 84): Manu -71.9/-11.9 (tramo del río), Camaná y Mejía por sus localidades, Ilo del informe."""
import sys; sys.path.insert(0, "/home/user/Diapositivas-/plantillas/mapas-sig")
import hacer_mapa as hm, matplotlib.pyplot as plt, geopandas as gpd, matplotlib.patheffects as pe
from matplotlib.patches import FancyArrowPatch
hm.registrar_fuente(); plt.rcParams["font.family"] = "Source Sans 3"
pa = hm.cargar_paises(); fig, ax = plt.subplots(figsize=(5.0, 5.6)); ax.set_facecolor("#DDE5E1")
pa.plot(ax=ax, color="#E7E5DF", edgecolor="#8B8F8A", lw=.8)
col = "NAME" if "NAME" in pa.columns else pa.columns[0]
pa[pa.apply(lambda r: any(str(v) in ("Peru", "PER", "Perú") for v in r.drop("geometry")), axis=1)].plot(ax=ax, color="#FBFAF7", edgecolor="#5A5A5A", lw=1.2)
pts = [(-71.9, -11.9), (-72.75, -16.65), (-71.85, -17.12), (-70.33, -19.4)]
def fl(a, b, r): ax.add_patch(FancyArrowPatch(a, b, connectionstyle=f"arc3,rad={r}", arrowstyle="-|>", mutation_scale=22, lw=3, color="#1E1E1E", shrinkA=6, shrinkB=6, zorder=5))
fl(pts[0], pts[1], .18); fl(pts[1], pts[2], .15); 
from matplotlib.path import Path as MP
ax.add_patch(FancyArrowPatch(path=MP([(-71.8, -17.2), (-71.45, -17.95), (-70.62, -18.15), (-70.5, -18.9), (-70.42, -19.5), (-70.38, -20.0), (-70.38, -20.5)], [1, 4, 4, 4, 4, 4, 4]), arrowstyle="-|>", mutation_scale=22, lw=3, color="#1E1E1E", zorder=5))
H = [pe.withStroke(linewidth=4, foreground="white")]
for (x, y), t, dx, dy, ha in ((pts[0], "Río Manu:\naquí se marcó", .35, -.05, "left"), (pts[1], "Camaná", -.25, -.05, "right"), (pts[2], "Mejía", -.3, -.35, "right")):
    ax.plot(x, y, "o", ms=10, color="#1E1E1E", zorder=6); ax.text(x+dx, y+dy, t, fontsize=17 if "Manu" not in t else 16, ha=ha, va="center", path_effects=H, zorder=7, linespacing=.95)
ax.plot(-71.34, -17.64, "o", ms=15, color="#2F5D46", mec="white", mew=2, zorder=8); ax.text(-70.95, -17.62, "Ilo", fontsize=23, weight="bold", color="#2F5D46", va="center", path_effects=H, zorder=8)
for t, x, y in (("PERÚ", -74.4, -13.1), ("BOLIVIA", -68.0, -15.0), ("CHILE", -69.4, -20.2)): ax.text(x, y, t, fontsize=14, color="#5A5A5A", ha="center", path_effects=H)
ax.set_xlim(-76.3, -67.0); ax.set_ylim(-20.8, -10.7); ax.set_aspect(1/.965); ax.set_xlabel(""); ax.set_ylabel(""); ax.set_xticks([]); ax.set_yticks([])
for s in ax.spines.values(): s.set_visible(False)
fig.subplots_adjust(0, 0, 1, 1); fig.savefig(sys.argv[1], dpi=220, bbox_inches="tight", pad_inches=0)
