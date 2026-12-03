"""Empacota a versão AGÊNCIA dos 17 agentes no .zip que a pessoa baixa pelo ManyChat.

Lê   producao/reels/2026-12-07-agencia/fonte-agentes-agencia/
Gera producao/reels/2026-12-07-agencia/04-pecas/agencia-17-agentes.zip              (só os agentes)
  ou producao/reels/2026-12-07-agencia/04-pecas/produto/agencia-17-agentes-completo.zip (--produto:
     agentes + guia-instalacao.pdf + LEIAME com uso e contato; é o produto pago do modelo isca + venda)

Com --produto, gere antes o guia: python3 producao/reels/2026-12-07-agencia/04-pecas/pdf-agencia/gerar_pdf.py guia

Antes de zipar, varre os arquivos atrás de dado de cliente real, gosto pessoal ou nome antigo
do perfil; se achar, para com erro. Sem dependências além da biblioteca padrão.

    python3 producao/pipeline/empacotar_agentes.py [--produto]
"""
from __future__ import annotations

import html as htmllib
import re
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
REEL = RAIZ / "producao" / "reels" / "2026-12-07-agencia"
FONTE = REEL / "fonte-agentes-agencia"
SAIDA = REEL / "04-pecas" / "agencia-17-agentes.zip"
PASTA_NO_ZIP = "agencia-17-agentes"
PECAS = REEL / "04-pecas"
GUIA_PDF = PECAS / "produto" / "guia-instalacao.pdf"
GUIA_HTML = PECAS / "pdf-agencia" / "guia" / "documento.html"

# Termos que não podem sair no pacote (clientes reais, gosto pessoal, nome antigo, dados).
PROIBIDOS = [
    r"bruna", r"almeida", r"cobalto", r"\bdra\.", r"\bdr\.", r"descompli\w*", r"atzok", r"ätzøk",
    r"\bcaio\b", r"\d{5}-\d{3}",                      # CEP
    r"\(?\d{2}\)?\s?9?\d{4}-\d{4}",                   # telefone
    r"[\w.+-]+@[\w-]+\.[\w.]+",                       # e-mail
]
PERMITIDOS = {"@ia.alemdobasico"}  # menção ao perfil no LEIAME


def varrer_texto(nome: str, texto: str, permitidos: set[str] = PERMITIDOS) -> list[str]:
    achados = []
    for termo in permitidos:
        texto = texto.replace(termo, "")
    for padrao in PROIBIDOS:
        for m in re.finditer(padrao, texto, flags=re.I):
            linha = texto[: m.start()].count("\n") + 1
            achados.append(f"{nome}:{linha}: '{m.group(0)}'")
    return achados


def varrer(arquivos: list[Path]) -> list[str]:
    achados = []
    for f in arquivos:
        achados += varrer_texto(str(f.relative_to(FONTE)), f.read_text(encoding="utf-8"))
    return achados


def texto_do_html(caminho: Path) -> str:
    """Texto visível do HTML do guia (sem <style>, <svg> e tags) para a varredura."""
    h = caminho.read_text(encoding="utf-8")
    h = re.sub(r"<(style|svg)\b.*?</\1>", " ", h, flags=re.S | re.I)
    return htmllib.unescape(re.sub(r"<[^>]+>", " ", h))


def leiame_produto(O) -> str:
    base = (FONTE / "LEIAME.md").read_text(encoding="utf-8").rstrip()
    return base + f"""

## Neste pacote
- `guia-instalacao.pdf`: o guia completo de instalação e uso, passo a passo, com problemas comuns.

## Uso
Use e edite nos seus projetos e com os seus clientes. Não revenda nem redistribua os arquivos.

## Compra
Dúvidas sobre a compra: {O.CONTATO}. Arrependimento em até 7 dias da compra (art. 49 do CDC), pela plataforma onde você comprou.
"Claude" e "Claude Code" são produtos da Anthropic, citados só para dizer onde os agentes rodam.
"""


def escrever_zip(saida: Path, itens: list[tuple[str, bytes]]) -> None:
    saida.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(saida, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for nome, dados in itens:
            info = zipfile.ZipInfo(f"{PASTA_NO_ZIP}/{nome}", date_time=(2026, 12, 3, 12, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, dados)


def main() -> int:
    arquivos = sorted(p for p in FONTE.rglob("*") if p.is_file())
    agentes = [p for p in arquivos if p.parent.name == "agents"]
    if len(agentes) != 17:
        print(f"erro: esperava 17 agentes, achei {len(agentes)}", file=sys.stderr)
        return 1
    for obrig in ("LEIAME.md", ".gitignore", ".claude/skills/estudio-social/SKILL.md", "docs/estudio-social.md"):
        if not (FONTE / obrig).exists():
            print(f"erro: falta {obrig}", file=sys.stderr)
            return 1
    achados = varrer(arquivos)
    if achados:
        print("erro: dado que não pode sair no pacote:\n  " + "\n  ".join(achados), file=sys.stderr)
        return 1
    itens = [(f.relative_to(FONTE).as_posix(), f.read_bytes()) for f in arquivos]
    saida = SAIDA
    if "--produto" in sys.argv[1:]:
        sys.path.insert(0, str(PECAS))
        import oferta as O
        if not GUIA_PDF.exists() or not GUIA_HTML.exists():
            print("erro: gere o guia antes (pdf-agencia/gerar_pdf.py guia)", file=sys.stderr)
            return 1
        leiame = leiame_produto(O)
        permitidos = PERMITIDOS | {O.CONTATO}
        achados = varrer_texto("LEIAME.md (produto)", leiame, permitidos)
        achados += varrer_texto("guia-instalacao (texto do HTML)", texto_do_html(GUIA_HTML), permitidos)
        if achados:
            print("erro: dado que não pode sair no pacote:\n  " + "\n  ".join(achados), file=sys.stderr)
            return 1
        itens = [(n, d) for n, d in itens if n != "LEIAME.md"]
        itens += [("LEIAME.md", leiame.encode("utf-8")), ("guia-instalacao.pdf", GUIA_PDF.read_bytes())]
        saida = PECAS / "produto" / O.ARQUIVO_ZIP
        O.avisar_placeholders()
    escrever_zip(saida, sorted(itens))
    print(f"ok: {saida} ({len(itens)} arquivos, {saida.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
