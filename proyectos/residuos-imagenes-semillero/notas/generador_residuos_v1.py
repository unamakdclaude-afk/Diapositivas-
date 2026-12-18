"""Generador: «Medición de residuos sólidos mediante procesamiento de imágenes» (3 diapositivas).
Uso: python3 generador_residuos_v1.py salida.pptx imagenes.json
Pedido de sbx (2026-12-18): solo 3 diapositivas, SIN nombres de integrantes ni docente, sin balotario, sin referencias ni video.
Estilo: «Grafito y bosque» + Source Sans 3 (conocimiento/tipografia/). Fotos reales, bordes rectos, sin tarjetas ni cajas.
imagenes.json: {clave: {"path": ruta_relativa_al_repo_o_absoluta, "focus": [x, y]}}
"""
import json, os, sys
from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION

W = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(W, "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "plantillas", "generador-pptx"))
from paleta import TITULO, TEXTO, SECUNDARIO, ACENTO, CONTRASTE, LINEA, BLANCO  # noqa: E402

OUT, IMGS = sys.argv[1], json.load(open(sys.argv[2]))
for v in IMGS.values():
    if not os.path.isabs(v["path"]): v["path"] = os.path.join(REPO, v["path"])
ASSET = os.environ.get("TMP_RECORTES", "/tmp/recortes_residuos"); os.makedirs(ASSET, exist_ok=True)
LOGO_UNAM = f"{REPO}/conocimiento/referencias-de-estilo/logos/logo_UNAM.png"
LOGO_SELLO = f"{REPO}/conocimiento/referencias-de-estilo/logos/sello_Ingenieria_Ambiental.png"
FONT = "Source Sans 3"
DPI = 150

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
SW, SH = prs.slide_width, prs.slide_height
BLANK = prs.slide_layouts[6]


def crop(key, w_in, h_in, veil=None):
    """Recorta a la proporción exacta de la caja (sin deformar). veil='bottom' añade velo oscuro abajo para el texto."""
    src = Image.open(IMGS[key]["path"]).convert("RGB")
    fx, fy = IMGS[key].get("focus", (0.5, 0.5))
    tw, th = int(w_in * DPI), int(h_in * DPI)
    r = tw / th; sw, sh = src.size
    if sw / sh > r:
        nw = int(sh * r); x0 = int((sw - nw) * fx); box = (x0, 0, x0 + nw, sh)
    else:
        nh = int(sw / r); y0 = int((sh - nh) * fy); box = (0, y0, sw, y0 + nh)
    im = src.crop(box).resize((tw, th), Image.LANCZOS)
    if veil == "bottom":
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
        for y in range(th):
            a = int(225 * max(0, (y / th - 0.42) / 0.58) ** 1.1)
            d.line([(0, y), (tw, y)], fill=(18, 20, 18, a))
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    out = os.path.join(ASSET, f"{key}_{tw}x{th}_{veil or 'n'}.jpg"); im.save(out, quality=90)
    return out


def text(slide, x, y, w, h, runs, size=20, color=TEXTO, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, line=1.08, italic=False):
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


def hline(slide, x, y, w, color=LINEA, weight=1.0):
    ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x, y, x + w, y)
    ln.line.color.rgb = color; ln.line.width = Pt(weight)
    return ln


def vline(slide, x, y, h, color=LINEA, weight=1.0):
    ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, x, y, x, y + h)
    ln.line.color.rgb = color; ln.line.width = Pt(weight)
    return ln


def foto(slide, key, x, y, w, h, veil=None):
    slide.shapes.add_picture(crop(key, w / 914400, h / 914400, veil), x, y, w, h)


def flecha(slide, x, y, w, h):
    s = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, x, y, w, h)
    s.fill.solid(); s.fill.fore_color.rgb = ACENTO; s.line.fill.background(); s.shadow.inherit = False
    return s


def notes(slide, t): slide.notes_slide.notes_text_frame.text = t


def band(slide, n=None):
    """Franja UNAM (regla de sbx 2026-12-12): logo UNAM izq., sello der., línea fina gris."""
    slide.shapes.add_picture(LOGO_UNAM, Inches(0.5), Inches(0.14), height=Inches(0.7))
    text(slide, Inches(1.4), Inches(0.22), Inches(7), Inches(0.6),
         [[("Universidad Nacional de Moquegua", {"bold": True, "size": 13, "color": TITULO})],
          [("Escuela Profesional de Ingeniería Ambiental", {"size": 12, "color": SECUNDARIO})]], line=1.0)
    slide.shapes.add_picture(LOGO_SELLO, SW - Inches(1.25), Inches(0.1), height=Inches(0.76))
    hline(slide, 0, Inches(0.95), SW, LINEA, 0.75)
    if n: text(slide, SW - Inches(0.9), SH - Inches(0.4), Inches(0.5), Inches(0.3), str(n), size=12,
               color=SECUNDARIO, align=PP_ALIGN.RIGHT)


def creditos(slide, y, txt, color=SECUNDARIO, x=Inches(0.6), w=Inches(11.6), nota=True):
    pre = [("Nota. ", {"italic": True})] if nota else []
    text(slide, x, y, w, Inches(0.3), [pre + [txt]], size=10.5, color=color, line=1.0)


def new(): return prs.slides.add_slide(BLANK)


L = Inches(0.6); CW = SW - 2 * L  # margen izquierdo y ancho útil

# ============ 1. Título + problema / solución ============
s = new(); band(s)
text(s, L, Inches(1.12), CW, Inches(1.3), "Medición de residuos sólidos mediante procesamiento de imágenes",
     size=36, bold=True, color=TITULO, line=1.0)
text(s, L, Inches(2.42), CW, Inches(0.45),
     [[("Software que estima volumen y peso a partir de fotografías", {"color": ACENTO, "bold": True}),
       ("  ·  Ilo, Perú", {"color": SECUNDARIO})]], size=20)
top = Inches(3.1); ph = SH - top; half = (SW - Inches(0.05)) // 2
foto(s, "problema", 0, top, half, ph, veil="bottom")
foto(s, "solucion", half + Inches(0.05), top, half, ph, veil="bottom")
text(s, Inches(0.6), Inches(5.55), half - Inches(1.0), Inches(1.4),
     [[("Problema", {"bold": True, "size": 28})],
      [("El volumen se estima a ojo o con medición manual: es lento e impreciso.", {"size": 18})]],
     color=BLANCO, line=1.05)
text(s, half + Inches(0.65), Inches(5.55), half - Inches(1.0), Inches(1.4),
     [[("Solución", {"bold": True, "size": 28})],
      [("Una foto da el volumen; con la densidad, el peso aproximado, con historial y reportes.", {"size": 18})]],
     color=BLANCO, line=1.05)
creditos(s, Inches(7.1), "Jiang et al. (2022, Fig. 1a), CC BY 4.0 · escombros en Shenzhen, China", color=BLANCO, x=Inches(0.6), w=half - Inches(0.8), nota=False)
creditos(s, Inches(7.1), "Jiang et al. (2022, Fig. 11a), CC BY 4.0 · volumen calculado de un montón", color=BLANCO, x=half + Inches(0.65), w=half - Inches(0.8), nota=False)
notes(s, """QUÉ DECIR (≈ 1 min)
• Título: medimos residuos con fotos. En Ilo el volumen de residuos se estima a ojo o con medición manual; eso es lento e impreciso y complica planificar el recojo y los costos.
• Solución: un software toma una foto del residuo y calcula su volumen; con la densidad medida por tipo de residuo lo convierte a peso aproximado. Guarda historial y genera reportes.
• Pendiente por confirmar: cómo miden hoy en Inti Pampa y su permiso para medir residuos reales.""")

# ============ 2. Cómo funciona: secuencia + cronograma + entregables ============
s = new(); band(s, 2)
text(s, L, Inches(1.1), CW, Inches(0.6), "De una foto con marcador al volumen y peso, en 6 meses",
     size=30, bold=True, color=TITULO, line=1.0)
phh = Inches(2.0); py = Inches(1.85)
anchos = [Inches(3.6), Inches(3.12), Inches(4.26)]  # cada figura con su proporción (sin recortar)
gap = (CW - sum(anchos)) // 2
pasos = [("marcador", "Foto con marcador", "Se fotografía el residuo junto a un marcador de tamaño conocido."),
         ("vision", "Visión por computador", "Separa el residuo, estima la profundidad y calcula el volumen."),
         ("resultado", "Resultado", "Volumen y peso aproximado, con historial y reporte.")]
x = L
for i, (k, tt, dd) in enumerate(pasos):
    pw = anchos[i]
    foto(s, k, x, py, pw, phh)
    text(s, x, py + phh + Inches(0.12), pw, Inches(0.4), [[(f"{i+1}  ", {"color": ACENTO}), tt]], size=19, bold=True, color=TITULO)
    text(s, x, py + phh + Inches(0.52), pw, Inches(0.65), dd, size=14, color=TEXTO, line=1.0)
    if i < 2: flecha(s, x + pw + Inches(0.1), py + phh // 2 - Inches(0.25), gap - Inches(0.2), Inches(0.5))
    x += pw + gap
# cronograma: línea verde con marcas
ty = Inches(5.72)
text(s, L, Inches(5.22), Inches(3), Inches(0.3), "Cronograma (6 meses)", size=14, bold=True, color=ACENTO)
unit = CW // 6
hitos = [(0, 1, "Mes 1", "Permisos y equipos"), (1, 2, "Meses 2–3", "Banco de fotos y modelo"),
         (3, 1, "Mes 4", "Software"), (4, 1, "Mes 5", "Pruebas en campo"), (5, 1, "Mes 6", "Ajustes y entrega")]
hline(s, L, ty, CW, ACENTO, 3.5)
for a_, n, mes, act in hitos:
    xx = L + a_ * unit
    vline(s, xx, ty - Inches(0.1), Inches(0.2), ACENTO, 2.5)
    text(s, xx + Inches(0.08), ty + Inches(0.12), n * unit - Inches(0.12), Inches(0.7),
         [[(mes, {"bold": True, "size": 15, "color": TITULO})], [(act, {"size": 13.5})]], line=1.0)
vline(s, L + CW, ty - Inches(0.1), Inches(0.2), ACENTO, 2.5)
text(s, L, Inches(6.68), CW, Inches(0.4),
     [[("Entregables: ", {"bold": True, "color": ACENTO}),
       "software funcionando · manual de uso · informe de pruebas en campo · banco de fotos con volumen y peso reales"]],
     size=15, line=1.0)
creditos(s, Inches(7.12), "Figuras (CC BY 4.0): Arbeiter y Grenzdörffer (2020, Fig. 3); Jiang et al. (2022, Fig. 10, composición propia); Alexopoulos et al. (2023, Fig. 5a).", w=Inches(11.2))
notes(s, """QUÉ DECIR (≈ 1,5 min)
• Paso 1: se fotografía el residuo junto a un marcador de tamaño conocido; sirve de escala (una sola foto sin referencia no da volumen exacto).
• Paso 2: visión por computador en tres pasos: segmentación (separar el residuo del fondo), estimación de profundidad y cálculo del volumen.
• Paso 3: con la densidad medida por tipo de residuo se obtiene el peso aproximado; todo queda en un historial con reportes.
• Cronograma: mes 1 permisos, compra de equipos y preparación; meses 2–3 banco de fotos y modelo; mes 4 software; mes 5 pruebas en campo; mes 6 ajustes, entrega y manual.
• Entregables: software funcionando, manual de uso, informe de pruebas en campo (con el error medido) y el banco de fotos con volumen y peso reales.
RIESGOS a mencionar si preguntan: residuos compactados o en bolsas dan más error; el volumen no equivale al peso sin la densidad; falta el permiso escrito de Inti Pampa.""")

# ============ 3. Presupuesto + antecedentes ============
s = new(); band(s, 3)
text(s, L, Inches(1.1), CW, Inches(0.6), "Presupuesto de S/ 20 000: el equipo con LiDAR es el 40 %",
     size=30, bold=True, color=TITULO, line=1.0)
cd = CategoryChartData()
rubros = [("Equipo con LiDAR", 8000), ("Movilidad, difusión e imprevistos", 5000), ("Procesamiento", 3000),
          ("Asesoría y capacitación", 2500), ("Calibración", 1500)]
cd.categories = [r[0] for r in rubros]; cd.add_series("Soles", [r[1] for r in rubros])
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, L, Inches(1.85), Inches(7.1), Inches(4.75), cd)
ch = gf.chart; ch.has_legend = False; ch.has_title = False; ch.font.name = FONT; ch.font.size = Pt(15); ch.font.color.rgb = TEXTO
pl = ch.plots[0]; pl.gap_width = 45; pl.vary_by_categories = False
ser = pl.series[0]; ser.format.fill.solid(); ser.format.fill.fore_color.rgb = CONTRASTE
for i, (_, v) in enumerate(rubros):  # etiqueta de cada barra: «S/ 8 000» (espacio fino como separador de miles)
    d = ser.points[i].data_label; d.position = XL_LABEL_POSITION.OUTSIDE_END
    d.text_frame.text = "S/\u00a0" + f"{v:,}".replace(",", "\u00a0")
    r = d.text_frame.paragraphs[0].runs[0]; r.font.size = Pt(16); r.font.bold = True; r.font.name = FONT; r.font.color.rgb = TEXTO
pt = ser.points[0]; pt.format.fill.solid(); pt.format.fill.fore_color.rgb = ACENTO
ca = ch.category_axis; ca.reverse_order = True; ca.format.line.color.rgb = LINEA; ca.tick_labels.font.size = Pt(15)
ca.has_major_gridlines = False
va = ch.value_axis; va.visible = False; va.has_major_gridlines = False; va.maximum_scale = 10000; va.minimum_scale = 0
# antecedentes: 3 fotos con su cita
ax = Inches(8.1); aw = SW - ax - L
text(s, ax, Inches(1.85), aw, Inches(0.4), "Antecedentes", size=20, bold=True, color=ACENTO)
ants = [("bidon", [("Arbeiter y Grenzdörffer (2020): ", True), ("volumen de un bidón de residuos con fotos de celular.", False)]),
        ("contenedor", [("Alexopoulos et al. (2023): ", True), ("nivel de llenado de contenedores de residuos con aprendizaje profundo.", False)]),
        ("ilo", [("Aporte local: ", True), ("método validado con residuos de Ilo, con volumen y peso.", False)])]
iw, ih = Inches(1.6), Inches(1.2); y0 = Inches(2.4); step = Inches(1.4)
for i, (k, segs) in enumerate(ants):
    y = y0 + i * step
    foto(s, k, ax, y, iw, ih)
    text(s, ax + iw + Inches(0.2), y, aw - iw - Inches(0.2), ih,
         [[(t, {"bold": b, "color": TITULO if b else TEXTO}) for t, b in segs]], size=14, anchor=MSO_ANCHOR.MIDDLE, line=1.02)
creditos(s, Inches(6.75),
         "Montos tope propuestos; falta cotizar cada rubro. Figuras: Arbeiter y Grenzdörffer (2020) y Alexopoulos et al. (2023), CC BY 4.0; Ilo: yonnell (s. f.), CC BY 3.0, Wikimedia Commons.",
         w=Inches(11.9))
notes(s, """QUÉ DECIR (≈ 1 min)
• Presupuesto máximo S/ 20 000 (topes propuestos; falta cotizar cada rubro). Equipo con LiDAR 8 000 (40 %); movilidad, difusión e imprevistos 5 000 (movilidad y materiales 1 500 + difusión 1 000 + imprevistos 2 500); procesamiento (computador o nube) 3 000; asesoría y capacitación 2 500; calibración (balanza, recipientes y marcadores) 1 500. Suma: 20 000.
• Antecedentes (verificados en Crossref): Arbeiter y Grenzdörffer (2020) midieron el volumen de un bidón de residuos con fotos de celular; Alexopoulos et al. (2023) estimaron el nivel de llenado de contenedores de chatarra con aprendizaje profundo.
• Novedad moderada: el aporte es un método adaptado y probado con residuos de Ilo, no una técnica nueva.
REFERENCIAS (APA 7), por si las piden:
Arbeiter, M., y Grenzdörffer, G. J. (2020). Automated volume measurement of a waste bin with a smartphone app based on photogrammetric methods. ISPRS Annals of the Photogrammetry, Remote Sensing and Spatial Information Sciences, V-2-2020, 329-334. https://doi.org/10.5194/isprs-annals-V-2-2020-329-2020
Alexopoulos, K., Catti, P., Kanellopoulos, G., Nikolakis, N., Blatsiotis, A., Christodoulopoulos, K., Kaimenopoulos, A., y Ziata, E. (2023). Deep learning for estimating the fill-level of industrial waste containers of metal scrap: A case study of a copper tube plant. Applied Sciences, 13(4), Artículo 2575. https://doi.org/10.3390/app13042575""")

prs.save(OUT)
print("OK", OUT)
