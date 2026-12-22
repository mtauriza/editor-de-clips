#!/bin/bash
# Control de calidad de un episodio terminado y sus shorts. Uso: ./verificar.sh EPISODIO
cd "$(dirname "$0")"; E=${1%/}; V=$E/build/$E.mp4; R=$E/build/control.txt; : > $R
mirar(){ f=$1; d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)
x=$(ffmpeg -hide_banner -i $f -filter_complex "[0:v]scale=320:-1,split[a][b];[a]blackdetect=d=1.2:pix_th=0.04[x];[b]freezedetect=n=0.0003:d=3[y];[0:a]ebur128=peak=true,silencedetect=n=-55dB:d=2.5[z]" -map "[x]" -f null - -map "[y]" -f null - -map "[z]" -f null - 2>&1)
echo "$(basename $f) duración=$d $(echo "$x" | grep -A20 Summary | grep -E ' I:|Peak:' | tr -s ' ' | tr '\n' ' ')"; echo "$x" | grep -oE "black_start.*|freeze_(start|duration).*|silence_(start|end).*"; ffmpeg -v error -i $f -f null - 2>&1 | head -3; }
{ mirar $V; for s in $E/shorts/*.mp4; do mirar $s; done; } >> $R
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $V); awk -v d=$D 'BEGIN{print (d>=480&&d<=720)?"DURACIÓN BIEN":"DURACIÓN FUERA DE RANGO"}' >> $R
ffmpeg -y -v error -i $V -vf "fps=1/12,scale=384:-1,tile=7x8" -frames:v 1 -q:v 3 $E/build/control.jpg; cat $R
