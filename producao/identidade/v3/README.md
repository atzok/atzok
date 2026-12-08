# Identidade v3 · "Manchete" · IA além do básico (@ia.alemdobasico)

Aprovada pelo Caio em 08/12/2026 (proposta A de `../v3-propostas/`). Substitui a v1/v2 inteira: sai o creme, o laranja, Archivo/Inter/Space Mono e o Caio 8-bit. Ficam só o nome e o @.
Ideia: cada reel é uma **manchete**. Tipografia condensada gigante, fios de jornal, número de edição, uma palavra-chave em bloco.
Posts já publicados (AGÊNCIA, infográfico, APP) ficam como estão.

## Cores (só 3)
| Nome | Hex | Uso |
|---|---|---|
| azul | `#2236FF` | fundo principal, cor da marca |
| branco | `#FFFFFF` | texto sobre azul; fundo do tema invertido |
| tinta | `#0A0B1A` | tema noite: código, terminal, telas de app |

Três temas (classes em `marca.css`): **azul** (padrão: fundo azul, texto branco, bloco branco), **branco** (fundo branco, texto azul, bloco azul), **noite** (fundo tinta, texto branco, bloco azul).
Nada de gradiente, sombra colorida ou segunda cor de destaque. Contraste branco/azul: 6,8:1.

## Tipos (OFL, woff2 em `fonts/`)
- **Big Shoulders Display 900** (800 para textos longos): manchetes, sempre em CAIXA ALTA, entrelinha 0,9, espaçamento −0,01 em.
- **IBM Plex Mono 700** (500 para corpo e itálico): rótulos, legenda falada, apoio, código.
Mínimos no vídeo: manchete 150 px, legenda 52 px, rótulo 28 px.

## Marca
- **IA+** (Big Shoulders 900, "+" em sobrescrito): avatar, assinatura, carimbo.
- Avatar oficial: `perfil-so-marca.png` (só IA+, lê bem em 110 px). `perfil-azul.png` (com "ALÉM DO BÁSICO") para usos grandes; `perfil-branco.png` invertido.
- Wordmark: `wordmark-branco.png` (fundo transparente, para sobre azul ou tinta).

## Elementos
1. **Fio duplo** no topo (6 px + 2 px) com rótulo mono à esquerda e série/número à direita: "Nº 04 · Claude", "Regra 01", "Passo 2/5".
2. **Bloco**: uma palavra-chave por frase vira bloco de cor invertida. Nunca duas na mesma linha.
3. **Fio simples** separando manchete e apoio.
4. **Seta →** como única "ilustração" de direção.
5. Numeração de série sempre que houver lista (contador fixo no fio do topo).

## Grade do reel (1080×1920)
- Texto entre **x 120 e 888** (margem direita maior por causa dos botões do app); manchete pode ir até x 960 se for só forma.
- Fio do topo em **y 288**; manchete começa em ~380; nada de texto acima de 288.
- **Legenda falada** numa faixa entre **y 1400 e 1560**, mono 700 ~56 px, até 3 palavras, palavra atual em bloco.
- Capa: título dentro do recorte 3:4 do feed (y 240 a 1680).

## Layouts de cena (variar; nunca 3 cenas seguidas no mesmo)
| Layout | Como é | Quando |
|---|---|---|
| **Manchete** | fio + manchete gigante + apoio mono | gancho, afirmações |
| **Invertido** | tema branco, manchete azul | virada, "pronto", resultado |
| **Número** | um número ou palavra ocupando a tela toda, cortado na borda | contador, preço grátis, passo |
| **Tela** | tema noite com a tela/objeto (UI, código, 3D) e manchete curta | demonstração |
| **Dobra** | tela dividida por fio horizontal: em cima azul, embaixo branco | antes/depois, comparação |
| **Selo** | IA+ e @ no centro | assinatura (`assinatura-reel.png`) |
Motion: palavras entram por máscara de baixo para cima (corte seco, sem fade), blocos "carimbam" (escala 1,08 → 1 em 4 quadros), troca de tema em corte seco no tempo da fala, fios se desenham da esquerda.

## Arquivos
| Arquivo | Uso |
|---|---|
| `marca.css` | tokens, @font-face, classes `.manchete`, `.bloco`, `.fio-duplo`, `.legenda`, temas |
| `fonte/pecas.html` | HTML-fonte de todas as peças (`?p=perfil|capa|assinatura|legenda|wordmark`) |
| `gerar.cjs` | gera tudo: `node producao/identidade/v3/gerar.cjs` |
| `capa-modelo.png` | modelo de capa; capa nova: `node gerar.cjs capa "Linha 1|[bloco]|linha 3" "Nº 04 · Claude" "subtítulo" capa.png` |
| `quadro-legenda.png` | exemplo de quadro com legenda falada |
| `assinatura-reel.png` | card final do reel |
| `perfil-*.png`, `wordmark-branco.png` | perfil e marca |

## Cuidados
- Sem logo, cores ou mascote da Anthropic; "Claude" só como nome do produto.
- O azul é nosso; não usar o laranja antigo nem o creme em peça nova.
