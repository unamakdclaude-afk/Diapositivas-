"""Piezas del cómic: viñetas inclinadas, globos, estallidos, cajas de narrador. Lo usa deck_comic.py"""
import os, sys, json, math, hashlib
A1 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A1 + '/../../../../plantillas/generador-pptx')
from cine import *
from PIL import ImageFont, ImageEnhance
MAT = A1 + '/../../material-de-apoyo/'; F = MAT + 'fotos-informe/'; REC = MAT + 'recortes-aves/'; TIT_, LET = 'Bangers', 'Balsamiq Sans'; FU = A1 + '/../../../../plantillas/generador-pptx/fuentes/Bangers-Regular.ttf'
# Bangers y Balsamiq Sans existen en Canva con el mismo nombre; con Comic Neue el texto se desfasaba allí
NE, BL, TI, GR = '111318', 'FFFFFF', '1B2A6B', '3C434C'
CT = ['F26A1B', '12964A', '1C6DD0', 'E0287A', '7440D6', '0B8E93']; FE = ['12 y 13 oct', '27 oct', '4 dic', '21 dic', '25 dic, mañana', '25 dic, tarde']
AM, RS, CE, VC = 'FFE34F', 'FFB3CF', 'A9E2F7', 'BDEBB0'; ROJO = 'E3262E'
INTEG = os.environ.get('INTEGRANTES', 'Integrantes').split('|'); TXT = json.load(open(A1 + '/notas_orador.json')) if os.path.exists(A1 + '/notas_orador.json') else {}
d = Cine(titulo=NE); K = [0]; SEIS = ['12-13 oct', '27 oct', '4 dic', '21 dic', '25 dic m.', '25 dic t.']
SOM = '<a:effectLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:outerShdw blurRad="0" dist="57150" dir="2700000" algn="tl" rotWithShape="0"><a:srgbClr val="111318"/></a:outerShdw></a:effectLst>'
def _im(n):
    im = Image.open(F + n + '.jpg').convert('RGB'); k = min(1500 / im.width, 2.6)
    if k > 1: im = im.resize((round(im.width * k), round(im.height * k)), 3).filter(ImageFilter.UnsharpMask(1.6 * k ** .5, 80, 2))
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.35)).enhance(1.06)
def nit(n, ancho=1500):
    o = os.path.join(TMP, f'v7_{n}.jpg')
    if not os.path.exists(o): _im(n).save(o, quality=84)
    return o
def nueva(hoja, corte=('funde', .7), color=None):
    d.nueva(); d.s._element.set('showMasterSp', '0'); d.corte(*corte); K[0] += 1; d.fondo({'negra': '23215E'}.get(hoja, 'FFFFFF') if hoja else (color or '111318'))
    if hoja: q = d.s.shapes.add_picture(MAT + f'hojas/comic/{hoja}.png', 0, 0, I(13.333), I(7.5)); q.name = 'Fondo'
    d.s.notes_slide.notes_text_frame.text = TXT.get(str(K[0]), ''); return K[0]
def logos():
    n_ = len(d.s.shapes); d.stickers(11.15, .2, .86, (0, 0))
    for i, sh in enumerate(list(d.s.shapes)[n_:]): d.nombre(sh, 'logo' + 'UA'[i])
def n(x, y, w, t, tam=24, c=NE, rot=0, al='l', b=False, inter=.9, baja=True):
    """b=True: letra de título (Bangers). Lo demás, Comic Neue en negrita."""
    if b: return d.nota(x, y + .03, w, t, tam * 1.06, c, rot, al, fuente=TIT_, negrita=False, inter=.95)
    return d.nota(x, y + .02, w, t, tam * .93, c, rot, al, fuente=LET, negrita=True, inter=inter)
def ancho(t, tam): return ImageFont.truetype(FU, 200).getlength(t) / 200 * tam / 72
def linea(q, c=NE, g=2.5):
    q.line.color.rgb = rgb(c); q.line.width = Pt(g); return q
def rect(x, y, w, h, c, g=2.5, som=False):
    q = d.s.shapes.add_shape(SH.RECTANGLE, I(x), I(y), I(w), I(h)); q.fill.solid(); q.fill.fore_color.rgb = rgb(c); linea(q, NE, g) if g else q.line.fill.background(); d.limpia(q)
    if som: q._element.spPr.append(etree.fromstring(SOM))
    return q
def tit(num, t, tam=34):
    """Título del índice del informe: número en rojo y nombre en caja amarilla."""
    m = d.marca(); a = ancho(num, tam) + .4; b = ancho(t, tam) + .45; x, y, h = .45, .28, .74; rect(x, y, a, h, ROJO, 3, True); rect(x + a, y, b, h, AM, 3, True); n(x, y + .03, a, num, tam / 1.06, BL, al='c', b=True); n(x + a + .2, y + .03, b, t, tam / 1.06, NE, b=True); d.grupo(m, 'Título')
def cinta(*a, **k): return None
def foto(f, x, y, w, h, rot=0, cx=.5, cy=.5, alt='', ci=None, v=None, borde=0, lado='c'):
    p = d.enc(nit(f), x, y, w, h, cx, cy, alt or f); linea(p, NE, 4); p.rotation = rot; p._element.spPr.append(etree.fromstring(SOM)); return d.nombre(p, v) if v else p
def _peg(ruta, x, y, w, h, rot=0, borde=.1, cx=.5, cy=.5, color='FFFFFF', alt=''): p = d.enc(ruta, x, y, w, h, cx, cy, alt); linea(p, NE, 4); p.rotation = rot; return p
d.pegada = _peg; d.viaja = d.nombre
def papel(x, y, w, h, c=BL, rot=0): q = rect(x, y, w, h, c, 2.75, True); q.rotation = rot; return q
def caja(x, y, w, h, c, g=1.5): return rect(x, y, w, h, c, g)
def libre(pts, c=BL, g=3.5):
    q = d.poli(pts, c); linea(q, NE, g); return q
def panel(f, pts, cx=.5, cy=.5, alt=''):
    """Viñeta de cualquier forma con la foto adentro."""
    X, Y = [p[0] for p in pts], [p[1] for p in pts]; w, h = max(X) - min(X), max(Y) - min(Y); im = Image.open(nit(f)); W, H = im.size; r = w / h
    a, b = (H * r, H) if W / H > r else (W, W / r); l, t = (W - a) * cx, (H - b) * cy; im = im.crop((int(l), int(t), int(l + a), int(t + b))); o = os.path.join(TMP, 'pan_' + hashlib.md5(f'{f}{pts}{cx}{cy}'.encode()).hexdigest()[:10] + '.jpg'); im.save(o, quality=85)
    q = libre(pts, BL, 5); _, rid = d.s.part.get_or_add_image_part(o); sp = q._element.spPr; so = sp.find(qn('a:solidFill')); q._element.nvSpPr.cNvPr.set('descr', alt or f)
    so.addprevious(etree.fromstring(f'<a:blipFill xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" rotWithShape="1"><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></a:blipFill>')); sp.remove(so); return q
def globo(x, y, w, h, t, a, tam=22, c=BL, b=False, col=NE):
    """Globo de diálogo; a = punta."""
    cx, cy = x + w / 2, y + h / 2; an = math.atan2((a[1] - cy) / h, (a[0] - cx) / w); P_ = []
    for k in range(61):
        z = an + .2 + (2 * math.pi - .4) * k / 60; e = 2.6; co, si = math.cos(z), math.sin(z); P_.append((cx + w / 2 * abs(co) ** (2 / e) * (1 if co > 0 else -1), cy + h / 2 * abs(si) ** (2 / e) * (1 if si > 0 else -1)))
    m = d.marca(); libre(P_ + [a], c); L = [t] if isinstance(t, str) else t; alto = len(L) * tam * 1.12 / 72; n(x + .08, cy - alto / 2 - .05, w - .16, L, tam, col, al='c', b=b); return d.grupo(m, 'Globo')
def estalla(x, y, w, h, t, c=ROJO, tam=28, col=BL, rot=-6, pu=13):
    r = random.Random(len(str(t)) + int(x * 10)); cx, cy = x + w / 2, y + h / 2; P_ = []
    for k in range(pu * 2): z = math.pi * k / pu; q = (1 if k % 2 == 0 else .76) * (1 + r.uniform(-.05, .05)); P_.append((cx + w / 2 * q * math.cos(z), cy + h / 2 * q * math.sin(z)))
    m = d.marca(); libre(P_, c, 3.5); L = [t] if isinstance(t, str) else t; alto = len(L) * tam * 1.25 / 72; n(x, cy - alto / 2, w, L, tam, col, al='c', b=True); g = d.grupo(m, 'Estallido'); g.rotation = rot; return g
def narra(x, y, w, t, c=AM, tam=20, al='l'): L = [t] if isinstance(t, str) else t; m = d.marca(); rect(x, y, w, len(L) * tam * 1.2 / 72 + .2, c, 2.75, True); n(x + .14, y + .06, w - .2, L, tam, NE, al=al); return d.grupo(m, 'Narrador')
def pic(o, x, y, w, h, al='c', rot=0):
    W, H = Image.open(o).size; k = min(w / W, h / H); a, b = W * k, H * k; q = d.s.shapes.add_picture(o, I(x + (w - a) / 2), I(y + h - b), I(a), I(b)); q.rotation = rot; return q
def ave(f, x, y, w, h, rot=0): return pic(REC + f + '.png', x, y, w, h, rot=rot)
def fuente(t, x=.5, c=GR, y=7.1, w=12.2, tam=14): return d.texto(x, y, w, .3, t, tam, c)
