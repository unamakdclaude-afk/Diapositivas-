"""Piezas del «cuaderno de campo»: hojas, cinta, papelitos, separadores por turno. Lo usa deck_*.py"""
import os, sys, json
A1 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A1 + '/../../../../plantillas/generador-pptx')
from cine import *
MAT = A1 + '/../../material-de-apoyo/'; F = MAT + 'fotos-informe/'; REC = MAT + 'recortes-aves/'; LET = 'Kalam'
NE, BL, TI, GR = '1B2126', 'FFFFFF', '17386B', '5B6670'          # tinta negra, blanco, lapicero azul, lápiz
CT = ['F26A1B', '12964A', '1C6DD0', 'E0287A', '7440D6', '0B8E93']; FE = ['12 y 13 oct', '27 oct', '4 dic', '21 dic', '25 dic, mañana', '25 dic, tarde']; FC = ['12-13\noct', '27\noct', '4\ndic', '21\ndic', '25 dic\nmañana', '25 dic\ntarde']
AM, RS, CE, VC = 'FFE45C', 'FFB3CF', 'A9DDF7', 'BDEBB0'          # resaltadores y papelitos
INTEG = os.environ.get('INTEGRANTES', 'Integrantes').split('|'); TXT = json.load(open(A1 + '/notas_orador.json')) if os.path.exists(A1 + '/notas_orador.json') else {}
d = Cine(titulo=NE); K = [0]; SOM = '<a:effectLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:outerShdw blurRad="63500" dist="31750" dir="3000000" algn="tl" rotWithShape="0"><a:srgbClr val="000000"><a:alpha val="35000"/></a:srgbClr></a:outerShdw></a:effectLst>'
def nit(n, ancho=1500):
    o = os.path.join(TMP, f'v6_{n}_{ancho}.jpg')
    if not os.path.exists(o):
        im = Image.open(F + n + '.jpg').convert('RGB'); k = min(ancho / im.width, 2.6)
        if k > 1: im = im.resize((round(im.width * k), round(im.height * k)), 3).filter(ImageFilter.UnsharpMask(1.5 * k ** .5, 65, 2))
        im.save(o, quality=84)
    return o
def nueva(hoja, corte=('funde', .7), color=None):
    s = d.nueva(); d.s._element.set('showMasterSp', '0'); d.corte(*corte); K[0] += 1
    d.fondo(color or {'negra': '171B20'}.get(hoja, 'FFFFFF'))
    if hoja: q = d.s.shapes.add_picture(MAT + f'hojas/{hoja}.png', 0, 0, I(13.333), I(7.5)); q.name = 'Hoja'
    d.s.notes_slide.notes_text_frame.text = TXT.get(str(K[0]), ''); return K[0]
def logos():
    n = len(d.s.shapes); d.stickers(11.15, .28, .86)
    for i, sh in enumerate(list(d.s.shapes)[n:]): d.nombre(sh, 'logo' + 'UA'[i])
def n(x, y, w, t, tam=24, c=NE, rot=0, al='l', b=False, inter=.84, baja=True): return d.nota(x, y + (min(.095, tam * .0042) if baja else 0), w, t, tam, c, rot, al, fuente=LET, negrita=b, inter=inter)
def tit(t, x=.95, y=.3, tam=42, c=NE, w=10, rot=-.8, res=None):
    """Título con resaltador: res = (desde, ancho, color[, renglón])."""
    t = [t] if isinstance(t, str) else t
    if res: r = res[3] if len(res) > 3 else 0; yy = y + .47 + r * tam * .0186; d.plumon([(x + res[0], yy + .03), (x + res[0] + res[1] * .5, yy - .01), (x + res[0] + res[1], yy - .04)], res[2], .4, 3)
    return n(x, y, w, t, tam, c, rot, b=True, baja=False)
def cinta(x, y, w=1.1, rot=-4, c='F7D25C', h=.3):
    q = d.s.shapes.add_shape(SH.RECTANGLE, I(x), I(y), I(w), I(h)); q.fill.solid(); q.fill.fore_color.rgb = rgb(c); q.line.fill.background(); d.limpia(q); q.rotation = rot; q.name = 'Cinta'
    etree.SubElement(q._element.spPr.find(qn('a:solidFill')).find(qn('a:srgbClr')), qn('a:alpha')).set('val', '78000'); return q
def foto(f, x, y, w, h, rot=0, cx=.5, cy=.5, alt='', ci='F7D25C', v=None, borde=.09, lado='c'):
    p = d.pegada(nit(f), x, y, w, h, rot, borde, cx, cy, alt=alt or f)
    if v: d.viaja(p, v)
    if ci:
        for l in lado: cinta({'c': x + w / 2 - .55, 'i': x - .3, 'd': x + w - .8}[l], y - .14, 1.1, {'c': -3, 'i': -32, 'd': 30}[l] + rot, ci)
    return p
def papel(x, y, w, h, c=BL, rot=0):
    q = d.s.shapes.add_shape(SH.RECTANGLE, I(x), I(y), I(w), I(h)); q.fill.solid(); q.fill.fore_color.rgb = rgb(c); q.line.fill.background(); d.limpia(q); q.rotation = rot; q._element.spPr.append(etree.fromstring(SOM)); return q
def caja(x, y, w, h, c):
    q = d.s.shapes.add_shape(SH.RECTANGLE, I(x), I(y), I(w), I(h)); q.fill.solid(); q.fill.fore_color.rgb = rgb(c); q.line.fill.background(); d.limpia(q); return q
def pic(o, x, y, w, h, al='c', rot=0):
    W, H = Image.open(o).size; k = min(w / W, h / H); a, b = W * k, H * k; q = d.s.shapes.add_picture(o, I(x + (w - a) / 2), I(y + h - b), I(a), I(b)); q.rotation = rot; return q
def ave(f, x, y, w, h, rot=0): return pic(REC + f + '.png', x, y, w, h, rot=rot)
def tabs(k):
    """Separadores de color: uno por turno. El del turno actual sobresale (y crece solo al pasar de lámina)."""
    for i in range(6):
        w = 1.0 if i == k else .62; y = 1.42 + i * .97; q = d.nombre(caja(13.333 - w, y, w, .9, CT[i]), f'sep{i}'); t = d.nombre(n(13.333 - w, y + (.12 if i != k or i > 3 else .1), w, FC[i].split('\n') if i != 0 else ['12-13', 'oct'], (11 if i > 3 else 14) if i != k else (16 if i > 3 else 20), BL, al='c', b=True), f'sept{i}')
def fuente(t, x=.95, c=GR, y=7.06, w=11.6, tam=14): return d.texto(x, y, w, .3, t, tam, c)
def ficha(k, x, y, hora, zonas, total, rot=-1.5, w=3.75):
    """Etiqueta del turno: fecha, hora, zonas y total."""
    m = d.marca(); papel(x, y, w, 2.06); caja(x, y, w, .58, CT[k]); n(x + .15, y + .02, w - .2, FE[k], 25, BL, b=True); n(x + .15, y + .62, w - .25, [hora, zonas], 21, NE); n(x + .15, y + 1.38, w - .2, total, 31, CT[k], b=True); g = d.grupo(m, 'Ficha'); g.rotation = rot; return g
