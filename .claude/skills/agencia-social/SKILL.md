---
name: agencia-social
description: Linha de produção da agência de social media (17 agentes). Use quando o usuário quiser atender um cliente de social media de ponta a ponta, do primeiro contato à entrega e ao relatório, ou disser "/agencia-social <cliente>", "novo cliente", "abrir job", "rodar a esteira". Define a cadeia, os arquivos de passagem, os portões de aprovação e as regras de revisão que todos os agentes seguem.
---

# Agência de social media: a cadeia completa

Esta skill é o manual da casa. O `gerente-de-projetos` a carrega e conduz o job; cada agente lê só a parte que é dele.

## Como iniciar
1. Crie a pasta do job: `trabalhos/<cliente-em-slug>/` (a pasta `trabalhos/` está no `.gitignore`: material de cliente, fotos de pessoas e dados pessoais nunca vão para o Git).
2. Delegue ao agente `gerente-de-projetos` com o nome do cliente e tudo o que o usuário já mandou (prints, links, áudios transcritos).
3. O gerente cria `00-ficha.md` e conduz as etapas abaixo, parando nos portões com o cliente.

## Hierarquia
```
Você (dono da agência)
└── gerente-de-projetos ............ conduz a esteira, controla prazos e portões
    ├── Núcleo Atendimento e Estratégia
    │   ├── atendimento ............ briefing e "leitura de volta" com o cliente
    │   ├── pesquisador ............ diagnóstico do perfil, Google e concorrentes
    │   └── estrategista ........... posicionamento, pilares, metas (líder do núcleo)
    ├── Núcleo Criação Visual  ── líder: diretor-de-arte (pode acionar os 3 abaixo)
    │   ├── curador-de-referencias . moodboard e direções de estilo
    │   ├── designer ............... peças estáticas e carrosséis
    │   └── editor-de-video ........ reels, motion e legendas
    ├── Núcleo Conteúdo  ── líder: planejador-editorial (pode acionar os 2 abaixo)
    │   ├── redator ................ legendas, ganchos, textos das peças
    │   └── roteirista ............. roteiros de reels e stories
    ├── Núcleo Qualidade  ── líder: diretor-de-criacao (pode acionar os 3 abaixo)
    │   ├── revisor-de-texto ....... ortografia, tom, vícios de IA
    │   ├── revisor-de-design ...... hierarquia, legibilidade, consistência de marca
    │   └── compliance ............. CFO/CFM/CONAR/LGPD, direito de imagem
    └── Núcleo Entrega e Resultado
        ├── produtor-de-entrega .... exportação, pacote final, agendamento em rascunho
        └── analista-de-resultados . relatório mensal e aprendizados
```

## Cadeia e arquivos de passagem
Cada etapa grava um arquivo na pasta do job. A etapa seguinte só começa quando o arquivo anterior existe e está completo.

| # | Etapa | Agente | Entrega |
|---|---|---|---|
| 00 | Abertura | gerente-de-projetos | `00-ficha.md` (status, prazos, contatos, portões) |
| 01 | Atendimento | atendimento | `01-briefing.md` + perguntas em aberto |
| — | **Portão 1: entendimento** | cliente | cliente confirma a "leitura de volta" do briefing |
| 02 | Diagnóstico | pesquisador | `02-diagnostico.md` + `02-capturas/` |
| 03 | Estratégia | estrategista | `03-estrategia.md` |
| 04 | Referências | curador-de-referencias | `04-referencias.md` + `04-referencias/` |
| 05 | Direção visual | diretor-de-arte | `05-direcao-visual.md` (2 a 3 caminhos) |
| — | **Portão 2: direção** | cliente | cliente escolhe um caminho |
| 06 | Calendário | planejador-editorial | `06-calendario.md` |
| 07 | Textos e roteiros | redator, roteirista | `07-textos.md`, `07-roteiros.md` |
| 08 | Produção | designer, editor-de-video | `08-pecas/`, `08-videos/` |
| 09 | Revisão interna | revisor-de-texto, revisor-de-design, compliance | `09-revisao.md` (uma seção por revisor) |
| 10 | Aprovação interna | diretor-de-criacao | `10-aprovacao.md` (aprovado ou lista de ajustes) |
| — | **Portão 3: aprovação** | cliente | cliente aprova as peças |
| 11 | Entrega | produtor-de-entrega | `11-entrega/` + `11-entrega.md` |
| 12 | Resultado (mensal) | analista-de-resultados | `12-relatorio-AAAA-MM.md` → volta para a etapa 03 |

## Regras de revisão
- Revisores apontam problema, motivo e correção sugerida. Não reescrevem a peça.
- Cada apontamento tem gravidade: **bloqueia** (não pode sair), **ajustar** (corrigir nesta rodada), **sugestão** (opcional).
- No máximo **2 rodadas** de ajuste interno. Se na terceira ainda houver "bloqueia", o gerente leva a decisão ao usuário.
- Nada vai ao cliente com item "bloqueia" aberto, principalmente de compliance.

## Portões com o cliente
Os portões são decisões do cliente, não dos agentes. O gerente prepara a mensagem (curta, pronta para WhatsApp), mostra ao usuário e espera a resposta. Nunca envie nada ao cliente nem publique em rede social sem o usuário mandar.

## Regras da casa (valem para todos)
- **Fato antes de opinião:** número, nota, endereço, seguidores, só com fonte e data. Sem fonte, escreva "não verificado".
- **Nada inventado:** nem depoimento, nem avaliação, nem resultado, nem serviço que o cliente não oferece.
- **Imagem:** foto de cliente final (paciente, aluno, consumidor) ou de criança só com autorização por escrito. Imagem de banco só com licença livre e crédito. Referência de terceiros é inspiração, nunca peça final.
- **Texto:** português do Brasil, frases curtas, sem vícios de IA (ver skill `stop-slop` se disponível).
- **Privacidade:** dados de cliente ficam em `trabalhos/`, que não vai para o Git.

## Modelo do `00-ficha.md`
```markdown
# <Cliente>
- Segmento / cidade:
- Contato (nome, canal):
- Pacote contratado / valor:
- Prazo da primeira entrega:
## Status
| Etapa | Responsável | Situação | Data |
|---|---|---|---|
| 01 Atendimento | atendimento | pendente | |
...
## Portões
- [ ] 1. Briefing confirmado pelo cliente
- [ ] 2. Direção visual escolhida
- [ ] 3. Peças aprovadas
## Decisões e histórico
```
