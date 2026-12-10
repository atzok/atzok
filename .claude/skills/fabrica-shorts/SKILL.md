---
name: fabrica-shorts
description: Use quando o dono do canal der um tema de história para um novo Short da família (Caê, Mamãe Lu, Duda, Vovó Zizi, Pipoca). Gera roteiro com IA gratuita, espera aprovação, e produz vídeo, capa, título e checklist.
---

# Fábrica de Shorts

Responda sempre em português, curto. Nunca escreva o roteiro você mesmo: use o comando (IA gratuita via OmniRoute), para economizar tokens.

1. Gere o roteiro:
   `node canal/fabrica/episodio.mjs roteiro "<tema>"`
   A primeira linha impressa é a pasta do episódio.
2. Mostre ao dono só o título, a capa (2 linhas) e as falas numeradas, no formato `N. Personagem (expressão, cenário): fala`. Pergunte se aprova ou o que mudar.
3. Se pedir mudanças, edite `roteiro.json` na pasta. Personagens: caetano, mae, duda, vovo, pipoca. Expressões: normal, choque, risada, choro, raiva, estrela. Cenários: rua, sala, cozinha, quarto, parque, escola. Regras: título com até 50 caracteres e sem #, primeira cena em choque ou estrela, última fala começa com "Comenta", falas somando 400 a 750 caracteres, sem marcas e sem "se inscreve". Para refazer tudo, rode o passo 1 de novo.
4. Com a aprovação, produza:
   `node canal/fabrica/episodio.mjs produzir <pasta>`
5. Envie `video.mp4` e `capa.png` ao dono, e cole o conteúdo de `titulo.txt` e `checklist.md`.

Se der erro de voz (ElevenLabs), diga qual fala falhou e pare. As vozes ficam em `canal/fabrica/vozes.json`.
