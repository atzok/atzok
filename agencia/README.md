# Agência: playbook de edição de vídeo para social media

Fluxo padrão para todo freela de vídeo. Cada cliente vive em `clientes/<cliente>/` (copie `clientes/_modelo/`).

## 1. Fluxo de um job

| Etapa | O que fazer | Skill |
|---|---|---|
| Briefing | Preencher `clientes/<cliente>/briefing.md` (marca, plataformas, tom, referências) | `social`, `content-strategy` |
| Roteiro / ganchos | Gancho nos 2 primeiros segundos, 1 ideia por vídeo, CTA no fim | `social`, `ad-creative`, `copywriting`, `stop-slop` |
| Ingestão | Colocar brutos em `brutos/`, transcrever (whisper via `hyperframes init --video`) | `hyperframes-cli`, `media-use` |
| Montagem | Projeto HyperFrames por vídeo em `clientes/<cliente>/videos/<slug>/` | `hyperframes` |
| Legendas | Legenda queimada palavra a palavra, dentro da safe area | `hyperframes` (captions), `remotion-captions` |
| Motion / overlays | Títulos, lower thirds, transições, zoom punch-in | `hyperframes-registry`, `motion-design` |
| Áudio / cor | Trilha, SFX, narração, color grade de footage escura/lavada | `media-use` |
| Copiar um estilo | Refazer um vídeo de referência como projeto editável | `reverse-any-video`, `style-sampling` |
| Peças estáticas | Capa de Reels, thumbnail, carrossel | `canva:*`, `canvas-design` |
| Revisão | `npx hyperframes check` + snapshots antes de renderizar | `hyperframes-cli` |
| Entrega | Render MP4 em `entregas/`, legenda do post pronta | `social` |

## 2. Comandos

```bash
cd clientes/<cliente>/videos
# vídeo com footage do cliente (converte p/ H.264 e transcreve em pt):
npx --yes hyperframes@0.9.72 init <slug> --video ../../brutos/<arquivo>.mp4 \
  --resolution portrait --language pt --non-interactive
# vídeo só de motion/texto:
npx --yes hyperframes@0.9.72 init <slug> --resolution portrait --non-interactive

cd <slug>
npx hyperframes check                 # lint + layout + contraste
npx hyperframes snapshot --at 1,3,5   # conferir frames antes do render
npx hyperframes render                # MP4 em renders/
```

Copie o MP4 final para `clientes/<cliente>/entregas/AAAA-MM-DD_<slug>_<formato>.mp4`.

## 3. Formatos

| Formato | Canvas | Duração alvo | Notas |
|---|---|---|---|
| Reels / TikTok / Shorts | 1080×1920 (9:16), 30 fps | 15–45 s | Texto fora dos ~250 px de cima e ~400 px de baixo (UI do app) e ~120 px da direita (botões) |
| Feed vertical | 1080×1350 (4:5) | até 60 s | Exportar do mesmo projeto com reenquadramento |
| Quadrado | 1080×1080 | até 60 s | `--resolution square` |
| YouTube / horizontal | 1920×1080 | livre | `--resolution landscape` |
| Stories | 1080×1920 | até 60 s por tela | Mesma safe area dos Reels |

## 4. Padrão de qualidade (checklist antes de entregar)

- [ ] Gancho visual + texto nos primeiros 2 s; nada de logo abrindo o vídeo.
- [ ] Cortes a cada 2–4 s em talking head (jump cut, punch-in de 110–120%).
- [ ] Legendas legíveis sem som: ≥ 48 px, alto contraste, 2–4 palavras por vez, nada sob a UI.
- [ ] Áudio normalizado (~-14 LUFS), sem clipping; trilha abaixo da voz.
- [ ] Marca do cliente: cores, fontes e logo de `marca/`. Uma cor de destaque por tela.
- [ ] `hyperframes check` sem erros; snapshots revisados.
- [ ] Nome do arquivo no padrão; legenda do post e hashtags entregues junto.

## 5. Regras da casa

- Brutos e renders não vão para o git (pesados); só projetos, briefing e marca.
- Nunca usar música/fonte sem licença para uso comercial.
- Texto do post e roteiros passam pelo `stop-slop` antes de ir ao cliente.
