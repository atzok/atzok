"""Dados da oferta EDITA num lugar só. O gerador da isca e do guia lê daqui.

Depois de trocar algo aqui, rode de novo:
    python3 producao/reels/2026-12-14-edita/04-pecas/gerar_pdf.py
"""

# Preço e plataforma: decisão do Caio (pendente). Enquanto for placeholder, a página de oferta mostra o texto cru e o gerador avisa.
PRECO = "R$ 39"                # confirmado pelo Caio em 08/12/2026
PRECO_NOTA = "pagamento único"
LINK_DE_VENDA = "https://filmesdocosta.hotmart.host/editando-com-claude-ia-alem-do-basico-d0c4c544-23c5-413c-a000-f12f764777b3"  # página Hotmart, recebida do Caio em 08/12/2026
CONTATO = "Fale com a gente pela DM do Instagram @ia.alemdobasico"

NOME_PRODUTO = "Edição com Claude"
SUBTITULO_PRODUTO = "o guia completo para editar os seus vídeos com o Claude Code"
ARQUIVO_ZIP = "edicao-com-claude.zip"
CONFERIDO = "08/12/2026"

PLACEHOLDERS = {"PRECO": PRECO, "LINK_DE_VENDA": LINK_DE_VENDA}


def avisar_placeholders() -> None:
    pend = [k for k, v in PLACEHOLDERS.items() if v == k]
    if pend:
        print("aviso: placeholders ainda sem valor real em oferta.py: " + ", ".join(pend))
