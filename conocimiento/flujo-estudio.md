# Flujo: estudiar el tema (investigación → guía de estudio → qué decir → practicar)

Pedido de Daniel (2026-12-14): «solo saber qué decir no es suficiente para conocer el tema». Cada pedido trae, además de
las diapositivas, un **cuaderno de estudio** dentro del mismo formulario («Diapositivas»), sección **«Estudiar el tema»**.
La persona solo rellena el formulario; Claude llena el estudio y la página lo ordena por pasos.

## Lo que ve la persona (5 pasos, en este orden)
1. **Investigación** – los pasos de la investigación: qué pregunta responde cada uno, un resumen y sus fuentes con la
   etiqueta «verificado» / «sin verificar».
2. **Guía de estudio** – el tema explicado por bloques (explicación + ideas clave + ejemplo) y un **glosario**.
3. **Exposición** – qué decir en cada diapositiva, tiempo y qué recortar si falta tiempo.
4. **Practicar** – preguntas probables como tarjetas: «Ver respuesta», «Lo sé», «Repasar» y una barra de avance (se guarda en `practica`).
5. **Mis notas** – texto libre de la persona (se guarda en `notas_estudio`); leerlo antes de corregir la guía.

## Campos (en `pedidos/<id>`)
- Del formulario: `quiere_estudio` (bool, marcado por defecto), `parte_mia` (qué parte expone quien pide).
- Los llena Claude con `db_write` (op `merge`, con `ifVersion`) en el campo `estudio`:
```
estudio: {
  actualizado: <ms>, parte: "<parte que expone>",
  pasos:      [{titulo, pregunta, resumen, fuentes:[{cita (APA 7), url, verificado: true|false}]}],
  guia:       [{titulo, explicacion, claves:[...], ejemplo}],
  glosario:   [{t, d}],
  exposicion: [{n, titulo, decir, tiempo, recortar}],
  preguntas:  [{q, r}]
}
```
- Los escribe la página: `practica` ({índice: "se"|"repasar"}), `notas_estudio` (texto). Claude no los pisa.

## Cómo lo arma Claude
1. **Investigación por pasos** (antes de diseñar): partir el tema en 4–6 preguntas que vayan de lo básico a lo aplicado
   (qué es → criterios → cómo se interpreta → casos/ejemplos → conclusión). Cada paso con sus fuentes.
   `verificado: true` SOLO si se abrió la fuente y se comprobó (DOI, norma en el portal oficial). Si no, `false` y no inventar la URL.
2. **Guía de estudio**: un bloque por idea grande, con palabras simples; ejemplo concreto (si es posible, del Perú o de Ilo).
   Glosario con todas las siglas que aparecen en las diapositivas.
3. **Exposición**: sale de las notas del orador del deck (DECIR / QUÉ RECORTAR); si `alcance: "parte"`, solo su parte.
4. **Preguntas**: 6–10 que un docente haría, incluidas las «trampa» (lo que se suele confundir).
5. Copia en markdown en `proyectos/<p>/notas/guia-estudio.md` (el repo guarda la copia; el artefacto es para estudiar).

## Artefactos
- Formulario de Daniel (con la sección de estudio): https://claude.ai/artifact/64TWSd1875RGhp84XgXr6k
  (slug `28f942b0-b4ca-4144-b3ff-6f9f0e8a5351`). Ejemplo cargado: `pedidos/biomarcadores-2026-12`.
- El de sbx toma la sección cuando su Claude republique `plantillas/formulario-pedido/index.html`.
