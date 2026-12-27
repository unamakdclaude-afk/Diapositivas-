"""Guía de exposición (docx + md) de la v6. Uso: python3 hacer_guia.py salida_sin_extension. El guion sale de notas_orador.json (números del PDF)."""
import sys, json, os
from docx import Document
from docx.shared import Pt, RGBColor, Cm
N = {int(k): v for k, v in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'notas_orador.json'), encoding='utf-8')).items()}; SAL = sys.argv[1]
TIT = ['Portada', 'Por qué aquí', 'Las normas', 'Los objetivos', 'Las seis zonas', 'Los seis turnos', 'Cómo contamos', 'Qué tan seguro es cada número', 'El margen de error', 'La luz engaña', 'Las 14 residentes', 'Las 6 que vienen de fuera', 'Las que hay que cuidar', 'Turno 1: 12 y 13 de octubre', 'Turno 2: 27 de octubre', 'Turno 3: 4 de diciembre', 'Turno 4: 21 de diciembre', 'El anochecer del 21', 'El cambio del río', 'Turno 5: 25 de diciembre, mañana', 'Turno 6: 25 de diciembre, tarde', 'Dónde estaban', 'Dos totales', 'Grupos de aves', 'Diversidad', 'Los otros índices', 'Diferencias de verdad', 'Qué comen', 'Cómo es el rayador', 'La época del rayador', 'Los patos', 'Otros humedales', 'Amenazas', 'Límites', 'Conclusiones', 'Línea base', 'Qué pedimos', 'Próximos conteos', 'Video 3D', 'Referencias']
seg = {i: max(5, round(len(v.split()) / 130 * 60 / 5) * 5) for i, v in N.items()}; seg[39] = 35
mm = lambda s: f'{s // 60} min {s % 60:02d} s'; T = lambda a, b: sum(seg[i] for i in range(a, b + 1))
NOM = os.environ.get('EXPOSITORES', 'Persona 1|Persona 2|Persona 3|Persona 4').split('|')     # EXPOSITORES="A|B|C|D" para la copia del chat; en el repo va sin nombres
PER = [(NOM[0], 1, 8, 'el lugar y cómo contamos'), (NOM[1], 9, 17, 'el error, las especies y los turnos 1 a 4'), (NOM[2], 18, 27, 'el anochecer, el río, los turnos 5 y 6 y la comparación'), (NOM[3], 28, 40, 'qué comen, rayador, patos, amenazas, conclusiones y qué pedimos')]
PREG = [
 [('¿Por qué comparan solo tres zonas?', 'Porque laguna, cauce y río arriba del puente son las únicas que se contaron en los seis turnos. Con las demás, un turno tendría más aves solo por haber visitado más sitios.'),
  ('¿Qué hizo la herramienta de inteligencia artificial?', 'Apoyó el conteo de las fotos de diciembre; los autores revisamos los resultados. Los grupos grandes se contaron dos veces y la diferencia fue de 0 a 18 %. El segundo conteo en otra foto usó la misma herramienta, así que no es del todo independiente, y lo decimos en el informe.'),
  ('¿Por qué ±25 %?', 'Es el margen que usa el informe para los grupos densos o lejanos. El segundo conteo salió entre 0 y 18 % distinto, dentro de ese margen. No es igual para todo: ±35 % en los rayadores probables, ±50 % en las gallinetas probables y ±10 % en los rayadores de la tarde del 25.'),
  ('¿Qué diferencia hay entre «estimado» e «identificación probable»?', 'En estimado la duda es cuántas aves hay. En identificación probable la duda es qué ave es: el número sí es confiable.'),
  ('¿Dónde empieza «río arriba del puente»?', 'En el puente del ferrocarril, el de vigas naranjas. El tramo entre los dos puentes es el barraje.')],
 [('¿El 21 no fueron al barraje ni al muro?', 'Sí se revisaron: el barraje tuvo 5 aves y el muro ninguna. La playa se recorrió solo al anochecer.'),
  ('¿Cómo saben que son gaviotas de Franklin?', 'Por las fotos en vuelo del 4 de diciembre: manto gris, media capucha oscura y punta del ala negra separada por una banda blanca. No todas se pueden identificar una por una; conviene que un especialista valide el registro.'),
  ('¿Seguro que la laguna es un dormidero?', 'Los datos lo indican: el 21 pasó de unas 330 a unas 710 aves al anochecer, y el 4 estaba llena al salir el sol. Es un solo recorrido de noche; hay que repetirlo.'),
  ('¿Midieron la crecida?', 'No. La causa probable es la lluvia aguas arriba, según la prensa (ríos Tumilaca y Otora). No hay dato del caudal en la desembocadura.'),
  ('¿Por qué «probables» los 40 rayadores del 25?', 'Eran aves oscuras lejanas, sin foto de cerca. Se asignaron por la silueta y porque esa tarde había 69 rayadores claros en la misma laguna. Podrían ser en parte gaviotas grises o juveniles.')],
 [('Si hay más aves, ¿por qué baja la diversidad?', 'Porque Shannon mide el reparto. El 4 de diciembre 82 % eran gaviotas; con dos grupos que suman casi todo, el índice baja aunque haya más aves.'),
  ('¿El 21 de diciembre difiere de octubre?', 'Solo de la tarde del 27 (p = 0,0011). Con la mañana del 12 y 13, p = 0,0040, que no pasa el nivel corregido de 0,0033.'),
  ('¿Y si los 40 rayadores fueran gaviotas?', 'El total sigue en 86. La diversidad bajaría de 1,20 a 0,62, el turno sería menos diverso que los de octubre, y las que comen peces pasarían de 56 a 9 %.'),
  ('¿Las obras ahuyentaron a los patos?', 'Coincide en el tiempo, pero no lo prueba. En la tarde del 25 aparecieron nueve patos río arriba.'),
  ('¿Los bañistas dejan vacío el banco?', 'El 21 el banco del mar tenía 0 aves con gente al lado y unas 320 sin gente. Es una sola tarde y también cambió la hora. Para probarlo hay que contar en tardes con y sin bañistas.'),
  ('¿De dónde sale la franja de 60 a 100 metros?', 'Es la distancia que recomiendan Yorio y Quintana (1996) para observar cormoranes y gaviotines en la Patagonia.'),
  ('¿Las aves murieron de gripe aviar?', 'No se sabe. No hay evidencia de que sea el caso; por eso se pide avisar a SENASA y SERFOR.')]]
P_ = PREG; PREG = [[P_[0][0], P_[0][1], P_[0][3], P_[0][4]], [P_[0][2], P_[1][0], P_[1][1]], P_[1][2:] + P_[2][:3], P_[2][3:]]
CL = ['Seis turnos y seis días de campo. Totales: 319, 83, ~369, ~338, ~159 y ~211 aves.', 'Tres zonas comunes: ~181, 74, ~366, ~333, ~86 y ~187. Son otro número: no mezclarlos.', 'Shannon: 1,26, 1,35, 0,76, 1,01, 1,20 y 1,26.', '20 especies: 14 residentes, 3 migratorias del norte, 1 de altura, 1 visitante y 1 introducida.', 'Anochecer del 21: banco del mar de 0 a ~320; laguna de ~330 a ~710.', 'Aves muertas: 5 (cuatro el 4 de diciembre y una el 25).']
REC = [('Si faltan 2 minutos', 'no pongas el video (39, 35 s), salta la 32 (20 s), la 24 (15 s) y la 28 (25 s), y en la 9 di solo «fallamos entre 0 y 18 %» (15 s).'), ('Si faltan 4 minutos', 'además, salta la 9, la 26 y la 36, une la 11 y la 12 en una frase («20 especies, 14 residentes») y resume la 3 y la 30 en una frase cada una.'), ('Nunca recortes', 'las seis de los turnos (14, 15, 16, 17, 20 y 21), el anochecer (18), las amenazas (33) ni las conclusiones (35).')]
M = []; d = Document(); st = d.styles['Normal']; st.font.name = 'Calibri'; st.font.size = Pt(11)
for se in d.sections: se.left_margin = se.right_margin = Cm(2.2); se.top_margin = se.bottom_margin = Cm(2)
def h(t, n=1):
    M.append('\n' + '#' * n + ' ' + t + '\n'); x = d.add_heading(t, n - 1)
    for r in x.runs: r.font.color.rgb = RGBColor(20, 20, 20); r.font.name = 'Calibri'
def par(t, neg=None, est=None):
    M.append(('- ' if est else '') + (f'**{neg}** ' if neg else '') + t + ('' if est else '\n')); p = d.add_paragraph(style=est)
    if neg: p.add_run(neg + ' ').bold = True
    p.add_run(t)
LB = 'List Bullet'
h('Guía de exposición: aves del río Osmore (v6, cuaderno de campo)'); par(f'40 diapositivas para cuatro personas. Hablado a ritmo normal son {mm(T(1, 40))}, y con la espera de cada clic (unos 2 s) queda cerca de los 20 minutos. Ensáyenla una vez con reloj. Todo sale del informe ornitológico corregido.')
h('Reparto', 2)
for a, i, j, t in PER: par(f'diapositivas {i} a {j}, {t}. {mm(T(i, j))}.', a + ':', LB)
h('Cómo se maneja', 2)
for c in ['Un clic = una diapositiva. Lo demás se mueve solo.', 'Espera de 2 a 4 segundos después de cada clic. Si te adelantas, PowerPoint puede completar el dibujo y pedir otro clic.', 'Antes de la 18 hay una escena que pasa sola (la foto del banco vacío): no des clic ahí.', 'Los números de esta guía son los del PDF. En PowerPoint, desde la 18 hay uno más.', 'Instala la letra Kalam (dos archivos del zip) en la computadora del aula. Si no se puede, usa el PDF.', 'Las cámaras necesitan PowerPoint 2019, 2021 o 365; el pase de hoja, 2013 o posterior.']: par(c, est=LB)
h('Lo que el informe trae y las diapositivas no', 2)
for c in ['La baja entre el 21 y el 25: 74 % menos aves por la mañana y 44 % menos por la tarde, en las tres zonas. La mezcla de aves fue casi igual en la tarde (Morisita-Horn 0,98; mide otra cosa que la diversidad).', 'La diversidad de Santa Rosa (hasta 2,46 en su zona más variada) y las fallas del GPS (3 de 14 fotos del 21 y todas las del 25).', 'Diversidad con las seis zonas (Tabla 11): 1,38 en la mañana de octubre, 1,04 y 1,34 el 25.', 'El índice Chao1, la rarefacción, las fórmulas, el agrupamiento de turnos, el viento, la humedad y la marea de cada turno, y la simulación del error: el 4 y el 21 quedaron por debajo de octubre en más del 98 % de los casos.', 'La clave para separar aves oscuras (Figura 5) y las fotos una por una (anexos).', 'Las 14 aves del techo de la Concha Acústica: fuera de las seis zonas, no se cuentan.', 'Los patos, gallinetas y gallaretas fueron 38 % en octubre y de 1 a 11 % en diciembre.', 'El río también llegó al mar el 15 de noviembre, algo inusual según Radio Uno.', 'Hacer las obras fuera de los meses con más aves, cuando la emergencia lo permita.']: par(c, est=LB)
h('Datos para saber de memoria', 2)
for c in CL: par(c, est=LB)
for k, (a, i, j, t) in enumerate(PER):
    h(f'{a}: {t} ({mm(T(i, j))})', 2)
    for q in range(i, j + 1): par(N[q], f'{q}. {TIT[q - 1]} ({seg[q]} s).')
    h(f'Preguntas probables para {a}', 3)
    for q, r in PREG[k]: par(r, q, LB)
h('Si falta tiempo', 2)
for a, b in REC: par(b, a + ':', LB)
h('Palabras que se usan', 2)
for a, b in [('Turno', 'una salida de conteo; el 25 de diciembre hubo dos.'), ('Zonas comunes', 'laguna, cauce y río arriba del puente.'), ('Shannon', 'qué tan repartidas están las aves entre los grupos. Más alto, más variado.'), ('Simpson', 'la probabilidad de que dos aves tomadas al azar sean de grupos distintos.'), ('Equidad (Pielou)', 'qué tan parejos son los grupos; 1 es totalmente parejo.'), ('Margalef', 'riqueza de grupos según el número de aves.'), ('Dominancia (Berger-Parker)', 'la parte del total que es del grupo más numeroso.'), ('Dormidero', 'lugar donde muchas aves pasan la noche.'), ('Línea base', 'la primera medida, para comparar después.'), ('Descolmatación', 'sacar el material acumulado en el río.')]: par(b, a + ':', LB)
open(SAL + '.md', 'w', encoding='utf-8').write('\n'.join(M).strip() + '\n'); d.save(SAL + '.docx'); print([mm(T(i, j)) for _, i, j, _ in PER], mm(T(1, 40)))
