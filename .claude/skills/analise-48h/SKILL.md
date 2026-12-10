---
name: analise-48h
description: Use quando o dono trouxer os números de um Short 48 horas depois de postar, para saber o que mudar no próximo vídeo.
---

# Análise de 48h

1. Peça os números do YouTube Studio, se faltarem: % que continuou assistindo (em vez de deslizar), duração média (s), duração do vídeo (s), segundo em que a curva cai e views.
2. Rode (a pasta é a do episódio em `canal/episodios/`):
   `node canal/analise/analise.mjs <pasta> '{"continuaram":70,"duracaoMedia":20,"duracaoVideo":45,"quedaSegundo":12,"views":3000}'`
3. Responda em no máximo 8 linhas, em português: o diagnóstico das regras e as 3 mudanças sugeridas. Lembre: não apagar Short que travou.
