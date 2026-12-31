# PROYECTO FINAL: Lenguaje de programación
# Atlas de Calidad del Agua Superficial - Moquegua
# Integrantes: Susan y Renzo   (completar apellidos)
#
# Pregunta: ¿cómo se distribuyen los puntos de monitoreo y qué patrones muestran
# los registros de calidad del agua superficial en Moquegua?


# 1. PAQUETES

library(shiny)
library(dplyr)
library(readxl)
library(sf)
library(leaflet)
library(ggplot2)


# 2. CARGA

# Se comprueba primero que estén todos los archivos, para dar un mensaje claro en
# vez de un error difícil de entender más adelante.
necesarios <- c("plantilla_shiny.html", "www/atlas.css", "www/atlas.js",
                "datos/BASE_ANALITICA_MOQUEGUA.xlsx", "datos/limite_moquegua.geojson")
faltan <- necesarios[!file.exists(necesarios)]
if (length(faltan) > 0) {
  stop("En la carpeta ", getwd(), " falta: ", paste(faltan, collapse = ", "),
       ". Abre app.R desde la carpeta atlas_shiny y presiona Run App.")
}

# guess_max alto: el signo y la unidad tienen vacíos, y si R mirara solo las
# primeras filas podría equivocarse con el tipo de la columna.
original <- read_excel("datos/BASE_ANALITICA_MOQUEGUA.xlsx", guess_max = 60000)
limite <- st_read("datos/limite_moquegua.geojson", quiet = TRUE)


# 3. INSPECCIÓN

# Cada revisión justifica una regla de la limpieza o de la transformación
glimpse(original)
colSums(is.na(original))                               # 3 142 sin signo ni unidad
nrow(original) - nrow(distinct(original))              # filas repetidas por completo
count(original, signo_parametro)                       # =, <, > y vacío
count(original, unidad_medida_parametro, sort = TRUE)  # hay unidades imposibles
filter(original, is.na(signo_parametro)) |> count(resultado)   # todos valen 0
filter(original, resultado < 0) |> count(punto_muestreo, fecha_pto)

# Un código como "ESP-AS-1" aparece en muchos lugares distintos
original |>
  group_by(punto_muestreo) |>
  summarise(lugares = n_distinct(coord_este, coord_norte)) |>
  arrange(desc(lugares))


# 4. LIMPIEZA

# - Las filas idénticas en todas sus columnas contarían dos veces el mismo análisis.
# - Siete parámetros están escritos de dos maneras (con y sin tilde). Si no se
#   unen, cada uno saldría partido en dos en los filtros y en los gráficos.
# - Los resultados NO se modifican: los negativos y los ceros sin signo se
#   conservan y se marcan en 5.2, para no perder la trazabilidad.
mismo_nombre <- c(
  "Arsenico" = "Arsénico", "Fosforo" = "Fósforo", "Niquel" = "Níquel",
  "Solidos Totales Suspendidos-SST" = "Sólidos Totales Suspendidos – SST",
  "Solidos Totales Disueltos-STD" = "Sólidos Totales Disueltos - STD",
  "Demanda Quimica de Oxigeno (DQO)" = "Demanda Química de Oxígeno (DQO)",
  "Hidrocarburos Totales de Petroleo-TPH" = "Hidrocarburos Totales de Petróleo -TPH")

limpio <- original |>
  distinct() |>
  mutate(parametro = coalesce(unname(mismo_nombre[parametro]), parametro),
         unidad = coalesce(unidad_medida_parametro, "Sin unidad"),
         fecha = as.Date(fecha_pto))


# 5. TRANSFORMACIÓN

# 5.1 Ubicación
# El código no identifica un lugar: "ESP-AS-1" se usó en 60 coordenadas, algunas a
# más de 100 km entre sí. Por eso la unidad del mapa es la coordenada: cada par
# Este/Norte distinto recibe un número. Con el código, los registros de lugares
# diferentes se dibujarían juntos en un solo punto equivocado.
#
# 5.2 Variables derivadas de cada registro
# - periodo_anual: el número de monitoreos cambia mucho entre años (50 en 2014 y
#   más de 10 000 en 2024). Los intervalos permiten comparar etapas.
# - tipo_resultado: el signo dice qué significa el número. Con "<" el valor es el
#   límite del laboratorio, no una concentración medida. Sin signo, o con un valor
#   negativo, no hay un dato que se pueda usar.
# - grupo_analitico: reúne los parámetros en 5 familias. Las columnas de origen con
#   "icp_ms" son las mismas familias medidas con otro equipo, por eso se unen.
niveles_tipo <- c("Cuantificado", "Menor al límite", "Mayor al límite", "Sin dato válido")

monitoreo <- limpio |>
  mutate(
    ubicacion = paste0("U", match(paste(coord_este, coord_norte),
                                  unique(paste(coord_este, coord_norte)))),
    periodo_anual = as.character(cut(
      anho, breaks = c(2012, 2014, 2019, 2024, 2026),
      labels = c("2013–2014", "2015–2019", "2020–2024", "2025–2026"))),
    tipo_resultado = factor(case_when(
      is.na(signo_parametro) | resultado < 0 ~ "Sin dato válido",
      signo_parametro == "<" ~ "Menor al límite",
      signo_parametro == ">" ~ "Mayor al límite",
      .default = "Cuantificado"), levels = niveles_tipo),
    grupo_analitico = case_when(
      startsWith(columna_origen, "metales_totales") ~ "Metales totales",
      startsWith(columna_origen, "metales_disueltos") ~ "Metales disueltos",
      columna_origen == "btex" ~ "BTEX",
      startsWith(columna_origen, "hidrocarburos") ~ "Hidrocarburos aromáticos policíclicos",
      .default = "Otros parámetros"),
    mes_num = as.integer(format(fecha, "%m")),
    # Con "=" y valor 0 no se puede calcular logaritmo: esos no van a los gráficos
    # de concentración, aunque sí se cuentan.
    medible = tipo_resultado == "Cuantificado" & resultado > 0)

# 5.3 Coordenadas geográficas
# La base viene en UTM zona 19 Sur (EPSG 32719) y leaflet necesita longitud y
# latitud (EPSG 4326). Se transforma una vez por ubicación y no por registro.
sitios <- monitoreo |>
  group_by(ubicacion, coord_este, coord_norte) |>
  summarise(codigos = paste(unique(punto_muestreo), collapse = ", "),
            ubigeo = first(txubigeo), .groups = "drop") |>
  st_as_sf(coords = c("coord_este", "coord_norte"), crs = 32719, remove = FALSE) |>
  st_transform(4326)
sitios <- sitios |>
  mutate(longitud = st_coordinates(sitios)[, 1], latitud = st_coordinates(sitios)[, 2])

# Control: ubicaciones fuera del departamento (debe haber 0)
sum(lengths(st_intersects(sitios, limite)) == 0)
sitios <- st_drop_geometry(sitios)

# 5.4 Variables derivadas de cada ubicación
# - pct_cuantificado: de los resultados válidos, qué porcentaje pudo medir el
#   laboratorio. Sirve para comparar lugares aunque sus parámetros tengan unidades
#   distintas, algo que no se puede hacer promediando concentraciones.
# - nivel_deteccion: agrupa ese porcentaje en Bajo (< 50), Medio (50 a 75) y Alto
#   (75 o más) para leerlo rápido en la ficha.
# Es una función porque se recalcula con cada filtro.
resumir_sitios <- function(datos) {
  datos |>
    group_by(ubicacion) |>
    summarise(
      registros = n(), parametros = n_distinct(parametro),
      validos = sum(tipo_resultado != "Sin dato válido"),
      cuantificados = sum(tipo_resultado %in% c("Cuantificado", "Mayor al límite")),
      # Si un filtro no deja filas, min() y max() darían un aviso
      desde = if (n() > 0) min(fecha) else as.Date(NA),
      hasta = if (n() > 0) max(fecha) else as.Date(NA),
      periodos = paste(sort(unique(periodo_anual)), collapse = ", ")) |>
    mutate(
      pct_cuantificado = if_else(validos > 0, 100 * cuantificados / validos, NA_real_),
      nivel_deteccion = case_when(is.na(pct_cuantificado) ~ "Sin dato",
                                  pct_cuantificado < 50 ~ "Bajo",
                                  pct_cuantificado < 75 ~ "Medio",
                                  .default = "Alto")) |>
    left_join(sitios, by = "ubicacion")
}


# 6. GUARDADO

# Solo la primera vez, para no reescribir los archivos cada vez que se abre la app.
# Si cambian los datos, basta con borrar los dos archivos.
if (!file.exists("datos/base_procesada.rds")) saveRDS(monitoreo, "datos/base_procesada.rds")
if (!file.exists("datos/ubicaciones_moquegua.csv")) {
  # write_excel_csv conserva las tildes al abrir el archivo en Excel
  readr::write_excel_csv(resumir_sitios(monitoreo), "datos/ubicaciones_moquegua.csv")
}


# 7. COLORES Y TEXTOS

# Paleta única: la usan el mapa, los gráficos y el CSS, así cada color significa
# siempre lo mismo. Los azules recuerdan el agua y el ámbar advierte que el valor
# es un límite del laboratorio y no una medición.
colores <- c(azul = "#0b2c44", azul_2 = "#145c7d", celeste = "#0ea5b7",
             aqua = "#5eead4", esmeralda = "#10b981", ambar = "#f59e0b",
             coral = "#f43f5e", gris = "#b4c3cd", borde = "#cfe0ea",
             texto = "#162b3a", suave = "#526b7d")
colores_tipo <- c("Cuantificado" = colores[["celeste"]],
                  "Menor al límite" = colores[["ambar"]],
                  "Mayor al límite" = colores[["coral"]],
                  "Sin dato válido" = colores[["gris"]])
# De claro a oscuro: más oscuro significa más
escala_agua <- c("#d5f5ef", "#7fdcd3", "#0ea5b7", "#145c7d", "#0b2c44")
meses <- c("Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic")

miles <- function(x) format(x, big.mark = " ", trim = TRUE)
# Escribe 0.00031 o 12.5 sin notación científica ni ceros de más
cifra <- function(x) {
  vapply(x, function(v) {
    if (is.na(v)) "" else format(signif(v, 3), scientific = FALSE, big.mark = " ",
                                 drop0trailing = TRUE, trim = TRUE)
  }, character(1))
}
# Quita tildes y mayúsculas para que el buscador no dependa de ellas
simplificar <- function(x) chartr("áéíóúüñ", "aeiouun", tolower(x))
# Evita que un texto de los datos se interprete como HTML
seguro <- function(x) htmltools::htmlEscape(x)

monitoreo <- mutate(monitoreo, buscar = simplificar(punto_muestreo))


# 8. MAPA

capa_base <- "Todas las ubicaciones (gris)"
capa_filtro <- "Ubicaciones filtradas"
capa_limite <- "Límite de Moquegua"
caja <- st_bbox(limite)

# Lo que no cambia con los filtros. Los paneles fijan el orden: las ubicaciones
# filtradas quedan siempre encima de las grises.
mapa_base <- leaflet(options = leafletOptions(zoomSnap = 0.25)) |>
  fitBounds(caja[["xmin"]], caja[["ymin"]], caja[["xmax"]], caja[["ymax"]]) |>
  addProviderTiles("Esri.WorldGrayCanvas", group = "Claro") |>
  addProviderTiles("Esri.WorldImagery", group = "Satélite") |>
  addProviderTiles("Esri.WorldTopoMap", group = "Relieve y ríos") |>
  addMapPane("base", zIndex = 410) |>
  addMapPane("filtro", zIndex = 420) |>
  addMapPane("elegida", zIndex = 430) |>
  addPolygons(data = limite, group = capa_limite, color = colores[["azul"]], weight = 2.5,
              fillColor = colores[["celeste"]], fillOpacity = 0.08,
              options = pathOptions(interactive = FALSE)) |>
  addCircleMarkers(data = sitios, lng = ~longitud, lat = ~latitud, group = capa_base,
                   radius = 2.5, stroke = FALSE, fillColor = "#7b8f9c", fillOpacity = 0.7,
                   options = pathOptions(pane = "base", interactive = FALSE)) |>
  addLayersControl(baseGroups = c("Claro", "Satélite", "Relieve y ríos"),
                   overlayGroups = c(capa_limite, capa_base, capa_filtro),
                   options = layersControlOptions(collapsed = TRUE)) |>
  addScaleBar(position = "bottomleft", options = scaleBarOptions(imperial = FALSE))

# Ficha de cada ubicación: separa lo que venía en la base de lo que se calculó
fila <- function(nombre, valor) paste0("<tr><td>", nombre, "</td><td>", valor, "</td></tr>")
armar_popup <- function(s, ref) {
  corto <- if_else(nchar(s$codigos) > 60, paste0(substr(s$codigos, 1, 60), "…"), s$codigos)
  # Una supervisión puede abarcar varios distritos: se listan sin repetir la región
  distritos <- gsub("[A-ZÑ ]+, [A-ZÑ ]+, ", "", s$ubigeo)
  mediana <- if_else(is.na(s$mediana), "sin valores medidos",
                     paste(cifra(s$mediana), ref$unidad))
  paste0(
    "<div class='pp'><h4>", seguro(corto), "</h4><h5>Datos originales (OEFA)</h5><table>",
    fila("Distritos reportados", seguro(distritos)),
    fila("Este / Norte (19S)", paste0(miles(s$coord_este), " / ", miles(s$coord_norte), " m")),
    fila("Muestreos", paste(format(s$desde, "%d/%m/%Y"), "a", format(s$hasta, "%d/%m/%Y"))),
    fila("Registros", miles(s$registros)), fila("Parámetros", s$parametros),
    "</table><h5>Variables derivadas</h5><table>",
    fila("Latitud / Longitud", sprintf("%.5f / %.5f", s$latitud, s$longitud)),
    fila("Periodo", s$periodos),
    fila("Cuantificado", if_else(is.na(s$pct_cuantificado), "sin dato",
                                 paste0("<b>", round(s$pct_cuantificado), " %</b>"))),
    fila("Nivel de detección", s$nivel_deteccion),
    fila(paste("Mediana de", seguro(ref$parametro)), mediana), "</table></div>")
}

# Color = variable elegida; tamaño = cantidad de registros. Se usa la raíz cuadrada
# porque el ojo compara el área del círculo y no su radio.
dibujar_sitios <- function(mapa, s, ref, modo) {
  if (modo == "pct") {
    valor <- s$pct_cuantificado
    cortes <- c(0, 25, 50, 75, 90, 100)
    titulo <- "Resultados cuantificados (%)"
    etiqueta <- function(x) x
  } else {
    # Las concentraciones varían miles de veces: los cortes son quintiles, así cada
    # color reúne una cantidad parecida de ubicaciones.
    valor <- s$mediana
    cortes <- unique(signif(quantile(valor, 0:5 / 5, na.rm = TRUE), 3))
    titulo <- paste0("Mediana de ", seguro(ref$parametro), "<br>(", ref$unidad, ")")
    etiqueta <- cifra
  }
  mapa <- mapa |> clearGroup(capa_filtro) |> removeControl("leyenda")
  if (nrow(s) == 0) return(mapa)

  color <- rep(colores[["gris"]], nrow(s))
  tonos <- character(0)
  rangos <- character(0)
  hay <- !is.na(valor)
  if (any(hay)) {
    if (length(cortes) < 2) {          # todas las ubicaciones tienen el mismo valor
      color[hay] <- colores[["celeste"]]
      tonos <- colores[["celeste"]]
      rangos <- etiqueta(cortes)
    } else {
      # Al redondear los cortes un extremo puede quedar fuera: all.inside lo incluye
      tonos <- colorRampPalette(escala_agua)(length(cortes) - 1)
      color[hay] <- tonos[findInterval(valor[hay], cortes, all.inside = TRUE)]
      rangos <- paste(etiqueta(head(cortes, -1)), "a", etiqueta(tail(cortes, -1)))
    }
  }
  if (any(!hay)) {
    tonos <- c(tonos, colores[["gris"]])
    rangos <- c(rangos, "Sin valor")
  }
  mapa |>
    addCircleMarkers(
      lng = s$longitud, lat = s$latitud, layerId = s$ubicacion, group = capa_filtro,
      radius = pmin(4 + sqrt(s$registros) / 2.5, 13), color = "#ffffff", weight = 1.2,
      opacity = 1, fillColor = color, fillOpacity = 0.92,
      options = pathOptions(pane = "filtro"),
      label = if_else(nchar(s$codigos) > 40, paste0(substr(s$codigos, 1, 40), "…"), s$codigos),
      popup = armar_popup(s, ref)) |>
    addLegend(position = "bottomright", colors = unname(tonos), labels = rangos,
              title = paste0(titulo, "<small>Tamaño: cantidad de registros</small>"),
              opacity = 1, layerId = "leyenda")
}


# 9. GRÁFICOS (ggplot2)

# Cada gráfico es una función que recibe los datos ya filtrados por el servidor
tema <- theme_minimal(base_size = 13) +
  theme(
    text = element_text(colour = colores[["texto"]]),
    axis.text = element_text(colour = colores[["suave"]]),
    axis.title = element_text(colour = colores[["suave"]], size = rel(0.9)),
    plot.title = element_text(face = "bold", colour = colores[["azul"]], size = rel(1.1)),
    plot.subtitle = element_text(colour = colores[["suave"]], size = rel(0.85)),
    plot.title.position = "plot",
    plot.background = element_rect(fill = "white", colour = NA),
    panel.grid.major = element_line(colour = "#e3edf2", linewidth = 0.4),
    panel.grid.minor = element_blank(),
    legend.position = "top", legend.justification = "left",
    legend.title = element_blank(), legend.margin = margin(0, 0, 0, 0),
    legend.key.size = unit(0.8, "lines"))

# Las concentraciones van de 0.0001 a miles de mg/L: en escala normal los valores
# extremos aplastarían a todos los demás.
eje_log <- scale_y_log10(labels = cifra)
# Si los años no entran en una pantalla angosta, se omiten algunos en vez de encimarse
eje_tiempo <- scale_x_discrete(guide = guide_axis(check.overlap = TRUE))
enteros <- function(lim) unique(floor(pretty(lim, 5)))
acortar <- function(x) if_else(nchar(x) > 26, paste0(substr(x, 1, 25), "…"), x)
# Año, o mes cuando ya se eligió un año
con_tiempo <- function(datos, por_mes) {
  if (por_mes) mutate(datos, t = factor(meses[mes_num], levels = meses))
  else mutate(datos, t = factor(anho, levels = 2013:2026))
}

# 9.1 Línea: ¿cómo cambia la concentración en el tiempo?
# Se usa la mediana y no el promedio porque hay valores extremos (por ejemplo, un
# aluminio de 489 011 mg/L) que por sí solos levantarían todo el promedio de un año.
grafico_tiempo <- function(datos, ref, por_mes, comparar = NULL) {
  resumen <- function(d) {
    con_tiempo(d, por_mes) |>
      group_by(t) |>
      summarise(mediana = median(resultado), p25 = quantile(resultado, 0.25),
                p75 = quantile(resultado, 0.75))
  }
  s <- resumen(datos)
  g <- ggplot(s, aes(t, mediana, group = 1)) +
    geom_ribbon(aes(ymin = p25, ymax = p75), fill = colores[["celeste"]], alpha = 0.18)
  if (!is.null(comparar) && n_distinct(con_tiempo(comparar, por_mes)$t) > 1) {
    g <- g + geom_line(data = resumen(comparar), colour = colores[["suave"]],
                       linetype = "dashed", linewidth = 0.7)
  }
  g +
    (if (nrow(s) > 1) geom_line(colour = colores[["celeste"]], linewidth = 1)) +
    geom_point(colour = colores[["azul"]], size = 2.6) +
    eje_log + eje_tiempo +
    labs(title = paste("Evolución de", ref$parametro, if (por_mes) "por mes" else "por año"),
         subtitle = if (is.null(comparar)) "Mediana y franja del 50 % central. Escala logarítmica"
                    else "Línea celeste: ubicación elegida. Punteada: todas las filtradas",
         x = if (por_mes) "Mes de muestreo" else "Año",
         y = paste0("Mediana (", ref$unidad, ")")) +
    tema
}

# 9.2 Barras: ¿qué se midió y cuánto de eso se pudo cuantificar?
# Sin parámetro elegido compara los 10 más frecuentes. Con uno elegido habría una
# sola barra, por eso pasa a mostrar sus registros por año o por mes.
grafico_barras <- function(datos, parametro, por_mes) {
  if (parametro == "Todos") {
    top <- datos |> count(parametro, sort = TRUE) |> slice_head(n = 10)
    d <- datos |>
      filter(parametro %in% top$parametro) |>
      mutate(eje = factor(acortar(parametro), levels = rev(acortar(top$parametro))))
    g <- ggplot(d, aes(y = eje, fill = tipo_resultado)) +
      geom_bar(width = 0.7, position = position_stack(reverse = TRUE)) +
      scale_x_continuous(breaks = enteros, labels = miles, expand = expansion(mult = c(0, 0.05))) +
      labs(title = "Los 10 parámetros con más registros",
           x = "Registros (número)", y = "Parámetro")
  } else {
    g <- ggplot(con_tiempo(datos, por_mes), aes(t, fill = tipo_resultado)) +
      geom_bar(width = 0.7, position = position_stack(reverse = TRUE)) +
      eje_tiempo +
      scale_y_continuous(breaks = enteros, labels = miles, expand = expansion(mult = c(0, 0.05))) +
      labs(title = paste("Registros de", parametro, if (por_mes) "por mes" else "por año"),
           x = if (por_mes) "Mes de muestreo" else "Año", y = "Registros (número)")
  }
  g + scale_fill_manual(values = colores_tipo) +
    guides(fill = guide_legend(nrow = 2)) +
    labs(subtitle = "Color: tipo de resultado según el signo reportado") + tema
}

# 9.3 Barras por grupo: el elegido se resalta y los demás quedan de referencia
grafico_grupos <- function(datos, grupo) {
  n <- count(datos, grupo_analitico) |>
    mutate(pct = 100 * n / sum(n), activo = grupo == "Todos" | grupo_analitico == grupo)
  ggplot(n, aes(n, reorder(stringr::str_wrap(grupo_analitico, 20), n))) +
    geom_col(aes(fill = activo), width = 0.62, show.legend = FALSE) +
    geom_text(aes(label = paste0(miles(n), " (", format(round(pct, 1), trim = TRUE), " %)")),
              hjust = -0.08, size = 3.7, colour = colores[["texto"]]) +
    scale_fill_manual(values = c("TRUE" = colores[["azul_2"]], "FALSE" = colores[["borde"]])) +
    scale_x_continuous(breaks = enteros, labels = miles, expand = expansion(mult = c(0, 0.8))) +
    labs(title = "Composición por grupo analítico",
         subtitle = "Cantidad de registros y porcentaje del total",
         x = "Registros (número)", y = "Grupo analítico") + tema
}

# 9.4a Boxplot: ¿qué tan variables son los resultados?
# Con menos de 5 datos una caja no resume nada: esos se muestran como puntos.
grafico_cajas <- function(datos, ref, por_mes) {
  d <- con_tiempo(datos, por_mes) |> add_count(t, name = "n_grupo")
  ggplot(d, aes(t, resultado)) +
    geom_boxplot(data = filter(d, n_grupo >= 5), fill = "#bfe9ee", colour = colores[["azul"]],
                 linewidth = 0.4, outlier.size = 1, outlier.alpha = 0.5) +
    geom_point(data = filter(d, n_grupo < 5), colour = colores[["celeste"]], size = 2.4) +
    eje_log + eje_tiempo +
    labs(title = paste("Distribución de", ref$parametro),
         subtitle = "Solo resultados cuantificados. Escala logarítmica",
         x = if (por_mes) "Mes de muestreo" else "Año",
         y = paste0("Resultado (", ref$unidad, ")")) + tema
}

# 9.4b Dispersión: cada muestra en su fecha. Un "<" se dibuja a la altura de su
# límite del laboratorio y no en 0, porque 0 significaría "no hay contaminante".
grafico_dispersion <- function(datos, ref) {
  ggplot(datos, aes(fecha, resultado, colour = tipo_resultado, shape = tipo_resultado)) +
    geom_point(size = 2, alpha = 0.6) +
    scale_colour_manual(values = colores_tipo) +
    scale_shape_manual(values = c("Cuantificado" = 16, "Menor al límite" = 17,
                                  "Mayor al límite" = 15)) +
    eje_log +
    labs(title = paste("Muestras de", ref$parametro),
         subtitle = "Los triángulos marcan el límite del laboratorio, no una medición",
         x = "Fecha de muestreo", y = paste0("Resultado (", ref$unidad, ")")) + tema
}

# 9.5 Mapa de calor: ¿qué se detecta y cuándo?
# Compara porcentajes y no concentraciones, porque cada parámetro tiene su propio
# rango. Con un parámetro elegido cruza año y mes, para ver si hay épocas del año.
grafico_calor <- function(datos, parametro) {
  d <- filter(datos, tipo_resultado != "Sin dato válido")
  if (parametro == "Todos") {
    top <- d |> count(parametro, sort = TRUE) |> slice_head(n = 10)
    d <- d |> filter(parametro %in% top$parametro) |> mutate(fila = acortar(parametro))
    titulo <- "¿Qué parámetros se cuantifican cada año?"
    subtitulo <- "Los 10 con más resultados válidos, del más al menos cuantificado"
    eje_y <- "Parámetro"
  } else {
    d <- mutate(d, fila = meses[mes_num])
    titulo <- paste("¿Cuándo se cuantifica", paste0(parametro, "?"))
    subtitulo <- "Porcentaje por mes y año de muestreo"
    eje_y <- "Mes de muestreo"
  }
  d <- d |>
    group_by(fila) |>
    mutate(general = mean(tipo_resultado != "Menor al límite")) |>
    group_by(fila, general, anho) |>
    summarise(pct = 100 * mean(tipo_resultado != "Menor al límite"), .groups = "drop") |>
    mutate(fila = if (parametro == "Todos") reorder(fila, general)
                  else factor(fila, levels = rev(meses)))

  ggplot(d, aes(factor(anho), fila, fill = pct)) +
    geom_tile(colour = "white", linewidth = 0.8) +
    geom_text(aes(label = round(pct), colour = pct > 55), size = 3.4, show.legend = FALSE) +
    scale_fill_gradientn(colours = escala_agua, limits = c(0, 100), name = "Cuantificado\n(%)") +
    scale_colour_manual(values = c("TRUE" = "white", "FALSE" = colores[["azul"]])) +
    labs(title = titulo, subtitle = subtitulo, x = "Año", y = eje_y) +
    tema +
    theme(panel.grid.major = element_blank(), legend.title = element_text(size = rel(0.85)),
          legend.position = "right", legend.key.height = unit(1.4, "lines"))
}


# 10. INTERFAZ

# Silueta de la portada: el límite y las ubicaciones reales, dibujados como SVG. Se
# usan las coordenadas UTM porque están en metros y no deforman el departamento. El
# borde se simplifica a 400 m: a ese tamaño no se nota y la página pesa menos.
borde <- limite |> st_transform(32719) |> st_simplify(dTolerance = 400) |> st_coordinates()
x0 <- min(borde[, 1])
y1 <- max(borde[, 2])
# De metros a unidades del dibujo; en un SVG el eje vertical crece hacia abajo
svg_x <- function(x) round((x - x0) / 400 + 6, 1)
svg_y <- function(y) round((y1 - y) / 400 + 6, 1)
puntos_svg <- distinct(sitios, x = round(svg_x(coord_este)), y = round(svg_y(coord_norte)))
silueta <- HTML(paste0(
  "<svg viewBox='0 0 ", svg_x(max(borde[, 1])) + 6, " ", svg_y(min(borde[, 2])) + 6,
  "' role='img' aria-label='Departamento de Moquegua con sus ubicaciones de muestreo'>",
  "<path class='borde' d='M", paste(svg_x(borde[, 1]), svg_y(borde[, 2]), collapse = "L"), "Z'/>",
  paste0("<circle cx='", puntos_svg$x, "' cy='", puntos_svg$y, "' r='2.6'/>", collapse = ""),
  "</svg>"))

validos <- filter(monitoreo, tipo_resultado != "Sin dato válido")

# htmlTemplate() es la estructura principal: la página está en plantilla_shiny.html
# y cada {{ }} de ese archivo se reemplaza por un elemento de Shiny.
ui <- htmlTemplate("plantilla_shiny.html", colores = colores,
                   total = miles(nrow(monitoreo)), total_sitios = miles(nrow(sitios)),
                   total_codigos = n_distinct(monitoreo$punto_muestreo),
                   total_parametros = n_distinct(monitoreo$parametro),
                   total_pct = paste(round(100 * mean(validos$tipo_resultado != "Menor al límite")), "%"),
                   silueta = silueta)


# 11. SERVIDOR

# Botón que le avisa un valor a Shiny: al pulsarlo cambia input$<id>
boton <- function(id, valor, texto, activo = TRUE) {
  tags$button(texto, type = "button", disabled = if (!activo) NA,
              onclick = sprintf("Shiny.setInputValue('%s', '%s', {priority: 'event'})", id, valor))
}

server <- function(input, output, session) {

  # 11.1 Filtros
  # debounce espera a que se deje de escribir antes de buscar
  buscado <- debounce(reactive(simplificar(trimws(input$buscar))), 350)

  # "excluir" deja fuera un filtro: así las opciones de cada lista dependen de los
  # demás filtros y nunca se ofrece una combinación sin datos.
  filtrar <- function(excluir = "") {
    d <- monitoreo
    if (excluir != "anio" && input$anio != "Todos") d <- filter(d, anho == as.numeric(input$anio))
    if (excluir != "grupo" && input$grupo != "Todos") d <- filter(d, grupo_analitico == input$grupo)
    if (excluir != "parametro" && input$parametro != "Todos") d <- filter(d, parametro == input$parametro)
    if (buscado() != "") d <- filter(d, grepl(buscado(), buscar, fixed = TRUE))
    d
  }
  filtrados <- reactive(filtrar())

  actualizar <- function(id, columna, todos) {
    observe({
      opciones <- as.character(sort(unique(filtrar(id)[[columna]])))
      actual <- isolate(input[[id]])
      updateSelectInput(session, id, choices = c(setNames("Todos", todos), opciones),
                        selected = if (actual %in% opciones) actual else "Todos")
    })
  }
  actualizar("anio", "anho", "Todos los años")
  actualizar("grupo", "grupo_analitico", "Todos los grupos")
  actualizar("parametro", "parametro", "Todos los parámetros")

  observeEvent(input$limpiar, {
    for (id in c("anio", "grupo", "parametro")) updateSelectInput(session, id, selected = "Todos")
    updateTextInput(session, "buscar", value = "")
    elegida(NULL)
    leafletProxy("mapa") |> clearPopups()
  })

  # 11.2 Parámetro de referencia
  # No se pueden mezclar concentraciones de parámetros, grupos o unidades distintas.
  # Si no se eligió un parámetro se toma el que tiene más valores medidos, y de él la
  # combinación de grupo y unidad más frecuente. Esto también descarta unidades mal
  # digitadas en la base, como cobre en "Huevos/L".
  referencia <- reactive({
    d <- filter(filtrados(), tipo_resultado != "Sin dato válido")
    if (nrow(d) == 0) d <- filtrados()
    if (nrow(d) == 0) return(list(parametro = "—", grupo = "", unidad = ""))
    r <- d |>
      group_by(parametro, grupo = grupo_analitico, unidad) |>
      summarise(medidos = sum(medible), n = n(), .groups = "drop") |>
      arrange(desc(medidos), desc(n)) |>
      slice(1)
    as.list(r)
  })
  de_referencia <- function(d) {
    r <- referencia()
    filter(d, parametro == r$parametro, grupo_analitico == r$grupo, unidad == r$unidad,
           tipo_resultado != "Sin dato válido", resultado > 0)
  }

  # 11.3 Selección en el mapa: los gráficos pasan a mostrar solo esa ubicación
  elegida <- reactiveVal(NULL)
  observeEvent(input$mapa_marker_click, elegida(input$mapa_marker_click$id))
  observeEvent(input$quitar, {
    elegida(NULL)
    leafletProxy("mapa") |> clearPopups()
  })
  # Si un filtro oculta la ubicación elegida, la selección se borra
  observeEvent(filtrados(), {
    if (!is.null(elegida()) && !elegida() %in% filtrados()$ubicacion) elegida(NULL)
  })
  para_graficos <- reactive({
    if (is.null(elegida())) filtrados() else filter(filtrados(), ubicacion == elegida())
  })

  output$seleccion <- renderUI({
    if (is.null(elegida())) return(NULL)
    s <- filter(sitios, ubicacion == elegida())
    tags$div(class = "eleccion",
             tags$span("Los gráficos muestran solo la ubicación ", tags$b(s$codigos), "."),
             tags$a(href = "#estadisticas", "Ver gráficos"),
             actionButton("quitar", "Quitar selección"))
  })

  # 11.4 Indicadores de lo filtrado (los de la portada son los totales)
  output$kpi_registros <- renderText(miles(nrow(filtrados())))
  output$kpi_sitios <- renderText(miles(n_distinct(filtrados()$ubicacion)))
  output$kpi_codigos <- renderText(paste(miles(n_distinct(filtrados()$punto_muestreo)),
                                         "códigos de punto"))
  output$kpi_parametros <- renderText(n_distinct(filtrados()$parametro))
  output$kpi_pct <- renderText({
    t <- filter(filtrados(), tipo_resultado != "Sin dato válido")$tipo_resultado
    if (length(t) == 0) "—" else paste(round(100 * mean(t != "Menor al límite")), "%")
  })
  output$kpi_anios <- renderText({
    a <- filtrados()$anho
    if (length(a) == 0) "Sin datos" else paste("de resultados válidos ·", min(a), "–", max(a))
  })

  # 11.5 Mapa: se dibuja una vez y después solo cambian los puntos y la leyenda
  resumen_sitios <- reactive({
    medianas <- de_referencia(filtrados()) |>
      filter(medible) |>
      group_by(ubicacion) |>
      summarise(mediana = median(resultado))
    left_join(resumir_sitios(filtrados()), medianas, by = "ubicacion") |>
      arrange(desc(registros))      # los grandes primero, para no tapar a los chicos
  })
  output$mapa <- renderLeaflet({
    isolate(dibujar_sitios(mapa_base, resumen_sitios(), referencia(), input$modo))
  })
  observeEvent(list(resumen_sitios(), input$modo), ignoreInit = TRUE, {
    leafletProxy("mapa") |>
      dibujar_sitios(resumen_sitios(), referencia(), input$modo)
  })
  # El encuadre va aparte para que cambiar el color no mueva el mapa
  observeEvent(filtrados(), ignoreInit = TRUE, {
    s <- filter(sitios, ubicacion %in% filtrados()$ubicacion)
    if (nrow(s) == 0) return()
    leafletProxy("mapa") |>
      clearPopups() |>
      fitBounds(min(s$longitud), min(s$latitud), max(s$longitud), max(s$latitud),
                options = list(maxZoom = 13, padding = c(30, 30)))
  })
  # Aro coral sobre la ubicación elegida
  observe({
    mapa <- leafletProxy("mapa") |> clearGroup("elegida")
    if (!is.null(elegida())) {
      s <- filter(sitios, ubicacion == elegida())
      addCircleMarkers(mapa, lng = s$longitud, lat = s$latitud, group = "elegida", radius = 15,
                       color = colores[["coral"]], weight = 4, opacity = 1, fill = FALSE,
                       options = pathOptions(pane = "elegida", interactive = FALSE))
    }
  })
  output$meta_mapa <- renderText({
    paste(miles(n_distinct(filtrados()$ubicacion)), "de", miles(nrow(sitios)), "ubicaciones")
  })

  # 11.6 Gráficos
  # bindCache guarda cada gráfico ya dibujado: al volver a un filtro anterior no se
  # calcula otra vez. "estado" reúne todo lo que puede cambiar un gráfico.
  estado <- reactive(list(input$anio, input$grupo, input$parametro, buscado(), elegida()))
  por_mes <- reactive(input$anio != "Todos")
  hay <- function(d, texto = "Ningún registro coincide con los filtros.") {
    validate(need(nrow(d) > 0, texto))
    d
  }
  sin_medidos <- function() {
    if (nrow(filtrados()) == 0) return("Ningún registro coincide con los filtros.")
    paste("No hay valores cuantificados de", referencia()$parametro,
          "aquí: todos están bajo el límite del laboratorio o no se midieron.")
  }
  output$meta_parametro <- renderText({
    if (nrow(filtrados()) == 0) return("Sin datos con estos filtros")
    r <- referencia()
    d <- de_referencia(para_graficos())
    paste0("Parámetro de referencia: ", r$parametro, " (", r$grupo, ", ", r$unidad, ") · ",
           miles(sum(d$medible)), " cuantificados · ",
           miles(sum(d$tipo_resultado == "Menor al límite")), " bajo el límite")
  })
  output$tiempo <- renderPlot({
    d <- hay(filter(de_referencia(para_graficos()), medible), sin_medidos())
    grafico_tiempo(d, referencia(), por_mes(),
                   if (!is.null(elegida())) filter(de_referencia(filtrados()), medible))
  }, res = 82, alt = "Línea: mediana del parámetro de referencia en el tiempo") |>
    bindCache(estado())

  output$barras <- renderPlot({
    grafico_barras(hay(para_graficos()), input$parametro, por_mes())
  }, res = 82, alt = "Barras: registros por parámetro y tipo de resultado") |>
    bindCache(estado())

  output$grupos <- renderPlot({
    # Aquí no se aplica el filtro de grupo, para poder comparar el elegido con el resto
    d <- filtrar("grupo")
    if (!is.null(elegida())) d <- filter(d, ubicacion == elegida())
    grafico_grupos(hay(d), input$grupo)
  }, res = 82, alt = "Barras: registros por grupo analítico") |>
    bindCache(estado())

  output$distribucion <- renderPlot({
    d <- de_referencia(para_graficos())
    if (input$forma == "Cajas") {
      grafico_cajas(hay(filter(d, medible), sin_medidos()), referencia(), por_mes())
    } else {
      grafico_dispersion(hay(d, sin_medidos()), referencia())
    }
  }, res = 82, alt = "Distribución de resultados del parámetro de referencia") |>
    bindCache(estado(), input$forma)

  output$calor <- renderPlot({
    hay(filter(para_graficos(), tipo_resultado != "Sin dato válido"),
        "No hay resultados válidos con estos filtros.")
    grafico_calor(para_graficos(), input$parametro)
  }, res = 82, alt = "Mapa de calor: porcentaje de resultados cuantificados") |>
    bindCache(estado())

  # 11.7 Directorio con páginas
  por_pagina <- 15
  pagina <- reactiveVal(1)
  observeEvent(filtrados(), pagina(1))
  observeEvent(input$pagina, pagina(as.integer(input$pagina)))

  output$contador <- renderText(paste("Registros encontrados:", miles(nrow(filtrados()))))
  output$tabla <- renderUI({
    d <- filtrados()
    if (nrow(d) == 0) return(tags$p(class = "vacio", "Ningún registro coincide con los filtros."))
    paginas <- ceiling(nrow(d) / por_pagina)
    p <- min(pagina(), paginas)
    d <- slice(d, (p - 1) * por_pagina + 1:por_pagina)
    filas <- lapply(seq_len(nrow(d)), function(i) {
      x <- d[i, ]
      # Se escribe el signo junto al valor, y "sin dato" en vez de un 0 engañoso
      valor <- if (is.na(x$signo_parametro)) "sin dato"
               else paste0(if (x$signo_parametro != "=") paste0(x$signo_parametro, " "),
                           format(x$resultado, scientific = FALSE, drop0trailing = TRUE))
      tags$tr(
        tags$td(x$punto_muestreo), tags$td(format(x$fecha, "%d/%m/%Y")), tags$td(x$parametro),
        tags$td(x$grupo_analitico),
        tags$td(if (x$tipo_resultado == "Cuantificado") valor
                else tags$span(class = "tag-ld", valor)),
        tags$td(if (is.na(x$unidad_medida_parametro)) "—" else x$unidad),
        tags$td(boton("ver", x$ubicacion, "Ver")))
    })
    tagList(
      tags$table(
        tags$thead(tags$tr(lapply(c("Punto de monitoreo", "Fecha", "Parámetro", "Grupo",
                                    "Resultado", "Unidad", "Mapa"), tags$th))),
        tags$tbody(filas)),
      tags$div(class = "controles-tabla",
               boton("pagina", p - 1, "Anterior", p > 1),
               boton("pagina", p + 1, "Siguiente", p < paginas),
               tags$span(paste("Página", miles(p), "de", miles(paginas)))))
  })

  # "Ver" elige la ubicación, abre la pestaña del mapa y se acerca a ella
  observeEvent(input$ver, {
    elegida(input$ver)
    s <- filter(resumen_sitios(), ubicacion == input$ver)
    session$sendCustomMessage("ir_a", "mapa-seccion")
    leafletProxy("mapa") |>
      clearPopups() |>
      setView(s$longitud, s$latitud, zoom = 13) |>
      addPopups(s$longitud, s$latitud, armar_popup(s, referencia()))
  })

  output$descargar <- downloadHandler(
    filename = "monitoreo_agua_moquegua.csv",
    content = function(archivo) {
      filtrados() |> select(-buscar, -medible) |> readr::write_excel_csv(archivo)
    })

  # Shiny no calcula lo que está oculto o vacío. El aviso de selección empieza vacío y
  # se puede activar desde otra pestaña, así que se pide calcularlo siempre.
  outputOptions(output, "seleccion", suspendWhenHidden = FALSE)
}

shinyApp(ui, server)
