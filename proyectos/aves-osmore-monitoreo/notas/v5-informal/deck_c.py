"""Aves del Osmore, informal con transiciones de cine. Parte C: láminas 23 a 34. Se ejecuta desde deck_informal.py"""
import os
from comun import *
REFS = [x.strip() for x in open(A1 + '/../v3-formal/referencias.txt', encoding='utf-8') if x.strip()]; VIDEO = A1 + '/../../entregables/Video_3D_laguna_v3.mp4'; POSTER = CINE + ('video_laguna_titulo.jpg' if os.environ.get('PDF') else 'video_laguna_inicio.jpg')     # PDF=1: la foto del video lleva su título

# ---------- 23 parte 3: la foto de la carta crece y se oscurece
def ray(): return d.nombre(d.enc(nit('rayador_dupont', 1900), 0, 0, 13.333, 7.5, .5, 1, 'Rayador negro'), 'rayador')
d.nueva(); d.corte('morph', 1.9); d.fondo('0A1420'); ray(); d.nombre(d.velo('150B22', 62), 'velo'); logos()
with d.paso('barre>', .5): d.nota(.75, 1.25, 4, 'Parte 3', 44, AM, -1.5)
with d.paso('barre>', .7): d.nota(.7, 1.95, 9, ['Qué significa', 'y qué hacer'], 82, BL, -1.5)
camino(3); N(23)

# ---------- 24 rayador y su ruta
d.nueva(); d.corte('morph', 1.0); d.fondo('0A1420'); ray(); d.nombre(d.velo('150B22', 0), 'velo'); logos()
with d.paso('barre>', .5): d.nota(6.3, 4.7, 6.7, 'El rayador negro', 64, BL, -2)
with d.paso('barre>', .5): d.nota(6.45, 5.72, 6.6, ['Solo lo vimos el 21 de diciembre:', 'unas 110 aves en la laguna'], 34, BL, -2)
for t, x, y, w, a, b, c, ef in (('lomo negro', 5.3, .3, 2.6, (5.9, .95), (5.6, 2.0), .2, 'barrev'), (['vientre', 'blanco'], .35, 5.3, 2.0, (1.1, 5.2), (1.55, 3.85), -.2, 'barre^'), (['alas más largas', 'que la cola'], 9.7, 3.15, 3.4, (12.2, 3.2), (12.35, 2.35), .15, 'barre^')):
    with d.paso('barre>', .3): d.nota(x, y, w, t, 34, AM, -3)
    with d.paso(ef, .25): d.flechita(a, b, AM, .08, c, 4)
d.texto(6.45, 7.08, 6.4, .3, 'Foto de referencia: B. Dupont (Brasil), CC BY-SA 2.0', 14, BL); N(24)

d.nueva(); d.corte('negro', 1.1); d.enc(CINE + 'sat_ruta.jpg', 0, 0, 13.333, 7.5, alt='Costa del Perú y Chile desde el satélite'); logos()
R = [(7.855, .959), (7.62, 1.6), (7.75, 2.35), (7.5, 3.1), (7.342, 4.1), (7.933, 4.483), (8.268, 4.829), (8.62, 5.2), (8.86, 5.7), (8.93, 6.3), (8.9, 7.2)]
d.nota(.6, .3, 7, ['Llegó en su época', 'y por su ruta'], 56, BL, -1)
with d.paso('barrev', 2.2): d.plumon(R, AM, .085, 3)
m = d.marca(); a_ = ave('rayador', R[0][0] - .1, R[0][1] - .75, 1.5, .85); q_ = a_.left / 914400 + a_.width / 1828800, a_.top / 914400 + a_.height / 1828800
d.anima(a_, 'ruta', 2.2, con=0, pts=[(q_[0] + x - R[0][0], q_[1] + y - R[0][1]) for x, y in (lambda c: [tuple(c[int(i)]) for i in np.linspace(0, len(c) * .93 - 1, 14)])(__import__('informal')._curva(R))])
for t, x, y, w, al, ta in (('río Manu', 8.75, 1.2, 2.5, 'l', 30), ('Camaná', 5.0, 3.78, 2.05, 'r', 30), ('Mejía', 5.62, 4.36, 2.0, 'r', 30), ('aquí: Ilo', 8.55, 4.42, 2.6, 'l', 34), ('Chile', 9.1, 6.5, 2.0, 'l', 30)):
    with d.paso('funde', .2, con=0 if t == 'río Manu' else .3): d.nota(x, y, w, t, ta, AM if 'Ilo' in t else BL, al=al)
with d.paso('barre>', .5): d.nota(.6, 2.35, 4.6, ['Un rayador marcado en el', 'Manu bajó hasta Chile, con', 'paradas en Camaná y Mejía'], 29, BL)
with d.paso('barre>', .5): d.nota(.6, 4.75, 5.4, ['En Ite, Tacna, hubo 157, 128', 'y 569 en tres de cuatro censos.', 'En Ilo ya se vio en 2015.'], 29, BL)
fuente(.6, ['Davenport et al. (2016), trazo aproximado; Vizcarra (2008); Pizarro-Neyra (2015).', 'Imagen: Esri, Maxar, Earthstar Geographics'], BL, 14, y=6.78, w=7); N('24b')

# ---------- 25 patos en charcos
def charco(x, y, w, h, sem):
    k = lambda a: 1 + .04 * math.sin(2 * a + sem) + .035 * math.sin(3 * a + 2 * sem)
    return d.poli([(x + w / 2 + w / 2 * k(a) * math.cos(a), y + h / 2 + h / 2 * k(a) * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 73)[:-1]], '8FD3EA')
d.nueva(); d.corte('empuje^', 1.0); logos(); d.nota(.6, .28, 10, '¿Y los patos?', 60, NE, -1)
CH = [(.5, 1.75, 4.9, 3.0, 50, '50'), (5.65, 1.75, 2.15, 3.0, 1, '1'), (8.05, 1.75, 2.55, 3.0, 13, 'unos 13'), (10.85, 1.75, 2.1, 3.0, 0, 'ninguno')]
r = random.Random(4)
for i, (x, y, w, h, n, t) in enumerate(CH):
    charco(x, y, w, h, i + 2); d.nota(x, 4.82, w, MON[i][5], 28, MON[i][3], al='c')
    if n:
        cols = {50: 10, 1: 1, 13: 4}[n]; P_ = []
        for j in range(n): c, l = j % cols, j // cols; P_.append((x + w / 2 + (c - (cols - 1) / 2) * .4 + (.16 if l % 2 else 0) + r.uniform(-.04, .04), y + h / 2 + (l - ((n - 1) // cols) / 2) * .4 - .1))
        with d.paso('entra>' if i == 0 else 'funde', .6 if i == 0 else .4, junto=True):
            for j, (u, v) in enumerate(P_): ave('garg' if n == 50 and j % 7 in (2, 5) and j < 49 else 'pato', u - .2, v - .15, .4, .36)
    with d.paso('zoom', .3): d.nota(x, y - .5, w, t, 34, NE, al='c')
for n, x, t in (('cauce_oct', .6, '27 oct: huellas'), ('dic4_cauce', 3.0, '4 dic: tierra removida'), ('am_cauce', 5.4, '21 dic: sigue igual')): d.pegada(f(n), x, 5.45, 2.25, 1.35, (-1.5, 1, -1)[int(x // 2.4)], .06, alt=t); d.nota(x, 6.86, 2.4, t, 19, '333333')
with d.paso('barre>', .6): d.nota(8.05, 5.45, 5.1, ['Coincide con el cauce removido,', 'pero no prueba que sea la causa.'], 29, NE, -1)
with d.paso('barre>', .4): d.nota(8.05, 6.45, 5.1, ['En el barraje, de 45 a ninguno el 4 dic;', 'el 21 no lo revisamos.'], 22, '444444')
N(25)

# ---------- 26 tabla de posiciones: sube desde el último puesto
d.nueva(); d.corte('empuje^', 1.0); d.fondo('0B3D2E'); logos(); d.nota(.6, .28, 10, 'Tabla de posiciones', 60, BL, -1); d.nota(.65, 1.25, 10, 'especies de aves registradas en otros humedales de la costa', 28, 'CFE8DC')
TP = [('1', 'Humedales de Ite, Tacna', 'área mucho mayor', 126), ('2', 'Santa Rosa, Lima', 'un año', 89), ('3', 'Valle bajo de Ilo', 'un año, cada mes', 78), ('4', 'Playa Pozo Lizas, Ilo', '', 28), ('5', 'Desembocadura del Osmore', '5 días', 20)]
for i in range(4, -1, -1):
    p_, n, e, v = TP[i]; y = 2.0 + i * .88; mio = i == 4
    with d.paso('entra^', .4, con=None if i == 4 else .28, junto=True):
        b = d.s.shapes.add_shape(SH.RECTANGLE, I(.6), I(y), I(12.13), I(.76)); b.fill.solid(); b.fill.fore_color.rgb = rgb(AM if mio else ('14513E' if i % 2 else '1A5F49')); b.line.fill.background(); d.limpia(b); c = NE if mio else BL
        d.nota(.8, y + .14, .6, p_, 30, c); d.nota(1.5, y + .14, 5.4, n, 30, c); d.nota(7.0, y + .16, 3.4, e, 26, c); d.nota(10.6, y + .14, 1.8, str(v), 32, c, al='r')
with d.paso('barre>', .5): d.nota(.65, 6.45, 12, 'Cinco días no se comparan con un año de visitas', 33, AM, -1)
fuente(.65, 'Vizcarra (2008); Apeño y Aponte (2022); Caira Fernández (2014); Pizarro-Neyra (2015)', 'CFE8DC'); N(26)

# ---------- 27 siete amenazas: las fotos caen una tras otra
d.nueva(); d.corte('corte'); d.fondo(NE); logos(); d.nota(.55, .25, 10.4, 'Siete amenazas en el mismo sitio', 58, BL, -1); wa, wb = 13.333 / 4, 13.333 / 3
AME = [('am_cauce', 'cauce removido'), ('am_banistas', 'gente junto al banco'), ('am_bolsas', 'basura'), ('dic4_perros', 'cuatro perros'), ('dic4_pelicanos', 'aves muertas'), ('am_llantas', 'carros en la playa'), ('am_algas', 'algas')]
for i, (n, t) in enumerate(AME):
    x, y, w, h = (i * wa, 1.4, wa - .05, 2.85) if i < 4 else ((i - 4) * wb, 4.3, wb - .05, 2.75)
    with d.paso('zoom', .35, con=.17 if i else None, junto=True): d.enc(nit(n, 1300), x, y, w, h, .5, .5 if n != 'am_banistas' else .1, t); d.velo('000000', 50, x, y + h - .62, w, .62); d.nota(x + .15, y + h - .56, w - .2, t, 29, AM if i == 1 else BL)
fuente(.55, 'Los efectos no los medimos. En Sudáfrica las aves huían con gente a 73,5 m en promedio (Coetzer y Bouwman, 2017)', BL, y=7.12, w=12.3); N(27)

# ---------- 28 límites: ventanas que saltan
def ventana(x, y, w, h, tit, L):
    m = d.marca()
    def c_(a, b, c, e, col, bo=None):
        q = d.s.shapes.add_shape(SH.RECTANGLE, I(a), I(b), I(c), I(e)); q.fill.solid(); q.fill.fore_color.rgb = rgb(col); d.limpia(q)
        if bo: q.line.color.rgb = rgb(bo); q.line.width = Pt(1.5)
        else: q.line.fill.background()
        return q
    c_(x + .07, y + .08, w, h, '000000'); c_(x, y, w, h, 'D4D0C8', '404040'); c_(x + .07, y + .07, w - .14, .42, '0A246A'); d.texto(x + .15, y + .12, w - .8, .34, tit, 17, BL, negrita=True, fuente='Arial'); c_(x + w - .45, y + .13, .31, .3, 'D4D0C8', '404040'); d.texto(x + w - .45, y + .13, .31, .3, '×', 16, NE, al='c', negrita=True, fuente='Arial')
    t = d.s.shapes.add_shape(SH.ISOSCELES_TRIANGLE, I(x + .25), I(y + .78), I(.68), I(.62)); t.fill.solid(); t.fill.fore_color.rgb = rgb('FFD400'); t.line.color.rgb = rgb(NE); t.line.width = Pt(1.5); d.limpia(t); d.texto(x + .25, y + .92, .68, .45, '!', 24, NE, al='c', negrita=True, fuente='Arial')
    d.texto(x + 1.15, y + .72, w - 1.3, h - 1.3, L, 18, NE, fuente='Arial'); c_(x + w / 2 - .7, y + h - .55, 1.4, .4, 'D4D0C8', '404040'); d.texto(x + w / 2 - .7, y + h - .51, 1.4, .34, 'Aceptar', 16, NE, al='c', fuente='Arial'); return d.grupo(m, tit)
d.nueva(); d.corte('negro', .8); d.enc(nit('dic_rayadores'), 0, 0, 13.333, 7.5, .5, .4, 'Aves en el banco de la laguna'); d.velo('0A1420', 35); logos(); d.nota(.6, .3, 10, 'Lo que este estudio no puede decir', 54, BL, -1)
d.anima([ventana(*v) for v in ((.75, 1.6, 5.7, 2.35, 'Pocos días', ['Cuatro visitas sin repetir. La hora,', 'la marea y la fecha cambiaron juntas.']), (6.75, 2.0, 5.8, 2.35, 'Esfuerzo desigual', ['Contamos de media hora a seis horas.', 'No anotamos cuántos observábamos.']), (1.35, 4.35, 5.7, 2.35, 'Conteos estimados', ['±25 % en los grupos grandes. Los dos', 'conteos, con la misma IA.']), (7.3, 4.65, 5.5, 2.35, 'Aves en bandada', ['Llegan juntas: la diferencia parece', 'más segura de lo que es.']))], 'aparece', .05, espera=.3, cada=.55)
fuente(.75, 'Además, el GPS del celular falló en 3 de 14 fotos del 21 de diciembre', BL); N(28)

# ---------- 29 conclusiones colgadas de una cuerda
d.nueva(); d.corte('empuje<', 1.1); d.fondo('FFD21F'); logos(); d.nota(.6, .28, 10, 'Con qué nos quedamos', 60, NE, -1)
cu = lambda x: 1.72 + .42 * math.sin(math.pi * x / 13.333)
with d.paso('barre>', .7): d.plumon([(x, cu(x)) for x in (-.05, 2, 4, 6.7, 9, 11, 13.38)], '6B4A2B', .06, 3)
CO = [('dic4_garza_azul', ['20 especies,', '14 residentes'], .5), ('dic4_franklin_vuelo', ['Más del doble de', 'aves en diciembre,', 'menos variadas'], .5), ('rayador_dupont', ['Llegaron la gaviota', 'de Franklin y el', 'rayador negro'], .3), ('mar_noche', ['La laguna es un', 'dormidero: unas 710', 'al anochecer'], .55), ('am_cauce', ['Hay siete', 'amenazas'], .5)]
for i, (n, t, cx) in enumerate(CO):
    x = .5 + i * 2.52; y = cu(x + 1.12) + .02; ro = (-3, 2, -1.5, 3, -2)[i]
    with d.paso('entrav', .5, con=.16 if i else None, junto=True):
        d.pegada(nit(n, 1200), x, y + .1, 2.25, 2.55, ro, .1, cx, .4, alt=t[0]); q = d.s.shapes.add_shape(SH.RECTANGLE, I(x + 1.05), I(y - .12), I(.15), I(.42)); q.fill.solid(); q.fill.fore_color.rgb = rgb('B5763A'); q.line.color.rgb = rgb('6B4A2B'); d.limpia(q); q.rotation = ro
    with d.paso('funde', .3, con=.12): d.nota(x - .12, 5.12, 2.55, t, 25, NE, al='c')
fuente(.6, 'Especies y grupos: informe del grupo, 2026. Más del doble: tres zonas comunes. ' + D, NE, w=12.3); N(29)

# ---------- 30 línea base en hoja cuadriculada
def cuadricula():
    from PIL import ImageDraw
    o = os.path.join(TMP, 'cuadricula.png'); im = Image.new('RGB', (1600, 900), 'white'); g = ImageDraw.Draw(im)
    for k in range(0, 1600, 40): g.line([(k, 0), (k, 900)], fill=(197, 222, 240), width=2)
    for k in range(20, 900, 40): g.line([(0, k), (1600, k)], fill=(197, 222, 240), width=2)
    im.save(o); return o
d.nueva(); d.corte('funde', .8); d.s.shapes.add_picture(cuadricula(), 0, 0, I(13.333), I(7.5)); logos(); d.nota(.6, .28, 10, 'Para comparar con el próximo conteo', 54, NE, -1); XC = [4.55, 6.65, 8.75, 10.85]
for i, x in enumerate(XC): d.nota(x, 1.45, 2.1, [MON[i][5], ('mañana', 'tarde')[i % 2]], 27, 'C24E00' if i == 0 else '0A7A34' if i == 1 else MON[i][3], al='c')
d.plumon([(.55, 2.42), (5, 2.39), (12.95, 2.43)], NE, .05, 2); d.plumon([(4.45, 1.45), (4.42, 4), (4.46, 6.75)], NE, .05, 3)
for j, (a, v) in enumerate((('aves', ('156', '74', 'unas 366', 'unas 338')), ('índice de Shannon', ('1,34', '1,35', '0,76', '1,06')), ('aves en la laguna', ('51 %', '69 %', '97 %', '97 %')), ('aves que comen peces', ('10 %', '38 %', '8 %', '42 %')), ('laguna al anochecer', ('–', '–', '–', 'unas 710')), ('aves muertas', ('sin registro', 'sin registro', '4', 'ninguna en fotos')))):
    y = 2.55 + j * .72; d.nota(.65, y + .06, 3.8, a, 29, NE)
    with d.paso('barre>', .35, con=.16 if j else None):
        for x, u in zip(XC, v): d.nota(x, y + (.06 if len(u) < 11 else .12), 2.1, u, 30 if len(u) < 11 else 21, NE if u not in ('–', 'sin registro') else '777777', al='c')
    if j < 5: d.plumon([(.6, y + .69), (6, y + .71), (12.9, y + .68)], '9AA7B0', .02, j)
fuente(.65, 'Laguna, cauce y río arriba del puente. Diciembre: ±25 %. Es un trimestre, no todo el año. «–»: no fuimos al anochecer', y=7.02); N(30)

# ---------- 31 propuesta: franja y pizarra
W, H = Image.open(f('am_banistas')).size; X = lambda a, b: (a / 1400 * 13.333, b / 1400 * 13.333)
d.nueva(); d.corte('negro', 1.0); d.fondo('0A1420'); d.viaja(d.enc(nit('am_banistas'), 0, 0, 13.333, 7.5, .5, 0, 'Gente junto al banco de descanso'), 'franja'); logos()
x, y = X(660, 165); x2, y2 = X(1300, 300)
with d.paso('rueda', .7): d.ovalo(x, y, x2 - x, y2 - y, AM, .08, 4)
with d.paso('barre>', .3): d.nota(5.75, 3.12, 3.6, 'aquí descansan', 34, AM, -1)
with d.paso('barre>', .2): d.flechita((8.1, 3.25), (8.6, 2.88), AM, .07, .2, 2, .2)
cx, cy = X(980, 240); rx, ry = 5.3, 1.95
with d.paso('rueda', 1.1, junto=True):
    for a in range(0, 360, 12):
        p = [(cx + rx * math.cos(math.radians(a + t)), cy + ry * math.sin(math.radians(a + t))) for t in (0, 2.5, 5, 7)]
        if all(.05 < q[0] < 13.28 and .05 < q[1] < 7.4 for q in p) and not (p[0][0] > 10.6 and p[0][1] < 1.5): d.plumon(p, BL, .07, a)
with d.paso('barre>', .6): d.nota(.6, 4.6, 12, 'Pedimos una franja sin gente alrededor', 58, BL, -1.5)
with d.paso('barre>', .4): d.nota(.75, 5.55, 9, 'de 60 a 100 metros, sobre todo en verano', 38, BL, -1.5)
d.texto(.75, 7.08, 9, .3, 'Distancia: Yorio y Quintana (1996), estudio en la Patagonia. La línea es aproximada', 14, BL); N(31)

d.nueva(); d.corte('morph', 1.6); d.fondo('1F5B3A'); logos(); d.nota(.6, .28, 10, 'El resto de la jugada', 60, BL, -1)
d.viaja(d.pegada(nit('am_banistas'), .65, 1.65, 3.9, 2.35, -2, .08, .5, 0, alt='La laguna'), 'franja'); d.nota(.7, 4.1, 4, ['1. La franja en los', 'dos bancos'], 28, AM)
q_ = [(5.05, 1.75), (12.85, 1.72), (12.8, 6.7), (5.08, 6.72), (5.05, 1.7)]; d.plumon(q_, 'E8F3EC', .05, 2, curva=False); d.plumon([(8.95, 1.75), (8.92, 4), (8.96, 6.7)], 'E8F3EC', .04, 3); d.ovalo(8.05, 3.2, 1.8, 1.7, 'E8F3EC', .04, 4)
JU = [(5.35, 2.05, 'Entre los puentes', ['estudio ambiental antes', 'de cada obra y restaurar', 'las pozas']), (9.35, 2.05, 'En la playa', ['sin carros ni perros', 'sueltos, y limpiarla']), (5.35, 4.9, 'El humedal', ['al Inventario Nacional,', 'con la Municipalidad', 'y la ANA']), (9.35, 4.9, 'Un ave muerta', ['no tocarla y avisar', 'a SENASA y SERFOR'])]
for i, (x, y, t, L) in enumerate(JU):
    with d.paso('barre>', .3, espera=.08): d.nota(x, y, 3.6, f'{i + 2}. {t}', 31, AM)
    with d.paso('funde', .3, con=.2): d.nota(x, y + .55, 3.7, L, 25, BL)
with d.paso('zoom', .35): ave('pelicano', 8.0, 3.4, 1.9, 1.3)
fuente(.65, 'Informe del grupo, 2026, recomendaciones', 'CFE8DC'); N('31b')

# ---------- 32 calendario
d.nueva(); d.corte('empuje<', 1.0); logos(); d.nota(.6, .28, 10.4, 'Contar cada mes, mínimo hasta abril', 56, NE, -1); X0, AN = 3.35, 1.19
b = d.s.shapes.add_shape(SH.RECTANGLE, I(X0 + 4 * AN), I(1.5), I(4 * AN), I(3.35)); b.fill.solid(); b.fill.fore_color.rgb = rgb('E7F6FD'); b.line.fill.background(); d.limpia(b)
for i, m in enumerate('set oct nov dic ene feb mar abr'.split()): d.nota(X0 + i * AN, 1.55, AN, m, 29, NE, al='c')
for i, (n, t, a, z, c) in enumerate((('rayador', ['rayador'], 0, 8, NE), ('franklin', ['Franklin'], .7, 6.63, AZ2), ('zarapito', ['zarapito y', 'vuelvepiedras'], 0, 7, 'B9A48A'))):
    y = 2.2 + i * .85; ave(n, .6, y - .05, .85, .7); d.nota(1.6, y + (.08 if len(t) == 1 else -.08), 1.8, t, 23, NE)
    with d.paso('barre>', .55, con=.2 if i else None): d.garabato(X0 + a * AN + .05, y + .08, (z - a) * AN - .1, .42, c, .1, .17, i + 2)
for j, x in enumerate((1.4, 1.87, 3.12, 3.67)):
    with d.paso('barrev', .2, con=None if j == 0 else .12): d.plumon([(X0 + x * AN, 2.05), (X0 + x * AN + .02, 4.75)], MON[j][3], .09, j)
d.nota(X0 + .9 * AN, 4.92, 3.7, 'nuestras cuatro visitas', 25, NE, al='c')
with d.paso('barre>', .3): d.nota(X0 + 4 * AN, 4.92, 4 * AN, 'esto falta ver', 29, RO, al='c')
with d.paso('barre>', .4): d.nota(.6, 5.6, 6.2, ['Al salir el sol y a las 4 de la tarde:', 'las seis zonas, en el mismo orden'], 29, NE)
with d.paso('barre>', .4): d.nota(7.0, 5.6, 6.2, ['25 minutos después de que se va el sol:', 'los dos bancos de la laguna'], 29, NE)
fuente(.6, 'Barras: época esperada (Davenport et al., 2016; Minhuey et al., 2023; Pulido y Bermúdez, 2018). ' + D, w=12.4); N(32)

# ---------- 33 video 3D: arranca solo
d.nueva(); d.corte('negro', 1.5); d.fondo(NE); d.pelicula(VIDEO, 0, 0, 13.333, 7.5, POSTER, 29.6); N(33)

# ---------- 34 referencias
d.nueva(); d.corte('negro', .8); logos(); d.nota(.6, .28, 10, 'Referencias', 56, NE, -1); m = 8
for k, (x, L) in enumerate(((.6, REFS[:m]), (6.95, REFS[m:]))):
    b = d.texto(x, 1.4, 5.95, 5.6, L, 13, NE)
    for p in b.text_frame.paragraphs: p.space_after = Pt(4); p.line_spacing = .95; p._p.get_or_add_pPr().set('marL', '228600'); p._p.get_or_add_pPr().set('indent', '-228600')
N(34)
