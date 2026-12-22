# Aves en la desembocadura del río Osmore, Ilo

- Curso: Gestión Ambiental (UNAM, Ing. Ambiental, Ilo). Integrantes y docente: en la portada del deck.
- Pidió: sbx, 2026-12-22: «diapositivas de esto separado para 4 personas y un video en 3d… 10 de 10».
- Fuente única de datos: informe final del grupo (`Informe_Final_Aves_Osmore_2026.pdf`). **El PDF no está en el repo** porque trae códigos de estudiante y el repo es público; pedirlo a sbx.
- Estado: **v3 entregada** (2026-12-22): «formal con estilo informal», 33 diapositivas en tres partes que siguen el informe, con una diapositiva por monitoreo. sbx aprobó el estilo sobre una muestra; falta su opinión del deck completo. Rechazadas antes: v1 (beige, «se ve IA») y v2 «afiche chicha» («no están los 4 turnos»). Están en `entregables/v1/` y `v2/`.

## Entregables (`entregables/`)
| Archivo | Qué es |
| --- | --- |
| `Aves_Osmore_v3.pptx` / `.pdf` | 33 diapositivas (32 = video a pantalla completa, 33 = referencias) |
| `Video_3D_laguna_Osmore_v2.mp4` | Maqueta 3D, 29,6 s, sin audio; un ave por cada ave contada (es el mismo de la v2) |
| `Guia_exposicion_y_estudio_Aves_v3.docx` / `.md` | Qué decir en cada diapositiva, reparto para 3 o 4 personas, preguntas, recortes, glosario y práctica |
| `Letras_para_instalar.zip` | Bricolage Grotesque, Shrikhand y Barlow (licencia OFL). Sin ellas PowerPoint cambia la letra y los textos se mueven |

Partes: 1 = 1 a 9 (lugar y método) · 2 = 10 a 21 (resultados; 12 a 15 = un monitoreo cada una) · 3 = 22 a 33 (discusión, propuestas, video). Unos 15 minutos.

## Rehacer la v3
Instalar antes las letras de `material-de-apoyo/fuentes/` en `~/.fonts` (`fc-cache -f`).
```
cd notas/v3-formal
python3 generador_v3.py ../../entregables/Aves_Osmore_v3.pptx ../../entregables/Video_3D_laguna_Osmore_v2.mp4 ../v2-chicha/portada_video.jpg
python3 hacer_guia.py ../../entregables/Aves_Osmore_v3.pptx ../../entregables/Guia_exposicion_y_estudio_Aves_v3
python3 mapa_y_gallineta.py      # mapa del rayador y recorte de la gallineta
```
- Notas del orador: `v3-formal/notas_orador.json`; referencias: `v3-formal/referencias.txt`.
- Aves recortadas: `material-de-apoyo/recortes-aves/`. Video: `notas/v2-chicha/video/`. La v2 se rehace con `notas/v2-chicha/generador_chicha.py`.
- La v1 se rehace con `generador_aves.py` y `mapa_zonas_osmore.py`. Decisiones y pendientes: `notas/historial-y-decisiones.md`.
