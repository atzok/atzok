"""Gera as cenas de identidade da série HUMANAS SEM SONO (1920×1080).
Uso: python3 tools/cenas.py   (na pasta do projeto)"""
import pathlib, random, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from professor import professor, fala_js, pisca_js, respira_js, eureka_js, entra_js

ROOT = pathlib.Path(__file__).resolve().parent.parent
P = ROOT / "compositions"

H, G, FS, AM = "#FF5A36", "#1FC8B4", "#B07CFF", "#FFD400"
GIZ = "#EFECE2"

COMMON = f"""    @font-face {{ font-family: "Caveat Brush"; src: url("assets/fonts/caveat-brush.woff2") format("woff2"); }}
    @font-face {{ font-family: "Permanent Marker"; src: url("assets/fonts/permanent-marker.woff2") format("woff2"); }}
    #root {{ position: absolute; inset: 0; overflow: hidden; background: #0C1411; }}
    .lousa {{ position: absolute; inset: 0; background: radial-gradient(ellipse 75% 70% at 45% 40%, #24372F 0%, #15221D 55%, #0A110E 100%); }}
    .mancha {{ position: absolute; border-radius: 50%; background: rgba(239,236,226,.035); }}
    .titulo {{ font-family: Montserrat, sans-serif; font-weight: 900; line-height: .95; color: #fff; text-shadow: 0 6px 30px rgba(0,0,0,.55); }}
    .rotulo {{ font-family: Oswald, sans-serif; font-weight: 600; letter-spacing: .14em; color: #fff; }}
    .mao {{ font-family: "Caveat Brush", cursive; color: {GIZ}; }}
    .marker {{ font-family: "Permanent Marker", cursive; }}
    .pilula {{ position: absolute; height: 64px; padding: 0 30px; border-radius: 32px; font-family: Oswald, sans-serif; font-weight: 600; font-size: 32px; line-height: 64px; letter-spacing: .14em; color: #0C1411; white-space: nowrap; }}
    .prof {{ position: absolute; }}
    .leg {{ position: absolute; left: 0; width: 1920px; top: 950px; text-align: center; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 56px; color: #fff; text-shadow: 0 3px 0 rgba(0,0,0,.6), 0 6px 22px rgba(0,0,0,.85); }}
"""

def manchas(seed):
    r = random.Random(seed)
    return "".join(f'<div class="mancha" style="left:{r.randint(-200,1700)}px;top:{r.randint(-200,900)}px;width:{r.randint(300,700)}px;height:{r.randint(120,300)}px;transform:rotate({r.randint(-30,30)}deg)"></div>' for _ in range(7))

def poeira(p, n, seed, x0=0, x1=1920, y0=200, y1=1080):
    r = random.Random(seed); dots, js = [], []
    for i in range(n):
        x, y, s = r.uniform(x0, x1), r.uniform(y0, y1), r.uniform(2, 5)
        dots.append(f'<i id="{p}-d{i}" style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{s:.1f}px;height:{s:.1f}px;border-radius:50%;background:{GIZ};opacity:{r.uniform(.15,.45):.2f}"></i>')
        js.append(f'tl.fromTo("#{p}-d{i}",{{y:0,x:0}},{{y:{-r.uniform(40,140):.0f},x:{r.uniform(-30,30):.0f},duration:{r.uniform(4,8):.1f},ease:"sine.inOut"}},0);')
    return "".join(dots), "\n      ".join(js)

GIZ_FILTRO = '<filter id="{id}"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="4"/></filter>'

def write(cid, css, body, js):
    P.joinpath(cid + ".html").write_text(f"""<template>
  <style>
{COMMON}{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="1920" data-height="1080">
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

def logo(p, escala=1.0):
    """Marca HUMANAS SEM SONO: 'zzz' riscado em vermelho."""
    return f'''<div id="{p}-logo" style="position:absolute;transform-origin:0 0;transform:scale({escala})">
      <div id="{p}-l1" class="titulo" style="position:absolute;left:0;top:0;font-size:150px;white-space:nowrap">HUMANAS</div>
      <div id="{p}-l2" class="titulo" style="position:absolute;left:6px;top:150px;font-size:150px;color:{AM};white-space:nowrap">SEM SONO</div>
      <div id="{p}-z" class="mao" data-layout-allow-occlusion style="position:absolute;left:930px;top:-50px;font-size:110px;transform:rotate(-12deg)">zzz</div>
      <svg id="{p}-x" style="position:absolute;left:920px;top:-40px;overflow:visible" width="190" height="130" viewBox="0 0 190 130"><path id="{p}-x1" d="M 10 20 L 180 110" stroke="{H}" stroke-width="14" stroke-linecap="round"/><path id="{p}-x2" d="M 175 15 L 15 115" stroke="{H}" stroke-width="14" stroke-linecap="round"/></svg>
    </div>'''

def logo_js(p, t):
    return (f'tl.fromTo("#{p}-l1",{{opacity:0,scale:1.6,transformOrigin:"0% 50%"}},{{opacity:1,scale:1,duration:0.28,ease:"back.out(1.8)"}},{t});'
            f'tl.fromTo("#{p}-l2",{{opacity:0,scale:1.6,rotation:-4,transformOrigin:"0% 50%"}},{{opacity:1,scale:1,rotation:0,duration:0.3,ease:"back.out(1.8)"}},{t+0.22:.2f});'
            f'tl.fromTo("#{p}-z",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3,ease:"power2.out"}},{t+0.5:.2f});'
            f'tl.fromTo("#{p}-x1",{{strokeDasharray:200,strokeDashoffset:200}},{{strokeDashoffset:0,duration:0.16,ease:"power2.in"}},{t+0.85:.2f});'
            f'tl.fromTo("#{p}-x2",{{strokeDasharray:200,strokeDashoffset:200}},{{strokeDashoffset:0,duration:0.16,ease:"power2.in"}},{t+1.0:.2f});')

def templo(p):
    """Templo grego em giz (Partenon esquemático), viewBox 0 0 900 560."""
    cols = "".join(f'<path class="{p}-t" d="M {x} 250 L {x} 470 M {x+52} 250 L {x+52} 470 M {x+18} 262 L {x+18} 460 M {x+34} 262 L {x+34} 460"/>'
                   f'<path class="{p}-t" d="M {x-8} 250 L {x+60} 250 M {x-8} 470 L {x+60} 470"/>' for x in range(110, 760, 110))
    return f'''<svg viewBox="0 0 900 560" width="100%" height="100%" style="overflow:visible">
      <defs>{GIZ_FILTRO.format(id=p + "-gf")}</defs>
      <g filter="url(#{p}-gf)" fill="none" stroke="{GIZ}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" opacity=".92">
        <path class="{p}-t" d="M 60 200 L 450 70 L 840 200 Z"/>
        <path class="{p}-t" d="M 130 186 L 450 92 L 770 186"/>
        <path class="{p}-t" d="M 60 200 L 840 200 L 840 240 L 60 240 Z"/>
        {cols}
        <path class="{p}-t" d="M 40 480 L 860 480 M 20 505 L 880 505 M 0 530 L 900 530"/>
      </g></svg>'''

# --------------------------------------------------------------------- 1 vinheta (5 s)
md, mj = poeira("vi", 22, 3)
write("vinheta", f"""    #vi-circ {{ position: absolute; left: 160px; top: 170px; width: 1100px; height: 560px; }}
    #vi-moeda {{ position: absolute; left: 860px; top: 340px; width: 200px; height: 200px; }}
    #vi-lw {{ position: absolute; left: 180px; top: 300px; }}
    #vi-com {{ position: absolute; left: 200px; top: 640px; font-size: 64px; }}
    #vi-pil {{ left: 200px; top: 760px; background: {H}; }}
    #vi-pw {{ left: 1240px; top: 140px; }}""",
f"""    <div id="vi-bg" class="lousa clip" data-start="0" data-duration="5" data-track-index="1">{manchas(1)}{md}</div>
    <svg id="vi-circ" class="clip" data-start="0" data-duration="5" data-track-index="2" viewBox="0 0 1100 560" style="overflow:visible"><defs>{GIZ_FILTRO.format(id="vi-gf")}</defs>
      <path id="vi-risco" filter="url(#vi-gf)" d="M 120 300 C 80 120 420 40 640 70 C 900 110 1060 220 990 380 C 920 520 540 560 300 500 C 120 450 60 330 160 230" fill="none" stroke="{GIZ}" stroke-width="7" stroke-linecap="round" opacity=".5"/></svg>
    <img id="vi-moeda" class="clip" data-start="0.3" data-duration="0.9" data-track-index="3" src="assets/img/moeda.png" alt="Moeda do canal" />
    <div id="vi-lw" class="clip" data-start="0.95" data-duration="4.05" data-track-index="4">{logo("vi")}</div>
    <div id="vi-com" class="mao clip" data-start="1.9" data-duration="3.1" data-track-index="5">com o Prof. Anacrônico</div>
    <div id="vi-pil" class="pilula clip" data-start="2.5" data-duration="2.5" data-track-index="6">AULA 01 · HISTÓRIA</div>
    <div id="vi-pw" class="prof clip" data-start="1.25" data-duration="3.75" data-track-index="7"><div id="vi-wrap">{professor("vp", "aponta", 600)}</div></div>""",
f"""{mj}
      tl.fromTo("#vi-risco",{{strokeDasharray:2600,strokeDashoffset:2600}},{{strokeDashoffset:0,duration:0.9,ease:"power2.inOut"}},0);
      tl.fromTo("#vi-moeda",{{scale:0.2,rotationY:-540,opacity:0}},{{scale:1.15,rotationY:0,opacity:1,duration:0.5,ease:"back.out(1.6)"}},0.3);
      tl.to("#vi-moeda",{{scale:0,rotation:180,duration:0.22,ease:"back.in(2)"}},0.95);
      {logo_js("vi", 0.98)}
      {entra_js("vp", 1.25)}
      tl.fromTo("#vi-com",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:0.6,ease:"power2.out"}},1.92);
      tl.fromTo("#vi-pil",{{y:40,opacity:0}},{{y:0,opacity:1,duration:0.3,ease:"back.out(2)"}},2.52);
      {fala_js("vp", 2.0, 3.0, 11)}
      {pisca_js("vp", [2.2, 4.3])}
      {eureka_js("vp", 3.2)}""")

# --------------------------------------------------------------------- 2 capítulo (4 s)
write("capitulo", f"""    #ca-num {{ position: absolute; left: 120px; top: 150px; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 420px; line-height: 1; color: rgba(239,236,226,.16); }}
    #ca-tag {{ left: 160px; top: 600px; background: {H}; }}
    #ca-tit {{ position: absolute; left: 160px; top: 690px; font-size: 130px; white-space: nowrap; }}
    #ca-sub {{ position: absolute; left: 168px; top: 830px; font-size: 54px; }}
    #ca-sv {{ position: absolute; left: 150px; top: 810px; }}
    #ca-pw {{ left: 1380px; top: 330px; }}""",
f"""    <div id="ca-bg" class="lousa clip" data-start="0" data-duration="4" data-track-index="1">{manchas(2)}</div>
    <div id="ca-num" class="clip" data-start="0" data-duration="4" data-track-index="2">01</div>
    <div id="ca-tag" class="pilula clip" data-start="0.15" data-duration="3.85" data-track-index="3">CAPÍTULO 1</div>
    <div id="ca-tit" class="titulo clip" data-start="0.3" data-duration="3.7" data-track-index="4">A PÓLIS EM CRISE</div>
    <svg id="ca-sv" class="clip" data-start="0.6" data-duration="3.4" data-track-index="5" width="1080" height="40" viewBox="0 0 1080 40"><path id="ca-sub-l" d="M 10 24 C 300 6 700 34 1070 14" fill="none" stroke="{AM}" stroke-width="10" stroke-linecap="round"/></svg>
    <div id="ca-sub" class="mao clip" data-start="1.0" data-duration="3.0" data-track-index="6" style="top:860px">dívidas, tiranos e uma ideia nova</div>
    <div id="ca-pw" class="prof clip" data-start="0" data-duration="4" data-track-index="7"><div id="ca-wrap">{professor("cp", "aponta", 420)}</div></div>""",
f"""tl.fromTo("#ca-num",{{x:-80,opacity:0}},{{x:0,opacity:1,duration:0.5,ease:"power3.out"}},0);
      tl.fromTo("#ca-tag",{{y:30,opacity:0}},{{y:0,opacity:1,duration:0.25,ease:"back.out(2)"}},0.15);
      tl.fromTo("#ca-tit",{{y:60,opacity:0}},{{y:0,opacity:1,duration:0.4,ease:"power3.out"}},0.3);
      tl.fromTo("#ca-sub-l",{{strokeDasharray:1100,strokeDashoffset:1100}},{{strokeDashoffset:0,duration:0.45,ease:"power2.inOut"}},0.6);
      tl.fromTo("#ca-sub",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:0.6,ease:"power2.out"}},1.0);
      {entra_js("cp", 0.1)}
      {respira_js("cp", 4)}
      {pisca_js("cp", [1.6, 3.4])}
      tl.fromTo("#cp-bracoD",{{rotation:0,svgOrigin:"450 650"}},{{rotation:-25,svgOrigin:"450 650",duration:0.35,ease:"back.out(2)"}},0.7);""")

# --------------------------------------------------------------------- 3 explica (8 s)
LEG = [("NA ATENAS DE PÉRICLES,", 0.3, ["NA", "ATENAS", "DE", "PÉRICLES,"]),
       ("MUITOS CARGOS ERAM SORTEADOS", 2.1, ["MUITOS", "CARGOS", "ERAM", "SORTEADOS"]),
       ("ENTRE OS CIDADÃOS.", 4.4, ["ENTRE", "OS", "CIDADÃOS."])]
leg_html, leg_js = [], []
for gi, (_, t0, ws) in enumerate(LEG):
    t1 = LEG[gi + 1][1] if gi + 1 < len(LEG) else 8
    leg_html.append(f'<div id="ex-g{gi}" class="leg clip" data-start="{t0}" data-duration="{round(t1 - t0, 2)}" data-track-index="{6 + gi}">' +
                    " ".join(f'<span id="ex-g{gi}w{i}">{w}</span>' for i, w in enumerate(ws)) + "</div>")
    for i in range(len(ws)):
        a = round(t0 + i * 0.42, 2)
        leg_js.append(f'tl.set("#ex-g{gi}w{i}",{{color:"{AM}"}},{a});')
        if i + 1 < len(ws): leg_js.append(f'tl.set("#ex-g{gi}w{i}",{{color:"#fff"}},{round(a + 0.42, 2)});')
write("explica", f"""    #ex-quadro {{ position: absolute; left: 110px; top: 90px; width: 1120px; height: 720px; background: #f4efe2; padding: 18px; box-shadow: 0 30px 60px rgba(0,0,0,.55); transform: rotate(-1.5deg); }}
    #ex-quadro-in {{ position: absolute; inset: 18px; background: radial-gradient(ellipse at 50% 40%, #23362e, #101a16); overflow: hidden; }}
    #ex-templo {{ position: absolute; left: 110px; top: 70px; width: 860px; height: 540px; }}
    .fita {{ position: absolute; width: 170px; height: 48px; background: rgba(255,212,0,.75); }}
    #ex-leg-q {{ position: absolute; right: 40px; top: 24px; font-size: 40px; }}
    #ex-card {{ position: absolute; left: 150px; top: 650px; width: 760px; padding: 22px 30px 22px 44px; background: rgba(10,14,12,.92); border-left: 12px solid {AM}; }}
    #ex-card b {{ display: block; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 64px; color: {AM}; line-height: 1; }}
    #ex-card span {{ display: block; margin-top: 8px; font-family: Oswald, sans-serif; font-weight: 500; font-size: 34px; letter-spacing: .04em; color: #fff; }}
    #ex-card small {{ position: absolute; right: 22px; top: 18px; font-family: Oswald, sans-serif; font-size: 24px; letter-spacing: .2em; color: rgba(255,255,255,.6); }}
    #ex-pw {{ left: 1290px; top: 230px; }}""",
f"""    <div id="ex-bg" class="lousa clip" data-start="0" data-duration="8" data-track-index="1">{manchas(3)}</div>
    <div id="ex-quadro" class="clip" data-start="0" data-duration="8" data-track-index="2"><div id="ex-quadro-in"><div id="ex-templo">{templo("ex")}</div><div id="ex-leg-q" class="mao">Partenon, Atenas · séc. V a.C.</div></div>
      <div class="fita" style="left:-40px;top:-10px;transform:rotate(-35deg)"></div><div class="fita" style="right:-40px;top:-10px;transform:rotate(35deg)"></div></div>
    <div id="ex-card" class="clip" data-start="3.0" data-duration="5" data-track-index="3"><small>CONCEITO</small><b>ISONOMIA</b><span>igualdade dos cidadãos perante a lei</span></div>
    <div id="ex-pw" class="prof clip" data-start="0" data-duration="8" data-track-index="4"><div id="ex-wrap">{professor("ep", "aponta", 560)}</div></div>
    {"".join(leg_html)}""",
f"""tl.fromTo("#ex-quadro",{{y:40,opacity:0,rotation:-4}},{{y:0,opacity:1,rotation:-1.5,duration:0.45,ease:"back.out(1.4)"}},0);
      tl.fromTo(".ex-t",{{strokeDasharray:900,strokeDashoffset:900}},{{strokeDashoffset:0,duration:1.4,stagger:0.05,ease:"power2.inOut"}},0.3);
      tl.fromTo("#ex-quadro-in",{{scale:1}},{{scale:1.04,duration:8,ease:"none"}},0);
      tl.fromTo("#ex-card",{{x:-60,opacity:0}},{{x:0,opacity:1,duration:0.35,ease:"back.out(1.6)"}},3.0);
      tl.fromTo("#ex-card b",{{scale:1.3,transformOrigin:"0% 50%"}},{{scale:1,duration:0.3,ease:"back.out(2)"}},3.1);
      {respira_js("ep", 8)}
      {fala_js("ep", 0.3, 5.6, 21)}
      {pisca_js("ep", [1.1, 3.9, 6.6])}
      tl.to("#ep-cab",{{rotation:-6,svgOrigin:"300 540",duration:0.5,ease:"sine.inOut",yoyo:true,repeat:3}},1.0);
      tl.fromTo("#ep-bracoD",{{rotation:0,svgOrigin:"450 650"}},{{rotation:-62,svgOrigin:"450 650",duration:0.4,ease:"back.out(1.8)"}},2.9);
      {"".join(leg_js)}""")

# --------------------------------------------------------------------- 4 anota aí (4 s)
md4, mj4 = poeira("an", 26, 9, 1100, 1900, 150, 900)
write("anota", f"""    #an-nota {{ position: absolute; left: 190px; top: 150px; width: 960px; height: 700px; background: #FFE45C; box-shadow: 0 34px 70px rgba(0,0,0,.6); }}
    #an-nota::before {{ content: ""; position: absolute; left: 0; right: 0; top: 0; height: 90px; background: rgba(0,0,0,.06); }}
    #an-h {{ position: absolute; left: 60px; top: 28px; font-size: 92px; color: #1B1512; }}
    #an-t {{ position: absolute; left: 64px; top: 210px; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 64px; line-height: 1.05; color: #1B1512; }}
    #an-l {{ position: absolute; left: 64px; top: 430px; font-size: 64px; line-height: 1.1; color: #3a2a20; }}
    #an-selo {{ position: absolute; left: 790px; top: 70px; width: 600px; height: 150px; white-space: nowrap; border: 10px solid {H}; border-radius: 18px; color: {H}; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 70px; line-height: 130px; text-align: center; background: rgba(12,20,17,.0); }}
    #an-pw {{ left: 1230px; top: 200px; }}""",
f"""    <div id="an-bg" class="lousa clip" data-start="0" data-duration="4" data-track-index="1">{manchas(4)}{md4}</div>
    <div id="an-nota" class="clip" data-start="0" data-duration="4" data-track-index="2">
      <div id="an-h" class="marker">ANOTA AÍ!</div>
      <div id="an-t">CIDADÃO<br>EM ATENAS =</div>
      <div id="an-l" class="mao" style="color:#3a2a20">homem, livre, maior de idade<br>e filho de pai e mãe atenienses</div></div>
    <div id="an-selo" class="clip" data-start="1.3" data-duration="2.7" data-track-index="3" data-layout-allow-overlap data-layout-allow-occlusion>CAI NO ENEM</div>
    <div id="an-pw" class="prof clip" data-start="0" data-duration="4" data-track-index="4"><div id="an-wrap">{professor("ap", "aponta", 600)}</div></div>""",
f"""{mj4}
      tl.fromTo("#an-nota",{{scale:1.35,rotation:-14,opacity:0}},{{scale:1,rotation:-3,opacity:1,duration:0.32,ease:"back.out(1.5)"}},0);
      tl.fromTo("#an-t",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.25,ease:"power2.out"}},0.4);
      tl.fromTo("#an-l",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:0.8,ease:"power1.inOut"}},0.7);
      tl.fromTo("#an-selo",{{scale:2.4,rotation:28,opacity:0}},{{scale:1,rotation:12,opacity:1,duration:0.18,ease:"power4.in"}},1.3);
      tl.fromTo("#an-nota",{{x:0}},{{x:10,duration:0.05,ease:"none",yoyo:true,repeat:5}},1.48);
      {entra_js("ap", 0.05)}
      {eureka_js("ap", 1.35)}
      tl.set("#ap-b0",{{opacity:0}},1.35);tl.set("#ap-b2",{{opacity:1}},1.35);""")

# --------------------------------------------------------------------- 5 questão (8 s)
ALTS = [("A", "permitia o voto de todos os moradores da cidade."),
        ("B", "escolhia os governantes por eleição indireta."),
        ("C", "restringia a cidadania a uma minoria de homens livres."),
        ("D", "proibia a participação dos cidadãos mais pobres."),
        ("E", "era exercida por representantes eleitos a cada ano.")]
alt_html = "".join(f'<div id="qu-a{i}" class="qu-alt clip" data-start="{0.9 + i * 0.08:.2f}" data-duration="{7.1 - i * 0.08:.2f}" data-track-index="{5 + i}"><b>{l}</b><span>{t}</span></div>' for i, (l, t) in enumerate(ALTS))
write("questao", f"""    #qu-card {{ position: absolute; left: 90px; top: 70px; width: 1240px; height: 940px; background: #F7F3E8; border-radius: 26px; box-shadow: 0 30px 70px rgba(0,0,0,.55); }}
    #qu-h {{ position: absolute; left: 140px; top: 110px; font-family: Oswald, sans-serif; font-weight: 600; font-size: 34px; letter-spacing: .2em; color: {H}; }}
    #qu-e {{ position: absolute; left: 140px; top: 170px; width: 1140px; font-family: Montserrat, sans-serif; font-weight: 700; font-size: 38px; line-height: 1.3; color: #1B1512; }}
    .qu-alt {{ position: absolute; left: 140px; width: 1140px; height: 92px; border-radius: 46px; background: #fff; border: 4px solid #d8d2c2; }}
    .qu-alt b {{ position: absolute; left: 16px; top: 12px; width: 60px; height: 60px; border-radius: 50%; background: #1B1512; color: #fff; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 34px; line-height: 60px; text-align: center; }}
    .qu-alt span {{ position: absolute; left: 100px; top: 0; line-height: 84px; font-family: Montserrat, sans-serif; font-weight: 600; font-size: 33px; color: #1B1512; white-space: nowrap; }}
    {"".join(f"#qu-a{i} {{ top: {430 + i * 112}px; }}" for i in range(5))}
    #qu-pausa {{ position: absolute; left: 1380px; top: 90px; width: 470px; text-align: center; font-size: 76px; color: {AM}; line-height: 1; transform: rotate(-4deg); }}
    #qu-timer {{ position: absolute; left: 1525px; top: 270px; width: 180px; height: 180px; }}
    #qu-n {{ position: absolute; left: 1525px; top: 270px; width: 180px; text-align: center; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 90px; line-height: 180px; color: #fff; }}
    #qu-ok {{ position: absolute; left: 1210px; top: 668px; width: 70px; height: 70px; }}
    #qu-pw {{ left: 1380px; top: 470px; }}""",
f"""    <div id="qu-bg" class="lousa clip" data-start="0" data-duration="8" data-track-index="1">{manchas(5)}</div>
    <div id="qu-card" class="clip" data-start="0" data-duration="8" data-track-index="2"></div>
    <div id="qu-h" class="clip" data-start="0.2" data-duration="7.8" data-track-index="3">QUESTÃO ESTILO ENEM</div>
    <div id="qu-e" class="clip" data-start="0.3" data-duration="7.7" data-track-index="4">“Nossa constituição se chama democracia porque o poder está nas mãos da maioria, e não de poucos.” (Péricles, segundo Tucídides)<br><br>Comparada à democracia atual, a democracia ateniense:</div>
    {alt_html}
    <div id="qu-pausa" class="marker clip" data-start="2.0" data-duration="3.4" data-track-index="10">PAUSA<br>O VÍDEO!</div>
    <svg id="qu-timer" class="clip" data-start="2.2" data-duration="3.2" data-track-index="11" viewBox="0 0 180 180"><circle cx="90" cy="90" r="76" fill="rgba(0,0,0,.35)" stroke="rgba(255,255,255,.18)" stroke-width="14"/><circle id="qu-arco" cx="90" cy="90" r="76" fill="none" stroke="{AM}" stroke-width="14" stroke-linecap="round" transform="rotate(-90 90 90)"/></svg>
    <div id="qu-n" class="clip" data-start="2.2" data-duration="3.2" data-track-index="12"><span id="qu-n3">3</span><span id="qu-n2" style="position:absolute;left:0;width:100%;opacity:0">2</span><span id="qu-n1" style="position:absolute;left:0;width:100%;opacity:0">1</span></div>
    <svg id="qu-ok" class="clip" data-start="5.5" data-duration="2.5" data-track-index="13" viewBox="0 0 70 70"><circle cx="35" cy="35" r="33" fill="#22B573"/><path id="qu-ok-p" d="M 18 36 L 30 48 L 53 24" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>
    <div id="qu-pw" class="prof clip" data-start="0" data-duration="8" data-track-index="14"><div id="qu-wrap">{professor("qp", "pausa", 420)}</div></div>""",
f"""tl.fromTo("#qu-card",{{y:50,opacity:0}},{{y:0,opacity:1,duration:0.4,ease:"power3.out"}},0);
      tl.fromTo("#qu-h, #qu-e",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.3,stagger:0.1,ease:"power2.out"}},0.2);
      tl.fromTo(".qu-alt",{{opacity:0,x:-30}},{{opacity:1,x:0,duration:0.25,stagger:0.08,ease:"back.out(1.6)"}},0.9);
      tl.fromTo("#qu-pausa",{{scale:1.8,opacity:0}},{{scale:1,opacity:1,duration:0.2,ease:"back.out(2.5)"}},2.0);
      tl.fromTo("#qu-arco",{{strokeDasharray:478,strokeDashoffset:0}},{{strokeDashoffset:478,duration:3.0,ease:"none"}},2.2);
      tl.set("#qu-n3",{{opacity:0}},3.2);tl.set("#qu-n2",{{opacity:1}},3.2);tl.set("#qu-n2",{{opacity:0}},4.2);tl.set("#qu-n1",{{opacity:1}},4.2);
      tl.fromTo("#qu-n",{{scale:1.25}},{{scale:1,duration:0.3,ease:"back.out(2)"}},3.2);
      tl.to("#qu-a0, #qu-a1, #qu-a3, #qu-a4",{{opacity:0.35,duration:0.3}},5.4);
      tl.to("#qu-a2",{{backgroundColor:"#E3F8EC",borderColor:"#22B573",scale:1.03,duration:0.3,ease:"back.out(2)"}},5.4);
      tl.fromTo("#qu-ok",{{scale:0}},{{scale:1,duration:0.25,ease:"back.out(2.5)"}},5.5);
      tl.fromTo("#qu-ok-p",{{strokeDasharray:60,strokeDashoffset:60}},{{strokeDashoffset:0,duration:0.25,ease:"power2.out"}},5.65);
      {entra_js("qp", 1.9)}
      {pisca_js("qp", [3.4, 6.8])}
      {fala_js("qp", 2.0, 2.9, 31)}
      {eureka_js("qp", 5.5)}""")

# --------------------------------------------------------------------- 6 resumo (4 s)
ITENS = ["Sólon acaba com a escravidão por dívidas (594 a.C.)",
         "Clístenes cria a democracia (508 a.C.)",
         "Democracia DIRETA: Eclésia, Bulé e sorteio",
         "Cidadania restrita: mulheres, metecos e escravizados fora"]
it_html = "".join(f'<div id="re-i{i}" class="re-it clip" data-start="{0.6 + i * 0.5:.1f}" data-duration="{3.4 - i * 0.5:.1f}" data-track-index="{3 + i}"><svg viewBox="0 0 60 60" width="56" height="56"><path id="re-c{i}" d="M 8 30 L 24 46 L 54 10" fill="none" stroke="{AM}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg><span>{t}</span></div>' for i, t in enumerate(ITENS))
write("resumo", f"""    #re-t {{ position: absolute; left: 150px; top: 120px; font-size: 140px; }}
    #re-t em {{ font-style: normal; color: {AM}; }}
    .re-it {{ position: absolute; left: 160px; width: 1200px; height: 80px; }}
    .re-it svg {{ position: absolute; left: 0; top: 6px; }}
    .re-it span {{ position: absolute; left: 90px; top: 0; font-size: 58px; line-height: 70px; white-space: nowrap; }}
    {"".join(f"#re-i{i} {{ top: {350 + i * 120}px; }}" for i in range(4))}
    #re-pw {{ left: 1440px; top: 380px; }}""",
f"""    <div id="re-bg" class="lousa clip" data-start="0" data-duration="4" data-track-index="1">{manchas(6)}</div>
    <div id="re-t" class="titulo clip" data-start="0" data-duration="4" data-track-index="2">RESUM<em>ÃO</em></div>
    {it_html.replace('<span>', '<span class="mao">')}
    <div id="re-pw" class="prof clip" data-start="0" data-duration="4" data-track-index="8"><div id="re-wrap">{professor("rp", "aponta", 400)}</div></div>""",
f"""tl.fromTo("#re-t",{{scale:1.4,opacity:0,transformOrigin:"0% 50%"}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(1.8)"}},0);
      {"".join(f'tl.fromTo("#re-c{i}",{{strokeDasharray:80,strokeDashoffset:80}},{{strokeDashoffset:0,duration:0.22,ease:"power2.out"}},{0.6 + i * 0.5:.1f});tl.fromTo("#re-i{i} span",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:0.4,ease:"power1.out"}},{0.7 + i * 0.5:.1f});' for i in range(4))}
      {entra_js("rp", 0.1)}
      {respira_js("rp", 4)}
      {pisca_js("rp", [2.0])}""")

# --------------------------------------------------------------------- 7 próxima aula (4 s)
write("proxima", f"""    #pr-a {{ position: absolute; left: 150px; top: 170px; font-size: 60px; }}
    #pr-n {{ position: absolute; left: 150px; top: 250px; font-size: 170px; }}
    #pr-tag {{ left: 160px; top: 450px; background: {G}; }}
    #pr-t {{ position: absolute; left: 160px; top: 540px; font-size: 78px; white-space: nowrap; }}
    #pr-moeda {{ position: absolute; left: 160px; top: 760px; width: 120px; height: 120px; }}
    #pr-h {{ position: absolute; left: 300px; top: 795px; font-size: 44px; }}
    #pr-ins {{ left: 160px; top: 920px; background: #E62117; color: #fff; }}
    #pr-pw {{ left: 1330px; top: 150px; }}""",
f"""    <div id="pr-bg" class="lousa clip" data-start="0" data-duration="4" data-track-index="1">{manchas(7)}</div>
    <div id="pr-a" class="mao clip" data-start="0.1" data-duration="3.9" data-track-index="2">próxima aula:</div>
    <div id="pr-n" class="titulo clip" data-start="0.2" data-duration="3.8" data-track-index="3">AULA 02</div>
    <div id="pr-tag" class="pilula clip" data-start="0.45" data-duration="3.55" data-track-index="4">GEOGRAFIA</div>
    <div id="pr-t" class="titulo clip" data-start="0.55" data-duration="3.45" data-track-index="5">O MAPA MENTE PRA VOCÊ</div>
    <img id="pr-moeda" class="clip" data-start="1.2" data-duration="2.8" data-track-index="6" src="assets/img/moeda.png" alt="Moeda do canal" />
    <div id="pr-h" class="rotulo clip" data-start="1.3" data-duration="2.7" data-track-index="7">@curiosidades.historicas.ia</div>
    <div id="pr-ins" class="pilula clip" data-start="1.6" data-duration="2.4" data-track-index="8">INSCREVA-SE · ATIVA O SINO</div>
    <div id="pr-pw" class="prof clip" data-start="0" data-duration="4" data-track-index="9"><div id="pr-wrap">{professor("xp", "aponta", 600)}</div></div>""",
f"""tl.fromTo("#pr-a",{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.25}},0.1);
      tl.fromTo("#pr-n",{{scale:1.4,opacity:0,transformOrigin:"0% 50%"}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(1.8)"}},0.2);
      tl.fromTo("#pr-tag",{{y:30,opacity:0}},{{y:0,opacity:1,duration:0.25,ease:"back.out(2)"}},0.45);
      tl.fromTo("#pr-t",{{y:40,opacity:0}},{{y:0,opacity:1,duration:0.35,ease:"power3.out"}},0.55);
      tl.fromTo("#pr-moeda",{{scale:0,rotationY:-360}},{{scale:1,rotationY:0,duration:0.5,ease:"back.out(1.6)"}},1.2);
      tl.fromTo("#pr-h",{{opacity:0,x:-14}},{{opacity:1,x:0,duration:0.3}},1.3);
      tl.fromTo("#pr-ins",{{scale:0.6,opacity:0}},{{scale:1,opacity:1,duration:0.3,ease:"back.out(2.5)"}},1.6);
      tl.fromTo("#pr-ins",{{scale:1}},{{scale:1.06,duration:0.3,ease:"sine.inOut",yoyo:true,repeat:5}},2.0);
      {entra_js("xp", 0.05)}
      {respira_js("xp", 4)}
      {fala_js("xp", 0.4, 1.6, 41)}
      {pisca_js("xp", [2.4])}""")

# --------------------------------------------------------------------- 8 capa (thumbnail, 1 s)
write("capa", f"""    #cp-faixa {{ position: absolute; left: -200px; top: 0; width: 1300px; height: 1080px; background: {H}; transform: skewX(-12deg); }}
    #cp-templo {{ position: absolute; left: 40px; top: 260px; width: 1000px; height: 620px; opacity: .22; }}
    #cp-selo {{ position: absolute; left: 70px; top: 60px; height: 80px; padding: 0 30px 0 96px; border-radius: 40px; background: #0C1411; font-family: Oswald, sans-serif; font-weight: 600; font-size: 36px; line-height: 80px; letter-spacing: .12em; color: #fff; }}
    #cp-selo img {{ position: absolute; left: 10px; top: 8px; width: 64px; height: 64px; }}
    #cp-a {{ position: absolute; left: 70px; top: 230px; font-size: 230px; color: {AM}; text-shadow: 0 8px 0 #0C1411, 0 14px 40px rgba(0,0,0,.5); }}
    #cp-b {{ position: absolute; left: 80px; top: 510px; font-size: 120px; color: #fff; text-shadow: 0 6px 0 #0C1411, 0 12px 30px rgba(0,0,0,.5); white-space: nowrap; }}
    #cp-c {{ position: absolute; left: 90px; top: 680px; font-size: 66px; color: #0C1411; transform: rotate(-3deg); }}
    #cp-pw {{ left: 1080px; top: 40px; }}""",
f"""    <div id="cp-bg" class="lousa clip" data-start="0" data-duration="1" data-track-index="1">{manchas(8)}</div>
    <div id="cp-faixa" class="clip" data-start="0" data-duration="1" data-track-index="2"></div>
    <div id="cp-templo" class="clip" data-start="0" data-duration="1" data-track-index="3">{templo("cpt")}</div>
    <div id="cp-selo" class="clip" data-start="0" data-duration="1" data-track-index="4"><img src="assets/img/moeda.png" alt="" />HUMANAS SEM SONO · AULA 01</div>
    <div id="cp-a" class="titulo clip" data-start="0" data-duration="1" data-track-index="5">SÓ 10%</div>
    <div id="cp-b" class="titulo clip" data-start="0" data-duration="1" data-track-index="6">PODIA VOTAR</div>
    <div id="cp-c" class="marker clip" data-start="0" data-duration="1" data-track-index="7">na “democracia” de Atenas</div>
    <div id="cp-pw" class="prof clip" data-start="0" data-duration="1" data-track-index="8"><div id="cp-wrap">{professor("tp", "aponta", 820)}</div></div>""",
"""tl.set("#tp-olhos",{opacity:0},0);tl.set("#tp-esp",{opacity:1},0);tl.set("#tp-b0",{opacity:0},0);tl.set("#tp-b2",{opacity:1},0);
      tl.set("#tp-sobE",{y:-22,rotation:-8,svgOrigin:"240 300"},0);tl.set("#tp-sobD",{y:-22,rotation:8,svgOrigin:"360 300"},0);
      tl.set("#tp-cab",{rotation:8,svgOrigin:"300 540"},0);""")

# --------------------------------------------------------------------- 9 painel da marca (1 s)
cores = [("AMARELO", AM, "destaque, karaokê"), ("LOUSA", "#15221D", "fundo"), ("GIZ", GIZ, "traços e mão"),
         ("HISTÓRIA", H, "frente H"), ("GEOGRAFIA", G, "frente G"), ("FILO/SOCIO", FS, "frente FS")]
sw = "".join(f'<div class="mk-sw" style="left:{100 + i * 200}px"><i style="background:{c}"></i><b>{n}</b><span>{c}</span><small>{u}</small></div>' for i, (n, c, u) in enumerate(cores))
write("marca", f"""    #mk-lw {{ position: absolute; left: 100px; top: 90px; }}
    .mk-sw {{ position: absolute; top: 560px; width: 180px; }}
    .mk-sw i {{ display: block; width: 180px; height: 130px; border-radius: 16px; border: 3px solid rgba(255,255,255,.25); }}
    .mk-sw b {{ display: block; margin-top: 12px; font-family: Oswald, sans-serif; font-weight: 600; font-size: 26px; letter-spacing: .1em; color: #fff; }}
    .mk-sw span {{ display: block; font-family: "JetBrains Mono", monospace; font-size: 22px; color: rgba(255,255,255,.75); }}
    .mk-sw small {{ display: block; font-family: Oswald, sans-serif; font-size: 20px; color: rgba(255,255,255,.55); }}
    #mk-ty {{ position: absolute; left: 100px; top: 850px; width: 1250px; }}
    #mk-ty div {{ display: inline-block; margin-right: 46px; vertical-align: bottom; }}
    #mk-pw {{ left: 1330px; top: 130px; }}
    #mk-nome {{ position: absolute; left: 1360px; top: 960px; width: 520px; text-align: center; font-size: 56px; }}""",
f"""    <div id="mk-bg" class="lousa clip" data-start="0" data-duration="1" data-track-index="1">{manchas(9)}</div>
    <div id="mk-lw" class="clip" data-start="0" data-duration="1" data-track-index="2">{logo("mk", 0.9)}</div>
    <div id="mk-sws" class="clip" data-start="0" data-duration="1" data-track-index="3">{sw}</div>
    <div id="mk-ty" class="clip" data-start="0" data-duration="1" data-track-index="4"><div class="titulo" style="font-size:70px">Montserrat Black</div><div class="rotulo" style="font-size:44px">OSWALD</div><div class="mao" style="font-size:66px">Caveat Brush</div><div class="marker" style="font-size:48px;color:{AM}">Marker</div></div>
    <div id="mk-pw" class="prof clip" data-start="0" data-duration="1" data-track-index="5"><div id="mk-wrap">{professor("mp", "aponta", 540)}</div></div>
    <div id="mk-nome" class="mao clip" data-start="0" data-duration="1" data-track-index="6">Prof. Anacrônico</div>""",
"")

# --------------------------------------------------------------------- index
CENAS = [("vinheta", 5), ("capitulo", 4), ("explica", 8), ("anota", 4), ("questao", 8), ("resumo", 4), ("proxima", 4), ("capa", 1), ("marca", 1)]
t = 0; hosts = []
for i, (c, d) in enumerate(CENAS):
    hosts.append(f'      <div id="s{i+1:02d}" data-composition-id="{c}" data-composition-src="compositions/{c}.html" data-start="{t}" data-duration="{d}" data-track-index="1" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:1"></div>')
    t += d
TOTAL = t
(ROOT / "index.html").write_text(f"""<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1920, height=1080" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ width: 1920px; height: 1080px; overflow: hidden; background: #0C1411; }}
      #root {{ position: relative; width: 100%; height: 100%; overflow: hidden; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="1920" data-height="1080">
{chr(10).join(hosts)}
      <div id="granulacao" data-composition-id="granulacao" data-composition-src="compositions/granulacao.html"
        data-start="0" data-duration="{TOTAL}" data-track-index="3" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:30"></div>
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
gr = (ROOT.parent.parent / "colombo/compositions/granulacao.html").read_text()
P.joinpath("granulacao.html").write_text(gr.replace('data-width="1080" data-height="1920"', 'data-width="1920" data-height="1080"').replace('data-duration="57.6"', f'data-duration="{TOTAL}"'))
print("ok", TOTAL)
