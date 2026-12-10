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

# 1 abertura (0–4.0)
write("abertura", """    #ab-img { left: -660px; top: 0; width: 2400px; height: 1920px; }""",
f"""    <div id="ab-w" class="full clip" data-start="0" data-duration="4.0" data-track-index="1"><img id="ab-img" class="cover" src="assets/img/panorama.jpg" alt="North End de Boston depois da onda de melaço, 1919" /><div class="shade"></div></div>
    <div id="ab-ano" class="reelbox clip" data-start="0" data-duration="1.75" data-track-index="2" style="top:470px"><div class="reelnum">{reel("ab-d")}</div></div>
    {label("ab-lbl", 1.6, 2.4, "A ONDA DE MELAÇO", "BOSTON · EUA · 1919")}""",
f"""tl.fromTo("#ab-img",{{scale:1.0,x:0}},{{scale:1.1,x:-40,duration:4.0,ease:"none"}},0);
      tl.fromTo("#ab-ano",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.25}},0);
      {reel_js("ab-d","[2,0,2,6]","[1,9,1,9]",0.1,1.3)}
      tl.to("#ab-ano",{{opacity:0,duration:0.2}},1.55);
      {label_js("ab-lbl",1.65)}""")

# 2 hora (4.0–6.4)
write("hora", """    #ho-img { left: -60px; top: -100px; width: 1200px; height: 2120px; opacity: .32; }
    #ho-dia { top: 560px; font-size: 170px; color: #fff; }
    #ho-h { top: 760px; font-size: 230px; }""",
"""    <div id="ho-w" class="full clip" data-start="0" data-duration="2.4" data-track-index="1"><img id="ho-img" class="cover" src="assets/img/globe.jpg" alt="Capa do Boston Daily Globe de 16 de janeiro de 1919" /><div class="shade"></div></div>
    <div id="ho-dia" class="big clip" data-start="0" data-duration="2.4" data-track-index="2">15 JAN</div>
    <div id="ho-h" class="big clip" data-start="1.05" data-duration="1.35" data-track-index="3">12:30</div>""",
"""tl.fromTo("#ho-img",{scale:1.0,y:0},{scale:1.08,y:-30,duration:2.4,ease:"none"},0);
      tl.fromTo("#ho-dia",{opacity:0,scale:1.25},{opacity:1,scale:1,duration:0.25,ease:"power3.out"},0.08);
      tl.fromTo("#ho-h",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:0.22,ease:"power3.out"},1.08);""")

# 3 tanque (6.4–11.35)
write("tanque", """    #tq-bg { left: -700px; top: 0; width: 2450px; height: 1920px; filter: blur(28px) brightness(.45); }
    #tq-foto { position: absolute; left: 170px; top: 660px; width: 740px; height: 580px; border: 14px solid #ece5d6; box-shadow: 0 30px 70px rgba(0,0,0,.7); overflow: hidden; }
    #tq-foto img { position: absolute; inset: 0; width: 100%; height: 100%; object-fit: cover; }
    #tq-num { top: 445px; font-size: 130px; }
    #tq-sub { top: 580px; }""",
f"""    <div id="tq-w" class="full clip" data-start="0" data-duration="4.95" data-track-index="1"><img id="tq-bg" class="cover" src="assets/img/tanque.jpg" alt="" /></div>
    <div id="tq-foto" class="clip" data-start="0" data-duration="4.95" data-track-index="2"><img id="tq-img" src="assets/img/tanque.jpg" alt="O tanque de melaço da Purity Distilling no North End" /></div>
    {label("tq-lbl", 0.25, 4.7, "O TANQUE DA PURITY", "COMMERCIAL ST. · 15 M DE ALTURA")}
    <div id="tq-num" class="big clip" data-start="1.7" data-duration="3.25" data-track-index="4">0</div>
    <div id="tq-sub" class="sub clip" data-start="1.7" data-duration="3.25" data-track-index="5">MILHÕES DE LITROS</div>""",
f"""tl.fromTo("#tq-bg",{{scale:1.0}},{{scale:1.08,duration:4.95,ease:"none"}},0);
      tl.fromTo("#tq-foto",{{opacity:0,y:40,rotation:-4}},{{opacity:1,y:0,rotation:-2,duration:0.45,ease:"power3.out"}},0);
      tl.fromTo("#tq-img",{{scale:1.0}},{{scale:1.12,duration:4.95,ease:"none"}},0);
      {label_js("tq-lbl",0.3)}
      const n={{v:0}}, el=()=>document.querySelector("#tq-num");
      tl.fromTo("#tq-num",{{opacity:0}},{{opacity:1,duration:0.2}},1.75);
      tl.fromTo(n,{{v:0}},{{v:8.7,duration:1.0,ease:"power2.out",onUpdate:()=>{{el().textContent=n.v.toFixed(1).replace(".",",");}}}},1.8);
      tl.set("#tq-num",{{textContent:"8,7"}},2.81);
      tl.fromTo("#tq-sub",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.3}},2.2);
      tl.to("#tq-foto",{{x:6,duration:0.05,yoyo:true,repeat:5,ease:"none"}},4.55);""")

# 4 rebites (11.35–13.4)
rivets = []
for c in range(5):
    for r in range(11):
        rivets.append((c, r))
riv_html = "\n".join(f'      <div class="rv" id="rv{c}_{r}" style="left:{150+c*190}px;top:{200+r*150}px"></div>' for c, r in rivets)
pops = [(2,5),(2,4),(2,6),(2,3),(2,7),(1,5),(3,5),(2,2),(2,8),(1,4),(3,6),(2,1),(2,9)]
pop_js = "\n      ".join(
    f'tl.to("#rv{c}_{r}",{{x:{(c-2)*160 + (1 if (c+r)%2 else -1)*260},y:{(r-5)*90-120},rotation:{(r*97)%360},scale:1.6,opacity:0,duration:0.5,ease:"power2.out"}},{0.25+i*0.09:.2f});\n'
    f'      tl.fromTo("#fl{i}",{{opacity:0,scale:0.3}},{{opacity:1,scale:1,duration:0.05}},{0.25+i*0.09:.2f}); tl.to("#fl{i}",{{opacity:0,duration:0.15}},{0.3+i*0.09:.2f});'
    for i, (c, r) in enumerate(pops))
fl_html = "\n".join(f'      <div class="fl" id="fl{i}" style="left:{150+c*190-60}px;top:{200+r*150-60}px"></div>' for i, (c, r) in enumerate(pops))
write("rebites", """    #rb-chapa { position: absolute; inset: -80px; background:
        repeating-linear-gradient(90deg, rgba(0,0,0,0) 0 188px, rgba(0,0,0,.45) 188px 192px),
        linear-gradient(160deg, #5d6166 0%, #3b3e42 45%, #2a2c2f 100%); }
    .rv { position: absolute; width: 46px; height: 46px; margin: -23px 0 0 -23px; border-radius: 50%; background: radial-gradient(circle at 35% 30%, #c9ccd0 0%, #7c8086 45%, #2b2d30 100%); box-shadow: 0 4px 8px rgba(0,0,0,.6); }
    .fl { position: absolute; width: 120px; height: 120px; border-radius: 50%; background: radial-gradient(circle, rgba(255,240,190,1) 0%, rgba(255,170,40,.7) 30%, rgba(255,120,0,0) 70%); mix-blend-mode: screen; opacity: 0; }
    #rb-fenda { position: absolute; left: 520px; top: 0; width: 40px; height: 1920px; background: linear-gradient(90deg, rgba(40,18,4,0), #2a1204 30%, #160902 50%, #2a1204 70%, rgba(40,18,4,0)); transform-origin: 50% 50%; }""",
f"""    <div id="rb-w" class="full clip" data-start="0" data-duration="2.05" data-track-index="1">
      <div id="rb-chapa"></div>
      <div id="rb-fenda"></div>
{riv_html}
{fl_html}
      <div class="shade"></div>
    </div>
    {label("rb-lbl", 0.1, 1.95, "O AÇO CEDE", "TANQUE ERGUIDO EM 1915")}""",
f"""tl.fromTo("#rb-chapa",{{scale:1.0}},{{scale:1.06,duration:2.05,ease:"none"}},0);
      tl.fromTo("#rb-fenda",{{scaleY:0,scaleX:0.4}},{{scaleY:1,scaleX:1.6,duration:1.4,ease:"power2.in"}},0.3);
      {pop_js}
      tl.to("#rb-w",{{x:14,duration:0.04,yoyo:true,repeat:21,ease:"none"}},0.25);
      tl.set("#rb-w",{{x:0}},1.2);
      {label_js("rb-lbl",0.12)}""")

# 5 onda (13.4–18.25) — escala: 1 m = 100 px, chão em y=1560
write("onda", """    #on-ceu { position: absolute; inset: 0; background: linear-gradient(180deg, #1b1d22 0%, #3a3a3c 70%, #4a4540 100%); }
    #on-svg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    #on-alt { position: absolute; left: 780px; top: 760px; width: 6px; height: 800px; background: #FFD400; transform-origin: 50% 100%; }
    #on-alt::before, #on-alt::after { content: ""; position: absolute; left: -20px; width: 46px; height: 6px; background: #FFD400; }
    #on-alt::before { top: 0; } #on-alt::after { bottom: 0; }
    #on-8 { position: absolute; left: 633px; top: 640px; width: 300px; text-align: center; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 110px; line-height: 1; color: #FFD400; text-shadow: 0 6px 30px rgba(0,0,0,.8); }
    #on-vel { top: 330px; font-size: 140px; }
    #on-vel-sub { top: 480px; }""",
"""    <div id="on-w" class="full clip" data-start="0" data-duration="4.85" data-track-index="1">
      <div id="on-ceu"></div>
      <svg id="on-svg" viewBox="0 0 1080 1920" xmlns="http://www.w3.org/2000/svg">
        <defs><linearGradient id="on-g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7a4513"/><stop offset=".35" stop-color="#4a2508"/><stop offset="1" stop-color="#1e0d02"/></linearGradient></defs>
        <g fill="#141416">
          <rect x="540" y="860" width="420" height="700"/>
          <g fill="#2b2b2e"><rect x="580" y="920" width="60" height="90"/><rect x="700" y="920" width="60" height="90"/><rect x="820" y="920" width="60" height="90"/><rect x="580" y="1110" width="60" height="90"/><rect x="700" y="1110" width="60" height="90"/><rect x="820" y="1110" width="60" height="90"/><rect x="580" y="1300" width="60" height="90"/><rect x="820" y="1300" width="60" height="90"/></g>
          <rect x="0" y="1035" width="1080" height="40"/>
          <rect x="60" y="1075" width="22" height="485"/><rect x="420" y="1075" width="22" height="485"/>
          <g transform="translate(470 1385)"><circle cx="0" cy="0" r="14"/><rect x="-14" y="16" width="28" height="80" rx="10"/><rect x="-12" y="92" width="10" height="83"/><rect x="2" y="92" width="10" height="83"/></g>
          <rect x="0" y="1560" width="1080" height="360" fill="#0c0c0d"/>
        </g>
        <g id="on-onda">
          <path fill="url(#on-g)" d="M-900 1560 L-900 900 C-700 820 -420 760 -170 770 C 0 778 120 830 150 905 C 170 960 120 1000 70 985 C 30 972 40 930 80 930 C 60 1040 140 1200 260 1330 C 330 1410 380 1490 420 1560 Z"/>
          <path fill="none" stroke="#a8682a" stroke-width="6" opacity=".55" d="M-880 905 C-680 830 -420 775 -170 785 C -10 792 100 840 130 905"/>
        </g>
      </svg>
      <div id="on-alt"></div>
      <div id="on-8">8 M</div>
    </div>
    <div id="on-vel" class="big clip" data-start="2.95" data-duration="1.9" data-track-index="2">56 KM/H</div>
    <div id="on-vel-sub" class="sub clip" data-start="2.95" data-duration="1.9" data-track-index="3">35 MILHAS POR HORA</div>""",
"""tl.fromTo("#on-onda",{x:-500,scaleY:0.35,transformOrigin:"50% 100%"},{x:300,scaleY:1,duration:1.3,ease:"power2.out"},0.1);
      tl.to("#on-onda",{x:560,duration:3.45,ease:"none"},1.4);
      tl.fromTo("#on-alt",{scaleY:0},{scaleY:1,duration:0.4,ease:"power3.out"},1.1);
      tl.fromTo("#on-8",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:0.22,ease:"power3.out"},1.2);
      tl.fromTo("#on-vel",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:0.22,ease:"power3.out"},3.0);
      tl.fromTo("#on-vel-sub",{opacity:0,y:12},{opacity:1,y:0,duration:0.3},3.2);
      tl.to("#on-w",{x:8,duration:0.05,yoyo:true,repeat:9,ease:"none"},3.0);
      tl.set("#on-w",{x:0},3.5);""")

# 6 destrocos (18.25–25.4)
write("destrocos", """    #de-i1 { left: -1000px; top: 0; width: 3090px; height: 1920px; }
    #de-i2 { left: -650px; top: 0; width: 2384px; height: 1920px; }
    #de-i3 { left: -1000px; top: 0; width: 3124px; height: 1920px; }""",
f"""    <div id="de-w1" class="full clip" data-start="0" data-duration="2.1" data-track-index="1"><img id="de-i1" class="cover" src="assets/img/wreck.jpg" alt="Destroços sob o trilho elevado depois da onda de melaço" /><div class="shade"></div></div>
    <div id="de-w2" class="full clip" data-start="1.95" data-duration="2.4" data-track-index="2"><img id="de-i2" class="cover" src="assets/img/el52.jpg" alt="Trilhos do trem elevado entortados pela onda" /><div class="shade"></div></div>
    <div id="de-w3" class="full clip" data-start="4.2" data-duration="2.95" data-track-index="3"><img id="de-i3" class="cover" src="assets/img/el31.jpg" alt="Commercial Street coberta de destroços e melaço" /><div class="shade"></div></div>
    {label("de-l1", 0.2, 1.85, "NORTH END", "DEPOIS DA ONDA")}
    {label("de-l2", 2.15, 2.05, "TREM ELEVADO", "ATLANTIC AVENUE · TRILHO TORCIDO")}
    {label("de-l3", 4.4, 2.75, "COMMERCIAL STREET", "FOTOS DO DIA DO DESASTRE")}""",
f"""tl.fromTo("#de-i1",{{scale:1.0,x:0}},{{scale:1.1,x:120,duration:2.1,ease:"none"}},0);
      tl.fromTo("#de-w2",{{opacity:0}},{{opacity:1,duration:0.15}},1.95);
      tl.fromTo("#de-i2",{{scale:1.12,y:0}},{{scale:1.0,y:-20,duration:2.4,ease:"none"}},1.95);
      tl.fromTo("#de-w3",{{opacity:0}},{{opacity:1,duration:0.15}},4.2);
      tl.fromTo("#de-i3",{{scale:1.0,x:0}},{{scale:1.1,x:-140,duration:2.95,ease:"none"}},4.2);
      {label_js("de-l1",0.22)}
      {label_js("de-l2",2.2)}
      {label_js("de-l3",4.45)}""")

# 7 vitimas (25.4–30.05)
write("vitimas", """    #vi-img { left: -100px; top: 0; width: 1280px; height: 1920px; opacity: .38; }
    #vi-21 { top: 340px; font-size: 230px; }
    #vi-21s { top: 580px; }
    #vi-150 { top: 690px; font-size: 200px; color: #fff; }
    #vi-150s { top: 900px; }""",
"""    <div id="vi-w" class="full clip" data-start="0" data-duration="4.65" data-track-index="1"><img id="vi-img" class="cover" src="assets/img/globe.jpg" alt="Capa do Boston Daily Globe sobre a explosão do tanque" /><div class="shade"></div></div>
    <div id="vi-21" class="big clip" data-start="0" data-duration="4.65" data-track-index="2">21</div>
    <div id="vi-21s" class="sub clip" data-start="0" data-duration="4.65" data-track-index="3">MORTOS</div>
    <div id="vi-150" class="big clip" data-start="2.1" data-duration="2.55" data-track-index="4">150</div>
    <div id="vi-150s" class="sub clip" data-start="2.1" data-duration="2.55" data-track-index="5">FERIDOS</div>""",
"""tl.fromTo("#vi-img",{scale:1.0,y:0},{scale:1.1,y:-60,duration:4.65,ease:"none"},0);
      tl.fromTo("#vi-21",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:0.25,ease:"power3.out"},0.05);
      tl.fromTo("#vi-21s",{opacity:0,y:12},{opacity:1,y:0,duration:0.3},0.9);
      tl.fromTo("#vi-150",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:0.25,ease:"power3.out"},2.15);
      tl.fromTo("#vi-150s",{opacity:0,y:12},{opacity:1,y:0,duration:0.3},3.6);""")

# 9 vazamento (32.9–37.8)
drips = [(70,60),(190,190),(330,100),(450,250),(540,120),(250,330)]
drip_html = "\n".join(f'      <div class="dr" id="dr{i}" style="left:{x}px;top:{y}px"></div>' for i,(x,y) in enumerate(drips))
drip_js = "\n      ".join(f'tl.fromTo("#dr{i}",{{scaleY:0}},{{scaleY:1,duration:1.6,ease:"power1.in"}},{0.45+i*0.32:.2f});' for i in range(len(drips)))
write("vazamento", """    #va-fundo { position: absolute; inset: 0; background: radial-gradient(ellipse 80% 60% at 50% 40%, #2a2724 0%, #0d0c0b 100%); }
    #va-tanque { position: absolute; left: 230px; top: 540px; width: 620px; height: 570px; border-radius: 6px 6px 0 0;
      background: repeating-linear-gradient(180deg, rgba(0,0,0,0) 0 104px, rgba(0,0,0,.35) 104px 108px),
        linear-gradient(90deg, #4d5155 0%, #9a9ea3 35%, #b5b9bd 45%, #6c7075 75%, #3a3d40 100%); overflow: hidden; }
    #va-teto { position: absolute; left: 230px; top: 470px; width: 620px; height: 80px; background: linear-gradient(90deg, #3e4245, #8d9196 45%, #3a3d40); clip-path: polygon(0 100%, 50% 0, 100% 100%); }
    .dr { position: absolute; width: 16px; height: 260px; border-radius: 8px; background: linear-gradient(180deg, #2a1204, #6b3a10 60%, #3a1a05); transform-origin: 50% 0; }
    #va-tinta { position: absolute; inset: 0; background: linear-gradient(90deg, #2f1a0b 0%, #5b3418 40%, #6a3f1e 50%, #3d220f 100%); }
    #va-chao { position: absolute; left: 0; top: 1110px; width: 1080px; height: 810px; background: #0a0908; }""",
f"""    <div id="va-w" class="full clip" data-start="0" data-duration="4.9" data-track-index="1">
      <div id="va-fundo"></div>
      <div id="va-teto"></div>
      <div id="va-tanque">
{drip_html}
        <div id="va-tinta"></div>
      </div>
      <div id="va-chao"></div>
    </div>
    {label("va-l1", 0.5, 2.6, "VAZAVA DESDE 1915", "CRIANÇAS COLHIAM O MELAÇO", top=330)}
    {label("va-l2", 3.15, 1.75, "A SOLUÇÃO DA EMPRESA", "PINTAR O TANQUE DE MARROM", top=330)}""",
f"""{drip_js.replace(chr(10)+'      ', chr(10)+'      ')}
      tl.fromTo("#va-tinta",{{clipPath:"inset(0 0 100% 0)"}},{{clipPath:"inset(0 0 0% 0)",duration:0.9,ease:"power1.inOut"}},3.1);
      tl.fromTo("#va-tanque, #va-teto",{{scale:1.0}},{{scale:1.06,duration:4.9,ease:"none",transformOrigin:"50% 100%"}},0);
      {label_js("va-l1",0.55)}
      tl.to("#va-l1",{{opacity:0,duration:0.15}},2.95);
      {label_js("va-l2",3.2)}""")

# 10 cola (37.8–44.3)
write("cola", """    #co-img { left: -840px; top: 0; width: 2750px; height: 1920px; }
    #co-termo { position: absolute; left: 830px; top: 320px; width: 70px; height: 560px; }
    #co-tubo { position: absolute; left: 17px; top: 0; width: 36px; height: 480px; border-radius: 18px; background: rgba(255,255,255,.16); border: 3px solid rgba(255,255,255,.7); overflow: hidden; }
    #co-merc { position: absolute; left: 0; bottom: 0; width: 100%; height: 100%; background: #e0452b; transform-origin: 50% 100%; }
    #co-bulbo { position: absolute; left: 0; top: 460px; width: 70px; height: 70px; border-radius: 50%; background: #e0452b; border: 3px solid rgba(255,255,255,.7); }
    #co-big { top: 910px; font-size: 96px; }
    #co-sub { top: 1020px; font-size: 30px; }""",
f"""    <div id="co-w" class="full clip" data-start="0" data-duration="6.5" data-track-index="1"><img id="co-img" class="cover" src="assets/img/el23.jpg" alt="Rua tomada pelo melaço ao lado do trem elevado" /><div class="shade"></div></div>
    {label("co-lbl", 0.3, 6.2, "A NOITE CAIU", "O MELAÇO ESFRIOU")}
    <div id="co-termo" class="clip" data-start="0.3" data-duration="6.2" data-track-index="3"><div id="co-tubo"><div id="co-merc"></div></div><div id="co-bulbo"></div></div>
    <div id="co-big" class="big clip" data-start="2.85" data-duration="3.65" data-track-index="4">3× MAIS GROSSO</div>
    <div id="co-sub" class="sub clip" data-start="2.85" data-duration="3.65" data-track-index="5">DE 10 °C PARA 0 °C · HARVARD, 2016</div>""",
f"""tl.fromTo("#co-img",{{scale:1.0,x:0}},{{scale:1.1,x:100,duration:6.5,ease:"none"}},0);
      {label_js("co-lbl",0.35)}
      tl.fromTo("#co-termo",{{opacity:0}},{{opacity:1,duration:0.3}},0.3);
      tl.fromTo("#co-merc",{{scaleY:0.75}},{{scaleY:0.2,duration:1.4,ease:"power2.inOut"}},1.7);
      tl.to("#co-merc, #co-bulbo",{{backgroundColor:"#3f8fd8",duration:1.4,ease:"power2.inOut"}},1.7);
      tl.fromTo("#co-big",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:0.25,ease:"power3.out"}},2.9);
      tl.fromTo("#co-sub",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.3}},3.3);""")

# 11 cheiro (44.3–48.4)
write("cheiro", """    #ch-img { left: -530px; top: 0; width: 2145px; height: 1920px; }
    #ch-big { top: 920px; font-size: 110px; }
    #ch-escuro { position: absolute; inset: 0; background: rgba(0,0,0,.5); }""",
f"""    <div id="ch-w" class="full clip" data-start="0" data-duration="4.1" data-track-index="1"><img id="ch-img" class="cover" src="assets/img/marker.jpg" alt="Placa histórica sobre a onda de melaço em Boston" /><div class="shade"></div><div id="ch-escuro"></div></div>
    {label("ch-lbl", 0.2, 3.9, "NO LOCAL, HOJE", "PLACA NA COMMERCIAL STREET")}
    <div id="ch-big" class="big clip" data-start="3.05" data-duration="1.05" data-track-index="3">POR DÉCADAS</div>""",
f"""tl.fromTo("#ch-img",{{scale:1.12,x:0}},{{scale:1.0,x:-30,duration:4.1,ease:"none"}},0);
      {label_js("ch-lbl",0.25)}
      tl.fromTo("#ch-big",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:0.22,ease:"power3.out"}},3.1);""")
print("ok")
