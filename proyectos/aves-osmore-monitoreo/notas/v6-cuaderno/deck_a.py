"""Cuaderno de campo, persona 1: el lugar, las normas, las zonas, el método y la certeza (láminas 1 a 10)."""
from comun import *
# 1 portada: etiqueta de cuaderno sobre la foto
nueva(None, ('negro', 1.0), '0A1420'); d.viaja(d.enc(nit('osmore_desembocadura', 1900), 0, 0, 13.333, 7.5, .5, .5, 'Desembocadura del río Osmore'), 'portada'); logos()
with d.paso('funde', .6):
    m = d.marca(); papel(.7, 1.0, 7.6, 4.1); d.plumon([(.95, 1.72), (8.05, 1.7)], 'E0287A', .03, 1, False)
    n(.95, 1.1, 6, 'Cuaderno de campo', 25, TI); n(.95, 1.8, 7.3, ['Aves en la desembocadura', 'del río Osmore, Ilo'], 43, NE, b=True); n(.95, 3.38, 7.2, 'Octubre a diciembre de 2026', 26, TI)
    n(.95, 4.0, 7.2, INTEG, 18, NE, inter=.8); g = d.grupo(m, 'Etiqueta'); g.rotation = -1.5
n(.75, 6.75, 11.5, 'Gestión Ambiental. Docente: Milko Raúl Rivera Campano', 20, BL)
# 2 por qué aquí
nueva('raya', ('morph', 1.6)); logos(); tit('¿Por qué contar aves aquí?', x=1.05, res=(2.05, 3.0, AM))
foto('osmore_desembocadura', 7.0, 1.75, 5.7, 4.0, 2, .55, .6, v='portada', ci=None); cinta(9.2, 1.6, 1.3, -3)
n(7.05, 5.95, 5.6, ['En pleno desierto, el río deja un humedal', 'con agua dulce, comida y descanso'], 23, TI)
L = [('En el valle bajo de Ilo', '78 especies', 'Caira Fernández, 2014'), ('En la playa Pozo Lizas', '28 especies', 'Pizarro-Neyra, 2015'), ('En la desembocadura', 'ningún conteo publicado*', '')]
for i, (a, b, c) in enumerate(L):
    y = 1.62 + i * 1.5
    with d.paso('barre>', .45): n(1.05, y, 5.8, a, 27, NE); n(1.05, y + .48, 5.8, b, 34, TI if i < 2 else CT[3], b=True)
    if c: n(4.1, y + .6, 2.8, c, 17, GR)
with d.paso('barre>', .4): n(1.05, 5.95, 5.6, '* que hayamos encontrado', 17, GR); d.subraya(1.05, 5.82, 5.1, CT[3], .07, 4)
# 3 normas
nueva('cuadro', ('empuje<', 1.0)); logos(); tit('No es área protegida, pero hay normas', tam=40, res=(5.1, 3.6, VC))
R = [('Ley 28611', 'los humedales son ecosistemas frágiles'), ('Ley 27446 (SEIA)', 'evaluación ambiental antes de una obra'), ('Ley 29763', 'protege la fauna silvestre, con sus aves'), ('D. S. 004-2014-MINAGRI', 'el pelícano peruano está En Peligro'), ('D. S. 004-2015-MINAM', 'Estrategia Nacional de Humedales'), ('D. S. 004-2017-MINAM', 'calidad del agua (ECA), categoría 4'), ('D. S. 006-2021-MINAM', 'planes de gestión e Inventario Nacional')]
for i, (a, b) in enumerate(R):
    y = 1.42 + i * .76
    with d.paso('barre>', .3, espera=.05): n(.95, y, 3.5, a, 21, CT[2] if i != 3 else CT[3], b=True); n(4.3, y, 5.2, b, 21, NE)
    d.plumon([(.95, y + .63), (9.1, y + .62)], 'B9C6D1', .02, i, False)
foto('dic25_pelicanos', 9.45, 2.2, 3.4, 3.2, 3, .0, .5, 'Pelícanos peruanos, 25 de diciembre')
n(9.4, 5.6, 3.5, ['Pelícano frente a la', 'playa, 25 de diciembre'], 20, TI, 2)
# 4 objetivos: contactos de fotos
nueva('verde', ('empuje<', 1.0), '0E6B57'); logos(); tit('Lo que queríamos saber', c=BL); n(.95, 1.12, 10, 'Hacer la línea base: la primera medida de las aves del lugar', 25, AM)
O = [('ave_ostrero', ['Cuántas especies', 'y cuántas aves'], .5), ('dic25_bandada_mixta', ['Qué tan variadas', 'son en cada turno'], .5), ('puente_noche', ['Dónde están, qué comen', 'y dónde duermen'], .4), ('dic4_pelicanos', ['Cuáles migran y', 'qué las amenaza'], .3), ('cuad_dic', ['Cómo seguir', 'contando igual'], .5)]
for i, (f, t, cx) in enumerate(O):
    x, y = [(1.0, 1.95), (5.0, 1.8), (9.0, 1.95), (2.95, 4.6), (7.05, 4.65)][i]
    with d.paso('entra^', .5, con=.15 if i else None, junto=True): papel(x, y, 3.55, 2.55, rot=(-1.5, 1, -1, 1.5, -1)[i]); d.enc(nit(f), x + .13, y + .13, 3.29, 1.68, cx, .02 if i in (0, 3) else .5, ' '.join(t)); n(x + .15, y + 1.78, 3.4, t, 20, NE, inter=.8)
# 5 mapa
nueva('lisa', ('funde', .9)); logos(); tit('Seis zonas en un mismo sitio', res=(0, 2.0, CE)); mp = MAT + 'mapas/mapa_informe_v6.png'; mw, mh = 7.75, 5.53
papel(.92, 1.3, mw + .16, mh + .16, rot=0); d.s.shapes.add_picture(mp, I(1.0), I(1.38), I(mw), I(mh))
Z = [(2.33, .29, 'Muro del malecón', 'al norte de la laguna'), (2.6, .47, 'Laguna', 'entre la playa y el puente vehicular'), (3.8, .455, 'Barraje', 'la losa entre los dos puentes'), (5.0, .5, 'Río arriba del puente', 'el puente del tren, de vigas naranjas'), (1.05, .33, 'Cauce', 'la salida del río al mar'), (1.5, .8, 'Playa', 'arena y canto rodado')]
PT = [(2.62, 2.53), (3.42, 3.62), (4.62, 3.84), (5.5, 3.96), (2.2, 3.22), (2.75, 5.8)]
for i, (_, _, a, b) in enumerate(Z):
    y = 1.5 + i * .88; c = CT[i]
    with d.paso('zoom', .25, espera=.05):
        q = d.s.shapes.add_shape(SH.OVAL, I(PT[i][0] - .21), I(PT[i][1] - .21), I(.42), I(.42)); q.fill.solid(); q.fill.fore_color.rgb = rgb(c); q.line.color.rgb = rgb(BL); q.line.width = Pt(1.5); d.limpia(q); n(PT[i][0] - .3, PT[i][1] - .235, .6, str(i + 1), 19, BL, al='c', b=True)
    with d.paso('barre>', .25, con=.1): n(9.1, y, 4.1, f'{i + 1}. {a}', 25, c, b=True); n(9.42, y + .42, 3.8, b, 17, NE)
fuente('Mapa del informe del grupo. E: estación; P: punto de foto. Laguna, barraje y muro, aproximados. Base: OpenStreetMap', tam=14)
# 6 calendario
nueva('punto', ('empuje^', 1.0)); logos(); tit('Fuimos seis días e hicimos seis turnos', res=(1.4, 1.75, RS))
def mes(x, y, nom, ini, dias, marcas):
    papel(x, y, 5.35, 3.0); n(x + .15, y + .02, 3, nom, 25, TI, b=True)
    for j, c in enumerate('LMMJVSD'): n(x + .15 + j * .73, y + .5, .7, c, 15, GR, al='c')
    for q in range(1, dias + 1):
        k = ini + q - 1; n(x + .15 + (k % 7) * .73, y + .82 + (k // 7) * .42, .7, str(q), 18, NE, al='c', b=q in marcas)
    for q, c in marcas.items():
        k = ini + q - 1
        for v, cc in enumerate(c):
            with d.paso('rueda', .35): d.ovalo(x + .2 + (k % 7) * .73 - .04 * v, y + .8 + (k // 7) * .42 - .03 * v, .6 + .08 * v, .42 + .06 * v, CT[cc], .05, q + v)
mes(1.0, 1.4, 'octubre', 3, 31, {12: [0], 13: [0], 27: [1]}); mes(6.75, 1.4, 'diciembre', 1, 31, {4: [2], 21: [3], 25: [4, 5]})
H = [('12 y 13 oct', '6 a 9 de la mañana', 'las 6 zonas'), ('27 oct', '4 a 6 de la tarde', '4 zonas (sin barraje ni muro)'), ('4 dic', '5 a 6 de la mañana', '4 zonas (sin playa ni muro)'), ('21 dic', '4 a 5, y 6:30 a 7 de la noche', '5 zonas (playa, al anochecer)'), ('25 dic', '6:30 a 7 de la mañana', 'las 6 zonas'), ('25 dic', '5:30 a 6:20 de la tarde', 'las 6 zonas')]
for i, (a, b, c) in enumerate(H):
    x, y = 1.0 + (i % 3) * 3.95, 4.62 + (i // 3) * 1.2
    with d.paso('funde', .25, espera=.02): n(x, y, 3.9, a, 23, CT[i], b=True); n(x, y + .37, 3.9, [b, c], 18, NE)
fuente('Aire, medias de 19,8 a 25,5 °C: dato de modelo (Open-Meteo), no medido en campo. Horarios del 21 y del 25, aproximados')
# 7 cómo contamos
nueva('cuadro', ('hoja', 1.3)); logos(); tit('Cómo contamos: cuadro por cuadro', res=(4.0, 4.4, AM))
foto('cuad_dic', 5.75, 1.5, 6.9, 5.2, 1, alt='Foto de la laguna con cuadrícula, 21 de diciembre', lado='i')
P7 = [('Varias fotos por zona', 'desde dos puntos fijos y caminando'), ('Las partimos en 12 cuadros', 'para no contar un ave dos veces'), ('No sumamos fotos', 'vale el máximo de cada grupo'), ('Comparamos 3 zonas', 'las que contamos en los seis turnos')]
for i, (a, b) in enumerate(P7):
    y = 1.45 + i * 1.07
    with d.paso('barre>', .4): n(.95, y, 4.8, f'{i + 1}. {a}', 25, CT[2], b=True); n(1.3, y + .45, 4.5, b, 20, NE)
with d.paso('funde', .4): papel(.95, 5.78, 4.55, 1.12, AM, -1); n(1.08, 5.75, 4.4, ['En diciembre nos ayudó una herramienta', 'de inteligencia artificial. Los resultados', 'los revisamos nosotros.'], 17.5, NE, -1, inter=.82)
with d.paso('rueda', .6): d.ovalo(5.85, 3.55, 5.3, 1.35, CT[3], .07, 5)
# 8 certeza
nueva('lisa', ('empuje<', 1.0)); logos(); tit('¿Qué tan seguro es cada número?', res=(3.05, 2.5, VC))
C = [('dic25_garza_huaco', 'Exacto', ['se distingue cada ave:', 'esta garza y el huaco'], .3), ('dic25_rio_arriba', 'Aproximado', ['alguna puede quedar', 'oculta: 6 en total'], .5), ('dic4_laguna', 'Estimado', ['grupo denso o lejano:', '~300 gaviotas, ±25 %'], .17), ('dic25_fila_lejos', 'Identificación probable', ['el número sí, la especie', 'por la silueta: 40 aves'], .4)]
for i, (f, a, b, cx) in enumerate(C):
    x, y = (.98, 6.9)[i % 2], (1.4, 4.12)[i // 2]
    with d.paso('entra^', .45, con=.2 if i else None, junto=True): papel(x, y, 5.55, 2.5, rot=(-.8, .7, .6, -.7)[i]); d.enc(nit(f), x + .12, y + .12, 2.45, 2.26, cx, .5, a); (d.ovalo(x + .2, y + .85, 2.25, .5, 'FF9A3D', .05, 3) if i == 3 else None)
    with d.paso('barre>', .3, con=.25): n(x + 2.68, y + .15, 2.95, a.split() if ' ' in a else a, 25, CT[i], b=True); n(x + 2.68, y + (1.05 if ' ' in a else .75), 2.95, b, 18.5, NE)
n(.98, 6.82, 11.7, 'Lo dudoso no se suma: el 21 de diciembre quedaron fuera tres aves oscuras.', 20, CT[3])
# 9 margen de error
nueva('mili', ('empuje<', 1.0)); logos(); tit('Contamos dos veces los grupos grandes', tam=40, res=(1.95, 2.0, AM))
G = [('gaviotas, 4 dic', 300, 342, 14), ('gaviotas, 21 dic', 190, 216, 14), ('rayadores, 21 dic', 110, 112, 2), ('cormoranes, 21 dic', 20, 20, 0), ('banco del mar, anochecer', 320, 344, 8), ('banco del puente, anochecer', 390, 402, 3), ('gaviotas de la playa, 21 dic', 300, 354, 18), ('rayadores probables, 25 dic', 38, 42, 11), ('rayadores, 25 dic tarde', 69, 71, 3)]
X9 = lambda v: 4.75 + v * .0112
for v in (0, 100, 200, 300, 400): d.plumon([(X9(v), 1.75), (X9(v), 6.2)], '8FC79A', .015, 1, False); n(X9(v) - .4, 1.38, .8, str(v), 15, GR, al='c')
for i, (a, p, s, q) in enumerate(G):
    y = 1.85 + i * .475; n(.95, y - .06, 3.6, a, 19, NE, al='r')
    with d.paso('barre>', .25, espera=.02): d.plumon([(X9(0), y + .1), (X9(p), y + .1)], CT[2], .12, i, False); d.plumon([(X9(0), y + .27), (X9(s), y + .27)], CT[0], .12, i + 20, False); n(X9(s) + .12, y - .04, 1.3, f'{q} %' if q == 0 else f'+{q} %', 19, NE, b=True)
foto('detector_mar', 10.1, 1.5, 2.8, 1.5, 1.5, .4, .5, 'Marcas del detector sobre la bandada')
n(10.25, 3.2, 2.9, 'primer conteo', 21, CT[2], b=True); n(10.25, 3.6, 2.9, 'segundo conteo', 21, CT[0], b=True)
with d.paso('funde', .4): papel(10.2, 4.25, 2.8, 1.75, AM, 1.5); n(10.32, 4.32, 2.65, ['Diferencia: 0 a 18 %,', 'dentro del ±25 %.', 'En los 40 probables', 'usamos ±35 %.'], 19, NE, 1.5)
n(.95, 6.28, 12, 'El segundo conteo casi siempre salió mayor: los totales de diciembre pueden quedarse cortos.', 19, TI)
fuente('Otros dos grupos del 25 de diciembre salieron iguales. Segundo conteo: otra foto con la misma herramienta, o un detector de manchas', tam=14)
# 10 la luz engaña
nueva('negra', ('negro', 1.0), '171B20'); logos(); tit('La luz engaña', c=BL)
foto('dic4_contraluz', .95, 1.35, 7.2, 2.15, -1, alt='4 de diciembre a contraluz', ci=None); foto('dic4_laguna', .95, 4.0, 7.2, 2.15, .8, alt='El mismo grupo con más luz', ci=None)
n(1.0, 3.53, 7, '4 dic, a contraluz: parecían gallinetas', 21, AM); n(1.0, 6.32, 7, 'El mismo grupo con más luz: eran gaviotas', 21, AM)
foto('dic25_fila_lejos', 8.6, 1.55, 4.1, 2.45, 1.5, .4, .35, 'Fila de aves oscuras, 25 de diciembre', ci=None)
with d.paso('rueda', .6): d.ovalo(8.85, 2.15, 3.2, .55, CT[0], .06, 3)
with d.paso('barre>', .5): n(8.6, 4.1, 4.5, '25 dic: unas 40 aves oscuras', 24, 'FFB37A', b=True)
with d.paso('barre>', .5): n(8.6, 4.58, 4.55, ['Rayadores, identificación probable:', 'esa mañana no hubo foto de cerca.', 'Por la tarde, en el mismo sitio, se', 'vieron 69 rayadores bien claros.'], 20, BL)
with d.paso('barre>', .4): n(8.6, 6.1, 4.5, ['Si fueran gaviotas, el total sería', 'igual, pero la diversidad bajaría.'], 20, AM)
