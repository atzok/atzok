"""Colombo Parte 3 (#10): por que a América não se chama Colômbia.
Gera compositions/*.html, compositions/legendas.html, index.html (YouTube) e index_ig.html.
Tempos vêm das palavras de assets/audio/words.json. Uso: python3 tools/cenas.py"""
import json, html, pathlib, re, unicodedata
ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "compositions"
COMMON = open(ROOT / "tools/cenas-common.css").read()
WORDS = json.load(open(ROOT / "assets/audio/words.json"))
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
CENAS = [("gancho", 0), ("morreu", cue("mas") - 0.07), ("vespucio", cue("quem") - 0.07), ("mapa", cue("em", 2) - 0.07),
         ("nome", cue("batizou") - 0.2), ("apagou", cue("depois", 1) - 0.08), ("colombia", cue("colombo", 2) - 0.08), ("final", cue("fim") - 0.1)]
T_INSC = round(FIM_NARR + 0.3, 2)
TOT_YT, TOT_IG = round(T_INSC + 4.6, 2), round(FIM_NARR + 2.0, 2)
INI = {n: round(t, 2) for n, t in CENAS}
def dur(n, total):
    i = [c[0] for c in CENAS].index(n)
    return round((CENAS[i + 1][1] if i + 1 < len(CENAS) else total) - INI[n], 2)
def L(n, tok, k=1): return round(cue(tok, k) - INI[n], 2)

IMG = {"colombo": (1920, 2323, "Retrato de um homem, dito Cristóvão Colombo, Sebastiano del Piombo (1519)"),
       "vespucio": (1200, 1550, "Américo Vespúcio no mapa de Waldseemüller, 1507"),
       "mapa-oeste": (1280, 2735, "Mapa-múndi de Martin Waldseemüller, 1507 (faixa oeste)"),
       "america": (1600, 1556, "O nome AMERICA no mapa de Waldseemüller, 1507")}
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

def gerar(total, yt):
    # ------------------------------------------------ capa (0–0.6, por cima)
    write("capa", 0.6, """    #cp-sh { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.72) 0%, rgba(0,0,0,.25) 45%, rgba(0,0,0,.75) 100%); }
    #cp-selo { position: absolute; left: 170px; top: 250px; width: 740px; height: 84px; border-radius: 42px; background: rgba(10,9,8,.85); border: 3px solid #FFD400; }
    #cp-selo img { position: absolute; left: 10px; top: 7px; width: 64px; height: 64px; }
    #cp-selo span { position: absolute; left: 90px; top: 0; line-height: 78px; font-family: Oswald, sans-serif; font-weight: 600; font-size: 34px; letter-spacing: .1em; color: #fff; }
    #cp-a { top: 390px; font-size: 76px; color: #fff; }
    #cp-b { top: 575px; font-size: 128px; }
    #cp-x { position: absolute; left: 175px; top: 545px; width: 730px; height: 16px; background: #e0463a; transform: rotate(-4deg); box-shadow: 0 4px 16px rgba(0,0,0,.6); }
    #cp-c { top: 480px; font-size: 76px; color: #fff; }
    #cp-d { top: 1480px; font-size: 44px; }""",
f"""    <div id="cp-w" class="full clip" data-start="0" data-duration="0.6" data-track-index="1" data-layout-allow-occlusion><img id="cp-img" {cover("colombo", 0.5, 0.28, 1.05)} /><div id="cp-sh"></div>
      <div id="cp-selo"><img src="assets/img/moeda.png" alt="" /><span>CURIOSIDADES HISTÓRICAS · #10</span></div>
      <div id="cp-a" class="big">POR QUE A AMÉRICA</div>
      <div id="cp-c" class="big">NÃO SE CHAMA</div>
      <div id="cp-b" class="big">COLÔMBIA?</div>
      <div id="cp-d" class="sub">PARTE 3 · FINAL</div></div>""",
    'tl.to("#cp-w",{opacity:0,duration:0.12},0.48);')

    # ------------------------------------------------ 1 gancho
    c = C("gancho", total); c.fundo("colombo", 0.5, 0.3, 1.0, 1.08)
    c.clip("ga-a", 0.6, "A AMÉRICA DEVIA SE CHAMAR", cls="sub", style="top:470px")
    c.clip("ga-b", L("gancho", "colombia"), "COLÔMBIA", cls="big", style="top:540px;font-size:128px")
    fade(c, "#ga-a", 0.6); pop(c, "#ga-b", L("gancho", "colombia"), 1.5); c.save()

    # ------------------------------------------------ 2 morreu
    c = C("morreu", total); c.fundo("colombo", 0.5, 0.25, 1.12, 1.25, filt="grayscale(.5) brightness(.8)")
    label(c, "mo-l", 0.1, "CRISTÓVÃO COLOMBO", "1451 – 1506")
    t15 = L("morreu", "mil"); tj = L("morreu", "jurando"); ta = L("morreu", "asia")
    c.clip("mo-n", t15, "MORREU EM 1506", cls="big", style="top:520px;font-size:110px;color:#fff", fim=tj)
    c.clip("mo-j", tj, "JURANDO QUE ERA A", cls="sub", style="top:480px")
    c.clip("mo-as", ta, "ÁSIA", cls="big", style="top:550px;font-size:190px")
    pop(c, "#mo-n", t15); fade(c, "#mo-j", tj); pop(c, "#mo-as", ta, 1.6); c.save()

    # ------------------------------------------------ 3 vespucio
    c = C("vespucio", total); c.fundo("vespucio", 0.38, 0.22, 1.0, 1.1, x1=-20)
    tm = L("vespucio", "mundo"); tam = L("vespucio", "americo"); tc = L("vespucio", "carta")
    c.clip("ve-m", tm - 0.1, "UM MUNDO NOVO", cls="big", style="top:1250px;font-size:92px", fim=tc)
    label(c, "ve-l", tam, "AMÉRICO VESPÚCIO", "NAVEGADOR DE FLORENÇA", top=1390)
    c.css.append("""    #ve-carta { left: 150px; top: 1250px; width: 780px; height: 200px; background: #efe2c2; border-radius: 6px; box-shadow: 0 20px 50px rgba(0,0,0,.6); transform: rotate(-3deg); }
    #ve-carta b { position: absolute; left: 0; width: 780px; top: 26px; text-align: center; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 84px; color: #2a1d10; }
    #ve-carta span { position: absolute; left: 0; width: 780px; top: 128px; text-align: center; font-family: Oswald, sans-serif; font-weight: 600; font-size: 34px; letter-spacing: .14em; color: #7a2a1a; }""")
    c.clip("ve-carta", tc, '<b>MUNDUS NOVUS</b><span>A CARTA DE 1503 · SUCESSO NA EUROPA</span>', cls="", style="position:absolute")
    pop(c, "#ve-m", tm - 0.1); out(c, "#ve-l", tc - 0.2)
    c.t(f'tl.fromTo("#ve-carta",{{opacity:0,y:120,rotation:8}},{{opacity:1,y:0,rotation:-3,duration:0.45,ease:"back.out(1.6)"}},{tc});')
    c.b[-1] = c.b[-1]  # carta fica até o fim
    c.save()
    # rótulo some antes da carta: encurta seu clipe
    txt = P.joinpath("vespucio.html").read_text()
    txt = re.sub(r'(id="ve-l" class="lbl clip" data-start="[\d.]+" data-duration=")[\d.]+', lambda m: m.group(1) + f"{round(tc - tam, 2)}", txt)
    P.joinpath("vespucio.html").write_text(txt)

    # ------------------------------------------------ 4 mapa
    c = C("mapa", total); c.fundo("mapa-oeste", 0.5, 0.0, 1.0, 1.06, y1=-360, shade=False)
    c.css.append("#map-esc { position:absolute; inset:0; background: linear-gradient(180deg, rgba(8,8,10,.85) 0%, rgba(8,8,10,.2) 35%, rgba(8,8,10,.15) 55%, rgba(8,8,10,.7) 100%); }")
    c.b.append(f'    <div id="map-esc" class="clip" data-start="0" data-duration="{c.d}" data-track-index="9"></div>')
    t07 = L("mapa", "mil"); tcar = L("mapa", "cartografo"); tt = L("mapa", "terra")
    c.clip("map-a", t07, "1507", cls="big", style="top:290px;font-size:160px")
    label(c, "map-l", tcar, "MARTIN WALDSEEMÜLLER", "CARTÓGRAFO ALEMÃO", top=480)
    c.clip("map-t", tt, "A TERRA NOVA ENTRA NO MAPA", cls="sub", style="top:1260px")
    pop(c, "#map-a", t07, 1.5); fade(c, "#map-t", tt); c.save()

    # ------------------------------------------------ 5 nome
    c = C("nome", total); c.fundo("america", 0.5, 0.5, 1.0, 1.25, shade=False)
    c.css.append("""    #no-esc { position:absolute; inset:0; background: radial-gradient(ellipse 60% 22% at 50% 50%, rgba(0,0,0,0) 0%, rgba(8,8,10,.55) 100%); }
    .no-p { position:absolute; left:0; width:1080px; text-align:center; font-family:Montserrat,sans-serif; font-weight:900; line-height:1; color:#fff; text-shadow:0 6px 30px rgba(0,0,0,.85); }
    .no-p em { font-style:normal; color:#FFD400; }""")
    c.b.append(f'    <div id="no-esc" class="clip" data-start="0" data-duration="{c.d}" data-track-index="9"></div>')
    tb = L("nome", "batizou"); tf = L("nome", "feminino"); te = L("nome", "europa"); ts = L("nome", "asia"); tam = L("nome", "america")
    label(c, "no-l", tb, "AMERICUS VESPUCIUS", "O NOME DELE, EM LATIM", top=230)
    c.clip("no-f", tf, "NO FEMININO, COMO", cls="sub", style="top:470px")
    c.clip("no-e", te, "EUROP<em>A</em>", cls="no-p", style="top:540px;font-size:92px")
    c.clip("no-s", ts, "ÁSI<em>A</em>", cls="no-p", style="top:650px;font-size:92px")
    c.clip("no-am", tam, "AMÉRIC<em>A</em>", cls="no-p", style="top:1250px;font-size:130px;color:#FFD400")
    c.b.append(f'    <svg id="no-ring" class="clip" data-start="{tam}" data-duration="{round(c.d - tam, 2)}" data-track-index="20" style="position:absolute;left:0;top:0;width:1080px;height:1920px" viewBox="0 0 1080 1920"><ellipse id="no-el" cx="540" cy="960" rx="330" ry="95" fill="none" stroke="{AM}" stroke-width="9"/></svg>')
    fade(c, "#no-f", tf); pop(c, "#no-e", te); pop(c, "#no-s", ts); pop(c, "#no-am", tam, 1.6)
    c.t(f'tl.fromTo("#no-el",{{strokeDasharray:1500,strokeDashoffset:1500}},{{strokeDashoffset:0,duration:0.5,ease:"power2.inOut"}},{tam});')
    c.save()

    # ------------------------------------------------ 6 apagou
    c = C("apagou", total); c.fundo("america", 0.5, 0.5, 1.25, 1.3, shade=False, filt="sepia(.2)")
    c.css.append("""    #ap-esc { position:absolute; inset:0; background: radial-gradient(ellipse 60% 22% at 50% 50%, rgba(0,0,0,0) 0%, rgba(8,8,10,.6) 100%); }
    #ap-bor { position:absolute; left:290px; top:905px; width:500px; height:110px; background:#e6d6ae; border-radius:10px; transform-origin:0 50%; box-shadow: 0 0 24px 10px #e6d6ae; }""")
    c.b.append(f'    <div id="ap-esc" class="clip" data-start="0" data-duration="{c.d}" data-track-index="9"></div>')
    tap = L("apagou", "apagou"); tt = L("apagou", "tarde"); tp = L("apagou", "pegado")
    c.clip("ap-n", 0.1, "1513", cls="big", style="top:290px;font-size:160px", fim=tt)
    label(c, "ap-l", 0.5, "WALDSEEMÜLLER SE ARREPENDEU", "NO MAPA NOVO, SEM O NOME", top=480, fim=tt)
    c.clip("ap-bor", tap, "", extra=" data-layout-allow-occlusion")
    c.t(f'tl.fromTo("#ap-bor",{{scaleX:0}},{{scaleX:1,duration:0.5,ease:"power2.inOut"}},{tap});tl.to("#ap-bor",{{opacity:0,duration:0.35}},{tt+0.4});')
    c.clip("ap-t", tt, "TARDE DEMAIS", cls="big", style=f"top:300px;font-size:108px;color:{VERM}")
    c.clip("ap-p", tp, "O NOME JÁ TINHA PEGADO", cls="sub", style="top:450px")
    pop(c, "#ap-n", 0.1, 1.5); pop(c, "#ap-t", tt, 1.6); fade(c, "#ap-p", tp)
    c.b.append(f'    <svg id="ap-ring" class="clip" data-start="{round(tt+0.5,2)}" data-duration="{round(c.d - tt - 0.5, 2)}" data-track-index="20" style="position:absolute;left:0;top:0;width:1080px;height:1920px" viewBox="0 0 1080 1920"><ellipse id="ap-el" cx="540" cy="960" rx="330" ry="95" fill="none" stroke="{AM}" stroke-width="9"/></svg>')
    c.t(f'tl.fromTo("#ap-el",{{strokeDasharray:1500,strokeDashoffset:1500}},{{strokeDashoffset:0,duration:0.5,ease:"power2.inOut"}},{tt+0.5});')
    c.save()

    # ------------------------------------------------ 7 colombia
    c = C("colombia", total); c.fundo("colombo", 0.5, 0.3, 1.05, 1.15)
    tco = L("colombia", "colombia"); t3 = L("colombia", "tres")
    label(c, "co-l", 0.4, "E COLOMBO?", "GANHOU UM PAÍS", top=330)
    c.clip("co-c", tco, "COLÔMBIA", cls="big", style="top:520px;font-size:128px")
    c.clip("co-s", t3, "EM 1819 · TRÊS SÉCULOS DEPOIS", cls="sub", style="top:690px")
    pop(c, "#co-c", tco, 1.5); fade(c, "#co-s", t3); c.save()

    # ------------------------------------------------ 8 final
    c = C("final", total)
    d = c.d; tq = L("final", "qual"); tcm = L("final", "comenta")
    c.b.append(f'    <img id="fi-bg" class="clip" src="assets/img/fundo-final.jpg" alt="" data-start="0" data-duration="{d}" data-track-index="1" style="position:absolute;left:0;top:0;width:1080px;height:1920px" />')
    c.b.append(f'    <div id="fi-sh" class="clip" data-start="0" data-duration="{d}" data-track-index="9" style="position:absolute;inset:0;background:radial-gradient(ellipse 90% 70% at 50% 40%, rgba(0,0,0,.25) 0%, rgba(0,0,0,.65) 100%)"></div>')
    c.t(f'tl.fromTo("#fi-bg",{{scale:1.06}},{{scale:1.14,duration:{d},ease:"none"}},0);')
    c.clip("fi-a", 0.05, "FIM DA SÉRIE", cls="big", style="top:330px;font-size:108px")
    c.clip("fi-b", 0.4, "ERATÓSTENES · COLOMBO · AMÉRICA", cls="sub", style="top:480px;font-size:34px")
    c.css.append("""    #fi-bal { position:absolute; left:120px; top:620px; width:840px; height:200px; border-radius:40px; background:#fff; box-shadow:0 18px 50px rgba(0,0,0,.55); }
    #fi-bal::after { content:""; position:absolute; left:120px; bottom:-34px; border-left:0 solid transparent; border-right:44px solid transparent; border-top:36px solid #fff; }
    #fi-bal small { position:absolute; left:50px; top:28px; font-family:Oswald,sans-serif; font-weight:600; font-size:30px; letter-spacing:.14em; color:#8a847a; }
    #fi-bal b { position:absolute; left:50px; top:76px; font-family:Montserrat,sans-serif; font-weight:900; font-size:52px; line-height:1.05; color:#121110; white-space:nowrap; }
    #fi-moeda { position:absolute; left:440px; top:900px; width:200px; height:200px; }
    #fi-h { position:absolute; left:0; width:1080px; top:1500px; text-align:center; font-family:Oswald,sans-serif; font-weight:600; font-size:38px; letter-spacing:.06em; color:#fff; text-shadow:0 2px 12px rgba(0,0,0,.8); }""")
    c.clip("fi-bal", tq, "<small>COMENTA AÍ</small><b>QUAL TEMA NA PRÓXIMA?</b>")
    c.b.append(f'    <img id="fi-moeda" class="clip" src="assets/img/moeda.png" alt="Moeda Curiosidades Históricas IA" data-start="{tcm}" data-duration="{round(d - tcm, 2)}" data-track-index="12" />')
    c.clip("fi-h", tcm, "@curiosidades.historicas.ia")
    pop(c, "#fi-a", 0.05); fade(c, "#fi-b", 0.4)
    c.t(f'tl.fromTo("#fi-bal",{{opacity:0,scale:0.6,y:30}},{{opacity:1,scale:1,y:0,duration:0.4,ease:"back.out(2)"}},{tq});')
    c.t(f'tl.fromTo("#fi-moeda",{{opacity:0,scale:0.5,rotationY:-160}},{{opacity:1,scale:1,rotationY:0,duration:0.7,ease:"power3.out"}},{tcm});')
    fade(c, "#fi-h", tcm + 0.1); c.save()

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
      <audio id="narracao" class="clip" src="assets/audio/narracao.mp3" data-start="0" data-duration="{round(FIM_NARR + 0.05, 2)}" data-track-index="5" data-volume="1"></audio>
      <audio id="musica" class="clip" src="assets/audio/investigations.mp3" data-start="0" data-duration="{total}" data-track-index="6" data-volume="0.16" data-fade-in="0.4" data-fade-out="2"></audio>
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
