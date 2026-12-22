# Flujo: video 3D de verdad (maqueta) para cerrar un deck

Usarlo cuando la persona pida «video en 3D» o cuando el tema sea **un lugar que cambia** (laguna, cuenca, planta). Para un proceso con pasos sigue sirviendo el papel recortado (`flujo-video-papel.md`).
Ejemplo completo: `proyectos/aves-osmore-monitoreo/notas/video-3d/` (sbx, 2026-12-22).

## Qué lo hizo funcionar
- **Un objeto por cada dato**: 328 aves dibujadas = 328 contadas. El 3D muestra el dato, no lo decora.
- Una pregunta al inicio, el cambio en medio y la respuesta al final; ≤ 30 s, sin audio.
- Lo que no se midió se rotula **«Recreación»** en la propia escena; al final, «Maqueta sin escala» y el margen de error.
- El video va **a pantalla completa** en el deck, con los logos dentro. La imagen de portada es la pregunta, no el final.
- La misma maqueta da imágenes fijas para el deck (la franja de protección de la diapositiva 15).

## Pasos
1. `npm i three@0.170` en el scratchpad (no en el repo) y copiar `escena.html`, `escena.js`, `render.js`.
2. `escena.js` define `cuadro(t)`: el tiempo entra como número, nunca usar el reloj. Así cada cuadro sale igual.
3. Probar pocos cuadros: `node render.js prueba 30 0 1 2.4,9,22` y mirarlos.
4. Render en 4 procesos: `for k in 0 1 2 3; do node render.js full 30 $k 4 & done; wait` (888 cuadros ≈ 5 min, sin tarjeta gráfica). Lanzarlo en segundo plano.
5. **Corregir un rótulo no obliga a rehacer todo**: mover los cuadros de ese tramo y volver a lanzar; solo dibuja los que faltan (132 cuadros ≈ 1 min).
6. Unir y poner logos: `ffmpeg -framerate 30 -i full/f%04d.jpg -i placa_logos.png -filter_complex "[0][1]overlay=1622:24" -c:v libx264 -b:v 3600k -pix_fmt yuv420p -movflags +faststart video.mp4` (≈ 13 MB).

## Revisar siempre
- Los rótulos no tapan objetos ni tocan los logos (dejar libre x > 1600, y < 150), y su línea termina en lo que nombran, no en una persona.
- De noche se debe seguir viendo todo en un proyector.
- La cuenta de objetos (`CONTEO`) coincide con la fuente.
