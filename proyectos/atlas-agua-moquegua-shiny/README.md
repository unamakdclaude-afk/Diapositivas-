# Atlas de Calidad del Agua Superficial – Moquegua (R Shiny)

- Curso: Lenguaje de programación (proyecto final). Integrantes: Susan y Renzo; los apellidos están pendientes, y en `app.R` dice «completar apellidos». Docente: no indicado.
- Estado (2026-12-31): deck v1 de 35 diapositivas y guía de exposición con explicación del código.
  - Sigue las secciones de la plantilla del curso, como el deck del Atlas de Comisarías.
  - Diseño celeste a pedido de Daniel: los colores de la propia app, píldora de sección, tarjetas redondeadas y olas al pie.

| Archivo | Qué es |
| --- | --- |
| `material-de-apoyo/atlas_shiny/` y `atlas_shiny_Susan_Renzo.zip` | La app tal como la entregaron: `app.R`, plantilla, `www/` y `datos/`. Base del OEFA en Excel y límite en GeoJSON. |
| `material-de-apoyo/Modelo_PRESENTACION_PROY_FINAL.pptx` | Plantilla del curso. |
| `material-de-apoyo/capturas/` | Capturas de la app (Playwright, 2x), `codigo/` con capturas del código y sus líneas reales, y `demo_app.mp4` (1 min 26 s). |
| `notas/generador_agua_v1.py` | `python3 notas/generador_agua_v1.py entregables/Atlas_Agua_Moquegua_v1.pptx` |
| `notas/capturas-playwright/` | Scripts de capturas, demo y capturas de código. |
| `entregables/Atlas_Agua_Moquegua_v1.pptx` / `.pdf` | Deck v1. |
| `entregables/Guia_exposicion_Atlas_Agua.md` / `.docx` / `.pdf` | Guía: qué decir, el código explicado (qué hace, por qué, para qué), preguntas probables y qué recortar. |

Para correr la app aquí:
1. `apt-get install r-cran-readxl`, además de lo instalado para el Atlas de Comisarías.
2. `LANG=C.UTF-8 Rscript -e 'shiny::runApp("material-de-apoyo/atlas_shiny", port=3839)'`.
