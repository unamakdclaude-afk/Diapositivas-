# Equipo revisor: rondas hasta que no quede ningún defecto (pedido de sbx, 2026-12-22)

«Haz un equipo que te revise las diapositivas… y así hasta que hagas diapositivas 10 de 10.» Se usa cuando sbx lo pida o en una entrega importante.

## Cómo se hace
1. Generar el deck, exportar a PDF y sacar un PNG por diapositiva (`pdftoppm -r 110 -png`). Mirarlas uno mismo primero y arreglar lo obvio.
2. Lanzar **3 revisores** (agentes que solo revisan, no editan) con la misma rúbrica:
   - **Diseño** (director de arte): composición, jerarquía, alineación, uso del espacio, si «parece IA».
   - **Contenido** (jurado técnico): contrasta cada frase, cifra e imagen con el documento fuente y lee las notas del expositor.
   - **Público** (docente en la última fila): NO lee el proyecto; dice qué entiende en 5 segundos y qué pregunta le queda.
3. Piden nota por diapositiva y defectos GRAVE / MEDIO / LEVE con la corrección exacta. Decirles que no inventen defectos ni regalen nota.
4. Corregir, volver a mirar cada PNG (alargar un texto suele crear choques) y repetir con los mismos revisores, para que confirmen lo que pidieron.
5. Parar cuando ningún revisor tenga defectos GRAVES ni MEDIOS. Informar las notas reales, sin inflarlas.

## Rúbrica que se les da
- 10 = se expone tal cual, sin cambiar nada.
- Contexto del pedido (cuántas diapositivas, qué NO debe llevar), gustos de la persona y reglas del repo.
- Toda cifra o afirmación sale de la fuente; ninguna imagen puede dar a entender algo que no muestra.

## Equipo de entrenamiento «0 % IA visual» (sbx, 2026-12-24)
Para mejorar el método, no para cada entrega. Cada ronda usa agentes **nuevos** para lo ciego:
| Rol | Qué se le da | Qué contesta |
| --- | --- | --- |
| Entrenador de diseño | Los decks anteriores | Los vicios que se repiten y qué hacer en su lugar |
| **Juez a ciegas** | Láminas mías y de personas, mezcladas y renombradas (`plantillas/equipo-revisor/mezcla.py`) | % de IA de cada una y la señal que más pesó |
| **Profesor sin aviso** | Las mismas, **sin decirle que hay IA** | Primera impresión, 3 mejores, 3 peores, si algo le llama la atención. Es la prueba que más se parece al aula |
| Docente + última fila | Mis láminas, notas y fuentes | Datos falsos o exagerados y qué se entiende en 10 segundos |

- Pasos: `python3 mezcla.py <carpeta> <semilla> humana1.png …` → carpeta `p_…` para el juez y clave aparte. No decirle dónde está la clave.
- Los controles humanos deben incluir láminas ordenadas, no solo desordenadas; si no, el juez separa «ordenado» de «desordenado». Los nuestros quedaron flojos en eso.
- Los agentes cargan el `CLAUDE.md` del repo: la prueba no es ciega del todo. Decirlo al informar.
- **Límite honesto:** lo que queda por detectar es que las láminas son parejas y sin descuidos. No se arregla metiendo errores, sino con lo que solo el grupo tiene (sus fotos, su experiencia de campo, sus palabras).

| Ronda | Mis láminas en el juez a ciegas | Profesor sin aviso |
| --- | --- | --- |
| Decks ya entregados | 12 de 12 reconocidas (~90 % IA) | «Sospecharía de un diseñador o de ayuda de IA» |
| Ejercicio 1, huaico (3 versiones) | todas reconocidas (65–71 %) | «PowerPoint sencillo con un buen criterio detrás» |
| Ejercicio 2, aire de Ilo, v1 | 5 de 5 (~74 %) | «Un estudiante cuidadoso con PowerPoint básico» (sobre su v2) |
| Ejercicio 3, aves con fotos propias, v1 | 5 de 5 (~68 %) | «Alguien podría pensar que la redactaron con ayuda» |
| Final (ejercicios 2 y 3 corregidos, 10 láminas) | **0 de 10 marcadas como IA**: 9 «dudosa» y 1 «probablemente humana» (~43 %; las de personas, ~4 %) | «Una suelta no me haría sospechar»; las 3 que pondría de ejemplo son mías; diez seguidas se notan parejas |

## Lo que más encontraron (evitarlo desde la primera versión)
- **La imagen no muestra lo que dice el texto** (un gráfico de «llenado %» bajo la palabra «volumen»). Es el defecto más grave.
- **Afirmar en presente lo que recién se propone** («método validado» → «adaptar y probar»).
- **Lo de otro estudio parece propio**: decirlo en el texto grande, no solo en el crédito.
- **Un gasto grande sin explicar** (LiDAR = 40 %): poner al lado la evidencia que lo justifica.
- **Rubros agrupados** que crean un segundo lugar falso en el gráfico: mostrar los rubros de la fuente.
- **Líneas que señalan** algo: comprobar en el PNG que caen justo encima; mejor con un recuadro recto.
- Texto blanco sobre foto oscurecida y marcas ajenas (círculos, rótulos rojos) dentro de las figuras.

## Truco que mejor funcionó
Contar un proceso con **el mismo objeto en todos los pasos** (foto → separado → alturas), con el mismo encuadre y pegados de borde a borde. Se entiende sin leer.

## Práctica no es entrega (sbx, 2026-12-22)
«Esto fue para aprender, no para generarme diapositivas ahorita.» Cuando sbx pide mejorar el método, el deck que se haga es **solo un ejercicio**: no se envía como entrega ni se le piden revisiones o datos. Lo que se le cuenta es **qué se aprendió y qué cambia en las próximas**, en pocas líneas.

## Marcador: nota de la PRIMERA versión (sbx, 2026-12-22: «es para que mejores como haces diapos»)
El objetivo no es arreglar un deck, sino que la primera versión salga cada vez mejor. Promedio por diapositiva de los 3 revisores.

| Fecha | Deck | Primera versión | Final | Lo que más bajó la nota |
| --- | --- | --- | --- | --- |
| 2026-12-22 | Residuos (3 diap.) | 6,2 | 9,9 | La imagen no mostraba lo que decía el texto |
| 2026-12-22 | Monitoreo del agua v3 (5 diap.) | 7,4 | 9,1 (4 rondas, sin GRAVES ni MEDIOS pendientes) | Una frase parecía disculpar a la mina; el paso «Actuar» no mostraba ninguna acción; una tabla no se leía |
| 2026-12-22 | Aves del Osmore (19 diap., informe propio) | 7,7 | 8,9 (3 rondas, sin GRAVES ni MEDIOS en las diapositivas) | El ave protagonista no se reconocía en la foto; mapa provisional; textos que afirmaban de más |
| 2026-12-22 | Aves del Osmore v2, afiche chicha (19 diap.) | 7,7 | 8,3 (2 rondas, sin GRAVES; los MEDIOS se corrigieron después, sin nueva nota) | «0 aves» a secas contradecía otra lámina; una nota describía una foto que ya se había cambiado; láminas con demasiados datos |
| 2026-12-22 | Aves del Osmore v3, formal (33 diap.) | 8,0 | 8,3 (2 rondas, sin GRAVES; los MEDIOS se corrigieron después, sin nueva nota) | Colores de los monitoreos usados para otra cosa; un total que cambiaba sin explicación; láminas parecidas entre sí |
| 2026-12-24 | Entrenamiento 1: huaico de Pacocha (5 diap.) | 6,4 | 7,0 en la 2.ª versión (la 3.ª no se calificó) | Frases rematadas, fotos en fila iguales |
| 2026-12-24 | Entrenamiento 2: aire de Ilo (5 diap.) | 5,6 | 8,9 (sin GRAVES ni MEDIOS) | Un estándar de 2001 aplicado a 1999; mapa que no se leía |
| 2026-12-24 | Entrenamiento 3: aves con fotos del grupo (5 diap.) | 5,8 | 9,1 (sin GRAVES ni MEDIOS) | «En octubre contamos 50 patos» (falso el 27); mañana contra tarde |

En el entrenamiento solo califican el docente y la última fila, así que esas notas no se comparan de igual a igual con las de 3 revisores. **La primera versión no mejoró**: los datos y las comparaciones siguen fallando al inicio. Revisar las «trampas de datos» de la receta A2 antes de mostrar nada.

**Corregir también rompe cosas:** al arreglar una lámina se metió un error grave (la causa equivocada). Después de cada corrección, volver a comprobar la frase nueva contra la fuente.
