"""Curiosidades Históricas #11: o ano sem verão (1816), Parte 1.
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
CENAS = [("gancho", 0), ("culpado", cue("culpado") - 0.3), ("tambora", cue("um", 1) - 0.1), ("erupcao", cue("explodiu") - 0.05),
         ("cinza", cue("ele") - 0.1), ("fome", cue("na", 2) - 0.08), ("ano", cue("mil", 3) - 0.08), ("final", cue("parte") - 0.1)]
T_INSC = round(FIM_NARR + 0.3, 2)
TOT_YT, TOT_IG = round(T_INSC + 4.6, 2), round(FIM_NARR + 2.0, 2)
INI = {n: round(t, 2) for n, t in CENAS}
def dur(n, total):
    i = [c[0] for c in CENAS].index(n)
    return round((CENAS[i + 1][1] if i + 1 < len(CENAS) else total) - INI[n], 2)
def L(n, tok, k=1): return round(cue(tok, k) - INI[n], 2)

IMG = {"neve": (1686, 2124, "Snow Field, Morning, Roxbury, John La Farge (1864), Art Institute of Chicago"),
       "tambora": (1920, 1276, "A cratera do vulcão Tambora vista da Estação Espacial Internacional (NASA)"),
       "vesuvio": (1686, 776, "The Eruption of Vesuvius, Pierre-Jacques Volaire (1771), Art Institute of Chicago"),
       "medas": (1686, 1089, "Stacks of Wheat (Sunset, Snow Effect), Claude Monet (1890–91), Art Institute of Chicago"),
       "nevoa": (1686, 1102, "Mist Rising at Sunset in the Catskills, Sanford Robinson Gifford (c. 1861), Art Institute of Chicago")}
def cover(nome, fx=0.5, fy=0.5, extra=1.0):
    w, h, alt = IMG[nome]
    s = max(1080 / w, 1920 / h) * extra; W, H = w * s, h * s
    l = min(0, max(1080 - W, 540 - fx * W)); t = min(0, max(1920 - H, 960 - fy * H))
    return f'src="assets/img/{nome}.jpg" alt="{alt}" style="position:absolute;left:{l:.0f}px;top:{t:.0f}px;width:{W:.0f}px;height:{H:.0f}px"'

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
def neve_js(p, n, dur, seed=4, y0=-60, y1=1980):
    r = random.Random(seed); el, js = [], []
    for i in range(n):
        x, s, o = r.uniform(0, 1080), r.uniform(4, 11), r.uniform(.5, .95)
        el.append(f'<i id="{p}{i}" style="position:absolute;left:{x:.0f}px;top:0;width:{s:.1f}px;height:{s:.1f}px;border-radius:50%;background:#fff;opacity:{o:.2f}"></i>')
        sp = r.uniform(2.2, 5.0); st = -r.uniform(0, sp)
        js.append(f'tl.fromTo("#{p}{i}",{{y:{y0+(y1-y0)*(-st/sp):.0f},x:0}},{{y:{y1},x:{r.uniform(-60,60):.0f},duration:{sp*(1+st/sp):.2f},ease:"none"}},0);')
        t = sp * (1 + st / sp)
        while t < dur:
            js.append(f'tl.fromTo("#{p}{i}",{{y:{y0},x:0}},{{y:{y1},x:{r.uniform(-60,60):.0f},duration:{sp:.2f},ease:"none",immediateRender:false}},{t:.2f});'); t += sp
    return "".join(el), "".join(js)

MW, MH, MT = 1080, 633, 640  # mapa: largura, altura, topo na tela
PT = {"tambora": (894, 444), "eua": (322, 274), "europa": (564, 259)}
def mp(k): x, y = PT[k]; return x, y + MT

def gerar(total, yt):
    # ------------------------------------------------ capa (0–0.6, por cima)
    write("capa", 0.6, """    #cp-sh { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.7) 0%, rgba(0,0,0,.15) 45%, rgba(0,0,0,.7) 100%); }
    #cp-selo { position: absolute; left: 170px; top: 250px; width: 740px; height: 84px; border-radius: 42px; background: rgba(10,9,8,.85); border: 3px solid #FFD400; }
    #cp-selo img { position: absolute; left: 10px; top: 7px; width: 64px; height: 64px; }
    #cp-selo span { position: absolute; left: 90px; top: 0; line-height: 78px; font-family: Oswald, sans-serif; font-weight: 600; font-size: 34px; letter-spacing: .1em; color: #fff; }
    #cp-a { top: 390px; font-size: 230px; color: #fff; }
    #cp-b { top: 620px; font-size: 92px; }
    #cp-c { top: 730px; font-size: 52px; color: #fff; }
    #cp-d { top: 1480px; font-size: 44px; }""",
f"""    <div id="cp-w" class="full clip" data-start="0" data-duration="0.6" data-track-index="1" data-layout-allow-occlusion><img id="cp-img" {cover("neve", 0.5, 0.5)} /><div id="cp-sh"></div>
      <div id="cp-selo"><img src="assets/img/moeda.png" alt="" /><span>CURIOSIDADES HISTÓRICAS · #11</span></div>
      <div id="cp-a" class="big">1816</div>
      <div id="cp-b" class="big">O ANO SEM VERÃO</div>
      <div id="cp-c" class="big">NEVOU EM JUNHO</div>
      <div id="cp-d" class="sub">PARTE 1</div></div>""",
    'tl.to("#cp-w",{opacity:0,duration:0.12},0.48);')

    # ------------------------------------------------ 1 gancho: neve em junho
    c = C("gancho", total); c.fundo("neve", 0.5, 0.5, 1.0, 1.1, y1=-30)
    el, js = neve_js("gn", 70, c.d); c.b.append(f'    <div id="ga-neve" class="clip" data-start="0" data-duration="{c.d}" data-track-index="30" style="position:absolute;inset:0">{el}</div>'); c.t(js)
    tj = 0.6; tn = L("gancho", "nevou"); tv = L("gancho", "pleno")
    c.clip("ga-j", tj, "JUNHO DE 1816", cls="sub", style="top:420px;font-size:52px")
    c.clip("ga-n", tn, "NEVOU NOS EUA", cls="big", style="top:500px;font-size:110px;color:#fff")
    c.clip("ga-v", tv, "EM PLENO VERÃO", cls="big", style="top:630px;font-size:96px")
    fade(c, "#ga-j", tj); pop(c, "#ga-n", tn); pop(c, "#ga-v", tv, 1.5); c.save()

    # ------------------------------------------------ 2 culpado: mapa, EUA → outro lado do mundo
    def mapa_base(c, extra_svg="", haze=False):
        c.b.append(f'    <div id="{c.n[:3]}-m" class="full clip" data-start="0" data-duration="{c.d}" data-track-index="1" style="background:radial-gradient(ellipse 90% 60% at 50% 50%, #141a22 0%, #07090c 100%)">'
                   f'<img src="assets/img/mundo.svg" alt="Mapa-múndi" style="position:absolute;left:0;top:{MT}px;width:{MW}px;height:{MH}px" />'
                   f'<svg viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px;overflow:visible">{extra_svg}</svg></div>')
    def pin(id_, k, cor=AM):
        x, y = mp(k); return f'<g id="{id_}"><circle cx="{x}" cy="{y}" r="22" fill="none" stroke="{cor}" stroke-width="5"/><circle cx="{x}" cy="{y}" r="10" fill="{cor}"/></g>'
    def pin_js(c, id_, k, t):
        x, y = mp(k); c.t(f'tl.fromTo("#{id_}",{{scale:0,svgOrigin:"{x} {y}"}},{{scale:1,duration:0.3,ease:"back.out(2.5)"}},{t});')
    c = C("culpado", total)
    (ex, ey), (tx, ty) = mp("eua"), mp("tambora")
    arco = f"M {ex} {ey} Q {(ex+tx)/2} {min(ey,ty)-260} {tx} {ty}"
    mapa_base(c, pin("cu-e", "eua", "#9cc7e6") + f'<path id="cu-arc" d="{arco}" fill="none" stroke="{AM}" stroke-width="6" stroke-dasharray="14 12" stroke-linecap="round"/>' + pin("cu-t", "tambora", VERM))
    tcu = L("culpado", "culpado"); tou = L("culpado", "outro")
    c.clip("cu-a", tcu, "O CULPADO", cls="big", style="top:330px;font-size:104px;color:#fff")
    c.clip("cu-b", tou, "DO OUTRO LADO DO MUNDO", cls="sub", style="top:470px")
    c.clip("cu-le", 0.2, "EUA", cls="sub", style=f"left:{ex-200}px;width:400px;top:{ey+40}px;color:#9cc7e6")
    pin_js(c, "cu-e", "eua", 0.1); fade(c, "#cu-le", 0.2); pop(c, "#cu-a", tcu); fade(c, "#cu-b", tou)
    c.t(f'tl.fromTo("#cu-arc",{{strokeDashoffset:0,opacity:0}},{{opacity:1,duration:0.2}},{tou});tl.fromTo("#cu-arc",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:0.8,ease:"power2.inOut"}},{tou});')
    pin_js(c, "cu-t", "tambora", tou + 0.75)
    c.t(f'tl.fromTo("#cu-arc",{{strokeDashoffset:0}},{{strokeDashoffset:-260,duration:{c.d},ease:"none"}},0);')
    c.save()

    # ------------------------------------------------ 3 tambora (cratera vista do espaço)
    c = C("tambora", total); c.fundo("tambora", 0.52, 0.5, 1.05, 1.25)
    tin = L("tambora", "indonesia"); tv = L("tambora", "vulcao")
    c.clip("ta-a", 0.15, "UM ANO ANTES · 1815", cls="sub", style="top:330px")
    label(c, "ta-l", tin, "INDONÉSIA", "ILHA DE SUMBAWA", top=420)
    c.clip("ta-v", tv, "TAMBORA", cls="big", style="top:1260px;font-size:150px")
    c.clip("ta-s", tv + 0.3, "A CRATERA HOJE, VISTA DO ESPAÇO", cls="sub", style="top:1420px;font-size:30px")
    fade(c, "#ta-a", 0.15); pop(c, "#ta-v", tv, 1.5); fade(c, "#ta-s", tv + 0.3); c.save()

    # ------------------------------------------------ 4 erupção
    c = C("erupcao", total)
    w, h, alt = IMG["vesuvio"]; s = 1500 / h; W = w * s
    c.b.append(f'    <div id="er-w" class="full clip" data-start="0" data-duration="{c.d}" data-track-index="1"><img id="er-img" src="assets/img/vesuvio.jpg" alt="{alt}" style="position:absolute;left:{-0.17*W:.0f}px;top:120px;width:{W:.0f}px;height:1500px" />'
               '<div style="position:absolute;inset:0;background:linear-gradient(180deg, #0b0a09 0%, rgba(11,10,9,0) 14%, rgba(11,10,9,0) 62%, #0b0a09 86%)"></div></div>')
    c.t(f'tl.fromTo("#er-img",{{scale:1.15,transformOrigin:"22% 45%"}},{{scale:1.0,duration:{c.d},ease:"power1.out"}},0);')
    c.t('tl.fromTo("#er-img",{x:-14,y:8},{x:14,y:-8,duration:0.05,ease:"none",yoyo:true,repeat:11},0);')
    c.clip("er-flash", 0, "", style="position:absolute;inset:0;background:#fff4d6", fim=0.5)
    c.t('tl.fromTo("#er-flash",{opacity:1},{opacity:0,duration:0.45,ease:"power2.out"},0);')
    tm = L("erupcao", "maior"); te = L("erupcao", "estrondo"); tq = L("erupcao", "dois")
    c.clip("er-a", tm, "A MAIOR ERUPÇÃO", cls="big", style="top:300px;font-size:100px;color:#fff", fim=te - 0.1)
    c.clip("er-b", tm + 0.5, "DA HISTÓRIA REGISTRADA", cls="sub", style="top:420px", fim=te - 0.1)
    c.clip("er-c", te, "O ESTRONDO FOI OUVIDO A", cls="sub", style="top:300px")
    c.clip("er-d", tq, "+2.000 KM", cls="big", style="top:370px;font-size:170px")
    pop(c, "#er-a", tm); fade(c, "#er-b", tm + 0.5); fade(c, "#er-c", te); pop(c, "#er-d", tq, 1.6)
    c.b.append(f'    <svg id="er-ondas" class="clip" data-start="{te}" data-duration="{round(c.d-te,2)}" data-track-index="20" viewBox="0 0 1080 1920" style="position:absolute;inset:0;width:1080px;height:1920px">' + "".join(f'<circle id="er-o{i}" cx="400" cy="800" r="60" fill="none" stroke="#ffd9a0" stroke-width="6"/>' for i in range(3)) + '</svg>')
    for i in range(3): c.t(f'tl.fromTo("#er-o{i}",{{scale:0.3,opacity:0.9,svgOrigin:"400 800"}},{{scale:12,opacity:0,duration:1.6,ease:"power2.out"}},{te + i*0.45:.2f});')
    c.save()

    # ------------------------------------------------ 5 cinza no mundo
    c = C("cinza", total)
    x, y = mp("tambora")
    haze = (f'<defs><radialGradient id="ci-g"><stop offset="0" stop-color="#9a9184" stop-opacity=".95"/><stop offset=".6" stop-color="#7a746a" stop-opacity=".75"/><stop offset="1" stop-color="#6b665e" stop-opacity="0"/></radialGradient></defs>'
            f'<ellipse id="ci-h" cx="{x}" cy="{y}" rx="200" ry="70" fill="url(#ci-g)"/>' + pin("ci-t", "tambora", VERM))
    sol = f'<circle id="ci-sol" cx="540" cy="420" r="110" fill="#FFD400"/><circle id="ci-sol2" cx="540" cy="420" r="170" fill="#FFD400" opacity=".18"/>'
    mapa_base(c, sol + haze)
    tc = L("cinza", "cinza"); ts = L("cinza", "sol"); tf = L("cinza", "enfraqueceu")
    c.clip("ci-a", tc, "CINZA + ENXOFRE", cls="big", style="top:1260px;font-size:88px")
    c.clip("ci-b", tf, "SOL MAIS FRACO NO MUNDO TODO", cls="sub", style="top:610px;color:#fff;font-size:34px")
    c.t(f'tl.fromTo("#ci-h",{{attr:{{rx:40,ry:16,cx:{x},cy:{y}}}}},{{attr:{{rx:900,ry:360,cx:540,cy:{y-120}}},duration:{round(c.d-0.3,2)},ease:"power1.inOut"}},0.2);')
    c.t(f'tl.to("#ci-sol",{{fill:"#8c7a3c",opacity:0.55,duration:1.2}},{ts});tl.to("#ci-sol2",{{opacity:0,duration:1.0}},{ts});')
    pop(c, "#ci-a", tc); fade(c, "#ci-b", tf); c.save()

    # ------------------------------------------------ 6 fome na Europa
    c = C("fome", total); c.fundo("medas", 0.55, 0.5, 1.0, 1.1, filt="saturate(.75)")
    el, js = neve_js("fn", 40, c.d, seed=9); c.b.append(f'    <div id="fo-neve" class="clip" data-start="0" data-duration="{c.d}" data-track-index="30" style="position:absolute;inset:0">{el}</div>'); c.t(js)
    tco = L("fome", "colheitas"); tp = L("fome", "pao"); tfo = L("fome", "fome")
    label(c, "fo-l", 0.15, "EUROPA, 1816", "GEADA, CHUVA E NEVE FORA DE HORA", top=330)
    c.clip("fo-a", tco, "COLHEITAS PERDIDAS", cls="big", style="top:520px;font-size:70px;color:#fff")
    c.clip("fo-b", tp, "SEM PÃO", cls="big", style="top:610px;font-size:70px;color:#fff")
    c.clip("fo-c", tfo, "FOME", cls="big", style=f"top:1260px;font-size:190px;color:{VERM}")
    pop(c, "#fo-a", tco); pop(c, "#fo-b", tp); pop(c, "#fo-c", tfo, 1.7); c.save()

    # ------------------------------------------------ 7 o ano sem verão
    c = C("ano", total); c.fundo("nevoa", 0.35, 0.45, 1.0, 1.08, filt="grayscale(.35) brightness(.85)")
    el, js = neve_js("an", 50, c.d, seed=13); c.b.append(f'    <div id="an-neve" class="clip" data-start="0" data-duration="{c.d}" data-track-index="30" style="position:absolute;inset:0">{el}</div>'); c.t(js)
    ta = L("ano", "ano")
    c.clip("an-a", 0.1, "1816", cls="big", style="top:330px;font-size:260px;color:#fff")
    c.clip("an-b", ta, "O ANO SEM VERÃO", cls="big", style="top:620px;font-size:82px")
    pop(c, "#an-a", 0.1, 1.3); pop(c, "#an-b", ta, 1.5); c.save()

    # ------------------------------------------------ 8 final
    c = C("final", total)
    d = c.d; tm = L("final", "monstro"); tsg = L("final", "segue")
    c.b.append(f'    <img id="fi-bg" class="clip" src="assets/img/fundo-final.jpg" alt="" data-start="0" data-duration="{d}" data-track-index="1" style="position:absolute;left:0;top:0;width:1080px;height:1920px" />')
    c.b.append(f'    <div id="fi-sh" class="clip" data-start="0" data-duration="{d}" data-track-index="9" style="position:absolute;inset:0;background:radial-gradient(ellipse 90% 70% at 50% 40%, rgba(0,0,0,.25) 0%, rgba(0,0,0,.65) 100%)"></div>')
    c.t(f'tl.fromTo("#fi-bg",{{scale:1.06}},{{scale:1.14,duration:{d},ease:"none"}},0);')
    c.clip("fi-a", 0.05, "PARTE 2", cls="big", style="top:400px;font-size:150px")
    c.clip("fi-b", tm - 0.4, "AMANHÃ: O MONSTRO FAMOSO<br>QUE NASCEU DESSE FRIO", cls="big", style="top:590px;font-size:44px;line-height:1.1;color:#fff")
    c.b.append(f'    <img id="fi-moeda" class="clip" src="assets/img/moeda.png" alt="Moeda Curiosidades Históricas IA" data-start="{tsg}" data-duration="{round(d - tsg, 2)}" data-track-index="12" style="position:absolute;left:440px;top:820px;width:200px;height:200px" />')
    c.clip("fi-h", tsg, "@curiosidades.historicas.ia", cls="sub", style="top:1040px;font-size:36px;letter-spacing:.06em")
    pop(c, "#fi-a", 0.05, 1.3); fade(c, "#fi-b", tm - 0.4, 24)
    c.t(f'tl.fromTo("#fi-moeda",{{opacity:0,scale:0.5,rotationY:-160}},{{opacity:1,scale:1,rotationY:0,duration:0.7,ease:"power3.out"}},{tsg});')
    fade(c, "#fi-h", tsg + 0.1); c.save()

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
