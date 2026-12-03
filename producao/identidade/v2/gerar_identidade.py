"""Identidade v2 do IA além do básico (@ia.alemdobasico).

Gera os HTML-fonte em fonte/ e renderiza os PNG nesta pasta (Playwright/Chromium).
O mascote é o Caio 8-bit do pacote v1, sem redesenho. Cores e tipos do v1.

    python3 producao/identidade/v2/gerar_identidade.py
"""
from __future__ import annotations

import re
import shutil
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parents[1] / "pipeline"))
import marca as M  # noqa: E402

FONTE = AQUI / "fonte"
FONTE.mkdir(exist_ok=True)


def svg_fluido(svg: str) -> str:
    """Tira width/height fixos do <svg> raiz para escalar por CSS."""
    return re.sub(r'^<svg([^>]*?) width="\d+" height="\d+"', r"<svg\1", svg, count=1)


MASC = {v: svg_fluido(M.mascote_svg(v)) for v in ("normal", "brilho", "falando")}
MASC_CLARO = svg_fluido(M.mascote_claro_svg())


def base_css(fundo: str = M.PAPEL, grade: bool = True, cor_grade: str = "rgba(20,20,20,.06)") -> str:
    g = M.grade_css(cor_grade) if grade else ""
    return f"""
{M.font_face_css('../fonts')}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{background:transparent}}
body{{-webkit-font-smoothing:antialiased;font-family:'Inter';color:{M.TINTA}}}
.folha{{position:relative;overflow:hidden;background:{fundo};{g}}}
.px svg, .masc svg{{display:block;width:100%;height:auto;image-rendering:pixelated}}
.mono{{font-family:'Space Mono';letter-spacing:.06em}}
.rot{{font-family:'Space Mono';font-size:24px;letter-spacing:.14em;text-transform:uppercase;opacity:.75}}
.wm{{font-family:'Archivo Black';line-height:.9;letter-spacing:-.035em}}
.wm .cur{{display:inline-block;width:.42em;height:.7em;margin-left:.08em;vertical-align:-.02em;background:{M.LARANJA}}}
"""


def wordmark_html(cor: str, cor_cursor: str, tam: int, arroba_tam: int, arroba: bool = True) -> str:
    a = (f'<div class="mono" style="font-size:{arroba_tam}px;margin-top:{int(tam*0.22)}px;color:{cor}">'
         f'{M.ARROBA}</div>') if arroba else ""
    return (f'<div class="wm" style="font-size:{tam}px;color:{cor}">IA além<br>do básico'
            f'<span class="cur" style="background:{cor_cursor}"></span></div>{a}')


def escreve(nome: str, corpo: str, css: str, w: int, h: int) -> Path:
    p = FONTE / f"{nome}.html"
    p.write_text(f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<title>{nome}</title><style>{css}
body{{width:{w}px;height:{h}px}}</style></head><body>{corpo}</body></html>""", encoding="utf-8")
    return p


def rodape(texto_dir: str, cor: str = M.TINTA) -> str:
    return (f'<div class="mono" style="position:absolute;left:84px;right:84px;bottom:52px;display:flex;'
            f'justify-content:space-between;font-size:18px;color:{cor};opacity:.6">'
            f'<span>{M.ARROBA} · identidade v2</span><span>{texto_dir}</span></div>')


# ------------------------------------------------------------------ 1. wordmarks
def wordmarks():
    W, H = 1400, 640
    for nome, cor, cur in (("wordmark-tinta", M.TINTA, M.LARANJA),
                           ("wordmark-claro", M.PAPEL, M.LARANJA),
                           ("wordmark-sobre-laranja", M.TINTA, M.TINTA)):
        css = base_css(grade=False)
        corpo = f'<div style="padding:40px 40px">{wordmark_html(cor, cur, 230, 58)}</div>'
        p = escreve(nome, corpo, css, W, H)
        M.render_png(p, AQUI / f"{nome}.png", W, H, transparente=True)

    # lockup horizontal (mascote + nome) nos 3 fundos, 1600x800
    for nome, fundo, cor, cur, masc, grade in (
        ("lockup-papel", M.PAPEL, M.TINTA, M.LARANJA, MASC["normal"], "rgba(20,20,20,.06)"),
        ("lockup-laranja", M.LARANJA, M.TINTA, M.TINTA, MASC["normal"], "rgba(20,20,20,.07)"),
        ("lockup-preto", M.TINTA, M.PAPEL, M.LARANJA, MASC_CLARO, "rgba(243,239,230,.06)"),
    ):
        css = base_css(fundo, True, grade)
        tam_masc = 544
        corpo = f"""<div class="folha" style="width:1600px;height:800px">
<div class="masc" style="position:absolute;left:96px;top:128px;width:{tam_masc}px">{masc}</div>
<div style="position:absolute;left:690px;top:236px">{wordmark_html(cor, cur, 150, 40)}</div></div>"""
        p = escreve(nome, corpo, css, 1600, 800)
        M.render_png(p, AQUI / f"{nome}.png", 1600, 800)


# ------------------------------------------------------------------ 2. foto de perfil
def perfis():
    # Decisão: foto de perfil só com o mascote (o nome some em 110 px). Usa os arquivos do v1, sem mudança.
    for v in ("laranja", "papel", "preto"):
        for ext in ("png", "svg"):
            shutil.copyfile(M.PERFIL_V1 / f"perfil-{v}.{ext}", AQUI / f"perfil-{v}.{ext}")

    # Prancha de avaliação: como fica em 110 px (tamanho do perfil no app) com e sem nome.
    def disco(fundo, conteudo, borda):
        return (f'<div style="width:110px;height:110px;border-radius:50%;overflow:hidden;background:{fundo};'
                f'border:2px solid {borda};position:relative">{conteudo}</div>')

    def so_masc(fundo, masc):
        return disco(fundo, f'<div class="masc" style="position:absolute;left:-4px;top:4px;width:118px">{masc}</div>', M.TINTA)

    def com_nome(fundo, masc, cor):
        return disco(fundo, f'<div class="masc" style="position:absolute;left:24px;top:6px;width:62px">{masc}</div>'
                     f'<div class="wm" style="position:absolute;left:0;right:0;top:66px;text-align:center;'
                     f'font-size:13px;color:{cor};line-height:.95">IA além<br>do básico</div>', M.TINTA)

    linhas = ""
    for rot, f in (("só mascote", so_masc), ("mascote + nome", None)):
        cel = ""
        for fundo, masc, cor in ((M.LARANJA, MASC["normal"], M.TINTA), (M.PAPEL, MASC["normal"], M.TINTA),
                                 (M.TINTA, MASC_CLARO, M.PAPEL)):
            cel += f(fundo, masc) if f else com_nome(fundo, masc, cor)
        linhas += (f'<div style="margin-top:44px"><div class="rot" style="margin-bottom:18px">{rot} · 110 px</div>'
                   f'<div style="display:flex;gap:36px">{cel}</div></div>')
    grandes = ""
    for v in ("laranja", "papel", "preto"):
        grandes += (f'<div style="width:230px;height:230px;border-radius:50%;overflow:hidden;border:4px solid {M.TINTA}">'
                    f'<img src="../perfil-{v}.png" style="width:100%;display:block;image-rendering:pixelated"></div>')
    corpo = f"""<div class="folha" style="width:1080px;height:1350px;padding:84px">
<div class="rot">identidade v2 · foto de perfil</div>
<div class="wm" style="font-size:84px;margin-top:22px">Só o Caio<br>no círculo.</div>
<p style="font-size:30px;line-height:1.35;margin-top:28px;max-width:880px">No app, a foto aparece com uns 110 px.
O nome em cima do mascote vira borrão; o rosto em pixel continua legível. O nome fica no campo de nome e no @.</p>
{linhas}
<div style="margin-top:52px" class="rot">versões finais · 1080 × 1080</div>
<div style="display:flex;gap:36px;margin-top:18px">{grandes}</div>
<div class="mono" style="font-size:22px;margin-top:22px;opacity:.75">principal: laranja · alternativas: papel e preto</div>
{rodape('perfil')}
</div>"""
    p = escreve("perfil-avaliacao", corpo, base_css(), 1080, 1350)
    M.render_png(p, AQUI / "perfil-avaliacao.png", 1080, 1350)


# ------------------------------------------------------------------ 3. card de assinatura do reel
def assinatura_html(creditos: bool = True) -> str:
    """Card final do reel. Tudo dentro da zona segura (x 120–888, y 288–1248)."""
    cred = ""
    if creditos:
        cred = (f'<div class="mono" style="position:absolute;left:120px;width:768px;top:1066px;font-size:28px;line-height:1.42">'
                f'feito com Claude · HyperFrames<br>Whisper (sincronia)<br>'
                f'<span style="opacity:.7">perfil independente<br>sem vínculo com a Anthropic</span></div>')
    return f"""<div class="folha" style="width:1080px;height:1920px">
<div class="masc" style="position:absolute;left:120px;top:296px;width:408px">{MASC['brilho']}</div>
<div style="position:absolute;left:120px;top:736px">{wordmark_html(M.TINTA, M.LARANJA, 112, 40)}</div>
<div style="position:absolute;left:120px;top:1040px;width:768px;height:4px;background:{M.TINTA}"></div>
{cred}
</div>"""


def assinatura():
    p = escreve("assinatura-reel", assinatura_html(), base_css(), 1080, 1920)
    M.render_png(p, AQUI / "assinatura-reel.png", 1080, 1920)


# ------------------------------------------------------------------ 4. folha-resumo
def folha_resumo():
    chip = lambda nome, hexa, uso, fundo, cor, borda=False: (
        f'<div style="flex:1;height:128px;border-radius:18px;padding:14px 20px;background:{fundo};color:{cor};'
        f'{"border:3px solid " + M.TINTA + ";" if borda else ""}">'
        f'<div class="mono" style="font-size:24px;font-weight:700;line-height:1.2">{nome}</div>'
        f'<div class="mono" style="font-size:20px;line-height:1.2;margin-top:8px">{hexa}</div>'
        f'<div class="mono" style="font-size:20px;line-height:1.2;margin-top:6px;opacity:.85">{uso}</div></div>')
    lock = lambda fundo, cor, cur, masc, borda: (
        f'<div style="flex:1;height:246px;border-radius:18px;background:{fundo};position:relative;overflow:hidden;'
        f'{"border:3px solid " + M.TINTA + ";" if borda else ""}">'
        f'<div class="masc" style="position:absolute;left:18px;top:14px;width:96px">{masc}</div>'
        f'<div style="position:absolute;left:24px;top:118px">{wordmark_html(cor, cur, 36, 15)}</div></div>')
    pix = M.pixel_svg("AGÊNCIA", cel=10, cor=M.LARANJA)
    corpo = f"""<div class="folha" style="width:1080px;height:1350px;padding:84px">
<div class="rot">identidade · v2 · dez 2026</div>
<div style="margin-top:26px">{wordmark_html(M.TINTA, M.LARANJA, 112, 32)}</div>
<p style="font-size:26px;line-height:1.35;margin-top:22px;max-width:880px">Muda o nome. Ficam o Caio 8-bit, as cores e os tipos.
O cursor laranja no fim do nome é o detalhe novo: o prompt continua depois do básico.</p>
<div style="display:flex;gap:22px;margin-top:30px">
{lock(M.PAPEL, M.TINTA, M.LARANJA, MASC['normal'], True)}
{lock(M.TINTA, M.PAPEL, M.LARANJA, MASC_CLARO, False)}
{lock(M.LARANJA, M.TINTA, M.TINTA, MASC['normal'], False)}
</div>
<div style="display:flex;gap:22px;margin-top:22px">
{chip('papel', M.PAPEL, '60% · fundo', M.PAPEL, M.TINTA, True)}
{chip('tinta', M.TINTA, '30% · texto', M.TINTA, M.PAPEL)}
{chip('laranja', M.LARANJA, '10% · destaque', M.LARANJA, M.TINTA)}
</div>
<div style="display:flex;align-items:flex-start;gap:40px;margin-top:30px">
  <div style="flex:1.1">
    <div class="wm" style="font-size:40px">Archivo Black</div>
    <div class="mono" style="font-size:20px;margin-top:6px;opacity:.75">nome, títulos, números</div>
    <div style="font-size:36px;font-weight:700;margin-top:14px">Inter</div>
    <div class="mono" style="font-size:20px;margin-top:4px;opacity:.75">frases, legenda, textos</div>
    <div class="mono" style="font-size:32px;margin-top:14px">Space Mono</div>
    <div class="mono" style="font-size:20px;margin-top:4px;opacity:.75">@, rótulos, prompt, créditos</div>
  </div>
  <div style="flex:1">
    <div class="px" style="width:400px">{pix}</div>
    <div class="mono" style="font-size:20px;margin-top:6px;opacity:.75">pixel 5×7: só a palavra do CTA</div>
    <div style="display:flex;gap:18px;margin-top:16px;align-items:center">
      <img src="../perfil-laranja.png" style="width:84px;border-radius:50%;border:3px solid {M.TINTA};image-rendering:pixelated">
      <img src="../perfil-papel.png" style="width:84px;border-radius:50%;border:3px solid {M.TINTA};image-rendering:pixelated">
      <img src="../perfil-preto.png" style="width:84px;border-radius:50%;border:3px solid {M.TINTA};image-rendering:pixelated">
    </div>
    <div class="mono" style="font-size:20px;margin-top:8px;opacity:.75">perfil: só o mascote</div>
  </div>
</div>
{rodape('1/1')}
</div>"""
    p = escreve("folha-resumo-v2", corpo, base_css(), 1080, 1350)
    M.render_png(p, AQUI / "folha-resumo-v2.png", 1080, 1350)


if __name__ == "__main__":
    wordmarks()
    perfis()
    assinatura()
    folha_resumo()
    print("ok:", sorted(x.name for x in AQUI.glob("*.png")))
