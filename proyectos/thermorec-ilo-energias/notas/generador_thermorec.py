"""THERMOREC-ILO, Unidad 2 (informe final): diapositivas para exponer en 6 partes.
Reglas: repositorio compartido unamakdclaude-afk/Diapositivas- (receta-diapositivas.md, paleta «Grafito y bosque», Source Sans 3).
Todas las cifras salen del informe del grupo (Informe THERMOREC-ILO U2, dic. 2026). Exposición de informe propio:
sin balotario ni créditos; sin video (pedido). Fotos: registro fotográfico del grupo (Anexo A del informe).
Uso: python3 -I generador_thermorec.py <carpeta_figuras> <repo_reglas> <salida.pptx>
"""
import os, sys
from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION, XL_MARKER_STYLE
from pptx.oxml.ns import qn
from lxml import etree

FIG, REPO, OUT = sys.argv[1], sys.argv[2], sys.argv[3]
LOGO_UNAM = f"{REPO}/conocimiento/referencias-de-estilo/logos/logo_UNAM.png"
LOGO_SELLO = f"{REPO}/conocimiento/referencias-de-estilo/logos/sello_Ingenieria_Ambiental.png"
TMP = "/tmp/recortes_thermorec"; os.makedirs(TMP, exist_ok=True)
FONT = "Source Sans 3"; DPI = 150
F = lambda n: os.path.join(FIG, n)


def rgb(h): h = h.lstrip("#"); return RGBColor(int(h[:2], 16), int(h[2:4], 16), int(h[4:], 16))
def tup(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


TIT, TXT, SEC, LIN = "#1E1E1E", "#222222", "#5A5A5A", "#C9CCC4"
BOSQUE, PIZ, VIOL, HUM, OLIVAR, LOMAS, PAPEL, SALVIA = "#2F5D46", "#4A4F55", "#5B4B8A", "#3F6B5A", "#5E6E2A", "#3D6B4F", "#F5F4F0", "#7E9C83"
BLANCO = RGBColor(255, 255, 255)
# temática por parte: mismo papel, cambia el acento (máx. 2 por diapositiva)
T = {1: dict(a1=PIZ, a2=BOSQUE, nom="Parte 1 · Introducción, problema y objetivos"),
     2: dict(a1=VIOL, a2=PIZ, nom="Parte 2 · Marco teórico"),
     3: dict(a1=HUM, a2=PIZ, nom="Parte 3 · Materiales y método"),
     4: dict(a1=BOSQUE, a2=PIZ, nom="Parte 4 · Voltaje y temperatura de las caras"),
     5: dict(a1=OLIVAR, a2=PIZ, nom="Parte 5 · Potencia, eficiencia y ventilador"),
     6: dict(a1=LOMAS, a2=PIZ, nom="Parte 6 · Elevador MT3608, discusión y conclusiones"),
     0: dict(a1=BOSQUE, a2=PIZ, nom="")}

prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
SW, SH = prs.slide_width, prs.slide_height; BLANK = prs.slide_layouts[6]; NUM = [0]
I = Inches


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
            r = p.add_run(); r.text = t; f = r.font; f.name = FONT; f.size = Pt(o.get("size", size))
            f.bold = o.get("bold", bold); f.italic = o.get("italic", italic)
            c = o.get("color", color); f.color.rgb = rgb(c) if isinstance(c, str) else c
    return tb


def rect(s, x, y, w, h, fill, line=None, lw=1.25):
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, I(x), I(y), I(w), I(h)); r.shadow.inherit = False
    if fill is None: r.fill.background()
    else: r.fill.solid(); r.fill.fore_color.rgb = rgb(fill)
    if line: r.line.color.rgb = rgb(line); r.line.width = Pt(lw)
    else: r.line.fill.background()
    return r


def hline(s, x, y, w, color=LIN, wt=1.0, dash=False):
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(x), I(y), I(x + w), I(y))
    ln.line.color.rgb = rgb(color); ln.line.width = Pt(wt)
    if dash:
        d = etree.SubElement(ln.line._get_or_add_ln(), qn("a:prstDash")); d.set("val", "dash")
    return ln


def vline(s, x, y, h, color=LIN, wt=1.0):
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, I(x), I(y), I(x), I(y + h))
    ln.line.color.rgb = rgb(color); ln.line.width = Pt(wt); return ln


def flecha(s, x, y, w, h, color, dirc="der"):
    shp = {"der": MSO_SHAPE.RIGHT_ARROW, "abajo": MSO_SHAPE.DOWN_ARROW, "izq": MSO_SHAPE.LEFT_ARROW}[dirc]
    a = s.shapes.add_shape(shp, I(x), I(y), I(w), I(h)); a.fill.solid(); a.fill.fore_color.rgb = rgb(color)
    a.line.fill.background(); a.shadow.inherit = False; return a


def crop(path, w_in, h_in, focus=(0.5, 0.5), velo=None, alfa=215, zoom=1.0):
    src = Image.open(path).convert("RGB"); tw, th = int(w_in * DPI), int(h_in * DPI); r = tw / th; sw, sh = src.size
    if zoom > 1:
        cw, ch = int(sw / zoom), int(sh / zoom); x0 = int((sw - cw) * focus[0]); y0 = int((sh - ch) * focus[1])
        src = src.crop((x0, y0, x0 + cw, y0 + ch)); sw, sh = src.size
    if sw / sh > r: nw = int(sh * r); x0 = int((sw - nw) * focus[0]); box = (x0, 0, x0 + nw, sh)
    else: nh = int(sw / r); y0 = int((sh - nh) * focus[1]); box = (0, y0, sw, y0 + nh)
    im = src.crop(box).resize((tw, th), Image.LANCZOS)
    if velo:
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov); c = tup(velo)
        for x in range(tw):
            d.line([(x, 0), (x, th)], fill=c + (int(alfa * max(0.3, 1 - x / (tw * .95)) ** 0.9),))
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    out = f"{TMP}/{os.path.basename(path)[:-4]}_{tw}x{th}_{focus[0]}_{focus[1]}_{zoom}_{velo or ''}.png"; im.save(out); return out


def foto(s, path, x, y, w, h, focus=(0.5, 0.5), velo=None, zoom=1.0):
    return s.shapes.add_picture(crop(path, w, h, focus, velo, zoom=zoom), I(x), I(y), I(w), I(h))


def encajar(s, path, x, y, w, h, alinear="centro", valign="centro"):
    iw, ih = Image.open(path).size; r = min(w / iw, h / ih); pw, ph = iw * r, ih * r
    px = x + (w - pw) / 2 if alinear == "centro" else (x if alinear == "izq" else x + w - pw)
    py = y + (h - ph) / 2 if valign == "centro" else (y if valign == "arriba" else y + h - ph)
    s.shapes.add_picture(path, I(px), I(py), I(pw), I(ph)); return px, py, pw, ph


def ecuacion(s, nombre, x, y, h):
    iw, ih = Image.open(F(f"eq_{nombre}.png")).size; w = h * iw / ih
    s.shapes.add_picture(F(f"eq_{nombre}.png"), I(x), I(y), I(w), I(h)); return w


def notes(s, t):
    tf = s.notes_slide.notes_text_frame; tf.text = ""
    for i, par in enumerate(t.split("\n")):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        r = p.add_run(); r.text = par; r.font.size = Pt(14); r.font.name = FONT


def nueva(parte, franja=True):
    s = prs.slides.add_slide(BLANK); NUM[0] += 1; t = T[parte]
    s.background.fill.solid(); s.background.fill.fore_color.rgb = rgb(PAPEL)
    if franja:
        rect(s, 0, 0, 13.333, 0.9, "#FFFFFF")
        s.shapes.add_picture(LOGO_UNAM, I(0.45), I(0.12), height=I(0.66))
        text(s, 1.3, 0.17, 9, 0.6, [[("Universidad Nacional de Moquegua", {"bold": True, "size": 14, "color": TIT})],
                                    [("Escuela Profesional de Ingeniería Ambiental · Energías Renovables y Eficiencia Energética", {"size": 13, "color": SEC})]], line=1.0)
        s.shapes.add_picture(LOGO_SELLO, SW - I(1.2), I(0.08), height=I(0.74))
        hline(s, 0, 0.92, 13.333, LIN, 1.0)
        # pie: franja fina del color de la parte + nombre de la parte (marca dónde está cada expositor)
        rect(s, 0, 7.38, 13.333, 0.12, t["a1"])
        text(s, 0.6, 7.05, 9.5, 0.3, t["nom"], size=13, bold=True, color=t["a1"])
        text(s, 12.15, 7.05, 0.6, 0.3, str(NUM[0]), size=13, bold=True, color=SEC, align=PP_ALIGN.RIGHT)
    return s, t


def titulo(s, t, txt, etiqueta=None, x=0.6, y=1.02, w=12.1, size=28):
    """Titular-oración: máx. 2 líneas; el contenido empieza en y ≥ 2,3 in."""
    if etiqueta:
        text(s, x, y, w, 0.3, etiqueta, size=14, bold=True, color=t["a1"]); y += 0.3
    text(s, x, y, w, 0.9, txt, size=size, bold=True, color=TIT, line=0.92)


def credito(s, txt, x=0.6, y=6.68, w=11.8, color=SEC):
    text(s, x, y, w, 0.32, txt, size=12, color=color, line=1.0)


def puntos(s, t, x, y, w, items, size=20, gap=0.16, col=None):
    paras = [[("▪  ", {"color": col or t["a1"], "bold": True})] + (it if isinstance(it, list) else [it]) for it in items]
    return text(s, x, y, w, 4.4, paras, size=size, space=size * gap * 3, line=1.12, hang=0.32)


def lista_num(s, t, x, y, w, items, nsize=40, tsize=20, alto=1.05, col=None, nw=0.8):
    for k, (n, txt) in enumerate(items):
        yy = y + k * alto
        text(s, x, yy, nw, alto, n, size=nsize, bold=True, color=col or t["a1"], line=0.9, anchor=MSO_ANCHOR.MIDDLE)
        text(s, x + nw + 0.1, yy, w - nw - 0.1, alto, [txt] if isinstance(txt, list) else txt, size=tsize, line=1.08, anchor=MSO_ANCHOR.MIDDLE)
        if k < len(items) - 1: hline(s, x, yy + alto, w, LIN, 0.9)


def proceso(s, t, x, y, w, pasos, alto=0.7, et_size=28, tit_size=18, col=None, desc_size=16):
    col = col or t["a1"]; n = len(pasos); seg = (w - 0.5) / n
    a = flecha(s, x, y, w, alto, col); a.adjustments[0] = 0.78; a.adjustments[1] = 0.45
    for i, (et, quien, tit, desc) in enumerate(pasos):
        cx = x + i * seg
        if i: rect(s, cx - 0.03, y + 0.08, 0.06, alto - 0.16, PAPEL)
        text(s, cx + 0.1, y - 0.7, seg - 0.15, 0.65, et, size=et_size, bold=True, color=col, anchor=MSO_ANCHOR.BOTTOM, line=0.9)
        if quien: text(s, cx + 0.14, y + 0.05, seg - 0.25, alto - 0.1, quien, size=14, bold=True, color=BLANCO, anchor=MSO_ANCHOR.MIDDLE, line=0.9)
        text(s, cx + 0.1, y + alto + 0.14, seg - 0.2, 0.8, tit, size=tit_size, bold=True, color=TIT, line=1.0)
        if desc: text(s, cx + 0.1, y + alto + 0.14 + tit_size / 72 * 1.25 * (1 + tit.count("\n")) + 0.06, seg - 0.2, 1.4, desc, size=desc_size, color=TXT, line=1.08)


def marca(s, n, x, y, col, d=0.5):
    """Número sobre la foto (círculo blanco con borde) para la leyenda de al lado."""
    c = s.shapes.add_shape(MSO_SHAPE.OVAL, I(x - d / 2), I(y - d / 2), I(d), I(d)); c.shadow.inherit = False
    c.fill.solid(); c.fill.fore_color.rgb = rgb(col); c.line.color.rgb = BLANCO; c.line.width = Pt(2.5)
    tf = c.text_frame; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER; r = p.add_run(); r.text = str(n)
    r.font.size = Pt(18); r.font.bold = True; r.font.name = FONT; r.font.color.rgb = BLANCO; tf.vertical_anchor = MSO_ANCHOR.MIDDLE


def _borde(cell, lado, color=None, w=1.0):
    tcPr = cell._tc.get_or_add_tcPr()
    for old in tcPr.findall(qn(f"a:{lado}")): tcPr.remove(old)
    ln = etree.SubElement(tcPr, qn(f"a:{lado}"))
    if color is None:
        ln.set("w", "0"); etree.SubElement(ln, qn("a:noFill"))
    else:
        ln.set("w", str(int(Pt(w)))); sf = etree.SubElement(ln, qn("a:solidFill")); c = etree.SubElement(sf, qn("a:srgbClr")); c.set("val", color.lstrip("#"))


def tabla_apa(s, x, y, w, cols, filas, anchos, size=17, alto=0.42, negritas=(), alinear=None):
    """Tabla APA sin color: solo líneas horizontales (arriba, bajo el encabezado y abajo)."""
    nf, nc = len(filas) + 1, len(cols)
    gt = s.shapes.add_table(nf, nc, I(x), I(y), I(w), I(alto * nf)); tb = gt.table
    tblPr = tb._tbl.tblPr; tblPr.set("firstRow", "0"); tblPr.set("bandRow", "0")
    st = tblPr.find(qn("a:tableStyleId"))
    if st is None: st = etree.SubElement(tblPr, qn("a:tableStyleId"))
    st.text = "{5940675A-B579-460E-94D1-54222C63F5DA}"  # «Sin estilo, cuadrícula» -> la quitamos con bordes propios
    for j, a in enumerate(anchos): tb.columns[j].width = I(a)
    for i in range(nf):
        tb.rows[i].height = I(alto)
        for j in range(nc):
            c = tb.cell(i, j); c.fill.background()
            c.margin_left = c.margin_right = I(0.08); c.margin_top = c.margin_bottom = I(0.03); c.vertical_anchor = MSO_ANCHOR.MIDDLE
            val = cols[j] if i == 0 else filas[i - 1][j]
            tf = c.text_frame; tf.word_wrap = True; p = tf.paragraphs[0]
            p.alignment = (alinear[j] if alinear else (PP_ALIGN.LEFT if j == 0 else PP_ALIGN.CENTER))
            segs = val if isinstance(val, list) else [val]
            for seg in segs:
                t_, o = (seg, {}) if isinstance(seg, str) else seg
                r = p.add_run(); r.text = t_; r.font.name = FONT; r.font.size = Pt(o.get("size", size))
                r.font.bold = o.get("bold", i == 0 or (i - 1, j) in negritas or (i - 1) in negritas)
                col = o.get("color", TIT if i == 0 else TXT); r.font.color.rgb = rgb(col)
            for lado in ("a:lnL", "a:lnR"): _borde(c, lado.split(":")[1])
            _borde(c, "lnT", TIT if i <= 1 else None, 1.5 if i == 0 else 1.0)
            _borde(c, "lnB", TIT if i in (0, nf - 1) else None, 1.0 if i == 0 else 1.5)
    return gt


def manual_layout(chart, x, y, w, h):
    pa = chart._chartSpace.find(qn("c:chart")).find(qn("c:plotArea"))
    lay = pa.find(qn("c:layout"))
    if lay is None: lay = etree.SubElement(pa, qn("c:layout")); pa.remove(lay); pa.insert(0, lay)
    for c in list(lay): lay.remove(c)
    ml = etree.SubElement(lay, qn("c:manualLayout"))
    for tag, val in (("layoutTarget", "inner"), ("xMode", "edge"), ("yMode", "edge"), ("x", x), ("y", y), ("w", w), ("h", h)):
        e = etree.SubElement(ml, qn(f"c:{tag}")); e.set("val", str(val))


def divisoria(fondo, velo, num, tit, sub, colnum, focus=(0.5, 0.5), zoom=1.0, cred="Fotografía: registro del grupo (Anexo A del informe)."):
    s, t = nueva(0, franja=False)
    foto(s, F(fondo), 0, 0, 13.333, 7.5, focus=focus, velo=velo, zoom=zoom)
    s.shapes.add_picture(LOGO_UNAM, I(0.6), I(0.45), height=I(0.8))
    s.shapes.add_picture(LOGO_SELLO, I(1.55), I(0.42), height=I(0.86))
    text(s, 0.6, 1.5, 4.5, 2.6, num, size=190, bold=True, color=colnum, line=0.8)
    text(s, 0.6, 4.1, 11.5, 0.45, f"PARTE {num_arabe[num]} DE 6", size=20, bold=True, color=colnum)
    text(s, 0.6, 4.55, 8.6, 1.5, tit, size=42, bold=True, color=BLANCO, line=0.95)
    text(s, 0.6, 6.05, 8.6, 0.9, sub, size=22, italic=True, color="#E4EAE4", line=1.05)
    text(s, 7.5, 7.08, 5.4, 0.3, cred, size=12, color="#D5DDD8", align=PP_ALIGN.RIGHT)
    return s


num_arabe = {"I": 1, "II": 2, "III": 3, "IV": 4, "V": 5, "VI": 6}
TC = list(range(40, 130, 10))
SIN = [0.54, 0.69, 0.86, 1.03, 1.17, 1.36, 1.50, 1.69, 1.85]
CON = [0.65, 0.84, 1.04, 1.28, 1.44, 1.65, 1.86, 2.08, 2.20]
PSIN = [12.2, 19.8, 30.8, 44.2, 57.0, 77.1, 93.8, 119.0, 142.6]
PCON = [17.6, 29.4, 45.1, 68.3, 86.4, 113.4, 144.2, 180.3, 201.7]
c = lambda v, d=2: f"{v:.{d}f}".replace(".", ",")
INF = "Datos: informe THERMOREC-ILO, Unidad 2 (2026)."

# =====================================================================================
# 1. PORTADA
s, t = nueva(0, franja=False)
foto(s, F("A1_montaje_hielo.png"), 6.2, 0, 7.133, 7.5, focus=(0.42, 0.3), zoom=1.25)
rect(s, 0, 0, 6.2, 7.5, "#FFFFFF")
s.shapes.add_picture(LOGO_UNAM, I(0.55), I(0.4), height=I(0.85))
s.shapes.add_picture(LOGO_SELLO, I(1.6), I(0.36), height=I(0.93))
text(s, 0.55, 1.45, 5.4, 0.7, [[("UNIVERSIDAD NACIONAL DE MOQUEGUA", {"bold": True, "size": 15, "color": TIT})],
                               [("Facultad de Ingeniería y Arquitectura · Escuela Profesional de Ingeniería Ambiental", {"size": 13, "color": SEC})]], line=1.05)
text(s, 0.55, 2.25, 5.5, 0.4, "INFORME FINAL DEL PROYECTO · UNIDAD 2", size=15, bold=True, color=BOSQUE)
text(s, 0.55, 2.62, 5.5, 1.3, "THERMOREC-ILO", size=50, bold=True, color=TIT, line=0.9)
text(s, 0.55, 3.38, 5.5, 1.3, "Generador termoeléctrico con módulos Peltier para aprovechar el calor residual industrial en Ilo",
     size=20, bold=True, color=TXT, line=1.05)
text(s, 0.55, 4.35, 5.5, 0.4, "Caracterización con y sin hielo en gel en la cara fría", size=16, italic=True, color=SEC)
hline(s, 0.55, 4.85, 5.3, LIN, 1.0)
text(s, 0.55, 4.97, 5.5, 1.6, [[("Integrantes: ", {"bold": True, "color": TIT}),
                                "Yañez Doroshenko, Sebastian Otto · Velasquez Huanca, Danny Rafael · Peraza Apaza, Leonel Adriano · "
                                "Huanca Puma, Alonso Gabriel · Choque Huisa, María Isabel · Cansaya Martinez, Yassmyn Esther"]], size=13, line=1.12)
text(s, 0.55, 6.05, 5.5, 0.6, [[("Curso: ", {"bold": True, "color": TIT}), "Energías Renovables y Eficiencia Energética"],
                               [("Docente: ", {"bold": True, "color": TIT}), "Vizcarra Silva, Leila Marilyn"]], size=13, line=1.12)
text(s, 0.55, 6.72, 5.5, 0.6, [["Ilo – Perú, diciembre de 2026"], [("«Año de la Esperanza y el Fortalecimiento de la Democracia»", {"italic": True, "size": 11})]],
     size=13, color=SEC, line=1.05)
text(s, 6.4, 7.08, 6.7, 0.3, "Montaje con hielo en gel y termómetro de punzón (registro del grupo).", size=12, color="#F0F0F0", align=PP_ALIGN.RIGHT)
notes(s, "PORTADA (la presenta quien abre la Parte 1).\nDECIR: «Buenos días. Somos el grupo del proyecto THERMOREC-ILO: un generador termoeléctrico con módulos Peltier "
         "para aprovechar el calor residual de las industrias de Ilo. Esta es la Unidad 2, el informe final: comparamos el generador con y sin hielo en gel en la cara fría.»\n"
         "Orden de la exposición: Parte 1 introducción y objetivos; Parte 2 marco teórico; Parte 3 materiales y método; Parte 4 voltaje y temperaturas; "
         "Parte 5 potencia, eficiencia y ventilador; Parte 6 elevador MT3608, discusión y conclusiones.")

# =====================================================================================
# PARTE 1 · Introducción, problema y objetivos
divisoria("A3_hielo_90.png", "#1C1F22", "I", "Introducción, problema y objetivos",
          "Por qué recuperar el calor que Ilo pierde por sus chimeneas", "#B9BEC4", focus=(0.5, 0.4))
notes(s if False else prs.slides[-1], "PARTE 1. DECIR: «Empiezo con el contexto: de dónde sale el calor que queremos aprovechar, qué problema tuvo el prototipo en la Unidad 1 "
      "y qué nos propusimos en esta unidad.» (Secciones 1 y 2 del informe.)")

# 1.1 – contexto: escala de temperaturas
s, t = nueva(1)
titulo(s, t, "Las chimeneas de Ilo botan gases a 90–150 °C: calor que hoy se pierde al ambiente", "1 · Introducción")
X0, X1, Y = 0.9, 12.4, 3.05
def xt(v): return X0 + (X1 - X0) * v / 160
rect(s, X0, Y, X1 - X0, 0.5, "#E3E5E0")
rect(s, xt(90), Y, xt(150) - xt(90), 0.5, PIZ)
text(s, xt(90), Y + 0.05, xt(150) - xt(90), 0.4, "Gases de chimenea: 90–150 °C", size=17, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
rect(s, xt(40), Y + 0.62, xt(120) - xt(40), 0.16, BOSQUE)
text(s, xt(40), Y + 0.84, xt(120) - xt(40), 0.4, "Rango ensayado en el laboratorio: 40–120 °C de plancha", size=16, bold=True, color=BOSQUE, align=PP_ALIGN.CENTER)
for v in range(0, 161, 20):
    vline(s, xt(v), Y - 0.12, 0.12, SEC, 1.0); text(s, xt(v) - 0.4, Y - 0.45, 0.8, 0.3, f"{v} °C", size=14, color=SEC, align=PP_ALIGN.CENTER)
vline(s, xt(138), Y - 0.12, 1.3, TIT, 2.0)
text(s, xt(138) + 0.1, Y + 0.6, 1.9, 0.6, "138 °C: límite\nde diseño", size=15, bold=True, color=TIT, line=0.95)
foto(s, F("A8_sin_130.png"), 0.6, 4.6, 2.8, 1.95, focus=(0.5, 0.75))
text(s, 3.65, 4.6, 9.1, 1.95, [["Ilo concentra la ", ("fundición de cobre", {"bold": True}), " y la ", ("producción de harina de pescado", {"bold": True}),
                              ". Ese calor de baja y media temperatura no es rentable con turbinas convencionales (UNAM, 2026)."],
                             ["Un generador termoeléctrico no tiene partes móviles y dura mucho (Champier, 2017; Jouhara et al., 2021)."]], size=18, line=1.1, space=8)
credito(s, "Escala elaborada con los valores del informe. Foto: plancha a 130 °C, prueba sin hielo (registro del grupo).")
notes(s, "DECIR: «Ilo tiene industria pesada: la fundición de cobre y las plantas de harina de pescado. Sus chimeneas expulsan gases entre 90 y 150 grados. "
         "Es calor de baja y media temperatura: una turbina no es rentable con eso y se pierde al ambiente.»\n"
         "«Los generadores termoeléctricos convierten una diferencia de temperatura en electricidad, sin partes móviles. Por eso son una opción para recuperar ese calor.»\n"
         "Señalar en la escala: la franja gris es el calor de chimenea; la verde, lo que probamos en laboratorio; la línea negra, el límite de 138 °C para no dañar los módulos.\n"
         "Dato extra del informe: el control ambiental necesita sensores de material particulado y gases que hoy dependen de cables o baterías que fallan con el calor.")

# 1.2 – problema
s, t = nueva(1)
foto(s, F("A7_sin_100.png"), 0, 0.93, 7.2, 6.07, focus=(0.5, 0.35))
marca(s, 1, 4.15, 2.15, PIZ, 0.55)
titulo(s, t, "Con solo el disipador, la cara fría se calienta y el voltaje se queda corto", "2.1 · Problema", x=7.55, w=5.25, size=28)
text(s, 7.55, 3.45, 5.2, 0.4, [[("1", {"bold": True, "color": PIZ, "size": 22}), ("  Bloque de aluminio con disipador de aletas", {"bold": True})]], size=18)
text(s, 7.55, 3.95, 5.2, 2.6, [["En la Unidad 1 el disipador ", ("no evacuaba el calor", {"bold": True, "color": t["a2"]}),
                               " con suficiente rapidez: la diferencia de temperatura útil entre las caras era pequeña."],
                              ["Así, el voltaje solo alcanzaba para una carga o para el elevador cerca del límite de ", ("138 °C", {"bold": True}), "."]],
     size=19, line=1.12, space=10)
text(s, 0.25, 6.68, 6.8, 0.3, "Serie sin hielo, plancha a 100 °C (registro del grupo).", size=12, color="#F0F0F0")
notes(s, "DECIR: «Este es el montaje sin hielo. Los tres módulos están entre la plancha y este bloque de aluminio con aletas, que es la cara fría. "
         "En la Unidad 1 vimos que el bloque se calentaba: no botaba el calor tan rápido como llegaba. Entonces la diferencia de temperatura entre las caras era pequeña "
         "y el voltaje no alcanzaba para alimentar una carga, salvo con la plancha cerca de 138 °C, que es el límite de diseño.»\n"
         "Idea clave: enfriar la cara fría es la mejora más directa, porque el rendimiento depende de la diferencia de temperatura entre caras.")

# 1.3 – objetivos
s, t = nueva(1)
titulo(s, t, "Objetivo: medir cuánto mejora el generador al enfriar su cara fría con hielo en gel", "2.2 y 2.3 · Objetivos")
OB = [("1", "A2_termometro.png", (0.5, 0.5), "Medir el voltaje en circuito abierto entre 40 y 120 °C, sin y con hielo, y ver si se repite la Unidad 1"),
      ("2", "A1_montaje_hielo.png", (0.62, 0.45), "Medir la cara fría con termómetro y calcular ΔT entre caras, potencia máxima y eficiencia"),
      ("3", "A9_ventilador_130.png", (0.5, 0.7), "Hallar a qué temperatura arranca el ventilador de 12 V y comparar con el mínimo del elevador MT3608")]
for k, (n, img, fc, txt) in enumerate(OB):
    x = 0.6 + k * 4.1
    foto(s, F(img), x, 2.4, 3.85, 2.3, focus=fc)
    text(s, x, 4.82, 0.7, 0.8, n, size=44, bold=True, color=t["a2"], line=0.9)
    text(s, x + 0.65, 4.86, 3.2, 1.7, txt, size=18, line=1.08)
credito(s, "ΔT: diferencia de temperatura. Objetivo general y específicos tomados del informe (sección 2). Fotos: registro del grupo.")
notes(s, "DECIR: «El objetivo general fue evaluar, a escala de laboratorio, cuánto mejora el generador al enfriar su cara fría con hielo en gel.»\n"
         "Objetivos específicos: 1) medir el voltaje en circuito abierto (sin carga) de 40 a 120 °C, sin y con hielo, y comprobar si se repiten las mediciones de la Unidad 1; "
         "2) medir con termómetro la cara fría y calcular la diferencia de temperatura entre caras, la potencia máxima y la eficiencia; "
         "3) ver a qué temperatura de plancha arranca bien el ventilador de 12 V y compararlo con los 2 V que pide el elevador MT3608.\n"
         "Pase a la Parte 2: «Para entender las mediciones, mi compañero/a explicará la teoría.»")

# =====================================================================================
# PARTE 2 · Marco teórico
divisoria("A6_sin_60.png", "#231E33", "II", "Marco teórico",
          "Efecto Seebeck, módulos TEC1-12706, potencia, eficiencia y elevador de voltaje", "#C9C0E2", focus=(0.5, 0.3))
notes(prs.slides[-1], "PARTE 2. DECIR: «Explicaré cuatro ideas: el efecto Seebeck, el módulo que usamos, cómo se calculan la potencia y la eficiencia, y para qué sirve el elevador de voltaje.» (Sección 3 del informe.)")

# 2.1 – efecto Seebeck: esquema + ecuación
s, t = nueva(2)
titulo(s, t, "Una diferencia de temperatura entre las caras genera un voltaje: el efecto Seebeck", "3.1 · Efecto Seebeck")
# esquema propio: cara fría arriba, cara caliente abajo, pares p-n
bx, by, bw = 0.9, 2.5, 5.6
rect(s, bx, by, bw, 0.42, "#DDE3E6"); text(s, bx, by, bw, 0.42, "Cara fría (Tc)", size=16, bold=True, color=TIT, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
for k in range(4):
    xx = bx + 0.35 + k * 1.35
    rect(s, xx, by + 0.42, 0.5, 1.6, "#8C8F94"); text(s, xx, by + 0.95, 0.5, 0.5, "n", size=20, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)
    rect(s, xx + 0.62, by + 0.42, 0.5, 1.6, VIOL); text(s, xx + 0.62, by + 0.95, 0.5, 0.5, "p", size=20, bold=True, color=BLANCO, align=PP_ALIGN.CENTER)
rect(s, bx, by + 2.02, bw, 0.42, "#3A3A3A"); text(s, bx, by + 2.02, bw, 0.42, "Cara caliente (Th)", size=16, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
flecha(s, bx + 2.35, by + 2.55, 0.9, 0.75, VIOL, "abajo").rotation = 180
text(s, bx + 3.35, by + 2.6, 2.3, 0.7, "Calor de la plancha", size=16, bold=True, color=VIOL, anchor=MSO_ANCHOR.MIDDLE)
text(s, bx, by + 3.4, bw, 0.6, "Esquema simplificado de un módulo: pares de semiconductores n y p entre dos placas.", size=14, italic=True, color=SEC)
ecuacion(s, "seebeck", 7.0, 2.65, 0.95)
hline(s, 7.0, 3.75, 5.7, LIN)
text(s, 7.0, 3.9, 5.7, 2.6, [[("Voc", {"bold": True}), ": voltaje en circuito abierto (sin carga)."], [("N", {"bold": True}), ": módulos en serie;  ", ("α", {"bold": True}), ": coeficiente de Seebeck."],
                             [("ΔT", {"bold": True}), ": diferencia de temperatura entre caras."],
                             ["En serie ", ("se suman los voltajes", {"bold": True, "color": VIOL}), "; la corriente es la misma en todos."]], size=19, line=1.12, space=6)
credito(s, "Esquema: elaboración propia. Ecuación (1) del informe, a partir de Jouhara et al. (2021).")
notes(s, "DECIR: «Si las dos uniones de dos semiconductores distintos están a temperaturas diferentes, aparece un voltaje proporcional a esa diferencia. Eso es el efecto Seebeck.»\n"
         "«Para N módulos en serie, el voltaje en circuito abierto es N por alfa por delta T. Despejando, con el voltaje medido podemos estimar la diferencia de temperatura entre caras.»\n"
         "«Al conectar en serie, los voltajes se suman, pero la corriente es la misma en todos los módulos.»")

# 2.2 – TEC1-12706: foto panorámica + 3 columnas
s, t = nueva(2)
titulo(s, t, "El TEC1-12706 es un refrigerador Peltier que también funciona como generador", "3.2 · Módulos TEC1-12706")
foto(s, F("A6_sin_60.png"), 0.6, 2.38, 12.1, 2.0, focus=(0.5, 0.33))
for k, (num, lab, det) in enumerate([("127", "pares de semiconductores", "según su denominación"),
                                     ("6 A", "corriente nominal", "diseñado para enfriar"),
                                     ("138 °C", "límite de diseño", "para no dañar los módulos (UNAM, 2026)")]):
    x = 0.6 + k * 4.1
    text(s, x, 4.5, 3.9, 0.85, num, size=48, bold=True, color=VIOL if k != 2 else TIT, line=0.9)
    text(s, x, 5.35, 3.9, 0.4, lab, size=20, bold=True, color=TIT)
    text(s, x, 5.75, 3.9, 0.6, det, size=17, color=SEC)
    if k: vline(s, x - 0.15, 4.55, 1.7, LIN)
credito(s, "Foto: arreglo de tres módulos bajo el bloque con disipador, plancha a 60 °C (registro del grupo). Reversibilidad Peltier–Seebeck: Jouhara et al. (2021).")
notes(s, "DECIR: «El TEC1-12706 es un módulo comercial hecho para enfriar (es una celda Peltier). Su nombre indica 127 pares de semiconductores y 6 amperios nominales.»\n"
         "«Como los efectos Peltier y Seebeck son reversibles, el mismo módulo genera electricidad si le imponemos una diferencia de temperatura entre caras.»\n"
         "«En el proyecto fijamos 138 °C como límite para no dañar los módulos.»\n"
         "Siglas: TEC = thermoelectric cooler (refrigerador termoeléctrico).")

# 2.3 – potencia y eficiencia: cadena de ecuaciones con flechas grandes
s, t = nueva(2)
titulo(s, t, "Del voltaje medido salen la potencia máxima, el calor y la eficiencia", "3.3 · Potencia máxima y eficiencia")
EQS = [("pmax", "Potencia máxima", "cuando la carga iguala la resistencia interna, Rint = N·Rm"),
       ("calor", "Calor que atraviesa", "por conducción; Km: conductancia térmica por módulo"),
       ("eta", "Eficiencia", "desprecia el calor Peltier y el efecto Joule: da el orden de magnitud")]
xs = [0.6, 4.75, 8.9]
for k, (eq, nom, det) in enumerate(EQS):
    x = xs[k]
    text(s, x, 2.38, 3.6, 0.4, nom, size=20, bold=True, color=VIOL)
    encajar(s, F(f"eq_{eq}.png"), x, 2.85, 3.3, 1.1, alinear="izq")
    text(s, x, 4.08, 3.4, 1.0, det, size=16, color=TXT, line=1.08)
    if k < 2: flecha(s, x + 3.55, 3.1, 0.55, 0.65, VIOL)
hline(s, 0.6, 5.2, 12.1, LIN)
text(s, 0.6, 5.32, 4.0, 0.45, "Límite que nadie supera: Carnot", size=19, bold=True, color=TIT)
encajar(s, F("eq_carnot.png"), 0.6, 5.75, 3.3, 0.9, alinear="izq")
text(s, 4.6, 5.4, 8.1, 1.2, [["Los generadores reales logran ", ("solo una fracción", {"bold": True}), " de ese límite, porque parte del calor pasa por conducción sin convertirse (Champier, 2017)."]],
     size=18, line=1.1)
credito(s, "Ecuaciones (2) a (5) del informe; Carnot según Çengel y Boles (2019). Tc y Th: temperaturas absolutas de las caras fría y caliente.", y=6.72)
notes(s, "DECIR: «El generador se comporta como una fuente con una resistencia interna, que es N por la resistencia de un módulo. La potencia es máxima cuando la carga iguala esa resistencia: "
         "voltaje al cuadrado entre cuatro veces la resistencia interna.»\n"
         "«El calor que atraviesa los módulos es N por la conductancia térmica por la diferencia de temperatura. La eficiencia es la potencia entre ese calor.»\n"
         "«Esta eficiencia no cuenta el calor Peltier ni el efecto Joule, así que da el orden de magnitud. Y ninguna máquina térmica supera la eficiencia de Carnot, que depende solo de las temperaturas absolutas.»")

# 2.4 – MT3608: diagrama de bloques
s, t = nueva(2)
titulo(s, t, "El elevador MT3608 necesita al menos 2 V de entrada para funcionar", "3.4 · Elevador de voltaje MT3608")
BL = [("Generador", "3 módulos en serie", "Voc < 2 V a temperaturas bajas", "#3A3A3A"),
      ("MT3608", "convertidor elevador (boost)", "entrada 2–24 V · salida hasta 28 V", VIOL),
      ("Carga", "sensor o ventilador", "más voltaje, menos corriente", PIZ)]
for k, (nom, sub, det, col) in enumerate(BL):
    x = 0.6 + k * 4.3
    rect(s, x, 2.45, 3.3, 1.5, col)
    text(s, x, 2.55, 3.3, 0.7, nom, size=30, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    text(s, x, 3.2, 3.3, 0.5, sub, size=16, color=BLANCO, align=PP_ALIGN.CENTER)
    text(s, x, 4.1, 3.3, 0.7, det, size=18, bold=True, color=TIT, align=PP_ALIGN.CENTER)
    if k < 2: flecha(s, x + 3.42, 2.85, 0.78, 0.7, col)
hline(s, 0.6, 5.05, 12.1, LIN)
text(s, 0.6, 5.2, 12.1, 1.3, [["Como la potencia se conserva, el elevador sube el voltaje ", ("a costa de la corriente", {"bold": True}), ". Por eso, ",
                              ("2 V es el mínimo", {"bold": True, "color": VIOL}), " que debe entregar el generador para poder usarlo."]], size=21, line=1.12)
credito(s, "Diagrama: elaboración propia. Datos del MT3608: Özdisan Elektronik (s. f.).")
notes(s, "DECIR: «El MT3608 es un convertidor elevador, en inglés boost. Acepta de 2 a 24 voltios de entrada y puede entregar hasta 28.»\n"
         "«No crea energía: sube el voltaje bajando la corriente. Lo importante para nosotros es que necesita al menos 2 voltios de entrada. "
         "Ese es el umbral que vamos a buscar en los resultados.»\n"
         "Pase a la Parte 3: «Ahora veremos con qué y cómo hicimos las mediciones.»")

# =====================================================================================
# PARTE 3 · Materiales y método
divisoria("A1_montaje_hielo.png", "#13241F", "III", "Materiales y método",
          "Montaje de tres módulos en serie y ensayos de 40 a 120 °C, sin y con hielo", "#A9C6BC", focus=(0.45, 0.3))
notes(prs.slides[-1], "PARTE 3. DECIR: «Les muestro los materiales, cómo se armó y conectó el generador y el procedimiento de medición.» (Sección 4 del informe.)")

# 3.1 – materiales: tabla APA + foto
s, t = nueva(3)
titulo(s, t, "Tres módulos, una plancha, un multímetro y hielo en gel", "4.1 · Materiales")
text(s, 0.6, 2.3, 7.6, 0.6, [[("Tabla 1", {"bold": True})], [("Materiales y equipos utilizados", {"italic": True})]], size=15, line=1.0)
MAT = [["Módulo termoeléctrico TEC1-12706", "3", "En serie"], ["Bloque de aluminio con disipador", "1", "Cara fría"],
       ["Pasta térmica PT-M25", "1", "Contacto módulo–bloque"], ["Plancha calefactora VELP AREC", "1", "Fuente de calor"],
       ["Multímetro digital ANENG DM850", "1", "Voltaje"], ["Termómetro digital de punzón", "1", "Cara fría"],
       ["Hielo en gel (bolsa)", "1", "Enfriar la cara fría"], ["Ventilador de 12 V (CC)", "1", "Carga de prueba"],
       ["Elevador MT3608", "1", "No usado en las pruebas"], ["Cables, pinzas y guantes", "–", "Conexión y seguridad"]]
tabla_apa(s, 0.6, 2.88, 7.6, ["Material o equipo", "Cant.", "Uso"], MAT, [4.3, 0.8, 2.5], size=15, alto=0.34)
text(s, 0.6, 6.7, 7.6, 0.3, [[("Nota. ", {"italic": True}), "Adaptada del informe (Tabla 1). CC: corriente continua."]], size=12, color=SEC)
foto(s, F("A4_hielo_100.png"), 8.55, 2.3, 4.2, 2.1, focus=(0.5, 0.25))
foto(s, F("A2_termometro.png"), 8.55, 4.5, 2.05, 2.1, focus=(0.45, 0.5))
foto(s, F("A9_ventilador_130.png"), 10.7, 4.5, 2.05, 2.1, focus=(0.5, 0.75))
text(s, 8.55, 6.7, 4.2, 0.3, "Plancha, hielo en gel, termómetro y ventilador (grupo).", size=12, color=SEC)
notes(s, "DECIR: «Usamos tres módulos TEC1-12706 en serie, un bloque de aluminio con disipador como cara fría, pasta térmica para el contacto, "
         "una plancha calefactora VELP AREC como fuente de calor, un multímetro digital para el voltaje, un termómetro de punzón para la cara fría, "
         "una bolsa de hielo en gel y un ventilador de 12 voltios como carga.»\n"
         "«El elevador MT3608 estaba en la lista, pero no se usó en las pruebas: solo comparamos el voltaje con su mínimo.»\n"
         "La temperatura de la plancha es la de su pantalla.")

# 3.2 – montaje: foto con puntos numerados + leyenda
s, t = nueva(3)
titulo(s, t, "El hielo en gel va sobre el bloque y sus aletas; el termómetro mide la cara fría", "4.2 · Montaje")
px, py, pw, ph = 0.6, 2.35, 7.4, 4.25
foto(s, F("A1_montaje_hielo.png"), px, py, pw, ph, focus=(0.5, 0.25))
HC = 900 * ph / pw; Y0 = (677 - HC) * 0.25  # recorte: ancho completo, alto HC desde Y0
def pxy(fx, fy): return px + fx * pw, py + (fy * 677 - Y0) / HC * ph
for n, (fx, fy) in enumerate([(0.39, 0.22), (0.45, 0.31), (0.28, 0.58), (0.83, 0.50), (0.94, 0.43)], 1):
    x_, y_ = pxy(fx, fy); marca(s, n, x_, y_, HUM)
lista_num(s, t, 8.4, 2.35, 4.35, [("1", "Bolsa de hielo en gel"), ("2", "Bloque de aluminio con aletas (cara fría)"),
                                 ("3", "Plancha calefactora (pantalla: 40 °C)"), ("4", "Termómetro digital de punzón"),
                                 ("5", "Ventilador de 12 V (carga)")], nsize=30, tsize=18, alto=0.86, nw=0.55)
credito(s, "Foto: montaje con hielo en gel y termómetro de punzón (registro del grupo, Figura A1 del informe).")
notes(s, "DECIR: «Mantuvimos el montaje de la Unidad 1: los tres módulos con pasta térmica, sobre la plancha y debajo del bloque de aluminio con aletas.»\n"
         "Señalar en la foto: 1 la bolsa de hielo en gel, envuelta en plástico, encima del bloque; 2 el bloque con aletas, que es la cara fría; 3 la plancha, que marca 40 °C; "
         "4 el termómetro de punzón midiendo la cara fría; 5 el ventilador de 12 V, la carga de prueba.")

# 3.3 – conexión en serie: esquema propio (Figura 1)
s, t = nueva(3)
titulo(s, t, "Los tres módulos van en serie: negro de uno con rojo del siguiente", "4.2 · Conexión")
for k in range(3):
    x = 1.1 + k * 3.85
    rect(s, x, 3.3, 3.1, 1.0, "#3A3A3A")
    text(s, x, 3.3, 3.1, 1.0, [[("Módulo " + str(k + 1), {"bold": True, "size": 22})], ["TEC1-12706"]], size=16, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line=1.0)
    text(s, x + 0.05, 2.75, 1.2, 0.4, "rojo", size=16, bold=True, color=TIT); text(s, x + 1.85, 2.75, 1.2, 0.4, "negro", size=16, bold=True, color=TIT, align=PP_ALIGN.RIGHT)
    vline(s, x + 0.35, 3.12, 0.18, TIT, 3); vline(s, x + 2.75, 3.12, 0.18, TIT, 3)
    if k < 2:
        hline(s, x + 2.75, 3.12, 1.45, TIT, 3)
        text(s, x + 2.55, 2.38, 1.85, 0.35, f"Empalme {k + 1}", size=15, color=SEC, align=PP_ALIGN.CENTER)
text(s, 0.45, 2.6, 0.8, 0.6, "(+)", size=28, bold=True, color=HUM); text(s, 11.95, 2.6, 0.9, 0.6, "(−)", size=28, bold=True, color=HUM)
rect(s, 1.1, 4.42, 10.8, 0.5, "#9AA3A0"); text(s, 1.1, 4.42, 10.8, 0.5, "Bloque de aluminio con disipador de aletas (cara fría)", size=17, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
rect(s, 1.1, 5.0, 10.8, 0.5, "#3A3A3A"); text(s, 1.1, 5.0, 10.8, 0.5, "Plancha calefactora (abajo): los módulos quedan entre la plancha y el bloque", size=17, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
text(s, 0.6, 5.72, 12.1, 0.85, [["Los extremos ", ("(+)", {"bold": True, "color": HUM}), " rojo del módulo 1 y ", ("(−)", {"bold": True, "color": HUM}),
                               " negro del módulo 3 van al multímetro o al ventilador. Con hielo, la bolsa se coloca sobre el bloque."]], size=19, line=1.1)
credito(s, "Esquema redibujado de la Figura 1 del informe (elaboración propia).")
notes(s, "DECIR: «La conexión es en serie: el cable negro de un módulo se une con el rojo del siguiente. Así, el rojo del módulo 1 es el positivo y el negro del módulo 3 es el negativo.»\n"
         "«Esos dos extremos van al multímetro para medir el voltaje, o directo al ventilador para la prueba con carga. En la serie con hielo, la bolsa va encima del bloque.»\n"
         "Recordar: en serie se suman los voltajes de los tres módulos.")

# 3.4 – procedimiento: flecha de proceso + tira de fotos
s, t = nueva(3)
titulo(s, t, "Cada 10 °C se esperaron 4 min, se midió el voltaje y se probó el ventilador", "4.3 · Procedimiento")
proceso(s, t, 0.6, 3.1, 12.1, [("40 °C", "plancha", "Programar", "primera temperatura"),
                                ("4 min", "espera", "Estabilizar", "en cada temperatura"),
                                ("Voc", "multímetro", "Medir voltaje", "sin carga (circuito abierto)"),
                                ("12 V", "ventilador", "Probar carga", "¿arranca con buena potencia?"),
                                ("+10 °C", "hasta 120", "Repetir", "9 ensayos; luego con hielo")], et_size=26, tit_size=18, desc_size=15)
for k, (img, lab) in enumerate([("A6_sin_60.png", "60 °C sin hielo"), ("A3_hielo_90.png", "90 °C con hielo"), ("A4_hielo_100.png", "100 °C con hielo"), ("A5_hielo_120.png", "120 °C con hielo")]):
    x = 0.6 + k * 3.07
    foto(s, F(img), x, 5.12, 2.92, 1.28, focus=(0.4, 0.78))
    text(s, x, 6.42, 2.92, 0.3, lab, size=13, bold=True, color=TIT)
credito(s, "Primero la serie sin hielo y después con hielo. Arranque «débil» (giro lento o intermitente) no cuenta. Fotos: grupo.", y=6.75)
notes(s, "DECIR: «Programamos la plancha a 40 °C, esperamos 4 minutos y medimos el voltaje sin carga, en circuito abierto. Luego conectamos el ventilador y vimos si arrancaba.»\n"
         "«Subimos de 10 en 10 hasta 120 °C: 9 ensayos. Primero toda la serie sin hielo y después toda la serie con la bolsa de hielo sobre la cara fría.»\n"
         "«Esta vez fuimos más estrictos: solo contamos que el ventilador arrancó si giraba con buena potencia. Si apenas se movía o giraba lento, era arranque débil y no cuenta.»\n"
         "«Con el termómetro medimos la cara fría con hielo a 40 °C. Al final hicimos el ajuste lineal y los cálculos de ΔT, potencia y eficiencia.»\n"
         "Pase a la Parte 4: «Ahora los resultados del voltaje.»")

# =====================================================================================
# PARTE 4 · Voltaje y temperatura de las caras
divisoria("A5_hielo_120.png", "#14241C", "IV", "Resultados: voltaje y temperatura de las caras",
          "El hielo subió el voltaje y las mediciones de la Unidad 1 se repitieron", "#A9C6B8", focus=(0.5, 0.35))
notes(prs.slides[-1], "PARTE 4. DECIR: «Presento los primeros resultados: el voltaje en circuito abierto, si se repite la Unidad 1 y qué temperatura tiene la cara fría.» (Secciones 5.1 y 5.2.)")

# 4.1 – gráfico de voltaje grande + 3 ideas
s, t = nueva(4)
titulo(s, t, "Con hielo, el voltaje subió de 0,65 a 2,20 V; sin hielo, de 0,54 a 1,85 V", "5.1 · Voltaje en circuito abierto")
encajar(s, F("voltaje.png"), 0.5, 2.3, 8.4, 4.35, alinear="izq")
lista_num(s, t, 9.15, 2.35, 3.6, [("+21 %", [("Pendiente: ", {"bold": True}), "19,9 vs. 16,4 mV/°C"]),
                                   ("×1,22", [("Con hielo / sin hielo", {"bold": True}), " (1,19 a 1,24)"]),
                                   ("R²", [("Mayor que 0,998: ", {"bold": True}), "ambas series son lineales"])], nsize=30, tsize=17, alto=1.4, nw=1.4)
credito(s, "Gráfico redibujado de la Figura 3 y la Tabla 2 del informe. Voc: voltaje en circuito abierto. R²: coeficiente de determinación.")
notes(s, "DECIR: «El voltaje crece en línea recta con la temperatura de la plancha. Sin hielo, de 0,54 a 1,85 V; con hielo, de 0,65 a 2,20 V.»\n"
         "«La pendiente con hielo es 19,9 milivoltios por grado, un 21 % mayor que sin hielo. A la misma temperatura, el voltaje con hielo es entre 1,19 y 1,24 veces el de sin hielo: 1,22 en promedio.»\n"
         "Señalar: la línea punteada horizontal es 2 V, el mínimo del MT3608; las estrellas marcan dónde arrancó bien el ventilador; la vertical es el límite de 138 °C.\n"
         "Si preguntan por 130 °C: ese valor sale del ajuste lineal; sin hielo coincide con los 2,01 V medidos en la Unidad 1.")

# 4.2 – repetibilidad: tabla de ajuste + dato
s, t = nueva(4)
titulo(s, t, "La medición se repitió: 0,01 V de diferencia con la Unidad 1", "5.1 · Repetibilidad")
text(s, 0.6, 2.3, 7.8, 0.6, [[("Tabla 3", {"bold": True})], [("Ajuste lineal V = a·T + b de cada serie", {"italic": True})]], size=15, line=1.0)
tabla_apa(s, 0.6, 2.95, 7.8, ["Serie", "a (mV/°C)", "b (V)", "R²", "Intervalo"],
          [["Unidad 1, sin hielo", "16,21 ± 0,12", "−0,113", "0,9996", "60–150 °C"],
           ["Unidad 2, sin hielo", "16,42 ± 0,15", "−0,126", "0,9994", "40–120 °C"],
           ["Unidad 2, con hielo", [("19,88 ± 0,33", {"bold": True, "color": BOSQUE})], "−0,142", "0,9981", "40–120 °C"]],
          [2.4, 1.6, 1.1, 1.1, 1.6], size=17, alto=0.55)
text(s, 0.6, 5.2, 7.8, 0.3, [[("Nota. ", {"italic": True}), "± es el error estándar de la pendiente (Anexo B del informe)."]], size=12, color=SEC)
text(s, 8.9, 2.3, 3.9, 0.9, "1,3 %", size=60, bold=True, color=BOSQUE, line=0.9)
text(s, 8.9, 3.2, 3.9, 1.1, "de diferencia entre las pendientes sin hielo de ambas unidades", size=18, line=1.08)
foto(s, F("A7_sin_100.png"), 8.9, 4.3, 3.85, 2.3, focus=(0.5, 0.75))
text(s, 0.6, 5.6, 7.8, 1.0, [["Con ", ("4 min", {"bold": True}), " de espera se obtuvo lo mismo que con ", ("2 min", {"bold": True}),
                              " en la Unidad 1: ese tiempo ya bastaba para estabilizar el voltaje."]], size=19, line=1.1)
credito(s, "Foto: serie sin hielo, plancha a 100 °C (grupo). V: voltaje; T: temperatura de la plancha; a: pendiente; b: intercepto.", y=6.7)
notes(s, "DECIR: «Para saber si el montaje es confiable, comparamos con la Unidad 1. La pendiente sin hielo fue 16,42 y en la Unidad 1 fue 16,21: solo 1,3 % de diferencia.»\n"
         "«En las siete temperaturas comunes, de 60 a 120 °C, los voltajes difieren como máximo en 0,01 V. Las mediciones se repiten bien.»\n"
         "«Además, con 4 minutos de espera salió lo mismo que con 2 minutos en la Unidad 1, así que 2 minutos ya eran suficientes.»\n"
         "Aclarar si preguntan (Discusión): son dos series, no repeticiones dentro de una misma sesión.")

# 4.3 – cara fría medida: foto grande del termómetro + dato
s, t = nueva(4)
foto(s, F("A2_termometro.png"), 0, 0.93, 6.4, 6.07, focus=(0.42, 0.5))
titulo(s, t, "Con hielo, la cara fría marcó 16,8 °C con la plancha a 40 °C", "5.2 · Temperatura de la cara fría", x=6.8, w=6.0, size=30)
text(s, 6.8, 2.85, 6.0, 0.4, "ΔT efectiva entre caras = Voc / (N·α)", size=18, bold=True, color=TIT)
tabla_apa(s, 6.8, 3.35, 5.9, ["Plancha", "Sin hielo", "Con hielo"], [["40 °C", "3,6 °C", "4,3 °C"], ["80 °C", "7,8 °C", "9,6 °C"], ["120 °C", "12,3 °C", [("14,7 °C", {"bold": True, "color": BOSQUE})]]],
          [1.9, 2.0, 2.0], size=18, alto=0.48)
text(s, 6.8, 5.5, 6.0, 1.1, [["Solo se midió ", ("ese punto", {"bold": True}), ". Con α = 0,05 V/°C por módulo (valor típico) y N = 3, el voltaje da la ΔT efectiva entre caras."]], size=17, line=1.1)
text(s, 0.25, 6.68, 6.0, 0.3, "Termómetro digital: 16,8 °C (registro del grupo, Figura A2).", size=12, color="#F0F0F0")
credito(s, "Valores de la Tabla 4 del informe.", x=6.8, w=6.0)
notes(s, "DECIR: «Con el termómetro de punzón medimos 16,8 °C en la cara fría con hielo, con la plancha a 40 °C. Fue la única temperatura de cara que medimos.»\n"
         "«Para las demás usamos la ecuación de Seebeck: delta T igual al voltaje entre N por alfa, con alfa de 0,05 V por grado, que es un valor típico del módulo.»\n"
         "«A 120 °C, la diferencia efectiva entre caras pasa de 12,3 °C sin hielo a 14,7 °C con hielo.»")

# 4.4 – corte térmico: esquema de capas a 40 y 120 °C
s, t = nueva(4)
titulo(s, t, "Casi todo el escalón de temperatura se pierde antes de llegar a los módulos", "5.2 · Corte térmico con hielo")
CAPAS = [("Plancha calefactora", "40,0 °C (pantalla)", "120,0 °C (pantalla)", "#2A2A2A"),
         ("Cara caliente de los módulos", "21,1 °C", "40,8 °C", "#55595E"),
         ("Módulos TEC1-12706", "ΔT = 4,3 °C", "ΔT = 14,7 °C", BOSQUE),
         ("Cara fría (bloque)", "16,8 °C (medido)", "26,1 °C", "#8FA597"),
         ("Hielo en gel", "12,9 °C", "12,9 °C", "#C8D5CC")]
text(s, 4.55, 2.3, 3.6, 0.4, "Plancha a 40 °C", size=20, bold=True, color=TIT, align=PP_ALIGN.CENTER)
text(s, 8.65, 2.3, 3.6, 0.4, "Plancha a 120 °C", size=20, bold=True, color=TIT, align=PP_ALIGN.CENTER)
for k, (nom, v40, v120, col) in enumerate(CAPAS):
    y = 2.78 + k * 0.74
    text(s, 0.6, y, 3.8, 0.68, nom, size=18, bold=True, color=TIT, anchor=MSO_ANCHOR.MIDDLE)
    clara = col in ("#8FA597", "#C8D5CC")
    for x, v in ((4.55, v40), (8.65, v120)):
        rect(s, x, y, 3.6, 0.68, col)
        text(s, x, y, 3.6, 0.68, v, size=19, bold=("medido" in v or "ΔT" in v), color=TIT if clara else BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
flecha(s, 12.45, 2.78, 0.55, 3.6, SEC, "abajo")
credito(s, "Esquema redibujado de la Figura 5 del informe. Solo la cara fría a 40 °C fue medida; el resto se calculó con un modelo simple (Rb = 0,5 K/W).", y=6.62)
notes(s, "DECIR: «Este corte muestra la temperatura en cada capa con hielo. A 40 °C, la plancha marca 40, pero la cara caliente de los módulos estaría a solo 21 °C. "
         "Entre las caras de los módulos hay apenas 4,3 °C de diferencia.»\n"
         "«Es el hallazgo central: casi todo el escalón de temperatura se pierde entre la plancha y la cara caliente, y solo una parte llega a los semiconductores.»\n"
         "«Además, la cara fría sube de 16,8 a 26,1 °C a 120 °C, porque el gel se calienta cuanto más calor pasa. Eso frena la mejora a temperaturas altas.»\n"
         "Aclarar: solo la cara fría a 40 °C es medida; lo demás se calculó suponiendo que el bloque con hielo es una resistencia térmica de 0,5 K/W hacia el gel. La cara caliente no se midió.\n"
         "Pase a la Parte 5.")

# =====================================================================================
# PARTE 5 · Potencia, eficiencia y ventilador
divisoria("A9_ventilador_130.png", "#1E2210", "V", "Resultados: potencia, eficiencia y ventilador",
          "Cuánta electricidad sale del calor y cuándo arranca la carga", "#C9D2A6", focus=(0.5, 0.6))
notes(prs.slides[-1], "PARTE 5. DECIR: «Ahora vemos cuánta potencia sale, qué tan eficiente es el generador, los gráficos 3D y la prueba con el ventilador.» (Secciones 5.3 a 5.5.)")

# 5.1 – potencia: gráfico nativo de líneas
s, t = nueva(5)
titulo(s, t, "A 120 °C, el hielo subió la potencia máxima de 143 a 202 mW (+41 %)", "5.3 · Potencia máxima calculada")
cd = CategoryChartData(); cd.categories = [f"{x} °C" for x in TC]
cd.add_series("Sin hielo", PSIN); cd.add_series("Con hielo en gel", PCON)
ch = s.shapes.add_chart(XL_CHART_TYPE.LINE_MARKERS, I(0.5), I(2.3), I(8.6), I(4.35), cd).chart
ch.font.name = FONT; ch.font.size = Pt(15); ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False
ch.legend.font.size = Pt(16)
va = ch.value_axis; va.minimum_scale = 0; va.maximum_scale = 220; va.major_unit = 50; va.has_major_gridlines = True
va.major_gridlines.format.line.color.rgb = rgb("#DADCD6"); va.tick_labels.font.size = Pt(15); va.format.line.fill.background()
va.has_title = True; va.axis_title.text_frame.text = "Potencia máxima (mW)"; va.axis_title.text_frame.paragraphs[0].runs[0].font.size = Pt(15)
ca = ch.category_axis; ca.tick_labels.font.size = Pt(15); ca.format.line.color.rgb = rgb(SEC)
for ser, col, mk in zip(ch.plots[0].series, (PIZ, OLIVAR), (XL_MARKER_STYLE.CIRCLE, XL_MARKER_STYLE.SQUARE)):
    ser.format.line.color.rgb = rgb(col); ser.format.line.width = Pt(3); ser.smooth = False
    ser.marker.style = mk; ser.marker.size = 9; ser.marker.format.fill.solid(); ser.marker.format.fill.fore_color.rgb = rgb(col if mk == XL_MARKER_STYLE.SQUARE else "#FFFFFF")
    ser.marker.format.line.color.rgb = rgb(col)
    dl = ser.points[8].data_label; dl.has_text_frame = True; dl.text_frame.text = f"{c(ser.values[8], 0) if False else round(ser.values[8])} mW"
    r = dl.text_frame.paragraphs[0].runs[0]; r.font.size = Pt(17); r.font.bold = True; r.font.color.rgb = rgb(col); dl.position = XL_LABEL_POSITION.ABOVE if col == OLIVAR else XL_LABEL_POSITION.BELOW
ecuacion(s, "pmax", 9.4, 2.4, 0.95)
text(s, 9.4, 3.45, 3.4, 0.5, "Rm = 2 Ω por módulo; N = 3", size=15, color=SEC)
hline(s, 9.4, 3.92, 3.35, LIN)
text(s, 9.4, 4.05, 3.4, 2.6, [["La potencia depende del ", ("cuadrado del voltaje", {"bold": True, "color": OLIVAR}), ": por eso el hielo la sube entre ",
                              ("41 y 54 %", {"bold": True}), "."], ["Estos cocientes salen directamente de los voltajes medidos."]], size=18, line=1.1, space=8)
credito(s, "Valores de la Tabla 4 del informe (calculados, no medidos: no se midió la corriente). Gráfico editable.")
notes(s, "DECIR: «La potencia máxima se calculó con la ecuación: voltaje al cuadrado entre cuatro por N por la resistencia de un módulo, con 2 ohmios por módulo, que es un valor típico.»\n"
         "«Como depende del cuadrado del voltaje, el 22 % más de voltaje se convierte en 41 a 54 % más de potencia. A 120 °C, pasa de 143 a 202 milivatios.»\n"
         "Importante: es potencia calculada, no medida, porque no se midió la corriente. Pero la mejora relativa sale directo de los voltajes medidos y no depende de los parámetros del módulo.")

# 5.2 – eficiencia: flujo de energía (Sankey propio)
s, t = nueva(5)
titulo(s, t, "De 26,4 W de calor que atraviesan los módulos, solo 0,20 W salen como electricidad", "5.3 · Eficiencia y límite de Carnot (120 °C, con hielo)")
rect(s, 0.6, 2.45, 3.3, 3.6, "#2A2A2A")
text(s, 0.6, 2.45, 3.3, 3.6, [[("26,4 W", {"bold": True, "size": 40})], ["calor que atraviesa los módulos"]], size=18, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line=1.05)
rect(s, 3.9, 2.7, 4.4, 3.35, "#B9C1BC")
text(s, 4.0, 3.75, 4.2, 1.6, [[("25,2 W", {"bold": True, "size": 32})], ["salen por la cara fría (inevitable según Carnot)"]], size=16, color=TIT, align=PP_ALIGN.CENTER, line=1.05)
rect(s, 3.9, 2.57, 4.4, 0.13, SEC); rect(s, 3.9, 2.45, 4.4, 0.08, OLIVAR)
text(s, 8.45, 2.35, 4.4, 0.5, [[("0,20 W", {"bold": True, "color": OLIVAR, "size": 26}), ("  electricidad útil", {"bold": True})]], size=18)
text(s, 8.45, 2.88, 4.4, 0.6, [[("1,03 W", {"bold": True, "size": 22, "color": SEC}), "  Carnot permitiría, pero el módulo no convierte"]], size=15, line=1.0)
hline(s, 8.45, 3.62, 4.3, LIN)
text(s, 8.45, 3.75, 2.1, 0.8, "0,76 %", size=40, bold=True, color=OLIVAR, line=0.9)
text(s, 8.45, 4.5, 2.1, 0.6, "eficiencia calculada", size=16, color=TXT)
text(s, 10.65, 3.75, 2.1, 0.8, "4,67 %", size=40, bold=True, color=PIZ, line=0.9)
text(s, 10.65, 4.5, 2.1, 0.6, "límite de Carnot entre caras", size=16, color=TXT)
text(s, 8.45, 5.2, 4.3, 1.2, [["Es ", ("16 % de Carnot", {"bold": True}), ": baja, pero propia de generadores reales (Champier, 2017). Sin hielo, 0,64 %."]], size=17, line=1.1)
credito(s, "Flujo redibujado de la Figura 9 del informe; anchos aproximados. Calculado con Q = N·Km·ΔT, Pmax = V²/(4·N·Rm) y ηC = ΔT/Th (Km = 0,6 W/°C).", y=6.5)
notes(s, "DECIR: «Con la plancha a 120 °C y hielo, por los módulos pasan unos 26,4 W de calor. De eso, solo 0,20 W salen como electricidad: una eficiencia de 0,76 %. Sin hielo era 0,64 %.»\n"
         "«Incluso un generador ideal de Carnot entre esas dos caras solo convertiría 1,23 W, porque la diferencia de temperatura es pequeña: su límite es 4,67 %. "
         "Nuestro generador llega al 16 % de ese límite, lo que es normal en generadores reales.»\n"
         "«El hielo sube la eficiencia entre 19 y 24 %. Los valores absolutos dependen de los parámetros típicos del módulo; la mejora relativa, no.»")

# 5.3 – gráfico 3D + lectura
s, t = nueva(5)
titulo(s, t, "Con 4 módulos bastaría ΔT = 10 °C para llegar a 2 V; con 3 hacen falta 13,3 °C", "5.4 · Gráficos en tres dimensiones")
encajar(s, F("superficie_3d.png"), 0.5, 2.3, 7.8, 4.35, alinear="izq")
puntos(s, t, 8.45, 2.4, 4.35, [[("Altura: ", {"bold": True}), "potencia máxima teórica."], [("Color: ", {"bold": True}), "voltaje en circuito abierto."],
                                [("Línea negra: ", {"bold": True}), "2 V, mínimo del MT3608."],
                                [("Con 4 módulos, ", {"bold": True}), "+33 % de potencia a la misma ΔT (proyección, no medido)."]], size=18, gap=0.14)
credito(s, "Superficie redibujada de las Figuras 11 y 13 del informe: Pmax = N·α²·ΔT²/(4·Rm), α = 0,05 V/°C, Rm = 2 Ω. Puntos: series medidas (N = 3).")
notes(s, "DECIR: «Este gráfico tiene cuatro variables: la diferencia de temperatura entre caras, el número de módulos, la potencia en la altura y el voltaje en el color.»\n"
         "«Los puntos son nuestros ensayos con 3 módulos; los cuadrados verdes (con hielo) quedan más arriba. La línea negra marca 2 V, lo que pide el MT3608: con 4 módulos se alcanza con 10 °C entre caras, con 3 módulos hacen falta 13,3 °C.»\n"
         "«Es una proyección teórica: con 4 módulos la potencia sería 33 % mayor, pero no lo medimos. Usamos 3 porque el cuarto no cabía en el bloque.»\n"
         "Si preguntan por el gráfico de cortinas o el de cuatro variables con colores (Figuras 10 y 12): muestran lo mismo, los ensayos con hielo arriba y a la derecha.")

# 5.4 – ventilador: comparación de 2 fotos + tabla corta
s, t = nueva(5)
titulo(s, t, "El hielo bajó unos 30 °C la temperatura que necesita el ventilador para arrancar", "5.5 · Prueba con el ventilador de 12 V")
foto(s, F("A4_hielo_100.png"), 0.6, 2.35, 4.0, 2.8, focus=(0.5, 0.6))
foto(s, F("A9_ventilador_130.png"), 8.75, 2.35, 4.0, 2.8, focus=(0.5, 0.62))
text(s, 0.6, 5.22, 4.0, 0.4, [[("Con hielo: 100 °C", {"bold": True, "color": OLIVAR})], ["1,86 V · siguió girando ≈25 s al apagar"]], size=17, line=1.05)
text(s, 8.75, 5.22, 4.0, 0.4, [[("Sin hielo: 130 °C", {"bold": True, "color": PIZ})], ["≈2,0 V · a 120 °C solo arranque débil"]], size=17, line=1.05)
flecha(s, 4.95, 2.75, 3.45, 1.0, OLIVAR, "izq")
text(s, 4.95, 3.85, 3.45, 0.8, "−30 °C", size=46, bold=True, color=OLIVAR, align=PP_ALIGN.CENTER, line=0.9)
text(s, 4.95, 4.6, 3.45, 0.7, "de plancha para arrancar la carga", size=16, color=TXT, align=PP_ALIGN.CENTER)
text(s, 0.6, 6.18, 12.1, 0.45, [["Ambos casos son consistentes con un voltaje mínimo de arranque efectivo de ", ("unos 1,85 V", {"bold": True}), "."]], size=18)
credito(s, "Tabla 6 del informe. Tiempos sin cronómetro; la plancha subió en pasos de 10 °C. Fotos: 100 °C con hielo y 130 °C sin hielo (grupo).")
notes(s, "DECIR: «Con hielo, el ventilador arrancó con buena potencia a 100 °C, con 1,86 V, y siguió girando unos 25 segundos al apagar la plancha.»\n"
         "«Sin hielo no se movió a 100 ni a 110 °C; a 120 °C, con 1,85 V, solo tuvo un arranque débil, que no cuenta; y arrancó bien a 130 °C, con unos 2,0 V.»\n"
         "«Entonces el hielo permitió arrancar la carga con la plancha unos 30 °C más fría.»\n"
         "Detalles: a 120 y 130 °C con hielo el arranque se deduce porque el voltaje supera 1,86 V. Siguió girando decenas de segundos por el calor guardado en módulos y bloque. "
         "La resolución es de 10 °C porque la plancha subió de 10 en 10.\n"
         "Pase a la Parte 6.")

# =====================================================================================
# PARTE 6 · MT3608, discusión, limitaciones y conclusiones
divisoria("A8_sin_130.png", "#15261C", "VI", "Elevador MT3608, discusión y conclusiones",
          "Qué significan los resultados para el proyecto y qué no pudimos medir", "#B5CDBD", focus=(0.5, 0.4))
notes(prs.slides[-1], "PARTE 6. DECIR: «Cierro con la comparación con el elevador MT3608, la discusión, las limitaciones y las conclusiones.» (Secciones 5.6 a 8.)")

# 6.1 – MT3608: márgenes sobre una escala de temperatura
s, t = nueva(6)
titulo(s, t, "Con hielo, el generador llega a 2 V a 108 °C: 30 °C antes del límite de diseño", "5.6 · Comparación con el elevador MT3608")
X0, X1 = 0.9, 12.3
def xs_(v): return X0 + (X1 - X0) * (v - 90) / 55
for v in range(90, 146, 5):
    vline(s, xs_(v), 4.55, 0.12, SEC, 1.0); text(s, xs_(v) - 0.4, 4.72, 0.8, 0.3, f"{v}", size=14, color=SEC, align=PP_ALIGN.CENTER)
hline(s, X0, 4.55, X1 - X0, SEC, 1.5)
text(s, X1 - 2.6, 5.02, 2.7, 0.3, "Temperatura de plancha (°C)", size=14, color=SEC, align=PP_ALIGN.RIGHT)
vline(s, xs_(138), 2.35, 2.35, TIT, 2.5); text(s, xs_(138) + 0.1, 2.3, 1.6, 0.6, "138 °C\nlímite", size=15, bold=True, color=TIT, line=0.95)
rect(s, xs_(108), 2.75, xs_(138) - xs_(108), 0.62, LOMAS)
text(s, xs_(108), 2.75, xs_(138) - xs_(108), 0.62, "Con hielo: 108 °C → margen de 30 °C", size=18, bold=True, color=BLANCO, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
rect(s, xs_(130), 3.6, xs_(138) - xs_(130), 0.62, PIZ)
text(s, xs_(130) - 4.6, 3.6, 4.5, 0.62, "Sin hielo: 130 °C → margen de 8 °C", size=18, bold=True, color=PIZ, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
encajar(s, F("A5_hielo_120.png"), 0.6, 5.35, 1.8, 1.25, alinear="izq")
text(s, 2.6, 5.4, 10.1, 1.2, [["Según los ajustes lineales: ", ("T = (2 + 0,142) / 0,01988 ≈ 108 °C", {"bold": True}), " con hielo y ",
                              ("T = (2 + 0,126) / 0,01642 ≈ 130 °C", {"bold": True}), " sin hielo."]], size=18, line=1.1)
credito(s, "Sección 5.6 y Anexo B.1 del informe. 2 V: mínimo de entrada del MT3608 (Özdisan Elektronik, s. f.). Foto: 120 °C con hielo (grupo).", y=6.68)
notes(s, "DECIR: «El MT3608 necesita al menos 2 V. Con los ajustes lineales calculamos a qué temperatura de plancha llega el generador a 2 V: con hielo, a unos 108 °C; sin hielo, a unos 130 °C.»\n"
         "«Si el límite de diseño es 138 °C, con hielo tenemos un margen cómodo de 30 °C. Sin enfriar la cara fría, el margen es de apenas 8 °C.»")

# 6.2 – discusión: árbol hallazgo -> 2 explicaciones
s, t = nueva(6)
titulo(s, t, "Plancha y cara fría difieren 23,2 °C, pero el voltaje solo explica 4,3 °C entre caras", "6 · Discusión")
text(s, 4.2, 2.35, 4.9, 0.5, "¿Dónde se pierde el gradiente?", size=22, bold=True, color=LOMAS, align=PP_ALIGN.CENTER)
flecha(s, 3.3, 2.75, 0.7, 0.6, LOMAS, "abajo"); flecha(s, 9.3, 2.75, 0.7, 0.6, LOMAS, "abajo")
foto(s, F("A6_sin_60.png"), 0.6, 3.45, 3.0, 2.1, focus=(0.5, 0.42), zoom=1.6)
text(s, 3.8, 3.45, 2.75, 2.2, [[("1. Mal contacto térmico", {"bold": True, "color": TIT})], ["La cara caliente estaría mucho más fría que la plancha."]], size=17, line=1.08)
encajar(s, F("eq_alfaef.png"), 6.85, 3.55, 5.9, 0.95, alinear="izq")
text(s, 6.85, 4.65, 5.9, 1.0, [[("2. α efectivo menor", {"bold": True, "color": TIT})], ["≈ 9 mV/°C por módulo, frente a 0,05 V/°C de referencia."]], size=17, line=1.08)
hline(s, 0.6, 5.75, 12.1, LIN)
text(s, 0.6, 5.85, 12.1, 0.8, [["Corrección de la Unidad 1: el arranque «a 100 °C» fue, como mucho, ", ("un giro débil", {"bold": True}), "; sin hielo, el arranque efectivo es a 130 °C."]], size=18, line=1.08)
credito(s, "Sección 6 y Anexo B.7 del informe. El trabajo no puede separar las dos explicaciones. Foto: módulos sobre la plancha (grupo).", y=6.72)
notes(s, "DECIR: «Un hallazgo que conviene aclarar: a 40 °C, entre la plancha y la cara fría hay 23,2 °C. Pero el voltaje de 0,65 V, con alfa de 0,05, equivale a solo 4,3 °C entre las caras de los módulos.»\n"
         "«Hay dos explicaciones que no podemos separar: que la cara caliente esté mucho más fría que la plancha por mal contacto térmico, o que el coeficiente de Seebeck real sea menor; "
         "si las caras estuvieran a la temperatura de la plancha y del bloque, saldría unos 9 milivoltios por grado por módulo.»\n"
         "«También corregimos la Unidad 1: allí dijimos que el ventilador arrancó a 100 °C. Con el criterio más estricto de ahora, eso fue como mucho un giro débil.»\n"
         "Más discusión del informe: el voltaje con hielo es 22 % mayor, coherente con una cara fría a 16,8 °C. En una chimenea real, la fuente fría sería el aire o un sistema de enfriamiento, no hielo.")

# 6.3 – limitaciones: lista numerada + tira vertical de fotos
s, t = nueva(6)
titulo(s, t, "Solo medimos voltaje: la potencia y la eficiencia son cálculos con valores típicos", "7 · Limitaciones")
lista_num(s, t, 0.6, 2.3, 8.3, [("1", [("Sin corriente ni cara caliente: ", {"bold": True}), "α, Rm y Km son valores típicos del módulo."]),
                                 ("2", [("Una sola temperatura de cara: ", {"bold": True}), "16,8 °C a 40 °C; las demás, con un modelo simple."]),
                                 ("3", [("Gel y orden sin controlar: ", {"bold": True}), "la serie con hielo fue después de la de sin hielo."]),
                                 ("4", [("Una medición por temperatura: ", {"bold": True}), "ventilador cualitativo, sin cronómetro; plancha según su pantalla."]),
                                 ("5", [("Tres módulos, no cuatro: ", {"bold": True}), "el cuarto no cabía en el bloque de aluminio."])],
          nsize=34, tsize=18, alto=0.84, nw=0.6)
foto(s, F("A2_termometro.png"), 9.3, 2.35, 3.45, 2.05, focus=(0.45, 0.5))
foto(s, F("A3_hielo_90.png"), 9.3, 4.5, 3.45, 2.05, focus=(0.5, 0.3))
credito(s, "Sección 7 del informe. Fotos: termómetro y bolsa de hielo en gel (grupo).")
notes(s, "DECIR: «Tenemos que ser honestos con lo que no medimos.»\n"
         "1) Solo medimos voltaje en circuito abierto; sin corriente, la potencia y la eficiencia se calcularon con valores típicos. 2) De las caras, solo medimos la fría a 40 °C; la caliente no. "
         "3) No controlamos la temperatura inicial del gel y la serie con hielo se hizo después, así que no descartamos un efecto del orden. "
         "4) Cada temperatura se midió una vez, el ventilador es una prueba cualitativa y la temperatura de la plancha es la de su pantalla. "
         "5) Usamos tres módulos porque el cuarto no cabía en el bloque.")

# 6.4 – conclusiones: foto a sangre + párrafos cortos
s, t = nueva(6)
foto(s, F("A5_hielo_120.png"), 8.6, 0.93, 4.733, 6.07, focus=(0.45, 0.4))
titulo(s, t, "Mantener fría la cara fría es lo que más eleva el rendimiento del generador", "8 · Conclusiones", w=7.7, size=30)
text(s, 0.6, 2.5, 7.75, 4.1, [
    ["El voltaje crece ", ("lineal", {"bold": True}), " con la temperatura y la Unidad 1 se repitió (16,4 y 16,2 mV/°C)."],
    ["Con hielo en gel, el voltaje subió ", ("22 %", {"bold": True, "color": LOMAS}), "; la potencia máxima, ", ("41 a 54 %", {"bold": True, "color": LOMAS}),
     " (202 frente a 143 mW a 120 °C) y la eficiencia, 19–24 % (0,76 %)."],
    ["El ventilador arrancó ", ("30 °C antes", {"bold": True}), " con hielo, y los 2 V del MT3608 se alcanzan a 108 °C, con 30 °C de margen."],
    ["La brecha entre 23,2 y 4,3 °C apunta a ", ("mejorar el contacto térmico", {"bold": True}), "."]], size=21, line=1.1, space=16)
text(s, 8.8, 6.68, 4.4, 0.3, "Serie con hielo, plancha a 120 °C (grupo).", size=12, color="#F0F0F0")
notes(s, "DECIR: «En conclusión: el prototipo convierte calor en electricidad y su voltaje crece en línea recta con la temperatura; las mediciones repitieron las de la Unidad 1.»\n"
         "«El hielo en gel aumentó el voltaje un 22 % en promedio; la potencia máxima calculada subió entre 41 y 54 % y la eficiencia entre 19 y 24 %, cerca del 16 % del límite de Carnot.»\n"
         "«El ventilador arrancó con la plancha 30 °C más fría, y con hielo el generador supera los 2 V del MT3608 a unos 108 °C, con 30 °C de margen.»\n"
         "«La diferencia entre 23,2 y 4,3 °C muestra pérdidas de contacto térmico o un coeficiente de Seebeck menor. Mantener fría la cara fría y mejorar el contacto son lo que más eleva el rendimiento. "
         "Se cumplieron los objetivos del proyecto.» Luego: «Gracias, quedamos atentos a sus preguntas.»")

# 6.5 – referencias
s, t = nueva(6)
titulo(s, t, "Referencias")
REFS = [[("Çengel, Y. A., & Boles, M. A. (2019). "), ("Thermodynamics: An engineering approach", {"italic": True}), (" (9.ª ed.). McGraw-Hill Education.")],
        [("Champier, D. (2017). Thermoelectric generators: A review of applications. "), ("Energy Conversion and Management, 140", {"italic": True}), (", 167–181. https://doi.org/10.1016/j.enconman.2017.02.070")],
        [("Jouhara, H., Żabnieńska-Góra, A., Khordehgah, N., Doraghi, Q., Ahmad, L., Norman, L., Axcell, B., Wrobel, L., & Dai, S. (2021). Thermoelectric generator (TEG) technologies and applications. "),
         ("International Journal of Thermofluids, 9", {"italic": True}), (", Artículo 100063. https://doi.org/10.1016/j.ijft.2021.100063")],
        [("Özdisan Elektronik. (s. f.). "), ("AEROSEMI MT3608: Regulador elevador de voltaje, 24 V, SOT-23-6", {"italic": True}), (" [Ficha técnica de producto]. https://www.ozdisan.com/en/p/dc-dc-switching-voltage-regulators-275/aerosemi-mt3608-641730")],
        [("Universidad Nacional de Moquegua. (2026). "), ("Propuestas de innovación energética para el desarrollo sostenible en Ilo, Moquegua", {"italic": True}), (" (V2) [Documento de curso no publicado].")]]
text(s, 0.6, 1.85, 9.0, 4.9, REFS, size=16, line=1.12, space=10, hang=0.5)
foto(s, F("A1_montaje_hielo.png"), 9.95, 1.85, 2.8, 4.75, focus=(0.6, 0.4))
credito(s, "Referencias del informe (APA 7). Fotografías y gráficos: registro y elaboración del grupo.", y=6.72)
notes(s, "Referencias tal como aparecen en el informe. No leerlas en voz alta; dejar la diapositiva mientras se responden preguntas.")

prs.save(OUT); print("ok", NUM[0])
