rm -f fr/f_*;for i in 0 1 2 3;do node render.cjs f 1 $i 2058 4 & done;wait;ls fr/f_*|wc -l
ffmpeg -v error -y -framerate 30 -i fr/f_%05d.jpg -i mix.wav -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -vf "scale=out_color_matrix=bt709:out_range=tv" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -shortest -movflags +faststart v2.mp4;ls -la v2.mp4
