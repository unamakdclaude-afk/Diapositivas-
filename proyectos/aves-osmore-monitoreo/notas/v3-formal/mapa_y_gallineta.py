"""Piezas del deck v3: mapa de la ruta del rayador en gris y rosa, y recorte limpio de una gallineta. Uso: python3 mapa_y_gallineta.py"""
import os, re, numpy as np
from PIL import Image, ImageDraw, ImageFilter
A = os.path.dirname(os.path.abspath(__file__)); M = os.path.abspath(f"{A}/../../material-de-apoyo")
# gallineta: primera del trío, con la cola completa
g = Image.open(f"{M}/recortes-aves/gallineta.png").convert("RGBA"); Z = 3; m = Image.new("L", (g.width * Z, g.height * Z), 0)
ImageDraw.Draw(m).polygon([(x * Z, y * Z) for x, y in [(0, 230), (180, 230), (234, 287), (266, 309), (296, 327), (321, 355), (341, 396), (366, 408), (388, 424), (393, 446), (389, 470), (374, 486), (330, 500), (240, 530), (240, 623), (0, 623)]], fill=255)
m = m.resize(g.size, 3); a = Image.fromarray(np.minimum(np.array(g)[..., 3], np.array(m))); g.putalpha(a)
L = Image.new("RGBA", (440, 440)); L.paste(g.crop((0, 205, 420, 623)), (8, 8)); al = L.getchannel("A").filter(ImageFilter.MaxFilter(5)).filter(ImageFilter.GaussianBlur(.8))
f = Image.new("RGBA", L.size, (255, 255, 255, 0)); f.putalpha(al); f.alpha_composite(L); f = f.crop(f.getbbox()); f.resize((f.width * 2, f.height * 2), 3).save(f"{M}/recortes-aves/gallineta1.png")
# ruta
s = open(f"{A}/../v2-chicha/mapas_chicha.py", encoding="utf-8").read(); s = s[:s.index("# 1. zonas")] + s[s.index("# 2. ruta"):]
s = s.replace("import esri_imagen as ESRI, hacer_mapa as hm", "import hacer_mapa as hm").replace("color=F, edgecolor=K", 'color="#6A6A74", edgecolor=K').replace("ruta_rayador_chicha", "ruta_rayador_v3").replace("ms=20, color=L", 'ms=20, color="#F0287F"').replace("fontsize=36, color=L", 'fontsize=36, color="#FF5FA5"')
s = s.replace('"Río Manu:\\naquí se marcó", .4, 0, "left"', '"Río Manu:\\naquí se marcó", -.45, 0, "right"').replace('"#19E3CB"', '"#19E3CB"; Y = "#FFFFFF"')
__import__("sys").argv[1:] = [f"{M}/mapas"]
exec(compile(s, "mapas", "exec"), {"__file__": f"{A}/../v2-chicha/mapas_chicha.py", "__name__": "x", "sys": __import__("sys")})
