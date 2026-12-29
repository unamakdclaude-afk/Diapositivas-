# Historial y decisiones

- 2026-12-28 (Daniel): «hazme estas diapositivas siguiendo el modelo del PowerPoint». Recibió `app.R`, la plantilla, CSS, JS, los CSV, el mapa, el prototipo HTML y la versión Apps Script.
  - Se siguieron las 12 secciones de la plantilla del curso. Nuevas variables, estructura, mapa y gráficos se repartieron en varias diapositivas, como pide la plantilla («repetir el bloque para cada variable o gráfico»).
  - Se instaló R en el contenedor y se corrió la app real. El `comisarias_utm.csv` que genera es idéntico al entregado. Todas las capturas y la demo salen de esa ejecución.
  - Las cifras salen del CSV: 1317 comisarías, 170 aisladas, Torres Causana 237,27 km, Moquegua 2 aisladas, etc.
  - Paleta del deck: Grafito y bosque. Las capturas conservan los colores de la app.
  - Sin balotario ni créditos, porque es un proyecto propio. Sí lleva demostración en video, porque la plantilla la pide.
  - [SIN VERIFICAR] Institución que publicó la relación de 2019; se cita solo con su título.
  - El ID de la hoja de Google no se subió al repositorio.
- 2026-12-29 (Daniel): «¿seguro que son character?». Se comprobó en R con sapply(datos, class): al leer, las 14 son character (col_types = cols(.default = col_character())). Al final: RURAL/SECTORIAL/ZONAL son logical y del GPS salen lat y long como numeric. La tabla del Dataset ahora usa los nombres de clase de R y tiene dos columnas, «Al leer» y «Final».
- 2026-12-29 (Daniel): la diapositiva «Estructura de la app» se rehízo punto por punto como la plantilla.
  - UI: htmlTemplate, CSS propio, inputs, leafletOutput y plotOutput. Server: reactive, renderLeaflet, renderPlot, observe, req y leafletProxy. Cada punto lleva cifras contadas en app.R.
  - Las dos diapositivas anteriores de estructura (UI y servidor) se juntaron en esta; el deck queda en 20.
  - Se aclara que req() no se usa: la app usa validate(need()).
- 2026-12-29 (Daniel): «hazlo con capturas del código, en qué parte del código se encuentra».
  - La estructura pasó a 4 diapositivas: UI (1/2) htmlTemplate y CSS; UI (2/2) inputs, leafletOutput y plotOutput; servidor (1/2) reactive y observe; servidor (2/2) renderLeaflet/leafletProxy y renderPlot/validate.
  - Cada punto lleva la captura del código con el archivo y los números de línea reales (pygments + Playwright).
  - El deck queda en 23 diapositivas.
