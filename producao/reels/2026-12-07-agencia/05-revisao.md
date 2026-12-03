# 05 · Revisão · AGÊNCIA

Rodada 1 · 03/12/2026. Revisado: `02-roteiro.md`, `02-textos.md`, `03-cenas.md`, animatic (`04-video/animatic/`), PDF (`04-pecas/agencia-17-agentes.pdf`), identidade v2 (`producao/identidade/v2/`), .zip (`04-pecas/agencia-17-agentes.zip`).
Observação de processo: nesta rodada o gerente não tinha a ferramenta de acionar subagentes; as três revisões foram feitas pelo gerente seguindo os checklists de cada revisor. Recomendo que o Caio dê uma olhada própria no PDF e no animatic antes do Portão 2.

## Revisão de texto
| Peça | Trecho | Problema | Gravidade | Situação |
|---|---|---|---|---|
| 02-roteiro | tabela de cenas | tempos diferentes dos do animatic | ajustar | corrigido (tempos do `timing.json`) |
| 02-roteiro | 115 palavras em ~40 s | ritmo rápido (2,9 palavras/s); se a gravação passar de 42 s de fala, o vídeo fica com ~46 s | sugestão | aberto: se passar, cortar "como numa agência de verdade" |
| PDF p. 9 | "Toda semana, uma coisa..." | promessa de frequência que o calendário não garante | ajustar | corrigido: "Cada reel, uma coisa que dá para fazer hoje com o Claude." |
| PDF p. 4 | descrições em 2 linhas | quebra e estouro da página | ajustar | corrigido (descrições curtas) |
| Todos | travessão, "não é X, é Y", trio por hábito, nome antigo do perfil | varredura | n/a | nada encontrado nas peças novas |
| 02-textos | legenda | gancho na 1ª linha, CTA "Comenta AGÊNCIA", 5 hashtags, aviso de perfil independente | n/a | ok |

## Revisão de design
| Peça | Onde | Problema | Gravidade | Situação |
|---|---|---|---|---|
| Animatic | hook e revelação, caixa de prompt | caracteres ainda não digitados ocupavam espaço; cursor solto à direita | bloqueia | corrigido (caractere só entra no layout quando é digitado) |
| Animatic | cena time, "17" | encostava na borda segura (TikTok/Shorts) | ajustar | corrigido (x 124, y 318) |
| Animatic | revelação, nomes dos agentes à direita da pasta | fora da faixa do TikTok (x > 780) e 26 px | ajustar | corrigido (removidos; ficou arquivo + ✓) |
| Animatic | card final | créditos na tela 2,4 s, curto para ler | ajustar | corrigido (3,4 s; card de 3,6 s) |
| PDF p. 1 | mascote sobre o "1/9" | sobreposição | bloqueia | corrigido |
| PDF p. 3 e 5 | conteúdo passava da página | corte | bloqueia | corrigido (3 colunas; esteira compacta) |
| Folha-resumo v2 | fichas de cor e tipos | texto estourando e sobreposto ao rodapé | bloqueia | corrigido |
| Assinatura v2 | @ cortado pela linha | sobreposição | bloqueia | corrigido |
| Todos | zona segura, fonte mínima 28 px, contraste | `hyperframes check`: passou; contraste 80/80 AA | n/a | ok |
| Animatic | sem som | esperado: a voz ainda não existe | sugestão | aberto até a voz |

## Compliance
| Peça | Trecho ou imagem | Regra | Risco | Gravidade | Situação |
|---|---|---|---|---|---|
| Todas | marca | sem logo, mascote ou paleta da Anthropic; "Claude" só como nome do produto | baixo | n/a | ok |
| PDF p. 6, LEIAME, legenda | planos do Claude Code | fato sobre o Claude só com fonte | baixo | n/a | ok: Pro, Max, Ultra, Team, Enterprise e Console, conferido em support.claude.com e code.claude.com/docs em 03/12/2026; sem preço, remete a claude.com/pricing |
| PDF p. 3 | "três camadas, dentro do limite padrão do Claude Code" | fato técnico | baixo | n/a | ok: code.claude.com/docs/en/sub-agents |
| PDF p. 8, LEIAME, legenda, card final | aviso de perfil independente e de arquivos de exemplo | independência e CDC | baixo | n/a | ok |
| PDF, legenda, roteiro | promessa de renda ou resultado | CONAR/CDC | n/a | n/a | ok: nenhuma; PDF diz "Nenhum resultado é garantido" |
| .zip | dado de cliente real ("Dra. Bruna Almeida"), gosto pessoal ("azul cobalto"), exemplos de cliente | LGPD e privacidade | médio antes da limpeza | bloqueia | corrigido e travado no empacotador (varredura de nomes, CEP, telefone, e-mail) |
| .zip | agentes falam de CFO/CFM | informação, não parecer | baixo | n/a | ok: PDF e LEIAME dizem que não substitui advogado nem conselho |
| Animatic | "Clínica Exemplo" | nome fictício | n/a | n/a | ok |
| Fontes | Archivo Black, Inter, Space Mono | licença | n/a | n/a | ok: SIL OFL, licenças em `identidade/v2/fonts/` |
| Reel final | efeitos sonoros e trilha | licença comercial | médio | ajustar | aberto: registrar origem quando entrar som |

Nenhum "bloqueia" de compliance em aberto.
