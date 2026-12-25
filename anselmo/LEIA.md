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

## Padrão de qualidade (o vídeo 2 é a régua)
- **Um lugar só, coeso:** o cenário inteiro existe do começo ao fim e a câmera passeia nele. Nada de objeto solto num gramado vazio.
- **Quadro cheio:** sempre algo perto da câmera, algo no meio e algo no fundo. Chão vazio ocupa no máximo um terço do quadro.
- **Câmera variada:** perto, de cima, baixa, de lado. Nunca três planos seguidos de frente.
- **Anselmo grande e fazendo alguma coisa:** pega, planta, aponta, anda. Mão na cintura só de vez em quando.
- **Fala:** frases que se ligam, ritmo dos vídeos 1 e 2 (perto de 2,6 a 2,8 palavras por segundo). Gravar mais de uma tomada e escolher.
- **Som:** cada ação importante tem o seu som. Volume perto de -14 LUFS e pico abaixo de -1 dB.
- **Sem pressa:** um vídeo por vez, folha de conferência comparada com a do vídeo 2 antes de renderizar.

## Dois finais em todo vídeo (a partir do 10)
- **Instagram** (`video-instagram.mp4`): comentar a palavra, seguir a página, salvar e compartilhar.
- **YouTube** (`video-youtube.mp4`): comentar a palavra, se inscrever e ativar o sininho.

Como fazer: uma só fala com as duas chamadas no fim (primeiro Instagram, depois YouTube) e um só render.
1. `python3 motor/tomadas.py <episodio> 4` grava e mede quatro tomadas; `... usa <k>` escolhe.
2. A cena usa `motor/convite.js` para os botões e marca `t.seg` (chamada do Instagram) e `t.insc` (chamada do YouTube).
3. `bash motor/finais.sh <episodio> <quadro da capa>` monta os dois vídeos. Modelo: `episodios/10-largar-a-cidade`.

`motor/sitiozao.js` é o sítio completo num lugar só (casa, estrada, portão, horta, pomar, galinheiro, mata em volta).

## Episódios da cidade (11 a 15)
- Cenários: `bairro.js` (11 enchente), `quadra.js` (12 calor), `rio.js` (13 rio), `avenida.js` (14 trânsito), `calcada.js` (15 árvore e luz). `gente.js` cria pessoas variadas (`pessoa(i, bravo)`).
- `python3 motor/respira.py <episodio> 5.0`: alarga as pausas de fim de frase até o ritmo alvo, sem mexer na voz. Imprime o `SEG` e o `CORTE` da cena.
- `som.py` só lista os efeitos em `ev(g,t)`; `motor/doisfinais.py` monta as duas trilhas.
- `bash motor/folhap.sh <episodio> <saida.jpg> <segundos…>`: prévia em paralelo (menos de um minuto).
- `bash motor/crit.sh <episodio> <saida.jpg> [.1|.62|.93]`: folha crítica, um quadro por plano no começo, meio ou fim. **Rodar as três antes de renderizar.**

### Régua de direção de arte (a do primeiro vídeo)
- Anselmo grande: câmera a ~2,7 m na conversa, ~4,5 m quando mostra um objeto. `motor/plano.js` (`aproxima`) refaz o enquadramento em volta dele; `semSol` tira o sol de trás do título.
- Nada cortado na borda, nada tampando a câmera, nenhuma etiqueta em cima do assunto ou do título (`y` fixo na etiqueta resolve).
- Pouco chão vazio, cor saturada, vidro verde-azulado com reflexo, casa com coisa dentro.
- Mudou a cena? Apagar `quadros/*.jpg` antes do render (ele pula os que já existem).
- Conferir sempre o corte da versão YouTube quadro a quadro: nenhum botão do Instagram pode aparecer antes do "INSCREVER-SE".

## Episódios do campo (16 a 20)
- Cenários: `casona.js` (16 casa de campo), `rodas.js` (17 sítio em rodas), `porquinhos.js` (18 bioconstrução), `estacoes.js` (19 época de plantar), `lote.js` (20 casa no lote).
- `motor/troca.py`: `ed(arquivo,[(velho,novo)])` troca trechos que aparecem uma única vez.
- `bash motor/confere.sh <episodio>`: duração, volume, transcrição dos finais e quadros em volta do corte do YouTube. Rodar em todo vídeo antes de entregar.
- Fila de renders: esperar pelo número do processo (`tail --pid=N -f /dev/null`). Esperar por nome trava, porque o filtro acha a própria linha de comando.

## Como se plantava antigamente (21 a 25)
- 21 Ásia (arroz, peixe e pato), 22 Europa (três campos), 23 África (zaí), 24 Andes (terraços e chunho), 25 Amazônia (terra preta).
- **Camiseta nova do 21 em diante:** `anselmo({camisa:'estrela'})`, vermelha com estrela branca no peito. Sem o parâmetro, volta o xadrez dos episódios 1 a 20.
- `motor/filme.js`: monta o episódio por planos (`plano`, `rot`, `tit`, `forte`, `em(segundo)`, `roda`). O som usa o nome do plano como chave de tempo.
- `motor/antigo.js` (chão, serra, mata, povo, terraços, corte do solo) e `motor/epoca.js` (boi, cavalo, lhama, casas, plantas).
- `bash motor/folha.sh <episodio> <prefixo> [frações]`: grava `tempos.json` e gera as folhas críticas.
- Povos reais: roupa simples, gente trabalhando, sem fantasia nem caricatura.
