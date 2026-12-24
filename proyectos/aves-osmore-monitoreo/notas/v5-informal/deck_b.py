"""Aves del Osmore, informal con transiciones de cine. Parte B: láminas 13 a 22 (resultados). Se ejecuta desde deck_informal.py"""
from comun import *
# ---------- 13 a 16: un monitoreo por lámina. La foto activa crece desde su casillero y la anterior vuelve al suyo
d.nueva(); d.corte('empuje<', 1.0); d.fondo('0A1420'); mon(0, 0, 0, 13.333, 7.5, .5, .55); d.nombre(d.velo('0A1420', 22), 'velo'); logos()
with d.paso('barre>', .5): d.nota(.55, .28, 10.4, 'Mañana del 12 y 13 de octubre', 56, BL, -1)
with d.paso('entra>', .6, con=.3, junto=True):
    papel(.65, 1.6, 5.0, 5.45); d.nota(.95, 1.72, 4.4, 'Contamos en las seis zonas', 26, '555555')
    for i, (a, b) in enumerate((('gaviotas', 125), ('patos', 95), ('gallinetas y gallareta', 43), ('garzas y huaco', 13), ('cormoranes', 12), ('pelícano', 1), ('otras cinco especies', 5))): d.nota(.95, 2.3 + i * .52, 3.6, a, 30, NE); d.nota(4.1, 2.3 + i * .52, 1.2, str(b), 30, NE, al='r')
    d.plumon([(.95, 6.02), (3, 5.99), (5.3, 6.03)], NE, .035, 2); d.nota(.95, 6.12, 3.4, 'total', 38, NE); d.nota(3.6, 6.12, 1.7, '294', 38, NE, al='r')
with d.paso('rueda', .7): d.ovalo(5.85, 3.25, 5.0, 1.75, NA, .09, 3, 1.06)
with d.paso('barre>', .4): d.nota(6.1, 2.55, 6.5, '80 en la laguna y 70 en el barraje', 33, BL, -1)
casilleros(0); N(13)

d.nueva(); d.corte('morph', 1.6); d.fondo('0A1420'); mon(1, 0, 0, 13.333, 7.5, .5, .62); d.nombre(d.velo('0A1420', 38), 'velo'); logos()
with d.paso('barre>', .5): d.nota(.55, .28, 10.4, 'Tarde del 27 de octubre: 83 aves', 56, BL, -1)
with d.paso('rueda', .7): d.ovalo(3.35, 3.05, 5.75, 1.4, VE, .1, 5, 1.05)
with d.paso('barre>', .4): d.nota(.6, 2.2, 6.5, '33 garzas y huaco buscando comida', 33, AM, -1)
with d.paso('barrev', .2): d.flechita((3.0, 2.8), (3.42, 3.3), AM, .075, -.15, 3, .2)
with d.paso('barre>', .5): d.nota(10.15, 2.3, 3.2, ['27 gallinetas y gallareta', '19 gaviotas', '2 cormoranes', '1 zarapito', '1 pato (antes, 95)'], 25, BL, inter=1.0)
with d.paso('barre>', .4): d.nota(.6, 5.75, 6.2, ['Río arriba del puente, ninguna.', 'Al barraje y al muro no fuimos', 'ese día.'], 27, BL)
casilleros(1, marco='5BE08A'); N(14)

d.nueva(); d.corte('morph', 1.6); d.fondo('10509C'); logos()
q = d.pegada(nit('dic4_franklin_vuelo'), .5, 1.45, 5.7, 3.8, -2, .1, .5, .5, alt='Gaviotas de Franklin en vuelo'); d.viaja(q, 'mon3')
with d.paso('barre>', .5): d.nota(.55, .28, 10.4, 'Mañana del 4 de diciembre: unas 369', 56, BL, -1)
with d.paso('barre>', .4): d.nota(.6, 5.4, 6.2, ['unas 300 gaviotas, casi todas', 'de Franklin, saliendo de la laguna'], 34, AM, -1)
with d.paso('entrav', .6): d.pegada(nit('dic4_pelicanos'), 6.6, 1.55, 3.35, 2.3, 2, .08, alt='Dos pelícanos, uno muerto')
with d.paso('entrav', .6, con=.18): d.pegada(nit('dic4_perros'), 10.1, 1.75, 2.9, 2.1, -2, .08, alt='Cuatro perros en el barraje')
with d.paso('barre>', .35): d.nota(6.65, 3.98, 3.2, ['4 aves muertas'], 30, BL, 1); d.nota(10.15, 3.98, 3.2, ['4 perros sueltos'], 30, BL, -1)
with d.paso('barre>', .4): d.nota(6.65, 4.72, 6.4, ['También: 23 gallinetas y gallaretas, 16 cormoranes,', '15 garzas y huaco, 13 patos y 2 pelícanos'], 25, BL)
fuente(.6, ['Una de las aves muertas es el pelícano de la foto. Conteos grandes: ±25 %.', 'No fuimos ni a la playa ni al muro'], BL, 14, y=6.75, w=6.5); casilleros(2, marco='8CC8FF'); N(15)

d.nueva(); d.corte('morph', 1.6); d.fondo(BL); logos(); q = d.pegada(nit('cuad_dic'), .5, 1.6, 4.35, 3.1, -2, .1, .5, .6, alt='Banco del puente el 21 de diciembre'); d.viaja(q, 'mon4')
with d.paso('barre>', .5): d.nota(.55, .28, 10.4, 'Tarde del 21 de diciembre: unas 338', 56, NE, -1)
with d.paso('barre>', .4): d.nota(.55, 4.9, 4.6, ['97 de cada 100 estaban', 'en la laguna.'], 28, NE); d.nota(.55, 5.92, 4.8, ['Los rayadores no habían', 'salido en octubre'], 28, RO)
Fila = [('franklin', 10, 1.45, 'unas 190', 'gaviotas'), ('franklin', 9, 2.25, '', ''), ('rayador', 11, 3.15, 'unos 110', 'rayadores'), ('cormoran', 2, 3.95, 'unos 20', 'cormoranes'), ('garza', 1, 3.95, 'unas 10', 'garzas'), ('gallineta1', 1, 3.95, 'unas 7', 'gallinetas')]
for (n, k, y, a, b), x in zip(Fila, (5.2, 5.2, 5.2, 5.2, 8.15, 10.35)):
    with d.paso('entra<', .55, con=.28, cada=.035):
        for i in range(k): ave(n, x + i * .57, y, .54, .72 if n != 'cormoran' else .8)
    if n in ('franklin', 'rayador') and a:
        with d.paso('funde', .25, con=.3): d.nota(11.6, y + (.42 if n == 'franklin' else .02), 1.8, [a, b], 25, NE)
    elif a:
        with d.paso('funde', .25, con=.2): d.nota(x + k * .57 + .1, y + .05, 1.8, [a, b], 23, NE)
with d.paso('funde', .3): d.nota(5.2, 5.0, 7.6, 'Cada dibujo son 10 aves. También hubo un pelícano', 24, '444444')
fuente(.55, 'Las cifras con «unas» son ±25 %. ' + D, tam=14, w=6.5); casilleros(3, NE); N(16)

# ---------- 17 comparación: las cuatro fotos se vuelven la base de las barras
d.nueva(); d.corte('morph', 1.8); logos(); d.nota(.6, .3, 10, 'En diciembre contamos más', 60, NE, -1)
Se = [('gaviotas', (71, 300, 18, 190), AZ), ('rayadores', (0, 0, 0, 110), NE), ('patos', (50, 13, 1, 0), NA), ('gallinetas', (18, 23, 27, 7), VE), ('garzas', (5, 12, 26, 10), 'E0B400'), ('otras', (12, 18, 2, 21), '8A8F94')]
Y0 = 5.6; k = 3.85 / 370; X = [.9, 2.75, 5.35, 7.2]; bw = 1.5; O = [0, 2, 1, 3]
for j in range(4):
    mon(O[j], X[j], Y0 + .1, bw, .78); d.nombre(d.nota(X[j] - .4, Y0 + .9, bw + .8, MON[O[j]][5], 25, MON[O[j]][3], al='c'), f'fecha{O[j] + 1}')
d.plumon([(.6, Y0 + .04), (3, Y0 + .07), (6, Y0 + .03), (9.0, Y0 + .06)], NE, .045, 9); d.nota(1.25, 6.92, 2.7, 'en la mañana', 24, '555555', al='c'); d.nota(5.7, 6.92, 2.7, 'en la tarde', 24, '555555', al='c')
for j in range(4):
    yy = Y0; pri = True
    for m, (n, v, c) in enumerate(Se):
        h = v[j] * k
        if v[j] >= 4:
            with d.paso('barre^', .3, con=None if pri and j == 0 else .1): d.garabato(X[j] + .05, yy - h + .05, bw - .1, max(h - .1, .02), c, .1, .19, j * 7 + m)
            pri = False
        yy -= h
    with d.paso('funde', .25, con=.12): d.nota(X[j] - .3, yy - .52, bw + .6, ['156', 'unas 366', '74', 'unas 338'][j], 30, NE, al='c')
d.pegada(f('dic_rayadores'), 9.55, 1.6, 3.35, 2.35, 2.5, .09, alt='Rayadores'); d.nota(9.6, 4.08, 3.6, ['los rayadores llegaron', 'el 21 de diciembre'], 26, NE)
for m, (n, v, c) in enumerate([Se[0], Se[1], Se[2], Se[3], Se[5], Se[4]]): xx, yy = [9.6, 11.4][m % 2], 5.05 + (m // 2) * .45; d.garabato(xx, yy + .12, .26, .2, c, .08, .13, m); d.nota(xx + .4, yy, 2.2, n, 24, NE)
d.texto(9.6, 6.55, 3.4, .8, ['Solo laguna, cauce y río arriba del puente,', 'las zonas que siempre contamos. Diciembre: ±25 %'], 14, '333333'); N(17)

# ---------- 18 la cámara cae a la laguna
G = lambda e, n: ((e - 251080) / 760 * 13.333, (8050317.5 - n) / 427.5 * 7.5)
d.nueva(); d.corte('funde', .7); d.toma(.05); d.nombre(d.enc(CINE + 'mapa_desembocadura.jpg', 0, 0, 13.333, 7.5, alt='Imagen satelital'), 'mapa'); logos(); d.s.notes_slide.notes_text_frame.text = 'Toma: pasa sola a la siguiente. No hace falta dar clic.'
d.nueva(); d.corte('morph', 2.2); K = 2.75; cx, cy = 7.15, 3.6; X = lambda x: 3.2 + (x - cx) * K; Y = lambda y: 3.95 + (y - cy) * K
d.nombre(d.enc(CINE + 'mapa_desembocadura.jpg', X(0), Y(0), 13.333 * K, 7.5 * K, alt='La laguna desde el satélite'), 'mapa'); d.velo('0A1420', 72, 6.75, 0, 6.583, 7.5); logos()
L = [(6.62, 3.42), (7.0, 3.25), (7.5, 3.28), (8.08, 3.38), (8.0, 3.72), (7.9, 3.98), (7.4, 3.92), (6.95, 4.05), (6.62, 4.12), (6.58, 3.75), (6.66, 3.38)]
with d.paso('rueda', 1.0): d.plumon([(X(a), Y(b)) for a, b in L], AM, .1, 4)
with d.paso('barre>', .3): d.nota(2.2, 3.55, 2.8, 'la laguna', 40, AM, -1, al='c')
with d.paso('barre>', .5): d.nota(7.1, .35, 4.2, ['Casi todas,', 'en la laguna'], 50, BL, -1)
d.nota(7.15, 1.95, 5.8, 'De cada 100 aves de las tres zonas comunes:', 24, BL)
for i, v in enumerate((51, 69, 97, 97)):
    y = 2.6 + i * .84; d.nota(7.15, y + .04, 1.7, MON[i][5], 26, BL)
    with d.paso('barre>', .4, con=.18 if i else None): d.garabato(8.95, y + .05, 3.1 * v / 100, .5, MON[i][3], .1, .17, i + 4)
    with d.paso('funde', .2, con=.3): d.nota(9.2 + 3.1 * v / 100, y + .02, .9, str(v), 30, BL)
with d.paso('barre>', .4): d.nota(7.15, 6.1, 5.9, ['El barraje pasó de 70 aves en octubre', 'a 3 el 4 de diciembre'], 27, AM, -1)
fuente(.55, 'Imagen: Esri, Maxar, Earthstar Geographics (otra fecha). Zonas comunes: laguna, cauce y río arriba del puente', BL, 14); N(18)

# ---------- 19 de cada 10 aves
d.nueva(); d.corte('negro', 1.0); d.fondo('BFE3F2'); logos(); d.nota(.6, .28, 10.4, 'Más aves, pero menos variadas', 58, NE, -1); d.nota(2.75, 1.32, 5, 'de cada 10 aves…', 27, NE); d.nota(10.55, 1.32, 2.5, 'Shannon', 27, NE, al='c')
for i, (li, sh) in enumerate([(['dominicana'] * 5 + ['pato'] * 3 + ['gallineta1', 'cormoran'], '1,34'), (['gallineta1'] * 4 + ['garza'] * 4 + ['dominicana'] * 2, '1,35'), (['franklin'] * 8 + ['gallineta1', 'cormoran'], '0,76'), (['franklin'] * 6 + ['rayador'] * 3 + ['cormoran'], '1,06')]):
    y = 1.85 + i * 1.08; d.nota(.6, y + .3, 2.1, MON[i][5], 30, 'C24E00' if i == 0 else '0A7A34' if i == 1 else MON[i][3]); d.plumon([(2.7, y + 1.02), (5, y + 1.05), (8, y + 1.01), (10.3, y + 1.04)], BL, .05, i)
    with d.paso('entra<', .5, con=.3 if i else None, cada=.03):
        for m, a in enumerate(li): ave(a, 2.75 + m * .76, y + .06, .7, .94)
    with d.paso('zoom', .3, con=.45): d.nota(10.55, y + .27, 2.5, sh, 34, NE, al='c')
with d.paso('rueda', .5): d.ovalo(11.15, 4.15, 1.3, .8, RO, .08, 4)
with d.paso('barre>', .4): d.nota(.6, 6.28, 12.3, 'El 4 de diciembre, 8 de cada 10 eran gaviotas: por eso es el valor más bajo', 32, NE)
fuente(.6, 'Índice de Shannon: más alto, más variado. Tres zonas comunes, por grupos de aves. ' + D, w=12.3); N(19)

# ---------- 20 qué comen: cuatro platos
def plato(cx, cy, R, partes, sem):
    r = random.Random(sem); a = -90.; m = d.marca(); q = d.s.shapes.add_shape(SH.OVAL, I(cx - R - .16), I(cy - R - .16), I(2 * R + .32), I(2 * R + .32)); q.fill.solid(); q.fill.fore_color.rgb = rgb(BL); q.line.color.rgb = rgb(NE); q.line.width = Pt(2.5); d.limpia(q)
    for v, c in partes:
        b = a + v * 3.6; n = max(3, int(v / 2)); P_ = [(cx, cy)] + [(cx + (R + r.uniform(-.02, .02)) * math.cos(math.radians(a + (b - a) * i / n)), cy + (R + r.uniform(-.02, .02)) * math.sin(math.radians(a + (b - a) * i / n))) for i in range(n + 1)]; d.poli(P_, c); a = b
    return d.grupo(m, 'Plato')
d.nueva(); d.corte('empuje<', 1.0); d.fondo('FFD84D'); logos(); d.nota(.6, .28, 10.4, '¿Qué comen las que vimos?', 58, NE, -1)
PE, TO, PL = '0B6E8C', 'F4F1EA', '5DA13C'
for i, (o, v, x) in enumerate(((0, (44, 46, 10), 1.95), (2, (10, 82, 8), 4.75), (1, (38, 24, 38), 8.35), (3, (2, 56, 42), 11.2))):
    cy, R = 3.15, 1.12; d.anima(plato(x, cy, R, ((v[2], PE), (v[0], PL), (v[1], TO)), i), 'rueda', .6, con=.22 if i else None)
    an = math.radians(-90 + v[2] * 1.8); rr = R * (.62 if v[2] > 20 else 1.42)
    with d.paso('zoom', .25, con=.35): d.nota(x + rr * math.cos(an) - .6, cy + rr * math.sin(an) - .3, 1.2, f'{v[2]} %', 32 if v[2] > 20 else 28, BL if v[2] > 20 else PE, al='c')
    d.nota(x - 1.4, 4.4, 2.8, [MON[o][5], ('en la mañana', 'en la tarde', 'en la mañana', 'en la tarde')[o]], 26, NE, al='c')
for x, c, t in ((.65, PE, 'peces: garzas, rayador, cormorán'), (5.55, PL, 'plantas e invertebrados'), (9.3, TO, 'de todo: gaviotas')): d.garabato(x, 5.5, .3, .24, c, .1, .14, 2); d.nota(x + .45, 5.43, 4.6, t, 25, NE)
with d.paso('entra^', .5): ave('garza', 9.6, 6.1, 1.5, 1.0); ave('rayador', 11.4, 6.1, 1.6, .98)
with d.paso('barre>', .5): d.nota(.6, 6.02, 9, ['En las dos tardes hubo más aves que comen peces.', 'En octubre buscaban comida; en diciembre casi todas descansaban.'], 26, NE)
fuente(.6, 'Dieta general de cada grupo; no la medimos. ' + D, tam=14); N(20)

# ---------- 21 anochecer en dos tiempos (pasa solo)
tit = lambda: d.nombre(d.nota(.6, .3, 10, 'Volvimos cuando se fue el sol', 56, BL, -1), 'titulo21')
d.nueva(); d.corte('negro', 1.2); d.toma(1.0); d.fondo(NE); d.nombre(d.enc(nit('mar_tarde', 2400), 0, 2.0, 13.333, 3.65, alt='Banco del mar por la tarde'), 'tarde'); logos()
with d.paso('rueda', .5): d.nombre(d.ovalo(2.15, 2.75, 1.15, 1.1, AM, .08, 2), 'ov21')
with d.paso('barre>', .5): d.nombre(d.nota(4.1, 3.0, 8.5, 'A las 5 de la tarde: un bañista y ningún ave', 38, AM, -1), 'nota21')
d.s.notes_slide.notes_text_frame.text = 'Toma: pasa sola a la siguiente. No hace falta dar clic.'
d.nueva(); d.corte('morph', 2.0); d.fondo(NE); d.nombre(d.enc(nit('mar_tarde', 2400), 0, 0, 13.333, 3.7, .5, 0, alt='Banco del mar por la tarde'), 'tarde'); d.nombre(d.enc(nit('mar_noche', 2400), 0, 3.75, 13.333, 3.75, .5, 1, alt='El mismo banco al anochecer'), 'noche'); logos()
d.nombre(d.ovalo(2.15, .42, 1.15, 1.1, AM, .08, 2), 'ov21'); d.nombre(d.nota(4.1, .95, 7, ['A las 5 de la tarde:', 'un bañista y ningún ave'], 34, AM, -1), 'nota21')
with d.paso('rueda', .9): d.ovalo(.45, 4.5, 11.9, 1.2, AM, .08, 8, 1.06)
with d.paso('barre>', .6): d.nota(.7, 5.85, 12, 'A las 6:45, sin gente: unas 320 en el mismo banco', 38, AM, -1)
with d.paso('barre>', .5): d.nota(.72, 6.55, 12, 'Toda la laguna pasó de unas 330 a unas 710. Duermen ahí.', 32, BL, -1)
N(21)

# ---------- 22 cartas
d.nueva(); d.corte('negro', 1.0); d.fondo('3B1E6D'); logos(); d.nota(.6, .28, 10, 'Las que hay que cuidar', 58, BL, -1)
CA = [('pelicano_osmore', 'Pelícano peruano', ['En Peligro en el Perú', '3 de los 4 monitoreos', 'uno muerto el 4 dic'], RO, .5, .5), ('rayador_dupont', 'Rayador negro', ['visitante', 'solo el 21 de diciembre', 'unas 110 aves'], AM, .3, .3), ('dic4_franklin_cerca', 'Gaviota de Franklin', ['migra desde el norte', 'solo en diciembre', 'en bandadas grandes'], NA, .5, .5), ('ave_zarapito', 'Zarapito trinador', ['migra desde el norte', 'solo en octubre', 'en la playa'], AZ2, .5, .5)]
g = []
for i, (n, t, L, c, cx, cy) in enumerate(CA):
    x = .6 + i * 3.09; y = 1.65; m = d.marca(); papel(x, y, 2.85, 5.05, 0, c); q = d.enc(nit(n, 1200), x + .14, y + .7, 2.57, 2.05, cx, cy, t)
    if n == 'pelicano_osmore': W, H = Image.open(f(n)).size; q.crop_left, q.crop_right, q.crop_top, q.crop_bottom = .36, .36, .3, .3 + (.4 - .28 * W / H * 2.05 / 2.57)
    d.nota(x + .05, y + .1, 2.75, t, 26, NE, al='c')
    b = d.s.shapes.add_shape(SH.RECTANGLE, I(x + .14), I(y + 2.88), I(2.57), I(2.03)); b.fill.solid(); b.fill.fore_color.rgb = rgb(BL); b.line.fill.background(); d.limpia(b)
    for j, u in enumerate(L):
        d.nota(x + .22, y + 3.02 + j * .63, 2.45, u, 22, NE)
        if j < 2: d.plumon([(x + .25, y + 3.53 + j * .63), (x + 1.4, y + 3.54 + j * .63), (x + 2.55, y + 3.53 + j * .63)], 'BBBBBB', .025, j)
    G_ = d.grupo(m, f'Carta {i + 1}'); G_.rotation = (-1.5, 0, -1, 1.5)[i]; g.append(G_)
d.anima(g, 'entra^', .6, cada=.14); x = .6 + 3.09
with d.paso('aparece', .01): d.nombre(d.enc(nit('rayador_dupont', 1900), x + .14, 2.35, 2.57, 2.05, .3, .3, 'Rayador negro'), 'rayador')     # copia suelta sobre la carta: es la que crece en la siguiente
fuente(.6, 'También migra el vuelvepiedras (octubre). Pelícano: D. S. 004-2014-MINAGRI. ' + D, BL, w=12.3); N(22)
