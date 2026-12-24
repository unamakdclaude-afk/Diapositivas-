# Generador de diapositivas PPTX

**Usar `plantilla.py`** (método del 2026-12-24, receta A2). `generador.py` es el método v2, más antiguo.

Instrucciones completas: `conocimiento/receta-diapositivas.md`.

| Archivo | Para qué |
| --- | --- |
| `plantilla.py` + `base.py` | Plantilla de verdad de PowerPoint (patrón con logos, marcadores, viñetas y tabla nativas). `from plantilla import *; d=P(); d.lam(título,[texto],caja,notas,vin=False); d.foto(...); d.guarda('x.pptx')`. El marcado `*negrita*`, `_{sub}`, `^{sup}` solo funciona en `lam` y `tabla`, no en `d.texto` |
| `ejemplo_aves.py` | Cinco láminas de ejemplo, cada una con una forma distinta. `python3 ejemplo_aves.py salida.pptx` |
| `exportar.sh` | `bash exportar.sh deck.pptx carpeta` → PDF y un PNG por lámina para revisarlas |
| `generador.py` | Arma 5 diapositivas estilo UNAM (portada con foto, fila de fotos, tabla APA, foto + gráfico, proceso con flechas). Copiarlo al proyecto y cambiar textos/datos. Uso: `python3 generador.py salida.pptx imagenes.json` |
| `buscar_wikimedia.py` | Busca fotos en Wikimedia Commons y guarda título, autor, licencia y URL. Uso: `python3 buscar_wikimedia.py salida.json "término" ...` |
| `descargar_wikimedia.sh` | Descarga miniaturas despacio y con reintentos. Uso: `./descargar_wikimedia.sh <carpeta> <lista.txt>` |

Ejemplo real: `proyectos/prueba-monitoreo-agua/` (`notas/imagenes_v2.json`, `material-de-apoyo/fotos-wikimedia/`).

- `informal.py` + `fuentes/CaveatBrush-Regular.ttf`: piezas para diapositivas informales (plumón, notas a mano, fotos pegadas, stickers). Receta A3.
- `cine.py`: lo de `informal.py` más transiciones y animaciones de PowerPoint con un solo clic (receta A4). `from cine import *; d=Cine(); d.nueva(); d.corte('morph',1.6); d.viaja(d.enc(foto,...),'foto1')`; `with d.paso('rueda',.7): d.ovalo(...)`; `d.toma(.1)`; `d.pelicula(mp4,...)`; `d.cierra('x.pptx')` (también guarda `x_plan.json`).
- `previa_cine.py`: `python3 previa_cine.py x.pptx previa.mp4 carpeta 1.3` → video que imita las transiciones (unos 2 minutos para 40 láminas). Con un quinto dato (`3-8`) saca solo ese tramo.
