import os, json, math
A = "proyectos/aves-osmore-monitoreo/notas/v2-chicha"; P = "proyectos/aves-osmore-monitoreo"; REPO = "/home/user/Diapositivas-"
from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.util import Inches as I, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE
from pptx.oxml.ns import qn
SAL = sys.argv[1]; VID, POS = (sys.argv[2:4] + [None, None])[:2]
F_, AV, MA = [f"{P}/material-de-apoyo/{d}" for d in ("fotos-informe", "recortes-aves", "mapas")]; TMP = os.environ.get("TMP_RECORTES", "/tmp/chicha"); os.makedirs(TMP, exist_ok=True)
K, Y, F, L, T, B = "0B0B0D", "FFE500", "FF2D92", "B4FF1F", "19E3CB", "FFFFFF"; SH, BA = "Shrikhand", "Barlow"
W, H = 13.333, 7.5; prs = Presentation(); prs.slide_width, prs.slide_height = I(W), I(H)
NOT = json.load(open(f"{A}/notas_orador.json", encoding="utf-8")); REFS = open(f"{A}/referencias.txt", encoding="utf-8").read().strip().split("\n")
c = RGBColor.from_string
def nueva(bg=K):
    s = prs.slides.add_slide(prs.slide_layouts[6]); s.background.fill.solid(); s.background.fill.fore_color.rgb = c(bg); s.notes_slide.notes_text_frame.text = ""; return s
def liso(h, col):
    h.fill.solid(); h.fill.fore_color.rgb = c(col); h.line.fill.background()
    st = h._element.find(qn("p:style")); 
    if st is not None: h._element.remove(st)
    return h
def rect(s, x, y, w, h, col): return liso(s.shapes.add_shape(1, I(x), I(y), I(w), I(h)), col)
def poli(s, pts, col):
    b = s.shapes.build_freeform(int(pts[0][0] * 1e4), int(pts[0][1] * 1e4), scale=91.44); b.add_line_segments([(int(x * 1e4), int(y * 1e4)) for x, y in pts[1:]], close=True); return liso(b.convert_to_shape(), col)
def tx(s, x, y, w, t, z, col=B, f=BA, al="l", sh=None, ls=None, rot=0):
    """Texto; t = línea, lista de líneas o de tramos (texto, color[, tamaño, fuente]). sh = color de la sombra dura de afiche."""
    if sh: d = z * .00065 * 1.0; tx(s, x + d, y + d, w, [k if isinstance(k, str) else [(r[0], sh) + tuple(r[2:]) for r in k] for k in (t if isinstance(t, list) else [t])], z, sh, f, al, None, ls, rot)
    q = s.shapes.add_textbox(I(x), I(y), I(w), I(.1)); q.rotation = rot; tf = q.text_frame; tf.word_wrap = True; tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    L_ = t if isinstance(t, list) else [t]; n = 0
    for i, k in enumerate(L_):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph(); p.alignment = dict(l=PP_ALIGN.LEFT, c=PP_ALIGN.CENTER, r=PP_ALIGN.RIGHT)[al]; p.line_spacing = ls or (.86 if f == SH else 1.0)
        for r in ([(k, col)] if isinstance(k, str) else k):
            e = p.add_run(); e.text = r[0]; e.font.size = Pt(r[2] if len(r) > 2 else z); e.font.color.rgb = c(r[1]); fo = r[3] if len(r) > 3 else f; e.font.name = fo; e.font.bold = fo == BA
    q.height = I(len(L_) * z / 72 * 1.25); return q
def im(s, n, x, y, w, rot=0, flip=False, h=None):
    p = n if "/" in n else f"{AV}/{n}.png"
    if flip:
        q = f"{TMP}/flip_{os.path.basename(p)}"; Image.open(p).transpose(Image.FLIP_LEFT_RIGHT).save(q); p = q
    g = s.shapes.add_picture(p, I(x), I(y), I(w), I(h) if h else None); g.rotation = rot; return g
def cabe(s, n, cx, base, w, h, flip=False):
    a, b = Image.open(f"{AV}/{n}.png").size; e = min(w / a, h / b); return im(s, n, cx - a * e / 2, base - b * e, a * e, flip=flip)
def recorte(n, w, h, fx=.5, fy=.5, id_=""):
    i = Image.open(f"{F_}/{n}.jpg").convert("RGB"); a, b = i.size; r = w / h; cw, ch = (a, a / r) if a / b < r else (b * r, b); x0, y0 = (a - cw) * fx, (b - ch) * fy
    i = i.crop((int(x0), int(y0), int(x0 + cw), int(y0 + ch))); e = max(1, w * 150 / i.width); i = i.resize((int(i.width * e), int(i.height * e)), 3); p = f"{TMP}/{n}{id_}.jpg"; i.save(p, quality=90); return p
def foto(s, n, x, y, w, h, fx=.5, fy=.5, rot=0, borde=0, id_=""):
    if borde: r = rect(s, x - borde, y - borde, w + 2 * borde, h + 2 * borde, B); r.rotation = rot
    return im(s, recorte(n, w, h, fx, fy, id_), x, y, w, rot)
def logo(s): im(s, "_placa", 11.55, .17, 1.6)
def cred(s, t, col="B9B9C2", x=.6, y=7.12, w=12.1, al="l"): tx(s, x, y, w, t, 12, col, al=al)
def rayos(n, cols, cx, cy, f=36):
    z = 1600, 900; g = Image.new("RGB", (z[0] * 2, z[1] * 2), "#" + K); d = ImageDraw.Draw(g); a, b = cx / W * z[0] * 2, cy / H * z[1] * 2
    for i in range(f):
        v = [2 * math.pi * (i + k) / f for k in (0, 1)]; d.polygon([(a, b)] + [(a + 5000 * math.cos(q), b + 5000 * math.sin(q)) for q in v], fill="#" + cols[i % len(cols)])
    p = f"{TMP}/{n}.png"; g.resize(z, 1).save(p); return p

