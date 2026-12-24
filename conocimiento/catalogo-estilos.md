# Catálogo de estilos (27 del formulario «Diapositivas»: 6 clásicos, 16 temáticos, 5 informales)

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

## Ampliación 2026-12-12: 50 diseños para la UNAM y 10 para la UCSG
Código: `plantillas/formulario-pedido/disenos_extra.py` (motivos y layouts), llamado desde `generar_estilos.py`
(`UNI=ucsg` genera los de Medicina en `estilos_ucsg/` con imágenes médicas de ejemplo).

**UNAM – 50** = 12 clásicos + 21 temáticos + 17 informales.
| Clave | Grupo | Fondo / títulos / acento | Fuentes | Detalle |
| --- | --- | --- | --- | --- |
| cobalto | clásico | #FFFFFF / #1D3FBB / #1D3FBB | Raleway | – |
| esmeralda | clásico | banda #046C4E con título blanco | Raleway | – |
| grafito | clásico | #F4F4F4 / #2B2B2B / coral #FF5A36 | DM Serif Display / Source Sans 3 | – |
| indigo | clásico | foto de fondo + velo #141846 / blanco / #FFD166 | Playfair Display / Source Sans 3 | portada o diapositivas de impacto |
| minimal | clásico | #FFFFFF / #111111 / #1F3864 | EB Garamond / Source Sans 3 | línea negra bajo la franja |
| arena_carbon | clásico | #F2EFE9, banda #222222 / #F2EFE9 / #C27C3A | Anton (MAYÚSCULAS) / Source Sans 3 | – |
| humedal | temático | #FFFFFF / #2F6F73 / #8FB339 | Nunito | juncos al pie |
| mineria | temático | banda #3A3A3A con título #F4C542 / #D4A017 | Oswald / Source Sans 3 | montañas al pie |
| pesca | temático | #0B2D4F / blanco / #FFB703 | Montserrat | burbujas |
| volcan | temático | #FFFFFF / #7A2E1F / #E85D04 | Merriweather / Source Sans 3 | silueta de volcán |
| urbano | temático | #F5F5F5 / #263238 / #00897B | Raleway | siluetas de ciudad bajas |
| acuarela_mar | informal | #EEF7FB / #0B4F7C / #1D7FB8 | Fredoka | acuarela azul + corales (Ref C) |
| floral | informal | #FFFFFF / #2F5D3A / #5A8F5F | Playfair Display / Raleway | ramas de hojas en esquinas (Ref A) |
| garabatos | informal | #DFF1EA / #1F4D45 / #2A9D8F | Quicksand | garabatos + cinta (Ref G) |
| papel_kraft | informal | #E3CFA6 / #4A3422 / #7A4B2A | Patrick Hand | foto pegada inclinada (Ref G) |
| manchas_rosa | informal | #FFFFFF / #B0304A / #E05B7A | Raleway | manchas rosadas (Ref G/E) |
| marco_pastel | informal | #FDF8F2 / #3C3A6E / #8E7CC3 | Caveat / Nunito | marco dibujado (Ref M) |
| noche_estrellas | informal | #1D2433 / #F6D365 / #F6D365 | Caveat / Nunito | estrellas y luna (Ref M) |
| ondas_beige | informal | #F3ECE3 / #5A3E2B / #A0704C | EB Garamond / Source Sans 3 | ondas suaves (Ref M) |
| globulos | informal | #8E0F1D / blanco / #FFC2C8 | DM Serif Display / Source Sans 3 | glóbulos en los bordes (Ref M) |
| cuaderno_rosa | informal | #FDE4E8 / #C2185B / #E91E63 | Patrick Hand | punteado + cinta (Ref M) |
| pitch_verde | informal | #12352A / #F1E9D2 / #9CCC65 | Anton (MAYÚSCULAS) / Source Sans 3 | punteado (Ref L, Daniel) |
| diagonal | informal | #FFF4F5, banda #8E1B2C + #E7A3AD | Oswald / Source Sans 3 | bandas diagonales (Ref F) |

**UCSG Medicina** = los mismos 50 diseños (solo cambian el emblema UCSG y las imágenes de ejemplo) + 3 propios. Primera idea (reemplazada): 10 = 5 formales (sobrio_ucsg #FFFFFF/#8A1C2B Poppins; clinico banda #0D47A1 + #00897B Raleway; editorial;
tecnico; radiologia #0B0F19/blanco/#4FC3F7 con borde celeste en la imagen) + 5 informales (pizarra, cuaderno_rosa, garabatos,
manchas_rosa, polaroid).

## Distribuciones de los 21 temáticos (2026-12-12)
Cada temático mantiene su paleta y fuentes, pero ahora tiene su propia distribución (`layouts_tematicos.py`):
foto_completa: oceano, glaciar, industrial · arbol: bosque, granate, urbano · mosaico: lomas, laboratorio, pesca ·
foto_arriba: desierto, humedal · mapa_puntos: aire, cartografia, mineria · secuencia: turquesa, reciclaje ·
comparacion: agricola, salud · grafico: tierra · tabla: solar · acercamiento: volcan (antes «dato_grande», eliminado el 2026-12-22).
Al hacer un deck real con un temático, usar su distribución en las diapositivas clave y alternar con las otras (ver receta 1f).

## Afiche chicha (informal, 2026-12-22, aprobado por sbx)
Cartel de concierto peruano. Modelo: `proyectos/aves-osmore-monitoreo/notas/v2-chicha/generador_chicha.py`.
- **Colores:** negro #0B0B0D, amarillo #FFE500, fucsia #FF2D92, verde limón #B4FF1F, turquesa #19E3CB, blanco. Cada diapositiva cambia el fondo.
- **Letra:** Shrikhand (títulos y cifras, con sombra dura desplazada = el mismo texto dos veces) y Barlow Bold (texto). Entregar las letras con el deck.
- **Recursos:** rayos detrás de recortes de fotos reales con borde blanco, franjas diagonales, foto a sangre, un dibujo por cada unidad contada.
- **Cuidado:** fucsia sobre negro solo en letra grande; logos sobre placa blanca; máximo dos ideas por diapositiva, porque el color ya pesa. **Ya usado en Aves del Osmore: no repetirlo con sbx sin que lo pida.**

## Formal con color por unidad (2026-12-22, aprobado por sbx)
Para exponer un informe propio con varias unidades (monitoreos, estaciones, tratamientos). Modelo: `proyectos/aves-osmore-monitoreo/notas/v3-formal/generador_v3.py`.
- **Fondo** blanco puro; negro #141414 solo en aperturas de parte. **Un color fijo por unidad** (#FFC61A, #19C9B5, #A8E01E, #F0287F) en todo el deck; ese color no se usa para nada más.
- **Letra:** Bricolage Grotesque Bold 36 (títulos), Shrikhand (cifras), Barlow Bold (texto, ≥ 18 pt). Entregar las letras.
- **Orden:** partes = capítulos del informe; una diapositiva por unidad y recién después la comparación. Si la comparación usa menos datos que las unidades (294 → 156), decirlo en el subtítulo.
- **Imágenes:** recortes reales con borde blanco, fotos a sangre, un dibujo por unidad contada.

## 15 informales nuevos (2026-12-22): UNAM 65, UCSG 68
Código: `plantillas/formulario-pedido/informales_html.py` (HTML → imagen). Fuentes en @fontsource. Sin números gigantes.
| Clave | Idea | Letra | Sirve para |
| --- | --- | --- | --- |
| comic | 3 viñetas inclinadas, globo, trama | Bangers | contar un caso |
| fanzine | rosa, fotos fotocopiadas y rasgadas | Archivo Black + Special Elite | denuncia, problema |
| chicha | negro y neón, rayos | Shrikhand + Barlow Condensed | portada, comparación (ya usado en Aves v2) |
| periodico | portada de diario, fotos b/n | Old Standard TT | contexto, noticia |
| corcho | fotos con chinches e hilo rojo | Kalam | relaciones causa–efecto |
| chat | mensajes con fotos | Nunito Sans | preguntas y respuestas |
| album | figuritas numeradas y una que falta | Luckiest Guy + Barlow Condensed | especies, equipos, clasificación |
| videojuego | niveles, foto pixelada, barra | Press Start 2P + VT323 | etapas |
| mercado | cartulina fosforescente | Permanent Marker | propuestas, lista |
| combi | ruta con paraderos | Luckiest Guy + Barlow Condensed | recorridos, procesos |
| plumon | foto completa con flechas a mano | Permanent Marker | explicar una imagen |
| pelicula | foto oscura completa | Barlow Condensed | portada, cierre |
| vhs | pantalla con líneas | VT323 | video, antecedentes |
| meme | 2 fotos y 2 frases | Archivo Black | antes y después |
| stickers | objetos recortados con borde | Archivo Black | presentar elementos |

En un deck real estas vistas son solo una diapositiva: mantener letra y color, y **cambiar la composición en cada una** (regla n.º 1).

## 15 formatos informales más (2026-12-24): UNAM 80 diseños, 47 informales
Código: `plantillas/formulario-pedido/informales2_html.py` (HTML → imagen, con datos y fotos reales de las aves). En el formulario, «Informales» es ahora el primer grupo. En la pestaña UCSG todavía no están (faltan ejemplos médicos). Son vistas: la versión PPTX se arma cuando se elige.
| Clave | Formato | Letra | Usarlo para |
| --- | --- | --- | --- |
| plumon (renovado) | foto completa rayada | Caveat Brush | explicar una foto, proponer algo en el lugar |
| ranking | filas de más a menos | Archivo Black | clasificar por cantidad o gravedad |
| boleta | ticket de bodega con total | Courier Prime | conteos, presupuestos |
| cancha | pizarra táctica | Staatliches + Barlow Condensed | actores y problemas |
| escaleras | serpientes y escaleras | Titan One | camino con ayudas y tropiezos |
| cartas | tres fichas con datos | Archivo Black | comparar tres cosas |
| sebusca | cartel con tiritas | Archivo Black | una especie, un contaminante |
| ventanas | PC de los noventa | VT323 | un error y su corrección |
| pasaporte | sellos por fecha | Share Tech Mono + Staatliches | salidas de campo, cronograma |
| noticiero | pantalla partida y titular | Barlow Condensed | antes y ahora |
| crucigrama | términos cruzados | Archivo Black | glosario |
| casete | lado A y lado B | Caveat Brush | índice |
| historias | tres pantallas de celular | Archivo Black + Nunito Sans | secuencia, pregunta al público |
| busca | foto grande y objetos por hallar | Titan One | que el público participe |
| trivia | pregunta con cuatro opciones | Barlow Condensed | balotario, cierre |
| posiciones | tabla de campeonato | Barlow Condensed | tabla de datos comparada |
