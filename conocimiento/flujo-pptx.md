# Flujo alternativo: PowerPoint con python-pptx (cuando Canva o las fotos fallan)

Probado el 2026-12-12 (proyecto `proyectos/prueba-monitoreo-agua/`).

- Generador: `python-pptx` (ya instalado). Ejemplo completo: `proyectos/prueba-monitoreo-agua/notas/generador_pptx.py`.
- Íconos: Tabler Icons (MIT) con `npm pack @tabler/icons` → SVG → PNG con `pip install cairosvg` (se recolorean cambiando `currentColor`).
- Logos: `conocimiento/referencias-de-estilo/logos/` (logo UNAM y sello de Ing. Ambiental, PNG transparentes).
- Fondos: degradado + olas dibujados con Pillow (decoración propia, sin derechos de terceros).
- Revisión: `soffice --headless --convert-to pdf` + `pdftoppm` y mirar CADA diapositiva antes de entregar. LibreOffice no tiene Poppins: la vista previa usa otra letra; dejar holgura en las cajas.
- Tamaños usados: título 34 pt, cifras del tamaño del texto (nada de números gigantes), texto 18–24 pt, fuentes/citas 12 pt. Notas del expositor en cada diapositiva.
- Fotos: Wikimedia (commons/upload) está permitido en la red del entorno, pero el 2026-12-12 respondió **429 (demasiadas solicitudes)** desde el contenedor. No forzarlo (no cambiar User-Agent ni rodeos). Alternativas: reintentar más tarde, subirlas por Canva con `upload-asset-from-url`, o pedir a la persona fotos propias del lugar.
- El .pptx se puede importar a Canva (Crear diseño → Importar archivo) si se quiere seguir editando ahí.

## Fotos de Wikimedia desde el contenedor (actualizado 2026-12-12)
- Usar User-Agent con contacto: `DiapositivasUNAM/1.0 (https://github.com/unamakdclaude-afk/Diapositivas-; material educativo)` (autorizado por sbx). Sin contacto, Wikimedia responde 429 «robot policy».
- Descargar con `curl` (Python urllib fue rechazado), solo miniaturas de tamaños estándar: `.../thumb/<a>/<ab>/<Archivo>/1280px-<Archivo>` (también 960, 1920). Otros anchos dan 400; los originales, 429.
- Ir despacio: una descarga cada 40–90 s, reintentar ante 429. Paréntesis del nombre codificados como %28 %29.
- Buscar con la API (`generator=search`, `prop=imageinfo`, `extmetadata`) para tener autor, año y licencia (APA).
- Ejemplo completo: `proyectos/prueba-monitoreo-agua/` (generador v2 + `CREDITOS.md`).

## Wikimedia: más trucos (2026-12-12, deck de biomarcadores)
- El host debe estar permitido en el entorno (`commons.wikimedia.org`, `upload.wikimedia.org`); si no, 403 del proxy.
- No lanzar dos búsquedas/descargas a la vez: el 429 se alarga. Una sola copia en segundo plano, 25–45 s entre consultas; a veces una foto tarda 2–6 min.
- Archivos `.tiff` (escaneos): miniatura en `thumb/<a>/<ab>/<Archivo>.tiff/lossy-page1-1280px-<Archivo>.tiff.jpg`.
- Las búsquedas «clean river» o «effluent pipe» no devolvieron nada útil: probar términos más específicos o pedir fotos propias.

## Wikimedia: lección del deck SINANPE (2026-12-15)
- Con el límite activo, la API a veces responde **vacío** aunque haya resultados: reintentar también los resultados vacíos, una búsqueda por término y 45–90 s entre peticiones.
- Commons no tiene fotos de todos los lugares (p. ej., Punta Coles): usar fotos de la especie o de un lugar parecido y decirlo en el pie («guanay en Islas Ballestas»), o pedir fotos propias.
- Si los créditos no caben en las referencias, van en una diapositiva propia de «Créditos de las fotografías» (3 columnas y una tira de miniaturas, para no dejar espacio vacío).
- Guía en Word: `pandoc guia.md -o guia.docx --reference-doc=plantillas/generador-pptx/referencia_pandoc_SourceSans3.docx`.

## Si Wikimedia bloquea (429 toda la sesión) – plan B probado el 2026-12-18
- Usar **figuras de artículos de acceso abierto con licencia CC BY**: `www.mdpi.com` + `mdpi-res.com` (la página `/htm` trae las figuras; versión grande = `...-g001.png` sin `-550`), `pmc.ncbi.nlm.nih.gov`, `frontiersin.org`, `link.springer.com`.
  Revistas de otros dominios (p. ej. ISPRS Annals en `isprs-annals.copernicus.org`) requieren permiso del entorno (`update_environment`).
- Comprobar la licencia en la página («Creative Commons Attribution (CC BY)») y citar autor, año y figura en la diapositiva; guardar los recortes y un `CREDITOS.md`.
- La API de búsqueda de Commons puede devolver HTTP 200 con `cirrussearch-too-busy-error`: tratarlo como fallo y reintentar (revisar que el JSON traiga `"query"`).
- Las figuras sirven para ilustrar **procesos y resultados** (segmentación, tableros, fotos de campo); aclarar si el contexto de la foto no es el del trabajo.
