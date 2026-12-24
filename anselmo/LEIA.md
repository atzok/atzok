# Seu Anselmo Antena: fábrica de vídeos
- `motor/`: personagem (`anselmo.js`), objetos (`objetos.js`), câmera/textos (`base.js`), render (`render.cjs`).
- `som/`: música e efeitos gerados uma vez; reutilizar.
- `episodios/NN-tema/`: `roteiro.txt`, `fala.mp3`, `palavras.json` (tempo de cada palavra), `cena.js`, `som.py`, `post.md`, `video.mp4`, `capa.jpg`.
- Preparar: `npm i` nesta pasta. Prévia: `bash motor/folha.sh 01-quintal /tmp/p.jpg 1 5 9` (também grava `tempos.json`).
- Final: `node motor/render.cjs 01-quintal tudo` (retoma de onde parou), `python3 episodios/01-quintal/som.py`, depois juntar `quadros/` e `trilha.wav` com ffmpeg.
- Voz: ElevenLabs `76HL176SMdq6ZlDH2vHd`, modelo `eleven_v3`, acelerada cerca de 1,2x com pausas cortadas.
