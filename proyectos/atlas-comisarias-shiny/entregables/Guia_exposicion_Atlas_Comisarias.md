---
title: "Guía de exposición – Atlas de Comisarías Básicas del Perú"
subtitle: "Qué decir en cada diapositiva y explicación del código: qué hace, por qué y para qué se usó"
---

# Cómo usar esta guía

- Va en el orden de **su versión de 27 diapositivas**.
- Cada diapositiva tiene:
  - **Qué decir:** el texto para la exposición, con sus palabras.
  - **El código explicado:** una tabla con cada función o línea que aparece en la diapositiva, **qué hace**, **por qué** se eligió y **para qué** sirve en la app. Úsenla para estudiar y para responder preguntas; no hace falta leerla entera en voz alta.
- Las líneas citadas son las de `app.R`, salvo que se indique otro archivo.
- Duración estimada: **unos 20 minutos** con el video. Si les dan menos tiempo, ver «Qué recortar» al final.

# Revisar antes de exponer

1. **Diapositiva 8, pie de página:** dice «Atlas de del Perú» (falta «Comisarías»).
2. **Diapositiva 4, su tabla:** dice «Formato original: Excel (.xlsx)», pero en la captura de la Plataforma Nacional de Datos Abiertos el recurso aparece como **CSV**. Confirmen cuál descargaron.
3. **Diapositiva 4, frase de arriba:** «en la limpieza cambian 4». En el código cambian de tipo **3** columnas: RURAL, SECTORIAL y ZONAL pasan a `logical`. GPS sigue siendo texto y de ella **salen** `lat` y `long` (`numeric`).

# 1. Portada

**Qué decir:** «Buenos días. Somos Yassmyn Cansaya y María Isabel Choque, y les presentamos nuestro trabajo final de Lenguaje de programación: el **Atlas de Comisarías Básicas del Perú**. Es una aplicación hecha en R con Shiny que ubica en un mapa las 1317 comisarías básicas del país, calcula sus coordenadas UTM y mide qué tan aislada está cada una. A la derecha ven la portada de la app.»

# 2. Índice

**Qué decir:** «La presentación tiene cuatro partes. Primero, el problema y los datos. Luego, el flujo de datos: cómo cargamos, revisamos, limpiamos y transformamos la tabla, y qué variables nuevas creamos. Después, la estructura de la app en Shiny. Y al final, los resultados, las limitaciones y una demostración.»

# 3. El problema

**Qué decir:** «En el Perú, las comisarías tienen una distribución desigual: hay zonas con muchas y otras con muy pocas. Pero la relación de comisarías es solo una tabla, y en una tabla no se ve dónde queda lejos la ayuda de otra comisaría.

Por eso trabajamos con la idea de **aislamiento**: qué tan lejos está la comisaría más cercana. Nos hicimos tres preguntas, y cada una la responde un gráfico de la app: ¿cuántas hay de cada tipo y qué parte está aislada?, ¿la distancia depende del tipo y del ámbito?, y ¿las que tienen lejos a la más cercana tienen también pocas alrededor?

Nuestro objetivo fue ubicar las 1317 comisarías sobre imagen satelital, con su tipo, región policial y coordenadas UTM, y medir a qué distancia está la más cercana.»

**Qué señalar:** la imagen de Loreto: cada anillo celeste es una comisaría cuya vecina más cercana está a más de 20 km.

# 4. Dataset

**Qué decir:** «Usamos la **Relación de comisarías básicas** del Ministerio del Interior, publicada en la Plataforma Nacional de Datos Abiertos. Tiene 1318 comisarías de todo el Perú, con datos de 2019, y trabajamos con el archivo CSV. En la tabla están sus 14 columnas.

Leímos **todas las columnas como texto**, `character`, a propósito: así no se pierde el cero inicial del código INEI, como en 0957, y R no adivina los tipos. Después de limpiar, RURAL, SECTORIAL y ZONAL pasan a verdadero o falso, y de la columna GPS sacamos la latitud y la longitud como números.»

**El código explicado** (líneas 34 a 36):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `read_csv(archivo, ...)` | Lee el CSV (paquete readr). | Es más rápido que `read.csv` y no convierte el texto a factores. |
| `skip = 2` | Salta las 2 primeras filas. | Son un título y una línea vacía, no datos; así la tercera fila es el encabezado. |
| `na = c("", "NA", "NULL")` | Indica qué textos cuentan como vacío. | Para que las celdas vacías se lean como `NA` y se puedan contar. |
| `col_types = cols(.default = col_character())` | Lee todas las columnas como texto. | Para no perder los ceros del código INEI (0957 se volvería 957) y decidir nosotras los tipos en la limpieza. |

# 5. Flujo de datos

**Qué decir:** recorran las cinco flechas.

- **Carga:** «Antes de leer, la app comprueba que estén todos sus archivos y busca el CSV por el número 1318. Luego lo lee saltando las dos primeras filas.»
- **Inspección:** «Revisamos la tabla antes de limpiar, porque de eso dependen las reglas: vimos las columnas, contamos los vacíos y las filas repetidas, que eran 12, todas filas vacías del final, y vimos que el tipo va de A a E y que RURAL solo tiene una X o está vacío.»
- **Validación:** «Nos quedamos con las 14 columnas útiles, quitamos 13 filas sin nombre, convertimos los vacíos de RURAL, SECTORIAL y ZONAL en FALSE, porque ahí un vacío significa *no*, y quitamos la CPNP Quichuas, porque su coordenada cae a unos 630 km de su provincia. Además, como la columna GPS venía en dos formatos, hicimos una función que los lee los dos. Al final, ninguna fila quedó sin ubicar.»
- **Derivación:** «Calculamos la zona UTM de cada comisaría y sus coordenadas Este y Norte en metros, y creamos cuatro variables nuevas.»
- **Visualización:** «Con eso hicimos el mapa con leaflet y los gráficos con ggplot2 en Shiny. Quedaron 1317 comisarías.»

**El código explicado:**

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `necesarios[!file.exists(necesarios)]` y `stop(...)` (21–26) | Revisa que existan la plantilla, el CSS y el JS; si falta uno, se detiene con un mensaje. | Para que, si alguien abre la app desde otra carpeta, sepa qué falta en lugar de ver un error confuso. |
| `list.files(pattern = "1318.*\\.csv$")[1]` (28) | Busca un archivo cuyo nombre tenga «1318» y termine en .csv. | Para no depender de tildes ni del «(1)» que agrega el navegador al descargar dos veces. |
| `glimpse(original)` (42) | Muestra cada columna con su tipo y primeros valores. | Para ver cómo vienen los datos antes de decidir cómo limpiarlos. |
| `summarise(across(everything(), ~ sum(is.na(.x))))` (43) | Cuenta los vacíos de cada columna. | Para saber qué columnas tienen datos faltantes. |
| `nrow(original) - nrow(distinct(original))` (44) | Cuenta las filas repetidas. | Dio 12: eran las filas vacías del final. |
| `count(original, TIPO*)` y `count(original, RURAL*)` (45–46; en el código los nombres van entre comillas invertidas por el asterisco) | Cuenta cada categoría. | Confirmó que el tipo va de A a E y que «sí» se marca con una X. |
| `select(cod_inei = 1, cod_cpnp = 2, ...)` (59–61) | Elige las 14 columnas por su posición y las renombra. | Las 3 últimas están vacías; los nombres nuevos no tienen tildes ni asteriscos, así se escriben sin comillas. |
| `filter(!is.na(comisaria), cod_cpnp != "3204")` (62) | Quita las filas sin nombre y la CPNP Quichuas. | Las filas sin nombre son líneas vacías; Quichuas saldría en un lugar falso del mapa. |
| `mutate(across(c(rural, sectorial, zonal), ~ coalesce(.x == "X", FALSE)))` (63) | `.x == "X"` da TRUE donde hay X y NA donde está vacío; `coalesce` cambia ese NA por FALSE. | Porque en esas columnas el vacío significa *no*, no un dato faltante. |
| `leer_gps(texto)` (74–81) | Extrae todos los números con `regmatches` y `gregexpr`. Si hay 2, son decimales; si hay 6, calcula grados + minutos/60 + segundos/3600. | La columna GPS mezcla formatos; contar los números basta para saber cuál es. El signo negativo se pone al final porque todo el Perú está al sur y al oeste. Si no reconoce el formato, devuelve NA para revisarlo. |
| `vapply(limpio$gps, leer_gps, numeric(2), ...)` (83) | Aplica `leer_gps` a cada fila y exige que cada resultado tenga 2 números. | Más seguro que `sapply`: si algo sale distinto, avisa. Devuelve una matriz con latitud en la fila 1 y longitud en la fila 2. |
| `filter(limpio, is.na(lat) \| is.na(long))` (87) | Muestra las filas que no se pudieron ubicar. | Es un control: debe dar 0, y dio 0. |
| `zona_utm = floor((long + 180) / 6) + 1` (94) | Calcula la zona UTM. | El mundo se divide en franjas de 6 grados numeradas desde −180. En el Perú salen 17, 18 y 19. |
| `epsg_utm = 32700 + zona_utm` (95) | Calcula el código EPSG de la zona. | En el hemisferio sur, UTM WGS84 es 32700 + zona; `st_transform` necesita ese código. |
| `st_as_sf(coords = c("long", "lat"), crs = 4326, remove = FALSE)` (97) | Convierte la tabla en puntos espaciales en WGS84 (EPSG 4326). | Para poder medir distancias y proyectar con sf. `remove = FALSE` conserva las columnas lat y long. |
| `group_split(epsg_utm) \|> lapply(...) \|> bind_rows()` (103–109) | Separa los puntos por zona, proyecta cada grupo con `st_transform`, saca el Este y el Norte con `st_coordinates` y los vuelve a unir. | Cada zona tiene su propia proyección, no se puede proyectar todo junto. La geometría final sigue en WGS84, que es lo que usa leaflet. |
| `write_excel_csv(...)` y `saveWidget(...)` (297–303) | Guardan la tabla final y el mapa como archivos. | `write_excel_csv` conserva las tildes al abrir en Excel. Se guardan solo si no existen, para no reescribirlos cada vez que se abre la app. |

# 6. Nuevas variables (1/2)

**Qué decir:** «Creamos cuatro variables nuevas. **ámbito** pasa el verdadero o falso de RURAL a las palabras Rural y Urbana, para poder filtrar y comparar: hay 876 rurales y 441 urbanas. **dist_cercana_km** es la distancia en línea recta a la comisaría más próxima: mide qué tan lejos está el apoyo de otra comisaría. La mediana es 7,44 km y la máxima, 237,27 km, en la CPNP Torres Causana, en Loreto.»

**El código explicado** (líneas 120 a 125):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `if_else(rural, "Rural", "Urbana")` | Escribe «Rural» si `rural` es TRUE y «Urbana» si es FALSE. | Para mostrar los grupos con su nombre en el filtro y en los gráficos. `if_else` de dplyr exige que los dos resultados sean del mismo tipo. |
| `st_nearest_feature(comisarias_utm)` | Para cada comisaría, da la posición de la más cercana, sin contarse a sí misma. | Así cada una se compara con su vecina real y no consigo misma (distancia 0). |
| `st_distance(geometry, geometry[cercana], by_element = TRUE)` | Mide la distancia de cada comisaría a su vecina, en metros. | `by_element = TRUE` compara par por par (1317 distancias) en vez de calcular la matriz completa de 1317 × 1317. |
| `as.numeric(...) / 1000` y `round(..., 2)` | Quita las unidades, pasa a kilómetros y redondea a 2 decimales. | Para trabajar con números simples y legibles. |

# 7. Nuevas variables (2/2)

**Qué decir:** «**aislamiento** agrupa esa distancia en tres niveles: bajo, hasta 5 km; medio, de 5 a 20 km; y alto, más de 20 km. Así podemos contar, filtrar y comparar: hay 489 bajo, 658 medio y 170 alto. **cerca_50km** cuenta cuántas otras comisarías hay a menos de 50 km. La distancia dice si el apoyo está cerca; esta variable dice si ese apoyo es una sola comisaría o son muchas. Hay 20 sin ninguna otra a menos de 50 km.»

**El código explicado** (líneas 126 a 129):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `cut(dist_cercana_km, breaks = c(0, 5, 20, Inf), labels = c("Bajo", "Medio", "Alto"), include.lowest = TRUE)` | Corta la distancia en tres intervalos y les pone nombre. Da un `factor`. | Un factor tiene un orden fijo (Bajo, Medio, Alto), que respetan los gráficos y las leyendas. `include.lowest` incluye el 0 en «Bajo». |
| `st_is_within_distance(geometry, geometry, dist = 50000)` | Para cada comisaría, lista las que están a 50 000 m o menos. | Es la forma de sf de buscar vecinos dentro de un radio. |
| `lengths(...) - 1` | Cuenta cuántas hay en cada lista y resta 1. | Se resta 1 porque cada comisaría también se cuenta a sí misma. |

# 8. Shiny UI (1/3): htmlTemplate()

**Qué decir:** «Pasamos a Shiny. Nuestra interfaz no está hecha con `fluidPage`: la página está escrita en HTML, en `plantilla_shiny.html`, y `htmlTemplate()` reemplaza cada doble llave por un elemento de Shiny. Desde `app.R` le pasamos seis valores que salen de los datos, como los departamentos del selector o las cifras de la portada: 1317 comisarías, 25 departamentos, 67 % rurales y 27 regiones policiales.»

**El código explicado** (líneas 415 a 440):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `indicador <- function(valor, texto)` | Crea el HTML de una cifra: una línea (`tags$i`), el número (`tags$b`) y su texto (`tags$span`), dentro de un div con clase `kpi`. | Para no repetir el mismo HTML cuatro veces; la clase `kpi` le da el estilo desde el CSS. |
| `total <- nrow(comisarias_utm)` | Cuenta las comisarías. | Se calcula con los datos para que la cifra siempre coincida. |
| `htmlTemplate("plantilla_shiny.html", ...)` | Usa el archivo HTML como página. Cada argumento con nombre se usa en la plantilla como `{{ nombre }}`. | Da control total del diseño con HTML y CSS propios; Shiny solo inserta sus elementos donde están las `{{ }}`. |
| `departamentos = c("Todo el Perú" = "todos", setNames(departamentos, nombre(departamentos)))` | Arma las opciones del selector: lo que ve el usuario (nombre legible, por ejemplo «San Martin») y el valor que recibe `input$dep` (el nombre original, por ejemplo «SAN MARTIN»). | Se ve bonito y filtra con el valor original; «todos» quita el filtro. |
| `tipos`, `colores`, `colores_tipo`, `total = miles(total)` | Pasan los tipos A–E, la paleta y el total ya escrito con separador de miles. | La plantilla los usa en las casillas, en el CSS y en la portada. |
| `indicadores = tagList(...)` | Agrupa las 4 cifras: total, departamentos, % rural y regiones policiales. | `mean(comisarias_utm$rural)` da la proporción de TRUE, porque en R TRUE vale 1; `n_distinct` cuenta las regiones sin repetir. |

# 9. Shiny UI (2/3): inputs y outputs

**Qué decir:** «El usuario tiene cinco controles en el panel: el departamento, el buscador, el tipo, el ámbito y el botón Limpiar. También puede elegir con clics: en el mapa, en un gráfico, en un departamento o en la tabla. Los mapas se muestran con `leafletOutput`; el fondo por defecto es la imagen satelital de Esri. Los tres gráficos se muestran con `plotOutput`, y el de dispersión acepta clics.»

**El código explicado** (`plantilla_shiny.html`, líneas 103 a 114 y 127 a 133; `app.R`, líneas 213 a 220):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `selectInput("dep", ..., selectize = FALSE)` | Lista desplegable de departamentos. | `selectize = FALSE` usa la lista normal del navegador, más simple y fácil de estilizar con el CSS. |
| `textInput("q", ..., placeholder = ...)` | Caja de texto del buscador. | El texto gris indica que se puede buscar por comisaría, provincia o distrito. |
| `checkboxGroupInput("tipo", ..., selected = tipos, inline = TRUE)` | Casillas A a E, todas marcadas al inicio. | Para empezar mostrando todo; `inline` las pone en una fila. |
| `radioButtons("ambito", ..., c("Todas", "Rural", "Urbana"))` | Elegir un solo ámbito. | Son excluyentes: una comisaría es rural o urbana. |
| `actionButton("limpiar", ...)` | Botón que cuenta sus clics en `input$limpiar`. | El servidor lo escucha con `observeEvent` para devolver todo a su estado inicial. |
| `textOutput("contador")` y `uiOutput(...)` | Espacios donde el servidor pone el número de comisarías y elementos HTML (sugerencias, filtros activos). | Así el contenido cambia sin recargar la página. |
| `leaflet(options = leafletOptions(zoomSnap = 0.25))` y `fitBounds(...)` | Crea el mapa, con zoom en pasos de 0,25, y lo encuadra en todo el Perú. | Pasos de zoom más finos para que el encuadre se ajuste mejor. |
| `addProviderTiles(..., group = ...)` ×3 y `addTiles(url de Esri)` | Agregan los fondos Satélite, Calles y Claro, y la capa de nombres y límites. | `group` les da nombre para el control de capas. |
| `plotOutput("dispersion", ..., click = "clic_punto")` | Muestra el gráfico y, al hacer clic, envía la posición del clic a `input$clic_punto`. | Para abrir en el mapa la comisaría en la que se hizo clic. |

# 10. Shiny UI (3/3): CSS propio

**Qué decir:** «El diseño está en nuestro archivo `atlas.css`, con la paleta de la página y dos fuentes. Los colores de los datos, los naranjas de los tipos y el celeste del aislamiento, se definen una sola vez en `app.R` y pasan al CSS por la plantilla. Así un color significa siempre lo mismo en el mapa, en los gráficos y en la página.»

**El código explicado** (`atlas.css`, líneas 1 a 9; `plantilla_shiny.html`, líneas 12 a 22):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `:root { --navy: #1e2a78; --red: #c8202f; ... }` | Define variables de color para toda la página. | Se escriben una vez y se usan en todo el CSS; cambiar un color es cambiar una línea. |
| `--font-h: 'Rajdhani'`, `--font-b: 'Nunito Sans'` | Fuentes de títulos y de texto. | Rajdhani es angosta y se lee bien en cifras y títulos; Nunito Sans es cómoda para el texto. |
| `--tA: {{ colores_tipo[["A"]] }};` … (plantilla) | Inserta en el CSS los colores definidos en `app.R`. | Un solo lugar define los colores: el mapa, los gráficos y la página usan los mismos. |

# 11. Shiny server (1/6): organización

**Qué decir:** «El servidor está dividido en siete secciones: filtros, selección, datos de los gráficos, mapas, gráficos, tarjetas y directorio. Antes del server definimos dos funciones de ayuda: una para que el buscador encuentre lo escrito sin importar tildes ni mayúsculas, y otra para crear botones que le avisan a Shiny.»

**El código explicado** (líneas 443 a 457):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `simplificar <- function(x) chartr("áéíóúüñ", "aeiouun", tolower(x))` | Pasa a minúsculas y cambia cada letra con tilde por su letra simple. | Para que «cañete» y «CANETE» se encuentren igual. |
| `clave = simplificar(paste(sub("^CPNP +", "", comisaria), prov, dist, sep = " \| "))` | Arma, para cada comisaría, un texto de búsqueda con su nombre sin «CPNP», su provincia y su distrito. | Para buscar por cualquiera de los tres con una sola búsqueda. |
| `boton <- function(id, valor, ...)` | Crea un botón HTML que, al pulsarlo, ejecuta `Shiny.setInputValue('id', 'valor', {priority: 'event'})`. | Para enviar un valor a `input$id` desde botones creados en el servidor. `priority: 'event'` hace que se dispare aunque se pulse dos veces el mismo valor. |
| `server <- function(input, output, session)` | Define el servidor. | `input` trae lo que hace el usuario, `output` lo que se muestra y `session` permite enviar mensajes al navegador. |

# 12. Shiny server (2/6): filtros

**Qué decir:** «De los filtros salen los datos de todo: del mapa, de los gráficos y del directorio. El buscador espera 300 milisegundos a que se deje de escribir. Hay dos versiones de los datos filtrados: una sin el departamento, porque el gráfico de departamentos tiene que mostrar siempre los 25, y otra completa.»

**El código explicado** (líneas 459 a 487):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `buscado <- debounce(reactive(simplificar(trimws(input$q))), 300)` | Lee el buscador, quita espacios y tildes, y espera 300 ms a que se deje de escribir. | Sin `debounce` la app recalcularía con cada letra. |
| `sin_dep <- reactive({ filter(...) })` | Filtra por tipo, ámbito y búsqueda. | `reactive` guarda el resultado y solo lo recalcula cuando cambia un filtro. |
| `tipo %in% input$tipo` | Deja solo los tipos marcados. | `%in%` compara contra varios valores a la vez. |
| `input$ambito == "Todas" \| ambito == input$ambito` | Si se eligió «Todas», la condición es verdadera para todas; si no, compara el ámbito. | Un solo `filter` sirve para las tres opciones. |
| `grepl(buscado(), clave, fixed = TRUE)` | Busca el texto escrito dentro de la clave. | `fixed = TRUE` busca el texto tal cual, sin interpretar símbolos como expresiones regulares: es más rápido y no falla con signos como «(». |
| `filtradas <- reactive(filter(sin_dep(), input$dep == "todos" \| dep == input$dep))` | Agrega el filtro de departamento. | De aquí salen el mapa, los gráficos y el directorio. |
| `quitar_filtro()` con `updateSelectInput`, `updateTextInput`, … | Devuelve cada control a su valor inicial. | La usan el botón Limpiar y las × de cada filtro activo. |
| `observeEvent(input$limpiar, {...; codigo(NULL)})` | Al pulsar Limpiar, quita todos los filtros y la selección. | `observeEvent` reacciona solo a ese botón. |
| `output$contador <- renderText(miles(nrow(filtradas())))` | Muestra cuántas comisarías quedan. | Se actualiza solo cuando cambia `filtradas()`. |

# 13. Shiny server (3/6): selección

**Qué decir:** «La app recuerda qué comisaría eligió el usuario, la elija en el mapa, en el buscador, en la tabla o en el gráfico de dispersión. Al elegirla, abre la pestaña del mapa, se acerca a ella y abre su ficha. Si un filtro la oculta, la selección se borra.»

**El código explicado** (líneas 521 a 547 y 554 a 563):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `codigo <- reactiveVal(NULL)` | Crea un valor reactivo que empieza vacío. | A diferencia de `reactive`, se le puede asignar un valor desde cualquier parte: `codigo(cod)`. |
| `observeEvent(input$mapa_marker_click, {...})` | Leaflet envía el `layerId` del punto en que se hizo clic. | Se quita «anillo_» para que el anillo y el punto de la misma comisaría den el mismo código. |
| `ver_en_mapa <- function(cod)` | Guarda el código, cambia a la pestaña del mapa con `session$sendCustomMessage("mostrar", "mapa")`, se acerca con `setView(..., zoom = 13)` y abre la ficha con `addPopups`. | Una sola función para las tres formas de «ver»: buscador, directorio y dispersión. |
| `nearPoints(st_drop_geometry(para_graficos()), input$clic_punto, ..., threshold = 10, maxpoints = 1)` | Busca la comisaría más cercana al clic, a 10 píxeles o menos. | Traduce un clic en el gráfico a una fila de datos. `st_drop_geometry` porque `nearPoints` necesita una tabla normal. |
| `observeEvent(filtradas(), { if (... !codigo() %in% filtradas()$cod_cpnp) codigo(NULL) })` | Si la elegida ya no está en los datos filtrados, borra la selección. | Para no mostrar una comisaría que el filtro ocultó. |
| `elegida <- reactive({...})` | Devuelve la fila de la comisaría elegida, o NULL. | La usan el mapa (aro rojo), los gráficos y la franja de selección. |

# 14. Shiny server (4/6): datos de gráficos y mapas

**Qué decir:** «Los gráficos usan los datos filtrados y, si hay una comisaría elegida, solo los de su departamento, para compararla con su entorno. Los mapas se dibujan una sola vez; cuando cambia un filtro, solo se cambian los puntos y el mapa se acerca a lo que quedó. El aro rojo se pone y se quita solo cuando cambia la elegida.»

**El código explicado** (líneas 578 a 613):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `para_graficos <- reactive({...})` | Devuelve `filtradas()` o, si hay elegida, solo las de su departamento. | Así se ve la elegida comparada con las de su entorno. |
| `output$mapa <- renderLeaflet(mapa_comisarias)` | Dibuja el mapa completo al abrir la app. | El mapa base se arma una sola vez fuera del servidor. |
| `observeEvent(filtradas(), ignoreInit = TRUE, {...})` | Cada vez que cambian los filtros, actualiza los puntos. | `ignoreInit = TRUE` evita repetirlo al abrir, porque el mapa ya tiene todos los puntos. |
| `leafletProxy("mapa") \|> clearGroup(...) \|> agregar_puntos(d)` | Borra los puntos y vuelve a poner solo los filtrados, sin redibujar el mapa. | Es más rápido y se conservan el fondo, las capas y los controles. |
| `fitBounds(mapa, min(d$long), ..., options = list(maxZoom = 13, padding = c(30, 30)))` | Acerca el mapa a los puntos que quedaron. | `maxZoom` evita acercarse demasiado si queda una sola comisaría; `padding` deja un margen. |
| `observe({ ... clearGroup("elegida") ... addCircleMarkers(...) })` | Borra el aro anterior y dibuja uno rojo sobre la elegida. | `observe` se repite solo cada vez que cambia `elegida()`. `interactive = FALSE` hace que el aro no tape los clics. |

# 15. Shiny server (5/6): gráficos y tarjetas

**Qué decir:** «Cada gráfico se dibuja con `renderPlot`. Antes se comprueba que haya datos: si los filtros no dejan ninguna comisaría, en lugar de un error se muestra un mensaje. Por eso no usamos `req()`: `validate` hace lo mismo y además avisa al usuario.»

**El código explicado** (líneas 621 a 640):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `hay_datos <- function() validate(need(nrow(para_graficos()) > 0, "Ninguna comisaría…"))` | Si no hay filas, detiene el gráfico y muestra ese mensaje. | `req()` también detiene, pero deja el espacio en blanco; `validate(need())` le dice al usuario qué hacer. |
| `renderPlot({ hay_datos(); grafico_barras(para_graficos()) }, res = 96, alt = "...")` | Dibuja el gráfico con los datos actuales. | Las funciones de gráficos reciben los datos como argumento, así se reutilizan con cualquier filtro. `res` fija la nitidez y `alt` describe el gráfico para lectores de pantalla. |

# 16. Shiny server (6/6): directorio

**Qué decir:** «El directorio es una tabla con orden y páginas. Un clic en un encabezado ordena y otro invierte el orden; se muestran 15 filas por página. Se puede descargar el CSV con las comisarías filtradas.»

**El código explicado** (líneas 705 a 727 y 772 a 783):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `columnas <- c(comisaria = "Comisaría", ...)` | Relaciona cada columna con el título que se muestra. | Para mostrar títulos con tildes sin cambiar los nombres internos. |
| `orden <- reactiveVal(list(col = "dep", baja = FALSE))` y `pagina <- reactiveVal(1)` | Guardan la columna, el sentido del orden y la página actual. | Son valores que cambia el usuario con clics. |
| `orden(list(col = input$ordenar, baja = o$col == input$ordenar && !o$baja))` | Si se hace clic en la misma columna, invierte el orden; si es otra, ordena de menor a mayor. | Es el comportamiento habitual de una tabla. Además vuelve a la página 1. |
| `observeEvent(filtradas(), pagina(1))` | Al cambiar un filtro, vuelve a la primera página. | Para no quedar en una página que ya no existe. |
| `d[order(d[[orden()$col]], decreasing = orden()$baja), ]` | Ordena por la columna elegida, después de ordenar por nombre. | Si hay empates, quedan ordenados por nombre. |
| `downloadHandler(filename, content = function(archivo) write_excel_csv(select(directorio(), -popup, -clave), archivo))` | Genera el CSV para descargar. | Quita las columnas internas (`popup` y `clave`); descarga lo mismo que se ve en la tabla. |
| `outputOptions(output, id, suspendWhenHidden = FALSE)` | Pide a Shiny calcular siempre esos elementos. | Shiny no calcula lo que no se ve, y estos elementos están ocultos mientras están vacíos. |

# 17. Mapa interactivo: capas y marcadores

**Qué decir:** «La capa base es la imagen satelital de Esri, y se puede cambiar a calles o a un fondo claro. Cada comisaría es un círculo cuyo color y tamaño crecen con la categoría, de A a E, para que la jerarquía se entienda sin leer la leyenda. Las aisladas tienen un anillo celeste que no tapa su color y se puede apagar. La elegida lleva un aro rojo.»

**El código explicado** (líneas 160 a 161 y 213 a 263):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `pal <- colorFactor(unname(colores_tipo), levels = names(colores_tipo))` | Crea una función que da el color de cada tipo. | Leaflet la usa para pintar cada punto según su tipo. |
| `radios <- c(A = 9, B = 7.5, C = 6.5, D = 5.5, E = 4.5)` | Tamaño de cada tipo. | Las comisarías de mayor categoría se ven más grandes. |
| `addMapPane("todas", zIndex = 410)` … 420, 430 | Crea capas con un orden fijo. | Las aisladas y la elegida quedan siempre encima. |
| `addControl(leyenda, ...)`, `addLayersControl(...)`, `addScaleBar(imperial = FALSE)`, `addMiniMap(...)` | Agregan la leyenda propia, el control de capas, la escala en metros y el minimapa. | La leyenda propia muestra el color y también el tamaño; la escala va en metros, no en millas. |
| `agregar_puntos <- function(mapa, datos)` | Dibuja los puntos y los anillos. | Es una función porque se usa al dibujar el mapa y cada vez que se filtra. |
| `arrange(datos, desc(tipo))` | Ordena de E a A. | Los de tipo E se dibujan primero, así los de tipo A quedan encima. |
| `addCircleMarkers(..., layerId = ~cod_cpnp, radius = ~unname(radios[tipo]), fillColor = ~pal(tipo), ...)` | Dibuja cada comisaría. | `layerId` identifica cada punto para saber cuál se eligió. |
| Anillo: `layerId = ~paste0("anillo_", cod_cpnp)`, `fill = FALSE`, `color = celeste` | Dibuja un anillo sin relleno sobre las aisladas. | Dos elementos no pueden tener el mismo identificador, por eso «anillo_». Sin relleno, no tapa el color del tipo. |

# 18. Mapa interactivo: la ficha (pop-up)

**Qué decir:** «Al hacer clic en un punto se abre su ficha. Arriba van los datos que ya traía el dataset y abajo lo que calculamos nosotras: la distancia a la más cercana, el aislamiento, cuántas hay a menos de 50 km y las coordenadas UTM. Por ejemplo, la CPNP Ilo: la más cercana está a 2,19 km y tiene aislamiento bajo.»

**El código explicado** (líneas 175 a 196):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `mutate(popup = paste0("<div class='pp'>", ...))` | Arma el HTML de la ficha de cada comisaría y lo guarda en una columna. | Se arma una sola vez porque las dos capas de puntos usan el mismo, y no se vuelve a calcular al filtrar. |
| `if_else(sectorial, "<span class='tag'>SECTORIAL</span>", "")` | Pone la etiqueta solo si corresponde. | Para no mostrar etiquetas vacías. |
| `nombre()` y `metros()` | Escriben los nombres con mayúscula inicial y los metros con separador de miles. | Para que la ficha se lea bien. |
| Dos tablas (`<table>` y `<table class='utm'>`) | Separan los datos del dataset de los calculados. | Para que se distinga lo que venía de lo que aportamos. |

# 19. Gráficos (1/4): barras

**Qué decir:** «El primer gráfico responde la primera pregunta: ¿cuántas hay de cada tipo y qué parte está aislada? Cada barra es un tipo, coloreada por nivel de aislamiento, y encima va el porcentaje con aislamiento alto. El nivel alto va pegado a la base para comparar su altura entre tipos. Se ve que las de menor categoría son las más aisladas: 16 % en el tipo E y 7 % en el A.»

**El código explicado** (líneas 337 a 358; datos: 578 a 583):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `porcentajes <- datos \|> group_by(tipo) \|> summarise(total = n(), alto = round(100 * mean(aislamiento == "Alto")))` | Calcula, por tipo, el total y el % con aislamiento alto. | `mean` de una condición da la proporción de TRUE. Es el número que va encima de cada barra. |
| `ggplot(datos, aes(tipo)) + geom_bar(aes(fill = aislamiento), ...)` | Cuenta las comisarías de cada tipo y apila los colores de aislamiento. | `geom_bar` cuenta solo, no hace falta resumir antes. Con el orden del factor, «Alto» queda abajo. |
| `geom_text(data = porcentajes, aes(y = total, label = paste0(alto, "%")), vjust = -0.5)` | Escribe el porcentaje encima de cada barra. | `vjust = -0.5` lo sube un poco para que no tape la barra. |
| `scale_fill_manual(values = colores_aislamiento, drop = FALSE)` | Usa los colores del proyecto. | `drop = FALSE` mantiene los tres niveles en la leyenda aunque un filtro deje alguno vacío. |
| `scale_x_discrete(limits = names(colores_tipo))` | Muestra siempre A, B, C, D y E en ese orden. | Aunque un filtro deje un tipo sin comisarías. |
| `scale_y_continuous(breaks = \(lim) unique(floor(pretty(lim, 5))), expand = ...)` | Marcas del eje solo en números enteros y espacio extra arriba. | No existen «2,5 comisarías»; el espacio deja lugar al texto de los porcentajes. |
| `tema` (líneas 311 a 328) | Un solo estilo para los tres gráficos. | Se escribe una vez y se suma a cada gráfico. |

# 20. Gráficos (2/4): diagrama de cajas

**Qué decir:** «El segundo responde: ¿la distancia depende del tipo y del ámbito? Es un diagrama de cajas, con un panel para rural y otro para urbana. La línea celeste marca los 20 km. Usamos escala logarítmica porque la distancia va de 0,15 a 237 km: en escala normal casi todo quedaría aplastado abajo. Se ve que las rurales tienen la más cercana mucho más lejos: mediana de 9,32 km frente a 2,29 km.»

**El código explicado** (líneas 360 a 388 y 330 a 335):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `add_count(tipo, ambito, name = "n_grupo")` | Agrega a cada fila cuántas comisarías hay en su grupo de tipo y ámbito. | Para separar los grupos grandes de los pequeños. |
| `muchas <- filter(datos, n_grupo >= 5)`, `pocas <- filter(datos, n_grupo < 5)` | Divide los datos. | Con menos de 5 comisarías una caja no resume nada: esas se dibujan como puntos. |
| `geom_boxplot(data = muchas, ...)` y `geom_point(data = pocas, shape = 21, ...)` | Cajas para los grupos grandes y puntos para los pequeños. | `shape = 21` es un círculo con borde y relleno, que toma el color del tipo. |
| `facet_wrap(~ambito)` | Hace un panel por ámbito. | Para comparar rural y urbana lado a lado. |
| `eje_distancia <- scale_y_log10(breaks = c(0.3, 1, 3, 10, 30, 100), ...)` | Eje y en escala logarítmica. | Cada marca es unas 3 veces la anterior; así se ven bien distancias muy pequeñas y muy grandes. |
| `linea_20km <- geom_hline(yintercept = 20, linetype = "dashed", ...)` | Línea punteada en 20 km. | Marca el límite del aislamiento alto. Se define una vez y la usan dos gráficos. |
| `if (!is.null(elegida)) g <- g + geom_point(data = elegida, colour = colores[["elegida"]], ...)` | Si hay una elegida, la dibuja con borde rojo. | Para ubicarla entre las demás de su departamento. |

# 21. Gráficos (3/4): dispersión

**Qué decir:** «El tercero responde: ¿las que tienen lejos a la más cercana tienen también pocas alrededor? En el eje x va cuántas hay a menos de 50 km y en el eje y, la distancia a la más cercana. Arriba a la izquierda está el caso más crítico: lejos y con pocas. Si se hace clic en un punto, la app abre esa comisaría en el mapa.»

**El código explicado** (líneas 390 a 412 y 542 a 547):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `ggplot(datos, aes(cerca_50km, dist_cercana_km)) + geom_point(aes(fill = tipo), shape = 21, alpha = 0.9)` | Un punto por comisaría, coloreado por tipo. | Cruza las dos variables nuevas de distancia; `alpha` deja ver los puntos superpuestos. |
| `scale_x_continuous(breaks = \(lim) unique(floor(pretty(lim, 7))))` | Marcas enteras en el eje x. | Es un conteo de comisarías. |
| `guides(fill = guide_legend(override.aes = list(size = 4)))` | Agranda los puntos de la leyenda. | Para que se distingan los colores de los tipos. |
| `observeEvent(input$clic_punto, { punto <- nearPoints(...); if (nrow(punto) == 1) ver_en_mapa(punto$cod_cpnp) })` | Al hacer clic, busca el punto más cercano y lo abre en el mapa. | Conecta el gráfico con el mapa. |

# 22. Gráficos (4/4): tarjetas en HTML

**Qué decir:** «Las tarjetas no son ggplot: son barras hechas con HTML por nuestra función `fila_barra()`. Muestran las comisarías por departamento, por tipo, rurales y urbanas, y por zona UTM. La de departamentos muestra siempre los 25; al hacer clic en uno se filtra todo, y un segundo clic quita el filtro.»

**El código explicado** (líneas 642 a 670):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `fila_barra <- function(etiqueta, n, maximo, ...)` | Crea una fila: etiqueta, barra y número. El ancho es `100 * n / max(1, maximo)` %. | `max(1, ...)` evita dividir entre cero. Los `...` permiten agregar atributos, como el clic. Así se puede hacer clic en cada barra, cosa que con ggplot no se puede. |
| `count(dep, .drop = FALSE)` con `factor(dep, levels = departamentos)` | Cuenta por departamento incluyendo los que quedan en 0. | Para mostrar siempre los 25. Usa `sin_dep()`, porque aplica todos los filtros menos el departamento. |
| `onclick = sprintf("Shiny.setInputValue('clic_dep', '%s', ...)", d)` | Al hacer clic en una barra, envía el departamento a `input$clic_dep`. | Para filtrar desde la tarjeta. |
| `tagAppendAttributes(f, class = "sel")` | Resalta el departamento que se está viendo. | Para que el usuario sepa qué filtro está activo. |
| `updateSelectInput(session, "dep", selected = if (input$clic_dep == input$dep) "todos" else input$clic_dep)` | Cambia el selector de departamento. | Un segundo clic en el mismo departamento quita el filtro. |

# 23. Interfaz

**Qué decir:** «Así se ve la interfaz: una portada con el mapa, la sección Sobre los datos y las pestañas Mapa, Estadísticas y Directorio, todas con la misma barra de filtros. La paleta y las fuentes son las del CSS. Las pestañas se cambian con nuestro archivo `atlas.js`, y la página se adapta a pantallas pequeñas.»

**El código explicado** (`atlas.js` y `atlas.css`):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `function mostrar(nombre)` (`atlas.js`) | Muestra una pestaña y oculta las demás. | El servidor también la llama con `Shiny.addCustomMessageHandler("mostrar", mostrar)` para abrir el mapa. |
| `.oculta{position:fixed; visibility:hidden}` (`atlas.css`) | Oculta las pestañas sin quitarles su tamaño. | Así el mapa y los gráficos se siguen actualizando aunque se esté en otra pestaña. |
| `@media (max-width:980px)` y `(max-width:560px)` | Cambian la distribución en pantallas medianas y pequeñas. | Para que la app se pueda usar en el celular. |

# 24. Versión web en Google Apps Script

**Qué decir:** «Además hicimos una versión web con Google Apps Script. Los datos están en una hoja de Google Sheets; `Código.gs` los lee, busca cada columna por su encabezado y calcula las coordenadas UTM. La página dibuja el mapa con Leaflet y los gráficos con Chart.js. La ventaja es que las comisarías se actualizan desde la hoja, sin tocar el código, y la app se abre con un enlace.»

**El código explicado** (`Código.gs` e `index.html`):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `doGet()` con `HtmlService.createTemplateFromFile('index').evaluate()` | Sirve la página cuando alguien abre el enlace. | Es la función que Apps Script ejecuta en una aplicación web. |
| `latLonToUTM(lat, lon)` | Calcula la zona, el Este y el Norte con las fórmulas de la proyección UTM. | Apps Script no tiene sf; se programaron las fórmulas en JavaScript. |
| `getDatosComisarias()` | Abre la hoja, lee los datos y devuelve una lista por comisaría. | Es la función que llama la página para obtener los datos. |
| `findCol([...])` | Busca cada columna por partes de su encabezado, sin tildes ni mayúsculas. | Así funciona aunque los encabezados cambien un poco. |
| Expresión regular para «lat,long» | Separa las coordenadas si vienen juntas en una celda. | El mismo problema de la columna GPS del CSV. |
| `google.script.run.withSuccessHandler(initApp).getDatosComisarias()` (`index.html`) | Desde el navegador, pide los datos al servidor de Google y, cuando llegan, arma la app. | Es la forma de comunicar la página con `Código.gs`. |
| `calcularAislamiento()` con `haversineKm()` (`index.html`) | Calcula la distancia a la más cercana con la fórmula de haversine. | Reemplaza a `st_distance` de sf, que no existe en JavaScript. |

# 25. Resultados

**Qué decir:** «Con la app respondemos nuestras tres preguntas.
Uno: hay 359 comisarías tipo D, 307 E, 283 B, 202 C y 166 A, y las de menor categoría son las más aisladas: 16 % en el tipo E y 7 % en el A.
Dos: la distancia depende sobre todo del ámbito: la mediana rural es 9,32 km y la urbana 2,29 km, y 138 de las 170 comisarías aisladas son rurales.
Tres: 20 comisarías no tienen ninguna otra a menos de 50 km; la más lejana es la CPNP Torres Causana, en Loreto, a 237,27 km.
Y un ejemplo de uso: si filtramos Moquegua, hay 18 comisarías y 2 con aislamiento alto, Ichuña y Puquina; las 4 de Ilo tienen aislamiento bajo o medio.»

# 26. Limitaciones

**Qué decir:** «La app tiene límites. De los datos: la relación es de 2019 y solo incluye comisarías básicas; la distancia es en línea recta, no por carretera; en Lima y Callao la relación no marca ninguna comisaría como rural; y excluimos la CPNP Quichuas por su coordenada. De la app: se abre con Run App desde su carpeta; los fondos del mapa necesitan internet; el aislamiento se mide con todo el país aunque haya filtros; y los archivos de salida se guardan solo la primera vez, así que si cambian los datos hay que borrarlos.»

# 27. Demostración y cierre

**Qué decir (antes del video):** «Para terminar, una demostración de la app funcionando.»
Mientras corre el video, comenten los pasos de la derecha: portada, buscar Ilo y abrir su ficha, ver sus gráficos, filtrar Loreto, dejar solo el tipo E con los anillos de aislamiento, y ordenar el directorio.

**Cierre:** «Así, una tabla de 1318 filas se convirtió en un atlas interactivo que permite ver dónde están las comisarías más aisladas del país. Muchas gracias; quedamos atentas a sus preguntas.»

**Si la demo es en vivo:** abrir `app.R` en RStudio desde la carpeta `atlas_shiny` (con el CSV) y presionar Run App.

# Preguntas probables y cómo responder

1. **¿Qué diferencia hay entre `reactive()` y `reactiveVal()`?** `reactive()` calcula un valor a partir de otros y se actualiza solo (por ejemplo, `filtradas()`). `reactiveVal()` guarda un valor que nosotras cambiamos a mano (por ejemplo, `codigo(cod)` al elegir una comisaría).
2. **¿Y entre `observe()` y `observeEvent()`?** `observeEvent()` reacciona a un evento concreto, como el botón Limpiar. `observe()` se vuelve a ejecutar cada vez que cambia cualquier valor reactivo que usa; lo usamos para el aro rojo, que depende de `elegida()`.
3. **¿Por qué leyeron todo como texto?** Para no perder los ceros iniciales del código INEI y para que R no adivine los tipos.
4. **¿Cómo convierten grados, minutos y segundos a decimal?** `leer_gps` extrae los números; con 6 números calcula grados + minutos/60 + segundos/3600 para la latitud y la longitud; con 2 ya son decimales. Al final pone el signo negativo.
5. **¿Por qué separan los puntos por zona antes de calcular Este y Norte?** Porque cada zona UTM es una proyección distinta (EPSG 32717, 32718 y 32719).
6. **¿Por qué 20 km como aislamiento alto?** Es el criterio que definimos para el proyecto: bajo hasta 5 km, medio de 5 a 20 km y alto más de 20 km. Sirve para agrupar y comparar; no es una norma oficial.
7. **¿Por qué restan 1 en `cerca_50km`?** Porque `st_is_within_distance` incluye a la propia comisaría.
8. **¿Por qué no usaron `req()`?** Porque `validate(need())` también detiene el gráfico y además muestra un mensaje.
9. **¿Para qué sirve `leafletProxy`?** Para cambiar solo los puntos sin volver a dibujar el mapa: es más rápido y no se pierde la vista.
10. **¿Qué es `debounce`?** Hace que el buscador espere 300 ms a que se deje de escribir antes de filtrar.
11. **¿Por qué `htmlTemplate()` y no `fluidPage()`?** Para diseñar la página con HTML y CSS propios; Shiny solo inserta sus elementos donde están las `{{ }}`.
12. **¿Por qué quitaron la CPNP Quichuas?** Su coordenada cae a unos 630 km de su provincia (Tayacaja, Huancavelica): saldría en un lugar falso del mapa.
13. **¿La distancia es real?** Es en línea recta; en la Amazonía el camino real puede ser mucho más largo. Lo pusimos como limitación.
14. **¿Qué pasa si se actualizan los datos?** Hay que borrar `comisarias_utm.csv` y `mapa_comisarias.html` para que se vuelvan a generar. La versión de Apps Script lee la hoja en vivo.

# Qué recortar si falta tiempo

- **Versión de 10 minutos:**
  - En las diapositivas de código (8 a 22), digan solo el «Qué decir» y señalen el nombre de la función en la captura; no lean la tabla.
  - Digan en una sola frase las diapositivas 10, 11, 16, 22, 23 y 24.
  - Pongan solo la mitad del video.
- **Si hay que saltar diapositivas:** 23, 10 y 24. No salten 4 a 7, 19 a 21 ni 25: son las que responden las preguntas del curso.
