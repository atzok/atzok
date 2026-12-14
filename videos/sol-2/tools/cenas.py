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

import random
RNG = random.Random(1989)  # semente fixa: o HTML gerado é sempre o mesmo

def pylon(x, y, s=1.0):
    # torre de transmissão estilizada (silhueta), base em (x, y)
    w, h = 120 * s, 420 * s
    return (f'<g transform="translate({x} {y}) scale({s})" fill="none" stroke="#0a0a0c" stroke-width="9" stroke-linejoin="round">'
            f'<path d="M-60 0 L-14 -420 L14 -420 L60 0 M-48 -110 L48 -110 M-36 -220 L36 -220 M-26 -310 L26 -310 '
            f'M-48 -110 L36 -220 M48 -110 L-36 -220 M-36 -220 L26 -310 M36 -220 L-26 -310"/>'
            f'<path d="M-110 -330 L110 -330 M-80 -380 L80 -380" stroke-width="12"/></g>')

# 1 abertura (0–5.2): pintura de aurora + torres em silhueta, 2026 → 1989
write("abertura", """    #ab-img { left: -1100px; top: 0; width: 2853px; height: 1920px; }
    #ab-torres { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }""",
f"""    <div id="ab-w" class="full clip" data-start="0" data-duration="5.2" data-track-index="1"><img id="ab-img" class="cover" src="assets/img/aurora-church.jpg" alt="Aurora boreal, pintura de Frederic Church" />
      <svg id="ab-torres" viewBox="0 0 1080 1920"><rect x="0" y="1560" width="1080" height="360" fill="#060607"/>
        {pylon(160,1580,1.15)}{pylon(620,1570,0.8)}{pylon(950,1565,0.55)}
        <path d="M33 1200 Q 390 1330 560 1266 M287 1200 Q 460 1300 680 1266 M560 1266 Q 790 1330 905 1356 M680 1266 Q 820 1320 995 1356" fill="none" stroke="#0a0a0c" stroke-width="5"/>
      </svg><div class="shade"></div></div>
    <div id="ab-ano" class="reelbox clip" data-start="0" data-duration="2.4" data-track-index="2" style="top:470px"><div class="reelnum">{reel("ab-d")}</div></div>
    {label("ab-lbl", 2.35, 2.85, "QUEBEC · CANADÁ", "13 DE MARÇO DE 1989 · 2h44")}""",
f"""tl.fromTo("#ab-img",{{scale:1.0,x:0}},{{scale:1.08,x:-60,duration:5.2,ease:"none"}},0);
      tl.fromTo("#ab-torres",{{y:0}},{{y:-20,duration:5.2,ease:"none"}},0);
      tl.fromTo("#ab-ano",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.25}},0);
      {reel_js("ab-d","[2,0,2,6]","[1,9,8,9]",0.15,1.6)}
      tl.to("#ab-ano",{{opacity:0,duration:0.2}},2.2);
      {label_js("ab-lbl",2.4)}""")

# 2 sol (5.2–7.35): erupção real (NASA SDO)
write("sol", """    #so-vid { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }""",
f"""    <video id="so-vid" class="clip" src="assets/video/sdo-erupcao.mp4" muted playsinline data-start="0" data-duration="2.15" data-track-index="1"></video>
    {label("so-lbl", 0.1, 2.05, "TEMPESTADE SOLAR", "ERUPÇÕES DE 10 E 12 DE MARÇO")}""",
f"""tl.fromTo("#so-vid",{{scale:1.05}},{{scale:1.15,duration:2.15,ease:"none"}},0);
      {label_js("so-lbl",0.12)}""")

# 3 correntes (7.35–11.15): corrente sobe do chão e corre pelos cabos
arrows = "".join(f'<path class="ar" id="ar{i}" d="M{x} 1760 L{x} 1560 M{x-30} 1600 L{x} 1560 L{x+30} 1600" stroke="#FFD400" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for i, x in enumerate([120, 260, 420, 560, 700, 860, 990]))
cable = "M-20 1150 Q 270 1290 540 1235 Q 800 1290 1100 1180"
write("correntes", """    #co-svg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    #co-pulso { filter: drop-shadow(0 0 14px #ffd400) drop-shadow(0 0 30px #ff9a00); }""",
f"""    <div id="co-w" class="full clip" data-start="0" data-duration="3.8" data-track-index="1">
      <svg id="co-svg" viewBox="0 0 1080 1920">
        <defs><linearGradient id="co-ceu" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05140f"/><stop offset=".55" stop-color="#0f3a2a"/><stop offset="1" stop-color="#1b2a28"/></linearGradient>
        <linearGradient id="co-chao" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a2420"/><stop offset="1" stop-color="#0d0b0a"/></linearGradient></defs>
        <rect width="1080" height="1920" fill="url(#co-ceu)"/>
        <rect y="1540" width="1080" height="380" fill="url(#co-chao)"/>
        {pylon(270,1545,1.1)}{pylon(810,1545,1.1)}
        <path d="{cable}" fill="none" stroke="#0a0a0c" stroke-width="7"/>
        <path id="co-pulso" d="{cable}" fill="none" stroke="#FFE680" stroke-width="16" stroke-linecap="round" pathLength="100" stroke-dasharray="22 78"/>
        {arrows}
      </svg>
      <div class="shade"></div>
    </div>
    {label("co-lbl", 0.2, 3.6, "CORRENTE INDUZIDA", "O CAMPO MAGNÉTICO MEXE NO CHÃO")}""",
f"""{label_js("co-lbl",0.22)}
      tl.fromTo("#co-svg",{{scale:1.0}},{{scale:1.06,duration:3.8,ease:"none"}},0);
      for (let i = 0; i < 7; i++) {{
        tl.fromTo("#ar" + i, {{ y: 60, opacity: 0 }}, {{ y: -120, opacity: 1, duration: 0.6, ease: "power1.out" }}, 1.0 + i * 0.07);
        tl.to("#ar" + i, {{ y: -320, opacity: 0, duration: 0.5, ease: "power1.in" }}, 1.6 + i * 0.07);
      }}
      tl.fromTo("#co-pulso",{{opacity:0,attr:{{"stroke-dashoffset":100}}}},{{opacity:1,attr:{{"stroke-dashoffset":-100}},duration:1.7,ease:"none"}},2.05);""")

# 4 apagao (11.15–18.7): cronômetro até 01:30, cidade apaga, 6 milhões / 9 horas, neve
bld, wins = [], {0: [], 1: [], 2: [], 3: []}
x = -20
while x < 1080:
    w = RNG.randint(110, 190); h = RNG.randint(320, 760); top = 1560 - h
    bld.append(f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="#101014"/>')
    for wy in range(top + 30, 1530, 52):
        for wx in range(x + 16, x + w - 30, 38):
            if RNG.random() < 0.62:
                wins[RNG.randint(0, 3)].append(f'<rect x="{wx}" y="{wy}" width="20" height="28"/>')
    x += w + RNG.randint(4, 18)
city = "".join(bld) + "".join(f'<g class="lz" id="lz{g}" fill="#ffd77a">{"".join(r)}</g>' for g, r in wins.items())
flakes = [(RNG.uniform(0, 1080), RNG.uniform(3, 9), RNG.uniform(2.2, 4.2), RNG.uniform(0, 3.0)) for _ in range(70)]
snow = "\n".join(f'      <div class="fk" id="fk{i}" style="left:{x:.0f}px;width:{s:.1f}px;height:{s:.1f}px"></div>' for i, (x, s, d, o) in enumerate(flakes))
snow_js = "\n      ".join(f'tl.fromTo("#fk{i}",{{y:{o*620-40:.0f}}},{{y:{o*620-40+1.75/d*1980:.0f},x:{(i%7-3)*14},duration:1.75,ease:"none"}},5.8);' for i, (x, s, d, o) in enumerate(flakes))
write("apagao", """    #ap-ceu { position: absolute; inset: 0; background: linear-gradient(180deg, #0a0c14 0%, #151a26 60%, #1c1e24 100%); }
    #ap-svg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    .lz rect { filter: none; }
    #ap-tag { top: 330px; font-size: 32px; color: rgba(255,255,255,.85); }
    #ap-timer { top: 380px; font-size: 200px; font-variant-numeric: tabular-nums; }
    #ap-n { top: 370px; font-size: 140px; }
    #ap-ns { top: 540px; }
    #ap-h { top: 660px; font-size: 140px; color: #fff; }
    #ap-hs { top: 810px; }
    .fk { position: absolute; top: 0; border-radius: 50%; background: rgba(255,255,255,.85); }""",
f"""    <div id="ap-w" class="full clip" data-start="0" data-duration="7.55" data-track-index="1">
      <div id="ap-ceu"></div>
      <svg id="ap-svg" viewBox="0 0 1080 1920">{city}<rect y="1560" width="1080" height="360" fill="#08080a"/></svg>
      <div id="ap-neve" class="full">
{snow}
      </div>
      <div class="shade"></div>
    </div>
    <div id="ap-tag" class="sub clip" data-start="0" data-duration="3.4" data-track-index="2">TEMPO ATÉ O APAGÃO</div>
    <div id="ap-timer" class="big clip" data-start="0" data-duration="3.4" data-track-index="3">00:00</div>
    <div id="ap-n" class="big clip" data-start="3.55" data-duration="4.0" data-track-index="4">0</div>
    <div id="ap-ns" class="sub clip" data-start="3.55" data-duration="4.0" data-track-index="5">PESSOAS NO ESCURO</div>
    <div id="ap-h" class="big clip" data-start="6.75" data-duration="0.8" data-track-index="6">9 HORAS</div>
    <div id="ap-hs" class="sub clip" data-start="6.75" data-duration="0.8" data-track-index="7">SEM LUZ, NO FRIO</div>""",
f"""tl.fromTo("#ap-svg",{{scale:1.0}},{{scale:1.07,duration:7.55,ease:"none",transformOrigin:"50% 80%"}},0);
      tl.fromTo("#ap-tag",{{opacity:0}},{{opacity:1,duration:0.3}},0.05);
      const t={{s:0}}, el=()=>document.querySelector("#ap-timer");
      const fmt=(s)=>{{const m=Math.floor(s/60), r=Math.floor(s%60); return String(m).padStart(2,"0")+":"+String(r).padStart(2,"0");}};
      tl.fromTo(t,{{s:0}},{{s:90,duration:1.3,ease:"power2.out",onUpdate:()=>{{el().textContent=fmt(t.s);}}}},0.15);
      tl.set("#ap-timer",{{textContent:"01:30"}},1.46);
      tl.fromTo("#ap-timer",{{scale:1}},{{scale:1.08,duration:0.1,yoyo:true,repeat:1}},1.46);
      // "desaba" (2.97): a cidade apaga em quatro ondas
      [0,1,2,3].forEach((g,i)=>tl.to("#lz"+g,{{opacity:0,duration:0.08,ease:"none"}},2.95+i*0.09));
      tl.to("#ap-tag, #ap-timer",{{opacity:0,duration:0.2}},3.2);
      const n={{v:0}}, ne=()=>document.querySelector("#ap-n");
      tl.fromTo("#ap-n",{{opacity:0,scale:1.25}},{{opacity:1,scale:1,duration:0.25,ease:"power3.out"}},3.6);
      tl.fromTo(n,{{v:0}},{{v:6,duration:0.7,ease:"power2.out",onUpdate:()=>{{ne().textContent=Math.round(n.v)+" MILHÕES";}}}},3.6);
      tl.set("#ap-n",{{textContent:"6 MILHÕES"}},4.31);
      tl.fromTo("#ap-ns",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.3}},4.4);
      tl.fromTo("#ap-neve",{{opacity:0}},{{opacity:1,duration:0.8}},5.9);
      {snow_js}
      tl.fromTo("#ap-h",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:0.22,ease:"power3.out"}},6.8);
      tl.fromTo("#ap-hs",{{opacity:0}},{{opacity:1,duration:0.2}},6.95);""")

# 5 aurora (18.7–22.3): mapa, aurora desce até Texas e Flórida
MAP = open(ROOT / "tools/mapa-eua.path").read()
write("aurora", """    #au-bg { position: absolute; inset: 0; background: radial-gradient(ellipse 120% 80% at 50% 35%, #2c3440 0%, #1a1f27 60%, #0e1116 100%); }
    #au-svg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    #au-svg .land { fill: #0e0d0c; stroke: #b5ad9f; stroke-width: 2; vector-effect: non-scaling-stroke; stroke-linejoin: round; }
    #au-aur { mix-blend-mode: screen; }
    #au-top { position: absolute; left: 0; width: 1080px; top: 330px; text-align: center; }
    #au-t1 { font-family: Montserrat, sans-serif; font-weight: 900; font-size: 104px; line-height: 1; color: #7dffb0; text-shadow: 0 6px 24px rgba(0,0,0,.6); }
    #au-t2 { display: block; margin-top: 10px; font-family: Oswald, sans-serif; font-weight: 500; font-size: 34px; letter-spacing: .22em; color: #fff; }
    .pin { position: absolute; left: 0; top: 0; }
    .pin .dot { position: absolute; left: -11px; top: -11px; width: 22px; height: 22px; border-radius: 50%; background: #fff; box-shadow: 0 0 0 6px rgba(120,255,170,.35); }
    .pin .ring { position: absolute; left: -40px; top: -40px; width: 80px; height: 80px; border-radius: 50%; border: 3px solid #7dffb0; }
    .pin .txt { position: absolute; left: 30px; top: -26px; white-space: nowrap; font-family: Oswald, sans-serif; font-weight: 600; font-size: 40px; letter-spacing: .05em; color: #fff; text-shadow: 0 2px 8px rgba(0,0,0,.85); }""",
f"""    <div id="au-bg" class="clip" data-start="0" data-duration="3.6" data-track-index="1"></div>
    <svg id="au-svg" class="clip" data-start="0" data-duration="3.6" data-track-index="2" viewBox="760 1230 620 1102" preserveAspectRatio="xMidYMid slice">
      <defs><linearGradient id="au-g" x1="0" y1="1" x2="0" y2="0">
        <stop offset="0" stop-color="#3dff8f" stop-opacity="0"/><stop offset="0.16" stop-color="#3dff8f" stop-opacity="0.6"/>
        <stop offset="0.3" stop-color="#2fd07a" stop-opacity="0.45"/><stop offset="0.65" stop-color="#d0405a" stop-opacity="0.35"/>
        <stop offset="1" stop-color="#d0405a" stop-opacity="0"/></linearGradient></defs>
      <path class="land" d="{MAP}"/>
      <rect id="au-aur" x="400" y="700" width="1400" height="700" fill="url(#au-g)"/>
    </svg>
    <div id="au-tx" class="pin clip" data-start="0" data-duration="3.6" data-track-index="3"><div class="ring"></div><div class="dot"></div><div class="txt">TEXAS</div></div>
    <div id="au-fl" class="pin clip" data-start="0" data-duration="3.6" data-track-index="3"><div class="ring"></div><div class="dot"></div><div class="txt">FLÓRIDA</div></div>
    <div id="au-top" class="clip" data-start="0" data-duration="3.6" data-track-index="4"><div id="au-t1">AURORA</div><span id="au-t2">NA NOITE DO APAGÃO</span></div>""",
"""const svg=()=>document.querySelector("#au-svg");
      const C={x:1060,y:1762}, cam={w:620};
      const pins={"#au-tx":[936.4,1686.0],"#au-fl":[1121.8,1709.5]};
      function vb(){ const w=cam.w, h=w*1920/1080, x0=C.x-w/2, y0=C.y-h/2, s=1080/w;
        svg().setAttribute("viewBox", x0+" "+y0+" "+w+" "+h);
        for (const k in pins) gsap.set(k,{x:(pins[k][0]-x0)*s, y:(pins[k][1]-y0)*s}); }
      tl.fromTo(cam,{w:620},{w:540,duration:3.6,ease:"power1.inOut",onUpdate:vb},0);
      vb();
      tl.fromTo("#au-top",{opacity:0,y:16},{opacity:1,y:0,duration:0.25},0.05);
      tl.fromTo("#au-aur",{attr:{y:760},opacity:0},{attr:{y:1110},opacity:1,duration:2.2,ease:"power1.inOut"},0.4);
      [["#au-tx",2.35],["#au-fl",3.05]].forEach(([p,t0])=>{
        tl.fromTo(p+" .dot",{scale:0},{scale:1,duration:0.3,ease:"back.out(2.5)"},t0);
        tl.fromTo(p+" .ring",{scale:0.3,opacity:1},{scale:1.6,opacity:0,duration:0.5,ease:"power2.out"},t0+0.05);
        tl.fromTo(p+" .txt",{opacity:0,x:-12},{opacity:1,x:0,duration:0.25,ease:"power3.out"},t0+0.08);
      });""")

# 7 ano2012 (24.9–30.9): Sol real (NASA SDO), 1989 → 2012, "= 1859"
write("ano2012", """    #an-vid { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }
    #an-eq { top: 660px; font-size: 150px; }
    #an-eqs { top: 820px; }""",
f"""    <video id="an-vid" class="clip" src="assets/video/sdo-sol-vai-volta.mp4" muted playsinline data-start="0" data-duration="6.0" data-track-index="1"></video>
    <div id="an-shade" class="shade clip" data-start="0" data-duration="6.0" data-track-index="2"></div>
    <div id="an-ano" class="reelbox clip" data-start="0" data-duration="6.0" data-track-index="3" style="top:440px"><div class="reelnum">{reel("an-d")}</div></div>
    {label("an-lbl", 1.55, 2.7, "23 DE JULHO", "EJEÇÃO DE MASSA CORONAL", top=650)}
    <div id="an-eq" class="big clip" data-start="4.3" data-duration="1.7" data-track-index="5">= 1859</div>
    <div id="an-eqs" class="sub clip" data-start="4.3" data-duration="1.7" data-track-index="6">FORÇA DE CARRINGTON</div>""",
f"""tl.fromTo("#an-vid",{{scale:1.0}},{{scale:1.12,duration:6.0,ease:"none"}},0);
      tl.fromTo("#an-ano",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.25}},0.05);
      {reel_js("an-d","[1,9,8,9]","[2,0,1,2]",0.2,1.5)}
      {label_js("an-lbl",1.95)}
      tl.to("#an-lbl",{{opacity:0,duration:0.2}},4.05);
      tl.fromTo("#an-eq",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:0.22,ease:"power3.out"}},4.32);
      tl.fromTo("#an-eqs",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.3}},4.5);""")

# 8 orbita (30.9–37.05): vista de cima; a erupção vai para o lado da STEREO-A.
# Uma semana antes, a rotação do Sol apontava a mesma região para a Terra.
stars = "".join(f'<circle cx="{RNG.uniform(0,1080):.0f}" cy="{RNG.uniform(0,1920):.0f}" r="{RNG.uniform(0.8,2.4):.1f}" fill="#fff" opacity="{RNG.uniform(0.25,0.9):.2f}"/>' for _ in range(160))
SX, SY, R = 540, 780, 290
import math
def on_orbit(deg):
    a = math.radians(deg); return SX + R * math.cos(a), SY + R * math.sin(a)
ex, ey = on_orbit(90)      # Terra: embaixo
stx, sty = on_orbit(90 - 121)  # STEREO-A ~121° à frente
write("orbita", """    #or-svg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    .otxt { font-family: Oswald, sans-serif; font-weight: 600; font-size: 34px; letter-spacing: .06em; fill: #fff; }
    #or-nota { position: absolute; left: 0; width: 1080px; top: 490px; text-align: center; font-family: Oswald, sans-serif; font-weight: 500; font-size: 28px; letter-spacing: .15em; color: rgba(255,255,255,.6); }""",
f"""    <div id="or-w" class="full clip" data-start="0" data-duration="6.15" data-track-index="1">
      <svg id="or-svg" viewBox="0 0 1080 1920">
        <defs>
          <radialGradient id="or-sol"><stop offset="0" stop-color="#fff6d0"/><stop offset=".45" stop-color="#ffb020"/><stop offset="1" stop-color="#ff6a00" stop-opacity="0"/></radialGradient>
          <radialGradient id="or-cme" cx="0" cy=".5" r="1"><stop offset="0" stop-color="#ffcf5a" stop-opacity=".85"/><stop offset="1" stop-color="#ff6a00" stop-opacity="0"/></radialGradient>
        </defs>
        <rect width="1080" height="1920" fill="#030306"/>{stars}
        <circle cx="{SX}" cy="{SY}" r="{R}" fill="none" stroke="rgba(255,255,255,.35)" stroke-width="3" stroke-dasharray="10 12"/>
        <g id="or-cme1" transform="translate({SX} {SY}) rotate(-31)"><path d="M0 0 L420 -130 Q 465 0 420 130 Z" fill="url(#or-cme)"/></g>
        <g id="or-cme2" transform="translate({SX} {SY}) rotate(90)" opacity="0"><path d="M0 0 L420 -130 Q 465 0 420 130 Z" fill="url(#or-cme)" stroke="#ff4d4d" stroke-width="4" stroke-dasharray="14 10"/></g>
        <circle cx="{SX}" cy="{SY}" r="120" fill="url(#or-sol)"/>
        <circle cx="{SX}" cy="{SY}" r="58" fill="#ffd25a"/>
        <g id="or-rot" transform="translate({SX} {SY})"><circle id="or-mancha" cx="0" cy="0" r="12" fill="#5a2600" transform="rotate(-31) translate(40 0)"/></g>
        <g id="or-terra"><circle cx="{ex:.0f}" cy="{ey:.0f}" r="26" fill="#3d7fe0" stroke="#bfe0ff" stroke-width="4"/>
          <text class="otxt" x="{ex-160:.0f}" y="{ey+12:.0f}">TERRA</text></g>
        <circle id="or-alvo" cx="{ex:.0f}" cy="{ey:.0f}" r="46" fill="none" stroke="#ff4d4d" stroke-width="6" opacity="0"/>
        <g id="or-stereo"><rect x="{stx-14:.0f}" y="{sty-14:.0f}" width="28" height="28" fill="#d8dde3"/><rect x="{stx-44:.0f}" y="{sty-6:.0f}" width="88" height="12" fill="#3a5a8a"/>
          <text class="otxt" x="{stx-60:.0f}" y="{sty+60:.0f}">STEREO-A</text></g>
      </svg>
    </div>
    {label("or-l1", 0.25, 1.6, "PASSOU LONGE", "A ERUPÇÃO SAIU PARA OUTRO LADO")}
    {label("or-l2", 1.95, 4.2, "UMA SEMANA ANTES…", "O SOL GIRA: A REGIÃO APONTAVA PRA CÁ")}
    <div id="or-nota" class="clip" data-start="0.3" data-duration="5.85" data-track-index="4">ESQUEMA FORA DE ESCALA</div>""",
f"""tl.fromTo("#or-svg",{{scale:1.0}},{{scale:1.05,duration:6.15,ease:"none"}},0);
      tl.fromTo("#or-cme1",{{scale:0.05,opacity:0,transformOrigin:"0px 0px"}},{{scale:1,opacity:1,duration:1.1,ease:"power2.out"}},0.2);
      tl.fromTo("#or-stereo",{{opacity:0.5}},{{opacity:1,duration:0.2,yoyo:true,repeat:3}},1.2);
      {label_js("or-l1",0.27)}
      tl.to("#or-l1",{{opacity:0,duration:0.15}},1.8);
      {label_js("or-l2",2.0)}
      tl.to("#or-cme1",{{opacity:0.25,duration:0.4}},2.1);
      // rotação do Sol "volta" uma semana: a mancha gira 121° até apontar para a Terra
      tl.fromTo("#or-rot",{{rotation:0,svgOrigin:"{SX} {SY}"}},{{rotation:121,svgOrigin:"{SX} {SY}",duration:1.6,ease:"power2.inOut"}},2.3);
      tl.fromTo("#or-cme2",{{opacity:0,scale:0.05,transformOrigin:"0px 0px"}},{{opacity:1,scale:1,duration:0.9,ease:"power2.out"}},4.4);
      tl.fromTo("#or-alvo",{{opacity:0,scale:1.6,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:0.3,ease:"power3.out"}},4.75);
      tl.to("#or-alvo",{{opacity:0.3,duration:0.15,yoyo:true,repeat:5}},5.1);""")

# 9 stereo (37.05–40.55): a sonda é atingida
stars2 = "".join(f'<circle cx="{RNG.uniform(0,1080):.0f}" cy="{RNG.uniform(0,1920):.0f}" r="{RNG.uniform(0.8,2.2):.1f}" fill="#fff" opacity="{RNG.uniform(0.2,0.8):.2f}"/>' for _ in range(140))
write("stereo", """    #st-svg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    #st-img { position: absolute; left: 190px; top: 560px; width: 700px; height: 653px; object-fit: contain; }
    #st-onda { position: absolute; left: -1400px; top: 0; width: 1400px; height: 1920px; background: radial-gradient(ellipse 60% 70% at 100% 50%, rgba(255,200,90,.35) 0%, rgba(255,120,20,.15) 35%, rgba(255,80,0,0) 70%); mix-blend-mode: screen; }
    #st-flash { position: absolute; inset: 0; background: #fff4d8; opacity: 0; }""",
f"""    <div id="st-w" class="full clip" data-start="0" data-duration="3.5" data-track-index="1">
      <svg id="st-svg" viewBox="0 0 1080 1920"><rect width="1080" height="1920" fill="#020205"/>{stars2}</svg>
      <img id="st-img" src="assets/img/stereo.png" alt="Sonda STEREO da NASA (modelo)" />
      <div id="st-onda"></div>
      <div id="st-flash"></div>
    </div>
    {label("st-lbl", 0.1, 3.4, "STEREO-A · NASA", "ATINGIDA EM CHEIO E INTACTA")}""",
f"""tl.fromTo("#st-img",{{scale:0.92,rotation:-4}},{{scale:1.04,rotation:3,duration:3.5,ease:"none"}},0);
      tl.fromTo("#st-onda",{{x:0}},{{x:2600,duration:1.6,ease:"power1.in"}},0.0);
      tl.fromTo("#st-flash",{{opacity:0}},{{opacity:0.5,duration:0.08}},0.6);
      tl.to("#st-flash",{{opacity:0,duration:0.4}},0.7);
      tl.to("#st-img",{{x:12,duration:0.04,yoyo:true,repeat:9,ease:"none"}},0.6);
      tl.set("#st-img",{{x:0}},1.0);
      {label_js("st-lbl",0.12)}""")

# 10 chance (40.55–46.3): Pete Riley, 10 anos, 12%
boxes = "".join(f'<div class="bx" id="bx{i}"></div>' for i in range(10))
write("chance", """    #ch-img { left: -900px; top: 0; width: 2910px; height: 1920px; opacity: .55; }
    #ch-anos { position: absolute; left: 140px; top: 560px; width: 800px; display: flex; gap: 12px; }
    .bx { flex: 1; height: 70px; border: 3px solid rgba(255,255,255,.8); border-radius: 6px; }
    #ch-anos-t { top: 650px; }
    #ch-pct { top: 760px; font-size: 230px; }""",
f"""    <div id="ch-w" class="full clip" data-start="0" data-duration="5.75" data-track-index="1"><img id="ch-img" class="cover" src="assets/img/aurora-trouvelot.jpg" alt="Aurora boreal, Trouvelot" /><div class="shade"></div></div>
    {label("ch-lbl", 0.3, 5.45, "PETE RILEY · 2012", "CHANCE DE UMA NOVA CARRINGTON")}
    <div id="ch-anos" class="clip" data-start="3.55" data-duration="2.2" data-track-index="3">{boxes}</div>
    <div id="ch-anos-t" class="sub clip" data-start="3.55" data-duration="2.2" data-track-index="4">EM 10 ANOS</div>
    <div id="ch-pct" class="big clip" data-start="4.6" data-duration="1.15" data-track-index="5">12%</div>""",
f"""tl.fromTo("#ch-img",{{scale:1.0,x:0}},{{scale:1.08,x:-60,duration:5.75,ease:"none"}},0);
      {label_js("ch-lbl",0.32)}
      tl.fromTo(".bx",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.2,stagger:0.05}},3.6);
      tl.fromTo("#ch-anos-t",{{opacity:0}},{{opacity:1,duration:0.25}},3.75);
      tl.fromTo("#ch-pct",{{opacity:0,scale:1.35}},{{opacity:1,scale:1,duration:0.22,ease:"power3.out"}},4.65);""")
print("ok")
