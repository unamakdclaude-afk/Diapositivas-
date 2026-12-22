"""Deck v3 «Aves del Osmore»: formal con toques informales, tres partes en el orden del informe final y una diapositiva por monitoreo.
Uso: python3 generador_v3.py salida.pptx [video.mp4 portada.jpg]   · Datos: informe final de aves del Osmore, 2026 (se indica la sección en cada pie)."""
import sys, os, json, math
A = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(f"{A}/../.."); REPO = os.path.abspath(f"{P}/../..")
from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.util import Inches as I, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE
from pptx.oxml.ns import qn
SAL = sys.argv[1]; VID, POS = (sys.argv[2:4] + [None, None])[:2]
F_, AV, MA = [f"{P}/material-de-apoyo/{d}" for d in ("fotos-informe", "recortes-aves", "mapas")]; TMP = os.environ.get("TMP_RECORTES", "/tmp/chicha"); os.makedirs(TMP, exist_ok=True)
K, Y, F, L, T, B = "0B0B0D", "FFE500", "FF2D92", "B4FF1F", "19E3CB", "FFFFFF"; SH, BA = "Shrikhand", "Barlow"
W, H = 13.333, 7.5; prs = Presentation(); prs.slide_width, prs.slide_height = I(W), I(H)
NOT = json.load(open(f"{A}/notas_orador.json", encoding="utf-8")); REFS = open(f"{A}/referencias.txt", encoding="utf-8").read().strip().split("\n")
c = RGBColor.from_string
def nueva(bg=K):
    s = prs.slides.add_slide(prs.slide_layouts[6]); s.background.fill.solid(); s.background.fill.fore_color.rgb = c(bg); s.notes_slide.notes_text_frame.text = NOT[len(prs.slides) - 1]; return s
def liso(h, col):
    h.fill.solid(); h.fill.fore_color.rgb = c(col); h.line.fill.background()
    st = h._element.find(qn("p:style")); 
    if st is not None: h._element.remove(st)
    return h
def rect(s, x, y, w, h, col): return liso(s.shapes.add_shape(1, I(x), I(y), I(w), I(h)), col)
def poli(s, pts, col):
    b = s.shapes.build_freeform(int(pts[0][0] * 1e4), int(pts[0][1] * 1e4), scale=91.44); b.add_line_segments([(int(x * 1e4), int(y * 1e4)) for x, y in pts[1:]], close=True); return liso(b.convert_to_shape(), col)
def tx(s, x, y, w, t, z, col=B, f=BA, al="l", sh=None, ls=None, rot=0):
    """Texto; t = línea, lista de líneas o de tramos (texto, color[, tamaño, fuente]). sh = color de la sombra dura de afiche."""
    if sh: d = z * .00065 * 1.0; tx(s, x + d, y + d, w, [k if isinstance(k, str) else [(r[0], sh) + tuple(r[2:]) for r in k] for k in (t if isinstance(t, list) else [t])], z, sh, f, al, None, ls, rot)
    q = s.shapes.add_textbox(I(x), I(y), I(w), I(.1)); q.rotation = rot; tf = q.text_frame; tf.word_wrap = True; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    L_ = t if isinstance(t, list) else [t]; n = 0
    for i, k in enumerate(L_):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = dict(l=PP_ALIGN.LEFT, c=PP_ALIGN.CENTER, r=PP_ALIGN.RIGHT)[al]; p.line_spacing = ls or (.86 if f == SH else 1.0)
        for r in ([(k, col)] if isinstance(k, str) else k):
            e = p.add_run(); e.text = r[0]; e.font.size = Pt(r[2] if len(r) > 2 else z); e.font.color.rgb = c(r[1]); fo = r[3] if len(r) > 3 else f; e.font.name = fo; e.font.bold = fo == BA
    q.height = I(len(L_) * z / 72 * 1.25); return q
def im(s, n, x, y, w, rot=0, flip=False, h=None):
    p = n if "/" in n else f"{AV}/{n}.png"
    if flip:
        q = f"{TMP}/flip_{os.path.basename(p)}"; Image.open(p).transpose(Image.FLIP_LEFT_RIGHT).save(q); p = q
    g = s.shapes.add_picture(p, I(x), I(y), I(w), I(h) if h else None); g.rotation = rot; return g
def cabe(s, n, cx, base, w, h, flip=False):
    a, b = Image.open(f"{AV}/{n}.png").size; e = min(w / a, h / b); return im(s, n, cx - a * e / 2, base - b * e, a * e, flip=flip)
def recorte(n, w, h, fx=.5, fy=.5, id_=""):
    i = Image.open(f"{F_}/{n}.jpg").convert("RGB"); a, b = i.size; r = w / h; cw, ch = (a, a / r) if a / b < r else (b * r, b); x0, y0 = (a - cw) * fx, (b - ch) * fy
    i = i.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))); e = max(1, w * 150 / i.width); i = i.resize((int(i.width * e), int(i.height * e)), 3); p = f"{TMP}/{n}{id_}.jpg"; i.save(p, quality=90); return p
def foto(s, n, x, y, w, h, fx=.5, fy=.5, rot=0, borde=0, id_=""):
    if borde: r = rect(s, x - borde, y - borde, w + 2 * borde, h + 2 * borde, B); r.rotation = rot
    return im(s, recorte(n, w, h, fx, fy, id_), x, y, w, rot)

def logo(s): im(s, "_placa", 11.55, .17, 1.6)
N, G, AM, TU, LI, FU = "141414", "555555", "FFC61A", "19C9B5", "A8E01E", "F0287F"; TI = "Bricolage Grotesque"; TC = [AM, TU, LI, FU]
FE = ["12–13 oct", "27 oct", "4 dic", "21 dic"]; MO = ["mañana", "tarde", "mañana", "tarde"]
def tt(s, x, y, w, t, z=36, col=N, al="l"):
    q = tx(s, x, y, w, t, z, col, TI, al, ls=.92)
    for p in q.text_frame.paragraphs:
        for r in p.runs: r.font.bold = True
    return q
def pie(s, sec, t="", col=G, w=10.4, x=.6): tx(s, x, 7.1, w, t, 12, col); tx(s, 11.0, 7.1, 1.78, "Informe, " + sec, 12, col, al="r")
def hoja(t, sub=None, z=36):
    s = nueva("FFFFFF"); tt(s, .6, .3, 10.7, t, z); logo(s)
    if sub: tx(s, .62, .3 + z / 72 * 1.28, 10.6, sub, 20, G)
    return s
def cab(n, t, sub):
    s = nueva("FFFFFF"); return s, lambda: (rect(s, 0, 0, 1.5, 1.5, TC[n - 1]), tx(s, 0, .2, 1.5, str(n), 76, N, SH, al="c"), tt(s, 1.8, .2, 9.5, t, 36), tx(s, 1.82, .93, 9.6, sub, 20, G), logo(s))
def flecha(s, a, col=N, g=4):
    f = s.shapes.add_connector(1, *[I(v) for v in a]); f.line.color.rgb = c(col); f.line.width = Pt(g); ln = f.line._get_or_add_ln(); ln.append(ln.makeelement(qn("a:tailEnd"), dict(type="triangle", w="med", len="med")))
def linea(s, x, y, w, col="C9C9C9", g=.015): rect(s, x, y, w, g, col)
def rot(s, x, y, w, t, col=B, fondo=N, z=16): rect(s, x, y, w, .38, fondo); tx(s, x + .12, y + .05, w - .2, t, z, col)

# 1 portada
s = nueva("FFFFFF"); logo(s)
for i, (a, w, h) in enumerate([("pato", 1.62, 1.6), ("garza", 1.62, 1.6), ("gallineta1", 1.5, 1.6), ("rayador", 1.7, 1.6)]):
    x = 6.35 + i * 1.746; rect(s, x, 1.45, 1.75, 6.05, TC[i]); cabe(s, a, x + .87, 4.95, w, h); tx(s, x, 1.65, 1.75, str(i + 1), 60, N, SH, "c"); tx(s, x, 5.35, 1.75, [FE[i], MO[i]], 20, N, al="c")
tt(s, .6, .55, 5.6, ["Aves en la", "desembocadura", "del río Osmore"], 45); tx(s, .62, 2.75, 5.3, ["Riqueza, abundancia y diversidad.", "Línea base de cuatro monitoreos,", "Ilo, octubre a diciembre de 2026"], 21, G)
tx(s, .62, 4.3, 5.4, ["Daniel Paul Pinto Sotomayor", "Sebastian Otto Yañez Doroshenko", "Yordan Edy Ccama Choquegonza", "Clinton Elmer Huaraya Mamani"], 18, N, ls=1.1)
tx(s, .62, 5.85, 5.4, ["Gestión Ambiental", "Docente: Milko Raúl Rivera Campano", "Ingeniería Ambiental, UNAM"], 16, G, ls=1.08); tx(s, .62, 7.1, 5.5, "Fotos propias; rayador: B. Dupont, CC BY-SA 2.0.", 12, G)

# 2 parte 1
s = nueva(N); foto(s, "osmore_laguna", 6.2, 0, 7.133, H, .5, .75); tx(s, .6, .7, 5.5, "Parte 1", 88, AM, SH); tt(s, .62, 2.35, 5.3, ["El lugar y", "el método"], 44, B)
tx(s, .62, 4.35, 5.2, ["Por qué se estudió", "Qué normas lo protegen", "Qué se buscó", "Dónde, cuándo y cómo se contó"], 23, B, ls=1.25); tx(s, .62, 7.05, 5, "Informe, capítulos 1 a 3", 14, "C9C9C9"); logo(s)

# 3 contexto
s = nueva("FFFFFF"); foto(s, "osmore_desembocadura", 0, 1.45, W, 3.75, .5, .42); tt(s, .6, .3, 10.7, "Un humedal sin conteo propio de aves", 37); logo(s)
for x, n, t in [(.6, "78", ["especies en el", "valle bajo de Ilo"]), (4.55, "28", ["especies en la", "playa Pozo Lizas"])]: tx(s, x, 5.45, 1.8, n, 72, N, SH); tx(s, x + 1.7, 5.62, 2.4, t, 20, N)
rect(s, 8.45, 5.2, 4.883, 2.3, AM); tx(s, 8.7, 5.45, 1.6, "¿?", 72, N, SH); tx(s, 10.3, 5.62, 2.9, ["en la desembocadura:", "no hallamos conteo"], 19, N)
tx(s, .6, 7.1, 7.7, "Caira Fernández (2014); Pizarro-Neyra (2015). Foto propia. Informe, 1.1", 12, G)

# 4 marco legal
s = nueva("FFFFFF"); foto(s, "pelicano_osmore", 9.35, 1.5, 3.983, 6.0, .52, .5); tt(s, .6, .3, 10.7, "Normas que se aplican al humedal", 37); logo(s); linea(s, .6, 1.5, 8.35, N, .03)
for i, (a, b, k) in enumerate([("Ley 28611", ["Los humedales son", "ecosistemas frágiles"], N), ("Ley 27446", ["Las obras necesitan antes", "una evaluación ambiental"], N), ("D. S. 004-2014-MINAGRI", ["El pelícano peruano", "está En Peligro"], FU), ("D. S. 006-2021-MINAM", ["La ANA lleva el Inventario", "Nacional de Humedales"], N)]):
    y = 1.6 + i * 1.02; tx(s, .6, y + .27, 3.9, a, 21, N); tx(s, 4.6, y + .1, 4.4, b, 22, k); linea(s, .6, y + .97, 8.35, N if i == 3 else "C9C9C9", .03 if i == 3 else .015)
tx(s, .6, 5.85, 8.4, ["También: Ley 29763, fauna silvestre; D. S. 004-2015-MINAM, Estrategia", "Nacional de Humedales; D. S. 004-2017-MINAM, límites de calidad del agua."], 17, G)
rot(s, 9.35, 7.12, 3.983, "Pelícano peruano en el Osmore. Foto propia.", z=13); tx(s, .6, 7.1, 8, "El sitio no es un área protegida. Informe, 1.2", 12, G)

# 5 objetivos
s = nueva("FFFFFF"); logo(s); tt(s, .6, .4, 10.6, ["Establecer la línea base de aves de la", "desembocadura con cuatro monitoreos"], 38); linea(s, .6, 1.95, 12.15, N, .03)
for i, (t, d) in enumerate([("Listar", ["especies, abundancia, residencia y conservación"]), ("Medir", ["la diversidad de los cuatro monitoreos"]), ("Describir", ["zonas, alimentación y uso al anochecer"]), ("Identificar", ["aves migratorias y amenazas"]), ("Proponer", ["valores de referencia y un protocolo"])]):
    y = 2.2 + i * .95; tx(s, .6, y, 3.4, t, 38, N, SH); tx(s, 3.95, y + .15, 7.6 if i < 3 else 6.0, d, 23, N)
cabe(s, "ostrero", 11.35, 7.3, 3.3, 3.1); tx(s, .6, 7.1, 8, "Informe, 1.3. Ostrero: foto propia.", 12, G)

# 6 área
s = nueva(); im(s, f"{MA}/mapa_zonas_chicha.jpg", 0, 0, W); tt(s, .6, .4, 4.6, ["Un humedal", "en medio de", "la ciudad"], 42, B); tx(s, .62, 5.05, 4.9, ["Seis zonas. El barraje y el muro no se", "dibujan: no se tomó su posición con GPS.", "Triángulos: las dos estaciones fijas,", "a 82 metros una de otra."], 17, B); tx(s, .62, 6.8, 4.6, ["Imagen: Esri, Maxar, Earthstar Geographics", "(otra fecha). Informe, 2.1"], 12, B); logo(s)

# 7 cuatro monitoreos
s = hoja("Cuatro monitoreos en tres meses"); X = [2.35 + i * 2.64 for i in range(4)]
for i, f in enumerate(["cuad_oct", "garzas_cuadricula_oct", None, "cuad_dic"]):
    if f: foto(s, f, X[i], 1.3, 2.5, 1.5, .5, .5, id_="t")
    else: rect(s, X[i], 1.3, 2.5, 1.5, "ECECEC"); cabe(s, "gallineta1", X[i] + .8, 2.65, 1.2, 1.1); tx(s, X[i] + 1.45, 1.75, 1.05, ["Sin foto en", "el informe"], 13, G)
    rect(s, X[i], 2.8, 2.5, .95, TC[i]); tx(s, X[i] + .12, 2.86, .8, str(i + 1), 46, N, SH); tx(s, X[i] + .85, 2.93, 1.7, [FE[i], MO[i]], 19, N)
for j, (n, v) in enumerate([("Hora", ["06:00–09:00", "16:00–18:00", "No registrada", "16:30–17:00\ny 18:30–19:00"]), ("Zonas", ["Las seis", "Sin barraje ni muro", "Sin playa ni muro", "Sin barraje ni muro"]), ("Fotos", ["15", "90", "89 y un video", "57"]), ("Aire", ["19,8 °C", "21,2 °C", "24,7 °C", "24,4–24,7 °C"]), ("Marea", ["Subiendo", "Subiendo", "Bajando", "Bajando"])]):
    y = 3.92 + j * .61; tx(s, .6, y + .12, 1.8, n, 19, G); linea(s, .6, y + .6, 12.2)
    for i in range(4): k = v[i].split("\n"); tx(s, X[i] + .1, y + (.12 if len(k) == 1 else .02), 2.5, k, 19 if len(k) == 1 else 15.5, N)
pie(s, "2.3 y 3.2", "Aire y marea: modelo Open-Meteo, no medidos en campo. Del 21 de diciembre solo hay dato del anochecer; del 4, a horas supuestas.")

# 8 conteo
s = nueva("FFFFFF"); foto(s, "cuad_dic", 0, 0, 8.0, H, .0, .5); rect(s, 8.0, 0, .12, H, AM); tt(s, 8.5, 1.45, 4.6, ["Cada foto se", "contó por", "cuadros"], 38); logo(s)
for i, (n, t) in enumerate([("12", ["cuadros por foto: tres", "filas y cuatro columnas"]), ("1", ["foto por grupo y zona:", "la que muestra más aves"]), ("0", ["fotos sumadas, para no", "contar dos veces un ave"])]):
    y = 3.5 + i * 1.08; tx(s, 8.5, y, 1.2, n, 50, N, SH); tx(s, 9.75, y + .1, 3.4, t, 19, N)
rot(s, 0, 7.12, 5.9, "La laguna, 21 de diciembre: unas 330 aves en la fila B. Foto propia.", z=14); tx(s, 8.5, 7.1, 4.28, "Informe, 3.1", 12, G, al="r")

# 9 control
s = hoja("¿Cuánto puede fallar el conteo?", "Los grupos grandes del 21 de diciembre se contaron dos veces"); foto(s, "detector_mar", 0, 1.55, W, 2.35, .3, .5)
for j, (n, a, b_, p) in enumerate([("Gaviotas, laguna", "190", "216", "+14 %"), ("Rayadores", "110", "112", "+2 %"), ("Cormoranes", "20", "20", "0 %"), ("Banco junto al mar", "320", "344", "+8 %"), ("Banco del puente", "390", "402", "+3 %"), ("Gaviotas, playa", "300", "354", "+18 %")]):
    y = 4.45 + j * .43; tx(s, .6, y, 3, n, 18, N); linea(s, .6, y + .38, 6.7)
    for x, v, co in ((3.6, a, N), (4.85, b_, N), (6.1, p, FU if j == 5 else N)): tx(s, x, y, 1.15, v, 18, co, al="r")
for x, v in ((3.6, "Primero"), (4.85, "Segundo"), (6.1, "Diferencia")): tx(s, x, 4.12, 1.15, v, 16, G, al="r")
tx(s, 7.9, 4.05, 5.2, "±25 %", 74, N, SH); tx(s, 7.92, 5.32, 5.0, ["es el margen que se usa en los grupos", "densos o lejanos: cubre el 18 % hallado.", "Ambos conteos se hicieron con el mismo", "asistente de IA (Claude)."], 19, N)
pie(s, "3.5", "Arriba, el detector sobre el banco junto al mar; tiende a contar de más. Los otros monitoreos no tienen segundo conteo.")

# 10 parte 2
s = nueva(); foto(s, "puente_noche", 0, 0, W, 4.55, .5, .5, id_="p2"); rect(s, 0, 4.55, W, 2.95, N); tx(s, .6, 4.75, 5.6, "Parte 2", 88, FU, SH); tt(s, .62, 6.25, 5.8, "Los resultados", 40, B)
tx(s, 6.6, 4.95, 6.4, ["Qué especies hay", "Qué se vio en cada monitoreo", "Cuántas aves, en qué zonas y qué tan diversas", "Qué pasa al anochecer"], 22, B, ls=1.25); tx(s, 6.6, 7.05, 6.2, "Informe, capítulo 4", 14, "C9C9C9"); logo(s)

# 11 especies   1 = registrada; 2 = contada dentro de un grupo sin separar
SP = [("dominicana", "Gaviota dominicana", "1200"), ("belcher", "Gaviota de Belcher", "1200"), ("gris", "Gaviota gris", "1000"), ("andina", "Gaviota andina", "1000"), ("rayador", "Rayador negro", "0001"), ("cormoran", "Cormorán", "1111"), ("pelicano", "Pelícano peruano", "1011"),
      ("garza", "Garza nívea", "1111"), ("gazul", "Garza azul", "1110"), ("huaco", "Huaco", "1110"), ("pato", "Pato colorado", "1120"), ("garg", "Pato gargantilla", "1020"), ("gallineta", "Gallineta", "1222"), ("gallareta", "Gallareta andina", "1222"),
      ("ostrero", "Ostrero", "1000"), ("zarapito", "Zarapito", "1100"), ("vuelve", "Vuelvepiedras", "1000"), ("gallinazo", "Gallinazo", "1000"), ("paloma", "Paloma", "1000"), (None, "Garza grande", "0010")]
SP = [(a, n, "2222" if a in ("dominicana", "belcher") else ("1022" if a == "gris" else m)) for a, n, m in SP]
s = hoja("20 especies de 11 familias", "15 son residentes; el pelícano peruano está En Peligro")
for k, (a, n, m) in enumerate(SP):
    x = .6 + (k % 7) * 1.76; y = 1.5 + (k // 7) * 1.78
    if a: cabe(s, a, x + .85, y + 1.02, 1.35, 1.0)
    else: tx(s, x, y + .42, 1.7, ["sin foto,", "por confirmar"], 14, G, al="c")
    tx(s, x - .02, y + 1.06, 1.76, n, 13.5, FU if a == "pelicano" else N, al="c")
    for t in range(4):
        if m[t] != "0": z = rect(s, x + .39 + t * .24, y + 1.36, .2, .2, TC[t]) if m[t] == "1" else rect(s, x + .39 + t * .24, y + 1.36, .2, .2, "FFFFFF")
        if m[t] == "2": z.line.color.rgb = c(TC[t]); z.line.width = Pt(2.25)
for t in range(4): rect(s, 11.35, 5.2 + t * .3, .2, .2, TC[t]); tx(s, 11.65, 5.14 + t * .3, 1.6, FE[t], 15, N)
z = rect(s, 11.35, 6.4, .2, .2, "FFFFFF"); z.line.color.rgb = c(G); z.line.width = Pt(2); tx(s, 11.65, 6.33, 1.6, ["Grupo contado", "sin separar"], 13, G)
pie(s, "4.1 y 4.3", "Colores: monitoreo en que se registró. Probable y fuera de la lista: gaviota de Franklin. Rayador: B. Dupont, CC BY-SA 2.0.")

# 12 monitoreo 1
s, h_ = cab(1, "Mañana del 12 y 13 de octubre", "De 06:00 a 09:00 h. Se cubrieron las seis zonas."); foto(s, "cuad_oct", 6.55, 1.5, 6.783, 6.0, .5, .45); h_()
for i, (a, n, v) in enumerate([("dominicana", "Gaviotas", 125), ("pato", "Patos", 95), ("gallineta1", "Gallinetas y gallareta", 43), ("garza", "Garzas y huaco", 13), ("cormoran", "Cormoranes", 12), ("pelicano", "Pelícano peruano", 1), ("zarapito", "Otras cinco especies", 5)]):
    y = 1.72 + i * .62; b_ = max(.05, 1.5 * v / 125); cabe(s, a, .95, y + .55, .95, .56); tx(s, 1.6, y + .12, 2.6, n, 19, N); rect(s, 4.15, y + .1, b_, .36, AM); tx(s, 4.25 + b_, y + .1, .8, str(v), 20, N)
tx(s, .6, 6.05, 3, "294", 64, N, SH); tx(s, 2.75, 6.2, 3.7, ["aves de 18 especies:", "80 en la laguna, 70 en el barraje"], 18, N); rot(s, 9.3, 7.12, 4.033, "La laguna, 12 de octubre. Foto propia.", z=14); tx(s, .6, 7.12, 5, "Informe, tabla 6 y anexo D", 12, G)

# 13 monitoreo 2
s, h_ = cab(2, "Tarde del 27 de octubre", "De 16:00 a 18:00 h. Cuatro zonas: sin barraje ni muro."); foto(s, "garzas_cuadricula_oct", 0, 1.5, W, 4.15, .5, .42); h_(); rect(s, 0, 5.65, W, 1.85, TU); tx(s, .6, 5.75, 3, "83", 76, N, SH); tx(s, .62, 6.8, 3.0, "aves, sobre todo garzas", 19, N)
for i, (a, n, v) in enumerate([("garza", "Garzas y huaco", 33), ("gallineta1", ["Gallinetas y", "gallareta"], 27), ("belcher", "Gaviotas", 19), ("cormoran", "Cormoranes", 2), ("pato", "Pato colorado", 1), ("zarapito", "Zarapito", 1)]):
    x = [3.75, 5.65, 7.6, 9.35, 10.7, 12.1][i]; cabe(s, a, x + .42, 6.62, .8, .8); tx(s, x + .9, 5.95, .8, str(v), 27, N, SH); tx(s, x, 6.68, 1.65, n, 15, N)
rot(s, 6.9, 5.27, 6.433, "Garzas níveas buscando alimento en la boca del cauce. Foto propia.", z=14); tx(s, .62, 7.17, 3, "Informe, tabla 6 y anexo D", 12, N); 

# 14 monitoreo 3
s, h_ = cab(3, "Mañana del 4 de diciembre", "Hora no registrada. Cuatro zonas: sin playa ni muro."); h_(); rect(s, 9.35, 1.5, 3.983, 6.0, LI)
for j, (a, n, v, k) in enumerate([("gallineta1", ["Gallinetas y", "gallaretas*"], "~143", 14), ("dominicana", "Gaviotas", "~130", 13)]):
    y = 1.7 + j * 1.75; tx(s, .6, y + .02, 2.2, v, 46, N, SH); tx(s, .62, y + .85, 2.1, n, 18, N)
    for i in range(k): cabe(s, a, 3.35 + (i % 7) * .8, y + .72 + (i // 7) * .75, .72, .66)
for i, (a, n, v) in enumerate([("garza", "Garzas y huaco", 15), ("pato", "Patos", 13), ("cormoran", "Cormoranes", 5), ("pelicano", "Pelícanos", 2)]): x = .6 + i * 2.15; cabe(s, a, x + .45, 6.12, .95, .9); tx(s, x + 1.05, 5.37, 1, str(v), 34, N, SH); tx(s, x, 6.18, 2.1, n, 17, N)
tx(s, .6, 6.68, 8.6, ["Filas grandes: un dibujo = 10 aves. *Se contaron de lejos y parte pudo ser rayador", "negro: falta revisar esas fotos. Informe, tabla 6, 4.10 y 5.3"], 13, G)
tx(s, 9.7, 1.7, 3.4, "~308", 64, N, SH); tx(s, 9.72, 2.72, 3.4, ["aves; unas 274", "en la laguna"], 20, N)
for i, (v, t) in enumerate([("4", ["aves muertas, una de", "ellas un pelícano"]), ("1", ["pelícano juvenil con", "un ala caída"]), ("5", ["perros sueltos en", "el barraje"])]): tx(s, 9.7, 3.8 + i * 1.12, .7, v, 48, N, SH); tx(s, 10.5, 3.92 + i * 1.12, 2.7, t, 19, N)

# 15 monitoreo 4
s, h_ = cab(4, "Tarde y anochecer del 21 de diciembre", "De 16:30 a 17:00 y de 18:30 a 19:00 h. Cuatro zonas: sin barraje ni muro."); foto(s, "puente_tarde", 0, 1.5, W, 2.9, .0, .25); h_(); tx(s, .6, 4.6, 3, "~338", 60, N, SH); tx(s, .62, 5.55, 2.6, ["aves por la tarde,", "97 % en la laguna"], 19, N)
for i, (a, n, v) in enumerate([("dominicana", "Gaviotas", "~190"), ("rayador", "Rayador negro", "~110"), ("cormoran", "Cormoranes", "~20"), ("garza", "Garzas níveas", "~10"), ("gallineta1", "Gallinetas", "~7"), ("pelicano", "Pelícano", "1")]):
    x = 3.35 + (i % 3) * 1.98; y = 4.5 + (i // 3) * 1.28; cabe(s, a, x + .42, y + .85, .85, .8); tx(s, x + .92, y + .12, 1.1, v, 25, N, SH); tx(s, x, y + .9, 1.95, n, 16, N)
rect(s, 9.35, 4.4, 3.983, 3.1, N); foto(s, "mar_noche", 9.35, 4.4, 3.983, 1.0, .3, .3, id_="t4"); tx(s, 9.65, 5.45, 3.6, "~710", 62, FU, SH); tx(s, 9.67, 6.42, 3.5, ["aves posadas en la laguna", "al anochecer"], 18, B)
tx(s, .6, 7.14, 8.6, "Fotos: banco del puente, tarde; banco del mar (~320), anochecer. ~: ±25 %. Rayador: B. Dupont, CC BY-SA 2.0. Informe, 4.2 y 4.8", 12, G)

# 16 abundancia
s = hoja("En diciembre hubo cerca del doble de aves", "Frente a la mañana de octubre. Solo tres zonas: por eso 294 baja a 156."); rect(s, 0, 1.55, .6, 1.0, AM); rect(s, 12.73, 1.55, .603, 1.0, FU)
for i, v in enumerate(["156", "74", "~306", "~338"]): x = .6 + i * 3.033; rect(s, x, 1.55, 3.04, 1.0, TC[i]); tx(s, x + (0 if i == 0 else .15), 1.72, 1.9, v, 36, N, SH); tx(s, x + 1.85, 1.74, 1.2, [FE[i], MO[i]], 18, N)
for k, (a, n, v) in enumerate([("dominicana", "Gaviotas", [71, 18, 130, 190]), ("rayador", "Rayador negro", [0, 0, 0, 110]), ("gallineta1", ["Gallinetas y", "gallaretas*"], [18, 27, 143, 7]), ("pato", "Patos", [50, 1, 13, 0]), ("garza", "Garzas y huaco", [5, 26, 13, 10])]):
    x = .6 + k * 2.47; tx(s, x, 2.75, 2.3, n, 20, N); linea(s, x, 6.98, 2.2, N, .02); cabe(s, a, x + .62, 4.4, 1.2, .95)
    for i, q in enumerate(v):
        hh = q * 3.1 / 190
        if q: rect(s, x + i * .55, 6.98 - hh, .5, hh, TC[i])
        tx(s, x + i * .55 - .1, 6.98 - hh - .32, .7, str(q), 16, N, al="c")
pie(s, "4.2", "Desde 100, ±25 %. *4 de diciembre, por revisar. No se dibujan cormoranes (10, 2, 5, 20), pelícano (1, 0, 2, 1) ni paloma (1).")

# 17 zonas
s = hoja("Las aves se concentraron en la laguna", "De las tres zonas comunes, la laguna reunió el 51 %, 69 %, 90 % y 97 % de las aves"); ZO = ["Barraje", ["Río arriba", "del puente"], "Laguna", "Cauce", "Playa", "Muro"]; rect(s, 4.55, 1.5, 5.25, 5.42, "F1F1F1")
for j, z in enumerate(ZO): tx(s, 2.75 + j * 1.75, 1.62 if isinstance(z, list) else 1.75, 1.75, z, 18, N, al="c")
for i, fila in enumerate([[70, 63, 80, 13, 41, 27], [None, 0, 51, 23, 8, None], [2, 29, 274, 3, None, None], [None, 10, 328, 0, None, None]]):
    y = 2.8 + i * 1.12; rect(s, .6, y - .42, .14, .84, TC[i]); tx(s, .9, y - .34, 1.9, [FE[i], MO[i]], 19, N)
    for j, v in enumerate(fila):
        cx = 3.625 + j * 1.75
        if v is None: tx(s, cx - .8, y - .19, 1.7, "no se contó" if (i, j) != (3, 4) else "solo de noche", 16, "6A6A6A", al="c"); continue
        d = max(.0, 1.1 * math.sqrt(v / 328)); 
        if v: liso(s.shapes.add_shape(9, I(cx - d / 2), I(y - d / 2), I(d), I(d)), TC[i])
        g_ = v >= 40; tx(s, cx - .6 if (g_ or not v) else cx + d / 2 + .05, y - .19, 1.2, ("~" if v > 200 else "") + str(v), 20, N, al="c" if (g_ or not v) else "l")
pie(s, "4.4", "Fondo gris: las tres zonas que se comparan. Área del círculo proporcional a las aves. El 27 de octubre, además, un huaco en la orilla.")

# 18 diversidad
s = hoja("Más aves, pero menos diversidad"); tx(s, 10.0, 1.3, 3.0, "Índice de Shannon", 18, G, al="c"); tx(s, 2.55, 1.3, 5, "De cada 10 aves", 18, G)
for i, (li, sh, si) in enumerate([(["dominicana"] * 5 + ["pato"] * 3 + ["gallineta1", "cormoran"], "1,34", "0,67"), (["gallineta1"] * 4 + ["garza"] * 4 + ["dominicana"] * 2, "1,35", "0,70"), (["gallineta1"] * 5 + ["dominicana"] * 4 + ["pato"], "1,14", "0,60"), (["dominicana"] * 6 + ["rayador"] * 3 + ["cormoran"], "1,06", "0,57")]):
    y = 1.72 + i * 1.12; rect(s, 0, y, 2.35, 1.04, TC[i]); tx(s, .6, y + .2, 1.75, [FE[i], MO[i]], 19, N); rect(s, 2.35, y, 7.5, 1.04, "F4F4F4"); tx(s, 10.0, y + .14, 3.0, sh, 46, N, SH, "c")
    for k, a in enumerate(li): cabe(s, a, 2.85 + k * .72, y + .94, .66, .84)
tx(s, .6, 6.3, 12.4, ["Los cuatro valores son bajos. Baja más cuando pocos grupos dominan: el 21 de diciembre,", "gaviotas y rayadores sumaron el 89 %. Solo ese día difirió de los dos monitoreos de octubre."], 20, N)
pie(s, "4.5 y 4.6", "Nats; tres zonas, 15 grupos. Hutcheson: p = 0,0009 y 0,005 (límite 0,0083). Simpson: 0,67; 0,70; 0,60; 0,57. Rayador: B. Dupont.")

# 19 alimentación
s = nueva("FFFFFF"); tt(s, .6, .3, 7.8, ["Las tardes tuvieron más", "aves que comen peces"], 36); logo(s)
for i, v in enumerate([(44, 46, 10), (38, 24, 38), (51, 42, 7), (2, 56, 42)]):
    y = 2.75 + i * .92; rect(s, .6, y, .14, .72, TC[i]); tx(s, .88, y + .02, 1.5, [FE[i], MO[i]], 17, N); x = 2.3
    for q, co, tc in zip(v, ("CFCFCF", "8F8F8F", N), (N, N, B)):
        w = q * 5.9 / 100; rect(s, x, y, w, .72, co)
        if q > 5: tx(s, x - .1, y + .2, w + .2, f"{q}" + (" %" if q > 7 else ""), 18, tc, al="c")
        x += w
for x, co, t in ((2.3, "CFCFCF", ["Plantas e", "invertebrados"]), (4.55, "8F8F8F", ["De todo:", "gaviotas"]), (6.35, N, ["Peces: garzas,", "rayador, cormorán"])): rect(s, x, 2.08, .22, .22, co); tx(s, x + .3, 1.98, 2.0, t, 15, N)
tx(s, .6, 6.45, 7.7, "En la tarde de octubre las garzas buscaban alimento; en la de diciembre casi todas las aves descansaban.", 17, N); tx(s, .6, 7.14, 7.8, "Dieta general, no medida. 21 dic: 2 % plantas. Rayador: B. Dupont, CC BY-SA 2.0. Informe, 4.7", 12, G); rect(s, 8.75, 1.5, 4.583, 6.0, "EFEFEF")
for a, n, y, w in (("garza", "Garzas, 27 oct", 3.05, 2.1), ("rayador", "Rayador, 21 dic", 4.95, 2.3), ("cormoran", "Cormorán, 21 dic", 7.05, 1.4)): cabe(s, a, 10.0, y + .1, w, 1.5); tx(s, 11.2, y - .75, 2.1, n.split(", ")[0], 21, N); tx(s, 11.2, y - .38, 2.1, n.split(", ")[1], 18, G)

# 20 anochecer
s = nueva("FFFFFF"); foto(s, "mar_tarde", 0, 1.4, 6.6, 3.0, .3, .4, id_="a"); foto(s, "mar_noche", 6.733, 1.4, 6.6, 3.0, .3, .3, id_="b"); tt(s, .6, .3, 10.7, "Al anochecer la laguna duplica sus aves", 37); logo(s); rot(s, 0, 4.02, 4.6, "Banco del mar, por la tarde: 0 aves", z=18); rot(s, 6.733, 4.02, 4.9, "El mismo banco, 18:45 h: ~320 aves", z=18, col=N, fondo=FU)
for i, (n, a, b_) in enumerate([("Banco del mar", 0, 320), ("Banco del puente y agua vecina", 328, 390)]):
    y = 4.75 + i * .98; tx(s, .6, y, 4.5, n, 19, N); rect(s, .6, y + .36, max(.04, a * 4.6 / 400), .22, "BDBDBD"); rect(s, .6, y + .62, b_ * 4.6 / 400, .22, FU); tx(s, .75 + a * 4.6 / 400, y + .31, 1.5, ("~" if a else "") + str(a) + "  tarde", 15, G); tx(s, .75 + b_ * 4.6 / 400, y + .57, 1.8, f"~{b_}  anochecer", 15, N)
tx(s, 7.6, 4.62, 5.6, [[("~330", "9A9A9A"), ("  a  ", N, 28, BA), ("~710", FU)]], 58, N, SH); tx(s, 7.62, 5.6, 5.5, ["aves posadas en la laguna: es un dormidero.", "En la playa había otras 300 gaviotas, que no se", "suman. Fue una sola tarde: falta repetirlo."], 19, N)
pie(s, "4.8", "21 de diciembre, ±25 %. Con esa luz no se distinguen las especies. Fotos propias.")

# 21 especies de interés
s = nueva("FFFFFF"); rect(s, 0, 0, 6.1, H, N); im(s, "pelicano", .35, 1.0, 5.5); tt(s, .6, 4.3, 5.3, ["El pelícano está", "En Peligro"], 40, B); tx(s, .62, 5.75, 5.2, ["Se vio en tres de los cuatro monitoreos.", "El 4 de diciembre hubo uno muerto y otro", "enfermo; no se sabe la causa."], 19, B); logo(s); tt(s, 6.6, 1.35, 6.2, "También interesan", 30)
for i, (a, t, d) in enumerate([("rayador", "Rayador negro", ["Visitante: unas 110 aves, solo el", "21 de diciembre."]), ("zarapito", "Zarapito y vuelvepiedras", ["Vienen del hemisferio norte.", "Uno o dos, solo en octubre y en la playa."]), (None, "Gaviota de Franklin", ["Probable, vista el 21 de diciembre.", "Falta una foto cercana para confirmarla."])]):
    y = 2.1 + i * 1.62
    if a == "zarapito": cabe(s, a, 7.0, y + 1.2, 1.0, 1.05); cabe(s, "vuelve", 7.98, y + 1.2, .85, .9)
    elif a: cabe(s, a, 7.45, y + 1.25, 1.7, 1.2)
    else: foto(s, "dic_franklin", 6.62, y + .1, 1.7, 1.2, .5, .5)
    tt(s, 8.6, y + .1, 4.4, t, 22); tx(s, 8.6, y + .53, 4.5, d, 18, G)
tx(s, 6.6, 7.1, 6.18, "Fotos propias; rayador: B. Dupont, CC BY-SA 2.0. Informe, 4.9 y 4.10", 12, G)

# 22 parte 3
s = nueva(N); foto(s, "am_losa", 0, 0, 7.0, H, .3, .5, id_="p3"); tx(s, 7.5, 1.35, 5.6, "Parte 3", 84, LI, SH); tt(s, 7.52, 2.9, 5.4, ["Qué significa", "y qué hacer"], 42, B); tx(s, 7.52, 4.65, 5.6, ["Rayador, patos y otros humedales", "Amenazas y límites del estudio", "Conclusiones y propuestas", "Video de la laguna en 3D"], 22, B, ls=1.25); tx(s, 7.52, 7.05, 5, "Informe, capítulos 5 y 6", 14, "C9C9C9"); logo(s)

# 23 rayador
s = nueva(FU); poli(s, [(9.0, 0), (W, 0), (W, H), (8.1, H)], K); tt(s, .6, .35, 8, ["El rayador negro llegó", "en su época"], 42); im(s, "rayador", 1.35, 2.3, 6.5)
for x, y, w, t, a in [(5.9, 2.05, 2.6, "Lomo negro", (6.0, 2.45, 5.0, 3.1)), (.45, 4.75, 1.6, ["Vientre", "blanco"], (1.05, 4.7, 1.75, 3.95)), (4.6, 5.25, 3.6, ["Alas más largas", "que la cola"], (6.3, 5.2, 7.25, 3.62))]: tx(s, x, y, w, t, 20, N); flecha(s, a)
im(s, f"{MA}/ruta_rayador_v3.png", 9.05, 1.05, 4.2); tx(s, 9.0, 5.85, 4.1, ["Un rayador marcado en el río", "Manu bajó por la costa hasta", "Chile. El Osmore está en esa ruta."], 18)
tx(s, .6, 6.1, 7.6, ["Ya se vio en Pozo Lizas en 2015. En Ite se contaron 157, 128", "y 569 en tres censos: 110 es un grupo normal para la zona."], 18, N); tx(s, .6, 6.93, 7.4, ["Davenport et al. (2016); Pizarro-Neyra (2015); Vizcarra (2008).", "Foto: B. Dupont, Brasil, CC BY-SA 2.0. Informe, 5.1 y 5.2"], 12, N); logo(s)

# 24 patos
s = hoja("Los patos pasaron de 50 a ninguno"); y = 1.25
for i, v in enumerate([50, 1, 13, 0]):
    hh = 1.12 if v == 50 else .58; rect(s, 0, y, 2.35, hh, TC[i]); tx(s, .6, y + (.38 if v == 50 else .13), 1.7, FE[i], 20, N); linea(s, 2.35, y + hh - .015, 10.983)
    for k in range(v): cabe(s, "pato" if not (v == 50 and k >= 36) else "garg", 2.8 + (k % 25) * .355, y + (.52 + (k // 25) * .52), .35, .42)
    tx(s, 11.75, y + (.2 if v == 50 else -.03), 1.3, ("~" if v == 13 else "") + str(v), 40 if v == 50 else 32, N, SH, "r"); y += hh + .05
foto(s, "cauce_oct", 0, 4.4, 4.7, 2.6, id_="k"); foto(s, "am_cauce", 4.8, 4.4, 3.9, 2.6, .5, .5, id_="k"); rot(s, 0, 6.62, 4.1, "   27 de octubre: huellas de máquinas", z=16); rot(s, 4.8, 6.62, 3.5, "21 de diciembre: sigue removido", z=16)
tx(s, 9.05, 4.4, 4.0, ["Coincide con la remoción", "del tramo entre los puentes,", "pero no prueba la causa.", "", "El 21 de diciembre no se", "contó el barraje, donde en", "octubre había otros 45."], 20, N)
pie(s, "5.1", "Tres zonas comunes. Un dibujo por pato: en octubre, 36 colorados y 14 gargantillas; el 4 de diciembre no se separaron. Fotos propias.")

# 25 otros estudios
s = hoja("Cinco días no equivalen a un año de visitas", "Especies de aves registradas en humedales y playas de la costa")
for i, (n, d, v, co, a) in enumerate([("Osmore", "5 días, 2026", 20, FU, "pelicano"), ("Pozo Lizas, Ilo", "Pizarro-Neyra (2015)", 28, "D0D0D0", "ostrero"), ("Valle bajo de Ilo", "un año, visitas mensuales", 78, "D0D0D0", "gallineta1"), ("Santa Rosa, Lima", "ciclo anual", 89, "D0D0D0", "garza"), ("Ite, Tacna", "área mucho mayor", 126, "D0D0D0", "garg")]):
    y = 1.65 + i * .88; tx(s, .6, y + .04, 3.1, n, 21, N); tx(s, .6, y + .4, 3.1, d, 15, G); w = v * 7.6 / 126; rect(s, 3.75, y + .04, w, .7, co); tx(s, 3.75 + w + .15, y + .1, 1.2, str(v), 34, N, SH)
foto(s, "dic_bandada_playa", 9.85, 1.55, 3.483, 2.4, .5, .5); rot(s, 9.85, 3.57, 3.483, "Gaviotas en la playa, 21 dic", z=15); tx(s, .6, 6.2, 12.2, ["La diferencia de esfuerzo explica buena parte. La diversidad (1,06 a 1,35) también", "es menor que en el arbustal de Santa Rosa (2,46)."], 21, N); pie(s, "5.2", "Caira Fernández (2014); Apeño y Aponte (2022); Vizcarra (2008).")

# 26 amenazas
s = nueva("FFFFFF"); logo(s); tt(s, .6, .3, 10, "Siete amenazas en el mismo lugar", 37)
for f, x, y, w, h, fx, fy, t in [("cauce_oct", 0, 1.4, 6.6, 2.75, .5, .5, "Cauce removido"), ("am_banistas", 6.7, 1.4, 3.27, 2.75, .6, .2, "Bañistas"), ("am_bolsas", 10.07, 1.4, 3.263, 2.75, .7, .5, "Residuos"), ("am_llantas", 0, 4.25, 3.25, 2.75, .7, .0, "Vehículos"), ("am_algas", 3.35, 4.25, 3.25, 2.75, .5, .5, "Algas")]: foto(s, f, x, y, w, h, fx, fy, id_="m"); rot(s, x, y + h - .38, len(t) * .145 + .3 + (.35 if x == 0 else 0), ("   " if x == 0 else "") + t, z=19)
rect(s, 6.7, 4.25, 6.633, 2.75, LI); tx(s, 6.95, 4.35, 1.2, "5", 64, N, SH); tx(s, 8.0, 4.52, 5, ["perros sueltos en el barraje,", "donde en octubre había 45 patos"], 19, N); tx(s, 6.95, 5.35, 1.2, "4", 64, N, SH); tx(s, 8.0, 5.52, 5.2, ["aves muertas el 4 de diciembre,", "sin causa conocida"], 19, N); tx(s, 6.95, 6.3, 6.2, ["En Sudáfrica las aves huyeron, en promedio, a", "73,5 m de una persona; aquí estaban a pocos metros."], 16, N)
pie(s, "5.3", "Los efectos vienen de la bibliografía; no se midieron. Coetzer y Bouwman (2017). Fotos propias, 27 de octubre y 21 de diciembre.")

# 27 limitaciones
s = hoja("Límites del estudio", z=37); foto(s, "dic_rayadores", 0, 1.35, W, 3.3, .5, .22); rect(s, 0, 4.25, 8.9, .4, N); tx(s, .6, 4.31, 8.2, "21 de diciembre: rayadores oscuros y gaviotas blancas, vistos de lejos", 16, B)
for i, (a, d) in enumerate([("Pocos días", ["Cuatro monitoreos sin", "repetir; hora, marea y", "fecha cambian juntas"]), ("Esfuerzo desigual", ["De 6 horas a media hora;", "no se anotó cuántas", "personas observaban"]), ("Conteos estimados", ["±25 % en los grandes;", "los dos conteos, con", "la misma IA"]), ("Aves en bandada", ["No son independientes:", "los valores de p", "son optimistas"])]): x = .6 + i * 3.12; tt(s, x, 4.95, 3.1, a, 21); tx(s, x, 5.45, 3.05, d, 20, N)
pie(s, "5.4", "Además, el GPS del celular falló en 3 de 14 fotos del 21 de diciembre.")

# 28 conclusiones
s = hoja("Conclusiones", z=40); foto(s, "mar_noche", 0, 5.3, W, 2.2, .3, .35, id_="c"); rect(s, 0, 5.3, 6.3, 2.2, N); tx(s, .6, 5.42, 5.6, "~710", 66, FU, SH); tx(s, .62, 6.45, 5.6, "aves al anochecer: la laguna es un dormidero", 20, B)
for i, (a, t, d) in enumerate([("pelicano", "20 especies, la mayoría residentes", ["El pelícano peruano está", "En Peligro"]), ("dominicana", "Más aves en diciembre", ["~306 y ~338, frente a", "156 y 74 en octubre"]), ("rayador", "Menos diversidad el 21 de diciembre", ["Llegaron ~110 rayadores;", "Shannon bajó de 1,34 a 1,06"]), ("gallineta1", "Las aves se juntaron en la laguna", ["97 % el 21 de diciembre;", "los patos ya no estaban"])]):
    x = .6 + (i % 2) * 6.3; y = 1.3 + (i // 2) * 1.95; cabe(s, a, x + .85, y + 1.6, 1.65, 1.45); tt(s, x + 1.9, y + .12, 4.3, t, 23) if len(t) < 25 else tt(s, x + 1.9, y + .12, 4.3, [t[:t.rfind(" ", 0, 24)], t[t.rfind(" ", 0, 24) + 1:]], 23); tx(s, x + 1.9, y + (.55 if len(t) < 25 else .87), 4.3, d, 19, G)
tx(s, .62, 7.08, 5.6, "Tres zonas; ~: ±25 %. Rayador: B. Dupont, CC BY-SA 2.0. Informe, 6.1", 12, "C9C9C9")

# 29 línea base
s = hoja("La línea base para comparar en el futuro"); tx(s, .6, 1.72, 3.6, ["Laguna, cauce y río", "arriba del puente"], 18, G)
for i, a in enumerate(["pato", "garza", "gallineta1", "rayador"]): rect(s, 4.3 + i * 2.26, 1.3, 2.26, 1.55, TC[i]); cabe(s, a, 5.43 + i * 2.26, 2.12, 1.25, .75); tx(s, 4.3 + i * 2.26, 2.18, 2.26, [FE[i], MO[i]], 17, N, al="c")
rect(s, 0, 2.85, W, .85, "EFEFEF")
for j, (n, v, z) in enumerate([("Aves", "156 74 ~306 ~338", 34), ("Índice de Shannon", "1,34 1,35 1,14 1,06", 24), ("Aves en la laguna", "51_% 69_% 90_% 97_%", 24), ("Aves que comen peces", "10_% 38_% 7_% 42_%", 24), ("Laguna al anochecer", "no_medido no_medido no_medido ~710", 24), ("Aves muertas", "sin_registro sin_registro 4 ninguna_en_fotos", 24)]):
    y = 2.85 if j == 0 else 3.7 + (j - 1) * .64; tx(s, .6, y + (.24 if j == 0 else .16), 3.7, n, 21, N); linea(s, 0, y + (.85 if j == 0 else .63), W, "D5D5D5")
    for i, q in enumerate(v.split()): w_ = q[0] in "ns"; tx(s, 4.3 + i * 2.26, y + (.12 if j == 0 else .2 if w_ else .11), 2.26, q.replace("_", " "), 17 if w_ else z, G if w_ else N, SH if j == 0 else BA, al="c")
pie(s, "6.2", "Describe un trimestre, no un año. La tabla del informe incluye además los grupos y el índice de Simpson.")

# 30 recomendaciones
s = nueva("FFFFFF"); foto(s, "maqueta_franja_chicha", 0, 0, W, H, .5, .5, id_="r"); rect(s, 0, 0, 5.3, 1.95, "FFFFFF"); tt(s, .6, .3, 4.6, ["Proteger donde", "descansan"], 38); logo(s)
def nota_(x, y, w, t, d, a=None):
    if a: flecha(s, a, N, 5)
    rect(s, x, y, w, .5 + .33 * len(d), N); tt(s, x + .15, y + .07, w - .2, t, 21, B); tx(s, x + .15, y + .47, w - .2, d, 17, B)
nota_(4.9, 5.5, 3.9, "60 a 100 m sin ingreso", ["Alrededor de los dos bancos"])
nota_(5.6, .25, 3.1, "Playa", ["Sin vehículos ni perros", "sueltos; hacer limpiezas"], (6.6, 1.3, 6.4, 2.0))
nota_(10.0, 2.95, 3.05, "Cauce", ["Exigir estudio ambiental", "y restaurar las pozas"], (10.4, 3.0, 9.15, 1.75))
nota_(.3, 4.7, 3.3, "Humedal", ["Al Inventario Nacional; plan", "de la Municipalidad y la ANA"], (3.5, 5.2, 4.3, 4.6))
nota_(9.75, 5.6, 3.3, "Aves muertas", ["No tocarlas; avisar a", "SENASA y SERFOR"])
rect(s, 0, 7.08, W, .42, N); tx(s, .6, 7.16, 12.3, "Distancia de Yorio y Quintana (1996), en la Patagonia: falta ajustarla aquí. Maqueta 3D propia, sin escala. Informe, 6.3", 13, B)

# 31 próximos monitoreos
s = hoja("Contar cada mes, por lo menos hasta abril"); X0, AN = 3.3, 1.19
rect(s, X0 + 4 * AN, 1.3, 4 * AN, 3.35, "E9E9E9")
for i, m in enumerate("set oct nov dic ene feb mar abr".split()): tx(s, X0 + i * AN, 1.38, AN, m, 20, N, al="c")
for i, (a, n, x, y) in enumerate([("rayador", "Rayador negro", 0, 8), (None, ["Gaviota de Franklin,", "por confirmar"], .7, 6.63), ("zarapito", ["Zarapito y", "vuelvepiedras"], 0, 7)]):
    yy = 1.95 + i * .82; rect(s, X0 + x * AN, yy + .1, (y - x) * AN, .5, "A9A9A9"); tx(s, .6, yy + (.18 if isinstance(n, str) else .05), 2.7, n, 18, N)
    if a: cabe(s, a, X0 + 6.1 * AN, yy + .75, 1.4, .85)
for d, co in zip((1.4, 1.87, 3.12, 3.67), TC): rect(s, X0 + d * AN - .05, 1.85, .1, 2.45, co)
tx(s, X0 + 1.0 * AN, 4.33, 3.7, "Los cuatro monitoreos", 17, N, al="c"); tx(s, X0 + 4 * AN, 4.33, 4 * AN, "Falta observar", 17, N, al="c")
for x, t, d in ((.6, "6:00 y 16:00", ["Las seis zonas, siempre en", "el mismo orden"]), (6.9, "Al anochecer", ["Los dos bancos, 25 minutos después", "de la puesta del sol"])): tx(s, x, 4.98, 6, t, 42, N, SH); tx(s, x, 5.85, 6.0, d, 23, N)
pie(s, "5.1 y 6.3", "Barras: época esperada (Davenport et al., 2016; Minhuey et al., 2023; Pulido y Bermúdez, 2018). Rayador: B. Dupont, CC BY-SA 2.0.")

# 32 video
s = nueva()
if VID: s.shapes.add_movie(VID, 0, 0, I(W), I(H), poster_frame_image=POS, mime_type="video/mp4")
else: im(s, POS or f"{F_}/maqueta_franja_chicha.jpg", 0, 0, W)
# 33 referencias
s = hoja("Referencias"); m = (len(REFS) + 1) // 2
for x, r in ((.6, REFS[:m]), (6.95, REFS[m:])):
    q = tx(s, x, 1.25, 5.85, r, 12, N)
    for p in q.text_frame.paragraphs:
        p.space_after = Pt(4)
        for e in p.runs: e.font.bold = False
tx(s, .6, 7.15, 12, "Datos, tablas y fotos propias: Informe final de monitoreo de aves del Osmore, 2026, con la lista completa de fuentes. Aire y marea: Open-Meteo.", 12, G)
prs.save(SAL)
