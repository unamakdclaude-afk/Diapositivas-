# Aves en la desembocadura del río Osmore, Ilo

- Curso: Gestión Ambiental (UNAM, Ing. Ambiental, Ilo). Integrantes y docente: en la portada del deck.
- Pidió: sbx, 2026-12-22: «diapositivas de esto separado para 4 personas y un video en 3d… 10 de 10».
- Fuente única de datos: informe final del grupo (`Informe_Final_Aves_Osmore_2026.pdf`). **El PDF no está en el repo** porque trae códigos de estudiante y el repo es público; pedirlo a sbx.
- Estado: **v7 entregada** (2026-12-27): cómic, con los **títulos del índice del informe**. Mismo contenido que la v6. La v6 (cuaderno) está en `entregables/v6/`: datos correctos, pero sbx cambió de idea con el diseño. De v1 a v5, datos viejos.

## Entregables (`entregables/`)
| Archivo | Qué es |
| --- | --- |
| `Aves_Osmore_v7.pptx` | 41 diapositivas + 1 toma que pasa sola. Letras Bangers y Balsamiq Sans (las dos existen en Canva) |
| `Aves_Osmore_v7.pdf` | Las 41, sin animación |
| `Aves_Osmore_v7_como_se_ve_animado.mp4` | Imitación de las transiciones; no es PowerPoint |
| `Guia_exposicion_Aves_v7.docx` / `.md` | Reparto para 4, guion, tiempos, preguntas y recortes |
| `Video_3D_laguna_v5.mp4` | Maqueta 3D del 21 de diciembre |
| `Letra_para_instalar.zip` | Las letras (licencia OFL) |

Exponen 4: 1 a 9, 10 a 18, 19 a 28 y 29 a 41 (sbx al final).

## Rehacer la v7
`cd notas/v7-comic` → `INTEGRANTES="A, B,|C y D" python3 deck_comic.py salida.pptx` (con `PDF=1` delante para el PDF; quitar la toma, lámina 28) y `python3 hacer_guia.py salida`. Piezas en `comun.py` (`panel`, `globo`, `estalla`, `narra`, `tit`); fondos en `material-de-apoyo/hojas/comic/`.

## Rehacer la v6
Instalar `plantillas/generador-pptx/fuentes/Kalam-*.ttf`.
```
cd notas/v6-cuaderno
INTEGRANTES="Nombre 1, Nombre 2,|Nombre 3 y Nombre 4" python3 deck_cuaderno.py salida.pptx     # deck_a, deck_b, deck_c = personas 1, 2 y 3
PDF=1 python3 deck_cuaderno.py pdf.pptx          # para el PDF: exportar y quitar la toma (lámina 18)
python3 hacer_guia.py ../../entregables/v6/Guia_exposicion_Aves_v6
```
Piezas del cuaderno en `comun.py`; hojas en `material-de-apoyo/hojas/`; video en `video/` (con lo de `notas/video-3d/`).

## Rehacer la v5
Instalar `plantillas/generador-pptx/fuentes/CaveatBrush-Regular.ttf`.
```
cd notas/v5-informal
INTEGRANTES="Nombre 1 · Nombre 2|Nombre 3 · Nombre 4" python3 deck_informal.py salida.pptx      # deck_a, deck_b y deck_c = partes 1, 2 y 3
python3 hacer_guia.py ../../entregables/v5/Guia_exposicion_y_estudio_Aves_v5
python3 ../../../../plantillas/generador-pptx/previa_cine.py salida.pptx previa.mp4 carpeta 1.3
```
PDF: construir otra vez con `PDF=1` delante (así la foto del video lleva su título), exportar con LibreOffice y quitar las tomas (láminas 6, 20 y 24 del PPTX).
Qué decir: `notas/v5-informal/notas_orador.json`. Las tomas no van en el PDF: `salida_plan.json` marca cuáles son (`"pdf": false`).

## Rehacer la v4 (mismo generador, carpeta `v3-formal`)
Instalar antes las letras de `material-de-apoyo/fuentes/` en `~/.fonts` (`fc-cache -f`).
```
cd notas/v3-formal
python3 generador_v3.py ../../entregables/v4/Aves_Osmore_v4.pptx ../../entregables/v4/Video_3D_laguna_Osmore_v2.mp4 ../v2-chicha/portada_video.jpg
python3 hacer_guia.py ../../entregables/v4/Aves_Osmore_v4.pptx ../../entregables/v4/Guia_exposicion_y_estudio_Aves_v4
python3 mapa_y_gallineta.py      # mapa del rayador y recorte de la gallineta
```
- Notas del orador: `v3-formal/notas_orador.json`; referencias: `v3-formal/referencias.txt`.
- Aves recortadas: `material-de-apoyo/recortes-aves/`. Video: `notas/v2-chicha/video/`. La v2 se rehace con `notas/v2-chicha/generador_chicha.py`.
- La v1 se rehace con `generador_aves.py` y `mapa_zonas_osmore.py`. Decisiones y pendientes: `notas/historial-y-decisiones.md`.

- **Canva (2026-12-28):** v7 con la letra corregida: https://www.canva.com/d/9teqeiFF1rWOHax (diseño `DAHfAgVjfvw`, 42 páginas). Las dos importaciones anteriores tienen los textos desfasados y no se tocaron. En Canva no viajan las transiciones de PowerPoint igual.
