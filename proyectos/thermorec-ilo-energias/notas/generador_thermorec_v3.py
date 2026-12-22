"""THERMOREC-ILO, Unidad 2 (informe final): diapositivas para exponer en 6 partes. Versión 3, temática informal «Cuaderno»
del repositorio (catalogo-estilos.md): hoja con renglones y margen rojo, letra Patrick Hand, fotos pegadas con cinta, resaltador.
Pedido de sbx (2026-12-21): «hazlo con una de las temáticas informales que tiene el repositorio».
Pedido de sbx (2026-12-21) sobre la v1: «la estética parece demasiado IA… la manera en la que pones las imágenes y la
información… al contrario, más color». v2: caliente = naranja, frío = azul (lo que compara el informe); fotos grandes con
marco de color y rótulos sobre la imagen; sin números gigantes ni etiquetas pequeñas en mayúsculas; gráficos nativos a color.
Todas las cifras salen del informe del grupo. Sin video, sin balotario ni créditos (exposición de informe propio).
Uso: python3 -I generador_thermorec_v2.py <carpeta_figuras> <repo_reglas> <salida.pptx>
"""
import os, sys, math
from PIL import Image, ImageDraw, ImageFilter
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData, XyChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION, XL_MARKER_STYLE
from pptx.oxml.ns import qn
from lxml import etree

FIG, REPO, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
LOGO_UNAM = f"{REPO}/conocimiento/referencias-de-estilo/logos/logo_UNAM.png"
LOGO_SELLO = f"{REPO}/conocimiento/referencias-de-estilo/logos/sello_Ingenieria_Ambiental.png"
TMP = "/tmp/recortes_thermorec_v3"; os.makedirs(TMP, exist_ok=True)
FONT = "Patrick Hand"; FONT_SIMB = "Source Sans 3"; DPI = 140
SIMB = set("ΔαηΣ≈→≥≤")  # Patrick Hand no tiene estos signos: van en Source Sans 3
F = lambda n: os.path.join(FIG, n)


def rgb(h): h = h.lstrip("#"); return RGBColor(int(h[:2], 16), int(h[2:4], 16), int(h[4:], 16))
def tup(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


# Paleta «térmica»: frío (azules) vs. caliente (naranjas), sobre azul noche y fondo claro.
# Cuaderno: tinta azul, lapicero rojo, resaltadores. Frío = azul; caliente = rojo/naranja.
NOCHE, AZUL, CELESTE, HIELO = "#1A3A8A", "#1E63C4", "#5DA9E9", "#DCEBFA"
NARANJA, BRASA, ARENA = "#E0531F", "#C62828", "#FDE6D6"
TIT, TXT, SEC, LIN, BLANCO_H = "#1A3A8A", "#222222", "#555555", "#C9C9C9", "#FFFFFF"
CINTA = "#F6E58D"
CLARO = {AZUL: "#CFE3FA", NARANJA: "#FFD9C9", BRASA: "#F9D0D0", NOCHE: "#D6DDF2", CELESTE: "#D7ECFB", "#555555": "#E6E6E6", "#7B8794": "#E6E6E6"}
POSTIT = {AZUL: "#DCEBFA", NARANJA: "#FFE3D3", BRASA: "#FCDADA", NOCHE: "#E3E7F6", CELESTE: "#E2F1FC", "#555555": "#FFF6B3"}
BLANCO = RGBColor(255, 255, 255)
PARTES = {1: "Parte 1 de 6 · Introducción, problema y objetivos", 2: "Parte 2 de 6 · Marco teórico", 3: "Parte 3 de 6 · Materiales y método",
          4: "Parte 4 de 6 · Voltaje y temperatura de las caras", 5: "Parte 5 de 6 · Potencia, eficiencia y ventilador",
          6: "Parte 6 de 6 · Elevador MT3608, discusión y conclusiones", 0: ""}

prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
SW, SH = prs.slide_width, prs.slide_height; BLANK = prs.slide_layouts[6]; NUM = [0]
I = Inches


# ---------- fondos propios (Pillow): degradado frío→cálido y ondas de calor abajo ----------
def fondo_claro(path):
    """Hoja de cuaderno: renglones celestes y margen rojo; franja superior sin renglones para los logos."""
    W, H = 2000, 1125; im = Image.new("RGB", (W, H), "#FFFEF9"); d = ImageDraw.Draw(im)
    y0 = int(1.05 / 7.5 * H); paso = int(0.46 / 7.5 * H)
    for y in range(y0 + paso, H, paso): d.line([(0, y), (W, y)], fill="#CFE0F5", width=2)
    xm = int(0.42 / 13.333 * W); d.line([(xm, y0), (xm, H)], fill="#F08A8A", width=3)
    im.save(path)


def fondo_oscuro(path):
    fondo_claro(path)


BG_CLARO, BG_OSCURO = f"{TMP}/fondo_claro.png", f"{TMP}/fondo_oscuro.png"
fondo_claro(BG_CLARO); fondo_oscuro(BG_OSCURO)


def barra_termica(path, w=1600, h=70):
    """Barra de temperatura de 0 a 160 °C: azul → blanco → naranja → brasa."""
    im = Image.new("RGB", (w, h)); d = ImageDraw.Draw(im)
    stops = [(0, tup(AZUL)), (0.3, tup(CELESTE)), (0.5, (245, 240, 235)), (0.75, tup(NARANJA)), (1, tup(BRASA))]
    for x in range(w):
        t = x / (w - 1)
        for (t0, c0), (t1, c1) in zip(stops, stops[1:]):
            if t0 <= t <= t1:
                u = (t - t0) / (t1 - t0); d.line([(x, 0), (x, h)], fill=tuple(int(c0[i] + (c1[i] - c0[i]) * u) for i in range(3))); break
    im.save(path)


BARRA = f"{TMP}/barra_termica.png"; barra_termica(BARRA)


# ---------- utilidades ----------
def text(s, x, y, w, h, runs, size=20, color=TXT, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
         line=1.15, italic=False, space=0, hang=None):
    tb = s.shapes.add_textbox(I(x), I(y), I(w), I(h)); tf = tb.text_frame; tf.word_wrap = True
    tf.vertical_anchor = anchor
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    paras = runs if isinstance(runs, list) else [runs]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align; p.line_spacing = line; p.space_after = Pt(space)
        if hang:
            pPr = p._p.get_or_add_pPr(); pPr.set("marL", str(int(I(hang)))); pPr.set("indent", str(-int(I(hang))))
        for seg in (para if isinstance(para, list) else [para]):
            t, o = (seg, {}) if isinstance(seg, str) else seg
            t = t.replace(" °C", "\u00a0°C").replace(" %", "\u00a0%").replace(" mW", "\u00a0mW").replace(" mV/", "\u00a0mV/")
            trozos, cur = [], ""
            for ch_ in t:
                if cur and ((ch_ in SIMB) != (cur[-1] in SIMB)): trozos.append(cur); cur = ""
                cur += ch_
            if cur: trozos.append(cur)
            for tz in trozos:
                r = p.add_run(); r.text = tz; f = r.font; f.name = FONT_SIMB if tz[0] in SIMB else FONT; f.size = Pt(o.get("size", size))
                f.bold = o.get("bold", bold); f.italic = o.get("italic", italic)
                c = o.get("color", color); f.color.rgb = rgb(c) if isinstance(c, str) else c
    return tb


def rect(s, x, y, w, h, fill, line=None, lw=1.25, alpha=None):
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, I(x), I(y), I(w), I(h)); r.shadow.inherit = False
    if fill is None: r.fill.background()
    else:
        r.fill.solid(); r.fill.fore_color.rgb = rgb(fill)
        if alpha is not None:
            sf = r.fill._xPr.find(qn("a:solidFill")); clr = sf[0]; a = etree.SubElement(clr, qn("a:alpha")); a.set("val", str(int(alpha * 100000)))
    if line: r.line.color.rgb = rgb(line); r.line.width = Pt(lw)
    else: r.line.fill.background()
    return r


def linea(s, x1, y1, x2, y2, color, wt=2.0, punta=False):
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(x1), I(y1), I(x2), I(y2))
    ln.line.color.rgb = rgb(color); ln.line.width = Pt(wt)
    if punta:
        lnx = ln.line._get_or_add_ln(); te = etree.SubElement(lnx, qn("a:tailEnd")); te.set("type", "triangle"); te.set("w", "med"); te.set("len", "med")
    return ln


def flecha(s, x, y, w, h, color, dirc="der"):
    shp = {"der": MSO_SHAPE.RIGHT_ARROW, "abajo": MSO_SHAPE.DOWN_ARROW, "izq": MSO_SHAPE.LEFT_ARROW, "arriba": MSO_SHAPE.UP_ARROW}[dirc]
    a = s.shapes.add_shape(shp, I(x), I(y), I(w), I(h)); a.fill.solid(); a.fill.fore_color.rgb = rgb(color)
    a.line.fill.background(); a.shadow.inherit = False; return a


def crop(path, w_in, h_in, focus=(0.5, 0.5), zoom=1.0):
    src = Image.open(path).convert("RGB"); tw, th = int(w_in * DPI), int(h_in * DPI); r = tw / th; sw, sh = src.size
    if zoom > 1:
        cw, ch = int(sw / zoom), int(sh / zoom); x0 = int((sw - cw) * focus[0]); y0 = int((sh - ch) * focus[1])
        src = src.crop((x0, y0, x0 + cw, y0 + ch)); sw, sh = src.size
    if sw / sh > r: nw = int(sh * r); x0 = int((sw - nw) * focus[0]); box = (x0, 0, x0 + nw, sh)
    else: nh = int(sw / r); y0 = int((sh - nh) * focus[1]); box = (0, y0, sw, y0 + nh)
    im = src.crop(box).resize((tw, th), Image.LANCZOS)
    out = f"{TMP}/{os.path.basename(path)[:-4]}_{tw}x{th}_{focus[0]}_{focus[1]}_{zoom}.jpg"; im.save(out, quality=88); return out


GIRO = [0]


def foto(s, path, x, y, w, h, focus=(0.5, 0.5), zoom=1.0, marco=None, grosor=4, rot=None):
    """Foto «pegada» en el cuaderno: borde blanco, giro leve y cinta (azul = frío, rosada = caliente, amarilla = neutra)."""
    if rot is None:
        GIRO[0] += 1; rot = [-1.6, 1.2, -0.8, 1.8, -1.2][GIRO[0] % 5] if (w < 6 and h < 4.3) else 0
    m = 0.1
    fr = rect(s, x - m, y - m, w + 2 * m, h + 2 * m, "#FFFFFF", line="#D5D5D5", lw=0.75); fr.rotation = rot
    p = s.shapes.add_picture(crop(path, w, h, focus, zoom), I(x), I(y), I(w), I(h)); p.rotation = rot
    tc = {AZUL: "#BFD9F6", CELESTE: "#BFD9F6", NOCHE: "#BFD9F6", NARANJA: "#F7C6C6", BRASA: "#F7C6C6"}.get(marco, CINTA)
    cw = min(1.3, w * 0.35)
    t1 = rect(s, x + w / 2 - cw / 2, y - m - 0.13, cw, 0.3, tc, alpha=0.85); t1.rotation = rot - 3
    return p


def encajar(s, path, x, y, w, h, alinear="centro", valign="centro"):
    iw, ih = Image.open(path).size; r = min(w / iw, h / ih); pw, ph = iw * r, ih * r
    px = x + (w - pw) / 2 if alinear == "centro" else (x if alinear == "izq" else x + w - pw)
    py = y + (h - ph) / 2 if valign == "centro" else (y if valign == "arriba" else y + h - ph)
    s.shapes.add_picture(path, I(px), I(py), I(pw), I(ph)); return px, py, pw, ph


def rotulo(s, txt, x, y, w, h, fill, color=None, size=17, bold=True, align=PP_ALIGN.CENTER):
    """Etiqueta con resaltador: fondo claro del color y letra del color (tinta)."""
    rect(s, x, y, w, h, CLARO.get(fill, "#FFF59D"))
    text(s, x + 0.08, y, w - 0.16, h, txt, size=size + 2, bold=bold, color=color or fill, align=align, anchor=MSO_ANCHOR.MIDDLE, line=1.0)


def senal(s, txt, xl, yl, xp, yp, fill, w=2.6, h=0.46, size=16):
    """Rótulo sobre la foto con línea hasta el punto que nombra (imagen marcada)."""
    linea(s, xl + w / 2, yl + h / 2, xp, yp, fill, 3, punta=True)
    rect(s, xl, yl, w, h, "#FFFFFF", line=fill, lw=2)
    text(s, xl + 0.06, yl, w - 0.12, h, txt, size=size + 2, bold=True, color=fill, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line=1.0)


def ecuacion(s, nombre, x, y, h):
    iw, ih = Image.open(F(f"eq_{nombre}.png")).size; w = h * iw / ih
    s.shapes.add_picture(F(f"eq_{nombre}.png"), I(x), I(y), I(w), I(h)); return w


def notes(s, t):
    tf = s.notes_slide.notes_text_frame; tf.text = ""
    for i, par in enumerate(t.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        r = p.add_run(); r.text = par; r.font.size = Pt(14); r.font.name = FONT


def nueva(parte, titulo_txt=None, sub=None):
    s = prs.slides.add_slide(BLANK); NUM[0] += 1
    s.shapes.add_picture(BG_CLARO, 0, 0, SW, SH)
    s.shapes.add_picture(LOGO_UNAM, I(0.6), I(0.12), height=I(0.66))
    text(s, 1.45, 0.2, 6.5, 0.6, [[("Universidad Nacional de Moquegua", {"size": 17, "color": TIT})],
                                   [("Escuela Profesional de Ingeniería Ambiental", {"size": 15, "color": SEC})]], line=0.95)
    text(s, 7.0, 0.3, 4.95, 0.4, PARTES[parte], size=17, color=BRASA, align=PP_ALIGN.RIGHT)
    s.shapes.add_picture(LOGO_SELLO, SW - I(1.15), I(0.08), height=I(0.74))
    text(s, 12.2, 7.0, 0.7, 0.35, str(NUM[0]), size=17, color=SEC, align=PP_ALIGN.RIGHT)
    if titulo_txt:
        text(s, 0.6, 1.02, 12.1, 0.7, titulo_txt, size=38, color=TIT, line=0.95)
        if sub: text(s, 0.6, 1.68, 12.1, 0.45, sub, size=21, color=BRASA)
    return s


def pie(s, txt, x=0.6, y=6.55, w=11.4):
    text(s, x, y, w, 0.35, txt, size=14, color=SEC, line=1.0)


def vinetas(s, x, y, w, items, size=20, col=NARANJA, space=10):
    paras = [[("•  ", {"color": col, "size": size + 2})] + (it if isinstance(it, list) else [it]) for it in items]
    return text(s, x, y, w, 4.5, paras, size=size + 2, space=space, line=1.05, hang=0.35)


def panel(s, x, y, w, h, cabeza, col, fondo="#FFFFFF"):
    """Panel rectangular blanco con cabecera de color (sin esquinas redondeadas ni sombra)."""
    pi_ = rect(s, x, y, w, h, POSTIT.get(col, "#FFF6B3"))
    text(s, x + 0.15, y + 0.04, w - 0.3, 0.45, cabeza, size=21, bold=True, color=col)
    linea(s, x + 0.15, y + 0.5, x + min(w - 0.15, 0.15 + 0.13 * len(cabeza)), y + 0.5, col, 1.5)


def _borde(cell, lado, color, w=1.0):
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn(f"a:{lado}")): tcPr.remove(old)
    ln = etree.SubElement(tcPr, qn(f"a:{lado}")); ln.set("w", str(int(Pt(w))))
    sf = etree.SubElement(ln, qn("a:solidFill")); c = etree.SubElement(sf, qn("a:srgbClr")); c.set("val", color.lstrip("#"))


def tabla(s, x, y, w, cols, filas, anchos, size=17, alto=0.42, borde="#7B8794"):
    """Tabla sin relleno de color, solo bordes (preferencia de sbx)."""
    nf, nc = len(filas) + 1, len(cols)
    gt = s.shapes.add_table(nf, nc, I(x), I(y), I(w), I(alto * nf)); tb = gt.table
    tblPr = tb._tbl.tblPr; tblPr.set("firstRow", "0"); tblPr.set("bandRow", "0")
    for j, a in enumerate(anchos): tb.columns[j].width = I(a)
    for i in range(nf):
        tb.rows[i].height = I(alto)
        for j in range(nc):
            c = tb.cell(i, j); c.fill.solid(); c.fill.fore_color.rgb = BLANCO
            c.margin_left = c.margin_right = I(0.08); c.margin_top = c.margin_bottom = I(0.03); c.vertical_anchor = MSO_ANCHOR.MIDDLE
            val = cols[j] if i == 0 else filas[i - 1][j]
            p = c.text_frame.paragraphs[0]; c.text_frame.word_wrap = True
            p.alignment = PP_ALIGN.LEFT if j == 0 else PP_ALIGN.CENTER
            for seg in (val if isinstance(val, list) else [val]):
                t_, o = (seg, {}) if isinstance(seg, str) else seg
                r = p.add_run(); r.text = t_; r.font.name = FONT; r.font.size = Pt(o.get("size", size) + 2)
                r.font.bold = o.get("bold", False); r.font.color.rgb = rgb(o.get("color", BRASA if i == 0 else TXT))
            for lado in ("lnL", "lnR", "lnT", "lnB"): _borde(c, lado, TIT, 1.0)
    return gt


def estilo_grafico(ch, size=15):
    size += 2; ch.font.name = FONT; ch.font.size = Pt(size)
    ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False; ch.legend.font.size = Pt(size + 1)
    # área de trazado blanca para que el gráfico se lea sobre el fondo
    sp = ch._chartSpace; spPr = sp.find(qn("c:spPr"))
    if spPr is None: spPr = etree.SubElement(sp, qn("c:spPr"))
    sf = etree.SubElement(spPr, qn("a:solidFill")); c = etree.SubElement(sf, qn("a:srgbClr")); c.set("val", "FFFFFF")
    ln = etree.SubElement(spPr, qn("a:ln")); ln.set("w", "12700"); lf = etree.SubElement(ln, qn("a:solidFill")); lc = etree.SubElement(lf, qn("a:srgbClr")); lc.set("val", "C5CED8")


def serie_estilo(ser, col, mk, size=9, lw=3, rellena=True, guion=False):
    ser.format.line.color.rgb = rgb(col); ser.format.line.width = Pt(lw); ser.smooth = False
    if guion:
        d = etree.SubElement(ser.format.line._get_or_add_ln(), qn("a:prstDash")); d.set("val", "dash")
    ser.marker.style = mk
    if mk != XL_MARKER_STYLE.NONE:
        ser.marker.size = size; ser.marker.format.fill.solid(); ser.marker.format.fill.fore_color.rgb = rgb(col if rellena else "#FFFFFF")
        ser.marker.format.line.color.rgb = rgb(col)


def divisoria(fondo, parte, tit, temas, focus=(0.5, 0.5), zoom=1.0, acento=NARANJA):
    s = prs.slides.add_slide(BLANK); NUM[0] += 1
    s.shapes.add_picture(BG_CLARO, 0, 0, SW, SH)
    s.shapes.add_picture(LOGO_UNAM, I(0.6), I(0.12), height=I(0.66))
    s.shapes.add_picture(LOGO_SELLO, SW - I(1.15), I(0.08), height=I(0.74))
    foto(s, F(fondo), 7.5, 1.55, 5.0, 4.6, focus=focus, zoom=zoom, marco=acento, rot=2.2)
    text(s, 0.75, 1.3, 6.5, 1.2, f"Parte {parte}", size=66, color=BRASA, line=0.9)
    linea(s, 0.8, 2.42, 3.9, 2.42, BRASA, 3)
    text(s, 4.0, 1.68, 2.0, 0.6, "de 6", size=28, color=SEC)
    text(s, 0.75, 2.7, 6.5, 1.7, tit, size=44, color=TIT, line=0.92)
    vinetas(s, 0.85, 4.45, 6.2, [[(t_, {"color": TXT})] for t_ in temas], size=22, col=BRASA, space=2)
    text(s, 7.5, 6.38, 5.0, 0.35, "Registro fotográfico del grupo (Anexo A del informe).", size=14, color=SEC, align=PP_ALIGN.RIGHT)
    text(s, 12.2, 7.0, 0.7, 0.35, str(NUM[0]), size=17, color=SEC, align=PP_ALIGN.RIGHT)
    return s


TC = list(range(40, 130, 10))
SIN = [0.54, 0.69, 0.86, 1.03, 1.17, 1.36, 1.50, 1.69, 1.85]
CON = [0.65, 0.84, 1.04, 1.28, 1.44, 1.65, 1.86, 2.08, 2.20]
PSIN = [12.2, 19.8, 30.8, 44.2, 57.0, 77.1, 93.8, 119.0, 142.6]
PCON = [17.6, 29.4, 45.1, 68.3, 86.4, 113.4, 144.2, 180.3, 201.7]
ESIN = [0.19, 0.24, 0.30, 0.36, 0.41, 0.47, 0.52, 0.59, 0.64]
ECON = [0.23, 0.29, 0.36, 0.44, 0.50, 0.57, 0.65, 0.72, 0.76]
ECAR = [1.47, 1.89, 2.32, 2.82, 3.15, 3.58, 4.01, 4.44, 4.67]

# =====================================================================================
# 1. PORTADA (modelo de portada UNAM, con foto del montaje)
s = prs.slides.add_slide(BLANK); NUM[0] += 1
s.shapes.add_picture(BG_CLARO, 0, 0, SW, SH)
s.shapes.add_picture(LOGO_UNAM, I(0.6), I(0.12), height=I(0.66))
text(s, 1.45, 0.2, 6.5, 0.6, [[("Universidad Nacional de Moquegua", {"size": 17, "color": TIT})],
                               [("Facultad de Ingeniería y Arquitectura · Escuela Profesional de Ingeniería Ambiental", {"size": 15, "color": SEC})]], line=0.95)
s.shapes.add_picture(LOGO_SELLO, SW - I(1.15), I(0.08), height=I(0.74))
foto(s, F("A1_montaje_hielo.png"), 0.85, 1.65, 5.0, 4.3, focus=(0.4, 0.3), zoom=1.15, marco=AZUL, rot=-2.5)
text(s, 0.85, 6.15, 5.0, 0.45, "Nuestro montaje con hielo en gel", size=20, color=BRASA, align=PP_ALIGN.CENTER)
text(s, 6.5, 1.2, 6.3, 0.45, "Informe final del proyecto · Unidad 2", size=22, color=BRASA)
text(s, 6.5, 1.65, 6.3, 1.0, [[("THERMO", {"color": BRASA}), ("REC", {"color": AZUL}), ("-ILO", {"color": TIT})]], size=66, line=0.9)
text(s, 6.5, 2.65, 6.3, 1.0, "Generador termoeléctrico con módulos Peltier para el aprovechamiento del calor residual industrial en Ilo",
     size=22, color=TIT, line=0.95)
text(s, 6.5, 3.7, 6.3, 0.45, "Caracterización con y sin hielo en gel en la cara fría", size=20, color=SEC)
text(s, 6.5, 4.2, 6.3, 2.5, [[("Curso: ", {"color": BRASA}), "Energías Renovables y Eficiencia Energética"],
                              [("Docente: ", {"color": BRASA}), "Vizcarra Silva, Leila Marilyn"],
                              [("Integrantes: ", {"color": BRASA}),
                               "Yañez Doroshenko, Sebastian Otto · Velasquez Huanca, Danny Rafael · Peraza Apaza, Leonel Adriano · "
                               "Huanca Puma, Alonso Gabriel · Choque Huisa, María Isabel · Cansaya Martinez, Yassmyn Esther"]], size=18, line=1.0, space=4)
text(s, 6.5, 6.3, 6.3, 0.6, [["Ilo – Perú, diciembre de 2026"], [("«Año de la Esperanza y el Fortalecimiento de la Democracia»", {"size": 15})]],
     size=18, color=TIT, line=1.0)
notes(s, "PORTADA (la presenta quien abre la Parte 1).\nDECIR: «Buenos días. Somos el grupo del proyecto THERMOREC-ILO: un generador termoeléctrico con módulos Peltier "
         "para aprovechar el calor residual de las industrias de Ilo. Esta es la Unidad 2, el informe final: comparamos el generador con y sin hielo en gel en la cara fría.»\n"
         "Orden: Parte 1 introducción y objetivos; Parte 2 marco teórico; Parte 3 materiales y método; Parte 4 voltaje y temperaturas; "
         "Parte 5 potencia, eficiencia y ventilador; Parte 6 elevador MT3608, discusión y conclusiones.")

# =====================================================================================
# PARTE 1
divisoria("A3_hielo_90.png", 1, "Introducción, problema y objetivos", ["Calor residual de Ilo", "Qué falló en la Unidad 1", "Objetivos de esta unidad"], focus=(0.5, 0.3))
notes(prs.slides[-1], "PARTE 1. DECIR: «Empiezo con el contexto: de dónde sale el calor que queremos aprovechar, qué problema tuvo el prototipo en la Unidad 1 "
      "y qué nos propusimos en esta unidad.» (Secciones 1 y 2 del informe.)")

# 1.1 contexto: termómetro horizontal a color
s = nueva(1, "Calor residual industrial en Ilo", "Las chimeneas expulsan gases a 90–150 °C que hoy se pierden al ambiente")
X0, X1, Y = 0.8, 12.5, 2.75
def xt(v): return X0 + (X1 - X0) * v / 160
s.shapes.add_picture(BARRA, I(X0), I(Y), I(X1 - X0), I(0.55))
for v in range(0, 161, 20):
    text(s, xt(v) - 0.45, Y + 0.62, 0.9, 0.3, f"{v} °C", size=14, color=SEC, align=PP_ALIGN.CENTER)
rect(s, xt(90), Y - 0.62, xt(150) - xt(90), 0.5, BRASA)
text(s, xt(90), Y - 0.62, xt(150) - xt(90), 0.5, "Gases de chimenea 90–150 °C", size=17, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
rect(s, xt(40), Y + 1.0, xt(120) - xt(40), 0.45, AZUL)
text(s, xt(40), Y + 1.0, xt(120) - xt(40), 0.45, "Ensayado en el laboratorio: 40–120 °C", size=17, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
linea(s, xt(138), Y - 0.1, xt(138), Y + 1.5, TIT, 3)
text(s, xt(138) + 0.1, Y + 1.0, 2.0, 0.55, "138 °C: límite\nde los módulos", size=15, bold=True, color=TIT, line=0.95)
foto(s, F("A8_sin_130.png"), 0.7, 4.8, 3.0, 1.6, focus=(0.5, 0.78), marco=NARANJA)
panel(s, 4.1, 4.65, 4.2, 1.95, "Industria de Ilo", BRASA)
text(s, 4.25, 5.2, 3.95, 1.35, [["Fundición de cobre y producción de harina de pescado (UNAM, 2026)."]], size=17, line=1.08)
panel(s, 8.6, 4.65, 4.1, 1.95, "Generador termoeléctrico", AZUL)
text(s, 8.75, 5.2, 3.85, 1.35, [["Sin partes móviles y de larga vida (Champier, 2017; Jouhara et al., 2021)."]], size=17, line=1.08)
notes(s, "DECIR: «Ilo tiene industria pesada: la fundición de cobre y las plantas de harina de pescado. Sus chimeneas expulsan gases entre 90 y 150 grados. "
         "Es calor de baja y media temperatura: una turbina no es rentable con eso y se pierde al ambiente.»\n"
         "«Los generadores termoeléctricos convierten una diferencia de temperatura en electricidad, sin partes móviles. Por eso son una opción para recuperar ese calor.»\n"
         "Señalar en la barra: rojo, el calor de chimenea; azul, lo que probamos; la línea negra, el límite de 138 °C de los módulos.\n"
         "Dato extra: el control ambiental necesita sensores de partículas y gases que hoy dependen de cables o baterías que fallan con el calor.")

# 1.2 problema: foto grande marcada
s = nueva(1, "Problema: la cara fría se calienta")
foto(s, F("A7_sin_100.png"), 0.65, 1.95, 6.9, 4.45, focus=(0.5, 0.35), marco=NARANJA)
senal(s, "Disipador de aletas (cara fría)", 4.0, 3.75, 3.7, 2.75, NARANJA, w=3.4)
senal(s, "Plancha a 100 °C", 0.85, 5.6, 2.55, 5.15, BRASA, w=2.3)
panel(s, 7.95, 1.95, 4.75, 4.45, "Lo que vimos en la Unidad 1", AZUL)
vinetas(s, 8.15, 2.65, 4.4, [["El disipador ", ("no botaba el calor", {"bold": True, "color": BRASA}), " tan rápido como llegaba."],
                             ["La diferencia de temperatura útil entre las caras quedaba ", ("pequeña", {"bold": True}), "."],
                             ["El voltaje solo alcanzaba cerca del límite de ", ("138 °C", {"bold": True}), "."]], size=19, col=AZUL)
pie(s, "Foto: serie sin hielo, plancha a 100 °C (registro del grupo). Sección 2.1 del informe.")
notes(s, "DECIR: «Este es el montaje sin hielo. Los tres módulos están entre la plancha y este bloque de aluminio con aletas, que es la cara fría. "
         "En la Unidad 1 vimos que el bloque se calentaba: no botaba el calor tan rápido como llegaba. Entonces la diferencia de temperatura entre las caras era pequeña "
         "y el voltaje no alcanzaba para una carga, salvo con la plancha cerca de 138 °C.»\n"
         "Idea clave: enfriar la cara fría es la mejora más directa.")

# 1.3 objetivos
s = nueva(1, "Objetivos")
rect(s, 0.6, 1.8, 12.1, 1.0, "#FFF6B3")
text(s, 0.85, 1.8, 11.7, 1.0, [[("Objetivo general: ", {"bold": True, "color": BRASA}),
                                  ("evaluar, a escala de laboratorio, cuánto mejora el generador al enfriar su cara fría con hielo en gel.", {"color": TXT})]],
     size=22, anchor=MSO_ANCHOR.MIDDLE)
OB = [("A2_termometro.png", (0.5, 0.5), AZUL, "Medir voltaje", "de 40 a 120 °C, sin y con hielo, y ver si se repite la Unidad 1"),
      ("A1_montaje_hielo.png", (0.62, 0.45), NARANJA, "Calcular", "temperatura de la cara fría, ΔT entre caras, potencia y eficiencia"),
      ("A9_ventilador_130.png", (0.5, 0.7), AZUL, "Probar la carga", "¿a qué temperatura arranca el ventilador? Comparar con el MT3608")]
for k, (img, fc, col, tt, txt) in enumerate(OB):
    x = 0.65 + k * 4.1
    foto(s, F(img), x, 3.0, 3.85, 2.1, focus=fc, marco=col)
    rotulo(s, f"{k + 1}. {tt}", x - 0.06, 5.25, 3.97, 0.45, col, size=17)
    text(s, x, 5.78, 3.85, 0.85, txt, size=16, line=1.05)
notes(s, "DECIR: «El objetivo general fue evaluar cuánto mejora el generador al enfriar su cara fría con hielo en gel.»\n"
         "Específicos: 1) medir el voltaje en circuito abierto (sin carga) de 40 a 120 °C, sin y con hielo, y comprobar si se repiten las mediciones de la Unidad 1; "
         "2) medir con termómetro la cara fría y calcular ΔT (diferencia de temperatura) entre caras, potencia máxima y eficiencia; "
         "3) ver a qué temperatura arranca bien el ventilador de 12 V y compararlo con los 2 V que pide el elevador MT3608.\n"
         "Pase a la Parte 2: «Para entender las mediciones, mi compañero/a explicará la teoría.»")

# =====================================================================================
# PARTE 2
divisoria("A6_sin_60.png", 2, "Marco teórico", ["Efecto Seebeck", "Módulos TEC1-12706", "Potencia y eficiencia", "Elevador MT3608"], focus=(0.5, 0.3), acento=CELESTE)
notes(prs.slides[-1], "PARTE 2. DECIR: «Explicaré cuatro ideas: el efecto Seebeck, el módulo que usamos, cómo se calculan la potencia y la eficiencia, y para qué sirve el elevador.» (Sección 3.)")

# 2.1 Seebeck: esquema a color + ecuación
s = nueva(2, "Efecto Seebeck", "Una diferencia de temperatura entre las caras produce un voltaje")
bx, by, bw = 0.75, 2.35, 5.7
rect(s, bx, by, bw, 0.5, AZUL); text(s, bx, by, bw, 0.5, "Cara fría (Tc)", size=18, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
for k in range(4):
    xx = bx + 0.3 + k * 1.37
    rect(s, xx, by + 0.5, 0.52, 1.7, "#7B8794"); text(s, xx, by + 1.1, 0.52, 0.5, "n", size=22, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)
    rect(s, xx + 0.64, by + 0.5, 0.52, 1.7, NOCHE); text(s, xx + 0.64, by + 1.1, 0.52, 0.5, "p", size=22, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)
rect(s, bx, by + 2.2, bw, 0.5, BRASA); text(s, bx, by + 2.2, bw, 0.5, "Cara caliente (Th)", size=18, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
for k in range(3): flecha(s, bx + 0.9 + k * 1.75, by + 2.8, 0.5, 0.7, NARANJA, "arriba")
text(s, bx, by + 3.55, bw, 0.4, "Calor de la plancha", size=17, bold=True, color=NARANJA, align=PP_ALIGN.CENTER)
rect(s, 7.0, 2.3, 5.7, 1.4, "#FFFFFF", line=AZUL, lw=1.5); rect(s, 7.0, 2.3, 0.12, 1.4, AZUL)
ecuacion(s, "seebeck", 7.35, 2.55, 0.9)
vinetas(s, 7.0, 3.95, 5.7, [[("Voc: ", {"bold": True, "color": AZUL}), "voltaje en circuito abierto (sin carga)."],
                            [("N: ", {"bold": True, "color": AZUL}), "módulos en serie;  ", ("α: ", {"bold": True, "color": AZUL}), "coeficiente de Seebeck."],
                            [("ΔT: ", {"bold": True, "color": AZUL}), "diferencia de temperatura entre caras."],
                            ["En serie ", ("se suman los voltajes", {"bold": True, "color": BRASA}), "; la corriente es la misma."]], size=18, col=NARANJA, space=6)
pie(s, "Esquema simplificado de un módulo (elaboración propia). Ecuación (1) del informe, a partir de Jouhara et al. (2021).")
notes(s, "DECIR: «Si las dos uniones de dos semiconductores distintos están a temperaturas diferentes, aparece un voltaje proporcional a esa diferencia. Eso es el efecto Seebeck.»\n"
         "«Para N módulos en serie, el voltaje en circuito abierto es N por alfa por delta T. Despejando, con el voltaje medido estimamos la diferencia de temperatura entre caras.»\n"
         "«En serie, los voltajes se suman, pero la corriente es la misma en todos.»")

# 2.2 TEC1-12706: foto panorámica marcada + datos
s = nueva(2, "Módulos TEC1-12706", "Un refrigerador Peltier que también funciona como generador")
foto(s, F("A6_sin_60.png"), 0.65, 2.3, 7.6, 4.1, focus=(0.5, 0.35), marco=AZUL)
senal(s, "Bloque con disipador", 3.95, 2.5, 3.6, 3.15, AZUL, w=2.7)
senal(s, "3 módulos en serie (debajo)", 0.85, 4.45, 3.3, 3.95, NARANJA, w=3.2)
senal(s, "Plancha VELP", 4.8, 5.55, 3.8, 5.0, BRASA, w=2.0)
for k, (dato, txt, col) in enumerate([("127 pares", "de semiconductores, según su denominación", AZUL),
                                      ("6 A", "de corriente nominal: está hecho para enfriar", NOCHE),
                                      ("138 °C", "límite de diseño para no dañarlos (UNAM, 2026)", BRASA)]):
    y = 2.3 + k * 1.38
    rect(s, 8.65, y, 0.12, 1.15, col)
    text(s, 8.95, y, 3.8, 0.5, dato, size=26, bold=True, color=col)
    text(s, 8.95, y + 0.5, 3.8, 0.7, txt, size=17, line=1.05)
pie(s, "Foto: arreglo bajo el bloque con disipador, plancha a 60 °C (grupo). Reversibilidad Peltier–Seebeck: Jouhara et al. (2021). TEC: refrigerador termoeléctrico.")
notes(s, "DECIR: «El TEC1-12706 es un módulo comercial hecho para enfriar (celda Peltier). Su nombre indica 127 pares de semiconductores y 6 amperios nominales.»\n"
         "«Como los efectos Peltier y Seebeck son reversibles, el mismo módulo genera electricidad si le imponemos una diferencia de temperatura.»\n"
         "«Fijamos 138 °C como límite para no dañar los módulos.» Siglas: TEC = thermoelectric cooler (refrigerador termoeléctrico).")

# 2.3 potencia y eficiencia: tres paneles con cabecera de color
s = nueva(2, "Potencia máxima y eficiencia", "Del voltaje medido se calculan la potencia, el calor y la eficiencia")
PAN = [("1. Potencia máxima", "pmax", "Cuando la carga iguala la resistencia interna: Rint = N·Rm.", NARANJA),
       ("2. Calor que atraviesa", "calor", "Por conducción. Km: conductancia térmica de un módulo.", BRASA),
       ("3. Eficiencia", "eta", "Sin calor Peltier ni efecto Joule: da el orden de magnitud.", AZUL)]
for k, (cab, eq, txt, col) in enumerate(PAN):
    x = 0.6 + k * 4.12
    panel(s, x, 2.3, 3.86, 2.75, cab, col)
    encajar(s, F(f"eq_{eq}.png"), x + 0.2, 2.95, 3.46, 1.0)
    text(s, x + 0.2, 4.05, 3.46, 0.95, txt, size=16, line=1.05, align=PP_ALIGN.CENTER)
rect(s, 0.6, 5.3, 12.1, 1.15, "#FFF6B3")
encajar(s, F("eq_carnot.png"), 0.85, 5.4, 3.0, 0.95, alinear="izq")
rect(s, 0.85, 5.4, 3.0, 0.95, "#FFFFFF", alpha=0.0)
text(s, 4.2, 5.3, 8.3, 1.15, [[("Límite de Carnot: ", {"bold": True, "color": BRASA}),
                              ("ninguna máquina térmica lo supera; los generadores reales logran solo una fracción (Champier, 2017).", {"color": TXT})]],
     size=20, anchor=MSO_ANCHOR.MIDDLE)
pie(s, "Ecuaciones (2) a (5) del informe; Carnot según Çengel y Boles (2019). Tc y Th: temperaturas absolutas de las caras fría y caliente.")
notes(s, "DECIR: «El generador se comporta como una fuente con resistencia interna N por Rm. La potencia es máxima cuando la carga iguala esa resistencia: voltaje al cuadrado entre cuatro veces la resistencia interna.»\n"
         "«El calor que atraviesa es N por Km por delta T, y la eficiencia es la potencia entre ese calor. No cuenta el calor Peltier ni el efecto Joule, así que da el orden de magnitud.»\n"
         "«Ninguna máquina supera la eficiencia de Carnot, que depende solo de las temperaturas absolutas.»")

# 2.4 MT3608: cadena con imágenes
s = nueva(2, "Elevador de voltaje MT3608", "Sube el voltaje a costa de la corriente: necesita al menos 2 V de entrada")
foto(s, F("A6_sin_60.png"), 0.65, 2.35, 3.5, 2.6, focus=(0.45, 0.3), zoom=1.3, marco=NARANJA)
rotulo(s, "Generador: 3 módulos", 0.59, 5.08, 3.62, 0.45, NARANJA)
flecha(s, 4.4, 3.25, 0.9, 0.8, SEC)
rect(s, 5.5, 2.35, 2.9, 2.6, NOCHE)
text(s, 5.5, 2.55, 2.9, 2.2, [[("MT3608", {"size": 30, "bold": True})], ["convertidor elevador (boost)"], [("entrada 2–24 V", {"bold": True, "color": "#FFB27F"})], [("salida hasta 28 V", {"bold": True, "color": "#9ED0F5"})]],
     size=16, color=BLANCO, align=PP_ALIGN.CENTER, line=1.1, space=4)
rotulo(s, "Elevador", 5.44, 5.08, 3.02, 0.45, NOCHE)
flecha(s, 8.65, 3.25, 0.9, 0.8, SEC)
foto(s, F("A9_ventilador_130.png"), 9.8, 2.35, 2.9, 2.6, focus=(0.5, 0.72), marco=AZUL)
rotulo(s, "Carga: ventilador o sensor", 9.74, 5.08, 3.02, 0.45, AZUL)
rect(s, 0.6, 5.8, 12.1, 0.62, "#FFFFFF", line=BRASA, lw=1.5)
text(s, 0.8, 5.8, 11.7, 0.62, [["Como la potencia se conserva, ", ("2 V es el mínimo", {"bold": True, "color": BRASA}), " que debe dar el generador para usar el elevador (Özdisan Elektronik, s. f.)."]],
     size=18, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "DECIR: «El MT3608 es un convertidor elevador, en inglés boost. Acepta de 2 a 24 voltios y entrega hasta 28.»\n"
         "«No crea energía: sube el voltaje bajando la corriente. Para nosotros importa que necesita al menos 2 voltios. Ese es el umbral que buscamos en los resultados.»\n"
         "Nota: en las pruebas el MT3608 no se conectó; solo comparamos el voltaje con su mínimo. Pase a la Parte 3.")

# =====================================================================================
# PARTE 3
divisoria("A1_montaje_hielo.png", 3, "Materiales y método", ["Materiales y equipos", "Montaje y conexión en serie", "Procedimiento de medición"], focus=(0.45, 0.3))
notes(prs.slides[-1], "PARTE 3. DECIR: «Les muestro los materiales, cómo se armó y conectó el generador y el procedimiento de medición.» (Sección 4.)")

# 3.1 materiales: tabla con bordes + fotos rotuladas
s = nueva(3, "Materiales y equipos")
MAT = [["Módulo termoeléctrico TEC1-12706", "3", "En serie"], ["Bloque de aluminio con disipador", "1", "Cara fría"],
       ["Pasta térmica PT-M25", "1", "Contacto módulo–bloque"], ["Plancha calefactora VELP AREC", "1", "Fuente de calor"],
       ["Multímetro digital ANENG DM850", "1", "Medir voltaje"], ["Termómetro digital de punzón", "1", "Cara fría"],
       ["Hielo en gel (bolsa)", "1", "Enfriar la cara fría"], ["Ventilador de 12 V (CC)", "1", "Carga de prueba"],
       ["Elevador MT3608", "1", "No usado en las pruebas"], ["Cables, pinzas y guantes", "–", "Conexión y seguridad"]]
text(s, 0.6, 1.85, 7.4, 0.35, [[("Tabla 1. ", {"bold": True, "color": AZUL}), ("Materiales y equipos utilizados", {"italic": True})]], size=15)
tabla(s, 0.6, 2.25, 7.4, ["Material o equipo", "Cant.", "Uso"], MAT, [4.15, 0.8, 2.45], size=15, alto=0.37)
pie(s, "Adaptada de la Tabla 1 del informe. CC: corriente continua.", y=6.4, w=7.4)
for (img, fc, lab, col, x, y, w, h) in [("A4_hielo_100.png", (0.5, 0.25), "Plancha y hielo en gel", NARANJA, 8.45, 1.95, 4.25, 2.35),
                                       ("A2_termometro.png", (0.45, 0.5), "Termómetro", AZUL, 8.45, 4.55, 2.05, 1.85),
                                       ("A9_ventilador_130.png", (0.5, 0.75), "Ventilador 12 V", AZUL, 10.65, 4.55, 2.05, 1.85)]:
    foto(s, F(img), x, y, w, h, focus=fc, marco=col)
    rotulo(s, lab, x - 0.06, y + h - 0.38, w + 0.12, 0.44, col, size=15)
notes(s, "DECIR: «Usamos tres módulos TEC1-12706 en serie, un bloque de aluminio con disipador como cara fría, pasta térmica para el contacto, "
         "una plancha calefactora VELP AREC, un multímetro digital para el voltaje, un termómetro de punzón, una bolsa de hielo en gel y un ventilador de 12 voltios como carga.»\n"
         "«El elevador MT3608 estaba en la lista, pero no se usó en las pruebas.» La temperatura de la plancha es la de su pantalla.")

# 3.2 montaje: foto grande con rótulos
s = nueva(3, "Montaje con hielo en gel")
px, py, pw, ph = 0.65, 1.9, 8.3, 4.55
foto(s, F("A1_montaje_hielo.png"), px, py, pw, ph, focus=(0.5, 0.25), marco=AZUL)
HC = 900 * ph / pw; Y0 = (677 - HC) * 0.25
def pxy(fx, fy): return px + fx * pw, py + (fy * 677 - Y0) / HC * ph
for (lab, fx, fy, xl, yl, col, w) in [("Hielo en gel", 0.37, 0.22, 0.85, 2.1, AZUL, 2.0), ("Bloque con aletas", 0.46, 0.34, 3.6, 2.05, CELESTE, 2.3),
                                      ("Plancha a 40 °C", 0.28, 0.57, 0.85, 4.95, BRASA, 2.3), ("Termómetro", 0.80, 0.52, 6.6, 3.3, NARANJA, 1.9),
                                      ("Ventilador", 0.94, 0.44, 6.85, 2.3, NOCHE, 1.7)]:
    xp, yp = pxy(fx, fy); senal(s, lab, xl, yl, xp, yp, col, w=w)
panel(s, 9.35, 1.9, 3.35, 4.55, "Cómo se armó", NARANJA)
vinetas(s, 9.5, 2.55, 3.1, ["Mismo montaje de la Unidad 1.", "Módulos con pasta térmica, entre la plancha y el bloque.",
                            "Con hielo: la bolsa va sobre el bloque y sus aletas."], size=17, col=AZUL, space=8)
pie(s, "Foto: montaje con hielo en gel y termómetro de punzón (registro del grupo, Figura A1 del informe).")
notes(s, "DECIR: «Mantuvimos el montaje de la Unidad 1: los tres módulos con pasta térmica, sobre la plancha y debajo del bloque de aluminio con aletas.»\n"
         "Señalar: la bolsa de hielo en gel sobre el bloque; el bloque con aletas, que es la cara fría; la plancha que marca 40 °C; el termómetro de punzón midiendo la cara fría; el ventilador de 12 V.")

# 3.3 conexión en serie: esquema a color
s = nueva(3, "Conexión en serie de los tres módulos", "El negro de un módulo va con el rojo del siguiente")
for k in range(3):
    x = 1.1 + k * 3.85
    rect(s, x, 3.3, 3.1, 1.0, NOCHE)
    text(s, x, 3.3, 3.1, 1.0, [[("Módulo " + str(k + 1), {"bold": True, "size": 22})], ["TEC1-12706"]], size=16, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line=1.0)
    text(s, x + 0.05, 2.72, 1.2, 0.4, "rojo", size=16, bold=True, color="#C62828"); text(s, x + 1.85, 2.72, 1.2, 0.4, "negro", size=16, bold=True, color=TIT, align=PP_ALIGN.RIGHT)
    linea(s, x + 0.35, 3.1, x + 0.35, 3.3, "#C62828", 4); linea(s, x + 2.75, 3.1, x + 2.75, 3.3, "#222222", 4)
    if k < 2:
        linea(s, x + 2.75, 3.1, x + 3.5, 3.1, "#222222", 4); linea(s, x + 3.5, 3.1, x + 4.2, 3.1, "#C62828", 4)
        rotulo(s, f"Empalme {k + 1}", x + 2.65, 2.3, 1.65, 0.38, SEC, size=13)
rotulo(s, "(+)", 0.45, 2.75, 0.6, 0.45, BRASA, size=20); rotulo(s, "(−)", 12.3, 2.75, 0.6, 0.45, NOCHE, size=20)
rect(s, 1.1, 4.42, 10.8, 0.52, CELESTE); text(s, 1.1, 4.42, 10.8, 0.52, "Bloque de aluminio con disipador de aletas (cara fría)", size=17, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
rect(s, 1.1, 5.02, 10.8, 0.52, BRASA); text(s, 1.1, 5.02, 10.8, 0.52, "Plancha calefactora (cara caliente)", size=17, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.6, 5.72, 12.1, 0.7, [["El rojo del módulo 1 ", ("(+)", {"bold": True, "color": BRASA}), " y el negro del módulo 3 ", ("(−)", {"bold": True}),
                               " van al multímetro o al ventilador. Con hielo, la bolsa se coloca sobre el bloque."]], size=18, line=1.08)
pie(s, "Esquema redibujado de la Figura 1 del informe (elaboración propia).")
notes(s, "DECIR: «La conexión es en serie: el cable negro de un módulo se une con el rojo del siguiente. El rojo del módulo 1 es el positivo y el negro del módulo 3 el negativo.»\n"
         "«Esos extremos van al multímetro para medir el voltaje, o directo al ventilador. En serie se suman los voltajes de los tres módulos.»")

# 3.4 procedimiento: secuencia de fotos con flechas
s = nueva(3, "Procedimiento", "Cada 10 °C, de 40 a 120 °C: primero sin hielo y luego con hielo")
PASOS = [("A6_sin_60.png", (0.4, 0.8), "1. Programar", "la plancha (desde 40 °C)", NARANJA),
         ("A3_hielo_90.png", (0.45, 0.4), "2. Esperar 4 min", "en cada temperatura", BRASA),
         ("A8_sin_130.png", (0.6, 0.3), "3. Medir Voc", "con el multímetro, sin carga", AZUL),
         ("A9_ventilador_130.png", (0.5, 0.72), "4. Ventilador", "¿arranca con buena potencia?", NOCHE),
         ("A5_hielo_120.png", (0.45, 0.35), "5. Repetir", "+10 °C hasta 120; luego con hielo", CELESTE)]
for k, (img, fc, tt, txt, col) in enumerate(PASOS):
    x = 0.65 + k * 2.5
    foto(s, F(img), x, 2.35, 2.0, 2.25, focus=fc, marco=col)
    rotulo(s, tt, x - 0.06, 4.72, 2.12, 0.44, col, size=16)
    text(s, x - 0.05, 5.25, 2.1, 0.8, txt, size=15, line=1.05, align=PP_ALIGN.CENTER)
    if k < 4: flecha(s, x + 2.08, 3.2, 0.36, 0.5, SEC)
rect(s, 0.6, 6.05, 12.1, 0.42, "#FFFFFF", line=LIN)
text(s, 0.75, 6.05, 11.8, 0.42, [[("Criterio nuevo: ", {"bold": True, "color": BRASA}), "solo cuenta si el ventilador gira con buena potencia; un giro lento o intermitente es «arranque débil»."]],
     size=15, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "DECIR: «Programamos la plancha a 40 °C, esperamos 4 minutos y medimos el voltaje sin carga, en circuito abierto. Luego conectamos el ventilador y vimos si arrancaba.»\n"
         "«Subimos de 10 en 10 hasta 120 °C: 9 ensayos. Primero toda la serie sin hielo y después con la bolsa de hielo sobre la cara fría.»\n"
         "«Fuimos más estrictos: solo contamos el arranque si giraba con buena potencia.» Con el termómetro medimos la cara fría con hielo a 40 °C. Pase a la Parte 4.")

# =====================================================================================
# PARTE 4
divisoria("A5_hielo_120.png", 4, "Resultados: voltaje y temperatura de las caras", ["Voltaje en circuito abierto", "Repetibilidad con la Unidad 1", "Cara fría y corte térmico"], focus=(0.5, 0.35), acento=CELESTE)
notes(prs.slides[-1], "PARTE 4. DECIR: «Presento los primeros resultados: el voltaje, si se repite la Unidad 1 y qué temperatura tiene la cara fría.» (Secciones 5.1 y 5.2.)")

# 4.1 voltaje: gráfico XY nativo a color
s = nueva(4, "Voltaje en circuito abierto", "Con hielo subió de 0,65 a 2,20 V; sin hielo, de 0,54 a 1,85 V")
cd = XyChartData()
s1 = cd.add_series("Sin hielo"); [s1.add_data_point(t, v) for t, v in zip(TC, SIN)]
s2 = cd.add_series("Con hielo en gel"); [s2.add_data_point(t, v) for t, v in zip(TC, CON)]
s3 = cd.add_series("2 V (mínimo del MT3608)"); s3.add_data_point(40, 2.0); s3.add_data_point(140, 2.0)
s4 = cd.add_series("Unidad 1, sin hielo (ajuste)"); [s4.add_data_point(t, 0.01621 * t - 0.113) for t in (60, 150)]
ch = s.shapes.add_chart(XL_CHART_TYPE.XY_SCATTER_LINES, I(0.6), I(2.25), I(8.3), I(4.25), cd).chart
estilo_grafico(ch)
for ser, col, mk, ex in zip(ch.plots[0].series, (NARANJA, AZUL, BRASA, "#7B8794"), (XL_MARKER_STYLE.CIRCLE, XL_MARKER_STYLE.SQUARE, XL_MARKER_STYLE.NONE, XL_MARKER_STYLE.NONE), range(4)):
    serie_estilo(ser, col, mk, lw=3 if ex < 2 else 2, guion=ex >= 2)
va = ch.value_axis; va.minimum_scale = 0.4; va.maximum_scale = 2.4; va.major_unit = 0.4; va.has_major_gridlines = True
va.major_gridlines.format.line.color.rgb = rgb("#E4E9EF"); va.has_title = True; va.axis_title.text_frame.text = "Voltaje (V)"
va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(15); va.tick_labels.number_format = "0.0"; va.tick_labels.number_format_is_linked = False
ca = ch.category_axis; ca.minimum_scale = 30; ca.maximum_scale = 150; ca.major_unit = 10; ca.has_title = True
ca.axis_title.text_frame.text = "Temperatura de la plancha (°C)"; ca.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(15)
for k, (dato, txt, col) in enumerate([("+21 % de pendiente", "19,9 frente a 16,4 mV/°C", AZUL), ("1,22 veces", "el voltaje con hielo / sin hielo (1,19 a 1,24)", NARANJA),
                                      ("R² mayor que 0,998", "las dos series son rectas", NOCHE)]):
    y = 2.3 + k * 1.4
    rect(s, 9.3, y, 0.12, 1.15, col)
    text(s, 9.6, y, 3.2, 0.5, dato, size=21, bold=True, color=col)
    text(s, 9.6, y + 0.5, 3.2, 0.7, txt, size=16, line=1.05)
pie(s, "Gráfico con los datos de la Tabla 2 y la Tabla 3 del informe (editable). Voc: voltaje en circuito abierto. R²: coeficiente de determinación.")
notes(s, "DECIR: «El voltaje crece en línea recta con la temperatura de la plancha. Sin hielo, de 0,54 a 1,85 V; con hielo, de 0,65 a 2,20 V.»\n"
         "«La pendiente con hielo es 19,9 milivoltios por grado, 21 % mayor. A la misma temperatura, el voltaje con hielo es 1,22 veces el de sin hielo en promedio.»\n"
         "Señalar: la línea roja punteada es 2 V, el mínimo del MT3608; la gris es el ajuste de la Unidad 1, que coincide con la serie sin hielo.\n"
         "Si preguntan por 130 °C: sale del ajuste lineal; sin hielo coincide con los 2,01 V medidos en la Unidad 1.")

# 4.2 repetibilidad: tabla + foto
s = nueva(4, "Las mediciones se repitieron", "Sin hielo, la Unidad 2 difiere de la Unidad 1 en 0,01 V como máximo")
text(s, 0.6, 2.2, 7.9, 0.35, [[("Tabla 3. ", {"bold": True, "color": AZUL}), ("Ajuste lineal V = a·T + b de cada serie", {"italic": True})]], size=15)
tabla(s, 0.6, 2.6, 7.9, ["Serie", "a (mV/°C)", "b (V)", "R²", "Intervalo"],
      [["Unidad 1, sin hielo", "16,21 ± 0,12", "−0,113", "0,9996", "60–150 °C"],
       ["Unidad 2, sin hielo", [("16,42 ± 0,15", {"bold": True, "color": NARANJA})], "−0,126", "0,9994", "40–120 °C"],
       ["Unidad 2, con hielo", [("19,88 ± 0,33", {"bold": True, "color": AZUL})], "−0,142", "0,9981", "40–120 °C"]],
      [2.45, 1.6, 1.1, 1.1, 1.65], size=17, alto=0.55)
pie(s, "± es el error estándar de la pendiente (Anexo B del informe).", y=4.85, w=7.9)
panel(s, 0.6, 5.25, 7.9, 1.25, "Solo 1,3 % de diferencia entre pendientes", NARANJA)
text(s, 0.8, 5.78, 7.5, 0.7, "Con 4 min de espera salió lo mismo que con 2 min en la Unidad 1.", size=18, anchor=MSO_ANCHOR.MIDDLE)
foto(s, F("A7_sin_100.png"), 8.95, 2.25, 3.75, 4.2, focus=(0.5, 0.6), marco=NARANJA)
rotulo(s, "Sin hielo, 100 °C: 1,50 V", 8.89, 5.95, 3.87, 0.44, NARANJA, size=15)
notes(s, "DECIR: «Comparamos con la Unidad 1. La pendiente sin hielo fue 16,42 y en la Unidad 1 fue 16,21: solo 1,3 % de diferencia.»\n"
         "«En las siete temperaturas comunes, de 60 a 120 °C, los voltajes difieren como máximo en 0,01 V. Además, 2 minutos de espera ya eran suficientes.»\n"
         "Aclarar si preguntan: son dos series, no repeticiones en una misma sesión.")

# 4.3 cara fría: foto grande del termómetro + tabla
s = nueva(4, "Temperatura de la cara fría")
foto(s, F("A2_termometro.png"), 0.65, 1.9, 5.6, 4.55, focus=(0.42, 0.5), marco=AZUL)
senal(s, "16,8 °C medido", 3.1, 2.15, 2.4, 3.05, AZUL, w=2.4, size=18)
rotulo(s, "Cara fría con hielo · plancha a 40 °C", 0.59, 6.03, 5.72, 0.44, NOCHE, size=15)
text(s, 6.75, 1.95, 6.0, 0.4, [[("ΔT efectiva entre caras = ", {"bold": True}), ("Voc / (N·α)", {"bold": True, "color": AZUL})]], size=20)
tabla(s, 6.75, 2.5, 5.95, ["Plancha", "Sin hielo", "Con hielo"],
      [["40 °C", "3,6 °C", "4,3 °C"], ["80 °C", "7,8 °C", "9,6 °C"], ["120 °C", [("12,3 °C", {"bold": True, "color": NARANJA})], [("14,7 °C", {"bold": True, "color": AZUL})]]],
      [1.95, 2.0, 2.0], size=19, alto=0.52)
panel(s, 6.75, 4.85, 5.95, 1.6, "Ojo al exponer", BRASA)
text(s, 6.95, 5.38, 5.6, 1.0, "Solo se midió ese punto. Las demás ΔT usan α = 0,05 V/°C por módulo (valor típico) y N = 3.", size=16, line=1.05)
notes(s, "DECIR: «Con el termómetro de punzón medimos 16,8 °C en la cara fría con hielo, con la plancha a 40 °C. Fue la única temperatura de cara que medimos.»\n"
         "«Para las demás usamos la ecuación de Seebeck: delta T igual al voltaje entre N por alfa, con alfa 0,05 V por grado.»\n"
         "«A 120 °C, la diferencia efectiva entre caras pasa de 12,3 °C sin hielo a 14,7 °C con hielo.» (Tabla 4 del informe.)")

# 4.4 corte térmico: capas a color
s = nueva(4, "Corte térmico con hielo", "Casi todo el escalón de temperatura se pierde antes de llegar a los módulos")
CAPAS = [("Plancha calefactora", "40,0 °C (pantalla)", "120,0 °C (pantalla)", BRASA, BLANCO_H),
         ("Cara caliente de los módulos", "21,1 °C", "40,8 °C", NARANJA, BLANCO_H),
         ("Módulos TEC1-12706", "ΔT = 4,3 °C", "ΔT = 14,7 °C", NOCHE, BLANCO_H),
         ("Cara fría (bloque)", "16,8 °C (medido)", "26,1 °C", CELESTE, BLANCO_H),
         ("Hielo en gel", "12,9 °C", "12,9 °C", HIELO, TIT)]
rotulo(s, "Plancha a 40 °C", 4.4, 2.3, 3.7, 0.45, SEC, size=18); rotulo(s, "Plancha a 120 °C", 8.4, 2.3, 3.7, 0.45, SEC, size=18)
for k, (nom, v40, v120, col, tc) in enumerate(CAPAS):
    y = 2.9 + k * 0.7
    text(s, 0.6, y, 3.7, 0.64, nom, size=18, bold=True, color=TIT, anchor=MSO_ANCHOR.MIDDLE)
    for x, v in ((4.4, v40), (8.4, v120)):
        rect(s, x, y, 3.7, 0.64, col)
        text(s, x, y, 3.7, 0.64, v, size=19, bold=True, color=tc, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
flecha(s, 12.3, 2.9, 0.5, 3.45, SEC, "abajo")
pie(s, "Redibujado de la Figura 5 del informe. Solo la cara fría a 40 °C fue medida; el resto se calculó con un modelo simple (Rb = 0,5 K/W).")
notes(s, "DECIR: «A 40 °C, la plancha marca 40, pero la cara caliente de los módulos estaría a solo 21 °C. Entre las caras hay apenas 4,3 °C.»\n"
         "«Es el hallazgo central: casi todo el escalón se pierde entre la plancha y la cara caliente; solo una parte llega a los semiconductores.»\n"
         "«La cara fría sube de 16,8 a 26,1 °C a 120 °C porque el gel se calienta: eso frena la mejora a temperaturas altas.»\n"
         "Aclarar: solo la cara fría a 40 °C es medida; el resto se calculó con Rb = 0,5 K/W (resistencia térmica del bloque hacia el gel). Pase a la Parte 5.")

# =====================================================================================
# PARTE 5
divisoria("A9_ventilador_130.png", 5, "Resultados: potencia, eficiencia y ventilador", ["Potencia máxima", "Eficiencia y límite de Carnot", "Gráfico en 3D", "Prueba con el ventilador"], focus=(0.5, 0.6))
notes(prs.slides[-1], "PARTE 5. DECIR: «Ahora vemos cuánta potencia sale, qué tan eficiente es el generador, el gráfico 3D y la prueba con el ventilador.» (Secciones 5.3 a 5.5.)")

# 5.1 potencia: gráfico de líneas nativo
s = nueva(5, "Potencia máxima calculada", "A 120 °C, el hielo la subió de 143 a 202 mW (+41 %)")
cd = CategoryChartData(); cd.categories = [f"{x} °C" for x in TC]
cd.add_series("Sin hielo", PSIN); cd.add_series("Con hielo en gel", PCON)
ch = s.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, I(0.6), I(2.25), I(8.3), I(4.25), cd).chart
estilo_grafico(ch)
va = ch.value_axis; va.minimum_scale = 0; va.maximum_scale = 220; va.major_unit = 50; va.has_major_gridlines = True
va.major_gridlines.format.line.color.rgb = rgb("#E4E9EF"); va.has_title = True; va.axis_title.text_frame.text = "Potencia máxima (mW)"
va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(15)
for ser, col, mk in zip(ch.plots[0].series, (NARANJA, AZUL), (XL_MARKER_STYLE.CIRCLE, XL_MARKER_STYLE.SQUARE)):
    serie_estilo(ser, col, mk)
    dl = ser.points[8].data_label; dl.has_text_frame = True; dl.text_frame.text = f"{round(ser.values[8])} mW"
    r = dl.text_frame.paragraphs[0].runs[0]; r.font.size = Pt(17); r.font.bold = True; r.font.color.rgb = rgb(col)
    dl.position = XL_LABEL_POSITION.ABOVE if col == AZUL else XL_LABEL_POSITION.BELOW
panel(s, 9.25, 2.25, 3.45, 1.75, "Fórmula", NARANJA)
encajar(s, F("eq_pmax.png"), 9.4, 2.82, 3.15, 1.05)
vinetas(s, 9.25, 4.2, 3.45, [["Rm = 2 Ω por módulo y N = 3."], ["Depende del ", ("voltaje al cuadrado", {"bold": True, "color": AZUL}), ": el hielo la sube 41–54 %."],
                             ["Es calculada: no se midió la corriente."]], size=16, col=AZUL, space=6)
pie(s, "Valores de la Tabla 4 del informe. Gráfico editable.")
notes(s, "DECIR: «La potencia máxima se calculó con voltaje al cuadrado entre cuatro por N por Rm, con 2 ohmios por módulo, que es un valor típico.»\n"
         "«Como depende del cuadrado del voltaje, el 22 % más de voltaje se vuelve 41 a 54 % más de potencia. A 120 °C pasa de 143 a 202 milivatios.»\n"
         "Importante: es potencia calculada, no medida. Pero la mejora relativa sale directo de los voltajes medidos y no depende de los parámetros del módulo.")

# 5.2 eficiencia: gráfico nativo con Carnot
s = nueva(5, "Eficiencia y límite de Carnot", "Con hielo: 0,76 % a 120 °C, cerca del 16 % del límite de Carnot entre caras")
cd = CategoryChartData(); cd.categories = [f"{x} °C" for x in TC]
cd.add_series("Límite de Carnot (con hielo)", ECAR); cd.add_series("Con hielo en gel", ECON); cd.add_series("Sin hielo", ESIN)
ch = s.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, I(0.6), I(2.25), I(7.6), I(4.25), cd).chart
estilo_grafico(ch)
va = ch.value_axis; va.minimum_scale = 0; va.maximum_scale = 5; va.major_unit = 1; va.has_major_gridlines = True
va.major_gridlines.format.line.color.rgb = rgb("#E4E9EF"); va.has_title = True; va.axis_title.text_frame.text = "Eficiencia (%)"
va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(15)
for ser, col, mk, g in zip(ch.plots[0].series, (NOCHE, AZUL, NARANJA), (XL_MARKER_STYLE.TRIANGLE, XL_MARKER_STYLE.SQUARE, XL_MARKER_STYLE.CIRCLE), (True, False, False)):
    serie_estilo(ser, col, mk, guion=g)
panel(s, 8.55, 2.25, 4.15, 4.25, "A 120 °C con hielo", AZUL)
text(s, 8.75, 2.9, 3.8, 3.5, [[("26,4 W", {"bold": True, "color": BRASA}), " de calor atraviesan los módulos."],
                              [("0,20 W", {"bold": True, "color": AZUL}), " salen como electricidad."],
                              [("1,23 W", {"bold": True, "color": NOCHE}), " como máximo según Carnot, porque la ΔT entre caras es pequeña."],
                              ["Con hielo, la eficiencia sube ", ("19–24 %", {"bold": True}), "."]], size=18, line=1.08, space=10)
pie(s, "Tablas 4 y 5 y Figura 9 del informe. Calculado con Km = 0,6 W/°C por módulo; el límite de Carnot usa las temperaturas calculadas de las caras.")
notes(s, "DECIR: «Con la plancha a 120 °C y hielo, por los módulos pasan unos 26,4 W de calor y solo 0,20 W salen como electricidad: 0,76 % de eficiencia. Sin hielo era 0,64 %.»\n"
         "«Un generador ideal de Carnot entre esas caras convertiría 1,23 W: su límite es 4,67 %. Llegamos al 16 % de ese límite, normal en generadores reales (Champier, 2017).»\n"
         "«Los valores absolutos dependen de parámetros típicos; la mejora relativa con hielo, 19 a 24 %, no.»")

# 5.3 3D
s = nueva(5, "Gráfico en tres dimensiones", "Con 4 módulos bastaría ΔT = 10 °C para llegar a 2 V; con 3 hacen falta 13,3 °C")
rect(s, 0.6, 2.25, 8.0, 4.25, "#FFFFFF", line=LIN)
encajar(s, F("superficie_3d.png"), 0.7, 2.3, 7.8, 4.15)
for k, (lab, txt, col) in enumerate([("Altura", "potencia máxima teórica", NARANJA), ("Color", "voltaje: azul bajo, rojo alto", BRASA),
                                     ("Línea negra", "2 V, el mínimo del MT3608", NOCHE), ("4 módulos", "+33 % de potencia a la misma ΔT (no medido)", AZUL)]):
    y = 2.3 + k * 1.05
    rotulo(s, lab, 8.95, y, 1.55, 0.45, col, size=15)
    text(s, 10.65, y - 0.02, 2.1, 0.95, txt, size=16, line=1.05)
pie(s, "Superficie con Pmax = N·α²·ΔT²/(4·Rm), α = 0,05 V/°C y Rm = 2 Ω (Figuras 11 y 13 del informe). Puntos: series medidas con N = 3.")
notes(s, "DECIR: «Este gráfico tiene cuatro variables: la diferencia de temperatura entre caras, el número de módulos, la potencia en la altura y el voltaje en el color.»\n"
         "«Los puntos son nuestros ensayos con 3 módulos: los azules (con hielo) quedan más arriba. La línea negra marca 2 V: con 4 módulos se llega con 10 °C entre caras; con 3, con 13,3 °C.»\n"
         "«Es una proyección teórica: con 4 módulos la potencia sería 33 % mayor, pero no lo medimos. Usamos 3 porque el cuarto no cabía en el bloque.»")

# 5.4 ventilador: dos fotos enmarcadas + tabla
s = nueva(5, "Prueba con el ventilador de 12 V", "El hielo bajó unos 30 °C la temperatura de plancha necesaria para arrancar")
foto(s, F("A4_hielo_100.png"), 0.65, 2.3, 3.7, 3.2, focus=(0.5, 0.6), marco=AZUL)
rotulo(s, "Con hielo: arranca a 100 °C", 0.59, 5.6, 3.82, 0.46, AZUL, size=16)
foto(s, F("A9_ventilador_130.png"), 9.0, 2.3, 3.7, 3.2, focus=(0.5, 0.62), marco=NARANJA)
rotulo(s, "Sin hielo: arranca a 130 °C", 8.94, 5.6, 3.82, 0.46, NARANJA, size=16)
tabla(s, 4.7, 2.3, 4.0, ["Plancha", "Sin hielo", "Con hielo"],
      [["40–90 °C", "No", "No"], ["100 °C", "No", [("Sí (1,86 V)", {"bold": True, "color": AZUL})]], ["110 °C", "No", [("Sí", {"bold": True, "color": AZUL})]],
       ["120 °C", "Débil (1,85 V)", [("Sí", {"bold": True, "color": AZUL})]], ["130 °C", [("Sí (≈2,0 V)", {"bold": True, "color": NARANJA})], [("Sí", {"bold": True, "color": AZUL})]]],
      [1.25, 1.4, 1.35], size=15, alto=0.5)
text(s, 4.7, 5.4, 4.0, 0.75, "Arranque efectivo con unos 1,85 V. Con hielo siguió girando ≈25 s al apagar la plancha.", size=15, line=1.05, align=PP_ALIGN.CENTER)
pie(s, "Tabla 6 del informe. Tiempos sin cronómetro; la plancha subió de 10 en 10 °C. A 120 y 130 °C con hielo, el arranque se deduce del voltaje.", y=6.25)
notes(s, "DECIR: «Con hielo, el ventilador arrancó con buena potencia a 100 °C, con 1,86 V, y siguió girando unos 25 segundos al apagar la plancha.»\n"
         "«Sin hielo no se movió a 100 ni a 110 °C; a 120 °C, con 1,85 V, solo tuvo un arranque débil; arrancó bien a 130 °C, con unos 2,0 V.»\n"
         "«El hielo permitió arrancar la carga con la plancha unos 30 °C más fría.» La resolución es de 10 °C. Pase a la Parte 6.")

# =====================================================================================
# PARTE 6
divisoria("A8_sin_130.png", 6, "Elevador MT3608, discusión y conclusiones", ["Margen frente al límite de 138 °C", "Dónde se pierde el gradiente", "Limitaciones", "Conclusiones"], focus=(0.5, 0.4), acento=CELESTE)
notes(prs.slides[-1], "PARTE 6. DECIR: «Cierro con la comparación con el elevador MT3608, la discusión, las limitaciones y las conclusiones.» (Secciones 5.6 a 8.)")

# 6.1 MT3608: márgenes en una escala térmica
s = nueva(6, "Comparación con el elevador MT3608", "Con hielo llega a 2 V a 108 °C: 30 °C antes del límite de diseño")
X0, X1 = 0.9, 12.3
def xs_(v): return X0 + (X1 - X0) * (v - 90) / 55
barra2 = f"{TMP}/barra_mt.png"; barra_termica(barra2, 1600, 40)
s.shapes.add_picture(barra2, I(X0), I(4.45), I(X1 - X0), I(0.22))
for v in range(90, 146, 5):
    text(s, xs_(v) - 0.4, 4.75, 0.8, 0.3, f"{v}", size=14, color=SEC, align=PP_ALIGN.CENTER)
text(s, X1 - 3.0, 5.05, 3.1, 0.3, "Temperatura de plancha (°C)", size=14, color=SEC, align=PP_ALIGN.RIGHT)
linea(s, xs_(138), 2.3, xs_(138), 4.7, TIT, 3.5); text(s, xs_(138) + 0.1, 2.3, 1.6, 0.6, "138 °C\nlímite", size=15, bold=True, color=TIT, line=0.95)
rect(s, xs_(108), 2.8, xs_(138) - xs_(108), 0.62, AZUL)
text(s, xs_(108), 2.8, xs_(138) - xs_(108), 0.62, "Con hielo: 108 °C → margen de 30 °C", size=18, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
rect(s, xs_(130), 3.6, xs_(138) - xs_(130), 0.62, NARANJA)
text(s, xs_(130) - 4.6, 3.6, 4.5, 0.62, "Sin hielo: 130 °C → margen de 8 °C", size=18, bold=True, color=NARANJA, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
foto(s, F("A5_hielo_120.png"), 0.65, 5.45, 1.9, 1.05, focus=(0.45, 0.4), marco=AZUL)
text(s, 2.85, 5.45, 9.9, 1.05, [["Con los ajustes lineales: ", ("T = (2 + 0,142) / 0,01988 ≈ 108 °C", {"bold": True, "color": AZUL}), " con hielo y ",
                               ("T = (2 + 0,126) / 0,01642 ≈ 130 °C", {"bold": True, "color": NARANJA}), " sin hielo."]], size=18, line=1.1, anchor=MSO_ANCHOR.MIDDLE)
pie(s, "Sección 5.6 y Anexo B.1 del informe. 2 V: mínimo de entrada del MT3608 (Özdisan Elektronik, s. f.).", y=6.6)
notes(s, "DECIR: «El MT3608 necesita al menos 2 V. Con los ajustes lineales, el generador llega a 2 V con la plancha a unos 108 °C con hielo y a unos 130 °C sin hielo.»\n"
         "«Con el límite de 138 °C, con hielo tenemos un margen cómodo de 30 °C. Sin enfriar, apenas 8 °C.»")

# 6.2 discusión
s = nueva(6, "Discusión: ¿dónde se pierde el gradiente?", "Plancha y cara fría difieren 23,2 °C, pero el voltaje solo explica 4,3 °C entre caras")
foto(s, F("A6_sin_60.png"), 0.65, 2.3, 3.6, 3.0, focus=(0.5, 0.42), zoom=1.5, marco=NARANJA)
panel(s, 4.55, 2.3, 3.75, 3.0, "Explicación 1", NARANJA)
text(s, 4.75, 2.95, 3.4, 2.2, [[("Mal contacto térmico: ", {"bold": True})], ["la cara caliente estaría mucho más fría que la plancha."]], size=18, line=1.08)
panel(s, 8.6, 2.3, 4.1, 3.0, "Explicación 2", AZUL)
encajar(s, F("eq_alfaef.png"), 8.75, 2.95, 3.8, 0.75)
text(s, 8.8, 3.85, 3.75, 1.35, [[("α efectivo menor: ", {"bold": True})], ["≈ 9 mV/°C por módulo frente a 0,05 V/°C de referencia."]], size=17, line=1.05)
rect(s, 0.6, 5.55, 12.1, 0.9, "#FFFFFF", line=BRASA, lw=1.5); rect(s, 0.6, 5.55, 0.12, 0.9, BRASA)
text(s, 0.9, 5.55, 11.7, 0.9, [[("Corrección de la Unidad 1: ", {"bold": True, "color": BRASA}), "el arranque «a 100 °C» fue, como mucho, un giro débil; sin hielo, el arranque efectivo es a 130 °C."]],
     size=17, anchor=MSO_ANCHOR.MIDDLE)
pie(s, "Sección 6 y Anexo B.7 del informe. El trabajo no puede separar las dos explicaciones.", y=6.55)
notes(s, "DECIR: «A 40 °C, entre la plancha y la cara fría hay 23,2 °C. Pero 0,65 V, con alfa 0,05, equivale a solo 4,3 °C entre las caras.»\n"
         "«Hay dos explicaciones que no podemos separar: mal contacto térmico, o un coeficiente de Seebeck real menor, de unos 9 milivoltios por grado por módulo.»\n"
         "«Corregimos la Unidad 1: el arranque a 100 °C fue como mucho un giro débil.»\n"
         "Más del informe: en una chimenea real la fuente fría sería el aire o un sistema de enfriamiento, no hielo.")

# 6.3 limitaciones
s = nueva(6, "Limitaciones")
LIM = [("Solo voltaje", "sin corriente ni cara caliente: α, Rm y Km son valores típicos.", NARANJA),
       ("Una sola temperatura de cara", "16,8 °C a 40 °C; las demás, con un modelo simple.", AZUL),
       ("Gel y orden sin controlar", "la serie con hielo se hizo después de la de sin hielo.", BRASA),
       ("Una medición por temperatura", "ventilador cualitativo, sin cronómetro; plancha según su pantalla.", NOCHE),
       ("Tres módulos, no cuatro", "el cuarto no cabía en el bloque de aluminio.", CELESTE)]
for k, (cab, txt, col) in enumerate(LIM):
    y = 1.95 + k * 0.92
    rect(s, 0.6, y, 0.12, 0.78, col)
    text(s, 0.9, y, 7.6, 0.4, cab, size=20, bold=True, color=col)
    text(s, 0.9, y + 0.4, 7.6, 0.45, txt, size=17)
foto(s, F("A2_termometro.png"), 8.95, 1.95, 3.75, 2.1, focus=(0.45, 0.5), marco=AZUL)
foto(s, F("A3_hielo_90.png"), 8.95, 4.35, 3.75, 2.1, focus=(0.5, 0.3), marco=NARANJA)
notes(s, "DECIR: «Somos honestos con lo que no medimos.»\n"
         "1) Solo voltaje en circuito abierto; sin corriente, potencia y eficiencia son cálculos con valores típicos. 2) Solo medimos la cara fría a 40 °C; la caliente no. "
         "3) No controlamos la temperatura inicial del gel y la serie con hielo fue después: no descartamos un efecto del orden. "
         "4) Una medición por temperatura, ventilador cualitativo y temperatura de plancha según su pantalla. 5) Tres módulos porque el cuarto no cabía.")

# 6.4 conclusiones
s = nueva(6, "Conclusiones")
foto(s, F("A5_hielo_120.png"), 8.75, 1.9, 3.95, 4.55, focus=(0.45, 0.4), marco=AZUL)
rotulo(s, "Con hielo, 120 °C: 2,20 V", 8.69, 6.0, 4.07, 0.46, AZUL, size=16)
CONC = [("El voltaje crece lineal", " con la temperatura y la Unidad 1 se repitió (16,4 y 16,2 mV/°C).", NOCHE),
        ("El hielo en gel subió el voltaje 22 %", "; la potencia máxima 41 a 54 % y la eficiencia 19 a 24 %.", AZUL),
        ("El ventilador arrancó 30 °C antes", " con hielo; los 2 V del MT3608 se alcanzan a 108 °C.", NARANJA),
        ("Mantener fría la cara fría y mejorar el contacto térmico", " son lo que más eleva el rendimiento.", BRASA)]
for k, (neg, resto, col) in enumerate(CONC):
    y = 1.95 + k * 1.13
    rect(s, 0.6, y, 0.12, 0.95, col)
    text(s, 0.9, y, 7.55, 1.0, [[(neg, {"bold": True, "color": col}), resto]], size=20, line=1.08, anchor=MSO_ANCHOR.MIDDLE)
notes(s, "DECIR: «En conclusión: el voltaje crece en línea recta con la temperatura y las mediciones repitieron las de la Unidad 1.»\n"
         "«El hielo en gel aumentó el voltaje 22 % en promedio; la potencia máxima calculada subió 41 a 54 % y la eficiencia 19 a 24 %, cerca del 16 % del límite de Carnot.»\n"
         "«El ventilador arrancó con la plancha 30 °C más fría, y con hielo se superan los 2 V del MT3608 a unos 108 °C, con 30 °C de margen.»\n"
         "«La diferencia entre 23,2 y 4,3 °C muestra pérdidas de contacto o un coeficiente de Seebeck menor. Se cumplieron los objetivos.» Luego: «Gracias, quedamos atentos a sus preguntas.»")

# 6.5 referencias
s = nueva(6, "Referencias")
REFS = [[("Çengel, Y. A., & Boles, M. A. (2019). "), ("Thermodynamics: An engineering approach", {"italic": True}), (" (9.ª ed.). McGraw-Hill Education.")],
        [("Champier, D. (2017). Thermoelectric generators: A review of applications. "), ("Energy Conversion and Management, 140", {"italic": True}), (", 167–181. https://doi.org/10.1016/j.enconman.2017.02.070")],
        [("Jouhara, H., Żabnieńska-Góra, A., Khordehgah, N., Doraghi, Q., Ahmad, L., Norman, L., Axcell, B., Wrobel, L., & Dai, S. (2021). Thermoelectric generator (TEG) technologies and applications. "),
         ("International Journal of Thermofluids, 9", {"italic": True}), (", Artículo 100063. https://doi.org/10.1016/j.ijft.2021.100063")],
        [("Özdisan Elektronik. (s. f.). "), ("AEROSEMI MT3608: Regulador elevador de voltaje, 24 V, SOT-23-6", {"italic": True}), (" [Ficha técnica de producto]. https://www.ozdisan.com/en/p/dc-dc-switching-voltage-regulators-275/aerosemi-mt3608-641730")],
        [("Universidad Nacional de Moquegua. (2026). "), ("Propuestas de innovación energética para el desarrollo sostenible en Ilo, Moquegua", {"italic": True}), (" (V2) [Documento de curso no publicado].")]]
rect(s, 0.6, 1.85, 9.0, 4.65, "#FFFFFF", line=LIN)
text(s, 0.85, 2.0, 8.55, 4.4, REFS, size=16, line=1.1, space=9, hang=0.5)
foto(s, F("A1_montaje_hielo.png"), 9.95, 1.85, 2.75, 4.65, focus=(0.6, 0.4), marco=NARANJA)
notes(s, "Referencias tal como aparecen en el informe (APA 7). No leerlas; dejar la diapositiva mientras se responden preguntas.")

prs.save(OUT); print("ok", NUM[0])
