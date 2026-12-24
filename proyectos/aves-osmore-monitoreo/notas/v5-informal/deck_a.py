"""Aves del Osmore, informal con transiciones de cine. Parte A: láminas 1 a 12. Se ejecuta desde deck_informal.py"""
from comun import *

# ---------- 1 portada
d.nueva(); d.corte('negro', 1.2); d.fondo('0A1420'); d.viaja(d.enc(nit('osmore_desembocadura'), 0, 0, 13.333, 7.5, alt='Desembocadura del río Osmore con gaviotas en vuelo'), 'portada'); logos()
with d.paso('barre>', .9): d.nota(.6, .35, 10.3, ['Aves en la desembocadura', 'del río Osmore'], 68, NE, -1.5)
with d.paso('barre>', .5): d.nota(.72, 2.36, 9, 'Fuimos a contarlas cuatro veces, de octubre a diciembre', 29, NE, -1.5)
with d.paso('rueda', .7): d.nombre(d.ovalo(5.95, 5.2, 1.95, .95, AM, .08, 3), 'ovalo')
with d.paso('barre>', .4): d.nota(2.75, 5.2, 2.6, ['aquí hay unas', '300 gaviotas'], 33, AM, -3)
with d.paso('barre>', .25): d.flechita((4.95, 5.75), (5.85, 5.7), AM, .075, .18, 2)
with d.paso('funde', .5): d.nota(.6, 6.58, 7.4, INTEG, 21, BL); d.nota(8.6, 6.58, 4.2, ['Gestión Ambiental', 'Docente: Milko Raúl Rivera Campano'], 21, BL, al='r')
N(1)

# ---------- 2 parte 1: la cámara entra en la foto
d.nueva(); d.corte('morph', 2.0); d.fondo('0A1420'); K = 1.62; X = lambda x: 9.3 + (x - 6.92) * K; Y = lambda y: 4.55 + (y - 5.67) * K
d.viaja(d.enc(nit('osmore_desembocadura'), X(0), Y(0), 13.333 * K, 7.5 * K), 'portada'); d.nombre(d.velo('06141A', 58), 'velo'); d.nombre(d.ovalo(X(5.95), Y(5.2), 1.95 * K, .95 * K, AM, .11, 3), 'ovalo'); logos()
with d.paso('barre>', .5): d.nota(.75, 1.25, 4, 'Parte 1', 44, AM, -1.5)
with d.paso('barre>', .7): d.nota(.7, 1.95, 8.5, ['El lugar y cómo', 'contamos'], 82, BL, -1.5)
camino(1); N(2)

# ---------- 3 vacío
d.nueva(); d.corte('morph', 1.6); logos()
q = d.pegada(nit('osmore_desembocadura'), 8.55, 1.75, 4.35, 2.75, 2.2, .1, alt='La desembocadura'); d.viaja(q, 'portada')
d.nota(.6, .3, 10, '¿Y quién había contado aquí?', 58, NE, -1)
B0 = 5.75; k = 3.75 / 78
for i, (x, v, c, t) in enumerate(((.85, 78, TE, ['valle bajo', 'de Ilo']), (3.35, 28, TE, ['playa Pozo', 'Lizas']))):
    with d.paso('barre^', .6): d.garabato(x, B0 - v * k, 1.75, v * k, c, .12, .22, i + 3)
    with d.paso('funde', .3, con=.35): d.nota(x - .3, B0 - v * k - .62, 2.35, f'{v} especies', 32, NE, al='c')
    with d.paso('funde', .3, con=0): d.nota(x - .4, B0 + .12, 2.55, t, 27, NE, al='c')
x, y, w, h = 5.85, 3.35, 1.85, 2.38; L = [(x, y), (x + w, y), (x + w, y + h), (x, y + h), (x, y)]
with d.paso('aparece', .05, cada=.045):
    for a, b in zip(L, L[1:]):
        n = 5
        for j in range(n): p = lambda t: (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t); d.plumon([p((j + .12) / n), p((j + .5) / n), p((j + .88) / n)], RO, .075, j + int(a[0]))
with d.paso('zoom', .4): d.nota(x, y + .62, w, '¿?', 66, RO, al='c')
with d.paso('funde', .3): d.nota(x - .3, B0 + .12, 2.45, ['desembocadura', 'del Osmore'], 27, RO, al='c')
with d.paso('barre>', .5): d.nota(8.55, 4.85, 4.5, ['De aquí no encontramos', 'ningún conteo de aves'], 33, NE, -1)
d.plumon([(.55, B0 + .03), (3, B0 + .06), (6, B0 + .02), (8.0, B0 + .05)], NE, .045, 9)
fuente(.6, 'Especies de aves registradas: Caira Fernández (2014), un año de visitas; Pizarro-Neyra (2015)'); N(3)

# ---------- 4 normas sobre el pelícano
d.nueva(); d.corte('funde', 1.0); d.fondo('0A1420'); d.viaja(d.enc(nit('pelicano_osmore'), 0, 0, 13.333, 7.5, .5, .5, 'Pelícano peruano en la laguna'), 'peli'); d.velo('08141C', 45); logos()
d.nota(.6, .3, 10, 'Las normas que aquí sí se aplican', 54, BL, -1)
with d.paso('rueda', .7): d.ovalo(5.35, 2.75, 2.35, 1.45, AM, .085, 6)
with d.paso('barre>', .4): d.nota(8.35, 2.35, 4.8, ['El pelícano peruano', 'está En Peligro'], 36, AM, -1); d.nota(8.4, 3.55, 4.6, 'D. S. 004-2014-MINAGRI', 21, BL, -1)
with d.paso('barre<', .25): d.flechita((8.25, 2.95), (7.78, 3.2), AM, .07, -.15, 3, .2)
for x, y, t, l in ((.65, 2.1, ['Un humedal es un', 'ecosistema frágil'], 'Ley 28611'), (.65, 4.75, ['Una obra necesita antes', 'su evaluación ambiental'], 'Ley 27446'), (7.2, 4.75, ['La ANA lleva el Inventario', 'Nacional de Humedales'], 'D. S. 006-2021-MINAM')):
    with d.paso('barre>', .45, espera=.1): d.nota(x, y, 5.9, t, 36, BL, -1); d.nota(x + .05, y + 1.18, 5, l, 21, AM, -1)
fuente(.65, 'El sitio no es un área protegida. También: Ley 29763, D. S. 004-2015-MINAM y D. S. 004-2017-MINAM', BL); N(4)

# ---------- 5 objetivos
d.nueva(); d.corte('morph', 1.5); logos(); d.viaja(d.pegada(nit('pelicano_osmore'), 8.75, 1.95, 4.2, 3.0, 2.5, .1, .5, .4, alt='Pelícano peruano'), 'peli')
d.nota(.6, .3, 10, 'Lo que nos propusimos', 60, NE, -1); d.nota(.65, 1.28, 8, 'Hacer la línea base de aves de la desembocadura', 29, '444444')
for i, t in enumerate(('Listar las especies y contar las aves', 'Medir la diversidad de los cuatro monitoreos', 'Ver dónde están, qué comen y dónde duermen', 'Reconocer migratorias y amenazas', 'Proponer cómo seguir contando')):
    y = 2.25 + i * .9; d.plumon([(.75, y), (1.25, y + .02), (1.27, y + .5), (.74, y + .49), (.75, y - .03)], NE, .045, i, curva=False); d.nota(1.6, y - .03, 7.2, t, 32, NE)
    with d.paso('barre>', .3, espera=.12): d.plumon([(.85, y + .2), (1.02, y + .42), (1.5, y - .15)], VE, .1, i + 5, curva=False)
with d.paso('barre>', .5): d.nota(8.9, 5.3, 4.2, ['Línea base: la primera', 'medida, para comparar', 'con las que vengan'], 29, VE, -1.5)
N(5)

# ---------- 6 caída desde el espacio (toma) y mapa
d.nueva(); d.corte('negro', .8); d.toma(5.15); d.pelicula(CINE + 'caida_desde_el_espacio.mp4', 0, 0, 13.333, 7.5, CINE + 'caida_inicio.jpg', 5.0); d.s.notes_slide.notes_text_frame.text = 'Toma: pasa sola a la siguiente. No hace falta dar clic.'
d.nueva(); d.corte('corte'); d.nombre(d.enc(CINE + 'mapa_desembocadura.jpg', 0, 0, 13.333, 7.5, alt='Imagen satelital de la desembocadura'), 'mapa')
G = lambda e, n: ((e - 251080) / 760 * 13.333, (8050317.5 - n) / 427.5 * 7.5)
with d.paso('funde', .3): logos()
with d.paso('barre>', .5): d.nota(.55, .3, 5, ['Contamos en', 'seis zonas'], 60, BL, -1.5)
with d.paso('barre<', .9): d.plumon([(12.9, 5.55), (11.7, 4.95), (10.4, 4.85), (9.2, 3.85), (8.4, 3.6), (7.2, 3.75), (6.5, 4.15), (5.75, 4.45)], AZ2, .1, 3); d.plumon([(6.08, 4.12), (5.72, 4.47), (6.2, 4.6)], AZ2, .1, 4, curva=False)
for t, x, y, w, a, b, al, co in ((['río arriba', 'del puente'], 10.0, 1.95, 3.0, (10.4, 3.25), (9.45, 3.8), 'l', -.12), ('laguna', 2.7, 2.65, 1.9, (4.75, 3.0), (6.95, 3.45), 'r', -.12), ('cauce', 2.7, 3.95, 1.9, (4.75, 4.25), (6.1, 4.12), 'r', .1), ('playa', 2.7, 5.45, 1.9, (4.75, 5.75), (6.35, 5.7), 'r', .1)):
    with d.paso('barre>', .3): d.nota(x, y, w, t, 38, AM, -1, al=al)
    with d.paso('barre>' if x < 5 else 'barre<', .22): d.flechita(a, b, AM, .07, co, 2, .22)
with d.paso('funde', .4): d.nota(.6, 6.35, 5, ['El barraje y el muro no salen:', 'no tomamos su punto con GPS'], 23, BL)
q = 100 / 760 * 13.333; d.plumon([(10.6, 6.85), (10.6 + q / 2, 6.87), (10.6 + q, 6.84)], BL, .06, 2); d.nota(10.6, 6.38, q, '100 m', 22, BL, al='c'); d.flechita((12.85, 7.0), (12.85, 6.35), BL, .055, .02, 3, .16); d.nota(12.5, 5.92, .7, 'N', 24, BL, al='c')
fuente(.6, 'Imagen: Esri, Maxar, Earthstar Geographics (otra fecha)', BL, 14); N(6)

# ---------- 7 cuatro veces: las franjas se cierran
d.nueva(); d.corte('funde', .8); logos(); w = 13.333 / 4
d.nota(.6, .3, 10, 'Fuimos cuatro veces', 60, NE, -1)
for i in range(4):
    with d.paso('entrav' if i % 2 else 'entra^', .8, con=.16 if i else None): mon(i, i * w + (.03 if i else 0), 1.4, w - (.03 if i else 0), 3.75)
    d.a['fin'] = .8 + .16 * i
for i in range(4):
    with d.paso('barre>', .35, espera=.05): d.nota(i * w + .25, 5.25, w - .2, MON[i][4], 34, MON[i][3]); d.subraya(i * w + .25, 5.83, 2.55, MON[i][3], .065, i + 1)
    with d.paso('funde', .3, con=.1): d.nota(i * w + .25, 5.95, w - .15, (['de 6 a 9 de la mañana', 'las seis zonas, 15 fotos', '19,8 °C, marea subiendo'], ['de 4 a 6 de la tarde', 'cuatro zonas, 90 fotos', '21,2 °C, marea subiendo'], ['de 5 a 6 de la mañana', 'cuatro zonas, 89 fotos', '24,7 °C, marea bajando'], ['4:30 a 5 y al anochecer', 'cuatro zonas, 57 fotos', '24,4 a 24,7 °C, bajando'])[i], 22, NE)
fuente(.25, 'Aire y marea: modelo Open-Meteo, no medidos en campo (el 4 de diciembre, de 6 a 9; el 21, al anochecer)', y=7.12); N(7)

# ---------- 8 cuadros: la cuarta franja crece
d.nueva(); d.corte('morph', 1.8)
for i in range(3): mon(i, (i - 3) * w - .2, 1.4, w, 3.75)
mon(3, 0, 0, 9.98, 7.5, .5, .5); logos()
d.nota(.55, .2, 8.5, 'Contamos cuadro por cuadro', 56, NE, -1)
with d.paso('rueda', .8): d.ovalo(.25, 3.45, 9.4, 1.55, AM, .085, 7, 1.06)
with d.paso('barre>', .4): d.nota(1.2, 5.75, 6.5, 'fila B: unas 330 aves', 42, BL, -1.5)
with d.paso('barre^', .25): d.flechita((3.4, 5.7), (3.75, 5.12), AM, .08, -.2, 3, .24)
for y, t in ((1.75, ['12 cuadros', 'por foto']), (3.3, ['1 foto por grupo', 'y zona: donde', 'se ven más']), (5.35, ['nunca sumamos', 'fotos: sería', 'contar dos veces'])):
    with d.paso('barre>', .4, espera=.1): d.nota(10.25, y, 3.0, t, 30, NE)
N(8)

# ---------- 9 margen
d.nueva(); d.corte('morph', 1.6); mon(3, 0, 1.35, 13.333, 1.8, .5, .565); logos()
d.nota(.6, .3, 10, '¿Cuánto nos podemos equivocar?', 56, NE, -1)
F_ = [('gaviotas, 4 dic', '300 y 342', 14), ('gaviotas, 21 dic', '190 y 216', 14), ('rayadores, 21 dic', '110 y 112', 2), ('cormoranes, 21 dic', '20 y 20', 0), ('banco del mar, anochecer', '320 y 344', 8), ('banco del puente, anochecer', '390 y 402', 3), ('playa, anochecer', '300 y 354', 18)]
d.nota(.6, 3.22, 9, 'Contamos dos veces los grupos grandes de diciembre', 28, '444444'); X0 = 5.55; k = 3.75 / 25
for i, (a, b, v) in enumerate(F_):
    y = 3.86 + i * .455; d.nota(.6, y, 3.6, a, 23, NE); d.nota(3.95, y, 1.5, b, 23, '555555', al='r')
    with d.paso('barre>', .28, con=.12 if i else None):
        if v: d.garabato(X0, y + .08, v * k, .27, VE, .085, .15, i)
        else: d.plumon([(X0, y + .08), (X0 + .02, y + .35)], VE, .07, i)
        d.nota(X0 + v * k + .12, y, 1, f'{v} %', 23, NE)
with d.paso('barrev', .5):
    for j in range(8): d.plumon([(X0 + 25 * k, 3.86 + j * .41), (X0 + 25 * k + .015, 3.86 + j * .41 + .24)], RO, .065, j)
with d.paso('barre>', .4): d.nota(9.55, 6.1, 3.6, ['25 %: el margen', 'que usamos'], 30, RO, -1)
fuente(.6, 'Los dos conteos se hicieron con el mismo asistente de IA (Claude); falta que los repita una persona. El detector tiende a contar de más.', y=7.1); N(9)

# ---------- 10 gallinetas
d.nueva(); d.corte('negro', 1.0); d.fondo('0A1420'); d.lleno(NE); d.enc(f('dic4_contraluz'), 0, 0, 13.333, 3.41, alt='El grupo a contraluz'); logos()
with d.paso('barre>', .5): d.nota(.55, 3.5, 5, '¿Son gallinetas?', 50, BL, -1)
with d.paso('rueda', .7): d.ovalo(4.4, 1.05, 7.0, 1.4, AM, .08, 5)
with d.paso('barre>', .5): d.nota(.55, 4.55, 4.0, ['Al amanecer, a', 'contraluz, todas', 'se ven negras.'], 30, BL)
with d.paso('entra<', .7, espera=.2): d.viaja(d.pegada(nit('dic4_laguna'), 5.05, 3.3, 7.95, 3.8, -1.6, .12, .32, .5, alt='El mismo grupo con más luz'), 'laguna')
with d.paso('barre>', .4): d.nota(.55, 6.15, 4.0, ['Con más luz', 'eran gaviotas.'], 36, AM)
with d.paso('barre>', .25): d.flechita((3.55, 6.7), (5.95, 5.85), AM, .08, .2, 2)
N(10)

# ---------- 11 parte 2: la foto se endereza y llena la pantalla
d.nueva(); d.corte('morph', 1.9); d.fondo('0A1420'); d.viaja(d.enc(nit('dic4_laguna'), 0, 0, 13.333, 7.5, .3, .5, 'La laguna el 4 de diciembre'), 'laguna'); d.nombre(d.velo('0A1420', 64), 'velo'); logos()
with d.paso('barre>', .5): d.nota(.75, 1.25, 4, 'Parte 2', 44, AM, -1.5)
with d.paso('barre>', .7): d.nota(.7, 1.95, 9, ['Lo que vimos', 'en cada visita'], 82, BL, -1.5)
camino(2); N(11)

# ---------- 12 álbum en dos páginas: la cámara se desliza
P1 = [('ave_gaviota_dominicana', 'Gaviota dominicana', 'R', .8), ('ave_gaviota_gris', 'Gaviota gris', 'R', .8), ('ave_gaviota_andina', 'Gaviota andina', 'A', .5), ('dic4_franklin_cerca', 'Gaviota de Franklin', 'M', .5), ('ave_zarapito', 'Zarapito trinador', 'M', .5), ('ave_ostrero', 'Ostrero americano', 'R', .5), ('ave_pelicano', 'Pelícano peruano', 'R', .5), ('ave_garza_nivea', 'Garza nívea', 'R', .5), ('dic4_huaco', 'Huaco común', 'R', .6), ('rayador_dupont', 'Rayador negro', 'V', 0)]
P2 = [('ave_gaviota_belcher', 'Gaviota de Belcher', 'R', .5), ('ave_vuelvepiedras', 'Vuelvepiedras', 'M', .5), ('ave_cormoran', 'Cormorán', 'R', .5), ('dic4_garza_azul', 'Garza azul', 'R', .5), ('ave_pato_colorado', 'Pato colorado', 'R', .5), ('ave_pato_gargantilla', 'Pato gargantilla', 'R', .5), ('ave_gallineta', 'Gallineta', 'R', .5), ('ave_gallareta', 'Gallareta andina', 'R', .5), ('ave_gallinazo', 'Gallinazo', 'R', .5), ('ave_paloma', 'Paloma doméstica', 'I', .5)]
CR = {'R': '0B4F5C', 'M': 'E86A00', 'A': '7A3FB8', 'V': 'E0207A', 'I': '6B4A2B'}; fw, fh = 2.12, 2.62; gx = (13.333 - 1.1 - 5 * fw) / 4
def cartas(L, pag, dx):
    o = []
    for i, (n, t, r, cx) in enumerate(L):
        x = .55 + (i % 5) * (fw + gx) + dx; y = 1.38 + (i // 5) * (fh + .13); m = d.marca()
        q = d.s.shapes.add_shape(SH.RECTANGLE, I(x), I(y), I(fw), I(fh)); q.fill.solid(); q.fill.fore_color.rgb = rgb(BL); q.line.fill.background(); d.limpia(q)
        d.enc(f(n), x + .08, y + .08, fw - .16, fh - .64, cx, .4, t)
        b = d.s.shapes.add_shape(SH.RECTANGLE, I(x + .08), I(y + fh - .52), I(fw - .16), I(.44)); b.fill.solid(); b.fill.fore_color.rgb = rgb(CR[r]); b.line.fill.background(); d.limpia(b); d.nota(x + .05, y + fh - .49, fw - .1, t, 20, BL, al='c')
        g = d.grupo(m, f'!!fig{pag}{i}'); g.rotation = [-1.2, .8, 0, 1.5, -.6, .7, -1, 0, 1, -2.2][i]; o.append(g)
    return o
for pag in (1, 2):
    d.nueva(); d.corte(*(('funde', .8) if pag == 1 else ('morph', 1.5))); d.nombre(d.lleno(TE), 'fondo'); logos()
    d.nombre(d.nota(.55, .25, 9, 'Álbum del Osmore: 20 especies', 54, BL, -1), 'titulo')
    a = cartas(P1, 1, 0 if pag == 1 else -13.9); b = cartas(P2, 2, 13.9 if pag == 1 else 0)
    if pag == 1: d.anima(a, 'entra^', .6, cada=.07)
    m = d.marca()
    for x, r, t in ((.6, 'R', '14 residentes'), (2.75, 'A', '1 de altura'), (4.6, 'M', '3 migran del hemisferio norte'), (8.35, 'V', '1 visitante'), (10.25, 'I', '1 introducida')): d.garabato(x, 7.02, .3, .24, CR[r], .09, .14, 3); d.nota(x + .42, 6.97, 5.2, t, 21, BL)
    d.grupo(m, '!!leyenda')
    N(12 if pag == 1 else '12b')
