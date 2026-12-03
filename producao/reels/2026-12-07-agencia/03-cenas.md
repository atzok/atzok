# 03 · Plano de cenas · AGÊNCIA

Responsável: diretor-de-arte · 03/12/2026
Base: `02-roteiro.md`, identidade v2 (`producao/identidade/v2/`), guia do pacote v1.

## Regras para todas as cenas
- 1080×1920, 30 fps. Texto só dentro de x 120–888, y 288–1248. Nada lido abaixo de 28 px.
- Fundo papel `#F3EFE6` com grade fina de 72 px (linhas `#141414` a 6%). Tinta `#141414`. Laranja `#EB4E12` só no destaque de cada cena (uma coisa por vez).
- Tipos: Archivo Black (títulos e números), Inter (frases e legenda), Space Mono (rótulos, prompt, créditos), pixel 5×7 só na palavra AGÊNCIA.
- Legenda palavra a palavra na faixa y 1090–1240: Inter 700, 52 px, grupos de 2 a 4 palavras; palavra falada em laranja.
- Visual da cena na faixa y 300–1050. Movimento: entradas curtas (0,25 a 0,45 s, `expo.out`/`back.out`), nada piscando, uma entrada por ideia.
- Cada entrada é amarrada a uma palavra da fala (âncora). Quando a voz real chegar, o gerador move tudo junto.
- Sem logo, mascote ou cores da Anthropic. "Claude" aparece só como texto.

## Cena 1 · Hook (âncora: "Eu" … "Claude")
- Quadro 0 já legível (é a capa): rótulo mono `PRIMEIRO POST · @IA.ALEMDOBASICO`, título Archivo Black 120 px "UMA AGÊNCIA INTEIRA" em 3 linhas, "INTEIRA" com risco laranja à mão embaixo.
- Em "dentro do Claude": caixa de prompt (borda tinta 4 px, cantos 16 px) sobe e digita `dentro do Claude_`.
- Caio 8-bit (versão brilho) entra pelo canto inferior direito da faixa visual, 220 px.

## Cena 2 · Time (âncoras: "dezessete", "cinco", lista de cargos)
- Em "dezessete": contador Archivo Black 300 px de 0 a 17 em 0,6 s, rótulo mono `AGENTES`.
- Em "cinco": 5 blocos (um por núcleo) entram em cascata, 2 colunas: Estratégia, Criação visual, Conteúdo, Qualidade, Entrega. Cada bloco tem as bolinhas dos agentes dele (3, 4, 3, 4, 2, líderes incluídos, + gerente no topo = 17).
- Em cada cargo falado ("atendimento", "diretor de arte", "designer", "redator", "revisor", "compliance"), a bolinha correspondente acende em laranja e o nome aparece em mono embaixo do bloco.

## Cena 3 · Revelação (âncoras: "gerente", "digita", "etapa", "entrega")
- Em "gerente": cartão preto `gerente-de-projetos` desce no topo com o Caio 8-bit pequeno ao lado.
- Em "digita": caixa de prompt digita `/estudio-social Clínica Exemplo` letra a letra (cursor laranja).
- Em "etapa": pasta `trabalhos/clinica-exemplo/` abre; os arquivos `00-ficha.md`, `01-briefing.md`, `03-estrategia.md`, `05-direcao-visual.md`, `07-textos.md`, `09-revisao.md` entram em fila, um a cada ~0,35 s.
- Em "entrega": uma seta laranja à mão corre de um arquivo para o próximo.

## Cena 4 · Aprovar (âncoras: "nada", "briefing", "direção", "peças", "revisores")
- Em "nada": título Archivo Black "NADA SAI SEM VOCÊ" (VOCÊ em laranja).
- Três portões em linha vertical (cadeado em pixel + rótulo): `1 · briefing`, `2 · direção visual`, `3 · peças`. Cada um troca o cadeado por ✓ verde `#1F9D55` na palavra correspondente.
- Em "revisores": selo redondo de tinta "3 REVISORES" gira 8° e para, com os três nomes em mono: texto, design, compliance.

## Cena 5 · CTA (âncoras: "Comenta", "AGÊNCIA", "dezessete")
- Flood laranja de baixo para cima em "Comenta" (0,35 s). Texto passa a ser tinta sobre laranja.
- "AGÊNCIA" em pixel 5×7 grande (cada pixel 18 px), montando pixel a pixel em 0,5 s.
- Frase completa em Inter 700 56 px: "Comenta AGÊNCIA que eu te mando os 17 agentes".
- Caixa de comentário (estilo genérico, sem marca de rede social) com `AGÊNCIA` digitando.

## Assinatura (3 s, sem fala)
- Card de assinatura da identidade v2 (`producao/identidade/v2/assinatura-reel.png` como referência): Caio 8-bit, wordmark "IA além do básico", `@ia.alemdobasico`.
- Créditos em mono 28 px: `feito com Claude · HyperFrames · Whisper (sincronia)`.
- Aviso em mono 28 px: `perfil independente · sem vínculo com a Anthropic`.

## Som (para a versão final, com a voz)
- Clique de tecla na digitação do prompt, "tic" em cada bolinha que acende, whoosh curto no flood do CTA, "plim" em cada ✓. Volume dos efeitos 10 a 14 dB abaixo da voz. Sem música por cima da fala, ou música bem baixa sem letra, licença comercial.
- Áudio final em −14 LUFS.

## Animatic
O animatic sem voz está em `04-video/animatic/` e segue este plano com tempos estimados.
