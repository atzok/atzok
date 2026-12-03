# Agência de social media: time de agentes

17 agentes do Claude Code, em 5 núcleos e 3 níveis, que levam um cliente do primeiro contato até a entrega e o relatório do mês. Os agentes ficam em `.claude/agents/`; o manual da esteira fica na skill `.claude/skills/agencia-social/`.

## Situação atual

Agência aberta, **sem nenhum cliente e sem nenhum job**. A pasta `trabalhos/` está vazia. Para começar, escreva `/agencia-social Nome do Cliente` e mande os prints e links do perfil.

## Organograma

```mermaid
flowchart TD
    U([Você, dono da agência]) --> G[gerente-de-projetos]

    subgraph AE[Atendimento e Estratégia]
        AT[atendimento]
        PE[pesquisador]
        ES[estrategista ★]
    end
    subgraph CV[Criação Visual]
        DA[diretor-de-arte ★]
        CR[curador-de-referencias]
        DS[designer]
        EV[editor-de-video]
    end
    subgraph CO[Conteúdo]
        PL[planejador-editorial ★]
        RE[redator]
        RO[roteirista]
    end
    subgraph QA[Qualidade]
        DC[diretor-de-criacao ★]
        RT[revisor-de-texto]
        RD[revisor-de-design]
        CP[compliance]
    end
    subgraph ER[Entrega e Resultado]
        PR[produtor-de-entrega]
        AN[analista-de-resultados]
    end

    G --> AT & PE & ES & DA & PL & DC & PR & AN
    DA --> CR & DS & EV
    PL --> RE & RO
    DC --> RT & RD & CP
```

★ líder de núcleo: pode acionar os especialistas do próprio núcleo. Hierarquia máxima de 3 níveis abaixo da conversa principal (gerente → líder → especialista), que é o limite padrão do Claude Code.

## A cadeia, do atendimento à entrega

```mermaid
flowchart LR
    A[01 Briefing<br>atendimento] --> P1{{Portão 1<br>cliente confirma<br>o entendimento}}
    P1 --> B[02 Diagnóstico<br>pesquisador]
    P1 --> R[04 Referências<br>curador]
    B --> C[03 Estratégia<br>estrategista]
    C --> D[05 Direção visual<br>diretor de arte]
    R --> D
    D --> P2{{Portão 2<br>cliente escolhe<br>o caminho}}
    P2 --> E[06 Calendário<br>planejador]
    E --> F[07 Textos e roteiros<br>redator + roteirista]
    F --> H[08 Peças e vídeos<br>designer + editor]
    H --> I[09 Revisão<br>texto + design + compliance]
    I -->|ajustes, até 2 rodadas| H
    I --> J[10 Aprovação interna<br>diretor de criação]
    J --> P3{{Portão 3<br>cliente aprova}}
    P3 --> K[11 Entrega<br>produtor]
    K --> L[12 Relatório do mês<br>analista]
    L -->|aprendizados| C
```

| # | Etapa | Quem | Arquivo na pasta do job |
|---|---|---|---|
| 00 | Abertura e controle | gerente-de-projetos | `00-ficha.md` |
| 01 | Atendimento e entendimento | atendimento | `01-briefing.md` |
| 02 | Diagnóstico do perfil e do Google | pesquisador | `02-diagnostico.md`, `02-capturas/` |
| 03 | Estratégia | estrategista | `03-estrategia.md` |
| 04 | Busca de referências | curador-de-referencias | `04-referencias.md`, `04-referencias/` |
| 05 | Direção visual | diretor-de-arte | `05-direcao-visual.md` |
| 06 | Calendário editorial | planejador-editorial | `06-calendario.md` |
| 07 | Textos e roteiros | redator, roteirista | `07-textos.md`, `07-roteiros.md` |
| 08 | Produção | designer, editor-de-video | `08-pecas/`, `08-videos/` |
| 09 | Revisões | revisor-de-texto, revisor-de-design, compliance | `09-revisao.md` |
| 10 | Aprovação interna | diretor-de-criacao | `10-aprovacao.md` |
| 11 | Entrega | produtor-de-entrega | `11-entrega/`, `11-entrega.md` |
| 12 | Resultado mensal | analista-de-resultados | `12-relatorio-AAAA-MM.md` |

Os jobs ficam em `trabalhos/<cliente>/`. Essa pasta está no `.gitignore`: material de cliente, fotos de pessoas e dados pessoais não vão para o GitHub.

## Os agentes

| Agente | Núcleo | Faz | Skills carregadas |
|---|---|---|---|
| gerente-de-projetos | Direção | conduz a esteira, portões e rodadas de revisão | agencia-social |
| atendimento | Atendimento | briefing e leitura de volta para o cliente confirmar | — |
| pesquisador | Atendimento | diagnóstico com fontes: Google, Instagram, site, concorrentes | — |
| estrategista ★ | Atendimento | ideia central, pilares, metas de 90 dias | content-strategy, social |
| diretor-de-arte ★ | Criação | 2 a 3 caminhos visuais, coordena a produção | frontend-design, canvas-design, better-typography |
| curador-de-referencias | Criação | moodboard e direções de estilo comentadas | style-sampling |
| designer | Criação | posts, carrosséis, stories, slides (HTML → PNG/PDF ou Canva) | canvas-design, better-typography |
| editor-de-video | Criação | reels, motion, legendas, capas | hyperframes, motion-design |
| planejador-editorial ★ | Conteúdo | calendário do mês, coordena textos | content-strategy, social |
| redator | Conteúdo | legendas, ganchos, textos das peças | copywriting, social |
| roteirista | Conteúdo | roteiros de reels e stories com guia de gravação | social |
| diretor-de-criacao ★ | Qualidade | consolida revisões, aprova ou devolve | — |
| revisor-de-texto | Qualidade | português, fatos, tom, vícios de IA | copywriting |
| revisor-de-design | Qualidade | quebras, leitura no celular, consistência de marca | better-typography |
| compliance | Qualidade | conselhos profissionais, CONAR, CDC, LGPD, direito de imagem | — |
| produtor-de-entrega | Entrega | pacote final, legendas, PDF, agendamento em rascunho | — |
| analista-de-resultados | Entrega | relatório do mês e recomendações | — |

Skills de plugin (Canva, `design:*`, `stop-slop`, `dataviz`, Socialinsider, Postiz) são chamadas pelo Skill tool quando estiverem instaladas e conectadas; os agentes seguem sem elas se não estiverem.

## Como usar
- **Job completo:** "/agencia-social Nome do Cliente" ou "abra um job para o cliente X com estes prints". O gerente cria a pasta, conduz as etapas e para em cada portão com a mensagem pronta para o cliente.
- **Uma etapa só:** chame o agente pelo nome, por exemplo "use o pesquisador para diagnosticar o perfil do cliente X" ou "@revisor-de-design revise as peças em trabalhos/x/08-pecas".
- **Regra de ouro:** nenhum agente envia mensagem ao cliente, publica ou agenda de verdade sem a sua ordem. Agendamentos ficam como rascunho.
