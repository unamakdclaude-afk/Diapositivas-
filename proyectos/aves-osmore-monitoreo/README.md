# Aves en la desembocadura del río Osmore, Ilo

- Curso: Gestión Ambiental (UNAM, Ing. Ambiental, Ilo). Integrantes y docente: en la portada del deck.
- Pidió: sbx, 2026-12-22: «diapositivas de esto separado para 4 personas y un video en 3d… 10 de 10».
- Fuente única de datos: informe final del grupo (`Informe_Final_Aves_Osmore_2026.pdf`). **El PDF no está en el repo** porque trae códigos de estudiante y el repo es público; pedirlo a sbx.
- Estado: **v1 entregada** (2026-12-22) tras las rondas del equipo revisor.

## Entregables (`entregables/`)
| Archivo | Qué es |
| --- | --- |
| `Aves_Osmore_v1.pptx` / `.pdf` | 19 diapositivas (18 = video a pantalla completa, 19 = referencias) |
| `Video_3D_laguna_Osmore_v1.mp4` | Maqueta 3D, 29,6 s, sin audio; un ave dibujada por cada ave contada |
| `Guia_exposicion_y_estudio_Aves_v1.docx` / `.md` | Qué dice cada una de las 4 personas, preguntas del profesor, recortes, glosario y práctica |

Reparto: P1 = 1–4 y 18 · P2 = 5–8 · P3 = 9–12 · P4 = 13–16 · la 17 la cierran los cuatro. Unos 15 minutos. En las diapositivas no aparece quién expone.

## Rehacer
```
cd notas
python3 generador_aves.py ../entregables/Aves_Osmore_v1.pptx ../entregables/Video_3D_laguna_Osmore_v1.mp4 video-3d/portada_video.jpg
python3 hacer_guia.py ../entregables/Aves_Osmore_v1.pptx ../entregables/Guia_exposicion_y_estudio_Aves_v1
python3 mapa_zonas_osmore.py <carpeta>      # mapa de la 4 y lámina UNAM anexa
```
Video: `notas/video-3d/`, pasos en `conocimiento/flujo-video-3d.md`. Decisiones y pendientes: `notas/historial-y-decisiones.md`.
