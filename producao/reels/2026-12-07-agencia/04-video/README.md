# 04 · Vídeo · AGÊNCIA

Responsável: editor-de-video (sob o diretor-de-arte) · 03/12/2026

## O que existe
- `reel.json`: roteiro em dados (falas por cena, numerais na tela, duração do card final).
- `animatic/`: projeto HyperFrames gerado por `producao/pipeline/gerar_reel.py`, **sem voz**, tempos estimados.
  - `animatic/reel-agencia-animatic.mp4` (fora do Git): 1080×1920, 30 fps, 43,7 s, sem áudio.
  - `animatic/frames/frame-00-at-1s.png` (hook), `frame-01-at-20.5s.png` (revelação), `frame-02-at-37s.png` (CTA).
  - `animatic/timing.json`: tempo estimado de cada palavra e cena.
- `final/`: ainda não existe. Sai quando a voz do Caio chegar (ver `producao/pipeline/README.md`).

## Tempos estimados das cenas
| Cena | Início | Fim |
|---|---|---|
| hook | 0,00 | 3,91 |
| time | 3,91 | 12,77 |
| revelação | 12,77 | 24,40 |
| aprovar | 24,40 | 33,75 |
| CTA | 33,75 | 40,05 |
| assinatura | 40,05 | 43,65 |

## Conferência
- `hyperframes check`: passou. Avisos aceitos: filme sem som (é animatic, a voz não existe ainda) e trilha de legenda densa (44 grupos num arquivo só, de propósito).
- Zona segura, fonte mínima 28 px e contraste WCAG AA: sem apontamento.

## Som (para a versão final)
Clique de tecla nas digitações, "tic" nas bolinhas, whoosh no flood do CTA, "plim" nos ✓. Só efeitos com licença comercial; registrar origem aqui.

## Final v1 · 03/12/2026
- Voz: "Agência Claude roteiro áudio 2.m4a" (Drive, pasta Bruto), take único do Caio. Tratamento: highpass 80 Hz, pausas acima de 0,25 s encurtadas (−35 dB), atempo 1,08 para caber no tempo.
- Arquivo: `04-video/final/reel-agencia-final.mp4` (fora do Git), 1080×1920, 30 fps, 46,4 s (42,5 s de fala + assinatura).
- Áudio: −14,0 LUFS integrado, pico −3,6 dBTP (loudnorm em duas passadas sobre o render; o gerador sozinho saiu em −11,7 LUFS).
- Sem trilha nem efeitos sonoros nesta versão.
- Frames de conferência em `04-video/final/frames/`.

## Final v2 com trilha e efeitos · 03/12/2026
- Arquivo: `04-video/final/reel-agencia-final-som.mp4` (fora do Git), 46,4 s, −14,5 LUFS integrado, pico −1,5 dBTP.
- Trilha original em código, abaixando sob a voz (sidechain); efeitos ~12 dB abaixo da voz. Gerado por `producao/pipeline/trilha_sfx.py <pasta final>`.
- Licenças e origens em `04-video/final/CREDITOS-AUDIO.md`.
- v3 (pedido do Caio): trilha trocada por música ambiente bem baixa (pad suave, ~18 dB abaixo da voz). Mesmo arquivo `reel-agencia-final-som.mp4`, −14,3 LUFS, pico −1,5 dBTP.
