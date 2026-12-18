import pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "compositions"
COMMON = open(ROOT / "tools/cenas-common.css").read()

def reel(pfx):
    digits = "".join(f"<span>{d}</span>" for d in range(10))
    return "".join(f'<span class="reel"><span class="strip" id="{pfx}{i}">{digits}</span></span>' for i in range(4))

def reel_js(pfx, frm, to, at, settle):
    v = pfx.replace('-', '_')
    return (f'const f_{v}={frm}, t_{v}={to};\n'
            f'      f_{v}.forEach((f,i)=>tl.fromTo("#{pfx}"+i,{{y:-150*f}},{{y:-150*t_{v}[i],duration:0.8+i*0.12,ease:"power3.out"}},{at}));\n'
            f'      tl.set(".strip[id^={pfx}] span", {{visibility:"hidden"}}, {settle});\n'
            f'      t_{v}.forEach((t,i)=>tl.set("#{pfx}"+i+" > span:nth-child("+(t+1)+")",{{visibility:"visible"}},{settle}));')

def label(id_, start, dur, b, s, top=None, track=9):
    st = f' style="top:{top}px"' if top else ""
    return f'<div id="{id_}" class="lbl clip" data-start="{start}" data-duration="{dur}" data-track-index="{track}"{st}><i id="{id_}-i"></i><b>{b}</b><span>{s}</span></div>'

def label_js(id_, at):
    return (f'tl.fromTo("#{id_}-i",{{scaleY:0}},{{scaleY:1,duration:0.3,ease:"power3.out"}},{at});\n'
            f'      tl.fromTo("#{id_} b, #{id_} span",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:0.3,stagger:0.1,ease:"power3.out"}},{at+0.05});')


# ---- retiming: os números deste arquivo foram escritos para tools/words_ref.json;
# write() converte para os tempos de assets/audio/words.json (interpolação por palavra).
import json, re as _re, bisect
_OLD = [w["start"] for w in json.load(open(ROOT / "tools/words_ref.json"))]
_NEW = [w["start"] for w in json.load(open(ROOT / "assets/audio/words.json"))]
assert len(_OLD) == len(_NEW)
def W(t):
    if t <= _OLD[0]: return t
    if t >= _OLD[-1]: return _NEW[-1] + (t - _OLD[-1])
    i = bisect.bisect_right(_OLD, t) - 1
    a, b = _OLD[i], _OLD[i+1]
    return _NEW[i] + (t - a) * (_NEW[i+1] - _NEW[i]) / (b - a)
CENA0 = {"gancho": 0, "mapa": 5.33, "poco": 10.26, "vara": 14.29, "conta": 21.75}
def _retime(cid, html):
    if cid not in CENA0: return html
    S = CENA0[cid]; m = lambda t: round(W(S + t) - W(S), 3)
    html = _re.sub(r'data-start="([\d.]+)" data-duration="([\d.]+)"',
        lambda g: f'data-start="{m(float(g.group(1)))}" data-duration="{round(m(float(g.group(1))+float(g.group(2))) - m(float(g.group(1))),3)}"', html)
    html = _re.sub(r'(\}\s*,\s*)([\d.]+)(\s*\)+;)', lambda g: f'{g.group(1)}{m(float(g.group(2)))}{g.group(3)}', html)
    return html

def write(cid, css, body, js):
    P.joinpath(cid + ".html").write_text(_retime(cid, f"""<template>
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
"""))


import math, random
R = random.Random(1908)

def floresta(y, h, n, cor="#07080a", seed=1):
    r = random.Random(seed); pts = []
    x = -20
    while x < 1100:
        w = r.uniform(26, 46); th = r.uniform(h*0.5, h)
        pts.append(f"M{x:.0f} {y} L{x+w/2:.0f} {y-th:.0f} L{x+w:.0f} {y} Z"); x += w*0.6
    return f'<path d="{" ".join(pts)}" fill="{cor}"/><rect x="0" y="{y-1}" width="1080" height="{1920-y+1}" fill="{cor}"/>'

def estrelas(n, ymax, seed=3):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(0,1080):.0f}" cy="{r.uniform(0,ymax):.0f}" r="{r.uniform(0.8,2.4):.1f}" fill="#fff" opacity="{r.uniform(.3,.9):.2f}"/>' for _ in range(n))


STROZZI = 'src="assets/img/strozzi.jpg" alt="Eratóstenes ensinando em Alexandria, Bernardo Strozzi"'

# ---------------------------------------------------------------- capa (0–0.6, sobreposta)
write("capa", """    #cp-img { left: -60px; top: 0; width: 2400px; height: 1920px; }
    #cp-sh { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.6) 0%, rgba(0,0,0,.25) 50%, rgba(0,0,0,.7) 100%); }
    #cp-selo { position: absolute; left: 190px; top: 290px; width: 700px; height: 84px; border-radius: 42px; background: rgba(10,9,8,.85); border: 3px solid #FFD400; }
    #cp-selo img { position: absolute; left: 10px; top: 7px; width: 64px; height: 64px; }
    #cp-selo span { position: absolute; left: 90px; top: 0; line-height: 78px; font-family: Oswald, sans-serif; font-weight: 600; font-size: 34px; letter-spacing: .1em; color: #fff; }
    #cp-a { top: 440px; font-size: 94px; color: #fff; }
    #cp-b { top: 550px; font-size: 94px; }
    #cp-c { top: 680px; font-size: 44px; }""",
f"""    <div id="cp-w" class="full clip" data-start="0" data-duration="0.6" data-track-index="1"><img id="cp-img" class="cover" {STROZZI} /><div id="cp-sh"></div>
      <div id="cp-selo"><img src="assets/img/moeda.png" alt="" /><span>CURIOSIDADES HISTÓRICAS · #08</span></div>
      <div id="cp-a" class="big">MEDIU A TERRA</div>
      <div id="cp-b" class="big">COM UMA SOMBRA</div>
      <div id="cp-c" class="sub">HÁ 2.200 ANOS</div></div>""",
"""tl.fromTo("#cp-img",{scale:1.0},{scale:1.02,duration:0.6,ease:"none"},0);
      tl.to("#cp-w",{opacity:0,duration:0.12},0.48);""")

# ---------------------------------------------------------------- 1 gancho (0–5.33)
write("gancho", """    #ga-img { left: -60px; top: 0; width: 2400px; height: 1920px; }
    #ga-ha { top: 470px; font-size: 44px; }
    #ga-n { top: 530px; font-size: 170px; }
    #ga-m { top: 500px; font-size: 100px; color: #fff; }
    #ga-s { top: 620px; font-size: 100px; }""",
f"""    <div id="ga-w" class="full clip" data-start="0" data-duration="5.33" data-track-index="1"><img id="ga-img" class="cover" {STROZZI} /><div class="shade"></div></div>
    <div id="ga-ha" class="sub clip" data-start="0.25" data-duration="2.2" data-track-index="2">HÁ</div>
    <div id="ga-n" class="big clip" data-start="0.3" data-duration="2.15" data-track-index="3">2.200 ANOS</div>
    <div id="ga-m" class="big clip" data-start="2.6" data-duration="2.73" data-track-index="4">MEDIU A TERRA</div>
    <div id="ga-s" class="big clip" data-start="4.0" data-duration="1.33" data-track-index="5">COM UMA SOMBRA</div>""",
"""tl.fromTo("#ga-img",{scale:1.0,x:0},{scale:1.1,x:-50,duration:5.33,ease:"none"},0);
      tl.fromTo("#ga-ha",{opacity:0},{opacity:1,duration:0.2},0.25);
      tl.fromTo("#ga-n",{opacity:0,scale:1.4},{opacity:1,scale:1,duration:0.25,ease:"power3.out"},0.31);
      tl.to("#ga-ha, #ga-n",{opacity:0,duration:0.15},2.3);
      tl.fromTo("#ga-m",{opacity:0,y:20},{opacity:1,y:0,duration:0.25,ease:"power3.out"},2.65);
      tl.fromTo("#ga-s",{opacity:0,scale:1.4},{opacity:1,scale:1,duration:0.22,ease:"power3.out"},4.05);""")

# ---------------------------------------------------------------- 2 mapa (5.33–10.26)
write("mapa", """    #ma-img { left: -660px; top: 0; width: 2401px; height: 1920px; }
    #ma-esc { position: absolute; inset: 0; background: rgba(8,8,10,.62); }
    #ma-svg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    .ma-t { position: absolute; font-family: Oswald, sans-serif; font-weight: 600; font-size: 40px; letter-spacing: .1em; color: #fff; text-shadow: 0 2px 10px rgba(0,0,0,.9); }
    .ma-t small { display: block; font-size: 28px; color: rgba(255,255,255,.8); letter-spacing: .12em; }
    #ma-al { left: 560px; top: 488px; }
    #ma-si { left: 640px; top: 965px; color: #FFD400; }""",
f"""    <div id="ma-w" class="full clip" data-start="0" data-duration="4.93" data-track-index="1"><img id="ma-img" class="cover" src="assets/img/pharos.jpg" alt="Alexandria e o farol, gravura de Philips Galle, 1572" /><div id="ma-esc"></div>
      <svg id="ma-svg" viewBox="0 0 1080 1920">
        <path id="ma-nilo" d="M 600 1000 C 560 900, 640 820, 590 720 S 520 600, 520 500" fill="none" stroke="#5fa8d3" stroke-width="10" stroke-linecap="round"/>
        <circle id="ma-pa" cx="520" cy="500" r="20" fill="#fff"/><circle id="ma-ps" cx="600" cy="1000" r="22" fill="#FFD400"/></svg></div>
    {label("ma-lbl", 0.1, 4.83, "ERATÓSTENES", "BIBLIOTECA DE ALEXANDRIA · ~240 a.C.")}
    <div id="ma-al" class="ma-t clip" data-start="1.0" data-duration="3.93" data-track-index="2">ALEXANDRIA</div>
    <div id="ma-si" class="ma-t clip" data-start="3.35" data-duration="1.58" data-track-index="3">SIENA<small>HOJE, ASSUÃ</small></div>""",
f"""tl.fromTo("#ma-img",{{scale:1.0}},{{scale:1.08,duration:4.93,ease:"none"}},0);
      {label_js("ma-lbl",0.12)}
      tl.fromTo("#ma-pa",{{scale:0,svgOrigin:"520 500"}},{{scale:1,duration:0.3,ease:"back.out(2)"}},1.07);
      tl.fromTo("#ma-al",{{opacity:0,x:-12}},{{opacity:1,x:0,duration:0.25}},1.1);
      tl.fromTo("#ma-nilo",{{strokeDasharray:700,strokeDashoffset:700}},{{strokeDashoffset:0,duration:1.6,ease:"power2.inOut"}},1.6);
      tl.fromTo("#ma-ps",{{scale:0,svgOrigin:"600 1000"}},{{scale:1,duration:0.3,ease:"back.out(2)"}},3.4);
      tl.fromTo("#ma-si",{{opacity:0,x:-12}},{{opacity:1,x:0,duration:0.25}},3.42);""")

# ---------------------------------------------------------------- 3 poco (10.26–14.29)
raios_v = "".join(f'<line class="po-r" x1="{x}" y1="360" x2="{x}" y2="1440" stroke="#ffe08a" stroke-width="6" opacity=".7"/>' for x in (470, 505, 540, 575, 610))
write("poco", """    #po-svg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    #po-a { top: 440px; color: #FFD400; }
    #po-b { top: 500px; font-size: 100px; color: #fff; }""",
f"""    <div id="po-w" class="full clip" data-start="0" data-duration="4.03" data-track-index="1">
      <svg id="po-svg" viewBox="0 0 1080 1920"><defs>
        <linearGradient id="po-ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a6fa8"/><stop offset="1" stop-color="#e9c98f"/></linearGradient>
        <linearGradient id="po-terra" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a6a43"/><stop offset="1" stop-color="#3b2b1a"/></linearGradient></defs>
        <rect width="1080" height="900" fill="url(#po-ceu)"/>
        <circle id="po-sol" cx="540" cy="250" r="80" fill="#fff3c4"/><circle cx="540" cy="250" r="130" fill="#fff3c4" opacity=".25"/>
        <rect x="0" y="900" width="1080" height="1020" fill="url(#po-terra)"/>
        <rect x="430" y="900" width="220" height="580" fill="#1a130c"/>
        <rect x="410" y="880" width="40" height="40" fill="#b8a07a"/><rect x="630" y="880" width="40" height="40" fill="#b8a07a"/>
        <rect id="po-agua" x="430" y="1420" width="220" height="60" fill="#2d4f6b"/>
        {raios_v}
      </svg></div>
    <div id="po-a" class="sub clip" data-start="0.15" data-duration="3.88" data-track-index="2">SOLSTÍCIO · MEIO-DIA</div>
    <div id="po-b" class="big clip" data-start="3.05" data-duration="0.98" data-track-index="3">NENHUMA SOMBRA</div>""",
"""tl.fromTo("#po-svg",{scale:1.06},{scale:1.0,duration:4.03,ease:"none"},0);
      tl.fromTo("#po-a",{opacity:0},{opacity:1,duration:0.25},0.15);
      tl.fromTo(".po-r",{scaleY:0,transformOrigin:"50% 0%"},{scaleY:1,duration:0.9,stagger:0.06,ease:"power2.in"},0.9);
      tl.to("#po-agua",{fill:"#fff3c4",duration:0.3},2.5);
      tl.fromTo("#po-b",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:0.22,ease:"power3.out"},3.09);""")

# ---------------------------------------------------------------- 4 vara (14.29–21.75)
ang = math.radians(7.2); sx = 500*math.tan(ang)
raios_d = "".join(f'<line class="va-r" x1="{540+dx-420*math.tan(ang):.0f}" y1="80" x2="{540+dx+sx:.0f}" y2="1000" stroke="#ffe08a" stroke-width="5" opacity=".6"/>' for dx in (-160, -80, 0, 80, 160))
wx, wy = 540 + 250*math.sin(ang), 720 - 250*math.cos(ang)
write("vara", """    #va-svg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    #va-7 { position: absolute; left: 610px; top: 560px; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 110px; color: #FFD400; text-shadow: 0 4px 18px rgba(0,0,0,.7); }
    #va-50 { top: 1000px; font-size: 76px; }
    #va-50t { top: 990px; font-size: 76px; }""",
f"""    <div id="va-w" class="full clip" data-start="0" data-duration="7.46" data-track-index="1">
      <svg id="va-svg" viewBox="0 0 1080 1920"><defs>
        <linearGradient id="va-ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a6fa8"/><stop offset="1" stop-color="#e9c98f"/></linearGradient>
        <linearGradient id="va-terra" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8a6a43"/><stop offset="1" stop-color="#3b2b1a"/></linearGradient></defs>
        <g id="va-cena"><rect width="1080" height="1000" fill="url(#va-ceu)"/><rect y="1000" width="1080" height="920" fill="url(#va-terra)"/>
        {raios_d}
        <line id="va-vara" x1="540" y1="1000" x2="540" y2="500" stroke="#2a1d10" stroke-width="16" stroke-linecap="round"/>
        <line id="va-somb" x1="540" y1="1000" x2="{540+sx:.0f}" y2="1000" stroke="#1a130c" stroke-width="18" stroke-linecap="round"/>
        <path id="va-arc" d="M 540 620 A 120 120 0 0 1 {540+120*math.sin(ang):.1f} {500+120*math.cos(ang):.1f}" fill="none" stroke="#FFD400" stroke-width="8"/>
        <line id="va-ext" x1="540" y1="500" x2="{540+sx:.0f}" y2="1000" stroke="#FFD400" stroke-width="5" stroke-dasharray="14 10"/></g>
        <g id="va-pie"><circle cx="540" cy="720" r="250" fill="rgba(10,9,8,.8)" stroke="#fff" stroke-width="6"/>
          <path d="M 540 720 L 540 470 A 250 250 0 0 1 {wx:.1f} {wy:.1f} Z" fill="#FFD400"/></g>
      </svg></div>
    {label("va-lbl", 0.3, 4.5, "ALEXANDRIA", "MESMO DIA, MESMA HORA")}
    <div id="va-7" class="clip" data-start="3.9" data-duration="1.3" data-track-index="2">7°</div>
    <div id="va-50t" class="big clip" data-start="5.3" data-duration="2.16" data-track-index="3">1/50 DO CÍRCULO</div>""",
f"""tl.fromTo("#va-svg",{{scale:1.0}},{{scale:1.04,duration:7.46,ease:"none"}},0);
      {label_js("va-lbl",0.32)}
      tl.fromTo(".va-r",{{opacity:0}},{{opacity:0.6,duration:0.5}},0.4);
      tl.fromTo("#va-vara",{{scaleY:0,svgOrigin:"540 1000"}},{{scaleY:1,duration:0.35,ease:"power3.out"}},2.38);
      tl.fromTo("#va-somb",{{scaleX:0,svgOrigin:"540 1000"}},{{scaleX:1,duration:0.6,ease:"power2.out"}},2.68);
      tl.fromTo("#va-ext",{{opacity:0}},{{opacity:1,duration:0.3}},3.3);
      tl.fromTo("#va-arc",{{opacity:0}},{{opacity:1,duration:0.3}},3.85);
      tl.fromTo("#va-7",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:0.22,ease:"power3.out"}},3.94);
      tl.to("#va-cena",{{opacity:0.25,duration:0.3}},5.0);
      tl.fromTo("#va-pie",{{opacity:0,scale:0.6,svgOrigin:"540 720"}},{{opacity:1,scale:1,duration:0.35,ease:"back.out(1.6)"}},5.05);
      tl.fromTo("#va-50t",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.25}},5.32);""")

# ---------------------------------------------------------------- 5 conta (21.75–32.5)
cx, cy, R0, A = 540, 800, 280, math.radians(24)   # ângulo exagerado (fora de escala)
ax, ay = cx - R0*math.sin(A), cy - R0*math.cos(A)
raios_c = "".join(f'<line x1="{x}" y1="80" x2="{x}" y2="{cy - (R0*R0-(x-cx)**2)**.5:.0f}" stroke="#ffe08a" stroke-width="4" opacity=".55"/>' for x in (int(ax), 400, 470, 540, 610, 680))
write("conta", """    #co-svg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    .co-n { top: 260px; font-size: 100px; }
    #co-dep { top: 378px; font-size: 34px; }
    #co-km { top: 730px; font-size: 130px; }
    #co-hoje { top: 880px; font-size: 38px; }
    .co-t { position: absolute; font-family: Oswald, sans-serif; font-weight: 600; font-size: 30px; letter-spacing: .1em; color: #fff; }
    #co-esc { position: absolute; left: 0; width: 1080px; top: 1240px; text-align: center; font-family: Oswald, sans-serif; font-size: 24px; letter-spacing: .2em; color: rgba(255,255,255,.55); }""",
f"""    <div id="co-w" class="full clip" data-start="0" data-duration="10.75" data-track-index="1">
      <svg id="co-svg" viewBox="0 0 1080 1920"><defs><radialGradient id="co-terra" cx=".4" cy=".35"><stop offset="0" stop-color="#3f7fb0"/><stop offset="1" stop-color="#0f2f4a"/></radialGradient></defs>
        <rect width="1080" height="1920" fill="#0b0d14"/>{estrelas(60, 1920, seed=8)}
        <g id="co-raios">{raios_c}</g>
        <circle id="co-t" cx="{cx}" cy="{cy}" r="{R0}" fill="url(#co-terra)" stroke="#9cc7e6" stroke-width="4"/>
        <g id="co-g"><line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy-R0}" stroke="#fff" stroke-width="5"/>
          <line x1="{cx}" y1="{cy}" x2="{ax:.1f}" y2="{ay:.1f}" stroke="#fff" stroke-width="5"/>
          <path d="M {cx} {cy-90} A 90 90 0 0 0 {cx-90*math.sin(A):.1f} {cy-90*math.cos(A):.1f}" fill="none" stroke="#FFD400" stroke-width="7"/>
          <text x="{cx-62}" y="{cy-105}" font-family="Montserrat" font-weight="900" font-size="44" fill="#FFD400">7°</text>
          <circle cx="{cx}" cy="{cy-R0}" r="12" fill="#FFD400"/><circle cx="{ax:.1f}" cy="{ay:.1f}" r="12" fill="#fff"/></g>
        <path id="co-arco" d="M {ax:.1f} {ay:.1f} A {R0} {R0} 0 0 1 {cx} {cy-R0}" fill="none" stroke="#FFD400" stroke-width="16" stroke-linecap="round"/>
      </svg></div>
    <div class="co-t clip" data-start="0.3" data-duration="8.9" data-track-index="2" style="left:{cx+20}px;top:{cy-R0-60}px;color:#FFD400">SIENA</div>
    <div class="co-t clip" data-start="0.3" data-duration="8.9" data-track-index="3" style="left:{ax-210:.0f}px;top:{ay-60:.0f}px">ALEXANDRIA</div>
    <div id="co-esc" class="clip" data-start="0.3" data-duration="8.9" data-track-index="4">ÂNGULO FORA DE ESCALA</div>
    <div id="co-n1" class="big co-n clip" data-start="2.05" data-duration="1.32" data-track-index="5">5.000 ESTÁDIOS</div>
    <div id="co-n2" class="big co-n clip" data-start="3.37" data-duration="1.12" data-track-index="6">× 50</div>
    <div id="co-n3" class="big co-n clip" data-start="4.49" data-duration="6.26" data-track-index="7">250.000 ESTÁDIOS</div>
    <div id="co-dep" class="sub clip" data-start="6.05" data-duration="4.7" data-track-index="8">DEPENDENDO DO ESTÁDIO QUE ELE USOU</div>
    <div id="co-km" class="big clip" data-start="9.2" data-duration="1.55" data-track-index="9">≈ 40.000 KM</div>
    <div id="co-hoje" class="sub clip" data-start="9.6" data-duration="1.15" data-track-index="10">HOJE: 40.075 KM</div>""",
"""tl.fromTo("#co-svg",{scale:1.0},{scale:1.05,duration:10.75,ease:"none"},0);
      tl.fromTo("#co-t",{scale:0.6,opacity:0,svgOrigin:"540 800"},{scale:1,opacity:1,duration:0.45,ease:"power3.out"},0);
      tl.fromTo("#co-raios",{opacity:0},{opacity:1,duration:0.4},0.15);
      tl.fromTo("#co-g",{opacity:0},{opacity:1,duration:0.35},0.35);
      tl.fromTo("#co-arco",{strokeDasharray:200,strokeDashoffset:200},{strokeDashoffset:0,duration:0.5,ease:"power2.out"},2.07);
      tl.fromTo("#co-n1",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:0.22,ease:"power3.out"},2.07);
      tl.fromTo("#co-n2",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:0.22,ease:"power3.out"},3.39);
      tl.fromTo("#co-n3",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:0.22,ease:"power3.out"},4.51);
      tl.fromTo("#co-dep",{opacity:0},{opacity:1,duration:0.25},6.07);
      tl.to("#co-t, #co-g, #co-arco, #co-raios",{opacity:0.25,duration:0.3},9.0);
      tl.fromTo("#co-km",{opacity:0,scale:1.4},{opacity:1,scale:1,duration:0.25,ease:"power3.out"},9.23);
      tl.fromTo("#co-hoje",{opacity:0},{opacity:1,duration:0.25},9.62);""")
print("ok")
