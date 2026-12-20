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
def estrelas(n, ymax, seed=3):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(0,1080):.0f}" cy="{r.uniform(0,ymax):.0f}" r="{r.uniform(0.8,2.4):.1f}" fill="#fff" opacity="{r.uniform(.3,.9):.2f}"/>' for _ in range(n))

NAVIO = 'src="assets/img/santamaria.jpg" alt="A Santa Maria no mar, Michael Zeno Diemer"'
MAPA = 'src="assets/img/toscanelli.jpg" alt="O Atlântico segundo Toscanelli, 1474 (reconstituição de Bartholomew)"'
# mapa em coordenadas da imagem (1280×782), exibido em escala 1.2
MS, ML, MT = 1.2, -354, 300
CAN, CIP, BAH = (1050, 445), (370, 520), (595, 455)
def mapa_box(id_, extra_svg):
    return (f'<div id="{id_}" style="position:absolute;left:{ML}px;top:{MT}px;width:{1280*MS:.0f}px;height:{782*MS:.0f}px">'
            f'<img style="position:absolute;inset:0;width:100%;height:100%" {MAPA} />'
            f'<svg viewBox="0 0 1280 782" style="position:absolute;inset:0;width:100%;height:100%;overflow:visible">{extra_svg}</svg></div>')
def arco(a, b, lift):
    mx, my = (a[0]+b[0])/2, min(a[1], b[1]) - lift
    return f"M {a[0]} {a[1]} Q {mx} {my} {b[0]} {b[1]}"
def pin(id_, p, cor="#FFD400"):
    return f'<g id="{id_}"><circle cx="{p[0]}" cy="{p[1]}" r="16" fill="none" stroke="{cor}" stroke-width="4"/><circle cx="{p[0]}" cy="{p[1]}" r="8" fill="{cor}"/></g>'
def pin_js(id_, p, at):
    return f'tl.fromTo("#{id_}",{{scale:0,svgOrigin:"{p[0]} {p[1]}"}},{{scale:1,duration:0.3,ease:"back.out(2.5)"}},{at});'

# ---------------------------------------------------------------- capa (0–0.6, sobreposta)
write("capa", """    #cp-img { left: -888px; top: 0; width: 2856px; height: 1920px; }
    #cp-sh { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(0,0,0,.65) 0%, rgba(0,0,0,.2) 50%, rgba(0,0,0,.7) 100%); }
    #cp-selo { position: absolute; left: 190px; top: 290px; width: 700px; height: 84px; border-radius: 42px; background: rgba(10,9,8,.85); border: 3px solid #FFD400; }
    #cp-selo img { position: absolute; left: 10px; top: 7px; width: 64px; height: 64px; }
    #cp-selo span { position: absolute; left: 90px; top: 0; line-height: 78px; font-family: Oswald, sans-serif; font-weight: 600; font-size: 34px; letter-spacing: .1em; color: #fff; }
    #cp-a { top: 440px; font-size: 94px; color: #fff; }
    #cp-b { top: 550px; font-size: 88px; }
    #cp-c { top: 680px; font-size: 44px; }""",
f"""    <div id="cp-w" class="full clip" data-start="0" data-duration="0.6" data-track-index="1"><img id="cp-img" class="cover" {NAVIO} /><div id="cp-sh"></div>
      <div id="cp-selo"><img src="assets/img/moeda.png" alt="" /><span>CURIOSIDADES HISTÓRICAS · #09</span></div>
      <div id="cp-a" class="big">O ERRO QUE</div>
      <div id="cp-b" class="big">ENGANOU COLOMBO</div>
      <div id="cp-c" class="sub">PARTE 2</div></div>""",
"""tl.fromTo("#cp-img",{scale:1.0},{scale:1.02,duration:0.6,ease:"none"},0);
      tl.to("#cp-w",{opacity:0,duration:0.12},0.48);""")

# ---------------------------------------------------------------- 1 gancho (0–4.85)
write("gancho", """    #ga-img { left: -888px; top: 0; width: 2856px; height: 1920px; }
    #ga-c { top: 470px; font-size: 44px; }
    #ga-r { top: 535px; font-size: 104px; color: #fff; }
    #ga-x { position: absolute; left: 120px; top: 582px; width: 840px; height: 14px; background: #e0463a; transform-origin: 0 50%; box-shadow: 0 4px 16px rgba(0,0,0,.6); }
    #ga-t { top: 500px; font-size: 100px; color: #fff; }
    #ga-s { top: 620px; font-size: 120px; }""",
f"""    <div id="ga-w" class="full clip" data-start="0" data-duration="4.85" data-track-index="1"><img id="ga-img" class="cover" {NAVIO} /><div class="shade"></div></div>
    <div id="ga-c" class="sub clip" data-start="0.5" data-duration="2.15" data-track-index="2">COLOMBO NÃO PROVOU QUE A</div>
    <div id="ga-r" class="big clip" data-start="0.6" data-duration="2.05" data-track-index="3">TERRA REDONDA</div>
    <div id="ga-x" class="clip" data-layout-allow-occlusion data-start="1.9" data-duration="0.75" data-track-index="4"></div>
    <div id="ga-t" class="big clip" data-start="2.7" data-duration="2.15" data-track-index="5">TODO MUNDO</div>
    <div id="ga-s" class="big clip" data-start="3.85" data-duration="1.0" data-track-index="6">JÁ SABIA</div>""",
"""tl.fromTo("#ga-img",{scale:1.0,x:0},{scale:1.1,x:40,duration:4.85,ease:"none"},0);
      tl.fromTo("#ga-c",{opacity:0},{opacity:1,duration:0.2},0.5);
      tl.fromTo("#ga-r",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:0.25,ease:"power3.out"},0.62);
      tl.fromTo("#ga-x",{scaleX:0},{scaleX:1,duration:0.3,ease:"power2.out"},1.9);
      tl.fromTo("#ga-t",{opacity:0,y:20},{opacity:1,y:0,duration:0.25,ease:"power3.out"},2.72);
      tl.fromTo("#ga-s",{opacity:0,scale:1.4},{opacity:1,scale:1,duration:0.22,ease:"power3.out"},3.87);""")

# ---------------------------------------------------------------- 2 erro (4.85–7.8)
write("erro", """    #er-img { left: -700px; top: 0; width: 3143px; height: 1920px; filter: blur(3px) sepia(.4); }
    #er-esc { position: absolute; inset: 0; background: rgba(8,8,10,.6); }
    #er-o { top: 440px; font-size: 44px; }
    #er-t { top: 510px; font-size: 130px; color: #fff; }
    #er-p { top: 660px; font-size: 100px; }""",
f"""    <div id="er-w" class="full clip" data-start="0" data-duration="2.95" data-track-index="1"><img id="er-img" class="cover" {MAPA} /><div id="er-esc"></div></div>
    <div id="er-o" class="sub clip" data-start="0.05" data-duration="2.9" data-track-index="2">O ERRO DE VERDADE:</div>
    <div id="er-t" class="big clip" data-start="1.0" data-duration="1.95" data-track-index="3">TERRA</div>
    <div id="er-p" class="big clip" data-start="1.75" data-duration="1.2" data-track-index="4">PEQUENA DEMAIS</div>""",
"""tl.fromTo("#er-img",{scale:1.0},{scale:1.08,duration:2.95,ease:"none"},0);
      tl.fromTo("#er-o",{opacity:0},{opacity:1,duration:0.2},0.07);
      tl.fromTo("#er-t",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:0.25,ease:"power3.out"},1.02);
      tl.fromTo("#er-p",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:0.22,ease:"power3.out"},1.77);""")

# ---------------------------------------------------------------- 3 milhas (7.8–15.75)
BX, BW = 150, 780; BW2 = round(BW * 1480 / 1830)
write("milhas", """    #mi-img { left: -700px; top: 0; width: 3143px; height: 1920px; opacity: .14; filter: sepia(.6); }
    #mi-svg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    .mi-t { position: absolute; left: 150px; font-family: Oswald, sans-serif; font-weight: 600; font-size: 44px; letter-spacing: .08em; color: #fff; text-shadow: 0 2px 10px rgba(0,0,0,.8); }
    .mi-t small { font-size: 34px; color: rgba(255,255,255,.75); margin-left: 16px; }
    #mi-curta { position: absolute; left: 0; width: 1080px; top: 960px; text-align: center; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 54px; color: #e0463a; text-shadow: 0 4px 16px rgba(0,0,0,.8); }""",
f"""    <div id="mi-w" class="full clip" data-start="0" data-duration="7.95" data-track-index="1"><img id="mi-img" class="cover" {MAPA} />
      <svg id="mi-svg" viewBox="0 0 1080 1920">
        <rect id="mi-b1" x="{BX}" y="660" width="{BW}" height="64" rx="8" fill="#FFD400"/>
        <rect id="mi-b2" x="{BX}" y="870" width="{BW2}" height="64" rx="8" fill="#e0463a"/>
        <rect id="mi-gap" x="{BX+BW2}" y="870" width="{BW-BW2}" height="64" rx="8" fill="none" stroke="#e0463a" stroke-width="4" stroke-dasharray="12 10"/>
      </svg></div>
    {label("mi-lbl", 0.3, 7.65, "ALFRAGANO · SÉCULO IX", "1 GRAU DA TERRA = 56⅔ MILHAS")}
    <div id="mi-t1" class="mi-t clip" data-start="2.45" data-duration="5.5" data-track-index="2" style="top:590px">MILHA ÁRABE<small>≈ 1.830 m</small></div>
    <div id="mi-t2" class="mi-t clip" data-start="5.3" data-duration="2.65" data-track-index="3" style="top:800px;color:#ff8a7a">MILHA ITALIANA<small>≈ 1.480 m</small></div>
    <div id="mi-curta" class="clip" data-start="6.45" data-duration="1.5" data-track-index="4">BEM MAIS CURTA</div>""",
f"""tl.fromTo("#mi-img",{{scale:1.0}},{{scale:1.06,duration:7.95,ease:"none"}},0);
      {label_js("mi-lbl",0.32)}
      tl.fromTo("#mi-b1",{{scaleX:0,svgOrigin:"{BX} 692"}},{{scaleX:1,duration:0.7,ease:"power3.out"}},2.47);
      tl.fromTo("#mi-t1",{{opacity:0,x:-12}},{{opacity:1,x:0,duration:0.25}},2.47);
      tl.fromTo("#mi-b2",{{scaleX:0,svgOrigin:"{BX} 902"}},{{scaleX:1,duration:0.7,ease:"power3.out"}},5.32);
      tl.fromTo("#mi-t2",{{opacity:0,x:-12}},{{opacity:1,x:0,duration:0.25}},5.32);
      tl.fromTo("#mi-gap",{{opacity:0}},{{opacity:1,duration:0.25}},6.45);
      tl.fromTo("#mi-curta",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:0.22,ease:"power3.out"}},6.47);""")

# ---------------------------------------------------------------- 4 resultado (15.75–19.2)
GX, GY, GR = 540, 760, 300
write("resultado", """    #re-svg { position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; }
    #re-n { top: 230px; font-size: 150px; color: #e0463a; }
    .re-t { position: absolute; left: 0; width: 1080px; text-align: center; font-family: Oswald, sans-serif; font-weight: 600; font-size: 32px; letter-spacing: .14em; color: #fff; text-shadow: 0 2px 10px rgba(0,0,0,.8); }""",
f"""    <div id="re-w" class="full clip" data-start="0" data-duration="3.45" data-track-index="1">
      <svg id="re-svg" viewBox="0 0 1080 1920"><defs><radialGradient id="re-terra" cx=".4" cy=".35"><stop offset="0" stop-color="#3f7fb0"/><stop offset="1" stop-color="#0f2f4a"/></radialGradient></defs>
        <rect width="1080" height="1920" fill="#0b0d14"/>{estrelas(60, 1920, seed=12)}
        <circle id="re-real" cx="{GX}" cy="{GY}" r="{GR}" fill="none" stroke="#9cc7e6" stroke-width="5" stroke-dasharray="18 14"/>
        <circle id="re-col" cx="{GX}" cy="{GY}" r="{GR}" fill="url(#re-terra)" stroke="#FFD400" stroke-width="6"/>
      </svg></div>
    <div id="re-t1" class="re-t clip" data-start="1.4" data-duration="2.05" data-track-index="2" style="top:{GY-GR-50}px;color:#9cc7e6">TERRA REAL</div>
    <div id="re-t2" class="re-t clip" data-start="1.4" data-duration="2.05" data-track-index="3" style="top:{GY-20}px;color:#FFD400">A DE COLOMBO</div>
    <div id="re-n" class="big clip" data-start="1.9" data-duration="1.55" data-track-index="4">−25%</div>""",
f"""tl.fromTo("#re-svg",{{scale:1.0}},{{scale:1.04,duration:3.45,ease:"none"}},0);
      tl.fromTo("#re-col",{{scale:0.6,opacity:0,svgOrigin:"{GX} {GY}"}},{{scale:1,opacity:1,duration:0.4,ease:"power3.out"}},0.05);
      tl.to("#re-col",{{scale:0.75,svgOrigin:"{GX} {GY}",duration:0.9,ease:"power2.inOut"}},1.3);
      tl.fromTo("#re-t1, #re-t2",{{opacity:0}},{{opacity:1,duration:0.3}},1.45);
      tl.fromTo("#re-n",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:0.25,ease:"power3.out"}},1.92);""")

# ---------------------------------------------------------------- 5 mapa (19.2–25.75)
rota = arco(CAN, CIP, 130)
write("mapa", """    #mp-esc { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(8,8,10,.95) 0%, rgba(8,8,10,.4) 30%, rgba(8,8,10,.25) 60%, rgba(8,8,10,.85) 100%); }
    #mp-km { position: absolute; left: 0; width: 1080px; top: 470px; text-align: center; }
    #mp-km .reelnum { color: #FFD400; font-size: 130px; }
    #mp-km .reel, #mp-km .reel .strip span { height: 150px; }
    #mp-km b { font-family: Montserrat, sans-serif; font-weight: 900; font-size: 80px; color: #FFD400; margin-left: 18px; text-shadow: 0 6px 24px rgba(0,0,0,.65); }
    #mp-real { top: 430px; font-size: 44px; }
    #mp-q { top: 500px; font-size: 104px; color: #ff6b5b; }
    .mp-t { position: absolute; font-family: Oswald, sans-serif; font-weight: 600; font-size: 36px; letter-spacing: .1em; color: #fff; text-shadow: 0 2px 10px rgba(0,0,0,.95), 0 0 4px rgba(0,0,0,.9); }""",
f"""    <div id="mp-w" class="full clip" data-start="0" data-duration="6.55" data-track-index="1">
      {mapa_box("mp-map", f'<path id="mp-rota" d="{rota}" fill="none" stroke="#FFD400" stroke-width="7" stroke-linecap="round"/><path id="mp-rota2" d="{rota}" fill="none" stroke="#e0463a" stroke-width="7" stroke-linecap="round" opacity="0"/>' + pin("mp-pc", CAN) + pin("mp-pj", CIP, "#fff"))}
      <div id="mp-esc"></div></div>
    {label("mp-lbl", 0.1, 4.7, "AS CONTAS DE COLOMBO", "DAS CANÁRIAS AO JAPÃO", top=110)}
    <div id="mp-tc" class="mp-t clip" data-start="0.35" data-duration="6.2" data-track-index="2" style="left:{ML+CAN[0]*MS-120:.0f}px;top:{MT+CAN[1]*MS+30:.0f}px;color:#FFD400">CANÁRIAS</div>
    <div id="mp-tj" class="mp-t clip" data-start="1.2" data-duration="5.35" data-track-index="3" style="left:{ML+CIP[0]*MS+30:.0f}px;top:{MT+CIP[1]*MS+20:.0f}px">JAPÃO</div>
    <div id="mp-km" class="clip" data-start="2.0" data-duration="2.8" data-track-index="4"><span class="reelnum">{reel("mpk")}</span><b>KM</b></div>
    <div id="mp-real" class="sub clip" data-start="4.85" data-duration="1.7" data-track-index="5">NA REAL:</div>
    <div id="mp-q" class="big clip" data-start="5.65" data-duration="0.9" data-track-index="6">≈ 20.000 KM</div>""",
f"""tl.fromTo("#mp-map",{{scale:1.0}},{{scale:1.05,transformOrigin:"60% 55%",duration:6.55,ease:"none"}},0);
      {label_js("mp-lbl",0.12)}
      {pin_js("mp-pc",CAN,0.3)}
      {pin_js("mp-pj",CIP,1.2)}
      tl.fromTo("#mp-tj",{{opacity:0}},{{opacity:1,duration:0.2}},1.22);
      tl.fromTo("#mp-rota",{{strokeDasharray:900,strokeDashoffset:900}},{{strokeDashoffset:0,duration:1.3,ease:"power2.inOut"}},2.0);
      tl.fromTo("#mp-km",{{opacity:0}},{{opacity:1,duration:0.2}},2.02);
      {reel_js("mpk","[0,0,0,0]","[3,7,0,0]",2.02,3.4)}
      tl.to("#mp-rota2",{{opacity:1,duration:0.3}},4.85);
      tl.fromTo("#mp-real",{{opacity:0}},{{opacity:1,duration:0.2}},4.87);
      tl.fromTo("#mp-q",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:0.22,ease:"power3.out"}},5.67);""")

# ---------------------------------------------------------------- 6 sabios (25.75–28.45)
write("sabios", """    #sa-img { left: -1300px; top: -200px; width: 3427px; height: 2304px; }
    #sa-a { top: 500px; font-size: 120px; color: #fff; }
    #sa-b { top: 640px; font-size: 100px; }""",
f"""    <div id="sa-w" class="full clip" data-start="0" data-duration="2.7" data-track-index="1"><img id="sa-img" class="cover" {NAVIO} /><div class="shade"></div></div>
    {label("sa-lbl", 0.55, 2.15, "PORTUGAL E ESPANHA", "RECUSARAM O PLANO DELE")}
    <div id="sa-a" class="big clip" data-start="0.2" data-duration="2.5" data-track-index="2">OS SÁBIOS</div>
    <div id="sa-b" class="big clip" data-start="1.78" data-duration="0.92" data-track-index="3">ESTAVAM CERTOS</div>""",
f"""tl.fromTo("#sa-img",{{scale:1.0,x:0}},{{scale:1.06,x:-30,duration:2.7,ease:"none"}},0);
      {label_js("sa-lbl",0.57)}
      tl.fromTo("#sa-a",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.25,ease:"power3.out"}},0.22);
      tl.fromTo("#sa-b",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:0.22,ease:"power3.out"}},1.8);""")

# ---------------------------------------------------------------- 7 continente (28.45–32.75)
rota2 = arco(CAN, BAH, 90)
write("continente", """    #ct-esc { position: absolute; inset: 0; background: linear-gradient(180deg, rgba(8,8,10,.95) 0%, rgba(8,8,10,.35) 32%, rgba(8,8,10,.2) 60%, rgba(8,8,10,.85) 100%); }
    #ct-a { top: 100px; font-size: 140px; }
    #ct-b { top: 248px; font-size: 44px; }
    .ct-t { position: absolute; font-family: Oswald, sans-serif; font-weight: 600; font-size: 34px; letter-spacing: .1em; color: #fff; text-shadow: 0 2px 10px rgba(0,0,0,.95), 0 0 4px rgba(0,0,0,.9); }""",
f"""    <div id="ct-w" class="full clip" data-start="0" data-duration="4.3" data-track-index="1">
      {mapa_box("ct-map", '<defs><radialGradient id="ct-gl"><stop offset="0" stop-color="#FFD400" stop-opacity=".45"/><stop offset="1" stop-color="#FFD400" stop-opacity="0"/></radialGradient></defs>'
        + f'<ellipse id="ct-glow" cx="520" cy="330" rx="360" ry="300" fill="url(#ct-gl)" opacity="0"/><path id="ct-rota" d="{rota2}" fill="none" stroke="#FFD400" stroke-width="7" stroke-linecap="round"/>'
        + pin("ct-pc", CAN) + pin("ct-pb", BAH) + f'<circle id="ct-ring" cx="{BAH[0]}" cy="{BAH[1]}" r="20" fill="none" stroke="#FFD400" stroke-width="4" opacity="0"/>')}
      <div id="ct-esc"></div></div>
    <div id="ct-data" class="ct-t clip" data-start="1.6" data-duration="2.7" data-track-index="2" style="left:{ML+BAH[0]*MS-80:.0f}px;top:{MT+BAH[1]*MS+30:.0f}px;color:#FFD400">12 OUT 1492</div>
    <div id="ct-a" class="big clip" data-start="2.05" data-duration="2.25" data-track-index="3">AMÉRICA</div>
    <div id="ct-b" class="sub clip" data-start="3.0" data-duration="1.3" data-track-index="4">NO MEIO DO CAMINHO</div>""",
f"""tl.fromTo("#ct-map",{{scale:1.0}},{{scale:1.12,transformOrigin:"45% 0%",duration:4.3,ease:"none"}},0);
      {pin_js("ct-pc",CAN,0.1)}
      tl.fromTo("#ct-rota",{{strokeDasharray:800,strokeDashoffset:800}},{{strokeDashoffset:0,duration:1.4,ease:"power2.inOut"}},0.2);
      {pin_js("ct-pb",BAH,1.55)}
      tl.fromTo("#ct-ring",{{opacity:1,scale:1,svgOrigin:"{BAH[0]} {BAH[1]}"}},{{opacity:0,scale:4,duration:0.9,ease:"power2.out"}},1.6);
      tl.to("#ct-glow",{{opacity:1,duration:0.6}},2.05);
      tl.fromTo("#ct-a",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:0.25,ease:"power3.out"}},2.07);
      tl.fromTo("#ct-b",{{opacity:0}},{{opacity:1,duration:0.25}},3.02);""")
print("ok")
