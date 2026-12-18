"""Fondo satelital Esri World Imagery (el mismo que usa ArcGIS Pro) para láminas, reproyectado a UTM.
Requiere que el entorno permita server.arcgisonline.com. Atribución obligatoria: ATRIBUCION.
Uso: img, ext = mosaico_utm(x0, y0, x1, y1, crs=32719, zoom=18)  →  ax.imshow(img, extent=ext)
"""
import io, math, os, time, urllib.request
from pathlib import Path
import numpy as np
from PIL import Image
from pyproj import Transformer
import rasterio
from rasterio.transform import from_bounds
from rasterio.warp import reproject, Resampling

URL = "https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}"
ATRIBUCION = "Esri, Maxar, Earthstar Geographics y la comunidad de usuarios SIG (World Imagery)"
CACHE = Path(os.environ.get("MAPAS_SIG_DATOS", Path.home() / ".cache" / "mapas-sig")) / "esri"
R = 6378137.0


def _tile(lon, lat, z):
    n = 2 ** z
    x = (lon + 180) / 360 * n
    y = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n
    return x, y


def _bajar(z, x, y):
    f = CACHE / f"{z}_{x}_{y}.jpg"
    if not f.exists():
        f.parent.mkdir(parents=True, exist_ok=True)
        req = urllib.request.Request(URL.format(z=z, x=x, y=y), headers={"User-Agent": "DiapositivasUNAM/1.0 (material educativo)"})
        for intento in range(4):
            try:
                f.write_bytes(urllib.request.urlopen(req, timeout=30).read()); break
            except Exception:
                time.sleep(2 * (intento + 1))
    return Image.open(f).convert("RGB")


def mosaico_utm(x0, y0, x1, y1, crs=32719, zoom=18, res=None):
    a = Transformer.from_crs(crs, 4326, always_xy=True)
    lons, lats = a.transform([x0, x1, x0, x1], [y0, y0, y1, y1])
    tx0, ty0 = _tile(min(lons), max(lats), zoom); tx1, ty1 = _tile(max(lons), min(lats), zoom)
    tx0, ty0, tx1, ty1 = int(tx0), int(ty0), int(tx1), int(ty1)
    W, H = (tx1 - tx0 + 1) * 256, (ty1 - ty0 + 1) * 256
    mos = Image.new("RGB", (W, H))
    for tx in range(tx0, tx1 + 1):
        for ty in range(ty0, ty1 + 1):
            mos.paste(_bajar(zoom, tx, ty), ((tx - tx0) * 256, (ty - ty0) * 256))
    # límites del mosaico en Web Mercator (EPSG:3857)
    n = 2 ** zoom; tam = 2 * math.pi * R / n; ox = -math.pi * R
    mx0, mx1 = ox + tx0 * tam, ox + (tx1 + 1) * tam
    my1, my0 = math.pi * R - ty0 * tam, math.pi * R - (ty1 + 1) * tam
    src = np.transpose(np.array(mos), (2, 0, 1))
    res = res or tam / 256 * 0.95
    w, h = int((x1 - x0) / res), int((y1 - y0) / res)
    dst = np.zeros((3, h, w), dtype=np.uint8)
    reproject(src, dst, src_transform=from_bounds(mx0, my0, mx1, my1, W, H), src_crs="EPSG:3857",
              dst_transform=from_bounds(x0, y0, x1, y1, w, h), dst_crs=f"EPSG:{crs}", resampling=Resampling.bilinear)
    return np.transpose(dst, (1, 2, 0)), (x0, x1, y0, y1)
