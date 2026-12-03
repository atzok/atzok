"""Dados da oferta AGÊNCIA num lugar só. Os geradores do PDF isca, do guia e da página de venda leem daqui.

Para trocar o preço ou plugar o link de pagamento, edite este arquivo e rode de novo:
    python3 producao/reels/2026-12-07-agencia/04-pecas/pdf-agencia/gerar_pdf.py
    python3 producao/reels/2026-12-07-agencia/04-pecas/pagina-de-venda/gerar_pagina.py
    python3 producao/pipeline/empacotar_agentes.py --produto

Textos escritos à mão (legenda, DM, respostas em 02-textos.md) citam o preço e precisam ser trocados junto.
"""

# SUPOSIÇÃO A CONFIRMAR: o Caio respondeu "$13" em 03/12/2026; tratado como reais.
PRECO = "R$ 13"
PRECO_NOTA = "pagamento único"  # SUPOSIÇÃO A CONFIRMAR: venda avulsa, sem assinatura.

# Placeholders. Enquanto estiverem assim, os geradores avisam no terminal.
LINK_DE_VENDA = "LINK_DE_VENDA"                  # checkout do produto na Kiwify ou Hotmart
LINK_PAGINA_DE_VENDA = "LINK_PAGINA_DE_VENDA"    # endereço público onde index.html ficar (ou o próprio checkout)
VENDEDOR = "DADOS_DO_VENDEDOR"                   # nome ou razão social + CPF/CNPJ (Decreto 7.962/2013, art. 2º)
CONTATO = "CONTATO_DO_VENDEDOR"                  # e-mail de atendimento

NOME_PRODUTO = "A Agência"
SUBTITULO_PRODUTO = "17 agentes de social media para usar no Claude Code"
ARQUIVO_ZIP = "agencia-17-agentes-completo.zip"

PLACEHOLDERS = {"LINK_DE_VENDA": LINK_DE_VENDA, "LINK_PAGINA_DE_VENDA": LINK_PAGINA_DE_VENDA,
                "VENDEDOR": VENDEDOR, "CONTATO": CONTATO}


def avisar_placeholders() -> None:
    pendentes = [k for k, v in PLACEHOLDERS.items() if v.isupper() and "_" in v and " " not in v]
    if pendentes:
        print("aviso: placeholders ainda sem valor real em oferta.py: " + ", ".join(pendentes))
