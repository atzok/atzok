# 02 · Textos · AGÊNCIA

Responsável: redator (sob o planejador-editorial) · rodada 2 · 03/12/2026
Modelo "isca grátis + venda" (decisão do Caio, 03/12): quem comenta AGÊNCIA recebe de graça o PDF `agencia-isca.pdf`; os agentes e o guia de instalação são o pacote pago.
Preço (confirmado pelo Caio, 03/12): **de R$ 47 por R$ 13**, preço de lançamento, pagamento único. Vídeo e legenda não falam de compra; a venda aparece na DM, no PDF e na página. Se mudar, trocar aqui à mão e em `04-pecas/oferta.py`.
Nesta rodada o gerente fez o papel do redator (sem ferramenta de subagente).

## Legenda (Instagram e TikTok)
```
Montei uma agência de social media inteira dentro do Claude.

São 17 agentes. Tem gerente de projetos, atendimento, estrategista, diretor de arte, designer, editor de vídeo, redator, roteirista, revisores e quem entrega o pacote final. Um passa o arquivo para o outro, na ordem de uma agência de verdade.

E nada sai sem você mandar. O cliente aprova o briefing, a direção visual e as peças.

Comenta AGÊNCIA que eu te mando de graça um PDF com a agência por dentro: como o time trabalha e um exemplo do que ele entrega.

Perfil independente, sem vínculo com a Anthropic.

#claude #claudecode #inteligenciaartificial #ia #socialmedia
```
TikTok: mesma legenda, hashtags `#claude #claudecode #ia #inteligenciaartificial #agentesdeia #socialmedia #marketingdigital`.
```
```

## Gancho alternativo da legenda (para o teste B)
```
Essa agência de social media inteira cabe numa pasta do seu computador.
```

## Texto na tela (cena a cena)
| Cena | Texto |
|---|---|
| 1 Hook | UMA AGÊNCIA INTEIRA · dentro do Claude |
| 2 Time | 17 agentes · 5 núcleos · cargos em mono |
| 3 Revelação | /estudio-social Clínica Exemplo · gerente de projetos · arquivos da pasta do job |
| 4 Aprovar | 3 portões do cliente · briefing · direção visual · peças · 3 revisores |
| 5 CTA | Comenta AGÊNCIA · a agência por dentro |
| Assinatura | IA além do básico · @ia.alemdobasico · Claude · HyperFrames · Whisper (sincronia) |

## Mensagem da DM (ManyChat, palavra AGÊNCIA)
```
Oi! Aqui está o seu PDF da AGÊNCIA, de graça: o time dos 17 agentes, a esteira com os 3 portões e um exemplo do que ela entrega.

Os agentes em si e o guia de instalação ficam no pacote completo: de R$ 47 por R$ 13 no lançamento. Tá tudo explicado no "Saiba mais".

[Botão 1: Baixar o PDF]  → https://drive.google.com/file/d/1O6VOp9o5Kxm9BNgdJUVEipuVDFA-VAlQ/view?usp=drivesdk
[Botão 2: Saiba mais]    → https://hotmart.com/pt-br/marketplace/produtos/claude-agencia-de-social-media/Q108784742H
```
Regra sugerida no ManyChat (o Caio configura): comentário que contém "AGÊNCIA" ou "AGENCIA" (com e sem acento, qualquer caixa) dispara esta DM. O .zip **não** vai mais na DM. Os links entram depois do Portão 2 e de o Caio escolher a plataforma de pagamento.

## Respostas públicas ao comentário (escolher uma por vez, variar)
1. Mandei na sua DM. Se não aparecer, olha em solicitações de mensagem.
2. Tá na DM: o PDF com a agência por dentro.
3. Enviado! No PDF tem o link do pacote completo, se quiser os agentes.

Resposta pronta para quem perguntar "é de graça?":
```
O PDF é grátis. Os 17 agentes com o guia de instalação são um pacote pago, R$ 13 no lançamento, e o link está no PDF.
```
Resposta pronta para quem perguntar "precisa pagar o Claude?":
```
Precisa do Claude Code, que vem nos planos pagos do Claude. Os preços estão em claude.com/pricing.
```

## Texto do PDF isca, do guia e da página de venda
Escritos direto nos geradores, que leem preço e links de `04-pecas/oferta.py`:
- PDF isca: `04-pecas/pdf-agencia/gerar_pdf.py` (páginas em `pdf-agencia/isca/`).
- Guia do produto: mesmo gerador (páginas em `pdf-agencia/guia/`).
- Página de venda: `04-pecas/pagina-de-venda/gerar_pagina.py`.
