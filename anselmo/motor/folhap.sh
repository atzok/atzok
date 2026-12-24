# folha de prévias em paralelo (3 navegadores): bash motor/folhap.sh <episodio> <saida> <segundos...>
ep=$1; out=$2; shift 2; cd "$(dirname "$0")/.."; T=$(mktemp -d); n=$#; m=$(( (n+2)/3 )); a=("$@"); for j in 0 1 2; do (PREV=$T/$j; mkdir -p $PREV; s=("${a[@]:$((j*m)):$m}"); [ ${#s[@]} -gt 0 ] && PREVIA=$PREV timeout 170 node motor/render.cjs $ep "${s[@]}" >$T/$j.log || cat $T/$j.log) & done; wait
k=0; for j in 0 1 2; do for f in $T/$j/*.jpg; do [ -f "$f" ] && mv "$f" $T/$(printf %02d $k).jpg && k=$((k+1)); done; done
ffmpeg -v error -y -framerate 1 -i $T/%02d.jpg -vf "scale=400:-1,tile=5x$(( (n+4)/5 ))" -frames:v 1 -threads 1 $out; rm -rf $T
