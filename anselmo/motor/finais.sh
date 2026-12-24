# bash motor/finais.sh <episodio> [quadro da capa]: um render, dois vídeos (video-instagram.mp4 e video-youtube.mp4)
set -e; cd "$(dirname "$0")/.."; P=episodios/$1; node motor/render.cjs $1 tudo; [ -n "$SEM_SOM" ] || python3 $P/som.py
python3 - $P <<'X'
import json,sys,os
P=sys.argv[1];t=json.load(open(P+'/tempos.json'));N=round(t['total']*30);s=round(t['seg']*30);i=round(t['insc']*30)
for n,q in(('ig',range(i)),('yt',[*range(s-4),*[s-5]*5,*range(i+1,N)])): open(f'{P}/lista-{n}.txt','w').write(''.join(f"file 'quadros/{k:05d}.jpg'\nduration 0.0333333\n" for k in q))
X
for v in ig:instagram yt:youtube; do ( a=${v%%:*}; o=$P/video-${v##*:}.mp4
ffmpeg -v error -y -f concat -r 30 -i $P/lista-$a.txt -i $P/trilha-$a.wav -map 0:v -map 1:a -r 30 -c:v libx264 -crf 22 -preset fast -pix_fmt yuv420p -af "aresample=176400,alimiter=limit=0.7:level=false:attack=3:release=80,aresample=44100" -c:a aac -b:a 256k -shortest -movflags +faststart $o
ffprobe -v error -show_entries stream=codec_type,duration,nb_frames -of compact $o; ffmpeg -hide_banner -i $o -vn -af loudnorm=print_format=summary -f null - 2>&1 | grep "Input [IT]"
ffmpeg -v error -y -i $o -vf "fps=1/1.7,scale=200:-1,tile=10x5" -frames:v 1 -threads 1 $P/folha-$a.previa.jpg ) & done; wait
cp $P/quadros/$(printf %05d ${2:-36}).jpg $P/capa.jpg; rm -f $P/lista-*.txt $P/fala-??.wav
