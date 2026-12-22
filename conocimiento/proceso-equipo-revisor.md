# Equipo revisor: rondas hasta que no quede ningún defecto (pedido de sbx, 2026-12-22)

«Haz un equipo que te revise las diapositivas… y así hasta que hagas diapositivas 10 de 10.» Se usa cuando sbx lo pida o en una entrega importante.

## Cómo se hace
1. Generar el deck, exportar a PDF y sacar un PNG por diapositiva (`pdftoppm -r 110 -png`). Mirarlas uno mismo primero y arreglar lo obvio.
2. Lanzar **3 revisores** (agentes que solo revisan, no editan) con la misma rúbrica:
   - **Diseño** (director de arte): composición, jerarquía, alineación, uso del espacio, si «parece IA».
   - **Contenido** (jurado técnico): contrasta cada frase, cifra e imagen con el documento fuente y lee las notas del expositor.
   - **Público** (docente en la última fila): NO lee el proyecto; dice qué entiende en 5 segundos y qué pregunta le queda.
3. Piden nota por diapositiva y defectos GRAVE / MEDIO / LEVE con la corrección exacta. Decirles que no inventen defectos ni regalen nota.
4. Corregir, volver a mirar cada PNG (alargar un texto suele crear choques) y repetir con los mismos revisores, para que confirmen lo que pidieron.
5. Parar cuando ningún revisor tenga defectos GRAVES ni MEDIOS. Informar las notas reales, sin inflarlas.

## Rúbrica que se les da
- 10 = se expone tal cual, sin cambiar nada.
- Contexto del pedido (cuántas diapositivas, qué NO debe llevar), gustos de la persona y reglas del repo.
- Toda cifra o afirmación sale de la fuente; ninguna imagen puede dar a entender algo que no muestra.

## Lo que más encontraron (evitarlo desde la primera versión)
- **La imagen no muestra lo que dice el texto** (un gráfico de «llenado %» bajo la palabra «volumen»). Es el defecto más grave.
- **Afirmar en presente lo que recién se propone** («método validado» → «adaptar y probar»).
- **Lo de otro estudio parece propio**: decirlo en el texto grande, no solo en el crédito.
- **Un gasto grande sin explicar** (LiDAR = 40 %): poner al lado la evidencia que lo justifica.
- **Rubros agrupados** que crean un segundo lugar falso en el gráfico: mostrar los rubros de la fuente.
- **Líneas que señalan** algo: comprobar en el PNG que caen justo encima; mejor con un recuadro recto.
- Texto blanco sobre foto oscurecida y marcas ajenas (círculos, rótulos rojos) dentro de las figuras.

## Truco que mejor funcionó
Contar un proceso con **el mismo objeto en todos los pasos** (foto → separado → alturas), con el mismo encuadre y pegados de borde a borde. Se entiende sin leer.
