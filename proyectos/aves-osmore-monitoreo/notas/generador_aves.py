"""Deck «Aves en la desembocadura del río Osmore» (16 diapositivas de contenido repartidas en 4 personas + cierre).
Uso: python3 generador_aves.py salida.pptx [video.mp4 poster.jpg]   · Datos: Informe final de aves del Osmore, 2026."""
import sys, os, random
AQUI = os.path.dirname(os.path.abspath(__file__)); PRO = os.path.dirname(AQUI); REPO = os.path.abspath(os.path.join(PRO, "..", ".."))
sys.path.insert(0, f"{REPO}/plantillas/generador-pptx")
import deck_base as D
from deck_base import text, foto, rect, hline, vline, notes, tabla, rgb, Inches, Pt, PP_ALIGN, MSO_ANCHOR
import numpy as np
from PIL import Image, ImageDraw
PILI, PILD = Image, ImageDraw
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION
F = f"{PRO}/material-de-apoyo/fotos-informe"; MAP = f"{PRO}/material-de-apoyo/mapas"
D.iniciar(F, curso="Escuela Profesional de Ingeniería Ambiental · Gestión Ambiental", tmp=os.environ.get("TMP_RECORTES", "/tmp/recortes_aves"))
SAL = sys.argv[1]; VID = sys.argv[2] if len(sys.argv) > 2 else None; POS = sys.argv[3] if len(sys.argv) > 3 else None
NEG, GRI, VER, OLI, VIO, CLA, BLA = "#1E1E1E", "#5A5A5A", "#2F5D46", "#5E6E2A", "#5B4B8A", "#C9C2B4", "#FFFFFF"
GAV = "#8D9896"  # gaviotas; rayador = NEG; gallinetas = OLI; patos = VIO; otras = CLA (mismo color en todo el deck)
C = PP_ALIGN.CENTER; R = PP_ALIGN.RIGHT; MED = MSO_ANCHOR.MIDDLE; BAJ = MSO_ANCHOR.BOTTOM
W = rgb(BLA)
def nueva(): return D.nueva("inst", motivo_pie=False)
def tit(s, t, txt, x=.55, w=12.2, y=1.15, size=34): D.titulo(s, t, txt, x=x, y=y, w=w, size=size)
def cred(s, t, txt, x=.55, w=11.8, y=7.03): text(s, x, y, w, .3, txt, size=12, color=rgb(GRI))
B = lambda x, **k: (x, dict(bold=True, **k))
def linea(s, x1, y1, x2, y2, col=NEG, g=1.75):
    l = s.shapes.add_connector(1, Inches(x1), Inches(y1), Inches(x2), Inches(y2)); l.line.color.rgb = rgb(col); l.line.width = Pt(g); return D.sin_sombra(l)
def marco(s, x, y, w, h, col=BLA, g=2.5):
    r = s.shapes.add_shape(1, Inches(x), Inches(y), Inches(w), Inches(h)); r.fill.background(); r.line.color.rgb = rgb(col); r.line.width = Pt(g); return D.sin_sombra(r)
def rc(nombre, caja, sal):
    """Recorte propio (fracciones x0, y0, x1, y1) para que se vea el ave nombrada."""
    im = Image.open(f"{F}/{nombre}").convert("RGB"); w, h = im.size; r = f"{D.TMP}/rc_{sal}.jpg"; im.crop([int(caja[0]*w), int(caja[1]*h), int(caja[2]*w), int(caja[3]*h)]).save(r, quality=95); return r
RAY = f"{F}/rayador_dupont.jpg"; HAY = os.path.exists(RAY); RAYF = (RAY, (.02, .5)) if HAY else (f"{F}/dic_rayadores_zoom.jpg", (.3, .6))
INF = "Informe final de aves del Osmore, 2026"

# ================= PERSONA 1 =================
s, t = nueva()                                                                                     # 1 portada
im = Image.open(D.crop("osmore_desembocadura.jpg", 13.333, 6.54, (.5, .55))).convert("RGBA"); w, h = im.size
ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for y in range(h): d.line([(0, y), (w, y)], fill=(20, 26, 24, int(205 * max(0, (y / h - .26) / .74) ** .62)))
pf = f"{D.TMP}/portada.jpg"; Image.alpha_composite(im, ov).convert("RGB").save(pf, quality=90)
s.shapes.add_picture(pf, 0, Inches(.96), Inches(13.333), Inches(6.54))
text(s, .55, 4.0, 12, 1.5, ["Aves en la desembocadura", "del río Osmore, Ilo"], size=48, bold=True, color=W, line=.92)
text(s, .55, 5.55, 12, .4, "Riqueza, abundancia y diversidad: línea base de octubre a diciembre de 2026", size=20, color=W)
text(s, .55, 6.22, 8.6, .8, ["Daniel Paul Pinto Sotomayor · Sebastian Otto Yañez Doroshenko", "Yordan Edy Ccama Choquegonza · Clinton Elmer Huaraya Mamani"], size=17, color=W)
text(s, 8.9, 6.22, 3.9, .8, ["Docente: Milko Raúl Rivera Campano", "Ilo, 2026"], size=17, color=W, align=R)
notes(s, "PERSONA 1. Buenos días. Somos… y entre octubre y diciembre salimos cinco días a contar las aves de la desembocadura del río Osmore, aquí en Ilo. "
 "Les vamos a contar qué aves hay, qué cambió entre octubre y diciembre, y algo que no esperábamos: lo que pasa cuando se va el sol. (25 s)")

s, t = nueva()                                                                                     # 2 por qué
foto(s, "osmore_laguna.jpg", 0, .96, 6.55, 6.54, (.5, .6))
tit(s, t, ["Un humedal dentro de Ilo,", "sin conteo propio de aves"], x=6.95, w=6.1, size=34)
text(s, 6.95, 2.5, 5.9, .9, "La laguna, el carrizal y la playa les dan agua dulce, comida y descanso a las aves en pleno desierto.", size=20)
tabla(s, t, 6.95, 3.65, 5.9, [["Dónde ya se contó", "Especies"], ["Valle bajo de Ilo, 2010–2011", "78"], ["Playa Pozo Lizas, Ilo, 2015", "28"], ["Humedal Santa Rosa, Lima", "89"], ["Desembocadura del Osmore", "Sin conteo"]], [4.3, 1.6], size=18, alto=.5, negrita_col0=False)
for c_ in s.shapes[-4].table.rows[4].cells if s.shapes[-4].has_table else []:
    for r_ in c_.text_frame.paragraphs[0].runs: r_.font.bold = True; r_.font.color.rgb = rgb(VER)
cred(s, t, ["Caira Fernández (2014); Pizarro-Neyra (2015); Apeño y Aponte (2022).", "«Sin conteo»: no encontramos ninguno centrado en este sitio. Foto propia."], x=6.95, w=6.1, y=6.6)
notes(s, "PERSONA 1. Esta foto es la laguna, con la ciudad al fondo. En pleno desierto, aquí hay agua dulce, carrizo y comida. "
 "En el valle bajo de Ilo se registraron 78 especies y en la playa Pozo Lizas 28, pero no encontramos ningún conteo centrado en la desembocadura. "
 "Un estudio de 2025, el de Aponte y otros, la incluyó entre once humedales de la costa, pero no para contar aves. Ese vacío es el que cubrimos. (45 s)")

s, t = nueva()                                                                                     # 3 preguntas
tit(s, t, "Cuatro preguntas para el mismo lugar")
q = [("ave_gaviota_andina.jpg", (.5, .5), "¿Qué aves hay\ny cuántas\nson?"), ("ave_pato_colorado.jpg", (.5, .5), "¿Cambió la\ndiversidad?"),
     ("dic_bandada_playa.jpg", (.5, .6), "¿Cómo usan\nel lugar?"), ("am_banistas.jpg", (.72, .2), "¿Qué las\namenaza?")]
for i, (f, fo, tx) in enumerate(q):
    x = .55 + (i % 2) * 6.25; y = 1.95 + (i // 2) * 2.52
    foto(s, f"preg{i}.jpg", x, y, 3.45, 2.38, fo, ruta=rc(f, (.45, .02, 1, .72), "ban3") if i == 3 else f"{F}/{f}"); text(s, x + 3.62, y, 2.6, 2.38, tx.split("\n"), size=24, bold=True, color=rgb(NEG), line=.98, anchor=MED)
cred(s, t, "Fotos propias, octubre y diciembre de 2026.")
notes(s, "PERSONA 1. Nuestro objetivo fue dejar una línea base: con qué comparar cuando alguien vuelva a contar. Lo ordenamos en cuatro preguntas. "
 "Qué aves hay y cuántas; si la diversidad cambió entre los turnos; cómo usan la laguna, el río y la playa; y qué las amenaza. Al final respondemos las cuatro. (35 s)")

s, t = nueva()                                                                                     # 4 mapa
mp = f"{MAP}/mapa_zonas_osmore.png"
if not os.path.exists(mp): mp = os.environ.get("MAPA_PROV", f"{F}/osmore_desembocadura.jpg")
D.encajar(s, mp, .3, 1.03, 9.05, 6.4, "izq")
tit(s, t, ["Río, laguna y", "playa en pocos", "cientos de", "metros"], x=9.6, w=3.6, size=32)
text(s, 9.6, 3.45, 3.4, 3.0, [[B("E-1"), ", en la orilla del cauce, y ", B("E-2"), ", junto al puente, son nuestros dos puntos fijos"], "También contamos en el barraje y en el muro del malecón, sin posición GPS"], size=20, line=1.05)
for p in s.shapes[-1].text_frame.paragraphs: p.space_after = Pt(12)
cred(s, t, ["Imagen: Esri, Maxar, Earthstar Geographics.", "No es de los días de conteo: la laguna", "cambia de forma."], x=9.6, w=3.0, y=6.52)
notes(s, "PERSONA 1. Estamos en la boca del río. Los triángulos son nuestros dos puntos fijos: E-1 en la orilla del cauce y E-2 junto al puente vehicular, a 82 metros uno del otro. "
 "Sigan el agua de derecha a izquierda: pasa bajo el puente del tren y el de los autos, esa parte la llamamos río arriba del puente; se junta en la laguna, y sale al mar por el cauce. Abajo está la playa. "
 "Son seis zonas: estas cuatro, más el barraje y el muro del malecón, cuya posición no registramos con GPS. "
 "Ahora mi compañero explica cómo contamos. (50 s)")

# ================= PERSONA 2 =================
s, t = nueva()                                                                                     # 5 turnos y zonas
tit(s, t, "Solo tres zonas se contaron en los cuatro turnos")
X0, Y0, CW, CH = 3.75, 2.68, 2.25, .55
col = [("12–13 oct", "Mañana"), ("27 oct", "Tarde"), ("4 dic", "Mañana"), ("21 dic", "Tarde")]
for j, (a, b) in enumerate(col): text(s, X0 + j * CW, 1.98, CW, .7, [[B(a, size=20)], b], size=16, align=C, color=rgb(NEG), line=.95)
fil = [("Barraje", [70, None, 2, None]), ("Río arriba del puente", [63, 0, 29, 10]), ("Laguna", [80, 51, "~274", "~328"]), ("Cauce", [13, 23, 3, 0]), ("Playa", [41, 8, None, None]), ("Muro del malecón", [27, None, None, None])]
def tono(v):
    v = int(str(v).strip("~")); k = min(1, (v / 328) ** .6); a, b = (233, 238, 233), (47, 93, 70); return "#%02x%02x%02x" % tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3)), k
for i, (n, vs) in enumerate(fil):
    y = Y0 + i * (CH + .06) + (.09 if i else 0) + (.09 if i > 3 else 0); com = 1 <= i <= 3
    text(s, .55, y, 3.05, CH, n, size=20, bold=com, anchor=MED, color=rgb(NEG if com else GRI))
    for j, v in enumerate(vs):
        if v is None: text(s, X0 + j * CW, y, CW - .06, CH, "sin contar", size=16, italic=True, align=C, anchor=MED, color=rgb(GRI))
        else:
            c, k = tono(v); rect(s, X0 + j * CW, y, CW - .06, CH, c); text(s, X0 + j * CW, y, CW - .06, CH, str(v), size=20, bold=True, align=C, anchor=MED, color=rgb(BLA if k > .5 else NEG))
marco(s, .42, Y0 + CH + .06 + .03, 12.32, 3 * (CH + .06) + .06, NEG, 2.25)
text(s, .55, 6.6, 12.2, .4, "Los turnos se comparan solo con las tres zonas del recuadro.", size=18, color=rgb(NEG))
cred(s, t, f"Aves contadas por zona y turno. La playa del 21 de diciembre se recorrió solo al anochecer. {INF}.")
notes(s, "PERSONA 2. Salimos cinco días, en cuatro turnos: dos de mañana y dos de tarde. No siempre pudimos cubrir las seis zonas. "
 "Por eso, para que la comparación sea justa, usamos solo las tres que se contaron las cuatro veces: río arriba del puente, laguna y cauce. "
 "Miren la fila de la laguna: en diciembre casi todas las aves están ahí, el 90 % el día 4 y el 97 % el 21. (50 s)")

s, t = nueva()                                                                                     # 6 cuadrícula
foto(s, "cuad_dic.jpg", 0, .96, 8.7, 6.54, (.5, .5))
tit(s, t, ["Contamos sobre", "la foto, cuadro", "por cuadro"], x=9.1, w=4.0, size=34)
pasos = [("1", "Varias fotos por zona, cada una en 12 cuadros"), ("2", "Ampliar y contar cada grupo; los densos, por franjas"), ("3", "Quedarse con la foto que da más aves de cada grupo")]
for i, (n, tx) in enumerate(pasos):
    y = 3.2 + i * 1.05; text(s, 9.1, y - .08, .5, .7, n, size=32, bold=True, color=rgb(VER)); text(s, 9.62, y, 3.45, .95, tx, size=19, line=1.0)
text(s, 9.1, 6.3, 4.0, .7, "Las fotos no se suman: la misma ave puede salir en varias.", size=17, color=rgb(NEG), bold=True, line=1.0)
cred(s, t, "Laguna, 21 dic 2026. Foto propia.", x=9.1, w=4.0, y=7.08)
notes(s, "PERSONA 2. Dividimos cada foto en 12 cuadros, tres filas por cuatro columnas, y contamos ampliando la imagen; donde el grupo era muy denso, lo contamos por franjas verticales. "
 "Aquí las aves están en la fila B: unas 330 sobre el banco de grava y a su alrededor. Como una misma ave puede salir en varias fotos, no las sumamos: "
 "de cada grupo tomamos la foto donde se ven más. (45 s)")

s, t = nueva()                                                                                     # 7 error
from scipy import ndimage as ndi                                                                   # marcas del detector al doble de tamaño, en su mismo sitio
im_ = PILI.open(f"{F}/detector_mar.jpg").convert("RGB"); a_ = np.asarray(im_).astype(int); roj = (a_[..., 0] > 150) & (a_[..., 0] - a_[..., 1] > 75) & (a_[..., 0] - a_[..., 2] > 60)
la_, n_ = ndi.label(ndi.binary_closing(roj, iterations=1)); ce = [c for c, z in zip(ndi.center_of_mass(roj, la_, range(1, n_ + 1)), ndi.sum(roj, la_, range(1, n_ + 1))) if z >= 4]
im_ = im_.resize((im_.width * 2, im_.height * 2), 3); dr = PILD.Draw(im_)
for yy, xx in ce: dr.ellipse([xx * 2 - 8, yy * 2 - 8, xx * 2 + 8, yy * 2 + 8], fill="#E8432E", outline="white", width=2)
det = "/tmp/det7.jpg"; im_.save(det, quality=90); print("marcas", len(ce))
foto(s, "detector_mar.jpg", 0, .96, 13.333, 2.6, (.5, .5), ruta=det)
tit(s, t, "El segundo conteo difirió 18 % como máximo", y=3.68)
tabla(s, t, .55, 4.42, 7.6, [["Conteo del 21 de diciembre", "Primero", "Segundo", "Diferencia"], ["Gaviotas en la laguna, tarde", "190", "216", "+14 %"], ["Rayadores en la laguna, tarde", "110", "112", "+2 %"], ["Aves en el banco del mar, 18:45 h", "320", "344", "+8 %"], ["Gaviotas en la playa, 18:38 h", "300", "354", "+18 %"]], [4.1, 1.1, 1.15, 1.25], size=16, alto=.46, negrita_col0=False)
for sh_ in s.shapes:
    if sh_.has_table:
        for c_ in sh_.table.rows[4].cells:
            for r_ in c_.text_frame.paragraphs[0].runs: r_.font.bold = True; r_.font.color.rgb = rgb(VER)
text(s, 8.6, 4.42, 4.2, 2.4, [[B("Todas caben en el ±25 %"), " que usamos para los grupos de más de 100 aves."], ["Los dos conteos se hicieron con apoyo de una IA (Claude): ", B("no son del todo independientes"), "."], "Los otros turnos no tienen segundo conteo."], size=18, line=1.03)
for p in s.shapes[-1].text_frame.paragraphs: p.space_after = Pt(8)
cred(s, t, f"Arriba, cada punto es una marca del detector automático; a veces marca dos veces la misma ave. Se muestran 4 de los 6 grupos. {INF}.")
notes(s, "PERSONA 2. ¿Qué tan bien contamos? Repetimos el conteo de los grupos grandes del 21 de diciembre. Los de la tarde, en otra foto; los del anochecer, con un programa que marca las aves de forma automática, como en esta imagen. "
 "La diferencia más grande fue 18 %, y cabe en el margen de 25 % que usamos. Somos transparentes en algo: los dos conteos se hicieron con apoyo de una inteligencia artificial, "
 "así que no son del todo independientes, y los turnos anteriores no tienen segundo conteo. (45 s)")

s, t = nueva()                                                                                     # 8 especies
tit(s, t, "20 especies, la mayoría residentes")
esp = [("rayadores", "Rayador negro"), ("pelicano", "Pelícano peruano"), ("gaviota_gris", "Gaviota gris"), ("gaviota_andina", "Gaviota andina"), ("cormoran", "Cormorán"), ("huaco", "Huaco"), ("gaviota_dominicana", "Gaviota dominicana"),
 ("garza_nivea", "Garza nívea"), ("garza_azul", "Garza azul"), ("gallineta", "Gallineta común"), ("gallareta", "Gallareta andina"), ("pato_colorado", "Pato colorado"), ("pato_gargantilla", "Pato gargantilla"), ("gaviota_belcher", "Gaviota de Belcher"),
 ("ostrero", "Ostrero"), ("zarapito", "Zarapito trinador"), ("vuelvepiedras", "Vuelvepiedras"), ("gallinazo", "Gallinazo"), ("paloma", "Paloma doméstica")]
CAJA = {"vuelvepiedras": (.2, .38, .72, .9), "gallareta": (.2, .4, .75, .78), "gaviota_dominicana": (.52, .25, 1, .95), "pato_gargantilla": (.4, .2, 1, .78), "cormoran": (.2, .25, .8, .85), "huaco": (.2, .1, .9, .85)}
for k, (f, n) in enumerate(esp):
    x = .55 + (k % 7) * 1.76; y = 1.88 + (k // 7) * 1.67
    if f == "rayadores": foto(s, "rayador", x, y, 1.68, 1.29, RAYF[1], ruta=RAYF[0])
    elif f in CAJA: foto(s, f"ave_{f}_rc.jpg", x, y, 1.68, 1.29, ruta=rc(f"ave_{f}.jpg", CAJA[f], f))
    else: foto(s, f"ave_{f}.jpg", x, y, 1.68, 1.29)
    text(s, x, y + 1.29, 1.95, .3, n if n != "Gaviota dominicana" else "G. dominicana", size=16, color=rgb(NEG))
text(s, 9.35, 5.2, 3.6, 1.7, [[B("En Peligro:"), " el pelícano peruano"], [B("Residentes:"), " 15 de las 20"], [B("Sin foto:"), " garza grande, por confirmar"], [B("Fuera de la lista:"), " gaviota de Franklin"]], size=16, line=1.02)
cred(s, t, "11 familias y 7 órdenes. Pelícano: D. S. N.° 004-2014-MINAGRI. " + ("Fotos propias, 2026; rayador: B. Dupont, Wikimedia Commons, CC BY-SA 2.0." if HAY else "Fotos propias, 2026."))
notes(s, "PERSONA 2. Registramos 20 especies de 11 familias. Quince son residentes. Hay dos migratorias del hemisferio norte, el zarapito y el vuelvepiedras. "
 "La única amenazada es el pelícano peruano, En Peligro según la norma peruana. Hay dos dudas: la garza grande está en la lista, pero es probable y no tenemos foto; "
 "y la gaviota de Franklin, también probable, la dejamos fuera hasta confirmarla. Ahora sigue mi compañero con cuántas aves había. (50 s)")

# ================= PERSONA 3 =================
s, t = nueva()                                                                                     # 9 abundancia
tit(s, t, "En diciembre se contaron muchas más aves")
cd = CategoryChartData(); cd.categories = ["21 dic, tarde", "4 dic, mañana", "27 oct, tarde", "12–13 oct, mañana"]
SER = [("Gaviotas", [190, 130, 18, 71], GAV), ("Rayador negro", [110, 0, 0, 0], NEG), ("Gallinetas y gallaretas", [7, 143, 27, 18], OLI), ("Patos", [0, 13, 1, 50], VIO), ("Otras", [31, 20, 28, 17], CLA)]
for n, v, _ in SER: cd.add_series(n, [x if x else None for x in v])
GX, GY, GW, GH = .35, 1.9, 12.7, 3.3; PX, PW, MAX = 1.95, 10.0, 345                               # área de barras fija para rotular al lado
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_STACKED, Inches(GX), Inches(GY), Inches(GW), Inches(GH), cd); ch = gf.chart; D.estilo_grafico(ch, t, 17)
from pptx.oxml import parse_xml
pa = ch._chartSpace.chart.plotArea; [pa.remove(e) for e in pa.findall("{http://schemas.openxmlformats.org/drawingml/2006/chart}layout")]
pa.insert(0, parse_xml('<c:layout xmlns:c="http://schemas.openxmlformats.org/drawingml/2006/chart"><c:manualLayout><c:layoutTarget val="inner"/><c:xMode val="edge"/><c:yMode val="edge"/>'
 f'<c:x val="{(PX + .35 - GX) / GW:.4f}"/><c:y val="0.02"/><c:w val="{PW / GW:.4f}"/><c:h val="0.96"/></c:manualLayout></c:layout>'))
ch.plots[0].gap_width = 45; ch.plots[0].overlap = 100; va = ch.value_axis; va.visible = False; va.has_major_gridlines = False; va.maximum_scale = MAX; va.minimum_scale = 0
ch.category_axis.format.line.fill.background(); ch.category_axis.tick_labels.font.size = Pt(16)
for (n, v, c), se in zip(SER, ch.plots[0].series):
    se.format.fill.solid(); se.format.fill.fore_color.rgb = rgb(c)
    for i, x in enumerate(v):
        if x >= 13:
            dl = se.points[i].data_label; dl.has_text_frame = True; r_ = dl.text_frame.paragraphs[0].add_run(); r_.text = str(x); r_.font.size = Pt(16); r_.font.bold = True; r_.font.name = D.FONT; r_.font.color.rgb = rgb(NEG if c in (CLA, GAV) else BLA); dl.position = XL_LABEL_POSITION.CENTER
FY = lambda i: GY + GH * (.02 + .96 * (i + .5) / 4); BX = lambda n: PX + .35 + PW * n / MAX
for i, (n, v) in enumerate([(156, "156"), (74, "74"), (306, "~306"), (338, "~338")]):
    if n < 330: text(s, BX(n) + .12, FY(i) - .25, 1.2, .5, v, size=24, bold=True, anchor=MED, color=rgb(NEG))
    else: text(s, BX(n) + .08, FY(i) - .25, 1.0, .5, v, size=24, bold=True, anchor=MED, color=rgb(NEG))
text(s, BX(45.5) - .3, FY(1) - .56, .6, .28, "1", size=16, bold=True, align=C, color=rgb(VIO)); text(s, BX(303.5) - .3, FY(3) + .27, .6, .28, "7", size=16, bold=True, align=C, color=rgb(OLI))
ley = [(f"{F}/dic_franklin.jpg", (.5, .55), "Gaviotas", GAV), (*RAYF, "Rayador negro", NEG), (f"{F}/ave_gallineta.jpg", (.5, .5), "Gallinetas y gallaretas*", OLI), (rc("ave_pato_colorado.jpg", (0, .15, .75, .85), "patos9"), (.5, .5), "Patos", VIO), (f"{F}/ave_garza_nivea.jpg", (.5, .5), "Otras: garzas, cormorán, huaco y más", CLA)]
for i, (r_, fo, n, c) in enumerate(ley):
    x = .55 + (0, 2.35, 4.7, 7.25, 9.35)[i]; foto(s, f"ley{i}.jpg", x, 5.55, 1.2, 1.0, fo, ruta=r_); rect(s, x, 6.55, 1.2, .1, c); text(s, x + 1.3, 5.55, 1.25 if i < 4 else 1.65, 1.1, n, size=16, bold=True, anchor=MED, line=.93)
cred(s, t, "Tres zonas comunes; ~ estimado ±25 %. *El 4 de diciembre, a distancia, parte de estas aves oscuras pudo ser rayador: está por revisar." + (" Rayador: B. Dupont, CC BY-SA 2.0." if HAY else ""))
notes(s, "PERSONA 3. Cada barra es un turno. En la mañana de octubre contamos 156 aves y en la tarde 74. En diciembre, 306 y 338: cerca del doble que esa mañana. "
 "Pero miren los colores: el 21 de diciembre casi todo es gaviota y rayador. Las gallinetas del 4 de diciembre llevan asterisco porque se contaron de lejos y parte pudo ser rayador; hay que revisar esas fotos. (55 s)")

s, t = nueva()                                                                                     # 10 rayador
D.foto(s, "ruta_rayador.png", 0, .96, 5.35, 6.54, (.55, .5), ruta=f"{MAP}/ruta_rayador.png")
tit(s, t, "Llegaron unos 110 rayadores negros", x=5.75, w=7.1, size=32)
fl = rc("dic_rayadores.jpg", (0, 0, 1, .47), "bandada")
if HAY:
    foto(s, "ray_cerca.jpg", 5.75, 1.95, 4.15, 2.6, RAYF[1], ruta=RAY); foto(s, "ray_banda.jpg", 10.05, 1.95, 2.8, 2.6, (.7, .5), ruta=rc("dic_rayadores.jpg", (0, 0, 1, .66), "bandada2"))
    text(s, 5.75, 4.6, 4.1, .7, [[B("De cerca: "), "lomo negro, vientre blanco y alas más largas que la cola"]], size=17, line=.98); text(s, 10.05, 4.6, 2.95, .7, [[B("En la laguna: "), "los oscuros; los claros son gaviotas"]], size=17, line=.98)
else:
    foto(s, "ray_banda.jpg", 5.75, 1.95, 7.1, 2.6, (.5, .5), ruta=fl); text(s, 5.75, 4.6, 7.1, .7, [[B("Los oscuros y alargados son rayadores: "), "lomo negro, vientre blanco y alas más largas que la cola. Los claros son gaviotas."]], size=17, line=.98)
text(s, 5.75, 5.42, 7.1, 1.5, ["Viene a la costa sobre todo de setiembre a abril.", [B("Primer registro seguro del monitoreo, no de Ilo:"), " en 2015 ya se vio en la playa Pozo Lizas. Falta ver si vuelve cada año."]], size=18, line=1.0)
s.shapes[-1].text_frame.paragraphs[0].space_after = Pt(5)
cred(s, t, "Davenport et al. (2016); Pizarro-Neyra (2015). Ruta aproximada. " + ("Rayador: B. Dupont (CC BY-SA 2.0)." if HAY else "Foto propia."), x=5.75, w=6.8)
notes(s, "PERSONA 3. Este es el rayador negro. Se reconoce por el lomo negro, el vientre blanco y las alas más largas que la cola; descansan echados y casi todos miran al mismo lado. "
 "Contamos unos 110. Un rayador marcado en el río Manu cruzó los Andes, paró cerca de Camaná y Mejía, y siguió hasta Chile. Ilo está en esa misma costa. "
 "No es nuevo para Ilo: en 2015 se vio en Pozo Lizas. Y un solo registro no prueba que pare aquí todos los años. (55 s)")

s, t = nueva()                                                                                     # 11 patos
tit(s, t, "Patos: de 50 a 0 en las tres zonas")
foto(s, "cauce_oct.jpg", .55, 1.9, 6.05, 2.45); foto(s, "am_cauce_rc.jpg", 6.75, 1.9, 6.05, 2.45, (.5, .35), ruta=rc("am_cauce.jpg", (.02, 0, 1, 1), "cau11"))
text(s, .55, 4.4, 6.0, .4, [[B("27 de octubre:"), " huellas de maquinaria entre los puentes"]], size=18); text(s, 6.75, 4.4, 6.05, .4, [[B("21 de diciembre:"), " montículo y canales, mismo tramo"]], size=18)
text(s, .55, 5.0, 2.0, 1.5, ["Patos", "contados"], size=20, bold=True, color=rgb(VIO), anchor=BAJ, line=.95)
xs = [2.45, 3.95, 5.45, 6.95]; vs = [50, 1, 13, 0]; fe = ["12–13 oct", "27 oct", "4 dic", "21 dic"]
hline(s, 2.15, 6.52, 5.9, NEG, 1.25)
for x, v, f_ in zip(xs, vs, fe):
    al = 1.25 * v / 50
    if v: rect(s, x, 6.52 - al, .9, al, VIO)
    text(s, x - .15, 6.52 - al - .4, 1.2, .38, str(v) if v != 13 else "~13", size=20, bold=True, align=C, color=rgb(VIO)); text(s, x - .3, 6.56, 1.5, .32, f_, size=16, align=C)
text(s, 8.5, 5.0, 4.35, 1.9, [[B("Coincide, pero no prueba la causa.")], "En octubre los 50 estaban en este tramo. El 21 no se contó el barraje, donde en octubre había otros 45 (el 4 de diciembre, ninguno)."], size=18, line=1.02)
cred(s, t, f"Patos en las tres zonas comunes. Fotos propias. {INF}.")
notes(s, "PERSONA 3. Aquí hay algo que preocupa. En octubre contamos 50 patos; el 21 de diciembre, ninguno. En esas mismas fechas el cauce entre los puentes se removió con maquinaria: "
 "ya había huellas el 27 de octubre, y en diciembre había montículos y canales. Los 50 patos de octubre estaban justo en ese tramo. Coincide, pero no prueba que esa sea la causa. "
 "Además, el 21 no revisamos el barraje, donde en octubre había otros 45. El 4 de diciembre sí lo contamos y no había patos, solo dos garzas y cinco perros. Se puede comprobar contando los dos sitios en cada salida. (55 s)")

s, t = nueva()                                                                                     # 12 diversidad
tit(s, t, "Más aves, pero menos diversidad")
def puntos(conteos, sal, cols, seed=3):
    r = 15; g = 40; tot = [c for c, n in conteos for _ in range(n)]; filas = -(-len(tot) // cols); im = Image.new("RGB", (cols * g, filas * g), (245, 244, 240)); d = ImageDraw.Draw(im)
    for k, c in enumerate(tot):
        x, y = (k // filas) * g + g // 2, (k % filas) * g + g // 2; d.ellipse([x - r, y - r, x + r, y + r], fill=D.tup(c))
    im.save(sal); return im.size
p1, p2 = f"{D.TMP}/pt1.png", f"{D.TMP}/pt2.png"
a = puntos([(GAV, 71), (VIO, 50), (OLI, 18), (CLA, 17)], p1, 14); b = puntos([(GAV, 190), (NEG, 110), (OLI, 7), (CLA, 31)], p2, 29); esc = .238 / 40
s.shapes.add_picture(p1, Inches(.55), Inches(2.62), Inches(a[0] * esc), Inches(a[1] * esc)); s.shapes.add_picture(p2, Inches(5.85), Inches(2.62), Inches(b[0] * esc), Inches(b[1] * esc))
text(s, .55, 1.9, 4.8, .65, [[B("12–13 de octubre, mañana", size=20)], "156 aves en 8 grupos"], size=17, line=.95); text(s, 5.85, 1.9, 6.9, .65, [[B("21 de diciembre, tarde", size=20)], "~338 aves en 6 grupos"], size=17, line=.95)
x = .55
for n, c, w_ in (("Gaviotas", GAV, 1.35), ("Patos", VIO, 1.0), ("Gallinetas y gallaretas", OLI, 2.35), ("Rayador", NEG, 1.05), ("Otras (varios grupos)", CLA, 2.4)):
    o_ = s.shapes.add_shape(9, Inches(x), Inches(5.66), Inches(.2), Inches(.2)); o_.fill.solid(); o_.fill.fore_color.rgb = rgb(c); o_.line.fill.background(); D.sin_sombra(o_); text(s, x + .27, 5.58, w_, .35, n, size=16); x += w_ + .3
hline(s, .55, 6.02, 12.25, NEG, 1)
text(s, 7.75, 1.1, 5.1, .75, ["El índice de Shannon sube si las aves se reparten", "entre muchos grupos y baja si pocos dominan."], size=17, anchor=MED, line=1.0)
text(s, .55, 6.12, 5.2, .8, [[B("Shannon 1,34", size=26, color=rgb(VER))], "dos grupos suman 78 %"], size=17, line=.95); text(s, 5.85, 6.12, 3.2, .8, [[B("Shannon 1,06", size=26, color=rgb(VER))], "dos grupos suman 89 %"], size=17, line=.95)
text(s, 9.2, 6.12, 3.7, .85, "Baja significativa (p = 0,0009), aunque podría no serlo con menos gaviotas.", size=16, line=1.0)
cred(s, t, "Cada punto es un ave de las tres zonas. Shannon por grupos; 27 oct: 1,35 y 4 dic: 1,14. Prueba t de Hutcheson.")
notes(s, "PERSONA 3. Cada punto es un ave. En octubre los colores están más repartidos; en diciembre dos grupos ocupan casi todo. "
 "Eso mide el índice de Shannon: sube cuando hay muchos grupos parejos y baja cuando pocos dominan. Bajó de 1,34 a 1,06. "
 "No es que el humedal esté vacío: llegaron bandadas grandes. La diferencia es significativa, pero no es a prueba de todo: si hubiéramos contado gaviotas de más, podría dejar de serlo. Ahora mi compañero cuenta qué pasa cuando se va el sol. (60 s)")

# ================= PERSONA 4 =================
s, t = nueva()                                                                                     # 13 anochecer
tit(s, t, "Al anochecer hubo más del doble de aves en la laguna")
text(s, .55, 1.93, 6, .4, [[B("Tarde, ~330 aves"), " (16:30 a 17:00 h)"]], size=21); text(s, 6.78, 1.93, 6, .4, [[B("Anochecer, ~710 aves"), " (18:45 h)"]], size=21)
for i, (f1, f2, n1, n2, nom) in enumerate([("mar_tarde.jpg", "mar_noche.jpg", "0 aves, con un bañista", "~320 aves", "Banco del mar"), ("puente_tarde.jpg", "puente_noche.jpg", "~330 aves", "~390 aves", "Banco del puente")]):
    y = 2.38 + i * 2.27; foto(s, f1, .55, y, 6.02, 1.7, (.5, .5)); foto(s, f2, 6.78, y, 6.02, 1.7, (.5, .5))
    text(s, .55, y + 1.73, 6, .42, [[B(nom + ": "), n1]], size=20); text(s, 6.78, y + 1.73, 6, .42, [[B(n2)]], size=20)
cred(s, t, "Conteos ±25 %, 21 de diciembre. Una sola tarde: falta probar si la gente explica el banco vacío. Al anochecer no se distinguen las especies. Fotos propias.")
notes(s, "PERSONA 4. Esto solo se ve si uno se queda. El 21 de diciembre, por la tarde, el banco del mar estaba vacío y había gente bañándose al lado. A las 18:45, ya sin gente, tenía unas 320 aves. "
 "El otro banco subió de 330 a 390. En total, de unas 330 a unas 710: la laguna funciona como dormidero. Quien cuenta hasta las cinco de la tarde ve menos de la mitad. "
 "Ojo: fue una sola tarde, y la hora también cambió. (55 s)")

s, t = nueva()                                                                                     # 14 amenazas
tit(s, t, "Qué presiona a las aves")
foto(s, "am_banistas.jpg", .55, 1.95, 6.3, 3.95, (.6, .3)); marco(s, 3.35, 2.5, 3.0, .85, BLA, 2.5)
text(s, .55, 5.95, 6.3, 1.0, [[B("Bañistas a metros del banco,"), " que estaba sin aves"], "En Sudáfrica, las aves de un humedal huyeron, en promedio, con una persona a 73,5 m"], size=18, line=1.0)
am = [("cauce_oct.jpg", (.5, .9), None, "Cauce removido, 27 oct", "Puede quitar pozas a patos y gallinetas"), ("am_llantas.jpg", None, (.35, .05, .95, .6), "Vehículos en la playa", "Huellas junto a unas 300 gaviotas"), ("am_bolsas.jpg", None, (.35, .2, 1, .95), "Basura en la orilla", "Pueden tragarla o enredarse")]
for i, (f, fo, cj, a_, b_) in enumerate(am):
    y = 1.95 + i * 1.36; foto(s, f"am14_{i}.jpg", 7.2, y, 2.1, 1.23, fo or (.5, .5), ruta=rc(f, cj, f"am{i}") if cj else f"{F}/{f}"); text(s, 9.5, y, 3.4, 1.23, [[B(a_, size=20)], b_], size=17, anchor=MED, line=1.0)
text(s, 7.2, 5.95, 5.65, 1.0, [[B("4 de diciembre:"), " 5 perros sueltos, 4 aves muertas y un pelícano enfermo, sin causa conocida"]], size=17, line=1.0)
cred(s, t, "Coetzer y Bouwman (2017). Los efectos vienen de la bibliografía o son hipótesis; no se midieron. Fotos propias, 27 de octubre y 21 de diciembre.")
notes(s, "PERSONA 4. Esto es lo que vimos. En la foto grande, gente dentro de la laguna, a metros del banco. En un humedal de Sudáfrica las aves huían, en promedio, cuando alguien estaba a 73 metros; aquí la gente estaba a pocos metros del banco, y el banco no tenía aves. A la derecha, el cauce removido entre los puentes, las huellas de llantas en la playa y las bolsas en los arbustos. "
 "El 4 de diciembre hubo además cinco perros sueltos y cuatro aves muertas, una de ellas un pelícano peruano, que está En Peligro. No sabemos de qué murieron. "
 "Los efectos vienen de la bibliografía; nosotros no los medimos. (60 s)")

s, t = nueva()                                                                                     # 15 medidas
foto(s, "maqueta_franja_rc.jpg", 0, .96, 7.35, 6.54, (.5, .5), ruta=rc("maqueta_franja.jpg", (.195, 0, .83, 1), "franja"))
rect(s, 1.35, 1.15, 4.65, .56, "#FBFAF6"); text(s, 1.35, 1.15, 4.65, .56, "Franja sin ingreso: 60 a 100 m", size=22, bold=True, color=rgb(NEG), align=C, anchor=MED)
tit(s, t, ["Lo primero: no entrar", "donde descansan"], x=7.7, w=5.4, size=33)
me = [("Bancos de grava", "Señalizar la franja y evitar el baño junto al banco del mar"), ("Obras en el cauce", "Exigir su instrumento ambiental (Ley 27446) y restaurar las pozas"), ("Humedal", "Inscribirlo en el Inventario Nacional de Humedales"), ("Aves muertas", "No tocarlas y avisar a SENASA y SERFOR"), ("Playa y orilla", "Sin vehículos ni perros sueltos, con limpiezas")]
hline(s, 7.7, 2.42, 5.15, NEG, 1.75)
for i, (a_, b_) in enumerate(me):
    y = 2.47 + i * .84; text(s, 7.7, y, 1.6, .78, a_, size=17, bold=True, color=rgb(VER), anchor=MED, line=.95); text(s, 9.4, y, 3.45, .78, b_, size=17, anchor=MED, line=.98); hline(s, 7.7, y + .81, 5.15, NEG if i == 4 else CLA, 1.75 if i == 4 else 1)
cred(s, t, ["Distancia de Yorio y Quintana (1996), Patagonia: falta ajustarla aquí.", "Maqueta 3D propia, sin escala."], x=7.7, w=4.8, y=6.8)
notes(s, "PERSONA 4. Si se hace una sola cosa, que sea esta: una franja sin ingreso de 60 a 100 metros alrededor de los dos bancos, donde descansan casi todas las aves que contamos. La línea punteada de la maqueta es un esquema: en la práctica, 60 metros ya cubren casi toda la laguna y parte de la playa. "
 "La distancia viene de un estudio en la Patagonia; aquí habría que ajustarla. Además: exigir el instrumento ambiental de las obras del cauce y restaurar las pozas, inscribir el sitio en el Inventario Nacional de Humedales y avisar a SENASA y SERFOR por cada ave muerta. "
 "También cerrar el paso de vehículos, controlar perros y hacer limpiezas. (55 s)")

s, t = nueva()                                                                                     # 16 lo que falta
tit(s, t, "Falta observar de enero a abril")
X = lambda m: 3.55 + m * 1.155  # 0 = 1 set
MES = ["set", "oct", "nov", "dic", "ene", "feb", "mar", "abr"]
rect(s, X(4), 2.35, X(8) - X(4), 2.62, "#E3E8E0")
for i, m in enumerate(MES): text(s, X(i), 1.95, 1.155, .35, m, size=18, align=C, bold=True, color=rgb(NEG)); vline(s, X(i), 2.35, 2.62, CLA, .75)
for i, (n, a_, b_, c, f, fo) in enumerate([("Rayador negro", 0, 8, NEG, None, None), ("Gaviota de Franklin (probable)", .7, 6.63, GAV, "dic_franklin.jpg", (.5, .6)), ("Zarapito y vuelvepiedras", 0, 7, OLI, "ave_zarapito.jpg", (.4, .6))]):
    y = 2.45 + i * .84; foto(s, f or "ray16.jpg", .55, y, .95, .72, fo or RAYF[1], ruta=None if f else RAYF[0]); text(s, 1.6, y, 1.9, .72, n, size=16, bold=True, anchor=MED, line=.92); rect(s, X(a_), y + .16, X(b_) - X(a_), .4, c)
for m, tx in ((1.38, "12–13 oct"), (1.85, "27 oct"), (3.12, "4 dic"), (3.67, "21 dic")): linea(s, X(m), 2.35, X(m), 5.0, BLA, 6); linea(s, X(m), 2.35, X(m), 5.0, VIO, 3)
text(s, X(2.52) - 1.85, 5.02, 3.7, .4, "Nuestros cuatro turnos", size=17, bold=True, align=C, color=rgb(VIO)); text(s, X(4), 5.02, X(8) - X(4), .4, "Sin observar", size=17, bold=True, align=C, color=rgb(VER))
hline(s, .55, 5.55, 12.25, NEG, 1)
for i, (a_, b_) in enumerate([("Cada mes", "por lo menos hasta abril"), ("06:00 y 16:00 h", "seis zonas; anotar marea y observadores"), ("Al anochecer", "los dos bancos, 25 min tras el ocaso")]):
    text(s, .55 + i * 4.15, 5.7, 4.0, 1.1, [[B(a_, size=24, color=rgb(VER))], b_], size=18, line=1.0)
cred(s, t, "Barras: época en que se espera a cada ave (Davenport et al., 2016; Minhuey et al., 2023; Pulido y Bermúdez, 2018)." + (" Rayador: B. Dupont, CC BY-SA 2.0." if HAY else ""))
notes(s, "PERSONA 4. Cuatro turnos describen un trimestre, no un año. Las líneas son nuestras salidas; la zona verde, lo que nosotros no hemos observado: de enero a abril, cuando el rayador sigue en la costa. "
 "Proponemos contar cada mes, a las 6 de la mañana y a las 4 de la tarde, siempre las seis zonas, anotando la marea y cuántos observamos, y otra vez 25 minutos después de que se ponga el sol. Así se sabrá si lo que vimos se repite. (50 s)")

# ================= CIERRE (los cuatro) =================
s, t = nueva()                                                                                     # 17 conclusiones
foto(s, "pelicano_rc.jpg", 8.75, .96, 4.583, 6.54, ruta=rc("pelicano_osmore.jpg", (.3, .1, .73, .85), "peli"))
text(s, 12.55, 7.05, .6, .35, "17", size=14, bold=True, color=W, align=R)
tit(s, t, "Lo que respondemos", w=8)
co = [("¿Qué aves hay\ny cuántas son?", "20 especies. De 156 y 74 aves en octubre a unas 306 y 338 en diciembre."), ("¿Cambió la\ndiversidad?", "El índice de Shannon bajó de 1,34 a 1,06: el 21 de diciembre dominaron gaviotas y rayadores."),
      ("¿Cómo usan\nel lugar?", "Se concentran en la laguna: al anochecer del 21 de diciembre reunió unas 710 aves."), ("¿Qué las\namenaza?", "Bañistas, maquinaria, vehículos, basura y perros. El 4 de diciembre hubo 4 aves muertas, sin causa conocida.")]
hline(s, .55, 1.95, 7.85, NEG, 1.75)
for i, (a_, b_) in enumerate(co):
    y = 2.02 + i * 1.2; text(s, .55, y, 2.6, 1.08, a_.split("\n"), size=20, bold=True, color=rgb(VER), anchor=MED, line=.95); text(s, 3.2, y, 5.2, 1.08, b_, size=19, anchor=MED, line=1.0); hline(s, .55, y + 1.14, 7.85, NEG if i == 3 else CLA, 1.75 if i == 3 else 1)
cred(s, t, "Vale para octubre a diciembre de 2026, no para todo el año. Foto propia: pelícano peruano.", w=8.1)
notes(s, "CIERRE, cada uno responde una pregunta (10 s por persona). 1: hay 20 especies y en diciembre hubo cerca del doble de aves que en la mañana de octubre. 2: aun así la diversidad bajó, porque dominaron gaviotas y rayadores. "
 "3: la laguna reúne casi todas las aves, y más todavía al anochecer. 4: las amenazas se ven y se pueden manejar; empecemos por dejar tranquilos los bancos de grava.")

s, t = D.nueva("inst", motivo_pie=False, franja=not VID)                                           # 18 video a pantalla completa (los logos van dentro)
if VID: s.shapes.add_movie(VID, 0, 0, Inches(13.333), Inches(7.5), poster_frame_image=POS, mime_type="video/mp4")
notes(s, "PERSONA 1. Cerramos con una maqueta en 3D de la laguna el 21 de diciembre. Hay un ave por cada una que contamos: unas 328 en la tarde y unas 710 al anochecer. "
 "La parte de las 18:20 es una recreación, porque a esa hora no estábamos contando. (Dar clic; 55 s.) Gracias; con gusto respondemos sus preguntas.")

s, t = nueva()                                                                                     # 19 referencias
tit(s, t, "Referencias")
I = lambda x: (x, dict(italic=True))
REF = [["Apeño, A., y Aponte, H. (2022). Caracterización de la diversidad de aves en un humedal altamente intervenido del Pacífico suramericano. ", I("Revista de la Academia Colombiana de Ciencias Exactas, Físicas y Naturales, 46"), "(179), 380–392. https://doi.org/10.18257/raccefyn.1605"],
 ["Caira Fernández, J. V. (2014). ", I("Diversidad ornitológica de la parte baja del valle de Ilo"), " [Tesis, Universidad Nacional Jorge Basadre Grohmann]. https://repositorio.unjbg.edu.pe/handle/20.500.12510/3276"],
 ["Coetzer, C., y Bouwman, H. (2017). Waterbird flight initiation distances at Barberspan Bird Sanctuary, South Africa. ", I("Koedoe, 59"), "(1), a1419. https://doi.org/10.4102/koedoe.v59i1.1419"],
 ["Davenport, L. C., Goodenough, K. S., y Haugaasen, T. (2016). Birds of two oceans? Trans-Andean and divergent migration of Black Skimmers (", I("Rynchops niger cinerascens"), ") from the Peruvian Amazon. ", I("PLoS ONE, 11"), "(1), e0144994. https://doi.org/10.1371/journal.pone.0144994"],
 ["Hutcheson, K. (1970). A test for comparing diversities based on the Shannon formula. ", I("Journal of Theoretical Biology, 29"), "(1), 151–154. https://doi.org/10.1016/0022-5193(70)90124-4"],
 ["Ley N.° 27446, Ley del Sistema Nacional de Evaluación de Impacto Ambiental. (2001). ", I("Diario Oficial El Peruano"), "."],
 ["Minhuey, A., Podestá, J., y Barona, D. (2023). Spatio-temporal distribution of aquatic birds of the family Laridae in a South American coastal wetland. ", I("Revista de Biología Tropical, 71"), "(1), e52432. https://doi.org/10.15517/rev.biol.trop..v71i1.52432"],
 ["Ministerio de Agricultura y Riego. (2014). Decreto Supremo N.° 004-2014-MINAGRI. ", I("Diario Oficial El Peruano"), "."],
 ["Pizarro-Neyra, J. (2015). Avifauna de playa Pozo Lizas, provincia de Ilo, sur del Perú. ", I("The Biologist, 13"), "(2), 429–436."],
 ["Pulido Capurro, V. M., y Bermúdez Díaz, L. (2018). Patrones de estacionalidad de las especies de aves residentes y migratorias de los Pantanos de Villa, Lima, Perú. ", I("Arnaldoa, 25"), "(3), 1107–1128."],
 ["Yorio, P., y Quintana, F. (1996). Efectos del disturbio humano sobre una colonia mixta de aves marinas en Patagonia. ", I("El Hornero, 14"), "(3), 60–66. https://doi.org/10.56178/eh.v14i3.1000"]]
for k, (lo, x) in enumerate(((REF[:5], .55), (REF[5:], 6.85))):
    text(s, x, 1.95, 5.95, 4.9, lo, size=14, line=1.0)
    for p in s.shapes[-1].text_frame.paragraphs: p.space_after = Pt(9)
cred(s, t, f"Datos y fotos: {INF}, con la lista completa de fuentes.")
notes(s, "Diapositiva de respaldo para las preguntas. La lista completa (más de 35 fuentes) está en el informe.")
D.prs.save(SAL); print("ok", len(D.prs.slides))
