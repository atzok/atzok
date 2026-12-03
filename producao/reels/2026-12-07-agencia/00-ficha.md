# Reel AGÊNCIA · Os 17 agentes: uma agência de social media dentro do Claude
- Data prevista de postagem: seg 07/12/2026 (provisória)
- Pilar: bastidor / Claude no trabalho (primeiro post do perfil)
- Palavra de CTA / PDF: AGÊNCIA / `04-pecas/agencia-isca.pdf` (grátis, isca; ainda não está no Drive)
- Oferta: pacote pago `04-pecas/produto/agencia-17-agentes-completo.zip` (agentes + guia) a **R$ 13 (suposição a confirmar)**, página `04-pecas/pagina-de-venda/index.html`, checkout `LINK_DE_VENDA` (placeholder)

## Status
| Etapa | Responsável | Situação | Data |
|---|---|---|---|
| 00 Abertura | gerente-de-projetos | feito | 03/12 |
| 01 Pauta | pesquisador | feito (`01-pauta.md`, fatos com fonte oficial) | 03/12 |
| 02 Roteiro | roteirista | feito; **CTA novo (frases 11 e 12) aguardando reaprovação** | 03/12 |
| 02 Textos | redator | rodada 2: legenda, DM e respostas do modelo pago | 03/12 |
| Portão 1 | Caio | roteiro aprovado com gancho A (03/12); **CTA novo pendente**; voz não gravada | 03/12 |
| 03 Plano de cenas | diretor-de-arte | feito, adiantado (`03-cenas.md`) | 03/12 |
| 04 Vídeo | editor-de-video | animatic sem voz feito (`04-video/animatic/`); final aguarda voz | 03/12 |
| 04 Peças | designer | rodada 2: PDF isca, guia, .zip pago, página de venda | 03/12 |
| 05 Revisão | revisores | rodada 2 feita; 2 "bloqueia" de compliance abertos (CTA antigo, dados do vendedor) | 03/12 |
| 06 Aprovação interna | diretor-de-criacao | rodada 2: aprovado com ressalvas, depende do Caio | 03/12 |
| Portão 2 | Caio | pendente | |
| 07 Entrega | produtor-de-entrega | pendente | |
| Portão 3 | Caio | pendente | |

## Portões
- [ ] 1. Roteiro aprovado e voz gravada (roteiro aprovado com gancho A em 03/12; CTA novo pendente; voz pendente)
- [ ] 2. Reel e PDF aprovados
- [ ] 3. Publicado pelo Caio (data)

## Decisões e histórico
- 03/12: pedido do Caio (via Claude principal): primeiro post, reel 40 a 45 s sobre os 17 agentes, CTA "Comenta AGÊNCIA que eu te mando os 17 agentes"; refazer identidade com o nome novo; PDF + .zip da versão agência.
- 03/12: não há calendário aprovado em `producao/semanas/`. A pauta veio direto do Caio; o calendário da semana de 07/12 fica com o planejador-editorial.
- 03/12: `palavras.md` já tinha AGENTES na seg 07/12. Este reel ocupa a data com a palavra AGÊNCIA; decisão do Caio se AGENTES sai ou muda de data.
- 03/12: foto de perfil fica só com o mascote (o nome some a 110 px). Arquivos do v1 reaproveitados sem mudança.
- 03/12: limpeza do .zip (cliente real, gosto pessoal, exemplos de cliente). Ver `04-pecas/README.md`.
- 03/12: nesta rodada o gerente executou as etapas diretamente, seguindo o papel de cada agente (sem ferramenta de subagente disponível).
- 03/12: nada subiu no Drive, nada foi enviado, ManyChat intocado.
- 03/12: Portão 1: Caio aprovou o roteiro com o gancho A.
- 03/12: **decisão do Caio: monetizar o primeiro post** (modelo "isca grátis + venda"). Quem comenta AGÊNCIA recebe de graça o PDF isca (time, esteira, 3 portões, exemplo, página de oferta com "Saiba mais"); os agentes e o guia de instalação viram o produto pago.
- 03/12: **preço R$ 13 é suposição a confirmar**: o Caio respondeu "$13"; tratado como reais. Está numa variável única (`04-pecas/oferta.py`); legenda e DM citam o valor à mão.
- 03/12: plataforma de pagamento ainda não existe. Placeholders em `oferta.py`: `LINK_DE_VENDA`, `LINK_PAGINA_DE_VENDA`, `VENDEDOR`, `CONTATO`. Passos para plugar Kiwify ou Hotmart em `04-pecas/README.md` (sem afirmar taxas ou regras).
- 03/12: CTA aprovado ficou enganoso (prometia os agentes de graça). Proposta nova só das frases 11 e 12 em `02-roteiro.md`, aguardando reaprovação.
- 03/12: entregues `04-pecas/agencia-isca.pdf`, `04-pecas/produto/guia-instalacao.pdf`, `04-pecas/produto/agencia-17-agentes-completo.zip`, `04-pecas/pagina-de-venda/index.html` (+ `conferencia-390.png`). `agencia-17-agentes.pdf` e `agencia-17-agentes.zip` ficaram obsoletos (não vão na DM).
- 03/12: correção de fato no guia e no LEIAME: chamar agente à mão é `@agent-<nome>` e o `/agents` não lista mais os agentes (code.claude.com/docs/en/sub-agents, conferido em 03/12/2026).
- 03/12: rodada 2 também sem ferramenta de subagente: o gerente fez os papéis de redator, roteirista, designer e dos três revisores.
- 03/12: nada subiu no Drive, nada foi compartilhado, nenhuma plataforma de pagamento cadastrada, ManyChat intocado, sem commit.
