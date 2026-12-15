# Tipografía y colores de letra (pedido de Daniel, 2026-12-14)

Motivo: «el naranja es mucha IA». Se cambia la letra y los colores de texto por defecto.

## Letra: Source Sans 3 (Adobe, licencia libre SIL OFL 1.1)
- Archivos en `source-sans-3/` (Regular, Itálica, Semibold, Bold, Bold Itálica, Black) + licencia.
- **Instalar antes de abrir el PPTX** (si no, PowerPoint pone otra letra): Windows → clic derecho en cada `.ttf` → «Instalar para todos los usuarios»; Mac → doble clic → «Instalar». En Canva ya existe («Source Sans 3»).
- Uso: títulos Bold (o Black en portadas), texto Regular, subtítulos Semibold, notas/créditos Regular o Itálica.
- Por qué esta: sans humanista hecha para pantalla (se lee bien de lejos), sobria y académica; no es Poppins, Montserrat ni Inter,
  que son las de casi todas las plantillas y generadores automáticos, ni una serif decorativa (otra marca de «hecho con IA»).
- Una sola familia para todo el deck. Respaldo si no se puede instalar: Arial.

## Colores: «Grafito y bosque» (Daniel, 2026-12-15)
Reemplaza a «Tinta UNAM». Daniel, viendo el balotario del SINANPE, dijo que el azul marino y el granate (que él lee como naranja) seguían pareciendo «de IA».

| Uso | Color | Contraste sobre papel #F5F4F0 |
| --- | --- | --- |
| Títulos | Grafito #1E1E1E | 15,1:1 |
| Texto | Casi negro #222222 | 14,5:1 |
| Secundario, notas, créditos | Gris #5A5A5A | 6,3:1 |
| Acento 1: el dato clave | Verde bosque #2F5D46 | 6,9:1 |
| Acento 2: comparación, «referencia» | Gris pizarra #4A4F55 | 7,5:1 |
| Relleno suave (sin texto blanco encima) | Verde salvia #7E9C83 | – |
| Acento 3 (rara vez) | Violeta sobrio #5B4B8A | 6,8:1 |

Por temática se puede cambiar el verde por otro natural: lomas #3D6B4F, olivar #5E6E2A, humedal #3F6B5A, montes y región #5B4B8A. Con texto blanco encima, todos pasan de 5,6:1.

Reglas:
- **Casi nunca azul** (tampoco azul marino) **ni rojo, granate, naranja, ámbar, dorado, ocre, coral, terracota o amarillo.**
  Excepción: el mar, como fondo verde azulado muy apagado (#1F3B38).
- Fondos papel claro (#F5F4F0), nunca blanco puro de borde a borde.
- Máximo **dos acentos por diapositiva**. El color solo marca la palabra o el dato clave, nunca párrafos enteros.
- Comparaciones (referencia vs. expuesto, antes vs. después): **verde bosque vs. gris pizarra**, apoyadas también en la posición o en etiquetas, no solo en el color.
- No alternar recuadros de dos colores (uno sí, otro no) en listas numeradas: número grande verde sin caja + línea fina gris entre ítems.
- Todo texto cumple contraste ≥ 4,5:1 (WCAG AA).
- Código: `plantillas/generador-pptx/paleta.py` (importar desde los generadores).

### Historial
- 2026-12-14: «Tinta UNAM» (títulos #1F3864, acentos granate #9B2226 y azul #2E6DA4). Retirada el 2026-12-15.
