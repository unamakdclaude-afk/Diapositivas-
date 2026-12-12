# Catálogo de estilos (27 del formulario «Diapositivas pro hacker smurf»: 6 clásicos, 16 temáticos, 5 informales)

Vistas previas: `plantillas/formulario-pedido/estilos/estilo_<clave>.jpg` (generadas con `plantillas/formulario-pedido/generar_estilos.py`).
Todos cumplen la receta: fotos reales, mínimo 1 imagen por diapositiva, franja UNAM (salvo que el pedido diga logos «no» o «portada»),
sin cajas redondeadas ni círculos con íconos. El campo `estilo` del pedido trae la clave; «auto» = elegir según el tema.

| Clave | Nombre | Fondo | Títulos | Acento | Fuentes (título / texto) | Encabezado | Para qué temas |
| --- | --- | --- | --- | --- | --- | --- | --- |
| sobrio | Sobrio UNAM | #FFFFFF | #1F3864 | #1F3864 | Poppins / Poppins | blanco + línea gris | cualquiera |
| oceano | Océano | #F2F8FC | #00578F | #00578F | Montserrat / Montserrat | blanco + línea gris | agua, costa, pesca |
| noche | Noche | #0D1B2A | #FFFFFF | #7FD1FF | Poppins / Poppins | blanco con logos | salas oscuras |
| bosque | Bosque | #FFFFFF | #1B5E20 | #2E7D32 | Source Sans 3 / Source Sans 3 | blanco + línea gris | biodiversidad, ANP |
| tierra | Tierra | #FAF7F2 | #5D4037 | #8D6E63 | Merriweather / Source Sans 3 | blanco + línea gris | suelos, geología, minería |
| hueso | Hueso | #FFFEF7 | #0E4768 | #0E4768 | Poppins / Poppins | blanco + línea gris | cualquiera (estilo Ref A) |
| editorial | Editorial | #FFFFFF | #1A1A1A | #B23A1E | Lora / Source Sans 3 | logos sobre blanco, foto a media página izq. | impacto, casos |
| granate | Granate | #FFFFFF | #FFFFFF sobre banda #8E1B2C | #8E1B2C | Oswald / Source Sans 3 | blanco + banda granate con título | salud, toxicología |
| tecnico | Técnico | #FFFFFF | #111111 | #E0603A (números) | Montserrat / Montserrat | blanco + línea negra | datos, monitoreo (fotos numeradas → resultado) |
| lila | Lila académico | #F0EEFC | #3F3A8C | #5B52C7 | Poppins / Poppins | blanco + línea gris | cualquiera |
| turquesa | Turquesa costero | #FFFFFF | #FFFFFF sobre banda #0F7C8C | #0F7C8C | Montserrat / Montserrat | blanco + banda turquesa | costa, Ilo |
| industrial | Industrial | #263238 | #1A1A1A sobre banda #F2B705 | #F2B705 | Oswald / Source Sans 3 | blanco + banda amarilla | industria, contaminación |

Fuentes para generar vistas o PDF locales: `npm pack @fontsource/<nombre>` (los .woff sirven en Pillow). En PPTX/Canva usar el
nombre de la fuente; en Canva todas existen.

## Agregados 2026-12-12: 10 temáticos + 5 informales
| Clave | Nombre | Fondo | Títulos | Acento | Fuentes | Detalle / motivo | Temas |
| --- | --- | --- | --- | --- | --- | --- | --- |
| desierto | Desierto costero | #FFFFFF | #3E2F16 sobre banda #D9C49A | #B07D2B | Montserrat / Source Sans 3 | olas de arena finas al pie | costa desértica, Moquegua, Ilo |
| lomas | Lomas | #EEF2EF | #3D5A47 | #5F7F6A | Nunito / Nunito | – | lomas costeras, ecosistemas frágiles |
| aire | Aire | #EAF4FC | #1565C0 | #1E88E5 | Nunito / Nunito | – | calidad del aire, clima |
| solar | Energía solar | #FFFFFF | #1A1A1A sobre banda #F9A825 | #F9A825 | Montserrat / Montserrat | – | renovables |
| reciclaje | Reciclaje | #FFFFFF | #FFFFFF sobre banda #455A64 | #7CB342 | Nunito / Nunito | – | residuos sólidos |
| laboratorio | Laboratorio | #FFFFFF | #283593 | #00ACC1 | Source Sans 3 / Source Sans 3 | cuadrícula tenue #EEF1FA | química, métodos |
| cartografia | Cartografía | #F6F7F2 | #2F4F4F | #C0392B | Merriweather / Source Sans 3 | curvas de nivel #D7DCCD | SIG, mapas, cuencas |
| glaciar | Glaciar | #F5FAFD | #FFFFFF sobre banda #4A90A4 | #4A90A4 | Montserrat / Montserrat | – | montaña, recursos hídricos |
| agricola | Agrícola | #FFFFFF | #556B2F | #C9A227 | Merriweather / Source Sans 3 | – | riego, cultivos |
| salud | Salud pública | #FFFFFF | #B71C1C sobre banda #ECEFF1 | #C62828 | Montserrat / Source Sans 3 | – | epidemiología, riesgos |

**Informales** (siguen la receta: fotos reales, letra legible ≥ 18 pt, créditos):
| Clave | Nombre | Fondo | Títulos / texto | Acento | Fuentes | Detalle |
| --- | --- | --- | --- | --- | --- | --- |
| pizarra | Pizarra | #2F4F3A, marco #7A5230 | #F4F1E8 | #FFD54F | Caveat / Caveat | logos sobre recuadro claro; foto con borde claro |
| cuaderno | Cuaderno | #FFFFFF, renglones #CFE0F5, margen #F08A8A | #1A3A8A / #222222 | #C62828 | Patrick Hand | foto pegada inclinada 3° con cinta #F6E58D |
| pop | Pop | #FFD23F | #111111 | negro sobre amarillo | Bebas Neue / Nunito Bold | foto con marco negro grueso, etiquetas P1–P3 en bloque negro |
| polaroid | Polaroid | #E9E1D3 | #3B2F2A | – | Caveat / Nunito | 3 fotos tipo instantánea, leyenda a mano, giros −4°/2°/−2° |
| smurf | Hacker smurf | #0B0F14 con líneas de escaneo | #4FC3F7 / #D8F3FF | #39FF14 | JetBrains Mono | línea de comando arriba, foto con borde #4FC3F7 |
