# Reforma do banheiro (short 9:16, 68,6 s)

Cena 3D em three.js, sincronizada com a narração (voz Ätzøk, ElevenLabs).

1. `npm i && mkdir -p aud sfx fr`
2. `python3 voz.py && python3 junta.py eleven_v3` (voz e `words.json`)
3. `python3 sfx.py && python3 mix.py` (efeitos, música e mixagem)
4. `npx esbuild cena.js --bundle --outfile=bundle.js && bash tudo.sh` (quadros em `fr/`)
5. `ffmpeg -framerate 30 -i fr/f_%05d.jpg -i mix.wav -c:v libx264 -crf 19 -pix_fmt yuv420p -c:a aac -shortest reforma-banheiro.mp4`

Gerar a voz de novo muda os tempos: ajuste a lista `C` e os tempos de `estado()` em `cena.js`, e a lista `E` em `mix.py`.
