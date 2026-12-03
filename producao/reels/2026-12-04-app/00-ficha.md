# Reel APP · Uma frase vira um app no seu computador
- Data prevista de postagem: sex 04/12/2026, de manhã (pedido do Caio)
- Pilar: Claude no dia a dia / "dá pra fazer hoje"
- Palavra de CTA / PDF: APP / `04-pecas/app-isca.pdf` (grátis, 12 páginas; ainda não está no Drive)
- Oferta: nenhuma no vídeo. O PDF termina com "Saiba mais" do pacote AGÊNCIA na Hotmart, sem preço.

## Status
| Etapa | Responsável | Situação | Data |
|---|---|---|---|
| 00 Abertura | gerente-de-projetos | feito | 03/12 |
| 01 Pauta | pesquisador | feito (`01-pauta.md`, 3 candidatas com fonte oficial; escolhida "instalar artefato como app") | 03/12 |
| 02 Roteiro | roteirista | feito (`02-roteiro.md`, 100 palavras, ganchos A e B) | 03/12 |
| 02 Textos | redator | feito (`02-textos.md`) | 03/12 |
| Portão 1 | Caio | **pendente**: aprovar roteiro e gravar a voz amanhã cedo | |
| 03 Plano de cenas | diretor-de-arte | feito, adiantado (`03-cenas.md`) | 03/12 |
| 04 Vídeo | editor-de-video | animatic sem voz com trilha e efeitos (`04-video/animatic/`); final aguarda voz | 03/12 |
| 04 Peças | designer | PDF feito (`04-pecas/app-isca.pdf` + PNGs em `04-pecas/pdf-app/`) | 03/12 |
| 05 Revisão | revisores | rodada 1 feita; 0 "bloqueia" aberto | 03/12 |
| 06 Aprovação interna | diretor-de-criacao | aprovado para o Portão 1 com ressalva (conferir o menu no app real) | 03/12 |
| Portão 2 | Caio | pendente | |
| 07 Entrega | produtor-de-entrega | pendente (PDF público no Drive + regra APP no ManyChat) | |
| Portão 3 | Caio | pendente | |

## Portões
- [ ] 1. Roteiro aprovado e voz gravada
- [ ] 2. Reel e PDF aprovados
- [ ] 3. Publicado pelo Caio (data)

## Decisões e histórico
- 03/12: pedido do Caio: post de 04/12 cedo para viralizar e trazer seguidor; gancho forte, motion mais bonito que o AGÊNCIA, 30 a 45 s, só a voz dele.
- 03/12: sem calendário aprovado em `producao/semanas/`; a pauta veio direto do Caio, como no AGÊNCIA. O calendário da semana de 07/12 continua com o planejador-editorial.
- 03/12: ferramenta de subagente indisponível nesta sessão; o gerente fez os papéis de pesquisador, roteirista, redator, diretor de arte, editor, designer, revisores e diretor de criação, seguindo os arquivos de cada agente.
- 03/12: pauta escolhida: instalar artefato como app (changelog 24/11/2026; beta em todos os planos, Mac e Windows). Candidatas descartadas: criar arquivos Office/PDF (antiga) e Apple Watch (público pequeno).
- 03/12: palavra nova **APP** registrada em `producao/palavras.md`. As pendentes (DUET, SEMANA, DESIGN, RADAR, NEGÓCIO) não encaixavam.
- 03/12: pipeline generalizado: `gerar_reel.py` aceita `cenas_modulo` no reel.json; `trilha_sfx.py` aceita `--mp4/--saida/--sfx`, lê os efeitos do reel.json e funciona sem voz. Saída do AGÊNCIA conferida idêntica (HTML do animatic e WAVs de trilha e efeitos).
- 03/12: nada subiu no Drive, nada foi compartilhado, ManyChat intocado, nenhuma voz gerada, sem commit.
- 03/12: escalado ao Caio: o PDF da MÁQUINA em `palavras.md` tem o nome antigo do perfil no título.
