# 04 · Peças · AGÊNCIA

Responsável: designer (sob o diretor-de-arte) · rodada 2 · 03/12/2026
Modelo "isca grátis + venda" (decisão do Caio, 03/12/2026). Nesta rodada o gerente fez o papel do designer (sem ferramenta de subagente).

## O que vai para quem
| Peça | Arquivo | Para quem | Fonte |
|---|---|---|---|
| PDF isca (7 páginas, 1080×1350) | `agencia-isca.pdf` | grátis, pela DM do ManyChat (palavra AGÊNCIA) | `pdf-agencia/gerar_pdf.py isca` (HTML e PNG em `pdf-agencia/isca/`) |
| Guia de instalação e uso (11 páginas) | `produto/guia-instalacao.pdf` | só para quem compra (vai dentro do .zip) | `pdf-agencia/gerar_pdf.py guia` (HTML e PNG em `pdf-agencia/guia/`) |
| Pacote pago | `produto/agencia-17-agentes-completo.zip` | só para quem compra (sobe na plataforma de pagamento) | `producao/pipeline/empacotar_agentes.py --produto` |
| Página de venda | `pagina-de-venda/index.html` (+ `fonts/`) | pública, destino do "Saiba mais" | `pagina-de-venda/gerar_pagina.py` (PNG de conferência em 390 px: `conferencia-390.png`) |
| Preço, links e dados do vendedor | `oferta.py` | variável única lida pelos três geradores e pelo empacotador | |

**Obsoletos, não enviar:** `agencia-17-agentes.pdf` (versão antiga, entregava a instalação de graça; o gerador não produz mais) e `agencia-17-agentes.zip` (só os agentes; continua sendo gerado por `empacotar_agentes.py` sem `--produto`, como base limpa, mas não vai na DM).

## Gerar tudo de novo
```
python3 producao/reels/2026-12-07-agencia/04-pecas/pdf-agencia/gerar_pdf.py        # isca + guia
python3 producao/pipeline/empacotar_agentes.py --produto                            # .zip pago (precisa do guia)
python3 producao/reels/2026-12-07-agencia/04-pecas/pagina-de-venda/gerar_pagina.py  # página + PNG 390 px
```
Os scripts avisam no terminal enquanto houver placeholder em `oferta.py`. O gerador da isca para com erro se algum trecho da instalação aparecer nela.

## Páginas
**Isca:** 1 capa "A agência por dentro" · 2 o que é · 3 o time (gerente + 5 núcleos) · 4 quem faz o quê · 5 a esteira com os 3 portões · 6 exemplo de job (Clínica Exemplo, fictício, parado no Portão 2) · 7 oferta: o que vem no pacote, R$ 13, botão "Saiba mais" → `LINK_PAGINA_DE_VENDA`, pré-requisitos, 7 dias do CDC, aviso de independência.
**Guia:** 1 capa · 2 o que é · 3 o que veio no .zip · 4 o time · 5 quem faz o quê · 6 a esteira · 7 o que você precisa (Claude Code, com fonte e data) · 8 instalar em 4 passos · 9 primeiro uso e aviso · 10 dia a dia e problemas comuns · 11 uso, contato e arrependimento.

## Conteúdo do .zip pago
`agencia-17-agentes/`: `.claude/agents/` (17), `.claude/skills/estudio-social/SKILL.md`, `docs/estudio-social.md`, `guia-instalacao.pdf`, `LEIAME.md` (o da fonte + seções "Neste pacote", "Uso" e "Compra"), `.gitignore`.
O empacotador varre agentes, LEIAME e o texto do guia atrás de nomes de clientes reais, gosto pessoal, CEP, telefone, e-mail e o nome antigo do perfil; com achado, não gera o .zip. O contato do vendedor (`oferta.CONTATO`) é a única exceção permitida.

## Plugar o pagamento (quando o Caio escolher a plataforma)
Nada foi cadastrado. Passos gerais, sem afirmar taxas, prazos ou regras das plataformas (confira no site oficial de cada uma, com data, antes de decidir):
1. Criar conta de produtor na Kiwify ou na Hotmart e cadastrar um produto digital "A Agência", com o mesmo preço de `oferta.PRECO`.
2. Subir `produto/agencia-17-agentes-completo.zip` como o arquivo entregue ao comprador (área de membros ou entrega por arquivo, conforme a plataforma).
3. Copiar o link de checkout do produto para `oferta.LINK_DE_VENDA`.
4. Publicar `pagina-de-venda/` (index.html + fonts/) num endereço público (ex.: GitHub Pages, Netlify ou a página de vendas da própria plataforma) e colocar esse endereço em `oferta.LINK_PAGINA_DE_VENDA`. Se preferir não hospedar, dá para usar a página da plataforma e colocar o mesmo link nas duas variáveis.
5. Preencher `oferta.VENDEDOR` (nome ou razão social + CPF/CNPJ) e `oferta.CONTATO` (e-mail), exigência do Decreto 7.962/2013.
6. Rodar os três comandos de "Gerar tudo de novo" e conferir os PNG.
7. Só então: PDF isca no Drive como "qualquer pessoa com o link" e o botão "Saiba mais" da DM com `LINK_PAGINA_DE_VENDA`.

## Fontes e imagens
Archivo Black, Inter e Space Mono (SIL OFL, licenças em `producao/identidade/v2/fonts/` e copiadas em `pagina-de-venda/fonts/`). Mascote: Caio 8-bit do pacote v1. Nenhuma imagem de terceiros, nenhum logo da Anthropic.

## Limpeza dos agentes (rodada 1, segue valendo)
- `docs/estudio-social.md`: "Dra. Bruna Almeida" → "Clínica Exemplo" (2 vezes).
- `curador-de-referencias.md`: "sempre azul cobalto" → "sempre a mesma cor de destaque"; `ref-02-pop-ortodontia.jpg` → `ref-02-pop-colorido.jpg`.
- `diretor-de-arte.md`, `estrategista.md`, `designer.md`: exemplos de cliente trocados por neutros.
- Rodada 2: `LEIAME.md` e `docs/estudio-social.md` passaram a chamar agente à mão com `@agent-<nome>`, como diz code.claude.com/docs/en/sub-agents (conferido em 03/12/2026).

## Não feito (de propósito)
Nada foi enviado ao Drive, compartilhado, cadastrado em plataforma de pagamento ou configurado no ManyChat.
