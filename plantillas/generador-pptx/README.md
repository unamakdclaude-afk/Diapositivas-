# Generador de diapositivas PPTX (método v2)

Instrucciones completas: `conocimiento/receta-diapositivas.md`.

| Archivo | Para qué |
| --- | --- |
| `generador.py` | Arma 5 diapositivas estilo UNAM (portada con foto, fila de fotos, tabla APA, foto + gráfico, proceso con flechas). Copiarlo al proyecto y cambiar textos/datos. Uso: `python3 generador.py salida.pptx imagenes.json` |
| `buscar_wikimedia.py` | Busca fotos en Wikimedia Commons y guarda título, autor, licencia y URL. Uso: `python3 buscar_wikimedia.py salida.json "término" ...` |
| `descargar_wikimedia.sh` | Descarga miniaturas despacio y con reintentos. Uso: `./descargar_wikimedia.sh <carpeta> <lista.txt>` |

Ejemplo real: `proyectos/prueba-monitoreo-agua/` (`notas/imagenes_v2.json`, `material-de-apoyo/fotos-wikimedia/`).
