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
1. Vídeo "áudio da vovó" produzido (36,9 s, 575 créditos no mês até aqui). Falta o dono assistir e postar.
2. Ver o vídeo e ajustar volume dos efeitos/música se preciso (sem gerar de novo).

## Nova linha do canal (decidida em 10/12): curiosidades
Formato: Caê pergunta em choque → família explica em 3-4 falas com cena que mostra o processo (cenário animado, elenco menor) → piada do Pipoca/Caê → "Comenta X se você não sabia!". Fatos sempre conferidos.
- Feito: "Por que chove?" (`episodios/2026-12-10-por-que-chove`, cenário animado `ciclo`).
- Feito: "Por que o céu é azul?" (cenário `luz`).
- Feito: "Por que o gelo boia?" (cenário `gelo`).
- Feito: "De onde vem o trovão?" (cenário `tempestade`, som `trovao`, campo `sfx` na cena).
- Fila: por que o mar é salgado, dia e noite, vulcão, vida sem luz elétrica, pirâmides.
- Cada tema novo pede um cenário que explica (como `ciclo` em `personagens/cenarios.js`, recebe o quadro `f` para animar).

## Refino (feedback do dono, 10/12)
- Feito: câmera com planos (aberto, médio, close com fundo desfocado), cabeça que mexe separada do corpo, olhar para quem fala, boca com 3 aberturas, antecipação antes do pulo, luz e vinheta, render em qualidade maior. Expressões novas: duvida, medo, pensando, convencido; o gancho pode ser qualquer reação forte (não só choque).
- Vozes: `voz.mjs` tem dois ajustes (`v2` multilíngue mais estável; `v3` com etiqueta de emoção). Escolha em `vozes.json` com `"_modelo"`. Amostra para o dono: `canal/marca/vozes-AB.mp3` (A=v2, B=v3). Escolha do dono: Caê = v2, Vovó = v3 (campo "modelo" em vozes.json); demais em v2.

## Acabamento v3 (14/12)
- Desenho: contorno mais fino e quente, cabeça arredondada, sombreado em degradê na pele e na roupa, bochecha rosada suave, luz ambiente nos cenários.
- Movimento: vídeo a 60 quadros por segundo (meio-quadros), boca suavizada, piscada com meio-fechado, sobrancelhas acompanham a fala, tremidas mais suaves.
- Gemini não funciona aqui: a chave está bloqueada para a API (API_KEY_SERVICE_BLOCKED). Para usar, criar chave no Google AI Studio.

## Regras de economia
- Créditos da ElevenLabs: nada de testes repetidos; efeitos gerados uma única vez.
- Tokens do Claude: respostas curtas; roteiros em lote quando possível.
- Gemini para roteiros: o dono ainda vai pôr a chave no ambiente (Network secrets, site `generativelanguage.googleapis.com`, cabeçalho `x-goog-api-key`, ou variável `GEMINI_API_KEY`). `tools/ia.sh` já tenta o Gemini primeiro.
- Banner do canal: oferecido, não feito.


## Estilo plano (desde 21/12)
- Vídeo "Por que o mar é salgado?" feito no estilo plano (`canal/plano/`). Para usar: `"estilo": "plano"` no roteiro.json.
- Cenários do estilo plano: praia (conversa) e rochas, rio, evapora, sal (explicam; só quem fala aparece, pequeno no canto).
- Para um tema novo no estilo plano, é preciso desenhar os cenários explicativos dele em `plano/plano.js` (objeto CEN).
