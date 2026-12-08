# 01 · Pauta · EDITA (Claude edita os seus vídeos)

Pedido do Caio (08/12/2026): reel de até 1 minuto, motion criativo, sobre o Claude editar vídeos de criadores. Junto: um material isca (grátis, palavra EDITA) e um material robusto pago ensinando a editar vídeos com o Claude.

## Fatos conferidos na fonte (08/12/2026)
| Fato | Fonte |
|---|---|
| O app do Claude não recebe vídeo: aceita PDF, DOCX, CSV, TXT, HTML, ODT, RTF, EPUB, JSON, XLSX e imagens JPEG, PNG, GIF, WebP. MP4/MOV não estão na lista. | support.claude.com, "Upload files to Claude" |
| Claude Code "reads your codebase, edits files, runs commands". É isso que permite editar: ele roda ffmpeg, Whisper etc. no computador da pessoa. | code.claude.com/docs/en/overview |
| Claude Code está incluído no Pro, Max e Ultra. No Free, não. | claude.com/pricing (tabela: Free "No", Pro "Yes"); support.claude.com, "Use Claude Code with your Pro, Max, or Ultra plan" (30/10/2026) |
| Instalação: `curl -fsSL https://claude.ai/install.sh \| bash` (Mac/Linux) e `irm https://claude.ai/install.ps1 \| iex` (Windows). | code.claude.com/docs, conferido em 03/12/2026 (guia da AGÊNCIA) |
| HyperFrames (HTML vira vídeo) é da HeyGen, licença Apache 2.0. Remotion é "source-available" e exige licença paga para empresas acima de um tamanho. | github.com/heygen-com/hyperframes (README) |
| Whisper (transcrição com tempo por palavra) é da OpenAI, licença MIT, roda local. ffmpeg tem `silencedetect` (achar silêncio) e `loudnorm` (nivelar volume, EBU R128). | github.com/openai/whisper; ffmpeg.org/ffmpeg-filters.html |

## Ângulo
"O Claude não assiste o seu vídeo. Mas edita ele inteiro." Verdadeiro e contraintuitivo: ele não vê o arquivo pelo chat; no Claude Code ele usa ferramentas que rodam no computador.
Prova: este próprio reel é editado assim (Whisper, legenda palavra a palavra, motion em HTML, mix com efeitos e volume nivelado). Todos os reels do perfil saem desse fluxo.

## Cuidados
- Não dizer "padrão do Instagram" para −14 LUFS: é prática comum, não regra publicada. Falar "volume nivelado".
- Não prometer "edita sozinho": a pessoa revisa cada versão (é o nosso Portão 2).
- Não citar preço do Pro em reais no vídeo (muda e varia). No material, mandar para claude.com/pricing.
- Sem logo da Anthropic e sem interface de editor de vídeo de terceiros: a timeline do motion é desenhada na identidade v3.

## Funil
Palavra EDITA → DM com PDF isca (7 páginas) → "Saiba mais" → produto pago "Edição com Claude" (guia completo + kit de projeto). Preço e plataforma: decisão do Caio.
