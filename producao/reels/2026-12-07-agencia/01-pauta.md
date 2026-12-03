# 01 · Pauta e prova · AGÊNCIA

Responsável: pesquisador · 03/12/2026

## A pauta
Primeiro post do perfil. Mostrar que dá para montar uma agência de social media inteira dentro do Claude Code: 17 agentes em 5 núcleos, um gerente de projetos que conduz a esteira, três portões de aprovação do cliente e três revisores antes de cada entrega. A pessoa comenta AGÊNCIA e recebe o PDF com o time, a cadeia e o passo a passo de instalação, mais o .zip com os arquivos.

## Fatos usados no reel e no PDF (todos conferidos em fonte oficial em 03/12/2026)
| Fato | Fonte |
|---|---|
| O Claude Code funciona com os planos Pro, Max e Ultra (pessoa física) e com os planos Team e Enterprise. Também dá para usar com conta do Console (cobrança por uso da API). | support.claude.com, artigo "Use Claude Code with your Pro, Max, or Ultra plan" (atualizado em 30/10/2026): https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan · code.claude.com/docs/en/overview ("Most surfaces require a Claude subscription or Anthropic Console account") |
| Instalação: no macOS, Linux e WSL `curl -fsSL https://claude.ai/install.sh \| bash`; no Windows PowerShell `irm https://claude.ai/install.ps1 \| iex`. Existe também o app de desktop. Depois, abrir o terminal na pasta do projeto e rodar `claude`. | https://code.claude.com/docs/en/setup |
| Agentes do projeto ficam em `.claude/agents/` na raiz do projeto; são chamados pelo nome ou com @. | https://code.claude.com/docs/en/sub-agents |
| Skills do projeto ficam em `.claude/skills/<nome>/SKILL.md` e são chamadas com `/<nome>`; o texto depois do nome vai como argumento. | https://code.claude.com/docs/en/skills |
| Um subagente pode acionar outros subagentes até três camadas abaixo da conversa principal (padrão). É isso que permite gerente → líder → especialista. | https://code.claude.com/docs/en/sub-agents (seção "Let subagents spawn their own subagents") |
| Skill listada no agente que não estiver instalada é pulada (o agente roda sem ela). | https://code.claude.com/docs/en/sub-agents (seção "Preload skills into subagents") |

## Fora do reel e do PDF (não verificado ou desnecessário)
- Preço dos planos em reais: não citamos. Remetemos para claude.com/pricing.
- Nenhum número de resultado, tempo economizado ou faturamento.

## O que mostrar na tela
- Caixa de prompt digitando `/estudio-social Clínica Exemplo` (nome fictício).
- Organograma: gerente no topo, 5 núcleos, 17 bolinhas que acendem.
- Pasta `trabalhos/clinica-exemplo/` com os arquivos de passagem aparecendo (00-ficha, 01-briefing, 03-estrategia...).
- Três portões com cadeado laranja que viram ✓.
- Palavra AGÊNCIA em pixel 5×7 no CTA.
- Sem print real de tela com dados pessoais; sem logo da Anthropic.
