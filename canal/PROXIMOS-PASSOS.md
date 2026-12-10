# Canal de shorts: onde paramos

## Pronto
- Família em código (`canal/personagens/`), 6 cenários, avatar (`canal/marca/avatar.png`).
- Fábrica: `node canal/fabrica/episodio.mjs roteiro "<tema>"` e depois `produzir <pasta>`; skills `fabrica-shorts` e `analise-48h`.
- Vozes aprovadas para uso (`canal/fabrica/vozes.json`): Caê = Caetano, Mamãe = Mamãe, Pipoca = Ätzøk (vozes da conta); Duda = Nandinha, Vovó = Bianca (biblioteca). ElevenLabs no plano Creator (121 mil créditos/mês). Um vídeo de 40 s custa cerca de 600 créditos. Falas já geradas são reaproveitadas (não gastam de novo).
- Episódio 1 (Pipoca falando) feito com as vozes antigas; não refazer por enquanto.

## Próxima sessão (pedido do dono)
1. **Melhorar a animação antes do vídeo novo:**
   - Movimento mais vivo: corpo inclina e balança, braços gesticulam mais, pulo nas reações (choque, estrela), personagem entra e sai de cena.
   - Mais de um personagem em cena quando a conversa é entre dois (quem fala fica em destaque).
   - Transições entre cenas (corte com whoosh, zoom rápido).
   - Cenas mais caprichadas (objetos ligados ao tema, profundidade).
2. **Efeitos sonoros:** whoosh na troca de cena, boing ou pop no susto, latido do Pipoca, risadas, e música de fundo baixinha. Gerar uma vez com a ElevenLabs (sound generation), guardar em `canal/sfx/` e reutilizar para sempre (não gerar por vídeo).
3. **Vídeo novo** com as vozes novas: Claude escreve o roteiro (as IAs gratuitas escreveram mal), o dono aprova, depois produz.

## Regras de economia
- Créditos da ElevenLabs: nada de testes repetidos; efeitos gerados uma única vez.
- Tokens do Claude: respostas curtas; roteiros em lote quando possível.
- Gemini para roteiros: o dono ainda vai pôr a chave no ambiente (Network secrets, site `generativelanguage.googleapis.com`, cabeçalho `x-goog-api-key`, ou variável `GEMINI_API_KEY`). `tools/ia.sh` já tenta o Gemini primeiro.
- Banner do canal: oferecido, não feito.
