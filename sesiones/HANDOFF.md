# HANDOFF – actualizado 2026-12-24 (persona: sbx; trabajo de Daniel incluido hasta su commit `315e927` del 2026-12-24)

## Proyecto activo
Sesión transversal de sbx: artefacto «Diapositivas», kit para la amiga de Medicina (UCSG) y el pedido corto `proyectos/residuos-imagenes-semillero/`.
**2026-12-24: entrenamiento «0 % IA visual»** (sbx). No es una entrega: cambió el método. Leer la receta A2 antes de hacer cualquier deck para sbx.
Antes: `proyectos/aves-osmore-monitoreo/` (sbx, 2026-12-22, entregado), `proyectos/thermorec-ilo-energias/` (sbx, 2026-12-21) y `proyectos/turbina-eolica-arquimedes/` (Daniel, 2026-12-22, v2 completa).
Daniel trabaja en paralelo en `proyectos/susceptibilidad-deslizamientos-mariscal-nieto/` (v1 de 18 diapositivas, 2026-12-24; faltan guía, video y las figuras 12–14 del informe), `proyectos/sinanpe-gestion-ambiental/`, `proyectos/geobotaderos-ilo-emprendimiento/` y `proyectos/bioquimica-metodos-analisis/`.

## Lo último (2026-12-24, noche)
**Aves v5** (`proyectos/aves-osmore-monitoreo/`): informal a plumón, 37 diapositivas + 3 tomas, con **transiciones de cine y un solo clic por diapositiva**. Entregada en el chat y **aprobada por sbx: «ASÍ ME GUSTA, guarda esto»** → es su estilo de referencia (receta A4). **Todavía no ha dicho si la pasó en su PowerPoint**: preguntarle si las cámaras y los videos se mueven bien; aquí no hay PowerPoint. Si algo falla ahí, corregir `plantillas/generador-pptx/cine.py` (receta A4), no el PPTX a mano.

## Estado en una línea
Aves v5 aprobada y guardada como modelo de sbx; no hay ningún pedido suyo a medias. Las 3 diapositivas de residuos (v1) están entregadas y el kit UCSG está actualizado con las reglas de Daniel; falta cambiar las fotos de China por fotos de Ilo y que Daniel ponga el repo en privado.

## Reglas vigentes (leer `CLAUDE.md` completo; estas son las que más cambian el trabajo)
- **Regla prioritaria n.º 1 (Daniel, 2026-12-18):** cada diapositiva es diferente; nunca igual a otra, en el mismo deck ni respecto de anteriores. Rediseñar antes de entregar si se parecen.
- Mínimo una imagen por diapositiva; N cosas = N imágenes; si no caben, una por diapositiva. Sin cajas redondeadas, círculos con íconos, tarjetas ni imágenes de IA.
- Aprovechar el espacio (sin bloques vacíos grandes), flechas grandes, notas ≥ 12 pt (receta 1h).
- Colores «Grafito y bosque» y letra Source Sans 3 (`conocimiento/tipografia/`); casi nunca azul, rojo/granate ni naranja. Importar `plantillas/generador-pptx/paleta.py`.
- Balotario: 2 diapositivas con 5 preguntas y respuestas antes de Referencias. **Excepción (2026-12-17):** en exposiciones de un informe o proyecto propio NO va balotario ni créditos (queda en la guía).
- Video final ≤ 30 s en papel recortado 3D (`conocimiento/flujo-video-papel.md`), cuaderno «Estudiar el tema» (`flujo-estudio.md`), mapas como lámina UNAM estilo ArcGIS Pro (`plantillas/mapas-sig/`).
- Un pedido de **pocas diapositivas «sin nombre, sin docente, sin balotario»** (sbx) se entrega literal: solo eso.
- Commit y push siempre a la rama de trabajo y a `main`; antes, `git pull` y fusionar la rama de Daniel (`claude/invite-user-repository-ihc1je`) sin borrar su trabajo.
- Entregar siempre los archivos en el chat (PDF + PPTX).

## Hecho en esta sesión (sbx, 2026-12-12 → 2026-12-18)
- Reglas del repo, receta (`conocimiento/receta-diapositivas.md`), proceso para analizar referencias (A–M) y prueba de monitoreo de agua v2.
- Artefacto **«Diapositivas»** (https://claude.ai/artifact/GLcFLZSpdhrmKU4LQVBhru): pestañas UNAM (80 diseños, 47 informales) y UCSG Medicina (68), estilo «Aleatorio», alcance todo/parte, índice existente. Código en `plantillas/formulario-pedido/`.
- **Kit para la amiga de Medicina:** `proyectos/kit-claude-ucsg-medicina/entregables/Kit_Diapositivas_Medicina_UCSG.zip` (Proyecto de claude.ai, sin Claude Code). Hoy se le sumó la sección 10 de la guía y las instrucciones con las reglas de Daniel que sí le sirven.
- **Residuos con imágenes** (2026-12-18): 3 diapositivas en `proyectos/residuos-imagenes-semillero/` (PPTX + PDF, generador, créditos de figuras CC BY).
- Se fusionó el trabajo de Daniel en `main` (SINANPE v2 de 40 diapositivas con video, GeoBotaderos, biomarcadores v4, sistema de estudio).

- **THERMOREC-ILO U2** (2026-12-21, otra sesión): v2 «Cuaderno», 31 diapositivas en 6 partes. La v1 fue rechazada («parece demasiado IA»).
- **Monitoreo del agua v3** (2026-12-22, **ejercicio de práctica, sbx no lo pidió como entrega**): 5 diapositivas sobre el río Coralaque amarillo, en `proyectos/prueba-monitoreo-agua/`. Sirvió para probar el método corto de la receta: la primera versión sacó 7,4 (residuos: 6,2) y la final 9,1. **En cada deck nuevo, anotar la nota de la primera versión** en el marcador de `conocimiento/proceso-equipo-revisor.md`.
- **Residuos v2** (2026-12-22): rehecha con el equipo revisor (`conocimiento/proceso-equipo-revisor.md`); falta que el grupo defina el uso del LiDAR.
- **Aves del Osmore** (2026-12-22, **entrega real para sbx**): **v4** (reemplazada por la v5) en `proyectos/aves-osmore-monitoreo/entregables/v4/`: 34 diapositivas en 3 partes, con los datos del informe corregido (el 4 de diciembre fueron ~300 gaviotas, no 143 gallinetas), video 3D, guía y letras. Estilo «formal con color por monitoreo» aprobado. La v3 tuvo 8,3 de los revisores; la v4 no se volvió a calificar. Siguiente paso: esperar los comentarios de sbx. Generador: `notas/v3-formal/generador_v3.py`; tabla de cambios en `notas/historial-y-decisiones.md`.
- **Entrenamiento «0 % IA visual»** (2026-12-24): tres ejercicios con juez a ciegas, profesor sin aviso y docente. Quedó en `plantillas/generador-pptx/plantilla.py`, `ejemplo_aves.py`, `plantillas/equipo-revisor/mezcla.py`, la receta A2 y `proceso-equipo-revisor.md`. Los ejercicios (huaico de Pacocha y aire de Ilo) no se guardaron como proyectos.
- **2026-12-22:** `main` y las dos ramas de trabajo igualadas con lo último de Daniel; README, preferencias y esta guía al día.

## Falta / NO avanzó (y por qué)
- **Turbina de Arquímedes (Daniel):** v2 completa en el repo: deck de 16 diapositivas, guía y video. No ha pasado por el equipo revisor.
- **Aves del Osmore:** el informe en PDF no se subió (tiene códigos). La portada del deck y la lámina del mapa llevan los nombres. Falta que el grupo revise las fotos del 4 de diciembre y confirme garza grande y Franklin. El estudio no se cargó en el formulario de sbx porque aún no tiene la sección «Estudiar el tema».
- **Privacidad:** el repo sigue **público** y hay nombres y códigos de estudiante en `sinanpe-gestion-ambiental/` (README, guías, estudio, generador), `geobotaderos-ilo-emprendimiento/`, `turbina-eolica-arquimedes/` (README e informe), `prueba-monitoreo-agua/notas/generador_pptx*.py`, `plantillas/generador-pptx/generador.py`, `conocimiento/referencias-de-estilo/analisis-referencias-companeros.md` y los originales A, B, C, E, F, H en `ejemplos-de-companeros/` (portadas con nombres). La API no permite cambiar la visibilidad desde aquí (403): **Daniel debe ponerlo privado** (Settings → General → Danger Zone → Change visibility). No se redactaron esos archivos porque sbx dijo que Daniel lo pondría privado.
- Daniel debe poner `main` como rama por defecto (Settings → General → Default branch).
- Residuos: las 2 fotos de la diapositiva 1 son escombros de China (figuras CC BY); cambiarlas por fotos propias de Ilo cuando existan. La foto del bidón (diap. 3) es de 238×159 px. Falta cotizar los rubros y el permiso escrito de Inti Pampa.
- UCSG: los logos son los recortados y de baja resolución que mandó sbx; reemplazarlos cuando haya buenos (regenerar con `UNI=ucsg`, republicar y rehacer el zip). La imagen de «laboratorio» de las vistas es un equipo NIOSH, no una ecografía.
- No se probó en claude.ai el kit ni el sorteo de «Aleatorio» del formulario con un pedido real.
- Wikimedia limita las descargas (429): plan B con figuras CC BY de MDPI/PMC en `conocimiento/flujo-pptx.md`.

- **Aves v5:** aprobada la muestra a plumón y armada completa con transiciones (ver «Lo último»). La muestra formal (`notas/v5-fotos/`) quedó descartada.
- **15 formatos informales nuevos (2026-12-24)** en su formulario (80 diseños UNAM, 47 informales; pestaña UCSG sin ellos). La página publicada se edita con `edit_version`: aún no tiene «Estudiar el tema», así que no reemplazarla con el `index.html` del repo sin su sí.
- **Preguntas a sbx sin respuesta:** ¿actualizar su formulario con «Estudiar el tema» y el estilo de las aves? No hacerlo sin un sí.
- **Historial de git reescrito (2026-12-23):** se sacaron clonador de voz, cabina de voz y video pixel. No volver a subirlos.

## Decisiones tomadas (no re-discutir)
- Logos UNAM en todas las diapositivas; Poppins y fondo hueso permitidos otra vez para el estilo de sbx (Daniel usa Source Sans 3 y «Grafito y bosque»).
- El formulario se llama «Diapositivas»; no muestra los pasos, solo las preguntas.
- El kit de la amiga NO adopta los colores, el video 3D ni los mapas de Daniel salvo que ella lo pida.
- Los antecedentes de residuos se verificaron en Crossref; la referencia «Azancort Neto» del zip quedó `[SIN VERIFICAR]` y no se usó.

## Enlaces importantes
- Artefacto «Diapositivas»: https://claude.ai/artifact/GLcFLZSpdhrmKU4LQVBhru
- Entregables: `proyectos/residuos-imagenes-semillero/entregables/`, `proyectos/kit-claude-ucsg-medicina/entregables/`, `proyectos/sinanpe-gestion-ambiental/entregables/`
- Entorno personal «Default»: Wikimedia, `isprs-annals.copernicus.org` y sitios de revistas permitidos.

## Siguiente paso EXACTO para el próximo Claude
1. `git pull` de `main`, leer `CLAUDE.md`, esta guía, `conocimiento/receta-diapositivas.md` y `conocimiento/preferencias-por-persona.md`; preguntar quién trabaja (sbx/Sebas o Daniel/KIRITO).
2. Si sbx pide ajustar las diapositivas de residuos: editar `notas/imagenes_v1.json` (fotos) y regenerar con `python3 notas/generador_residuos_v1.py salida.pptx notas/imagenes_v1.json`.
3. Si llegan logos buenos de la UCSG, regenerar las vistas y el kit (ver «Falta»).
4. Confirmar con sbx o Daniel si ya está privado el repo; si no, recordarlo antes de subir más material con nombres.

## Cuidado con
- Lo `[SIN VERIFICAR]` de cada proyecto está en su `notas/`. No inventar datos ni citas.
- Correcciones de sbx: «parece IA» = cajas/círculos/tarjetas sin fotos; temáticos «sosos» = variar distribuciones.
- Daniel ve «de IA» el azul, el rojo/granate y el naranja.
