# Canal de shorts: onde paramos (2026-12-10)

## Pronto
- Família em código (`canal/personagens/`), 6 cenários, avatar do canal (`canal/marca/avatar.png`).
- Fábrica: `node canal/fabrica/episodio.mjs roteiro "<tema>"` e depois `produzir <pasta>`; skills `fabrica-shorts` e `analise-48h`.
- Episódio 1 produzido: "E se o seu CACHORRO começasse a falar?" (roteiro escrito pelo Claude, porque as IAs gratuitas escreveram mal).
- Vozes: as 3 vozes da conta ElevenLabs (Caetano, Mamãe, Ätzøk). Duda e Vovó usam a Mamãe com o tom ajustado (`canal/fabrica/vozes.json`). Amostra em `canal/marca/amostra-vozes.mp3`.

## Pendente
1. Dono aprovar as vozes (falta a amostra da Vovó). Créditos da ElevenLabs esgotados até a renovação mensal (plano grátis: 10.000/mês, cerca de 600 por vídeo de 40 s).
2. Refazer o episódio 1 com as vozes novas.
3. Efeitos sonoros (whoosh na troca de cena, boing no susto, latido, risadas).
4. Lapidar as animações e as cenas.
5. Gemini para os roteiros: o dono põe a chave no ambiente (Network secrets, site `generativelanguage.googleapis.com`, cabeçalho `x-goog-api-key`, ou variável `GEMINI_API_KEY`). `tools/ia.sh` já tenta o Gemini primeiro.
6. Banner do canal (ofereci, não foi feito).
