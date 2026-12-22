"""Mapa satelital de la desembocadura del Osmore (World Imagery de Esri, UTM 19S) y lámina UNAM.
Uso: python3 mapa_zonas_osmore.py <carpeta de salida>"""
import sys, os
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
sys.path.insert(0, f"{REPO}/plantillas/mapas-sig")
import lamina_unam as L, esri_imagen as ESRI, hacer_mapa as hm
import numpy as np, matplotlib.pyplot as plt, matplotlib.patheffects as pe
from matplotlib.patches import Rectangle, Polygon
SAL = sys.argv[1]; E1, E2 = (251456, 8050085), (251536, 8050066)
FUENTE = "Estaciones: GPS del grupo (WGS 84, UTM 19S). Imagen: " + ESRI.ATRIBUCION + "."

def base(ax, ext, tam, k=1.0):
    img, e = ESRI.mosaico_utm(ext[0], ext[2], ext[1], ext[3], zoom=17, res=.3)
    img = np.clip(255 * (img / 255.0) ** .8, 0, 255).astype("uint8")
    ax.imshow(img, extent=e, zorder=0, interpolation="lanczos")
    H = [pe.withStroke(linewidth=tam * .23, foreground="#14201b")]
    def rot(t, x, y, px=None, ha="center", **o):
        fs = o.pop("s", tam)
        if px: ax.annotate("", xy=px, xytext=(x, y), zorder=8, arrowprops=dict(arrowstyle="-", color="white", lw=tam * .11, shrinkA=fs * (1.35 if "\n" in t else .95), shrinkB=0, path_effects=[pe.withStroke(linewidth=tam * .2, foreground="#14201b")]))
        ax.text(x, y, t, ha=ha, va="center", color="white", fontsize=fs, path_effects=H, zorder=9, linespacing=.95, **o)
    rot("Océano\nPacífico", 251318, 8050130, style="italic")
    rot("Laguna", 251470, 8050186, (251493, 8050112), weight="bold")
    rot("Cauce", 251383, 8050048, (251434, 8050088), weight="bold")
    rot("Playa", 251462, 8049975, weight="bold")
    rot("Río arriba\ndel puente", 251672, 8050172, (251566, 8050092), weight="bold")
    rot("Puente\nvehicular", 251655, 8050245, (251566, 8050235), s=tam * .82)
    rot("Puente\nferroviario", 251675, 8049985, (251584, 8050040), s=tam * .82)
    for (x, y), n, dx, dy in ((E1, "E-1", -4, -24), (E2, "E-2", 20, -22)):
        ax.plot(x, y, "^", ms=tam * .85, color="#5B4B8A", mec="white", mew=tam * .1, zorder=10); rot(n, x + dx, y + dy, weight="bold")

# ---- 1. mapa grande para la diapositiva (9,05 x 6,4 in)
ext = (251240, 251840, 8049880, 8050304); T = 21
hm.registrar_fuente(); plt.rcParams["font.family"] = "Source Sans 3"
fig = plt.figure(figsize=(9.05, 6.4)); ax = fig.add_axes([0, 0, 1, 1]); base(ax, ext, T); ax.set_xlim(ext[0], ext[1]); ax.set_ylim(ext[2], ext[3]); ax.axis("off")
for k in range(2): ax.add_patch(Rectangle((251705 + k * 50, 8049897), 50, 6, fc="white" if k else "#1E1E1E", ec="white", lw=1.5, zorder=9))
for v in (0, 50, 100): ax.text(251705 + v, 8049909, f"{v}" + (" m" if v == 100 else ""), color="white", fontsize=15, ha="center", va="bottom", zorder=9, path_effects=[pe.withStroke(linewidth=3, foreground="#14201b")])
ax.add_patch(Polygon([(251808, 8050290), (251798, 8050262), (251808, 8050269), (251818, 8050262)], fc="white", ec="#14201b", zorder=9)); ax.text(251808, 8050248, "N", color="white", fontsize=19, weight="bold", ha="center", va="center", zorder=9, path_effects=[pe.withStroke(linewidth=3, foreground="#14201b")])
a = fig.add_axes([.012, .018, .2, .36]); deps = hm.departamentos(hm.cargar_distritos()).to_crs(32719)   # ubicación
deps.dissolve().plot(ax=a, color="#F5F4F0", edgecolor="#14201b", lw=.8); deps[deps.departamento == "MOQUEGUA"].plot(ax=a, color="#2F5D46")
a.plot(251500, 8050080, "o", ms=8, color="#5B4B8A", mec="white", mew=1.2, zorder=9); a.text(120000, 8130000, "Ilo", ha="right", fontsize=17, weight="bold", color="white", path_effects=[pe.withStroke(linewidth=3, foreground="#14201b")]); a.set_aspect("equal"); a.axis("off")
fig.savefig(f"{SAL}/mapa_zonas_osmore.png", dpi=200); plt.close(fig)

# ---- 2. lámina UNAM (anexo)
L.fuente_arial(); ext = (251200, 251880, 8049850, 8050340)
halo = dict(path_effects=[pe.withStroke(linewidth=4, foreground="black")])
L.lamina(f"{SAL}/lamina_01_zonas_osmore.png", ext, lambda ax: base(ax, ext, 11),
         leyenda=[("punto", dict(marker="^", facecolor="#5B4B8A", edgecolor="black", linewidth=.8), "Estación fija (E-1 y E-2)"), ("area", dict(fc="#8C8C8C", ec="black", lw=.4), "World Imagery (Esri)")],
         rotulo=dict(titulo="Zonas de conteo de aves en la desembocadura del río Osmore, Ilo", lamina="01", elaborado="Pinto, D.; Yañez, S.; Ccama, Y.; Huaraya, C.", docente="Milko Raúl Rivera Campano", curso="Gestión Ambiental", fecha="Diciembre de 2026", fuente=FUENTE),
         paso_grilla=100, escala_m=200, recuadro_ubicacion=(245000, 258000, 8044000, 8057000))
