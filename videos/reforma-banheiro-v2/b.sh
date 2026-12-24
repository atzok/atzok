(cd .. && npx esbuild v2/cena.js --bundle --outfile=v2/bundle.js --log-level=warning)
rm -f fr/t_*; printf '%s\n' "$@" | xargs -P3 -n $(( ($#+2)/3 )) node render.cjs t 1 2>&1 | grep -v ' ms$' | head -20
ffmpeg -v error -y -pattern_type glob -i 'fr/t_*.jpg' -vf "scale=${SZ:-330}:-1,tile=${COL:-6}x${ROW:-3}" -frames:v 1 folha.jpg
