"""Guía de exposición y estudio (docx + md). El «qué decir» sale de las notas del PPTX.
Uso: python3 hacer_guia.py deck.pptx salida_sin_extension"""
import sys, re
from pptx import Presentation
from docx import Document
from docx.shared import Pt, RGBColor, Cm
P = Presentation(sys.argv[1]); SAL = sys.argv[2]
TIT = {1: "Portada", 2: "Por qué este lugar", 3: "Las cuatro preguntas", 4: "Mapa: dónde contamos", 5: "Turnos y zonas", 6: "Cómo contamos", 7: "Qué tan bien contamos", 8: "Las 20 especies", 9: "Cuántas aves", 10: "El rayador negro", 11: "Los patos y el cauce", 12: "La diversidad", 13: "Tarde y anochecer", 14: "Las amenazas", 15: "Qué proponemos", 16: "Lo que falta observar", 17: "Respuestas", 18: "Video 3D", 19: "Referencias"}
nota = {i: s.notes_slide.notes_text_frame.text for i, s in enumerate(P.slides, 1)}
seg = {i: int(m.group(1)) if (m := re.search(r"(\d+) s[).]", n)) else (40 if i == 17 else 0) for i, n in nota.items()}
limpia = lambda n: re.sub(r"\s*\((Dar clic; )?\d+ s\.?\)", "", re.sub(r"^PERSONA \d\. ", "", n)).strip()
PER = {1: ([1, 2, 3, 4, 18], "El lugar y las preguntas; presenta el video final"), 2: ([5, 6, 7, 8], "Cómo contamos y qué especies hay"), 3: ([9, 10, 11, 12], "Cuántas aves y qué cambió"), 4: ([13, 14, 15, 16], "El anochecer, las amenazas y las propuestas")}
PREG = {
 1: [("¿Por qué eligieron este sitio?", "Es un humedal dentro de la ciudad, en pleno desierto, y no encontramos ningún conteo de aves centrado en él. En el valle bajo de Ilo hay 78 especies registradas (Caira, 2014) y en Pozo Lizas 28 (Pizarro-Neyra, 2015)."),
     ("¿Qué es una línea base?", "La primera medición ordenada de un lugar. Sirve para comparar: si alguien cuenta en los mismos meses y zonas de 2027 con el mismo método, sabrá si hay más o menos aves."),
     ("¿Por qué el barraje y el muro no están en el mapa?", "Porque no registramos su posición con GPS. Preferimos decirlo antes que dibujarlos a ojo.")],
 2: [("¿Por qué comparan solo tres zonas?", "Porque la laguna, el cauce y el río arriba del puente son las únicas que se contaron en los cuatro turnos. Si sumáramos zonas que faltan en algún turno, parecería que hubo más o menos aves solo por haber mirado más o menos sitios."),
     ("¿Usaron inteligencia artificial?", "Sí, y lo decimos. Los dos conteos de los grupos grandes se hicieron con apoyo de Claude, así que no son del todo independientes. Las diferencias entre ambos, de 18 % como máximo, caben en el ±25 % que usamos para los grupos densos o lejanos. Falta que una persona haga un segundo conteo."),
     ("¿Cómo evitaron contar dos veces la misma ave?", "No sumamos fotos. En cada zona tomamos, para cada grupo, la foto donde salen más aves (conteo máximo)."),
     ("¿Por qué la garza grande cuenta y la gaviota de Franklin no?", "Las dos son probables. La garza grande está en la lista del informe con esa advertencia; la de Franklin se dejó fuera hasta tener una foto cercana o la opinión de un especialista. Aun sin la garza grande serían 19 especies: no cambia las conclusiones.")],
 3: [("Si hay 20 especies, ¿por qué el índice va por grupos?", "Porque a distancia no se separan todas las especies: gaviotas, gallinetas con gallaretas y patos se contaron juntos. Usamos los mismos 15 grupos en los cuatro turnos. Eso baja el índice: con las especies separadas y todas las zonas, la mañana de octubre daría 1,94 en vez de 1,34. Por eso no se compara directamente con otros estudios."),
     ("¿Qué hay en «Otras»?", "Cormorán, garza nívea, garza azul, garza grande, huaco, pelícano y paloma. Cada una cuenta como un grupo aparte en el índice; solo se juntan en el gráfico para que se lea."),
     ("¿Se puede comparar una mañana con una tarde?", "Con cuidado, porque la hora también cambia las aves. Por eso miramos también tarde contra tarde: 1,35 el 27 de octubre y 1,06 el 21 de diciembre, y la baja también es significativa (p = 0,005)."),
     ("¿El 4 de diciembre también fue menos diverso?", "Bajó a 1,14, pero no alcanza nuestro límite (p = 0,025 frente a 0,0083). Solo el 21 de diciembre difiere de octubre."),
     ("¿Influyó la marea?", "Puede ser. Subía en octubre y bajaba el 4 de diciembre, así que hora, fecha y marea no se pueden separar con estos datos. Por eso proponemos anotarla siempre."),
     ("Si hay más aves, ¿por qué baja la diversidad?", "Porque el índice no mide cuántas aves hay, sino qué tan repartidas están entre los grupos. El 21 de diciembre dos grupos, gaviotas y rayadores, sumaron el 89 %."),
     ("¿Qué significa p = 0,0009?", "Que, si la diversidad real fuera igual en los dos turnos, una diferencia así de grande saldría por azar menos de 1 vez en 1000. Es menor que nuestro límite corregido, 0,0083 (0,05 dividido entre 6 comparaciones). Es un valor optimista, porque las aves en bandada no llegan una por una."),
     ("¿Qué tan firme es ese resultado?", "Variamos en ±25 % las gaviotas y los rayadores: la diferencia siguió siendo significativa en 7 de 9 combinaciones frente a la mañana de octubre y en 6 de 9 frente a la tarde."),
     ("¿Las obras echaron a los patos?", "No lo podemos afirmar. Coincide en fecha y lugar, pero no medimos la causa y el 21 de diciembre no contamos el barraje, donde en octubre había otros 45. El 4 de diciembre sí lo contamos y no había patos."),
     ("¿Las 143 gallinetas del 4 de diciembre son seguras?", "No del todo. Se contaron a distancia y una parte pudo ser rayador. El informe pide revisar esas fotos."),
     ("¿Es la primera vez que hay rayadores en Ilo?", "No. Es el primer registro seguro de este monitoreo (el 4 de diciembre pudo haber algunos entre las aves oscuras). Pizarro-Neyra ya lo anotó en la playa Pozo Lizas en 2015.")],
 4: [("¿Los bañistas espantan a las aves?", "Es una hipótesis. El banco del mar estaba vacío con gente al lado y se llenó cuando ya no había nadie, pero también cambió la hora. Se prueba contando tardes con y sin bañistas."),
     ("¿Por qué una franja de 60 a 100 m?", "Es la distancia que recomiendan Yorio y Quintana (1996) para observar cormoranes y gaviotines en la Patagonia. En Sudáfrica las aves huyeron, en promedio, a 73,5 m, y algunas garzas a más de 100 m (Coetzer y Bouwman, 2017)."),
     ("¿Cabe una franja de 100 m en ese lugar?", "Completa, no: en la imagen satelital hay unos 100 m entre la playa y el puente. En la práctica sería no entrar a la laguna ni a los bancos y observar desde un punto fijo alejado. Esto es idea nuestra al ver el mapa, no un resultado del informe; por eso decimos que hay que ajustar la distancia aquí."),
     ("¿De qué murieron las aves?", "No se sabe. Hubo cuatro aves muertas y un pelícano enfermo el 4 de diciembre. No hay evidencia de influenza aviar en este caso; por prudencia se avisa a SENASA y SERFOR y no se tocan."),
     ("¿Esto vale para todo el año?", "No. Son cuatro turnos en tres meses. Falta observar por lo menos hasta abril.")]}
GLO = [("Riqueza", "Cuántas especies distintas hay. Aquí, 20."), ("Abundancia", "Cuántos individuos hay. Aquí, de 74 a unos 338 por turno en las tres zonas."), ("Índice de Shannon (H′)", "Mide qué tan repartidas están las aves entre los grupos. Sube con muchos grupos parejos; baja cuando pocos dominan. 1,34 → 1,35 → 1,14 → 1,06."), ("Índice de Simpson (1 − D)", "Probabilidad de que dos aves tomadas al azar sean de grupos distintos. Bajó de 0,67 a 0,57."), ("Prueba t de Hutcheson", "Compara dos índices de Shannon para ver si la diferencia es mayor que el azar."), ("Conteo máximo", "Quedarse con la foto que muestra más aves de cada grupo, en vez de sumar fotos."), ("Residente / migratoria boreal", "Vive aquí todo el año / llega desde el hemisferio norte. En la lista hay 15 residentes y 2 boreales."), ("Dormidero", "Lugar donde muchas aves se juntan a pasar la noche."), ("Banco de grava", "Islote de piedras que asoma en la laguna. Hay dos: el del mar y el del puente."), ("Barraje", "Una de las seis zonas de conteo. No está en el mapa porque su posición no se registró con GPS, y no entra en la comparación."), ("Instrumento de gestión ambiental", "Estudio que la Ley N.° 27446 exige a los proyectos que pueden afectar el ambiente."), ("SENASA y SERFOR", "Autoridades de sanidad agraria y de fauna silvestre. A ellas se avisa por aves muertas o enfermas.")]
CLAVE = ["20 especies: 15 residentes, 2 migratorias boreales, 1 altitudinal (gaviota andina), 1 visitante (rayador) y 1 introducida (paloma). La única En Peligro en el Perú es el pelícano peruano.", "Aves en las tres zonas: 156 → 74 → ~306 → ~338.", "Shannon: 1,34 en la mañana de octubre y 1,06 el 21 de diciembre.", "Laguna el 21 de diciembre: ~330 en la tarde y ~710 al anochecer.", "Patos: 50 → 1 → ~13 → 0. Rayadores: unos 110, confirmados solo el 21 de diciembre.", "Margen de los conteos grandes: ±25 %."]
PRAC = ["Explica con tus palabras por qué más aves no significa más diversidad.", "¿Qué tres zonas se comparan y por qué?", "¿Qué dato mostrarías para defender que hay que contar también al anochecer?", "Di dos cosas que el informe NO puede afirmar.", "¿Qué harías en enero para mejorar este monitoreo?"]
RESP = ["El índice depende del reparto: el 21 de diciembre dos grupos sumaron el 89 %, por eso bajó a 1,06 aunque hubo ~338 aves.", "Laguna, cauce y río arriba del puente, porque se contaron en los cuatro turnos.", "La laguna pasó de ~330 a ~710 aves entre la tarde y las 18:45 h.", "Que las obras causaron la salida de los patos y que los bañistas vaciaron el banco; tampoco que esto valga para todo el año.", "Contar las seis zonas a las 06:00 y 16:00 h y al anochecer, anotar marea y observadores, usar zoom y hacer un segundo conteo por otra persona."]
REC = ["Diapositiva 7: di solo «recontamos los grupos grandes del 21 de diciembre, con apoyo de IA, y la mayor diferencia fue 18 %» (ahorra 25 s).", "Diapositiva 16: muestra el calendario y di solo «falta de enero a abril» (ahorra 30 s).", "Diapositiva 3: lee solo las cuatro preguntas (ahorra 20 s).", "No recortes la 9, la 12, la 13 ni la 15: ahí están los resultados y la propuesta."]
tot = sum(seg.values()); M = []; d = Document()
st = d.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(11)
for se in d.sections: se.left_margin = se.right_margin = Cm(2.2); se.top_margin = se.bottom_margin = Cm(2)
def h(t, n=1):
    M.append("\n" + "#" * n + " " + t + "\n"); x = d.add_heading(t, n - 1)
    for r in x.runs: r.font.color.rgb = RGBColor(0x2F, 0x5D, 0x46); r.font.name = "Calibri"
def par(t, neg=None, est=None):
    M.append(("- " if est else "") + (f"**{neg}** " if neg else "") + t + ("" if est else "\n")); p = d.add_paragraph(style=est)
    if neg: p.add_run(neg + " ").bold = True
    p.add_run(t)
h("Guía de exposición y estudio: aves del río Osmore")
par(f"19 diapositivas para cuatro personas. Hablado a ritmo normal dura unos {round(tot/60)} minutos. Fuente: informe final del grupo, 2026. Cada uno elige qué persona es; en las diapositivas no aparece quién expone.")
h("La idea en tres frases", 2); par("La desembocadura del Osmore tiene 20 especies de aves registradas. En diciembre hubo muchas más aves que en octubre, pero menos variadas. Y la laguna es también un dormidero: al anochecer del 21 de diciembre tenía más del doble de aves que en la tarde.")
h("Seis datos para saber de memoria", 2)
for c in CLAVE: par(c, est="List Bullet")
h("Qué dice cada persona", 2)
for k, (ds, tema) in PER.items():
    s_ = sum(seg[i] for i in ds); h(f"Persona {k}: {tema} ({s_//60} min {s_%60:02d} s)", 3)
    for i in ds: par(limpia(nota[i]), f"Diapositiva {i}. {TIT[i]} ({seg[i]} s).")
    par("", "Si el profesor pregunta:")
    for q, r in PREG[k]: par(r, q, "List Bullet")
h("Diapositiva 17: los cuatro cierran", 3); par(limpia(nota[17]).replace("CIERRE, cada uno", "Cada uno"))
h("Si falta tiempo", 2)
for c in REC: par(c, est="List Bullet")
h("Glosario", 2)
for a, b in GLO: par(b, a + ":", "List Bullet")
h("Practica antes de exponer", 2)
for i, q in enumerate(PRAC, 1): par(q, f"{i}.")
h("Respuestas", 3)
for i, q in enumerate(RESP, 1): par(q, f"{i}.")
h("Antes de exponer", 2)
for c in ["Instala las letras del afiche (carpeta «Letras_para_instalar») en tu computadora y en la del aula; sin ellas, PowerPoint cambia la letra y los textos se mueven. Si no se puede, expongan con el PDF y abran el video aparte.", "Abre el PowerPoint en la computadora del aula y prueba el video de la diapositiva 18. Lleva también el .mp4 suelto en un USB.", "Diapositiva 18: primero di la introducción (unos 20 s) y recién ahí da clic; el video dura 30 s y no tiene audio.", "Ensayen una vez con cronómetro. Si pasan de 15 minutos, usen la lista de recortes.", "Pendiente del informe: revisar las fotos del 4 de diciembre (¿gallinetas o rayadores?) y confirmar la gaviota de Franklin y la garza grande con un especialista."]: par(c, est="List Bullet")
open(SAL + ".md", "w", encoding="utf-8").write("\n".join(M).strip() + "\n"); d.save(SAL + ".docx"); print("total", tot, {k: sum(seg[i] for i in v[0]) for k, v in PER.items()})
