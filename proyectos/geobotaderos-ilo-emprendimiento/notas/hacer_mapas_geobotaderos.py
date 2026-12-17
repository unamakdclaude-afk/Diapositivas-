"""Mapas SIG del deck GeoBotaderos Ilo (2026-12-17).

1. mapa_clientes_ilo: provincia de Ilo con sus 3 distritos (clientes municipales) sobre imagen Sentinel-2.
2. mapa_piloto_64: ciudad de Ilo con la zona piloto y acercamiento a las 64 observaciones de Survey123.

Datos:
- Imagen: Copernicus Sentinel-2 L2A, escena S2C_19KBA_20260217_0_L2A, banda TCI (color verdadero, 10 m),
  leída del registro abierto de AWS (sentinel-cogs). Atribución: «Contiene datos modificados de Copernicus Sentinel (2026)».
- Límites distritales: INEI vía github.com/PaulESantos/perugeopkg (CC BY-SA 4.0), `dep_moquegua.gpkg`.
- 64 observaciones: posiciones digitalizadas de la Figura 6 del informe del grupo (dispersión en UTM 19S) y calibradas
  con los extremos de la Tabla 7 (252 893,56–253 226,08 m E; 8 046 927,18–8 047 210,33 m N). Error aprox. ±1 m
  respecto de la figura; NO reemplazan la capa original de Survey123 (`puntos64.json`).
Uso: python3 hacer_mapas_geobotaderos.py <carpeta_salida> [<puntos64.json>]
"""
import json, math, os, sys
from pathlib import Path
import numpy as np
import geopandas as gpd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import rasterio
from rasterio.windows import from_bounds
from rasterio.enums import Resampling

REPO = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(REPO / "plantillas" / "mapas-sig"))
import hacer_mapa as hm  # noqa: E402

hm.registrar_fuente()
ESCENAS = ["2026/2/S2C_19KBA_20260217_0_L2A", "2026/4/S2B_19KBA_20260423_1_L2A", "2026/1/S2C_19KBA_20260118_0_L2A",
           "2026/3/S2B_19KBA_20260304_0_L2A", "2026/4/S2A_19KBA_20260410_1_L2A"]  # mediana: quita nubes y neblina
TCI = "/vsicurl/https://sentinel-cogs.s3.us-west-2.amazonaws.com/sentinel-s2-l2a-cogs/19/K/BA/{}/TCI.tif"
CACHE = Path(os.environ.get("MAPAS_SIG_DATOS", Path.home() / ".cache" / "mapas-sig")) / "sentinel"
CACHE.mkdir(parents=True, exist_ok=True)
CREDITO_S2 = "Contiene datos modificados de Copernicus Sentinel (2026): mediana de 5 escenas de enero a abril de 2026 (ESA; registro abierto en AWS)"
E0, E1, N0, N1 = 252893.56, 253226.08, 8046927.18, 8047210.33  # Tabla 7 del informe


def leer_s2(x0, y0, x1, y1, res):
    """Lee la ventana (UTM 19S) de la banda TCI de cada escena a la resolución pedida y devuelve la mediana."""
    f = CACHE / f"med_{int(x0)}_{int(y0)}_{int(x1)}_{int(y1)}_{res}.npy"
    if f.exists():
        return np.load(f)
    w, h = int((x1 - x0) / res), int((y1 - y0) / res)
    capas = []
    with rasterio.Env(GDAL_DISABLE_READDIR_ON_OPEN="EMPTY_DIR"):
        for e in ESCENAS:
            with rasterio.open(TCI.format(e)) as ds:
                a = ds.read(window=from_bounds(x0, y0, x1, y1, ds.transform), out_shape=(3, h, w),
                            resampling=Resampling.cubic, boundless=True, fill_value=0).astype(float)
            a[:, a.sum(0) == 0] = np.nan
            capas.append(a)
    a = np.nanmedian(np.stack(capas), axis=0)
    a = np.nan_to_num(np.transpose(a, (1, 2, 0)), nan=240).astype(np.uint8)
    np.save(f, a)
    return a


def realce(a, gamma=0.9, ganancia=1.05):
    x = np.clip((a.astype(float) / 255.0) * ganancia, 0, 1) ** gamma
    return x


def mapa_clientes(salida):
    dist = gpd.read_file(Path(hm.DATOS_POR_DEFECTO) / "perugeopkg" / "geo" / "dep_moquegua.gpkg")
    ilo = dist[dist.provincia == "ILO"].to_crs(32719)
    x0, y0, x1, y1 = ilo.total_bounds
    pad = 2500
    x0, y0, x1, y1 = x0 - pad, y0 - pad, x1 + pad, y1 + pad
    img = realce(leer_s2(x0, y0, x1, y1, 40))
    fig = plt.figure(figsize=(6.6, 6.6))
    ax = fig.add_axes([0.0, 0.06, 1.0, 0.94])
    ax.imshow(img, extent=(x0, x1, y0, y1), zorder=0)
    # velo claro fuera de la provincia
    caja = gpd.GeoDataFrame(geometry=[__import__("shapely.geometry", fromlist=["box"]).box(x0, y0, x1, y1)], crs=32719)
    velo = gpd.overlay(caja, ilo[["geometry"]].dissolve(), how="difference")
    velo.plot(ax=ax, facecolor="#F5F4F0", edgecolor="none", alpha=0.55, zorder=2)
    ilo.boundary.plot(ax=ax, color="white", linewidth=2.2, zorder=3)
    ilo.boundary.plot(ax=ax, color=hm.BOSQUE, linewidth=0.9, zorder=4)
    nombres = {"ILO": (0, 0), "PACOCHA": (0, 0), "EL ALGARROBAL": (0, 0)}
    for _, r in ilo.iterrows():
        c = r.geometry.representative_point()
        dx, dy = {"PACOCHA": (-1500, 2500), "EL ALGARROBAL": (4000, 0)}.get(r.distrito, (0, 0))
        px, py = ((E0 + E1) / 2 + 9000, (N0 + N1) / 2 - 7500) if r.distrito == "ILO" else (c.x + dx, c.y + dy)
        ax.text(px, py, r.distrito.title().replace("El Algarrobal", "El Algarrobal"), fontsize=17, fontweight="bold",
                color="white", ha="center", va="center", zorder=8,
                bbox=dict(boxstyle="square,pad=0.25", facecolor=hm.GRAFITO, edgecolor="none", alpha=0.72))
    cx, cy = (E0 + E1) / 2, (N0 + N1) / 2
    ax.scatter([cx], [cy], s=260, facecolor="white", edgecolor=hm.BOSQUE, linewidth=3, zorder=9)
    ax.annotate("Zona piloto\n64 observaciones", (cx, cy), xytext=(cx - 8000, cy + 11000), fontsize=15, fontweight="bold",
                color=hm.GRAFITO, ha="center", va="center", zorder=10,
                bbox=dict(boxstyle="square,pad=0.3", facecolor="white", edgecolor=hm.BOSQUE, linewidth=1.5),
                arrowprops=dict(arrowstyle="-|>", color="white", lw=2.5, mutation_scale=18))
    ax.text(x0 + 2500, y0 + 12000, "Océano\nPacífico", fontsize=15, style="italic", color="white", alpha=0.9, zorder=8)
    ax.set_xlim(x0, x1); ax.set_ylim(y0, y1); ax.set_aspect("equal"); ax.set_xticks([]); ax.set_yticks([])
    for s_ in ax.spines.values():
        s_.set_edgecolor(hm.PIZARRA)
    hm.escala_grafica(ax, x1 - 23000, y0 + 3000, 20, color="white", tam=12)
    hm.flecha_norte(ax, x1 - 4000, y1 - 9000, 4500, color="white", tam=15)
    hm.nota_fuente(fig, "Límites: INEI vía perugeopkg (CC BY-SA 4.0). Imagen: " + CREDITO_S2 + ". WGS 84 / UTM 19S.", tam=9)
    hm.guardar(fig, salida, "mapa_clientes_ilo")


def mapa_piloto(salida, puntos):
    utm = json.load(open(puntos))["utm"]
    xs, ys = np.array([p[0] for p in utm]), np.array([p[1] for p in utm])
    cx, cy = (E0 + E1) / 2, (N0 + N1) / 2
    fig = plt.figure(figsize=(8.6, 5.0))
    # panel izquierdo: ciudad
    a1 = fig.add_axes([0.0, 0.08, 0.44, 0.92])
    r = 2600
    bx0, by0, bx1, by1 = cx - r, cy - r * 1.12, cx + r, cy + r * 1.12
    a1.imshow(realce(leer_s2(bx0, by0, bx1, by1, 10)), extent=(bx0, bx1, by0, by1))
    a1.add_patch(Rectangle((cx - 260, cy - 240), 520, 480, fill=False, edgecolor="white", lw=2.6, zorder=5))
    a1.text(cx, cy + 420, "Zona piloto", color="white", fontsize=14, fontweight="bold", ha="center", va="bottom", zorder=6,
            bbox=dict(boxstyle="square,pad=0.2", facecolor=hm.GRAFITO, edgecolor="none", alpha=0.75))
    a1.text(bx0 + 250, by1 - 450, "Ciudad de Ilo", fontsize=15, fontweight="bold", color="white", va="top", zorder=6,
            bbox=dict(boxstyle="square,pad=0.2", facecolor=hm.GRAFITO, edgecolor="none", alpha=0.75))
    hm.escala_grafica(a1, bx1 - 1500, by0 + 260, 1, tramos=2, color="white", tam=11, etiqueta_media=False)
    hm.flecha_norte(a1, bx1 - 350, by1 - 1100, 650, color="white", tam=13)
    # panel derecho: acercamiento
    a2 = fig.add_axes([0.46, 0.08, 0.54, 0.92])
    m = 70
    zx0, zx1, zy0, zy1 = E0 - m, E1 + m, N0 - m * 0.9, N1 + m * 0.9
    z = realce(leer_s2(zx0, zy0, zx1, zy1, 2))
    z = z * 0.55 + np.array([0.96, 0.957, 0.94]) * 0.45  # velo papel: la imagen de 10 m solo da contexto
    a2.imshow(z, extent=(zx0, zx1, zy0, zy1))
    for gx in range(int(zx0 // 100 + 1) * 100, int(zx1), 100):
        a2.axvline(gx, color=hm.PIZARRA, lw=0.5, alpha=0.5, zorder=2)
        a2.text(gx, zy0 + 4, f"{gx:,}".replace(",", " "), fontsize=9, color=hm.PIZARRA, ha="center", va="bottom", zorder=3)
    for gy in range(int(zy0 // 100 + 1) * 100, int(zy1), 100):
        a2.axhline(gy, color=hm.PIZARRA, lw=0.5, alpha=0.5, zorder=2)
        a2.text(zx0 + 4, gy + 3, f"{gy:,}".replace(",", " "), fontsize=9, color=hm.PIZARRA, ha="left", va="bottom", zorder=3)
    a2.add_patch(Rectangle((E0, N0), E1 - E0, N1 - N0, fill=False, edgecolor=hm.GRAFITO, lw=1.6, ls=(0, (5, 3)), zorder=4))
    a2.scatter(xs, ys, s=58, facecolor="white", edgecolor=hm.BOSQUE, linewidth=1.8, zorder=6)
    a2.text(E0 + 4, N1 + 8, "332,52 m × 283,15 m (rectángulo envolvente)", fontsize=11.5, color="white", va="bottom",
            zorder=7, bbox=dict(boxstyle="square,pad=0.2", facecolor=hm.GRAFITO, edgecolor="none", alpha=0.75))
    hm.escala_grafica(a2, zx1 - 135, zy0 + 22, 0.1, tramos=2, color=hm.GRAFITO, tam=11, etiqueta_media=False, alto=7)
    for a in (a1, a2):
        a.set_xticks([]); a.set_yticks([])
        for s_ in a.spines.values():
            s_.set_edgecolor(hm.PIZARRA)
    a1.set_xlim(bx0, bx1); a1.set_ylim(by0, by1)
    a2.set_xlim(zx0, zx1); a2.set_ylim(zy0, zy1)
    hm.nota_fuente(fig, "Puntos: Survey123, 16-12-2026 (posiciones tomadas de la Figura 6 del informe). Imagen: " + CREDITO_S2
                   + ". WGS 84 / UTM 19S (EPSG:32719).", tam=8.5)
    hm.guardar(fig, salida, "mapa_piloto_64")




# ===================== Láminas UNAM con maquetación de ArcGIS Pro (Daniel, 2026-12-17) =====================
import lamina_unam as L  # noqa: E402
import esri_imagen as ESRI  # noqa: E402
from shapely.geometry import MultiPoint, LineString  # noqa: E402
OVERTURE = Path(hm.DATOS_POR_DEFECTO) / "overture"  # vías con nombre (Overture Maps 2026-11-18.0)
ROTULO = dict(elaborado="Chambilla, M. M.; Pinto, D. P.; Ripas, C. S.; Zuni, D. L.", docente="Ing. Katherine Tamayo Tejada",
              curso="Emprendimiento Empresarial", fecha="Diciembre de 2026")
VERDE_POL = "#3DDC97"   # polígono de muestreo (como el croquis del grupo)
CALLES = {"Avenida Principal Francisco Bolognesi": "Av. Francisco Bolognesi", "Avenida Pedro Huilca Tecse": "Av. Pedro Huilca Tecse",
          "Calle 7 Comercio": "C. Comercio", "Calle 13 Panduro": "C. Panduro", "Calle 12 Suecia": "C. Suecia",
          "Calle 1 Aviación": "C. Aviación", "Calle 20 Chile": "C. Chile", "Avenida Miguel Grau": "Av. Miguel Grau",
          "Calle 3 Ecuador": "C. Ecuador", "Calle 18 Argentina": "C. Argentina", "Calle 11 Turquía": "C. Turquía"}


def _capa(nombre, crs=32719):
    return gpd.read_file(OVERTURE / f"{nombre}.gpkg").to_crs(crs)


def poligono_muestreo(utm):
    """Zona de muestreo: rectángulo mínimo orientado que contiene las 64 observaciones, con 22 m de holgura y esquinas
    redondeadas. Sigue el croquis del grupo: corredor de la Av. Bolognesi del óvalo Nuevo Ilo a la C. Filandia."""
    return MultiPoint([tuple(p) for p in utm]).minimum_rotated_rectangle.buffer(22, join_style=1)


def rotular_calles(ax, seg, ext, tam=7.5):
    x0, x1, y0, y1 = ext
    vis = seg.cx[x0 + 90:x1 - 90, y0 + 60:y1 - 60]
    for nombre, corto in CALLES.items():
        sub = vis[vis["nombre"] == nombre]
        if sub.empty:
            continue
        g = max(sub.geometry, key=lambda q: q.length)
        if g.length < 70:
            continue
        c = g.interpolate(0.5, normalized=True); a = g.interpolate(0.42, normalized=True); b = g.interpolate(0.58, normalized=True)
        ang = math.degrees(math.atan2(b.y - a.y, b.x - a.x))
        ang = ang + 180 if ang > 90 else (ang - 180 if ang < -90 else ang)
        ax.text(c.x, c.y, corto, fontsize=tam, color="white", rotation=ang, rotation_mode="anchor", ha="center", va="center",
                fontweight="bold", path_effects=L.HALO, zorder=12)


def lamina_piloto(salida, puntos):
    utm = json.load(open(puntos))["utm"]
    xs, ys = np.array([p[0] for p in utm]), np.array([p[1] for p in utm])
    pol = poligono_muestreo(utm)
    cx, cy = pol.centroid.x, pol.centroid.y
    wx = 640; wy = wx * 0.675 * 8.27 / (0.64 * 11.69)
    ext = (cx - wx / 2, cx + wx / 2, cy - wy / 2, cy + wy / 2)
    img, e = ESRI.mosaico_utm(ext[0], ext[2], ext[1], ext[3], zoom=17, res=0.6)
    seg = _capa("segment")

    def dibujar(ax):
        ax.imshow(img, extent=e, zorder=0)
        gpd.GeoSeries([pol]).boundary.plot(ax=ax, color="black", lw=4.2, zorder=5)
        gpd.GeoSeries([pol]).boundary.plot(ax=ax, color=VERDE_POL, lw=2.4, zorder=6)
        rotular_calles(ax, seg, ext)
        ax.scatter(xs, ys, s=34, facecolor="white", edgecolor="black", linewidth=1.0, zorder=10)

    L.lamina(Path(salida) / "lamina_01_piloto_64.png", ext, dibujar,
             leyenda=[("punto", dict(facecolor="white", edgecolor="black", linewidth=1), "Observación Survey123 (64)"),
                      ("linea", dict(color=VERDE_POL, lw=2.4, path_effects=[L.pe.withStroke(linewidth=4, foreground="black")]),
                       f"Zona de muestreo (≈ {pol.area / 10000:.1f} ha)".replace(".", ",")),
                      ("area", dict(fc="#8C8C8C", ec="black", lw=0.4), "Imagen World Imagery (Esri)")],
             rotulo=dict(ROTULO, titulo="Observaciones de residuos sólidos registradas con Survey123 – Nuevo Ilo", lamina="01",
                         fuente="Survey123 del grupo, 16-12-2026 (Figura 6 del informe); vías: Overture Maps (2026), © OpenStreetMap; "
                                "imagen: Esri, Maxar, Earthstar Geographics (World Imagery); límites: INEI."),
             paso_grilla=100, escala_m=200, recuadro_ubicacion=(cx - 6000, cx + 6000, cy - 6000, cy + 6000))


def lamina_clientes(salida):
    dist = gpd.read_file(Path(hm.DATOS_POR_DEFECTO) / "perugeopkg" / "geo" / "dep_moquegua.gpkg")
    ilo = dist[dist.provincia == "ILO"].to_crs(32719)
    bx0, by0, bx1, by1 = ilo.total_bounds
    cxm, cym = (bx0 + bx1) / 2, (by0 + by1) / 2
    wy = (by1 - by0) + 6000; wx = wy * 0.64 * 11.69 / (0.675 * 8.27)
    ext = (cxm - wx / 2, cxm + wx / 2, cym - wy / 2, cym + wy / 2)
    img, e = ESRI.mosaico_utm(ext[0], ext[2], ext[1], ext[3], zoom=12, res=40)
    pol = poligono_muestreo(json.load(open(Path(salida) / "puntos64_digitalizados.json"))["utm"])
    cx, cy = pol.centroid.x, pol.centroid.y

    def dibujar(ax):
        ax.imshow(img, extent=e, zorder=0)
        ilo.boundary.plot(ax=ax, color="black", lw=3.0, zorder=2)
        ilo.boundary.plot(ax=ax, color="white", lw=1.4, zorder=3)
        for _, r in ilo.iterrows():
            p = r.geometry.representative_point()
            x, y = (cx + 9000, cy - 7500) if r.distrito == "ILO" else (p.x, p.y)
            ax.text(x, y, r.distrito.upper(), fontsize=11, fontweight="bold", color="white", ha="center", va="center",
                    path_effects=L.HALO, zorder=6)
        ax.scatter([cx], [cy], s=60, marker="s", facecolor=VERDE_POL, edgecolor="black", lw=1.2, zorder=7)
        ax.annotate("Zona de muestreo", (cx, cy), xytext=(cx - 13000, cy + 6500), fontsize=9, fontweight="bold",
                    color="white", path_effects=L.HALO, zorder=8, arrowprops=dict(arrowstyle="-", color="white", lw=1.2))
        ax.text(ext[0] + 3000, cy - 16000, "OCÉANO PACÍFICO", fontsize=9, style="italic", color="white", path_effects=L.HALO,
                rotation=60, zorder=6)

    L.lamina(Path(salida) / "lamina_02_clientes_provincia_ilo.png", ext, dibujar,
             leyenda=[("linea", dict(color="white", lw=1.4, path_effects=[L.pe.withStroke(linewidth=3, foreground="black")]), "Límite distrital"),
                      ("punto", dict(marker="s", facecolor=VERDE_POL, edgecolor="black", linewidth=1), "Zona de muestreo"),
                      ("area", dict(fc="#8C8C8C", ec="black", lw=0.4), "Imagen World Imagery (Esri)")],
             rotulo=dict(ROTULO, titulo="Ámbito del servicio: provincia de Ilo y sus tres distritos", lamina="02",
                         fuente="Límites distritales: INEI vía perugeopkg (CC BY-SA 4.0); imagen: " + ESRI.ATRIBUCION + "."),
             paso_grilla=10000, escala_m=20000, recuadro_ubicacion=(ext[0], ext[1], ext[2], ext[3]))


if __name__ == "__main__":
    salida = sys.argv[1]
    puntos = str(Path(salida) / "puntos64_digitalizados.json")
    lamina_piloto(salida, puntos)
    lamina_clientes(salida)
    if "--simples" in sys.argv:  # mapas sin rótulo (versión anterior, con Sentinel-2)
        mapa_clientes(salida); mapa_piloto(salida, puntos)
