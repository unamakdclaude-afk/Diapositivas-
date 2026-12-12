"""Genera 5 diapositivas: Por qué el monitoreo del agua es bueno (estilo temático UNAM)."""
import os, sys, math
import cairosvg
from PIL import Image, ImageDraw, ImageFilter
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

W = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1]
ICON = os.path.join(W, "tabler/package/icons")
ASSET = os.path.join(W, "assets"); os.makedirs(ASSET, exist_ok=True)
LOGO_UNAM = os.path.join(W, "media/A/ppt/media/image4.png")
LOGO_SELLO = os.path.join(W, "media/A/ppt/media/image5.png")

NAVY = RGBColor(0x03, 0x19, 0x27); OCEAN = RGBColor(0x00, 0x57, 0x8F)
SKY = RGBColor(0x86, 0xE7, 0xFF); TEXT = RGBColor(0x13, 0x22, 0x2E)
MUTED = RGBColor(0x4A, 0x5B, 0x68); BG = RGBColor(0xF3, 0xF9, 0xFC)
WHITE = RGBColor(0xFF, 0xFF, 0xFF); RED = RGBColor(0xD6, 0x45, 0x2B)
GREEN = RGBColor(0x2E, 0x8B, 0x57); PALE = RGBColor(0xDD, 0xEE, 0xF6)
FONT = "Poppins"

def hexs(c): return "#%02X%02X%02X" % (c[0], c[1], c[2])

def icon(name, color, size=256, style="outline", stroke=1.6):
    p = os.path.join(ICON, style, name + ".svg")
    svg = open(p).read().replace('stroke="currentColor"', f'stroke="{color}"').replace('fill="currentColor"', f'fill="{color}"')
    svg = svg.replace('stroke-width="2"', f'stroke-width="{stroke}"')
    out = os.path.join(ASSET, f"{style}_{name}_{color[1:]}.png")
    cairosvg.svg2png(bytestring=svg.encode(), write_to=out, output_width=size, output_height=size)
    return out

def waves_bg(path, w, h, top, bottom, lines=True, band=None):
    """Degradado vertical + olas finas (decoración propia, sin fotos)."""
    img = Image.new("RGB", (w, h))
    d = ImageDraw.Draw(img)
    for y in range(h):
        t = y / (h - 1)
        d.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bottom[i] - top[i]) * t) for i in range(3)))
    if lines:
        ov = Image.new("RGBA", (w, h), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for k in range(7):
            base = h * (0.62 + k * 0.06); amp = 14 + k * 3; ph = k * 0.9
            pts = [(x, base + amp * math.sin(x / 140 + ph)) for x in range(0, w + 10, 10)]
            od.line(pts, fill=(134, 231, 255, 40 + k * 6), width=3)
        img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
    if band:  # banda de olas al pie en diapositivas claras
        ov = Image.new("RGBA", (w, h), (0, 0, 0, 0)); od = ImageDraw.Draw(ov)
        for k, (col, a) in enumerate(band):
            base = h - 70 + k * 22; amp = 10
            pts = [(x, base + amp * math.sin(x / 120 + k * 1.3)) for x in range(0, w + 10, 8)] + [(w, h), (0, h)]
            od.polygon(pts, fill=col + (a,))
        img = Image.alpha_composite(img.convert("RGBA"), ov).convert("RGB")
    img.save(path, quality=92)
    return path

prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
SW, SH = prs.slide_width, prs.slide_height
BLANK = prs.slide_layouts[6]

def text(slide, x, y, w, h, runs, size=24, color=TEXT, bold=False, align=PP_ALIGN.LEFT,
         anchor=MSO_ANCHOR.TOP, line=1.1, italic=False):
    tb = slide.shapes.add_textbox(x, y, w, h); tf = tb.text_frame
    tf.word_wrap = True; tf.vertical_anchor = anchor
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    paras = runs if isinstance(runs, list) else [runs]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align; p.line_spacing = line
        segs = para if isinstance(para, list) else [(para, {})]
        for seg in segs:
            s, opt = (seg, {}) if isinstance(seg, str) else seg
            r = p.add_run(); r.text = s; f = r.font
            f.name = FONT; f.size = Pt(opt.get("size", size)); f.bold = opt.get("bold", bold)
            f.italic = opt.get("italic", italic); f.color.rgb = opt.get("color", color)
    return tb

def rect(slide, x, y, w, h, fill, shape=MSO_SHAPE.RECTANGLE, line=None, radius=None):
    s = slide.shapes.add_shape(shape, x, y, w, h)
    s.fill.solid(); s.fill.fore_color.rgb = fill
    if line: s.line.color.rgb = line; s.line.width = Pt(1.25)
    else: s.line.fill.background()
    s.shadow.inherit = False
    if radius is not None and shape == MSO_SHAPE.ROUNDED_RECTANGLE: s.adjustments[0] = radius
    return s

def notes(slide, t): slide.notes_slide.notes_text_frame.text = t

def header(slide, n):
    """Franja UNAM en todas: logo UNAM izq., sello Ing. Ambiental der."""
    rect(slide, 0, 0, SW, Inches(0.95), WHITE)
    slide.shapes.add_picture(LOGO_UNAM, Inches(0.45), Inches(0.12), height=Inches(0.72))
    text(slide, Inches(1.35), Inches(0.2), Inches(6), Inches(0.6),
         [[("Universidad Nacional de Moquegua", {"bold": True, "size": 13, "color": NAVY})],
          [("Escuela Profesional de Ingeniería Ambiental", {"size": 12, "color": MUTED})]], line=1.0)
    slide.shapes.add_picture(LOGO_SELLO, SW - Inches(1.2), Inches(0.1), height=Inches(0.76))
    text(slide, SW - Inches(1.85), SH - Inches(0.45), Inches(0.5), Inches(0.3), str(n), size=12,
         color=WHITE, align=PP_ALIGN.RIGHT)

def title(slide, t, sub=None):
    text(slide, Inches(0.7), Inches(1.2), Inches(11.9), Inches(1.0), t, size=34, bold=True, color=NAVY, line=1.0)
    if sub:
        text(slide, Inches(0.7), Inches(2.05), Inches(11.9), Inches(0.5), sub, size=20, color=MUTED)

def source(slide, t):
    text(slide, Inches(0.7), SH - Inches(0.98), Inches(10.5), Inches(0.4), t, size=12, color=MUTED, italic=False)

light = waves_bg(os.path.join(ASSET, "bg_light.jpg"), 1920, 1080, (243, 249, 252), (232, 244, 250),
                 lines=False, band=[((134, 231, 255), 110), ((0, 87, 143), 170), ((3, 25, 39), 230)])
dark = waves_bg(os.path.join(ASSET, "bg_dark.jpg"), 1920, 1080, (3, 25, 39), (0, 74, 122))

def light_slide(n):
    s = prs.slides.add_slide(BLANK)
    s.shapes.add_picture(light, 0, 0, SW, SH)
    header(s, n)
    return s

# ---------- 1. Portada ----------
s = prs.slides.add_slide(BLANK)
s.shapes.add_picture(dark, 0, 0, SW, SH)
rect(s, 0, 0, SW, Inches(1.05), WHITE)
s.shapes.add_picture(LOGO_UNAM, Inches(0.5), Inches(0.13), height=Inches(0.8))
text(s, Inches(1.5), Inches(0.16), Inches(9.5), Inches(0.8),
     [[("UNIVERSIDAD NACIONAL DE MOQUEGUA", {"bold": True, "size": 15, "color": NAVY})],
      [("Facultad de Ingeniería y Arquitectura · Escuela Profesional de Ingeniería Ambiental", {"size": 13, "color": MUTED})]],
     line=1.05)
s.shapes.add_picture(LOGO_SELLO, SW - Inches(1.3), Inches(0.12), height=Inches(0.82))
s.shapes.add_picture(icon("droplet", "#86E7FF", 512, stroke=1.2), Inches(0.8), Inches(1.75), height=Inches(1.0))
s.shapes.add_picture(icon("ripple", "#1D6F9E", 512, stroke=0.8), Inches(9.3), Inches(1.6), height=Inches(3.4))
text(s, Inches(0.8), Inches(2.9), Inches(11.5), Inches(1.9),
     "Monitorear el agua nos deja actuar antes de que la contaminación llegue a nosotros",
     size=40, bold=True, color=WHITE, line=1.05)
text(s, Inches(0.8), Inches(4.85), Inches(11), Inches(0.5),
     "Por qué el monitoreo de la calidad del agua es bueno", size=22, color=SKY)
text(s, Inches(0.8), Inches(5.6), Inches(8), Inches(1.4),
     [[("Curso: ", {"bold": True}), "[por completar]   ", ("Docente: ", {"bold": True}), "[por completar]"],
      [("Integrante: ", {"bold": True}), "Yañez Doroshenko, Sebastián Otto"],
      [("Ilo, 2026", {"bold": True})]], size=16, color=WHITE, line=1.25)
text(s, Inches(7.6), Inches(6.75), Inches(5.3), Inches(0.4),
     "«Año de la Esperanza y el Fortalecimiento de la Democracia»", size=12, color=SKY,
     align=PP_ALIGN.RIGHT, italic=True)
notes(s, "Presentación. Idea central en una frase: medir el agua a tiempo permite actuar antes de que la "
         "contaminación afecte la salud o los ecosistemas. Completar curso, docente e integrantes.")

# ---------- 2. Lo invisible ----------
s = light_slide(2)
title(s, "El agua puede verse limpia y estar contaminada",
      "Solo midiendo se ve lo que el ojo no ve")
# gota grande con lo invisible dentro
s.shapes.add_picture(icon("droplet", hexs(PALE), 512, style="filled"), Inches(0.5), Inches(2.4), height=Inches(4.3))
s.shapes.add_picture(icon("droplet", hexs(OCEAN), 512, stroke=0.6), Inches(0.5), Inches(2.4), height=Inches(4.3))
for (ic, lab, cx, y) in [("virus", "Bacterias", 2.05, 3.65), ("atom", "Metales", 3.25, 3.65),
                         ("flask", "Químicos", 2.65, 4.75)]:
    s.shapes.add_picture(icon(ic, hexs(OCEAN)), Inches(cx - 0.3), Inches(y), height=Inches(0.6))
    text(s, Inches(cx - 0.6), Inches(y + 0.62), Inches(1.2), Inches(0.35), lab, size=14,
         color=NAVY, bold=True, align=PP_ALIGN.CENTER)
# parámetros en píldoras
text(s, Inches(5.2), Inches(2.8), Inches(7.4), Inches(0.5), "Lo que se mide en un monitoreo:", size=22,
     bold=True, color=TEXT)
pills = [("ph", "pH"), ("droplet-half-2", "Oxígeno disuelto"), ("temperature", "Temperatura"),
         ("bolt", "Conductividad"), ("virus", "Coliformes"), ("atom", "Metales (Pb, As, Cu)")]
for i, (ic, lab) in enumerate(pills):
    cx = Inches(5.2 + (i % 2) * 3.75); cy = Inches(3.5 + (i // 2) * 0.95)
    p = rect(s, cx, cy, Inches(3.5), Inches(0.75), WHITE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, line=OCEAN, radius=0.5)
    icn = ic if os.path.exists(os.path.join(ICON, "outline", ic + ".svg")) else "droplet"
    s.shapes.add_picture(icon(icn, hexs(OCEAN)), cx + Inches(0.2), cy + Inches(0.14), height=Inches(0.47))
    text(s, cx + Inches(0.8), cy, Inches(2.6), Inches(0.75), lab, size=18, color=NAVY, bold=True,
         anchor=MSO_ANCHOR.MIDDLE)
source(s, "Parámetros según el Protocolo Nacional de Monitoreo de la Calidad de los Recursos Hídricos "
          "Superficiales (R. J. N.° 010-2016-ANA; ANA, 2016).")
notes(s, "Un agua transparente puede tener bacterias, metales o exceso de nutrientes. Por eso el monitoreo "
         "mide parámetros físicos, químicos y biológicos con un método estandarizado: en el Perú, el protocolo "
         "de la ANA (R. J. 010-2016-ANA).")

# ---------- 3. Dato de salud ----------
s = light_slide(3)
title(s, "Sin control del agua, la salud es la primera en pagar")
text(s, Inches(0.7), Inches(2.2), Inches(7), Inches(1.2), "1 700 millones", size=66, bold=True, color=OCEAN)
text(s, Inches(0.7), Inches(3.35), Inches(6.6), Inches(1.0),
     "de personas usan agua de consumo contaminada con heces (2022)", size=22, color=TEXT, line=1.1)
for i in range(5):
    col = hexs(RED) if i == 0 else "#9DB4C2"
    s.shapes.add_picture(icon("user", col, 256, style="filled"), Inches(0.75 + i * 1.05), Inches(4.45),
                         height=Inches(0.95))
text(s, Inches(0.7), Inches(5.5), Inches(6.5), Inches(0.5),
     [[("Más de 1 de cada 5 ", {"bold": True, "color": RED}), "personas en el mundo"]], size=20)
card = rect(s, Inches(8.0), Inches(2.4), Inches(4.6), Inches(3.5), NAVY, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.08)
s.shapes.add_picture(icon("heartbeat", "#86E7FF", 256), Inches(8.4), Inches(2.75), height=Inches(0.85))
text(s, Inches(8.4), Inches(3.75), Inches(4.0), Inches(0.9), "505 000", size=48, bold=True, color=WHITE)
text(s, Inches(8.4), Inches(4.6), Inches(4.0), Inches(1.1), "muertes por diarrea al año por agua contaminada",
     size=19, color=SKY, line=1.1)
source(s, "Fuente: Organización Mundial de la Salud (2023). Agua para consumo humano [nota descriptiva].")
notes(s, "Datos de la OMS (2023): en 2022 al menos 1 700 millones de personas usaban una fuente de agua "
         "contaminada con heces, y se estima que el agua contaminada causa unas 505 000 muertes por diarrea al "
         "año. 'Más de 1 de cada 5' sale de dividir 1 700 millones entre unos 8 000 millones de habitantes.")

# ---------- 4. De datos a decisiones ----------
s = light_slide(4)
title(s, "El monitoreo convierte datos en decisiones")
steps = [("bucket-droplet", "Muestrear", "en puntos fijos y fechas definidas"),
         ("microscope", "Analizar", "en campo y laboratorio"),
         ("scale", "Comparar", "con el ECA para agua"),
         ("shield-check", "Actuar", "corregir la fuente a tiempo")]
for i, (ic, lab, sub) in enumerate(steps):
    cx = Inches(0.95 + i * 3.1)
    c = rect(s, cx, Inches(2.35), Inches(1.7), Inches(1.7), OCEAN if i < 3 else NAVY, shape=MSO_SHAPE.OVAL)
    s.shapes.add_picture(icon(ic, "#FFFFFF", 256), cx + Inches(0.4), Inches(2.75), height=Inches(0.9))
    text(s, cx - Inches(0.5), Inches(4.2), Inches(2.7), Inches(0.5), lab, size=24, bold=True, color=NAVY,
         align=PP_ALIGN.CENTER)
    text(s, cx - Inches(0.5), Inches(4.7), Inches(2.7), Inches(0.7), sub, size=18, color=MUTED,
         align=PP_ALIGN.CENTER, line=1.05)
    if i < 3:
        s.shapes.add_picture(icon("arrow-right", hexs(OCEAN), 256), cx + Inches(2.05), Inches(2.85), height=Inches(0.7))
for j, (col, ic, t) in enumerate([(GREEN, "circle-check", "Cumple el ECA → seguir vigilando"),
                                  (RED, "alert-triangle", "Supera el ECA → corregir la fuente")]):
    bx = Inches(0.95 + j * 6.0)
    rect(s, bx, Inches(5.5), Inches(5.6), Inches(0.75), col, shape=MSO_SHAPE.ROUNDED_RECTANGLE, radius=0.5)
    s.shapes.add_picture(icon(ic, "#FFFFFF", 256), bx + Inches(0.25), Inches(5.6), height=Inches(0.55))
    text(s, bx + Inches(0.95), Inches(5.5), Inches(4.6), Inches(0.75), t, size=18, bold=True, color=WHITE,
         anchor=MSO_ANCHOR.MIDDLE)
source(s, "ECA para agua: D. S. N.° 004-2017-MINAM (MINAM, 2017). Método: R. J. N.° 010-2016-ANA (ANA, 2016).")
notes(s, "El ciclo tiene cuatro pasos. Lo clave es el tercero: comparar con los Estándares de Calidad Ambiental "
         "para agua (D. S. 004-2017-MINAM). Si se cumple, se sigue vigilando; si se supera, hay una alerta y se "
         "busca la fuente. Sin datos, nadie sabría que hay que actuar.")

# ---------- 5. Conclusión ----------
s = light_slide(5)
title(s, "Monitorear el agua es prevenir, no lamentar")
cards = [("heartbeat", "Salud", "Detecta riesgos antes de que la gente enferme"),
         ("fish", "Ecosistemas", "Protege ríos, humedales y mar, como el río Osmore y la bahía de Ilo"),
         ("report-analytics", "Gestión", "Decisiones con datos y control del cumplimiento del ECA")]
for i, (ic, h, b) in enumerate(cards):
    cx = Inches(0.7 + i * 4.1)
    rect(s, cx, Inches(2.3), Inches(3.75), Inches(3.55), WHITE, shape=MSO_SHAPE.ROUNDED_RECTANGLE, line=PALE, radius=0.06)
    rect(s, cx + Inches(0.35), Inches(2.65), Inches(1.15), Inches(1.15), OCEAN, shape=MSO_SHAPE.OVAL)
    s.shapes.add_picture(icon(ic, "#FFFFFF", 256), cx + Inches(0.57), Inches(2.87), height=Inches(0.72))
    text(s, cx + Inches(0.35), Inches(4.0), Inches(3.1), Inches(0.5), h, size=26, bold=True, color=NAVY)
    text(s, cx + Inches(0.35), Inches(4.55), Inches(3.1), Inches(1.3), b, size=18, color=TEXT, line=1.1)
text(s, Inches(0.7), Inches(6.0), Inches(11.9), Inches(0.5),
     [[("Medir hoy cuesta menos ", {"bold": True, "color": OCEAN}), "que curar enfermedades y recuperar ecosistemas mañana."]],
     size=20)
notes(s, "Cierre: el monitoreo es bueno porque protege la salud, protege los ecosistemas y permite gestionar "
         "con datos. En Ilo tenemos el río Osmore y la bahía: sin medir, no sabríamos si están en riesgo.")

prs.save(OUT)
print("ok", OUT)
