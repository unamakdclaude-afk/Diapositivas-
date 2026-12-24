# Aves en la desembocadura del río Osmore, Ilo

- Curso: Gestión Ambiental (UNAM, Ing. Ambiental, Ilo). Integrantes y docente: en la portada del deck.
- Pidió: sbx, 2026-12-22: «diapositivas de esto separado para 4 personas y un video en 3d… 10 de 10».
- Fuente única de datos: informe final del grupo (`Informe_Final_Aves_Osmore_2026.pdf`). **El PDF no está en el repo** porque trae códigos de estudiante y el repo es público; pedirlo a sbx.
- Estado: **v5 entregada y aprobada** por sbx (2026-12-24, «así me gusta»): informal, fotos rayadas a plumón y **transiciones de cine con un solo clic**. Datos del informe ornitológico corregido. Versiones anteriores en `entregables/v1/` a `v4/` (la v3 tiene los datos viejos del 4 de diciembre: no usarla; la v4 es la formal, con datos correctos).

## Entregables (`entregables/`)
| Archivo | Qué es |
| --- | --- |
| `Aves_Osmore_v5.pptx` | 37 diapositivas + 3 tomas que pasan solas. Necesita la letra Caveat Brush y, para las cámaras, PowerPoint 2019, 2021 o 365 |
| `Aves_Osmore_v5.pdf` | Las 37, sin animación (respaldo) |
| `Aves_Osmore_v5_como_se_ve_animado.mp4` | Imitación de las transiciones hecha aquí (`previa_cine.py`); no es una grabación de PowerPoint |
| `Video_3D_laguna_v3.mp4` | Maqueta 3D, 29,6 s, sin audio, sin beige y con letra a mano |
| `Guia_exposicion_y_estudio_Aves_v5.docx` / `.md` | Cómo se maneja el clic, qué decir, reparto para 3 o 4, preguntas, recortes, glosario y práctica |
| `Letra_para_instalar.zip` | Caveat Brush (licencia OFL) |

Partes (número del PDF): 1 = 1 a 10 · 2 = 11 a 23 (14 a 17 = un monitoreo cada una) · 3 = 24 a 37. Unos 16 minutos.

## Rehacer la v5
Instalar `plantillas/generador-pptx/fuentes/CaveatBrush-Regular.ttf`.
```
cd notas/v5-informal
INTEGRANTES="Nombre 1 · Nombre 2|Nombre 3 · Nombre 4" python3 deck_informal.py salida.pptx      # deck_a, deck_b y deck_c = partes 1, 2 y 3
python3 hacer_guia.py ../../entregables/Guia_exposicion_y_estudio_Aves_v5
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
