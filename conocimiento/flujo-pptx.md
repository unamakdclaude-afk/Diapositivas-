# Flujo alternativo: PowerPoint con python-pptx (cuando Canva o las fotos fallan)

Probado el 2026-12-12 (proyecto `proyectos/prueba-monitoreo-agua/`).

- Generador: `python-pptx` (ya instalado). Ejemplo completo: `proyectos/prueba-monitoreo-agua/notas/generador_pptx.py`.
- Íconos: Tabler Icons (MIT) con `npm pack @tabler/icons` → SVG → PNG con `pip install cairosvg` (se recolorean cambiando `currentColor`).
- Logos: `conocimiento/referencias-de-estilo/logos/` (logo UNAM y sello de Ing. Ambiental, PNG transparentes).
- Fondos: degradado + olas dibujados con Pillow (decoración propia, sin derechos de terceros).
- Revisión: `soffice --headless --convert-to pdf` + `pdftoppm` y mirar CADA diapositiva antes de entregar. LibreOffice no tiene Poppins: la vista previa usa otra letra; dejar holgura en las cajas.
- Tamaños usados: título 34 pt, cifra grande 48–66 pt, texto 18–24 pt, fuentes/citas 12 pt. Notas del expositor en cada diapositiva.
- Fotos: Wikimedia (commons/upload) está permitido en la red del entorno, pero el 2026-12-12 respondió **429 (demasiadas solicitudes)** desde el contenedor. No forzarlo (no cambiar User-Agent ni rodeos). Alternativas: reintentar más tarde, subirlas por Canva con `upload-asset-from-url`, o pedir a la persona fotos propias del lugar.
- El .pptx se puede importar a Canva (Crear diseño → Importar archivo) si se quiere seguir editando ahí.
