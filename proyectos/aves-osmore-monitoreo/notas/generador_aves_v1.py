"""Deck «Aves en la desembocadura del río Osmore» (16 diapositivas de contenido repartidas en 4 personas + cierre).
Uso: python3 generador_aves_v1.py salida.pptx [video.mp4 poster.jpg]   · Datos: Informe final de aves del Osmore, 2026."""
import sys, os, random
AQUI = os.path.dirname(os.path.abspath(__file__)); PRO = os.path.dirname(AQUI); REPO = os.path.abspath(os.path.join(PRO, "..", ".."))
sys.path.insert(0, f"{REPO}/plantillas/generador-pptx")
import deck_base as D
from deck_base import text, foto, rect, hline, vline, notes, tabla, rgb, Inches, Pt, PP_ALIGN, MSO_ANCHOR
from PIL import Image, ImageDraw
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
INF = "Informe final de aves del Osmore, 2026"

# ================= PERSONA 1 =================
s, t = nueva()                                                                                     # 1 portada
im = Image.open(D.crop("osmore_desembocadura.jpg", 13.333, 6.54, (.5, .55))).convert("RGBA"); w, h = im.size
ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
for y in range(h): d.line([(0, y), (w, y)], fill=(20, 26, 24, int(205 * max(0, (y / h - .36) / .64) ** .75)))
pf = f"{D.TMP}/portada.jpg"; Image.alpha_composite(im, ov).convert("RGB").save(pf, quality=90)
s.shapes.add_picture(pf, 0, Inches(.96), Inches(13.333), Inches(6.54))
text(s, .55, 4.0, 12, 1.5, ["Aves en la desembocadura", "del río Osmore, Ilo"], size=48, bold=True, color=W, line=.92)
text(s, .55, 5.55, 12, .4, "Riqueza, abundancia y diversidad: línea base de octubre a diciembre de 2026", size=20, color=W)
text(s, .55, 6.22, 8.6, .8, ["Daniel Paul Pinto Sotomayor · Sebastian Otto Yañez Doroshenko", "Yordan Edy Ccama Choquegonza · Clinton Elmer Huaraya Mamani"], size=17, color=W)
text(s, 8.9, 6.22, 3.9, .8, ["Docente: Milko Raúl Rivera Campano", "Ilo, 2026"], size=17, color=W, align=R)
notes(s, "PERSONA 1. Buenos días. Somos… y durante tres meses contamos las aves de la desembocadura del río Osmore, aquí en Ilo. "
 "Les vamos a contar qué aves hay, qué cambió entre octubre y diciembre, y algo que no esperábamos: lo que pasa cuando se va el sol. (25 s)")

s, t = nueva()                                                                                     # 2 por qué
foto(s, "osmore_laguna.jpg", 0, .96, 6.55, 6.54, (.5, .6))
tit(s, t, ["Un humedal dentro de Ilo,", "sin conteo propio de aves"], x=6.95, w=6.1, size=34)
text(s, 6.95, 2.5, 5.9, .9, "La laguna, el carrizal y la playa les dan agua dulce, comida y descanso a las aves en pleno desierto.", size=20)
tabla(s, t, 6.95, 3.65, 5.9, [["Dónde ya se contó", "Especies"], ["Valle bajo de Ilo, 2010–2011", "78"], ["Playa Pozo Lizas, Ilo, 2015", "28"], ["Humedal Santa Rosa, Lima", "89"], ["Desembocadura del Osmore", "Sin conteo"]], [4.3, 1.6], size=18, alto=.5, negrita_col0=False)
cred(s, t, ["Caira Fernández (2014); Pizarro-Neyra (2015); Apeño y Aponte (2022).", "«Sin conteo»: no encontramos ninguno centrado en este sitio. Foto propia."], x=6.95, w=6.1, y=6.6)
notes(s, "PERSONA 1. Esta foto es la laguna, con la ciudad al fondo. En pleno desierto, aquí hay agua dulce, carrizo y comida. "
 "En el valle bajo de Ilo se registraron 78 especies y en la playa Pozo Lizas 28, pero no encontramos ningún conteo centrado en la desembocadura. "
 "Aponte y otros la visitaron en 2025 dentro de un recorrido por once humedales de la costa, no para contar aves. Ese vacío es el que cubrimos. (45 s)")

s, t = nueva()                                                                                     # 3 preguntas
tit(s, t, "Cuatro preguntas para el mismo lugar")
q = [("ave_gaviota_andina.jpg", (.5, .5), "¿Qué aves hay\ny cuántas son?"), ("dic_rayadores.jpg", (.45, .3), "¿Cambió la\ndiversidad?"),
     ("mar_noche.jpg", (.45, .5), "¿Cómo usan\nel lugar?"), ("am_cauce.jpg", (.5, .4), "¿Qué las\namenaza?")]
for i, (f, fo, tx) in enumerate(q):
    x = .55 + i * 3.09; foto(s, f, x, 2.05, 2.96, 3.55, fo); text(s, x, 5.72, 2.96, .95, tx.split("\n"), size=24, bold=True, color=rgb(NEG), line=.95)
cred(s, t, "Fotos propias, octubre y diciembre de 2026.")
notes(s, "PERSONA 1. Nuestro objetivo fue dejar una línea base: con qué comparar cuando alguien vuelva a contar. Lo ordenamos en cuatro preguntas. "
 "Qué aves hay y cuántas; si la diversidad cambió entre los turnos; cómo usan la laguna, el río y la playa; y qué las amenaza. Al final respondemos las cuatro. (35 s)")

s, t = nueva()                                                                                     # 4 mapa
mp = f"{MAP}/mapa_zonas_osmore.png"
if not os.path.exists(mp): mp = os.environ.get("MAPA_PROV", f"{F}/osmore_desembocadura.jpg")
D.encajar(s, mp, .3, 1.03, 9.05, 6.4, "izq")
tit(s, t, ["En 400 metros", "hay río, laguna", "y playa"], x=9.6, w=3.6, size=32)
text(s, 9.6, 3.1, 3.4, 3.4, [[B("E-1"), ", en la orilla del cauce"], [B("E-2"), ", junto al puente vehicular"], "Las separan 82 m", "Dos zonas más, el barraje y el muro del malecón, no tienen GPS y no se dibujan"], size=20, line=1.08)
for p in s.shapes[-1].text_frame.paragraphs: p.space_after = Pt(12)
notes(s, "PERSONA 1. Estamos en la boca del río. Trabajamos con dos puntos fijos: E-1 en la orilla del cauce y E-2 junto al puente, a 82 metros. "
 "Desde ahí cubrimos el río arriba del puente, la laguna, el cauce y la playa. También hubo dos zonas más, el barraje y el muro, que no pudimos ubicar con GPS. "
 "Ahora mi compañero explica cómo contamos. (45 s)")

# ================= PERSONA 2 =================
s, t = nueva()                                                                                     # 5 turnos y zonas
tit(s, t, "Solo tres zonas se contaron en los cuatro turnos")
X0, Y0, CW, CH = 3.75, 2.75, 2.25, .56
col = [("12–13 oct", "Mañana"), ("27 oct", "Tarde"), ("4 dic", "Mañana"), ("21 dic", "Tarde")]
for j, (a, b) in enumerate(col): text(s, X0 + j * CW, 1.98, CW, .7, [[B(a, size=20)], b], size=16, align=C, color=rgb(NEG), line=.95)
fil = [("Barraje", [70, None, 2, None]), ("Río arriba del puente", [63, 0, 29, 10]), ("Laguna", [80, 51, 274, 328]), ("Cauce", [13, 23, 3, 0]), ("Playa", [41, 8, None, None]), ("Muro del malecón", [27, None, None, None])]
def tono(v):
    k = min(1, (v / 328) ** .6); a, b = (233, 238, 233), (47, 93, 70); return "#%02x%02x%02x" % tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3)), k
for i, (n, vs) in enumerate(fil):
    y = Y0 + i * (CH + .06); com = 1 <= i <= 3
    text(s, .55, y, 3.05, CH, n, size=20, bold=com, anchor=MED, color=rgb(NEG if com else GRI))
    for j, v in enumerate(vs):
        if v is None: text(s, X0 + j * CW, y, CW - .06, CH, "sin contar", size=15, italic=True, align=C, anchor=MED, color=rgb(GRI))
        else:
            c, k = tono(v); rect(s, X0 + j * CW, y, CW - .06, CH, c); text(s, X0 + j * CW, y, CW - .06, CH, str(v), size=20, bold=True, align=C, anchor=MED, color=rgb(BLA if k > .5 else NEG))
marco(s, .42, Y0 + CH + .02, 12.32, 3 * (CH + .06) + .02, NEG, 2.25)
text(s, .55, 6.52, 12.2, .4, "Los turnos se comparan solo con las tres zonas del recuadro.", size=18, color=rgb(NEG))
cred(s, t, f"Aves contadas por zona y turno. La playa del 21 de diciembre se recorrió solo al anochecer. {INF}.")
notes(s, "PERSONA 2. Salimos cinco días, en cuatro turnos: dos de mañana y dos de tarde. No siempre pudimos cubrir las seis zonas. "
 "Por eso, para que la comparación sea justa, usamos solo las tres que se contaron las cuatro veces: río arriba del puente, laguna y cauce. "
 "Miren la fila de la laguna: en diciembre casi todas las aves están ahí, el 90 % el día 4 y el 97 % el 21. (50 s)")

s, t = nueva()                                                                                     # 6 cuadrícula
foto(s, "cuad_dic.jpg", 0, .96, 8.7, 6.54, (.5, .5))
tit(s, t, ["Contamos sobre", "la foto, cuadro", "por cuadro"], x=9.1, w=4.0, size=34)
pasos = [("1", "Una foto por zona, en 12 cuadros"), ("2", "Ampliar y contar cada grupo de aves"), ("3", "Quedarse con la foto que da más aves de cada grupo")]
for i, (n, tx) in enumerate(pasos):
    y = 3.2 + i * 1.05; text(s, 9.1, y - .08, .5, .7, n, size=32, bold=True, color=rgb(VER)); text(s, 9.62, y, 3.45, .95, tx, size=19, line=1.0)
text(s, 9.1, 6.3, 4.0, .7, "Las fotos no se suman: la misma ave puede salir en varias.", size=17, color=rgb(NEG), bold=True, line=1.0)
cred(s, t, "Laguna, 21 dic 2026. Foto propia.", x=9.1, w=4.0, y=7.08)
notes(s, "PERSONA 2. Dividimos cada foto en 12 cuadros, tres filas por cuatro columnas, y contamos ampliando la imagen. "
 "Aquí las aves están en la fila B: unas 330 sobre el banco de grava y a su alrededor. Como una misma ave puede salir en varias fotos, no las sumamos: "
 "de cada grupo tomamos la foto donde se ven más. (45 s)")

s, t = nueva()                                                                                     # 7 error
foto(s, "detector_mar.jpg", 0, .96, 13.333, 2.55, (.35, .5))
tit(s, t, "Contamos dos veces: la mayor diferencia fue 18 %", y=3.65)
tabla(s, t, .55, 4.42, 7.6, [["Conteo del 21 de diciembre", "Primero", "Segundo", "Diferencia"], ["Gaviotas en la laguna, tarde", "190", "216", "+14 %"], ["Rayadores en la laguna, tarde", "110", "112", "+2 %"], ["Aves en el banco del mar, 18:45 h", "320", "344", "+8 %"], ["Gaviotas en la playa, 18:38 h", "300", "354", "+18 %"]], [3.9, 1.2, 1.2, 1.3], size=16, alto=.46, negrita_col0=False)
text(s, 8.6, 4.42, 4.2, 2.4, [[B("Por eso usamos ±25 %"), " en los grupos de más de 100 aves."], ["Los dos conteos se hicieron con apoyo de una IA (Claude), así que ", B("no son del todo independientes"), "."]], size=18, line=1.03)
s.shapes[-1].text_frame.paragraphs[0].space_after = Pt(12)
cred(s, t, f"Arriba, cada punto es un ave que marcó el detector automático en el banco del mar. Se muestran 4 de los 6 grupos. {INF}.")
notes(s, "PERSONA 2. ¿Qué tan bien contamos? Repetimos el conteo de los grupos grandes por otro camino. En la foto, cada punto es un ave detectada por un programa. "
 "La diferencia más grande fue 18 %, dentro del margen de 25 % que usamos. Somos transparentes en algo: los dos conteos se hicieron con apoyo de una inteligencia artificial, "
 "así que no son del todo independientes. Los otros dos grupos difirieron 0 % y 3 %. (50 s)")

s, t = nueva()                                                                                     # 8 especies
tit(s, t, "20 especies, la mayoría residentes")
esp = [("rayadores", "Rayador negro"), ("pelicano", "Pelícano peruano"), ("gaviota_dominicana", "Gaviota dominicana"), ("gaviota_belcher", "Gaviota de Belcher"), ("gaviota_gris", "Gaviota gris"), ("gaviota_andina", "Gaviota andina"), ("cormoran", "Cormorán"),
 ("garza_nivea", "Garza nívea"), ("garza_azul", "Garza azul"), ("huaco", "Huaco"), ("gallineta", "Gallineta común"), ("gallareta", "Gallareta andina"), ("pato_colorado", "Pato colorado"), ("pato_gargantilla", "Pato gargantilla"),
 ("ostrero", "Ostrero americano"), ("zarapito", "Zarapito trinador"), ("vuelvepiedras", "Vuelvepiedras"), ("gallinazo", "Gallinazo"), ("paloma", "Paloma doméstica")]
foc = {}
for k, (f, n) in enumerate(esp):
    x = .55 + (k % 7) * 1.76; y = 1.9 + (k // 7) * 1.69
    if f == "rayadores": foto(s, "dic_rayadores_zoom.jpg", x, y, 1.68, 1.32)
    else: foto(s, f"ave_{f}.jpg", x, y, 1.68, 1.32, foc.get(f, (.5, .5)))
    text(s, x, y + 1.33, 1.72, .3, n, size=13.5, bold=f == "pelicano", color=rgb(NEG))
text(s, 9.38, 5.3, 3.5, 1.6, [[B("En Peligro en el Perú:"), " el pelícano"], [B("Sin foto:"), " garza grande (20.ª)"], [B("Por confirmar:"), " gaviota de Franklin, fuera de la lista"]], size=15.5, line=1.0)
cred(s, t, "11 familias y 7 órdenes. Categoría del pelícano: D. S. N.° 004-2014-MINAGRI. Fotos propias, 2026.")
notes(s, "PERSONA 2. Registramos 20 especies de 11 familias. Quince son residentes. Hay dos migratorias del hemisferio norte, el zarapito y el vuelvepiedras. "
 "La única amenazada es el pelícano peruano, En Peligro según la norma peruana. Hay una más, la gaviota de Franklin, que es probable, pero no la sumamos hasta confirmarla. "
 "La garza grande también es una identificación probable. Ahora veremos cuántas había de cada una. (50 s)")

# ================= PERSONA 3 =================
s, t = nueva()                                                                                     # 9 abundancia
tit(s, t, "En diciembre se contaron muchas más aves")
cd = CategoryChartData(); cd.categories = ["21 dic, tarde", "4 dic, mañana", "27 oct, tarde", "12–13 oct, mañana"]
SER = [("Gaviotas", [190, 130, 18, 71], GAV), ("Rayador negro", [110, 0, 0, 0], NEG), ("Gallinetas y gallaretas", [7, 143, 27, 18], OLI), ("Patos", [0, 13, 1, 50], VIO), ("Otras", [31, 20, 28, 17], CLA)]
for n, v, _ in SER: cd.add_series(n, [x if x else None for x in v])
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_STACKED, Inches(.35), Inches(1.95), Inches(11.6), Inches(3.35), cd); ch = gf.chart; D.estilo_grafico(ch, t, 17)
ch.plots[0].gap_width = 32; ch.plots[0].overlap = 100; va = ch.value_axis; va.visible = False; va.has_major_gridlines = False; va.maximum_scale = 345; va.minimum_scale = 0
ch.category_axis.format.line.fill.background(); ch.category_axis.tick_labels.font.size = Pt(16)
for (n, v, c), se in zip(SER, ch.plots[0].series):
    se.format.fill.solid(); se.format.fill.fore_color.rgb = rgb(c)
    for i, x in enumerate(v):
        if x >= 13:
            dl = se.points[i].data_label; dl.has_text_frame = True; r_ = dl.text_frame.paragraphs[0].add_run(); r_.text = str(x); r_.font.size = Pt(16); r_.font.bold = True; r_.font.name = D.FONT; r_.font.color.rgb = rgb(NEG if c in (CLA, GAV) else BLA); dl.position = XL_LABEL_POSITION.CENTER
for i, v in enumerate(["156", "74", "~306", "~338"]): text(s, 11.95, 2.1 + i * .81, 1.2, .5, v, size=24, bold=True, anchor=MED, color=rgb(NEG))
ley = [("dic_franklin.jpg", "Gaviotas", GAV), ("dic_rayadores_zoom.jpg", "Rayador negro", NEG), ("ave_gallineta.jpg", "Gallinetas y gallaretas*", OLI), ("ave_pato_colorado.jpg", "Patos", VIO)]
for i, (f, n, c) in enumerate(ley):
    x = .55 + i * 3.09; foto(s, f, x, 5.42, 1.35, 1.1, (.5, .55)); rect(s, x, 6.52, 1.35, .09, c); text(s, x + 1.45, 5.42, 1.55, 1.19, n, size=17, bold=True, anchor=MED, line=.95)
cred(s, t, "Tres zonas comunes; ~ estimado ±25 %. *El 4 de diciembre, a distancia, parte de estas aves oscuras pudo ser rayador: está por revisar.")
notes(s, "PERSONA 3. Cada barra es un turno. En la mañana de octubre contamos 156 aves y en la tarde 74. En diciembre, 306 y 338: cerca del doble que esa mañana. "
 "Pero miren los colores: el 21 de diciembre casi todo es gaviota y rayador. Las gallinetas del 4 de diciembre llevan asterisco porque se contaron de lejos y parte pudo ser rayador; hay que revisar esas fotos. (55 s)")

s, t = nueva()                                                                                     # 10 rayador
D.foto(s, "ruta_rayador.png", 0, .96, 5.35, 6.54, (.55, .5), ruta=f"{MAP}/ruta_rayador.png")
tit(s, t, "Llegaron unos 110 rayadores negros", x=5.75, w=7.3, size=33)
foto(s, "dic_rayadores.jpg", 5.75, 1.95, 5.0, 3.3, (.5, .4)); foto(s, "dic_rayadores_zoom.jpg", 10.9, 1.95, 1.95, 1.55, (.3, .6))
text(s, 10.9, 3.6, 2.2, 1.7, "Lomo negro, vientre blanco y alas más largas que la cola", size=17, line=1.0)
text(s, 5.75, 5.42, 7.1, 1.5, [["Visita la costa sobre todo de setiembre a abril. Ilo queda en la ruta de un rayador marcado en el Manu."], [B("Primera vez en este monitoreo, no en Ilo:"), " ya se vio en la playa Pozo Lizas en 2015."]], size=18, line=1.0)
s.shapes[-1].text_frame.paragraphs[0].space_after = Pt(7)
cred(s, t, "Davenport et al. (2016); Pizarro-Neyra (2015). Ruta esquemática. Fotos propias.", x=5.75, w=6.8)
notes(s, "PERSONA 3. Este es el rayador negro. Se reconoce por el lomo negro, el vientre blanco y las alas más largas que la cola; descansan echados y casi todos miran al mismo lado. "
 "Contamos unos 110. Un rayador marcado en el río Manu cruzó los Andes, paró cerca de Camaná y Mejía, y siguió hasta Chile. Ilo está en esa misma costa. "
 "No es nuevo para Ilo: en 2015 se vio en Pozo Lizas. Y un solo registro no prueba que pare aquí todos los años. (55 s)")

s, t = nueva()                                                                                     # 11 patos
tit(s, t, "Los patos bajaron de 50 a 0 mientras se removía el cauce")
foto(s, "cauce_oct.jpg", .55, 1.95, 6.05, 2.75); foto(s, "am_cauce.jpg", 6.75, 1.95, 6.05, 2.75, (.5, .35))
text(s, .55, 4.75, 6.0, .4, [[B("27 de octubre:"), " huellas de maquinaria"]], size=18); text(s, 6.75, 4.75, 6.05, .4, [[B("21 de diciembre:"), " montículo y canales"]], size=18)
foto(s, "ave_pato_colorado.jpg", .55, 5.35, 1.75, 1.5)
xs = [3.0, 4.5, 6.0, 7.5]; vs = [50, 1, 13, 0]; fe = ["12–13 oct", "27 oct", "4 dic", "21 dic"]
hline(s, 2.65, 6.5, 5.85, NEG, 1.25)
for x, v, f_ in zip(xs, vs, fe):
    al = .95 * v / 50
    if v: rect(s, x - .22, 6.5 - al, .75, al, VIO)
    text(s, x - .45, 6.5 - al - .37, 1.2, .35, str(v) if v != 13 else "~13", size=18, bold=True, align=C, color=rgb(VIO)); text(s, x - .55, 6.54, 1.4, .3, f_, size=14, align=C)
text(s, 8.85, 5.35, 4.0, 1.5, [[B("Coinciden, pero no prueba la causa.")], "El 21 no se contó el barraje, donde en octubre había 45 patos: pudieron irse ahí."], size=18, line=1.02)
cred(s, t, f"Patos en las tres zonas comunes. Tramo entre los dos puentes. Fotos propias. {INF}.")
notes(s, "PERSONA 3. Aquí hay algo que preocupa. En octubre contamos 50 patos; el 21 de diciembre, ninguno. En esas mismas fechas el cauce entre los puentes se removió con maquinaria: "
 "ya había huellas el 27 de octubre, y en diciembre había bermas y montículos. Coincide, pero no prueba que esa sea la causa. "
 "Además, el 21 no revisamos el barraje, donde en octubre había 45. Se puede comprobar contando esos dos sitios en cada salida. (50 s)")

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
for n, c, w_ in (("Gaviotas", GAV, 1.35), ("Patos", VIO, 1.0), ("Gallinetas", OLI, 1.45), ("Rayador", NEG, 1.25), ("Otras", CLA, 1.0)):
    o_ = s.shapes.add_shape(9, Inches(x), Inches(5.66), Inches(.2), Inches(.2)); o_.fill.solid(); o_.fill.fore_color.rgb = rgb(c); o_.line.fill.background(); D.sin_sombra(o_); text(s, x + .27, 5.58, w_, .35, n, size=16); x += w_ + .3
hline(s, .55, 6.02, 12.25, NEG, 1)
text(s, .55, 6.12, 4.9, .8, [[B("Shannon 1,34", size=26, color=rgb(VER))], "dos grupos suman 78 %"], size=17, line=.95); text(s, 5.85, 6.12, 3.2, .8, [[B("Shannon 1,06", size=26, color=rgb(VER))], "dos grupos suman 89 %"], size=17, line=.95)
text(s, 9.2, 6.12, 3.7, .85, "Es significativo (p = 0,0009), pero no firme si contamos gaviotas de más.", size=16, line=1.0)
cred(s, t, "Cada punto es un ave de las tres zonas comunes. Shannon en nats. Prueba t de Hutcheson, límite corregido p < 0,0083.")
notes(s, "PERSONA 3. Cada punto es un ave. En octubre los colores están más repartidos; en diciembre dos grupos ocupan casi todo. "
 "Eso mide el índice de Shannon: sube cuando hay muchos grupos parejos y baja cuando pocos dominan. Bajó de 1,34 a 1,06. "
 "No es que el humedal esté vacío: llegaron bandadas grandes. La diferencia es significativa, pero si tuviéramos 25 % de gaviotas de más, dejaría de serlo en 2 de 9 combinaciones frente a la mañana de octubre. (60 s)")

# ================= PERSONA 4 =================
s, t = nueva()                                                                                     # 13 anochecer
tit(s, t, "Al anochecer hubo más del doble de aves en la laguna")
text(s, .55, 1.93, 6, .4, [[B("Tarde"), ", 16:30 a 17:00 h"]], size=20); text(s, 6.78, 1.93, 6, .4, [[B("Anochecer"), ", 18:45 h"]], size=20)
for i, (f1, f2, n1, n2, nom) in enumerate([("mar_tarde.jpg", "mar_noche.jpg", "0 aves, con un bañista", "~320 aves", "Banco del mar"), ("puente_tarde.jpg", "puente_noche.jpg", "~330 aves", "~390 aves", "Banco del puente")]):
    y = 2.38 + i * 2.27; foto(s, f1, .55, y, 6.02, 1.7, (.5, .5)); foto(s, f2, 6.78, y, 6.02, 1.7, (.5, .5))
    text(s, .55, y + 1.73, 6, .42, [[B(nom + ": "), n1]], size=20); text(s, 6.78, y + 1.73, 6, .42, [[B(n2)]], size=20)
cred(s, t, "Conteos ±25 %, 21 de diciembre. Una sola tarde: falta probar si la gente explica el banco vacío. Fotos propias; los encuadres no son idénticos.")
notes(s, "PERSONA 4. Esto solo se ve si uno se queda. El 21 de diciembre, por la tarde, el banco del mar estaba vacío y había gente bañándose al lado. A las 18:45, ya sin gente, tenía unas 320 aves. "
 "El otro banco subió de 330 a 390. En total, de unas 330 a unas 710: la laguna funciona como dormidero. Quien cuenta hasta las cinco de la tarde ve menos de la mitad. "
 "Ojo: fue una sola tarde, y la hora también cambió. (55 s)")

s, t = nueva()                                                                                     # 14 amenazas
tit(s, t, "Qué presiona a las aves")
foto(s, "am_banistas.jpg", .55, 1.95, 6.3, 3.95, (.6, .3)); marco(s, 3.35, 2.5, 3.0, .85, BLA, 2.5)
text(s, .55, 5.97, 6.3, .8, [[B("Bañistas a metros del banco"), " donde descansan las aves"], "Tarde del 21 de diciembre, banco sin aves"], size=19, line=1.0)
am = [("am_cauce.jpg", (.5, .3), "Maquinaria en el cauce", "Puede quitar pozas a patos y gallinetas"), ("am_llantas.jpg", (.5, .1), "Vehículos en la playa", "Huellas junto a unas 300 gaviotas"), ("am_bolsas.jpg", (.9, .9), "Basura en la orilla", "Pueden tragarla o enredarse")]
for i, (f, fo, a_, b_) in enumerate(am):
    y = 1.95 + i * 1.36; foto(s, f, 7.2, y, 2.1, 1.23, fo); text(s, 9.5, y, 3.4, 1.23, [[B(a_, size=20)], b_], size=17, anchor=MED, line=1.0)
text(s, 7.2, 6.05, 5.7, .8, [[B("4 de diciembre:"), " 5 perros sueltos y 4 aves muertas, una de ellas un pelícano. No se sabe la causa."]], size=17, line=1.0)
cred(s, t, "Los efectos vienen de la bibliografía o son hipótesis; no se midieron. Fotos propias, 21 de diciembre de 2026.")
notes(s, "PERSONA 4. Esto es lo que vimos. En la foto grande, gente dentro de la laguna, a metros del banco. A la derecha, la maquinaria en el cauce, las huellas de llantas en la playa y las bolsas en el carrizo. "
 "El 4 de diciembre hubo además cinco perros sueltos y cuatro aves muertas, una de ellas un pelícano peruano, que está En Peligro. No sabemos de qué murieron. "
 "Los efectos vienen de la bibliografía; nosotros no los medimos. (50 s)")

s, t = nueva()                                                                                     # 15 medidas
foto(s, "maqueta_franja.jpg", 0, .96, 7.35, 6.54, (.5, .5))
rect(s, 1.35, 1.2, 4.65, .58, "#FBFAF6"); text(s, 1.35, 1.2, 4.65, .58, "Franja sin ingreso: 60 a 100 m", size=22, bold=True, color=rgb(NEG), align=C, anchor=MED)
tit(s, t, ["Lo primero: no entrar", "donde descansan"], x=7.7, w=5.4, size=33)
me = [("Bancos de grava", "Señalizar la franja con la Municipalidad de Ilo"), ("Obras en el cauce", "Evaluación ambiental antes de empezar (Ley 27446)"), ("Humedal", "Inscribirlo en el Inventario Nacional, con la ANA"), ("Aves muertas", "No tocarlas y avisar a SENASA y SERFOR"), ("Playa y orilla", "Sin vehículos ni perros sueltos, con limpiezas")]
hline(s, 7.7, 2.42, 5.15, NEG, 1.75)
for i, (a_, b_) in enumerate(me):
    y = 2.47 + i * .84; text(s, 7.7, y, 1.75, .78, a_, size=17, bold=True, color=rgb(VER), anchor=MED, line=.95); text(s, 9.5, y, 3.4, .78, b_, size=17, anchor=MED, line=.98); hline(s, 7.7, y + .81, 5.15, NEG if i == 4 else CLA, 1.75 if i == 4 else 1)
cred(s, t, ["Distancia de Yorio y Quintana (1996), Patagonia: falta ajustarla aquí.", "Maqueta 3D propia, sin escala."], x=7.7, w=4.8, y=6.8)
notes(s, "PERSONA 4. Si se hace una sola cosa, que sea esta: una franja sin ingreso de 60 a 100 metros alrededor de los dos bancos, donde descansa casi toda la población. "
 "La distancia viene de un estudio en la Patagonia; aquí habría que ajustarla. Además: evaluación ambiental antes de tocar el cauce, inscribir el sitio en el Inventario Nacional de Humedales y avisar a SENASA y SERFOR por cada ave muerta. "
 "También cerrar el paso de vehículos, controlar perros y hacer limpiezas. (55 s)")

s, t = nueva()                                                                                     # 16 lo que falta
tit(s, t, "Falta observar de enero a abril")
X = lambda m: 3.55 + m * 1.155  # 0 = 1 set
MES = ["set", "oct", "nov", "dic", "ene", "feb", "mar", "abr"]
rect(s, X(4), 2.35, X(8) - X(4), 2.62, "#E3E8E0")
for i, m in enumerate(MES): text(s, X(i), 1.95, 1.155, .35, m, size=18, align=C, bold=True, color=rgb(NEG)); vline(s, X(i), 2.35, 2.62, CLA, .75)
for i, (n, a_, b_, c, f, fo) in enumerate([("Rayador negro", 0, 8, NEG, "dic_rayadores_zoom.jpg", (.5, .5)), ("Gaviota de Franklin (probable)", .7, 6.63, GAV, "dic_franklin.jpg", (.5, .6)), ("Zarapito y vuelvepiedras", 0, 7, OLI, "ave_zarapito.jpg", (.4, .6))]):
    y = 2.45 + i * .84; foto(s, f, .55, y, .95, .72, fo); text(s, 1.6, y, 1.9, .72, n, size=16, bold=True, anchor=MED, line=.92); rect(s, X(a_), y + .16, X(b_) - X(a_), .4, c)
for m, tx in ((1.38, "12–13 oct"), (1.85, "27 oct"), (3.12, "4 dic"), (3.67, "21 dic")): linea(s, X(m), 2.35, X(m), 5.0, VIO, 3)
text(s, X(1.0), 5.02, 3.7, .4, "Nuestros cuatro turnos", size=17, bold=True, color=rgb(VIO)); text(s, X(4), 5.02, X(8) - X(4), .4, "Sin observar", size=17, bold=True, align=C, color=rgb(VER))
hline(s, .55, 5.55, 12.25, NEG, 1)
for i, (a_, b_) in enumerate([("Cada mes", "por lo menos hasta abril"), ("06:00 y 16:00 h", "las seis zonas, en el mismo orden"), ("25 min tras la puesta", "contar los dos bancos otra vez")]):
    text(s, .55 + i * 4.15, 5.7, 4.0, 1.1, [[B(a_, size=24, color=rgb(VER))], b_], size=18, line=1.0)
cred(s, t, "Barras: época en que se espera a cada ave (Davenport et al., 2016; Minhuey et al., 2023; Pulido y Bermúdez, 2018).")
notes(s, "PERSONA 4. Cuatro turnos describen un trimestre, no un año. Las líneas son nuestras salidas; la zona clara, lo que nadie ha observado aún: de enero a abril, cuando el rayador sigue en la costa. "
 "Proponemos contar cada mes, a las 6 de la mañana y a las 4 de la tarde, siempre las seis zonas, y otra vez 25 minutos después de que se ponga el sol. Así se sabrá si lo que vimos se repite. (50 s)")

# ================= CIERRE (los cuatro) =================
s, t = nueva()                                                                                     # 17 conclusiones
foto(s, "pelicano_osmore.jpg", 8.75, .96, 4.583, 6.54, (.48, .5))
tit(s, t, "Lo que respondemos", w=8)
co = [("¿Qué aves hay\ny cuántas son?", "20 especies. De 156 y 74 aves en octubre a unas 306 y 338 en diciembre."), ("¿Cambió la\ndiversidad?", "Bajó de 1,34 a 1,06: gaviotas y rayadores sumaron el 89 % el 21 de diciembre."),
      ("¿Cómo usan\nel lugar?", "Se concentran en la laguna, que de noche es dormidero: unas 710 aves."), ("¿Qué las\namenaza?", "Bañistas, maquinaria, vehículos, basura y perros. Hay 4 aves muertas sin causa conocida.")]
hline(s, .55, 1.95, 7.85, NEG, 1.75)
for i, (a_, b_) in enumerate(co):
    y = 2.02 + i * 1.2; text(s, .55, y, 2.6, 1.08, a_.split("\n"), size=20, bold=True, color=rgb(VER), anchor=MED, line=.95); text(s, 3.2, y, 5.2, 1.08, b_, size=19, anchor=MED, line=1.0); hline(s, .55, y + 1.14, 7.85, NEG if i == 3 else CLA, 1.75 if i == 3 else 1)
cred(s, t, "Vale para octubre a diciembre de 2026, no para todo el año. Foto propia: pelícano peruano.", w=8.1)
notes(s, "CIERRE, cada uno responde una pregunta (10 s por persona). 1: hay 20 especies y en diciembre hubo cerca del doble de aves que en la mañana de octubre. 2: aun así la diversidad bajó, porque dominaron gaviotas y rayadores. "
 "3: la laguna es el corazón del sitio y también su dormidero. 4: las amenazas se ven y se pueden manejar; empecemos por dejar tranquilos los bancos de grava.")

s, t = nueva()                                                                                     # 18 video
if VID:
    s.shapes.add_movie(VID, 0, Inches(.96), Inches(11.627), Inches(6.54), poster_frame_image=POS, mime_type="video/mp4")
    text(s, 11.85, 1.3, 1.4, 2.6, ["Una tarde", "en la", "laguna,", "en 30 s"], size=20, bold=True, color=rgb(NEG), line=.98)
notes(s, "PERSONA 4. Cerramos con una maqueta en 3D de la laguna el 21 de diciembre. Hay un ave por cada ave que contamos: 328 en la tarde y 710 al anochecer. (30 s) Gracias; con gusto respondemos sus preguntas.")

s, t = nueva()                                                                                     # 19 referencias
tit(s, t, "Referencias")
REF = ["Apeño, A., y Aponte, H. (2022). Caracterización de la diversidad de aves en un humedal altamente intervenido del Pacífico suramericano. Rev. Acad. Colomb. Cienc., 46(179), 380–392. https://doi.org/10.18257/raccefyn.1605",
 "Aponte, H., Coello-Sarmiento, M.-P., y Montes-Iturrizaga, D. (2025). New insights about the drivers of change in the coastal wetlands of Peru. Water, 17(10), 1473. https://doi.org/10.3390/w17101473",
 "Caira Fernández, J. V. (2014). Diversidad ornitológica de la parte baja del valle de Ilo [Tesis, UNJBG]. https://repositorio.unjbg.edu.pe/handle/20.500.12510/3276",
 "Davenport, L. C., Goodenough, K. S., y Haugaasen, T. (2016). Birds of two oceans? PLoS ONE, 11(1), e0144994. https://doi.org/10.1371/journal.pone.0144994",
 "Hutcheson, K. (1970). A test for comparing diversities based on the Shannon formula. J. Theor. Biol., 29(1), 151–154. https://doi.org/10.1016/0022-5193(70)90124-4",
 "Ley N.° 27446, Ley del Sistema Nacional de Evaluación de Impacto Ambiental. (2001). El Peruano.",
 "MINAGRI. (2014). Decreto Supremo N.° 004-2014-MINAGRI. El Peruano.",
 "Minhuey, A., Podestá, J., y Barona, D. (2023). Spatio-temporal distribution of aquatic birds of the family Laridae in a South American coastal wetland. Rev. Biol. Trop., 71(1), e52432. https://doi.org/10.15517/rev.biol.trop..v71i1.52432",
 "Pizarro-Neyra, J. (2015). Avifauna de playa Pozo Lizas, provincia de Ilo, sur del Perú. The Biologist, 13(2), 429–436.",
 "Pulido Capurro, V. M., y Bermúdez Díaz, L. (2018). Patrones de estacionalidad de las especies de aves de los Pantanos de Villa, Lima. Arnaldoa, 25(3), 1107–1128.",
 "Yorio, P., y Quintana, F. (1996). Efectos del disturbio humano sobre una colonia mixta de aves marinas en Patagonia. El Hornero, 14(3), 60–66. https://doi.org/10.56178/eh.v14i3.1000"]
for k, (lo, x) in enumerate(((REF[:5], .55), (REF[5:], 6.85))):
    text(s, x, 1.95, 5.95, 4.9, lo, size=14, line=1.0)
    for p in s.shapes[-1].text_frame.paragraphs: p.space_after = Pt(9)
cred(s, t, f"Datos y fotos: {INF}, con la lista completa de fuentes.")
notes(s, "Diapositiva de respaldo para las preguntas. La lista completa (más de 35 fuentes) está en el informe.")
D.prs.save(SAL); print("ok", len(D.prs.slides))
