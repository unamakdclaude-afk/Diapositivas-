# Proceso: analizar referencias de diapositivas (cada vez que llegan)

Pedido de sbx (2026-12-12): «te voy a pasar muchísimas referencias; analízalas TODAS, quédate solo con las diapositivas que
sí están buenas, adapta y mejora, y sigue mejorando hasta ser perfecto».

## Pasos (obligatorios con cada referencia nueva)
1. **Guardar** el original en `referencias-de-estilo/ejemplos-de-companeros/` como `Ref_<letra>_<tema>.<ext>` (sin modificar).
2. **Miniaturas numeradas** de TODAS las diapositivas: `plantillas/analizar-referencias/miniaturas.sh <archivo> <carpeta>`
   (convierte pptx/pdf y arma una hoja con el número de página en cada miniatura). Ver de cerca las dudosas.
3. **Evaluar cada diapositiva** con la ficha de abajo. Solo pasan las que cumplen TODOS los obligatorios.
4. **Registrar** en `analisis-referencias-companeros.md`: tabla de las que pasan (página, patrón, por qué) y lo que se descarta.
5. **Galería**: agregar las buenas a `referencias-de-estilo/buenas/` (una imagen por diapositiva buena, nombre `Ref<letra>_p<NN>_<patron>.jpg`).
6. **Aprender**: si aparece un patrón nuevo, agregarlo a `receta-diapositivas.md` (adaptado a nuestras reglas, no copiado tal cual).
7. Commit + push a la rama de trabajo y a `main`. Decirle a la persona en pocas líneas qué se aprendió.

## Ficha para decidir si una diapositiva es buena
**Obligatorios (si falla uno, NO pasa):**
- [ ] Tiene **al menos una imagen** (foto real, esquema técnico, gráfico o tabla grande) y esa imagen **explica** el contenido, no adorna.
- [ ] La imagen **no** es generada por IA ni clipart genérico (manos, personas de stock posando, doodles).
- [ ] **Poco texto**: ≤ 6 líneas cortas, letra legible a distancia; nada de párrafos justificados.
- [ ] **Una sola idea** por diapositiva; el título dice de qué trata (mejor si afirma algo).
- [ ] **Limpia**: nada encimado, cortado ni borroso; tabla o gráfico legible.

**Suman puntos (para elegir las mejores entre las que pasan):**
- Foto real del lugar o del caso (datos propios, antes/después).
- Fila comparativa: 3–4 imágenes iguales con solo el nombre debajo.
- Tabla APA limpia o gráfico con fuente y la norma marcada.
- Créditos/fuente visibles.
- Diseño coherente con el resto (encabezado constante, paleta sobria).

**Descarte automático:** muros de texto, imágenes de IA, «Gracias», índice no pedido, enlaces subrayados, fotos de personas en laboratorio,
íconos o doodles como única imagen.

## Regla de imágenes (para nuestras diapositivas, sale de este análisis)
- **Mínimo una imagen por diapositiva.** Una tabla o gráfico grande cuenta como la imagen de esa diapositiva.
- Si se mencionan **N cosas** (p. ej. 3 tipos), va **una imagen por cada cosa**.
- Si las N imágenes **no caben** grandes (cada una < ~1/5 del ancho o el texto se aprieta), **se divide**: una cosa con su imagen por diapositiva.
