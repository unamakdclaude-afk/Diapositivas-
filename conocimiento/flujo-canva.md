---
name: flujo-diapositivas
description: Cómo armar diapositivas de sbx en Canva desde un tema (flujo, diseño variado, trucos)
---
# Flujo para diapositivas (pedido por sbx, dic 2026)

## Flujo
sbx pasa un tema (o material feo hecho con IA) -> analizar las partes del tema -> investigar
con fuentes reales (DOI, normas peruanas) -> armar en Canva -> entregar enlace de Canva.

## Reglas que sbx exigió
- Si pasa diapositivas para rehacer: rehacer esas (se puede dividir en más, no agregar temas).
- Trabajo grupal y no expone primero: SIN índice, SIN referencias, SIN síntesis/cierre.
- Letra GRANDE: títulos ~66-88 px, texto ~40 px (lienzo 1920x1080). Notas 20 px.
- NUNCA fotos de personas en laboratorio o similares (se ven IA): solo equipos, muestras,
  lugares, organismos.
- Imagen completa, sin cortes: caja con la misma proporción que la foto.
- Una técnica por diapositiva (AAS en una, ICP-MS en otra, HPLC...), imagen grande, poco texto.
- APA 7 en todo: título (negrita), subtítulo (negrita cursiva), figura con "Figura N" en
  negrita, título de figura en cursiva arriba y "*Nota.* Fotografía de X (año), Wikimedia
  Commons, licencia." debajo.
- Revisar CADA miniatura antes de entregar.
- Dividir por iniciativa propia SOLO si queda más ordenado y cada parte tiene su propia foto
  nueva (p. ej. tipos de muestra: ambiental / organismos / humanas, cada una con su normativa
  peruana ahí mismo). Si todo cabe bien con sus fotos, no dividir.
- Borrar/archivar en Canva las versiones que ya no se usan (la API de Canva no puede borrar:
  moverlas a una carpeta y avisar a sbx que las elimine).
- Imágenes lo más grandes posible (columna de figura ~960 px de ancho, ~690 de alto).
- Datos tipo lista de normas/unidades (p. ej. ECA agua/suelo) en TABLA limpia estilo APA:
  solo líneas horizontales finas negras, sin bordes verticales ni colores de relleno.
- Que no se vean sosas: decoración sutil y constante (p. ej. marco fino), nada llamativo.
- Permitidos desde 2026-12-12: Poppins (YAFdJld5jms) y fondo hueso #FFFEF7. Sigue rechazado: paleta verde/hueso/ocre combinada ("de IA") y azul+teal.

## Plantilla que se usó en la 3.ª versión (pendiente de aprobación)
Fondo blanco, azul marino #1F3864 solo en títulos, texto #222222, notas #555555; una
diapositiva divisoria con fondo azul marino. Fuente única: la de add_text (YACgEZ1cb1Q, sans
sobria tipo Arial). Título top 80 a 66 px; columna texto izq. x120 ancho 780; figura der.
x980 ancho 820 (Figura N top 208, título 246, imagen top 300).

## Trucos técnicos Canva / fotos
- Mejor armar desde páginas vacías: edit-design add_page (background_color) + add_text +
  insert_fill + insert_shape. create-design mete imágenes IA.
- copy-design con page_numbers para conservar la versión anterior.
- upload-asset-from-url: usar miniaturas de Wikimedia; si falla upload.wikimedia.org probar
  host thumb.wikimedia.org o otro ancho (1280px, 960px). Falla a veces sin razón: reintentar.
- Commons API y vista previa de fotos: navegador integrado (JS fetch + grilla + screenshot).
- add_text crea 16 px negro: aplicar format_text después (no permite cursiva parcial:
  "Nota." va en un elemento aparte).
- Layout v3.1: texto izq. x120 ancho 680 (subtítulo top 180, cuerpo ~280-310); figura der.
  ancho máx 960/alto máx 690 desde x840 (Figura N top 180, título 212, imagen 256).
  Marco: insert_shape path "M0 0 H1848 V1008 H0 Z M3 3 V1005 H1845 V3 Z" en 36,36, #1F3864.
- resize_element en texto ESCALA la fuente: volver a aplicar format_text font_size después.
- Formas tienen alto mínimo 8 px: para línea fina usar caja de 8 con path de 2 px dentro.
- Tabla APA: un text por columna con saltos de línea (line_height 2) + 3 líneas finas.
- La transacción de edit-design EXPIRA (se perdieron 13 diapositivas sin guardar): hacer
  commit cada 2-3 diapositivas y reabrir con read-design open_transaction.
- upload-asset-from-url falla si la URL tiene %2C: usar la coma literal.
- La descarga de export da 403: revisar con las miniaturas que devuelve cada edit.

## Ejemplos
- Bioquímica, Integrante 4, "Métodos de análisis": v3 Canva DAHcycbf2Uk (15 diapositivas,
  https://www.canva.com/d/6p1PEDGVo3xcCzg): muestras ambientales/organismos/humanas con su
  norma, enzimas (CAT/GST) y MDA separados, QC en una sola. v1/v2 rechazadas, movidas a la
  carpeta Canva FAHcypB7GFw "Versiones viejas – Métodos de análisis" para que sbx la borre.
- Movimientos de página (reorder_page) no se ven en read-design page_metadata hasta guardar;
  design_content con transaction_id sí los refleja.

## Pasar un PPTX nuestro a Canva (2026-12-28)
- `import-design-from-url` acepta PPTX con la URL raw del repo (solo mientras sea público). La subida directa (`create-upload-url`) rechaza PPTX.
- Letras que existen en Canva; revisar todas las miniaturas con `read-design`.
- Los garabatos (`d.garabato`) salen muy finos en Canva: en gráficos usar barras sólidas. Una línea que empieza con «±» puede cambiar de letra: empezarla con una palabra.
