---
title: "Guía de exposición – Atlas de Calidad del Agua Superficial, Moquegua"
subtitle: "Qué decir en cada diapositiva y explicación del código: qué hace, por qué y para qué se usó"
---

# Cómo usar esta guía

- Va en el orden de las **35 diapositivas**.
- Cada diapositiva tiene:
  - **Qué decir:** el texto para exponer, con sus palabras.
  - **El código explicado:** una tabla con las funciones que aparecen en la diapositiva, **qué hace** cada una, **por qué** se eligió y **para qué** sirve en la app. Úsenla para estudiar y para responder preguntas.
- Las líneas citadas son las de `app.R`, salvo que se indique otro archivo.
- Las cifras salen de correr su `app.R` sobre la base del OEFA, sin cambiar nada.
- Duración estimada: **unos 25 minutos** con el video. Si les dan menos tiempo, ver «Qué recortar» al final.

# Revisar antes de exponer

1. **Apellidos:** `app.R` dice «Susan y Renzo (completar apellidos)». En la portada solo están los nombres: agreguen sus apellidos.
2. **Docente:** no aparece en el código; si lo piden en la portada, agréguenlo.
3. **Gráfico de cajas con un parámetro elegido (diapositiva 30):** con Arsénico, el año **2014 aparece al final del eje**, después de 2025. Pasa porque 2014 tiene menos de 5 datos y se dibuja con `geom_point` en una capa aparte, y ggplot agrega ese año al final. Lo comprobamos en R: hoy el eje queda «2013 2015 … 2026 2014». Si quieren corregirlo, en `grafico_cajas` (línea 419) cambien `eje_tiempo` por `scale_x_discrete(limits = levels(droplevels(d$t)), guide = guide_axis(check.overlap = TRUE))`: así queda «2013 2014 2015 … 2026». Si no lo cambian, sepan explicarlo si alguien lo nota.

# 1. Portada

**Qué decir:** «Buenos días. Somos Susan y Renzo, y les presentamos nuestro trabajo final de Lenguaje de programación: el **Atlas de Calidad del Agua Superficial de Moquegua**. Es una aplicación en R con Shiny que ordena los registros de laboratorio del OEFA, de 2013 a 2026, por lugar, fecha y parámetro. La silueta de la derecha es la portada de la app: el límite del departamento y los lugares reales donde se tomaron muestras.»

# 2. Índice

**Qué decir:** «La presentación tiene cuatro partes: el problema y los datos; el flujo de datos, es decir, cómo cargamos, revisamos, limpiamos y transformamos la base; la estructura de la app en Shiny, con su mapa y sus cinco gráficos; y al final, los resultados, las limitaciones y una demostración.»

# 3. El problema

**Qué decir:** «Nuestra pregunta fue: ¿cómo se distribuyen los puntos de monitoreo y qué patrones muestran los registros de calidad del agua superficial en Moquegua? El OEFA registra miles de resultados de laboratorio, pero en una tabla no se ve dónde se monitoreó, qué se midió ni cuánto se pudo cuantificar. Nuestro objetivo fue ordenar esos registros por lugar, fecha y parámetro, en un atlas con mapa, gráficos y directorio.»

# 4. Dataset

**Qué decir:** «Usamos la base analítica del OEFA para Moquegua, en Excel: 58 085 filas y 13 columnas, de 2013 a 2026, más un archivo GeoJSON con el límite del departamento. Cada fila es un resultado de laboratorio: el año y el mes, el lugar con su código y sus coordenadas UTM, el parámetro medido, su signo, su unidad, el grupo de origen y el resultado. En la tabla ven la clase de cada columna al leerla y la variable que sale de ella en la limpieza.»

**El código explicado** (líneas 33 y 34):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `read_excel("datos/BASE_ANALITICA_MOQUEGUA.xlsx", guess_max = 60000)` | Lee el Excel (paquete readxl). | `guess_max` dice cuántas filas mira R para decidir el tipo de cada columna. El signo y la unidad tienen vacíos: si mirara solo las primeras filas podría equivocarse. |
| `st_read("datos/limite_moquegua.geojson", quiet = TRUE)` | Lee el límite del departamento como objeto espacial (paquete sf). | Se dibuja en el mapa y sirve para comprobar que las coordenadas caen dentro. `quiet` evita mensajes en la consola. |

# 5. Flujo de datos

**Qué decir:** «El flujo tiene cinco etapas: carga, inspección, limpieza, transformación y visualización. Cada una es una sección de `app.R`. Al final quedan 58 051 registros en 1330 ubicaciones, listos para el mapa y los gráficos. Las siguientes diapositivas muestran el código de cada etapa.»

# 6. Carga de datos

**Qué decir:** «Antes de leer, la app comprueba que estén los cinco archivos que necesita: la plantilla, el CSS, el JavaScript, el Excel y el límite. Si falta uno, se detiene con un mensaje claro en vez de un error difícil de entender.»

**El código explicado** (líneas 19 a 34):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `necesarios <- c(...)` | Lista los 5 archivos que la app necesita. | Para revisarlos todos de una vez. |
| `faltan <- necesarios[!file.exists(necesarios)]` | Se queda con los que no existen. | `file.exists` da TRUE o FALSE por archivo; `!` invierte. |
| `if (length(faltan) > 0) stop(...)` | Si falta alguno, detiene la app y dice cuál. | El mensaje indica abrir `app.R` desde la carpeta `atlas_shiny`. |

# 7. Inspección: cada revisión justifica una regla

**Qué decir:** «Antes de limpiar revisamos la base, porque cada revisión justifica una regla. Encontramos 3142 registros sin signo ni unidad, todos con valor 0; 34 filas repetidas; resultados negativos en el punto M-2 el 12 de julio de 2023; once unidades distintas, algunas imposibles como "Huevos/L"; y que un mismo código, como ESP-AS-1, aparece en 60 coordenadas distintas.»

**El código explicado** (líneas 37 a 52):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `glimpse(original)` | Muestra cada columna con su tipo y sus primeros valores. | Para ver cómo viene la base. |
| `colSums(is.na(original))` | Cuenta los vacíos de cada columna. | Dio 3142 en el signo y en la unidad. |
| `nrow(original) - nrow(distinct(original))` | Cuenta las filas idénticas. | Dio 34: hay que quitarlas. |
| `count(original, signo_parametro)` | Cuenta cada signo. | =, < y > tienen significados distintos; de aquí sale `tipo_resultado`. |
| `count(original, unidad_medida_parametro, sort = TRUE)` | Cuenta las unidades, de la más a la menos frecuente. | Mostró unidades imposibles: por eso después se usa la unidad más frecuente de cada parámetro. |
| `filter(original, is.na(signo_parametro)) \|> count(resultado)` | Mira el valor de los registros sin signo. | Todos valen 0: no son mediciones. |
| `filter(original, resultado < 0) \|> count(punto_muestreo, fecha_pto)` | Busca resultados negativos. | Una concentración no puede ser negativa: se marcan como «Sin dato válido». |
| `group_by(punto_muestreo) \|> summarise(lugares = n_distinct(coord_este, coord_norte))` | Cuenta en cuántas coordenadas distintas aparece cada código. | ESP-AS-1 está en 60 lugares, algunos a más de 100 km: el código no identifica un lugar. |

# 8. Limpieza

**Qué decir:** «La limpieza hace tres cosas. Quita las 34 filas idénticas, que contarían dos veces el mismo análisis. Une siete parámetros que estaban escritos con y sin tilde, para que no salgan partidos en dos: de 93 nombres pasamos a 86. Y ordena la unidad y la fecha. Lo importante es que **no modificamos los resultados**: los negativos y los ceros sin signo se conservan y se marcan, para no perder la trazabilidad.»

**El código explicado** (líneas 55 a 73):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `mismo_nombre <- c("Arsenico" = "Arsénico", ...)` | Vector con nombre: el nombre es la forma sin tilde y el valor, la forma correcta. | Funciona como un diccionario de reemplazos. |
| `distinct()` | Quita las filas idénticas en todas sus columnas. | 58 085 → 58 051 registros. |
| `coalesce(unname(mismo_nombre[parametro]), parametro)` | Busca cada parámetro en el diccionario; si no está, da NA y `coalesce` deja el nombre original. | Une los 7 parámetros sin tocar los demás. `unname` quita los nombres del resultado. |
| `unidad = coalesce(unidad_medida_parametro, "Sin unidad")` | Pone «Sin unidad» donde la unidad está vacía. | Para que aparezca como una categoría y no como NA. |
| `fecha = as.Date(fecha_pto)` | Pasa la fecha con hora a solo fecha. | La hora no se usa y `Date` es más simple para ordenar y graficar. |

# 9. Nuevas variables (1/3): ubicación, periodo y tipo

**Qué decir:** «Creamos tres variables para cada registro. **ubicación** da un número a cada par de coordenadas distinto, porque el código no identifica un lugar: hay 1330 ubicaciones. **periodo_anual** agrupa los años en cuatro etapas, porque el número de monitoreos cambia muchísimo: 50 registros en 2014 y más de 10 000 en 2024. Y **tipo_resultado** dice qué significa cada número según su signo: con "menor que" el valor es el límite del laboratorio, no una concentración medida.»

**El código explicado** (líneas 92 a 105):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `niveles_tipo <- c("Cuantificado", ...)` | Fija el orden de los 4 tipos. | Los gráficos y las leyendas siempre los muestran en ese orden. |
| `ubicacion = paste0("U", match(paste(coord_este, coord_norte), unique(paste(coord_este, coord_norte))))` | `paste` une Este y Norte en un texto; `unique` lista los distintos; `match` da la posición de cada uno; se antepone «U». | Da U1, U2… a cada coordenada. Con el código, registros de lugares distintos se dibujarían en un solo punto equivocado. |
| `periodo_anual = as.character(cut(anho, breaks = c(2012, 2014, 2019, 2024, 2026), labels = ...))` | Corta los años en 4 intervalos. | Para comparar etapas con distinta cantidad de monitoreos. |
| `tipo_resultado = factor(case_when(...), levels = niveles_tipo)` | Evalúa las condiciones en orden: primero «Sin dato válido» (sin signo o negativo), luego «<», «>», y lo demás es «Cuantificado». | `case_when` se detiene en la primera condición que se cumple. Da 34 481 cuantificados, 20 413 bajo el límite, 17 sobre el límite y 3140 sin dato. |

# 10. Nuevas variables (2/3): grupo analítico y medible

**Qué decir:** «**grupo_analitico** reúne los parámetros en cinco familias, como metales totales o BTEX; los metales totales son el 88,3 % de los registros. **mes_num** guarda el mes como número, para los gráficos por mes. Y **medible** dice si un valor sirve para los gráficos de concentración: tiene que ser cuantificado y mayor que cero, porque con cero no se puede calcular un logaritmo.»

**El código explicado** (líneas 106 a 115):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `case_when(startsWith(columna_origen, "metales_totales") ~ "Metales totales", ...)` | Asigna la familia según cómo empieza el nombre de la columna de origen. | `startsWith` incluye las columnas con «icp_ms», que son la misma familia medida con otro equipo. |
| `mes_num = as.integer(format(fecha, "%m"))` | Saca el mes de la fecha como número. | Para ordenar y agrupar por mes. |
| `medible = tipo_resultado == "Cuantificado" & resultado > 0` | TRUE si el valor es una medición mayor que 0. | Los ceros se cuentan, pero no van a los gráficos con escala logarítmica. |

# 11. Transformación: de UTM a latitud y longitud

**Qué decir:** «La base viene en coordenadas UTM zona 19 Sur, en metros, y leaflet necesita longitud y latitud. Las transformamos una sola vez por ubicación, 1330 veces, y no por registro, que serían 58 051. Como control, contamos las ubicaciones que caen fuera del departamento: cero.»

**El código explicado** (líneas 117 a 131):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `group_by(ubicacion, coord_este, coord_norte) \|> summarise(codigos = paste(unique(punto_muestreo), collapse = ", "), ...)` | Deja una fila por ubicación, con todos sus códigos. | Para transformar y dibujar cada lugar una sola vez. |
| `st_as_sf(coords = c("coord_este", "coord_norte"), crs = 32719, remove = FALSE)` | Convierte la tabla en puntos con el sistema UTM 19 Sur (EPSG 32719). | Hay que decirle a sf en qué sistema están las coordenadas. `remove = FALSE` conserva las columnas Este y Norte. |
| `st_transform(4326)` | Cambia a WGS84, longitud y latitud (EPSG 4326). | Es lo que usa leaflet. |
| `st_coordinates(sitios)[, 1]` y `[, 2]` | Saca la longitud y la latitud. | Para guardarlas como columnas normales. |
| `sum(lengths(st_intersects(sitios, limite)) == 0)` | Cuenta los puntos que no tocan el límite. | Es un control: debe dar 0, y dio 0. |
| `st_drop_geometry(sitios)` | Quita la geometría y deja una tabla. | Ya no hace falta: las coordenadas quedaron en columnas. |

# 12. Nuevas variables (3/3): por ubicación

**Qué decir:** «Para cada ubicación calculamos el **porcentaje cuantificado**: de los resultados válidos, qué parte pudo medir el laboratorio. Sirve para comparar lugares aunque sus parámetros tengan unidades distintas, algo que no se puede hacer promediando concentraciones. Y lo agrupamos en un **nivel de detección**: bajo, menos de 50 %; medio, de 50 a 75 %; y alto, 75 % o más. Hay 400 ubicaciones con nivel alto, 635 medio y 295 bajo. Es una función porque se recalcula con cada filtro.»

**El código explicado** (líneas 133 a 158):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `resumir_sitios <- function(datos)` | Resume cualquier conjunto de registros por ubicación. | Es una función para usarla con los datos filtrados. |
| `summarise(registros = n(), parametros = n_distinct(parametro), validos = ..., cuantificados = ...)` | Cuenta registros, parámetros, válidos y cuantificados. | «Mayor al límite» también cuenta como cuantificado: el laboratorio detectó el parámetro. |
| `desde = if (n() > 0) min(fecha) else as.Date(NA)` | Primera y última fecha. | Si un filtro no deja filas, `min()` y `max()` darían un aviso. |
| `pct_cuantificado = if_else(validos > 0, 100 * cuantificados / validos, NA_real_)` | Calcula el porcentaje. | Evita dividir entre cero. |
| `nivel_deteccion = case_when(...)` | Bajo, Medio, Alto o «Sin dato». | Para leerlo rápido en la ficha. |
| `left_join(sitios, by = "ubicacion")` | Agrega las coordenadas y los códigos de cada ubicación. | Para poder dibujarla en el mapa. |

# 13. Shiny UI (1/4): htmlTemplate()

**Qué decir:** «La interfaz no está hecha con `fluidPage`: la página está escrita en HTML, en `plantilla_shiny.html`, y `htmlTemplate()` reemplaza cada doble llave por un elemento de Shiny. Le pasamos los colores, cuatro totales y la silueta. La silueta es un dibujo SVG que armamos en R con el límite real y las ubicaciones; usamos coordenadas UTM porque están en metros y no deforman el departamento.»

**El código explicado** (líneas 477 a 505):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `limite \|> st_transform(32719) \|> st_simplify(dTolerance = 400) \|> st_coordinates()` | Pasa el límite a UTM, lo simplifica a 400 m y saca sus vértices. | A ese tamaño no se nota la diferencia y la página pesa menos. |
| `svg_x()` y `svg_y()` | Convierten metros en unidades del dibujo. | En un SVG el eje vertical crece hacia abajo, por eso `svg_y` usa `y1 - y`. |
| `HTML(paste0("<svg ...><path .../>", "<circle .../>", "</svg>"))` | Arma el dibujo: el borde como un trazo y cada ubicación como un círculo. | `HTML()` le dice a Shiny que el texto es HTML y no lo escape. |
| `htmlTemplate("plantilla_shiny.html", colores = ..., total = ..., silueta = ...)` | Usa la plantilla como página y le pasa los valores. | Cada argumento con nombre se usa en la plantilla como `{{ nombre }}`. |
| `total_pct = paste(round(100 * mean(validos$tipo_resultado != "Menor al límite")), "%")` | Porcentaje cuantificado de toda la base: 63 %. | `mean` de una condición da la proporción de TRUE. |

# 14. Shiny UI (2/4): inputs

**Qué decir:** «El usuario tiene cuatro filtros y un botón: año, grupo analítico, parámetro, el buscador de punto de monitoreo y Limpiar. Las listas empiezan solo con "Todos": el servidor les pone las opciones según los datos. Además, en el mapa se elige el color de los puntos y en estadísticas el tipo de gráfico de distribución.»

**El código explicado** (`plantilla_shiny.html`, líneas 91 a 105):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `selectInput("anio", "Año", c("Todos los años" = "Todos"), selectize = FALSE)` | Lista con una sola opción al inicio. | El servidor la completa con `updateSelectInput`. `selectize = FALSE` usa la lista normal del navegador. |
| `textInput("buscar", ..., placeholder = "Ej. ESP-AS-1, AG-10")` | Caja de texto para buscar por código. | El texto gris indica qué escribir. |
| `actionButton("limpiar", "Limpiar filtros")` | Botón que cuenta sus clics. | El servidor lo escucha con `observeEvent`. |
| `textOutput("kpi_registros", inline = TRUE)` … | Espacios para los indicadores de lo filtrado. | `inline` los pone dentro de la misma línea de texto. |

# 15. Shiny UI (3/4): outputs

**Qué decir:** «El mapa se muestra con `leafletOutput`, con fondos de Esri: claro por defecto, satélite y relieve con ríos. Los cinco gráficos se muestran con `plotOutput` y todos se dibujan en R con ggplot2. Además hay nueve textos de indicadores, el aviso de selección, la tabla y el enlace de descarga.»

**El código explicado** (`plantilla_shiny.html`, líneas 107 a 136):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `radioButtons("modo", "Color de los puntos", c("Porcentaje cuantificado" = "pct", "Mediana..." = "mediana"))` | Elige qué variable colorea el mapa. | Lo que ve el usuario es el nombre; lo que recibe el servidor es «pct» o «mediana». |
| `leafletOutput("mapa", height = "540px")` | Lugar del mapa. | Se dibuja en el servidor con `renderLeaflet`. |
| `uiOutput("seleccion")` | Aviso que aparece al elegir una ubicación. | Se arma en el servidor con `renderUI`. |
| `plotOutput("tiempo", height = "100%")` ×5 | Lugar de cada gráfico. | `height = "100%"` hace que el gráfico ocupe su tarjeta. |
| `radioButtons("forma", ..., c("Cajas", "Dispersión"))` | Elige el gráfico de distribución. | El mismo espacio muestra uno u otro. |

# 16. Shiny UI (4/4): colores y CSS propio

**Qué decir:** «La paleta se define una sola vez en `app.R`. Los azules recuerdan el agua y el ámbar advierte que el valor es un límite del laboratorio y no una medición. La plantilla pasa esos colores al CSS como variables, y el CSS define el fondo, las sombras y la fuente Plus Jakarta Sans. Así un color significa siempre lo mismo en el mapa, los gráficos y la página.»

**El código explicado** (líneas 172 a 186; `plantilla_shiny.html`, 13 a 26; `atlas.css`, 1 a 12):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `colores <- c(azul = "#0b2c44", celeste = "#0ea5b7", ...)` | Paleta con nombre. | Se usa por nombre: `colores[["celeste"]]`. |
| `colores_tipo <- c("Cuantificado" = ..., "Menor al límite" = ambar, ...)` | Un color por tipo de resultado. | Lo usan el mapa, los gráficos y la tabla. |
| `escala_agua <- c("#d5f5ef", ..., "#0b2c44")` | Escala de claro a oscuro. | Más oscuro significa más. |
| `--azul:{{ colores[["azul"]] }};` (plantilla) | Inserta en el CSS los colores de `app.R`. | Un solo lugar define los colores. |
| `:root { --noche; --fondo; --sombra; --fuente }` (`atlas.css`) | Variables del diseño de la página. | Se reutilizan en todo el CSS. |

# 17. Shiny server (1/7): organización

**Qué decir:** «El servidor está dividido en siete secciones: filtros, parámetro de referencia, selección, indicadores, mapa, gráficos y directorio. Antes definimos `boton()`, que crea botones que le avisan un valor a Shiny; lo usan "Ver" y los botones de página.»

**El código explicado** (líneas 508 a 516):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `boton <- function(id, valor, texto, activo = TRUE)` | Crea un botón que ejecuta `Shiny.setInputValue('id', 'valor', {priority: 'event'})`. | Para enviar un valor a `input$id` desde botones creados en el servidor. `priority: 'event'` hace que funcione aunque se pulse dos veces el mismo valor. |
| `disabled = if (!activo) NA` | Desactiva el botón. | Por ejemplo, «Anterior» en la primera página. |
| `server <- function(input, output, session)` | Define el servidor. | `input` trae lo que hace el usuario, `output` lo que se muestra y `session` permite enviar mensajes al navegador. |

# 18. Shiny server (2/7): filtros

**Qué decir:** «El buscador espera 350 milisegundos a que se deje de escribir. La función `filtrar()` aplica todos los filtros, pero puede dejar uno fuera. Eso sirve para que las opciones de cada lista dependan de los demás filtros: si elegimos un año, la lista de parámetros solo ofrece los medidos ese año. Así nunca se ofrece una combinación sin datos.»

**El código explicado** (líneas 518 a 551):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `buscado <- debounce(reactive(simplificar(trimws(input$buscar))), 350)` | Lee el buscador sin espacios ni tildes y espera 350 ms. | Sin `debounce` se recalcularía con cada letra. |
| `filtrar <- function(excluir = "")` | Aplica año, grupo, parámetro y búsqueda, salvo el filtro indicado en `excluir`. | Una sola función sirve para los datos filtrados y para las opciones de cada lista. |
| `grepl(buscado(), buscar, fixed = TRUE)` | Busca el texto escrito dentro del código. | `fixed = TRUE` busca el texto tal cual, sin interpretar símbolos. |
| `filtrados <- reactive(filtrar())` | Los datos con todos los filtros. | `reactive` solo los recalcula cuando cambia un filtro. |
| `actualizar(id, columna, todos)` con `observe({ ... updateSelectInput(...) })` | Pone en cada lista las opciones posibles con los demás filtros. | Si la opción elegida sigue existiendo, la conserva; si no, vuelve a «Todos». |
| `isolate(input[[id]])` | Lee la opción actual sin depender de ella. | Para que el `observe` no se vuelva a disparar al cambiar su propia lista (evita un bucle). |
| `observeEvent(input$limpiar, {...})` | Vuelve todo a «Todos», borra la búsqueda, la selección y la ficha abierta. | Reacciona solo a ese botón. |

# 19. Shiny server (3/7): parámetro de referencia

**Qué decir:** «Un detalle importante: no se pueden mezclar concentraciones de parámetros, grupos o unidades distintas. Por eso hay un **parámetro de referencia**. Si el usuario no elige uno, se toma el que tiene más valores medidos, y de él la combinación de grupo y unidad más frecuente. Sin filtros es el Manganeso, en metales totales y mg/L, con 1477 valores medidos. Esto también descarta unidades mal digitadas, como cobre en "Huevos/L".»

**El código explicado** (líneas 553 a 573):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `referencia <- reactive({...})` | Elige el parámetro, grupo y unidad de referencia. | Los gráficos de concentración y el color por mediana lo usan. |
| `group_by(parametro, grupo = grupo_analitico, unidad) \|> summarise(medidos = sum(medible), n = n())` | Cuenta valores medidos y registros de cada combinación. | `sum` de una condición cuenta los TRUE. |
| `arrange(desc(medidos), desc(n)) \|> slice(1)` | Ordena de más a menos y se queda con la primera. | Es la combinación con más datos útiles. |
| `as.list(r)` | Pasa la fila a una lista. | Así se usa como `referencia()$parametro`. |
| `if (nrow(d) == 0) return(list(parametro = "—", ...))` | Si no hay datos, devuelve valores vacíos. | Evita errores cuando un filtro no deja nada. |
| `de_referencia <- function(d)` | Deja solo los registros de la referencia, válidos y mayores que 0. | Para calcular medianas comparables. |

# 20. Shiny server (4/7): selección e indicadores

**Qué decir:** «Al hacer clic en un punto del mapa, la app guarda esa ubicación y los gráficos pasan a mostrar solo ese lugar. Si un filtro la oculta, la selección se borra. Además, seis indicadores muestran lo filtrado: registros, ubicaciones, códigos, parámetros, porcentaje cuantificado y años. Los de la portada son los totales.»

**El código explicado** (líneas 575 a 612):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `elegida <- reactiveVal(NULL)` | Guarda la ubicación elegida. | A diferencia de `reactive`, se le puede asignar un valor: `elegida("U15")`. |
| `observeEvent(input$mapa_marker_click, elegida(input$mapa_marker_click$id))` | Leaflet envía el `layerId` del punto: la ubicación. | Así se sabe en qué punto se hizo clic. |
| `observeEvent(filtrados(), { if (... !elegida() %in% filtrados()$ubicacion) elegida(NULL) })` | Borra la selección si ya no está en los datos filtrados. | Para no mostrar un lugar que el filtro ocultó. |
| `para_graficos <- reactive(...)` | Los filtrados o solo la ubicación elegida. | Lo usan todos los gráficos. |
| `output$seleccion <- renderUI({...})` | El aviso con el código del lugar, el enlace «Ver gráficos» y el botón «Quitar selección». | Aparece solo si hay una elegida. |
| `output$kpi_pct <- renderText({...})` | Porcentaje cuantificado de lo filtrado. | Si no quedan resultados válidos, muestra «—». |

# 21. Shiny server (5/7): mapa

**Qué decir:** «El mapa se dibuja una sola vez; después, con `leafletProxy`, solo cambian los puntos y la leyenda. El encuadre va aparte, para que cambiar el color no mueva el mapa. Las ubicaciones se ordenan de más a menos registros, para que las grandes no tapen a las chicas, y la elegida lleva un aro coral.»

**El código explicado** (líneas 614 a 651):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `resumen_sitios <- reactive({...})` | Resume las ubicaciones filtradas y les agrega la mediana del parámetro de referencia. | Es lo que se dibuja en el mapa. |
| `arrange(desc(registros))` | Pone primero las de más registros. | Se dibujan primero las grandes y encima las chicas. |
| `output$mapa <- renderLeaflet({ isolate(dibujar_sitios(...)) })` | Dibuja el mapa al abrir la app. | `isolate` evita que el mapa se vuelva a crear entero cada vez que cambia un filtro. |
| `observeEvent(list(resumen_sitios(), input$modo), ignoreInit = TRUE, { leafletProxy("mapa") \|> dibujar_sitios(...) })` | Cambia solo los puntos y la leyenda. | Es más rápido y no se pierde la vista. `ignoreInit` evita repetirlo al abrir. |
| `observeEvent(filtrados(), ..., fitBounds(...))` | Acerca el mapa a las ubicaciones filtradas. | Va aparte: cambiar el color no debe mover el mapa. |
| `observe({ ... clearGroup("elegida") ... addCircleMarkers(... color = coral ...) })` | Dibuja el aro sobre la elegida. | `observe` se repite solo cuando cambia `elegida()`. `interactive = FALSE` hace que el aro no tape los clics. |

# 22. Shiny server (6/7): gráficos

**Qué decir:** «Los cinco gráficos se dibujan con `renderPlot` y se guardan con `bindCache`: si el usuario vuelve a un filtro que ya vio, el gráfico no se calcula otra vez. Si un filtro no deja registros, `hay()` muestra un mensaje en lugar de un error. Y si se elige un año, los gráficos pasan de años a meses.»

**El código explicado** (líneas 653 a 710):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `estado <- reactive(list(input$anio, input$grupo, input$parametro, buscado(), elegida()))` | Reúne todo lo que puede cambiar un gráfico. | Es la «llave» del caché. |
| `renderPlot({...}, res = 82, alt = "...") \|> bindCache(estado())` | Dibuja el gráfico y lo guarda según el estado. | Ahorra tiempo al volver a filtros anteriores. `alt` describe el gráfico para lectores de pantalla. |
| `hay <- function(d, texto) { validate(need(nrow(d) > 0, texto)); d }` | Si no hay filas, detiene el gráfico con un mensaje. | Cumple la función de `req()` y además avisa al usuario qué pasa. |
| `sin_medidos()` | Explica por qué no hay gráfico: no hay filtros o todos los valores están bajo el límite. | Un mensaje más útil que «sin datos». |
| `por_mes <- reactive(input$anio != "Todos")` | TRUE si se eligió un año. | Los gráficos cambian el eje de años a meses. |
| `output$grupos` con `filtrar("grupo")` | No aplica el filtro de grupo. | Para comparar el grupo elegido con el resto. |

# 23. Shiny server (7/7): directorio

**Qué decir:** «El directorio muestra los registros filtrados, 15 por página. Escribe el signo junto al valor y pone "sin dato" en vez de un cero engañoso. El botón "Ver" elige esa ubicación, abre el mapa, se acerca y abre su ficha. Y se puede descargar el CSV con lo filtrado.»

**El código explicado** (líneas 712 a 769):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `pagina <- reactiveVal(1)` y `observeEvent(filtrados(), pagina(1))` | Guarda la página y vuelve a la primera al filtrar. | Para no quedar en una página que ya no existe. |
| `slice(d, (p - 1) * por_pagina + 1:por_pagina)` | Toma las 15 filas de la página actual. | Mostrar 58 051 filas de una vez sería muy lento. |
| `valor <- if (is.na(x$signo_parametro)) "sin dato" else ...` | Escribe «< 0.001» o «sin dato». | Un 0 sin signo no es una medición. |
| `observeEvent(input$ver, {...})` | Elige la ubicación, cambia a la pestaña del mapa con `sendCustomMessage("ir_a", ...)`, se acerca y abre la ficha. | Conecta la tabla con el mapa. |
| `downloadHandler(..., content = function(archivo) filtrados() \|> select(-buscar, -medible) \|> readr::write_excel_csv(archivo))` | Genera el CSV filtrado. | Quita las columnas internas; `write_excel_csv` conserva las tildes en Excel. |
| `outputOptions(output, "seleccion", suspendWhenHidden = FALSE)` | Pide calcular siempre el aviso de selección. | Shiny no calcula lo oculto, y el aviso se puede activar desde otra pestaña. |

# 24. Mapa interactivo (1/3): capas

**Qué decir:** «La capa base es un fondo claro de Esri; también se puede ver satélite o relieve con ríos. Encima está el límite de Moquegua, todas las ubicaciones en gris como referencia y, sobre ellas, las ubicaciones filtradas en color. Los paneles fijan el orden: las filtradas quedan siempre encima de las grises.»

**El código explicado** (líneas 205 a 231):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `caja <- st_bbox(limite)` y `fitBounds(caja[["xmin"]], ...)` | Calcula el rectángulo del departamento y encuadra el mapa en él. | El mapa abre centrado en Moquegua. |
| `addProviderTiles("Esri.WorldGrayCanvas", group = "Claro")` ×3 | Agrega los fondos. | El gris claro hace resaltar los colores de los puntos. |
| `addMapPane("base", zIndex = 410)` … 420, 430 | Crea capas con orden fijo. | Filtradas sobre grises, y la elegida encima de todo. |
| `addPolygons(data = limite, fillOpacity = 0.08, ...)` | Dibuja el límite con un relleno casi transparente. | Muestra el departamento sin tapar el fondo. |
| `addCircleMarkers(data = sitios, radius = 2.5, fillColor = gris, ...)` | Todas las ubicaciones en gris pequeño. | Referencia: se ve dónde hay datos aunque el filtro los oculte. |
| `addLayersControl(...)` y `addScaleBar(imperial = FALSE)` | Control de capas y escala en metros. | Para cambiar el fondo y apagar capas. |

# 25. Mapa interactivo (2/3): color y tamaño

**Qué decir:** «El color de cada punto puede ser el porcentaje cuantificado o la mediana del parámetro de referencia. Para el porcentaje usamos cortes fijos; para la mediana, quintiles, porque las concentraciones varían miles de veces: así cada color reúne una cantidad parecida de ubicaciones. El tamaño es la cantidad de registros, con raíz cuadrada, porque el ojo compara el área del círculo y no su radio.»

**El código explicado** (`dibujar_sitios()`, líneas 256 a 306):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `cortes <- c(0, 25, 50, 75, 90, 100)` | Cortes fijos para el porcentaje. | Siempre el mismo significado. |
| `cortes <- unique(signif(quantile(valor, 0:5 / 5, na.rm = TRUE), 3))` | Quintiles de la mediana, redondeados a 3 cifras. | Reparte las ubicaciones en 5 grupos parecidos. |
| `clearGroup(capa_filtro) \|> removeControl("leyenda")` | Borra los puntos y la leyenda anteriores. | Para volver a dibujarlos con los datos nuevos. |
| `colorRampPalette(escala_agua)(length(cortes) - 1)` | Crea tantos tonos como intervalos. | A partir de la escala de claro a oscuro. |
| `findInterval(valor, cortes, all.inside = TRUE)` | Dice en qué intervalo cae cada valor. | `all.inside` incluye los extremos que quedan fuera al redondear. |
| `radius = pmin(4 + sqrt(s$registros) / 2.5, 13)` | Tamaño según la raíz de los registros, con un máximo de 13. | El área crece con los registros y ningún punto se vuelve gigante. |
| `addLegend(..., layerId = "leyenda")` | Agrega la leyenda con los rangos. | `layerId` permite borrarla y reemplazarla. |

# 26. Mapa interactivo (3/3): la ficha

**Qué decir:** «Al hacer clic en un punto se abre su ficha. Arriba están los datos originales del OEFA: distritos, coordenadas, fechas, registros y parámetros. Abajo, las variables que calculamos: latitud y longitud, periodo, porcentaje cuantificado, nivel de detección y mediana. Por ejemplo, ESP-AS-02, en Carumas, tiene 32 registros y 97 % cuantificado: nivel alto.»

**El código explicado** (líneas 233 a 254):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `fila <- function(nombre, valor)` | Arma una fila de tabla HTML. | Para no repetir el mismo HTML. |
| `corto <- if_else(nchar(s$codigos) > 60, paste0(substr(...), "…"), s$codigos)` | Acorta la lista de códigos a 60 caracteres. | Algunas ubicaciones tienen muchos códigos. |
| `gsub("[A-ZÑ ]+, [A-ZÑ ]+, ", "", s$ubigeo)` | Quita «REGIÓN, PROVINCIA, » y deja los distritos. | Una supervisión puede abarcar varios distritos. |
| `seguro()` = `htmltools::htmlEscape()` | Escapa símbolos como «<». | Para que un texto de los datos no se interprete como HTML. |
| `sprintf("%.5f / %.5f", latitud, longitud)` | Escribe las coordenadas con 5 decimales. | Precisión de un metro, aproximadamente. |

# 27. Gráficos (1/5): evolución en el tiempo

**Qué decir:** «El primer gráfico muestra cómo cambia la concentración del parámetro de referencia en el tiempo: la mediana por año, o por mes si se elige un año, con una franja del 50 % central. Usamos la mediana y no el promedio porque hay valores extremos, como un aluminio de 489 011 mg/L, que por sí solo levantaría todo el promedio de un año. Si hay una ubicación elegida, una línea punteada la compara con todas las filtradas.»

**El código explicado** (líneas 327 a 367):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `eje_log <- scale_y_log10(labels = cifra)` | Eje y en escala logarítmica, con números sin notación científica. | Las concentraciones van de 0,0001 a miles de mg/L. |
| `eje_tiempo <- scale_x_discrete(guide = guide_axis(check.overlap = TRUE))` | Omite etiquetas si no caben. | Para que los años no se encimen en pantallas angostas. |
| `con_tiempo(datos, por_mes)` | Crea la columna `t`: el año o el nombre del mes. | La misma función sirve para los dos casos. |
| `summarise(mediana = median(resultado), p25 = quantile(resultado, 0.25), p75 = quantile(resultado, 0.75))` | Mediana y cuartiles de cada año o mes. | La franja muestra dónde está la mitad central de los datos. |
| `geom_ribbon(aes(ymin = p25, ymax = p75), alpha = 0.18)` | Dibuja la franja. | `alpha` la hace transparente. |
| `if (!is.null(comparar) ...) geom_line(..., linetype = "dashed")` | Línea punteada con todas las filtradas. | Compara la ubicación elegida con el conjunto. |
| `if (nrow(s) > 1) geom_line(...)` | Solo une los puntos si hay más de uno. | Con un solo punto no hay línea que dibujar. |

# 28. Gráficos (2/5): registros por tipo de resultado

**Qué decir:** «El segundo gráfico muestra qué se midió y cuánto se pudo cuantificar. Sin un parámetro elegido compara los 10 parámetros con más registros; con uno elegido habría una sola barra, por eso pasa a mostrar sus registros por año o por mes. El color es el tipo de resultado: celeste lo cuantificado, ámbar lo que quedó bajo el límite.»

**El código explicado** (líneas 369 a 394):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `count(parametro, sort = TRUE) \|> slice_head(n = 10)` | Los 10 parámetros con más registros. | Mostrar 86 barras sería ilegible. |
| `factor(acortar(parametro), levels = rev(acortar(top$parametro)))` | Ordena las barras y acorta los nombres largos. | El más frecuente queda arriba. |
| `geom_bar(..., position = position_stack(reverse = TRUE))` | Barras apiladas por tipo de resultado. | `reverse` hace que el orden de los colores siga el de la leyenda. |
| `scale_fill_manual(values = colores_tipo)` | Colores del proyecto. | Los mismos del mapa y la tabla. |
| `scale_x_continuous(breaks = enteros, labels = miles)` | Marcas enteras con separador de miles. | No existen «2,5 registros». |

# 29. Gráficos (3/5): composición por grupo

**Qué decir:** «El tercero muestra cuántos registros tiene cada grupo analítico y su porcentaje. Los metales totales son el 88,3 %. Este gráfico no aplica el filtro de grupo: el grupo elegido se resalta y los demás quedan de referencia.»

**El código explicado** (líneas 396 a 409):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `count(datos, grupo_analitico) \|> mutate(pct = 100 * n / sum(n), activo = ...)` | Cuenta por grupo, calcula el porcentaje y marca el elegido. | `activo` decide el color de cada barra. |
| `reorder(stringr::str_wrap(grupo_analitico, 20), n)` | Ordena por cantidad y parte los nombres largos en dos líneas. | Se leen mejor. |
| `geom_text(aes(label = paste0(miles(n), " (", ..., " %)")), hjust = -0.08)` | Escribe la cantidad y el porcentaje al final de cada barra. | `hjust` lo pone justo después de la barra. |
| `scale_fill_manual(values = c("TRUE" = azul_2, "FALSE" = borde))` | Azul el elegido, gris claro los demás. | Resalta el grupo elegido. |
| `expand = expansion(mult = c(0, 0.8))` | Deja espacio a la derecha. | Para que entren los textos. |

# 30. Gráficos (4/5): distribución

**Qué decir:** «El cuarto muestra qué tan variables son los resultados, y el usuario elige verlo como cajas o como dispersión. En cajas, si un año tiene menos de 5 datos, se dibujan puntos, porque una caja no resume nada. En la dispersión, los triángulos marcan el límite del laboratorio: un "menor que" se dibuja a la altura de su límite y no en cero, porque cero significaría que no hay contaminante.»

**El código explicado** (líneas 411 a 438):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `add_count(t, name = "n_grupo")` | Cuenta los datos de cada año o mes. | Para separar los grupos con menos de 5. |
| `geom_boxplot(data = filter(d, n_grupo >= 5), ...)` y `geom_point(data = filter(d, n_grupo < 5), ...)` | Cajas para los grupos grandes y puntos para los pequeños. | Una caja con 2 datos engañaría. |
| `aes(fecha, resultado, colour = tipo_resultado, shape = tipo_resultado)` | Cada muestra en su fecha, con color y forma según su tipo. | Se distinguen aunque se impriman en blanco y negro. |
| `scale_shape_manual(values = c("Cuantificado" = 16, "Menor al límite" = 17, "Mayor al límite" = 15))` | Círculo, triángulo y cuadrado. | El triángulo señala que el valor es un límite. |
| `geom_point(size = 2, alpha = 0.6)` | Puntos semitransparentes. | Se ven los que se superponen. |

# 31. Gráficos (5/5): mapa de calor

**Qué decir:** «El último es un mapa de calor: qué se cuantifica y cuándo. Sin parámetro elegido muestra los 10 parámetros con más resultados válidos, año por año; con uno elegido cruza mes y año, para ver si hay épocas del año. Compara porcentajes y no concentraciones, porque cada parámetro tiene su propio rango.»

**El código explicado** (líneas 440 a 474):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `filter(datos, tipo_resultado != "Sin dato válido")` | Solo resultados válidos. | Los sin dato no dicen si se detectó o no. |
| `group_by(fila) \|> mutate(general = mean(tipo_resultado != "Menor al límite"))` | Porcentaje general de cada fila. | Para ordenar los parámetros del más al menos cuantificado. |
| `group_by(fila, general, anho) \|> summarise(pct = 100 * mean(...))` | Porcentaje de cada celda. | Es el número que se pinta. |
| `geom_tile(colour = "white", linewidth = 0.8)` | Dibuja las celdas con borde blanco. | Separa las celdas. |
| `geom_text(aes(label = round(pct), colour = pct > 55))` | Escribe el porcentaje; blanco en celdas oscuras. | Para que se lea en cualquier fondo. |
| `scale_fill_gradientn(colours = escala_agua, limits = c(0, 100))` | Escala de claro a oscuro de 0 a 100 %. | Mismo significado en todos los gráficos. |

# 32. Interfaz

**Qué decir:** «Así se ve la página: una portada con la pregunta y la silueta, los indicadores, y cuatro pestañas (Resumen, Mapa, Estadísticas y Directorio) con la misma barra de filtros. Usamos la fuente Plus Jakarta Sans, tarjetas redondeadas y olas en la portada. Las pestañas se cambian con nuestro archivo `atlas.js`, que además guarda la pestaña en la dirección para que funcione el botón Atrás.»

**El código explicado** (`www/atlas.js`):

| Código | Qué hace | Por qué y para qué |
|---|---|---|
| `function mostrar(id)` | Muestra una pestaña y oculta las demás. | Las pestañas son secciones de la misma página. |
| `window.dispatchEvent(new Event("resize"))` | Avisa que cambió el tamaño. | El mapa ajusta su tamaño al aparecer. |
| `history.pushState(null, "", "#" + id)` | Guarda la pestaña en la dirección. | Para que funcione el botón Atrás del navegador. |
| `Shiny.addCustomMessageHandler("ir_a", abrir)` | Permite que el servidor abra una pestaña. | «Ver» en el directorio abre el mapa. |

# 33. Resultados: qué muestra el atlas

**Qué decir:** «Con el atlas respondemos nuestra pregunta.
**Dónde:** hay 1330 ubicaciones; la mayoría de registros son de Mariscal Nieto, 51 899 de 58 051, y la mediana es de 37 registros por ubicación.
**Cuándo:** los monitoreos cambian mucho entre años: 50 registros en 2014 y 10 681 en 2024.
**Qué:** se evaluaron 86 parámetros, y los metales totales son el 88,3 % de los registros.
**Cuánto se cuantifica:** el 62,8 % de los resultados válidos. El manganeso se cuantifica en el 98 % de los casos, el arsénico en el 76 % y el plomo en el 52 %; en cambio, los BTEX y los hidrocarburos aromáticos casi nunca, menos del 7 %. Por ubicación, 400 tienen nivel de detección alto, 635 medio y 295 bajo.»

# 34. Limitaciones

**Qué decir:** «El atlas tiene límites. Es descriptivo: que un resultado se cuantifique no significa que el agua incumpla los Estándares de Calidad Ambiental. El código de punto no identifica un lugar, por eso trabajamos con coordenadas. La base tiene unidades mal digitadas y registros sin signo ni unidad. Y la cantidad de monitoreos cambia mucho entre años, así que comparar años exige cuidado. De la app: las concentraciones solo se comparan dentro de un parámetro, grupo y unidad; los archivos procesados se guardan solo la primera vez; y los fondos del mapa necesitan internet.»

# 35. Demostración y cierre

**Qué decir (antes del video):** «Para terminar, una demostración de la app funcionando.» Comenten los pasos mientras corre: resumen, mapa con sus dos colores, clic en un punto y su ficha, gráficos de esa ubicación, parámetro Arsénico con cajas y dispersión, y directorio.

**Cierre:** «Así, una base de 58 085 resultados de laboratorio se convirtió en un atlas que muestra dónde, cuándo y qué se monitoreó en el agua superficial de Moquegua. Muchas gracias; quedamos atentos a sus preguntas.»

**Si la demo es en vivo:** abrir `app.R` en RStudio desde la carpeta `atlas_shiny` y presionar Run App.

# Preguntas probables y cómo responder

1. **¿Por qué la unidad del mapa es la coordenada y no el código?** Porque un mismo código, como ESP-AS-1, se usó en 60 coordenadas, algunas a más de 100 km. Con el código, registros de lugares distintos se dibujarían en un solo punto.
2. **¿Por qué la mediana y no el promedio?** Porque hay valores extremos, como un aluminio de 489 011 mg/L, que levantarían todo el promedio.
3. **¿Por qué escala logarítmica?** Las concentraciones van de 0,0001 a miles de mg/L; en escala normal los extremos aplastarían a los demás.
4. **¿Qué significa «Menor al límite»?** Que el laboratorio no pudo medirlo: el número es su límite de detección, no una concentración.
5. **¿Por qué no promedian concentraciones entre lugares?** Porque cada parámetro tiene su unidad y su rango. Para comparar lugares usamos el porcentaje cuantificado.
6. **¿Qué es el parámetro de referencia?** El parámetro, grupo y unidad con más valores medidos entre lo filtrado; evita mezclar concentraciones distintas y descarta unidades mal digitadas.
7. **¿Por qué no cambiaron los resultados negativos o los ceros?** Para no perder la trazabilidad: se conservan y se marcan como «Sin dato válido».
8. **¿Diferencia entre `reactive()` y `reactiveVal()`?** `reactive()` calcula un valor a partir de otros y se actualiza solo; `reactiveVal()` guarda un valor que nosotros cambiamos, como `elegida("U15")`.
9. **¿Diferencia entre `observe()` y `observeEvent()`?** `observeEvent()` reacciona a un evento concreto, como el botón Limpiar; `observe()` se repite cada vez que cambia cualquier valor que usa, como el aro de la elegida.
10. **¿Para qué sirve `isolate()`?** Para leer un valor sin depender de él. En `actualizar()` evita que la lista se vuelva a actualizar en bucle.
11. **¿Qué hace `bindCache()`?** Guarda cada gráfico ya dibujado según el estado de los filtros; al volver a ese estado, no se recalcula.
12. **¿Por qué no usaron `req()`?** Usamos `validate(need())`, que también detiene el gráfico y además muestra un mensaje.
13. **¿Por qué transforman de EPSG 32719 a 4326?** La base viene en UTM 19 Sur, en metros, y leaflet trabaja con longitud y latitud.
14. **¿Por qué el tamaño usa raíz cuadrada?** Porque el ojo compara el área del círculo; con la raíz, el área crece en proporción a los registros.
15. **¿Un resultado cuantificado significa contaminación?** No. El atlas es descriptivo; para eso habría que comparar con los ECA.

# Qué recortar si falta tiempo

- **Versión de 12 minutos:**
  - En las diapositivas de código (6 a 31), digan solo el «Qué decir» y señalen el nombre de la función en la captura.
  - Digan en una frase las diapositivas 6, 15, 16, 17, 23 y 32.
  - Muestren solo la mitad del video.
- **Si hay que saltar diapositivas:** 32, 16, 23, 24 y 26. No salten 3, 4, 7, 9, 12, 19, 27 a 31 ni 33: son las que responden la pregunta y lo que pide el curso.
