"""v2: Por qué el monitoreo del agua es bueno. Fotos reales, tabla ECA APA, gráfico JMP.
Sin cajas redondeadas, sin círculos con íconos, sin tarjetas.
Uso: python3 build2.py salida.pptx imgs.json
imgs.json: {"clave": {"path": "...", "nota": "Fotografía de X (año), Wikimedia Commons, CC BY-SA 4.0."}}
"""
import json, os, sys, math
from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION

W = os.path.dirname(os.path.abspath(__file__))
OUT, IMGS = sys.argv[1], json.load(open(sys.argv[2]))
for _v in IMGS.values():  # rutas relativas = relativas a la raíz del repo
    if not os.path.isabs(_v["path"]): _v["path"] = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", _v["path"])
ASSET = os.environ.get("TMP_RECORTES", "/tmp/recortes_pptx"); os.makedirs(ASSET, exist_ok=True)
REPO = os.path.abspath(os.path.join(W, "..", ".."))  # raíz del repo
LOGO_UNAM = f"{REPO}/conocimiento/referencias-de-estilo/logos/logo_UNAM.png"
LOGO_SELLO = f"{REPO}/conocimiento/referencias-de-estilo/logos/sello_Ingenieria_Ambiental.png"

NAVY = RGBColor(0x0B, 0x2A, 0x45); OCEAN = RGBColor(0x00, 0x57, 0x8F)
TEXT = RGBColor(0x1E, 0x1E, 0x1E); MUTED = RGBColor(0x55, 0x55, 0x55)
WHITE = RGBColor(0xFF, 0xFF, 0xFF); BLACK = RGBColor(0, 0, 0); SKY = RGBColor(0xBF, 0xE6, 0xF7)
FONT = "Poppins"

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
SW, SH = prs.slide_width, prs.slide_height
BLANK = prs.slide_layouts[6]
DPI = 150  # px por pulgada para recortes

def crop(key, w_in, h_in, focus=(0.5, 0.5), dark_left=False):
    """Recorta la foto a la proporción exacta de la caja (sin deformar) y la guarda."""
    src = Image.open(IMGS[key]["path"]).convert("RGB")
    tw, th = int(w_in * DPI), int(h_in * DPI)
    r = tw / th; sw, sh = src.size
    if sw / sh > r:
        nw = int(sh * r); x0 = int((sw - nw) * focus[0]); box = (x0, 0, x0 + nw, sh)
    else:
        nh = int(sw / r); y0 = int((sh - nh) * focus[1]); box = (0, y0, sw, y0 + nh)
    im = src.crop(box).resize((tw, th), Image.LANCZOS)
    if dark_left:  # velo oscuro a la izquierda para leer el título (integrado en la foto)
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        for x in range(tw):
            a = int(215 * max(0, 1 - x / (tw * 0.78)) ** 1.2)
            d.line([(x, 0), (x, th)], fill=(4, 22, 38, a))
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    out = os.path.join(ASSET, f"{key}_{tw}x{th}.jpg"); im.save(out, quality=90)
    return out

def text(slide, x, y, w, h, runs, size=20, color=TEXT, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, line=1.1, italic=False):
    tb = slide.shapes.add_textbox(x, y, w, h); tf = tb.text_frame
    tf.word_wrap = True; tf.vertical_anchor = anchor
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    paras = runs if isinstance(runs, list) else [runs]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align; p.line_spacing = line
        for seg in (para if isinstance(para, list) else [para]):
            s, o = (seg, {}) if isinstance(seg, str) else seg
            r = p.add_run(); r.text = s; f = r.font
            f.name = FONT; f.size = Pt(o.get("size", size)); f.bold = o.get("bold", bold)
            f.italic = o.get("italic", italic); f.color.rgb = o.get("color", color)
    return tb

def hline(slide, x, y, w, color=BLACK, weight=1.0):
    ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x, y, x + w, y)
    ln.line.color.rgb = color; ln.line.width = Pt(weight)
    return ln

def notes(slide, t): slide.notes_slide.notes_text_frame.text = t

def band(slide, n=None):
    """Franja UNAM: fondo blanco, logo UNAM izq., sello der., línea fina gris abajo."""
    slide.shapes.add_picture(LOGO_UNAM, Inches(0.5), Inches(0.14), height=Inches(0.7))
    text(slide, Inches(1.4), Inches(0.22), Inches(7), Inches(0.6),
         [[("Universidad Nacional de Moquegua", {"bold": True, "size": 13, "color": NAVY})],
          [("Escuela Profesional de Ingeniería Ambiental", {"size": 12, "color": MUTED})]], line=1.0)
    slide.shapes.add_picture(LOGO_SELLO, SW - Inches(1.25), Inches(0.1), height=Inches(0.76))
    hline(slide, 0, Inches(0.95), SW, RGBColor(0xC8, 0xD3, 0xDC), 0.75)
    if n: text(slide, SW - Inches(1.0), SH - Inches(0.45), Inches(0.5), Inches(0.3), str(n), size=12,
               color=MUTED, align=PP_ALIGN.RIGHT)

def title(slide, t, x=Inches(0.6), w=Inches(12.1), y=Inches(1.15), size=32):
    text(slide, x, y, w, Inches(1.0), t, size=size, bold=True, color=NAVY, line=1.0)

def nota(slide, x, y, w, t, size=11):
    text(slide, x, y, w, Inches(0.5), [[("Nota. ", {"italic": True}), t]], size=size, color=MUTED, line=1.0)

def new():
    return prs.slides.add_slide(BLANK)

# ---------- 1. Portada: foto a sangre ----------
s = new()
s.shapes.add_picture(crop("portada", 13.333, 6.55, dark_left=True, focus=IMGS["portada"].get("focus", (0.5, 0.5))),
                     0, Inches(0.95), SW, SH - Inches(0.95))
band(s)
text(s, Inches(0.7), Inches(1.75), Inches(9.2), Inches(2.0),
     "Monitorear el agua nos deja actuar antes de que la contaminación llegue a nosotros",
     size=36, bold=True, color=WHITE, line=1.05)
text(s, Inches(0.7), Inches(4.05), Inches(9), Inches(0.5),
     "Por qué el monitoreo de la calidad del agua es bueno", size=20, color=SKY)
text(s, Inches(0.7), Inches(4.75), Inches(9), Inches(1.3),
     [[("Curso: ", {"bold": True}), "[por completar]    ", ("Docente: ", {"bold": True}), "[por completar]"],
      [("Integrante: ", {"bold": True}), "Yañez Doroshenko, Sebastián Otto"],
      [("Ilo, 2026  ·  ", {"bold": True}), ("«Año de la Esperanza y el Fortalecimiento de la Democracia»", {"italic": True, "size": 13})]],
     size=15, color=WHITE, line=1.3)
text(s, Inches(8.6), SH - Inches(0.42), Inches(4.4), Inches(0.3), IMGS["portada"]["corto"], size=10,
     color=WHITE, align=PP_ALIGN.RIGHT)
notes(s, "Presentación. Idea central: medir el agua a tiempo permite actuar antes de que la contaminación "
         "afecte la salud o los ecosistemas.")

# ---------- 2. Una foto por parámetro ----------
s = new(); band(s, 2)
title(s, "Cada parámetro se mide con su propio equipo")
params = [("ph", "pH", "in situ"), ("temp", "Temperatura", "in situ"), ("od", "Oxígeno disuelto", "in situ"),
          ("cond", "Conductividad", "in situ"), ("coli", "Coliformes", "laboratorio")]
pw, ph, gap, x0, y0 = 2.33, 3.0, 0.12, 0.6, 2.05
for i, (k, lab, lugar) in enumerate(params):
    x = Inches(x0 + i * (pw + gap))
    s.shapes.add_picture(crop(k, pw, ph, focus=IMGS[k].get("focus", (0.5, 0.5))), x, Inches(y0),
                         Inches(pw), Inches(ph))
    text(s, x, Inches(y0 + ph + 0.12), Inches(pw), Inches(0.45), lab, size=19, bold=True, color=NAVY)
    text(s, x, Inches(y0 + ph + 0.55), Inches(pw), Inches(0.4), lugar, size=16, color=MUTED, italic=True)
nota(s, Inches(0.6), Inches(6.2), Inches(12.1),
     "Fotografías: " + "; ".join(IMGS[k]["corto"] for k, _, _ in params) + ". Wikimedia Commons.", size=10)
notes(s, "En campo (in situ) se miden pH, temperatura, oxígeno disuelto y conductividad con equipos portátiles, "
         "porque cambian rápido. Los coliformes se analizan en laboratorio. El procedimiento está en el Protocolo "
         "Nacional de Monitoreo (R. J. 010-2016-ANA).")

# ---------- 3. Tabla ECA (APA) ----------
s = new(); band(s, 3)
title(s, "Los resultados se comparan con el ECA de su categoría")
text(s, Inches(0.6), Inches(1.95), Inches(12), Inches(0.4), "Tabla 1", size=18, bold=True)
text(s, Inches(0.6), Inches(2.35), Inches(12), Inches(0.45),
     "Estándares de calidad ambiental (ECA) para agua según la categoría del cuerpo de agua",
     size=18, italic=True)
cols = [("Parámetro", 3.75), ("Unidad", 1.85), (["Cat. 1-A1", "Agua para potabilizar"], 2.2),
        (["Cat. 3-D1", "Riego de vegetales"], 2.15), (["Cat. 4-E2", "Ríos de costa y sierra"], 2.15)]
rows = [("pH", "unidad de pH", "6,5 – 8,5", "6,5 – 8,5", "6,5 – 9,0"),
        ("Oxígeno disuelto", "mg/L", "≥ 6", "≥ 4", "≥ 5"),
        ("Conductividad", "µS/cm", "1 500", "2 500", "1 000"),
        ("Coliformes termotolerantes", "NMP/100 mL", "20", "1 000", "2 000")]
tx, ty = Inches(0.6), Inches(2.95); tw = sum(c[1] for c in cols)
hline(s, tx, ty, Inches(tw), BLACK, 1.5)
x = 0.6
for j, (h, cw) in enumerate(cols):
    hh = [[(h[0], {"bold": True})], [(h[1], {"bold": False, "size": 15})]] if isinstance(h, list) else h
    text(s, Inches(x), ty + Inches(0.1), Inches(cw - 0.1), Inches(0.8), hh, size=17, bold=True,
         align=PP_ALIGN.LEFT if j < 2 else PP_ALIGN.CENTER, line=1.0)
    x += cw
hline(s, tx, ty + Inches(0.95), Inches(tw), BLACK, 0.75)
for i, row in enumerate(rows):
    x = 0.6; ry = ty + Inches(1.1 + i * 0.6)
    for j, (v, (h, cw)) in enumerate(zip(row, cols)):
        text(s, Inches(x), ry, Inches(cw - 0.1), Inches(0.5), v, size=19,
             align=PP_ALIGN.LEFT if j < 2 else PP_ALIGN.CENTER)
        x += cw
hline(s, tx, ty + Inches(1.1 + 4 * 0.6), Inches(tw), BLACK, 1.5)
nota(s, Inches(0.6), ty + Inches(3.65), Inches(12.1),
     "Adaptado del D. S. N.° 004-2017-MINAM (MINAM, 2017). Categorías: 1 poblacional y recreacional; "
     "2 actividades marino-costeras y continentales; 3 riego de vegetales y bebida de animales; "
     "4 conservación del ambiente acuático.", size=12)
notes(s, "El ECA no es un solo número: depende del uso del agua. El mismo resultado de coliformes puede cumplir "
         "para riego y no cumplir para agua que se va a potabilizar. Por eso primero se ubica la categoría del "
         "cuerpo de agua y luego se compara. Valores tomados del anexo del D. S. 004-2017-MINAM.")

# ---------- 4. Salud: foto grande + gráfico JMP ----------
s = new(); band(s, 4)
s.shapes.add_picture(crop("sucia", 5.9, 6.55, focus=IMGS["sucia"].get("focus", (0.5, 0.5))), 0, Inches(0.95),
                     Inches(5.9), SH - Inches(0.95))
text(s, Inches(0.25), SH - Inches(0.42), Inches(5.4), Inches(0.3), IMGS["sucia"]["corto"], size=10, color=WHITE)
title(s, "2 200 millones de personas aún no tienen agua potable segura", x=Inches(6.35), w=Inches(6.5),
      y=Inches(1.2), size=28)
text(s, Inches(6.35), Inches(2.45), Inches(6.5), Inches(0.4), "Figura 1", size=16, bold=True)
text(s, Inches(6.35), Inches(2.8), Inches(6.5), Inches(0.4),
     "Personas sin agua gestionada de forma segura según su servicio, 2022 (millones)", size=15, italic=True)
cd = CategoryChartData()
cd.categories = ["Agua superficial", "Fuente no mejorada", "Servicio limitado", "Servicio básico"]
cd.add_series("Millones de personas", (115, 296, 292, 1500))
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(6.25), Inches(3.3), Inches(6.6), Inches(3.0), cd)
ch = gf.chart; ch.has_legend = False; ch.has_title = False; ch.font.name = FONT; ch.font.size = Pt(14); ch.font.color.rgb = TEXT
pl = ch.plots[0]; pl.gap_width = 55; pl.has_data_labels = True
pl.data_labels.number_format = '[>=1000]#" "###;0'; pl.data_labels.number_format_is_linked = False
pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END; pl.data_labels.font.size = Pt(14)
pl.data_labels.font.bold = True
ser = pl.series[0]; ser.format.fill.solid(); ser.format.fill.fore_color.rgb = OCEAN
pt = ser.points[0]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = RGBColor(0xB2, 0x3A, 0x1E)
va = ch.value_axis; va.visible = False; va.has_major_gridlines = False; va.maximum_scale = 1850
ca = ch.category_axis; ca.format.line.color.rgb = RGBColor(0x99, 0x99, 0x99); ca.tick_labels.font.size = Pt(14)
nota(s, Inches(6.35), Inches(6.35), Inches(6.5),
     "Elaborado con datos de OMS y UNICEF (2023). Fotografía: " + IMGS["sucia"]["corto"] + ".", size=10)
notes(s, "Según el informe OMS/UNICEF (2023), en 2022 el 73 % del mundo tenía agua gestionada de forma segura; "
         "2 200 millones no. De ellos, 115 millones todavía beben agua superficial sin tratar (barra roja). "
         "Sin monitoreo no se sabe qué agua es segura.")

# ---------- 5. Cómo trabaja un monitoreo ----------
s = new(); band(s, 5)
title(s, "Así trabaja un monitoreo")
steps = [("muestreo", "Muestreo"), ("analisis", "Análisis"), ("comparacion", "Comparación"), ("accion", "Acción")]
pw, ph, gap, x0, y0 = 2.7, 3.4, 0.45, 0.6, 2.0
for i, (k, lab) in enumerate(steps):
    x = x0 + i * (pw + gap)
    s.shapes.add_picture(crop(k, pw, ph, focus=IMGS[k].get("focus", (0.5, 0.5))), Inches(x), Inches(y0),
                         Inches(pw), Inches(ph))
    text(s, Inches(x), Inches(y0 + ph + 0.15), Inches(pw), Inches(0.5), lab, size=24, bold=True, color=NAVY)
    if i < 3:
        a = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x + pw + 0.06), Inches(y0 + ph / 2),
                                   Inches(x + pw + gap - 0.06), Inches(y0 + ph / 2))
        a.line.color.rgb = NAVY; a.line.width = Pt(3)
        a.line._get_or_add_ln().append(__import__("lxml.etree", fromlist=["etree"]).fromstring(
            '<a:tailEnd xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" type="triangle"/>'))
nota(s, Inches(0.6), Inches(6.25), Inches(12.1),
     "Fotografías: " + "; ".join(IMGS[k]["corto"] for k, _ in steps) + ". Wikimedia Commons.", size=10)
notes(s, "Muestreo: se toma el agua en puntos y fechas fijas. Análisis: en campo y en laboratorio. "
         "Comparación: con el ECA de la categoría (tabla anterior). Acción: si se supera, se busca la fuente y se "
         "corrige, por ejemplo tratando el agua residual antes de verterla.")

prs.save(OUT); print("ok", OUT)
