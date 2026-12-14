# Sol 2: "O apagão de Quebec e o quase de 2012"

Vídeo vertical 1080×1920 de 53,5 s para @curiosidades.historicas.ia. É a continuação do piloto do Sol (Carrington, 1859); o fim da Sol 1 promete a parte 2.

## Roteiro (narração, voz Ätzøk, eleven_multilingual_v2)

O texto fica em `assets/audio/script.txt` e os tempos de cada palavra em `assets/audio/words.json`. O MP3 não vai para o git: para refazer, gere de novo com `/v1/text-to-speech/uryfaA1hk373NdUgXjsg/with-timestamps`.

## Cenas

| # | Arquivo | Tempo | Visual |
|---|---------|-------|--------|
| 1 | abertura | 0–5,2 | aurora (F. Church) com torres de energia em silhueta, contador 2026→1989 |
| 2 | sol | 5,2–7,35 | erupção real (NASA SDO) |
| 3 | correntes | 7,35–11,15 | corrente subindo do chão e correndo pelos cabos (gráfico) |
| 4 | apagao | 11,15–18,7 | cronômetro até 01:30, cidade apaga, 6 milhões, 9 horas, neve |
| 5 | aurora | 18,7–22,3 | mapa: aurora descendo até Texas e Flórida |
| 6 | quase | 22,3–24,9 | tipografia: "a parte que quase ninguém sabe" |
| 7 | ano2012 | 24,9–30,9 | Sol inteiro (NASA SDO), contador 1989→2012, "= 1859" |
| 8 | orbita | 30,9–37,05 | esquema visto de cima: a erupção vai para a STEREO-A; uma semana antes, apontaria para a Terra |
| 9 | stereo | 37,05–40,55 | a sonda STEREO atingida pela onda |
| 10 | chance | 40,55–46,3 | Pete Riley: 10 anos, 12% |
| 11 | final | 46,3–53,5 | PARTE 3 · E SE FOSSE HOJE? · balão "comenta SOL" · moeda + perfil |

As cenas 1–5 e 7–10 saem de `tools/cenas.py` (rode na pasta do projeto; ele sobrescreve esses arquivos). As legendas karaokê saem de `tools/legendas.py`.

## Fatos e fontes

- 13 mar. 1989, ~2h44: a rede da Hydro-Québec cai em menos de 90 segundos; 6 milhões de pessoas ficam ~9 horas sem luz. As causas foram as ejeções de 10 e 12 de março e as correntes induzidas no solo. A aurora foi vista até no Texas e na Flórida (Hydro-Québec; Scientific American; NOAA).
- 23 jul. 2012: ejeção de massa coronal tão forte quanto a de Carrington (Daniel Baker). Ela atingiu a sonda STEREO-A, que registrou tudo. "Se a erupção tivesse ocorrido uma semana antes, a Terra estaria na linha de fogo" (Baker, NASA). Essa semana se refere à rotação do Sol, e não à órbita da Terra.
- Pete Riley (Space Weather, 2012): ~12% de chance de uma tempestade do porte de Carrington atingir a Terra em 10 anos.

## Créditos (colocar na legenda do post)

Música: "Echoes of Time v2", de Kevin MacLeod (incompetech.com).
Licença Creative Commons: By Attribution 4.0 — https://creativecommons.org/licenses/by/4.0/

Imagens: NASA/SDO (vídeos do Sol, domínio público); modelo da sonda STEREO (NASA, domínio público); Frederic E. Church, "Aurora Borealis" (1865); É. L. Trouvelot, "Aurora Borealis" (1872). Todas via Wikimedia Commons. Mapa: Natural Earth.

## Licença artística

- O esquema da órbita está fora de escala.
- As torres, a cidade e a neve são ilustrações.
- A pintura de Church não mostra Quebec.
