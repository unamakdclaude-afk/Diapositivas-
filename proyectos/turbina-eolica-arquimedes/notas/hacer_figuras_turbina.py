"""Figuras propias del deck de la turbina (esquema del circuito en serie). Uso: python3 hacer_figuras_turbina.py <carpeta>"""
import sys
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "plantillas" / "mapas-sig"))
import hacer_mapa as hm
hm.registrar_fuente()
G, V, P = "#1E1E1E", "#2F5D46", "#4A4F55"
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
fig, ax = plt.subplots(figsize=(8, 4.2)); fig.patch.set_facecolor("#F5F4F0"); ax.set_facecolor("#F5F4F0")
lw = 2.6
def motor(x, y, t):
    ax.add_patch(Circle((x, y), 0.55, fc="white", ec=G, lw=lw, zorder=3)); ax.text(x, y, t, ha="center", va="center", fontsize=18, fontweight="bold")
    ax.text(x - 0.85, y + 0.45, "+", fontsize=18, color=V, fontweight="bold"); ax.text(x + 0.65, y + 0.45, "−", fontsize=18, color=V, fontweight="bold")
ax.plot([0.5, 9.5, 9.5, 0.5, 0.5], [3, 3, 0, 0, 3], color=G, lw=lw, zorder=1)
motor(2.6, 3, "M1"); motor(5.6, 3, "M2")
ax.plot([7.6, 7.6], [3, 2.2], color=G, lw=lw); ax.plot([7.6, 7.6], [0.8, 0], color=G, lw=lw)
ax.add_patch(Circle((7.6, 1.5), 0.6, fc="white", ec=V, lw=lw, zorder=3)); ax.text(7.6, 1.5, "V", ha="center", va="center", fontsize=20, fontweight="bold", color=V)
ax.add_patch(Rectangle((9.0, 1.0), 1.0, 1.0, fc="white", ec=G, lw=lw, zorder=3))
ax.add_patch(Polygon([(9.2, 1.75), (9.8, 1.75), (9.5, 1.25)], closed=True, fc=G, zorder=4)); ax.plot([9.2, 9.8], [1.2, 1.2], color=G, lw=2.5, zorder=4)
ax.text(10.15, 1.5, "LED\n(carga)", va="center", fontsize=14)
ax.text(7.6, 0.45, "multímetro", ha="center", fontsize=12, color=V)
ax.text(4.1, 3.75, "V total = V(M1) + V(M2)", ha="center", fontsize=17, fontweight="bold", color=G)
ax.text(4.1, -0.65, "Solo se suman si las dos polaridades van en el mismo sentido", ha="center", fontsize=13, color=P, style="italic")
ax.set_xlim(0, 11.4); ax.set_ylim(-1, 4.2); ax.set_aspect("equal"); ax.axis("off")
fig.savefig(out / "circuito_serie.png", dpi=220, bbox_inches="tight", facecolor="#F5F4F0")

# Escalera de potencias (escala logarítmica): del viento al LED, v = 5 m/s
fig, ax = plt.subplots(figsize=(8.6, 4.35)); fig.patch.set_facecolor("#F5F4F0"); ax.set_facecolor("#F5F4F0")
cats = ["Viento que llega\n(v = 5 m/s)", "Captado por el rotor\n(Cp = 0,25)", "Electricidad estimada\n(2 motores en serie)"]
vals = [7.63, 1.91, 0.004]
y = [2, 1, 0]
ax.barh(y, vals, color=[V, "#7E9C83", P], height=0.55, zorder=3)
for yi, v, lab in zip(y, vals, ["7,63 W", "1,91 W", "≈ 4 mW"]):
    ax.text(v * 1.25, yi, lab, va="center", fontsize=16, fontweight="bold", color=G)
ax.axvline(0.060, color="#5B4B8A", lw=2.5, ls=(0, (6, 4)), zorder=4)
ax.text(0.066, 2.55, "1 LED = 60 mW", color="#5B4B8A", fontsize=14, fontweight="bold")
ax.set_xscale("log"); ax.set_xlim(0.001, 40); ax.set_ylim(-0.6, 2.85)
ax.set_yticks(y); ax.set_yticklabels(cats, fontsize=13)
ax.set_xticks([0.001, 0.01, 0.1, 1, 10]); ax.set_xticklabels(["1 mW", "10 mW", "100 mW", "1 W", "10 W"], fontsize=12)
ax.grid(axis="x", color="#DDDDD6", zorder=0)
for sp in ("top", "right"): ax.spines[sp].set_visible(False)
ax.spines["left"].set_color("#B8C4BC"); ax.spines["bottom"].set_color("#B8C4BC")
ax.set_xlabel("Potencia (escala logarítmica)", fontsize=12, color=P)
fig.savefig(out / "escalera_potencias.png", dpi=220, bbox_inches="tight", facecolor="#F5F4F0")
