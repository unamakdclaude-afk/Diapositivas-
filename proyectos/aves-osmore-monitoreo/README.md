# Aves en la desembocadura del río Osmore, Ilo

- Curso: Gestión Ambiental (UNAM, Ing. Ambiental, Ilo). Integrantes y docente: en la portada del deck.
- Pidió: sbx, 2026-12-22: «diapositivas de esto separado para 4 personas y un video en 3d… 10 de 10».
- Fuente única de datos: informe final del grupo (`Informe_Final_Aves_Osmore_2026.pdf`). **El PDF no está en el repo** porque trae códigos de estudiante y el repo es público; pedirlo a sbx.
- Estado: **v3 en preparación** (2026-12-22). sbx rechazó la v2: «no están los 4 turnos, qué se vio en cada uno… sigue bien el informe, divídelo en 3 partes y hazlo formal pero con estilo informal». Muestra de los 4 turnos en `notas/v3-formal/`; falta su sí. La v2 «afiche chicha» quedó entregada antes. La v1 (Source Sans, fondo claro) fue rechazada por sbx: «muy beige… sigue viéndose IA». Está en `entregables/v1/`.

## Entregables (`entregables/`)
| Archivo | Qué es |
| --- | --- |
| `Aves_Osmore_v2.pptx` / `.pdf` | 19 diapositivas (18 = video a pantalla completa, 19 = referencias) |
| `Video_3D_laguna_Osmore_v2.mp4` | Maqueta 3D con los colores del afiche, 29,6 s, sin audio; un ave por cada ave contada |
| `Guia_exposicion_y_estudio_Aves_v2.docx` / `.md` | Qué dice cada una de las 4 personas, preguntas del profesor, recortes, glosario y práctica |
| `Letras_para_instalar.zip` | Shrikhand y Barlow (licencia OFL). Sin ellas PowerPoint cambia la letra y los textos se mueven |

Reparto: P1 = 1–4 y 18 · P2 = 5–8 · P3 = 9–12 · P4 = 13–16 · la 17 la cierran los cuatro. Unos 15 minutos. En las diapositivas no aparece quién expone.

## Rehacer la v2
Instalar antes las letras de `material-de-apoyo/fuentes/` en `~/.fonts` (`fc-cache -f`).
```
cd notas
python3 v2-chicha/generador_chicha.py ../entregables/Aves_Osmore_v2.pptx ../entregables/Video_3D_laguna_Osmore_v2.mp4 v2-chicha/portada_video.jpg
python3 hacer_guia.py ../entregables/Aves_Osmore_v2.pptx ../entregables/Guia_exposicion_y_estudio_Aves_v2
python3 v2-chicha/mapas_chicha.py ../material-de-apoyo/mapas      # mapas de la 4 y la 10
```
- Notas del orador: `v2-chicha/notas_orador.json`; referencias: `v2-chicha/referencias.txt`.
- Aves recortadas: `material-de-apoyo/recortes-aves/` (se hacen con `recortar_aves.py` y `contorno_aves.py`).
- Video: `v2-chicha/video/` reemplaza la escena de `video-3d/`; pasos en `conocimiento/flujo-video-3d.md`.
- La v1 se rehace con `generador_aves.py` y `mapa_zonas_osmore.py`. Decisiones y pendientes: `notas/historial-y-decisiones.md`.
