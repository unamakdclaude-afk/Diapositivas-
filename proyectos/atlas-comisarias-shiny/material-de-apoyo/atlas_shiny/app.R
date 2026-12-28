# TRABAJO FINAL: Lenguaje de programación
# Integrantes: Yassmyn Cansaya Martinez y María Isabel Choque Huisa


# 1. PAQUETES

library(sf)
library(leaflet)
library(dplyr)
library(readr)
library(htmlwidgets)
library(ggplot2)
library(shiny)


# 2. CARGA

# Shiny usa como carpeta de trabajo la del propio app.R, por eso ya no hace falta
# setwd(). El CSV se busca por "1318" para no depender de tildes ni del "(1)".
# Antes de empezar se comprueba que estén todos los archivos de la app
necesarios <- c("plantilla_shiny.html", "www/atlas.css", "www/atlas.js")
faltan <- necesarios[!file.exists(necesarios)]
if (length(faltan) > 0) {
  stop("En la carpeta ", getwd(), " falta: ", paste(faltan, collapse = ", "),
       ". Abre app.R desde la carpeta atlas_shiny y presiona Run App.")
}

archivo <- list.files(pattern = "1318.*\\.csv$")[1]
if (is.na(archivo)) stop("Copia el CSV de comisarías en la misma carpeta que app.R")

# Las dos primeras filas son un título y una línea vacía, no datos: se saltan
# para que la tercera sea el encabezado. Todo se lee como texto para no perder
# los ceros de CODIGO INEI ni dejar que R adivine tipos.
original <- read_csv(archivo,
                     skip = 2, na = c("", "NA", "NULL"),
                     col_types = cols(.default = col_character()))


# 3. INSPECCIÓN

# Antes de limpiar se revisa qué hay, porque de esto dependen las reglas
glimpse(original)
summarise(original, across(everything(), ~ sum(is.na(.x))))   # vacíos por columna
nrow(original) - nrow(distinct(original))                     # filas repetidas
count(original, `TIPO*`)                                      # categorías de tipo
count(original, `RURAL*`)                                     # cómo se marca "sí"


# 4. LIMPIEZA

# - Las tres columnas finales están vacías: se eligen solo las 14 útiles y se
#   renombran sin tildes ni asteriscos para escribirlas sin comillas.
# - Las filas sin nombre de comisaría son líneas vacías del final del archivo.
# - En RURAL, SECTORIAL y ZONAL una "X" significa sí y el vacío significa no,
#   por eso un NA aquí no es un dato faltante.
# - La CPNP Quichuas (código 3204, Huancavelica) se quita porque su coordenada
#   cae a unos 630 km de su provincia: saldría en un lugar falso del mapa.
limpio <- original |>
  select(cod_inei = 1, cod_cpnp = 2, dep = 3, prov = 4, dist = 5, gps = 6,
         macregpol = 7, regpol = 8, divpol = 9, comisaria = 10, tipo = 11,
         rural = 12, sectorial = 13, zonal = 14) |>
  filter(!is.na(comisaria), cod_cpnp != "3204") |>
  mutate(across(c(rural, sectorial, zonal), ~ coalesce(.x == "X", FALSE)))


# 5. TRANSFORMACIÓN

# 5.1 Coordenadas
# La columna GPS mezcla dos formatos. En ambos, primero va la latitud:
#   decimal: 2 números (latitud, longitud)
#   grados-minutos-segundos: 6 números (3 de latitud y 3 de longitud)
# Por eso basta contar los números. El signo se asigna al final, porque todo
# el Perú está al sur y al oeste (latitud y longitud negativas).
leer_gps <- function(texto) {
  n <- as.numeric(regmatches(texto, gregexpr("\\d+(\\.\\d+)?", texto))[[1]])
  if (length(n) == 2) return(-n)
  if (length(n) == 6) {
    return(-c(sum(n[1:3] / c(1, 60, 3600)), sum(n[4:6] / c(1, 60, 3600))))
  }
  c(NA_real_, NA_real_)    # formato desconocido: queda marcado para revisar
}

coords <- vapply(limpio$gps, leer_gps, numeric(2), USE.NAMES = FALSE)
limpio <- mutate(limpio, lat = coords[1, ], long = coords[2, ])

# Control: estas filas no se pueden ubicar (debe haber 0)
filter(limpio, is.na(lat) | is.na(long))

# 5.2 Zona UTM
# El mundo se divide en franjas de 6 grados numeradas desde -180, de ahí la
# fórmula. En el hemisferio sur el código EPSG es 32700 + zona.
puntos <- limpio |>
  filter(!is.na(lat), !is.na(long)) |>
  mutate(zona_utm = floor((long + 180) / 6) + 1,
         epsg_utm = 32700 + zona_utm,
         zona_txt = paste0(zona_utm, "S")) |>
  st_as_sf(coords = c("long", "lat"), crs = 4326, remove = FALSE)

# 5.3 Este y Norte
# Cada zona tiene su propia proyección: se separan los puntos por zona, se
# proyecta cada grupo y se vuelven a unir. La geometría unida sigue en WGS84,
# que es lo que necesita leaflet.
comisarias_utm <- puntos |>
  group_split(epsg_utm) |>
  lapply(function(d) {
    xy <- st_coordinates(st_transform(d, d$epsg_utm[1]))
    mutate(d, utm_este = round(xy[, 1], 1), utm_norte = round(xy[, 2], 1))
  }) |>
  bind_rows()

# 5.4 Cuatro variables nuevas
# - ambito: Rural o Urbana. Permite comparar los dos entornos.
# - dist_cercana_km: distancia en línea recta a la comisaría más próxima. Mide
#   qué tan lejos está el apoyo de otra comisaría.
# - aislamiento: agrupa esa distancia en Bajo (hasta 5 km), Medio (5 a 20 km) y
#   Alto (más de 20 km), para poder contar, filtrar y comparar.
# - cerca_50km: cuántas otras comisarías hay a menos de 50 km. La distancia dice si
#   el apoyo está cerca; esta variable dice si ese apoyo es una sola o son muchas.
# st_nearest_feature indica cuál es la más cercana sin contarse a sí misma.
cercana <- st_nearest_feature(comisarias_utm)
comisarias_utm <- comisarias_utm |>
  mutate(
    ambito = if_else(rural, "Rural", "Urbana"),
    dist_cercana_km = round(as.numeric(
      st_distance(geometry, geometry[cercana], by_element = TRUE)) / 1000, 2),
    aislamiento = cut(dist_cercana_km, breaks = c(0, 5, 20, Inf),
                      labels = c("Bajo", "Medio", "Alto"), include.lowest = TRUE),
    # Se resta 1 porque cada comisaría también se cuenta a sí misma
    cerca_50km = lengths(st_is_within_distance(geometry, geometry, dist = 50000)) - 1
  )

# 5.5 Resúmenes
tabla <- st_drop_geometry(comisarias_utm)
count(tabla, dep, sort = TRUE)
count(tabla, tipo)
count(tabla, ambito)
count(tabla, zona_txt)
count(tabla, ambito, aislamiento)


# 6. MAPA

# Paleta única del proyecto. La usan el mapa, los gráficos y también el CSS, así un
# color significa siempre lo mismo:
#   naranjas = tipo de comisaría (A la más clara, E la más oscura)
#   celeste  = aislamiento alto, lo que buscamos con la pregunta
#   rojo     = la comisaría elegida
#   azules   = cantidades y texto; son los azules de la página
colores <- c(tinta = "#151a24", suave = "#5a6272", linea = "#e3e6ec",
             azul = "#1e2a78", azul_claro = "#9aa6c8",
             bajo = "#d3d9e8", medio = "#8d98bd",
             celeste = "#00b1d2", elegida = "#c8202f", borde = "#0b1220")
colores_tipo <- c(A = "#fee3cc", B = "#fcb886", C = "#f68a48",
                  D = "#e2621f", E = "#b74a12")
colores_aislamiento <- c(Bajo = colores[["bajo"]], Medio = colores[["medio"]],
                         Alto = colores[["celeste"]])

# El tipo va de A (mayor) a E (menor): el tamaño y la intensidad del color
# siguen ese orden para que la jerarquía se entienda sin leer la leyenda.
pal <- colorFactor(unname(colores_tipo), levels = names(colores_tipo))
radios <- c(A = 9, B = 7.5, C = 6.5, D = 5.5, E = 4.5)

# Pasa "SAN JUAN DE LURIGANCHO" a "San Juan de Lurigancho" para leerlo mejor
nombre <- function(x) {
  x <- gsub("(^|[ (/-])(\\p{L})", "\\1\\U\\2", tolower(x), perl = TRUE)
  x <- gsub(" (De|Del|La|Las|Los|Y|El)(?= )", " \\L\\1", x, perl = TRUE)
  gsub("\\bCpnp\\b", "CPNP", x)
}
# Escribe 1317 como "1,317"
miles <- function(x) format(x, big.mark = ",", trim = TRUE)
metros <- function(x) format(x, big.mark = ",", nsmall = 1, trim = TRUE)

# El popup se arma una sola vez porque las dos capas de puntos usan el mismo.
# Separa lo que ya venía en el dataset de lo que calculamos nosotras.
comisarias_utm <- comisarias_utm |>
  mutate(popup = paste0(
    "<div class='pp'><h4>", nombre(comisaria), "</h4>",
    "<span class='tag t'>TIPO ", tipo, "</span>",
    "<span class='tag'>", toupper(ambito), "</span>",
    if_else(sectorial, "<span class='tag'>SECTORIAL</span>", ""),
    if_else(zonal, "<span class='tag'>ZONAL</span>", ""),
    "<table>",
    "<tr><td>Departamento</td><td>", nombre(dep), "</td></tr>",
    "<tr><td>Provincia</td><td>", nombre(prov), "</td></tr>",
    "<tr><td>Distrito</td><td>", nombre(dist), "</td></tr>",
    "<tr><td>Región policial</td><td>", nombre(regpol), "</td></tr>",
    "<tr><td>División</td><td>", divpol, "</td></tr>",
    "<tr><td>Código CPNP</td><td>", cod_cpnp, "</td></tr></table>",
    "<table class='utm'>",
    "<tr><td>Más cercana</td><td><b>", dist_cercana_km, " km</b></td></tr>",
    "<tr><td>Aislamiento</td><td>", aislamiento, "</td></tr>",
    "<tr><td>A menos de 50 km</td><td>", cerca_50km, " comisarías</td></tr>",
    "<tr><td>UTM zona</td><td>", zona_txt, " (EPSG ", epsg_utm, ")</td></tr>",
    "<tr><td>Este / Norte</td><td>", metros(utm_este), " / ",
    metros(utm_norte), " m</td></tr></table></div>"
  ))

capa_todas <- "Todas las comisarías"
capa_aisladas <- "Resaltar aisladas (más de 20 km)"
capa_nombres <- "Nombres y límites"

# Leyenda propia: muestra el color y también el tamaño de cada tipo
leyenda <- paste0(
  "<h4>Tipo de comisaría</h4>",
  paste0("<div class='row'><span class='sw'><i style='width:", 2 * radios,
         "px;height:", 2 * radios, "px;background:", colores_tipo,
         "'></i></span>Tipo ", names(radios), "</div>", collapse = ""),
  "<div class='row'><span class='sw'><i class='anillo'></i></span>",
  "Más de 20 km a otra</div>",
  "<small>Color y tamaño crecen con la categoría (A mayor, E menor).</small>")

# Lo que no cambia con los filtros: fondos, leyenda y controles
mapa_base <- leaflet(options = leafletOptions(zoomSnap = 0.25)) |>
  fitBounds(-81.4, -19.6, -68.6, 0.2) |>    # todo el Perú
  addProviderTiles("Esri.WorldImagery", group = "Satélite") |>
  addProviderTiles("OpenStreetMap.Mapnik", group = "Calles") |>
  addProviderTiles("CartoDB.Positron", group = "Claro") |>
  addTiles(paste0("https://server.arcgisonline.com/ArcGIS/rest/services/Reference/",
                  "World_Boundaries_and_Places/MapServer/tile/{z}/{y}/{x}"),
           group = capa_nombres) |>
  # Los paneles fijan el orden: las aisladas quedan siempre encima
  addMapPane("todas", zIndex = 410) |>
  addMapPane("aisladas", zIndex = 420) |>
  addMapPane("elegida", zIndex = 430) |>
  addControl(leyenda, position = "topleft", className = "info legend") |>
  addLayersControl(baseGroups = c("Satélite", "Calles", "Claro"),
                   overlayGroups = c(capa_nombres, capa_aisladas),
                   options = layersControlOptions(collapsed = TRUE)) |>
  addScaleBar(position = "bottomleft",
              options = scaleBarOptions(imperial = FALSE)) |>
  addMiniMap(tiles = "Esri.WorldImagery", toggleDisplay = TRUE,
             width = 130, height = 130, position = "bottomright",
             zoomLevelOffset = -4,
             aimingRectOptions = list(color = "#ffffff", weight = 2,
                                      fillOpacity = 0.15, interactive = FALSE))

# Lo que sí cambia: las dos capas de puntos. Es una función porque se usa al
# dibujar el mapa y otra vez cada vez que se mueve un filtro.
# layerId identifica cada punto; con él Shiny sabe cuál se eligió. En el anillo se
# antepone "anillo_" porque dos puntos no pueden tener el mismo identificador.
agregar_puntos <- function(mapa, datos) {
  # Los de tipo E se dibujan primero para que los de tipo A queden encima
  datos <- arrange(datos, desc(tipo))
  aisladas <- filter(datos, aislamiento == "Alto")
  if (nrow(datos) > 0) {
    mapa <- addCircleMarkers(
      mapa, data = datos, group = capa_todas, layerId = ~cod_cpnp,
      options = pathOptions(pane = "todas"),
      radius = ~unname(radios[tipo]), color = colores[["borde"]], weight = 1.5,
      fillColor = ~pal(tipo), fillOpacity = 0.95,
      label = ~nombre(comisaria), popup = ~popup)
  }
  if (nrow(aisladas) > 0) {
    # Anillo sin relleno: resalta el punto sin tapar el color de su tipo
    mapa <- addCircleMarkers(
      mapa, data = aisladas, group = capa_aisladas,
      layerId = ~paste0("anillo_", cod_cpnp),
      options = pathOptions(pane = "aisladas"),
      radius = ~unname(radios[tipo]) + 3, color = colores[["celeste"]], weight = 3,
      opacity = 1, fill = FALSE, label = ~nombre(comisaria), popup = ~popup)
  }
  mapa
}

mapa_comisarias <- agregar_puntos(mapa_base, comisarias_utm)

mapa_comisarias

# Mapa de la portada: solo decorativo, sin controles ni clics. El encuadre deja
# libre la izquierda, donde va el texto.
mapa_inicio <- leaflet(comisarias_utm, options = leafletOptions(
  zoomControl = FALSE, attributionControl = FALSE, dragging = FALSE,
  scrollWheelZoom = FALSE, doubleClickZoom = FALSE, boxZoom = FALSE,
  keyboard = FALSE, touchZoom = FALSE, preferCanvas = TRUE)) |>
  addProviderTiles("Esri.WorldImagery") |>
  addCircleMarkers(radius = 2.6, stroke = FALSE, fillColor = ~pal(tipo),
                   fillOpacity = 0.95, options = pathOptions(interactive = FALSE)) |>
  onRender("function(el) {
    var mapa = this;
    function encuadrar() {
      var ancho = window.innerWidth;
      mapa.invalidateSize();
      mapa.fitBounds([[-18.4, -81.4], [0, -68.6]], {
        paddingTopLeft: [ancho > 980 ? ancho * 0.42 : 0, 20],
        paddingBottomRight: [20, 20], animate: false });
    }
    encuadrar();
    window.addEventListener('resize', encuadrar);
  }")


# 7. GUARDADO

# Se guarda solo la primera vez, para que la app no reescriba los archivos cada
# vez que se abre. Si cambian los datos, basta con borrar los dos archivos.
# write_excel_csv conserva las tildes al abrir el archivo en Excel
if (!file.exists("comisarias_utm.csv")) {
  write_excel_csv(st_drop_geometry(comisarias_utm) |> select(-popup),
                  "comisarias_utm.csv")
}
if (!file.exists("mapa_comisarias.html")) {
  saveWidget(mapa_comisarias, "mapa_comisarias.html")
}


# 8. GRÁFICOS (ggplot2)

# Cada gráfico es una función que recibe datos: así el servidor le pasa los que
# quedan después de los filtros o de la selección en el mapa.

tema <- theme_minimal(base_size = 13) +
  theme(
    text = element_text(colour = colores[["tinta"]]),
    axis.text = element_text(colour = colores[["suave"]]),
    axis.title = element_text(colour = colores[["suave"]], size = rel(0.9)),
    strip.text = element_text(colour = colores[["tinta"]], face = "bold",
                              hjust = 0, size = rel(0.95)),
    plot.title = element_text(face = "bold", size = rel(1.2)),
    plot.subtitle = element_text(colour = colores[["suave"]], size = rel(0.9)),
    plot.title.position = "plot",
    panel.grid.major = element_line(colour = colores[["linea"]], linewidth = 0.4),
    panel.grid.major.x = element_blank(),
    panel.grid.minor = element_blank(),
    legend.position = "top", legend.justification = "left",
    legend.title = element_text(size = rel(0.88)),
    legend.margin = margin(0, 0, 0, 0),
    legend.key.size = unit(0.8, "lines")
  )

# La distancia va de 0.15 a 237 km. En escala normal casi todo quedaría aplastado
# abajo; en la logarítmica cada marca es unas 3 veces la anterior.
eje_distancia <- scale_y_log10(breaks = c(0.3, 1, 3, 10, 30, 100),
                               labels = c("0.3", "1", "3", "10", "30", "100"))
linea_20km <- geom_hline(yintercept = 20, colour = colores[["celeste"]],
                         linetype = "dashed", linewidth = 0.8)

# 8.1 Barras: ¿cuántas hay de cada tipo y qué parte está aislada?
# "Alto" va pegado a la base para poder comparar su altura entre tipos.
grafico_barras <- function(datos) {
  porcentajes <- datos |>
    group_by(tipo) |>
    summarise(total = n(), alto = round(100 * mean(aislamiento == "Alto")))

  ggplot(datos, aes(tipo)) +
    geom_bar(aes(fill = aislamiento), width = 0.62, colour = "white",
             linewidth = 0.6) +
    geom_text(data = porcentajes, aes(y = total, label = paste0(alto, "%")),
              vjust = -0.5, colour = colores[["tinta"]], size = 3.9) +
    scale_fill_manual(values = colores_aislamiento, drop = FALSE) +
    scale_x_discrete(limits = names(colores_tipo)) +
    scale_y_continuous(breaks = \(lim) unique(floor(pretty(lim, 5))),
                       expand = expansion(mult = c(0, 0.12))) +
    labs(title = "Comisarías por tipo",
         subtitle = "Sobre la barra: % con aislamiento alto",
         x = "Tipo (A mayor, E menor)", y = "Número de comisarías",
         fill = "Aislamiento") +
    tema
}

# 8.2 Boxplot: ¿la distancia depende del tipo y del ámbito?
# Con menos de 5 comisarías una caja no resume nada: esas se muestran como puntos.
grafico_cajas <- function(datos, elegida = NULL) {
  datos <- datos |> st_drop_geometry() |> add_count(tipo, ambito, name = "n_grupo")
  muchas <- filter(datos, n_grupo >= 5)
  pocas <- filter(datos, n_grupo < 5)

  g <- ggplot(datos, aes(tipo, dist_cercana_km)) +
    linea_20km +
    geom_point(data = pocas, aes(fill = tipo), shape = 21, size = 2.8,
               stroke = 0.5, colour = colores[["borde"]], show.legend = FALSE) +
    geom_boxplot(data = muchas, aes(fill = tipo), colour = colores[["borde"]],
                 width = 0.6, linewidth = 0.45, outlier.size = 1,
                 outlier.alpha = 0.5, show.legend = FALSE) +
    facet_wrap(~ambito) +
    scale_fill_manual(values = colores_tipo) +
    scale_x_discrete(limits = names(colores_tipo)) +
    eje_distancia +
    labs(title = "Distancia a la comisaría más cercana",
         subtitle = "Línea celeste: 20 km. Escala logarítmica",
         x = "Tipo (A mayor, E menor)", y = "Distancia (km)") +
    tema
  if (!is.null(elegida)) {
    g <- g + geom_point(data = elegida, shape = 21, size = 4, stroke = 1.8,
                        fill = colores_tipo[[elegida$tipo]],
                        colour = colores[["elegida"]])
  }
  g
}

# 8.3 Dispersión: ¿las que tienen lejos a la más cercana tienen también pocas
# alrededor? Arriba a la izquierda queda el caso más crítico: lejos y con pocas.
grafico_dispersion <- function(datos, elegida = NULL) {
  g <- ggplot(datos, aes(cerca_50km, dist_cercana_km)) +
    linea_20km +
    geom_point(aes(fill = tipo), shape = 21, size = 2.8, stroke = 0.4,
               colour = colores[["borde"]], alpha = 0.9) +
    scale_fill_manual(values = colores_tipo) +
    scale_x_continuous(breaks = \(lim) unique(floor(pretty(lim, 7)))) +
    eje_distancia +
    labs(title = "Cercanía y cantidad de apoyo",
         subtitle = "Haz clic en un punto para verlo en el mapa",
         x = "Comisarías a menos de 50 km (número)",
         y = "Distancia a la más cercana (km)", fill = "Tipo") +
    guides(fill = guide_legend(override.aes = list(size = 4))) +
    tema
  if (!is.null(elegida)) {
    g <- g +
      geom_point(data = elegida, shape = 21, size = 5, stroke = 2,
                 fill = colores_tipo[[elegida$tipo]], colour = colores[["elegida"]])
  }
  g
}


# 9. INTERFAZ

# Cifras de la portada: se calculan para que siempre coincidan con los datos
indicador <- function(valor, texto) {
  tags$div(class = "kpi", tags$i(), tags$b(valor), tags$span(texto))
}
total <- nrow(comisarias_utm)
departamentos <- sort(unique(comisarias_utm$dep))

# htmlTemplate() es la estructura principal: la página está escrita en
# plantilla_shiny.html y cada {{ }} de ese archivo se reemplaza por un elemento de Shiny.
# Aquí solo se le pasan los valores que necesita y que salen de los datos.
ui <- htmlTemplate(
  "plantilla_shiny.html",
  departamentos = c("Todo el Perú" = "todos",
                    setNames(departamentos, nombre(departamentos))),
  tipos = names(colores_tipo),
  colores = colores,
  colores_tipo = colores_tipo,
  total = miles(total),
  indicadores = tagList(
    indicador(miles(total), "Comisarías básicas"),
    indicador(length(departamentos), "Departamentos con comisarías"),
    indicador(paste0(round(100 * mean(comisarias_utm$rural)), "%"), "Son rurales"),
    indicador(n_distinct(comisarias_utm$regpol), "Regiones policiales"))
)


# 10. SERVIDOR

# Quita tildes y mayúsculas para que "cañete" y "CANETE" se encuentren igual
simplificar <- function(x) chartr("áéíóúüñ", "aeiouun", tolower(x))
comisarias_utm <- comisarias_utm |>
  mutate(clave = simplificar(paste(sub("^CPNP +", "", comisaria), prov, dist, sep = " | ")))

# Botón que le avisa a Shiny un valor: al pulsarlo cambia input$<id>
boton <- function(id, valor, ..., class = NULL, disabled = NULL) {
  tags$button(..., type = "button", class = class, disabled = disabled,
              onclick = sprintf("Shiny.setInputValue('%s', '%s', {priority: 'event'})",
                                id, valor))
}

server <- function(input, output, session) {

  # 10.1 Filtros: de aquí salen los datos del mapa, los gráficos y el directorio
  # debounce espera a que se deje de escribir antes de buscar
  buscado <- debounce(reactive(simplificar(trimws(input$q))), 300)

  # Todo menos el departamento, porque su gráfico muestra siempre los 25
  sin_dep <- reactive({
    comisarias_utm |>
      filter(tipo %in% input$tipo,
             input$ambito == "Todas" | ambito == input$ambito,
             grepl(buscado(), clave, fixed = TRUE))
  })
  filtradas <- reactive(filter(sin_dep(), input$dep == "todos" | dep == input$dep))

  quitar_filtro <- function(cual) {
    if ("dep" %in% cual) updateSelectInput(session, "dep", selected = "todos")
    if ("q" %in% cual) updateTextInput(session, "q", value = "")
    if ("tipo" %in% cual) {
      updateCheckboxGroupInput(session, "tipo", selected = names(colores_tipo))
    }
    if ("ambito" %in% cual) updateRadioButtons(session, "ambito", selected = "Todas")
  }
  todos_los_filtros <- c("dep", "q", "tipo", "ambito")
  observeEvent(input$limpiar, { quitar_filtro(todos_los_filtros); codigo(NULL) })
  observeEvent(input$quitar_filtro, {
    quitar_filtro(if (input$quitar_filtro == "todo") todos_los_filtros
                  else input$quitar_filtro)
  })

  output$contador <- renderText(miles(nrow(filtradas())))

  # Filtros activos: cada uno se puede quitar por separado
  output$activos <- renderUI({
    activos <- c(
      if (input$dep != "todos") c(dep = nombre(input$dep)),
      if (buscado() != "") c(q = paste0("\u201c", trimws(input$q), "\u201d")),
      if (length(input$tipo) < 5) c(tipo = paste("Tipo", paste(input$tipo, collapse = ", "))),
      if (input$ambito != "Todas") c(ambito = input$ambito))
    if (length(activos) == 0) return(NULL)
    lapply(names(activos), function(f) {
      tags$span(activos[[f]], boton("quitar_filtro", f, "\u00d7",
                                    `aria-label` = paste("Quitar", activos[[f]])))
    })
  })

  # Sugerencias del buscador: primero las que empiezan con lo escrito
  output$sugerencias <- renderUI({
    if (buscado() == "") return(NULL)
    d <- st_drop_geometry(filtradas()) |>
      arrange(!startsWith(clave, buscado()), comisaria)
    if (nrow(d) == 0) return(tags$p("Sin resultados"))
    tagList(
      lapply(seq_len(min(8, nrow(d))), function(i) {
        boton("ver", d$cod_cpnp[i],
              tags$i(style = paste0("background:", colores_tipo[[d$tipo[i]]])),
              tags$span(nombre(d$comisaria[i]),
                        tags$small(paste(nombre(d$dist[i]), nombre(d$prov[i]),
                                         nombre(d$dep[i]), paste("Tipo", d$tipo[i]),
                                         sep = " \u00b7 "))))
      }),
      if (nrow(d) > 8) tags$p(miles(nrow(d) - 8), "resultados más en el mapa"))
  })

  # 10.2 Selección: código de la comisaría elegida en el mapa, en la dispersión, en
  # el buscador o en el directorio
  codigo <- reactiveVal(NULL)

  observeEvent(input$mapa_marker_click, {
    id <- input$mapa_marker_click$id
    if (!is.null(id)) codigo(sub("anillo_", "", id))
  })

  # Elige una comisaría, abre la pestaña del mapa y se acerca a ella
  ver_en_mapa <- function(cod) {
    e <- filter(comisarias_utm, cod_cpnp == cod)
    codigo(cod)
    session$sendCustomMessage("mostrar", "mapa")
    leafletProxy("mapa") |>
      setView(e$long, e$lat, zoom = 13) |>
      clearPopups() |>
      addPopups(e$long, e$lat, e$popup)
  }
  observeEvent(input$ver, ver_en_mapa(input$ver))

  observeEvent(input$clic_punto, {
    punto <- nearPoints(st_drop_geometry(para_graficos()), input$clic_punto,
                        xvar = "cerca_50km", yvar = "dist_cercana_km",
                        threshold = 10, maxpoints = 1)
    if (nrow(punto) == 1) ver_en_mapa(punto$cod_cpnp)
  })

  observeEvent(input$quitar, {
    codigo(NULL)
    leafletProxy("mapa") |> clearPopups()
  })

  # Si un filtro oculta la comisaría elegida, la selección se borra
  observeEvent(filtradas(), {
    if (!is.null(codigo()) && !codigo() %in% filtradas()$cod_cpnp) codigo(NULL)
  })

  elegida <- reactive({
    if (is.null(codigo())) return(NULL)
    fila <- filter(filtradas(), cod_cpnp == codigo())
    if (nrow(fila) == 1) fila else NULL
  })

  output$seleccion <- renderUI({
    e <- elegida()
    if (is.null(e)) return(NULL)
    tags$div(
      class = "eleccion",
      tags$span(tags$b(nombre(e$comisaria)),
                paste0(" (tipo ", e$tipo, "): la más cercana está a ", e$dist_cercana_km,
                       " km. Los gráficos muestran solo ", nombre(e$dep), ".")),
      tags$div(class = "botones",
               tags$a(class = "btn btn-navy", href = "#estadisticas", "Ver gráficos"),
               actionButton("quitar", "Quitar selección", class = "btn-ghost")))
  })

  # 10.3 Datos de los gráficos: los filtrados y, si hay una comisaría elegida,
  # solo los de su departamento, para compararla con las de su entorno.
  para_graficos <- reactive({
    if (is.null(elegida())) return(filtradas())
    filter(filtradas(), dep == elegida()$dep)
  })

  # 10.4 Mapas: se dibujan una vez y después solo se cambian los puntos
  output$mapa_inicio <- renderLeaflet(mapa_inicio)
  output$mapa <- renderLeaflet(mapa_comisarias)

  observeEvent(filtradas(), ignoreInit = TRUE, {
    d <- filtradas()
    mapa <- leafletProxy("mapa") |>
      clearPopups() |>
      clearGroup(capa_todas) |>
      clearGroup(capa_aisladas) |>
      agregar_puntos(d)
    # El mapa se acerca a lo que quedó
    if (nrow(d) > 0) {
      fitBounds(mapa, min(d$long), min(d$lat), max(d$long), max(d$lat),
                options = list(maxZoom = 13, padding = c(30, 30)))
    }
  })

  # Aro rojo sobre la elegida, el mismo que aparece en los gráficos
  observe({
    mapa <- leafletProxy("mapa") |> clearGroup("elegida")
    if (!is.null(elegida())) {
      addCircleMarkers(mapa, data = elegida(), group = "elegida",
                       options = pathOptions(pane = "elegida", interactive = FALSE),
                       radius = ~unname(radios[tipo]) + 7,
                       color = colores[["elegida"]], weight = 4, opacity = 1,
                       fill = FALSE)
    }
  })

  output$sin_resultados <- renderUI({
    if (nrow(filtradas()) > 0) return(NULL)
    tags$div(class = "nores show", "Ninguna comisaría coincide con los filtros.",
             boton("quitar_filtro", "todo", "Limpiar filtros"))
  })

  # 10.5 Gráficos
  hay_datos <- function() {
    validate(need(nrow(para_graficos()) > 0,
                  "Ninguna comisaría coincide con los filtros. Marca más opciones o usa Limpiar filtros."))
  }

  output$barras <- renderPlot({
    hay_datos()
    grafico_barras(para_graficos())
  }, res = 96, alt = "Barras: número de comisarías por tipo y nivel de aislamiento")

  output$cajas <- renderPlot({
    hay_datos()
    grafico_cajas(para_graficos(), elegida())
  }, res = 96, alt = "Boxplot: distancia en km a la comisaría más cercana, por tipo y ámbito")

  output$dispersion <- renderPlot({
    hay_datos()
    grafico_dispersion(para_graficos(), elegida())
  }, res = 96, alt = "Dispersión: comisarías a menos de 50 km y distancia a la más cercana")

  # 10.6 Tarjetas del Atlas: barras hechas con HTML, como en el diseño original
  fila_barra <- function(etiqueta, n, maximo, ...) {
    tags$div(class = "bar-row", ...,
             tags$span(class = "lbl", etiqueta),
             tags$span(class = "track", tags$span(
               class = "fill", style = paste0("width:", round(100 * n / max(1, maximo), 1), "%"))),
             tags$span(class = "val", n))
  }

  # Muestra siempre los 25 departamentos y resalta el que se está viendo
  output$departamentos <- renderUI({
    conteo <- st_drop_geometry(sin_dep()) |>
      mutate(dep = factor(dep, levels = departamentos)) |>
      count(dep, .drop = FALSE) |>
      arrange(desc(n), as.character(dep))
    actual <- if (is.null(elegida())) input$dep else elegida()$dep
    lapply(seq_len(nrow(conteo)), function(i) {
      d <- as.character(conteo$dep[i])
      f <- fila_barra(nombre(d), conteo$n[i], max(conteo$n), role = "button", tabindex = 0,
                      onclick = sprintf("Shiny.setInputValue('clic_dep', '%s', {priority: 'event'})", d))
      if (d == actual) tagAppendAttributes(f, class = "sel") else f
    })
  })

  # Un segundo clic en el mismo departamento quita el filtro
  observeEvent(input$clic_dep, {
    updateSelectInput(session, "dep",
                      selected = if (input$clic_dep == input$dep) "todos" else input$clic_dep)
  })

  output$tipos_barras <- renderUI({
    n <- table(factor(para_graficos()$tipo, levels = names(colores_tipo)))
    lapply(names(n), function(t) {
      fila_barra(tags$span(class = "tbadge",
                           tags$i(style = paste0("background:", colores_tipo[[t]])),
                           paste("Tipo", t)),
                 n[[t]], max(n), style = "cursor:default")
    })
  })

  output$rural_urbana <- renderUI({
    hay_datos()
    n <- c(Rural = sum(para_graficos()$rural), Urbana = sum(!para_graficos()$rural))
    color <- c(Rural = colores[["azul"]], Urbana = colores[["azul_claro"]])
    parte <- function(x) {
      tags$div(tags$b(miles(n[[x]])),
               tags$span(tags$span(class = "sw2", style = paste0("background:", color[[x]])),
                         paste0(x, ", ", round(100 * n[[x]] / sum(n)), "%")))
    }
    tagList(
      tags$div(class = "split", lapply(names(n)[n > 0], function(x) {
        tags$div(style = paste0("flex:", n[[x]], ";background:", color[[x]]))
      })),
      tags$div(class = "split-leg", parte("Rural"), parte("Urbana")))
  })

  output$zonas <- renderUI({
    lapply(17:19, function(z) {
      tags$div(class = "zone", tags$b(miles(sum(para_graficos()$zona_utm == z))),
               tags$span(paste0("Zona ", z, "S")), tags$em(paste("EPSG", 32700 + z)))
    })
  })

  # 10.7 Directorio: tabla con orden y páginas
  columnas <- c(comisaria = "Comisaría", tipo = "Tipo", ambito = "Ámbito",
                dep = "Departamento", prov = "Provincia", dist = "Distrito",
                zona_txt = "Zona",
                utm_este = "Este (m)", utm_norte = "Norte (m)")
  numericas <- c("utm_este", "utm_norte")
  por_pagina <- 15
  orden <- reactiveVal(list(col = "dep", baja = FALSE))
  pagina <- reactiveVal(1)

  # Un clic en el encabezado ordena; otro clic en el mismo invierte el orden
  observeEvent(input$ordenar, {
    o <- orden()
    orden(list(col = input$ordenar, baja = o$col == input$ordenar && !o$baja))
    pagina(1)
  })
  observeEvent(input$pagina, pagina(as.integer(input$pagina)))
  observeEvent(filtradas(), pagina(1))

  directorio <- reactive({
    d <- st_drop_geometry(filtradas()) |> arrange(comisaria)
    d[order(d[[orden()$col]], decreasing = orden()$baja), ]
  })

  output$tabla <- renderUI({
    d <- directorio()
    if (nrow(d) == 0) {
      return(tags$div(class = "table-wrap empty", "Ninguna comisaría coincide con los filtros."))
    }
    paginas <- ceiling(nrow(d) / por_pagina)
    p <- min(pagina(), paginas)
    filas <- seq((p - 1) * por_pagina + 1, min(p * por_pagina, nrow(d)))

    encabezado <- lapply(names(columnas), function(k) {
      flecha <- if (orden()$col != k) "\u2195" else if (orden()$baja) "\u25bc" else "\u25b2"
      tags$th(class = if (k %in% numericas) "num", columnas[[k]],
              tags$span(class = "ar", flecha),
              onclick = sprintf("Shiny.setInputValue('ordenar', '%s', {priority: 'event'})", k))
    })
    cuerpo <- lapply(filas, function(i) {
      x <- d[i, ]
      tags$tr(
        tags$td(tags$b(nombre(x$comisaria))),
        tags$td(tags$span(class = "tbadge",
                          tags$i(style = paste0("background:", colores_tipo[[x$tipo]])), x$tipo)),
        tags$td(x$ambito), tags$td(nombre(x$dep)), tags$td(nombre(x$prov)),
        tags$td(nombre(x$dist)), tags$td(x$zona_txt), tags$td(class = "num", metros(x$utm_este)),
        tags$td(class = "num", metros(x$utm_norte)),
        tags$td(boton("ver", x$cod_cpnp, "Ver", class = "go")))
    })
    visibles <- seq(max(1, min(p - 2, paginas - 4)), length.out = min(5, paginas))

    tagList(
      tags$div(class = "table-wrap", tags$table(
        class = "dir", tags$thead(tags$tr(encabezado, tags$th())), tags$tbody(cuerpo))),
      tags$div(
        class = "pager",
        tags$span(paste0("Mostrando ", miles(min(filas)), " a ", miles(max(filas)),
                         " de ", miles(nrow(d)))),
        tags$div(
          class = "pg",
          boton("pagina", p - 1, "\u2039", disabled = if (p == 1) NA, `aria-label` = "Anterior"),
          lapply(visibles, function(v) boton("pagina", v, v, class = if (v == p) "on")),
          boton("pagina", p + 1, "\u203a", disabled = if (p == paginas) NA,
                `aria-label` = "Siguiente"))))
  })

  output$descargar <- downloadHandler(
    filename = "comisarias_filtradas.csv",
    content = function(archivo) {
      write_excel_csv(select(directorio(), -popup, -clave), archivo)
    })

  # Shiny no calcula lo que no se ve. Estos elementos están ocultos mientras están
  # vacíos, así que hay que pedirle que los calcule siempre.
  for (id in c("activos", "sugerencias", "seleccion", "sin_resultados")) {
    outputOptions(output, id, suspendWhenHidden = FALSE)
  }
}

shinyApp(ui, server)
