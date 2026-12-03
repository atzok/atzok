# 03 · Plano de cenas · APP

Responsável: diretor-de-arte · 03/12/2026 (feito pelo gerente, sem subagente)
Base: `02-roteiro.md`, identidade v2 (`producao/identidade/v2/`), reel AGÊNCIA como piso de qualidade.
Código: `04-video/cenas.py` (módulo de cenas lido por `producao/pipeline/gerar_reel.py`).

## O que sobe em relação ao AGÊNCIA
- Um momento "uau" por cena (lista abaixo), em vez de entradas em fade.
- Transição com intenção em toda troca de cena: o último gesto de uma cena vira o primeiro da próxima.
- Kinetic type com impacto: palavras que batem (escala 1,7 a 2,3 → 1 com ease forte), carimbo com tremida de tela, pixel montando ponto a ponto.
- Uma história contínua: o mesmo app (lembrete de alongar, ícone laranja com bonequinho em pixel) aparece no gancho, é criado na cena 2, instalado na 3 e volta no CTA.

## Regras para todas as cenas
- 1080×1920, 30 fps. Texto só em x 120–888, y 288–1248. Nada lido abaixo de 28 px.
- Papel `#F3EFE6` com grade de 72 px, tinta `#141414`, laranja `#EB4E12` só no destaque. Verde `#1F9D55` não entra neste reel.
- Archivo Black (títulos, números, NÃO, BETA), Inter (frases, interface, legenda), Space Mono (rótulos, prompt, código), pixel 5×7 na palavra APP.
- Legenda palavra a palavra embaixo (Inter 900, 60 px, faixa até y 1240), palavra falada em laranja.
- Movimento só em transform e opacidade (nada de animar left/top: o `hyperframes check` barra porque trepida no render).
- A interface mostrada é um mock genérico desenhado por nós: sem print real, sem logo da Anthropic, sem cor da marca deles. "Claude" só como texto. Barra de apps genérica, sem marca de sistema.

## Cena 1 · Hook (0 a ~6 s; âncoras: app, frase, vira, ícone, computador)
- Quadro 0 já legível: rótulo `DÁ PRA FAZER HOJE`, "UMA FRASE" em Archivo Black 104 px, caixa de prompt já digitando "faz um app que me lembra / de alongar a cada hora".
- **app**: "VIRA" bate (escala 1,7 → 1) e "APP" monta em pixel laranja, ponto a ponto.
- **frase**: risco laranja à mão sob FRASE.
- **vira** (uau): a caixa de prompt encolhe e vira o ícone do app (laranja, bonequinho alongando em pixel), com onda de choque e 10 pixels de confete.
- **ícone**: barra de apps sobe; o ícone pula, cai dentro do espaço vazio com amasso e quique; os vizinhos dão um pulinho; acende o pontinho laranja de "aberto".
- Transição: o ícone da barra cresce até cobrir a tela de laranja (zoom através do ícone).

## Cena 2 · Pedido (âncoras: faz, hora, Claude, monta, conversa)
- Entrada: o laranja encolhe e vira a barra preta da janela "nova conversa", que se desenrola de cima para baixo.
- **faz**: balão do usuário nasce do canto e digita o pedido no ritmo da fala.
- **Claude**: rótulo "Claude" + 3 pixels piscando (pensando).
- **monta** (uau): painel do app abre de cima; código em mono corre por trás; 5 blocos de esqueleto entram um a um.
- **conversa**: o esqueleto some e a interface real entra peça por peça (título, cronômetro 60:00, bonequinho, botão "pausar"), com um brilho laranja varrendo o painel. O cronômetro começa a descer.

## Cena 3 · Revelação (âncoras: abre, menu, clica, instalar, app, pronto, ícone, janela, programa)
- Corte invisível: começa com a mesma janela, no mesmo lugar, cronômetro seguindo.
- **abre/menu**: cursor de pixel vai até o "···"; menu cai com sombra dura (Copiar, Compartilhar, **Instalar como app**).
- **instalar**: item acende laranja, onda de clique.
- **app**: janela de confirmação "Instalar como app?"; cursor clica em "Instalar".
- **pronto** (uau): a conversa sai girando para a esquerda; a barra de apps sobe; o ícone cai quicando; a janela própria do app nasce de dentro do ícone (efeito gênio).
- **ícone** e **janela**: círculo e moldura laranja desenhados à mão, com rótulos mono "ícone ↓" e "janela própria ↓".
- **programa**: a janela balança de leve, como app vivo.
- Transição: cortina laranja entra pela esquerda.

## Cena 4 · Aviso (âncoras: funciona, plano, grátis, Mac, Windows, teste, liberando, regra, não, acesso, outra, pessoa)
- Entrada: a cortina laranja sai pela direita.
- **plano**: PLANO desliza. **grátis** (uau): GRÁTIS laranja 150 px carimba (escala 2,3 → 1) e a tela treme.
- **Mac / Windows**: chips com ícone de tela em pixel pulam.
- **teste**: adesivo BETA preto cola torto. **liberando**: linha mono "em teste · liberando aos poucos".
- **regra**: cartão preto sobe por cima, "UMA REGRA · Acesso total ao computador" com chave liga/desliga.
- **não** (uau): NÃO laranja bate + cadeado em pixel cai quicando. **acesso**: a chave tenta ligar e volta. **outra/pessoa**: "pra app de outra pessoa" entra e acende em laranja.

## Cena 5 · CTA (âncoras: comenta, APP, cinco, ideias, copiar)
- Transição (uau): o cartão preto cresce até a tela inteira e o laranja abre em círculo de dentro dele.
- **APP**: pixel 5×7 de 34 px monta do centro para fora, cada pixel girando.
- Frase "Comenta APP que eu te mando o passo a passo com 5 ideias pra copiar" acende palavra a palavra (APP em papel).
- **cinco**: 5 páginas numeradas abrem em leque; em **ideias** elas dão um pulinho em onda.
- Caixa de comentário genérica digitando APP; pulsa em **copiar**.

## Assinatura (3,6 s)
Card padrão do gerador: Caio 8-bit (brilho), "IA além do básico", @ia.alemdobasico, créditos Claude · HyperFrames · Whisper (sincronia), perfil independente sem vínculo com a Anthropic.

## Som (aprovado pelo Caio no AGÊNCIA)
Trilha ambiente original bem baixa (pad, abaixando sob a voz) + efeitos com causa: whoosh nas 4 trocas de cena; teclado nas digitações (gancho, pedido, CTA); "tic" nos blocos do esqueleto, menu, item instalar, chips, chave e páginas do leque; "plim" 8-bit no ícone, na interface pronta, no "Instalar", no ícone da barra, no GRÁTIS e na assinatura; "pop" no BETA, no NÃO e na caixa de comentário. Lista em `04-video/reel.json` (chave `sfx`), aplicada por `producao/pipeline/trilha_sfx.py`.
