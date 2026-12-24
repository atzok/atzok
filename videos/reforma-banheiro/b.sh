npx esbuild cena.js --bundle --outfile=bundle.js --log-level=warning
rm -f fr/t_*; printf '%s\n' "$@" | xargs -P3 -n $(( ($#+2)/3 )) node render.cjs t ${SC:-.5}
ffmpeg -v error -y -pattern_type glob -i 'fr/t_*.jpg' -vf "scale=330:-1,tile=${COL:-6}x${ROW:-2}" -frames:v 1 folha.jpg
