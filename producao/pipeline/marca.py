"""Marca IA além do básico (@ia.alemdobasico): tokens, fontes, fonte pixel 5x7 e mascote.

Usado pelos geradores da identidade v2, do PDF das palavras e do reel (gerar_reel.py).
Só biblioteca padrão do Python.
"""
from __future__ import annotations

import os
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]          # raiz do repositório
PRODUCAO = RAIZ / "producao"
V2 = PRODUCAO / "identidade" / "v2"
FONTES = V2 / "fonts"
MASCOTE = PRODUCAO / "identidade" / "pacote-v1" / "mascote"
PERFIL_V1 = PRODUCAO / "identidade" / "pacote-v1" / "perfil"

NOME = "IA além do básico"
ARROBA = "@ia.alemdobasico"

PAPEL = "#F3EFE6"
TINTA = "#141414"
LARANJA = "#EB4E12"
VERDE = "#1F9D55"      # só no ✓ de feito
MARINHO = "#22304F"    # só no mascote
JEANS = "#C4D8E2"      # só no mascote

FONT_FILES = {
    ("Archivo Black", 400): "ArchivoBlack-400.woff2",
    ("Inter", 400): "Inter-400.woff2",
    ("Inter", 500): "Inter-500.woff2",
    ("Inter", 700): "Inter-700.woff2",
    ("Inter", 800): "Inter-800.woff2",
    ("Inter", 900): "Inter-900.woff2",
    ("Space Mono", 400): "SpaceMono-400.woff2",
    ("Space Mono", 700): "SpaceMono-700.woff2",
}


def font_face_css(base: str) -> str:
    """@font-face de todas as fontes da marca. `base` = caminho (relativo ao HTML) da pasta de fontes."""
    out = []
    for (fam, w), arq in FONT_FILES.items():
        out.append(
            f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:normal;"
            f"font-display:block;src:url('{base.rstrip('/')}/{arq}') format('woff2');}}"
        )
    return "\n".join(out)


def rel(de: Path, para: Path) -> str:
    """Caminho relativo de um arquivo HTML (de) até outro arquivo ou pasta (para)."""
    return os.path.relpath(para, de.parent if de.suffix else de).replace(os.sep, "/")


def grade_css(cor: str = "rgba(20,20,20,.06)", passo: int = 72) -> str:
    return (
        f"background-image:linear-gradient({cor} 1px,transparent 1px),"
        f"linear-gradient(90deg,{cor} 1px,transparent 1px);"
        f"background-size:{passo}px {passo}px;"
    )


# ---------------------------------------------------------------- fonte pixel 5x7
# Linhas de 5 colunas. Acento: linhas extras acima (negativas) ou abaixo (7, 8).
_G = {
    "A": [".###.", "#...#", "#...#", "#####", "#...#", "#...#", "#...#"],
    "C": [".####", "#....", "#....", "#....", "#....", "#....", ".####"],
    "E": ["#####", "#....", "#....", "####.", "#....", "#....", "#####"],
    "G": [".####", "#....", "#....", "#.###", "#...#", "#...#", ".###."],
    "I": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "#####"],
    "N": ["#...#", "##..#", "#.#.#", "#..##", "#...#", "#...#", "#...#"],
    "S": [".####", "#....", "#....", ".###.", "....#", "....#", "####."],
    "T": ["#####", "..#..", "..#..", "..#..", "..#..", "..#..", "..#.."],
    "R": ["####.", "#...#", "#...#", "####.", "#.#..", "#..#.", "#...#"],
    "D": ["####.", "#...#", "#...#", "#...#", "#...#", "#...#", "####."],
    "O": [".###.", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "M": ["#...#", "##.##", "#.#.#", "#.#.#", "#...#", "#...#", "#...#"],
    "L": ["#....", "#....", "#....", "#....", "#....", "#....", "#####"],
    "U": ["#...#", "#...#", "#...#", "#...#", "#...#", "#...#", ".###."],
    "P": ["####.", "#...#", "#...#", "####.", "#....", "#....", "#...."],
    "1": ["..#..", ".##..", "..#..", "..#..", "..#..", "..#..", ".###."],
    "7": ["#####", "....#", "...#.", "..#..", ".#...", ".#...", ".#..."],
    " ": [".....", ".....", ".....", ".....", ".....", ".....", "....."],
}
_ACIMA = {"Ê": ("E", ["..#..", ".#.#."]), "Á": ("A", ["...#.", "..#.."]), "Ã": ("A", [".#.#.", "#.#.."])}
_ABAIXO = {"Ç": ("C", ["..#..", ".##.."])}


def _glifo(ch: str):
    """Devolve lista de (col, linha) acesas; linhas negativas = acento acima."""
    pts = []
    if ch in _ACIMA:
        base, ac = _ACIMA[ch]
        for i, row in enumerate(ac):
            for j, c in enumerate(row):
                if c == "#":
                    pts.append((j, i - len(ac) - 0))
        rows = _G[base]
    elif ch in _ABAIXO:
        base, ab = _ABAIXO[ch]
        rows = _G[base]
        for i, row in enumerate(ab):
            for j, c in enumerate(row):
                if c == "#":
                    pts.append((j, 7 + i))
    else:
        rows = _G[ch]
    for i, row in enumerate(rows):
        for j, c in enumerate(row):
            if c == "#":
                pts.append((j, i))
    return pts


def pixel_svg(texto: str, cel: int = 16, cor: str = LARANJA, gap: float = 0.14,
              id_prefixo: str | None = None, classe_px: str = "") -> str:
    """SVG da palavra em pixel 5x7. Reserva 2 linhas acima e 2 abaixo para acentos.

    Com id_prefixo, cada pixel ganha id e classe (para animar pixel a pixel no vídeo).
    """
    texto = texto.upper()
    sq = cel * (1 - gap)
    x0 = 0
    rects = []
    n = 0
    for ch in texto:
        for (cx, cy) in _glifo(ch):
            x = x0 + cx * cel
            y = (cy + 2) * cel
            attrs = f'x="{x:.1f}" y="{y:.1f}" width="{sq:.1f}" height="{sq:.1f}"'
            if id_prefixo:
                attrs = f'id="{id_prefixo}{n}" class="{classe_px}" ' + attrs
            rects.append(f"<rect {attrs}/>")
            n += 1
        x0 += 6 * cel
    w = x0 - cel
    h = 11 * cel
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" '
            f'viewBox="0 0 {w} {h}" fill="{cor}" shape-rendering="crispEdges">' + "".join(rects) + "</svg>")


def pixel_count(texto: str) -> int:
    return sum(len(_glifo(c)) for c in texto.upper())


# ---------------------------------------------------------------- mascote
def mascote_svg(variacao: str = "normal") -> str:
    """SVG original do Caio 8-bit (pacote v1). variacao: normal | brilho | falando. Não redesenhar."""
    return (MASCOTE / f"caio-8bit-{variacao}.svg").read_text(encoding="utf-8")


def mascote_claro_svg(variacao: str = "normal") -> str:
    """Mascote para fundo preto: contorno externo vira papel (regra do guia v1).

    Pega o SVG do perfil-preto do v1 (que já tem o contorno claro) e remove o fundo.
    Só existe na pose normal; para as outras poses, use fundo claro.
    """
    s = (PERFIL_V1 / "perfil-preto.svg").read_text(encoding="utf-8")
    s = s.replace('<rect width="1080" height="1080" fill="#141414"/>', "", 1)
    # Reenquadra para a mesma grade do SVG do mascote (34 células, mascote a partir da célula 3).
    return s.replace('width="1080" height="1080" viewBox="0 0 1080 1080"',
                     'width="1088" height="1088" viewBox="98 138 884 884"', 1)


# ---------------------------------------------------------------- render
import subprocess  # noqa: E402

RENDER = Path(__file__).resolve().parent / "render_html.mjs"


def _node_env():
    env = dict(os.environ)
    env.setdefault("NODE_PATH", "/opt/node22/lib/node_modules")
    return env


def render_png(html: Path, png: Path, w: int, h: int, transparente: bool = False) -> None:
    cmd = ["node", str(RENDER), "png", str(html), str(png), str(w), str(h)]
    if transparente:
        cmd.append("--transparente")
    subprocess.run(cmd, check=True, env=_node_env())


def render_png_inteira(html: Path, png: Path, w: int) -> None:
    """Página inteira (com rolagem) numa largura fixa, ex.: 390 px de celular."""
    subprocess.run(["node", str(RENDER), "pngfull", str(html), str(png), str(w)], check=True, env=_node_env())


def render_pdf(html: Path, pdf: Path, w: int, h: int) -> None:
    subprocess.run(["node", str(RENDER), "pdf", str(html), str(pdf), str(w), str(h)], check=True, env=_node_env())
