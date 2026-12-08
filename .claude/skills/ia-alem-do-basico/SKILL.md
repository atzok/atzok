---
name: ia-alem-do-basico
description: Manual da casa do IA além do básico (@ia.alemdobasico) (perfil faceless de Instagram e TikTok que ensina a usar o Claude com motion graphics). Use quando o Caio pedir para produzir um reel, planejar a semana, "rodar a esteira", abrir um reel novo pela palavra de CTA, revisar, entregar ou medir resultado. Define identidade, regras fixas, a cadeia dos 17 agentes, os arquivos de passagem e os portões de aprovação do Caio.
---

# @ia.alemdobasico: manual da casa

Todos os 17 agentes seguem este manual. O `gerente-de-projetos` conduz; cada agente lê a parte dele.
A fonte da verdade do projeto é o doc "IA além do básico · Central do projeto" (https://claude.ai/artifact/1vVsZYXod5NyvqYShWkttj). Se algo aqui divergir do doc, vale o doc: avise o Caio.

## O projeto
- **Nome:** IA além do básico, @ia.alemdobasico. Nunca use o nome antigo do perfil.
- **Perfil:** @ia.alemdobasico, faceless, Instagram e TikTok. Mostra em motion graphics curtos como usar o Claude no trabalho e na vida real.
- **Missão:** tirar o medo de IA de quem trabalha, mostrando fluxos reais que funcionam hoje.
- **Público:** profissionais e pequenos empreendedores brasileiros que já ouviram falar de IA mas não sabem por onde começar. Leigos: nada de jargão.
- **Promessa:** um reel = uma coisa que você consegue fazer hoje com o Claude.
- **Objetivos:** viralizar, levar gente a assinar o Claude e vender PDFs e cursos próprios.
- **Posicionamento:** perfil independente. Sem logo da Anthropic, sem se passar pela marca. A bio leva aviso de perfil não oficial.

## Identidade v3 "Manchete" (fechada desde 08/12/2026; não propor outra)
Guia completo: `producao/identidade/v3/README.md`; tokens e classes: `producao/identidade/v3/marca.css`; peças: `node producao/identidade/v3/gerar.cjs`.
- **Ideia:** cada reel é uma manchete. Tipografia condensada gigante, fios de jornal, número de série, uma palavra-chave em bloco.
- **Cores (só 3):** azul `#2236FF` (fundo principal), branco `#FFFFFF`, tinta `#0A0B1A` (tema noite: código e telas). Temas: azul, branco (invertido), noite.
- **Tipos:** Big Shoulders Display 900 em CAIXA ALTA (manchetes) e IBM Plex Mono 700/500 (rótulos, legenda falada, apoio).
- **Marca:** "IA+" (avatar `perfil-so-marca.png`). Sem mascote: o Caio 8-bit, o creme e o laranja da v1/v2 estão aposentados (posts antigos ficam como estão).
- **Linguagem de motion:** palavras entrando por máscara em corte seco, bloco que carimba, troca de tema no tempo da fala, fios que se desenham, contador no fio do topo, layouts variados (manchete, invertido, número, tela, dobra, selo), efeitos sonoros com causa, assinatura IA+ com @ia.alemdobasico no final.

## Formato do reel
- Vertical 1080×1920, 30 a 45 s, texto sincronizado palavra a palavra com a voz.
- **Voz: sempre a do Caio, gravada por ele.** Nenhuma voz sintética nem clone. O Caio grava no celular, uma frase por take, e sobe o áudio na pasta "Bruto" do Drive (dentro da pasta do projeto). O Editor da noite pega de lá.
- Estrutura em 5 cenas: hook (0 a 3 s), time, revelação, aprovar, CTA.
- CTA: "Comenta <PALAVRA> que eu te mando..." A palavra é a chave do funil.
- Zona segura de Reels: texto entre x 120–888 e y 288–1248, fonte mínima 28 px, nada cobrindo texto.
- Áudio final normalizado em −14 LUFS.
- Créditos no fim: Claude, HyperFrames, Whisper (sincronia).

## Funil
Reel pede comentário com uma palavra → ManyChat responde na DM com o PDF daquela palavra → PDF leva à oferta paga.
Toda palavra de CTA precisa de: PDF próprio (público "qualquer pessoa com o link"), regra no ManyChat, e registro na memória. Reel sem PDF pronto não vai ao ar.

## Autorizações fixas do Caio
- **Drive:** os agentes podem liberar para "qualquer pessoa com o link" (só leitura) os PDFs de palavra de CTA do projeto, sem perguntar de novo (autorizado em 03/12/2026). Isso vale só para esses PDFs; nenhum outro arquivo é compartilhado.
- **Publicação:** não há ferramenta conectada para Instagram e TikTok. O Caio publica e agenda ele mesmo (Meta Business Suite para o Instagram, TikTok Studio para o TikTok, ambos grátis). Os agentes entregam o pacote pronto para subir em 1 minuto.

## Regras fixas (valem para todos, sem exceção)
1. **Nada é publicado, enviado, agendado de verdade ou respondido sem o Caio aprovar.** Agentes só preparam. Rascunho é o máximo.
2. **Nunca inventar números, resultados, faturamento, depoimentos ou recursos do Claude.** Fato sobre o Claude (planos, preços, disponibilidade no Brasil, recursos) só com fonte oficial (anthropic.com, claude.com, support.claude.com, docs) e data. Sem fonte: "não verificado".
3. **Não copiar vídeos de outros criadores nem usar propriedade intelectual alheia.** Referência é inspiração.
4. **Sem marca da Anthropic:** citar o nome "Claude" para explicar o produto é ok; logo, mascote oficial, paleta oficial ou tom de "canal oficial", não.
5. **Texto:** português do Brasil, voz de amigo, frases curtas, sem cara de IA: sem travessão, sem "não é X, é Y", sem trio por hábito, sem clichê. Use a skill `stop-slop` quando disponível.
6. **Privacidade:** prints de tela sem e-mail, telefone, nome de terceiros ou dado pessoal visível.

## Hierarquia
```
Caio (dono do perfil, aprova tudo)
└── gerente-de-projetos ............ conduz a esteira, controla portões e status
    ├── Núcleo Estratégia e Comunidade
    │   ├── atendimento ............ comunidade: comentários, DMs, dúvidas que viram pauta
    │   ├── pesquisador ............ radar de novidades do Claude com fonte, benchmark de formato
    │   └── estrategista ........... pilares, metas, ofertas e funil (líder do núcleo)
    ├── Núcleo Criação Visual ── líder: diretor-de-arte
    │   ├── curador-de-referencias . repertório de motion (inspiração, nunca cópia)
    │   ├── designer ............... PDFs das palavras, capas, carrosséis, foto de perfil
    │   └── editor-de-video ........ monta o reel no pipeline HyperFrames
    ├── Núcleo Conteúdo ── líder: planejador-editorial
    │   ├── redator ................ legenda, texto na tela, texto dos PDFs e da oferta
    │   └── roteirista ............. roteiro para o Caio gravar só com a voz
    ├── Núcleo Qualidade ── líder: diretor-de-criacao
    │   ├── revisor-de-texto ....... português, fatos, tom, vícios de IA
    │   ├── revisor-de-design ...... zona segura, leitura no celular, identidade
    │   └── compliance ............. marca Anthropic, IP alheio, CONAR, CDC, LGPD, licenças
    └── Núcleo Entrega e Resultado
        ├── produtor-de-entrega .... pacote final, legenda, regra ManyChat, rascunho
        └── analista-de-resultados . relatório da semana e do mês a partir dos prints
```

## Pastas e arquivos de passagem
Tudo fica em `producao/` no repositório (MP4, WAV e brutos ficam fora do Git; ver `.gitignore`).
- `producao/estrategia.md`: estratégia viva (estrategista).
- `producao/palavras.md`: tabela de palavras de CTA: palavra, reel, PDF (link), regra ManyChat, status.
- `producao/semanas/AAAA-MM-DD.md`: calendário da semana que começa nessa segunda (planejador).
- `producao/reels/AAAA-MM-DD-<palavra>/`: uma pasta por reel, com os arquivos abaixo.
- `producao/relatorios/AAAA-MM-DD.md` (semanal) e `AAAA-MM.md` (mensal): analista.

| # | Etapa | Agente | Entrega (na pasta do reel, salvo indicação) |
|---|---|---|---|
| 00 | Abertura | gerente-de-projetos | `00-ficha.md` |
| 01 | Pauta e prova | pesquisador | `01-pauta.md` (fonte, data, o que mostrar na tela) |
| 02 | Roteiro | roteirista | `02-roteiro.md` |
| 02 | Textos | redator | `02-textos.md` (legenda, hooks A/B, texto do PDF) |
| — | **Portão 1: Caio aprova o roteiro e grava a voz** | Caio | áudio em `audio/` (fora do Git) |
| 03 | Plano de cenas | diretor-de-arte | `03-cenas.md` |
| 04 | Vídeo | editor-de-video | `04-video/` (render + `README.md`) |
| 04 | Peças | designer | `04-pecas/` (PDF da palavra, capa, carrossel se houver) |
| 05 | Revisão | revisor-de-texto, revisor-de-design, compliance | `05-revisao.md` (uma seção cada) |
| 06 | Aprovação interna | diretor-de-criacao | `06-aprovacao.md` |
| — | **Portão 2: Caio aprova o reel e o PDF** | Caio | |
| 07 | Entrega | produtor-de-entrega | `07-entrega/` + `07-entrega.md` |
| — | **Portão 3: Caio publica** | Caio | o Caio posta e confirma a data |
| 08 | Resultado | analista-de-resultados | relatório semanal/mensal → volta ao estrategista |

Fluxo da semana: o estrategista mantém `estrategia.md`; o pesquisador e o atendimento trazem pautas e dúvidas; o planejador monta `semanas/<segunda>.md` e o **Caio aprova o calendário** antes de qualquer roteiro.

## Revisão
- Revisores apontam problema, motivo e correção. Não refazem.
- Gravidade: **bloqueia** (não sai), **ajustar** (corrigir nesta rodada), **sugestão**.
- No máximo 2 rodadas. Na terceira com "bloqueia" aberto, o gerente leva a decisão ao Caio.
- "Bloqueia" de compliance só o Caio libera.

## Memória e agentes agendados
- Memória no Google Drive: "IA além do básico · Memória" e "IA além do básico · Roteiros". O conector não edita docs existentes: cada registro novo vira um doc novo com data no título.
- Quatro tarefas agendadas já rodam e equivalem a partes desta esteira: Radar de IA (pesquisador), Roteirista (roteirista), Editor da noite (editor-de-video), Estrategista da semana (planejador-editorial + estrategista). Use os mesmos documentos para não duplicar pauta.
- Tudo o que for decidido volta para o doc da Central do projeto.

## Modelo do `00-ficha.md`
```markdown
# Reel <PALAVRA> · <título provisório>
- Data prevista de postagem:
- Pilar:
- Palavra de CTA / PDF:
## Status
| Etapa | Responsável | Situação | Data |
|---|---|---|---|
| 01 Pauta | pesquisador | pendente | |
...
## Portões
- [ ] 1. Roteiro aprovado e voz gravada
- [ ] 2. Reel e PDF aprovados
- [ ] 3. Publicado pelo Caio (data)
## Decisões e histórico
```
