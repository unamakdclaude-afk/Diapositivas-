# Tipografía y colores de letra (pedido de Daniel, 2026-12-14)

Motivo: «el naranja es mucha IA». Se cambia la letra y los colores de texto por defecto.

## Letra: Source Sans 3 (Adobe, licencia libre SIL OFL 1.1)
- Archivos en `source-sans-3/` (Regular, Itálica, Semibold, Bold, Bold Itálica, Black) + licencia.
- **Instalar antes de abrir el PPTX** (si no, PowerPoint pone otra letra): Windows → clic derecho en cada `.ttf` → «Instalar para todos los usuarios»; Mac → doble clic → «Instalar». En Canva ya existe («Source Sans 3»).
- Uso: títulos Bold (o Black en portadas), texto Regular, subtítulos Semibold, notas/créditos Regular o Itálica.
- Por qué esta: sans humanista hecha para pantalla (se lee bien de lejos), sobria y académica; no es Poppins, Montserrat ni Inter,
  que son las de casi todas las plantillas y generadores automáticos, ni una serif decorativa (otra marca de «hecho con IA»).
- Una sola familia para todo el deck. Respaldo si no se puede instalar: Arial.

## Colores de letra («Tinta UNAM»)
| Uso | Color | Contraste sobre blanco |
| --- | --- | --- |
| Títulos | Azul marino #1F3864 | 11,6:1 |
| Texto | Casi negro #222222 | 15,9:1 |
| Secundario, notas, créditos | Gris #595959 | 7,0:1 |
| Acento 1: el dato clave, daño, «expuesto» | Granate #9B2226 | 7,9:1 |
| Acento 2: contraste, «referencia» | Azul medio #2E6DA4 | 5,5:1 |
| Acento 3 (solo si hace falta un tercero) | Violeta sobrio #5B4B8A | 7,5:1 |

Reglas:
- **Prohibido en letras y acentos: naranja, ámbar, dorado, ocre, coral, terracota y amarillo.** Tampoco azul + turquesa (ya rechazado por sbx).
- Máximo **dos acentos por diapositiva**; el color solo marca la palabra o el dato clave, no párrafos enteros.
- Comparaciones (referencia vs. expuesto, antes vs. después): **azul vs. granate**, nunca verde vs. rojo (no lo distinguen los daltónicos).
- Todo texto cumple contraste ≥ 4,5:1 (WCAG AA).
- Código: `plantillas/generador-pptx/paleta.py` (importar desde los generadores).
