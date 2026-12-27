"""Aves del Osmore v7, cómic, con los títulos del índice del informe (un clic por diapositiva).
Uso: INTEGRANTES="A, B,|C y D" python3 deck_comic.py salida.pptx     PDF=1 delante para el PDF"""
from comun import *
VIDEO = A1 + "/../../entregables/Video_3D_laguna_v5.mp4"; POSTER = MAT + "cine/" + ("video_v5_titulo.jpg" if os.environ.get("PDF") else "video_v5_inicio.jpg")
TODO = [319, 83, 369, 338, 159, 211]; COM = [181, 74, 366, 333, 86, 187]; H = [1.26, 1.35, .76, 1.01, 1.20, 1.26]
def tarjeta(x, y, w, h, f, nom, c, cx=.5, cy=.5, rot=0, tam=16):
    papel(x, y, w, h, rot=rot); p = d.enc(nit(f), x + .05, y + .05, w - .1, h - .46, cx, cy, nom); n(x, y + h - .41, w, nom, tam, c, al="c"); return p
# ===== 1 =====
# portada: tapa de historieta
nueva(None, ('negro', 1.0)); d.nombre(d.enc(nit('osmore_desembocadura'), 0, 0, 13.333, 7.5, .5, .5, 'Desembocadura del río Osmore'), 'portada'); logos()
for i, (t, y, tam, c) in enumerate((('Aves en la desembocadura', .35, 66, AM), ('del río Osmore', 1.4, 66, BL))):
    for dx, dy in ((-.04, 0), (.04, 0), (0, -.04), (0, .04), (.09, .09)): n(.6 + dx, y + dy, 11, t, tam, NE, b=True)
    n(.6, y, 11, t, tam, c, b=True)
narra(.6, 2.75, 5.0, 'Ilo, octubre a diciembre de 2026', AM, 24)
with d.paso('entra<', .6): ave('rayador_ilo', 6.9, 3.3, 5.9, 3.6)
with d.paso('zoom', .35): globo(3.6, 3.75, 3.9, 1.5, ['¡Esta es la historia', 'de quienes vivimos', 'y paramos aquí!'], (8.6, 5.35), 22)
papel(.45, 5.95, 7.6, 1.25); n(.6, 6.0, 7.4, INTEG, 17.5); n(.6, 6.72, 7.4, 'Gestión Ambiental. Docente: Milko Raúl Rivera Campano', 17.5, ROJO)
# ===== 2 =====
# índice en seis viñetas
nueva('amarilla', ('empuje<', .9)); logos(); m = d.marca(); rect(.45, .28, 2.6, .74, ROJO, 3, True); n(.45, .31, 2.6, 'Índice', 32, BL, al='c', b=True); d.grupo(m, 'Título')
IN = [('dic4_laguna', '1. Introducción', 'contexto, normas y objetivos', .15, .5), ('osmore_desembocadura', '2. Área de estudio', 'dónde queda y sus seis zonas', .3, .8), ('cuad_dic', '3. Metodología', 'cómo contamos y qué tan seguro es', .5, .6), ('dic25_rayadores_cerca', '4. Resultados', 'especies, seis turnos y diversidad', .7, .75), ('am_cauce', '5. Discusión', 'interpretación, amenazas y límites', .5, .4), ('ave_pelicano', '6. Conclusiones', 'línea base y recomendaciones', .5, .1)]
for i, (f, a, b, cx, cy) in enumerate(IN):
    x, y = .45 + (i % 3) * 4.17, 1.3 + (i // 3) * 2.98; s_ = .3 if i % 3 != 2 else 0; z = .3 if i % 3 else 0
    with d.paso('entra^', .4, con=.13 if i else None, junto=True): panel(f, [(x + z, y), (x + 4.05 + (.18 if i % 3 != 2 else 0), y), (x + 4.05 - (.12 if i % 3 != 2 else 0), y + 2.8), (x, y + 2.8)], cx, cy, a); rect(x + .15, y + 1.88, 3.7, .8, BL, 2.5); n(x + .25, y + 1.86, 3.6, a, 25, ROJO, b=True); n(x + .25, y + 2.3, 3.6, b, 16)
# ===== 3 =====
# 2 por qué aquí
nueva('raya', ('morph', 1.6)); logos(); tit('1.1', 'Contexto')
foto('osmore_desembocadura', 7.0, 1.75, 5.7, 4.0, 2, .55, .6, v='portada', ci=None); cinta(9.2, 1.6, 1.3, -3)
n(7.05, 5.95, 5.6, ['En pleno desierto, el río deja un humedal', 'con agua dulce, comida y descanso'], 23, TI)
L = [('En el valle bajo de Ilo', '78 especies', 'Caira Fernández, 2014'), ('En la playa Pozo Lizas', '28 especies', 'Pizarro-Neyra, 2015'), ('En la desembocadura', 'ningún conteo publicado*', '')]
for i, (a, b, c) in enumerate(L):
    y = 1.62 + i * 1.5
    with d.paso('barre>', .45): n(1.05, y, 5.8, a, 27, NE); n(1.05, y + .48, 5.8, b, 34, TI if i < 2 else CT[3], b=True)
    if c: n(4.1, y + .6, 2.8, c, 17, GR)
with d.paso('barre>', .4): n(1.05, 5.95, 5.6, '* que hayamos encontrado', 17, GR); d.subraya(1.05, 5.82, 5.1, CT[3], .07, 4)
# ===== 4 =====
# 3 normas
nueva('cuadro', ('empuje<', 1.0)); logos(); tit('1.2', 'Marco legal e institucional')
R = [('Ley 28611', 'los humedales son ecosistemas frágiles'), ('Ley 27446 (SEIA)', 'evaluación ambiental antes de una obra'), ('Ley 29763', 'protege la fauna silvestre, con sus aves'), ('D. S. 004-2014-MINAGRI', 'el pelícano peruano está En Peligro'), ('D. S. 004-2015-MINAM', 'Estrategia Nacional de Humedales'), ('D. S. 004-2017-MINAM', 'calidad del agua (ECA), categoría 4'), ('D. S. 006-2021-MINAM', 'planes de gestión e Inventario Nacional')]
for i, (a, b) in enumerate(R):
    y = 1.42 + i * .76
    with d.paso('barre>', .3, espera=.05): n(.95, y, 3.5, a, 21, CT[2] if i != 3 else CT[3], b=True); n(4.3, y, 5.2, b, 21, NE)
    d.plumon([(.95, y + .63), (9.1, y + .62)], 'B9C6D1', .02, i, False)
foto('dic25_pelicanos', 9.45, 2.2, 3.4, 3.2, 3, .0, .5, 'Pelícanos peruanos, 25 de diciembre')
n(9.4, 5.6, 3.5, ['Pelícano frente a la', 'playa, 25 de diciembre'], 20, TI, 2)
# ===== 5 =====
# 4 objetivos: contactos de fotos
nueva('verde', ('empuje<', 1.0), '0E6B57'); logos(); tit('1.3', 'Objetivos'); n(.95, 1.12, 10, 'Hacer la línea base: la primera medida de las aves del lugar', 25, AM)
O = [('ave_ostrero', ['Cuántas especies', 'y cuántas aves'], .5), ('dic25_bandada_mixta', ['Qué tan variadas', 'son en cada turno'], .5), ('puente_noche', ['Dónde están, qué comen', 'y dónde duermen'], .4), ('dic4_pelicanos', ['Cuáles migran y', 'qué las amenaza'], .3), ('cuad_dic', ['Cómo seguir', 'contando igual'], .5)]
for i, (f, t, cx) in enumerate(O):
    x, y = [(1.0, 1.95), (5.0, 1.8), (9.0, 1.95), (2.95, 4.6), (7.05, 4.65)][i]
    with d.paso('entra^', .5, con=.15 if i else None, junto=True): papel(x, y, 3.55, 2.55, rot=(-1.5, 1, -1, 1.5, -1)[i]); d.enc(nit(f), x + .13, y + .13, 3.29, 1.68, cx, .02 if i in (0, 3) else .5, ' '.join(t)); n(x + .15, y + 1.78, 3.4, t, 20, NE, inter=.8)
# ===== 6 =====
# 5 mapa
nueva('lisa', ('funde', .9)); logos(); tit('2.1', 'Ubicación y zonas de estudio'); mp = MAT + 'mapas/mapa_informe_v6.png'; mw, mh = 7.75, 5.53
papel(.92, 1.3, mw + .16, mh + .16, rot=0); d.s.shapes.add_picture(mp, I(1.0), I(1.38), I(mw), I(mh))
Z = [(2.33, .29, 'Muro del malecón', 'al norte de la laguna'), (2.6, .47, 'Laguna', 'entre la playa y el puente vehicular'), (3.8, .455, 'Barraje', 'la losa entre los dos puentes'), (5.0, .5, 'Río arriba del puente', 'el puente del tren, de vigas naranjas'), (1.05, .33, 'Cauce', 'la salida del río al mar'), (1.5, .8, 'Playa', 'arena y canto rodado')]
PT = [(2.62, 2.53), (3.42, 3.62), (4.62, 3.84), (5.5, 3.96), (2.2, 3.22), (2.75, 5.8)]
for i, (_, _, a, b) in enumerate(Z):
    y = 1.5 + i * .88; c = CT[i]
    with d.paso('zoom', .25, espera=.05):
        q = d.s.shapes.add_shape(SH.OVAL, I(PT[i][0] - .21), I(PT[i][1] - .21), I(.42), I(.42)); q.fill.solid(); q.fill.fore_color.rgb = rgb(c); q.line.color.rgb = rgb(BL); q.line.width = Pt(1.5); d.limpia(q); n(PT[i][0] - .3, PT[i][1] - .235, .6, str(i + 1), 19, BL, al='c', b=True)
    with d.paso('barre>', .25, con=.1): n(9.1, y, 4.1, f'{i + 1}. {a}', 25, c, b=True); n(9.42, y + .42, 3.8, b, 17, NE)
fuente('Mapa del informe del grupo. E: estación; P: punto de foto. Laguna, barraje y muro, aproximados. Base: OpenStreetMap', tam=14)
# ===== 7 =====
# 7 cómo contamos
nueva('cuadro', ('empuje<', .8)); logos(); tit('3.1', 'Técnicas de muestreo')
foto('cuad_dic', 5.75, 1.5, 6.9, 5.2, 1, alt='Foto de la laguna con cuadrícula, 21 de diciembre', lado='i')
P7 = [('Varias fotos por zona', 'desde dos puntos fijos y caminando'), ('Las partimos en 12 cuadros', 'para no contar un ave dos veces'), ('No sumamos fotos', 'vale el máximo de cada grupo'), ('Comparamos 3 zonas', 'las que contamos en los seis turnos')]
for i, (a, b) in enumerate(P7):
    y = 1.45 + i * 1.07
    with d.paso('barre>', .4): n(.95, y, 4.8, f'{i + 1}. {a}', 25, CT[2], b=True); n(1.3, y + .45, 4.5, b, 20, NE)
with d.paso('funde', .4): papel(.95, 5.78, 4.55, 1.12, AM, -1); n(1.08, 5.86, 4.4, ['En diciembre nos ayudó una herramienta', 'de inteligencia artificial. Los resultados', 'los revisamos nosotros.'], 17.5, NE, -1, inter=.82)
with d.paso('rueda', .6): d.ovalo(5.85, 3.55, 5.3, 1.35, CT[3], .07, 5)
# ===== 8 =====
# 8 certeza
nueva('lisa', ('empuje<', 1.0)); logos(); tit('3.1', 'Certeza de cada dato')
C = [('dic25_garza_huaco', 'Exacto', ['se distingue cada ave:', 'esta garza y el huaco'], .3), ('dic25_rio_arriba', 'Aproximado', ['alguna puede quedar', 'oculta: 6 en total'], .5), ('dic4_laguna', 'Estimado', ['grupo denso o lejano:', '~300 gaviotas, ±25 %'], .17), ('dic25_fila_lejos', 'Identificación probable', ['el número sí, la especie', 'por la silueta: 40 aves'], .4)]
for i, (f, a, b, cx) in enumerate(C):
    x, y = (.98, 6.9)[i % 2], (1.4, 4.12)[i // 2]
    with d.paso('entra^', .45, con=.2 if i else None, junto=True): papel(x, y, 5.55, 2.5, rot=(-.8, .7, .6, -.7)[i]); d.enc(nit(f), x + .12, y + .12, 2.45, 2.26, cx, .5, a); (d.ovalo(x + .2, y + .85, 2.25, .5, 'FF9A3D', .05, 3) if i == 3 else None)
    with d.paso('barre>', .3, con=.25): n(x + 2.68, y + .15, 2.95, a.split() if ' ' in a else a, 25, CT[i], b=True); n(x + 2.68, y + (1.05 if ' ' in a else .75), 2.95, b, 18.5, NE)
n(.98, 6.82, 11.7, 'Lo dudoso no se suma: el 21 de diciembre quedaron fuera tres aves oscuras.', 20, CT[3])
# ===== 9 =====
# 6 calendario
nueva('punto', ('empuje^', 1.0)); logos(); tit('3.2', 'Esfuerzo: los seis turnos')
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
# ===== 10 =====
# 9 margen de error
nueva('mili', ('empuje<', 1.0)); logos(); tit('3.5', 'Control de calidad: doble conteo')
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
# ===== 11 =====
# 10 la luz engaña
nueva('negra', ('negro', 1.0), '171B20'); logos(); tit('3.5', 'Control de calidad: la luz')
foto('dic4_contraluz', .95, 1.35, 7.2, 2.15, -1, alt='4 de diciembre a contraluz', ci=None); foto('dic4_laguna', .95, 4.0, 7.2, 2.15, .8, alt='El mismo grupo con más luz', ci=None)
n(1.0, 3.53, 7, '4 dic, a contraluz: parecían gallinetas', 21, AM); n(1.0, 6.32, 7, 'El mismo grupo con más luz: eran gaviotas', 21, AM)
foto('dic25_fila_lejos', 8.6, 1.55, 4.1, 2.45, 1.5, .4, .35, 'Fila de aves oscuras, 25 de diciembre', ci=None)
with d.paso('rueda', .6): d.ovalo(8.85, 2.15, 3.2, .55, CT[0], .06, 3)
with d.paso('barre>', .5): n(8.6, 4.1, 4.5, '25 dic: unas 40 aves oscuras', 24, 'FFB37A', b=True)
with d.paso('barre>', .5): n(8.6, 4.58, 4.55, ['Rayadores, identificación probable:', 'esa mañana no hubo foto de cerca.', 'Por la tarde, en el mismo sitio, se', 'vieron 69 rayadores bien claros.'], 20, BL)
with d.paso('barre>', .4): n(8.6, 6.1, 4.5, ['Si fueran gaviotas, el total sería', 'igual, pero la diversidad bajaría.'], 20, AM)
# ===== 12 =====
# 11 residentes
nueva('cuadro', ('empuje<', .8)); logos(); tit('4.1', 'Riqueza: 14 especies residentes')
A = [('dic25_garza', 'Garza nívea', .5, .2), ('dic4_garza_azul', 'Garza azul', .5, .0), ('dic4_huaco', 'Huaco común', .5, .5), ('ave_cormoran', 'Cormorán', .5, .5), ('ave_pelicano', 'Pelícano peruano', .5, .05), ('ave_gallineta', 'Gallineta común', .5, .5), ('ave_gallareta', 'Gallareta andina', .5, .5), ('ave_pato_colorado', 'Pato colorado', .5, .5), ('ave_pato_gargantilla', 'Pato gargantilla', .5, .5), ('ave_gaviota_gris', 'Gaviota gris', .5, .5), ('ave_gaviota_dominicana', 'Gaviota dominicana', .5, .5), ('ave_gaviota_belcher', 'Gaviota de Belcher', .5, .5), ('ave_ostrero', 'Ostrero americano', .5, .02), ('ave_gallinazo', ['Gallinazo cabeza roja'][0], .5, .5)]
for fi in range(3):
    m = d.marca(); fila = A[fi * 5:fi * 5 + 5]
    for j, (f, t, cx, cy) in enumerate(fila): tarjeta(.95 + j * 2.4, 1.4 + fi * 1.86, 2.27, 1.78, f, t, TI, cx, cy, tam=15.5)
    g = d.grupo(m, f'Fila {fi + 1}'); d.anima(g, 'entra^', .5, con=.25 if fi else None)
n(10.62, 5.35, 2.3, ['11 familias', 'y 7 órdenes'], 24, CT[3], -3, b=True)
# ===== 13 =====
# 12 visitantes
nueva('punto', ('empuje<', 1.0)); logos(); tit('4.1', 'Riqueza: las otras 6 especies')
B = [('dic25_rayadores_cerca', 'Rayador negro', 'visitante de la costa', 1.0, 1.4, 5.1, 3.2, .7, .75, 3, -1), ('dic4_franklin_cerca', 'Gaviota de Franklin', 'migra del norte; por confirmar', 6.35, 1.45, 3.2, 2.7, .5, .5, 2, 1), ('ave_zarapito', 'Zarapito trinador', 'migra desde el hemisferio norte', 9.8, 1.5, 3.1, 2.65, .5, .5, 2, -1), ('ave_vuelvepiedras', 'Vuelvepiedras', 'migra desde el hemisferio norte', 1.0, 4.85, 2.9, 2.4, .5, .5, 2, 1), ('ave_gaviota_andina', 'Gaviota andina', 'baja de la sierra', 4.15, 4.8, 2.9, 2.4, .5, .5, 4, -1), ('ave_paloma', 'Paloma doméstica', 'introducida', 7.3, 4.5, 2.9, 2.4, .5, .0, 0, 1)]
for i, (f, a, b, x, y, w, h, cx, cy, c, r) in enumerate(B):
    with d.paso('entra^', .45, con=.18 if i else None, junto=True): papel(x, y, w, h, rot=r); d.enc(nit(f), x + .1, y + .1, w - .2, h - .95, cx, cy, a); n(x + .1, y + h - .84, w - .15, a, 20 if i else 25, CT[c], b=True); n(x + .1, y + h - (.45 if i else .42), w - .15, b, 14.5 if i else 18, NE)
with d.paso('funde', .4): n(10.45, 4.55, 2.6, ['En octubre salieron', '18 especies.', 'Diciembre sumó dos:', 'la gaviota de Franklin', 'y el rayador negro.'], 19.5, TI)
# ===== 14 =====
# 13 conservación
nueva('raya', ('empuje<', 1.0)); logos(); tit('4.1', 'Riqueza: especies por cuidar')
foto('ave_pelicano', 1.05, 1.5, 3.9, 3.1, -2, alt='Pelícano peruano, octubre'); n(5.25, 1.35, 6, 'Pelícano peruano', 30, CT[3], b=True); n(5.25, 1.92, 7.6, ['En Peligro en el Perú, Casi Amenazado en la lista mundial', 'Lo vimos en 4 de los 6 turnos:'], 21, NE)
for i, v in enumerate(['1', 'no', '2', '1', 'no', '5']):
    x = 5.25 + i * 1.22
    with d.paso('zoom', .2, espera=.02): papel(x, 2.95, 1.1, 1.12, 'FFFFFF' if v == 'no' else CT[i]); n(x, 2.95, 1.1, ['12-13 oct', '27 oct', '4 dic', '21 dic', '25 m.', '25 t.'][i], 14, GR if v == 'no' else BL, al='c'); n(x, 3.25, 1.1, v, 30, GR if v == 'no' else BL, al='c', b=v != 'no')
n(5.25, 4.15, 7.8, 'El 4 de diciembre, además, uno muerto', 18, GR)
foto('ave_vuelvepiedras', 1.05, 4.95, 2.35, 1.95, 1.5, alt='Vuelvepiedras'); n(3.6, 4.85, 3.4, 'Vuelvepiedras', 25, CT[2], b=True); n(3.6, 5.35, 3.3, ['Casi Amenazado en la', 'lista mundial desde 2024.', 'Uno, en octubre'], 19.5, NE)
foto('dic4_franklin_cerca', 7.35, 4.95, 2.35, 1.95, -1.5, alt='Gaviota de Franklin'); n(9.9, 4.85, 3.3, 'Gaviota de Franklin', 24, CT[0], b=True); n(9.9, 5.35, 3.2, ['Migratoria, la más', 'numerosa del sitio.', 'Falta que la confirme', 'un especialista'], 19.5, NE)
# ===== 15 =====
# turno 1
nueva('naranja', ('empuje<', .8)); logos(); tit('4.2', 'Abundancia. Turno 1: 12 y 13 de octubre')
panel('cuad_oct', [(.45, 1.3), (7.9, 1.3), (7.25, 5.2), (.45, 5.2)], .5, .75, 'La laguna, 12 de octubre'); narra(.65, 1.5, 4.0, ['6 a 9 de la mañana', 'en las 6 zonas'], AM, 21)
with d.paso('zoom', .35): estalla(4.6, 3.55, 2.7, 1.5, '319 aves', CT[0], 32)
panel('ave_pato_colorado', [(8.1, 1.3), (12.9, 1.3), (12.9, 3.75), (7.7, 3.75)], .5, .6, 'Patos colorados')
with d.paso('zoom', .3): globo(10.0, 1.4, 2.8, 1.05, ['¡Fuimos 95 patos!'], (9.5, 2.7), 20)
papel(7.55, 3.98, 5.35, 3.12); n(7.75, 4.0, 5, 'Dónde estaban', 23, CT[0], b=True)
for i, (a, v) in enumerate([('laguna', 105), ('barraje', 70), ('río arriba', 63), ('playa', 41), ('muro', 27), ('cauce', 13)]):
    y = 4.47 + i * .42; n(7.75, y, 1.6, a, 18)
    with d.paso('barre>', .2, espera=.02): caja(9.3, y + .06, v * .025, .27, CT[0])
    n(9.4 + v * .025, y, .8, str(v), 18)
papel(.45, 5.4, 6.85, 1.7); n(.6, 5.45, 6.7, ['150 gaviotas, 95 patos, 43 gallinetas y gallaretas'], 21, NE); n(.6, 5.83, 6.7, ['y 31 aves de otros grupos.', 'Casi todos los patos y gallinetas estaban en el', 'barraje y río arriba. Hubo 18 de las 20 especies.'], 19)
# ===== 16 =====
# turno 2
nueva(None, ('negro', .9)); d.enc(nit('garzas_cuadricula_oct'), 0, 0, 13.333, 7.5, .5, .45, 'Garzas en el cauce, 27 de octubre'); logos(); tit('4.2', 'Abundancia. Turno 2: 27 de octubre'); narra(.45, 1.3, 4.6, ['4 a 6 de la tarde. 4 zonas:', 'no se contó barraje ni muro'], AM, 21)
with d.paso('zoom', .35): globo(6.3, 1.45, 3.9, 1.25, ['¡Hoy ganamos nosotras!', 'Somos 30 garzas níveas'], (6.4, 3.45), 22)
with d.paso('zoom', .35): estalla(10.4, 2.6, 2.6, 1.5, '83 aves', CT[1], 32)
with d.paso('entra^', .4, junto=True): papel(.45, 5.25, 6.1, 1.85); n(.6, 5.3, 5.9, 'Quiénes', 23, CT[1], b=True); n(.6, 5.75, 5.9, ['27 gallinetas y gallaretas, 19 gaviotas,', '2 cormoranes, 2 huacos, 1 garza azul,', '1 pato y 1 zarapito'], 20)
with d.paso('entra^', .4, con=.15, junto=True): papel(6.8, 5.25, 6.1, 1.85); n(6.95, 5.3, 5.9, 'Dónde y qué pasó', 23, CT[1], b=True); n(6.95, 5.75, 5.9, ['51 en la laguna, 23 en el cauce, 8 en la', 'playa y 1 en los arbustos. Entre los puentes', 'ya había huellas de máquina'], 20)
# ===== 17 =====
# turno 3
nueva('azul', ('empuje<', .8)); logos(); tit('4.2', 'Abundancia. Turno 3: 4 de diciembre')
panel('dic4_laguna', [(.45, 1.3), (12.9, 1.3), (12.9, 4.0), (.45, 4.35)], .5, .5, 'La laguna, 4 de diciembre'); narra(.65, 1.5, 4.7, ['5 a 6 de la mañana. 4 zonas:', 'no se contó playa ni muro'], AM, 20)
with d.paso('zoom', .35): globo(8.7, 2.55, 3.9, 1.2, ['Somos unas 300 gaviotas,', 'casi todas de Franklin*'], (7.7, 2.6), 21)
with d.paso('zoom', .35): estalla(5.4, 3.35, 3.0, 1.45, 'unas 369 aves', CT[2], 27)
for i, (f, t, P_, cx, cy) in enumerate((('dic4_franklin_vuelo', 'salieron hacia el valle', [(.45, 4.6), (4.45, 4.5), (4.15, 6.45), (.45, 6.45)], .5, .3), ('dic4_pelicanos', '4 aves muertas ese día', [(4.7, 4.5), (8.75, 4.38), (8.45, 6.45), (4.4, 6.45)], .5, .25), ('dic4_perros', '4 perros sueltos', [(9.0, 4.38), (12.9, 4.27), (12.9, 6.45), (8.7, 6.45)], .7, .2))):
    with d.paso('entra^', .4, con=.15 if i else None, junto=True): panel(f, P_, cx, cy, t); w = ancho(t, 21) + .35; x = P_[3][0] + .15; rect(x, 5.95, w, .45, BL if i == 0 else 'FFB3CF', 2.5); n(x + .12, 5.95, w, t, 19.5, NE, b=True)
n(.45, 6.52, 12.5, ['También 23 gallinetas y gallaretas, 16 cormoranes, 13 patos y 17 aves más.'], 18, BL); n(.45, 6.82, 12.5, 'Laguna 356, río arriba 7, cauce 3 y barraje 3', 18, BL)
fuente('* Las que se pueden identificar en las fotos', c=BL, x=8.6, w=4.5, y=6.86, tam=14)
# ===== 18 =====
# turno 4
nueva('punto', ('empuje<', .8)); logos(); tit('4.2', 'Abundancia. Turno 4: 21 de diciembre')
panel('dic_rayadores', [(.45, 1.3), (8.3, 1.3), (7.4, 5.55), (.45, 5.55)], .5, .4, 'Rayadores y gaviotas, 21 de diciembre'); narra(.65, 1.5, 4.55, ['4 a 5 de la tarde. 5 zonas:', 'la playa, solo al anochecer'], AM, 20)
with d.paso('zoom', .35): globo(3.2, 4.15, 3.1, 1.1, ['Las oscuras somos', 'rayadores: unos 110'], (1.75, 3.65), 19)
with d.paso('zoom', .35): estalla(5.6, 1.45, 2.4, 1.5, ['unas 338', 'aves'], CT[3], 25)
panel('am_banistas_v6', [(8.5, 1.3), (12.9, 1.3), (12.9, 4.3), (7.85, 4.3)], .6, .05, 'Bañistas junto al banco del mar')
with d.paso('rueda', .5): d.ovalo(9.6, 1.65, 2.75, .8, AM, .07, 3)
with d.paso('zoom', .3): globo(8.6, 2.95, 3.4, 1.1, ['Con gente al lado, este', 'banco no tenía aves'], (10.7, 2.4), 19)
papel(7.75, 4.55, 5.15, 2.55); n(7.9, 4.6, 5, 'Quiénes', 23, CT[3], b=True); n(7.9, 5.05, 5, ['unas 190 gaviotas y 110 rayadores,', '20 cormoranes, 10 garzas,', '7 gallinetas y 1 pelícano'], 20); n(7.9, 6.12, 5, ['328 en la laguna, 5 en el barraje, 5 río', 'arriba. Cauce y muro: ninguna'], 18, CT[3])
papel(.45, 5.8, 6.85, 1.3); n(.6, 5.87, 6.7, ['Llegó el rayador negro, que no habíamos visto', 'en los turnos anteriores.'], 22)
# ===== 19 =====
# turno 5
nueva('morada', ('empuje<', .8)); logos(); tit('4.2', 'Abundancia. Turno 5: 25 de diciembre, mañana')
panel('dic25_playa', [(.45, 1.3), (6.6, 1.3), (6.1, 5.3), (.45, 5.3)], .6, .5, 'Playa, 25 de diciembre'); narra(.65, 1.5, 3.6, ['6:30 a 7 de la mañana', 'en las 6 zonas'], AM, 20)
with d.paso('zoom', .3): globo(1.0, 3.75, 3.6, 1.2, ['68 en la playa: 67', 'gaviotas y 1 cormorán'], (4.4, 2.85), 20)
panel('dic25_fila_lejos', [(6.85, 1.3), (12.9, 1.3), (12.9, 4.75), (6.4, 4.75)], .4, .3, 'Fila de aves oscuras')
with d.paso('rueda', .5): d.ovalo(6.95, 2.05, 5.0, .75, AM, .07, 3)
with d.paso('zoom', .3): globo(8.8, 3.1, 3.9, 1.35, ['¿Rayadores? Unos 40,', 'pero es probable: no', 'hubo foto de cerca'], (9.3, 2.65), 19)
with d.paso('zoom', .35): estalla(4.7, 4.1, 2.9, 1.5, 'unas 159 aves', CT[4], 26)
papel(.45, 5.6, 6.1, 1.5); n(.6, 5.65, 6, ['99 gaviotas, 40 rayadores probables,', '9 garzas níveas, 6 gallinetas probables', 'y 5 cormoranes'], 20.5)
papel(6.8, 5.6, 6.1, 1.5); n(6.95, 5.65, 6, ['84 en la laguna, 68 en la playa, 5 en el', 'barraje y 2 en el cauce. Río arriba y', 'muro: ninguna. El río corría turbio'], 20.5)
# ===== 20 =====
# turno 6
nueva('turquesa', ('empuje<', .8)); logos(); tit('4.2', 'Abundancia. Turno 6: 25 de diciembre, tarde')
panel('dic25_bandada_mixta', [(.45, 1.3), (7.6, 1.3), (6.9, 5.35), (.45, 5.35)], .5, .5, 'Rayadores y gaviotas de Franklin'); narra(.65, 1.5, 3.6, ['5:30 a 6:20 de la tarde', 'en las 6 zonas'], AM, 20)
with d.paso('zoom', .3): globo(3.9, 1.55, 3.2, 1.1, ['¡Ahora sí nos ven', 'bien! Somos 69'], (3.75, 3.35), 21)
with d.paso('zoom', .35): estalla(.7, 3.75, 2.9, 1.5, 'unas 211 aves', CT[5], 26)
for f, t, P_, cx, cy in (('dic25_patos', '9 patos, probable', [(7.85, 1.3), (10.4, 1.3), (10.1, 3.55), (7.45, 3.55)], .8, .3), ('dic25_pelicanos_dos', '5 pelícanos', [(10.65, 1.3), (12.9, 1.3), (12.9, 3.55), (10.35, 3.55)], .1, .5), ('dic25_ave_muerta', '1 ave muerta*', [(7.4, 3.8), (10.05, 3.8), (9.75, 6.0), (7.05, 6.0)], .4, .4), ('dic25_garza_huaco', 'garza y huaco', [(10.3, 3.8), (12.9, 3.8), (12.9, 6.0), (10.0, 6.0)], .3, .5)):
    with d.paso('entra<', .35, con=.13, junto=True): panel(f, P_, cx, cy, t); w = ancho(t, 19) + .3; x = P_[3][0] + .12; y = P_[3][1] - .52; rect(x, y, w, .42, BL, 2.25); n(x + .1, y, w, t, 17.5, NE, b=True)
papel(.45, 5.6, 6.35, 1.5); n(.6, 5.65, 6.2, ['102 gaviotas, 69 rayadores, 11 gallinetas,', '9 patos, 9 garzas, 5 cormoranes,', '5 pelícanos y 1 huaco'], 20.5)
papel(7.0, 6.2, 5.9, .9); n(7.15, 6.24, 5.7, ['Laguna 169, playa 21, río arriba 17,', 'barraje 3, cauce 1, muro 0'], 19.5)
fuente('* La gaviota de Franklin de encima está viva, con las alas caídas', c=BL, y=7.15, tam=13)
# ===== 21 =====
# 23 dos totales
nueva('mili', ('empuje<', .8)); logos(); tit('4.2', 'Abundancia: turnos comparables'); Y0 = 5.55; E = 3.35 / 380
for i in range(6):
    x = 1.35 + i * 1.42; a, b = TODO[i], COM[i]
    with d.paso('barre^', .3, espera=.02): q = d.garabato(x, Y0 - a * E, .5, a * E, 'AEB8C0', .07, .13, i); n(x - .3, Y0 - a * E - .47, .95, str(a), 20, GR, al='c')
    with d.paso('barre^', .3, con=.1): d.garabato(x + .58, Y0 - b * E, .5, b * E, CT[i], .07, .13, i + 9); n(x + .37, Y0 - b * E - .47, .95, str(b), 20, CT[i], al='c', b=True)
    n(x - .2, Y0 + .06, 1.5, SEIS[i], 17, NE, al='c')
d.plumon([(1.15, Y0 + .03), (9.75, Y0)], NE, .04, 2, False)
with d.paso('funde', .4): papel(10.0, 1.5, 3.0, 1.75, 'E4E9ED', 1); n(10.12, 1.52, 2.85, 'En gris', 24, GR, 1, b=True); n(10.12, 1.98, 2.85, ['todas las aves del turno,', 'en las zonas que se', 'contaron ese día'], 18, NE, 1)
with d.paso('funde', .4): papel(10.0, 3.6, 3.0, 1.95, AM, -1); n(10.12, 3.62, 2.85, 'En color', 24, CT[3], -1, b=True); n(10.12, 4.08, 2.85, ['solo laguna, cauce y río', 'arriba: las tres zonas que', 'se contaron en los seis', 'turnos'], 18, NE, -1)
with d.paso('barre>', .4): n(1.15, 6.05, 11.8, ['El 4 y el 21 de diciembre hubo entre 1,8 y 2 veces las aves', 'de la mañana de octubre.'], 21, TI)
foto('dic4_franklin_vuelo', 10.15, 5.75, 2.7, 1.4, 1.2, .5, .25, 'Gaviotas en vuelo', ci=None)
# ===== 22 =====
# 24 grupos
nueva('lisa', ('empuje<', 1.0)); logos(); tit('4.2', 'Abundancia por grupos')
GRU = [('gaviotas', '4FA3E3', [96, 18, 300, 190, 32, 86]), ('rayadores', '20262C', [0, 0, 0, 110, 40, 69]), ('patos', 'F26A1B', [50, 1, 13, 0, 0, 9]), ('gallinetas y gallaretas', '12964A', [18, 27, 23, 3, 6, 11]), ('garzas y huaco', 'F2B705', [5, 26, 12, 9, 4, 7]), ('cormoranes', '7440D6', [10, 2, 16, 20, 4, 5]), ('pelícano y paloma', 'B0B8BF', [2, 0, 2, 1, 0, 0])]
for i in range(6):
    y = 1.45 + i * .72; x = 2.7; n(.95, y + .03, 1.75, SEIS[i], 21, NE, b=True)
    m = d.marca()
    for _, c, L in GRU:
        w = L[i] * .0235
        if L[i]: caja(x, y, w, .52, c); (n(x, y + .04, w, str(L[i]), 18, BL if c not in ('F2B705', '4FA3E3') else NE, al='c') if w > .42 else None); x += w
    d.anima(d.grupo(m, 'Barra ' + SEIS[i]), 'barre>', .45, espera=.03); n(x + .08, y + .04, 1.2, str(COM[i]), 21, NE, b=True)
for i, (a, c, _) in enumerate(GRU): x, y = .98 + (i % 3) * 2.6, 5.72 + (i // 3) * .4; caja(x, y + .11, .26, .2, c); n(x + .34, y - .01, 2.6, a, 17, NE)
foto('dic_franklin', 8.75, 4.45, 3.9, 2.2, 1.5, .5, .5, 'Gaviotas en la laguna, 21 de diciembre')
fuente('Aves en laguna, cauce y río arriba. Los 40 rayadores y las 6 gallinetas de la mañana del 25, y los 9 patos de esa tarde, son identificación probable', tam=14)
# ===== 23 =====
# 22 dónde
nueva('lisa', ('funde', .8)); logos(); tit('4.4', 'Distribución por zonas')
D_ = [('Laguna', [105, 51, 356, 328, 84, 169]), ('Cauce', [13, 23, 3, 0, 2, 1]), ('Río arriba', [63, 0, 7, 5, 0, 17]), ('Barraje', [70, None, 3, 5, 5, 3]), ('Playa', [41, 8, None, 'a', 68, 21]), ('Muro', [27, None, None, 0, 0, 0])]
ave('rayador_ilo', 1.1, 1.4, 1.2, .7)
for j in range(6): caja(2.75 + j * 1.68, 1.4, 1.6, .72, CT[j]); n(2.75 + j * 1.68, 1.42 if j > 3 else 1.5, 1.6, [FE[j].replace(',', '').replace('25 dic ', '25 dic ')] if j < 4 else ['25 dic', FE[j].split(', ')[1]], 19 if j < 4 else 15.5, BL, al='c', b=True)
for i, (a, L) in enumerate(D_):
    y = 2.22 + i * .74; n(.95, y + .1, 1.75, a, 22, NE, b=i < 3)
    with d.paso('barre>', .4, espera=.02):
        for j, v in enumerate(L):
            x = 2.75 + j * 1.68
            if v is None: n(x, y + .16, 1.6, 'no se contó', 15, GR, al='c')
            elif v == 'a': n(x, y + .16, 1.6, 'solo al anochecer', 14, GR, al='c')
            else:
                k = min(1, (v / 330) ** .5) if v else 0; h = tuple(int(255 - (255 - w) * (.08 + .85 * k)) for w in (22, 79, 163)); caja(x, y, 1.6, .66, '%02X%02X%02X' % h if v else 'F1F3F5'); n(x, y + .09, 1.6, str(v), 22, BL if k > .65 else NE, al='c', b=True)
d.plumon([(2.68, 2.18), (12.8, 2.16), (12.82, 4.42), (2.66, 4.44), (2.68, 2.1)], CT[0], .06, 3, False)
with d.paso('barre>', .5): n(.95, 6.68, 12.2, 'El recuadro marca las tres zonas que contamos en los seis turnos: con esas comparamos.', 20.5, CT[0], b=True)
fuente('El 27 de octubre se contó además un huaco en la orilla con arbustos. El color crece con el número de aves', tam=14)
# ===== 24 =====
# 25 Shannon
nueva('mili', ('empuje<', 1.0)); logos(); tit('4.5', 'Índice de Shannon'); H = [1.26, 1.35, .76, 1.01, 1.20, 1.26]; PG = ['53 %', '36 %', '82 %', '57 %', '47 %', '46 %']
X = lambda i: 2.0 + i * 1.95; Y = lambda v: 5.05 - (v - .6) * 4.2
for v in (.6, .8, 1.0, 1.2, 1.4): n(.92, Y(v) - .2, .65, f'{v:.1f}'.replace('.', ','), 15, GR, al='r')
with d.paso('barre>', 1.4): d.plumon([(X(i), Y(H[i])) for i in range(6)], TI, .07, 4, False)
for i in range(6):
    with d.paso('zoom', .22, con=.12 if i else -.9 if False else .1):
        q = d.s.shapes.add_shape(SH.OVAL, I(X(i) - .17), I(Y(H[i]) - .17), I(.34), I(.34)); q.fill.solid(); q.fill.fore_color.rgb = rgb(CT[i]); q.line.color.rgb = rgb(BL); q.line.width = Pt(2); d.limpia(q)
    n(X(i) - .8, Y(H[i]) + (-.75 if i != 2 else .15), 1.6, f'{H[i]:.2f}'.replace('.', ',') + ('*' if i == 4 else ''), 26, CT[i], al='c', b=True); n(X(i) - .95, 5.2, 1.9, SEIS[i], 18, NE, al='c'); n(X(i) - .95, 5.95, 1.9, PG[i], 23, NE, al='c', b=True)
n(.95, 5.62, 9, 'Parte de las aves que son del grupo más numeroso:', 18, GR)
ave('franklin', 4.0, 4.1, 1.2, .8)
with d.paso('zoom', .3): globo(1.75, 3.0, 2.35, 1.0, ['¡Llegamos unas', '300 juntas!'], (4.2, 4.5), 18)
with d.paso('barre>', .4): n(.95, 6.48, 12, 'Shannon mide qué tan repartidas están. Menos diversidad no es un humedal vacío.', 21, TI)
fuente('Shannon en nats, tres zonas comunes. * Si las 40 aves probables fueran gaviotas, sería 0,62. Los seis valores son bajos (Velazco Castro et al., 2022)', tam=14)
# ===== 25 =====
# 26 los demás índices, en seis gráficos chicos
nueva('naranja', ('empuje<', .8), 'F26A1B'); logos(); tit('4.5', 'Otros índices de diversidad')
IX = [('Riqueza', 'cuántos grupos de aves hay', [8, 7, 8, 6, 5, 6], 0), ('Simpson (1 - D)', 'que dos aves sean de otro grupo', [.63, .70, .32, .56, .64, .64], 2), ('Equidad de Pielou', 'qué tan parejos son los grupos', [.60, .69, .37, .57, .74, .70], 2), ('Riqueza de Margalef', 'grupos según el número de aves', [1.35, 1.39, 1.19, .86, .90, .96], 2), ('Dominancia', 'cuánto pesa el grupo mayor', [.53, .36, .82, .57, .47, .46], 2)]
for k, (a, b, L, dc) in enumerate(IX):
    x, y = .95 + (k % 3) * 4.05, 1.4 + (k // 3) * 2.8; m = d.marca(); papel(x, y, 3.85, 2.62, rot=(-.5, .4, -.4, .5, -.5)[k]); n(x + .15, y + .02, 3.6, a, 24, NE, b=True); n(x + .15, y + .47, 3.65, b, 16.5, GR); d.anima(d.grupo(m, a), 'entra^', .4, con=.12 if k else None)
    with d.paso('barre^', .35, con=.2):
        for i, v in enumerate(L): h_ = v / max(L) * 1.0; caja(x + .2 + i * .59, y + 2.2 - h_, .46, h_, CT[i]); n(x + .08 + i * .59, y + 1.86 - h_, .7, f'{v:.{dc}f}'.replace('.', ','), 14, NE, al='c')
    for i, t in enumerate(('12o', '27o', '4d', '21d', '25m', '25t')): n(x + .08 + i * .59, y + 2.2, .7, t, 12.5, GR, al='c')
ave('franklin', 9.2, 4.15, 1.4, .95)
with d.paso('barre>', .5): n(9.15, 5.25, 4.0, ['El 4 de diciembre hubo 8', 'grupos, igual que el 12 y 13', 'de octubre, pero uno solo', 'era el 82 % de las aves.'], 20, BL, b=True)
fuente('Tres zonas comunes. o: octubre; d: diciembre; m y t: mañana y tarde del 25. Todos los índices, en la Tabla 9 del informe', c=BL)
# ===== 26 =====
# 26 qué diferencias son reales
nueva('negra', ('negro', 1.0), '171B20'); logos(); tit('4.6', 'Comparación entre turnos'); MINI = [('cuad_oct', .5, .75), ('garzas_cuadricula_oct', .5, .5), ('dic4_franklin_vuelo', .4, .4), ('dic_rayadores', .5, .3), ('dic25_fila_cerca', .5, .9), ('dic25_bandada_mixta', .5, .5)]
PO = [(1.0, 1.6), (1.0, 4.45), (4.0, 1.45), (6.6, 3.0), (4.0, 4.75), (6.6, 5.0)]; PO = [(1.0, 1.55), (1.0, 4.6), (4.1, 1.75), (4.1, 4.75), (7.1, 1.7), (7.1, 4.55)]; CE_ = [(x + .95, y + .75) for x, y in PO]
with d.paso('barre>', .9):
    for a, b in ((0, 2), (1, 2), (1, 3), (2, 3), (2, 4), (2, 5), (3, 5)): d.plumon([CE_[a], CE_[b]], 'E5302B', .055, a + b, False)
for i, (f, cx, cy) in enumerate(MINI): x, y = PO[i]; d.pegada(nit(f), x, y, 1.9, 1.5, (-2, 1.5, 1, -1, 2, -2)[i], .07, cx, cy, alt=SEIS[i]); n(x - .1, y + 1.6 if i != 2 else y - .45, 2.2, SEIS[i] + ': ' + f'{H[i]:.2f}'.replace('.', ',') + ('*' if i == 4 else ''), 17, BL, al='c', b=True)
with d.paso('barre>', .4): n(9.45, 1.45, 3.8, ['El hilo rojo une turnos con', 'diversidad distinta'], 21, 'FF8A80', b=True)
with d.paso('barre>', .4): n(9.45, 2.45, 3.8, ['Frente a octubre: el 4 de', 'diciembre difiere de los dos', 'turnos; el 21, solo del 27.'], 20, BL)
with d.paso('barre>', .4): n(9.45, 3.8, 3.8, ['Los dos del 25 no difieren', 'de octubre. Eso no prueba', 'que sean iguales.'], 20, BL)
with d.paso('barre>', .4): n(9.45, 5.15, 3.8, ['Si las 40 aves oscuras de esa', 'mañana fueran gaviotas, su', '1,20* bajaría a 0,62 y sí sería', 'menos diversa que octubre.'], 20, AM)
fuente('Prueba t de Hutcheson, 15 comparaciones, nivel corregido 0,0033. La diferencia entre el 4 y el 21 es la menos firme', c='C9D2D8', tam=14)
# ===== 27 =====
# 27 qué comen
nueva('amarilla', ('empuje<', .8), 'FFD43B'); logos(); tit('4.7', 'Gremios tróficos: qué comen'); PZ = [9, 38, 8, 42, 56, 43]
foto('dic25_garza_huaco', .95, 1.45, 3.7, 4.5, -1.5, .4, .5, 'Garza nívea y huaco juvenil junto al barraje', ci=None); n(.95, 6.1, 3.9, ['Garza y huaco esperando', 'junto a la caída del barraje'], 19, NE)
for fila, (tt, ii) in enumerate((('Por la mañana', (0, 2, 4)), ('Por la tarde', (1, 3, 5)))):
    y = 1.5 + fila * 2.35; n(5.1, y - .08, 5, tt, 26, NE, b=True)
    for j, i in enumerate(ii):
        yy = y + .5 + j * .56; n(5.1, yy, 1.5, SEIS[i], 19, NE); caja(6.65, yy + .1, 5.0, .3, 'FFF4C2')
        with d.paso('barre>', .3, espera=.02): d.plumon([(6.8, yy + .25), (6.5 + PZ[i] * .05, yy + .25)], '0B6E99', .3, i, False)
        n(11.75, yy, 1.6, f'{PZ[i]} %' + ('*' if i == 4 else ''), 22, NE, b=True)
with d.paso('barre>', .4): n(5.1, 6.05, 8, ['* Probable: si las aves oscuras fueran gaviotas, sería 9 %.', 'Contamos garzas, huaco, rayador, cormorán y pelícano; las', 'gaviotas comen de todo. Dieta general, no medida en campo.'], 18, NE)
# ===== 28 =====
# anochecer: toma y llegada
nueva('negra', ('negro', 1.0)); logos(); tit('4.8', 'Uso del sitio al anochecer')
d.nombre(foto('am_banistas_v6', .45, 1.35, 9.0, 5.7, 0, .5, .05, 'Bañistas junto al banco del mar'), 'marT'); d.ovalo(4.6, 2.35, 4.5, 1.0, AM, .08, 3); globo(9.0, 3.3, 4.0, 1.7, ['21 de diciembre, tarde:', 'gente al lado y ningún', 'ave en el banco del mar'], (7.6, 3.3), 21); d.toma(2.8)
K[0] -= 1; nueva('negra', ('morph', 1.5)); logos(); tit('4.8', 'Uso del sitio al anochecer')
d.nombre(foto('am_banistas_v6', .45, 1.3, 6.1, 2.2, 0, .5, .08, 'Banco del mar por la tarde'), 'marT'); foto('mar_noche', 6.8, 1.3, 6.1, 2.2, 0, .5, .5, 'Banco del mar al anochecer'); foto('puente_tarde', .45, 3.8, 6.1, 2.0, 0, .5, .5, 'Banco del puente por la tarde'); foto('puente_noche', 6.8, 3.8, 6.1, 2.0, 0, .5, .5, 'Banco del puente al anochecer')
narra(.6, 2.95, 4.5, 'Banco del mar, con gente: 0', BL, 20); narra(.6, 5.25, 4.9, 'Banco del puente, tarde: ~330', BL, 20)
with d.paso('zoom', .3): narra(6.95, 2.95, 4.9, 'A las 6:45, sin gente: ~320', AM, 20)
with d.paso('zoom', .3): narra(6.95, 5.25, 3.7, 'A las 6:46: ~390', AM, 20)
with d.paso('zoom', .35): estalla(10.4, 4.55, 2.6, 1.4, ['de ~330', 'a ~710'], ROJO, 24)
n(.45, 6.0, 12.4, ['Los datos indican que la laguna funciona como dormidero.', 'Lo del banco del mar coincide, no está probado: también cambió la hora.'], 21, BL)
fuente('21 de diciembre. Estimados ±25 %. En la playa había otra bandada de unas 300 gaviotas; no se suma', c='D6D8F5', y=7.0)
# ===== 29 =====
# río
nueva('raya', ('empuje<', .8)); logos(); tit('4.9', 'Cambio del agua y del hábitat')
for i, (a, t, P_, cy) in enumerate([('rio_laguna_21', '21 dic: quieta y con algas', [(.45, 1.3), (6.75, 1.3), (6.45, 3.75), (.45, 3.75)], .55), ('rio_laguna_25', '25 dic: turbia y con corriente', [(7.0, 1.3), (12.9, 1.3), (12.9, 3.75), (6.7, 3.75)], .3), ('rio_puentes_21', '21 dic: charcos', [(.45, 4.0), (6.45, 4.0), (6.75, 6.35), (.45, 6.35)], .55), ('rio_puentes_25', '25 dic: agua sobre la losa (otro ángulo)', [(6.7, 4.0), (12.9, 4.0), (12.9, 6.35), (7.0, 6.35)], .55)]):
    if i % 2:
        with d.paso('barre>', .6): panel(a, P_, .5, cy, t); narra(P_[3][0] + .2, P_[3][1] - .62, ancho(t, 20) * 1.12 + .5, t, AM, 19)
    else: panel(a, P_, .5, cy, t); narra(P_[3][0] + .2, P_[3][1] - .62, ancho(t, 20) * 1.12 + .5, t, BL, 19)
with d.paso('zoom', .35): estalla(5.35, 2.05, 2.7, 1.35, '¡4 días!', ROJO, 28)
n(.45, 6.48, 12.5, 'Causa probable: crecida por lluvias aguas arriba. No medimos el caudal ni la turbidez.', 22)
fuente('Arriba, la laguna; abajo, entre los puentes. Radio Uno (24 dic 2026) y Nomberto (La República, 26 dic 2026) informaron la crecida', y=6.98)
# ===== 30 =====
# rayador
nueva(None, ('negro', 1.0)); d.nombre(d.enc(nit('dic25_rayadores_cerca'), 0, 0, 13.333, 7.5, .6, .75, 'Rayadores negros, 25 de diciembre'), 'ray'); logos(); tit('4.10', 'Especies de interés: el rayador negro')
narra(.45, 1.25, 6.3, ['Unos 110 el 21 de diciembre; el 25, unos', '40 probables en la mañana y 69 en la tarde'], AM, 20)
for t, x, y, w, h, a in ((['lomo negro'], .5, 2.75, 2.5, .8, (2.4, 4.3)), (['frente y vientre', 'blancos'], 3.9, 5.7, 3.1, 1.15, (3.05, 5.15)), (['pico rojo de', 'punta negra'], 8.3, 2.1, 2.9, 1.15, (10.85, 4.25))):
    with d.paso('zoom', .3, espera=.1): globo(x, y, w, h, t, a, 22)
# ===== 31 =====
# 29 época
nueva('punto', ('morph', 1.6)); logos(); tit('5.1', 'Interpretación: el rayador')
XM = lambda m: 3.6 + m * 1.13
for j, m_ in enumerate(['set', 'oct', 'nov', 'dic', 'ene', 'feb', 'mar', 'abr']): n(XM(j), 1.4, 1.1, m_, 21, NE, al='c')
with d.paso('funde', .4): caja(XM(4), 1.95, XM(8) - XM(4), 2.75, 'E6F4FB'); n(XM(4), 4.72, XM(8) - XM(4), 'aquí todavía no hemos ido', 21, CT[3], al='c', b=True)
for i, (a, x0, x1, c) in enumerate((('rayador_ilo', 0, 7.8, '20262C'), ('franklin', .7, 6.5, '4FA3E3'), ('zarapito', 0, 6.85, 'C98B3C'))):
    y = 2.35 + i * .92; ave(a, 1.0, y - .38, 1.05, .72); n(2.1, y - .26, 1.5, ['rayador', 'Franklin', 'playeras*'][i], 20, NE)
    with d.paso('barre>', .5, con=.2 if i else None): d.plumon([(XM(x0) + .15, y), (XM(x0) + (x1 - x0) * .6, y + .02), (XM(x1) - .15, y)], c, .3, i)
for q, i in ((1.38, 0), (1.87, 1), (3.12, 2), (3.65, 3), (3.78, 4), (3.86, 5)):
    with d.paso('barrev', .18): d.plumon([(XM(q), 1.85), (XM(q) + .02, 4.75)], CT[i], .06, i, False)
n(3.6, 4.72, 4, 'nuestros seis turnos', 21, NE, al='c')
d.viaja(d.pegada(nit('dic25_rayadores_cerca'), .95, 5.2, 2.6, 1.75, -2, .07, .6, .75, alt='Rayadores'), 'ray')
with d.paso('barre>', .4): n(3.85, 5.3, 9.3, ['Un rayador marcado en el río Manu cruzó los Andes y bajó hasta Chile,', 'con paradas en Camaná y Mejía. El Osmore está en esa ruta.', 'Tampoco es nuevo en Ilo: ya se vio en Pozo Lizas en 2015.'], 21, NE)
fuente('* Zarapito y vuelvepiedras. Davenport et al. (2016); Thomson et al. (2020); Minhuey et al. (2023); Pulido y Bermúdez (2018); Pizarro-Neyra (2015)', x=3.85, tam=12.5, w=9.3, y=6.78)
# ===== 32 =====
# 30 patos
nueva('cuadro', ('empuje^', 1.0)); logos(); tit('5.1', 'Interpretación: los patos'); PA = [50, 1, 13, 0, 0, 9]
for i, (f, cx, cy) in enumerate((('ave_pato_colorado', .5, .5), ('dic4_cauce', .5, .5), ('am_cauce', .5, .5), ('dic25_patos', .8, .3))):
    x = .95 + i * 3.02; foto(f, x, 1.45, 2.85, 2.2, (-1.2, 1, -1, 1.2)[i], cx, cy, ci='F7D25C' if i % 2 == 0 else 'A9DDF7'); n(x, 3.72, 3.0, [['octubre: patos en', 'barraje y río arriba'], ['4 dic: cauce', 'removido, con bermas'], ['21 dic: sigue igual,', 'ningún pato'], ['25 dic por la tarde:', 'nueve, río arriba']][i], 18.5, NE)
for i in range(6):
    x = .95 + i * 2.0; m = d.marca(); papel(x, 4.72, 1.85, 1.15, BL, (-1, 1, -.5, 1, -1, .6)[i]); n(x, 4.72, 1.85, SEIS[i], 16, CT[i], al='c', b=True); n(x, 5.05, 1.05 if PA[i] else 1.85, str(PA[i]) + ('*' if i == 5 else ''), 30, NE, al='c', b=True); (ave('pato', x + .85, 5.1, .85, .6) if PA[i] else None); d.anima(d.grupo(m, 'Patos ' + SEIS[i]), 'zoom', .22, espera=.03)
with d.paso('barre>', .4): n(.95, 6.0, 12.2, ['La baja coincide con las obras del cauce, pero no prueba que sean la causa.', 'En el barraje había 45 patos en octubre y ninguno en diciembre: pudieron irse a otro lugar.'], 21, TI)
fuente('* Identificación probable. Tres zonas comunes. Las obras serían la descolmatación del río (La Prensa Regional, 2026)', tam=14)
# ===== 33 =====
# 31 otros humedales
nueva('turquesa', ('empuje<', .8), '0B7F84'); logos(); tit('5.2', 'Comparación con otros humedales')
HU = [('Humedales de Ite, Tacna', 126, 'un área mucho mayor', 'FFE45C'), ('Santa Rosa, Lima', 89, 'un año completo', 'FFB3CF'), ('Valle bajo de Ilo', 78, 'visitas cada mes', 'BDEBB0'), ('Playa Pozo Lizas, Ilo', 28, '', 'A9DDF7'), ('Desembocadura', 20, 'seis días', 'FFFFFF')]
for i, (a, v, b, c) in enumerate(HU):
    y = 1.5 + i * .9; w = v * .045; n(.95, y + .1, 3.4, a, 22, BL, b=i == 4)
    with d.paso('barre>', .4, con=.12 if i else None): papel(4.35, y, w, .7, c)
    n(4.5 + w, y + .02, 5, f'{v} especies', 25, BL, b=True); n(4.5 + w + 2.05, y + .1, 3.2, b, 19, 'D5F3F1') if i else n(4.5 + w, y + .42, 3, b, 17, 'D5F3F1')
foto('dic_rayadores_zoom', 10.4, 4.15, 2.4, 1.75, 2, alt='Rayadores, 21 de diciembre', ci='FFE45C')
with d.paso('barre>', .4): n(.95, 6.1, 12, ['Seis días no se comparan con un año. De rayadores contamos entre 69 y 110;', 'en Ite hubo de 128 a 569 en los censos en que la especie estaba.'], 21, BL)
fuente('Vizcarra (2008); Apeño y Aponte (2022); Caira Fernández (2014); Pizarro-Neyra (2015)', c='D5F3F1', tam=14)
# ===== 34 =====
# 32 amenazas
nueva('lisa', ('negro', 1.0)); logos(); tit('5.3', 'Amenazas encontradas')
AZ_ = [('am_banistas_v6', 'bañistas y visitantes', '0 aves con gente, ~320 sin gente', .5, .1, .95, 1.4, 4.75, 2.95), ('am_cauce', 'cauce removido', 'cambia las pozas de los patos', .5, .5, .95, 4.45, 4.75, 2.05), ('am_bolsas_cerca', 'residuos', 'bolsas en la orilla', .5, .6, 5.95, 1.4, 2.25, 2.45), ('am_llantas', 'vehículos', 'huellas en la playa', .5, .1, 8.3, 1.4, 2.25, 2.45), ('dic4_perros', 'perros sueltos', 'cuatro, el 4 dic', .75, .15, 10.65, 1.4, 2.25, 2.45), ('dic25_ave_muerta', 'aves muertas', '4 el 4 dic, 1 el 25', .4, .4, 5.95, 4.05, 2.25, 2.45), ('am_algas', 'algas', 'el 21 de diciembre', .5, .6, 8.3, 4.05, 2.25, 2.45), ('rio_puentes_25', 'agua turbia', 'el 25 de diciembre', .5, .8, 10.65, 4.05, 2.25, 2.45)]
for i, (f, a, b, cx, cy, x, y, w, h) in enumerate(AZ_):
    with d.paso('entra^', .4, con=.14 if i else None, junto=True):
        g_ = i == 1; papel(x, y, w, h, rot=(-.5, .5, -.8, .8, -.6, .7, -.7, .6)[i]); d.enc(nit(f), x + .1, y + .1, 2.6 if g_ else w - .2, h - (.2 if g_ else .9), cx, cy, a)
        tx, ty = (x + 2.8, y + .35) if g_ else (x + .1, y + h - .84); n(tx, ty, 2.0 if g_ else w, a.split() if g_ else a, 22 if i < 2 else 19, CT[3], b=True); n(tx, ty + (.8 if g_ else .38), 2.0 if g_ else w, ['cambia las pozas', 'de los patos'] if g_ else b, 17 if i == 0 else 15.5, NE)
with d.paso('barre^', .3): d.plumon([(8.95, 2.95), (9.35, 2.2), (9.95, 1.75)], AM, .045, 1); d.plumon([(9.35, 2.95), (9.75, 2.3), (10.25, 1.85)], AM, .045, 2)
n(.95, 6.62, 12.2, 'Lo de los bañistas, el 21 de diciembre en el banco del mar, coincide; no está probado.', 18, NE, b=True)
fuente('La causa de las muertes no está determinada. No se midió la calidad del agua', tam=14)
# ===== 35 =====
# 33 límites
nueva('raya', ('empuje<', 1.0)); logos(); tit('5.4', 'Limitaciones')
LI = [('Seis turnos en tres meses', 'La hora, la marea, la fecha y el río cambiaron a la vez.'), ('Contamos de media hora a seis horas', 'Más tiempo y más zonas dan más especies.'), ('Los grupos grandes son estimados', '±25 %; octubre no tiene segundo conteo.'), ('Hay identificaciones probables', 'Rayadores y gallinetas del 25 en la mañana; patos en la tarde.'), ('Las bandadas llegan juntas', 'La prueba estadística parece más segura de lo que es.')]
for i, (a, b) in enumerate(LI):
    y = 1.4 + i * 1.03
    with d.paso('barre>', .35): d.plumon([(1.1, y + .18), (1.35, y + .43)], CT[3], .06, i, False); d.plumon([(1.36, y + .17), (1.1, y + .44)], CT[3], .06, i + 5, False); n(1.6, y, 7.2, a, 25, NE, b=True); n(1.6, y + .45, 7.4, b, 19, NE)
foto('dic25_rayadores_banco', 9.1, 1.6, 3.75, 2.35, 2, alt='Banco de la laguna, 25 de diciembre'); n(9.1, 4.15, 4, ['¿Menos aves que el 21 por la', 'crecida, por la hora o porque', 'estaban en la playa? Con tan', 'pocos turnos, no se sabe.'], 18.5, TI)
foto('dic4_contraluz', 9.1, 5.6, 3.75, 1.25, -1.5, alt='Laguna a contraluz', ci=None)
# ===== 36 =====
# conclusiones
nueva('naranja', ('empuje<', .8)); logos(); tit('6.1', 'Conclusiones')
for i, (f, t, cx, cy) in enumerate([('ave_pelicano', ['20 especies;', '14 residentes'], .5, .02), ('dic4_laguna', ['Más aves el 4 y el 21,', 'pero menos variadas'], .15, .5), ('dic25_rayadores_cerca', ['Llegaron Franklin', 'y el rayador negro'], .7, .8), ('mar_noche', ['Los datos indican: la', 'laguna es dormidero'], .4, .5), ('rio_laguna_25', ['El 25, río turbio y', 'menos aves que el 21'], .5, .3), ('dic4_pelicanos', ['Hay un ave En Peligro', 'y varias amenazas'], .3, .3)]):
    c, r_ = i % 3, i // 3; x, y = .45 + c * 4.17, 1.3 + r_ * 2.72; k = .3 if r_ == 0 else -.3; iz = 0 if c == 0 else (.15 if k > 0 else -.15); de = 0 if c == 2 else (.15 if k > 0 else -.15)
    with d.paso('entra^', .4, con=.18 if i else None, junto=True): panel(f, [(x + iz, y), (x + 4.05 + de, y), (x + 4.05 - de, y + 2.55), (x - iz, y + 2.55)], cx, cy, t[0]); rect(x + .2, y + 1.62, 3.55, .84, BL, 2.5); n(x + .3, y + 1.62, 3.5, t, 20, NE, inter=.86)
narra(.45, 6.72, 12.45, 'En octubre estaban repartidas; el 4 y el 21 de diciembre, casi todas en la laguna.', AM, 20)
# ===== 37 =====
# 35 línea base
nueva('cuadro', ('funde', .8)); logos(); tit('6.2', 'Valores de la línea base')
TB = [('aves', ['~181', '74', '~366', '~333', '~86', '~187']), ('diversidad (Shannon)', ['1,26', '1,35', '0,76', '1,01', '1,20*', '1,26']), ('patos', ['50', '1', '~13', '0', '0', '~9*']), ('rayadores', ['0', '0', '0', '~110', '~40*', '~69']), ('comen peces', ['9 %', '38 %', '8 %', '42 %', '56 %*', '43 %']), ('en la laguna', ['58 %', '69 %', '97 %', '98 %', '98 %', '90 %']), ('laguna al anochecer', ['no', 'no', 'no', '~710', 'no', 'no']), ('aves muertas', ['no registradas', 'no registradas', '4', '0 en fotos', '0 en fotos', '1'])]
for j in range(6): caja(4.0 + j * 1.5, 1.4, 1.44, .55, CT[j]); n(4.0 + j * 1.5, 1.45, 1.44, SEIS[j], 16.5, BL, al='c', b=True)
caja(.95, 2.07, 12.0, 1.06, 'FFF3B8')
for i, (a, L) in enumerate(TB):
    y = 2.05 + i * .56
    with d.paso('barre>', .25, espera=.02):
        n(.95, y, 3.1, a, 20.5, NE, b=True)
        for j, v in enumerate(L): n(4.0 + j * 1.5, y, 1.44, 'no se contó' if v == 'no' else v, 21 if len(v) < 7 and v != 'no' else 14.5, NE if v not in ('no', 'no registradas') else GR, al='c')
    d.plumon([(.95, y + .55), (12.95, y + .54)], 'B9C6D1', .02, i, False)
n(.95, 6.6, 12, 'Laguna, cauce y río arriba. Sirve si se usan las mismas zonas y grupos; describe un trimestre, no un año.', 18.5, TI)
fuente('* identificación probable; ~ aproximado o estimado. El 25 por la tarde hubo además 5 pelícanos en el mar', tam=14)
# ===== 38 =====
# 36 recomendaciones
nueva('verde', ('empuje<', .8), '0E6B57'); logos(); tit('6.3', 'Recomendaciones: el lugar')
foto('am_banistas_v6', .95, 1.45, 4.9, 3.6, -1.5, .5, .3, 'Bañistas junto al banco del mar, 21 de diciembre', ci='FFE45C')
with d.paso('rueda', .6): d.ovalo(2.5, 1.75, 3.0, 1.05, 'FFE45C', .06, 3)
n(.95, 5.25, 5.1, ['Una franja sin ingreso de 60 a 100 m', 'junto a los bancos de grava, y evitar el', 'baño junto al banco del mar en verano'], 21, AM, b=True)
RE = [('Municipalidad y ANA', 'Inventario Nacional de Humedales y plan de gestión'), ('Playa y orilla', 'sin vehículos ni perros sueltos; limpiar tras cada crecida'), ('Obras del cauce', ['evaluación ambiental, no tocar la laguna, el', 'carrizal ni el barraje, y restaurar las pozas']), ('Aves muertas o enfermas', 'no tocarlas; avisar a SENASA y SERFOR')]
for i, (a, b) in enumerate(RE):
    y = 1.45 + i * 1.32
    with d.paso('entra<', .4, espera=.02, junto=True): papel(6.4, y, 6.45, 1.2, rot=(.5, -.5, .4, -.4)[i]); n(6.55, y + .02, 6, a, 24, CT[1], b=True); n(6.55, y + .46, 6.25, b, 18.5, NE, inter=.8)
fuente('Distancia recomendada por Yorio y Quintana (1996) para cormoranes y gaviotines en la Patagonia', c='CFE9E0', tam=14)
# ===== 39 =====
# 37 próxima página: el calendario de enero
nueva('punto', ('empuje<', .8)); logos(); tit('6.3', 'Recomendaciones: próximos conteos'); foto('dic25_visitantes', 1.0, 1.5, 5.9, 3.5, -1, .5, .3, 'La desembocadura, 25 de diciembre')
n(1.0, 5.2, 6, 'Una salida cada mes, al menos hasta abril', 20, TI, b=True)
for j, m_ in enumerate(('ene', 'feb', 'mar', 'abr')):
    x = 1.05 + j * 1.5
    with d.paso('barre>', .25, espera=.03): d.plumon([(x, 5.95), (x + .5, 5.94), (x + .51, 6.44), (x - .01, 6.45), (x, 5.93)], CT[3], .05, j, False); n(x + .62, 5.93, 1, m_, 25, NE)
PR = [('Si sigue crecido', 'contar desde el puente,', 'sin entrar al cauce', AM), ('Las mismas 6 zonas', 'al salir el sol y a las 4', 'de la tarde, en orden', CE), ('También al anochecer', '25 minutos después de la', 'puesta del sol', RS), ('Medir el agua', 'turbidez, nutrientes,', 'oxígeno y clorofila', VC)]
for i, (a, b, c, co) in enumerate(PR):
    x, y = 7.3 + (i % 2) * 2.95, 1.45 + (i // 2) * 1.85
    with d.paso('zoom', .3, espera=.03): papel(x, y, 2.8, 1.65, co, (-1.5, 1, 1.2, -1)[i]); n(x + .1, y + .05, 2.7, a, 19, NE, (-1.5, 1, 1.2, -1)[i], b=True); n(x + .1, y + .55, 2.7, [b, c], 17, NE, (-1.5, 1, 1.2, -1)[i])
with d.paso('zoom', .3): papel(7.35, 5.2, 5.6, 1.4, 'FFD0B0', .6); n(7.5, 5.25, 5.4, 'Fotos con zoom y buena luz', 21, NE, .6, b=True); n(7.5, 5.75, 5.4, ['y un especialista que revise las aves dudosas'], 18.5, NE, .6)
# ===== 40 =====
# 38 video
nueva(None, ('negro', 1.0), '0A1420'); d.pelicula(VIDEO, 0, 0, 13.333, 7.5, POSTER, 29.6)
# ===== 41 =====
# 39 referencias
nueva('lisa', ('funde', .8)); logos(); tit('7', 'Literatura citada'); RF = [x.strip() for x in open(A1 + '/referencias.txt', encoding='utf-8') if x.strip()]; m_ = 13
for k, L in enumerate((RF[:m_], RF[m_:])):
    b = d.texto(.95 + k * 6.05, 1.3, 5.85, 5.9, L, 10.8, NE)
    for p in b.text_frame.paragraphs: p.space_after = Pt(2.6); p.line_spacing = .92
d.cierra(sys.argv[1]); print(len(d.plan), "láminas; animación más larga", round(max(a["fin"] for a in d.plan), 1))
