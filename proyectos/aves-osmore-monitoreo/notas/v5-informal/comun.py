import os, sys, json, hashlib, tempfile
A1 = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, A1 + '/../../../../plantillas/generador-pptx')
from cine import *
MAT = A1 + '/../../material-de-apoyo/'; F = MAT + 'fotos-informe/'; CINE = MAT + 'cine/'; REC = MAT + 'recortes-aves/'; f = lambda n: F + n + '.jpg'
AM, NA, VE, AZ, RO, NE, BL, TE, AZ2 = 'FFE600', 'FF7A00', '12A150', '1C6DD0', 'F0287F', '111111', 'FFFFFF', '0F8F8C', '59C8FF'
INTEG = os.environ.get('INTEGRANTES', 'Integrantes').split('|')
MON = [('cuad_oct', .62, .5, NA, '12 y 13 de octubre', '12 y 13 oct'), ('garzas_cuadricula_oct', .45, .5, VE, '27 de octubre', '27 oct'), ('dic4_franklin_vuelo', .3, .5, AZ, '4 de diciembre', '4 dic'), ('cuad_dic', .4, .5, RO, '21 de diciembre', '21 dic')]
TXT = json.load(open(A1 + '/notas_orador.json')); d = Cine(titulo=NE)
def nit(n, ancho=1800):
    """Las fotos salen del PDF y son chicas: se amplían con Lanczos y un poco de nitidez para que PowerPoint no las muestre pixeladas."""
    o = os.path.join(TMP, f'nit_{n}_{ancho}_q82.jpg')
    if not os.path.exists(o):
        im = Image.open(f(n)).convert('RGB'); k = ancho / im.width
        if k > 1: im = im.resize((ancho, round(im.height * k)), 3).filter(ImageFilter.UnsharpMask(1.6 * k ** .5, 70, 2))
        im.save(o, quality=82)
    return o
_nueva = d.nueva
def nueva_():
    s = _nueva(); s._element.set('showMasterSp', '0'); return s     # logos como sticker en todas, siempre en el mismo sitio
d.nueva = nueva_
def logos(x=11.15, y=.3, h=.86):
    n = len(d.s.shapes); d.stickers(x, y, h)
    for i, sh in enumerate(list(d.s.shapes)[n:]): d.nombre(sh, 'logo' + 'UA'[i])
def mon(i, x, y, w, h, cx=None, cy=None): n, a, b, c, t, _ = MON[i]; return d.viaja(d.enc(nit(n), x, y, w, h, a if cx is None else cx, b if cy is None else cy, t), f'mon{i + 1}')
def fuente(x, t, c='444444', tam=14, y=7.08, w=11.6): return d.texto(x, y, w, .3, t, tam, c)
def N(k): d.s.notes_slide.notes_text_frame.text = TXT.get(str(k), '')
def punto(x, y, r_, c):
    q = d.s.shapes.add_shape(SH.OVAL, I(x - r_), I(y - r_), I(2 * r_), I(2 * r_)); q.fill.solid(); q.fill.fore_color.rgb = rgb(c); q.line.fill.background(); d.limpia(q); return q
def camino(k):
    """Las tres partes como una ruta dibujada; la actual, encerrada."""
    y = 6.05; X_ = (1.6, 5.6, 9.9); T_ = ('el lugar', 'lo que vimos', 'qué hacemos')
    with d.paso('barre>', .8): d.plumon([(.9, y + .1), (2.6, y - .08), (4.4, y + .1), (6.6, y - .05), (8.6, y + .1), (11.6, y - .02)], BL, .055, 5)
    with d.paso('zoom', .3, con=.3):
        for i, x in enumerate(X_): punto(x, y, .17 if i + 1 == k else .12, AM if i + 1 == k else BL)
    with d.paso('funde', .4, con=.2):
        for i, x in enumerate(X_): d.nota(x - 1.5, y + .28, 3, T_[i], 32 if i + 1 == k else 27, AM if i + 1 == k else BL, al='c')
def casilleros(k, color=BL, y=6.42, x0=7.25, marco=None):
    """Tira con los otros tres monitoreos: al pasar de lámina, la foto actual vuelve a su sitio y la siguiente crece."""
    for i in range(4):
        x = x0 + i * 1.5; w, h = 1.36, .9
        if i == k: q = d.plumon([(x + .02, y + .03), (x + w, y), (x + w - .02, y + h), (x, y + h - .02), (x + .02, y - .02)], marco or MON[i][3], .06, i + 2, curva=False)
        else: mon(i, x, y, w, h)
        d.nombre(d.nota(x - .1, y - .36 if i != k else y + .24, w + .2, MON[i][5], 20 if i != k else 24, color if i != k else marco or MON[i][3], al='c'), f'fecha{i + 1}')
def ave(n, x, y, w, h, flip=False):
    """Ave recortada de las fotos, encajada en la caja y apoyada abajo."""
    o = REC + n + '.png'; W, H = Image.open(o).size; k = min(w / W, h / H); a, b = W * k, H * k
    return d.s.shapes.add_picture(o, I(x + (w - a) / 2), I(y + h - b), I(a), I(b))
D = 'Foto del rayador: B. Dupont (Brasil), CC BY-SA 2.0'
def papel(x, y, w, h, rot=0, c=BL):
    q = d.s.shapes.add_shape(SH.RECTANGLE, I(x), I(y), I(w), I(h)); q.fill.solid(); q.fill.fore_color.rgb = rgb(c); q.line.fill.background(); d.limpia(q); q.rotation = rot
    q._element.spPr.append(etree.fromstring('<a:effectLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:outerShdw blurRad="76200" dist="38100" dir="3000000" algn="tl" rotWithShape="0"><a:srgbClr val="000000"><a:alpha val="45000"/></a:srgbClr></a:outerShdw></a:effectLst>')); return q
