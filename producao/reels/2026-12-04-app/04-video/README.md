# 04 · Vídeo · APP

Responsável: editor-de-video (sob o diretor-de-arte) · 03/12/2026 (feito pelo gerente, sem subagente)

## Arquivos
- `reel.json`: falas por cena, numerais, card final, módulo de cenas e lista de efeitos sonoros (`sfx`).
- `cenas.py`: as 5 cenas deste reel (lido por `producao/pipeline/gerar_reel.py` pela chave `cenas_modulo`).
- `animatic/`: projeto HyperFrames **sem voz**, tempos estimados.
  - `animatic/reel-app-animatic.mp4` (fora do Git): 1080×1920, 30 fps, 43,45 s, sem áudio.
  - `animatic/reel-app-animatic-som.mp4` (fora do Git): o mesmo com trilha ambiente e efeitos, sem voz. −32 LUFS integrado de propósito: trilha e efeitos no nível que terão sob a voz; a normalização em −14 LUFS só acontece com a voz.
  - `animatic/frames/`: 16 PNG de conferência + `contact-sheet-1.jpg` e `contact-sheet-2.jpg`.
  - `animatic/timing.json`: tempo estimado de cada palavra e cena.
  - `animatic/.media/audio/sfx/`: cópia dos efeitos CC0 do AGÊNCIA (créditos em `producao/reels/2026-12-07-agencia/04-video/final/CREDITOS-AUDIO.md`).

## Comandos
```bash
# animatic
python3 producao/pipeline/gerar_reel.py producao/reels/2026-12-04-app/04-video/reel.json --check --render --frames 0.5,1.6,3.0,4.8,9.5,12.6,15.9,18.6,20.5,24.0,28.2,31.6,33.9,35.2,38.9,41.5
python3 producao/pipeline/trilha_sfx.py producao/reels/2026-12-04-app/04-video/animatic

# final, quando a voz do Caio chegar (ver producao/pipeline/README.md)
python3 producao/pipeline/gerar_reel.py producao/reels/2026-12-04-app/04-video/reel.json \
  --voz producao/reels/2026-12-04-app/audio/voz.wav --transcricao producao/reels/2026-12-04-app/audio/transcript.json \
  --check --render --frames 1.0,15,36
cp -r producao/reels/2026-12-04-app/04-video/animatic/.media producao/reels/2026-12-04-app/04-video/final/
python3 producao/pipeline/trilha_sfx.py producao/reels/2026-12-04-app/04-video/final   # gera reel-app-final-som.mp4 em −14 LUFS
```

## Tempos estimados das cenas
| Cena | Início | Fim |
|---|---|---|
| hook | 0,00 | 6,01 |
| pedido | 6,01 | 13,09 |
| revelação | 13,09 | 22,12 |
| aviso | 22,12 | 34,30 |
| CTA | 34,30 | 39,85 |
| assinatura | 39,85 | 43,45 |
O estimador alonga palavras curtas; com o Caio falando em ritmo de conversa animada, o gancho deve cair para ~4 s e o total para ~41 s.

## Conferência (`hyperframes check`)
- **0 erros.** Avisos aceitos: filme sem som no HTML (o som entra depois no MP4), saída de quadro nas transições (janela girando para fora, cortina), cartão preto cobrindo os chips de propósito, legenda e frase do CTA perto da borda direita segura do TikTok (dentro da zona da casa, x ≤ 888), cena do hook com muitos elementos temporizados.
- Fonte mínima 28 px; texto dentro de x 120–888 e y 288–1248 (fora disso só formas e transições).
- Gancho B testado no gerador: funciona sem mudar código.
