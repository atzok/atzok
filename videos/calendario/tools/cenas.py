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


# ---------------------------------------------------------------- 1 abertura (0–5.45)
write("abertura", """    #ab-img { left: -176px; top: 0; width: 1433px; height: 1920px; }""",
f"""    <div id="ab-w" class="full clip" data-start="0" data-duration="5.45" data-track-index="1"><img id="ab-img" class="cover" src="assets/img/teresa.jpg" alt="Santa Teresa de Jesus, Museu do Prado" /><div class="shade"></div></div>
    <div id="ab-ano" class="reelbox clip" data-start="0" data-duration="3.45" data-track-index="2" style="top:470px"><div class="reelnum">{reel("ab-d")}</div></div>
    {label("ab-lbl", 3.4, 2.05, "ALBA DE TORMES · ESPANHA", "4 DE OUTUBRO DE 1582")}""",
f"""tl.fromTo("#ab-img",{{scale:1.12,y:-40}},{{scale:1.02,y:0,duration:5.45,ease:"none"}},0);
      tl.fromTo("#ab-ano",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.25}},0);
      {reel_js("ab-d","[2,0,2,6]","[1,5,8,2]",0.2,2.4)}
      tl.to("#ab-ano",{{opacity:0,duration:0.2}},3.2);
      {label_js("ab-lbl",3.45)}""")

# ---------------------------------------------------------------- 2 pulo (5.45–11.9): outubro de 1582
# 1/10/1582 (juliano) caiu numa segunda; semana começando no domingo
cells, x0, y0, cw, ch = [], 105, 470, 124, 96
for d in range(1, 32):
    i = d  # domingo=0, segunda=1
    col, row = i % 7, i // 7
    cls = "dd" + (" some" if 5 <= d <= 14 else "") + (" d4" if d == 4 else "") + (" d15" if d == 15 else "")
    cells.append(f'<div id="pu-d{d}" class="{cls}" style="left:{x0+col*cw}px;top:{y0+row*ch}px">{d}</div>')
semana = "".join(f'<div class="ds" style="left:{x0+i*cw}px">{s}</div>' for i, s in enumerate("DSTQQSS"))
write("pulo", """    #pu-bg { position: absolute; inset: 0; background: radial-gradient(ellipse 90% 60% at 50% 40%, #2a251f 0%, #12100e 70%, #0b0a09 100%); }
    #pu-folha { position: absolute; left: 70px; top: 300px; width: 940px; height: 760px; background: #e8dcc2; border-radius: 10px; box-shadow: 0 30px 80px rgba(0,0,0,.7); }
    #pu-tit { position: absolute; left: 70px; top: 330px; width: 940px; text-align: center; font-family: Oswald, sans-serif; font-weight: 600; font-size: 64px; letter-spacing: .14em; color: #2a2118; }
    .ds { position: absolute; top: 420px; width: 124px; text-align: center; font-family: Oswald, sans-serif; font-weight: 600; font-size: 30px; color: #8a1f16; }
    .dd { position: absolute; width: 124px; height: 96px; line-height: 96px; text-align: center; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 52px; color: #2a2118; }
    .ring { position: absolute; width: 104px; height: 84px; border: 6px solid #b3261e; border-radius: 50%; }
    #pu-r4 { left: 611px; top: 476px; }
    #pu-r15 { left: 239px; top: 668px; }
    #pu-dez { top: 600px; font-size: 230px; }
    #pu-dez-t { top: 840px; font-size: 52px; }""",
f"""    <div id="pu-w" class="full clip" data-start="0" data-duration="6.45" data-track-index="1"><div id="pu-bg"></div>
      <div id="pu-folha"></div><div id="pu-tit">OUTUBRO · 1582</div>{semana}{"".join(cells)}
      <div id="pu-r4" class="ring"></div><div id="pu-r15" class="ring"></div></div>
    <div id="pu-dez" class="big clip" data-start="5.0" data-duration="1.45" data-track-index="2">10 DIAS</div>
    <div id="pu-dez-t" class="sub clip" data-start="5.2" data-duration="1.25" data-track-index="3">SUMIRAM</div>""",
f"""tl.fromTo("#pu-w",{{scale:1.04}},{{scale:1,duration:6.45,ease:"none"}},0);
      tl.fromTo("#pu-folha, #pu-tit, .ds, .dd",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.4,ease:"power3.out"}},0);
      tl.fromTo("#pu-r4",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:0.25,ease:"power3.out"}},0.15);
      tl.fromTo("#pu-r15",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:0.25,ease:"power3.out"}},1.1);
      tl.to(".some",{{color:"#b3261e",duration:0.2,stagger:0.04}},2.3);
      tl.to(".some",{{y:-260,rotation:-25,opacity:0,duration:0.55,stagger:0.05,ease:"power2.in"}},4.45);
      tl.to("#pu-folha, #pu-tit, .ds, .dd, .ring",{{opacity:0.25,duration:0.3}},5.0);
      tl.fromTo("#pu-dez",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:0.25,ease:"power3.out"}},5.02);
      tl.fromTo("#pu-dez-t",{{opacity:0}},{{opacity:1,duration:0.25}},5.2);""")

# ---------------------------------------------------------------- 3 minutos (11.9–21.0)
write("minutos", """    #mi-img { left: -271px; top: 0; width: 1623px; height: 1920px; }
    #mi-11 { top: 560px; font-size: 200px; }
    #mi-11t { top: 780px; }
    #mi-ja { top: 530px; } #mi-jn { top: 585px; font-size: 120px; color: #fff; }
    #mi-sa { top: 740px; } #mi-sn { top: 795px; font-size: 96px; color: #fff; }
    #mi-dif { top: 930px; font-size: 110px; }""",
f"""    <div id="mi-w" class="full clip" data-start="0" data-duration="9.1" data-track-index="1"><img id="mi-img" class="cover" src="assets/img/cesar.jpg" alt="Busto de Júlio César" /><div class="shade"></div></div>
    <div id="mi-11" class="big clip" data-start="0.75" data-duration="1.85" data-track-index="2">11 MIN</div>
    <div id="mi-11t" class="sub clip" data-start="0.9" data-duration="1.7" data-track-index="3">A CULPA</div>
    {label("mi-lbl", 2.65, 6.45, "JÚLIO CÉSAR · 46 a.C.", "CALENDÁRIO JULIANO")}
    <div id="mi-ja" class="sub clip" data-start="3.7" data-duration="5.4" data-track-index="4">ANO DO CALENDÁRIO</div>
    <div id="mi-jn" class="big clip" data-start="3.7" data-duration="5.4" data-track-index="5">365d 6h</div>
    <div id="mi-sa" class="sub clip" data-start="6.85" data-duration="2.25" data-track-index="6">ANO DO SOL</div>
    <div id="mi-sn" class="big clip" data-start="6.85" data-duration="2.25" data-track-index="7">365d 5h 49min</div>
    <div id="mi-dif" class="big clip" data-start="7.4" data-duration="1.7" data-track-index="8">+11 MIN</div>""",
f"""tl.fromTo("#mi-img",{{scale:1.0,x:0}},{{scale:1.1,x:-40,duration:9.1,ease:"none"}},0);
      tl.fromTo("#mi-11",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:0.25,ease:"power3.out"}},0.78);
      tl.fromTo("#mi-11t",{{opacity:0}},{{opacity:1,duration:0.25}},0.9);
      tl.to("#mi-11, #mi-11t",{{opacity:0,duration:0.2}},2.4);
      {label_js("mi-lbl",2.68)}
      tl.fromTo("#mi-ja, #mi-jn",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3,stagger:0.08,ease:"power3.out"}},3.72);
      tl.fromTo("#mi-sa, #mi-sn",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3,stagger:0.08,ease:"power3.out"}},6.88);
      tl.fromTo("#mi-dif",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:0.25,ease:"power3.out"}},7.42);""")

# ---------------------------------------------------------------- 4 acumulo (21.0–25.9)
write("acumulo", """    #ac-img { left: -271px; top: 0; width: 1623px; height: 1920px; opacity: .35; }
    #ac-de { top: 430px; }
    #ac-ig { top: 660px; font-size: 140px; color: #fff; }
    #ac-dez { top: 790px; font-size: 200px; }
    #ac-pa { top: 1010px; color: #FFD400; }""",
f"""    <div id="ac-w" class="full clip" data-start="0" data-duration="4.9" data-track-index="1"><img id="ac-img" class="cover" src="assets/img/cesar.jpg" alt="" /><div class="shade"></div></div>
    <div id="ac-de" class="sub clip" data-start="0" data-duration="4.9" data-track-index="2">DE 46 a.C. ATÉ</div>
    <div id="ac-ano" class="reelbox clip" data-start="0" data-duration="4.9" data-track-index="3" style="top:490px"><div class="reelnum">{reel("ac-d")}</div></div>
    <div id="ac-ig" class="big clip" data-start="1.85" data-duration="3.05" data-track-index="4">=</div>
    <div id="ac-dez" class="big clip" data-start="2.15" data-duration="2.75" data-track-index="5">10 DIAS</div>
    <div id="ac-pa" class="sub clip" data-start="3.2" data-duration="1.7" data-track-index="6">A PÁSCOA FORA DO LUGAR</div>""",
f"""tl.fromTo("#ac-img",{{scale:1.1,x:-40}},{{scale:1.16,x:-70,duration:4.9,ease:"none"}},0);
      tl.fromTo("#ac-de, #ac-ano",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.25}},0);
      {reel_js("ac-d","[0,0,4,6]","[1,5,8,2]",0.3,1.6)}
      tl.fromTo("#ac-ig",{{opacity:0}},{{opacity:1,duration:0.2}},1.85);
      tl.fromTo("#ac-dez",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:0.25,ease:"power3.out"}},2.2);
      tl.fromTo("#ac-pa",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},3.22);""")

# ---------------------------------------------------------------- 5 papa (25.9–31.95)
write("papa", """    #pp-img { left: -260px; top: 0; width: 1601px; height: 1920px; }
    .cd { position: absolute; top: 560px; width: 320px; height: 380px; background: #e8dcc2; border-radius: 12px; box-shadow: 0 24px 60px rgba(0,0,0,.7); text-align: center; overflow: hidden; }
    .cd b { display: block; height: 90px; line-height: 90px; background: #8a1f16; color: #fff; font-family: Oswald, sans-serif; font-weight: 600; font-size: 40px; letter-spacing: .12em; }
    .cd span { display: block; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 210px; line-height: 290px; color: #2a2118; }
    #pp-c4 { left: 110px; } #pp-c15 { left: 650px; }
    #pp-seta { position: absolute; left: 440px; top: 700px; width: 200px; height: 100px; }""",
f"""    <div id="pp-w" class="full clip" data-start="0" data-duration="6.05" data-track-index="1"><img id="pp-img" class="cover" src="assets/img/gregorio.jpg" alt="Papa Gregório XIII, por Lavinia Fontana" /><div class="shade"></div></div>
    {label("pp-lbl", 0.7, 5.35, "PAPA GREGÓRIO XIII", "BULA INTER GRAVISSIMAS · 1582")}
    <div id="pp-c4" class="cd clip" data-start="3.05" data-duration="3.0" data-track-index="2"><b>QUINTA</b><span>4</span></div>
    <svg id="pp-seta" class="clip" data-start="4.0" data-duration="2.05" data-track-index="3" viewBox="0 0 200 100"><path id="pp-seta-p" d="M10 50 H170 M140 18 L180 50 L140 82" fill="none" stroke="#FFD400" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/></svg>
    <div id="pp-c15" class="cd clip" data-start="4.6" data-duration="1.45" data-track-index="4"><b>SEXTA</b><span id="pp-15">15</span></div>""",
f"""tl.fromTo("#pp-img",{{scale:1.0,y:0}},{{scale:1.08,y:-30,duration:6.05,ease:"none"}},0);
      {label_js("pp-lbl",0.72)}
      tl.fromTo("#pp-c4",{{opacity:0,y:30,rotation:-4}},{{opacity:1,y:0,rotation:-3,duration:0.3,ease:"power3.out"}},3.08);
      tl.fromTo("#pp-seta",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:0.3,ease:"power3.out"}},4.1);
      tl.fromTo("#pp-c15",{{opacity:0,y:30,rotation:5}},{{opacity:1,y:0,rotation:3,duration:0.3,ease:"power3.out"}},4.63);
      tl.fromTo("#pp-15",{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:0.22,ease:"power3.out"}},5.42);""")

# ---------------------------------------------------------------- 7 inglaterra (34.3–40.9)
write("inglaterra", """    #in-img { left: -724px; top: 0; width: 2528px; height: 1920px; }
    #in-ano { top: 560px; font-size: 220px; }
    #in-det { position: absolute; left: 190px; top: 450px; width: 700px; height: 515px; border: 8px solid #e8dcc2; box-shadow: 0 30px 80px rgba(0,0,0,.8); overflow: hidden; }
    #in-det img { position: absolute; left: 0; top: 0; width: 700px; height: 515px; }
    #in-tr { top: 380px; font-size: 34px; letter-spacing: .12em; color: #FFD400; }
    #in-menos { top: 985px; font-size: 110px; }""",
f"""    <div id="in-w" class="full clip" data-start="0" data-duration="6.6" data-track-index="1"><img id="in-img" class="cover" src="assets/img/hogarth.jpg" alt="An Election Entertainment, William Hogarth" /><div class="shade"></div></div>
    {label("in-lbl", 1.5, 3.0, "INGLATERRA · 1752", "HOGARTH, 'UMA ELEIÇÃO', 1755")}
    <div id="in-ano" class="big clip" data-start="2.8" data-duration="1.75" data-track-index="2">1752</div>
    <div id="in-det" class="clip" data-start="4.55" data-duration="2.05" data-track-index="3"><img id="in-det-img" src="assets/img/hogarth-faixa.jpg" alt="Detalhe: Give us our Eleven Days" /></div>
    <div id="in-tr" class="sub clip" data-start="4.8" data-duration="1.8" data-track-index="4">“DEVOLVAM NOSSOS ONZE DIAS”</div>
    <div id="in-menos" class="big clip" data-start="5.4" data-duration="1.2" data-track-index="5">−11 DIAS</div>""",
f"""tl.fromTo("#in-img",{{scale:1.0,x:0,y:0}},{{scale:1.15,x:-160,y:-120,duration:6.6,ease:"none"}},0);
      {label_js("in-lbl",1.55)}
      tl.fromTo("#in-ano",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:0.25,ease:"power3.out"}},2.82);
      tl.to("#in-ano",{{opacity:0,duration:0.2}},4.35);
      tl.fromTo("#in-det",{{opacity:0,scale:0.85}},{{opacity:1,scale:1,duration:0.35,ease:"power3.out"}},4.57);
      tl.fromTo("#in-det-img",{{scale:1.0}},{{scale:1.12,duration:2.05,ease:"none",transformOrigin:"55% 50%"}},4.55);
      tl.fromTo("#in-tr",{{opacity:0}},{{opacity:1,duration:0.3}},4.85);
      tl.fromTo("#in-menos",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:0.22,ease:"power3.out"}},5.42);""")

# ---------------------------------------------------------------- 8 russia (40.9–46.75)
write("russia", """    #ru-bg { left: -760px; top: 0; width: 2600px; height: 1920px; filter: blur(18px) brightness(.45); }
    #ru-foto { position: absolute; left: 100px; top: 460px; width: 880px; height: 650px; border: 8px solid #e8dcc2; box-shadow: 0 30px 80px rgba(0,0,0,.8); overflow: hidden; }
    #ru-foto img { position: absolute; left: 0; top: 0; width: 880px; height: 650px; object-fit: cover; }
    #ru-leg { position: absolute; left: 100px; top: 420px; width: 880px; font-family: Oswald, sans-serif; font-weight: 500; font-size: 28px; letter-spacing: .12em; color: rgba(255,255,255,.8); }
    #ru-datas { position: absolute; left: 140px; top: 820px; width: 800px; height: 240px; background: rgba(10,9,8,.82); border-radius: 14px; }
    .dt { position: absolute; top: 40px; width: 400px; text-align: center; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 96px; line-height: 1; color: #fff; }
    .dt small { display: block; margin-top: 14px; font-family: Oswald, sans-serif; font-weight: 500; font-size: 28px; letter-spacing: .14em; color: rgba(255,255,255,.75); }
    #ru-out { left: 0; } #ru-nov { left: 400px; color: #FFD400; }""",
f"""    <div id="ru-w" class="full clip" data-start="0" data-duration="5.85" data-track-index="1"><img id="ru-bg" class="cover" src="assets/img/inverno.jpg" alt="" /></div>
    {label("ru-lbl", 0.1, 5.75, "RÚSSIA · 1918", "ADOTA O CALENDÁRIO GREGORIANO", top=250)}
    <div id="ru-leg" class="clip" data-start="0.2" data-duration="5.65" data-track-index="2">PALÁCIO DE INVERNO · PETROGRADO, 1917</div>
    <div id="ru-foto" class="clip" data-start="0.2" data-duration="5.65" data-track-index="3"><img id="ru-img" src="assets/img/inverno.jpg" alt="Palácio de Inverno após a tomada, 1917" /></div>
    <div id="ru-datas" class="clip" data-start="3.85" data-duration="2.0" data-track-index="4">
      <div id="ru-out" class="dt">25 OUT<small>CALENDÁRIO RUSSO</small></div>
      <div id="ru-nov" class="dt">7 NOV<small>NO RESTO DO MUNDO</small></div></div>""",
f"""tl.fromTo("#ru-bg",{{scale:1.0}},{{scale:1.08,duration:5.85,ease:"none"}},0);
      {label_js("ru-lbl",0.12)}
      tl.fromTo("#ru-foto, #ru-leg",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.4,ease:"power3.out"}},0.2);
      tl.fromTo("#ru-img",{{scale:1.0}},{{scale:1.1,duration:5.65,ease:"none"}},0.2);
      tl.fromTo("#ru-datas",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.25,ease:"power3.out"}},3.87);
      tl.fromTo("#ru-nov",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:0.22,ease:"power3.out"}},5.17);""")
print("ok")
