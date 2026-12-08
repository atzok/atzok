# Projeto de vídeo · regras para o Claude

Este arquivo é lido pelo Claude Code toda vez que você abre esta pasta. Preencha o que está entre [colchetes].

## Meu estilo
- Formato: 1080x1920 (9:16), 30 fps constante.
- Cores: destaque [#COR], texto [#COR], fundo dos títulos [#COR].
- Fonte da legenda: [NOME DA FONTE], negrito. Fonte dos títulos: [NOME DA FONTE].
- Legenda: no máximo 3 palavras na tela, palavra falada em destaque, base a 380 px do rodapé.
- Áudio: voz na frente, trilha baixa com sidechain, -14 LUFS integrado, pico -1 dBTP.

## Pastas
- `bruto/`: o original. Nunca altere nem apague nada aqui.
- `audio/`: voz extraída e transcrições.
- `cortes/`, `animacao/`, `efeitos/`, `musica/`: trabalho.
- `final/`: só o que foi aprovado.

## Como trabalhar comigo
- Antes de instalar qualquer coisa, explique o que é e peça permissão.
- Antes de cortar, mostre a tabela de cortes e espere eu aprovar.
- Antes de renderizar o vídeo inteiro, mostre 10 segundos ou 3 quadros em PNG.
- Use só músicas e efeitos que estão em `musica/` e `efeitos/`; anote a origem em `CREDITOS.md`.
- Nunca invente texto na tela que eu não falei.

## Receita "edita o reel"
Quando eu disser "edita o reel": transcreve bruto/video.mp4; me mostra a tabela de cortes e espera eu aprovar; corta e transcreve de novo; aplica a legenda do meu estilo; mistura o áudio; exporta final/reel.mp4; revisa como editor chato e me mostra a lista de problemas. Pare e espere a minha aprovação depois dos cortes e no fim.
