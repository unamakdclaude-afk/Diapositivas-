# Flujo: video final de ≤ 30 s en «papel recortado 3D» (pedido de Daniel, 2026-12-15)

> ¿Pidieron un video **3D de verdad** (maqueta con cámara)? Ver `flujo-video-3d.md`.

Al final de cada presentación va un video corto (≤ 30 s, sin audio) con estilo de papel recortado y maqueta física
que explica **un** ejemplo o proceso de lo expuesto, para que el público lo recuerde.
Herramienta: `plantillas/video-papel/` (motor propio, guion JSON). Ejemplo: SINANPE, «¿Cómo nace un área protegida?».

## Por qué motor propio y no Blender
- **Tiempo**: el contenedor no tiene GPU; Blender (Cycles/Eevee) tarda minutos por segundo de video en CPU y hay que
  instalarlo (~300 MB). El motor propio dibuja 885 fotogramas 1080p en **~1 min** con 4 CPU (Pillow + numpy + ffmpeg).
- **Tokens**: un video nuevo es un JSON de ~60 líneas; con Blender habría que escribir y depurar scripts `bpy` largos
  (escena, luces, cámara, materiales) y revisar renders lentos.
- **Control del estilo**: textura de papel, borde blanco de recorte, canto 3D, sombra suave, despliegue en perspectiva y
  parallax están en la biblioteca; el resultado es siempre «maqueta de papel», no 3D genérico.
- Blender solo valdría la pena para algo que el motor no hace (objetos 3D reales que giran 360°, agua, partículas).

## Cómo hacer el video de cualquier tema
1. **Elegir 1 solo proceso o ejemplo del deck**: el que más preguntarían en el examen (pasos de un trámite, ciclo,
   cadena causa → efecto, antes/después). Si el tema tiene variantes (ANP / ACR / ACP), una escena por variante.
2. **4-5 escenas, ≤ 30 s en total**: portada con pregunta (3 s) → 2-3 escenas de proceso (6-8 s cada una) →
   cierre con la idea para recordar + «Tema · Curso · UNAM» (3-5 s).
3. **Textos**: ≤ 6 palabras por pieza; títulos ≥ 56 px, pasos ≥ 40 px, notas ≥ 28 px (se lee en proyector).
   Debe entenderse **sin audio**: verbos claros («propone», «evalúa», «gestiona»), pasos numerados y flechas.
4. **Datos reales y verificados**: cada escena lleva un ejemplo real (lugar + año) y su norma/fuente en la nota.
   Nada inventado; si no se pudo verificar, no entra (o se marca `[SIN VERIFICAR]` en notas, nunca en el video).
5. Escribir el guion copiando `plantillas/video-papel/ejemplos/sinanpe.json`; revisar con `--previa`; render final con
   `--hoja` (hoja de contacto de 10 fotogramas). Guardar en `proyectos/<p>/entregables/Video_<TEMA>_v1.mp4` y el
   guion en `proyectos/<p>/notas/`.
6. Entregar el mp4 en el chat y anotarlo en el README del proyecto; en la guía de exposición, decir qué comentar
   mientras corre (o dejarlo correr en silencio).

## Paleta y estilo (por defecto: «Grafito y bosque»)
- Papel claro #F4F2EC / #ECE8DF; tinta grafito #1E1E1E y #4A4F55; acento verde bosque #2F5D46; secundarios verde
  salvia #7E9C83 y verde oliva #5E6E2A; violeta #5B4B8A solo si hace falta distinguir algo; mar #3F6B66.
- **Máximo 2 acentos por escena.** Prohibido azul vivo, rojo, granate, naranja, ámbar, dorado, ocre, coral,
  terracota y amarillo (el motor los rechaza).
- Nada de estética «IA»: sin gradientes neón, brillos, destellos ni íconos genéricos (foco, engranaje). Todo debe
  parecer papel cortado a mano: textura, borde blanco, canto, sombra suave, cinta adhesiva.
- Movimiento sobrio: piezas que se despliegan de plano a vertical, flechas que salen de detrás, cámara con deriva
  lenta. Sin giros bruscos ni transiciones llamativas.

## Checklist de calidad (antes de entregar)
- [ ] Dura ≤ 30 s; 1920x1080, 30 fps, H.264 yuv420p (`ffprobe`); peso < 15 MB.
- [ ] Hoja de contacto revisada (abrirla y mirarla): ningún texto cortado, encimado ni fuera de pantalla
      (la cámara se mueve ±30 px: dejar ≥ 90 px de margen).
- [ ] Cada pieza ≤ 6 palabras; sin viudas («la» sola en una línea); legible en miniatura.
- [ ] Cada escena queda quieta y completa ≥ 2 s antes de plegarse (tiempo de lectura).
- [ ] Máximo 2 acentos por escena y ningún color prohibido.
- [ ] Datos y normas verificados (los mismos del deck); el ejemplo local (Ilo/Moquegua) si existe.
- [ ] Mapas propios (silueta aproximada dibujada por nosotros), no copiados.
- [ ] Música solo si es libre (CC0/CC BY) y con crédito; por defecto, sin audio.

## Limitaciones conocidas del motor
- «3D» falso (2,5D): perspectiva de cada pieza al desplegarse, canto y sombras; no hay objetos que giren 360°.
- Las piezas en reposo se pegan en píxeles enteros; la suavidad del movimiento la da la cámara (subpíxel).
- La silueta del Perú es aproximada (a mano en lon/lat): sirve de ilustración, no de cartografía.
