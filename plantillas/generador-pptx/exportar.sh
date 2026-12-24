#!/bin/bash
# exportar.sh deck.pptx carpeta  -> PDF + s-N.png para mirar cada lámina
set -e; mkdir -p "$2"; soffice --headless --convert-to pdf --outdir "$2" "$1" >/dev/null 2>&1
pdftoppm -r 110 -png "$2/$(basename "${1%.pptx}").pdf" "$2/s"; ls "$2"/s-*.png | wc -l
