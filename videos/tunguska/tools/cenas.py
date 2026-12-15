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

def write(cid, css, body, js):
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

# ---------------------------------------------------------------- capa (0–0.65, sobreposta)
write("capa", """    #cp-img { left: -500px; top: 0; width: 2827px; height: 1920px; }
    #cp-sh { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.55) 0%, rgba(0,0,0,.25) 45%, rgba(0,0,0,.7) 100%); }
    #cp-a { top: 360px; font-size: 40px; color: #FFD400; }
    #cp-b { top: 440px; font-size: 150px; }
    #cp-c { top: 640px; font-size: 92px; color: #fff; }
    #cp-d { top: 770px; font-size: 44px; }""",
"""    <div id="cp-w" class="full clip" data-start="0" data-duration="0.65" data-track-index="1"><img id="cp-img" class="cover" src="assets/img/arvores.jpg" alt="Árvores derrubadas em Tunguska" /><div id="cp-sh"></div>
      <div id="cp-a" class="sub">SIBÉRIA · 1908</div>
      <div id="cp-b" class="big">80 MILHÕES</div>
      <div id="cp-c" class="big">DE ÁRVORES</div>
      <div id="cp-d" class="sub">DERRUBADAS POR UMA<br>EXPLOSÃO NO CÉU</div></div>""",
"""tl.fromTo("#cp-img",{scale:1.0},{scale:1.03,duration:0.65,ease:"none"},0);
      tl.to("#cp-w",{opacity:0,duration:0.15},0.5);""")

# ---------------------------------------------------------------- 1 abertura (0–4.45)
write("abertura", """    #ab-img { left: -1000px; top: 0; width: 3036px; height: 1920px; filter: sepia(.3); }""",
f"""    <div id="ab-w" class="full clip" data-start="0" data-duration="4.45" data-track-index="1"><img id="ab-img" class="cover" src="assets/img/pantano.jpg" alt="Pântano de Tunguska, expedição de 1930" /><div class="shade"></div></div>
    <div id="ab-ano" class="reelbox clip" data-start="0" data-duration="2.1" data-track-index="2" style="top:470px"><div class="reelnum">{reel("ab-d")}</div></div>
    {label("ab-lbl", 1.9, 2.55, "TUNGUSKA · SIBÉRIA", "30 DE JUNHO DE 1908 · 7h")}""",
f"""tl.fromTo("#ab-img",{{scale:1.12,x:0}},{{scale:1.02,x:-80,duration:4.45,ease:"none"}},0);
      tl.fromTo("#ab-ano",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.25}},0);
      {reel_js("ab-d","[2,0,2,6]","[1,9,0,8]",0.1,1.3)}
      tl.to("#ab-ano",{{opacity:0,duration:0.2}},1.9);
      {label_js("ab-lbl",1.95)}""")

# ---------------------------------------------------------------- 2 explosao (4.45–7.7)
write("explosao", """    #ex-svg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    #ex-flash { position: absolute; inset: 0; background: #fff8e0; opacity: 0; }
    #ex-mil { top: 560px; font-size: 200px; }
    #ex-mil-t { top: 780px; font-size: 52px; }""",
f"""    <div id="ex-w" class="full clip" data-start="0" data-duration="3.25" data-track-index="1">
      <svg id="ex-svg" viewBox="0 0 1080 1920"><defs>
        <linearGradient id="ex-ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#0b1220"/><stop offset=".7" stop-color="#2a2d3a"/><stop offset="1" stop-color="#4a3a30"/></linearGradient>
        <radialGradient id="ex-bola"><stop offset="0" stop-color="#fffbe8"/><stop offset=".25" stop-color="#ffd36a"/><stop offset=".6" stop-color="#ff7a1a" stop-opacity=".75"/><stop offset="1" stop-color="#ff3d00" stop-opacity="0"/></radialGradient></defs>
        <rect width="1080" height="1920" fill="url(#ex-ceu)"/>
        <rect id="ex-quente" width="1080" height="1920" fill="#ff6a1a" opacity="0"/>
        <circle id="ex-b" cx="620" cy="1050" r="420" fill="url(#ex-bola)" opacity="0"/>
        {floresta(1500, 230, 60, seed=7)}
      </svg><div id="ex-flash"></div></div>
    <div id="ex-mil" class="big clip" data-start="1.7" data-duration="1.55" data-track-index="2">1.000×</div>
    <div id="ex-mil-t" class="sub clip" data-start="1.85" data-duration="1.4" data-track-index="3">A BOMBA DE HIROSHIMA</div>""",
"""tl.fromTo("#ex-w",{scale:1.0},{scale:1.06,duration:3.25,ease:"none"},0);
      tl.fromTo("#ex-flash",{opacity:0},{opacity:0.95,duration:0.06},0.08);
      tl.to("#ex-flash",{opacity:0,duration:0.9,ease:"power2.out"},0.14);
      tl.fromTo("#ex-b",{opacity:0,scale:0.2,transformOrigin:"620px 1050px"},{opacity:1,scale:1,duration:1.2,ease:"power3.out"},0.08);
      tl.fromTo("#ex-quente",{opacity:0},{opacity:0.35,duration:0.6},0.1);
      tl.to("#ex-quente",{opacity:0.15,duration:1.5},0.8);
      tl.fromTo("#ex-mil",{opacity:0,scale:1.4},{opacity:1,scale:1,duration:0.25,ease:"power3.out"},1.74);
      tl.fromTo("#ex-mil-t",{opacity:0},{opacity:1,duration:0.25},1.9);""")

# ---------------------------------------------------------------- 3 arvores (7.7–16.0)
raios = []
for i in range(36):
    a = i * 10 + R.uniform(-3, 3); ar = math.radians(a)
    for r0 in (120, 230, 340):
        x1, y1 = 540 + r0*math.cos(ar), 760 + r0*math.sin(ar)
        x2, y2 = 540 + (r0+70)*math.cos(ar), 760 + (r0+70)*math.sin(ar)
        raios.append(f'<line class="ar-tr" x1="{x1:.0f}" y1="{y1:.0f}" x2="{x2:.0f}" y2="{y2:.0f}"/>')
write("arvores", """    #ar-img { left: -404px; top: 0; width: 2827px; height: 1920px; }
    #ar-80 { top: 520px; font-size: 150px; }
    #ar-80t { top: 700px; font-size: 52px; }
    #ar-km { top: 500px; font-size: 180px; }
    #ar-sp { top: 700px; font-size: 40px; }
    #ar-dia { position: absolute; inset: 0; background: rgba(8,8,10,.78); }
    #ar-svg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    .ar-tr { stroke: #e8dcc2; stroke-width: 7; stroke-linecap: round; }
    #ar-cap { top: 330px; color: #FFD400; }""",
f"""    <div id="ar-w" class="full clip" data-start="0" data-duration="8.3" data-track-index="1"><img id="ar-img" class="cover" src="assets/img/arvores.jpg" alt="Árvores derrubadas em Tunguska, expedição Kulik" /><div class="shade"></div></div>
    <div id="ar-80" class="big clip" data-start="0.55" data-duration="2.2" data-track-index="2">80 MILHÕES</div>
    <div id="ar-80t" class="sub clip" data-start="0.7" data-duration="2.05" data-track-index="3">DE ÁRVORES NO CHÃO</div>
    <div id="ar-km" class="big clip" data-start="2.8" data-duration="2.0" data-track-index="4">2.150 km²</div>
    <div id="ar-sp" class="sub clip" data-start="3.55" data-duration="1.25" data-track-index="5">MAIOR QUE A CIDADE DE SÃO PAULO</div>
    <div id="ar-d" class="full clip" data-start="4.75" data-duration="3.55" data-track-index="6"><div id="ar-dia"></div>
      <svg id="ar-svg" viewBox="0 0 1080 1920"><circle id="ar-c" cx="540" cy="760" r="30" fill="#FFD400"/>{"".join(raios)}</svg></div>
    <div id="ar-cap" class="sub clip" data-start="4.8" data-duration="3.5" data-track-index="7">VISTAS DE CIMA: TODAS PARA FORA</div>""",
"""tl.fromTo("#ar-img",{scale:1.0,x:0},{scale:1.1,x:-60,duration:8.3,ease:"none"},0);
      tl.fromTo("#ar-80",{opacity:0,scale:1.4},{opacity:1,scale:1,duration:0.25,ease:"power3.out"},0.57);
      tl.fromTo("#ar-80t",{opacity:0},{opacity:1,duration:0.25},0.75);
      tl.to("#ar-80, #ar-80t",{opacity:0,duration:0.2},2.55);
      tl.fromTo("#ar-km",{opacity:0,scale:1.4},{opacity:1,scale:1,duration:0.25,ease:"power3.out"},2.84);
      tl.fromTo("#ar-sp",{opacity:0,y:14},{opacity:1,y:0,duration:0.3},3.6);
      tl.fromTo("#ar-d",{opacity:0},{opacity:1,duration:0.35},4.75);
      tl.fromTo("#ar-c",{scale:0,transformOrigin:"540px 760px"},{scale:1,duration:0.3,ease:"back.out(2)"},4.85);
      tl.fromTo(".ar-tr",{opacity:0,scale:0.4,transformOrigin:"540px 760px"},{opacity:1,scale:1,duration:0.7,stagger:0.008,ease:"power3.out"},5.0);
      tl.fromTo("#ar-cap",{opacity:0},{opacity:1,duration:0.3},4.85);""")

# ---------------------------------------------------------------- 4 testemunha (16.0–25.45)
write("testemunha", """    #te-svg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    #te-q1 { top: 430px; font-size: 76px; color: #fff; line-height: 1.05; }
    #te-q2 { top: 700px; font-size: 40px; }
    #te-q3 { top: 860px; font-size: 92px; }
    #te-dist { top: 670px; font-size: 64px; color: #fff; text-align: left; left: 340px; width: 400px; }
    #te-ep { position: absolute; left: 330px; top: 405px; font-family: Oswald, sans-serif; font-weight: 600; font-size: 32px; letter-spacing: .14em; color: #FFD400; }
    #te-va { position: absolute; left: 330px; top: 945px; font-family: Oswald, sans-serif; font-weight: 600; font-size: 32px; letter-spacing: .14em; color: #fff; }""",
f"""    <div id="te-w" class="full clip" data-start="0" data-duration="9.45" data-track-index="1">
      <svg id="te-svg" viewBox="0 0 1080 1920"><defs>
        <linearGradient id="te-ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#101626"/><stop offset=".75" stop-color="#2c2f3c"/><stop offset="1" stop-color="#3d3530"/></linearGradient>
        <linearGradient id="te-fogo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff5a14" stop-opacity=".0"/><stop offset=".6" stop-color="#ff7a1a" stop-opacity=".55"/><stop offset="1" stop-color="#ffb347" stop-opacity=".8"/></linearGradient></defs>
        <rect width="1080" height="1920" fill="url(#te-ceu)"/>{estrelas(70, 1300)}
        <rect id="te-calor" width="1080" height="1920" fill="url(#te-fogo)" opacity="0"/>
        <path id="te-rasgo" d="M 980 120 C 820 420 700 700 610 1000 S 520 1340 500 1470" fill="none" stroke="#fff3c4" stroke-width="10" stroke-linecap="round"/>
        <path id="te-rasgo2" d="M 980 120 C 820 420 700 700 610 1000 S 520 1340 500 1470" fill="none" stroke="#ff8a2a" stroke-width="60" stroke-linecap="round" opacity=".45"/>
        <g id="te-mapa"><line x1="300" y1="440" x2="300" y2="980" stroke="#fff" stroke-width="5" stroke-dasharray="16 14"/>
          <circle cx="300" cy="430" r="22" fill="#FFD400"/><circle cx="300" cy="980" r="18" fill="#fff"/></g>
        {floresta(1480, 200, 60, seed=11)}
      </svg></div>
    <div id="te-ep" class="clip" data-start="0.1" data-duration="3.4" data-track-index="2">EPICENTRO</div>
    <div id="te-va" class="clip" data-start="0.1" data-duration="3.4" data-track-index="3">VANAVARA</div>
    <div id="te-dist" class="sub clip" data-start="0.2" data-duration="3.3" data-track-index="4">65 KM</div>
    {label("te-lbl", 2.0, 1.5, "UMA TESTEMUNHA", "POSTO DE VANAVARA")}
    <div id="te-q1" class="big clip" data-start="3.6" data-duration="5.85" data-track-index="5">“O CÉU SE<br>PARTIU EM DOIS”</div>
    <div id="te-q2" class="sub clip" data-start="5.8" data-duration="3.65" data-track-index="6">UM CALOR COMO SE A CAMISA PEGASSE FOGO</div>
    <div id="te-q3" class="big clip" data-start="8.25" data-duration="1.2" data-track-index="7">JOGADO LONGE</div>""",
f"""tl.fromTo("#te-svg",{{scale:1.0}},{{scale:1.05,duration:9.45,ease:"none"}},0);
      tl.fromTo("#te-mapa",{{opacity:0}},{{opacity:1,duration:0.3}},0.05);
      tl.fromTo("#te-ep, #te-va, #te-dist",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:0.3,stagger:0.08}},0.1);
      {label_js("te-lbl",2.05)}
      tl.to("#te-mapa",{{opacity:0,duration:0.3}},3.4);
      tl.fromTo("#te-rasgo, #te-rasgo2",{{strokeDasharray:1600,strokeDashoffset:1600}},{{strokeDashoffset:0,duration:0.7,ease:"power2.in"}},3.75);
      tl.fromTo("#te-q1",{{opacity:0,scale:1.25}},{{opacity:1,scale:1,duration:0.3,ease:"power3.out"}},3.8);
      tl.fromTo("#te-calor",{{opacity:0}},{{opacity:1,duration:1.6}},5.6);
      tl.fromTo("#te-q2",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.3}},5.85);
      tl.to("#te-q1, #te-q2",{{opacity:0,duration:0.15}},8.2);
      tl.fromTo("#te-q3",{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:0.2,ease:"power3.out"}},8.28);
      tl.to("#te-w",{{x:-26,duration:0.05}},8.3); tl.to("#te-w",{{x:22,duration:0.06}},8.35);
      tl.to("#te-w",{{x:-14,duration:0.06}},8.41); tl.to("#te-w",{{x:0,duration:0.08}},8.47);""")

# ---------------------------------------------------------------- 6 londres (28.1–33.95)
write("londres", """    #lo-img { left: -700px; top: 0; width: 2553px; height: 1920px; }
    #lo-luz { position: absolute; inset: 0; background: radial-gradient(ellipse 120% 60% at 50% 10%, rgba(255,236,200,.85) 0%, rgba(255,220,170,.35) 45%, rgba(255,200,150,0) 75%); mix-blend-mode: screen; opacity: 0; }
    #lo-jor { top: 560px; }
    #lo-h { top: 620px; font-size: 200px; }""",
f"""    <div id="lo-w" class="full clip" data-start="0" data-duration="5.85" data-track-index="1"><img id="lo-img" class="cover" src="assets/img/londres.jpg" alt="Whistler, Nocturne: Grey and Gold, Westminster Bridge" /><div class="shade"></div><div id="lo-luz"></div></div>
    {label("lo-lbl", 0.3, 5.55, "LONDRES · VERÃO DE 1908", "NOITES CLARAS NA EUROPA")}
    <div id="lo-jor" class="sub clip" data-start="4.5" data-duration="1.35" data-track-index="2">LER JORNAL ÀS</div>
    <div id="lo-h" class="big clip" data-start="5.15" data-duration="0.7" data-track-index="3">00:00</div>""",
f"""tl.fromTo("#lo-img",{{scale:1.0,x:0}},{{scale:1.08,x:-50,duration:5.85,ease:"none"}},0);
      {label_js("lo-lbl",0.32)}
      tl.fromTo("#lo-luz",{{opacity:0}},{{opacity:1,duration:2.6,ease:"power1.inOut"}},1.2);
      tl.fromTo("#lo-jor",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.25}},4.52);
      tl.fromTo("#lo-h",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:0.2,ease:"power3.out"}},5.17);""")

# ---------------------------------------------------------------- 7 kulik (33.95–40.85)
write("kulik", """    #ku-bg { left: -1000px; top: 0; width: 3036px; height: 1920px; filter: sepia(.3); }
    #ku-foto { position: absolute; left: 348px; top: 430px; width: 384px; height: 600px; border: 8px solid #e8dcc2; box-shadow: 0 30px 80px rgba(0,0,0,.8); overflow: hidden; }
    #ku-foto img { position: absolute; left: 0; top: 0; width: 384px; height: 600px; object-fit: cover; }
    #ku-19 { top: 690px; }
    #ku-n1 { top: 470px; font-size: 130px; color: #fff; }
    #ku-n2 { top: 610px; font-size: 130px; }
    #ku-n3 { top: 790px; }""",
f"""    <div id="ku-w" class="full clip" data-start="0" data-duration="6.9" data-track-index="1"><img id="ku-bg" class="cover" src="assets/img/pantano.jpg" alt="Epicentro de Tunguska, 1930" /><div class="shade"></div></div>
    {label("ku-lbl", 0.45, 6.45, "LEONID KULIK", "PRIMEIRA EXPEDIÇÃO · 1927", top=280)}
    <div id="ku-foto" class="clip" data-start="0.3" data-duration="1.95" data-track-index="2"><img id="ku-img" src="assets/img/kulik.jpg" alt="Leonid Kulik" /></div>
    <div id="ku-ano" class="reelbox clip" data-start="2.2" data-duration="2.25" data-track-index="3" style="top:520px"><div class="reelnum">{reel("ku-d")}</div></div>
    <div id="ku-19" class="sub clip" data-start="2.3" data-duration="2.15" data-track-index="4">19 ANOS DEPOIS</div>
    <div id="ku-n1" class="big clip" data-start="4.55" data-duration="2.35" data-track-index="5">NENHUMA</div>
    <div id="ku-n2" class="big clip" data-start="4.55" data-duration="2.35" data-track-index="6">CRATERA</div>
    <div id="ku-n3" class="sub clip" data-start="6.2" data-duration="0.7" data-track-index="7">NEM UM PEDAÇO DE METEORITO</div>""",
f"""tl.fromTo("#ku-bg",{{scale:1.04,x:-60}},{{scale:1.14,x:-140,duration:6.9,ease:"none"}},0);
      {label_js("ku-lbl",0.47)}
      tl.fromTo("#ku-foto",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.35,ease:"power3.out"}},0.3);
      tl.to("#ku-foto",{{opacity:0,duration:0.2}},2.05);
      tl.fromTo("#ku-ano",{{opacity:0}},{{opacity:1,duration:0.2}},2.2);
      {reel_js("ku-d","[1,9,0,8]","[1,9,2,7]",2.25,3.3)}
      tl.fromTo("#ku-19",{{opacity:0,y:14}},{{opacity:1,y:0,duration:0.25}},2.35);
      tl.to("#ku-ano, #ku-19",{{opacity:0,duration:0.15}},4.35);
      tl.fromTo("#ku-n1",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.22,ease:"power3.out"}},4.57);
      tl.fromTo("#ku-n2",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:0.22,ease:"power3.out"}},4.62);
      tl.fromTo("#ku-n3",{{opacity:0}},{{opacity:1,duration:0.2}},6.22);""")

# ---------------------------------------------------------------- 8 asteroide (40.85–47.15)
ticks = "".join(f'<line x1="90" y1="{1480-k*86}" x2="{120 if k%5 else 140}" y2="{1480-k*86}" stroke="#fff" stroke-width="3" opacity=".7"/>' for k in range(0, 11))
write("asteroide", """    #as-svg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    #as-50 { position: absolute; left: 440px; top: 520px; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 64px; color: #FFD400; text-shadow: 0 4px 18px rgba(0,0,0,.8); }
    #as-ar { top: 430px; font-size: 96px; }
    #as-alt { top: 545px; }
    .as-km { position: absolute; left: 150px; font-family: Oswald, sans-serif; font-weight: 600; font-size: 30px; color: #fff; }""",
f"""    <div id="as-w" class="full clip" data-start="0" data-duration="6.3" data-track-index="1">
      <svg id="as-svg" viewBox="0 0 1080 1920"><defs>
        <linearGradient id="as-ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05070d"/><stop offset=".55" stop-color="#14203a"/><stop offset="1" stop-color="#3a4256"/></linearGradient>
        <radialGradient id="as-bola"><stop offset="0" stop-color="#fffbe8"/><stop offset=".3" stop-color="#ffd36a"/><stop offset=".65" stop-color="#ff7a1a" stop-opacity=".6"/><stop offset="1" stop-color="#ff3d00" stop-opacity="0"/></radialGradient>
        <linearGradient id="as-cauda" gradientUnits="userSpaceOnUse" x1="230" y1="-390" x2="0" y2="0"><stop offset="0" stop-color="#ffb347" stop-opacity="0"/><stop offset="1" stop-color="#fff3c4"/></linearGradient></defs>
        <rect width="1080" height="1920" fill="url(#as-ceu)"/>{estrelas(90, 900, seed=5)}
        {ticks}
        <g id="as-rocha"><line x1="0" y1="0" x2="230" y2="-390" stroke="#ffb347" stroke-width="22" stroke-linecap="round" opacity=".35"/><line x1="0" y1="0" x2="150" y2="-254" stroke="#fff3c4" stroke-width="8" stroke-linecap="round"/><circle r="24" fill="#ffb347" opacity=".5"/><circle r="13" fill="#fffbe8"/></g>
        <circle id="as-b" cx="560" cy="880" r="360" fill="url(#as-bola)" opacity="0"/>
        <circle id="as-onda" cx="560" cy="880" r="100" fill="none" stroke="#fff" stroke-width="6" style="opacity:0"/>
        {floresta(1480, 170, 60, seed=21)}
      </svg></div>
    {label("as-lbl", 0.15, 3.85, "A EXPLICAÇÃO MAIS ACEITA", "EXPLOSÃO NO AR, SEM IMPACTO")}
    <div class="as-km clip" data-start="0.15" data-duration="6.15" data-track-index="2" style="top:1440px">0 km</div>
    <div class="as-km clip" data-start="0.15" data-duration="6.15" data-track-index="3" style="top:1034px">5 km</div>
    <div class="as-km clip" data-start="0.15" data-duration="6.15" data-track-index="4" style="top:604px">10 km</div>
    <div id="as-50" class="clip" data-start="2.75" data-duration="1.2" data-track-index="5">~50 m</div>
    <div id="as-ar" class="big clip" data-start="4.0" data-duration="2.3" data-track-index="6">BUM NO AR</div>
    <div id="as-alt" class="sub clip" data-start="4.3" data-duration="2.0" data-track-index="7">ENTRE 5 E 10 KM DE ALTURA</div>""",
"""tl.fromTo("#as-svg",{scale:1.0},{scale:1.04,duration:6.3,ease:"none"},0);
      tl.fromTo("#as-rocha",{x:930,y:250},{x:560,y:880,duration:2.2,ease:"none"},1.8);
      tl.fromTo("#as-rocha",{opacity:0},{opacity:1,duration:0.2,immediateRender:false},1.8);
      tl.fromTo("#as-50",{opacity:0},{opacity:1,duration:0.2},2.78);
      tl.to("#as-rocha",{opacity:0,duration:0.05},4.0);
      tl.fromTo("#as-b",{opacity:0,scale:0.15,transformOrigin:"560px 880px"},{opacity:1,scale:1,duration:0.9,ease:"power3.out"},4.0);
      tl.fromTo("#as-onda",{opacity:0.9,scale:0.5,transformOrigin:"560px 880px"},{opacity:0,scale:7,duration:1.6,ease:"power2.out",immediateRender:false},4.05);
      tl.fromTo("#as-ar",{opacity:0,scale:1.4},{opacity:1,scale:1,duration:0.22,ease:"power3.out"},4.02);
      tl.fromTo("#as-alt",{opacity:0},{opacity:1,duration:0.25},4.3);""")
print("ok")
