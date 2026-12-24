# Video 3D con letra a mano (versión de la v5)
Igual que `notas/video-3d/`, sin beige y con Caveat Brush. Copiar estos archivos junto a los de `notas/video-3d/` (usa los mismos `node_modules/three`) y `caveat-brush.ttf` (`plantillas/generador-pptx/fuentes/`).
`for i in 0 1 2 3; do node render_plu.js cuadros 30 $i 4 & done; wait` y luego `ffmpeg -framerate 30 -pattern_type glob -i 'cuadros/*.jpg' -c:v libx264 -crf 30 -pix_fmt yuv420p salida.mp4`.
