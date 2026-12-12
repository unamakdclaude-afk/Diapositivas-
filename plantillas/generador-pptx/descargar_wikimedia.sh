#!/bin/bash
UA="DiapositivasUNAM/1.0 (https://github.com/unamakdclaude-afk/Diapositivas-; material educativo)"
# Uso: descargar_wikimedia.sh <carpeta_destino> <lista.txt>
# lista.txt: una línea por foto: clave  ruta_md5/Archivo  Archivo  ancho(1280|960|1920)
# ej.: od 0/06/Dissolved_oxygen_meter.jpg Dissolved_oxygen_meter.jpg 1280
D="$1"; mkdir -p "$D"
B=https://upload.wikimedia.org/wikipedia/commons/thumb
while read key path name w; do
  f="$D/$key.jpg"; [ -s "$f" ] && file "$f" | grep -q -i image && continue
  for t in 1 2 3 4; do
    code=$(curl -s -A "$UA" -o "$f" -w "%{http_code}" "$B/$path/${w}px-$name")
    echo "$key try$t $code"; [ "$code" = 200 ] && break; sleep 90
  done
  sleep 40
done < "$2"
echo FIN
