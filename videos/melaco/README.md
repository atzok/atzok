# A onda de melaço (Boston, 1919)

Vídeo vertical 1080×1920 de 55,6 s para @curiosidades.historicas.ia, no estilo dos pilotos (Pompeia, Sol).

## Roteiro (narração, voz Ätzøk, eleven_multilingual_v2)

O texto fica em `assets/audio/script.txt` e os tempos de cada palavra em `assets/audio/words.json`. O MP3 não vai para o git: para refazer, gere de novo com `/v1/text-to-speech/uryfaA1hk373NdUgXjsg/with-timestamps`.

## Cenas

| # | Arquivo | Tempo | Visual |
|---|---------|-------|--------|
| 1 | abertura | 0–4,0 | panorama dos destroços, contador 2026→1919 |
| 2 | hora | 4,0–6,4 | capa do Boston Globe, "15 JAN · 12:30" |
| 3 | tanque | 6,4–11,35 | foto do tanque da Purity, contador 0→8,7 milhões de litros |
| 4 | rebites | 11,35–13,4 | chapa de aço com os rebites estourando (gráfico) |
| 5 | onda | 13,4–18,25 | onda em escala (1 m = 100 px) com prédio, trem elevado e pessoa; 8 M; 56 KM/H |
| 6 | destrocos | 18,25–25,4 | três fotos do dia: destroços, trilho torcido, Commercial Street |
| 7 | vitimas | 25,4–30,05 | 21 mortos, 150 feridos, sobre a capa do Globe |
| 8 | quase | 30,05–32,9 | tipografia: "a parte que quase ninguém sabe" |
| 9 | vazamento | 32,9–37,8 | tanque vazando, depois pintado de marrom (gráfico) |
| 10 | cola | 37,8–44,3 | rua tomada pelo melaço; termômetro caindo; "3× mais grosso" |
| 11 | cheiro | 44,3–48,4 | placa histórica no local, "por décadas" |
| 12 | final | 48,4–55,6 | PARTE 2 · O JULGAMENTO · balão "comenta MELAÇO" · moeda + perfil |

As cenas 1–7 e 9–11 saem de `tools/cenas.py` (rode na pasta do projeto; ele sobrescreve esses arquivos). As legendas karaokê saem de `tools/legendas.py`.

## Fatos e fontes

- 15 jan. 1919, ~12h30: o tanque da Purity Distilling (U.S. Industrial Alcohol), na Commercial Street, North End, se rompe. Ele tinha ~15 m de altura, guardava ~8,7 milhões de litros (2,3 milhões de galões) e foi erguido em 1915.
- Onda de ~7,6 m (25 pés; as estimativas vão de 5 a 12 m) a ~56 km/h (35 mph). 21 mortos e ~150 feridos (Britannica, NPR, NBC).
- O tanque vazava desde o início; crianças colhiam o melaço que escorria. Ele foi pintado de marrom para disfarçar os vazamentos (Stephen Puleo, *Dark Tide*; Wikipedia).
- Viscosidade: esfriar o melaço de 10 °C para 0 °C triplica a viscosidade, o que dificultou o resgate (Sharp, Kennedy e Rubinstein, Harvard, APS DFD 2016).
- O cheiro de melaço em dias quentes "por décadas" é relato de moradores, por isso o "dizem que".
- Gancho da parte 2: a empresa alegou sabotagem anarquista; em 1925 a justiça a responsabilizou.

## Créditos (colocar na legenda do post)

Música: "Lightless Dawn", de Kevin MacLeod (incompetech.com).
Licença Creative Commons: By Attribution 4.0 — https://creativecommons.org/licenses/by/4.0/

Imagens (Wikimedia Commons):
- Fotos de 1919: Boston Elevated Railway Company / City of Boston Archives, panorama do desastre, destroços sob o trilho elevado, foto do tanque e capa do Boston Daily Globe de 16 jan. 1919. Todas em domínio público.
- "Molasses Flood Historical Marker", foto de MLHalsey (CC BY-SA 3.0).

## Licença artística

- A cena da onda é um gráfico em escala, não uma reconstituição exata.
- As cenas "rebites" e "vazamento" são ilustrações.
