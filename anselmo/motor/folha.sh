# folha de prévias: bash motor/folha.sh <episodio> <saida> <segundos...>
ep=$1; out=$2; shift 2; cd "$(dirname "$0")/.."; rm -f episodios/$ep/*.previa.jpg
timeout 200 node motor/render.cjs $ep "$@" && ffmpeg -v error -y -framerate 1 -i episodios/$ep/%02d.previa.jpg -vf "scale=400:-1,tile=5x$(( ($#+4)/5 ))" -frames:v 1 -threads 1 $out
