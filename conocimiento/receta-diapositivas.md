# Receta: cómo hacer las diapositivas (método que funcionó)

Probada el 2026-12-12 con `proyectos/prueba-monitoreo-agua/` (v2). Opinión de sbx: **«decente, todavía no al 100 %, pero mejoró mucho»** frente a la v1 («parece IA»).
Este es el método por defecto. Si algo mejora, actualizar esta receta (Regla 4) y anotar la fecha.

> **Regla prioritaria n.º 1 (ver `CLAUDE.md`):** cada diapositiva nueva tiene que ser diferente; nunca hagas una diapositiva igual a otra. Aplica para Sebas y para KIRITO.

## A. Método corto (leer esto primero; el resto es detalle)
Escrito el 2026-12-22 con lo que corrigieron los revisores (`proceso-equipo-revisor.md`). Si algo de abajo lo contradice, manda esta parte.

**Paso 1 – Una hoja antes de abrir el generador.** Por cada diapositiva escribir 4 líneas:
1. *Idea*: la única frase que el público debe recordar.
2. *Prueba*: la imagen, gráfico o mapa que la demuestra. Preguntarse: «si tapo el texto, ¿la imagen sigue diciendo la idea?». Si no, cambiar la imagen, no el texto.
3. *Fuente*: de dónde sale cada cifra y a quién pertenece (¿es nuestro o de otro estudio?).
4. *Pregunta*: lo primero que preguntaría el jurado. Responderla en la diapositiva o en las notas.

**Paso 2 – Un solo caso que atraviese el deck.** Mejor un río, un montón o una muestra seguida de principio a fin que cinco fotos de cinco países. Buscar primero el caso local (Ilo, Moquegua).
- **Primero el informe oficial más reciente** (ANA, OEFA, SENAMHI, Defensoría, CENEPRED; casi todos están en `sinia.minam.gob.pe`). Trae datos medidos **y fotos reales del lugar**: `pdfimages -png informe.pdf` las saca. Sirve cuando Wikimedia bloquea y es mejor que cualquier foto genérica.
- **Cada diapositiva responde una pregunta que dejó la anterior** (¿qué tiene? → ¿de dónde viene? → ¿qué no se ve? → ¿para qué sirvió?). Si la 1 pregunta por un río, la 2 usa los datos de **ese** río, no del vecino que da un número más grande.

**Paso 3 – Componer distinto cada vez.** Elegir la distribución según la idea: proceso → el mismo objeto en cada paso; comparación → dos imágenes iguales en tamaño y encuadre; norma → la lectura real puesta sobre el rango permitido; lugar → mapa; cantidad → gráfico con el dato clave en verde.

**Paso 4 – Escribir corto y exacto.**
- Título de 3 a 8 palabras. Pie de imagen: una palabra o frase de una línea.
- Verbo según el estado real: *se propone, se probará, se midió*. Nunca dar por hecho lo que aún no pasó.
- Lo ajeno se dice en el texto grande («en otro estudio»), no solo en el crédito.
- Foto que no es del lugar: «foto referencial».
- **El matiz va en la pantalla, no solo en las notas.** Si la frase corta puede leerse como acusación o como disculpa (p. ej., mina frente a origen natural), se cambia la frase. «Antes de la mina» no es lo mismo que «aguas arriba de la mina».
- Un monto o un logro se escribe con su alcance: inicial, estimado, en qué año y para qué. No insinuar que medir lo causó si ninguna fuente lo dice.
- Todo límite dice para qué uso es (riego, beber) y de qué norma sale.
- Nada de «[por completar]» en una diapositiva: si falta un dato, se quita y se avisa en el chat.

**Paso 5 – Revisar el PNG como si fuera de otro.** Lista de 10 segundos por diapositiva:
- ¿algún texto choca, llega al borde o deja una palabra sola en la última línea?
- ¿las líneas y recuadros caen justo sobre lo que señalan?
- ¿los textos hermanos empiezan a la misma distancia de su imagen?
- ¿las fotos a sangre tocan de verdad la franja y el borde, sin rendijas?
- ¿un color distinto significa algo? Si no, usar el mismo. Un color tiene **un solo significado en todo el deck** (verde = cumple).
- ¿una foto junto a una cifra hace creer algo que no es (que esa gente o ese río son los del dato)? Decir en el pie qué es la foto, o cambiarla.
- ¿la foto contradice el título? «No se ve» no va junto a un río amarillo.
- ¿hay texto blanco sobre foto oscurecida? Sacarlo a una zona limpia.
- ¿las cifras suman, y los porcentajes dicen contra qué se comparan?

**Paso 5b – Informes con datos propios (aves del Osmore, 2026-12-22).**
- Una pregunta por bloque al inicio y **las mismas preguntas respondidas al final**: el público sigue el hilo sin índice.
- Si la foto propia no deja reconocer lo importante, sumar **una foto de referencia con crédito** y decir de dónde es.
- Nombrar en pantalla lo que se contó, lo que no se contó y el margen de error. «Coincide, pero no prueba la causa.»
- Un esquema de distancia (franja, zona) tiene que ser creíble junto al mapa que el público acaba de ver.
- Cada índice se define en una línea al lado del título (Shannon: «sube si las aves se reparten; baja si pocos dominan»).
- En barras apiladas, el total va pegado al final de la barra y los valores chicos van fuera con su color.
- La guía sale de las notas del PPTX con un script (`hacer_guia.py`): así nunca se contradicen.

**Paso 6 – Medir si mejoro.** Apuntar en `proceso-equipo-revisor.md` la nota de la **primera** versión de cada deck. Esa es la que dice si la receta sirve; la nota final solo dice que se corrigió.

## A2. Que no se vea hecho con IA (entrenamiento del 2026-12-24)
Para los decks de **sbx** manda sobre lo de abajo. Daniel conserva su letra y su paleta (`tipografia/`); lo demás de esta sección le sirve igual.
Un juez que no sabía cuáles eran mías reconoció 12 de 12 de los decks entregados. Esto es lo que las delataba y lo que se hace ahora. Ejemplo armado: `plantillas/generador-pptx/ejemplo_aves.py`.

| Delata | En su lugar |
| --- | --- |
| Tarjetas, franjas de color, íconos, recortes con borde blanco, pictogramas en rejilla, números en cursiva de afiche | Fondo blanco, foto entera, tabla o gráfico normal de PowerPoint |
| Letra «de diseño» instalada aparte | La de la plantilla (Calibri); así también abre igual en el aula |
| Todos los títulos con gancho o conclusión | Mezclar: unos nombran el tema («Conclusiones»), otros dicen el hallazgo |
| Todas las láminas con la misma receta: viñetas + una negrita + una aclaración + pie | **La forma la decide el contenido**: foto a lo ancho con un rótulo, tabla chica, gráfico solo, dos fotos comparadas, lista. Viñetas solo si de verdad es una lista |
| Una viñeta sola | Una frase normal, sin punto |
| Fotos iguales en fila, recortadas en franjas | Una imagen manda; la segunda, más chica. Se respeta la proporción de la foto |
| Pie gris con muchos datos y avisos de auditor | Pie de una línea: qué es, cuándo y de quién. El aviso importante va en el texto grande; el resto, en las notas |
| Gráfico hecho con rectángulos, sin ejes | Gráfico nativo, con eje, unidad y números |
| Figura ajena redibujada | La figura original del informe, con una flecha u óvalo en lo que se va a señalar |
| «SO₂» con el carácter especial, guiones raros (U+2011) | Subíndice de PowerPoint y guion normal |

**Cómo se arma:** `plantillas/generador-pptx/plantilla.py` crea una plantilla de verdad (patrón con logos, marcadores de título y texto, colores del tema), no cajas sueltas: `d.lam(título, [texto], caja, notas, vin=False)`, `d.foto`, `d.flecha`, `d.tabla`. Se exporta con `exportar.sh`.

**Lo que NO se hace para parecer humano:** meter faltas, desalinear a propósito, inventar «foto nuestra» o anécdotas. Es engañar al profesor y además baja la nota.

**Lo que solo puede poner el grupo, y es lo que más pesa:** sus fotos (aunque salgan regulares), dónde y a qué hora las tomaron, qué les pasó en campo, el dibujo de la pizarra, el nombre del curso. **Pedirlo siempre al empezar**: «¿tienen fotos suyas o algo que les haya pasado en campo?». Si no hay, buscar el informe oficial del lugar.

**Trampas de datos que encontró el docente (revisarlas en cada deck):**
- Un límite no se aplica hacia atrás: el estándar de 365 µg/m³ es de 2001; no «regía» en 1999.
- «En octubre contamos 50» es falso si otro día de octubre se contó 1: decir el día y la zona.
- Comparar mañana con mañana y tarde con tarde; y decir si las salidas no duraron lo mismo.
- «Se fueron» no es «no los vimos»: decir qué zona no se revisó.
- «Residente» es una categoría de la guía de aves; no significa que lo comprobamos todo el año.
- «Pasó el estándar» se entiende al revés: escribir «superó».
- La comparación justa es mismo lugar, misma medida (curva por hora del mismo barrio), no el máximo de un año contra el de otro.
- El pie con hora y lugar se comprueba contra la tabla del informe.
- «Llegaron a 710» se lee como que llegaron 710: escribir «había unas 330 en la tarde y unas 710 al anochecer».
- Si una zona se revisó y dio cero, ese cero va en la lámina: es el dato que más pesa.
- El verbo tiene que coincidir con la curva: si empieza a subir a las 22 h, no «subía desde la madrugada».
- Una nube en la imagen satelital sobre una fundición se lee como humo: rotularla.
- Los símbolos del mapa que no se explican se leen mal («N» parece norte): ponerlos en la leyenda.
- Si dos láminas dan totales distintos del mismo día, decir en la lámina por qué (otra zona, otra hora).

## A3. Informales que se ven bien (sbx, 2026-12-24: «las que más usaré»)
**La idea:** lo informal está en lo que se le hace a la foto y en el formato, no en el fondo. Corcho, kraft o neón detrás del mismo «título + tres fotos» es la misma lámina con disfraz.
1. **Primero la foto del grupo, grande.** Encima, plumón: un óvalo sobre lo que importa, una flecha y una frase corta. Un solo color de plumón por foto (amarillo sobre agua oscura; negro sobre cielo claro).
2. **Cada lámina toma el formato que su contenido pide:** clasificación → figuritas o ranking; cantidades → barras pintadas a mano o boleta; error corregido → dos fotos o ventanas; antes y después → dos fotos apiladas o noticiero; fechas → franjas o pasaporte; propuesta → dibujarla sobre la foto del lugar; quién hace qué → pizarra táctica; índice → casete; preguntas → trivia. Tabla completa en `catalogo-estilos.md`.
3. **Una sola letra a mano en todo el deck** (Caveat Brush: gruesa y con números claros) y Calibri solo para fuentes y créditos. Probar «z 1 3 7» antes de elegir otra: en Gochi Hand la «z» parece «3». Entregar el archivo de la letra.
4. **Textos cortos y hablados**, pero con el dato exacto del informe («unas 320», «±25 %»). El chiste nunca cambia un dato ni inventa una propuesta.
5. **Trazos como formas de PowerPoint** (`informal.py`), no como imagen: así se mueven y se editan. Logos en sticker sobre fotos o color; logos normales sobre blanco.
6. **Portada:** título, integrantes completos, curso y docente siguen siendo obligatorios.
7. **Muestra de 6 a 8 láminas antes de armar todo.** Ejemplo: `proyectos/aves-osmore-monitoreo/notas/v5-informal/muestra_informal.py`.

## A4. Transiciones de cine con un solo clic (sbx, 2026-12-24)
**Lo que pidió:** «transiciones pro, full profesionales, cinematográficas» y **un clic = una diapositiva**. Animar objetos sueltos no basta: lo que se nota es cómo se pasa de una a otra.
**APROBADO por sbx (2026-12-24, «ASÍ ME GUSTA, guarda esto»): este es el estilo de referencia para sus decks.** Partir de Aves v5 (`proyectos/aves-osmore-monitoreo/notas/v5-informal/`): copiar `comun.py` (logos, camino de las tres partes, casilleros, papel, fuente) y mirar `Aves_Osmore_v5_como_se_ve_animado.mp4` antes de empezar. Se copia el **lenguaje** (plumón, cámara, ritmo), no las láminas: cada una sigue siendo distinta y con las fotos del tema nuevo.
**Ritmo aprobado:** cámara de 1,5 a 2,2 s (casi siempre 1,6); `negro` de 0,8 a 1,2 s; `empuje` 1 s; `funde` de 0,7 a 1 s; el plumón termina en 4,2 s como máximo. No acelerar ni alargar salvo que lo pida.
1. **La cámara viaja (Transformación / Morph).** La misma foto, con el mismo nombre (`!!foto`), cambia de tamaño y lugar entre dos diapositivas seguidas: la portada se acerca y es la apertura de la parte 1; la foto chica crece y es la siguiente; la que ya se contó vuelve a su casillero. Es el recurso principal, no un adorno: une dos ideas.
2. **Tres cortes más, siempre con el mismo sentido:** `negro` al cambiar de tema, `empuje` cuando se sigue con la siguiente cosa de la misma lista, `funde` para lo demás. Nada de cubos, vórtices, persianas ni sonidos.
3. **Tomas** (`d.toma(s)`): diapositivas que pasan solas y sirven de «plano de llegada»: caída desde el satélite (video de 5 s con `sat_*`), la tarde que se vuelve noche. De 2 a 4 por exposición; no van en el PDF.
4. **El plumón se dibuja solo** al entrar: óvalos en rueda, textos y flechas en barrido hacia donde se leen, barras que crecen, sellos que saltan. En el orden en que se cuenta.
5. **Nunca un efecto «al hacer clic»**, y todo termina en **≤ 4,5 s**: si se da clic antes, PowerPoint puede completar el dibujo y pedir otro clic. Avisarlo en la guía.
6. **Los logos no se mueven** (mismo nombre y sitio en todas) y el estado final de cada diapositiva es la diapositiva completa: el PDF se entiende sin animación.
7. **Marco y foto viajan juntos** (`d.viaja`), o el marco blanco aparece vacío antes que la foto. Una foto dentro de un grupo no crece: poner una copia suelta encima. Las láminas con foto completa llevan **fondo oscuro** (`d.fondo('0A1420')`): con el blanco por defecto se ve un destello mientras la foto se achica.
8. **Aquí no hay PowerPoint:** revisar con `previa_cine.py` (video que imita todo), `validate.py` y contar que no haya `clickEffect`. Decirle a la persona que lo pase una vez en su PowerPoint (Transformación necesita 2019, 2021 o 365; en uno más viejo se ve un fundido).
Código: `plantillas/generador-pptx/cine.py`. Ejemplo completo: `proyectos/aves-osmore-monitoreo/notas/v5-informal/` (40 láminas, 3 tomas).

**Variante «cuaderno de campo» (Aves v6, sbx la aprobó y luego la cambió por cómic):** cuando sbx pida informal «pero otro». Hojas de cuaderno con espiral (blancas y de cartulina de color, nunca beige), fotos con cinta, resaltador en el título, separadores de color por etapa, letra Kalam y corte `hoja` (pasa la página) al cambiar de tema. Piezas: `proyectos/aves-osmore-monitoreo/notas/v6-cuaderno/comun.py`. Aprendido: con interlineado menor de 1, Kalam sube y se pega al borde (bajar el texto); las barras siempre desde cero; una flecha debe tocar exactamente lo que nombra; al acortar un texto, revisar que no cambie de sentido.

**Títulos para sbx (2026-12-27):** número y nombre de la sección del informe, como en un índice. La idea ingeniosa va en un globo, un subtítulo o en voz alta, nunca de título.
**Variante «cómic» (Aves v7):** viñetas inclinadas (`panel`), globos con datos reales (`globo`), estallido para el total (`estalla`), caja de narrador (`narra`), fondos con puntos; letras Bangers y Balsamiq Sans. Piezas en `proyectos/aves-osmore-monitoreo/notas/v7-comic/comun.py`.

## 0. Antes de diseñar
0. Mirar la galería `referencias-de-estilo/buenas/` (solo diapositivas que pasaron la ficha) para elegir patrones.
1. Leer el pedido corto y completar con `proceso-pedido-corto.md` (UNAM, Ilo, APA, etc.).
2. Ver `lecciones.md` (sobre todo el rechazo «parece IA») y `preferencias-por-persona.md`.
3. Escribir la **tesis de cada diapositiva** (título = afirmación). Para 5 diapositivas, el esquema que funcionó:
   portada → **qué se mide/hace (fotos)** → **norma en tabla** → **problema: foto grande + gráfico con fuente** → **proceso: fotos en fila**.

## 1. Qué SÍ hacer (lo que hizo que dejara de parecer IA)
- **Mínimo una imagen por diapositiva** (foto real, esquema, gráfico o una tabla grande). Si se mencionan N cosas, **una imagen por cosa**;
  si no caben grandes, **dividir**: una cosa con su imagen por diapositiva (regla de sbx, 2026-12-12).
- **Fotos reales primero**: una foto por concepto (un parámetro, un paso, un equipo). La foto explica; el texto solo nombra.
- **Bordes rectos**: fotos recortadas a su caja sin deformar, sin esquinas redondeadas, sin sombras.
- **Texto mínimo**: bajo cada foto solo la palabra (p. ej. «Muestreo») y, si hace falta, una etiqueta corta en cursiva («in situ»).
- **Normas en tabla APA**: «Tabla N» en negrita, título en cursiva, solo líneas horizontales (arriba, bajo el encabezado, abajo), *Nota.* con la fuente.
- **Datos de impacto en gráfico** con fuente citada (gráfico nativo de PowerPoint, editable). Un color base y uno de acento para el dato clave.
- **Foto grande del problema** (½ diapositiva, de borde a borde) junto al gráfico.
- **Créditos APA** pequeños (10–11 pt): *Nota.* Fotografías: Autor (año), licencia. Wikimedia Commons.
- **Franja UNAM** en todas: logo UNAM izq., sello Ing. Ambiental der., línea gris fina debajo. Portada: foto a sangre con velo oscuro a la izquierda.
- **Notas del expositor** en cada diapositiva (qué decir).

## 1b. Patrones extra (referencias E y F, 2026-12-12)
- **Fila comparativa** para clasificaciones: 3-4 imágenes iguales en tamaño, solo el nombre debajo (tipos de muestra, de contaminante, de tratamiento).
- **Esquema técnico/anatómico** al lado de 3-4 viñetas cuando no hay foto que lo explique (con fuente).
- **Caso real con datos** (antes/después, resultados propios) para dar peso.
- **Tabla de dos columnas** para contrastar dos conceptos parecidos.

## 1c. Patrones extra (referencias G y H, 2026-12-12)
- **Marcar la imagen**: círculo o flecha sobre lo importante (la lesión, el contaminante, el punto de muestreo). Una foto marcada explica más que un párrafo.
- **Esquema → imagen real**: dibujo simple del concepto unido con flecha a su foto/imagen real.
- **Árbol con imagen por rama**: clasificación en 2–4 ramas, cada rama con su imagen.
- **Ejemplo en flecha** bajo cada imagen: «causa → efecto» en 2–4 palabras (p. ej. «vertimiento → coliformes altos»).
- **Caso real en el tiempo**: misma vista en dos fechas (antes/después, 2023 → 2025).

## 1d. Patrones extra (referencias I y J, 2026-12-12)
- **Números en la imagen → resultado al lado**: numerar en el mapa/esquema los lugares (puntos de muestreo, estaciones, tramos del río)
  y poner en una columna el resultado de cada número (p. ej. «P1: pH 7,8 cumple», «P2: coliformes 3 500, no cumple»).
- **Esquema grande sin texto**: cuando el esquema lo dice todo, la diapositiva es solo el esquema (el expositor explica).

## 1e. Patrones extra (referencia M, 2026-12-12)
- **Secuencia con flechas**: un proceso en una sola fila (etapa → etapa → resultado), cada etapa con su imagen y una palabra
  (p. ej. agua cruda → coagulación → filtración → cloración → agua potable).
- **Imagen marcada con el nombre de lo que se ve**: flecha roja + el nombre del hallazgo debajo («espuma», «mancha de hidrocarburo»).

## 1f. Variar la distribución (sbx, 2026-12-12: «todos foto derecha y letra izquierda se ven sosos»)
No repetir la misma distribución en todo el deck. Alternar entre estas 8 (código: `plantillas/formulario-pedido/layouts_tematicos.py`):
foto completa con banda de texto · árbol (concepto → 3 ramas con foto) · mosaico de 3–4 fotos con nombre · foto panorámica arriba + 3 columnas ·
puntos numerados sobre la foto + leyenda · secuencia de fotos con flechas · comparación de 2 fotos lado a lado · gráfico, tabla o acercamiento + foto.
Regla práctica: en un deck de 10, como mínimo 4 distribuciones distintas; la «texto izquierda + foto derecha» máximo 3 veces.

## 1g. Letra y colores de texto (Daniel, 2026-12-14: «el naranja es mucha IA»)
- Letra por defecto: **Source Sans 3** (archivos e instrucciones en `conocimiento/tipografia/`); una sola familia; títulos Bold, texto Regular.
- Colores (2026-12-15, «Grafito y bosque»): títulos grafito #1E1E1E, texto #222222, secundario #5A5A5A; acento verde bosque #2F5D46 y gris pizarra #4A4F55 (máx. 2 por diapositiva).
- **Casi nunca azul (ni marino) ni rojo/granate/naranja/ámbar/dorado/amarillo**; Daniel los ve «de IA». Comparar verde vs. gris pizarra.
- Listas numeradas: número grande verde sin recuadro + línea fina gris; nada de cuadros alternando dos colores.
- En los generadores, importar `plantillas/generador-pptx/paleta.py` en vez de escribir colores a mano.
- Estilos del catálogo con acento naranja/amarillo (tecnico, industrial, desierto, solar, agricola, pizarra, grafito, indigo, arena_carbon,
  mineria, pesca, volcan, papel_kraft, noche_estrellas, ondas_beige): no usarlos para Daniel; cambiar su acento queda pendiente de acordar con sbx.

## 1h. Aprovechar el espacio, temática por parte, flechas y notas grandes (Daniel, 2026-12-14, SINANPE v2)
Pedido de Daniel al rehacer el SINANPE: «aún tiene detalles de IA».
- **Que no quede nada en blanco**. Si un bloque vacío se ve en la miniatura, hay que llenarlo con:
  - la foto hasta el borde de la diapositiva (a sangre, de la franja al pie);
  - un gráfico, una tabla o un acercamiento de la foto (el «dato grande» quedó prohibido por sbx el 2026-12-22: parece IA; la cifra va del tamaño del texto);
  - una tira de fotos;
  - o un texto más grande.
  Un bloque vacío es el que ocupa más del ~15 % del área útil. La franja UNAM y el pie temático no cuentan.
- **Una temática por parte del tema**: el fondo, los colores y el motivo del pie cambian según de qué se habla. En el SINANPE:
  - mar → océano (azul profundo, olas);
  - Punta Coles → isla guanera (piedra clara, rocas grises, aves en vuelo);
  - regional → montes (violeta);
  - local → Ilo urbano y olivar (verde oliva, ciudad);
  - humedal → juncos (verde azulado);
  - marco legal → papel institucional.

  Cada temática usa máximo 2 acentos y nunca naranja ni amarillo. Código de referencia: `T` y `motivo()` en `proyectos/sinanpe-gestion-ambiental/notas/generador_sinanpe_v2.py`.
- **El motivo del pie mide 0,8 in como máximo** y se mantiene suave, para que no tape las notas. Si una nota cae encima, subir la nota.
- **Flechas grandes**: flecha sólida (MSO_SHAPE.RIGHT_ARROW o DOWN_ARROW) de 0,6–0,9 in de alto entre pasos, del color del acento. Nunca usar conectores finos.
- **Notas y créditos legibles**: *Nota.* y pies de foto en 12 pt como mínimo, citas en 13–14 pt y texto de cuerpo en 17–22 pt.
- **Procesos con quién hace cada paso**: en cada paso escribir debajo la institución que lo hace (SERNANP, Gobierno Regional, MINAM…). Cerrar con una matriz resumen «quién propone / evalúa / aprueba / gestiona».
- **Divisorias de parte**: foto a sangre con velo del color de la temática y número romano grande.
- **Cierre del deck**, en este orden:
  1. Conclusiones.
  2. Video de repaso de 30 s (`flujo-video-papel.md`).
  3. Balotario: 5 preguntas de examen.
  4. Balotario: respuestas modelo.
  5. Referencias.

  **Excepción (Daniel, 2026-12-17)**: en la exposición de un informe o proyecto propio no van el balotario ni la diapositiva de créditos de fotos. Los créditos van en el pie de cada diapositiva y las fuentes de datos, en Referencias.

  Las preguntas del balotario mezclan concepto, diferencia con ejemplo, proceso con actores, trampa («¿puede X…?») y caso local.

## 1j. Mostrar, no «tarjetear» (Daniel, 2026-12-15: «este tipo de letra es el problema con los rectángulos verdes»)
- **Prohibidas las tarjetas de dato**: una barra o caja de color, un número enorme y una línea chica debajo. Es el patrón más «IA».
- **Cada dato se convierte en algo visible**:
  - cantidad de áreas o lugares → **mapa SIG** (`plantillas/mapas-sig/`);
  - superficie → **delimitación en el mapa**;
  - una ley o norma → **el objeto** (foto de la Constitución, de El Peruano o del documento);
  - un conteo → **foto de lo contado** + gráfico.
- **Procesos y líneas de tiempo**: una **flecha sólida larga**, con la etiqueta grande arriba (número o año), la institución en blanco dentro de la flecha y la explicación debajo. Nada de una caja de color por paso. Código: `proceso()` en `generador_sinanpe_v2.py`.
- **Listas**: número grande en color, sin caja, con una línea fina gris entre ítems.
- **Colores**: solo para el dato o la palabra clave, nunca como fondo de cajas de texto.

## 1k. Mapas en lámina UNAM con rótulo (Daniel, 2026-12-17)
**Actualización del mismo día (Daniel: «no es nada creíble, eso no es ArcGIS… ArcGIS PRO»)**: la lámina debe verse como una de ArcGIS Pro:
- fondo **World Imagery de Esri**; el entorno ya permite `server.arcgisonline.com`; en Ilo llega hasta el nivel 17, unos 1,2 m por píxel;
- **letra Arial**, en negro;
- **doble marco**;
- grilla UTM con cruces blancas;
- **rosa de los vientos** y escala alternada en metros;
- mapas de ubicación con un recuadro de la zona;
- calles rotuladas en blanco con halo negro;
- rótulo en tabla blanca con texto en cursiva, como el modelo.

La **zona de estudio** se dibuja como la indique el grupo (croquis o captura). Nunca un rectángulo envolvente presentado como «zona».
Modelo de la universidad: `referencias-de-estilo/modelo_mapa_rotulo_unam.jpg`. Todo mapa que muestre «dónde» (zona de estudio, puntos de muestreo,
clientes) va como **lámina** con `plantillas/mapas-sig/lamina_unam.py`:
- mapa principal con coordenadas UTM en el marco (los 4 lados);
- a la derecha, la ubicación nacional (Perú, con el departamento resaltado) y la regional (provincias, con la zona resaltada);
- leyenda;
- norte y escala gráfica sobre el mapa;
- rótulo abajo: logo UNAM, título, elaborado por, docente, curso, fecha, escala numérica, proyección y n.º de lámina.

Mejoras al modelo de la universidad:
- paleta del repo, sin azul, amarillo ni naranja saturados;
- fuente de datos en la lámina;
- espacio de miles en las coordenadas.

En la diapositiva, la lámina ocupa unas 9 pulgadas a la izquierda; a la derecha van 3 ideas cortas.

Bases de datos que funcionan desde el contenedor:
- **imagen Sentinel-2**: registro abierto en AWS, con la mediana de varias escenas para quitar nubes;
- **vías y edificaciones**: Overture Maps (S3 en AWS, leído con pyarrow);
- **límites distritales del INEI**: perugeopkg.

Ejemplo: `proyectos/geobotaderos-ilo-emprendimiento/notas/hacer_mapas_geobotaderos.py`.

## 1i. Reglas tomadas de universidades extranjeras (2026-12-15)
Detalle y fuentes en `referencias-de-estilo/universidades-extranjeras.md` (MIT, Harvard, Stanford, Oxford, Cambridge, CMU, Penn State, ETH, TU Delft).
1. **Titular-oración** (Penn State / Alley):
   - Source Sans 3 Bold de 28–34 pt, alineado a la izquierda y de 2 líneas como máximo.
   - Si no cabe, se acorta la frase.
   - Las portadas y separadores pueden ir de 36 a 44 pt.
2. **Tamaños de letra**:
   - cuerpo: 20–24 pt;
   - rótulos: 18–20 pt;
   - nada de lectura por debajo de 18 pt;
   - créditos y citas: 12 pt Regular gris.
3. **Viñetas**: 4 como máximo (lo ideal es 2–3), de 2 líneas como máximo. Si hay más, se divide la diapositiva.
4. **Color**: lo que se aprende de MIT, Harvard, Oxford y Stanford es el esquema, no sus tonos: **un color dominante + neutros**.
   - Un acento por diapositiva por defecto, que solo marca 1–3 palabras o un dato.
   - Los titulares van en grafito, nunca en el color de acento.
5. **Contraste medido** (≥ 4,5:1). Texto sobre foto: solo blanco sobre velo oscuro o sobre una banda sólida.
6. **Gráficos legibles en blanco y negro**: rótulo directo en cada serie. Con dos series, verde vs. gris pizarra más un patrón o marcador distinto.
7. **Interlineado**: títulos 0,9–1,0; cuerpo 1,15–1,25.
8. **Rejilla fija**, igual en todas las diapositivas:
   - márgenes laterales de ~1,5 cm;
   - la caja del título siempre en la misma posición bajo la franja;
   - zona de créditos abajo.
9. **Estilos de gráfico y de tabla definidos una vez** (`paleta.py` y tabla APA) y reutilizados en cada deck.
10. **Una sola familia en todo el archivo**. Si no se puede instalar Source Sans 3, todo en Arial, nunca mezclado.
    Opcional: Source Serif 4 (la pareja libre de Stanford), solo en la portada, los separadores o una cita.
11. **Cursiva solo donde APA la exige**: título de tabla o figura, *Nota.* y nombres científicos.
12. **Fotos propias del lugar y del trabajo de campo primero**. Las de Commons solo si no hay propias.

## 2. Qué NO hacer (rechazado)
Tarjetas de dato (barra/caja de color + número grande + texto chico), cajas de color por cada paso, Espacios en blanco grandes, azul + granate/naranja como pareja de acentos, recuadros de números alternando colores, flechas finas, notas de 8–10 pt, misma plantilla en todo el deck sin importar el tema, Cajas/píldoras redondeadas, círculos con íconos, letras o acentos naranja/ámbar/dorado, tarjetas con sombra, semáforos de cajas de colores, íconos como imagen principal,
frases debajo de cada foto, «¡Gracias!», datos sin fuente, valores de norma sin verificar.

## 3. Conseguir las fotos (Wikimedia Commons)
- Si `upload.wikimedia.org` responde 429, dejar un reintento cada 75 s en segundo plano y seguir trabajando (el 2026-12-22 bajó al cabo de unos minutos). Mapas de Ilo con Esri: usar **zoom 17**; 18 y 19 salen grises.
1. Buscar con `plantillas/generador-pptx/buscar_wikimedia.py salida.json "término 1" "término 2" ...`
   (da título, tamaño, licencia, autor, descripción y URL exacta). Términos en inglés funcionan mejor.
2. Elegir por título/descripción: equipo real, en uso, sin personas en laboratorio, sin imágenes de IA. Preferir CC BY / CC BY-SA / dominio público.
3. Descargar despacio con `plantillas/generador-pptx/descargar_wikimedia.sh <carpeta> <lista.txt>`
   (miniaturas de 1280/960/1920 px; reintenta solo ante 429). Detalles técnicos: `flujo-pptx.md`.
4. **Mirar cada foto** antes de usarla. Si el objeto se ve chico, recortarla alrededor del objeto (ImageMagick `convert -crop`).
5. Guardar las fotos en `proyectos/<p>/material-de-apoyo/fotos-wikimedia/` con un `CREDITOS.md` (autor, año, licencia, enlace).

## 4. Armar el PPTX
1. Crear `proyectos/<p>/notas/imagenes.json`: `{"clave": {"path": "...", "corto": "Autor (año), licencia", "focus": [x, y]}}`.
2. Copiar `plantillas/generador-pptx/generador.py` a `proyectos/<p>/notas/` y cambiar títulos, textos, tabla y datos del gráfico.
   (Es el generador de la v2: portada, fila de fotos, tabla APA, foto + gráfico, proceso con flechas.)
3. Generar: `python3 generador.py salida.pptx imagenes.json`.
4. Revisar: `soffice --headless --convert-to pdf salida.pptx` + `pdftoppm -r 60 -png` y **mirar cada diapositiva**:
   nada encimado, títulos de máx. 2–3 líneas, fotos con el objeto visible, tabla sin cortes, números en formato peruano (1 500; 6,5).
5. Corregir y repetir hasta que esté limpio.

## 5. Entregar
- Guardar en `proyectos/<p>/entregables/` como `_v1`, `_v2`...; **enviar PDF y PPTX en el chat**.
- Decir qué falta verificar (`[SIN VERIFICAR]`) y qué foto es floja.
- Commit + push a la rama de trabajo y a `main` (sin preguntar).

## 6. Pendiente para llegar al 100 % (ideas a probar)
- Fotos **del lugar** (Ilo, río Osmore, bahía) en vez de fotos genéricas de otros países: pedir fotos propias del grupo o buscar en Commons por lugar.
- Mejor foto para temperatura (termómetro/sonda en agua, en primer plano).
- Probar 2–3 estilos de portada y dejar que la persona elija.
- Guía de exposición en documento aparte (qué decir, preguntas probables).
