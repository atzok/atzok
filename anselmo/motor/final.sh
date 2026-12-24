# bash motor/final.sh <episodio> [quadro da capa]: renderiza, mixa e monta o video.mp4
set -e; cd "$(dirname "$0")/.."; P=episodios/$1; node motor/render.cjs $1 tudo; python3 $P/som.py
ffmpeg -v error -y -framerate 30 -i $P/quadros/%05d.jpg -i $P/trilha.wav -c:v libx264 -crf 22 -preset fast -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart $P/video.mp4
cp $P/quadros/$(printf %05d ${2:-36}).jpg $P/capa.jpg; ffprobe -v error -show_entries stream=codec_type,duration -of compact $P/video.mp4; ls $P/quadros/*.jpg | wc -l
ffmpeg -v error -y -i $P/video.mp4 -vf "fps=1/1.7,scale=200:-1,tile=10x4" -frames:v 1 -threads 1 $P/folha.previa.jpg
