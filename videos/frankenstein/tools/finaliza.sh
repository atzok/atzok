#!/bin/bash
# uso: tools/finaliza.sh <entrada.mp4> <saida.mp4> [inicio_do_bloco_inscreva_em_s]
# mixa clique/sino (se houver bloco inscreva), normaliza para -14 LUFS e codifica.
set -e
IN=$1; OUT=$2; T=$3; TMP=$(mktemp -d)
if [ -n "$T" ]; then
  ffmpeg -hide_banner -loglevel error -y -f lavfi -i "anoisesrc=d=0.04:c=white:a=0.9:r=48000" -af "highpass=f=1500,afade=t=out:st=0:d=0.04" $TMP/click.wav
  ffmpeg -hide_banner -loglevel error -y -f lavfi -i "aevalsrc='0.5*sin(2*PI*1568*t)*exp(-4*t)+0.25*sin(2*PI*3136*t)*exp(-6*t)+0.15*sin(2*PI*2093*t)*exp(-5*t)':s=48000:d=1.4" $TMP/sino.wav
  c1=$(python3 -c "print(int(($T+1.15)*1000))"); c2=$(python3 -c "print(int(($T+2.05)*1000))"); s=$(python3 -c "print(int(($T+2.2)*1000))")
  ffmpeg -hide_banner -loglevel error -y -i "$IN" -i $TMP/click.wav -i $TMP/click.wav -i $TMP/sino.wav -filter_complex \
   "[1]adelay=$c1|$c1,volume=0.5[a1];[2]adelay=$c2|$c2,volume=0.5[a2];[3]adelay=$s|$s,volume=0.35[a3];[0:a][a1][a2][a3]amix=inputs=4:normalize=0:duration=first[a]" \
   -map 0:v -map "[a]" -c:v copy -c:a pcm_s16le $TMP/mix.mov
else
  ffmpeg -hide_banner -loglevel error -y -i "$IN" -c:v copy -c:a pcm_s16le $TMP/mix.mov
fi
J=$(ffmpeg -hide_banner -i $TMP/mix.mov -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/^{/,/^}/p')
g(){ echo "$J" | python3 -c "import json,sys;print(json.load(sys.stdin)['$1'])"; }
ffmpeg -hide_banner -loglevel error -y -i $TMP/mix.mov -af "loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=48000" \
  -c:v libx264 -preset slow -b:v 8M -maxrate 10M -bufsize 16M -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 192k "$OUT"
rm -rf $TMP
ffmpeg -hide_banner -i "$OUT" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I:|Peak:)"
