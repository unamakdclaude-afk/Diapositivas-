"""Biomarcadores v3: 8 diapositivas, estilo laboratorio (UNAM), 5 distribuciones, fotos reales.
Uso: python3 generador_biomarcadores_v3.py salida.pptx imagenes_v3.json
"""
import json, os, sys, math
from PIL import Image
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import XyChartData, CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION

HERE = os.path.dirname(os.path.abspath(__file__)); REPO = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
OUT, IMGS = sys.argv[1], json.load(open(sys.argv[2]))
for v in IMGS.values():
    if not os.path.isabs(v["path"]): v["path"] = os.path.join(REPO, v["path"])
ASSET = os.environ.get("TMP_RECORTES", "/tmp/recortes_bio"); os.makedirs(ASSET, exist_ok=True)
LOGO_UNAM = f"{REPO}/conocimiento/referencias-de-estilo/logos/logo_UNAM.png"
LOGO_SELLO = f"{REPO}/conocimiento/referencias-de-estilo/logos/sello_Ingenieria_Ambiental.png"
NAVY = RGBColor(0x28, 0x35, 0x93); OCEAN = RGBColor(0x00, 0x57, 0x8F); TEAL = RGBColor(0x00, 0xAC, 0xC1)
RED = RGBColor(0xB2, 0x3A, 0x1E); AMBER = RGBColor(0xE0, 0x9F, 0x1F); GREEN = RGBColor(0x2E, 0x7D, 0x32)
TEXT = RGBColor(0x1E, 0x1E, 0x1E); MUTED = RGBColor(0x55, 0x55, 0x55); WHITE = RGBColor(255, 255, 255)
BLACK = RGBColor(0, 0, 0); SKY = RGBColor(0xE3, 0xF2, 0xFA); FONT = "Poppins"
prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
SW, SH = prs.slide_width, prs.slide_height; BLANK = prs.slide_layouts[6]; DPI = 150

def crop(key, w, h):
    src = Image.open(IMGS[key]["path"]).convert("RGB"); fx, fy = IMGS[key].get("focus", (0.5, 0.5))
    tw, th = int(w * DPI), int(h * DPI); r = tw / th; sw, sh = src.size
    if sw / sh > r: nw = int(sh * r); x0 = int((sw - nw) * fx); box = (x0, 0, x0 + nw, sh)
    else: nh = int(sw / r); y0 = int((sh - nh) * fy); box = (0, y0, sw, y0 + nh)
    out = os.path.join(ASSET, f"{key}_{tw}x{th}.jpg"); src.crop(box).resize((tw, th), Image.LANCZOS).save(out, quality=90); return out

def text(s, x, y, w, h, runs, size=20, color=TEXT, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line=1.1, italic=False):
    tb = s.shapes.add_textbox(x, y, w, h); tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    for i, para in enumerate(runs if isinstance(runs, list) else [runs]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = align; p.line_spacing = line
        for seg in (para if isinstance(para, list) else [para]):
            t, o = (seg, {}) if isinstance(seg, str) else seg
            r = p.add_run(); r.text = t; f = r.font; f.name = FONT; f.size = Pt(o.get("size", size))
            f.bold = o.get("bold", bold); f.italic = o.get("italic", italic); f.color.rgb = o.get("color", color)
    return tb
def hline(s, x, y, w, color=BLACK, wt=1.0):
    l = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x, y, x + w, y); l.line.color.rgb = color; l.line.width = Pt(wt)
def rect(s, x, y, w, h, color):
    from pptx.enum.shapes import MSO_SHAPE
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h); r.fill.solid(); r.fill.fore_color.rgb = color; r.line.fill.background(); r.shadow.inherit = False; return r
def notes(s, t): s.notes_slide.notes_text_frame.text = t
def band(s, n):
    s.shapes.add_picture(LOGO_UNAM, Inches(0.5), Inches(0.14), height=Inches(0.7))
    text(s, Inches(1.4), Inches(0.22), Inches(7), Inches(0.6), [[("Universidad Nacional de Moquegua", {"bold": True, "size": 13, "color": NAVY})],
         [("Escuela Profesional de Ingeniería Ambiental", {"size": 12, "color": MUTED})]], line=1.0)
    s.shapes.add_picture(LOGO_SELLO, SW - Inches(1.25), Inches(0.1), height=Inches(0.76))
    hline(s, 0, Inches(0.95), SW, RGBColor(0xC8, 0xD3, 0xDC), 0.75)
    text(s, SW - Inches(1.0), SH - Inches(0.45), Inches(0.5), Inches(0.3), str(n), size=12, color=MUTED, align=PP_ALIGN.RIGHT)
def title(s, t, x=Inches(0.6), w=Inches(12.1), y=Inches(1.12), size=30, color=NAVY):
    text(s, x, y, w, Inches(1.0), t, size=size, bold=True, color=color, line=1.0)
def nota(s, x, y, w, t, size=10): text(s, x, y, w, Inches(0.5), [[("Nota. ", {"italic": True}), t]], size=size, color=MUTED, line=1.0)
def pic(s, key, x, y, w, h): s.shapes.add_picture(crop(key, w, h), Inches(x), Inches(y), Inches(w), Inches(h))
def arrow(s, x1, y, x2, color=NAVY):
    a = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y), Inches(x2), Inches(y)); a.line.color.rgb = color; a.line.width = Pt(3)
    a.line._get_or_add_ln().append(__import__("lxml.etree", fromlist=["etree"]).fromstring('<a:tailEnd xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" type="triangle"/>'))
def _grid():
    p = os.path.join(ASSET, "grid.png")
    if not os.path.exists(p):
        from PIL import ImageDraw
        im = Image.new("RGB", (1920, 1080), (255, 255, 255)); d = ImageDraw.Draw(im)
        for x in range(0, 1920, 60): d.line([(x, 0), (x, 1080)], fill=(238, 241, 250), width=1)
        for y in range(0, 1080, 60): d.line([(0, y), (1920, y)], fill=(238, 241, 250), width=1)
        im.save(p)
    return p
def new(n):
    s = prs.slides.add_slide(BLANK); s.shapes.add_picture(_grid(), 0, 0, SW, SH); band(s, n); return s
def cr(*keys): return "Fotografías: " + "; ".join(IMGS[k]["corto"] for k in keys) + ". Wikimedia Commons."

def stats_chart(s, x, y, w, h):
    cd = CategoryChartData(); cd.categories = ["Referencia", "Expuesto"]; cd.add_series("Biomarcador", (1.0, 2.4))
    ch = s.shapes.add_chart(XL_CHART_TYPE.COLUMN_CLUSTERED, Inches(x), Inches(y), Inches(w), Inches(h), cd).chart
    ch.has_legend = False; ch.has_title = False; ch.font.name = FONT; ch.font.size = Pt(14)
    pl = ch.plots[0]; pl.gap_width = 60; ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False; ch.value_axis.minimum_scale = 0
    ser = pl.series[0]; ser.format.fill.solid(); ser.format.fill.fore_color.rgb = GREEN
    p1 = ser.points[1]; p1.format.fill.solid(); p1.format.fill.fore_color.rgb = RED
    ch.category_axis.format.line.color.rgb = TEXT
    text(s, Inches(x + w / 2 - 0.4), Inches(y + 0.1), Inches(1.6), Inches(0.4), "p < 0,05", size=16, bold=True, color=NAVY)


def label(s, x, y, w, t, c, size=15):
    rect(s, Inches(x), Inches(y), Inches(w), Inches(0.5), c)
    text(s, Inches(x + 0.15), Inches(y), Inches(w - 0.3), Inches(0.5), t, size=size, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE, line=1.0)
def mini_curve(s, x, y, w, h):
    cd = XyChartData(); ser = cd.add_series("c")
    for i in range(0, 101, 5): t = i / 100; ser.add_data_point(t, 0.25 + 2.6 * math.exp(-((t - 0.45) / 0.22) ** 2))
    ch = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_SMOOTH_NO_MARKERS, Inches(x), Inches(y), Inches(w), Inches(h), cd).chart
    ch.has_legend = False; ch.has_title = False; ch.series[0].format.line.color.rgb = OCEAN; ch.series[0].format.line.width = Pt(4); ch.series[0].smooth = True
    for ax in (ch.category_axis, ch.value_axis): ax.has_major_gridlines = False; ax.tick_labels.font.size = Pt(1); ax.tick_labels.font.color.rgb = WHITE; ax.format.line.color.rgb = TEXT
    ch.category_axis.minimum_scale = 0; ch.category_axis.maximum_scale = 1; ch.value_axis.minimum_scale = 0

# 1 secuencia: exposicion -> efecto -> daño
s = new(1); title(s, "Un biomarcador es una señal medible de que un organismo estuvo expuesto o fue afectado")
cols = [("muestra", "Exposición", "Biomarcador de exposición", TEAL), ("placa", "Efecto", "Biomarcador de efecto", OCEAN), ("pez", "Daño", "Consecuencia visible", RED)]
pw, ph, gap, x0, y0 = 3.6, 2.75, 0.65, 0.6, 2.2
for i, (k, a, b, c) in enumerate(cols):
    x = x0 + i * (pw + gap); pic(s, k, x, y0, pw, ph); rect(s, Inches(x), Inches(y0 + ph), Inches(pw), Inches(0.08), c)
    text(s, Inches(x), Inches(y0 + ph + 0.2), Inches(pw), Inches(0.5), a, size=24, bold=True, color=c)
    text(s, Inches(x), Inches(y0 + ph + 0.72), Inches(pw), Inches(0.4), b, size=15, color=MUTED, italic=True)
    if i < 2: arrow(s, x + pw + 0.08, y0 + ph / 2, x + pw + gap - 0.08, c)
text(s, Inches(0.6), Inches(6.3), Inches(12), Inches(0.4), [[("Susceptibilidad: ", {"bold": True, "color": AMBER}), "por qué unos individuos responden más que otros."]], size=16)
nota(s, Inches(0.6), Inches(6.85), Inches(12), cr("muestra", "placa", "pez"))
notes(s, "DECIR: Un biomarcador es una característica que se mide de forma objetiva y que indica una exposición o un efecto biológico (tipología exposición / efecto / susceptibilidad del NRC, 1987; glosario BEST FDA-NIH, 2016) [SIN VERIFICAR en fuente primaria]. Cadena: el contaminante entra (se toma la muestra), el organismo responde (se mide en laboratorio, p. ej. con un lector de placas) y, si la respuesta se agota, aparece el daño. La susceptibilidad no es parte de la cadena: explica por qué dos individuos con la misma exposición responden distinto. Las fotos son ilustrativas, no del mismo caso. PREGUNTA PROBABLE: ¿Qué diferencia hay entre biomarcador de exposición y de efecto? R: el de exposición indica que el contaminante entró; el de efecto indica que ya provocó un cambio en el organismo. QUÉ RECORTAR: la línea de susceptibilidad.")

# 2 criterios (tabla + foto)
s = new(2); title(s, "Un buen biomarcador cumple cinco criterios")
rows = [("Sensibilidad", "Cambia con dosis bajas", TEAL), ("Especificidad", "Responde al contaminante, no a cualquier estrés", OCEAN),
        ("Dosis-respuesta", "A más exposición, más cambio", GREEN), ("Relevancia biológica", "El cambio se vincula con un efecto real", AMBER),
        ("Variabilidad conocida", "Se conoce el efecto de edad, sexo, talla y estación", RED)]
tx, ty, tw = 0.6, 2.0, 7.4
hline(s, Inches(tx), Inches(ty), Inches(tw), BLACK, 1.5)
text(s, Inches(tx + 0.25), Inches(ty + 0.1), Inches(2.5), Inches(0.4), "Criterio", size=16, bold=True, color=NAVY)
text(s, Inches(tx + 3.0), Inches(ty + 0.1), Inches(4.3), Inches(0.4), "Qué se exige", size=16, bold=True, color=NAVY)
hline(s, Inches(tx), Inches(ty + 0.55), Inches(tw), BLACK, 0.75)
for i, (a, b, c) in enumerate(rows):
    y = ty + 0.7 + i * 0.82; rect(s, Inches(tx), Inches(y + 0.02), Inches(0.1), Inches(0.62), c)
    text(s, Inches(tx + 0.25), Inches(y), Inches(2.7), Inches(0.7), a, size=17, bold=True, color=c, anchor=MSO_ANCHOR.MIDDLE, line=1.0)
    text(s, Inches(tx + 3.0), Inches(y), Inches(4.3), Inches(0.7), b, size=17, anchor=MSO_ANCHOR.MIDDLE, line=1.0)
hline(s, Inches(tx), Inches(ty + 0.7 + 5 * 0.82), Inches(tw), BLACK, 1.5)
pic(s, "mejillon", 8.4, 2.0, 4.35, 4.3)
text(s, Inches(8.4), Inches(6.38), Inches(4.35), Inches(0.35), "Mejillón: organismo centinela frecuente", size=13, italic=True, color=MUTED)
nota(s, Inches(0.6), Inches(6.85), Inches(12), cr("mejillon"))
notes(s, "DECIR: Estos criterios sirven para decidir si un biomarcador es útil. Sensibilidad: se mueve con dosis bajas. Especificidad: responde al contaminante de interés y no a cualquier estrés. Dosis-respuesta: a más exposición, más cambio. Relevancia biológica: el cambio se conecta con una consecuencia real. Variabilidad conocida: se sabe cuánto cambia por edad, sexo, talla o estación para no confundirla con el efecto. Los mejillones (Mytilus) se usan como centinelas en monitoreo de costas [SIN VERIFICAR con fuente citable]. [SIN VERIFICAR] contrastar los criterios con una revisión (p. ej. Van der Oost et al., 2003) antes de citarlos. PREGUNTA PROBABLE: ¿Por qué importa conocer la variabilidad natural? R: sin ella una diferencia por talla o estación se confunde con un efecto del contaminante. QUÉ RECORTAR: leer solo sensibilidad, especificidad y relevancia.")

# 3 comparación: dos fotos grandes + banda
s = new(3); title(s, "Sin un sitio de referencia, el valor medido no se puede interpretar")
pw, ph, y0 = 5.95, 2.9, 2.1
pic(s, "referencia", 0.6, y0, pw, ph); label(s, 0.6, y0 + ph - 0.5, pw, "1  Sitio de referencia: sin la fuente de contaminación", GREEN)
pic(s, "pez", 6.78, y0, pw, ph); label(s, 6.78, y0 + ph - 0.5, pw, "2  Sitio expuesto: mismo biomarcador, misma técnica", RED)
rect(s, Inches(0.6), Inches(y0 + ph + 0.3), Inches(12.13), Inches(1.0), OCEAN)
text(s, Inches(0.9), Inches(y0 + ph + 0.3), Inches(11.6), Inches(1.0), [[("3  Comparar  ", {"bold": True, "size": 22}), ("con una prueba estadística; mismas especie, talla y época.", {"size": 18})]], color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
nota(s, Inches(0.6), Inches(6.85), Inches(12), cr("referencia", "pez") + " Ilustrativas: no son los mismos sitios.")
notes(s, "DECIR: Un número aislado no dice nada. Se mide el mismo biomarcador en un sitio de referencia (sin la fuente de contaminación, con condiciones parecidas) y en el sitio expuesto, y se compara con una prueba estadística. Ambos grupos deben ser comparables en especie, talla, sexo y época de muestreo. Las fotos son ilustrativas (otros sitios), no los de un estudio. PREGUNTA PROBABLE: ¿Y si no existe un sitio limpio? R: se usan valores históricos o un gradiente de distancia a la fuente, declarando la limitación. QUÉ RECORTAR: la banda de comparación se puede leer en una frase.")

# 4 gráfico + espectro
s = new(4); title(s, "Que un biomarcador suba o baje depende de la intensidad del estrés")
cd = XyChartData(); ser = cd.add_series("Actividad enzimática (esquema)")
for i in range(0, 101, 4): x = i / 100; ser.add_data_point(x, 0.25 + 2.6 * math.exp(-((x - 0.45) / 0.22) ** 2))
gf = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_SMOOTH_NO_MARKERS, Inches(0.5), Inches(2.0), Inches(6.2), Inches(4.0), cd); ch = gf.chart
ch.has_legend = False; ch.has_title = False; ch.series[0].format.line.color.rgb = OCEAN; ch.series[0].format.line.width = Pt(4); ch.series[0].smooth = True
for ax, t in ((ch.category_axis, "Intensidad del estrés"), (ch.value_axis, "Actividad de la enzima")):
    ax.has_major_gridlines = False; ax.tick_labels.font.size = Pt(1); ax.tick_labels.font.color.rgb = WHITE; ax.format.line.color.rgb = TEXT
    ax.has_title = True; ax.axis_title.text_frame.text = t; r = ax.axis_title.text_frame.paragraphs[0].runs[0]; r.font.size = Pt(14); r.font.name = FONT; r.font.bold = False
ch.category_axis.minimum_scale = 0; ch.category_axis.maximum_scale = 1; ch.value_axis.minimum_scale = 0; ch.value_axis.maximum_scale = 3.2
text(s, Inches(0.5), Inches(6.05), Inches(6.2), Inches(0.3), "Esquema conceptual, no son datos medidos.", size=12, italic=True, color=MUTED)
for i, (t, c) in enumerate([("Estrés moderado: sube (defensa activada)", GREEN), ("Estrés alto: cae (defensa superada)", RED)]):
    y = 2.0 + i * 0.62; rect(s, Inches(7.1), Inches(y), Inches(0.1), Inches(0.5), c)
    text(s, Inches(7.35), Inches(y), Inches(5.4), Inches(0.5), t, size=16, anchor=MSO_ANCHOR.MIDDLE, line=1.0)
pic(s, "espectro", 7.1, 3.5, 5.65, 2.9)
nota(s, Inches(0.6), Inches(6.85), Inches(12), cr("espectro") + " Espectrofotómetro, equipo con el que se mide la actividad enzimática.")
notes(s, "DECIR: En enzimas antioxidantes como catalasa (CAT) y glutatión-S-transferasa (GST) la respuesta suele ser bifásica: con estrés moderado aumenta la actividad (inducción); con estrés muy alto cae (la defensa se supera). Por eso una caída puede significar más daño, no menos. El gráfico es un ESQUEMA conceptual, no datos medidos. La actividad enzimática se mide con espectrofotómetro. [SIN VERIFICAR] contrastar con la literatura del curso: no todas las especies ni contaminantes siguen este patrón. PREGUNTA PROBABLE: ¿Entonces una caída de CAT es buena o mala? R: depende; si viene tras una fase de aumento puede indicar agotamiento y más daño. QUÉ RECORTAR: la línea de estrés alto si falta tiempo.")

# 5 mosaico: 4 sospechosos
s = new(5); title(s, "Cada biomarcador apunta a un tipo de contaminante")
items = [("plaguicida", "Plaguicidas", "AChE disminuye", RED), ("minas", "Metales", "Metalotioneínas aumentan", AMBER), ("petroleo", "Hidrocarburos", "EROD (CYP1A) aumenta", OCEAN), ("plomo", "Plomo", "ALAD disminuye", TEAL)]
pw, ph = 5.95, 2.1
for i, (k, a, b, c) in enumerate(items):
    x = 0.6 + (i % 2) * 6.18; y = 2.0 + (i // 2) * 2.35
    pic(s, k, x, y, pw, ph); label(s, x, y + ph - 0.55, pw, a + "  →  " + b, c, size=17)
nota(s, Inches(0.6), Inches(6.8), Inches(12.1), cr("plaguicida", "minas", "petroleo", "plomo") + " [SIN VERIFICAR] Relaciones de la literatura de ecotoxicología; contrastar cada una con una fuente citable.", size=10)
notes(s, "DECIR: Esto sirve para pasar del resultado al sospechoso. AChE (acetilcolinesterasa) inhibida: plaguicidas organofosforados y carbamatos. Metalotioneínas elevadas: metales como cadmio, cobre, zinc y mercurio. EROD (actividad de CYP1A) elevada: hidrocarburos aromáticos policíclicos, PCB y dioxinas. ALAD inhibida: plomo. [SIN VERIFICAR] cada relación. PREGUNTA PROBABLE: ¿Un biomarcador identifica con certeza al contaminante? R: no del todo; apunta a una familia y se confirma con química ambiental. QUÉ RECORTAR: dejar solo plaguicidas y metales.")

# 6 dato grande: MDA
s = new(6); title(s, "El MDA sube cuando hay daño oxidativo, pero no dice qué contaminante lo causó")
rect(s, Inches(0.6), Inches(2.2), Inches(5.9), Inches(4.2), NAVY)
text(s, Inches(0.9), Inches(2.45), Inches(5.3), Inches(1.6), "MDA", size=66, bold=True, color=WHITE, line=1.0)
text(s, Inches(0.9), Inches(3.9), Inches(5.3), Inches(1.0), "↑", size=60, bold=True, color=AMBER, line=1.0)
text(s, Inches(0.9), Inches(5.2), Inches(5.3), Inches(1.0), "malondialdehído: producto del daño a los lípidos", size=18, color=WHITE, line=1.1)
pic(s, "mejillon", 6.78, 2.2, 5.95, 4.2)
nota(s, Inches(0.6), Inches(6.85), Inches(12), cr("mejillon") + " Los mejillones se usan como organismo centinela.")
notes(s, "DECIR: El malondialdehído (MDA) es un producto de la peroxidación de los lípidos de las membranas. Si sube, indica daño oxidativo; pero muchos contaminantes y condiciones de estrés lo provocan, así que NO identifica uno en particular: se usa junto con otros biomarcadores. [SIN VERIFICAR con fuente citable]. PREGUNTA PROBABLE: ¿Por qué se mide si no es específico? R: porque resume el daño oxidativo total y complementa a las enzimas. QUÉ RECORTAR: la definición del MDA.")

# 7 secuencia 4 pasos
s = new(7); title(s, "Leer un resultado es seguir cuatro pasos")
steps = [("muestra", "Muestrear", TEAL), ("placa", "Medir", OCEAN), ("chart", "Comparar", GREEN), ("curva", "Interpretar", AMBER)]
pw, ph, gap, x0, y0 = 2.65, 3.2, 0.5, 0.6, 2.1
for i, (k, a, c) in enumerate(steps):
    x = x0 + i * (pw + gap)
    if k == "chart": stats_chart(s, x, y0, pw, ph)
    elif k == "curva": mini_curve(s, x, y0, pw, ph)
    else: pic(s, k, x, y0, pw, ph)
    rect(s, Inches(x), Inches(y0 + ph), Inches(pw), Inches(0.08), c)
    text(s, Inches(x), Inches(y0 + ph + 0.2), Inches(pw), Inches(0.5), a, size=24, bold=True, color=c)
    if i < 3: arrow(s, x + pw + 0.05, y0 + ph / 2, x + pw + gap - 0.05, c)
text(s, Inches(0.6), Inches(6.3), Inches(12), Inches(0.4), [[("Sentido del cambio: ", {"bold": True, "color": AMBER}), "mira si sube o baja y en qué fase del estrés estás."]], size=16)
nota(s, Inches(0.6), Inches(6.85), Inches(12), cr("muestra", "placa") + " Gráficos: esquemas conceptuales, no son datos medidos.")
notes(s, "DECIR: 1) Muestrear: tomar los organismos o muestras en el sitio de referencia y en el expuesto. 2) Medir: leer el biomarcador en laboratorio. 3) Comparar con el sitio de referencia mediante estadística. 4) Interpretar: según el sentido del cambio y la intensidad del estrés (diapositiva 4). Los dos gráficos son esquemas, no datos. PREGUNTA PROBABLE: ¿Qué se hace si la diferencia no es significativa? R: no se concluye efecto; se revisa el tamaño de muestra y la variabilidad. QUÉ RECORTAR: la frase del sentido del cambio.")

# 8 árbol: conclusión sólida
s = new(8); title(s, "Un biomarcador solo no concluye: se interpreta junto con otras pruebas")
rect(s, Inches(3.9), Inches(2.2), Inches(5.5), Inches(0.7), NAVY)
text(s, Inches(3.9), Inches(2.2), Inches(5.5), Inches(0.7), "Conclusión sólida", size=22, bold=True, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
items = [("placa", "Batería de biomarcadores", "Varios a la vez", OCEAN), ("efluente", "Química ambiental", "Concentraciones frente a los ECA", TEAL), ("chart", "Estadística", "Diferencia frente a la referencia", GREEN)]
pw, ph, gap = 3.85, 2.05, 0.29
for i, (k, a, b, c) in enumerate(items):
    x = 0.6 + i * (pw + gap)
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(6.65), Inches(2.9), Inches(x + pw / 2), Inches(3.35)); ln.line.color.rgb = c; ln.line.width = Pt(2.5)
    if k == "chart": stats_chart(s, x, 3.35, pw, ph)
    else: pic(s, k, x, 3.35, pw, ph)
    rect(s, Inches(x), Inches(3.35 + ph), Inches(pw), Inches(0.08), c)
    text(s, Inches(x), Inches(3.35 + ph + 0.15), Inches(pw), Inches(0.45), a, size=20, bold=True, color=c)
    text(s, Inches(x), Inches(3.35 + ph + 0.6), Inches(pw), Inches(0.4), b, size=14, italic=True, color=MUTED)
text(s, Inches(0.6), Inches(6.35), Inches(12), Inches(0.4), [[("Siempre: ", {"bold": True, "color": AMBER}), "decir qué no se pudo controlar (limitaciones)."]], size=16)
nota(s, Inches(0.6), Inches(6.9), Inches(12), cr("placa", "efluente") + " Gráfico de estadística: esquema conceptual, no son datos medidos.")
notes(s, "DECIR: La conclusión sólida sale de juntar evidencias. Batería: varios biomarcadores a la vez, de exposición y de efecto. Química ambiental: concentraciones en agua, suelo o sedimento comparadas con los ECA peruanos vigentes [SIN VERIFICAR número y año del ECA aplicable]. Estadística: diferencia significativa frente a la referencia, informando el tamaño de la muestra. Y siempre declarar las limitaciones. PREGUNTA PROBABLE: ¿Qué hago si los biomarcadores dicen una cosa y la química otra? R: se revisan los tiempos de exposición y la biodisponibilidad; no se descarta ninguno sin explicar la diferencia. QUÉ RECORTAR: la línea de limitaciones.")
prs.save(OUT); print("ok", OUT)
