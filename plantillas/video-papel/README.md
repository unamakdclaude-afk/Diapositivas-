# Video «papel recortado 3D» (≤ 30 s) para cerrar cada exposición

Motor propio y ligero (`motor.py`): Python + Pillow + numpy dibujan cada fotograma y ffmpeg los codifica.
No usa Blender (ver el porqué en `conocimiento/flujo-video-papel.md`). El video del SINANPE (29,5 s) se renderiza
en **~1 min** con 4 CPU y pesa **~7 MB**.

## Requisitos
- Python 3 con `Pillow` y `numpy` (`pip install pillow numpy`), y `ffmpeg` en el PATH.
- La letra se toma sola de `conocimiento/tipografia/source-sans-3/` (Source Sans 3).

## Hacer un video nuevo (3 pasos)
1. Copiar `ejemplos/sinanpe.json` a `proyectos/<proyecto>/notas/guion_video.json` y cambiar los textos
   (un guion = lista de escenas; reglas de contenido en `conocimiento/flujo-video-papel.md`).
2. Revisar fotogramas sueltos antes del render completo (tarda segundos):
   ```bash
   python3 plantillas/video-papel/motor.py proyectos/<p>/notas/guion_video.json --previa 2,6,12,20 --dir-previa /tmp/previa
   ```
3. Render final + hoja de contacto:
   ```bash
   python3 plantillas/video-papel/motor.py proyectos/<p>/notas/guion_video.json \
     proyectos/<p>/entregables/Video_<TEMA>_v1.mp4 --hoja proyectos/<p>/entregables/Video_<TEMA>_v1_fotogramas.jpg \
     --tiempos 1,4,7,10,13,16,19,22,25,28
   ```
   Salida: 1920x1080, 30 fps, H.264 yuv420p, `+faststart`, sin audio. `--crf` (22 por defecto) baja o sube el peso.

## Guion (JSON)
```json
{
  "fondo": "papel",          // color del papel de fondo (nombre de la paleta o #hex)
  "camara": 1.0,             // amplitud de la deriva de cámara (0 = fija)
  "musica": null,            // opcional: "ruta.mp3" o {"archivo": "...", "volumen": 0.5} (solo música libre CC0/CC BY)
  "escenas": [ ... ]         // la suma de "dur" no puede pasar de 30 s
}
```
Tipos de escena:

| tipo | Campos | Qué hace |
| --- | --- | --- |
| `portada` | `dur`, `titulo`, `subtitulo`, `acento`, `mapa` (opcional: `x`, `y`, `alto`, `mar`, `montanas` [[lon, lat, tamaño]], `alfiler` {lon, lat, texto}) | Título grande en tarjeta de papel; con `mapa` aparece el Perú de papel (silueta propia aproximada), mar en capas, montañas y alfiler. |
| `proceso` | `dur`, `etiqueta`, `titulo`, `color`, `color_flecha`, `color_ejemplo`, `pasos` [{`texto`, `nota`, `icono`}] (2-5), `ejemplo` {`titulo`, `detalle`, `rotulo`}, `fuente` | Pestaña + título; tarjetas numeradas que se despliegan una a una unidas por flechas de papel; etiqueta del ejemplo real pegada con cinta; nota de la fuente abajo a la derecha. |
| `criticidad` | `dur`, `etiqueta`, `titulo`, `color`, `color_barra`, `panel_titulo`, `criterios` [{`texto`, `peso`}], `bandas` [{`nombre`, `texto`, `rango`, `color`}], `mapa` {`x`, `ancho`, `alto`, `mar`, `costa` [[fx, fy]], `rio` [[fx, fy]], `mar_texto`, `rotulos` [{`texto`, `x`, `y`}], `puntos` [[fx, fy, banda]], `nota`}, `fuente` | Índice ponderado: mapa de papel **ilustrativo** (costa y río en fracciones 0-1 de la caja, puntos coloreados por banda que aparecen uno a uno, flecha del norte, nota «Ejemplo ilustrativo») + panel de pesos con barras proporcionales + fichas de bandas. Ejemplo: matriz de criticidad de GeoBotaderos. |
| `cierre` | `dur`, `linea1`, `linea2`, `icono` (o `rotor: true` + `giro`), `acento`, `pie`, `salida` | Mensaje para recordar + franja de pie (curso · universidad). |
| `flujo` | `dur`, `etiqueta`, `titulo`, `color`, `color_perdida`, `etapas` [{`texto`, `valor`, `nota`, `icono`, `magnitud`}] (2-4), `perdidas` [{`texto`, `dx`}], `sello` {`titulo`, `texto`, `x`, `y`, `diam`}, `fuente`; opcionales `y_banda`, `grosor`, `y_perdida` | Cadena de energía (Sankey de papel): banda cuyo grosor es proporcional a `magnitud`, tarjetas con el valor de cada etapa y cintas grises que bajan con la causa de cada pérdida. Ejemplo: turbina (7,63 W → 1,91 W → ≈ 4 mW). |
| `medidor` | `dur`, `etiqueta`, `titulo`, `color`, `figura` {`icono`, `texto`}, `medidores` [{`titulo`, `nota`, `valor`, `maximo`, `texto_valor`, `texto_max`}] (1-3), `fuente` | Lo medido frente a la meta: figura grande (p. ej., LED apagado) y barras cuya pista completa es la meta y cuyo relleno es lo logrado. |

`portada` acepta `figura: {"tipo": "turbina", x, y, radio, suelo, giro, colores, x_viento, viento: [[y, largo, fase]]}` (rotor
de Arquímedes de papel que gira sobre su poste, con corrientes de viento) y `x_titulo`. `Pieza(..., giro=grados_por_s)` hace girar
cualquier pieza sobre su centro; el modo `cortina` la revela de arriba abajo.

Opciones extra de `proceso` (todas opcionales; sin ellas se ve igual que el SINANPE): `numerar: false` (tarjetas sin
número, para productos que no son pasos), `flechas: false` (sin flechas; separación 64 px), `ancho_util` (ancho total
de la fila de tarjetas), `separacion`, `y_titulo` (58 por defecto; 90 respeta el margen), `y_fuente` y
`margen_fuente` (posición de la nota de fuente; por defecto 1000 y 70).

Íconos de papel disponibles: `expediente`, `personas`, `lupa`, `decreto`, `documento`, `arbol`, `edificio`, `casa`,
`etapas`, `montana`, `celular` (registro en campo con alfiler), `mapa` (mapa plegado con ruta y puntos), `datos` o `capas`
(capas SIG apiladas, base GeoPackage), `rotor`, `viento`, `motor`, `led` (apagado), `polaridad`, `acople`, `poleas`, `multimetro`. Para uno nuevo, agregar un bloque en `icono()` (capas de papel en una caja de 200x200).

## Paleta por defecto: «Grafito y bosque» (Daniel, 2026-12-15)
| Nombre en el guion | Color | Uso |
| --- | --- | --- |
| `papel`, `papel2`, `papel3` | #F4F2EC, #ECE8DF, #E2DDD1 | Fondo y colinas de papel |
| `grafito`, `pizarra` | #1E1E1E, #4A4F55 | Títulos y texto; piezas neutras (tarjeta o etiqueta) |
| `bosque` | #2F5D46 | Acento principal |
| `salvia`, `oliva` | #7E9C83, #5E6E2A | Secundarios (salvia sin texto blanco encima) |
| `mar` | #3F6B66 | Mar (verde azulado apagado, nunca azul vivo) |
| `violeta` | #5B4B8A | Solo si hace falta distinguir algo (rara vez) |
| `roca`, `roca_osc` | #7B7D78, #5C5E5A | Montañas, troncos |

- Máximo **2 acentos por escena** (grafito/pizarra cuentan como tinta neutra). En el SINANPE: ANP = bosque + salvia,
  ACR = oliva + salvia, ACP = salvia + bosque (tarjetas en pizarra).
- `color_prohibido()` detiene el render si el guion trae azul vivo, rojo, granate, naranja, ámbar, dorado, ocre,
  coral, terracota o amarillo.

## Biblioteca (para escenas nuevas)
- `recorte(mascara, color, borde, grosor)`: papel con textura, borde blanco de recorte y canto 3D.
- `componer(base, hijos)`: pega piezas con sombra corta (capas de papel reales).
- `Pieza(sprite, x, y, entra, dur, modo, sale, altura, prof)`: modos `popup` (se despliega de plano a vertical con
  perspectiva), `barrido`, `caida`, `escala`; `altura` controla la sombra y `prof` el parallax.
- `tarjeta_paso`, `flecha`, `etiqueta_ejemplo`, `cinta`, `pestana`, `tira_titulo`, `nota_fuente`, `MapaPeru`.
- `escribir(sprite, texto, caja, peso, tam, color)`: ajusta el tamaño a la caja y reparte las líneas parejas (sin viudas).
- Un tipo de escena nuevo = una función `escena_x(cfg) -> Escena` registrada en `TIPOS`.

## Ejemplos incluidos
- `ejemplos/sinanpe.json` → `proyectos/sinanpe-gestion-ambiental/entregables/Video_SINANPE_como_se_crea_un_area_v1.mp4`.
- `ejemplos/geobotaderos.json` (servicio en 5 etapas; usa `criticidad`, `numerar`/`flechas: false` e íconos nuevos) →
  `proyectos/geobotaderos-ilo-emprendimiento/entregables/Video_GeoBotaderos_como_trabaja_v1.mp4` (29,5 s, 7,3 MB, ~1 min de render).
- `ejemplos/turbina.json` (cadena de energía; usa `figura` turbina, `flujo`, `medidor` y cierre con `rotor`) →
  `proyectos/turbina-eolica-arquimedes/entregables/Video_Turbina_del_viento_al_LED_v1.mp4` (29,5 s, 7,2 MB, ~1 min de render).
