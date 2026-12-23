"""Curiosidades Históricas #12: o ano sem verão, Parte 2 — Frankenstein.
Gera as cenas, as legendas e index.html. Uso: python3 tools/cenas.py [--ig]"""
import json, html, pathlib, re, unicodedata
ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "compositions"
COMMON = open(ROOT / "tools/cenas-common.css").read()
WORDS = json.load(open(ROOT / "assets/audio/words.json"))
AM, VERM = "#FFD400", "#e0463a"
AM, VERM = "#FFD400", "#e0463a"

def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return re.sub(r"[^a-z0-9]", "", "".join(c for c in s if unicodedata.category(c) != "Mn"))
def cue(tok, n=1):
    k = 0
    for w in WORDS:
        if norm(w["text"]).startswith(norm(tok)):
            k += 1
            if k == n: return w["start"]
    raise KeyError(tok)

FIM_NARR = WORDS[-1]["end"]
CENAS = [("gancho", 0), ("chuva", cue("junho") - 0.1), ("byron", cue("presos") - 0.1), ("desafio", cue("entao") - 0.1),
         ("mary", cue("uma", 1) - 0.1), ("frank", cue("nascia") - 0.1), ("vampiro", cue("do", 2) - 0.1), ("monstros", cue("vulcao", 2) - 0.25), ("final", cue("qual") - 0.1)]
T_INSC = round(FIM_NARR + 0.3, 2)
TOT_YT, TOT_IG = round(T_INSC + 4.6, 2), round(FIM_NARR + 2.0, 2)
INI = {n: round(t, 2) for n, t in CENAS}
def dur(n, total):
    i = [c[0] for c in CENAS].index(n)
    return round((CENAS[i + 1][1] if i + 1 < len(CENAS) else total) - INI[n], 2)
def L(n, tok, k=1): return round(cue(tok, k) - INI[n], 2)

from PIL import Image as _I
FRANK = "frank"
def _wh(n): return _I.open(ROOT / f"assets/img/{n}.jpg").size
IMG = {"vesuvio": (*_wh("vesuvio"), "The Eruption of Vesuvius, Pierre-Jacques Volaire (1771), Art Institute of Chicago"),
       "tempestade": (*_wh("tempestade"), "The Storm, Georges Michel (c. 1814–30), Art Institute of Chicago"),
       "byron": (*_wh("byron"), "Lord Byron, litografia de Rembrandt Peale (1825), Art Institute of Chicago"),
       "gargula": (*_wh("gargula"), "Le Stryge, Charles Meryon (1853), Art Institute of Chicago"),
       "mary": (*_wh("mary"), "Mary Shelley, a partir do retrato de Richard Rothwell, Library of Congress"),
       "frank": (*_wh(FRANK), "Frontispício de Frankenstein, edição de 1831, Theodor von Holst (Project Gutenberg)"),
       "vampiro": (*_wh("vampiro"), "Le Vampire, tecido estampado com cenas da peça baseada em Polidori (c. 1820), Art Institute of Chicago")}
def cover(nome, fx=0.5, fy=0.5, extra=1.0):
    w, h, alt = IMG[nome]
    s = max(1080 / w, 1920 / h) * extra; W, H = w * s, h * s
    l = min(0, max(1080 - W, 540 - fx * W)); t = min(0, max(1920 - H, 960 - fy * H))
    arq = FRANK if nome == "frank" else nome
    return f'src="assets/img/{arq}.jpg" alt="{alt}" style="position:absolute;left:{l:.0f}px;top:{t:.0f}px;width:{W:.0f}px;height:{H:.0f}px"'

def write(cid, d, css, body, js):
    P.joinpath(cid + ".html").write_text(f"""<template>
  <style>
{COMMON}{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920">
{body}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      {js}
      window.__timelines["{cid}"] = tl;
    }})();
  </script>
</template>
""")

class C:
    def __init__(s, nome, total):
        s.n, s.d, s.css, s.b, s.j, s.k = nome, dur(nome, total), [], [], [], 2
    def clip(s, id_, a, html_, cls="", style="", fim=None, extra=""):
        a = round(a, 2); f = round(fim if fim is not None else s.d, 2)
        s.b.append(f'    <div id="{id_}" class="{cls} clip" data-start="{a}" data-duration="{round(f - a, 2)}" data-track-index="{s.k}" style="{style}"{extra}>{html_}</div>'); s.k += 1
    def fundo(s, img, fx, fy, z0, z1, x1=0, y1=0, shade=True, filt=""):
        s.b.append(f'    <div id="{s.n[:3]}-w" class="full clip" data-start="0" data-duration="{s.d}" data-track-index="1"><img id="{s.n[:3]}-img" {cover(img, fx, fy)} />{"<div class=\"shade\"></div>" if shade else ""}</div>')
        if filt: s.css.append(f"#{s.n[:3]}-img {{ filter: {filt}; }}")
        s.j.append(f'tl.fromTo("#{s.n[:3]}-img",{{scale:{z0},x:0,y:0,transformOrigin:"{fx*100:.0f}% {fy*100:.0f}%"}},{{scale:{z1},x:{x1},y:{y1},duration:{s.d},ease:"none"}},0);')
    def t(s, c): s.j.append(c)
    def save(s): write(s.n, s.d, "\n".join(s.css), "\n".join(s.b), "\n      ".join(s.j))

def pop(c, sel, t, s0=1.4): c.t(f'tl.fromTo("{sel}",{{opacity:0,scale:{s0}}},{{opacity:1,scale:1,duration:0.24,ease:"power3.out"}},{t});')
def fade(c, sel, t, dy=16): c.t(f'tl.fromTo("{sel}",{{opacity:0,y:{dy}}},{{opacity:1,y:0,duration:0.28,ease:"power3.out"}},{t});')
def out(c, sel, t): c.t(f'tl.to("{sel}",{{opacity:0,duration:0.18}},{t});')
def label(c, id_, a, b, s, top=330, fim=None):
    c.clip(id_, a, f'<i id="{id_}-i"></i><b>{b}</b><span>{s}</span>', cls="lbl", style=f"top:{top}px", fim=fim)
    c.t(f'tl.fromTo("#{id_}-i",{{scaleY:0}},{{scaleY:1,duration:0.3,ease:"power3.out"}},{a});'
        f'tl.fromTo("#{id_} b, #{id_} span",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:0.3,stagger:0.1,ease:"power3.out"}},{a+0.05});')


import random
def chuva_js(p, n, dur, seed=7):
    r = random.Random(seed); el, js = [], []
    for i in range(n):
        x, h, o = r.uniform(-100, 1180), r.uniform(60, 130), r.uniform(.25, .6)
        el.append(f'<i id="{p}{i}" style="position:absolute;left:{x:.0f}px;top:0;width:3px;height:{h:.0f}px;background:linear-gradient(#fff0,#dfe8f0);opacity:{o:.2f};transform:rotate(12deg)"></i>')
        sp = r.uniform(0.45, 0.8); t = -r.uniform(0, sp)
        while t < dur:
            a0 = round(max(t, 0), 2); e = round(t + sp, 2) - 0.01; fr = (a0 - t) / sp
            js.append(f'tl.fromTo("#{p}{i}",{{y:{-150 + 2150*fr:.0f},x:{-45*fr:.0f}}},{{y:2000,x:-45,duration:{e - a0:.2f},ease:"none",immediateRender:{"true" if t < 0 else "false"}}},{a0:.2f});'); t += sp
    return "".join(el), "".join(js)

def gerar(total, yt):
    # ------------------------------------------------ capa (0–0.6, por cima)
    write("capa", 0.6, """    #cp-sh { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.75) 0%, rgba(0,0,0,.2) 45%, rgba(0,0,0,.75) 100%); }
    #cp-selo { position: absolute; left: 170px; top: 250px; width: 740px; height: 84px; border-radius: 42px; background: rgba(10,9,8,.85); border: 3px solid #FFD400; }
    #cp-selo img { position: absolute; left: 10px; top: 7px; width: 64px; height: 64px; }
    #cp-selo span { position: absolute; left: 90px; top: 0; line-height: 78px; font-family: Oswald, sans-serif; font-weight: 600; font-size: 34px; letter-spacing: .1em; color: #fff; }
    #cp-a { top: 400px; font-size: 64px; color: #fff; }
    #cp-b { top: 480px; font-size: 104px; }
    #cp-c { top: 600px; font-size: 64px; color: #fff; }
    #cp-d { top: 1480px; font-size: 44px; }""",
f"""    <div id="cp-w" class="full clip" data-start="0" data-duration="0.6" data-track-index="1" data-layout-allow-occlusion><img id="cp-img" {cover("frank", 0.4, 0.62)} /><div id="cp-sh"></div>
      <div id="cp-selo"><img src="assets/img/moeda.png" alt="" /><span>CURIOSIDADES HISTÓRICAS · #12</span></div>
      <div id="cp-a" class="big">O MONSTRO QUE</div>
      <div id="cp-b" class="big">NASCEU DE UM</div>
      <div id="cp-c" class="big">VULCÃO</div>
      <div id="cp-d" class="sub">O ANO SEM VERÃO · PARTE 2</div></div>""",
    'tl.to("#cp-w",{opacity:0,duration:0.12},0.48);')

    # ------------------------------------------------ 1 gancho
    c = C("gancho", total); c.fundo("frank", 0.4, 0.62, 1.12, 1.0, filt="contrast(1.1)")
    tv = L("gancho", "vulcao")
    c.clip("ga-a", 0.6, "FRANKENSTEIN", cls="big", style="top:330px;font-size:100px;color:#fff")
    c.clip("ga-b", tv - 0.15, "NASCEU DE UM VULCÃO", cls="big", style="top:450px;font-size:58px")
    pop(c, "#ga-a", 0.6); pop(c, "#ga-b", tv - 0.15, 1.5); c.save()

    # ------------------------------------------------ 2 chuva
    c = C("chuva", total); c.fundo("tempestade", 0.45, 0.4, 1.0, 1.12, filt="saturate(.6) brightness(.8)")
    el, js = chuva_js("ch", 70, c.d); c.b.append(f'    <div id="ch-r" class="clip" data-start="0" data-duration="{c.d}" data-track-index="30" style="position:absolute;inset:0">{el}</div>'); c.t(js)
    ta = L("chuva", "ano"); ts = L("chuva", "suica")
    c.clip("ch-a", 0.1, "JUNHO DE 1816", cls="sub", style="top:330px")
    c.clip("ch-b", ta, "O ANO SEM VERÃO", cls="big", style="top:400px;font-size:76px")
    label(c, "ch-l", ts, "SUÍÇA", "CHUVA SEM PARAR", top=1240)
    fade(c, "#ch-a", 0.1); pop(c, "#ch-b", ta); c.save()

    # ------------------------------------------------ 3 byron
    c = C("byron", total); c.fundo("byron", 0.5, 0.42, 1.0, 1.12, filt="sepia(.35) contrast(1.05)")
    tl_ = L("byron", "lago"); tb = L("byron", "lord"); tt = L("byron", "tedio")
    label(c, "by-l", tl_ - 0.5, "LAGO DE GENEBRA", "VILLA DIODATI", top=330)
    c.clip("by-a", tb, "LORD BYRON", cls="big", style="top:1240px;font-size:110px;color:#fff")
    c.clip("by-b", tt, "E MUITO TÉDIO", cls="sub", style="top:1380px")
    pop(c, "#by-a", tb); fade(c, "#by-b", tt); c.save()

    # ------------------------------------------------ 4 desafio
    c = C("desafio", total); c.fundo("gargula", 0.55, 0.45, 1.05, 1.18, filt="brightness(.55) sepia(.3)")
    c.clip("de-v", 0, "", style="position:absolute;inset:0;background:radial-gradient(ellipse 60% 45% at 50% 48%, rgba(255,170,60,.22) 0%, rgba(0,0,0,.55) 100%)")
    c.t('tl.fromTo("#de-v",{opacity:.75},{opacity:1,duration:0.13,ease:"none",yoyo:true,repeat:23},0);')
    td = L("desafio", "desafio"); th = L("desafio", "historia")
    c.clip("de-a", td, "O DESAFIO", cls="big", style="top:330px;font-size:120px")
    c.clip("de-b", th - 0.3, "CADA UM ESCREVE UMA<br>HISTÓRIA DE TERROR", cls="big", style="top:480px;font-size:56px;line-height:1.1;color:#fff")
    pop(c, "#de-a", td, 1.6); fade(c, "#de-b", th - 0.3, 24); c.save()

    # ------------------------------------------------ 5 mary
    c = C("mary", total)
    w, h, alt = IMG["mary"]; W = 480; H = round(h * W / w)
    c.b.append(f'    <div id="ma-w" class="full clip" data-start="0" data-duration="{c.d}" data-track-index="1" style="background:radial-gradient(ellipse 80% 60% at 50% 40%, #1d1a17 0%, #070606 100%)">'
               f'<img id="ma-img" src="assets/img/mary.jpg" alt="{alt}" style="position:absolute;left:{540 - W//2}px;top:300px;width:{W}px;height:{H}px;border:6px solid #c9a85a;box-shadow:0 30px 80px rgba(0,0,0,.8);filter:sepia(.45)" /></div>')
    c.t(f'tl.fromTo("#ma-img",{{scale:1.0,y:20}},{{scale:1.08,y:0,duration:{c.d},ease:"none"}},0);')
    tm = L("mary", "mary"); tp = L("mary", "pesadelo"); tco = L("mary", "corpo")
    c.clip("ma-a", tm, "MARY SHELLEY · 18 ANOS", cls="sub", style=f"top:{300 + H + 30}px;font-size:38px;color:#fff")
    c.clip("ma-f", tp, "", style="position:absolute;inset:0;background:#e8f0ff;opacity:0", fim=tp + 0.6)
    c.t(f'tl.fromTo("#ma-f",{{opacity:0}},{{opacity:.85,duration:0.05}},{tp});tl.to("#ma-f",{{opacity:0,duration:0.08}},{tp+0.07:.2f});tl.to("#ma-f",{{opacity:.7,duration:0.04}},{tp+0.2:.2f});tl.to("#ma-f",{{opacity:0,duration:0.3}},{tp+0.26:.2f});')
    c.clip("ma-p", tp, "UM PESADELO", cls="big", style=f"top:{300 + H + 100}px;font-size:90px;color:{VERM}", fim=tco - 0.05)
    c.clip("ma-c", tco, "UM CORPO FEITO<br>DE PEDAÇOS DE MORTOS", cls="big", style=f"top:{300 + H + 90}px;font-size:50px;line-height:1.05;color:#fff")
    fade(c, "#ma-a", tm); pop(c, "#ma-p", tp, 1.6); fade(c, "#ma-c", tco, 24); c.save()

    # ------------------------------------------------ 6 frankenstein
    c = C("frank", total); c.fundo("frank", 0.6, 0.35, 1.0, 1.12)
    tf = L("frank", "frankenstein", 2); tr = L("frank", "primeiro")
    c.clip("fr-a", tf, "FRANKENSTEIN", cls="big", style="top:330px;font-size:100px;color:#fff")
    c.clip("fr-y", tf + 0.3, "PUBLICADO EM 1818", cls="sub", style="top:460px")
    c.clip("fr-b", tr, "1º ROMANCE DE<br>FICÇÃO CIENTÍFICA", cls="big", style="top:1290px;font-size:66px;line-height:1.08")
    pop(c, "#fr-a", tf); fade(c, "#fr-y", tf + 0.3); pop(c, "#fr-b", tr, 1.4)
    c.clip("fr-f", 0, "", style="position:absolute;inset:0;background:#fff", fim=0.4)
    c.t('tl.fromTo("#fr-f",{opacity:.9},{opacity:0,duration:0.35,ease:"power2.out"},0);'); c.save()

    # ------------------------------------------------ 7 vampiro
    c = C("vampiro", total); c.fundo("vampiro", 0.3, 0.3, 1.25, 1.45, filt="sepia(.5) contrast(1.1) brightness(.8)")
    tv = L("vampiro", "vampiro"); tj = L("vampiro", "john"); tm = L("vampiro", "primeiro", 2)
    c.clip("va-a", tv, "O VAMPIRO", cls="big", style="top:330px;font-size:130px;color:#fff")
    c.clip("va-y", tv + 0.3, "1819", cls="sub", style="top:480px")
    label(c, "va-l", tj, "JOHN POLIDORI", "MÉDICO DE BYRON", top=1230)
    c.clip("va-b", tm, "O 1º VAMPIRO MODERNO", cls="big", style=f"top:1370px;font-size:62px;color:{AM}")
    pop(c, "#va-a", tv); fade(c, "#va-y", tv + 0.3); pop(c, "#va-b", tm); c.save()

    # ------------------------------------------------ 8 1 vulcão = 2 monstros
    c = C("monstros", total)
    w, h, alt = IMG["vesuvio"]; s = 1920 / h; W = w * s
    c.b.append(f'    <div id="mo-w" class="full clip" data-start="0" data-duration="{c.d}" data-track-index="1"><img id="mo-img" src="assets/img/vesuvio.jpg" alt="{alt}" style="position:absolute;left:{-0.12*W:.0f}px;top:0;width:{W:.0f}px;height:1920px;filter:brightness(.6)" /></div>')
    c.t(f'tl.fromTo("#mo-img",{{scale:1.0,transformOrigin:"20% 45%"}},{{scale:1.1,duration:{c.d},ease:"none"}},0);')
    tv = L("monstros", "vulcao", 2); td = L("monstros", "dois")
    c.clip("mo-a", tv - 0.1, "1 VULCÃO", cls="big", style="top:520px;font-size:130px;color:#fff")
    c.clip("mo-b", td - 0.1, "2 MONSTROS", cls="big", style=f"top:680px;font-size:122px;color:{AM}")
    pop(c, "#mo-a", tv - 0.1, 1.5); pop(c, "#mo-b", td - 0.1, 1.7); c.save()

    # ------------------------------------------------ 9 final
    c = C("final", total)
    d = c.d; tc = L("final", "comenta")
    c.b.append(f'    <img id="fi-bg" class="clip" src="assets/img/fundo-final.jpg" alt="" data-start="0" data-duration="{d}" data-track-index="1" style="position:absolute;left:0;top:0;width:1080px;height:1920px" />')
    c.b.append(f'    <div id="fi-sh" class="clip" data-start="0" data-duration="{d}" data-track-index="9" style="position:absolute;inset:0;background:radial-gradient(ellipse 90% 70% at 50% 40%, rgba(0,0,0,.25) 0%, rgba(0,0,0,.65) 100%)"></div>')
    c.t(f'tl.fromTo("#fi-bg",{{scale:1.06}},{{scale:1.14,duration:{d},ease:"none"}},0);')
    c.clip("fi-a", 0.05, "QUAL CATÁSTROFE", cls="big", style="top:400px;font-size:80px")
    c.clip("fi-b", 0.4, "VOCÊ QUER VER AGORA?", cls="big", style="top:505px;font-size:54px;color:#fff")
    c.clip("fi-c", tc, "COMENTA AÍ", cls="sub", style="top:610px;font-size:40px")
    c.b.append(f'    <img id="fi-moeda" class="clip" src="assets/img/moeda.png" alt="Moeda Curiosidades Históricas IA" data-start="{tc}" data-duration="{round(d - tc, 2)}" data-track-index="12" style="position:absolute;left:440px;top:820px;width:200px;height:200px" />')
    c.clip("fi-h", tc, "@curiosidades.historicas.ia", cls="sub", style="top:1040px;font-size:36px;letter-spacing:.06em")
    pop(c, "#fi-a", 0.05, 1.3); fade(c, "#fi-b", 0.4, 24); fade(c, "#fi-c", tc)
    c.t(f'tl.fromTo("#fi-moeda",{{opacity:0,scale:0.5,rotationY:-160}},{{opacity:1,scale:1,rotationY:0,duration:0.7,ease:"power3.out"}},{tc});')
    fade(c, "#fi-h", tc + 0.1); c.save()

    # ------------------------------------------------ legendas
    HIDE = [(0, 0.6), (INI["final"], total)]
    hid = lambda w: any(a <= w["start"] < b for a, b in HIDE)
    groups, cur = [], []
    for i, w in enumerate(WORDS):
        if hid(w):
            if cur: groups.append(cur); cur = []
            continue
        cur.append(w); nx = WORDS[i + 1] if i + 1 < len(WORDS) else None
        if len(cur) >= 3 or re.search(r"[.,!?:;…]$", w["text"]) or nx is None or nx["start"] - w["end"] >= 0.15 or hid(nx):
            groups.append(cur); cur = []
    if cur: groups.append(cur)
    spans, js, prev = [], [], 0.1
    for gi, g in enumerate(groups):
        st = max(prev, g[0]["start"] - 0.05, 0.6); nxs = groups[gi + 1][0]["start"] - 0.05 if gi + 1 < len(groups) else total
        en = min(g[-1]["end"] + 0.3, nxs)
        for a, b in HIDE:
            if st < a < en: en = a
        st, en = round(st, 3), round(en, 3); prev = en
        ws = []
        for wi, w in enumerate(g):
            ws.append(f'<span class="w" id="lg{gi}w{wi}">{html.escape(w["text"].upper())}</span>')
            js.append(f'tl.set("#lg{gi}w{wi}",{{color:"{AM}"}},{max(round(w["start"], 3), st)});')
            if wi + 1 < len(g): js.append(f'tl.set("#lg{gi}w{wi}",{{color:"#ffffff"}},{round(g[wi + 1]["start"], 3)});')
        spans.append(f'    <div id="lg{gi}" class="grp clip" data-start="{st}" data-duration="{round(en - st, 3)}" data-track-index="1">{" ".join(ws)}</div>')
        js.append(f'tl.fromTo("#lg{gi}",{{scale:0.9,opacity:0}},{{scale:1,opacity:1,duration:0.12,ease:"power2.out"}},{st});')
    write("legendas", total, """    #root { background: none; pointer-events: none; }
    .grp { position: absolute; left: 120px; width: 840px; top: 1110px; text-align: center; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 60px; line-height: 1.1; color: #fff; text-shadow: 0 3px 0 rgba(0,0,0,.55), 0 6px 22px rgba(0,0,0,.85); }
    .grp .w { display: inline-block; }""", "\n".join(spans), "\n      ".join(js))

    # ------------------------------------------------ granulação e index
    gr = (ROOT / "compositions/granulacao.html").read_text()
    P.joinpath("granulacao.html").write_text(re.sub(r'data-duration="[\d.]+"', f'data-duration="{total}"', gr))
    hosts = [f'      <div id="s{i:02d}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{INI[n]}" data-duration="{dur(n, total)}" data-track-index="1" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:1"></div>' for i, (n, _) in enumerate(CENAS)]
    if yt:
        hosts.append(f'      <div id="sins" data-composition-id="inscreva" data-composition-src="compositions/inscreva.html" data-start="{T_INSC}" data-duration="4.6" data-track-index="7" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:25"></div>')
    hosts.append('      <div id="scapa" data-composition-id="capa" data-composition-src="compositions/capa.html" data-start="0" data-duration="0.6" data-track-index="8" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:26"></div>')
    return f"""<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1080px; height: 1920px; overflow: hidden; background: #0b0a09; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{total}" data-width="1080" data-height="1920">
{chr(10).join(hosts)}
      <div id="legendas" data-composition-id="legendas" data-composition-src="compositions/legendas.html" data-start="0" data-duration="{total}" data-track-index="2" data-track-kind="captions" data-width="1080" data-height="1920" style="z-index:20"></div>
      <div id="granulacao" data-composition-id="granulacao" data-composition-src="compositions/granulacao.html" data-start="0" data-duration="{total}" data-track-index="3" data-track-kind="graphics" data-width="1080" data-height="1920" style="z-index:30"></div>
      <audio id="narracao" class="clip" src="assets/audio/narracao.mp3" data-start="0" data-duration="{round(FIM_NARR, 2)}" data-track-index="5" data-volume="1"></audio>
      <audio id="musica" class="clip" src="assets/audio/musica.mp3" data-start="0" data-duration="{total}" data-track-index="6" data-volume="0.16" data-fade-in="0.4" data-fade-out="2"></audio>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
"""

import sys
yt = "--ig" not in sys.argv
(ROOT / "index.html").write_text(gerar(TOT_YT if yt else TOT_IG, yt))
print("versão", "YT" if yt else "IG", TOT_YT if yt else TOT_IG, "s · inscreva em", T_INSC)
for n, _ in CENAS: print(f"  {n:9s} {INI[n]:6.2f} +{dur(n, TOT_YT if yt else TOT_IG)}")
