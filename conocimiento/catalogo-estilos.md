# Catálogo de estilos (los 12 del formulario «Diapositivas pro hacker smurf»)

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
