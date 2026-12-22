"""Funciones comunes para generar decks UNAM con python-pptx (extraídas del SINANPE v2, 2026-12-17).

Uso en un generador de proyecto:
    import sys; sys.path.insert(0, "<repo>/plantillas/generador-pptx")
    import deck_base as D
    D.iniciar(fotos="<proyecto>/material-de-apoyo/fotos-deck", temas=MIS_TEMAS,
              curso="Escuela Profesional de Ingeniería Ambiental · <Curso>")
    s, t = D.nueva("inst"); D.titulo(s, t, "Titular-oración", "Etiqueta"); ...
    D.prs.save("salida.pptx")

Reglas que ya aplican estas funciones (ver conocimiento/receta-diapositivas.md 1g–1j):
Source Sans 3, paleta «Grafito y bosque», franja UNAM, motivo de pie ≤ 0,8 in, tabla APA solo con líneas horizontales,
flecha de proceso larga (sin cajas por paso), notas ≥ 12 pt.
"""
import os, json, math, random
from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from paleta import FONT, TITULO, TEXTO, SECUNDARIO, BLANCO

REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
LOGO_UNAM = f"{REPO}/conocimiento/referencias-de-estilo/logos/logo_UNAM.png"
LOGO_SELLO = f"{REPO}/conocimiento/referencias-de-estilo/logos/sello_Ingenieria_Ambiental.png"
DPI = 150

# Temáticas base (paleta «Grafito y bosque»; sin naranja/ámbar/amarillo, casi nunca azul; máx. 2 acentos)
TEMAS_BASE = {
    "inst":   dict(bg="#F5F4F0", tit="#1E1E1E", txt="#222222", sec="#5A5A5A", a1="#2F5D46", a2="#4A4F55", motivo="archivo"),
    "lomas":  dict(bg="#EEF1EC", tit="#1F2A22", txt="#1E2A22", sec="#4F5F55", a1="#3D6B4F", a2="#4A4F55", motivo="colinas"),
    "ciudad": dict(bg="#F3F4EE", tit="#2A3317", txt="#22261A", sec="#585E4A", a1="#5E6E2A", a2="#4A4F55", motivo="ciudad"),
    "sig":    dict(bg="#EFF3F0", tit="#1D2B26", txt="#1E2A26", sec="#4C5E57", a1="#2F5D46", a2="#4A4F55", motivo="curvas"),
    "cuentas": dict(bg="#F5F4F0", tit="#1E1E1E", txt="#222222", sec="#5A5A5A", a1="#2F5D46", a2="#5B4B8A", motivo="cuadricula"),
    "oscuro": dict(bg="#1F2B26", tit="#FFFFFF", txt="#EEF2EF", sec="#C3D1CC", a1="#A9C6B8", a2="#FFFFFF", motivo="curvas"),
}

prs = None; T = {}; FOT = ""; CRED = {}; CURSO = ""; TMP = ""; NUM = [0]; SW = SH = BLANK = None


def iniciar(fotos, temas=None, curso="Escuela Profesional de Ingeniería Ambiental", tmp=None, ancho=13.333, alto=7.5):
    global prs, T, FOT, CRED, CURSO, TMP, SW, SH, BLANK
    prs = Presentation(); prs.slide_width, prs.slide_height = Inches(ancho), Inches(alto)
    SW, SH, BLANK = prs.slide_width, prs.slide_height, prs.slide_layouts[6]
    T = dict(TEMAS_BASE); T.update(temas or {})
    FOT = fotos; CURSO = curso; NUM[0] = 0
    cj = os.path.join(fotos, "CREDITOS.json")
    CRED = json.load(open(cj, encoding="utf-8")) if os.path.exists(cj) else {}
    TMP = tmp or os.environ.get("TMP_RECORTES", "/tmp/recortes_deck"); os.makedirs(TMP, exist_ok=True)
    return prs


def rgb(h): h = h.lstrip("#"); return RGBColor(int(h[:2], 16), int(h[2:4], 16), int(h[4:], 16))
def tup(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
def existe(nombre): return os.path.exists(os.path.join(FOT, nombre))


# ---------- motivos dibujados (PNG transparente al pie) ----------
def motivo(nombre, color, alto_in=0.8):
    w, h = int(13.333 * DPI), int(alto_in * DPI)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = tup(color)
    random.seed(len(nombre))
    if nombre == "olas":
        for k, a in ((0, 70), (1, 110), (2, 170)):
            pts = [(x, h * (0.35 + 0.18 * k) + 14 * math.sin(x / (90 - 15 * k) + k)) for x in range(0, w + 10, 10)]
            d.polygon(pts + [(w, h), (0, h)], fill=c + (a,))
    elif nombre == "colinas":
        for k, a in ((0, 60), (1, 110)):
            pts = [(x, h * (0.45 + .2 * k) - 30 * math.sin(x / (260 - 60 * k) + k * 2)) for x in range(0, w + 10, 10)]
            d.polygon(pts + [(w, h), (0, h)], fill=c + (a,))
    elif nombre == "montes":
        for k, a in ((0, 60), (1, 120)):
            pts = [(0, h)]; x = 0
            while x <= w:
                pts.append((x, h * (0.25 + 0.3 * k) + random.randint(-25, 25))); x += random.randint(140, 260)
            pts += [(w, h)]; d.polygon(pts, fill=c + (a,))
    elif nombre == "ciudad":
        x = 0
        while x < w:
            bw = random.randint(40, 110); bh = random.randint(int(h * .25), int(h * .85))
            d.rectangle([x, h - bh, x + bw, h], fill=c + (80,)); x += bw + random.randint(0, 8)
    elif nombre == "curvas":  # curvas de nivel (cartografía)
        for k in range(7):
            base = h * (0.15 + 0.12 * k)
            pts = [(x, base + 10 * math.sin(x / (150 + 25 * k) + k) + 6 * math.sin(x / 47 + 2 * k)) for x in range(0, w + 8, 8)]
            d.line(pts, fill=c + (50 + 14 * k,), width=2 if k % 3 else 3)
    elif nombre == "cuadricula":  # papel cuadriculado contable
        for y in range(int(h * 0.15), h, 18): d.line([(0, y), (w, y)], fill=c + (45,), width=1)
        for x in range(0, w, 18): d.line([(x, int(h * 0.15)), (x, h)], fill=c + (30,), width=1)
        for x in range(0, w, 180): d.line([(x, int(h * 0.15)), (x, h)], fill=c + (70,), width=2)
    elif nombre == "puntos":  # recorrido de campo con puntos GPS
        pts = [(x, h * 0.55 + 18 * math.sin(x / 140)) for x in range(0, w + 10, 10)]
        for i in range(0, len(pts) - 1, 2): d.line([pts[i], pts[i + 1]], fill=c + (110,), width=3)
        for x in range(60, w, 230):
            y = h * 0.55 + 18 * math.sin(x / 140)
            d.ellipse([x - 9, y - 9, x + 9, y + 9], fill=(255, 255, 255, 230), outline=c + (220,), width=3)
    elif nombre == "archivo":
        for k in range(4):
            y = h - 8 - k * 14; d.line([(0, y), (w, y)], fill=c + (40 + 15 * k,), width=2)
    out = f"{TMP}/motivo_{nombre}_{color[1:]}_{alto_in}.png"; im.save(out); return out


def crop(nombre, w_in, h_in, focus=(0.5, 0.5), velo=None, ruta=None):
    src = Image.open(ruta or os.path.join(FOT, nombre)).convert("RGB")
    tw, th = int(w_in * DPI), int(h_in * DPI); r = tw / th; sw, sh = src.size
    if sw / sh > r: nw = int(sh * r); x0 = int((sw - nw) * focus[0]); box = (x0, 0, x0 + nw, sh)
    else: nh = int(sw / r); y0 = int((sh - nh) * focus[1]); box = (0, y0, sw, y0 + nh)
    im = src.crop(box).resize((tw, th), Image.LANCZOS)
    if velo:
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov); c = tup(velo)
        for x in range(tw):
            a = int(225 * max(0, 1 - x / (tw * .75)) ** 1.1); d.line([(x, 0), (x, th)], fill=c + (a,))
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    out = f"{TMP}/{os.path.basename(nombre)[:-4]}_{tw}x{th}_{focus[0]}_{focus[1]}_{velo or ''}.jpg"; im.save(out, quality=88); return out


def foto(s, nombre, x, y, w, h, focus=(0.5, 0.5), velo=None, ruta=None):
    return s.shapes.add_picture(crop(nombre, w, h, focus, velo, ruta), Inches(x), Inches(y), Inches(w), Inches(h))


def text(s, x, y, w, h, runs, size=20, color=None, bold=False, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line=1.05, italic=False):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h)); tf = tb.text_frame
    tf.word_wrap = True; tf.vertical_anchor = anchor
    for m in ("margin_left", "margin_right", "margin_top", "margin_bottom"): setattr(tf, m, 0)
    paras = runs if isinstance(runs, list) else [runs]
    for i, para in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = align; p.line_spacing = line
        for seg in (para if isinstance(para, list) else [para]):
            t, o = (seg, {}) if isinstance(seg, str) else seg
            r = p.add_run(); r.text = t; f = r.font; f.name = FONT
            f.size = Pt(o.get("size", size)); f.bold = o.get("bold", bold); f.italic = o.get("italic", italic)
            f.color.rgb = o.get("color", color or TEXTO)
    return tb


def sin_sombra(sh):
    """Quita la sombra del estilo del tema (LibreOffice la dibuja aunque shadow.inherit sea False)."""
    for e in sh._element.iter("{http://schemas.openxmlformats.org/drawingml/2006/main}effectRef"): e.set("idx", "0")
    return sh


def rect(s, x, y, w, h, fill, line=None):
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    r.fill.solid(); r.fill.fore_color.rgb = rgb(fill) if isinstance(fill, str) else fill
    if line: r.line.color.rgb = rgb(line); r.line.width = Pt(1.5)
    else: r.line.fill.background()
    r.shadow.inherit = False; return sin_sombra(r)


def flecha(s, x, y, w=0.9, h=0.75, color="#2F5D46", dir="der"):
    shp = {"der": MSO_SHAPE.RIGHT_ARROW, "aba": MSO_SHAPE.DOWN_ARROW}[dir]
    a = s.shapes.add_shape(shp, Inches(x), Inches(y), Inches(w), Inches(h))
    a.fill.solid(); a.fill.fore_color.rgb = rgb(color); a.line.fill.background(); a.shadow.inherit = False; return sin_sombra(a)


def hline(s, x, y, w, color, weight=1.25):
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x), Inches(y), Inches(x + w), Inches(y))
    ln.line.color.rgb = rgb(color); ln.line.width = Pt(weight); return sin_sombra(ln)


def vline(s, x, y, h, color, weight=1.25):
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x), Inches(y), Inches(x), Inches(y + h))
    ln.line.color.rgb = rgb(color); ln.line.width = Pt(weight); return sin_sombra(ln)


def notes(s, t): s.notes_slide.notes_text_frame.text = t


def nueva(tema, franja=True, motivo_pie=True, expone=None):
    """Diapositiva nueva con fondo de la temática, franja UNAM, número y motivo al pie.
    `expone`: nombre de quien presenta (se escribe pequeño en la franja, a la derecha)."""
    s = prs.slides.add_slide(BLANK); NUM[0] += 1; t = T[tema]
    s.background.fill.solid(); s.background.fill.fore_color.rgb = rgb(t["bg"])
    if motivo_pie:
        s.shapes.add_picture(motivo(t["motivo"], t["a1"], 0.8), 0, SH - Inches(0.8), SW, Inches(0.8))
    if franja:
        rect(s, 0, 0, 13.333, 0.9, "#FFFFFF")
        s.shapes.add_picture(LOGO_UNAM, Inches(0.45), Inches(0.12), height=Inches(0.66))
        text(s, 1.3, 0.17, 7.4, 0.6, [[("Universidad Nacional de Moquegua", {"bold": True, "size": 14, "color": TITULO})],
                                       [(CURSO, {"size": 13, "color": SECUNDARIO})]], line=1.0)
        if expone:
            text(s, 8.3, 0.3, 3.55, 0.4, [[("Expone: ", {"color": SECUNDARIO}), (expone, {"bold": True, "color": TITULO})]],
                 size=13, align=PP_ALIGN.RIGHT)
        s.shapes.add_picture(LOGO_SELLO, SW - Inches(1.2), Inches(0.08), height=Inches(0.74))
        rect(s, 0, 0.9, 13.333, 0.06, t["a1"])
        text(s, 12.55, 7.05, 0.6, 0.35, str(NUM[0]), size=14, bold=True, color=rgb(t["sec"]), align=PP_ALIGN.RIGHT)
    return s, t


def titulo(s, t, txt, etiqueta=None, x=0.55, y=1.12, w=12.2, size=32):
    if etiqueta:
        text(s, x, y, w, 0.4, etiqueta.upper(), size=15, bold=True, color=rgb(t["a1"])); y += 0.38
    text(s, x, y, w, 1.0, txt, size=size, bold=True, color=rgb(t["tit"]), line=0.95)


def nota(s, t, x, y, w, txt, size=12):
    text(s, x, y, w, 0.5, [[("Nota. ", {"italic": True}), txt]], size=size, color=rgb(t["sec"]), line=1.0)


def cita(s, t, txt, x=0.55, y=6.95, w=11.6, size=12):
    text(s, x, y, w, 0.4, txt, size=size, color=rgb(t["sec"]))


def cr(*claves): return "; ".join(CRED[k] for k in claves if k in CRED) + "."


def tabla(s, t, x, y, w, filas, anchos, size=16, alto=0.5, enc=True, negrita_col0=True):
    """Tabla APA: solo líneas horizontales."""
    sh = s.shapes.add_table(len(filas), len(filas[0]), Inches(x), Inches(y), Inches(w), Inches(alto * len(filas)))
    tb = sh.table; tblPr = sh._element.graphic.graphicData.tbl.tblPr
    tblPr.set("bandRow", "0"); tblPr.set("firstRow", "0")
    for j, a in enumerate(anchos): tb.columns[j].width = Inches(a)
    for i, fila in enumerate(filas):
        tb.rows[i].height = Inches(alto)
        for j, v in enumerate(fila):
            c = tb.cell(i, j); c.fill.background(); c.margin_left = c.margin_right = Inches(0.06)
            c.margin_top = c.margin_bottom = Inches(0.03); c.vertical_anchor = MSO_ANCHOR.MIDDLE
            tf = c.text_frame; tf.word_wrap = True; p = tf.paragraphs[0]; p.text = ""
            r = p.add_run(); r.text = v; r.font.name = FONT; r.font.size = Pt(size)
            r.font.bold = (i == 0 and enc) or (j == 0 and negrita_col0)
            r.font.color.rgb = rgb(t["txt"]) if not (i == 0 and enc) else rgb(t["tit"])
    hline(s, x, y, w, t["tit"], 1.75)
    if enc: hline(s, x, y + alto, w, t["tit"], 1)
    hline(s, x, y + alto * len(filas), w, t["tit"], 1.75)
    return sh


def encajar(s, path, x, y, w, h, alinear="centro"):
    """Coloca una imagen entera (sin recortar) dentro de la caja."""
    iw, ih = Image.open(path).size; r = min(w / iw, h / ih); pw, ph = iw * r, ih * r
    px = x + (w - pw) / 2 if alinear == "centro" else (x if alinear == "izq" else x + w - pw)
    return s.shapes.add_picture(path, Inches(px), Inches(y + (h - ph) / 2), Inches(pw), Inches(ph))


def proceso(s, t, x, y, w, pasos, alto=0.62, et_size=40, desc_size=15, tit_size=18, color=None):
    """Flecha de proceso larga: etiqueta grande arriba de cada tramo, quién lo hace en blanco dentro de la flecha,
    título y explicación debajo. pasos = [(etiqueta, título, explicación, quién), ...]. Sin cajas por paso."""
    col = color or t["a1"]; n = len(pasos); seg = (w - 0.45) / n
    a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x), Inches(y), Inches(w), Inches(alto))
    a.fill.solid(); a.fill.fore_color.rgb = rgb(col); a.line.fill.background(); a.shadow.inherit = False
    a.adjustments[0] = 0.78; a.adjustments[1] = 0.45
    for i, (et, tit, desc, quien) in enumerate(pasos):
        cx = x + i * seg
        if i: rect(s, cx - 0.03, y + 0.07, 0.06, alto - 0.14, t["bg"])
        text(s, cx + 0.08, y - 0.92, seg - 0.12, 0.85, et, size=et_size, bold=True, color=rgb(col), anchor=MSO_ANCHOR.BOTTOM, line=0.9)
        if quien: text(s, cx + 0.12, y + 0.04, seg - 0.2, alto - 0.08, quien, size=14, bold=True, color=BLANCO, anchor=MSO_ANCHOR.MIDDLE, line=0.9)
        text(s, cx + 0.08, y + alto + 0.12, seg - 0.16, 0.7, tit, size=tit_size, bold=True, color=rgb(t["tit"]), line=0.95)
        if desc: text(s, cx + 0.08, y + alto + 0.82, seg - 0.16, 1.3, desc, size=desc_size, color=rgb(t["txt"]))


def estilo_grafico(ch, t, size=14, leyenda=False):
    """Gráfico nativo legible: sin título, fuente del deck, eje de valores oculto, rótulos directos."""
    from pptx.enum.chart import XL_LEGEND_POSITION
    ch.has_title = False; ch.has_legend = leyenda
    if leyenda:
        ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False
        ch.legend.font.size = Pt(size); ch.legend.font.name = FONT
    ch.font.name = FONT; ch.font.size = Pt(size); ch.font.color.rgb = rgb(t["txt"])
    return ch
