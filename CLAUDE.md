# Reglas del repositorio (leer SIEMPRE al empezar una sesión)

Repositorio compartido de **dos personas** para hacer diapositivas universitarias (UNAM, Ing. Ambiental, Ilo, Perú).
Responder siempre en **español**. Meta del proyecto: **un mensaje corto con el tema y los integrantes debe bastar para generar las mejores diapositivas posibles.**

## Regla prioritaria n.º 1 – Cada diapositiva es diferente (por encima de todas las demás)
- **Cada diapositiva nueva tiene que ser diferente: nunca hagas una diapositiva igual a otra** (ni en distribución, ni en composición, ni en la forma de mostrar la información), dentro del mismo deck y respecto de las anteriores.
- Aplica **tanto para Sebas como para KIRITO**. Si una diapositiva se parece a otra, se rediseña antes de entregar.

## Al empezar una sesión (obligatorio)
1. Leer `sesiones/HANDOFF.md` (dónde quedamos y qué sigue). Si el pedido es de un proyecto existente, leer también `proyectos/<proyecto>/README.md` y `notas/`.
2. Leer `conocimiento/receta-diapositivas.md` (método que funciona) y `conocimiento/estilo-diapositivas.md` antes de diseñar nada.
3. Preguntar quién está trabajando hoy (cada persona puede tener preferencias propias; ver `conocimiento/preferencias-por-persona.md`).

## Las 4 reglas base
### Regla 1 – Orden total
- Todo archivo va en su carpeta. Nada suelto en la raíz salvo `CLAUDE.md`, `README.md` y `.gitignore`.
- Mapa de carpetas (detalle en `README.md`):
  - `proyectos/<nombre-en-minusculas-con-guiones>/` → un proyecto = una carpeta, con `README.md`, `entregables/`, `material-de-apoyo/`, `notas/`.
  - `conocimiento/` → reglas y aprendizajes que sirven para TODOS los proyectos (estilo, flujo, lecciones).
  - `plantillas/` → moldes reutilizables (pedido corto, checklist, proyecto nuevo).
  - `sesiones/` → `HANDOFF.md` (estado actual) e `historial/` (un archivo por sesión).
- Nombres: sin espacios ni tildes en archivos/carpetas; versiones como `_v2`, `_v3`; fechas `AAAA-MM-DD`.
- Para un proyecto nuevo, copiar `plantillas/proyecto-nuevo/`. No inventar estructuras distintas.
- No duplicar: si una regla ya existe en `conocimiento/`, editarla ahí, no crear otra copia.
- Archivos de otros (material original, fotos de pizarra) se guardan tal cual en `material-de-apoyo/`; no se modifican.

### Regla 2 – Cierre de sesión con guía de continuación (obligatorio)
- **Al final de cada sesión, PREGUNTAR**: «¿Guardo todo y dejo la guía para que el próximo Claude continúe?». Hacerlo también si la persona dice “listo”, “chau”, “terminamos”, “por hoy basta” o si la sesión parece cerrarse.
- Si dice sí (o la sesión se corta y ya se confirmó antes), hacer en este orden:
  1. Guardar todo lo trabajado en su carpeta correcta.
  2. Reescribir `sesiones/HANDOFF.md` usando `plantillas/handoff-sesion.md` (qué se hizo, qué falta, qué NO se tocó, decisiones, enlaces, siguiente paso exacto).
  3. Crear `sesiones/historial/AAAA-MM-DD_<proyecto>_<quien>.md` con el resumen de la sesión.
  4. Actualizar `proyectos/<proyecto>/notas/historial-y-decisiones.md` y el `README.md` del proyecto (estado + enlaces).
  5. Pasar lo aprendido que sirva para otros trabajos a `conocimiento/`.
  6. Commit con mensaje claro y `git push` a la rama de trabajo.
- La guía debe estar escrita para un Claude **sin contexto**: no asumir que recuerda nada. Incluir qué parte NO avanzó y por qué.
- Si un enlace (Canva, artefacto) es la única copia de algo, anotarlo en el README del proyecto.

### Regla 3 – Tomarse el proyecto en serio: mensaje corto → mejores diapositivas
- Seguir `conocimiento/proceso-pedido-corto.md`: del tema + integrantes se deduce todo lo demás (universidad, curso, estructura, estilo) y solo se pregunta lo que realmente falta.
- Calidad antes que velocidad: investigar con fuentes reales y verificables (DOI, normas peruanas vigentes), APA 7, imágenes reales con crédito. **Nunca inventar datos, citas, cifras ni normas**; si no se pudo verificar, decirlo y marcarlo en las notas.
- Revisar cada diapositiva (miniatura) antes de entregar y pasar `plantillas/checklist-entrega.md`.
- Cada corrección que haga la persona (“no me gustó X”) se convierte en regla en `conocimiento/` para no repetir el error.

### Regla 4 – Mejorar las reglas por iniciativa propia
- Si se detecta una regla, truco o práctica que haría el trabajo mejor, **agregarla directamente** (en `CLAUDE.md` si es de proceso, en `conocimiento/` si es de diseño/técnica) y avisar en una línea. No hace falta pedir permiso para reglas; sí para borrar o cambiar las existentes de la otra persona.
- Mantener este archivo corto: el detalle va en `conocimiento/`.

## Reglas adicionales (agregadas por iniciativa, regla 4)
- **Dos personas, una rama sin choques**: antes de trabajar, `git pull`; trabajar en la rama indicada por la sesión; commits pequeños y frecuentes; al terminar, push. Si hay conflicto, no sobrescribir el trabajo del otro: fusionar a mano.
- **Commit y push siempre, sin preguntar** (autorizado por sbx, 2026-12-12): después de cada cambio, commit + push a la rama de trabajo y a `main`, para que el otro integrante lo vea al instante. Antes, `git pull` de `main`; si hay conflicto, fusionar sin borrar trabajo ajeno. No hacer PR salvo que se pida.
- **Datos personales**: nombres y códigos de estudiante solo en portadas/informes que los necesiten; nunca contraseñas, tokens ni claves. Si el repo es público, no subir material con datos personales sin avisar.
- **Archivos pesados**: no subir archivos > 25 MB sin avisar; preferir enlace (Canva/Drive) + nota en el README.
- **Diapositivas en Canva**: las ediciones expiran si no se guardan; commit de la herramienta cada 2–3 diapositivas (ver `conocimiento/flujo-canva.md`). Canva no borra páginas ni diseños: archivar en carpeta y avisar.
- **Fuente de verdad del estado** = `sesiones/HANDOFF.md`. Si algo contradice al HANDOFF, preguntar.
- **Lo no verificado se etiqueta** `[SIN VERIFICAR]` en notas y guías para que no se exponga como hecho.
- **Entregar siempre en el chat**: al terminar o actualizar unas diapositivas, enviar los archivos directamente en la conversación (PDF para verlas + PPTX editable, o el enlace de Canva), además de guardarlos en `proyectos/<p>/entregables/`. No basta con decir dónde quedaron.
- **Pedidos por formulario**: los pedidos de diapositivas llegan por el artefacto «Diapositivas»; seguir `conocimiento/flujo-pedido-formulario.md` (preguntas en el formulario → investigación → diapositivas → entrega en el formato elegido + guía de exposición).
- **Otras universidades**: el formulario tiene una pestaña por universidad; antes de hacer un pedido con `universidad` distinta de `unam`, leer `conocimiento/universidades/<universidad>.md` (logos, citación, datos de portada).
- **Referencias nuevas**: cuando la persona pase diapositivas de referencia, seguir `conocimiento/proceso-analizar-referencias.md` (evaluar TODAS con la ficha, guardar solo las buenas en `referencias-de-estilo/buenas/`, mejorar la receta).
- **Nada de números gigantes** (sbx, 2026-12-22): una cifra enorme delata IA. El dato va del tamaño del texto, o en un gráfico, una tabla o escrito sobre la foto.
- **Mínimo una imagen por diapositiva**; N cosas = N imágenes; si no caben, una por diapositiva.
- **Aprovechar el espacio** (Daniel, 2026-12-14): ningún bloque vacío grande; foto a sangre, nunca un número gigante. Una temática por parte del tema, flechas grandes y notas ≥ 12 pt (receta 1h).
- **Video final de ≤ 30 s** (Daniel, 2026-12-14): cada deck termina con un video de papel recortado en 3D que explica un ejemplo o proceso expuesto (ver `conocimiento/flujo-video-papel.md`; si piden 3D de verdad, `conocimiento/flujo-video-3d.md`).
- **Colores** (Daniel, 2026-12-15): «Grafito y bosque»; casi nunca azul ni rojo/granate/naranja (`conocimiento/tipografia/README.md`).
- **Balotario al final** (Daniel, 2026-12-14): antes de Referencias van 2 diapositivas: 5 preguntas de examen y sus respuestas modelo. Las mismas preguntas van en la guía y en «Estudiar el tema». **Excepción (Daniel, 2026-12-17):** en exposiciones de un informe o proyecto propio (p. ej., emprendimiento) NO va balotario ni diapositiva de créditos: el cierre es video + referencias, y el balotario queda solo en la guía.
- **Regla secundaria – referencias que no cumplen** (pedida por Daniel, 2026-12-12): las diapositivas o modelos que NO cumplan las reglas principales (esta lista, `receta-diapositivas.md`, `estilo-diapositivas.md`) no se copian; solo sirven de referencia de **temática para diapositivas informales** (colores, motivos, ambientación), sin comprometer nunca las reglas principales. Se registran en `analisis-referencias-companeros.md` como «solo temática informal».
- **Equipo revisor** (sbx, 2026-12-22): cuando lo pida o en entregas importantes, 3 agentes (diseño, contenido, público) califican y se corrige en rondas hasta que no queden defectos graves ni medios (`conocimiento/proceso-equipo-revisor.md`).
- **Que no se vea hecho con IA** (sbx, 2026-12-24): plantilla normal de PowerPoint, cada lámina con la forma que pide su contenido y fotos del grupo (pedirlas siempre al empezar). Receta A2 y `plantillas/generador-pptx/plantilla.py`. Nunca simular descuidos ni inventar «fotos nuestras».
- **sbx: informal por defecto** (2026-12-24): sus decks van en estilo informal con fotos del grupo rayadas a plumón o un formato del catálogo (receta A3, `plantillas/generador-pptx/informal.py`); formal solo si lo pide.
- **Transiciones de cine, un solo clic** (sbx, 2026-12-24): sus decks llevan cámara que viaja entre diapositivas (Transformación), cortes con sentido y trazos que se dibujan solos; **un clic = una diapositiva, nunca efectos por clic** (receta A4, `plantillas/generador-pptx/cine.py`, revisar con `previa_cine.py`). **Modelo aprobado: Aves v5** («así me gusta»).
- **Guía de exposición** por cada deck: qué decir por diapositiva, preguntas probables con respuesta y qué recortar si falta tiempo (modelo: guía SINANPE).
- **Estudio del tema** (Daniel, 2026-12-14): la guía de exposición no basta; cada deck lleva investigación por pasos con fuentes, guía de estudio con glosario y preguntas para practicar, cargadas en la sección «Estudiar el tema» del formulario (ver `conocimiento/flujo-estudio.md`).
- **Mapas = lámina UNAM con maquetación de ArcGIS Pro** (Daniel, 2026-12-17: «que sea creíble, eso no es ArcGIS»): fondo World Imagery de Esri, grilla UTM, rosa de los vientos, escala en metros, leyenda, ubicación nacional/regional y rótulo con docente. Plantilla `plantillas/mapas-sig/lamina_unam.py`; la zona de estudio es la que dibuja el grupo, no un rectángulo.
