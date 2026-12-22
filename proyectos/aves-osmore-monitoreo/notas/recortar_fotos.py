"""Recorta los paneles del informe final (sin las letras a, b, c) a fotos sueltas para el deck.
Uso: python3 recortar_fotos.py <carpeta con pdfimages -all informe.pdf i> <carpeta con las del informe de octubre> <salida>"""
import sys, os
from PIL import Image
I, O, S = sys.argv[1:4]
def c(src, out, box):  # box en fracciones
    im = Image.open(src).convert("RGB"); w, h = im.size
    im.crop((int(box[0]*w), int(box[1]*h), int(box[2]*w), int(box[3]*h))).save(os.path.join(S, out), quality=93)
g = lambda n: os.path.join(I, n)
# especies de octubre (panel 5 x 4)
nom = ["huaco","garza_nivea","pelicano","gaviota_dominicana","cormoran","gallineta","pato_colorado","pato_gargantilla","vuelvepiedras","garza_azul",
       "gaviota_gris","gaviota_belcher","zarapito","ostrero","gaviota_andina","gallinazo","paloma","","gallareta"]
im = Image.open(g("i-038.jpg")).convert("RGB")
import numpy as np
arr = np.asarray(im).astype(int); osc = (arr.min(axis=2) < 200)
filas = osc.mean(axis=1) > .5; cols = osc[filas].mean(axis=0) > .5   # tramos donde hay foto (no papel blanco)
def tramos(v):
    r, i = [], 0
    while i < len(v):
        if v[i]:
            j = i
            while j < len(v) and v[j]: j += 1
            if j - i > 60: r.append((i, j))
            i = j
        i += 1
    return r
XT, YT = tramos(cols), []
col0 = osc[:, XT[0][0]:XT[0][1]].mean(axis=1) > .5; YT = tramos(col0)
print("columnas", XT, "filas", YT)
for k, n in enumerate(nom):
    if not n: continue
    (x0, x1), (y0, y1) = XT[k % 5], YT[k // 5]; im.crop((x0+2, y0+2, x1-2, y1-2)).save(os.path.join(S, f"ave_{n}.jpg"), quality=94)
f = g("i-013.jpg")   # aves 21 dic (3 x 2)
for k, n in enumerate(["rayadores","cormoranes","franklin","gallinetas_tramo","bandada_playa","pelicano_laguna"]):
    cx, cy = k % 3, k // 3; x0 = [.004, .336, .669][cx]; x1 = [.329, .663, .996][cx]; y0 = [.062, .563][cy]; y1 = [.492, .994][cy]
    c(f, f"dic_{n}.jpg", (x0, y0, x1, y1))
f = g("i-035.jpg")   # amenazas (3 x 2)
for k, n in enumerate(["banistas","algas","cauce","bolsas","llantas","losa"]):
    cx, cy = k % 3, k // 3; x0 = [.004, .336, .669][cx]; x1 = [.329, .663, .996][cx]; y0 = [.062, .563][cy]; y1 = [.492, .994][cy]
    c(f, f"am_{n}.jpg", (x0, y0, x1, y1))
f = g("i-026.jpg")   # bancos
c(f, "mar_tarde.jpg", (.003, .085, .497, .49)); c(f, "mar_noche.jpg", (.503, .085, .997, .49))
c(f, "puente_tarde.jpg", (.003, .59, .497, .995)); c(f, "puente_noche.jpg", (.503, .59, .997, .995))
f = g("i-009.jpg"); c(f, "cuad_oct.jpg", (.001, .002, .497, .998)); c(f, "cuad_dic.jpg", (.503, .002, .996, .998))
f = g("i-012.jpg"); c(f, "detector_mar.jpg", (.032, .004, .997, .495)); c(f, "detector_puente.jpg", (.032, .518, .80, .99))
f = os.path.join(O, "o-011.jpg"); c(f, "cauce_oct.jpg", (.262, .01, .712, .99))
