#!/bin/bash
# Produce un episodio completo: voz, audio y video. Uso: ./armar.sh EPISODIO [MODELO_VOZ.onnx]
# Se puede interrumpir y volver a lanzar: conserva las partes que ya están completas.
main(){ set -e; cd "$(dirname "$0")"; exec 9>/tmp/armar.lock; flock 9; export E=$1 B=$1/build P=600; mkdir -p $B/partes
export OMP_NUM_THREADS=1 PYTHONWARNINGS=ignore
[ -n "$2" ] && python voz.py $E "$2"
export N=$(python render.py $E tiempos | cut -d' ' -f1)
python audio.py $E > $B/audio.log 2>&1 &
parte(){ o=$B/partes/$(printf %03d $1).mp4; a=$(($1*P)); b=$(((($1+1)*P)<N?(($1+1)*P):N)); [ "$(ffprobe -v error -count_packets -show_entries stream=nb_read_packets -of csv=p=0 $o 2>/dev/null)" = $((b-a)) ] && return 0; python render.py $E video $o $a $b 2>>$B/err.log; }
export -f parte; seq 0 $(((N-1)/P)) | xargs -P4 -I{} bash -c 'parte {}'
wait; for i in $(seq 0 $(((N-1)/P))); do echo "file 'partes/$(printf %03d $i).mp4'"; done > $B/lista.txt
ffmpeg -y -v error -f concat -safe 0 -i $B/lista.txt -i $B/audio.wav -c:v copy -c:a aac -b:a 256k -movflags +faststart $B/$(basename $E).mp4
echo "$E listo: $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 $B/$(basename $E).mp4) cuadros esperados $N"; }
main "$@"; exit
