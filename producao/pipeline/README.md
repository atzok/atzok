# Pipeline do IA além do básico (@ia.alemdobasico)

Scripts que geram as peças a partir de texto. Rodar sempre da raiz do repositório.
Requisitos: Python 3.10+, Node 22 com Playwright (Chromium em `/opt/pw-browsers`), ffmpeg, e o CLI do HyperFrames em `~/.claude/skills/hyperframes/scripts/plugin-cli.mjs`.

| Arquivo | O que faz |
|---|---|
| `marca.py` | Tokens da marca (papel, tinta, laranja), fontes da `identidade/v2/fonts/`, fonte pixel 5×7, mascote do pacote v1 (sem redesenho), render HTML→PNG/PDF. |
| `render_html.mjs` | Renderiza HTML em PNG ou PDF com Playwright (espera as fontes). |
| `gerar_reel.py` | Gera o projeto HyperFrames do reel (animatic ou final) a partir do `04-video/reel.json`. Cenas próprias de um reel: chave `cenas_modulo` no reel.json (ex.: `reels/2026-12-04-app/04-video/cenas.py`); sem ela, valem as cenas do AGÊNCIA. |
| `trilha_sfx.py` | Trilha ambiente original + efeitos sonoros sobre o MP4 renderizado. `python3 producao/pipeline/trilha_sfx.py <pasta animatic ou final> [--mp4 X] [--saida Y] [--sfx DIR]`. Padrão: `<id do meta.json>.mp4` → `<id>-som.mp4`; eventos na chave `sfx` do reel.json (sem ela, os do AGÊNCIA). Sem voz (animatic), não normaliza. |
| `empacotar_agentes.py` | Monta `agencia-17-agentes.zip` e barra dado de cliente real ou nome antigo. |

Outros geradores: `producao/identidade/v2/gerar_identidade.py` (identidade v2) e `producao/reels/2026-12-07-agencia/04-pecas/pdf-agencia/gerar_pdf.py` (PDF da palavra AGÊNCIA).

## Reel: do roteiro ao MP4

### 1. Animatic (sem voz, tempos estimados)
```bash
python3 producao/pipeline/gerar_reel.py producao/reels/2026-12-07-agencia/04-video/reel.json \
  --check --render --frames 1.0,20.5,37.0
```
Saída em `04-video/animatic/`: `index.html` + `compositions/` (hook, time, revelacao, aprovar, cta, assinatura, legenda), `timing.json` (tempo de cada palavra e cena), MP4 e `frames/`.
Os tempos saem do texto (duração por tamanho da palavra, pausa na vírgula e no ponto), escalados para a fala caber entre `inicio_fala_s` e `fim_fala_estimado_s` do `reel.json`.

### 2. Final (com a voz do Caio)
1. O Caio grava uma frase por take e sobe na pasta "Bruto" do Drive. Junte os takes escolhidos num arquivo só, na ordem do roteiro (pausa curta entre frases), em `producao/reels/2026-12-07-agencia/audio/voz.wav` (a pasta `audio/` fica fora do Git).
2. Timestamps por palavra (Whisper, português):
   ```bash
   cd producao/reels/2026-12-07-agencia/04-video/animatic
   node ~/.claude/skills/hyperframes/scripts/plugin-cli.mjs transcribe ../../audio/voz.wav --model small --language pt --json
   # grava assets/transcript.json; use --model medium se tiver ruído
   cp assets/transcript.json ../../audio/transcript.json
   ```
   Leia o JSON antes de usar: palavra estranha demais ou repetida no fim (Whisper inventa texto no silêncio) deve ser apagada.
3. Gere o projeto final com os tempos reais:
   ```bash
   python3 producao/pipeline/gerar_reel.py producao/reels/2026-12-07-agencia/04-video/reel.json \
     --voz producao/reels/2026-12-07-agencia/audio/voz.wav \
     --transcricao producao/reels/2026-12-07-agencia/audio/transcript.json \
     --check --render --frames 1.0,20.5,37.0
   ```
   Saída em `04-video/final/`. O script alinha a transcrição ao roteiro por posição (aceita "17" ou "dezessete"), interpola onde o Caio improvisou e mostra quantas palavras casaram. Cada cena começa na primeira palavra dela; cada entrada visual segue a palavra-âncora; a legenda acende palavra a palavra.
4. A voz entra normalizada em −14 LUFS (pico −1,5 dBTP) pelo ffmpeg. Se depois entrarem efeitos e trilha, meça de novo o mix final (`node … plugin-cli.mjs audio`) e ajuste para −14 LUFS.

### Trocar o texto
Mude as falas no `reel.json` (uma frase por item) e gere de novo. Se trocar uma palavra-âncora (ex.: "dezessete", "gerente", "portões", "AGÊNCIA"), ajuste a função da cena em `gerar_reel.py`: o script avisa qual âncora sumiu. Não edite o HTML gerado à mão.

### Regras que o gerador já segue
1080×1920, 30 fps; texto entre x 120–888 e y 288–1248; nada lido abaixo de 28 px; legenda em grupos de até 3 palavras; @ia.alemdobasico e créditos (Claude, HyperFrames, Whisper) no card final; sem marca da Anthropic.

> Atenção (03/12/2026): no reel AGÊNCIA o render saiu em −11,7 LUFS. Depois do render, meça e normalize o mix final em duas passadas (loudnorm com `measured_*` e `linear=true`, vídeo em `-c:v copy`) até dar −14 LUFS.
