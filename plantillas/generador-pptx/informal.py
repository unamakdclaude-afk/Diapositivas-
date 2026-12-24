"""Piezas para diapositivas informales en PPTX: trazos de plumón (formas editables), notas a mano, fotos pegadas y logos como sticker.
Ejemplo completo: proyectos/aves-osmore-monitoreo/notas/v5-informal/muestra_informal.py. Letra: fuentes/CaveatBrush-Regular.ttf (instalarla).
Métodos: ovalo, flechita, subraya, garabato (relleno en zigzag), plumon (trazo libre), nota, pegada, enc (foto encuadrada), stickers; trama() vuelve nítida una foto chica."""
import math, random, os
import numpy as np
from PIL import Image, ImageFilter, ImageOps
from plantilla import *
from pptx.util import Emu
MANO = 'Caveat Brush'
A0 = os.path.dirname(os.path.abspath(__file__)); TMP = os.path.join(__import__('tempfile').gettempdir(), 'informal_img'); os.makedirs(TMP, exist_ok=True)

def _curva(pts, n=14):
    """Catmull-Rom por los puntos dados."""
    P = [pts[0]] + list(pts) + [pts[-1]]; out = []
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = map(np.array, P[i - 1:i + 3])
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (-p0 + 3 * p1 - 3 * p2 + p3) * t ** 3))
    return np.array(out + [np.array(pts[-1], float)])

class I_(P):
    def poli(self, pts, color):
        e = 914400; b = self.s.shapes.build_freeform(int(pts[0][0] * e), int(pts[0][1] * e), scale=1.0)
        b.add_line_segments([(int(x * e), int(y * e)) for x, y in pts[1:]], close=True); q = b.convert_to_shape()
        q.fill.solid(); q.fill.fore_color.rgb = rgb(color); q.line.fill.background(); q.shadow.inherit = False; self.limpia(q); return q
    @staticmethod
    def limpia(q):
        for e in q._element.findall(qn('p:style')): q._element.remove(e)
        return q
    def plumon(self, pts, color, g=.07, semilla=1, curva=True):
        """Trazo de plumón: grosor irregular y puntas redondas. g = grosor en pulgadas."""
        r = random.Random(semilla); c = _curva(pts) if curva else np.array(pts, float); n = len(c)
        d = np.gradient(c, axis=0); L = np.hypot(d[:, 0], d[:, 1]) + 1e-9; nor = np.stack([-d[:, 1] / L, d[:, 0] / L], 1)
        f = [r.uniform(0, 6.28) for _ in range(4)]; t = np.linspace(0, 1, n); s = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(c, axis=0).T))])
        an = g / 2 * (1 + .13 * np.sin(s * 3.1 + f[0]) + .08 * np.sin(s * 8.3 + f[1])); c = c + nor * (.012 * np.sin(s * 2.3 + f[2]))[:, None]
        a, b = c + nor * an[:, None], c - nor * an[:, None]
        def punta(p, v, w):
            v = v / (np.hypot(*v) + 1e-9); q = np.array([-v[1], v[0]]); return [p + q * w * math.cos(k) + v * w * math.sin(k) for k in np.linspace(0, math.pi, 6)]
        fin = punta(c[-1], c[-1] - c[-2], an[-1]); ini = punta(c[0], c[0] - c[1], an[0])
        return self.poli([tuple(p) for p in list(a) + list(fin) + list(b[::-1]) + list(ini)], color)
    def ovalo(self, x, y, w, h, color, g=.07, semilla=1, vuelta=1.12, desde=-2.2):
        r = random.Random(semilla); n = 15; P_ = []
        for i in range(n):
            a = desde + vuelta * 2 * math.pi * i / (n - 1); k = 1 + r.uniform(-.035, .035) + .07 * (i / (n - 1)); P_.append((x + w / 2 + w / 2 * k * math.cos(a), y + h / 2 + h / 2 * k * math.sin(a)))
        return self.plumon(P_, color, g, semilla)
    def flechita(self, a, b, color, g=.07, comba=.18, semilla=1, cab=.26):
        a, b = np.array(a, float), np.array(b, float); v = b - a; L = np.hypot(*v); q = np.array([-v[1], v[0]]) / L
        m = (a + b) / 2 + q * L * comba; self.plumon([a, (a + m) / 2 + q * L * comba * .22, m, (m + b) / 2 + q * L * comba * .22, b], color, g, semilla)
        d = b - ((m + b) / 2 + q * L * comba * .22); an = math.atan2(d[1], d[0])
        P_ = [b + cab * np.array([math.cos(an + 2.55), math.sin(an + 2.55)]), b, b + cab * .95 * np.array([math.cos(an - 2.5), math.sin(an - 2.5)])]; self.plumon(P_, color, g, semilla + 3, curva=False)
    def subraya(self, x, y, w, color, g=.08, semilla=1):
        self.plumon([(x, y + .03), (x + w * .35, y - .02), (x + w * .7, y + .03), (x + w, y - .03)], color, g, semilla)
    def garabato(self, x, y, w, h, color, g=.1, paso=.15, semilla=1):
        """Relleno en zigzag, como pintar un cuadro con plumón."""
        r = random.Random(semilla); P_ = []; yy = y + h; k = 0
        while yy > y:
            P_.append(((x + r.uniform(-.03, .05)) if k % 2 == 0 else (x + w + r.uniform(-.05, .03)), max(yy, y))); yy -= paso / 2 * r.uniform(.85, 1.15); k += 1
        if len(P_) < 2: P_ = [(x, y + h / 2), (x + w, y + h / 2)]
        e = 914400; b = self.s.shapes.build_freeform(int(P_[0][0] * e), int(P_[0][1] * e), scale=1.0); b.add_line_segments([(int(a * e), int(c * e)) for a, c in P_[1:]], close=False); q = b.convert_to_shape()
        q.fill.background(); q.line.color.rgb = rgb(color); q.line.width = Pt(g * 72); ln = q.line._ln; ln.set('cap', 'rnd'); ln.append(etree.fromstring('<a:round xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"/>')); return self.limpia(q)
    def nota(self, x, y, w, t, tam=28, color='111111', rot=0, al='l', h=None, fuente=None, negrita=False, inter=.88):
        t = [t] if isinstance(t, str) else t; b = self.texto(x, y, w, h or len(t) * tam * 1.25 / 72, t, tam, color, al=al, fuente=fuente or MANO, negrita=negrita); b.rotation = rot
        for p in b.text_frame.paragraphs: p.line_spacing = inter; p.space_after = p.space_before = Pt(0)
        return b
    def pegada(self, ruta, x, y, w, h, rot=0, borde=.1, cx=.5, cy=.5, color='FFFFFF', alt=''):
        """Foto impresa: borde de papel y sombra suave, sin cinta."""
        q = self.s.shapes.add_shape(SH.RECTANGLE, I(x), I(y), I(w), I(h)); q.fill.solid(); q.fill.fore_color.rgb = rgb(color); q.line.fill.background(); q.rotation = rot
        sp = q._element.spPr; sp.append(etree.fromstring('<a:effectLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"><a:outerShdw blurRad="76200" dist="38100" dir="3000000" algn="tl" rotWithShape="0"><a:srgbClr val="000000"><a:alpha val="45000"/></a:srgbClr></a:outerShdw></a:effectLst>'))
        p = self.enc(ruta, x + borde, y + borde, w - 2 * borde, h - 2 * borde, cx, cy, alt); p.rotation = rot; return p
    def enc(self, ruta, x, y, w, h, cx=.5, cy=.5, alt=''):
        W, H = Image.open(ruta).size; ar = w / h
        if W / H > ar: k = 1 - ar * H / W; rec = (k * cx, 0, k * (1 - cx), 0)
        else: k = 1 - W / ar / H; rec = (0, k * cy, 0, k * (1 - cy))
        s = self.s.shapes.add_picture(ruta, I(x), I(y), I(w), I(h)); s.crop_left, s.crop_top, s.crop_right, s.crop_bottom = rec; s._element.nvPicPr.cNvPr.set('descr', alt); return s
    def fondo(self, color):
        f = self.s.background.fill; f.solid(); f.fore_color.rgb = rgb(color)
    def stickers(self, x=11.15, y=.3, h=.86, rot=(-3, 4)):
        """Logos troquelados como sticker: contorno blanco."""
        for i, n in enumerate(('sticker_UNAM.png', 'sticker_Ingenieria_Ambiental.png')):
            o = LOG + n; W, H = Image.open(o).size; w = h * W / H; s = self.s.shapes.add_picture(o, I(x), I(y), I(w), I(h)); s.rotation = rot[i]
            s._element.nvPicPr.cNvPr.set('descr', ('Logo UNAM', 'Sello de Ingeniería Ambiental')[i]); x += w + .08
def trama(ruta, tinta=(20, 20, 20), papel=(255, 255, 255), ancho=2400, celda=11, ang=45, salida=None, gama=.9):
    """Foto de baja resolución convertida en trama de puntos (fotocopia / risografía): se ve nítida aunque sea chica."""
    im = ImageOps.autocontrast(Image.open(ruta).convert('L'), cutoff=1); H = round(im.height * ancho / im.width); im = im.resize((ancho, H), 3); g = (np.asarray(im) / 255.) ** gama
    y, x = np.mgrid[0:H, 0:ancho]; t = math.radians(ang); u = (x * math.cos(t) + y * math.sin(t)) * 2 * math.pi / celda; v = (-x * math.sin(t) + y * math.cos(t)) * 2 * math.pi / celda
    m = np.clip((g - (.5 + .25 * (np.cos(u) + np.cos(v)))) * 5 + .5, 0, 1)[..., None]; o = (np.array(papel) * m + np.array(tinta) * (1 - m)).astype('uint8'); salida = salida or os.path.join(TMP, 'tr_' + os.path.basename(ruta)); Image.fromarray(o).save(salida, quality=88); return salida
