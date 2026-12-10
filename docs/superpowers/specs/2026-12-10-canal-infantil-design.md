# Canal família de shorts, design

## Intenção
Criar do zero um canal **família / público geral** de YouTube Shorts (**não** marcado como "conteúdo para crianças", para manter os comentários), com conteúdo leve e limpo que crianças de 5 a 8 anos também assistem, feito com IA e código. A base é a fórmula de postagem de um canal de referência que funcionou (primeiro quadro, capa em série, título, publicação programada, análise em 48h), adaptada ao público infantil. O dono do canal precisa economizar tokens, por isso o texto pesado vai para IAs gratuitas.

## Objetivos
- Uma skill `fabrica-shorts`: recebe um tema e entrega o vídeo pronto (MP4 vertical), mais capa, título e checklist de postagem.
- Uma skill `analise-48h`: recebe os números do YouTube Studio e devolve um diagnóstico e o que mudar no próximo vídeo.
- Elenco fixo e próprio, desenhado 100% em código (estilo bloco 2D, contorno grosso, cores chapadas, sombra e brilho).

## Fora do escopo (por enquanto)
- Postagem automática. O dono posta e programa pelo YouTube Studio no computador.
- Vídeos longos.

## O que não pode acontecer
- Vídeos quase iguais produzidos em massa. O YouTube chama isso de "conteúdo inautêntico" e tira a monetização.
- Conteúdo que obrigue a marcação como infantil (didático para crianças pequenas), porque desligaria os comentários.
- Copiar o canal de referência: nada de mãe de óculos com rabo de cavalo nem boné. O fundo roxo é o mesmo dele, por escolha do dono, então a identidade própria vem do elenco e dos temas.
- Nomes ou logos de marcas de terceiros (Roblox, Minecraft…) em títulos e cenas.

## Público e comentários
- O canal **não** é marcado como "conteúdo para crianças", porque isso desliga os comentários (regra COPPA). Por isso o conteúdo precisa ser de fato para o público geral: humor de família e situações do dia a dia que adolescentes e adultos também curtem. Nada de conteúdo didático voltado só a crianças pequenas, que obrigaria a marcação.
- Volta o **pedido de comentário de uma palavra** no fim ("comenta 10", "comenta mãe").
- Conteúdo sempre leve e limpo, porque crianças assistem.
- Pergunta sobre uso de IA no Studio: marcar "sim" só se houver conteúdo realista (não é o caso aqui).

## Elenco (aprovado)
Arquivos em `canal/personagens/` (`lib.js` traz olhos, bocas, sobrancelhas e expressões; `familia.html` traz os personagens):
- **Caetano "Caê" (7):** protagonista, cabelo castanho arrepiado, sardas, moletom laranja.
- **Mamãe Lu:** morena, coque cacheado, argolas, blusa coral, calça verde.
- **Duda (13):** irmã, cabelo rosa, fone no pescoço, moletom azul.
- **Vovó Zizi:** coque branco, óculos dourados, pérolas, casaquinho verde-menta e saia.
- **Pipoca:** cachorro em estilo bloco, coleira vermelha.

Corpo animável: boca abre e fecha, olhos piscam, mãos abrem, fecham e gesticulam, braços e pernas se mexem (andar, pular, acenar).
Expressões: normal, choque, risada, choro, raiva, estrela. Cada parte é uma peça separada, o que permite animar.
## Cenários
Cada cena acontece num cenário desenhado em código, no mesmo estilo (contorno grosso, cores chapadas, sem muito detalhe): **rua** (casinhas e prédios), **sala**, **cozinha**, **quarto**, **parque**, **escola**. O roteiro escolhe o cenário por cena. O roxo é a cor de fundo da capa e do close do primeiro quadro.

Fundo padrão: **roxo** (degradê #a07cf0 → #7046d0 → #4a2a9e).

## Molde do episódio (30–50 s, 1080×1920)
1. **0–1 s:** close de um rosto já reagindo (choque ou estrela), com o título em cima. Esse quadro funciona como capa no feed.
2. **Gancho "E se…?"** nos primeiros 3 s.
3. **História** com virada e humor de família (lição é bem-vinda, mas não obrigatória).
4. **Pedido de comentário de uma palavra.**
5. **Final que emenda no começo** (loop).
Sem "se inscreve" no meio. Legendas grandes no meio da tela.

## Abordagens consideradas
- **A) Ilustração por IA + animação leve:** visual rico, mas personagem inconsistente e custo por vídeo.
- **B) Vídeo gerado por IA, cena a cena:** o mais vivo, porém o mais caro e o menos consistente.
- **C) Personagens desenhados em código (escolhida pelo dono):** custo de geração zero, 100% consistente e animável por peça. Foi refinada a pedido do dono até o nível de detalhe aprovado.

## Pipeline da `fabrica-shorts`
1. **Roteiro:** `tools/ia.sh` (IA gratuita) gera roteiro, falas por personagem, expressões por fala, título (até 50 caracteres, começa com "E se"/"Quem"/ideia, uma palavra em MAIÚSCULA, sem hashtag) e texto da capa. **O dono aprova o roteiro antes de seguir.**
2. **Voz:** ElevenLabs (já conectada pelo proxy), uma voz fixa por personagem.
3. **Animação:** cena HTML montada com o elenco: troca de expressão por fala, boca mexendo conforme o volume da voz, piscar, pulo e balanço, legendas.
4. **Render:** HTML → MP4 1080×1920.
5. **Capa:** PNG 1080×1920 no padrão de série (mesmo fundo, rosto em choque, 2 linhas de texto).
6. **Saída:** pasta do episódio com `video.mp4`, `capa.png`, `titulo.txt` e `checklist.md` (programar às 8h, vídeo relacionado apontando para um vídeo longo, descrição em branco, sem tags, IA = não, público = não é para crianças).

## Pipeline da `analise-48h`
O dono cola os números do Studio (% que continuou assistindo, duração média, ponto de queda da curva, views). A IA gratuita compara com as metas (≥ 75% continuaram, assistiram até o fim) e aponta o segundo da queda e a mudança no roteiro ou na edição.

## Decisões minhas (o dono pode corrigir)
- **Motor de render:** HyperFrames (HTML → vídeo, skill local). Se falhar, Playwright captura quadro a quadro e ffmpeg monta o vídeo (ffmpeg já instalado).
- Estrutura em `canal/`: `personagens/`, `skills/`, `episodios/AAAA-MM-DD-slug/`.
- Vozes: escolher na ElevenLabs vozes infantis e adultas em pt-BR, registradas num arquivo de configuração.

## Fica para quem constrói
Timing exato das animações, escolha das vozes específicas, formato do JSON de roteiro.
