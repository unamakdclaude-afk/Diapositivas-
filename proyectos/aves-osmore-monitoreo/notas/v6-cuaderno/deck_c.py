"""Cuaderno de campo, persona 3: comparación, diversidad, alimento, rayador, patos, amenazas y qué hacer (láminas 23 a 40)."""
from comun import *
VIDEO = A1 + '/../../entregables/v6/Video_3D_laguna_v4.mp4'; POSTER = MAT + 'cine/' + ('video_v4_titulo.jpg' if os.environ.get('PDF') else 'video_v4_inicio.jpg')
SEIS = ['12-13 oct', '27 oct', '4 dic', '21 dic', '25 dic m.', '25 dic t.']; TODO = [319, 83, 369, 338, 159, 211]; COM = [181, 74, 366, 333, 86, 187]
# 23 dos totales
nueva('mili', ('hoja', 1.3)); logos(); tit('Para comparar, solo lo comparable', res=(3.45, 4.2, AM)); Y0 = 5.55; E = 3.35 / 380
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
# 24 grupos
nueva('lisa', ('empuje<', 1.0)); logos(); tit('Pocos grupos hacen casi todo el número', tam=40, res=(0, 3.0, CE))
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
# 25 Shannon
nueva('mili', ('empuje<', 1.0)); logos(); tit('Con bandadas grandes, menos diversidad', tam=38, res=(5.1, 4.1, RS)); H = [1.26, 1.35, .76, 1.01, 1.20, 1.26]; PG = ['53 %', '36 %', '82 %', '57 %', '47 %', '46 %']
X = lambda i: 2.0 + i * 1.95; Y = lambda v: 5.05 - (v - .6) * 4.2
for v in (.6, .8, 1.0, 1.2, 1.4): n(.92, Y(v) - .2, .65, f'{v:.1f}'.replace('.', ','), 15, GR, al='r')
with d.paso('barre>', 1.4): d.plumon([(X(i), Y(H[i])) for i in range(6)], TI, .07, 4, False)
for i in range(6):
    with d.paso('zoom', .22, con=.12 if i else -.9 if False else .1):
        q = d.s.shapes.add_shape(SH.OVAL, I(X(i) - .17), I(Y(H[i]) - .17), I(.34), I(.34)); q.fill.solid(); q.fill.fore_color.rgb = rgb(CT[i]); q.line.color.rgb = rgb(BL); q.line.width = Pt(2); d.limpia(q)
    n(X(i) - .8, Y(H[i]) + (-.75 if i != 2 else .15), 1.6, f'{H[i]:.2f}'.replace('.', ',') + ('*' if i == 4 else ''), 26, CT[i], al='c', b=True); n(X(i) - .95, 5.2, 1.9, SEIS[i], 18, NE, al='c'); n(X(i) - .95, 5.95, 1.9, PG[i], 23, NE, al='c', b=True)
n(.95, 5.62, 9, 'Parte de las aves que son del grupo más numeroso:', 18, GR)
ave('franklin', 4.1, 4.15, 1.2, .8)
with d.paso('barre>', .4): n(.95, 6.48, 12, 'Shannon mide qué tan repartidas están. Menos diversidad no es un humedal vacío.', 21, TI)
fuente('Shannon en nats, tres zonas comunes. * Si las 40 aves probables fueran gaviotas, sería 0,62. Los seis valores son bajos (Velazco Castro et al., 2022)', tam=14)
# 26 los demás índices, en seis gráficos chicos
nueva('naranja', ('hoja', 1.3), 'F26A1B'); logos(); tit('La diversidad, con otros índices', c=BL)
IX = [('Riqueza', 'cuántos grupos de aves hay', [8, 7, 8, 6, 5, 6], 0), ('Simpson (1 - D)', 'que dos aves sean de otro grupo', [.63, .70, .32, .56, .64, .64], 2), ('Equidad de Pielou', 'qué tan parejos son los grupos', [.60, .69, .37, .57, .74, .70], 2), ('Riqueza de Margalef', 'grupos según el número de aves', [1.35, 1.39, 1.19, .86, .90, .96], 2), ('Dominancia', 'cuánto pesa el grupo mayor', [.53, .36, .82, .57, .47, .46], 2)]
for k, (a, b, L, dc) in enumerate(IX):
    x, y = .95 + (k % 3) * 4.05, 1.4 + (k // 3) * 2.8; m = d.marca(); papel(x, y, 3.85, 2.62, rot=(-.5, .4, -.4, .5, -.5)[k]); n(x + .15, y + .02, 3.6, a, 24, NE, b=True); n(x + .15, y + .47, 3.65, b, 16.5, GR); d.anima(d.grupo(m, a), 'entra^', .4, con=.12 if k else None)
    with d.paso('barre^', .35, con=.2):
        for i, v in enumerate(L): h_ = v / max(L) * 1.0; caja(x + .2 + i * .59, y + 2.2 - h_, .46, h_, CT[i]); n(x + .08 + i * .59, y + 1.86 - h_, .7, f'{v:.{dc}f}'.replace('.', ','), 14, NE, al='c')
    for i, t in enumerate(('12o', '27o', '4d', '21d', '25m', '25t')): n(x + .08 + i * .59, y + 2.2, .7, t, 12.5, GR, al='c')
ave('franklin', 9.2, 4.2, 1.5, 1.0)
with d.paso('barre>', .5): n(9.15, 5.25, 4.0, ['El 4 de diciembre hubo 8', 'grupos, igual que el 12 y 13', 'de octubre, pero uno solo', 'era el 82 % de las aves.'], 20, BL, b=True)
fuente('Tres zonas comunes. o: octubre; d: diciembre; m y t: mañana y tarde del 25. Todos los índices, en la Tabla 9 del informe', c=BL)
# 26 qué diferencias son reales
nueva('negra', ('negro', 1.0), '171B20'); logos(); tit('¿Qué diferencias pasan la prueba?', c=BL); MINI = [('cuad_oct', .5, .75), ('garzas_cuadricula_oct', .5, .5), ('dic4_franklin_vuelo', .4, .4), ('dic_rayadores', .5, .3), ('dic25_fila_cerca', .5, .9), ('dic25_bandada_mixta', .5, .5)]
PO = [(1.0, 1.6), (1.0, 4.45), (4.0, 1.45), (6.6, 3.0), (4.0, 4.75), (6.6, 5.0)]; PO = [(1.0, 1.55), (1.0, 4.6), (4.1, 1.45), (4.1, 4.75), (7.1, 1.7), (7.1, 4.55)]; CE_ = [(x + .95, y + .75) for x, y in PO]
with d.paso('barre>', .9):
    for a, b in ((0, 2), (1, 2), (1, 3), (2, 3), (2, 4), (2, 5), (3, 5)): d.plumon([CE_[a], CE_[b]], 'E5302B', .055, a + b, False)
for i, (f, cx, cy) in enumerate(MINI): x, y = PO[i]; d.pegada(nit(f), x, y, 1.9, 1.5, (-2, 1.5, 1, -1, 2, -2)[i], .07, cx, cy, alt=SEIS[i]); n(x - .1, y + 1.6 if i != 2 else y - .47, 2.2, SEIS[i] + ': ' + f'{H[i]:.2f}'.replace('.', ',') + ('*' if i == 4 else ''), 17, BL, al='c', b=True)
with d.paso('barre>', .4): n(9.45, 1.45, 3.8, ['El hilo rojo une turnos con', 'diversidad distinta'], 21, 'FF8A80', b=True)
with d.paso('barre>', .4): n(9.45, 2.45, 3.8, ['Frente a octubre: el 4 de', 'diciembre difiere de los dos', 'turnos; el 21, solo del 27.'], 20, BL)
with d.paso('barre>', .4): n(9.45, 3.8, 3.8, ['Los dos del 25 no difieren', 'de octubre. Eso no prueba', 'que sean iguales.'], 20, BL)
with d.paso('barre>', .4): n(9.45, 5.15, 3.8, ['Si las 40 aves oscuras de esa', 'mañana fueran gaviotas, su', '1,20* bajaría a 0,62 y sí sería', 'menos diversa que octubre.'], 20, AM)
fuente('Prueba t de Hutcheson, 15 comparaciones, nivel corregido 0,0033. La diferencia entre el 4 y el 21 es la menos firme', c='C9D2D8', tam=14)
# 27 qué comen
nueva('amarilla', ('hoja', 1.3), 'FFD43B'); logos(); tit('¿Cuántas comen peces?'); PZ = [9, 38, 8, 42, 56, 43]
foto('dic25_garza_huaco', .95, 1.45, 3.7, 4.5, -1.5, .4, .5, 'Garza nívea y huaco juvenil junto al barraje', ci=None); n(.95, 6.1, 3.9, ['Garza y huaco esperando', 'junto a la caída del barraje'], 19, NE)
for fila, (tt, ii) in enumerate((('Por la mañana', (0, 2, 4)), ('Por la tarde', (1, 3, 5)))):
    y = 1.5 + fila * 2.35; n(5.1, y - .08, 5, tt, 26, NE, b=True)
    for j, i in enumerate(ii):
        yy = y + .5 + j * .56; n(5.1, yy, 1.5, SEIS[i], 19, NE); caja(6.65, yy + .1, 5.0, .3, 'FFF4C2')
        with d.paso('barre>', .3, espera=.02): d.plumon([(6.8, yy + .25), (6.5 + PZ[i] * .05, yy + .25)], '0B6E99', .3, i, False)
        n(11.75, yy, 1.6, f'{PZ[i]} %' + ('*' if i == 4 else ''), 22, NE, b=True)
with d.paso('barre>', .4): n(5.1, 6.05, 8, ['* Probable: si las aves oscuras fueran gaviotas, sería 9 %.', 'Contamos garzas, huaco, rayador, cormorán y pelícano; las', 'gaviotas comen de todo. Dieta general, no medida en campo.'], 18, NE)
# 28 rayador
nueva(None, ('negro', 1.1), '171B20'); d.viaja(d.enc(nit('dic25_rayadores_cerca', 1900), 0, 0, 13.333, 7.5, .6, .75, 'Rayadores negros, 25 de diciembre'), 'ray'); logos()
with d.paso('funde', .4): papel(.6, .5, 6.4, 1.75, rot=-1.2); n(.8, .52, 6, 'Así se reconoce al rayador', 32, NE, -1.2, b=True); n(.8, 1.2, 6.1, ['Unos 110 el 21 de diciembre y 69 el 25 por la tarde;', 'esa mañana, unos 40 probables'], 18.5, NE, -1.2)
for t, x, y, w, a, b in [('lomo negro', 1.2, 3.1, 2.3, (2.5, 3.75), (2.45, 4.35)), ('frente y vientre blancos', 3.7, 6.15, 4.35, (4.1, 6.1), (3.05, 5.2)), ('pico rojo de punta negra', 8.0, 2.75, 4.45, (10.3, 3.45), (10.85, 4.25))]:
    with d.paso('entra^', .35, junto=True): papel(x, y, w, .62, AM, -1); n(x + .12, y + .01, w, t, 25, NE, -1, b=True)
    with d.paso('barrev' if y < 5 else 'barre^', .2): d.flechita(a, b, AM, .08, .12, 2)

# 29 época
nueva('punto', ('morph', 1.6)); logos(); tit('El rayador llegó en su época', res=(5.3, 2.4, CE))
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
# 30 patos
nueva('cuadro', ('empuje^', 1.0)); logos(); tit('Los patos bajaron; al final, nueve', tam=40, res=(0, 4.1, 'FFD0B0')); PA = [50, 1, 13, 0, 0, 9]
for i, (f, cx, cy) in enumerate((('ave_pato_colorado', .5, .5), ('dic4_cauce', .5, .5), ('am_cauce', .5, .5), ('dic25_patos', .8, .3))):
    x = .95 + i * 3.02; foto(f, x, 1.45, 2.85, 2.2, (-1.2, 1, -1, 1.2)[i], cx, cy, ci='F7D25C' if i % 2 == 0 else 'A9DDF7'); n(x, 3.72, 3.0, [['octubre: patos en', 'barraje y río arriba'], ['4 dic: cauce', 'removido, con bermas'], ['21 dic: sigue igual,', 'ningún pato'], ['25 dic por la tarde:', 'nueve, río arriba']][i], 18.5, NE)
for i in range(6):
    x = .95 + i * 2.0; m = d.marca(); papel(x, 4.72, 1.85, 1.15, BL, (-1, 1, -.5, 1, -1, .6)[i]); n(x, 4.72, 1.85, SEIS[i], 16, CT[i], al='c', b=True); n(x, 5.05, 1.05 if PA[i] else 1.85, str(PA[i]) + ('*' if i == 5 else ''), 30, NE, al='c', b=True); (ave('pato', x + .85, 5.1, .85, .6) if PA[i] else None); d.anima(d.grupo(m, 'Patos ' + SEIS[i]), 'zoom', .22, espera=.03)
with d.paso('barre>', .4): n(.95, 6.0, 12.2, ['La baja coincide con las obras del cauce, pero no prueba que sean la causa.', 'En el barraje había 45 patos en octubre y ninguno en diciembre: pudieron irse a otro lugar.'], 21, TI)
fuente('* Identificación probable. Tres zonas comunes. Las obras serían la descolmatación del río (La Prensa Regional, 2026)', tam=14)
# 31 otros humedales
nueva('turquesa', ('hoja', 1.3), '0B7F84'); logos(); tit('Al lado de otros humedales', c=BL)
HU = [('Humedales de Ite, Tacna', 126, 'un área mucho mayor', 'FFE45C'), ('Santa Rosa, Lima', 89, 'un año completo', 'FFB3CF'), ('Valle bajo de Ilo', 78, 'visitas cada mes', 'BDEBB0'), ('Playa Pozo Lizas, Ilo', 28, '', 'A9DDF7'), ('Desembocadura', 20, 'seis días', 'FFFFFF')]
for i, (a, v, b, c) in enumerate(HU):
    y = 1.5 + i * .9; w = v * .045; n(.95, y + .1, 3.4, a, 22, BL, b=i == 4)
    with d.paso('barre>', .4, con=.12 if i else None): papel(4.35, y, w, .7, c)
    n(4.5 + w, y + .02, 5, f'{v} especies', 25, BL, b=True); n(4.5 + w + 2.05, y + .1, 3.2, b, 19, 'D5F3F1') if i else n(4.5 + w, y + .42, 3, b, 17, 'D5F3F1')
foto('dic_rayadores_zoom', 10.4, 4.15, 2.4, 1.75, 2, alt='Rayadores, 21 de diciembre', ci='FFE45C')
with d.paso('barre>', .4): n(.95, 6.1, 12, ['Seis días no se comparan con un año. De rayadores contamos entre 69 y 110;', 'en Ite hubo de 128 a 569 en los censos en que la especie estaba.'], 21, BL)
fuente('Vizcarra (2008); Apeño y Aponte (2022); Caira Fernández (2014); Pizarro-Neyra (2015)', c='D5F3F1', tam=14)
# 32 amenazas
nueva('lisa', ('negro', 1.0)); logos(); tit('Ocho amenazas en el mismo sitio', res=(0, 3.35, RS))
AZ_ = [('am_banistas_v6', 'bañistas y visitantes', '0 aves con gente, ~320 sin gente', .5, .1, .95, 1.4, 4.75, 2.95), ('am_cauce', 'cauce removido', 'cambia las pozas de los patos', .5, .5, .95, 4.45, 4.75, 2.05), ('am_bolsas_cerca', 'residuos', 'bolsas en la orilla', .5, .6, 5.95, 1.4, 2.25, 2.45), ('am_llantas', 'vehículos', 'huellas en la playa', .5, .1, 8.3, 1.4, 2.25, 2.45), ('dic4_perros', 'perros sueltos', 'cuatro, el 4 dic', .75, .15, 10.65, 1.4, 2.25, 2.45), ('dic25_ave_muerta', 'aves muertas', '4 el 4 dic, 1 el 25', .4, .4, 5.95, 4.05, 2.25, 2.45), ('am_algas', 'algas', 'el 21 de diciembre', .5, .6, 8.3, 4.05, 2.25, 2.45), ('rio_puentes_25', 'agua turbia', 'el 25 de diciembre', .5, .8, 10.65, 4.05, 2.25, 2.45)]
for i, (f, a, b, cx, cy, x, y, w, h) in enumerate(AZ_):
    with d.paso('entra^', .4, con=.14 if i else None, junto=True):
        g_ = i == 1; papel(x, y, w, h, rot=(-.5, .5, -.8, .8, -.6, .7, -.7, .6)[i]); d.enc(nit(f), x + .1, y + .1, 2.6 if g_ else w - .2, h - (.2 if g_ else .9), cx, cy, a)
        tx, ty = (x + 2.8, y + .35) if g_ else (x + .1, y + h - .84); n(tx, ty, 2.0 if g_ else w, a.split() if g_ else a, 22 if i < 2 else 19, CT[3], b=True); n(tx, ty + (.8 if g_ else .38), 2.0 if g_ else w, ['cambia las pozas', 'de los patos'] if g_ else b, 17 if i == 0 else 15.5, NE)
with d.paso('barre^', .3): d.plumon([(8.95, 2.95), (9.35, 2.2), (9.95, 1.75)], AM, .045, 1); d.plumon([(9.35, 2.95), (9.75, 2.3), (10.25, 1.85)], AM, .045, 2)
n(.95, 6.62, 12.2, 'Lo de los bañistas, el 21 de diciembre en el banco del mar, coincide; no está probado.', 18, NE, b=True)
fuente('La causa de las muertes no está determinada. No se midió la calidad del agua', tam=14)
# 33 límites
nueva('raya', ('empuje<', 1.0)); logos(); tit('Lo que este cuaderno no puede decir', x=1.05, tam=40, res=(5.55, 3.0, AM))
LI = [('Seis turnos en tres meses', 'La hora, la marea, la fecha y el río cambiaron a la vez.'), ('Contamos de media hora a seis horas', 'Más tiempo y más zonas dan más especies.'), ('Los grupos grandes son estimados', '±25 %; octubre no tiene segundo conteo.'), ('Hay identificaciones probables', 'Rayadores y gallinetas del 25 en la mañana; patos en la tarde.'), ('Las bandadas llegan juntas', 'La prueba estadística parece más segura de lo que es.')]
for i, (a, b) in enumerate(LI):
    y = 1.4 + i * 1.03
    with d.paso('barre>', .35): d.plumon([(1.1, y + .18), (1.35, y + .43)], CT[3], .06, i, False); d.plumon([(1.36, y + .17), (1.1, y + .44)], CT[3], .06, i + 5, False); n(1.6, y, 7.2, a, 25, NE, b=True); n(1.6, y + .45, 7.4, b, 19, NE)
foto('dic25_rayadores_banco', 9.1, 1.6, 3.75, 2.35, 2, alt='Banco de la laguna, 25 de diciembre'); n(9.1, 4.15, 4, ['¿Menos aves que el 21 por la', 'crecida, por la hora o porque', 'estaban en la playa? Con tan pocos', 'turnos no se puede separar.'], 19.5, TI)
foto('dic4_contraluz', 9.1, 5.6, 3.75, 1.25, -1.5, alt='Laguna a contraluz', ci=None)
# 34 conclusiones
nueva('punto', ('empuje^', 1.0)); logos(); tit('Lo que nos llevamos', res=(2.1, 3.0, VC))
CO = [('ave_pelicano', ['20 especies;', '14 residentes'], .5, .02), ('dic4_laguna', ['Más aves el 4 y el 21,', 'pero menos variadas'], .15, .5), ('dic25_rayadores_cerca', ['Llegaron Franklin', 'y el rayador negro'], .7, .8), ('mar_noche', ['Los datos indican: la', 'laguna es dormidero'], .4, .5), ('rio_laguna_25', ['El 25, río turbio y', 'menos aves que el 21'], .5, .3), ('dic4_pelicanos', ['Hay un ave En Peligro', 'y varias amenazas'], .3, .3)]
for i, (f, t, cx, cy) in enumerate(CO):
    x, y = 1.0 + (i % 3) * 4.0, 1.35 + (i // 3) * 2.7 + (.05 if i % 2 else 0)
    with d.paso('entra^', .45, con=.2 if i else None, junto=True): d.pegada(nit(f), x, y, 3.65, 1.75, (-1, .8, -.6, 1, -.8, .7)[i], .08, cx, cy, alt=t[0]); cinta(x + 1.3, y - .13, 1.0, (-4, 3, -3, 4, -2, 3)[i], ('F7D25C', 'A9DDF7', 'FFB3CF')[i % 3]); n(x, y + 1.76, 3.95, t, 21.5, NE, b=True)
with d.paso('barre>', .4): n(.95, 6.8, 12.2, 'En octubre estaban repartidas; el 4 y el 21 de diciembre, casi todas en la laguna.', 19, TI)
# 35 línea base
nueva('cuadro', ('funde', .8)); logos(); tit('La línea base: con esto se compara enero', tam=38, res=(0, 3.35, AM))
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
# 36 recomendaciones
nueva('verde', ('hoja', 1.3), '0E6B57'); logos(); tit('Qué pedimos para el lugar', c=BL)
foto('am_banistas_v6', .95, 1.45, 4.9, 3.6, -1.5, .5, .3, 'Bañistas junto al banco del mar, 21 de diciembre', ci='FFE45C')
with d.paso('rueda', .6): d.ovalo(2.5, 1.75, 3.0, 1.05, 'FFE45C', .06, 3)
n(.95, 5.25, 5.1, ['Una franja sin ingreso de 60 a 100 m', 'junto a los bancos de grava, y evitar el', 'baño junto al banco del mar en verano'], 21, AM, b=True)
RE = [('Municipalidad y ANA', 'Inventario Nacional de Humedales y plan de gestión'), ('Playa y orilla', 'sin vehículos ni perros sueltos; limpiar tras cada crecida'), ('Obras del cauce', ['evaluación ambiental, no tocar la laguna, el', 'carrizal ni el barraje, y restaurar las pozas']), ('Aves muertas o enfermas', 'no tocarlas; avisar a SENASA y SERFOR')]
for i, (a, b) in enumerate(RE):
    y = 1.45 + i * 1.32
    with d.paso('entra<', .4, espera=.02, junto=True): papel(6.4, y, 6.45, 1.2, rot=(.5, -.5, .4, -.4)[i]); n(6.55, y + .02, 6, a, 24, CT[1], b=True); n(6.55, y + .46, 6.25, b, 18.5, NE, inter=.8)
fuente('Distancia recomendada por Yorio y Quintana (1996) para cormoranes y gaviotines en la Patagonia', c='CFE9E0', tam=14)
# 37 próxima página: el calendario de enero
nueva('punto', ('hoja', 1.4)); logos(); tit('La próxima página: enero', res=(5.0, 1.6, 'B5EBE6')); foto('dic25_visitantes', 1.0, 1.5, 5.9, 3.5, -1, .5, .3, 'La desembocadura, 25 de diciembre')
n(1.0, 5.2, 6, 'Una salida cada mes, al menos hasta abril', 20, TI, b=True)
for j, m_ in enumerate(('ene', 'feb', 'mar', 'abr')):
    x = 1.05 + j * 1.5
    with d.paso('barre>', .25, espera=.03): d.plumon([(x, 5.95), (x + .5, 5.94), (x + .51, 6.44), (x - .01, 6.45), (x, 5.93)], CT[3], .05, j, False); n(x + .62, 5.93, 1, m_, 25, NE)
PR = [('Si sigue crecido', 'contar desde el puente,', 'sin entrar al cauce', AM), ('Las mismas 6 zonas', 'al salir el sol y a las 4', 'de la tarde, en orden', CE), ('También al anochecer', '25 minutos después de la', 'puesta del sol', RS), ('Medir el agua', 'turbidez, nutrientes,', 'oxígeno y clorofila', VC)]
for i, (a, b, c, co) in enumerate(PR):
    x, y = 7.3 + (i % 2) * 2.95, 1.45 + (i // 2) * 1.85
    with d.paso('zoom', .3, espera=.03): papel(x, y, 2.8, 1.65, co, (-1.5, 1, 1.2, -1)[i]); n(x + .1, y + .05, 2.7, a, 19, NE, (-1.5, 1, 1.2, -1)[i], b=True); n(x + .1, y + .55, 2.7, [b, c], 17, NE, (-1.5, 1, 1.2, -1)[i])
with d.paso('zoom', .3): papel(7.35, 5.2, 5.6, 1.4, 'FFD0B0', .6); n(7.5, 5.25, 5.4, 'Fotos con zoom y buena luz', 21, NE, .6, b=True); n(7.5, 5.75, 5.4, ['y un especialista que revise las aves dudosas'], 18.5, NE, .6)
# 38 video
nueva(None, ('negro', 1.0), '0A1420'); d.pelicula(VIDEO, 0, 0, 13.333, 7.5, POSTER, 29.6)
# 39 referencias
nueva('lisa', ('funde', .8)); logos(); tit('Referencias', tam=38); RF = [x.strip() for x in open(A1 + '/referencias.txt', encoding='utf-8') if x.strip()]; m_ = 13
for k, L in enumerate((RF[:m_], RF[m_:])):
    b = d.texto(.95 + k * 6.05, 1.3, 5.85, 5.9, L, 10.8, NE)
    for p in b.text_frame.paragraphs: p.space_after = Pt(2.6); p.line_spacing = .92
