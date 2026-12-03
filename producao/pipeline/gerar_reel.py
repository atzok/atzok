"""Gera o projeto HyperFrames de um reel do IA além do básico (@ia.alemdobasico).

Lê o roteiro em JSON (`04-video/reel.json` da pasta do reel) e escreve um projeto HyperFrames
1080x1920 com 5 cenas (hook, time, revelação, aprovar, CTA), legenda palavra a palavra e o card
de assinatura. Cada entrada da cena é presa a uma palavra da fala (âncora): quando chegam os
tempos reais da voz, tudo anda junto.

Tempos:
  * sem --transcricao: estimados pelo texto (animatic, sem voz);
  * com --transcricao: timestamps por palavra do `hyperframes transcribe` (Whisper),
    alinhados ao roteiro por posição (difflib), com interpolação onde o Caio improvisou.

Uso (da raiz do repositório):
  python3 producao/pipeline/gerar_reel.py producao/reels/2026-12-07-agencia/04-video/reel.json
  python3 producao/pipeline/gerar_reel.py <reel.json> --voz audio/agencia-voz.wav \
      --transcricao audio/transcript.json --saida <pasta-do-reel>/04-video/final --render

Cenas próprias de cada reel: o reel.json pode apontar `"cenas_modulo": "cenas.py"` (caminho relativo
ao reel.json). O módulo define `construtores(G, cfg) -> {id_da_cena: funcao(ancora) -> (corpo, css, js)}`
(G é este módulo, com Ancora, digitar, fade_in, cena_assinatura...) e, se quiser, `assinatura(G, cfg, dur)`.
Sem `cenas_modulo`, valem as cenas do reel AGÊNCIA (hook, time, revelacao, aprovar, cta).
A cena final de fala precisa se chamar "cta" (a legenda muda de cor sobre o laranja).

Ver producao/pipeline/README.md.
"""
from __future__ import annotations

import argparse
import difflib
import html
import importlib.util
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import marca as M  # noqa: E402

W, H = 1080, 1920
SAFE_X0, SAFE_X1, SAFE_Y0, SAFE_Y1 = 120, 888, 288, 1248
CLI = Path.home() / ".claude" / "skills" / "hyperframes" / "scripts" / "plugin-cli.mjs"
GSAP = "https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"


# ============================================================ palavras e tempos
def norm(t: str) -> str:
    t = unicodedata.normalize("NFD", t.lower())
    t = "".join(c for c in t if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", t)


DIGITOS = {"17": "dezessete", "5": "cinco", "3": "tres", "3x": "tres"}


def palavras_do_roteiro(cfg: dict) -> list[dict]:
    out = []
    for ci, cena in enumerate(cfg["cenas"]):
        for fi, fala in enumerate(cena["falas"]):
            toks = fala.split()
            for k, tok in enumerate(toks):
                out.append({
                    "i": len(out), "cena": cena["id"], "ci": ci, "fala": fi, "k": k,
                    "texto": tok, "norm": norm(tok),
                    "fim_fala": k == len(toks) - 1,
                    "pausa": 0.32 if tok[-1] in ".!?:" else (0.14 if tok[-1] in ",;" else 0.0),
                })
    return out


def estimar_tempos(pal: list[dict], inicio: float, fim: float) -> None:
    """Duração por palavra ~ tamanho da palavra; pausas na pontuação; escala para caber em [inicio, fim]."""
    durs, gaps = [], []
    for j, p in enumerate(pal):
        letras = len(p["norm"]) or 1
        durs.append(0.11 + 0.052 * letras)
        g = p["pausa"]
        if j + 1 < len(pal) and pal[j + 1]["ci"] != p["ci"]:
            g += 0.18
        gaps.append(g if j + 1 < len(pal) else 0.0)
    total = sum(durs) + sum(gaps)
    esc = (fim - inicio) / total
    t = inicio
    for p, d, g in zip(pal, durs, gaps):
        p["start"] = round(t, 3)
        p["end"] = round(t + d * esc, 3)
        t += (d + g) * esc


def carregar_transcricao(caminho: Path) -> list[dict]:
    dado = json.loads(caminho.read_text(encoding="utf-8"))
    if isinstance(dado, dict):
        dado = dado.get("words") or dado.get("segments") or []
    out = []
    for w in dado:
        txt = str(w.get("text", w.get("word", ""))).strip()
        n = norm(txt)
        if not n:
            continue
        out.append({"norm": DIGITOS.get(n, n), "start": float(w["start"]), "end": float(w["end"])})
    return out


def alinhar(pal: list[dict], trans: list[dict]) -> int:
    """Copia tempos da transcrição para o roteiro por posição. Devolve quantas palavras casaram."""
    a = [DIGITOS.get(p["norm"], p["norm"]) for p in pal]
    b = [w["norm"] for w in trans]
    casou = 0
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes():
        if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
            for i, j in zip(range(i1, i2), range(j1, j2)):
                pal[i]["start"], pal[i]["end"] = trans[j]["start"], trans[j]["end"]
                casou += tag == "equal"
    # interpolação para palavras sem par
    conhecidos = [i for i, p in enumerate(pal) if "start" in p]
    if not conhecidos:
        raise SystemExit("transcrição não casou com o roteiro")
    for i, p in enumerate(pal):
        if "start" in p:
            continue
        ant = max((k for k in conhecidos if k < i), default=None)
        prox = min((k for k in conhecidos if k > i), default=None)
        if ant is None:
            p["start"] = max(0.0, pal[prox]["start"] - 0.3 * (prox - i)); p["end"] = p["start"] + 0.25
        elif prox is None:
            p["start"] = pal[ant]["end"] + 0.3 * (i - ant - 1); p["end"] = p["start"] + 0.25
        else:
            t0, t1 = pal[ant]["end"], pal[prox]["start"]
            n = prox - ant
            p["start"] = t0 + (t1 - t0) * (i - ant - 1) / n
            p["end"] = t0 + (t1 - t0) * (i - ant) / n
    return casou


def montar_cenas(cfg: dict, pal: list[dict]) -> tuple[list[dict], float]:
    cenas = []
    for ci, c in enumerate(cfg["cenas"]):
        ws = [p for p in pal if p["ci"] == ci]
        cenas.append({"id": c["id"], "start": 0.0 if ci == 0 else round(ws[0]["start"] - 0.12, 3)})
    for k, c in enumerate(cenas):
        c["end"] = cenas[k + 1]["start"] if k + 1 < len(cenas) else round(pal[-1]["end"] + 0.45, 3)
        c["dur"] = round(c["end"] - c["start"], 3)
    ass = cenas[-1]["end"]
    cenas.append({"id": "assinatura", "start": ass, "end": round(ass + cfg["assinatura_s"], 3),
                  "dur": cfg["assinatura_s"]})
    return cenas, cenas[-1]["end"]


# ============================================================ âncoras
class Ancora:
    """t('palavra', n) = início da n-ésima ocorrência da palavra na cena, em tempo local da cena."""

    def __init__(self, cena: dict, pal: list[dict]):
        self.c = cena
        self.ws = [p for p in pal if p["cena"] == cena["id"]]

    def t(self, palavra: str, n: int = 1, fim: bool = False) -> float:
        alvo = norm(palavra)
        hits = [p for p in self.ws if p["norm"] == alvo]
        if len(hits) < n:
            raise KeyError(f"âncora '{palavra}' ({n}) não existe na cena {self.c['id']}")
        return round(max(0.0, hits[n - 1]["end" if fim else "start"] - self.c["start"]), 3)

    @property
    def fim(self) -> float:
        return round(self.c["dur"], 3)


# ============================================================ HTML helpers
E = html.escape


def cena_html(cid: str, corpo: str, css: str, js: str, fundo: str = M.PAPEL) -> str:
    return f"""<template>
  <style>
    #root {{ position:absolute; inset:0; overflow:hidden; background:{fundo};
      {M.grade_css('rgba(20,20,20,.06)')} font-family:'Inter'; color:{M.TINTA}; -webkit-font-smoothing:antialiased; }}
    #root .mono {{ font-family:'Space Mono'; }}
    #root .wm {{ font-family:'Archivo Black'; letter-spacing:-.035em; line-height:.9; }}
    #root .abs {{ position:absolute; }}
    {css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}">
{corpo}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
{js}
      window.__timelines["{cid}"] = tl;
    }})();
  </script>
</template>
"""


def digitar(prefixo: str, texto: str, t0: float, passo: float = 0.055) -> tuple[str, str, float]:
    """Spans por caractere (escritos no HTML) + tl.set para cada um aparecer."""
    spans, js = [], []
    for k, ch in enumerate(texto):
        cid = f"{prefixo}{k}"
        spans.append(f'<span id="{cid}" style="display:none">{E(ch) if ch != " " else "&nbsp;"}</span>')
        js.append(f'tl.set("#{cid}", {{ display: "inline" }}, {t0 + k * passo:.3f});')
    return "".join(spans), "\n".join("      " + j for j in js), t0 + len(texto) * passo


def fade_in(sel: str, t: float, y: int = 24, dur: float = 0.38, ease: str = "expo.out") -> str:
    return (f'      tl.fromTo("{sel}", {{ opacity: 0, y: {y} }}, '
            f'{{ opacity: 1, y: 0, duration: {dur}, ease: "{ease}" }}, {t:.3f});')


def mascote_img(variacao: str) -> str:
    return f"assets/caio-{variacao}.svg"


# ============================================================ cenas
def cena_hook(a: Ancora) -> str:
    t_inteira = a.t("inteira")
    t_dentro = a.t("dentro")
    tipo, js_tipo, t_fim = digitar("hk-c", "dentro do Claude", t_dentro + 0.03, 0.035)
    corpo = f"""
    <div id="hk-rot" class="abs mono" style="left:120px;top:300px;font-size:28px;letter-spacing:.14em;opacity:.75">PRIMEIRO POST</div>
    <img id="hk-masc" class="abs" src="{mascote_img('brilho')}" style="left:708px;top:292px;width:180px;image-rendering:pixelated" alt="">
    <div id="hk-t1" class="abs wm" style="left:120px;top:356px;font-size:124px">UMA</div>
    <div id="hk-t2" class="abs wm" style="left:120px;top:486px;font-size:124px">AGÊNCIA</div>
    <div id="hk-t3" class="abs wm" style="left:120px;top:616px;font-size:124px">INTEIRA</div>
    <svg id="hk-risco" class="abs" style="left:112px;top:736px" width="600" height="44" viewBox="0 0 600 44">
      <path id="hk-risco-p" d="M8 30 C 140 12, 330 8, 590 22" fill="none" stroke="{M.LARANJA}" stroke-width="12" stroke-linecap="round" stroke-dasharray="620" stroke-dashoffset="620"/>
    </svg>
    <div id="hk-box" class="abs" style="left:120px;top:812px;width:768px;height:124px;border:4px solid {M.TINTA};border-radius:20px;background:#FBF9F4;opacity:0">
      <div class="abs mono" style="left:30px;top:34px;font-size:42px;white-space:nowrap">{tipo}<span id="hk-cur" style="display:inline-block;width:22px;height:40px;background:{M.LARANJA};vertical-align:-6px;margin-left:4px"></span></div>
      <div class="abs" style="right:22px;top:24px;width:68px;height:68px;border-radius:50%;background:{M.TINTA}"></div>
    </div>"""
    js = "\n".join([
        f'      tl.fromTo("#hk-t1, #hk-t2, #hk-t3", {{ scale: 1.04, transformOrigin: "0% 50%" }}, {{ scale: 1, duration: 0.5, ease: "expo.out", stagger: 0.05 }}, 0);',
        f'      tl.fromTo("#hk-masc", {{ y: 18 }}, {{ y: 0, duration: 0.45, ease: "back.out(2)" }}, 0);',
        f'      tl.fromTo("#hk-risco-p", {{ strokeDashoffset: 620 }}, {{ strokeDashoffset: 0, duration: 0.42, ease: "power2.out" }}, {t_inteira:.3f});',
        fade_in("#hk-box", t_dentro - 0.25, 30, 0.32),
        js_tipo,
    ])
    return corpo, "", js


NUCLEOS = [("Estratégia", 3), ("Criação visual", 4), ("Conteúdo", 3), ("Qualidade", 4), ("Entrega", 2)]


def cena_time(a: Ancora) -> str:
    t17, t5 = a.t("dezessete"), a.t("cinco")
    pos = [(120, 676, 378), (510, 676, 378), (120, 806, 378), (510, 806, 378), (120, 936, 768)]
    blocos = ""
    for n, ((nome, qtd), (x, y, w)) in enumerate(zip(NUCLEOS, pos)):
        dots = "".join(
            f'<div id="tm-d{n}{k}" class="tm-dot" style="{"box-shadow:0 0 0 4px #FBF9F4,0 0 0 7px " + M.TINTA + ";" if k == 0 and n < 4 else ""}"></div>'
            for k in range(qtd))
        blocos += (f'<div id="tm-b{n}" class="abs tm-b" style="left:{x}px;top:{y}px;width:{w}px">'
                   f'<div class="tm-n">{nome}</div><div class="tm-dots">{dots}</div></div>\n')
    # cargos falados -> bolinha que acende (núcleo, índice; 0 = líder)
    cargos = [("atendimento", (0, 1)), ("diretor", (1, 0)), ("designer", (1, 2)), ("redator", (2, 1)),
              ("revisor", (3, 1)), ("compliance", (3, 3))]
    js_cargos = "\n".join(
        f'      tl.fromTo("#tm-d{n}{k}", {{ backgroundColor: "{M.PAPEL}", scale: 1 }}, '
        f'{{ backgroundColor: "{M.LARANJA}", scale: 1.25, duration: 0.18, ease: "back.out(3)" }}, {a.t(w):.3f});\n'
        f'      tl.to("#tm-d{n}{k}", {{ scale: 1, duration: 0.2 }}, {a.t(w) + 0.2:.3f});'
        for w, (n, k) in cargos)
    t_fim_lista = a.t("compliance", fim=True) + 0.15
    acesos = {f"#tm-d{n}{k}" for _, (n, k) in cargos}
    resto = ", ".join(f"#tm-d{n}{k}" for n, (_, q) in enumerate(NUCLEOS) for k in range(q) if f"#tm-d{n}{k}" not in acesos)
    corpo = f"""
    <div id="tm-num" class="abs wm" style="left:124px;top:318px;font-size:268px;opacity:0">0</div>
    <div id="tm-lab" class="abs wm" style="left:560px;top:352px;font-size:76px;opacity:0">agentes</div>
    <div id="tm-sub" class="abs mono" style="left:564px;top:452px;font-size:34px;opacity:0">em 5 núcleos</div>
    <div id="tm-ger" class="abs" style="left:120px;top:590px;width:768px;height:62px;border-radius:31px;background:{M.TINTA};opacity:0">
      <div class="abs" style="left:22px;top:17px;width:28px;height:28px;border-radius:50%;background:{M.LARANJA}"></div>
      <div class="abs mono" style="left:66px;top:9px;font-size:30px;color:{M.PAPEL}">+ gerente de projetos no topo</div>
    </div>
{blocos}"""
    css = f"""
    #root .tm-b {{ height:112px; border:3px solid {M.TINTA}; border-radius:18px; background:#FBF9F4; opacity:0; }}
    #root .tm-n {{ position:absolute; left:20px; top:12px; font-weight:900; font-size:32px; }}
    #root .tm-dots {{ position:absolute; left:22px; bottom:16px; display:flex; gap:16px; }}
    #root .tm-dot {{ width:30px; height:30px; border-radius:50%; border:3px solid {M.TINTA}; background:{M.PAPEL}; }}
    """
    js = "\n".join([
        fade_in("#tm-num", t17 - 0.05, 30, 0.3),
        f'      (function () {{ const o = {{ v: 0 }}; const el = document.querySelector("#tm-num");'
        f' tl.fromTo(o, {{ v: 0 }}, {{ v: 17, duration: 0.7, ease: "power2.out", onUpdate: () => {{ el.textContent = Math.round(o.v); }} }}, {t17:.3f}); }})();',
        fade_in("#tm-lab", t17 + 0.25, 20, 0.35),
        fade_in("#tm-sub", t5, 16, 0.3),
        fade_in("#tm-ger", t5 + 0.05, 20, 0.3),
        f'      tl.fromTo(".tm-b", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "expo.out", stagger: 0.09 }}, {t5 + 0.15:.3f});',
        js_cargos,
        f'      tl.fromTo("{resto}", {{ backgroundColor: "{M.PAPEL}" }}, {{ backgroundColor: "{M.TINTA}", duration: 0.25, stagger: 0.03 }}, {t_fim_lista:.3f});' if resto else "",
    ])
    return corpo, css, js


ARQUIVOS = [("00-ficha.md", "gerente"), ("01-briefing.md", "atendimento"), ("03-estrategia.md", "estrategista"),
            ("05-direcao-visual.md", "diretor de arte"), ("07-textos.md", "redator"), ("09-revisao.md", "3 revisores")]


def cena_revelacao(a: Ancora) -> str:
    tg, td, te, tu = a.t("gerente"), a.t("digita"), a.t("etapa"), a.t("entrega")
    tipo, js_tipo, t_fim_tipo = digitar("rv-c", "/estudio-social Clínica Exemplo", td + 0.1, 0.045)
    linhas, js_l = "", []
    t_fim_fala = a.t("dali", fim=True)
    passo_hl = max(0.25, (t_fim_fala - tu) / len(ARQUIVOS))
    for k, (arq, quem) in enumerate(ARQUIVOS):
        y = 84 + k * 58
        linhas += (f'<div id="rv-f{k}" class="abs rv-f" style="top:{y}px">'
                   f'<span class="mono" style="font-size:32px">{arq}</span>'
                   f'<span id="rv-ok{k}" class="rv-ok">✓</span></div>\n')
        js_l.append(fade_in(f"#rv-f{k}", te + 0.05 + k * 0.3, 0, 0.25).replace("y: 0, duration", "x: 0, duration").replace("{ opacity: 0, y: 0 }", "{ opacity: 0, x: -24 }"))
        js_l.append(f'      tl.fromTo("#rv-ok{k}", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.2, ease: "back.out(3)" }}, {tu + k * passo_hl + 0.12:.3f});')
    corpo = f"""
    <div id="rv-ger" class="abs" style="left:120px;top:300px;width:768px;height:124px;border-radius:22px;background:{M.TINTA};opacity:0">
      <img class="abs" src="{mascote_img('claro')}" style="left:22px;top:12px;width:100px;image-rendering:pixelated" alt="">
      <div class="abs mono" style="left:140px;top:20px;font-size:36px;color:{M.PAPEL};font-weight:700">gerente-de-projetos</div>
      <div class="abs" style="left:140px;top:72px;font-size:28px;color:{M.PAPEL};opacity:.75">conduz a esteira</div>
    </div>
    <div id="rv-box" class="abs" style="left:120px;top:452px;width:768px;height:104px;border:4px solid {M.TINTA};border-radius:20px;background:#FBF9F4;opacity:0">
      <div class="abs mono" style="left:26px;top:28px;font-size:34px;white-space:nowrap"><span style="color:{M.LARANJA}">&gt;</span> {tipo}<span style="display:inline-block;width:18px;height:34px;background:{M.LARANJA};vertical-align:-5px;margin-left:3px"></span></div>
    </div>
    <div id="rv-pasta" class="abs" style="left:120px;top:584px;width:768px;height:456px;border:3px solid {M.TINTA};border-radius:20px;background:#FBF9F4;opacity:0">
      <div class="abs" style="left:24px;top:24px;width:44px;height:32px;border-radius:5px;background:{M.LARANJA}"></div>
      <div class="abs mono" style="left:84px;top:18px;font-size:30px;font-weight:700">trabalhos/clinica-exemplo/</div>
      <div id="rv-hl" class="abs" style="left:10px;top:80px;width:742px;height:54px;border-radius:12px;background:rgba(235,78,18,.16);opacity:0"></div>
{linhas}    </div>"""
    css = f"""
    #root .rv-f {{ left:24px; width:620px; height:54px; display:flex; align-items:center; gap:16px; opacity:0; }}
    #root .rv-ok {{ margin-left:auto; width:36px; text-align:center; font-weight:900; font-size:32px; color:{M.VERDE}; opacity:0; }}
    """
    js = "\n".join([
        fade_in("#rv-ger", max(0.0, tg - 0.1), 30, 0.38),
        fade_in("#rv-box", max(0.0, td - 0.2), 24, 0.3),
        js_tipo,
        fade_in("#rv-pasta", max(0.0, te - 0.25), 30, 0.35),
        *js_l,
        f'      tl.fromTo("#rv-hl", {{ opacity: 0, y: 0 }}, {{ opacity: 1, duration: 0.15 }}, {tu:.3f});',
        f'      tl.fromTo("#rv-hl", {{ y: 0 }}, {{ y: {58 * (len(ARQUIVOS) - 1)}, duration: {passo_hl * (len(ARQUIVOS) - 1):.3f}, ease: "steps({len(ARQUIVOS) - 1})", immediateRender: false }}, {tu + passo_hl * 0.5:.3f});',
    ])
    return corpo, css, js


def cadeado(cor: str = M.TINTA) -> str:
    return (f'<svg width="64" height="72" viewBox="0 0 16 18" shape-rendering="crispEdges" fill="{cor}">'
            '<rect x="4" y="0" width="8" height="2"/><rect x="2" y="2" width="2" height="6"/><rect x="12" y="2" width="2" height="6"/>'
            '<rect x="0" y="8" width="16" height="10"/></svg>')


def cena_aprovar(a: Ancora) -> str:
    tn, tp = a.t("nada"), a.t("portoes")
    marcos = [("briefing", "Portão 1 · briefing"), ("direcao", "Portão 2 · direção visual"), ("pecas", "Portão 3 · peças")]
    linhas, js_l = "", []
    for k, (ancora, txt) in enumerate(marcos):
        y = 586 + k * 104
        linhas += (f'<div id="ap-p{k}" class="abs ap-p" style="top:{y}px">'
                   f'<div class="ap-ic"><div id="ap-lock{k}" class="abs" style="left:10px;top:6px">{cadeado()}</div>'
                   f'<div id="ap-ok{k}" class="abs ap-ok">✓</div></div>'
                   f'<div class="ap-t">{E(txt)}</div></div>\n')
        tk = a.t(ancora)
        js_l.append(f'      tl.fromTo("#ap-lock{k}", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.12 }}, {tk:.3f});')
        js_l.append(f'      tl.fromTo("#ap-ok{k}", {{ opacity: 0, scale: 0.3 }}, {{ opacity: 1, scale: 1, duration: 0.25, ease: "back.out(3)" }}, {tk:.3f});')
    tr = a.t("revisores")
    corpo = f"""
    <div id="ap-t1" class="abs wm" style="left:120px;top:300px;font-size:116px;opacity:0">NADA SAI</div>
    <div id="ap-t2" class="abs wm" style="left:120px;top:412px;font-size:116px;opacity:0">SEM <span style="color:{M.LARANJA}">VOCÊ</span></div>
{linhas}
    <div id="ap-selo" class="abs" style="left:120px;top:916px;width:768px;height:128px;border-radius:64px;background:{M.TINTA};color:{M.PAPEL};opacity:0">
      <div class="abs wm" style="left:48px;top:20px;font-size:44px;line-height:1">3 revisores conferem</div>
      <div class="abs mono" style="left:50px;top:74px;font-size:28px;opacity:.85">texto · design · compliance</div>
    </div>"""
    css = f"""
    #root .ap-p {{ left:120px; width:768px; height:88px; display:flex; align-items:center; gap:26px; opacity:0; }}
    #root .ap-ic {{ position:relative; width:88px; height:88px; border-radius:18px; border:4px solid {M.TINTA}; background:#FBF9F4; flex:none; }}
    #root .ap-ok {{ left:0; top:0; width:80px; height:80px; border-radius:14px; background:{M.VERDE}; color:#fff; font-weight:900; font-size:52px; display:flex; align-items:center; justify-content:center; opacity:0; }}
    #root .ap-t {{ font-weight:900; font-size:42px; }}
    """
    js = "\n".join([
        fade_in("#ap-t1", max(0.0, tn - 0.05), 30, 0.35),
        fade_in("#ap-t2", max(0.0, tn + 0.2), 30, 0.35),
        f'      tl.fromTo(".ap-p", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "expo.out", stagger: 0.12 }}, {max(0.0, tp - 0.2):.3f});',
        *js_l,
        f'      tl.fromTo("#ap-selo", {{ opacity: 0, rotation: -7, scale: 0.85 }}, {{ opacity: 1, rotation: 0, scale: 1, duration: 0.45, ease: "back.out(2)" }}, {tr - 0.1:.3f});',
    ])
    return corpo, css, js


def cena_cta(a: Ancora, numerais: dict) -> str:
    tc, tag = a.t("comenta"), a.t("agencia")
    n_px = M.pixel_count("AGÊNCIA")
    px = M.pixel_svg("AGÊNCIA", cel=18, cor=M.TINTA, id_prefixo="ct-x", classe_px="ct-x")
    frase = "Comenta AGÊNCIA que eu te mando a agência por dentro."
    spans, js_w = [], []
    for k, tok in enumerate(frase.split()):
        disp = numerais.get(tok.lower().strip(".,"), tok.strip("."))
        cor = f"color:{M.PAPEL};" if tok.strip(".,") == "AGÊNCIA" else ""
        spans.append(f'<span id="ct-w{k}" style="opacity:.22;{cor}">{E(disp)}</span>')
        js_w.append(f'      tl.fromTo("#ct-w{k}", {{ opacity: 0.22 }}, {{ opacity: 1, duration: 0.12 }}, {a.t(tok.strip(".,"), 1):.3f});')
    tipo, js_tipo, _ = digitar("ct-c", "AGÊNCIA", tag + 0.45, 0.07)
    corpo = f"""
    <div id="ct-flood" class="abs" style="left:0;top:0;width:{W}px;height:{H}px;background:{M.LARANJA}"></div>
    <div id="ct-rot" class="abs mono" style="left:120px;top:304px;font-size:30px;letter-spacing:.14em;opacity:0">COMENTA A PALAVRA</div>
    <div id="ct-px" class="abs" style="left:120px;top:352px;width:738px">{px}</div>
    <div id="ct-frase" class="abs" style="left:120px;top:604px;width:768px;font-weight:900;font-size:66px;line-height:1.04;letter-spacing:-.01em">{' '.join(spans)}</div>
    <div id="ct-box" class="abs" style="left:120px;top:880px;width:768px;height:112px;border-radius:56px;border:4px solid {M.TINTA};background:{M.PAPEL};opacity:0">
      <div class="abs mono" style="left:40px;top:30px;font-size:40px;font-weight:700;white-space:nowrap">{tipo}<span style="display:inline-block;width:20px;height:38px;background:{M.LARANJA};vertical-align:-6px;margin-left:3px"></span></div>
      <div class="abs" style="right:16px;top:14px;width:76px;height:76px;border-radius:50%;background:{M.TINTA}"></div>
      <svg class="abs" style="right:36px;top:34px" width="36" height="36" viewBox="0 0 12 12" shape-rendering="crispEdges" fill="{M.PAPEL}"><rect x="5" y="1" width="2" height="10"/><rect x="3" y="3" width="2" height="2"/><rect x="7" y="3" width="2" height="2"/><rect x="1" y="5" width="2" height="2"/><rect x="9" y="5" width="2" height="2"/></svg>
    </div>"""
    js = "\n".join([
        f'      tl.fromTo("#ct-flood", {{ scaleY: 0, transformOrigin: "50% 100%" }}, {{ scaleY: 1, duration: 0.35, ease: "power3.inOut" }}, {max(0.0, tc - 0.12):.3f});',
        fade_in("#ct-rot", tc + 0.1, 14, 0.3),
        f'      tl.fromTo(".ct-x", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.01, stagger: {0.5 / n_px:.4f} }}, {max(0.0, tag - 0.2):.3f});',
        *js_w,
        fade_in("#ct-box", tag + 0.3, 24, 0.3),
        js_tipo,
    ])
    return corpo, "", js


def cena_assinatura(dur: float) -> str:
    corpo = f"""
    <img id="as-masc" class="abs" src="{mascote_img('brilho')}" style="left:120px;top:296px;width:408px;image-rendering:pixelated" alt="">
    <div id="as-wm" class="abs wm" style="left:120px;top:736px;font-size:112px">IA além<br>do básico<span id="as-cur" style="display:inline-block;width:.42em;height:.7em;margin-left:.08em;background:{M.LARANJA}"></span></div>
    <div id="as-arroba" class="abs mono" style="left:120px;top:968px;font-size:40px">{M.ARROBA}</div>
    <div id="as-linha" class="abs" style="left:120px;top:1040px;width:768px;height:4px;background:{M.TINTA}"></div>
    <div id="as-cred" class="abs mono" style="left:120px;top:1066px;width:768px;font-size:28px;line-height:1.42">feito com Claude · HyperFrames<br>Whisper (sincronia)<br><span style="opacity:.7">perfil independente<br>sem vínculo com a Anthropic</span></div>"""
    js = "\n".join([
        f'      tl.fromTo("#as-masc", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "back.out(1.8)" }}, 0);',
        fade_in("#as-wm", 0.15, 30, 0.4),
        fade_in("#as-arroba", 0.35, 16, 0.3),
        f'      tl.fromTo("#as-linha", {{ scaleX: 0, transformOrigin: "0% 50%" }}, {{ scaleX: 1, duration: 0.4, ease: "power2.out" }}, 0.4);',
        fade_in("#as-cred", 0.15, 12, 0.3),
        f'      tl.set("#as-cur", {{ opacity: 0 }}, 1.2);',
        f'      tl.set("#as-cur", {{ opacity: 1 }}, 1.7);',
        f'      tl.set("#as-cur", {{ opacity: 0 }}, 2.2);',
        f'      tl.set("#as-cur", {{ opacity: 1 }}, 2.7);',
    ])
    return corpo, "", js


# ============================================================ legenda
def grupos_legenda(pal: list[dict], ocultas: set, numerais: dict) -> list[list[dict]]:
    grupos, atual = [], []
    for p in pal:
        if (p["cena"], p["fala"]) in ocultas:
            if atual:
                grupos.append(atual); atual = []
            continue
        atual.append(p)
        chars = sum(len(numerais.get(q["texto"].lower().strip(".,:"), q["texto"])) + 1 for q in atual)
        if p["pausa"] > 0 or len(atual) >= 3 or chars >= 20 or p["fim_fala"]:
            grupos.append(atual); atual = []
    if atual:
        grupos.append(atual)
    return grupos


def legenda_html(pal: list[dict], cenas: list[dict], ocultas: set, numerais: dict, total: float) -> str:
    cta = next(c for c in cenas if c["id"] == "cta")
    grupos = grupos_legenda(pal, ocultas, numerais)
    blocos, js = [], []
    for g, ws in enumerate(grupos):
        ini = ws[0]["start"] - 0.04
        prox = grupos[g + 1][0]["start"] - 0.04 if g + 1 < len(grupos) else ws[-1]["end"] + 0.4
        fim = min(prox, ws[-1]["end"] + 0.6)
        sobre_laranja = ini >= cta["start"]
        spans = []
        for p in ws:
            txt = p["texto"]
            chave = txt.lower().strip(".,:;")
            if chave in numerais:
                txt = numerais[chave] + txt[len(txt.rstrip(".,:;")):]
            spans.append(f'<span id="lg-w{p["i"]}">{E(txt)}</span>')
            js.append(f'      tl.set("#lg-w{p["i"]}", {{ color: "{M.PAPEL if sobre_laranja else M.LARANJA}" }}, {p["start"]:.3f});')
            js.append(f'      tl.set("#lg-w{p["i"]}", {{ color: "{M.TINTA}" }}, {max(p["end"], p["start"] + 0.12):.3f});')
        blocos.append(f'<div id="lg-g{g}" class="clip lg" data-start="{ini:.3f}" data-duration="{fim - ini:.3f}" data-track-index="1">{" ".join(spans)}</div>')
    css = f"""
    #root .lg {{ position:absolute; left:{SAFE_X0}px; width:{SAFE_X1 - SAFE_X0}px; bottom:{H - SAFE_Y1 + 8}px;
      font-family:'Inter'; font-weight:900; font-size:60px; line-height:1.06; letter-spacing:-.01em; color:{M.TINTA}; }}
    """
    return f"""<template>
  <style>
    #root {{ position:absolute; inset:0; }}
    {css}
  </style>
  <div id="root" data-composition-id="legenda" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
    {chr(10).join('    ' + b for b in blocos)}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
      window.__timelines["legenda"] = tl;
    }})();
  </script>
</template>
"""


# ============================================================ projeto
def escrever_projeto(cfg: dict, pal: list[dict], cenas: list[dict], total: float, saida: Path,
                     voz: Path | None, modo: str) -> None:
    (saida / "compositions").mkdir(parents=True, exist_ok=True)
    assets = saida / "assets"
    assets.mkdir(exist_ok=True)
    for v in ("brilho", "normal", "falando"):
        shutil.copyfile(M.MASCOTE / f"caio-8bit-{v}.svg", assets / f"caio-{v}.svg")
    (assets / "caio-claro.svg").write_text(M.mascote_claro_svg(), encoding="utf-8")

    numerais = cfg.get("numerais", {})
    ocultas = {(c, f) for c, f in cfg.get("legenda_oculta", [])}
    modulo = carregar_modulo_cenas(cfg)
    if modulo:
        construtores = modulo.construtores(sys.modules[__name__], cfg)
        assinatura = getattr(modulo, "assinatura", None)
    else:
        construtores = {
            "hook": lambda a: cena_hook(a), "time": lambda a: cena_time(a),
            "revelacao": lambda a: cena_revelacao(a), "aprovar": lambda a: cena_aprovar(a),
            "cta": lambda a: cena_cta(a, numerais),
        }
        assinatura = None
    faltam = [c["id"] for c in cenas if c["id"] != "assinatura" and c["id"] not in construtores]
    if faltam:
        raise SystemExit(f"sem construtor para as cenas: {faltam}")
    hosts = []
    for c in cenas:
        if c["id"] == "assinatura":
            corpo, css, js = (assinatura(sys.modules[__name__], cfg, c["dur"]) if assinatura
                              else cena_assinatura(c["dur"]))
        else:
            corpo, css, js = construtores[c["id"]](Ancora(c, pal))
        (saida / "compositions" / f"{c['id']}.html").write_text(cena_html(c["id"], corpo, css, js), encoding="utf-8")
        hosts.append(
            f'      <div id="{c["id"]}" data-composition-id="{c["id"]}" data-composition-src="compositions/{c["id"]}.html" '
            f'data-start="{c["start"]:.3f}" data-duration="{c["dur"]:.3f}" data-track-index="1" data-track-kind="graphics" '
            f'data-width="{W}" data-height="{H}"></div>')
    (saida / "compositions" / "legenda.html").write_text(legenda_html(pal, cenas, ocultas, numerais, total), encoding="utf-8")
    fim_legenda = cenas[-1]["start"]
    hosts.append(
        f'      <div id="legenda" data-composition-id="legenda" data-composition-src="compositions/legenda.html" '
        f'data-start="0" data-duration="{fim_legenda:.3f}" data-track-index="2" data-track-kind="captions" '
        f'data-width="{W}" data-height="{H}" style="z-index:10"></div>')
    audio = ""
    if voz:
        audio = (f'      <audio id="voz" class="clip" src="assets/{voz.name}" data-start="0" '
                 f'data-track-index="3" data-volume="1"></audio>')

    (saida / "index.html").write_text(f"""<!doctype html>
<html lang="pt-BR" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>{E(cfg.get('titulo', cfg['id']))} · {modo}</title>
    <script src="{GSAP}"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: {W}px; height: {H}px; overflow: hidden; background: {M.PAPEL}; }}
      #main {{ position: relative; width: 100%; height: 100%; }}
    </style>
  </head>
  <body>
    <!-- Gerado por producao/pipeline/gerar_reel.py ({modo}). Não edite à mão: mude o reel.json e gere de novo. -->
    <div id="main" data-composition-id="main" data-start="0" data-duration="{total:.3f}" data-width="{W}" data-height="{H}">
{chr(10).join(hosts)}
{audio}
    </div>
    <script>
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""", encoding="utf-8")
    (saida / "hyperframes.json").write_text(json.dumps({
        "$schema": "https://hyperframes.heygen.com/schema/hyperframes.json",
        "paths": {"blocks": "compositions", "components": "compositions/components", "assets": "assets"},
        "media": {"autoProxy": True},
    }, indent=2) + "\n", encoding="utf-8")
    (saida / "meta.json").write_text(json.dumps({"id": f"reel-{cfg['id']}-{modo}", "name": f"Reel {cfg['id']} ({modo})"}, indent=2) + "\n", encoding="utf-8")
    (saida / "timing.json").write_text(json.dumps({
        "modo": modo, "duracao_total_s": round(total, 3),
        "cenas": cenas,
        "palavras": [{k: p[k] for k in ("i", "cena", "fala", "texto", "start", "end")} for p in pal],
    }, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def carregar_modulo_cenas(cfg: dict):
    """Módulo de cenas do reel (chave `cenas_modulo` do reel.json), ou None para as cenas do AGÊNCIA."""
    rel_mod = cfg.get("cenas_modulo")
    if not rel_mod:
        return None
    caminho = (Path(cfg["_pasta"]) / rel_mod).resolve()
    spec = importlib.util.spec_from_file_location(f"cenas_{cfg['id']}", caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def cli(saida: Path, *args: str) -> int:
    return subprocess.run(["node", str(CLI), *args], cwd=saida).returncode


def normalizar_voz(origem: Path, destino: Path) -> None:
    """Voz em −14 LUFS (pico −1,5 dBTP), WAV 48 kHz mono."""
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(origem), "-af",
                    "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "1", str(destino)], check=True)


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("reel_json", type=Path)
    ap.add_argument("--transcricao", type=Path, help="transcript.json do `hyperframes transcribe` (palavras com start/end)")
    ap.add_argument("--voz", type=Path, help="áudio da voz do Caio (WAV/M4A); é normalizado em −14 LUFS")
    ap.add_argument("--saida", type=Path, help="pasta do projeto (padrão: 04-video/animatic ou 04-video/final)")
    ap.add_argument("--check", action="store_true", help="roda `hyperframes check` no fim")
    ap.add_argument("--render", action="store_true", help="renderiza o MP4 no fim")
    ap.add_argument("--frames", default="", help="segundos para PNG de conferência, ex.: 1.2,18,37")
    args = ap.parse_args()

    cfg = json.loads(args.reel_json.read_text(encoding="utf-8"))
    pasta_video = args.reel_json.resolve().parent
    cfg["_pasta"] = str(pasta_video)
    DIGITOS.update(cfg.get("digitos", {}))
    modo = "final" if args.transcricao else "animatic"
    saida = (args.saida or (pasta_video / modo)).resolve()
    pal = palavras_do_roteiro(cfg)
    if args.transcricao:
        casou = alinhar(pal, carregar_transcricao(args.transcricao))
        print(f"alinhamento: {casou}/{len(pal)} palavras iguais ao roteiro; o resto foi interpolado")
    else:
        estimar_tempos(pal, cfg["inicio_fala_s"], cfg["fim_fala_estimado_s"])
    cenas, total = montar_cenas(cfg, pal)

    voz = None
    if args.voz:
        (saida / "assets").mkdir(parents=True, exist_ok=True)
        voz = saida / "assets" / "voz.wav"
        normalizar_voz(args.voz, voz)
    escrever_projeto(cfg, pal, cenas, total, saida, voz, modo)
    print(f"projeto: {saida}  ({total:.2f} s, {len(pal)} palavras)")
    for c in cenas:
        print(f"  {c['id']:<11} {c['start']:6.2f} → {c['end']:6.2f}")

    rc = 0
    if args.check:
        rc = cli(saida, "check")
    if args.render:
        mp4 = saida / f"reel-{cfg['id']}-{modo}.mp4"
        rc = rc or cli(saida, "render", "--output", str(mp4), "--quality", "delivery")
        print(f"render: {mp4}")
    if args.frames:
        rc = rc or cli(saida, "snapshot", "--at", args.frames, "--no-end", "--output", str(saida / "frames"))
    return rc


if __name__ == "__main__":
    sys.exit(main())
