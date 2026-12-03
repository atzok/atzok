# 05 · Revisão · APP · rodada 1

03/12/2026. Sem ferramenta de subagente: o gerente fez os três papéis, seguindo `.claude/agents/revisor-de-texto.md`, `revisor-de-design.md` e `compliance.md`. Revisores apontam; correções feitas pelo gerente estão marcadas como "corrigido".
Material revisto: `02-roteiro.md`, `02-textos.md`, `03-cenas.md`, `04-video/animatic/` (MP4 e frames), `04-pecas/app-isca.pdf` (12 páginas).

## Revisor de texto
| # | Onde | Problema | Correção | Gravidade |
|---|---|---|---|---|
| T1 | Legenda | "Eu pedi assim" afirmava um teste que o Caio ainda não fez | trocado por "Tipo assim"; volta a ser "Eu pedi" só se ele testar | ajustar · corrigido |
| T2 | Roteiro, frase 6 | "Funciona até no plano grátis" sem ressalva seria exagero: o oficial diz "rolling out in beta" | frase 7 diz "Ainda tá em teste, liberando aos poucos"; legenda e PDF repetem | ajustar · corrigido |
| T3 | Roteiro, frase 1 | "aplicativo" (5 sílabas) pesava o gancho | trocado por "app", que ainda casa com a palavra do CTA | sugestão · corrigido |
| T4 | Tudo | vícios de IA: sem travessão, sem "não é X, é Y", sem trio por hábito ("ícone e janela própria" é par) | nada a corrigir | ok |
| T5 | Fatos | planos, versão 6.28899.0, Mac/Windows, sem celular/web/Linux, online e logado, limite de uso, "A Anthropic não revisa", caminhos de abrir/desinstalar/permissões | conferidos contra support.claude.com/pt e /en artigo 18516354 em 03/12/2026 | ok |
| T6 | PDF p. 5 a 9 | "Instalar como app" vem da central de ajuda em português; o rótulo na interface real não foi visto | Caio confere no computador dele antes de postar | ajustar · **pendente com o Caio** |
| T7 | PDF ideia 3 | calculadora de preço pode ser lida como orientação financeira | aviso "confira com uma venda real e com seu contador; impostos mudam" | ok |
| T8 | PDF ideia 1 | alongamento | aviso "não é orientação de saúde" | ok |

## Revisor de design
| # | Onde | Problema | Correção | Gravidade |
|---|---|---|---|---|
| D1 | Hook, quadro 0 | onda e confete apareciam parados no primeiro quadro (render imediato do GSAP) | `immediateRender: false` | bloqueia · corrigido |
| D2 | Revelação | círculo do clique aparecia no canto superior esquerdo antes do clique | idem | ajustar · corrigido |
| D3 | CTA, início | a frase aparecia cinza sobre o preto antes do laranja abrir | frase entra junto com o laranja | ajustar · corrigido |
| D4 | Aviso | o NÃO só aparecia nos últimos 0,6 s da cena (estava preso em "pessoa", mas o Caio fala "não" antes) | NÃO preso em "não"; "pra app de outra pessoa" acende em "pessoa" | ajustar · corrigido |
| D5 | Animações | 4 animações em left/top (trepidam no render) | trocadas por transform; `hyperframes check` com 0 erros | bloqueia · corrigido |
| D6 | Zona segura | legenda e frase do CTA encostam no limite direito do TikTok (aviso do check) | dentro da zona da casa (x ≤ 888); manter | sugestão |
| D7 | Hook | metade de baixo vazia até a barra de apps subir (~4 s) | aceitável: a legenda ocupa a faixa; com a voz real a barra chega antes | sugestão |
| D8 | Hook, quadro 0 | cursor da caixa nasce na segunda linha | detalhe de 0,5 s | sugestão |
| D9 | PDF | botão "Saiba mais" laranja sobre laranja | botão em tinta com texto papel | ajustar · corrigido |
| D10 | PDF e vídeo | fonte mínima, cores v2, mascote sem redesenho, @ no fim | ok | ok |

## Compliance
| # | Onde | Ponto | Situação | Gravidade |
|---|---|---|---|---|
| C1 | Vídeo | a interface do Claude é mock genérico nosso, sem print, sem logo, sem cores da Anthropic; "Claude" só como texto | ok | ok |
| C2 | Vídeo | barra de apps e janela genéricas, sem marca da Apple ou da Microsoft; "Mac" e "Windows" só para dizer onde funciona (uso nominativo) | ok | ok |
| C3 | PDF p. 11 | "Saiba mais" do produto pago: identificado como "pacote pago", sem preço, sem promessa de resultado, com o requisito (plano pago do Claude para o Claude Code) | ok (CDC art. 31: informação clara) | ok |
| C4 | Vídeo | CTA promete só o que o PDF grátis entrega (passo a passo + 5 ideias) | ok | ok |
| C5 | Fatos | nada de número inventado; "grátis" com a ressalva de beta | ok | ok |
| C6 | Áudio | trilha original em código; efeitos CC0 já registrados no AGÊNCIA | ok | ok |
| C7 | PDF ideia 5 | ensina a dar acesso total a um app; o risco está escrito nas mesmas páginas e na página de avisos | ok | ok |
| C8 | `producao/palavras.md` | a linha da MÁQUINA aponta para um PDF com o nome antigo do perfil no título ("ia.descomplicando") | fora deste reel; levar ao Caio | ajustar · **escalado** |

Nenhum "bloqueia" aberto. Segunda rodada só depois da voz (reel final).
