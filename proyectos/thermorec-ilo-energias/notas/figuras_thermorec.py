"""Figuras propias para THERMOREC-ILO U2, redibujadas con los datos del informe (Tablas 2-4) en la paleta «Grafito y bosque».
Uso: python3 -I figuras_thermorec.py <carpeta_salida>"""
import sys, os
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.colors import LinearSegmentedColormap
OUT = sys.argv[1]; VE, AZ = (float(sys.argv[2]), float(sys.argv[3])) if len(sys.argv) > 3 else (26, -150); os.makedirs(OUT, exist_ok=True)
for f in fm.findSystemFonts():
    if "SourceSans3" in f: fm.fontManager.addfont(f)
plt.rcParams.update({"font.family": "Source Sans 3", "font.size": 15, "mathtext.fontset": "stix",
                     "axes.edgecolor": "#5A5A5A", "axes.labelcolor": "#222222", "xtick.color": "#222222", "ytick.color": "#222222",
                     "axes.spines.top": False, "axes.spines.right": False, "savefig.dpi": 200})
BOSQUE, PIZ, SEC, LIN, PAPEL = "#2F5D46", "#4A4F55", "#5A5A5A", "#C9CCC4", "#F5F4F0"
T = np.arange(40, 130, 10)
SIN = np.array([0.54, 0.69, 0.86, 1.03, 1.17, 1.36, 1.50, 1.69, 1.85])
CON = np.array([0.65, 0.84, 1.04, 1.28, 1.44, 1.65, 1.86, 2.08, 2.20])

# 1. Voltaje vs temperatura de plancha (Figura 3 del informe, redibujada)
fig, ax = plt.subplots(figsize=(9.6, 5.6)); fig.patch.set_facecolor(PAPEL); ax.set_facecolor(PAPEL)
tt = np.linspace(35, 140, 50)
ax.plot(tt, 0.01621 * tt - 0.113, ls=":", color=SEC, lw=1.6, label="Unidad 1, sin hielo (ajuste)")
ax.plot(tt, 0.01642 * tt - 0.126, color=PIZ, lw=1.8); ax.plot(tt, 0.01988 * tt - 0.142, color=BOSQUE, lw=1.8)
ax.plot(T, SIN, "o", ms=9, mfc="white", mec=PIZ, mew=2.2, label="Sin hielo (medido)")
ax.plot(T, CON, "s", ms=9, color=BOSQUE, label="Con hielo en gel (medido)")
ax.axhline(2.0, color="#222222", lw=1.2, ls="--"); ax.text(84, 2.04, "2 V: mínimo del MT3608", fontsize=14, color="#222222")
ax.axvline(138, color=SEC, lw=1.2); ax.text(136.5, 0.5, "138 °C\nlímite de diseño", ha="right", fontsize=13, color=SEC)
ax.plot([100], [1.86], marker="*", ms=22, color=BOSQUE, mec="#1E1E1E"); ax.annotate("Ventilador arranca\ncon hielo (100 °C)", (100, 1.86), (72, 2.18), fontsize=13, color=BOSQUE,
                                                                                 arrowprops=dict(arrowstyle="-|>", color=BOSQUE, lw=1.4))
ax.plot([130], [2.01], marker="*", ms=22, color="white", mec=PIZ, mew=1.8); ax.annotate("Sin hielo\n(130 °C)", (130, 2.01), (128, 1.18), fontsize=13, color=PIZ,
                                                                                   arrowprops=dict(arrowstyle="-|>", color=PIZ, lw=1.4))
ax.text(112, 2.42, "19,9 mV/°C", color=BOSQUE, fontsize=15, fontweight="bold"); ax.text(122, 1.62, "16,4 mV/°C", color=PIZ, fontsize=15, fontweight="bold")
ax.set_xlim(35, 142); ax.set_ylim(0.3, 2.6); ax.set_xlabel("Temperatura de la plancha (°C)"); ax.set_ylabel("Voltaje en circuito abierto (V)")
ax.grid(color=LIN, lw=0.6); ax.legend(loc="lower right", bbox_to_anchor=(0.86, 0.0), frameon=False, fontsize=13)
from matplotlib.ticker import FuncFormatter
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: f"{v:.1f}".replace(".", ",")))
fig.tight_layout(); fig.savefig(f"{OUT}/voltaje.png", facecolor=PAPEL); plt.close(fig)

# 2. Superficie de potencia teórica (Figuras 11 y 13 del informe, redibujadas)
cm = LinearSegmentedColormap.from_list("bosque", ["#E9EDE6", "#7E9C83", "#2F5D46", "#16291F"])
fig = plt.figure(figsize=(10.5, 6.2)); fig.patch.set_facecolor(PAPEL); ax = fig.add_subplot(projection="3d"); ax.set_facecolor(PAPEL)
dT = np.linspace(0, 16, 60); N = np.linspace(1, 4, 40); DT, NN = np.meshgrid(dT, N)
P = NN * 0.05 ** 2 * DT ** 2 / (4 * 2) * 1000; V = NN * 0.05 * DT
ax.plot_surface(DT, NN, P, facecolors=cm(V / V.max()), rstride=1, cstride=1, linewidth=0, antialiased=True, alpha=0.95)
for n in (3, 4):
    d = 2 / (n * 0.05); ax.plot([d], [n], [n * 0.0025 * d ** 2 / 8 * 1000], "o", color="#1E1E1E", ms=6)
nn = np.linspace(2.6, 4, 30); dd = 2 / (nn * 0.05); ax.plot(dd, nn, nn * 0.0025 * dd ** 2 / 8 * 1000 + 6, color="#1E1E1E", lw=3.5, zorder=10, label="V = 2 V (mínimo del MT3608)")
dts = SIN / 0.15; dtc = CON / 0.15
ax.scatter(dts, np.full(9, 3), 3 * 0.0025 * dts ** 2 / 8 * 1000 + 2, color="white", edgecolor=PIZ, s=40, depthshade=False, label="Sin hielo, medido (N = 3)")
ax.scatter(dtc, np.full(9, 3), 3 * 0.0025 * dtc ** 2 / 8 * 1000 + 2, color=BOSQUE, marker="s", s=40, depthshade=False, label="Con hielo, medido (N = 3)")
ax.set_xlabel("ΔT efectiva entre caras (°C)", labelpad=10); ax.set_ylabel("Módulos en serie, N", labelpad=8); ax.set_zlabel("Potencia máx. (mW)", labelpad=8)
ax.set_yticks([1, 2, 3, 4]); ax.view_init(VE, AZ)
for a in (ax.xaxis, ax.yaxis, ax.zaxis): a.set_pane_color((0.96, 0.957, 0.94, 1)); a._axinfo["grid"]["color"] = LIN
ax.legend(loc="upper left", bbox_to_anchor=(0.0, 0.98), frameon=False, fontsize=16)
sm = plt.cm.ScalarMappable(cmap=cm, norm=plt.Normalize(0, V.max())); cb = fig.colorbar(sm, ax=ax, shrink=0.55, pad=0.08); cb.set_label("Voltaje en circuito abierto (V)")
fig.subplots_adjust(left=0, right=0.95, top=1, bottom=0.02); fig.savefig(f"{OUT}/superficie_3d.png", facecolor=PAPEL); plt.close(fig)

# 3. Ecuaciones en notación matemática real
EQ = {"seebeck": r"$V_{oc} = N\,\alpha\,\Delta T \;\;\Longrightarrow\;\; \Delta T = \dfrac{V_{oc}}{N\,\alpha}$",
      "pmax": r"$P_{max} = \dfrac{V_{oc}^{2}}{4\,R_{int}} = \dfrac{V_{oc}^{2}}{4\,N\,R_m}$",
      "calor": r"$Q = N\,K_m\,\Delta T$",
      "eta": r"$\eta = \dfrac{P_{max}}{Q}$",
      "carnot": r"$\eta_C = 1 - \dfrac{T_c}{T_h} = \dfrac{\Delta T}{T_h}$",
      "alfaef": r"$\alpha_{ef} = \dfrac{V_{oc}}{N\,\Delta T_{\mathrm{plancha–fría}}} = \dfrac{0{,}65}{3 \times 23{,}2} = 0{,}0093\ \mathrm{V/°C}$"}
for k, e in EQ.items():
    fig = plt.figure(figsize=(6, 1.3)); fig.patch.set_alpha(0)
    fig.text(0.5, 0.5, e, fontsize=34, ha="center", va="center", color="#1E1E1E")
    fig.savefig(f"{OUT}/eq_{k}.png", transparent=True, bbox_inches="tight", pad_inches=0.06); plt.close(fig)
print("ok")
