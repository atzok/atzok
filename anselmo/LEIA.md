# Seu Anselmo Antena: fábrica de vídeos
- `motor/`: personagem (`anselmo.js`), objetos (`objetos.js`), câmera/textos (`base.js`), render (`render.cjs`).
- `som/`: música e efeitos gerados uma vez; reutilizar.
- `episodios/NN-tema/`: `roteiro.txt`, `fala.mp3`, `palavras.json` (tempo de cada palavra), `cena.js`, `som.py`, `post.md`, `video.mp4`, `capa.jpg`.
- Preparar: `npm i` nesta pasta. Prévia: `bash motor/folha.sh 01-quintal /tmp/p.jpg 1 5 9` (também grava `tempos.json`).
- Final: `bash motor/final.sh 01-quintal 78` (render, som, `video.mp4`, `capa.jpg` do quadro 78 e folha de conferência). Retoma de onde parou; um vídeo de 65 s leva uns 5 minutos.
- Render: um navegador por página (`render.cjs`), para usar os 4 núcleos. Prévia no meio do render atrasa os dois.
- Voz: Ätzøk na ElevenLabs (`uryfaA1hk373NdUgXjsg`), modelo `eleven_v3`, fala natural, sem acelerar nem cortar pausas: `python3 motor/voz.py <episodio>`. Texto em mineiro leve (ocê, trem, sô, bão).
- Cenários novos: `tempo.js` (campo, chuva, sol, lua, noite), `agua.js` (captação de chuva), `terra.js` (casa de terra), `fogo.js` (fogo, fumaça, corte do chão), `roca.js` (carro, trator, vizinho, galinheiro).
- Cenários prontos: `cidade.js` (prédio e varandas), `camping.js` (barraca em camadas), `corte.js` (casa cortada ao meio), `morro.js` (terreno em rampa, casa em pilares), `sitio.js` (bichos e plantas).
