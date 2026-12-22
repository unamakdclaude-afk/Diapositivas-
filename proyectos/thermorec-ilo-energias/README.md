# THERMOREC-ILO – Unidad 2 (exposición del informe final)

Curso: Energías Renovables y Eficiencia Energética (UNAM, Ilo). Pedido de sbx, 2026-12-21: diapositivas del informe «THERMOREC-ILO U2» divididas en 6 partes para exponer. Sin video.

## Estado
- **v2 vigente** (2026-12-21): `entregables/THERMOREC-ILO_U2_exposicion_v2_cuaderno.pptx` y `.pdf`, estilo informal «Cuaderno» (generador `notas/generador_thermorec_v3.py`). Mismas 6 partes y rangos.
- v1 (sobria, «Grafito y bosque»): rechazada por sbx («parece demasiado IA»).

## Partes (una por expositor; sin nombres asignados)
- Portada: 1
- Parte 1 · Introducción, problema y objetivos: 2–5
- Parte 2 · Marco teórico: 6–10
- Parte 3 · Materiales y método: 11–15
- Parte 4 · Voltaje y temperatura de las caras: 16–20
- Parte 5 · Potencia, eficiencia, gráfico 3D y ventilador: 21–25
- Parte 6 · Elevador MT3608, discusión, limitaciones, conclusiones y referencias: 26–31

## Cómo regenerar
1. `python3 -I notas/figuras_thermorec.py material-de-apoyo/figuras` (gráfico de voltaje, superficie 3D y ecuaciones; necesita matplotlib y Source Sans 3 instalada).
2. v2 vigente: `python3 -I notas/generador_thermorec_v3.py material-de-apoyo/figuras <repo> salida.pptx` (letra Patrick Hand en `conocimiento/tipografia/patrick-hand/`). El `generador_thermorec.py` es el de la v1 rechazada.
Las fotos `A1`–`A9` son el registro fotográfico del grupo (Anexo A del informe), extraídas del PDF.

## Decisiones
- Exposición de informe propio: sin balotario ni diapositiva de créditos (regla de Daniel, 2026-12-17); créditos en el pie.
- Todas las cifras salen del informe. Los gráficos del informe (naranja/azul) se redibujaron en «Grafito y bosque»; potencia como gráfico nativo editable.
- Pie de cada diapositiva con el nombre de la parte y franja del color de su temática, para que cada expositor sepa dónde empieza.
- No se encontró foto de las chimeneas de Ilo (Wikimedia no accesible desde el entorno); la diapositiva 3 usa una escala de temperaturas propia.
