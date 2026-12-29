---
title: "Guía de exposición – Atlas de Comisarías Básicas del Perú"
subtitle: "Trabajo final de Lenguaje de programación · versión del deck de 27 diapositivas"
---

# Cómo usar esta guía

- Cada diapositiva tiene **qué decir** (texto para decir en voz alta, con tus palabras) y, a veces, **qué señalar** en la pantalla.
- Duración estimada: **unos 18 minutos** con el video. Si tienen menos tiempo, ver «Qué recortar» al final.
- Todo sale de su código (`app.R`, `plantilla_shiny.html`, `atlas.css`, `atlas.js`, `Código.gs`) y de lo que muestra la app al correrla.
- Antes de exponer, revisen los tres detalles del apartado «Revisar antes de exponer».

# Revisar antes de exponer

1. **Diapositiva 8, pie de página:** dice «Atlas de del Perú» (falta «Comisarías»).
2. **Diapositiva 4, su tabla:** dice «Formato original: Excel (.xlsx)», pero en la captura de la Plataforma Nacional de Datos Abiertos el recurso aparece como **CSV**. Confirmen cuál descargaron; si fue CSV, cambien esa fila.
3. **Diapositiva 4, frase de arriba:** «en la limpieza cambian 4». En el código cambian de tipo **3** columnas (RURAL, SECTORIAL y ZONAL pasan a `logical`). GPS sigue siendo texto y de ella **salen** dos columnas nuevas (`lat` y `long`, `numeric`). Al exponer, díganlo así (está en el guion).

# Guion por diapositiva

## 1. Portada (≈ 30 s)

**Qué decir:** «Buenos días. Somos Yassmyn Cansaya y María Isabel Choque, y les presentamos nuestro trabajo final de Lenguaje de programación: el **Atlas de Comisarías Básicas del Perú**. Es una aplicación hecha en R con Shiny que ubica en un mapa las 1317 comisarías básicas del país, calcula sus coordenadas UTM y mide qué tan aislada está cada una. A la derecha ven la portada de la app.»

## 2. Índice (≈ 20 s)

**Qué decir:** «La presentación tiene cuatro partes. Primero, el problema y los datos. Luego, el flujo de datos: cómo cargamos, revisamos, limpiamos y transformamos la tabla, y qué variables nuevas creamos. Después, la estructura de la app en Shiny: interfaz, servidor, mapa y gráficos. Y al final, los resultados, las limitaciones y una demostración.»

## 3. El problema (≈ 50 s)

**Qué decir:** «En el Perú, las comisarías tienen una distribución desigual: hay zonas con muchas y otras con muy pocas. Pero la relación de comisarías es solo una tabla, y en una tabla no se ve dónde queda lejos la ayuda de otra comisaría.

Por eso trabajamos con la idea de **aislamiento**: cuánto hay que ir hasta la comisaría más cercana. Nos hicimos tres preguntas, y cada una la responde un gráfico de la app:
¿cuántas hay de cada tipo y qué parte está aislada?, ¿la distancia depende del tipo y del ámbito?, y ¿las que tienen lejos a la más cercana tienen también pocas alrededor?

Nuestro objetivo fue ubicar las 1317 comisarías sobre imagen satelital, con su tipo, región policial y coordenadas UTM, y medir a qué distancia está la más cercana.»

**Qué señalar:** la imagen de Loreto: «cada anillo celeste es una comisaría cuya vecina más cercana está a más de 20 km».

## 4. Dataset (≈ 1 min)

**Qué decir:** «Usamos la **Relación de comisarías básicas** del Ministerio del Interior, publicada en la Plataforma Nacional de Datos Abiertos, que ven abajo a la derecha. Tiene 1318 comisarías de todo el Perú, con datos de 2019, y trabajamos con el archivo CSV.

En la tabla de la izquierda están las 14 columnas: los códigos INEI y CPNP; departamento, provincia y distrito; la columna GPS con las coordenadas; la macro región, región y división policial; el nombre de la comisaría; el tipo, de A, la categoría mayor, a E, la menor; y si es rural, sectorial o zonal.

Un detalle importante: **leímos todas las columnas como texto**, `character`. Así no se pierde el cero inicial del código INEI, por ejemplo 0957, y R no adivina los tipos. Después de limpiar, RURAL, SECTORIAL y ZONAL pasan a `logical`, porque la X significa sí; y de la columna GPS sacamos `lat` y `long` como números.»

## 5. Flujo de datos (≈ 1 min 15 s)

**Qué decir (una etapa por flecha):**

- **Carga:** «Usamos `read_csv` con `skip = 2`, porque las dos primeras filas del archivo son un título y una línea vacía. Antes, la app comprueba que estén todos sus archivos y busca el CSV por el número 1318.»
- **Inspección:** «Revisamos la tabla con `glimpse`, contamos los vacíos por columna y las filas repetidas: hubo 12, y eran las filas vacías del final. Con `count` vimos que el tipo va de A a E y que RURAL solo tiene una X o está vacío.»
- **Validación:** «Nos quedamos con las 14 columnas útiles y les quitamos tildes y asteriscos. Quitamos 13 filas sin nombre. En RURAL, SECTORIAL y ZONAL, un vacío no es un dato faltante: significa *no*, por eso lo pasamos a FALSE. Y quitamos la CPNP Quichuas, código 3204, porque su coordenada cae a unos 630 km de su provincia: saldría en un lugar falso del mapa.
  La columna GPS venía en dos formatos. Nuestra función `leer_gps` cuenta los números: si hay 2, son grados decimales; si hay 6, son grados, minutos y segundos. El signo negativo se pone al final, porque todo el Perú está al sur y al oeste. Al final, cero filas quedaron sin ubicar.»
- **Derivación:** «Calculamos la zona UTM con `floor((long + 180) / 6) + 1`, que da 17, 18 o 19, y el código EPSG es 32700 más la zona. Como cada zona tiene su propia proyección, separamos los puntos por zona y proyectamos cada grupo con `st_transform` para obtener el Este y el Norte en metros.»
- **Visualización:** «Con eso armamos el mapa con leaflet y los gráficos con ggplot2 dentro de Shiny. La app guarda además `comisarias_utm.csv` y `mapa_comisarias.html`. Quedaron 1317 comisarías.»

## 6. Nuevas variables (1/2) (≈ 50 s)

**Qué decir:** «Creamos cuatro variables nuevas.

La primera es **ámbito**: con `if_else` pasamos el TRUE o FALSE de RURAL a las palabras Rural y Urbana, para poder filtrar y comparar. Es de tipo `character`: hay 876 rurales y 441 urbanas.

La segunda es **dist_cercana_km**: la distancia en línea recta a la comisaría más próxima. `st_nearest_feature` encuentra cuál es la más cercana sin contarse a sí misma, y `st_distance` mide la distancia en metros, que pasamos a kilómetros. Es `numeric`. La mediana es 7,44 km y la máxima, 237,27 km, en la CPNP Torres Causana, en Loreto.»

**Qué señalar:** a la derecha, la franja de la app: «la más cercana está a 2,19 km», para la CPNP Ilo.

## 7. Nuevas variables (2/2) (≈ 50 s)

**Qué decir:** «La tercera es **aislamiento**: con `cut` agrupamos la distancia en tres niveles: bajo, hasta 5 km; medio, de 5 a 20 km; y alto, más de 20 km. Es un `factor`, y nos permite contar, filtrar y comparar. Hay 489 con aislamiento bajo, 658 medio y 170 alto.

La cuarta es **cerca_50km**: cuántas otras comisarías hay a menos de 50 km. Se resta 1 porque cada comisaría también se cuenta a sí misma. La distancia dice si el apoyo está cerca; esta variable dice si ese apoyo es una sola comisaría o son muchas. Hay 20 comisarías sin ninguna otra a menos de 50 km.»

**Qué señalar:** el gráfico de Moquegua: los niveles de aislamiento por tipo.

## 8. Shiny UI (1/3): htmlTemplate() (≈ 45 s)

**Qué decir:** «Pasamos a Shiny. Nuestra interfaz no está hecha con `fluidPage`: la página está escrita en HTML, en `plantilla_shiny.html`, y `htmlTemplate()` reemplaza cada doble llave por un elemento de Shiny. Desde `app.R` le pasamos seis valores: los departamentos para el selector, los tipos A a E, los colores, el total y los indicadores. Los indicadores se calculan con los datos para que siempre coincidan: 1317 comisarías, 25 departamentos, 67 % rurales y 27 regiones policiales, como se ve abajo a la derecha.»

## 9. Shiny UI (2/3): inputs y outputs (≈ 50 s)

**Qué decir:** «El usuario tiene cinco inputs en el panel: el departamento con `selectInput`, el buscador con `textInput`, el tipo con `checkboxGroupInput`, el ámbito con `radioButtons` y el botón Limpiar. Además hay ocho entradas por clic: en el mapa, en el gráfico, en un departamento, en Ver, en los encabezados de la tabla, en las páginas y en los botones para quitar filtros o la selección.

Los mapas se muestran con `leafletOutput`. Usamos como proveedor Esri World Imagery, que es el satelital por defecto, y también OpenStreetMap, CARTO y la capa de nombres y límites de Esri. Los tres gráficos se muestran con `plotOutput`; el de dispersión acepta clics.»

## 10. Shiny UI (3/3): CSS propio (≈ 30 s)

**Qué decir:** «El diseño está en nuestro archivo `atlas.css`: azul marino, rojo y dorado para la página; las fuentes Rajdhani para títulos y Nunito Sans para el texto. Los colores de los datos, los naranjas de los tipos y el celeste del aislamiento, se definen una sola vez en `app.R` y pasan al CSS por la plantilla. Así un color significa siempre lo mismo en el mapa, en los gráficos y en la página.»

## 11. Shiny server (1/6): organización (≈ 40 s)

**Qué decir:** «El servidor está dividido en siete secciones, como ven en la tabla: filtros, selección, datos de los gráficos, mapas, gráficos, tarjetas y directorio. Antes del server definimos dos funciones de ayuda: `simplificar()`, que quita tildes y mayúsculas para que «cañete» y «CANETE» se encuentren igual, y `boton()`, que crea un botón que al pulsarlo le avisa un valor a Shiny.»

## 12. Shiny server (2/6): filtros (≈ 50 s)

**Qué decir:** «De los filtros salen los datos de todo: del mapa, de los gráficos y del directorio. `buscado()` lee el buscador y, con `debounce`, espera 300 milisegundos a que se deje de escribir. `sin_dep()` aplica el tipo, el ámbito y la búsqueda, pero no el departamento, porque el gráfico de departamentos tiene que mostrar siempre los 25. `filtradas()` agrega el departamento. `quitar_filtro()` limpia uno o todos los filtros.»

**Qué señalar:** abajo, las sugerencias al escribir «ilo».

## 13. Shiny server (3/6): selección (≈ 45 s)

**Qué decir:** «`codigo()` es un `reactiveVal` que guarda la comisaría elegida. Se puede elegir de cuatro formas: con un clic en el mapa, en el buscador, en el directorio o en un punto del gráfico de dispersión. `ver_en_mapa()` la elige, abre la pestaña del mapa, se acerca con zoom 13 y abre su ficha. Si un filtro oculta la comisaría elegida, la selección se borra.»

**Qué señalar:** la franja de abajo, que aparece al elegir una comisaría.

## 14. Shiny server (4/6): datos de gráficos y mapas (≈ 45 s)

**Qué decir:** «`para_graficos()` entrega los datos filtrados y, si hay una comisaría elegida, solo los de su departamento, para compararla con su entorno. Los mapas se dibujan una sola vez con `renderLeaflet`; cuando cambia un filtro, `leafletProxy` borra y vuelve a poner solo los puntos y acerca el mapa a lo que quedó, sin redibujar todo. Con `observe()` ponemos el aro rojo sobre la comisaría elegida.»

## 15. Shiny server (5/6): gráficos y tarjetas (≈ 40 s)

**Qué decir:** «Cada gráfico se dibuja con `renderPlot`. Antes, `hay_datos()` usa `validate(need())`: si los filtros no dejan ninguna comisaría, en lugar de un error el gráfico muestra un mensaje. Por eso no usamos `req()`: `validate` hace lo mismo y además le avisa al usuario. Las tarjetas las vemos en la parte de gráficos.»

## 16. Shiny server (6/6): directorio (≈ 35 s)

**Qué decir:** «El directorio es una tabla con orden y páginas. `orden()` y `pagina()` son `reactiveVal`: un clic en un encabezado ordena y otro invierte el orden; se muestran 15 filas por página. Con `downloadHandler` se descarga el CSV con las comisarías filtradas. Y `outputOptions` le pide a Shiny que calcule los elementos que están ocultos.»

## 17. Mapa interactivo: capas y marcadores (≈ 40 s)

**Qué decir:** «La capa base es la imagen satelital de Esri; en el control de capas se puede cambiar a calles o a un fondo claro, y prender los nombres y límites. Cada comisaría es un círculo: el color y el tamaño crecen con la categoría, de A a E, para que la jerarquía se entienda sin leer la leyenda. Las aisladas tienen un anillo celeste que no tapa el color de su tipo y se puede apagar. La elegida lleva un aro rojo.»

## 18. Mapa interactivo: la ficha (≈ 35 s)

**Qué decir:** «Al hacer clic en un punto se abre su ficha. Arriba están los datos que ya venían en el dataset y abajo lo que calculamos nosotras: la distancia a la más cercana, el aislamiento, cuántas hay a menos de 50 km y las coordenadas UTM. Por ejemplo, la CPNP Ilo: la más cercana está a 2,19 km, tiene aislamiento bajo y está en la zona 19 Sur.»

## 19. Gráficos (1/4): barras (≈ 40 s)

**Qué decir:** «El primer gráfico responde la primera pregunta: ¿cuántas hay de cada tipo y qué parte está aislada? Son barras apiladas con `geom_bar`: cada barra es un tipo, coloreada por nivel de aislamiento, y encima va el porcentaje con aislamiento alto. El nivel alto va pegado a la base para comparar su altura entre tipos. Reacciona a todos los filtros por medio de `para_graficos()`.»

**Qué señalar:** E 16 %, D 15 % y A 7 %: las comisarías de menor categoría son las más aisladas.

## 20. Gráficos (2/4): diagrama de cajas (≈ 40 s)

**Qué decir:** «El segundo responde: ¿la distancia depende del tipo y del ámbito? Es un diagrama de cajas, con un panel para rural y otro para urbana. La línea celeste marca los 20 km. Usamos escala logarítmica porque la distancia va de 0,15 a 237 km: en escala normal casi todo quedaría aplastado abajo. Si un grupo tiene menos de 5 comisarías se dibujan puntos, porque una caja no resume nada. La elegida aparece con aro rojo.»

**Qué señalar:** las cajas rurales están más arriba: la mediana rural es 9,32 km y la urbana 2,29 km.

## 21. Gráficos (3/4): dispersión (≈ 40 s)

**Qué decir:** «El tercero responde: ¿las que tienen lejos a la más cercana tienen también pocas alrededor? En el eje x va cuántas hay a menos de 50 km y en el eje y la distancia a la más cercana. Arriba a la izquierda está el caso más crítico: lejos y con pocas. Al hacer clic en un punto, `nearPoints()` encuentra esa comisaría y la app la abre en el mapa.»

## 22. Gráficos (4/4): tarjetas en HTML (≈ 30 s)

**Qué decir:** «Las tarjetas no son ggplot: son barras hechas con HTML por nuestra función `fila_barra()`. Muestran las comisarías por departamento, por tipo, rurales y urbanas, y por zona UTM. La de departamentos muestra siempre los 25, y al hacer clic en uno se filtra todo; un segundo clic quita el filtro.»

## 23. Interfaz (≈ 30 s)

**Qué decir:** «Así se ve la interfaz: una portada con el mapa, la sección Sobre los datos y las pestañas Mapa, Estadísticas y Directorio, todas con la misma barra de filtros. La paleta y las fuentes son las que vimos en el CSS, y la página se adapta a pantallas pequeñas.»

## 24. Versión web en Google Apps Script (≈ 40 s)

**Qué decir:** «Además hicimos una versión web con Google Apps Script. Los datos están en una hoja de Google Sheets; `Código.gs` los lee con `getDatosComisarias()`, busca cada columna por su encabezado y calcula las coordenadas UTM con `latLonToUTM()`. `doGet()` sirve la página, que dibuja el mapa con Leaflet y los gráficos con Chart.js. La ventaja es que se pueden actualizar las comisarías desde la hoja, sin tocar el código, y se abre con un enlace.»

## 25. Resultados (≈ 1 min)

**Qué decir:** «Con la app respondemos nuestras tres preguntas.
Uno: hay 359 comisarías tipo D, 307 E, 283 B, 202 C y 166 A, y las de menor categoría son las más aisladas: 16 % en el tipo E y 7 % en el A.
Dos: la distancia depende sobre todo del ámbito: la mediana rural es 9,32 km y la urbana 2,29 km, y 138 de las 170 comisarías aisladas son rurales.
Tres: 20 comisarías no tienen ninguna otra a menos de 50 km; la más lejana es la CPNP Torres Causana, en Loreto, a 237,27 km.
Y un ejemplo de uso: si filtramos Moquegua, hay 18 comisarías y 2 con aislamiento alto, Ichuña y Puquina; las 4 de Ilo tienen aislamiento bajo o medio.»

## 26. Limitaciones (≈ 40 s)

**Qué decir:** «La app tiene límites. De los datos: la relación es de 2019 y solo incluye comisarías básicas; la distancia es en línea recta, no por carretera; en Lima y Callao la relación no marca ninguna comisaría como rural; y excluimos la CPNP Quichuas por su coordenada. De la app: se abre con Run App desde su carpeta; los fondos del mapa necesitan internet; el aislamiento se mide con todo el país aunque haya filtros; y los archivos de salida se guardan solo la primera vez, así que si cambian los datos hay que borrarlos.»

## 27. Demostración y cierre (≈ 1 min 30 s)

**Qué decir (antes del video):** «Para terminar, una demostración de la app funcionando.»
Mientras corre el video, comenten los pasos de la derecha: portada, buscar Ilo y abrir su ficha, ver sus gráficos, filtrar Loreto, dejar solo el tipo E con los anillos de aislamiento, y ordenar el directorio.
**Cierre:** «Así, una tabla de 1318 filas se convirtió en un atlas interactivo que permite ver dónde están las comisarías más aisladas del país. Muchas gracias; quedamos atentas a sus preguntas.»

**Si la demo es en vivo:** abrir `app.R` en RStudio desde la carpeta `atlas_shiny` (con el CSV) y presionar Run App.

# Preguntas probables y cómo responder

1. **¿Por qué leyeron todo como texto?**
   Para no perder los ceros iniciales del código INEI (0957) y para que R no adivine los tipos. Después convertimos solo lo necesario.
2. **¿Cómo convierten grados, minutos y segundos a decimal?**
   `leer_gps` extrae los números. Si hay 6, suma grados + minutos/60 + segundos/3600 para la latitud y para la longitud. Si hay 2, ya son decimales. El signo negativo se pone al final.
3. **¿Por qué separan los puntos por zona antes de calcular Este y Norte?**
   Cada zona UTM tiene su propia proyección (EPSG 32717, 32718 y 32719). Por eso se proyecta cada grupo con su zona y luego se vuelven a unir.
4. **¿Por qué 20 km como aislamiento alto?**
   Es el criterio que definimos para el proyecto: bajo hasta 5 km, medio de 5 a 20 km y alto más de 20 km. Sirve para agrupar y comparar; no es una norma oficial.
5. **¿Por qué restan 1 en `cerca_50km`?**
   Porque `st_is_within_distance` incluye a la propia comisaría en el conteo.
6. **¿La distancia es real?**
   Es en línea recta. En zonas como la Amazonía el camino real puede ser mucho más largo; lo pusimos como limitación.
7. **¿Por qué no usaron `req()`?**
   Usamos `validate(need())`, que también detiene el gráfico si no hay datos y además muestra un mensaje al usuario.
8. **¿Para qué sirve `leafletProxy`?**
   Para cambiar solo los puntos del mapa cuando se filtra, sin volver a dibujar el mapa completo. Es más rápido y no se pierde la vista.
9. **¿Qué es `debounce`?**
   Hace que el buscador espere 300 ms a que el usuario deje de escribir antes de filtrar, para no recalcular con cada letra.
10. **¿Por qué `htmlTemplate()` y no `fluidPage()`?**
    Porque así la página se diseña en HTML y CSS propios, y Shiny solo inserta los inputs y outputs donde están las `{{ }}`.
11. **¿Por qué quitaron la CPNP Quichuas?**
    Su coordenada cae a unos 630 km de su provincia (Tayacaja, Huancavelica). Saldría en un lugar falso del mapa.
12. **¿Qué pasa si se actualizan los datos?**
    La app guarda `comisarias_utm.csv` y `mapa_comisarias.html` solo la primera vez: hay que borrarlos para que se vuelvan a generar. La versión de Apps Script lee la hoja en vivo.

# Qué recortar si falta tiempo

- **Versión de 10 minutos:** digan en una sola frase las diapositivas 10 (CSS), 11 (organización), 16 (directorio), 22 (tarjetas), 23 (interfaz) y 24 (Apps Script). Pongan solo la mitad del video y comenten los pasos 1 a 3.
- **Si hay que saltar diapositivas:** 23 (ya se vio en la 10 y en el video), 10 y 24. No salten 4, 5, 6, 7, 19 a 21 ni 25: son las que responden las preguntas del curso.
- En las diapositivas de código (8 a 16) no lean el código línea por línea: digan qué hace la función y señalen su nombre en la captura.
