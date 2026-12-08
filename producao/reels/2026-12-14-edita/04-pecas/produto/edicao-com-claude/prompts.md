# Prompts · Edição com Claude

Copie, troque o que está entre [colchetes] e cole no Claude Code, dentro da pasta do vídeo.

## 01 · Preparar (uma vez por computador)

```
Quero editar vídeos nesta pasta. Confere se o ffmpeg e o Whisper da OpenAI estão instalados. Se faltar algum, me explica o que vai instalar e pede a minha permissão antes de rodar cada comando. No fim, roda ffmpeg -version e whisper --help pra provar que funcionou.
```

## 02 · Transcrever (todo vídeo, primeiro passo)

```
O vídeo bruto é bruto/video.mp4. Extrai o áudio em audio/voz.wav (mono, 16 kHz), transcreve em português com o Whisper, modelo small, com tempo por palavra, e salva em audio/transcricao.json e audio/transcricao.txt. Me mostra as 10 primeiras palavras com início e fim pra eu conferir se bateu.
```

## 03 · Cortar (silêncios e frases repetidas)

```
Usa o silencedetect do ffmpeg e a audio/transcricao.json pra achar: silêncios maiores que 0,4 s e frases que eu repeti (fica sempre com a última vez que eu falei). Antes de cortar, me mostra uma tabela com início, fim e motivo de cada corte. Deixa 0,08 s de folga em volta da fala pra não comer sílaba. Depois que eu aprovar, gera cortes/cortado.mp4 e transcreve de novo o vídeo cortado, pra legenda usar os tempos novos.
```

## 04 · Reenquadrar (vídeo deitado para 9:16)

```
O vídeo está em 16:9. Gera uma versão 1080x1920 (9:16) recortando o centro, mas antes extrai 3 quadros em PNG (começo, meio e fim), olha cada um e me diz se o meu rosto fica dentro do recorte. Se não ficar, propõe outro ponto de corte.
```

## 05 · Legendar (legenda palavra por palavra)

```
Cria a legenda queimada no vídeo cortado: no máximo 3 palavras na tela, a palavra que estou falando em destaque (fundo [SUA COR], texto branco), fonte [SUA FONTE] em negrito, centralizada, com a base a 380 px do rodapé pra fugir dos botões do Reels. Usa os tempos de palavra da transcrição nova. Renderiza só os primeiros 10 segundos pra eu aprovar antes do vídeo inteiro.
```

## 06 · Animar (títulos e motion em código)

```
Cria uma animação em HTML e CSS, 1080x1920, para a frase "[SUA FRASE]": entra palavra por palavra no tempo da fala (use a transcrição), fundo [SUA COR], fonte [SUA FONTE]. Expõe uma função renderAt(t) que desenha o quadro do segundo t. Depois captura os quadros com o Playwright a 30 fps e junta com o ffmpeg num .mov com fundo transparente ou num .mp4. Me mostra 3 quadros em PNG antes de renderizar tudo.
```

## 07 · Áudio (trilha, efeitos e volume)

```
Mistura o áudio do vídeo final: a voz na frente; a trilha musica/trilha.mp3 baixa e abaixando sozinha quando eu falo (sidechain); os efeitos da pasta efeitos/ nos cortes que eu listar. Nivela com o loudnorm do ffmpeg em duas passagens, alvo -14 LUFS integrado e pico -1 dBTP. Me mostra a medição antes e depois.
```

## 08 · Exportar (arquivo pronto para postar)

```
Exporta final/reel.mp4: 1080x1920, 30 fps constante, H.264, yuv420p, áudio AAC 48 kHz. Confere com ffprobe e me mostra duração, resolução, fps e tamanho do arquivo.
```

## 09 · Revisar (antes de mostrar pra alguém)

```
Revisa o final/reel.mp4 como um editor chato: extrai um quadro PNG a cada troca de cena e em cada palavra destacada da legenda, olha cada quadro e me aponta: texto cortado ou fora da zona segura, legenda atrasada em relação à fala, erro de português, corte no meio de palavra e trecho mudo. Não corrige nada sozinho: me passa a lista com o segundo de cada problema.
```

## 10 · Capa (capa do reel)

```
Cria a capa do reel em 1080x1920 com o título "[SEU TÍTULO]" em no máximo 3 linhas, legível no tamanho da grade do perfil (confere reduzindo pra 270 px de largura), nas minhas cores. Salva em final/capa.png e me mostra.
```
