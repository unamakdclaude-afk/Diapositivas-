"""Cuaderno de campo, persona 2: las 20 especies, los seis turnos, el anochecer y el río (láminas 11 a 21)."""
from comun import *
def tarjeta(x, y, w, h, f, nom, c, cx=.5, cy=.5, rot=0, tam=16):
    papel(x, y, w, h, rot=rot); p = d.enc(nit(f), x + .07, y + .07, w - .14, h - .5, cx, cy, nom); n(x, y + h - .42, w, nom, tam, c, al='c', b=True); return p
# 11 residentes
nueva('cuadro', ('hoja', 1.3)); logos(); tit('Vimos 20 especies: 14 son residentes', tam=40, res=(4.75, 4.0, VC))
A = [('dic25_garza', 'Garza nívea', .5, .2), ('dic4_garza_azul', 'Garza azul', .5, .0), ('dic4_huaco', 'Huaco común', .5, .5), ('ave_cormoran', 'Cormorán', .5, .5), ('ave_pelicano', 'Pelícano peruano', .5, .05), ('ave_gallineta', 'Gallineta común', .5, .5), ('ave_gallareta', 'Gallareta andina', .5, .5), ('ave_pato_colorado', 'Pato colorado', .5, .5), ('ave_pato_gargantilla', 'Pato gargantilla', .5, .5), ('ave_gaviota_gris', 'Gaviota gris', .5, .5), ('ave_gaviota_dominicana', 'Gaviota dominicana', .5, .5), ('ave_gaviota_belcher', 'Gaviota de Belcher', .5, .5), ('ave_ostrero', 'Ostrero americano', .5, .02), ('ave_gallinazo', ['Gallinazo cabeza roja'][0], .5, .5)]
for fi in range(3):
    m = d.marca(); fila = A[fi * 5:fi * 5 + 5]
    for j, (f, t, cx, cy) in enumerate(fila): tarjeta(.95 + j * 2.4, 1.4 + fi * 1.86, 2.27, 1.78, f, t, TI, cx, cy, tam=15.5)
    g = d.grupo(m, f'Fila {fi + 1}'); d.anima(g, 'entra^', .5, con=.25 if fi else None)
n(10.62, 5.35, 2.3, ['11 familias', 'y 7 órdenes'], 24, CT[3], -3, b=True)
# 12 visitantes
nueva('punto', ('empuje<', 1.0)); logos(); tit('Las otras 6 no son residentes', res=(.0, 2.35, CE))
B = [('dic25_rayadores_cerca', 'Rayador negro', 'visitante de la costa', 1.0, 1.4, 5.1, 3.2, .7, .75, 3, -1), ('dic4_franklin_cerca', 'Gaviota de Franklin', 'migra desde el norte; por confirmar', 6.35, 1.45, 3.2, 2.7, .5, .5, 2, 1), ('ave_zarapito', 'Zarapito trinador', 'migra desde el hemisferio norte', 9.8, 1.5, 3.1, 2.65, .5, .5, 2, -1), ('ave_vuelvepiedras', 'Vuelvepiedras', 'migra desde el hemisferio norte', 1.0, 4.85, 2.9, 2.4, .5, .5, 2, 1), ('ave_gaviota_andina', 'Gaviota andina', 'baja de la sierra', 4.15, 4.8, 2.9, 2.4, .5, .5, 4, -1), ('ave_paloma', 'Paloma doméstica', 'introducida', 7.3, 4.5, 2.9, 2.4, .5, .0, 0, 1)]
for i, (f, a, b, x, y, w, h, cx, cy, c, r) in enumerate(B):
    with d.paso('entra^', .45, con=.18 if i else None, junto=True): papel(x, y, w, h, rot=r); d.enc(nit(f), x + .1, y + .1, w - .2, h - .95, cx, cy, a); n(x + .1, y + h - .84, w - .15, a, 20 if i else 25, CT[c], b=True); n(x + .1, y + h - (.45 if i else .42), w - .15, b, 14.5 if i else 18, NE)
with d.paso('funde', .4): n(10.45, 4.55, 2.6, ['En octubre salieron', '18 especies.', 'Diciembre sumó dos:', 'la gaviota de Franklin', 'y el rayador negro.'], 19.5, TI)
# 13 conservación
nueva('raya', ('empuje<', 1.0)); logos(); tit('Dos por cuidar y una por confirmar', x=1.05, tam=40, res=(.0, 3.2, RS))
foto('ave_pelicano', 1.05, 1.5, 3.9, 3.1, -2, alt='Pelícano peruano, octubre'); n(5.25, 1.35, 6, 'Pelícano peruano', 30, CT[3], b=True); n(5.25, 1.92, 7.6, ['En Peligro en el Perú, Casi Amenazado en la lista mundial', 'Lo vimos en 4 de los 6 turnos:'], 21, NE)
for i, v in enumerate(['1', 'no', '2', '1', 'no', '5']):
    x = 5.25 + i * 1.22
    with d.paso('zoom', .2, espera=.02): papel(x, 2.95, 1.1, 1.12, 'FFFFFF' if v == 'no' else CT[i]); n(x, 2.95, 1.1, ['12-13 oct', '27 oct', '4 dic', '21 dic', '25 m.', '25 t.'][i], 14, GR if v == 'no' else BL, al='c'); n(x, 3.25, 1.1, v, 30, GR if v == 'no' else BL, al='c', b=v != 'no')
n(5.25, 4.15, 7.8, 'El 4 de diciembre, además, uno muerto', 18, GR)
foto('ave_vuelvepiedras', 1.05, 4.95, 2.35, 1.95, 1.5, alt='Vuelvepiedras'); n(3.6, 4.85, 3.4, 'Vuelvepiedras', 25, CT[2], b=True); n(3.6, 5.35, 3.3, ['Casi Amenazado en la', 'lista mundial desde 2024.', 'Uno, en octubre'], 19.5, NE)
foto('dic4_franklin_cerca', 7.35, 4.95, 2.35, 1.95, -1.5, alt='Gaviota de Franklin'); n(9.9, 4.85, 3.3, 'Gaviota de Franklin', 24, CT[0], b=True); n(9.9, 5.35, 3.2, ['Migratoria, la más', 'numerosa del sitio.', 'Falta que la confirme', 'un especialista'], 19.5, NE)
# 14 turno 1
nueva('lisa', ('hoja', 1.3)); logos(); tabs(0); tit('Octubre empezó repartido', res=(3.35, 2.3, 'FFD0B0'))
foto('cuad_oct', .95, 1.35, 6.5, 4.0, -1, .5, .75, 'La laguna, 12 de octubre', v='t1', lado='id')
ficha(0, 8.05, 1.45, 'de 6 a 9 de la mañana', 'las 6 zonas', '319 aves', 1.5)
Q = [('laguna', 105), ('barraje', 70), ('río arriba', 63), ('playa', 41), ('muro', 27), ('cauce', 13)]
n(8.05, 3.75, 4, 'Dónde estaban', 22, CT[0], b=True)
for i, (a, v) in enumerate(Q):
    y = 4.22 + i * .43
    n(8.05, y - .03, 1.5, a, 19, NE)
    with d.paso('barre>', .2, espera=.02): d.plumon([(9.5, y + .2), (9.5 + v * .018, y + .19)], CT[0], .2, i, False); n(9.65 + v * .018, y - .03, .8, str(v), 19, NE, b=True)
with d.paso('barre>', .5): n(.95, 5.55, 6.9, ['150 gaviotas, 95 patos, 43 gallinetas y gallaretas', 'y 31 aves de otros grupos'], 21, NE, b=True); n(.95, 6.25, 6.9, ['Casi todos los patos y gallinetas estaban en el', 'barraje y río arriba. Salieron 18 de las 20 especies.'], 20, NE)
# 15 turno 2
nueva(None, ('morph', 1.5), '0A1420'); d.viaja(d.enc(nit('garzas_cuadricula_oct', 1900), 0, 0, 13.333, 7.5, .5, .45, 'Garzas en el cauce, 27 de octubre'), 't2'); d.velo('08131C', 30); logos(); tabs(1)
with d.paso('entra>', .5): ficha(1, .7, .5, 'de 4 a 6 de la tarde', '4 zonas: sin barraje ni muro', '83 aves', -2)
with d.paso('rueda', .6): d.ovalo(3.0, 3.1, 6.9, 1.45, 'FFE45C', .07, 2)
with d.paso('entra^', .4, junto=True): papel(4.75, 1.72, 6.05, .72, AM, -1); n(4.9, 1.7, 6, 'Las garzas buscaban comida', 29, NE, -1, b=True)
with d.paso('entra^', .5, junto=True):
    papel(.7, 4.75, 5.35, 2.0, rot=1); n(.9, 4.82, 5, '30 garzas níveas', 27, CT[1], 1, b=True); n(.9, 5.35, 5.05, ['27 gallinetas y gallaretas, 19 gaviotas', '2 cormoranes, 2 huacos, 1 garza azul,', '1 pato y 1 zarapito'], 19.5, NE, 1)
with d.paso('entra^', .5, con=.2, junto=True):
    papel(6.6, 5.0, 5.4, 2.05, 'BDEBB0', -1.2); n(6.8, 5.05, 5.1, ['51 en la laguna, 23 en el cauce,', '8 en la playa y 1 en los arbustos'], 21, NE, -1.2, b=True); n(6.8, 5.98, 5.1, 'Entre los puentes ya había huellas de máquina', 18.5, NE, -1.2)
# 16 turno 3
nueva('azul', ('hoja', 1.3), '164FA3'); logos(); tabs(2); tit('La laguna amaneció llena', c=BL)
foto('dic4_laguna', .95, 1.4, 11.2, 2.75, -.6, .5, .5, 'La laguna, 4 de diciembre', v='t3')
with d.paso('rueda', .6): d.ovalo(2.4, 2.4, 3.8, 1.65, AM, .07, 3)
with d.paso('barre>', .3): n(6.6, 3.35, 5, 'unas 300 gaviotas, juntas', 26, AM, b=True)
ficha(2, .95, 4.45, 'de 5 a 6 de la mañana', '4 zonas: sin playa ni muro', 'unas 369 aves', -1)
for i, (f, t, c, cx, cy) in enumerate((('dic4_franklin_vuelo', 'salieron hacia el valle', CT[2], .5, .3), ('dic4_pelicanos', 'enfermo y muerto', CT[3], .5, .3), ('dic4_perros', '4 perros sueltos', CT[3], .7, .2))):
    x = 5.0 + i * 2.42
    with d.paso('entra^', .45, con=.2 if i else None, junto=True): papel(x, 4.4, 2.3, 2.0, rot=(1, -1.2, 1)[i]); d.enc(nit(f), x + .09, 4.49, 2.12, 1.4, cx, cy, t); n(x, 5.88, 2.3, t, 16.5, c, (1, -1.2, 1)[i], 'c', b=True)
with d.paso('barre>', .4): n(.95, 6.52, 11.6, ['También 23 gallinetas y gallaretas, 16 cormoranes, 13 patos y 17 más. Ese día, 4 aves muertas.', '356 en la laguna, 7 río arriba, 3 en el cauce y 3 en el barraje'], 18.5, BL)
# 17 turno 4
nueva('raya', ('hoja', 1.3)); logos(); tabs(3); tit('Llegó el rayador negro', x=1.05, res=(1.35, 3.4, RS))
ficha(3, 1.05, 1.4, 'de 4 a 5 de la tarde', '5 zonas (playa: al anochecer)', 'unas 338 aves', -1.2, w=4.0)
foto('dic_rayadores', 5.6, 1.4, 6.3, 3.75, 1, .5, .4, 'Rayadores y gaviotas en el banco, 21 de diciembre', v='t4')
with d.paso('barre>', .3): d.flechita((6.6, 4.3), (6.5, 3.4), CT[3], .07, -.1, 2); d.flechita((9.6, 4.3), (8.55, 2.75), TI, .07, .1, 3)
with d.paso('funde', .3): papel(5.8, 4.25, 2.75, .55, RS, -1); n(5.9, 4.2, 2.7, 'oscuros: rayadores', 20, NE, -1, b=True); papel(8.75, 4.25, 2.8, .55, CE, 1); n(8.85, 4.2, 2.75, 'blancas: gaviotas', 20, NE, 1, b=True)
with d.paso('funde', .4): n(1.05, 5.0, 4.6, ['unas 190 gaviotas', 'unos 110 rayadores'], 27, CT[3], b=True); n(1.05, 5.95, 4.6, ['20 cormoranes, 10 garzas,', '7 gallinetas y 1 pelícano'], 21, NE)
n(1.05, 3.75, 4.4, ['328 en la laguna, 5 en el barraje,', '5 río arriba. En el muro y en el', 'cauce, ninguna'], 19.5, NE)
with d.paso('barre>', .4): n(5.75, 5.5, 6.5, ['Había gente bañándose al lado del', 'banco del mar, y ese banco estaba vacío.'], 23, TI); n(5.75, 6.4, 6.5, 'Esa misma tarde nos quedamos hasta el anochecer.', 20, NE)
# 18 anochecer, toma y llegada
T18 = lambda: tit('La laguna, de tarde y al anochecer', c=BL)
nueva('negra', ('negro', 1.1), '171B20'); logos(); T18(); d.viaja(d.enc(nit('am_banistas_v6'), .95, 1.4, 8.4, 4.9, .5, .05, 'Bañistas junto al banco del mar'), 'marT')
d.ovalo(4.95, 2.35, 4.2, .85, AM, .07, 3); n(9.7, 1.9, 3.4, ['21 de diciembre,', 'por la tarde:'], 25, BL); n(9.7, 2.95, 3.4, ['el banco del mar,', 'con gente al lado', 'y sin aves'], 27, AM, b=True); d.toma(2.8)
K[0] -= 1; nueva('negra', ('morph', 1.6), '171B20'); logos(); T18()
d.viaja(d.enc(nit('am_banistas_v6'), .95, 1.35, 5.85, 1.75, .5, .08, 'Banco del mar por la tarde, con bañistas'), 'marT'); d.enc(nit('mar_noche'), 6.95, 1.35, 5.85, 1.75, .5, .5, 'Banco del mar al anochecer'); d.enc(nit('puente_tarde'), .95, 3.75, 5.85, 1.75, .5, .5, 'Banco del puente por la tarde'); d.enc(nit('puente_noche'), 6.95, 3.75, 5.85, 1.75, .5, .5, 'Banco del puente al anochecer')
d.ovalo(3.75, 1.85, 2.9, .62, AM, .05, 3); n(.95, 3.08, 6, 'Banco del mar, con gente: 0 aves', 22, BL); n(.95, 5.48, 6, 'Banco del puente, tarde: unas 330', 22, BL)
with d.paso('barre>', .4): n(6.95, 3.08, 6, 'a las 6:45, sin gente: unas 320', 22, AM, b=True)
with d.paso('barre>', .4): n(6.95, 5.48, 6, 'a las 6:46: unas 390', 22, AM, b=True)
with d.paso('barre>', .5): n(.95, 6.0, 12, ['La laguna pasó de unas 330 a unas 710 aves. Los datos indican que funciona como dormidero.', 'Lo del banco del mar coincide, no está probado: también cambió la hora.'], 20.5, 'FFB3CF', b=True)
fuente('21 de diciembre. Estimados ±25 %. En la playa había otra bandada de unas 300 gaviotas; no se suma', c='C9D2D8')
# 19 río
nueva('punto', ('negro', 1.0)); logos(); tit('Cuatro días después, otro río', res=(2.95, 1.75, 'E7C9A8'))
for i, (a, t, x, y) in enumerate([('rio_laguna_21', 'Laguna, 21 dic: quieta y con algas', .95, 1.35), ('rio_laguna_25', 'Laguna, 25 dic: turbia y con corriente', 6.75, 1.35), ('rio_puentes_21', 'Entre los puentes, 21 dic: charcos', .95, 4.0), ('rio_puentes_25', 'Entre los puentes, 25 dic (otro ángulo)', 6.75, 4.0)]):
    if i % 2: 
        with d.paso('barre>', .7, espera=.1 if i == 1 else 0): d.pegada(nit(a), x, y, 5.6, 2.2, 0, .07, .5, .3 if a == 'rio_laguna_25' else .55, alt=t)
    else: d.pegada(nit(a), x, y, 5.6, 2.2, 0, .07, .5, .3 if a == 'rio_laguna_25' else .55, alt=t)
    n(x + .05, y + 2.23, 5.8, t, 18.5, CT[3] if i % 2 == 0 else CT[4], b=True)
for y in (2.4, 5.05):
    with d.paso('barre>', .25): d.flechita((6.15, y), (7.1, y), CT[0], .1, 0, 3, .3)
with d.paso('funde', .4): n(.95, 6.6, 12, 'Causa probable: crecida por lluvias aguas arriba. No medimos el caudal.', 22, NE, b=True)
fuente('Radio Uno (24 de diciembre de 2026) y Nomberto (La República, 26 de diciembre de 2026) informaron la crecida aguas arriba', tam=14)
# 20 turno 5
nueva('morada', ('hoja', 1.3), '4B2A9B'); logos(); tabs(4); tit('La mañana del 25, muchas en la playa', c=BL, tam=40)
foto('dic25_playa', .95, 1.4, 5.5, 3.5, -1.2, .5, .5, 'Playa, mañana del 25 de diciembre', v='t5')
n(1.0, 5.05, 5.5, ['68 aves en la playa:', '67 gaviotas y 1 cormorán'], 22, AM, b=True)
ficha(4, 6.95, 1.45, 'de 6:30 a 7 de la mañana', 'las 6 zonas', 'unas 159 aves', 1.2, w=4.0)
with d.paso('entra^', .5, junto=True): papel(6.9, 3.8, 5.15, 2.05, rot=-1); d.enc(nit('dic25_fila_lejos'), 7.0, 3.9, 2.55, 1.85, .35, .3, 'Fila de aves oscuras'); d.ovalo(7.08, 4.5, 2.35, .42, 'FF9A3D', .05, 3); n(9.65, 3.88, 2.4, ['40 rayadores', 'probables'], 22, CT[4], -1, b=True); n(9.65, 4.72, 2.4, ['aves oscuras, sin', 'foto de cerca'], 17.5, NE, -1)
with d.paso('barre>', .4): n(6.95, 6.05, 5.3, ['84 en la laguna, 5 en el barraje, 2 en', 'el cauce; ninguna río arriba ni en el muro'], 19, BL)
n(1.0, 6.15, 5.7, ['99 gaviotas en total, 9 garzas níveas,', '6 gallinetas probables y 5 cormoranes'], 19, BL)
# 21 turno 6
nueva('cuadro', ('morph', 1.5)); logos(); tabs(5); tit('Los rayadores seguían en los bancos', tam=40, res=(.6, 2.1, 'B5EBE6'))
foto('dic25_bandada_mixta', 3.95, 1.4, 5.0, 3.6, .8, .5, .5, 'Rayadores y gaviotas de Franklin', v='t6')
ficha(5, .85, 1.45, 'de 5:30 a 6:20', 'las 6 zonas', 'unas 211 aves', -1.5, w=2.85)
with d.paso('barre>', .35): n(.95, 3.75, 2.9, ['102 gaviotas', 'y 69 rayadores'], 24, CT[5], b=True); n(.95, 4.65, 2.9, ['11 gallinetas, 9 garzas,', '5 cormoranes, 1 huaco'], 17.5, NE)
with d.paso('entra<', .45, junto=True): papel(9.35, 1.45, 2.85, 2.2, rot=1.5); d.enc(nit('dic25_patos'), 9.45, 1.55, 2.65, 1.5, .8, .3, 'Patos río arriba del puente'); n(9.4, 3.02, 2.8, ['río arriba:', '9 patos, probable'], 15, CT[5], 1.5, 'c', b=True)
with d.paso('entra<', .45, con=.2, junto=True): papel(9.35, 3.95, 2.85, 2.2, rot=-1.5); d.enc(nit('dic25_pelicanos'), 9.45, 4.05, 2.65, 1.5, .3, .5, 'Pelícanos frente a la playa'); n(9.4, 5.55, 2.8, 'En el mar: 5 pelícanos', 16, CT[5], -1.5, 'c', b=True)
with d.paso('entra^', .45, con=.2, junto=True): papel(.95, 5.55, 2.7, 1.45, rot=1); d.enc(nit('dic25_ave_muerta'), 1.03, 5.63, 1.25, 1.29, .4, .4, 'Ave muerta'); n(2.33, 5.68, 1.35, ['un ave muerta;', 'la gaviota de', 'encima, viva'], 13.5, CT[3], 1, b=True)
with d.paso('barre>', .4): n(3.95, 5.3, 5.3, ['169 en la laguna, 21 en la playa,', '17 río arriba, 3 en el barraje,', '1 en el cauce y 0 en el muro'], 21, NE)
# 22 dónde
nueva('lisa', ('funde', .8)); logos(); tit('Dónde estaban en cada turno', res=(0, 1.35, AM))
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
