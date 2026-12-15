"""SINANPE v2 – rehecho desde el PDF de Canva (Daniel, 2026-12-14).
Cambios pedidos: otra tipografía (Source Sans 3), una temática por parte (mar = océano, Punta Coles = isla guanera,
regional = puna/lomas, local = Ilo urbano y olivar, humedal = juncos), más imágenes, flechas grandes, notas grandes
y sin espacios en blanco. Casos con pasos, protocolos, quién gestiona y quién autoriza.
Uso: python3 generador_sinanpe_v2.py <salida.pptx>
"""
import os, sys, json
from PIL import Image, ImageDraw, ImageFilter
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LABEL_POSITION, XL_LEGEND_POSITION

AQUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
sys.path.insert(0, os.path.join(REPO, "plantillas", "generador-pptx"))
from paleta import FONT, TITULO, TEXTO, SECUNDARIO, ACENTO, CONTRASTE, TERCERO, BLANCO

FOT = os.path.join(AQUI, "..", "material-de-apoyo", "fotos-deck")
LOGO_UNAM = f"{REPO}/conocimiento/referencias-de-estilo/logos/logo_UNAM.png"
LOGO_SELLO = f"{REPO}/conocimiento/referencias-de-estilo/logos/sello_Ingenieria_Ambiental.png"
TMP = os.environ.get("TMP_RECORTES", "/tmp/recortes_sinanpe"); os.makedirs(TMP, exist_ok=True)
OUT = sys.argv[1] if len(sys.argv) > 1 else "SINANPE_v2.pptx"
CRED = json.load(open(os.path.join(FOT, "CREDITOS.json"), encoding="utf-8"))

def rgb(h): h = h.lstrip("#"); return RGBColor(int(h[:2], 16), int(h[2:4], 16), int(h[4:], 16))
def tup(h): h = h.lstrip("#"); return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))

# ---------- Temáticas (sin naranja/ámbar/amarillo; máx. 2 acentos) ----------
T = {  # Paleta «Grafito y bosque» (Daniel, 2026-12-15): sin azul ni granate/naranja
 "inst":    dict(bg="#F5F4F0", tit="#1E1E1E", txt="#222222", sec="#5A5A5A", a1="#2F5D46", a2="#4A4F55", motivo="archivo"),
 "lomas":   dict(bg="#EEF1EC", tit="#1F2A22", txt="#1E2A22", sec="#4F5F55", a1="#3D6B4F", a2="#4A4F55", motivo="colinas"),
 "oceano":  dict(bg="#1F3B38", tit="#FFFFFF", txt="#EEF2EF", sec="#C3D1CC", a1="#A9C6B8", a2="#FFFFFF", motivo="olas"),
 "guanera": dict(bg="#ECEAE5", tit="#1E1E1E", txt="#23292E", sec="#55606A", a1="#4A4F55", a2="#2F5D46", motivo="rocas"),
 "region":  dict(bg="#EFEEF3", tit="#2B2540", txt="#22212B", sec="#5A5870", a1="#5B4B8A", a2="#4A4F55", motivo="montes"),
 "local":   dict(bg="#F3F4EE", tit="#2A3317", txt="#22261A", sec="#585E4A", a1="#5E6E2A", a2="#4A4F55", motivo="ciudad"),
 "humedal": dict(bg="#F0F4F1", tit="#1D3A33", txt="#1B2A2B", sec="#4C6163", a1="#3F6B5A", a2="#4A4F55", motivo="juncos"),
}

prs = Presentation(); prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
SW, SH = prs.slide_width, prs.slide_height; BLANK = prs.slide_layouts[6]; DPI = 150
NUM = [0]

# ---------- motivos dibujados (PNG transparente al pie) ----------
def motivo(nombre, color, alto_in=1.1):
    w, h = int(13.333 * DPI), int(alto_in * DPI)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = tup(color)
    import math, random; random.seed(len(nombre))
    if nombre == "olas":
        for k, a in ((0, 70), (1, 110), (2, 170)):
            pts = [(x, h * (0.35 + 0.18 * k) + 14 * math.sin(x / (90 - 15 * k) + k)) for x in range(0, w + 10, 10)]
            d.polygon(pts + [(w, h), (0, h)], fill=c + (a,))
    elif nombre == "rocas":
        x = 0
        while x < w:
            rw = random.randint(120, 260); rh = random.randint(int(h * .35), int(h * .8))
            d.polygon([(x, h), (x + rw * .2, h - rh), (x + rw * .55, h - rh - 12), (x + rw * .8, h - rh * .7), (x + rw, h)], fill=c + (120,))
            d.polygon([(x + rw * .2, h - rh), (x + rw * .55, h - rh - 12), (x + rw * .5, h - rh + 10)], fill=(255, 255, 255, 170))
            x += rw - 20
        for _ in range(9):  # aves en vuelo
            bx, by, s = random.randint(0, w), random.randint(0, int(h * .3)), random.randint(10, 18)
            d.line([(bx - s, by), (bx, by + s * .5), (bx + s, by)], fill=c + (160,), width=3)
    elif nombre == "montes":
        for k, a in ((0, 60), (1, 120)):
            pts = [(0, h)]; x = 0
            while x <= w:
                pts.append((x, h * (0.25 + 0.3 * k) + random.randint(-25, 25))); x += random.randint(140, 260)
            pts += [(w, h)]; d.polygon(pts, fill=c + (a,))
    elif nombre == "colinas":
        for k, a in ((0, 60), (1, 110)):
            pts = [(x, h * (0.45 + .2 * k) - 30 * math.sin(x / (260 - 60 * k) + k * 2)) for x in range(0, w + 10, 10)]
            d.polygon(pts + [(w, h), (0, h)], fill=c + (a,))
    elif nombre == "ciudad":
        x = 0
        while x < w:
            bw = random.randint(40, 110); bh = random.randint(int(h * .25), int(h * .85))
            d.rectangle([x, h - bh, x + bw, h], fill=c + (90,)); x += bw + random.randint(0, 8)
        for ox in range(60, w, 420):  # ramas de olivo
            for i in range(6):
                lx, ly = ox + i * 26, h * .25 + (i % 2) * 16
                d.ellipse([lx, ly, lx + 34, ly + 12], fill=c + (170,))
    elif nombre == "juncos":
        for _ in range(90):
            x0 = random.randint(0, w); hh = random.randint(int(h * .3), h)
            d.line([(x0, h), (x0 + random.randint(-14, 14), h - hh)], fill=c + (random.randint(50, 110),), width=random.randint(2, 4))
        for _ in range(14):
            x0 = random.randint(0, w); y0 = random.randint(int(h * .05), int(h * .4))
            d.ellipse([x0, y0, x0 + 9, y0 + 26], fill=c + (190,))
    elif nombre == "archivo":
        for k in range(4):
            y = h - 8 - k * 14; d.line([(0, y), (w, y)], fill=c + (40 + 15 * k,), width=2)
    out = f"{TMP}/motivo_{nombre}_{color[1:]}.png"; im.save(out); return out

def crop(nombre, w_in, h_in, focus=(0.5, 0.5), velo=None):
    src = Image.open(os.path.join(FOT, nombre)).convert("RGB")
    tw, th = int(w_in * DPI), int(h_in * DPI); r = tw / th; sw, sh = src.size
    if sw / sh > r: nw = int(sh * r); x0 = int((sw - nw) * focus[0]); box = (x0, 0, x0 + nw, sh)
    else: nh = int(sw / r); y0 = int((sh - nh) * focus[1]); box = (0, y0, sw, y0 + nh)
    im = src.crop(box).resize((tw, th), Image.LANCZOS)
    if velo:
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov); c = tup(velo)
        for x in range(tw):
            a = int(225 * max(0, 1 - x / (tw * .75)) ** 1.1); d.line([(x, 0), (x, th)], fill=c + (a,))
        im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB")
    out = f"{TMP}/{nombre[:-4]}_{tw}x{th}_{velo or ''}.jpg"; im.save(out, quality=88); return out

def foto(s, nombre, x, y, w, h, focus=(0.5, 0.5), velo=None):
    return s.shapes.add_picture(crop(nombre, w, h, focus, velo), Inches(x), Inches(y), Inches(w), Inches(h))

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

def rect(s, x, y, w, h, fill, line=None):
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    r.fill.solid(); r.fill.fore_color.rgb = rgb(fill) if isinstance(fill, str) else fill
    if line: r.line.color.rgb = rgb(line); r.line.width = Pt(1.5)
    else: r.line.fill.background()
    r.shadow.inherit = False; return r

def flecha(s, x, y, w=0.9, h=0.75, color="#2F5D46", dir="der"):
    shp = {"der": MSO_SHAPE.RIGHT_ARROW, "aba": MSO_SHAPE.DOWN_ARROW}[dir]
    a = s.shapes.add_shape(shp, Inches(x), Inches(y), Inches(w), Inches(h))
    a.fill.solid(); a.fill.fore_color.rgb = rgb(color); a.line.fill.background(); a.shadow.inherit = False; return a

def hline(s, x, y, w, color, weight=1.25):
    ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x), Inches(y), Inches(x + w), Inches(y))
    ln.line.color.rgb = rgb(color); ln.line.width = Pt(weight); return ln

def notes(s, t): s.notes_slide.notes_text_frame.text = t

def nueva(tema, franja=True, motivo_pie=True):
    s = prs.slides.add_slide(BLANK); NUM[0] += 1; t = T[tema]
    s.background.fill.solid(); s.background.fill.fore_color.rgb = rgb(t["bg"])
    if motivo_pie:
        col = {"oceano": "#A9C6B8", "guanera": "#55606A"}.get(tema, t["a1"])
        s.shapes.add_picture(motivo(t["motivo"], col, 0.8), 0, SH - Inches(0.8), SW, Inches(0.8))
    if franja:
        rect(s, 0, 0, 13.333, 0.9, "#FFFFFF")
        s.shapes.add_picture(LOGO_UNAM, Inches(0.45), Inches(0.12), height=Inches(0.66))
        text(s, 1.3, 0.17, 7, 0.6, [[("Universidad Nacional de Moquegua", {"bold": True, "size": 14, "color": TITULO})],
                                     [("Escuela Profesional de Ingeniería Ambiental · Gestión Ambiental", {"size": 13, "color": SECUNDARIO})]], line=1.0)
        s.shapes.add_picture(LOGO_SELLO, SW - Inches(1.2), Inches(0.08), height=Inches(0.74))
        rect(s, 0, 0.9, 13.333, 0.06, t["a1"])
        text(s, 12.55, 7.05, 0.6, 0.35, str(NUM[0]), size=14, bold=True, color=rgb(t["sec"]) if tema != "oceano" else BLANCO, align=PP_ALIGN.RIGHT)
    return s, t

def titulo(s, t, txt, etiqueta=None, x=0.55, y=1.12, w=12.2, size=34):
    if etiqueta:
        text(s, x, y, w, 0.4, etiqueta.upper(), size=15, bold=True, color=rgb(t["a1"])); y += 0.38
    text(s, x, y, w, 1.0, txt, size=size, bold=True, color=rgb(t["tit"]), line=0.95)

def nota(s, t, x, y, w, txt, size=13):
    text(s, x, y, w, 0.5, [[("Nota. ", {"italic": True}), txt]], size=size, color=rgb(t["sec"]), line=1.0)

def cita(s, t, txt, x=0.55, y=6.95, w=11.6, size=13):
    text(s, x, y, w, 0.4, txt, size=size, color=rgb(t["sec"]), italic=False)

def cr(*claves): return "; ".join(CRED[k] for k in claves) + "."

def tabla(s, t, x, y, w, filas, anchos, size=17, alto=0.5, enc=True):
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
            r.font.bold = (i == 0 and enc) or (j == 0); r.font.color.rgb = rgb(t["txt"]) if not (i == 0 and enc) else rgb(t["tit"])
    hline(s, x, y, w, t["tit"], 1.75)
    if enc: hline(s, x, y + alto, w, t["tit"], 1)
    hline(s, x, y + alto * len(filas), w, t["tit"], 1.75)
    return sh


MAPAS = os.path.join(AQUI, "..", "material-de-apoyo", "mapas")
def mapa(nombre):
    p = os.path.join(MAPAS, nombre); return p if os.path.exists(p) else None

def encajar(s, path, x, y, w, h, alinear="centro"):
    """Coloca una imagen entera (sin recortar) dentro de la caja, centrada."""
    iw, ih = Image.open(path).size; r = min(w / iw, h / ih); pw, ph = iw * r, ih * r
    px = x + (w - pw) / 2 if alinear == "centro" else (x if alinear == "izq" else x + w - pw)
    return s.shapes.add_picture(path, Inches(px), Inches(y + (h - ph) / 2), Inches(pw), Inches(ph))

def proceso(s, t, x, y, w, pasos, alto=0.62, et_size=40, desc_size=15, color=None):
    """Flecha de proceso: una flecha sólida larga; etiqueta grande arriba de cada tramo,
    la institución en blanco dentro de la flecha y la explicación debajo. Sin cajas."""
    col = color or t["a1"]; n = len(pasos); seg = (w - 0.45) / n
    a = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(x), Inches(y), Inches(w), Inches(alto))
    a.fill.solid(); a.fill.fore_color.rgb = rgb(col); a.line.fill.background(); a.shadow.inherit = False
    a.adjustments[0] = 0.78; a.adjustments[1] = 0.45
    for i, (et, tit, desc, quien) in enumerate(pasos):
        cx = x + i * seg
        if i: rect(s, cx - 0.03, y + 0.07, 0.06, alto - 0.14, t["bg"])
        text(s, cx + 0.08, y - 0.92, seg - 0.12, 0.85, et, size=et_size, bold=True, color=rgb(col), anchor=MSO_ANCHOR.BOTTOM, line=0.9)
        if quien: text(s, cx + 0.12, y + 0.04, seg - 0.2, alto - 0.08, quien, size=14, bold=True, color=BLANCO, anchor=MSO_ANCHOR.MIDDLE, line=0.9)
        text(s, cx + 0.08, y + alto + 0.12, seg - 0.16, 0.7, tit, size=18, bold=True, color=rgb(t["tit"]), line=0.95)
        if desc: text(s, cx + 0.08, y + alto + 0.82, seg - 0.16, 1.3, desc, size=desc_size, color=rgb(t["txt"]))

# =====================================================================================
# 1. PORTADA
s, t = nueva("inst", franja=False, motivo_pie=False)
foto(s, "manu.jpg", 0, 0, 13.333, 7.5, velo="#151A17")
s.shapes.add_picture(LOGO_UNAM, Inches(0.6), Inches(0.45), height=Inches(0.95))
s.shapes.add_picture(LOGO_SELLO, Inches(1.75), Inches(0.42), height=Inches(1.0))
text(s, 0.6, 1.75, 8.2, 0.5, "UNIVERSIDAD NACIONAL DE MOQUEGUA · INGENIERÍA AMBIENTAL", size=16, bold=True, color=rgb("#E4EAE4"))
text(s, 0.6, 2.2, 9.6, 1.6, "Sistema Nacional de Áreas Naturales Protegidas por el Estado", size=40, bold=True, color=BLANCO, line=0.92)
text(s, 0.6, 3.55, 9.0, 1.1, "SINANPE", size=64, bold=True, color=rgb("#C9DCCD"))
text(s, 0.6, 4.65, 9.6, 0.5, "Nacional, regional, privado y local: quién propone, quién aprueba y quién gestiona", size=21, italic=True, color=rgb("#E4EAE4"))
text(s, 0.6, 5.55, 10.5, 1.5, [[("Curso: ", {"bold": True}), "Gestión Ambiental   ", ("Docente: ", {"bold": True}), "Milko Raúl Rivera Campano"],
                             [("Integrantes: ", {"bold": True}), "Sebastián Otto Yañez Doroshenko · Daniel Paul Pinto Sotomayor · Yordan Edy Ccama Choquegonza"],
                             ["Ilo, 2026 · «Año de la Esperanza y el Fortalecimiento de la Democracia»"]], size=16, color=BLANCO, line=1.15)
text(s, 9.3, 7.1, 3.8, 0.3, CRED["manu.jpg"] + ".", size=12, color=rgb("#E4EAE4"), align=PP_ALIGN.RIGHT)
notes(s, "DECIR: Presentación del grupo y del tema. Una frase guía: «Vamos a ver cómo el Perú protege su naturaleza en tres niveles y cómo se ve eso aquí en Ilo». Foto: Parque Nacional del Manu.")

# 2. DIVISORIA PARTE I
s, t = nueva("inst", franja=False, motivo_pie=False)
foto(s, "vicunas.jpg", 0, 0, 13.333, 7.5, velo="#1E1E1E")
text(s, 0.7, 1.6, 4, 2.6, "I", size=200, bold=True, color=rgb("#C9DCCD"), line=0.8)
text(s, 3.0, 2.3, 8, 2.2, [[("PARTE I", {"size": 20, "bold": True, "color": rgb("#E4EAE4")})],
                          [("Introducción y normas legales", {"size": 46, "bold": True})],
                          [("Qué protege el Perú, con qué leyes y quién manda en cada nivel", {"size": 22, "italic": True})]], color=BLANCO)
text(s, 8.6, 7.1, 4.5, 0.3, CRED["vicunas.jpg"] + ".", size=12, color=rgb("#E4EAE4"), align=PP_ALIGN.RIGHT)
notes(s, "DECIR: En esta parte explicamos el marco: cuántas áreas hay, qué normas las sostienen y qué le toca al Estado central, a la región y a la municipalidad.")

# 3. 252 áreas – mapa SIG + la ley (Daniel: «más visual, menos IA»)
s, t = nueva("inst")
m = mapa("mapa_peru_anp.png")
if m:
    rect(s, 0, 0.96, 6.3, 6.54, "#FFFFFF"); encajar(s, m, 0.15, 1.05, 6.0, 6.35)
else:
    foto(s, "manu.jpg", 0, 0.96, 6.3, 6.54)
titulo(s, t, "El Perú protege 252 áreas naturales", "Introducción", x=6.65, w=6.3)
text(s, 6.65, 2.5, 6.3, 1.5, [["Nacionales, regionales y privadas suman ", ("252 áreas", {"bold": True, "color": rgb(t["a1"])}),
                              " y cubren unos ", ("30 millones de hectáreas", {"bold": True, "color": rgb(t["a1"])}), " del país."]], size=21, color=rgb(t["txt"]), line=1.1)
ley = next((k for k in ("constitucion_peru.jpg", "el_peruano.jpg", "congreso_peru.jpg") if os.path.exists(os.path.join(FOT, k))), None)
if ley:
    foto(s, ley, 6.65, 3.85, 2.75, 2.75, focus=(0.5, 0.45))
    text(s, 9.6, 3.8, 3.4, 1.5, [[("Una sola ley las integra", {"bold": True, "color": rgb(t["tit"])})], ["Ley N.º 26834, Ley de Áreas Naturales Protegidas (1997)"]], size=18, color=rgb(t["txt"]))
    if os.path.exists(os.path.join(FOT, "el_peruano.jpg")) and ley != "el_peruano.jpg":
        foto(s, "el_peruano.jpg", 9.6, 5.3, 3.4, 1.3, focus=(0.5, 0.5))
        text(s, 9.6, 5.0, 3.4, 0.3, "Rige al publicarse en El Peruano", size=13, italic=True, color=rgb(t["sec"]))
else:
    foto(s, "manu.jpg", 6.65, 3.85, 2.75, 2.75)
    text(s, 9.6, 3.9, 3.4, 2.6, [[("Una sola ley las integra", {"bold": True, "color": rgb(t["tit"])})], ["Ley N.º 26834, Ley de Áreas Naturales Protegidas (1997)"]], size=19, color=rgb(t["txt"]))
cita(s, t, "(SERNANP, 2025b; Constitución Política del Perú, 1993, art. 109). Fotos: " + (cr(ley, "el_peruano.jpg") if ley and ley != "el_peruano.jpg" and "el_peruano.jpg" in CRED else (CRED.get(ley, "") + "." if ley else "")), x=6.65, y=6.7, w=6.3, size=12)
notes(s, "DECIR: Señalar el mapa: cada mancha es un área protegida; el color dice quién la administra (nacional, regional o privada). En total son 252 áreas y unos 30 millones de hectáreas (listado SERNANP al 6 de junio de 2025). Todas se rigen por una sola ley, la 26834. PREGUNTA: ¿Todas las administra el Estado? R: No; las ACP las administra su propietario.")

# 4. Jerarquía de normas – pirámide a lo ancho
s, t = nueva("inst")
titulo(s, t, "Las normas siguen una jerarquía: la Constitución manda", "Marco legal")
niveles = [("Constitución Política (1993)", "Art. 68: el Estado promueve la conservación de las ANP", 4.2),
           ("Leyes", "Ley N.º 26834 (ANP) · Ley N.º 27867 (regiones) · Ley N.º 27972 (municipios) · D. Leg. N.º 1013 (MINAM y SERNANP)", 7.6),
           ("Decretos supremos", "Reglamento de la Ley de ANP (D. S. 038-2001-AG) · Plan Director · ROF del SERNANP", 10.0),
           ("Resoluciones", "Resoluciones ministeriales del MINAM y resoluciones del SERNANP (ACP, ACR, planes maestros)", 12.2)]
for i, (a, b, w) in enumerate(niveles):
    x = (13.333 - w) / 2; y = 2.35 + i * 1.12
    rect(s, x, y, w, 1.0, ["#1E1E1E", "#2F5D46", "#7E9C83", "#E3E8E2"][i])
    col = BLANCO if i < 3 else rgb(t["tit"])
    text(s, x + 0.2, y + 0.08, w - 0.4, 0.4, a, size=21, bold=True, color=col, align=PP_ALIGN.CENTER)
    text(s, x + 0.2, y + 0.5, w - 0.4, 0.45, b, size=15, color=col, align=PP_ALIGN.CENTER)
flecha(s, 0.55, 2.4, 0.75, 4.3, "#2F5D46", "aba")
text(s, 0.35, 6.75, 2.2, 0.3, "de mayor a menor", size=13, italic=True, color=rgb(t["a1"]))
nota(s, t, 2.3, 6.95, 10.5, "Elaboración propia. La Constitución prevalece sobre la ley y la ley sobre las normas de menor jerarquía (Constitución Política del Perú, 1993, art. 51).")
notes(s, "DECIR: Leer de arriba abajo. Arriba la Constitución (art. 68); luego las leyes que reparten funciones; luego los decretos que las reglamentan; abajo las resoluciones que aplican todo a cada área (por ejemplo, la resolución que reconoce un ACP o aprueba un plan maestro). PREGUNTA: ¿Una ordenanza municipal puede contradecir la Ley 26834? R: No, está por debajo.")

# 5. Seis normas – tabla grande + foto
s, t = nueva("inst")
foto(s, "lachay.jpg", 9.35, 0.96, 3.983, 6.54, focus=(0.4, 0.5))
titulo(s, t, "Seis normas sostienen el sistema", "Marco legal", w=8.6)
text(s, 0.55, 2.45, 8.5, 0.6, [[("Tabla 1", {"bold": True})], [("Normas peruanas que regulan las áreas naturales protegidas", {"italic": True})]], size=16, color=rgb(t["txt"]))
tabla(s, t, 0.55, 3.15, 8.5, [["Norma", "Qué establece", "Año"],
      ["Constitución, art. 68", "El Estado promueve la conservación de las ANP", "1993"],
      ["Ley N.º 26834", "Ley de Áreas Naturales Protegidas", "1997"],
      ["D. S. N.º 038-2001-AG", "Reglamento de la Ley de ANP", "2001"],
      ["Ley N.º 27867", "Gobiernos regionales: proponen y administran ACR", "2002"],
      ["Ley N.º 27972", "Municipalidades: ordenan su territorio, no crean ANP", "2003"],
      ["D. Leg. N.º 1013", "Crea el MINAM y el SERNANP", "2008"]], [2.6, 5.0, 0.9], size=16, alto=0.47)
nota(s, t, 0.55, 6.55, 8.5, "Elaboración propia con base en la normativa peruana vigente (Ley N.º 26834, 1997; D. S. N.º 038-2001-AG, 2001).")
nota(s, t, 9.45, 7.05, 3.8, CRED["lachay.jpg"] + ".", size=12)
notes(s, "DECIR: No leer la tabla entera. Señalar tres: la Ley 26834 (la base), la Ley de Gobiernos Regionales (por eso las regiones pueden proponer ACR) y el D. Leg. 1013 (crea el SERNANP en 2008).")

# 6. Línea de tiempo con flecha de proceso
s, t = nueva("inst")
titulo(s, t, "Seis décadas de áreas protegidas", "Historia")
proceso(s, t, 0.55, 3.15, 12.25, [("1961", "PN de Cutervo", "", ""), ("1993", "Constitución", "", ""), ("1997", "Ley N.º 26834", "", "INRENA"),
                                   ("2001", "Reglamento", "", ""), ("2008", "MINAM y SERNANP", "", "SERNANP"), ("2024", "Plan Director", "", "")], et_size=36)
foto(s, "paracas.jpg", 0.55, 4.45, 6.1, 2.05, focus=(0.5, 0.6)); foto(s, "huascaran.jpg", 6.75, 4.45, 6.05, 2.05, focus=(0.5, 0.45))
nota(s, t, 0.55, 6.58, 12.2, "Elaboración propia con base en la Ley N.º 13694 (1961), la Ley N.º 26834 (1997, art. 8), el D. Leg. N.º 1013 (2008) y el D. S. N.º 016-2024-MINAM (2024). Fotos: " + cr("paracas.jpg", "huascaran.jpg"), size=12)
notes(s, "DECIR: Seguir la flecha. 1961: primer parque nacional (Cutervo). 1993: la Constitución. 1997: la Ley 26834 y el INRENA como ente rector. 2001: el reglamento. 2008: se crean el MINAM y el SERNANP, que reemplaza al INRENA. 2024: nuevo Plan Director. Por eso las normas viejas dicen 'Ministerio de Agricultura' y las nuevas 'MINAM'.")

# 7-9. Competencias por nivel
comp = [("El SERNANP dirige el sistema nacional", "Competencia nacional", "vicunas.jpg",
         ["Ente rector del SINANPE, adscrito al MINAM", "Administra las ANP nacionales con una jefatura y guardaparques en cada área", "Evalúa las propuestas de ACR y ACP"],
         "(D. Leg. N.º 1013, 2008)", "Vicuñas en la Reserva Nacional de Salinas y Aguada Blanca."),
        ("Las regiones proponen y administran ACR", "Competencia regional", "mapa_huacachina.jpg",
         ["El Gobierno Regional arma la propuesta y el expediente", "Lo aprueba el Estado por decreto supremo", "Luego la región lo administra: hoy hay 34 ACR"],
         "(Ley N.º 27867, 2002, art. 53; Ley N.º 26834, 1997, art. 11)", "Mapa del Área de Conservación Regional Huacachina, Ica."),
        ("Los municipios no crean ANP: protegen y proponen", "Competencia local", "muni_ilo.jpg",
         ["Ordenan su territorio y protegen áreas verdes por ordenanza", "No pueden crear ANP ni «áreas de conservación municipal»", "Lo confirmó el Tribunal Constitucional (2017)"],
         "(Ley N.º 27972, 2003, art. 73; TC, Exp. N.º 03932-2015-PA/TC)", "Municipalidad Provincial de Ilo, Moquegua.")]
for k, (tt, et, im, vi, ci, pie) in enumerate(comp):
    s, t = nueva("inst")
    foto(s, im, 6.65, 0.96, 6.683, 6.54, focus=(0.5, 0.5))
    titulo(s, t, tt, et, w=5.9, size=32)
    for i, v in enumerate(vi):
        y = 2.75 + i * 1.02
        text(s, 0.55, y, 0.6, 0.6, str(i + 1), size=34, bold=True, color=rgb(t["a1"]))
        text(s, 1.15, y + 0.06, 5.2, 1.0, v, size=21, color=rgb(t["txt"]))
    ej_im, ej_tx = [("lobos_ilo.jpg", "En Ilo: Punta Coles, parte de una reserva nacional que gestiona el SERNANP"),
                    ("tara_tacahuay.jpg", "En Moquegua: dos ACR en trámite y ninguno establecido todavía"),
                    ("malecon_ilo.jpg", "En Ilo: una ordenanza protege los olivos (2018), sin crear un ANP")][k]
    hline(s, 0.55, 5.78, 5.85, "#C9CCC4", 1)
    foto(s, ej_im, 0.55, 5.9, 1.55, 0.95)
    text(s, 2.25, 5.92, 4.15, 0.95, ej_tx, size=17, bold=True, color=rgb(t["a1"]), anchor=MSO_ANCHOR.MIDDLE)
    cita(s, t, ci, y=6.92, w=5.9, size=13)
    nota(s, t, 6.75, 7.05, 6.5, pie + " " + CRED[im] + ".", size=12)
notes(prs.slides[6], "DECIR: Nivel nacional = SERNANP. Crea jefaturas en cada ANP (por ejemplo, la Jefatura de la Reserva Nacional Sistema de Islas, Islotes y Puntas Guaneras, que cuida Punta Coles). También evalúa lo que proponen regiones y privados.")
notes(prs.slides[7], "DECIR: Nivel regional = Gobierno Regional. Propone el ACR, el SERNANP evalúa y el Estado lo establece por decreto supremo; después la región lo administra con su plan maestro. Ejemplo: Huacachina (Ica). En Moquegua aún no hay ninguno establecido.")
notes(prs.slides[8], "DECIR: Nivel local = municipalidad. Puede proteger por ordenanza (como los olivos de Ilo), pero no crear un ANP. El TC (Exp. 03932-2015-PA/TC, 2017) dejó sin efecto una ordenanza de San Pablo (Cajamarca) que había creado un área de conservación municipal. Desde el D. S. 015-2007-AG esas áreas ya no forman parte del sistema.")

# 10. DIVISORIA PARTE II
s, t = nueva("lomas", franja=False, motivo_pie=False)
foto(s, "lachay.jpg", 0, 0, 13.333, 7.5, velo="#16301F")
text(s, 0.7, 1.6, 4, 2.6, "II", size=200, bold=True, color=rgb("#BFD8C6"), line=0.8)
text(s, 3.6, 2.3, 8.5, 2.4, [[("PARTE II", {"size": 20, "bold": True, "color": rgb("#BFD8C6")})], [("Marco conceptual", {"size": 50, "bold": True})],
                             [("Qué es un ANP, por qué se conserva en su hábitat y cómo se organiza en el Perú", {"size": 22, "italic": True})]], color=BLANCO)
text(s, 8.6, 7.1, 4.5, 0.3, CRED["lachay.jpg"] + ". Lomas de Lachay.", size=12, color=rgb("#E0E8E2"), align=PP_ALIGN.RIGHT)
notes(s, "DECIR: Ahora los conceptos: in situ, qué es un ANP, tipos según quién administra y según el uso.")

# 11. In situ vs ex situ
s, t = nueva("lomas")
foto(s, "lachay.jpg", 0, 0.96, 6.0, 6.54, focus=(0.55, 0.5))
titulo(s, t, "Conservar la especie en su propio hábitat", "Teoría: conservación in situ", x=6.35, w=6.6, size=32)
bloques = [("In situ: se protege el ecosistema completo", "Las especies siguen donde evolucionaron, con el agua, el suelo y las demás especies.", t["a1"]),
           ("Ex situ: fuera de su hábitat", "Zoológicos, jardines botánicos y bancos de semillas. Respaldan, no reemplazan.", "#7C8C82"),
           ("¿Por qué es mejor in situ?", "Se conservan también los procesos: ciclo del agua, polinización y cadena alimenticia.", t["a2"])]
for i, (a, b, c) in enumerate(bloques):
    y = 2.6 + i * 1.32
    hline(s, 6.35, y - 0.08, 6.6, "#C9CCC4", 1)
    text(s, 6.35, y, 6.6, 0.45, a, size=22, bold=True, color=rgb(c if i == 0 else t["tit"]))
    text(s, 6.35, y + 0.47, 6.6, 0.7, b, size=19, color=rgb(t["txt"]))
cita(s, t, "Naciones Unidas (1992), arts. 8 y 9; Ley N.º 26834 (1997), art. 2.", x=6.35, y=6.6, w=6.6, size=14)
nota(s, t, 0.15, 7.12, 5.8, CRED["lachay.jpg"] + ".", size=12)
notes(s, "DECIR: In situ = proteger el lugar, no solo la especie. Ejemplo peruano: las lomas de Lachay. PREGUNTA: ¿Un zoológico es conservación? R: Sí, ex situ, de respaldo.")

# 12. Qué es un ANP
s, t = nueva("lomas")
titulo(s, t, "Un ANP es tierra o mar que el Estado protege por ley", "Concepto")
text(s, 0.55, 2.4, 12.2, 0.6, "Protege la diversidad biológica y también valores culturales, paisajísticos y científicos.", size=22, color=rgb(t["txt"]))
for i, (im, a, b) in enumerate([("vicunas.jpg", "Patrimonio de la Nación", "Es de todos los peruanos, no de una persona ni de una empresa."),
                                ("huascaran.jpg", "Protección a perpetuidad", "Solo se permite un uso regulado que no dañe el área."),
                                ("lobos_ilo.jpg", "Zonificación", "Zonas con reglas propias: protección estricta, turismo, recuperación…")]):
    x = 0.55 + i * 4.15
    foto(s, im, x, 3.1, 3.95, 2.0, focus=(0.5, 0.5))
    text(s, x, 5.2, 3.95, 0.45, a, size=21, bold=True, color=rgb(t["a1"]))
    text(s, x, 5.65, 3.95, 0.8, b, size=17, color=rgb(t["txt"]))
cita(s, t, "Ley N.º 26834 (1997), arts. 1 y 23. Fotos: " + cr("vicunas.jpg", "huascaran.jpg", "lobos_ilo.jpg"), y=6.6, size=12)
notes(s, "DECIR: Tres ideas: es patrimonio de la Nación, se protege para siempre y se ordena por zonas. Por eso en Punta Coles hay zonas donde se puede hacer turismo con contrato y otras donde no se entra.")

# 13. Tres niveles (sin tarjetas de número)
s, t = nueva("lomas")
titulo(s, t, "Tres niveles de administración, 252 áreas", "Tipos de ANP según quién las administra")
cols = [("Nacional (SINANPE)", "77 áreas: 69 ANP y 8 zonas reservadas", "SERNANP", "Decreto supremo", "vicunas.jpg"),
        ("Regional (ACR)", "34 áreas de conservación regional", "Gobierno Regional", "Decreto supremo", "tara_tacahuay.jpg"),
        ("Privada (ACP)", "141 áreas de conservación privada", "Dueño del predio", "Resolución ministerial", "chaparri.jpg")]
for i, (n, sub, adm, cre, im) in enumerate(cols):
    x = 0.55 + i * 4.15
    foto(s, im, x, 2.4, 3.95, 2.25, focus=(0.5, 0.5))
    text(s, x, 4.75, 3.95, 0.45, n, size=22, bold=True, color=rgb(t["a1"]))
    text(s, x, 5.2, 3.95, 0.4, sub, size=17, color=rgb(t["txt"]))
    hline(s, x, 5.68, 3.95, "#C9CCC4", 1)
    text(s, x, 5.75, 3.95, 0.8, [[("Administra: ", {"bold": True}), adm], [("Se crea por: ", {"bold": True}), cre]], size=17, color=rgb(t["txt"]))
cita(s, t, "Ley N.º 26834 (1997), arts. 3 y 7; SERNANP (2025b), listado al 6 de junio de 2025. Fotos: " + cr("vicunas.jpg", "tara_tacahuay.jpg", "chaparri.jpg"), y=6.62, size=12)
notes(s, "DECIR: Esta es la diapositiva central del marco: tres niveles, quién administra y con qué norma se crea. Las nacionales y regionales por decreto supremo; las privadas por resolución ministerial del MINAM.")

# 14. Uso indirecto / directo
s, t = nueva("lomas")
titulo(s, t, "Dos tipos de uso: indirecto y directo", "Según el aprovechamiento de recursos")
for i, (im, et, a, b, c, col) in enumerate([("huascaran.jpg", "USO INDIRECTO", "No se extraen recursos", "Investigación, educación y turismo regulado. Parques nacionales y santuarios. Ej.: PN Huascarán.", "", t["tit"]),
                                            ("paracas.jpg", "USO DIRECTO", "Se aprovechan recursos", "Pesca, recolección y otros usos con plan de manejo. Reservas, refugios, bosques de protección, cotos de caza. Ej.: RN Paracas.", "", t["a1"])]):
    x = 0.55 + i * 6.2
    foto(s, im, x, 2.4, 6.0, 2.75, focus=(0.5, 0.5))
    text(s, x, 5.25, 6.0, 0.45, et + " · " + a, size=21, bold=True, color=rgb(t["a1"] if i else t["tit"]))
    text(s, x, 5.72, 6.0, 0.8, b, size=17, color=rgb(t["txt"]))
cita(s, t, "Ley N.º 26834 (1997), art. 21. Fotos: " + cr("huascaran.jpg", "paracas.jpg"), y=6.6, size=12)
notes(s, "DECIR: Uso indirecto: se mira, no se saca. Uso directo: se aprovecha con plan de manejo. Punta Coles es reserva nacional, es decir, de uso directo: por eso allí se regula la pesca artesanal y el erizo.")

# 15. Nueve categorías – gráfico de barras
s, t = nueva("lomas")
titulo(s, t, "Nueve categorías, 69 áreas de administración nacional", "Áreas de administración nacional")
cd = CategoryChartData()
cats = ["Coto de caza", "Reserva paisajística", "Refugio de vida silvestre", "Bosque de protección", "Reserva comunal", "Reserva nacional", "Santuario histórico", "Santuario nacional", "Parque nacional"]
vals = [2, 2, 3, 6, 10, 18, 4, 9, 15]
cd.categories = cats; cd.add_series("Áreas", vals)
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(0.55), Inches(2.35), Inches(8.6), Inches(4.2), cd); ch = gf.chart
ch.has_title = False; ch.has_legend = False; ch.font.name = FONT; ch.font.size = Pt(15); ch.font.color.rgb = rgb(t["txt"])
pl = ch.plots[0]; pl.gap_width = 45; pl.has_data_labels = True; pl.data_labels.font.size = Pt(15); pl.data_labels.font.bold = True
pl.data_labels.position = XL_LABEL_POSITION.OUTSIDE_END
for i, pt in enumerate(pl.series[0].points):
    pt.format.fill.solid(); pt.format.fill.fore_color.rgb = rgb(t["a1"] if i <= 5 else t["tit"])
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False
ch.category_axis.format.line.color.rgb = rgb("#B8C4BC")
foto(s, "paracas.jpg", 9.4, 2.35, 3.4, 2.0, focus=(0.5, 0.5)); foto(s, "huascaran.jpg", 9.4, 4.5, 3.4, 2.05)
text(s, 9.4, 2.4, 3.3, 0.4, "Uso directo · 41", size=16, bold=True, color=BLANCO)
text(s, 9.4, 4.55, 3.3, 0.4, "Uso indirecto · 28", size=16, bold=True, color=BLANCO)
cita(s, t, "SERNANP (2025b), listado al 6 de junio de 2025; uso según Ley N.º 26834 (1997), art. 21. Además hay 8 zonas reservadas (áreas en estudio).", y=6.6, size=13)
notes(s, "DECIR: Azul oscuro = uso indirecto (28 áreas); verde = uso directo (41). La categoría más numerosa es reserva nacional (18), que es justamente la de Punta Coles. Las 8 zonas reservadas son áreas en estudio que aún no tienen categoría definitiva.")

# 16. ACP – pasos con flechas grandes + quién autoriza
s, t = nueva("lomas")
foto(s, "chaparri.jpg", 9.1, 0.96, 4.233, 6.54, focus=(0.5, 0.5))
titulo(s, t, "Un privado también puede conservar", "Áreas de Conservación Privada (ACP)", w=8.3)
proceso(s, t, 0.55, 3.2, 8.3, [("1", "Solicitud", "El dueño, con título inscrito en Registros Públicos", "Dueño"),
                                ("2", "Evaluación", "Informe técnico-legal", "SERNANP"),
                                ("3", "Reconocimiento", "Resolución ministerial en El Peruano", "MINAM")], desc_size=16)
text(s, 0.55, 5.35, 8.3, 1.2, [[("Después: ", {"bold": True, "color": rgb(t["a1"])}), "SERNANP inscribe las obligaciones en el registro del predio. Vigencia de 10, 20 años o a perpetuidad; se puede renovar."],
                              [("Hay 141 ACP. ", {"bold": True}), "La primera fue Chaparrí, Lambayeque (R. M. N.º 134-2001-AG)."]], size=18, color=rgb(t["txt"]))
cita(s, t, "Ley N.º 26834 (1997), art. 12; R. P. N.º 162-2021-SERNANP; SERNANP (2025b).", y=6.6, w=8.3, size=14)
nota(s, t, 9.2, 7.05, 4.0, CRED["chaparri.jpg"] + ". Chaparrí.", size=12)
notes(s, "DECIR: Quién pide: el dueño del predio. Quién evalúa: SERNANP (sus disposiciones complementarias, R. P. 162-2021-SERNANP). Quién aprueba: el MINAM por resolución ministerial. El reconocimiento queda ligado al predio, no a la persona. PREGUNTA: ¿Por qué el humedal del Osmore no puede ser ACP? R: Porque no es un predio privado con dueño que lo pida.")

# 17. DIVISORIA PARTE III (océano)
s, t = nueva("oceano", franja=False, motivo_pie=True)
foto(s, "osmore_desembocadura.jpg", 5.2, 0, 8.133, 6.4, focus=(0.5, 0.5))
text(s, 0.6, 1.2, 4.4, 2.2, "III", size=170, bold=True, color=rgb("#A9C6B8"), line=0.8)
text(s, 0.6, 3.4, 4.5, 3.0, [[("PARTE III", {"size": 20, "bold": True, "color": rgb("#A9C6B8")})], [("Caso práctico: Moquegua e Ilo", {"size": 40, "bold": True})],
                            [("Un caso por cada nivel y un humedal de Ilo que todavía no tiene protección", {"size": 20, "italic": True})]], color=BLANCO, line=0.98)
text(s, 5.3, 6.45, 7.9, 0.4, "Desembocadura del río Osmore, Ilo. " + CRED["osmore_desembocadura.jpg"] + ".", size=11, color=rgb("#C3D1CC"))
notes(s, "DECIR: Ahora todo lo anterior aplicado a nuestra provincia: un caso nacional, uno regional, uno local y uno extra con datos propios.")

# 18. Cuatro casos: números en el mapa → explicación al lado
s, t = nueva("inst")
m = mapa("mapa_moquegua_casos.png")
titulo(s, t, "Ilo tiene un caso en cada nivel del SINANPE", "Recorrido del caso práctico", x=(6.65 if m else 0.55), w=(6.3 if m else 12.2))
casos = [("lobos_ilo.jpg", "Nacional · Punta Coles", "Ya protegida; la gestiona el SERNANP"),
         ("tara_tacahuay.jpg", "Regional · Lomas y Pasto Grande", "En trámite; las propone el Gobierno Regional"),
         ("malecon_ilo.jpg", "Local · Municipalidad de Ilo", "Protege por ordenanza; no crea ANP"),
         ("osmore_laguna.jpg", "Extra · Humedal del Osmore", "Sin protección")]
if m:
    rect(s, 0, 0.96, 6.3, 6.54, "#FFFFFF"); encajar(s, m, 0.1, 1.02, 6.1, 6.4)
    for i, (im, a, b) in enumerate(casos):
        y = 2.88 + i * 0.98
        text(s, 6.65, y - 0.05, 0.6, 0.9, str(i + 1), size=40, bold=True, color=rgb(t["a1"]))
        foto(s, im, 7.25, y, 1.45, 0.86)
        text(s, 8.85, y, 4.2, 0.45, a, size=19, bold=True, color=rgb(t["tit"]))
        text(s, 8.85, y + 0.45, 4.2, 0.45, b, size=16, color=rgb(t["txt"]))
    nota(s, t, 6.65, 6.93, 6.4, "Mapa: elaboración propia (fuentes en material-de-apoyo/mapas/FUENTES.md). Fotos: Wikimedia Commons y propias.", size=11)
else:
    for i, (im, a, b) in enumerate(casos):
        x = 0.55 + i * 3.18
        foto(s, im, x, 2.4, 2.72, 2.6)
        text(s, x, 5.1, 2.72, 0.5, a, size=18, bold=True, color=rgb(t["a1"]), line=0.95)
        text(s, x, 5.75, 2.72, 0.6, b, size=15, color=rgb(t["txt"]))
        if i < 3: flecha(s, x + 2.74, 3.35, 0.42, 0.75, "#4A4F55")
    nota(s, t, 0.55, 6.6, 12.2, "Fotografías: " + cr("lobos_ilo.jpg", "tara_tacahuay.jpg", "malecon_ilo.jpg") + " La cuarta es propia del grupo de monitoreo (4 de diciembre de 2026).", size=12)
notes(s, "DECIR: Señalar los números en el mapa. 1 Punta Coles (nacional), 2 las lomas y Pasto Grande (regional, en trámite), 3 Ilo (local), 4 la desembocadura del Osmore (sin protección). En cada caso voy a responder: qué pasos se siguieron, quién lo autorizó y quién lo gestiona hoy.")

# 19. OCÉANO – la reserva es mar (mapa SIG de los 33 sitios)
s, t = nueva("oceano")
m = mapa("mapa_rnsiipg.png")
titulo(s, t, "El mar frente a Ilo es parte de una reserva nacional", "Caso nacional · el mar", w=12.2)
if m:
    pic = encajar(s, m, 0.45, 2.3, 8.75, 4.95, alinear="izq")
    tx = 9.45
else:
    foto(s, "lobos_ilo.jpg", 7.1, 2.3, 6.233, 4.3); tx = 0.55
text(s, tx, 2.35, 3.6, 4.4, [["Reserva Nacional Sistema de Islas, Islotes y Puntas Guaneras: ", ("140 833 ha", {"bold": True, "color": rgb(t["a1"])}), "."],
                             ["Son ", ("33 sitios", {"bold": True, "color": rgb(t["a1"])}), ": 22 islas e islotes y 11 puntas guaneras."],
                             ["Protege también ", ("2 millas de mar", {"bold": True, "color": rgb(t["a1"])}), " alrededor de cada sitio."],
                             [("Punta Coles es el sitio 33: 3 365 ha con su mar.", {"bold": True, "color": BLANCO})]], size=19, color=rgb(t["txt"]), line=1.1)
for p_ in s.shapes[-1].text_frame.paragraphs: p_.space_after = Pt(10)
text(s, tx, 6.85, 3.8, 0.3, "(D. S. N.º 024-2009-MINAM; SERNANP, s. f.-b)", size=12, color=rgb(t["sec"]))
notes(s, "DECIR: Señalar el mapa: cada punto es un sitio de la misma reserva nacional; son 33 (22 islas e islotes y 11 puntas) agrupados en 25 sectores, con el mar de 2 millas alrededor: 140 833 ha en total. El 33 es Punta Coles, frente a Ilo: 3 365 ha contando su mar (superficie medida del polígono del SERNANP). Mapa: elaboración propia con límites del SERNANP (copia de abril de 2024).")

# 20. GUANERA – fauna
s, t = nueva("guanera")
titulo(s, t, "Punta Coles protege mucho más que lobos", "Caso nacional · Punta Coles")
for k_, (im_, et_) in enumerate([("lobos_ilo.jpg", "Lobo chusco"), ("guanay.jpg", "Guanay"), ("piquero.jpg", "Piquero peruano"), ("pinguino_humboldt.jpg", "Pingüino de Humboldt")]):
    x_ = 0.55 + (k_ % 2) * 3.15; y_ = 2.4 + (k_ // 2) * 1.85
    foto(s, im_, x_, y_, 3.0, 1.45, focus=(0.5, 0.45))
    text(s, x_, y_ + 1.46, 3.0, 0.36, et_, size=15, bold=True, color=rgb(t["tit"]))
text(s, 7.0, 2.45, 5.8, 0.6, [[("Tabla 2", {"bold": True})], [("Fauna registrada en Punta Coles", {"italic": True})]], size=16, color=rgb(t["txt"]))
tabla(s, t, 7.0, 3.1, 5.8, [["Grupo", "Especies"], ["Mamíferos", "Lobo chusco, lobo fino, nutria marina (chungungo)"],
      ["Aves guaneras", "Guanay, piquero, pelícano peruano"], ["Otras aves", "Pingüino de Humboldt, gaviota peruana"],
      ["Visitantes", "Elefante marino, lobo fino de Juan Fernández"]], [1.75, 4.05], size=16, alto=0.6)
nota(s, t, 7.0, 6.2, 5.8, "Las aves guaneras producen el guano de isla. Elaboración propia con base en SERNANP (s. f.-b).", size=13)
nota(s, t, 0.55, 6.05, 6.2, "Fotos (especies; guanay y piquero en Islas Ballestas, pingüino en Chiloé): " + cr("lobos_ilo.jpg", "guanay.jpg", "piquero.jpg", "pinguino_humboldt.jpg"), size=12)
notes(s, "DECIR: Más de 5 000 lobos chuscos según SERNANP; además aves guaneras, pingüino de Humboldt y nutria marina. Las aves guaneras explican la historia del lugar: era una punta guanera antes de ser reserva. (Se retiró el dato de 3 700 lobos finos porque no se pudo verificar.)")

# 21. GUANERA – cómo llegó a ser reserva (pasos con flechas grandes)
s, t = nueva("guanera")
titulo(s, t, "Cómo Punta Coles llegó a ser reserva nacional", "Caso nacional · pasos y autorización")
proceso(s, t, 0.55, 3.15, 12.25, [("Antes", "Punta guanera", "Se protegía para extraer guano (PROABONOS, hoy AGRO RURAL)", "Agricultura"),
                                   ("2006", "Ley N.º 28793", "Ordena incorporar islas y puntas guaneras al SINANPE", "Congreso"),
                                   ("2006–09", "Expediente y consultas", "Se arma el expediente; opinan las entidades del sector", "Agricultura → MINAM"),
                                   ("2009", "D. S. N.º 024-2009-MINAM", "Nace la reserva nacional", "Consejo de Ministros"),
                                   ("Hoy", "Gestión", "Jefatura, guardaparques y Plan Maestro", "SERNANP")], et_size=32, desc_size=15)
text(s, 0.55, 5.95, 12.2, 0.6, [[("Quién autorizó: ", {"bold": True, "color": rgb(t["a1"])}), "el Congreso (la ley) y el Consejo de Ministros (el decreto supremo). ",
                                ("Quién propuso y evaluó: ", {"bold": True, "color": rgb(t["a1"])}), "el sector Ambiente (MINAM–SERNANP)."]], size=18, color=rgb(t["txt"]))
cita(s, t, "Ley N.º 28793 (2006), art. 1; D. S. N.º 024-2009-MINAM (2009); Ley N.º 26834 (1997), art. 7; D. S. N.º 038-2001-AG, art. 43 (consulta).", y=6.6, size=13)
notes(s, "DECIR: Paso a paso: 1) era una punta guanera, protegida para la extracción de guano; 2) en 2006 la Ley 28793 declaró de interés nacional proteger islas y puntas guaneras y ordenó incorporarlas al SINANPE (en 90 días, plazo que no se cumplió); 3) se preparó el expediente y opinaron las entidades del sector, entre ellas PROABONOS (aparece en los considerandos del decreto); el Reglamento (art. 43) exige consulta transparente con la población local; 4) el 31 de diciembre de 2009 el D. S. 024-2009-MINAM estableció la reserva (decreto aprobado en Consejo de Ministros, art. 7 de la Ley 26834); 5) desde entonces la administra el SERNANP. [SIN VERIFICAR el detalle de los talleres y consultas: no se pudo abrir el texto completo del decreto.]")

# 22. GUANERA – quién gestiona hoy (eje + radios)
s, t = nueva("guanera")
titulo(s, t, "Quién gestiona Punta Coles hoy", "Caso nacional · gestión")
rect(s, 4.9, 3.35, 3.5, 1.55, t["a1"])
text(s, 5.0, 3.42, 3.3, 1.4, [[("SERNANP", {"size": 28, "bold": True})], [("Jefatura de la RN Sistema de Islas, Islotes y Puntas Guaneras", {"size": 14})]], color=BLANCO, align=PP_ALIGN.CENTER)
rad = [(0.55, 2.4, "Plan Maestro 2026–2031", "La hoja de ruta de toda la reserva"),
       (9.0, 2.4, "Plan de Sitio Punta Coles", "Ordena el uso del sector (R. J. N.º 020-2014)"),
       (0.55, 4.75, "Pescadores artesanales de Ilo", "Primer acuerdo de conservación (2019)"),
       (9.0, 4.75, "Operadores turísticos", "Contratos para formalizar el turismo (2021)")]
for (x, y, a, b) in rad:
    rect(s, x, y, 3.8, 1.55, "#FFFFFF", line="#4A4F55")
    text(s, x + 0.15, y + 0.12, 3.5, 0.5, a, size=19, bold=True, color=rgb(t["tit"]))
    text(s, x + 0.15, y + 0.72, 3.5, 0.8, b, size=16, color=rgb(t["txt"]))
flecha(s, 4.38, 2.9, 0.55, 0.65, "#4A4F55"); flecha(s, 8.4, 2.9, 0.55, 0.65, "#4A4F55")
flecha(s, 4.38, 4.95, 0.55, 0.65, "#4A4F55"); flecha(s, 8.4, 4.95, 0.55, 0.65, "#4A4F55")
foto(s, "pelicanos_puerto_ilo.jpg", 4.9, 4.95, 3.5, 1.4, focus=(0.5, 0.5))
text(s, 4.9, 2.4, 3.5, 0.9, "PRODUCE fija reglas para el erizo dentro de la reserva (2023)", size=15, italic=True, color=rgb(t["sec"]), align=PP_ALIGN.CENTER)
cita(s, t, "R. P. E. N.º 102-2026-SERNANP/PE (Plan Maestro); R. J. N.º 020-2014-SERNANP-RNSIIPG; Actualidad Ambiental (2019); Andina (2021); R. M. N.º 254-2023-PRODUCE. Foto: " + CRED["pelicanos_puerto_ilo.jpg"] + ", puerto de Ilo.", y=6.42, size=12)
notes(s, "DECIR: El SERNANP gestiona con dos instrumentos (Plan Maestro de toda la reserva y Plan de Sitio de Punta Coles) y con acuerdos con quienes usan el lugar: los pescadores artesanales de Ilo (acuerdo de conservación de 2019) y cinco operadores turísticos de Moquegua (contratos de 2021). PRODUCE regula recursos como el erizo. [SIN VERIFICAR: número exacto de la resolución del Plan Maestro 2026–2031 y de la de PRODUCE; si existe comité de gestión con actores de Ilo.]")

# 23. REGIÓN – dos ACR en camino
s, t = nueva("region")
foto(s, "tara_tacahuay.jpg", 0, 0.96, 5.6, 6.54, focus=(0.5, 0.5))
titulo(s, t, "Moquegua tiene dos áreas regionales en camino", "Caso regional", x=5.95, w=7.0, size=32)
text(s, 5.95, 2.6, 7.0, 0.5, "Ninguna es todavía un ACR establecida.", size=20, italic=True, color=rgb(t["a2"]))
for i, (a, b, c) in enumerate([("ACR Lomas y Desierto Costero", "Más de 62 000 ha en Mariscal Nieto e Ilo; cinco sectores, uno se llama Osmore.", "Etapa I conforme por SERNANP (oct. 2026)"),
                               ("ACR Huaynaputina – Pasto Grande", "133 923,60 ha propuestas en la zona altoandina.", "Propuesta presentada por el Gobierno Regional (oct. 2025)")]):
    y = 3.15 + i * 1.7
    hline(s, 5.95, y - 0.1, 7.0, "#C9C6D6", 1)
    text(s, 5.95, y, 7.0, 0.45, a, size=22, bold=True, color=rgb(t["tit"]))
    text(s, 5.95, y + 0.45, 7.0, 0.75, b, size=18, color=rgb(t["txt"]))
    text(s, 5.95, y + 1.17, 7.0, 0.4, c, size=18, bold=True, color=rgb(t["a1"]))
cita(s, t, "(Conservación Amazónica [ACCA], 2026; Gobierno Regional de Moquegua, 2025)", x=5.95, y=6.55, w=7.0, size=14)
nota(s, t, 0.1, 7.12, 5.4, CRED["tara_tacahuay.jpg"] + ". Tara en las lomas de Tacahuay.", size=12)
notes(s, "DECIR: Las dos propuestas son del Gobierno Regional de Moquegua, con apoyo técnico de Conservación Amazónica (ACCA). Lomas y Desierto Costero ya pasó la primera etapa de evaluación del SERNANP (octubre de 2026). Huaynaputina–Pasto Grande se presentó en octubre de 2025.")

# 24. REGIÓN – cómo se crea un ACR (flechas grandes)
s, t = nueva("region")
titulo(s, t, "Crear un ACR toma cinco pasos y tres instituciones", "Caso regional · pasos y autorización")
proceso(s, t, 0.55, 3.15, 12.25, [("1", "Asistencia técnica", "Orienta a la región desde el inicio", "SERNANP"),
                                   ("2", "Expediente técnico", "Estudios, mapas y participación de la población", "Gob. Regional"),
                                   ("3", "Evaluación por etapas", "Revisa y da conformidad (R. P. E. 149-2025)", "SERNANP"),
                                   ("4", "Decreto supremo", "Aprobado en Consejo de Ministros", "MINAM refrenda"),
                                   ("5", "Gestión", "Plan maestro, jefe del ACR e inscripción", "Gob. Regional")], desc_size=15)
hline(s, 0.55, 5.9, 12.25, "#5B4B8A", 1.5)
text(s, 0.55, 5.98, 12.25, 0.5, [[("Moquegua hoy: ", {"bold": True, "color": rgb(t["a1"])}), "Lomas y Desierto Costero, en el paso 3 (Etapa I conforme) · Huaynaputina–Pasto Grande, en el paso 2–3"]], size=17, color=rgb(t["txt"]))
cita(s, t, "Ley N.º 26834 (1997), arts. 7 y 11; SERNANP (2025a), R. P. E. N.º 149-2025-SERNANP/PE.", y=6.6, size=13)
notes(s, "DECIR: Quién propone: el Gobierno Regional. Quién acompaña y evalúa: el SERNANP, con sus disposiciones complementarias (R. P. E. 149-2025-SERNANP, que reemplazó a la R. P. 200-2021-SERNANP). Quién aprueba: el Consejo de Ministros por decreto supremo, refrendado por el MINAM. Quién gestiona después: el Gobierno Regional, con plan maestro. [SIN VERIFICAR el contenido exacto de cada etapa de la R. P. E. 149-2025: no se pudo abrir el PDF.]")

# 25. LOCAL – olivos
s, t = nueva("local")
foto(s, "malecon_ilo.jpg", 6.9, 0.96, 6.433, 6.54, focus=(0.5, 0.5))
titulo(s, t, "Ilo protege sus olivos por ordenanza", "Caso local", w=6.1)
text(s, 0.55, 2.95, 6.1, 0.55, "Ordenanza Municipal N.º 638-2018-MPI", size=23, bold=True, color=rgb(t["a1"]))
for i, v in enumerate(["Declara de interés provincial la conservación de los olivos de Ilo y El Algarrobal",
                       "Promueve identificar especies que podrían ser «monumento natural» (criterios del SERFOR)",
                       "La aprobó el Concejo Municipal; se publicó el 23 de marzo de 2018"]):
    y = 3.6 + i * 0.95
    text(s, 0.55, y, 0.5, 0.6, "›", size=34, bold=True, color=rgb(t["a2"]))
    text(s, 1.0, y + 0.05, 5.7, 1.0, v, size=19, color=rgb(t["txt"]))
cita(s, t, "(Municipalidad Provincial de Ilo, 2018; Ley N.º 27972, 2003)", y=6.45, w=6.2, size=14)
nota(s, t, 7.0, 7.05, 6.3, CRED["malecon_ilo.jpg"] + ". Malecón de Ilo.", size=12)
notes(s, "DECIR: Pasos del caso local: la propuesta llega al Concejo Municipal, el Concejo aprueba la ordenanza y se publica (23 de marzo de 2018). Quién gestiona: la propia municipalidad (área de medio ambiente). Lo que logra: protección local de los olivos, no un ANP. [SIN VERIFICAR el texto completo de la ordenanza: solo se vio la ficha del SINIA.]")

# 26. LOCAL – qué puede y qué no
s, t = nueva("local")
titulo(s, t, "La municipalidad puede proteger, pero no crear un ANP", "Caso local · límites")
rect(s, 0.55, 2.45, 6.0, 4.05, "#FFFFFF", line=t["a1"]); rect(s, 6.8, 2.45, 6.0, 4.05, "#FFFFFF", line=t["a2"])
foto(s, "malecon_ilo.jpg", 0.55, 2.45, 6.0, 1.25, focus=(0.5, 0.6)); foto(s, "muni_ilo.jpg", 6.8, 2.45, 6.0, 1.25, focus=(0.5, 0.35))
rect(s, 0.55, 3.25, 2.3, 0.45, t["a1"]); rect(s, 6.8, 3.25, 2.3, 0.45, t["a2"])
text(s, 0.7, 3.28, 2.1, 0.4, "SÍ PUEDE", size=20, bold=True, color=BLANCO)
text(s, 6.95, 3.28, 2.1, 0.4, "NO PUEDE", size=20, bold=True, color=BLANCO)
text(s, 0.75, 3.85, 5.6, 2.6, [["• Dar ordenanzas de protección (olivos, áreas verdes)"], ["• Ordenar el uso del suelo en su territorio"],
                              ["• Pedir al Gobierno Regional que proponga un ACR"], ["• Cuidar los humedales de su ámbito (Ley N.º 32099)"]], size=18, color=rgb(t["txt"]), line=1.2)
text(s, 7.0, 3.85, 5.6, 2.6, [["• Crear un área natural protegida"], ["• Crear «áreas de conservación municipal» (ya no existen desde el D. S. 015-2007-AG)"],
                             ["• Recortar derechos ya otorgados con una ordenanza"]], size=18, color=rgb(t["txt"]), line=1.2)
cita(s, t, "Ley N.º 27972 (2003), art. 73; Tribunal Constitucional (2017), Exp. N.º 03932-2015-PA/TC; Ley N.º 32099 (2024).", y=6.6, size=13)
notes(s, "DECIR: El caso del TC: en 2017 el Tribunal Constitucional declaró inaplicable a Minera Yanacocha una ordenanza de la Municipalidad Provincial de San Pablo (Cajamarca) que había creado un área de conservación municipal. Conclusión: crear ANP es competencia nacional y regional, siguiendo la Ley 26834. Lo que sí hace la municipalidad: proteger con ordenanzas, ordenar el suelo y empujar una propuesta ante la región.")

# 27. HUMEDAL – amenazas (4 fotos)
s, t = nueva("humedal")
titulo(s, t, "El humedal del Osmore enfrenta cuatro amenazas", "Caso extra · lo que vimos")
for i, (im, n) in enumerate([("amenaza_pelicano.jpg", "Pelícano muerto y otro débil"), ("amenaza_perros.jpg", "Perros sueltos en el barraje"),
                             ("amenaza_cauce.jpg", "Cauce removido con maquinaria"), ("amenaza_residuos.jpg", "Residuos en la orilla")]):
    x = 0.55 + i * 3.1
    foto(s, im, x, 2.4, 2.95, 3.25)
    rect(s, x, 5.65, 2.95, 0.85, t["a1"])
    text(s, x + 0.12, 5.68, 0.5, 0.8, str(i + 1), size=34, bold=True, color=BLANCO)
    text(s, x + 0.6, 5.72, 2.3, 0.75, n, size=16, bold=True, color=BLANCO, anchor=MSO_ANCHOR.MIDDLE)
nota(s, t, 0.55, 6.6, 12.2, "Fotografías propias del grupo de monitoreo de aves: 1 a 3, 4 de diciembre de 2026; 4, octubre de 2026. Está fuera del SINANPE, en plena ciudad de Ilo.", size=13)
notes(s, "DECIR: Abrir el caso extra: un problema real de Ilo. Cuatro amenazas observadas por el grupo. La relación entre maquinaria y menos aves es una hipótesis, no algo demostrado.")

# 28. HUMEDAL – 377 aves
s, t = nueva("humedal")
titulo(s, t, "En octubre se contaron 377 aves de 17 taxones", "Caso extra · lo que hay")
foto(s, "osmore_laguna.jpg", 0.55, 2.35, 4.0, 2.6, focus=(0.5, 0.6))
text(s, 0.55, 5.05, 4.0, 1.5, [[("294", {"bold": True, "color": rgb(t["a1"])}), " aves en la mañana y ", ("83", {"bold": True, "color": rgb(t["a2"])}), " en la tarde."],
                              ["La diversidad (H′) bajó de ", ("1,94 a 1,41", {"bold": True}), "."]], size=18, color=rgb(t["txt"]))
cd = CategoryChartData(); cd.categories = ["Garza nívea", "Gallineta y gallareta", "Gaviota gris", "Pato colorado", "Gaviotas dominicana y de Belcher"]
cd.add_series("Mañana", (30, 43, 46, 70, 77)); cd.add_series("Tarde", (10, 27, 0, 1, 19))
gf = s.shapes.add_chart(XL_CHART_TYPE.BAR_CLUSTERED, Inches(4.7), Inches(2.3), Inches(8.1), Inches(4.25), cd); ch = gf.chart
ch.font.name = FONT; ch.font.size = Pt(15); ch.has_legend = True; ch.legend.position = XL_LEGEND_POSITION.TOP; ch.legend.include_in_layout = False
pl = ch.plots[0]; pl.gap_width = 40; pl.overlap = -5; pl.has_data_labels = True; pl.data_labels.font.size = Pt(14)
pl.series[0].format.fill.solid(); pl.series[0].format.fill.fore_color.rgb = rgb(t["a1"])
pl.series[1].format.fill.solid(); pl.series[1].format.fill.fore_color.rgb = rgb(t["a2"])
ch.value_axis.visible = False; ch.value_axis.has_major_gridlines = False
cita(s, t, "Nota. Número de aves por turno. Elaboración propia con datos de Pinto Sotomayor et al. (2026).", y=6.6, size=13)
notes(s, "DECIR: Método en una frase: conteo por zonas en la mañana y en la tarde. La diversidad bajó de 1,94 a 1,41 (t de Hutcheson = 4,82; p < 0,001). Es un estudio corto. [Verificar el valor 0 de gaviota gris en la tarde con el informe: en el gráfico original no aparecía barra.]")

# 29. HUMEDAL – pelícano
s, t = nueva("humedal")
foto(s, "pelicano_osmore.jpg", 0, 0.96, 6.6, 6.54, focus=(0.5, 0.5))
titulo(s, t, "El pelícano peruano, En Peligro, usa el humedal", "Caso extra · especies de interés", x=6.95, w=6.0, size=32)
tabla(s, t, 6.95, 2.75, 5.85, [["Especie", "Condición"], ["Pelícano peruano", "En Peligro en el Perú"], ["Zarapito trinador", "Migratorio boreal"],
      ["Vuelvepiedras", "Migratorio boreal"], ["Paloma doméstica", "Introducida"]], [2.7, 3.15], size=17, alto=0.55)
text(s, 6.95, 5.65, 5.9, 0.8, [[("Octubre: ", {"bold": True}), "un juvenil se alimentaba en el cauce."], [("Diciembre: ", {"bold": True, "color": rgb(t["a2"])}), "uno muerto y otro débil."]], size=18, color=rgb(t["txt"]))
cita(s, t, "(D. S. N.º 004-2014-MINAGRI, 2014; Pinto Sotomayor et al., 2026)", x=6.95, y=6.6, w=6.0, size=13)
nota(s, t, 0.1, 7.12, 6.4, "Fotografía propia del grupo de monitoreo de aves (4 de diciembre de 2026).", size=12)
notes(s, "DECIR: El pelícano peruano está En Peligro en el Perú (D. S. 004-2014-MINAGRI); para la UICN es Casi Amenazado. Un humedal con una especie amenazada merece protección aunque sea pequeño.")

# 30. HUMEDAL – normas
s, t = nueva("humedal")
foto(s, "laguna_ciudad.jpg", 8.4, 0.96, 4.933, 6.54, focus=(0.5, 0.5))
titulo(s, t, "El humedal no es un ANP, pero la ley lo protege", "Caso extra · normas aplicables", w=7.6)
tabla(s, t, 0.55, 2.6, 7.6, [["Norma", "Qué establece"], ["Ley N.º 28611", "Los humedales son ecosistemas frágiles"], ["Ley N.º 29763", "Conservación de la fauna silvestre"],
      ["D. S. N.º 004-2015-MINAM", "Estrategia Nacional de Humedales"], ["Ley N.º 32099 (2024)", "Protección de los humedales en todo el territorio"], ["D. S. N.º 002-2025-MINAM", "Reglamento de la Ley N.º 32099"]], [2.9, 4.7], size=17, alto=0.55)
nota(s, t, 0.55, 5.85, 7.6, "Ninguna de estas normas declara ANP al humedal del Osmore.", size=15)
cita(s, t, "(Ley N.º 28611, 2005; Ley N.º 32099, 2024; D. S. N.º 002-2025-MINAM, 2025)", y=6.6, w=7.6, size=13)
nota(s, t, 8.5, 7.05, 4.8, "Foto propia del grupo (4/12/2026).", size=12)
notes(s, "[SIN VERIFICAR si la Ley 32099 y el D. S. 002-2025-MINAM derogaron el D. S. 006-2021-MINAM.] DECIR: Pivote del caso: el humedal está protegido como ecosistema frágil, pero no tiene categoría de ANP ni un responsable de gestión definido.")

# 31. HUMEDAL – ruta propuesta (flechas grandes)
s, t = nueva("humedal")
titulo(s, t, "Tres pasos podrían llevar el humedal al SINANPE", "Caso extra · propuesta del grupo")
ruta = [("ruta1.jpg", "1  Inventario de humedales", "Se registra el sitio en el inventario nacional", "MINAM (Ley N.º 32099)"),
        ("ruta2.jpg", "2  Plan de gestión local", "Se ordena el uso: maquinaria, residuos, perros", "Municipalidad Provincial de Ilo"),
        ("ruta3.jpg", "3  Entrar a un ACR", "Sumarlo al sector Osmore del ACR Lomas y Desierto Costero", "Gobierno Regional → SERNANP → MINAM")]
for i, (im, a, b, q) in enumerate(ruta):
    x = 0.55 + i * 4.2
    foto(s, im, x, 2.4, 3.55, 2.2)
    text(s, x, 4.7, 3.6, 0.45, a, size=19, bold=True, color=rgb(t["tit"]))
    text(s, x, 5.15, 3.6, 0.6, b, size=16, color=rgb(t["txt"]))
    text(s, x, 5.8, 3.6, 0.6, q, size=15, bold=True, color=rgb(t["a2"]))
    if i < 2: flecha(s, x + 3.6, 3.05, 0.55, 0.9, "#3F6B5A")
nota(s, t, 0.55, 6.6, 12.2, "La ruta es una propuesta de este trabajo; el informe de monitoreo no la plantea. Fotografías propias del grupo (4/12/2026).", size=13)
notes(s, "DECIR: Es una propuesta nuestra. Paso 1: que el humedal figure en el inventario nacional. Paso 2: que la municipalidad lo ordene con un plan local. Paso 3 (la meta): que el Gobierno Regional lo incluya en el ACR que ya está en trámite, cuyo sector se llama justamente Osmore. [SIN VERIFICAR si el sector Osmore del ACR incluye la desembocadura: revisar el mapa del expediente.]")

# 32. MATRIZ – quién autoriza qué
s, t = nueva("inst")
titulo(s, t, "Quién propone, quién aprueba y quién gestiona", "Resumen de la Parte III")
tabla(s, t, 0.55, 2.4, 12.25, [["Nivel", "Quién propone", "Quién evalúa", "Quién aprueba (norma)", "Quién gestiona", "Caso"],
      ["Nacional", "Sector Ambiente (Congreso, si es por ley)", "SERNANP", "Consejo de Ministros (D. S.)", "SERNANP", "Punta Coles"],
      ["Regional", "Gobierno Regional", "SERNANP", "Consejo de Ministros (D. S.)", "Gobierno Regional", "Lomas y Pasto Grande"],
      ["Privado", "Dueño del predio", "SERNANP", "MINAM (R. M.)", "Dueño del predio", "Chaparrí"],
      ["Local", "Concejo Municipal", "—", "Concejo (ordenanza)", "Municipalidad", "Olivos de Ilo"],
      ["Humedal", "Municipalidad o región", "—", "Sin norma propia aún", "Sin responsable", "Osmore"]],
      [1.45, 2.55, 1.6, 2.55, 2.1, 2.0], size=16, alto=0.62)
cita(s, t, "Elaboración propia con base en la Ley N.º 26834 (1997), arts. 7, 11 y 12; R. P. E. N.º 149-2025-SERNANP; R. P. N.º 162-2021-SERNANP; Ley N.º 27972 (2003).", y=6.6, size=13)
notes(s, "DECIR: Esta tabla es el resumen para estudiar. Si el profesor pregunta 'quién autoriza', la respuesta está en la cuarta columna. Lo que no tiene fila completa (el humedal) es justamente el problema.")

# 33. CONCLUSIONES
s, t = nueva("inst")
foto(s, "garza_azul.jpg", 9.2, 0.96, 4.133, 6.54, focus=(0.5, 0.4))
titulo(s, t, "Conclusiones", w=8.3)
for i, c in enumerate(["El SINANPE protege 252 áreas en tres niveles: nacional, regional y privado",
                       "Las nacionales y regionales se crean por decreto supremo; las privadas por resolución ministerial",
                       "Punta Coles llegó a reserva por ley (2006) y decreto supremo (2009); la gestiona el SERNANP",
                       "Moquegua tiene dos ACR en trámite y ninguno establecido",
                       "Ilo protege olivos por ordenanza, pero no puede crear un ANP",
                       "El humedal del Osmore queda fuera, aunque lo usa un pelícano En Peligro"]):
    y = 2.05 + i * 0.75
    text(s, 0.55, y, 0.5, 0.6, str(i + 1), size=28, bold=True, color=rgb(t["a1"] if i == 5 else t["tit"]))
    text(s, 1.05, y + 0.05, 7.9, 0.7, c, size=20, color=rgb(t["txt"]))
nota(s, t, 9.3, 7.05, 4.0, "Garza azul en el Osmore. Foto propia del grupo.", size=12)
notes(s, "DECIR: Cerrar con la idea: la ley ya tiene el camino para proteger el Osmore; falta que alguien lo empiece (la región, con apoyo de la municipalidad).")

# VIDEO DE REPASO (≤ 30 s, estilo papel) – Daniel, 2026-12-14
VIDEO = os.path.join(AQUI, "..", "entregables", "Video_SINANPE_como_se_crea_un_area_v1.mp4")
if os.path.exists(VIDEO):
    s_, t = nueva("inst")
    titulo(s_, t, "Video de repaso: ¿cómo nace un área protegida?", "30 segundos para recordar")
    s_.shapes.add_movie(VIDEO, Inches(2.58), Inches(2.3), Inches(8.18), Inches(4.6), poster_frame_image=os.path.join(FOT, "video_poster.jpg"), mime_type="video/mp4")
    notes(s_, "Reproducir el video (29 s, sin audio). Mientras corre, señalar quién hace cada paso: ANP (Consejo de Ministros por decreto supremo), ACR (Gobierno Regional propone, SERNANP evalúa) y ACP (el dueño solicita, MINAM reconoce). Archivo: entregables/Video_SINANPE_como_se_crea_un_area_v1.mp4.")

# BALOTARIO (5 preguntas de examen) – Daniel, 2026-12-14
BAL = [("¿Qué es el SINANPE y qué institución es su ente rector?",
        "Es el sistema de ANP de administración nacional que el Estado protege por ley (Ley N.º 26834); las ACR y las ACP lo complementan. Su ente rector es el SERNANP, adscrito al MINAM (D. Leg. N.º 1013, 2008)."),
       ("¿Qué diferencia hay entre un ANP de uso directo y uno de uso indirecto? Dé un ejemplo de cada uno.",
        "En el indirecto no se extraen recursos (investigación, educación, turismo regulado): PN Huascarán. En el directo se aprovechan con plan de manejo: RN Paracas o la RN de Islas, Islotes y Puntas Guaneras (Ley N.º 26834, art. 21)."),
       ("¿Qué pasos se siguen para crear un ACR y quién interviene en cada uno?",
        "El Gobierno Regional propone y arma el expediente; el SERNANP asiste y evalúa por etapas (R. P. E. 149-2025); el Consejo de Ministros lo aprueba por decreto supremo con refrendo del MINAM; el Gobierno Regional lo administra."),
       ("¿Puede la Municipalidad Provincial de Ilo crear un ANP en el humedal del Osmore? Justifique.",
        "No: crear ANP es competencia nacional. Las áreas de conservación municipal se eliminaron (D. S. 015-2007-AG) y el TC lo confirmó (Exp. 03932-2015-PA/TC). Sí puede dar ordenanzas, un plan de gestión del humedal y pedir un ACR a la región."),
       ("¿Cómo llegó Punta Coles a formar parte de una reserva nacional y quién la gestiona hoy?",
        "La Ley N.º 28793 (2006) ordenó incorporar las puntas guaneras al SINANPE; el D. S. N.º 024-2009-MINAM creó la reserva (140 833 ha). La gestiona el SERNANP con su jefatura, Plan Maestro, Plan de Sitio y acuerdos con pescadores y operadores turísticos.")]
s_, t = nueva("inst")
foto(s_, "lobos_ilo.jpg", 10.1, 0.96, 3.233, 2.15, focus=(0.5, 0.4)); foto(s_, "tara_tacahuay.jpg", 10.1, 3.16, 3.233, 2.15)
foto(s_, "malecon_ilo.jpg", 10.1, 5.36, 3.233, 2.14)
titulo(s_, t, "Balotario: 5 preguntas para el examen", "Para estudiar", w=9.3)
for i, (q, _) in enumerate(BAL):
    y = 2.35 + i * 0.93
    text(s_, 0.55, y - 0.08, 0.9, 0.9, str(i + 1), size=44, bold=True, color=rgb(t["a1"]))
    text(s_, 1.45, y + 0.04, 8.35, 0.8, q, size=21, bold=True, color=rgb(t["tit"]), line=0.95)
    if i < 4: hline(s_, 0.55, y + 0.88, 9.25, "#C9CCC4", 1)
notes(s_, "DECIR: Dejar este balotario a la vista al final para que el salón repase. Las respuestas están en la diapositiva siguiente y en la guía de estudio.")
s_, t = nueva("inst")
titulo(s_, t, "Balotario: respuestas modelo", "Para estudiar")
for i, (q, r) in enumerate(BAL):
    col, fila = i % 2, i // 2
    x = 0.55 + col * 6.25 if i < 4 else 0.55; w = 5.95 if i < 4 else 12.2
    y = 2.2 + fila * 1.75
    text(s_, x, y - 0.05, 0.6, 0.7, str(i + 1), size=34, bold=True, color=rgb(t["a1"]))
    text(s_, x + 0.6, y, w - 0.6, 1.5, [[(q, {"bold": True, "color": rgb(t["tit"])})], [r]], size=14 if i < 4 else 15, color=rgb(t["txt"]), line=0.98)
    if i < 4 and col == 0: hline(s_, 0.55, y + 1.66, 12.2, "#C9CCC4", 1)
hline(s_, 0.55, 6.68, 12.2, t["a1"], 1.5)
text(s_, 0.55, 6.74, 12.2, 0.45, "Más preguntas con respuesta: guía de estudio y formulario «Diapositivas» → Estudiar el tema → Practicar", size=14, italic=True, color=rgb(t["sec"]))
notes(s_, "Respuestas modelo del balotario. Ampliación en la guía de estudio (sección Balotario).")

# 34-36. REFERENCIAS
refs = [
 "Andina. (2021, 13 de diciembre). Sernanp y operadores turísticos de Ilo promueven formalización de turismo en Punta Coles. https://andina.pe/agencia/noticia-sernanp-y-operadores-turisticos-ilo-promueven-formalizacion-turismo-punta-coles-873240.aspx",
 "Actualidad Ambiental. (2019). Moquegua: Pescadores artesanales y Sernanp suscriben acuerdo de conservación. https://www.actualidadambiental.pe/?p=54056",
 "Conservación Amazónica–ACCA. (2026, 14 de octubre). Moquegua avanza hacia la creación del Área de Conservación Regional Lomas y Desierto Costero. https://acca.org.pe/moquegua-avanza-hacia-la-creacion-del-area-de-conservacion-regional-lomas-y-desierto-costero/",
 "Constitución Política del Perú. (1993). Artículos 51, 68 y 109.",
 "Decreto Legislativo N.º 1013. (2008). Ley de Creación, Organización y Funciones del Ministerio del Ambiente.",
 "Decreto Supremo N.º 004-2014-MINAGRI. (2014). Actualización de la lista de especies amenazadas de fauna silvestre.",
 "Decreto Supremo N.º 004-2015-MINAM. (2015). Estrategia Nacional de Humedales.",
 "Decreto Supremo N.º 002-2025-MINAM. (2025). Reglamento de la Ley N.º 32099.",
 "Decreto Supremo N.º 006-2021-MINAM. (2021). Disposiciones generales para la gestión multisectorial y descentralizada de los humedales.",
 "Decreto Supremo N.º 015-2007-AG. (2007). Modifica el Reglamento de la Ley de Áreas Naturales Protegidas.",
 "Decreto Supremo N.º 016-2024-MINAM. (2024). Plan Director de las Áreas Naturales Protegidas.",
 "Decreto Supremo N.º 024-2009-MINAM. (2009). Establecen la Reserva Nacional Sistema de Islas, Islotes y Puntas Guaneras. https://faolex.fao.org/docs/pdf/per91793.pdf",
 "Decreto Supremo N.º 038-2001-AG. (2001). Reglamento de la Ley de Áreas Naturales Protegidas.",
 "Gobierno Regional de Moquegua. (2025, 17 de octubre). Presentación de propuesta para la creación del ACR Huaynaputina – Pasto Grande. https://sinia.minam.gob.pe/novedades/presentacion-propuesta-creacion-area-conservacion-regional",
 "Ley N.º 13694. (1961). [Creación del Parque Nacional de Cutervo].",
 "Ley N.º 26834. (1997). Ley de Áreas Naturales Protegidas.",
 "Ley N.º 27867. (2002). Ley Orgánica de Gobiernos Regionales.",
 "Ley N.º 27972. (2003). Ley Orgánica de Municipalidades.",
 "Ley N.º 28611. (2005). Ley General del Ambiente.",
 "Ley N.º 28793. (2006). Ley de Protección, Conservación y Repoblamiento de las Islas, Rocas y Puntas Guaneras del País.",
 "Ley N.º 29763. (2011). Ley Forestal y de Fauna Silvestre.",
 "Ley N.º 32099. (2024, 20 de julio). Ley para la protección, conservación y uso sostenible de los humedales.",
 "Municipalidad Provincial de Ilo. (2018, 23 de marzo). Ordenanza Municipal N.º 638-2018-MPI. https://sinia.minam.gob.pe/normas/ordenanza-municipal-que-promueve-identificacion-reconocimiento-especies",
 "Naciones Unidas. (1992). Convenio sobre la Diversidad Biológica.",
 "Pinto Sotomayor, D. P., Yañez Doroshenko, S. O., Ccama Choquegonza, Y. E., & Huaraya Mamani, C. E. (2026). Monitoreo de la riqueza, abundancia y diversidad de aves en la desembocadura del río Osmore, Ilo, Moquegua [Informe de curso]. Universidad Nacional de Moquegua.",
 "Resolución de Presidencia Ejecutiva N.º 149-2025-SERNANP/PE. (2025). Disposiciones complementarias para la evaluación de propuestas de creación de ACR (SERNANP, 2025a). https://cdn.www.gob.pe/uploads/document/file/9158354/7512123-disposiciones-complementarias-para-la-evaluacion-de-propuestas-de-creacion-de-acr.pdf",
 "Resolución de Presidencia Ejecutiva N.º 102-2026-SERNANP/PE. (2026, 13 de mayo). Plan Maestro 2026–2031 de la RN Sistema de Islas, Islotes y Puntas Guaneras.",
 "Resolución Ministerial N.º 254-2023-PRODUCE. (2023). Medidas de ordenamiento del recurso erizo en Punta Coles.",
 "Resolución Jefatural N.º 020-2014-SERNANP-RNSIIPG. (2014). Aprobación del Plan de Sitio de Punta Coles.",
 "Resolución Ministerial N.º 134-2001-AG. (2001, 19 de diciembre). Reconocimiento del Área de Conservación Privada Chaparrí.",
 "Resolución Presidencial N.º 162-2021-SERNANP. (2021). Disposiciones complementarias para el reconocimiento de las áreas de conservación privada.",
 "Servicio Nacional de Áreas Naturales Protegidas por el Estado. (s. f.-b). Reserva Nacional SIIPG – Punta Coles. https://visitaareasnaturales.sernanp.gob.pe/anps/reserva-nacional-siipg-punta-coles/",
 "Servicio Nacional de Áreas Naturales Protegidas por el Estado. (2025b). Listado de áreas naturales protegidas [al 6 de junio de 2025]. https://cdn.www.gob.pe/uploads/document/file/2622831/2560580-listado-anp-06-06-2025.pdf",
 "Tribunal Constitucional. (2017). Sentencia del Expediente N.º 03932-2015-PA/TC. https://www.tc.gob.pe/jurisprudencia/2017/03932-2015-AA.pdf",
]
fotos_refs = sorted(set(v for k, v in CRED.items() if "propia" not in v))
bloques = [refs[:11], refs[11:22], refs[22:]]
for k, bl in enumerate(bloques):
    s, t = nueva("inst")
    titulo(s, t, "Referencias" + ("" if k == 0 else " (cont.)"))
    text(s, 0.55, 1.95, 12.2, 5.1, [[r] for r in bl], size=13.5, color=rgb(t["txt"]), line=1.0)
    for p in s.shapes[-1].text_frame.paragraphs: p.space_after = Pt(5)
    notes(s, "Referencias en APA 7. Las marcadas [SIN VERIFICAR] en la guía no deben leerse como hecho.")
# Créditos de fotografías (Wikimedia Commons) en dos columnas
s, t = nueva("inst")
titulo(s, t, "Créditos de las fotografías")
tercio = (len(fotos_refs) + 2) // 3
for c_, grupo in enumerate([fotos_refs[:tercio], fotos_refs[tercio:2 * tercio], fotos_refs[2 * tercio:]]):
    text(s, 0.55 + c_ * 4.1, 1.9, 4.0, 3.0, [[r] for r in grupo], size=12.5, color=rgb(t["txt"]), line=1.0)
    for p in s.shapes[-1].text_frame.paragraphs: p.space_after = Pt(3)
for k_, im_ in enumerate(["manu.jpg", "vicunas.jpg", "lachay.jpg", "isla_guanera.jpg", "guanay_colonia.jpg", "pelicanos_puerto_ilo.jpg", "tara_tacahuay.jpg", "malecon_ilo.jpg"]):
    foto(s, im_, 0.55 + k_ * 1.54, 4.45, 1.46, 2.3, focus=(0.5, 0.5))
cita(s, t, "Todas de Wikimedia Commons, con la licencia indicada. Las fotos del humedal del Osmore son propias del grupo de monitoreo de aves (2026). Mapas: elaboración propia (SERNANP, INEI, Natural Earth).", y=6.9, w=12.2, size=12)
notes(s, "Créditos de las fotos usadas en el deck (archivo CREDITOS.json en material-de-apoyo/fotos-deck).")

prs.save(OUT); print("OK", OUT, len(prs.slides), "diapositivas")
