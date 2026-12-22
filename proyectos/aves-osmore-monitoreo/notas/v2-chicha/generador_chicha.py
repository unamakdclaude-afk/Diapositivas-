"""Deck v2 «Aves del río Osmore», estilo afiche chicha (negro + neón, Shrikhand y Barlow).
Uso: python3 generador_chicha.py salida.pptx [video.mp4 poster.jpg]   · Textos y notas verificados con el informe final de aves del Osmore, 2026."""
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
def cred(s, t, col="B9B9C2", x=.6, y=7.12, w=12.1, al="l"): tx(s, x, y, w, t, 12, col, al=al)
def rayos(n, cols, cx, cy, f=36):
    z = 1600, 900; g = Image.new("RGB", (z[0] * 2, z[1] * 2), "#" + K); d = ImageDraw.Draw(g); a, b = cx / W * z[0] * 2, cy / H * z[1] * 2
    for i in range(f):
        v = [2 * math.pi * (i + k) / f for k in (0, 1)]; d.polygon([(a, b)] + [(a + 5000 * math.cos(q), b + 5000 * math.sin(q)) for q in v], fill="#" + cols[i % len(cols)])
    p = f"{TMP}/{n}.png"; g.resize(z, 1).save(p); return p

# 1 portada
s = nueva(); im(s, rayos("rayos", [K, F, K, L, K, T], 6.67, 6.3), 0, 0, W); poli(s, [(0, 0), (W, 0), (W, 3.35), (0, 4.0)], K)
tx(s, .6, .42, 10, ["Las aves", "del río Osmore"], 82, Y, SH, sh=F); tx(s, .65, 2.98, 7, "Ilo, octubre a diciembre de 2026", 22); tx(s, 9.75, 2.98, 3.45, "Foto del rayador: B. Dupont, CC BY-SA 2.0", 12, "B9B9C2")
tx(s, 9.75, 1.2, 3.45, ["Daniel Paul Pinto Sotomayor", "Sebastian Otto Yañez Doroshenko", "Yordan Edy Ccama Choquegonza", "Clinton Elmer Huaraya Mamani", [("Docente: Milko Raúl Rivera Campano", L)], [("Gestión Ambiental", L)]], 14.5, ls=1.08)
for a in [("garza", .4, 4.2, 3.0), ("belcher", 2.95, 4.05, 2.95), ("huaco", 5.85, 4.0, 2.2), ("andina", 7.7, 3.95, 2.75), ("garg", 10.35, 4.1, 2.45, 0, True), ("rayador", 3.85, 5.3, 4.3), ("pelicano", 8.1, 5.65, 3.9)]: im(s, *a)
logo(s)
# 2 el vacío
s = nueva(); foto(s, "osmore_desembocadura", 0, 0, W, H); tx(s, .6, .4, 10.6, ["¿Y aquí quién", "ha contado?"], 66, Y, SH, sh=K)
poli(s, [(0, 5.15), (W, 4.6), (W, H), (0, H)], K)
for x, n, a, b, col in [(.6, "78", "especies en el", "valle bajo de Ilo", T), (4.75, "28", "especies en la", "playa Pozo Lizas", L), (8.95, "¿?", "especies en la", "desembocadura", F)]:
    tx(s, x, 5.42 if x < 8 else 5.12, 2.4, n, 80 if x < 8 else 92, col, SH); tx(s, x + (1.78 if x < 8 else 1.98), 5.62, 2.55, [a, b], 21)
cred(s, "Caira Fernández (2014); Pizarro-Neyra (2015). No encontramos ningún conteo centrado en la desembocadura. Foto propia."); logo(s)
# 3 preguntas
s = nueva(); tx(s, .6, .3, 10, "Cuatro preguntas", 60, B, SH)
for i, (q, col, n, w, fl) in enumerate([(["¿Qué", "aves hay?"], Y, "garza", 2.95, 0), (["¿Cambió la", "diversidad?"], T, "ostrero", 2.6, 0), (["¿Dónde", "se juntan?"], L, "andina", 2.55, 0), (["¿Qué las", "molesta?"], F, "pelicano", 3.2, 1)]):
    a, b = i * W / 4, (i + 1) * W / 4; k = .55; poli(s, [(a + (k if i else 0), 1.45), (b + (k if i < 3 else 0), 1.45), (b - (k if i < 3 else 0), H), (a - (k if i else 0), H)], col)
    tx(s, a + .55 - i * .02, 1.85, 3.2, q, 34, K, SH); cabe(s, n, a + 1.62, 7.15, w, 3.1, bool(fl))
    tx(s, a + (.32 if i else .55), 2.98, 1.4, str(i + 1), 80, B, SH, sh=K)
logo(s)
# 4 mapa
s = nueva(); im(s, f"{MA}/mapa_zonas_chicha.jpg", 0, 0, W); tx(s, .6, .4, 5.6, ["Aquí", "contamos"], 64, Y, SH, sh=F)
tx(s, .65, 5.75, 4.2, ["Triángulos: nuestros dos puntos fijos.", "También contamos en el barraje y en el", "muro del malecón, sin GPS."], 17)
cred(s, "Imagen: Esri, Maxar, Earthstar Geographics (otra fecha).", B, w=5); logo(s)
# 5 zonas y turnos
s = nueva(T); tx(s, .6, .35, 10.8, "Tres zonas siempre contadas", 48, K, SH)
X = [5.35, 7.05, 8.75, 10.45]; rect(s, 0, 2.62, W, 2.43, K)
for x, d, m in zip(X, ["12–13 oct", "27 oct", "4 dic", "21 dic"], ["mañana", "tarde", "mañana", "tarde"]): tx(s, x - .8, 1.2, 1.6, [d, m], 19, K, al="c")
for i, (z, v) in enumerate([("Barraje", "70 – 2 –"), ("Río arriba del puente", "63 0 29 10"), ("Laguna", "80 51 ~274 ~328"), ("Cauce", "13 23 3 0"), ("Playa", "41 8 – –"), ("Muro del malecón", "27 – – –")]):
    y = [1.93, 2.78, 3.5, 4.3, 5.2, 5.88][i]; dn = 1 <= i <= 3; tx(s, .6, y + (.1 if i != 2 else .06), 4, z, 24 if i != 2 else 30, B if dn else K)
    for x, n in zip(X, v.split()): tx(s, x - .85, y, 1.7, n, 32 if i != 2 else 40, (Y if i == 2 else B) if dn else K, SH, "c")
cabe(s, "garza", 12.42, 5.3, 1.6, 2.0); tx(s, .6, 6.55, 11.5, "En diciembre, 9 de cada 10 aves de esas tres zonas estaban en la laguna.", 24, K)
cred(s, "Los turnos se comparan solo con la franja negra. Guion: no se contó. La playa del 21 dic se recorrió solo al anochecer. Informe final, 2026.", K); logo(s)
# 6 método
s = nueva(L); r = rect(s, 5.2, 1.4, 7.63, 5.74, B); r.rotation = 2.5; g = im(s, f"{F_}/cuad_dic.jpg", 5.32, 1.52, 7.39, 2.5)
tx(s, .6, .35, 9, "Cuadro por cuadro", 58, K, SH)
for i, t in enumerate([["Cada foto,", "en 12 cuadros"], ["Ampliar y contar", "cada grupo"], ["Quedarse con", "la foto que da más"]]):
    y = 1.6 + i * 1.72; tx(s, .55, y, 1.2, str(i + 1), 88, F, SH, sh=K); tx(s, 1.75, y + .32, 3.3, t, 24, K)
foto(s, "dic_rayadores", 9.35, 4.75, 3.55, 2.32, rot=-4, borde=.09); tx(s, 9.3, 4.2, 3.4, "Ampliada", 28, Y, SH, sh=K, rot=-4)
cred(s, "Las fotos no se suman: la misma ave puede salir en varias. Laguna, 21 dic 2026. Fotos propias.", K); logo(s)
# 7 segundo conteo
s = nueva(Y); tx(s, .6, .35, 10.6, "¿Y si contamos mal?", 62, K, SH); im(s, f"{F_}/detector_mar.jpg", 0, 1.55, W)
rect(s, 0, 4.2, W, .1, F); tx(s, .55, 4.62, 6.4, "0 a 18 %", 88, F, SH, sh=K)
tx(s, 6.95, 4.6, 6.2, ["de diferencia entre el primer", "y el segundo conteo del", "21 de diciembre"], 25, K); tx(s, 6.95, 5.92, 6.2, "La mayor: gaviotas en la playa, 300 y 354", 20, K)
tx(s, .6, 6.52, 12.4, "Usamos un margen de ±25 %. Los dos conteos se hicieron con el mismo asistente de IA (Claude).", 20, K)
cred(s, "Arriba, las marcas del detector al anochecer: tiende a contar de más. Los otros turnos no tienen segundo conteo. Informe final de aves del Osmore, 2026.", K); logo(s)
# 8 especies
s = nueva(F); tx(s, .6, .28, 7, "20 especies", 66, Y, SH, sh=K); tx(s, 6.35, .42, 5, ["15 residentes, 4 que van y", "vienen y la paloma"], 21, K)
SP = [[("garza", "Garza nívea"), ("gazul", "Garza azul"), ("huaco", "Huaco"), ("cormoran", "Cormorán"), ("gallineta", "Gallineta común"), ("gallareta", "Gallareta andina")],
      [("garg", "Pato gargantilla"), ("pato", "Pato colorado"), ("ostrero", "Ostrero"), ("pelicano", "Pelícano peruano"), ("zarapito", "Zarapito trinador"), ("vuelve", "Vuelvepiedras")],
      [("andina", "Gaviota andina"), ("gris", "Gaviota gris"), ("belcher", "Gaviota de Belcher"), ("dominicana", "Gaviota dominicana"), ("rayador", "Rayador negro"), ("paloma", "Paloma"), ("gallinazo", "Gallinazo cabeza roja")]]
for j, fila in enumerate(SP):
    n = len(fila); base = [3.02, 4.82, 6.6][j]; an = (W - .7) / (n + (.55 if j == 1 else 0)); x = .35
    for a, b in fila:
        w = an * (1.55 if a == "pelicano" else {"dominicana": 1.2, "gallinazo": 1.24, "belcher": 1.14}[a] if a in ("dominicana", "gallinazo", "belcher") else .855 if j == 2 else 1); cx = x + w / 2; x += w; pe = a == "pelicano"
        cabe(s, a, cx, base - (.05 if pe else 0), w - .3, 1.62 if pe else 1.36); tx(s, cx - w / 2, base + .03, w, "Pelícano, En Peligro" if pe else b, 18 if pe else 15, B if pe else K, al="c")
cred(s, "La 20.ª, sin foto: garza grande, por confirmar. 11 familias. Pelícano: En Peligro en el Perú (D. S. 004-2014-MINAGRI). Rayador: B. Dupont, CC BY-SA 2.0.", K); logo(s)
# 9 cuántas
s = nueva(); tx(s, .6, .35, 10.8, "En diciembre hubo más aves", 50, Y, SH)
SER = [("Gaviotas", [71, 18, 130, 190], B, "belcher"), ("Rayador negro", [0, 0, 0, 110], F, "rayador"), ("Gallinetas y gallaretas*", [18, 27, 143, 7], L, "gallineta"), ("Patos", [50, 1, 13, 0], Y, "garg"), ("Otras", [17, 28, 20, 31], T, "huaco")]
cd = CategoryChartData(); cd.categories = list("abcd")
for n, v, *_ in SER: cd.add_series(n, [q or None for q in v])
CX, CW, CB, ESC = .6, 8.1, 6.25, 4.35 / 345
gf = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_STACKED, I(CX), I(CB - 4.35), I(CW), I(4.35), cd); ch = gf.chart; ch.has_legend = False; ch.has_title = False; ch.font.size = Pt(12)
va = ch.value_axis; va.maximum_scale, va.minimum_scale = 345, 0; va.visible = False; va.has_major_gridlines = False; ch.category_axis.visible = False; ch.plots[0].gap_width = 34; ch.plots[0].overlap = 100
from lxml import etree
pa = ch._chartSpace.chart.plotArea; lay = pa.find(qn("c:layout")); 
if lay is None: lay = etree.SubElement(pa, qn("c:layout")); pa.insert(0, lay)
for k in list(lay): lay.remove(k)
ml = etree.SubElement(lay, qn("c:manualLayout"))
for k, v in [("layoutTarget", "inner"), ("xMode", "edge"), ("yMode", "edge"), ("x", "0"), ("y", "0"), ("w", "1"), ("h", "1")]: etree.SubElement(ml, qn("c:" + k)).set("val", v)
for q, (_, _, col, _) in zip(ch.plots[0].series, SER): q.format.fill.solid(); q.format.fill.fore_color.rgb = c(col)
for i, (n, d) in enumerate([("156", ["12–13 oct", "mañana"]), ("74", ["27 oct", "tarde"]), ("~306", ["4 dic", "mañana"]), ("~338", ["21 dic", "tarde"])]):
    x = CX + CW / 4 * i; v = [q[1][i] for q in SER]; tx(s, x, CB - sum(v) * ESC - .62, CW / 4, n, 36, B, SH, "c"); tx(s, x, CB + .08, CW / 4, d, 18, al="c"); ac = 0
    for q, k in zip(SER, v):
        if k >= 27: tx(s, x, CB - (ac + k / 2) * ESC - .15, CW / 4, ("~" if i > 1 and k > 100 else "") + str(k), 18, K, al="c")
        ac += k
for i, (n, _, col, a) in enumerate(SER): y = 1.75 + i * .97; cabe(s, a, 9.95, y + .88, 1.45, .88); tx(s, 10.85, y + (.02 if "y g" in n else .26), 2.45, ["Gallinetas y", "gallaretas*", [("*pudo haber rayadores", B, 14)]] if "y g" in n else n, 21, col)
cred(s, "Tres zonas comunes; ~ estimado ±25 %. *El 4 de diciembre, de lejos: por revisar. Rayador: B. Dupont, CC BY-SA 2.0."); logo(s)
# 10 rayador
s = nueva(L); poli(s, [(9.0, 0), (W, 0), (W, H), (8.1, H)], K); tx(s, .6, .35, 8, ["El rayador", "negro"], 74, K, SH); im(s, "rayador", 1.3, 2.85, 6.85)
tx(s, 4.75, 1.55, 3.6, [[("~110", F)]], 66, F, SH, sh=K); tx(s, 6.95, 1.85, 1.8, ["el 21 de", "diciembre"], 20, K)
for x, y, w, t, a in [(5.75, 2.72, 2.6, ["Lomo negro"], (5.65, 3.0, 4.8, 3.7)), (.45, 5.25, 1.6, ["Vientre", "blanco"], (1.05, 5.2, 1.75, 4.5)), (4.75, 5.72, 3.4, ["Alas más largas", "que la cola"], (6.55, 5.65, 7.2, 4.38))]:
    tx(s, x, y, w, t, 24, K, SH); fl = s.shapes.add_connector(1, *[I(v) for v in a]); fl.line.color.rgb = c(F); fl.line.width = Pt(5); ln = fl.line._get_or_add_ln(); q = ln.makeelement(qn("a:tailEnd"), dict(type="triangle", w="med", len="med")); ln.append(q)
im(s, f"{MA}/ruta_rayador_chicha.png", 9.05, 1.15, 4.2); tx(s, 9.0, 6.0, 4.1, ["La ruta de uno marcado.", "Está en la costa sobre todo", "de setiembre a abril."], 18)
tx(s, .6, 6.72, 7.4, "No es nuevo en Ilo: en 2015 ya se vio en Pozo Lizas.", 18, K); cred(s, "Davenport et al. (2016); Pizarro-Neyra (2015). Foto: B. Dupont, Brasil, CC BY-SA 2.0.", K, w=7.4); logo(s)
# 11 patos
s = nueva(); tx(s, .6, .3, 9, "¿Y los patos?", 66, L, SH)
for i in range(50): cabe(s, "pato" if i < 36 else "garg", .95 + (i % 13) * .77, 2.24 + (i // 13) * .59, .72, .52)
tx(s, 10.85, 1.7, 2.4, "50", 96, Y, SH); tx(s, 10.85, 2.98, 2.4, ["12–13 de octubre", [("36 colorados y", "B9B9C2")], [("14 gargantillas", "B9B9C2")]], 18)
rect(s, 0, 4.25, W, 3.25, F); im(s, "pato", .6, 4.72, 1.0); tx(s, 1.68, 4.45, 1, "1", 72, K, SH); tx(s, .6, 5.72, 2.4, "27 de octubre", 20, K)
for i in range(13): im(s, "pato", 2.75 + (i % 5) * .56, 4.5 + (i // 5) * .4, .53)
tx(s, 5.62, 4.45, 2.2, "~13", 72, K, SH); tx(s, 2.8, 5.72, 3, "4 de diciembre", 20, K); tx(s, 7.95, 4.25, 1.3, "0", 94, Y, SH, sh=K); tx(s, 7.5, 5.72, 2.1, "21 de diciembre", 20, K)
tx(s, .6, 6.22, 8.7, ["Removieron ese tramo, entre los puentes. Coincide, pero no prueba la causa.", "El 21 no se contó el barraje, que en octubre tenía otros 45."], 18, K)
foto(s, "am_cauce", 9.65, 4.25, 3.683, 3.25); rect(s, 9.65, 6.95, 3.683, .55, K); tx(s, 9.8, 7.04, 3.5, "El tramo, 21 de diciembre", 18, Y)
cred(s, "Tres zonas comunes. Fotos propias. Informe final de aves del Osmore, 2026.", K, w=8.8); logo(s)
# 12 diversidad
s = nueva(); tx(s, .6, .32, 10.8, "Más aves, menos variedad", 50, B, SH); rect(s, 0, 1.4, W, 2.75, Y); rect(s, 0, 4.15, W, 2.55, T)
for y, d, ps, sn, su in [(1.4, "12–13 de octubre: de cada 10 aves", ["belcher"] * 5 + ["garg"] * 3 + ["gallineta1", "huaco"], "1,34", "5 gaviotas, 3 patos, 1 gallineta y 1 de otro grupo"), (4.15, "21 de diciembre: de cada 10 aves", ["belcher"] * 6 + ["rayador"] * 3 + ["cormoran"], "1,06", "6 gaviotas, 3 rayadores y 1 de otro grupo")]:
    tx(s, .6, y + .14, 9, d, 24, K, SH)
    for i, a in enumerate(ps): cabe(s, a, 1.1 + i * .98, y + 1.95, .94 if a != "rayador" else 1.1, 1.15)
    tx(s, .6, y + 2.1, 9.8, su, 20, K); tx(s, 10.55, y + .5, 2.7, sn, 66, F if y < 2 else K, SH, sh=K if y < 2 else None); tx(s, 10.6, y + 1.55, 2.7, "índice de Shannon", 18, K)
tx(s, .6, 6.78, 12.4, "Shannon baja cuando pocos grupos mandan. Difícil que sea casualidad, aunque con menos gaviotas podría cambiar.", 17)
cred(s, "Redondeado; un dibujo por grupo. 27 oct: 1,35; 4 dic: 1,14 (no difiere de octubre). t de Hutcheson, p = 0,0009. Rayador: B. Dupont, CC BY-SA 2.0.", y=7.15); logo(s)
# 13 anochecer
s = nueva(); foto(s, "mar_tarde", 0, 0, W, 3.4, .5, 0); g = foto(s, "mar_noche", 0, 3.55, W, 3.95, .5, .75); rect(s, 0, 3.38, W, .18, L)
tx(s, .6, 1.62, 11, "Este banco, en la tarde: 0 aves", 48, B, SH, sh=K); tx(s, .65, 2.5, 9, "Un banco de grava de la laguna, con un bañista al lado", 24)
tx(s, .6, 3.8, 8, "Se va el sol y…", 36, T, SH, sh=K); tx(s, .5, 5.2, 7, "¡~320!", 130, Y, SH, sh=F)
poli(s, [(7.75, 5.3), (W, 5.12), (W, H), (7.4, H)], K); tx(s, 8.1, 5.38, 5.1, [[("El otro banco: ", B), ("~330 → ~390", T)], [("Toda la laguna: ", B), ("~330 → ~710", Y)]], 24, ls=1.1)
tx(s, 8.1, 6.33, 5.1, ["21 de diciembre, 16:30 a 17:00 y 18:45 h, ±25 %.", "Fue una sola tarde, y también cambió la hora.", "Fotos propias."], 16, ls=1.02); logo(s)
# 14 amenazas
s = nueva(); tx(s, .6, .32, 10, "¿Qué las molesta?", 60, F, SH)
foto(s, "am_banistas", .75, 1.75, 6.1, 3.85, .5, .1, -2, .1); foto(s, "cauce_oct", 7.45, 1.55, 5.2, 2.38, rot=2, borde=.09); foto(s, "am_llantas", 7.2, 4.3, 2.75, 1.95, .75, .0, -3, .08); foto(s, "am_bolsas", 10.25, 4.25, 2.7, 2.0, .8, .75, 3, .08)
for t, x, y, z, col, r in [("Gente junto al banco", 1.05, 4.82, 38, Y, -2), ("Huellas de máquinas", 7.75, 3.45, 28, L, 2), ("Y de llantas", 7.4, 5.68, 24, T, -3), ("Basura", 10.65, 5.68, 28, Y, 3)]: tx(s, x, y, 6, t, z, col, SH, sh=K, rot=r)
tx(s, .6, 6.1, 6.4, ["En Sudáfrica, las aves huyeron a 73,5 m (promedio).", "Aquí la gente estaba a metros del banco vacío."], 20); tx(s, 7.2, 6.48, 6, [[("4 de diciembre: ", F), ("5 perros sueltos. También", B)], "4 aves muertas, sin causa conocida."], 18)
cred(s, "Coetzer y Bouwman (2017). No medimos los efectos. Fotos propias, 27 de octubre y 21 de diciembre."); logo(s)
# 15 propuestas
s = nueva(); foto(s, "maqueta_franja_chicha", 4.5, 0, 8.833, H, .58, .5); tx(s, .6, .35, 4, ["No entrar", "donde", "descansan"], 45, Y, SH)
for i, (t, d, col) in enumerate([("Cauce", "Estudio ambiental y pozas", T), ("Humedal", "Al Inventario Nacional", L), ("Aves muertas", "No tocar: SENASA y SERFOR", F), ("Playa", "Sin vehículos ni perros", Y)]): y = 2.75 + i * 1.04; tx(s, .6, y, 3.8, t, 28, col, SH); tx(s, .6, y + .46, 3.85, d, 18)
tx(s, 4.95, .3, 6.5, ["Franja libre:", "60 a 100 m"], 40, B, SH, sh=K)
cred(s, "Ley 27446; D. S. 006-2021-MINAM.", y=6.74, w=3.88); cred(s, "Yorio y Quintana (1996), Patagonia, para", y=6.94, w=3.88); cred(s, "observar aves: falta ajustarla aquí.", y=7.14, w=3.8); tx(s, 8.4, 7.1, 4.7, "Maqueta 3D propia, sin escala", 14, B, al="r", sh=K); logo(s)
# 16 lo que falta
s = nueva(F); tx(s, .6, .35, 10.8, "Falta mirar el verano", 58, K, SH); X0, AN, Y0 = 3.05, 1.24, 1.5; rect(s, X0 + 4 * AN, Y0, W - X0 - 4 * AN, 3.75, Y)
for i, m in enumerate("set oct nov dic ene feb mar abr".split()): tx(s, X0 + i * AN, Y0 + .1, AN, m, 26, K, SH, "c")
for i, (a, n, x, y) in enumerate([("rayador", ["Rayador", "negro"], 0, 8), (None, ["Gaviota Franklin,", "por confirmar"], .7, 6.63), ("zarapito", ["Zarapito y", "vuelvepiedras"], 0, 7)]):
    yy = 2.08 + i * .88; rect(s, X0 + x * AN, yy + .12, (y - x) * AN, .55, K); tx(s, .6, yy + .08, 2.4, n, 19, K)
    if a: cabe(s, a, X0 + 6.1 * AN, yy + .85, 1.6, 1.0)
for d in (1.4, 1.87, 3.12, 3.67): rect(s, X0 + d * AN - .035, 2.05, .07, 2.9, L); 
tx(s, X0 + 1.05 * AN, 4.99, 3.6, "Nuestros 4 turnos", 19, K, al="c"); tx(s, X0 + 4 * AN, 4.68, 4 * AN, "Sin observar", 28, K, SH, "c"); rect(s, 0, 5.4, W, 2.1, K)
for x, t, d, col in [(.6, "Cada mes", ["por lo menos hasta abril"], Y), (4.3, "6:00 y 16:00", ["seis zonas; anotar marea", "y observadores"], T), (8.4, "Al anochecer", ["los dos bancos, 25 minutos", "después de la puesta del sol"], L)]: tx(s, x, 5.58, 4.6, t, 34, col, SH); tx(s, x, 6.18, 4.7, d, 20)
cred(s, "Barras: cuándo se espera cada ave (Davenport et al., 2016; Minhuey et al., 2023; Pulido y Bermúdez, 2018). Rayador: B. Dupont, CC BY-SA 2.0."); logo(s)
# 17 respuestas
s = nueva(); tx(s, .6, .25, 10, "Lo que encontramos", 52, B, SH); poli(s, [(0, 1.3), (7.7, 1.3), (6.9, 5.65), (0, 5.65)], T); poli(s, [(7.7, 1.3), (W, 1.3), (W, 3.5), (7.3, 3.5)], Y); poli(s, [(7.3, 3.5), (W, 3.5), (W, 5.65), (6.9, 5.65)], L); rect(s, 0, 5.65, W, 1.4, F)
tx(s, .5, 1.45, 7, "~710", 150, Y, SH, sh=K); tx(s, .6, 3.5, 6.5, "aves en la laguna, 21 dic, al anochecer", 25, K); foto(s, "mar_noche", 0, 4.12, 7.02, 1.53, .3, .28); poli(s, [(7.7 - .8 * 2.82 / 4.35, 4.12), (7.4, 4.12), (7.4, 5.65), (6.9, 5.65)], L)
tx(s, 7.95, 1.45, 5.2, "20 especies", 50, K, SH); tx(s, 7.95, 2.38, 4.0, ["Y más aves: de 156 y 74 en", "octubre a ~306 y ~338"], 20, K); cabe(s, "gris", 12.4, 3.45, 1.35, 1.2)
tx(s, 7.65, 3.7, 5.6, "Menos variedad", 38, K, SH); tx(s, 7.65, 4.45, 4.2, ["Shannon: de 1,34 a 1,06", "el 21 de diciembre"], 20, K); cabe(s, "dominicana", 12.35, 5.6, 1.4, 1.25)
tx(s, .6, 5.78, 10.8, "Amenazas: gente, máquinas y basura", 37, K, SH); tx(s, .62, 6.5, 10.5, "También vehículos y perros. Hubo cuatro aves muertas, sin causa conocida", 20, K); cabe(s, "ostrero", 12.35, 7.0, 1.5, 1.3)
cred(s, "Vale para octubre a diciembre de 2026, no para todo el año. De 156 a ~338: tres zonas. Diciembre, ±25 %. Foto: uno de los dos bancos, ~320 aves. Fotos propias."); logo(s)
# 18 video
s = nueva()
if VID: s.shapes.add_movie(VID, 0, 0, I(W), I(H), poster_frame_image=POS, mime_type="video/mp4")
else: im(s, POS or f"{F_}/maqueta_franja_chicha.jpg", 0, 0, W)
# 19 referencias
s = nueva(); tx(s, .6, .3, 8, "Referencias", 48, Y, SH); m = (len(REFS) + 1) // 2
for x, r in ((.6, REFS[:m]), (6.95, REFS[m:])):
    q = tx(s, x, 1.35, 5.85, r, 14)
    for p in q.text_frame.paragraphs:
        p.space_after = Pt(5)
        for e in p.runs: e.font.bold = False; e.font.name = "Barlow"
cabe(s, "vuelve", 12.0, 7.3, 1.5, 1.1); cred(s, "Datos y fotos: Informe final de aves del Osmore, 2026, con la lista completa de fuentes.", L); logo(s)
prs.save(SAL)
