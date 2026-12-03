"""Empacota a versão AGÊNCIA dos 17 agentes no .zip que a pessoa baixa pelo ManyChat.

Lê   producao/reels/2026-12-07-agencia/fonte-agentes-agencia/
Gera producao/reels/2026-12-07-agencia/04-pecas/agencia-17-agentes.zip

Antes de zipar, varre os arquivos atrás de dado de cliente real, gosto pessoal ou nome antigo
do perfil; se achar, para com erro. Sem dependências além da biblioteca padrão.

    python3 producao/pipeline/empacotar_agentes.py
"""
from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]
REEL = RAIZ / "producao" / "reels" / "2026-12-07-agencia"
FONTE = REEL / "fonte-agentes-agencia"
SAIDA = REEL / "04-pecas" / "agencia-17-agentes.zip"
PASTA_NO_ZIP = "agencia-17-agentes"

# Termos que não podem sair no pacote (clientes reais, gosto pessoal, nome antigo, dados).
PROIBIDOS = [
    r"bruna", r"almeida", r"cobalto", r"\bdra\.", r"\bdr\.", r"descompli\w*", r"atzok", r"ätzøk",
    r"\bcaio\b", r"\d{5}-\d{3}",                      # CEP
    r"\(?\d{2}\)?\s?9?\d{4}-\d{4}",                   # telefone
    r"[\w.+-]+@[\w-]+\.[\w.]+",                       # e-mail
]
PERMITIDOS = {"@ia.alemdobasico"}  # menção ao perfil no LEIAME


def varrer(arquivos: list[Path]) -> list[str]:
    achados = []
    for f in arquivos:
        texto = f.read_text(encoding="utf-8")
        for termo in PERMITIDOS:
            texto = texto.replace(termo, "")
        for padrao in PROIBIDOS:
            for m in re.finditer(padrao, texto, flags=re.I):
                linha = texto[: m.start()].count("\n") + 1
                achados.append(f"{f.relative_to(FONTE)}:{linha}: '{m.group(0)}'")
    return achados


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
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(SAIDA, "w", compression=zipfile.ZIP_DEFLATED) as z:
        for f in arquivos:
            info = zipfile.ZipInfo(f"{PASTA_NO_ZIP}/{f.relative_to(FONTE).as_posix()}", date_time=(2026, 12, 3, 12, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, f.read_bytes())
    print(f"ok: {SAIDA} ({len(arquivos)} arquivos, {SAIDA.stat().st_size // 1024} KB)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
