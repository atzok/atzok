# Canal de shorts: onde paramos

## Pronto
- Família em código (`canal/personagens/`), 6 cenários, avatar (`canal/marca/avatar.png`).
- Fábrica: `node canal/fabrica/episodio.mjs roteiro "<tema>"` e depois `produzir <pasta>`; skills `fabrica-shorts` e `analise-48h`.
- Vozes aprovadas para uso (`canal/fabrica/vozes.json`): Caê = Caetano, Mamãe = Mamãe, Pipoca = Ätzøk (vozes da conta); Duda = Nandinha, Vovó = Bianca (biblioteca). ElevenLabs no plano Creator (121 mil créditos/mês). Um vídeo de 40 s custa cerca de 600 créditos. Falas já geradas são reaproveitadas (não gastam de novo).
- Episódio 1 (Pipoca falando) feito com as vozes antigas; não refazer por enquanto.

## Feito em 10/12
- Animação nova (`canal/fabrica/cena.js`): corpo inclina e balança, braços gesticulam, pulo com achatamento no choque e na estrela, risada sacode; elenco de até 3 por cenário (quem fala em destaque, os outros menores e mais escuros, reagem ao choque e à risada); entram e saem pelos lados; troca de cenário com zoom rápido e flash; fundo com leve zoom, vinheta e objetos (`objetos` em cada cena, lista em `roteiro.mjs`/`personagens/objetos.js`).
- Efeitos em `canal/sfx/` (whoosh, boing, pop, latido, risada, música de 20 s em loop), gerados uma vez (`node canal/fabrica/sfx.mjs` só gera o que falta). Entram sozinhos na trilha: whoosh na troca de cenário, boing no choque, pop na estrela, latido quando o Pipoca entra, risada no fim das falas com risada, música baixinha (12%).
- Roteiro do vídeo novo escrito: `canal/episodios/2026-12-10-audio-da-vovo/roteiro.json` (521 caracteres, cerca de 37 s).

## Próxima sessão
1. Se o dono aprovou o roteiro: `node canal/fabrica/episodio.mjs produzir canal/episodios/2026-12-10-audio-da-vovo` (cerca de 550 créditos).
2. Ver o vídeo e ajustar volume dos efeitos/música se preciso (sem gerar de novo).

## Regras de economia
- Créditos da ElevenLabs: nada de testes repetidos; efeitos gerados uma única vez.
- Tokens do Claude: respostas curtas; roteiros em lote quando possível.
- Gemini para roteiros: o dono ainda vai pôr a chave no ambiente (Network secrets, site `generativelanguage.googleapis.com`, cabeçalho `x-goog-api-key`, ou variável `GEMINI_API_KEY`). `tools/ia.sh` já tenta o Gemini primeiro.
- Banner do canal: oferecido, não feito.
