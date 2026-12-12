#!/bin/bash
# Uso: miniaturas.sh <archivo.pptx|.pdf> <carpeta_salida>
# Crea paginas sueltas p-NN.png (resolucion media) y hoja_numerada.jpg con el numero de cada diapositiva.
set -e
IN="$1"; OUT="$2"; mkdir -p "$OUT"
case "$IN" in
  *.pptx|*.ppt|*.odp) soffice --headless --convert-to pdf --outdir "$OUT" "$IN" >/dev/null 2>&1
                      PDF="$OUT/$(basename "${IN%.*}").pdf" ;;
  *.pdf) PDF="$IN" ;;
  *) echo "Formato no soportado"; exit 1 ;;
esac
pdftoppm -r 40 -png "$PDF" "$OUT/p"
montage -label '%t' "$OUT"/p-*.png -tile 6x -geometry 360x+4+4 -pointsize 18 "$OUT/hoja_numerada.jpg"
echo "Listo: $OUT/hoja_numerada.jpg ($(ls "$OUT"/p-*.png | wc -l) diapositivas)"
