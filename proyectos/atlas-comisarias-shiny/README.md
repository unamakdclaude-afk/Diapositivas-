# Atlas de Comisarías Básicas del Perú (R Shiny)

- Curso: Lenguaje de programación (trabajo final). Docente: no indicado.
- Integrantes: Yassmyn Esther Cansaya Martinez y María Isabel Choque Huisa.
- Estado (2026-12-28): deck v1 de 28 diapositivas con las secciones de la plantilla del curso (`Modelo_PRESENTACION_PROY_FINAL.pptx`).
  - Las capturas y el video son de la app real corriendo.
  - El video de demostración (65 s) va dentro del PPTX.

| Archivo | Qué es |
| --- | --- |
| `material-de-apoyo/atlas_shiny/` | La app tal como la entregó el grupo: `app.R`, `plantilla_shiny.html`, `www/`, CSV de entrada y salidas. |
| `material-de-apoyo/prototipo-html/index.html` | Prototipo HTML estático con los datos dentro. |
| `material-de-apoyo/version-apps-script/Codigo.gs.txt` | Resumen de `Código.gs` con el ID de la hoja de Google tapado. El `index.html` de esa versión solo se pegó en el chat. |
| `material-de-apoyo/capturas/` | Capturas (Playwright, 2x), `demo_app.mp4` y `codigo/`: capturas del código con archivo y números de línea reales (las genera `notas/capturas-playwright/codigo_a_imagen.py`). |
| `notas/generador_atlas_v1.py` | `python3 notas/generador_atlas_v1.py entregables/Atlas_Comisarias_Shiny_v1.pptx` |
| `notas/capturas-playwright/` | Scripts que tomaron las capturas y grabaron la demo. |
| `entregables/Atlas_Comisarias_Shiny_v1.pptx` / `.pdf` | Deck v1 (generado). |
| `material-de-apoyo/Atlas_Comisarias_Shiny_v2_editado_por_el_grupo.pptx` | **Versión final del grupo** (27 diapositivas, editada por ellas: contexto propio, tabla y captura de la fuente en la diapositiva 4, sin Referencias). |
| `entregables/Guia_exposicion_Atlas_Comisarias.md` / `.docx` / `.pdf` | Guía de exposición de la versión del grupo: qué decir por diapositiva, preguntas probables y qué recortar. |

Para volver a correr la app en un contenedor Linux:
1. `apt-get install r-base-core r-cran-sf r-cran-shiny r-cran-ggplot2 r-cran-dplyr r-cran-readr r-cran-htmlwidgets r-cran-raster`.
2. Instalar `leaflet` 2.2.2 y `leaflet.providers` 2.0.0 desde GitHub con `R CMD INSTALL`.
3. `LANG=C.UTF-8 Rscript -e 'shiny::runApp("material-de-apoyo/atlas_shiny", port=3838)'`.
