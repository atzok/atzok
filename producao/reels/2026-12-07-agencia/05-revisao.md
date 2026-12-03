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

---

# Rodada 2 · 03/12/2026 · modelo "isca grátis + venda"
Revisado: `02-roteiro.md` (CTA novo), `02-textos.md` (legenda, DM, respostas), `04-pecas/agencia-isca.pdf` (7 p.), `04-pecas/produto/guia-instalacao.pdf` (11 p.), `04-pecas/produto/agencia-17-agentes-completo.zip`, `04-pecas/pagina-de-venda/index.html` + `conferencia-390.png`.
Processo: sem ferramenta de subagente nesta sessão; o gerente fez as três revisões seguindo o checklist de cada revisor. Recomendo que o Caio leia a página de venda e a página 7 da isca antes do Portão 2.

## Revisão de texto
| Peça | Trecho | Problema | Gravidade | Situação |
|---|---|---|---|---|
| 02-roteiro | frases 11 e 12 (CTA) | prometiam os 17 agentes de graça; agora são o produto pago | bloqueia | proposta A e B escritas; aguardando reaprovação do Caio |
| Guia p. 8 e 10, LEIAME, docs | `@pesquisador ...` escrito à mão | a doc oficial diz que, digitado à mão, o agente se chama `@agent-<nome>` (sem isso a lista mostra arquivos) | ajustar | corrigido; fonte: code.claude.com/docs/en/sub-agents, conferido em 03/12/2026 |
| Guia p. 10 | "digite /agents para ver os agentes" | nas versões atuais o `/agents` só mostra um lembrete (doc oficial) | ajustar | corrigido: "digite @ e os agentes aparecem na lista" |
| Página de venda | "processo com começo, meio e fim" | clichê e trio por hábito | ajustar | corrigido |
| Todas as peças novas | travessão, "não é X, é Y", nome antigo do perfil | varredura | n/a | nada encontrado |
| Legenda, DM, página, isca | preço | o mesmo valor em todo lugar (R$ 13) | n/a | ok; legenda e DM são texto à mão: trocar junto se o preço mudar |
| 02-roteiro | duração | proposta A tem 20 palavras contra 19 da antiga | sugestão | ~44 s; se passar de 45 s, cortar "como numa agência de verdade" |

## Revisão de design
| Peça | Onde | Problema | Gravidade | Situação |
|---|---|---|---|---|
| Página de venda | hero | mascote cobria o título "A Agência" em 390 px | bloqueia | corrigido (mascote foi para a linha do pixel AGÊNCIA) |
| Página de venda | FAQ | respostas fechadas não apareciam no PNG de conferência | ajustar | corrigido (abertas por padrão; dá para fechar) |
| Isca p. 7 | letras miúdas | 21 px numa página de 1080 lê pequeno no celular | ajustar | corrigido (23 px) |
| Guia p. 8 | `@agent-pesquisador` quebrando no hífen | leitura | ajustar | corrigido (sem quebra) |
| Página de venda | notas em Space Mono 13 px | pequeno, mas legível; texto principal em 17 px | sugestão | aberto |
| Todas | identidade v2 | papel, tinta, laranja, Caio 8-bit, Archivo Black/Inter/Space Mono; sem logo de terceiros | n/a | ok |
| Página de venda | contraste | botão tinta sobre laranja e laranja sobre preto passam AA em texto grande | n/a | ok |

## Compliance
| Peça | Trecho ou imagem | Regra | Risco | Gravidade | Situação |
|---|---|---|---|---|---|
| Roteiro, cena 5 | CTA antigo "te mando os dezessete agentes" | CDC art. 37 (publicidade enganosa) e CONAR (veracidade) | alto | bloqueia | **aberto até o Caio reaprovar o CTA novo**; o reel não vai ao ar com o CTA antigo |
| Página, isca, guia, LEIAME | uso do nome "Claude" | marca de terceiro só de forma nominativa | baixo | n/a | ok: produto se chama "A Agência"; "Claude Code" aparece só para dizer onde roda; sem logo, sem paleta, sem "oficial"; aviso "perfil independente, sem vínculo com a Anthropic" e "Claude e Claude Code são produtos da Anthropic" |
| Página, isca | termos da Anthropic sobre vender material para usar no Claude | regra de uso de marca e termos | não verificado | sugestão | não conferi termos ou guia de marca da Anthropic sobre isso; nada nas peças sugere parceria. Caio pode querer ler a política de marca antes de vender |
| Página, isca, guia, LEIAME | direito de arrependimento | CDC art. 49: 7 dias em compra fora do estabelecimento | médio | n/a | ok: informado em todas as peças de venda |
| Página, isca p. 7, legenda, DM | pré-requisito (Claude Code pago) | CDC art. 31: informação clara | médio | n/a | ok: "O pacote não inclui a assinatura do Claude" junto do preço; FAQ; remete a claude.com/pricing sem citar preço do Claude |
| Página de venda | identificação do vendedor | Decreto 7.962/2013, art. 2º: nome, CPF/CNPJ, endereço físico e eletrônico em destaque | médio | bloqueia | **aberto**: `VENDEDOR` e `CONTATO` são placeholders em `oferta.py`. A página não vai ao ar sem esses dados (o checkout da plataforma pode suprir parte, mas a página precisa ter) |
| Página, isca, legenda, DM | preço | CDC art. 30 e 31: a oferta vincula; preço igual ao do checkout | médio | ajustar | aberto: R$ 13 é suposição a partir de "$13"; Caio confirma e cadastra o mesmo valor na plataforma |
| Todas | promessa de renda, depoimento, número de vendas | CONAR e regra 2 da casa | n/a | n/a | ok: nenhum; "Nenhum resultado é garantido" na página, isca e guia |
| Isca p. 6 | exemplo de job | não pode parecer resultado real | baixo | n/a | ok: "exemplo ilustrativo, com cliente fictício" |
| Página de venda | dados pessoais | LGPD | baixo | n/a | ok: sem formulário, script, cookie ou pixel. Se o Caio colocar pixel de anúncio, precisa de aviso de privacidade |
| Guia, LEIAME | "Não revenda nem redistribua" | licença de uso | baixo | sugestão | texto proposto pelo gerente; Caio decide se mantém |
| Kiwify/Hotmart | taxas, prazos de repasse, regras de reembolso | regra 2 (fato só com fonte) | n/a | n/a | nada afirmado sobre as plataformas |
| `agencia-17-agentes.pdf` e `agencia-17-agentes.zip` (antigos) | entregam os agentes e a instalação de graça | coerência com a oferta | médio | ajustar | marcados como obsoletos em `04-pecas/README.md`; não vão na DM |
| Venda em geral | nota fiscal, MEI, tributação | fora do escopo da revisão | n/a | sugestão | Caio confirma com contador antes de vender; nada afirmado aqui |

"Bloqueia" de compliance em aberto: CTA antigo (resolve com a reaprovação) e identificação do vendedor na página. Só o Caio libera.
