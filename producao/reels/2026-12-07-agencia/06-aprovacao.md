# 06 · Aprovação interna · AGÊNCIA

Responsável: diretor-de-criacao · 03/12/2026 · Rodada 1

## Veredito
**Aprovado com ressalvas para o Portão 1** (roteiro e textos prontos para o Caio decidir e gravar). PDF, .zip e identidade v2 aprovados internamente e esperando o Caio no Portão 2, junto com o reel final.

## Conferência com a estratégia
- Primeiro post explica o que o perfil faz (Claude no trabalho, por dentro) e já entrega algo usável: sim.
- Um reel = uma coisa que dá para fazer hoje: o PDF ensina a instalar e usar no mesmo dia.
- Funil (rodada 1, substituído): palavra AGÊNCIA → DM com PDF + .zip → seguir o perfil.
- Funil (rodada 2, decisão do Caio em 03/12): palavra AGÊNCIA → DM com PDF isca grátis + botão "Saiba mais" → página de venda → checkout (R$ 13, a confirmar) → .zip com os agentes e o guia.

## Ajustes em aberto
| Item | Gravidade | Responsável |
|---|---|---|
| Gravar a voz (texto de `02-roteiro.md`) | bloqueia o reel final | Caio |
| Montar o final com a voz (`gerar_reel.py --voz --transcricao`) e som com licença | bloqueia o reel final | editor-de-video |
| Se a fala passar de 42 s, cortar "como numa agência de verdade" | sugestão | roteirista |
| Subir PDF e .zip no Drive, links na DM, regra no ManyChat | bloqueia a publicação | Claude principal / Caio (após Portão 2) |

## Portão 1 · Caio · 03/12/2026
Roteiro aprovado com o **gancho A** ("Eu coloquei uma agência de social media inteira dentro do Claude."). Próximo passo: Caio grava a voz e sobe na pasta "Bruto" do Drive. Data de postagem (conflito com AGENTES em 07/12) ainda sem decisão.

## Rodada 2 · 03/12/2026 · isca grátis + venda
**Portão 1:** continua aprovado com o gancho A. **Pendente:** reaprovação só do CTA (frases 11 e 12), porque o aprovado prometia de graça o que agora é pago.

Veredito: **aprovado com ressalvas** para o Caio decidir. PDF isca, guia, .zip pago e página de venda conferidos internamente (`05-revisao.md`, rodada 2) e esperando o Portão 2.

Conferência:
- A isca entrega algo útil sozinha (o time, a esteira, um exemplo) e não traz os agentes nem a instalação (o gerador trava se trouxer).
- O reel continua cumprindo a promessa do perfil? Em parte: mostra uma coisa real feita com o Claude, mas o "fazer hoje" agora depende de comprar o pacote. Decisão de estratégia do Caio, registrada aqui.
- Honestidade: CTA proposto diz "comprar"; legenda e DM dizem o preço; página diz que a assinatura do Claude não vem junto.

| Item | Gravidade | Responsável |
|---|---|---|
| Reaprovar o CTA (proposta A ou B em `02-roteiro.md`) | bloqueia o reel | Caio |
| Confirmar o preço (R$ 13?) e se é pagamento único | bloqueia a venda | Caio |
| Escolher plataforma, cadastrar produto, preencher `LINK_DE_VENDA`, `LINK_PAGINA_DE_VENDA`, `VENDEDOR`, `CONTATO` em `oferta.py` e gerar de novo | bloqueia a publicação | Caio (cadastro) + designer (regerar) |
| Gravar a voz (frases 1 a 10 aprovadas + 11 e 12 novas) | bloqueia o reel final | Caio |
| Trocar o texto da cena 5 em `03-cenas.md` e no animatic | ajustar, depois da reaprovação | diretor-de-arte / editor-de-video |
| Licença de uso "não revenda" no guia e LEIAME | sugestão | Caio decide |
| Subir o PDF isca no Drive, DM com 2 botões, regra no ManyChat | bloqueia a publicação | Claude principal / Caio (após Portão 2) |

## Decisões do Caio · 03/12/2026 (rodada 3)
- O vídeo não fala de compra nem de preço. CTA final: "Comenta AGÊNCIA que eu te mando a agência por dentro. Com cada agente e o que ele faz." Promete só o que o PDF grátis entrega. Legenda também sem preço.
- Preço: de R$ 47 por R$ 13, preço de lançamento, pagamento único. Condição de compliance: o preço cheio precisa passar a ser R$ 47 depois do lançamento; se não, tirar o "de R$ 47" (CDC art. 37).
- Licença "use e edite com seus clientes, não revenda nem redistribua": aprovada.
- Venda com CPF, plataforma Kiwify ou Hotmart (Caio cadastra). Pendentes em oferta.py: LINK_DE_VENDA, LINK_PAGINA_DE_VENDA, VENDEDOR, CONTATO.
