"""Gera a Aula 01 (Humanas Sem Sono) a partir de roteiro.json, tools/secoes.json e assets/audio/words.json.
Uso: python3 tools/narra.py && python3 tools/aula.py"""
import json, math, pathlib, random, re, subprocess, sys, unicodedata
ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT.parent / "identidade/tools"))
from professor import professor, entra_js  # rig compartilhado

P = ROOT / "compositions"
H, G, FS, AM, GIZ, VERDE = "#FF5A36", "#1FC8B4", "#B07CFF", "#FFD400", "#EFECE2", "#22B573"
SEC = {s["nome"]: s for s in json.load(open(ROOT / "tools/secoes.json"))}
WORDS = json.load(open(ROOT / "assets/audio/words.json"))
TOTAL = round(SEC["proxima"]["fim"] + 2.6, 2)
SFX = []  # (tipo, tempo absoluto)

def norm(s):
    s = unicodedata.normalize("NFD", s.lower()); s = "".join(c for c in s if unicodedata.category(c) != "Mn")
    return re.sub(r"[^a-z0-9]", "", s)

def cue(sec, tok, n=1):
    k = 0
    for w in WORDS:
        if w["sec"] == sec and norm(w["text"]).startswith(norm(tok)):
            k += 1
            if k == n: return w["start"]
    raise KeyError(f"{sec}:{tok}:{n}")

def fim_palavra(sec, tok, n=1):
    k = 0
    for w in WORDS:
        if w["sec"] == sec and norm(w["text"]).startswith(norm(tok)):
            k += 1
            if k == n: return w["end"]
    raise KeyError(tok)

# --------------------------------------------------------------- cenas no tempo
ORD = ["gancho", "vinheta", "crise", "tres", "funciona", "anota", "fora", "pegadinha", "questao", "resumo", "proxima"]
INI = {"gancho": 0.0, "vinheta": round(SEC["gancho"]["fim"] + 0.35, 3)}
for n in ORD[2:]: INI[n] = round(SEC[n]["ini"] - 0.15, 3)
FIM = {n: (INI[ORD[i + 1]] if i + 1 < len(ORD) else TOTAL) for i, n in enumerate(ORD)}
DUR = {n: round(FIM[n] - INI[n], 3) for n in ORD}
def L(sec, tok, n=1, cena=None):
    """tempo local (na cena) de uma palavra."""
    return round(cue(sec, tok, n) - INI[cena or sec], 3)

COMMON = f"""    @font-face {{ font-family: "Caveat Brush"; src: url("assets/fonts/caveat-brush.woff2") format("woff2"); }}
    @font-face {{ font-family: "Permanent Marker"; src: url("assets/fonts/permanent-marker.woff2") format("woff2"); }}
    #root {{ position: absolute; inset: 0; overflow: hidden; }}
    .lousa {{ position: absolute; inset: 0; background: radial-gradient(ellipse 75% 70% at 40% 40%, #24372F 0%, #15221D 55%, #0A110E 100%); }}
    .mancha {{ position: absolute; border-radius: 50%; background: rgba(239,236,226,.035); }}
    .tit {{ font-family: Montserrat, sans-serif; font-weight: 900; line-height: .95; color: #fff; text-shadow: 0 6px 30px rgba(0,0,0,.55); white-space: nowrap; }}
    .rot {{ font-family: Oswald, sans-serif; font-weight: 600; letter-spacing: .14em; color: #fff; white-space: nowrap; }}
    .mao {{ font-family: "Caveat Brush", cursive; color: {GIZ}; white-space: nowrap; }}
    .mk {{ font-family: "Permanent Marker", cursive; white-space: nowrap; }}
    .pil {{ position: absolute; height: 60px; padding: 0 28px; border-radius: 30px; font-family: Oswald, sans-serif; font-weight: 600; font-size: 30px; line-height: 60px; letter-spacing: .14em; color: #0C1411; white-space: nowrap; }}
    .ab {{ position: absolute; }}
    .card {{ position: absolute; padding: 20px 30px 22px 40px; background: rgba(10,14,12,.93); border-left: 12px solid {AM}; }}
    .card small {{ display: block; font-family: Oswald, sans-serif; font-size: 28px; letter-spacing: .2em; color: rgba(255,255,255,.7); }}
    .card b {{ display: block; font-family: Montserrat, sans-serif; font-weight: 900; font-size: 60px; color: {AM}; line-height: 1.05; white-space: nowrap; }}
    .card span {{ display: block; margin-top: 6px; font-family: Oswald, sans-serif; font-weight: 500; font-size: 34px; color: #fff; white-space: nowrap; }}
    .quadro {{ position: absolute; background: #f4efe2; padding: 16px; box-shadow: 0 30px 60px rgba(0,0,0,.55); }}
    .quadro .in {{ position: absolute; inset: 16px; overflow: hidden; background: #111; }}
    .quadro img {{ position: absolute; width: 100%; height: 100%; object-fit: cover; }}
    .fita {{ position: absolute; width: 170px; height: 46px; background: rgba(255,212,0,.75); }}
    .selo {{ position: absolute; border: 10px solid {H}; border-radius: 18px; color: {H}; font-family: Montserrat, sans-serif; font-weight: 900; text-align: center; white-space: nowrap; }}
"""
GIZF = '<filter id="{id}"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="4"/><feDisplacementMap in="SourceGraphic" scale="4"/></filter>'

def manchas(seed):
    r = random.Random(seed)
    return "".join(f'<div class="mancha" style="left:{r.randint(-200,1700)}px;top:{r.randint(-200,900)}px;width:{r.randint(300,700)}px;height:{r.randint(120,300)}px;transform:rotate({r.randint(-30,30)}deg)"></div>' for _ in range(7))

def poeira(p, n, seed, dur):
    r = random.Random(seed); dots, js = [], []
    for i in range(n):
        x, y, s = r.uniform(0, 1400), r.uniform(100, 1080), r.uniform(2, 5)
        dots.append(f'<i id="{p}-d{i}" style="position:absolute;left:{x:.0f}px;top:{y:.0f}px;width:{s:.1f}px;height:{s:.1f}px;border-radius:50%;background:{GIZ};opacity:{r.uniform(.12,.4):.2f}"></i>')
        js.append(f'tl.fromTo("#{p}-d{i}",{{y:0,x:0}},{{y:{-r.uniform(60,200):.0f},x:{r.uniform(-40,40):.0f},duration:{dur:.2f},ease:"none"}},0);')
    return "".join(dots), "".join(js)

def lousa(p, dur, seed):
    d, j = poeira(p, 16, seed, dur)
    return f'<div id="{p}-bg" class="lousa clip" data-start="0" data-duration="{dur}" data-track-index="1">{manchas(seed)}{d}</div>', j

def write(cid, dur, css, body, js):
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

class Cena:
    """Acumula clipes e tweens de uma cena; tempos locais."""
    def __init__(s, nome, seed=1, fundo=True):
        s.nome, s.dur, s.css, s.body, s.js, s.trk = nome, DUR[nome], [], [], [], 2
        if fundo:
            b, j = lousa(nome[:2] + "x", s.dur, seed); s.body.append(b); s.js.append(j)
    def clip(s, id_, ini, fim, html, cls="ab", style="", extra=""):
        ini = max(0, round(ini, 3)); fim = round(min(fim, s.dur), 3)
        s.body.append(f'<div id="{id_}" class="{cls} clip" data-start="{ini}" data-duration="{round(fim - ini, 3)}" data-track-index="{s.trk}" style="{style}"{extra}>{html}</div>')
        s.trk += 1
    def t(s, code): s.js.append(code)
    def sfx(s, tipo, t): SFX.append((tipo, round(INI[s.nome] + t, 3)))
    def salvar(s): write(s.nome, s.dur, "\n".join(s.css), "\n    ".join(s.body), "\n      ".join(s.js))

def bate(c, sel, t, s0=1.5, rot=0, som="pop"):
    c.t(f'tl.fromTo("{sel}",{{opacity:0,scale:{s0},rotation:{rot},transformOrigin:"50% 50%"}},{{opacity:1,scale:1,rotation:0,duration:0.28,ease:"back.out(1.8)"}},{t:.3f});')
    if som: c.sfx(som, t)
def sobe(c, sel, t, dy=40, som=None):
    c.t(f'tl.fromTo("{sel}",{{opacity:0,y:{dy}}},{{opacity:1,y:0,duration:0.35,ease:"power3.out"}},{t:.3f});')
    if som: c.sfx(som, t)
def escreve(c, sel, t, d=0.6):
    c.t(f'tl.fromTo("{sel}",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:{d},ease:"power1.out"}},{t:.3f});')
def risca(c, sel, t, comp=1000, d=0.5):
    c.t(f'tl.fromTo("{sel}",{{strokeDasharray:{comp},strokeDashoffset:{comp}}},{{strokeDashoffset:0,duration:{d},ease:"power2.inOut"}},{t:.3f});')
def sai(c, sel, t):
    c.t(f'tl.to("{sel}",{{opacity:0,y:-20,duration:0.22,ease:"power2.in"}},{t:.3f});')
def carimbo(c, sel, t, rot=10):
    c.t(f'tl.fromTo("{sel}",{{opacity:0,scale:2.4,rotation:{rot+16}}},{{opacity:1,scale:1,rotation:{rot},duration:0.18,ease:"power4.in"}},{t:.3f});')
    c.sfx("stamp", t + 0.17)

def boneco(x, y, s=1.0, cor=GIZ, id_=""):
    i = f' id="{id_}"' if id_ else ""
    return (f'<g transform="translate({x} {y}) scale({s})"><g{i} class="bn" fill="none" stroke="{cor}" stroke-width="6" stroke-linecap="round">'
            f'<circle cx="0" cy="-70" r="20"/><path d="M 0 -48 L 0 10 M -30 -26 L 30 -26 M 0 10 L -22 60 M 0 10 L 22 60"/></g></g>')

def templo_svg(p, w, h):
    cols = "".join(f'<path class="{p}-t" d="M {x} 250 L {x} 470 M {x+52} 250 L {x+52} 470 M {x+18} 262 L {x+18} 460 M {x+34} 262 L {x+34} 460"/>' for x in range(110, 760, 110))
    return (f'<svg viewBox="0 0 900 560" width="{w}" height="{h}" style="overflow:visible"><defs>{GIZF.format(id=p+"-gf")}</defs>'
            f'<g filter="url(#{p}-gf)" fill="none" stroke="{GIZ}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round">'
            f'<path class="{p}-t" d="M 60 200 L 450 70 L 840 200 Z"/><path class="{p}-t" d="M 60 200 L 840 200 L 840 240 L 60 240 Z"/>{cols}'
            f'<path class="{p}-t" d="M 40 480 L 860 480 M 20 505 L 880 505"/></g></svg>')

# =============================================================== 1 GANCHO
c = Cena("gancho", 1, fundo=False)
c.css.append("#ga-img img { position: absolute; left: 0; top: -120px; width: 1920px; height: 1315px; }"
             "#ga-esc { position: absolute; inset: 0; background: radial-gradient(ellipse 80% 70% at 50% 45%, rgba(8,8,10,.45), rgba(8,8,10,.85)); }")
t_sort = L("gancho", "sorteado"); t_aten = L("gancho", "atenas"); t_outro = L("gancho", "agora"); t_nove = L("gancho", "nove")
t_demo = L("gancho", "democracia"); t_enem = L("gancho", "enem"); t_fica = L("gancho", "fica"); t_mac = L("gancho", "macete")
c.clip("ga-img", 0, t_outro, '<img src="assets/img/acropole.jpg" alt="A Acrópole de Atenas, Leo von Klenze" /><div id="ga-esc"></div>', cls="ab", style="inset:0")
c.t(f'tl.fromTo("#ga-img img",{{scale:1.0}},{{scale:1.14,duration:{t_outro:.2f},ease:"none"}},0);')
c.clip("ga-voce", 0, t_outro, "VOCÊ FOI", cls="tit ab", style="left:0;width:1920px;text-align:center;top:300px;font-size:110px")
c.clip("ga-sort", t_sort, t_outro, "SORTEADO!", cls="tit ab", style=f"left:0;width:1920px;text-align:center;top:420px;font-size:190px;color:{AM}")
sobe(c, "#ga-voce", 0.05, som="whoosh"); bate(c, "#ga-sort", t_sort, 1.8, -8, "stamp")
bolas = "".join(f'<div id="ga-b{i}" class="ab" style="left:{330 + i * 260}px;top:700px;width:110px;height:110px;border-radius:50%;background:{["#FF5A36","#FFD400","#1FC8B4","#B07CFF","#fff"][i]};color:#0C1411;font:900 54px/110px Montserrat;text-align:center;box-shadow:0 10px 24px rgba(0,0,0,.5)">{[7,23,4,16,9][i]}</div>' for i in range(5))
c.clip("ga-bolas", t_sort + 0.2, t_outro, bolas, style="inset:0")
c.t(f'tl.fromTo("#ga-bolas > div",{{y:-700}},{{y:0,duration:0.7,stagger:0.08,ease:"bounce.out"}},{t_sort+0.2:.3f});')
c.clip("ga-norm", t_aten, t_outro, "em Atenas, isso era NORMAL", cls="mao ab", style="left:0;width:1920px;text-align:center;top:860px;font-size:72px")
escreve(c, "#ga-norm", t_aten, 0.7)
# 10 bonecos
bon = "".join(boneco(230 + i * 160, 600, 1.5, GIZ, f"ga-p{i}") for i in range(10))
xs = "".join(f'<path id="ga-x{i}" d="M {230+i*160-40} 440 L {230+i*160+40} 560 M {230+i*160+40} 440 L {230+i*160-40} 560" stroke="{H}" stroke-width="12" stroke-linecap="round"/>' for i in range(1, 10))
c.clip("ga-pov", t_outro, t_demo, f'<svg width="1920" height="1080" viewBox="0 0 1920 1080">{bon}{xs}</svg>', style="inset:0;background:#0C1411")
c.t(f'tl.fromTo("#ga-pov .bn",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.3,stagger:0.05,ease:"back.out(2)"}},{t_outro:.3f});')
for i in range(1, 10):
    c.t(f'tl.fromTo("#ga-x{i}",{{strokeDasharray:200,strokeDashoffset:200}},{{strokeDashoffset:0,duration:0.12,ease:"power2.in"}},{t_nove + 0.06 * i:.3f});')
    c.t(f'tl.to("#ga-p{i}",{{opacity:0.35,duration:0.2}},{t_nove + 0.06 * i:.3f});')
c.t(f'tl.to("#ga-p0",{{scale:1.25,transformOrigin:"50% 100%",duration:0.3,ease:"back.out(3)"}},{t_nove+0.7:.3f});')
c.sfx("whoosh", t_outro); c.sfx("tick", t_nove)
c.clip("ga-9", t_nove, t_demo, "QUASE 9 EM CADA 10 NÃO VOTAVAM", cls="tit ab", style=f"left:0;width:1920px;text-align:center;top:180px;font-size:68px;color:{H}")
bate(c, "#ga-9", t_nove + 0.2, 1.4, 0, None)
c.clip("ga-demo", t_demo, t_fica, 'DEMOCRACIA<span id="ga-q" style="display:inline-block;color:#FFD400">?</span>', cls="tit ab", style="left:0;width:1920px;text-align:center;top:380px;font-size:200px")
bate(c, "#ga-demo", t_demo, 1.5, 0, "stamp")
c.t(f'tl.fromTo("#ga-q",{{rotation:0}},{{rotation:18,duration:0.25,ease:"sine.inOut",yoyo:true,repeat:5}},{t_demo+0.3:.3f});')
c.clip("ga-ama", t_enem, t_fica, "e o ENEM AMA essa contradição", cls="mao ab", style="left:0;width:1920px;text-align:center;top:640px;font-size:76px")
escreve(c, "#ga-ama", t_enem - 0.2, 0.6)
c.clip("ga-fica", t_fica, DUR["gancho"], "FICA ATÉ O FINAL", cls="tit ab", style="left:0;width:1920px;text-align:center;top:250px;font-size:120px")
sobe(c, "#ga-fica", t_fica, som="whoosh")
c.clip("ga-b1", t_fica + 0.9, DUR["gancho"], "QUESTÃO DE PROVA", cls="pil", style=f"left:520px;top:470px;background:{H};color:#fff;font-size:44px;height:84px;line-height:84px;border-radius:42px;padding:0 40px")
c.clip("ga-b2", t_mac, DUR["gancho"], "+ MACETE INFALÍVEL", cls="pil", style=f"left:900px;top:590px;background:{AM};font-size:44px;height:84px;line-height:84px;border-radius:42px;padding:0 40px")
bate(c, "#ga-b1", t_fica + 0.9, 1.6, -6); bate(c, "#ga-b2", t_mac, 1.6, 6)
c.salvar()

# =============================================================== 2 VINHETA
c = Cena("vinheta", 3)
d = c.dur
c.css.append(f"#vi-moeda {{ left: 860px; top: 340px; width: 200px; height: 200px; }}")
c.body.append(f'<svg id="vi-circ" class="ab clip" data-start="0" data-duration="{d}" data-track-index="2" style="left:120px;top:170px;overflow:visible" width="1150" height="560" viewBox="0 0 1100 560"><defs>{GIZF.format(id="vi-gf")}</defs><path id="vi-risco" filter="url(#vi-gf)" d="M 120 300 C 80 120 420 40 640 70 C 900 110 1060 220 990 380 C 920 520 540 560 300 500 C 120 450 60 330 160 230" fill="none" stroke="{GIZ}" stroke-width="7" stroke-linecap="round" opacity=".45"/></svg>')
risca(c, "#vi-risco", 0, 2600, 0.9); c.sfx("chalk", 0.05)
c.clip("vi-moeda", 0.3, 1.2, '<img src="assets/img/moeda.png" alt="Moeda do canal" style="width:100%;height:100%" />', style="left:860px;top:340px;width:200px;height:200px")
c.t('tl.fromTo("#vi-moeda",{scale:0.2,rotationY:-540,opacity:0},{scale:1.15,rotationY:0,opacity:1,duration:0.5,ease:"back.out(1.6)"},0.3);tl.to("#vi-moeda",{scale:0,rotation:180,duration:0.22,ease:"back.in(2)"},0.95);')
c.sfx("whoosh", 0.3)
logo = (f'<div id="vi-l1" class="tit ab" style="left:0;top:0;font-size:150px">HUMANAS</div>'
        f'<div id="vi-l2" class="tit ab" style="left:6px;top:150px;font-size:150px;color:{AM}">SEM SONO</div>'
        f'<div id="vi-z" class="mao ab" style="left:930px;top:-50px;font-size:110px;transform:rotate(-12deg)">zzz</div>'
        f'<svg class="ab" style="left:920px;top:-40px;overflow:visible" width="190" height="130" viewBox="0 0 190 130"><path id="vi-x1" d="M 10 20 L 180 110" stroke="{H}" stroke-width="14" stroke-linecap="round"/><path id="vi-x2" d="M 175 15 L 15 115" stroke="{H}" stroke-width="14" stroke-linecap="round"/></svg>')
c.clip("vi-logo", 0.95, d, logo, style="left:180px;top:300px", extra=" data-layout-allow-occlusion")
c.t('tl.fromTo("#vi-l1",{opacity:0,scale:1.6,transformOrigin:"0% 50%"},{opacity:1,scale:1,duration:0.28,ease:"back.out(1.8)"},0.98);'
    'tl.fromTo("#vi-l2",{opacity:0,scale:1.6,rotation:-4,transformOrigin:"0% 50%"},{opacity:1,scale:1,rotation:0,duration:0.3,ease:"back.out(1.8)"},1.2);'
    'tl.fromTo("#vi-z",{opacity:0,y:20},{opacity:1,y:0,duration:0.3},1.48);')
risca(c, "#vi-x1", 1.83, 200, 0.16); risca(c, "#vi-x2", 1.98, 200, 0.16)
c.sfx("stamp", 1.0); c.sfx("stamp", 1.22); c.sfx("chalk", 1.83)
c.clip("vi-com", 2.0, d, "com o Prof. Anacrônico", cls="mao ab", style="left:200px;top:640px;font-size:64px")
escreve(c, "#vi-com", 2.0, 0.6)
t_aula = L("vinheta", "aula")
c.clip("vi-pil", t_aula, d, "AULA 01 · HISTÓRIA", cls="pil", style=f"left:200px;top:760px;background:{H}")
bate(c, "#vi-pil", t_aula, 1.5)
t_hum = L("vinheta", "humanas")
c.t(f'tl.fromTo("#vi-logo",{{scale:1}},{{scale:1.06,transformOrigin:"0% 50%",duration:0.18,ease:"power2.out",yoyo:true,repeat:1}},{t_hum:.3f});')
c.salvar()

# =============================================================== cartelas de capítulo (overlay 3 s)
def capitulo(n, titulo, sub, cena):
    cid = f"cap{n}"; dur = 3.0
    css = (f"#{cid}-num {{ position:absolute; left:120px; top:120px; font-family:Montserrat,sans-serif; font-weight:900; font-size:420px; line-height:1; color:rgba(239,236,226,.16); }}"
           f"#{cid}-tit {{ position:absolute; left:160px; top:640px; font-size:120px; }}"
           f"#{cid}-sub {{ position:absolute; left:168px; top:810px; font-size:54px; }}")
    b, j = lousa(cid, dur, 20 + n)
    body = (b + f'<div id="{cid}-num" class="clip" data-start="0" data-duration="{dur}" data-track-index="2">0{n}</div>'
            f'<div id="{cid}-tag" class="pil clip" data-start="0.1" data-duration="{dur-0.1}" data-track-index="3" style="left:160px;top:550px;background:{H}">CAPÍTULO {n}</div>'
            f'<div id="{cid}-tit" class="tit clip" data-start="0.2" data-duration="{dur-0.2}" data-track-index="4">{titulo}</div>'
            f'<svg id="{cid}-sv" class="ab clip" data-start="0.5" data-duration="{dur-0.5}" data-track-index="5" style="left:150px;top:770px" width="1180" height="40" viewBox="0 0 1180 40"><path id="{cid}-l" d="M 10 24 C 300 6 760 34 1170 14" fill="none" stroke="{AM}" stroke-width="10" stroke-linecap="round"/></svg>'
            f'<div id="{cid}-sub" class="mao clip" data-start="0.8" data-duration="{dur-0.8}" data-track-index="6">{sub}</div>')
    js = (j + f'tl.fromTo("#{cid}-bg",{{x:-1920}},{{x:0,duration:0.35,ease:"power3.out"}},0);'
          f'tl.fromTo("#{cid}-num",{{x:-120,opacity:0}},{{x:0,opacity:1,duration:0.5,ease:"power3.out"}},0.05);'
          f'tl.fromTo("#{cid}-tag",{{y:30,opacity:0}},{{y:0,opacity:1,duration:0.25,ease:"back.out(2)"}},0.1);'
          f'tl.fromTo("#{cid}-tit",{{y:60,opacity:0}},{{y:0,opacity:1,duration:0.4,ease:"power3.out"}},0.2);'
          f'tl.fromTo("#{cid}-l",{{strokeDasharray:1200,strokeDashoffset:1200}},{{strokeDashoffset:0,duration:0.45,ease:"power2.inOut"}},0.5);'
          f'tl.fromTo("#{cid}-sub",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:0.6,ease:"power2.out"}},0.8);'
          f'tl.to("#{cid}-bg, #{cid}-num, #{cid}-tag, #{cid}-tit, #{cid}-sv, #{cid}-sub",{{x:1920,duration:0.3,ease:"power2.in"}},2.68);')
    write(cid, dur, css, body, js)
    SFX.append(("whoosh", INI[cena])); SFX.append(("chalk", INI[cena] + 0.5)); SFX.append(("whoosh", INI[cena] + 2.68))
    return cid
CAPS = [(capitulo(1, "A PÓLIS EM CRISE", "dívidas, tiranos e uma panela de pressão", "crise"), "crise"),
        (capitulo(2, "OS 3 CARAS", "Sólon, Clístenes e Péricles", "tres"), "tres"),
        (capitulo(3, "COMO FUNCIONAVA", "assembleia, sorteio e cacos de cerâmica", "funciona"), "funciona"),
        (capitulo(4, "QUEM FICAVA DE FORA", "a democracia de poucos", "fora"), "fora")]

# =============================================================== 3 CRISE
c = Cena("crise", 5)
t0 = 3.0; t_pol = L("crise", "polis", 2); t_ari = L("crise", "aristocratas"); t_eup = L("crise", "eupatridas")
t_cam = L("crise", "camponês"); t_emp = L("crise", "emprestimo"); t_esc = L("crise", "escravo"); t_div = L("crise", "escravidao")
t_pan = L("crise", "panela"); t_exp = L("crise", "explodir")
c.clip("cr-tem", t0, t_cam, templo_svg("crt", 760, 470), style="left:120px;top:150px")
risca(c, ".crt-t", t0 + 0.1, 900, 1.2); c.t(f'tl.fromTo(".crt-t",{{opacity:1}},{{opacity:1}},{t0:.2f});'); c.sfx("chalk", t0 + 0.1)
c.clip("cr-pol", t_pol, t_cam, '<small>CONCEITO</small><b>PÓLIS</b><span>cidade-Estado grega, com governo próprio</span>', cls="card", style="left:120px;top:690px")
sobe(c, "#cr-pol", t_pol, som="pop")
coroa = f'<svg width="260" height="200" viewBox="0 0 260 200"><path d="M 30 160 L 20 50 L 80 110 L 130 30 L 180 110 L 240 50 L 230 160 Z" fill="none" stroke="{AM}" stroke-width="8" stroke-linejoin="round"/></svg>'
c.clip("cr-cor", t_ari, t_cam, coroa, style="left:1000px;top:170px")
bate(c, "#cr-cor", t_ari, 1.6, -10)
c.clip("cr-eup", t_eup, t_cam, '<small>QUEM MANDAVA</small><b>EUPÁTRIDAS</b><span>“os bem-nascidos”: a aristocracia</span>', cls="card", style=f"left:880px;top:420px;border-color:{H}")
sobe(c, "#cr-eup", t_eup, som="pop")
# camponês + correntes
corr = "".join(f'<ellipse cx="{560 + i * 46}" cy="{520 + (i % 2) * 8}" rx="26" ry="16" fill="none" stroke="#c9c4b5" stroke-width="7"/>' for i in range(9))
c.clip("cr-cam", t_cam, t_pan, f'<svg width="1400" height="900" viewBox="0 0 1400 900">{boneco(420, 560, 2.4, GIZ, "cr-b1")}<g id="cr-corr">{corr}</g>{boneco(1080, 560, 2.4, H, "cr-b2")}</svg>', style="left:0;top:60px")
bate(c, "#cr-b1", t_cam, 1.3, 0)
c.clip("cr-moe", t_emp, t_esc, '<img src="assets/img/moeda.png" alt="" style="width:100%;height:100%" />', style="left:640px;top:330px;width:150px;height:150px")
c.t(f'tl.fromTo("#cr-moe",{{x:400,scale:0.5,opacity:0}},{{x:0,scale:1,opacity:1,duration:0.45,ease:"back.out(1.6)"}},{t_emp:.3f});')
c.sfx("ding", t_emp)
c.clip("cr-lb1", t_cam, t_pan, "camponês", cls="mao ab", style="left:330px;top:760px;font-size:60px")
c.clip("cr-lb2", t_esc, t_pan, "credor", cls="mao ab", style=f"left:1010px;top:760px;font-size:60px;color:{H}")
bate(c, "#cr-b2", t_esc - 0.3, 1.3, 0, None); sobe(c, "#cr-lb2", t_esc - 0.2)
c.t(f'tl.fromTo("#cr-corr ellipse",{{opacity:0,scale:0,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:0.18,stagger:0.05,ease:"back.out(3)"}},{t_esc:.3f});')
c.sfx("chain", t_esc)
c.clip("cr-sel", t_div, t_pan, "ESCRAVIDÃO POR DÍVIDA", cls="selo", style="left:260px;top:120px;width:900px;height:150px;font-size:66px;line-height:130px", extra=" data-layout-allow-occlusion")
carimbo(c, "#cr-sel", t_div, -5)
# panela de pressão
pan = (f'<svg width="900" height="760" viewBox="0 0 900 760"><g id="cr-pan" fill="none" stroke="{GIZ}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round">'
       f'<path d="M 150 330 L 750 330 L 710 690 L 190 690 Z"/><path d="M 120 330 C 160 250 740 250 780 330"/><path d="M 400 260 L 400 220 L 500 220 L 500 260"/>'
       f'<path d="M 150 400 L 90 400 M 750 400 L 810 400"/></g>'
       + "".join(f'<circle class="cr-vap" cx="{450 + (i % 3 - 1) * 60}" cy="200" r="{30 + i * 6}" fill="rgba(239,236,226,.25)"/>' for i in range(6)) + '</svg>')
c.clip("cr-pw", t_pan, c.dur, pan, style="left:250px;top:120px")
bate(c, "#cr-pw", t_pan, 1.3, 0, "whoosh")
c.t(f'tl.fromTo("#cr-pan",{{x:-8}},{{x:8,duration:0.06,ease:"none",yoyo:true,repeat:{int((c.dur - t_pan) / 0.06) - 1}}},{t_pan+0.2:.3f});')
c.t(f'tl.fromTo(".cr-vap",{{y:0,opacity:0,scale:0.4}},{{y:-160,opacity:1,scale:1.4,duration:1.0,stagger:0.15,ease:"power1.out"}},{t_pan+0.2:.3f});')
c.clip("cr-boom", t_exp, c.dur, "BOOM!", cls="mk ab", style=f"left:860px;top:120px;font-size:150px;color:{AM};transform:rotate(-10deg)")
bate(c, "#cr-boom", t_exp, 2.2, -20, "stamp")
c.salvar()

# =============================================================== 4 TRÊS CARAS
c = Cena("tres", 7)
t0 = 3.0
nomes = [("solon", "SÓLON", "594 a.C.", "acabou com a escravidão<br>por dívidas · renda", "sólon"),
         ("clis", "CLÍSTENES", "508 a.C.", "pai da democracia<br>10 tribos · ostracismo", "clistenes"),
         ("peri", "PÉRICLES", "SÉC. V a.C.", "o auge: pagou os<br>cargos públicos", "pericles")]
icones = [f'<path d="M 40 70 C 40 40 90 40 90 70 C 90 100 40 100 40 70 Z M 130 70 C 130 40 180 40 180 70 C 180 100 130 100 130 70 Z" fill="none" stroke="{AM}" stroke-width="9"/><path d="M 95 55 L 105 40 M 100 90 L 110 105" stroke="{H}" stroke-width="8" stroke-linecap="round"/>',
          "".join(f'<rect x="{25 + (i % 5) * 34}" y="{30 + (i // 5) * 40}" width="26" height="30" rx="4" fill="none" stroke="{AM}" stroke-width="6"/>' for i in range(10)),
          f'<circle cx="110" cy="70" r="52" fill="none" stroke="{AM}" stroke-width="9"/><path d="M 110 40 L 110 100 M 92 52 C 92 40 128 40 128 56 C 128 72 92 68 92 84 C 92 100 128 100 128 88" fill="none" stroke="{AM}" stroke-width="7" stroke-linecap="round"/>']
c.css.append(".tc-card { position: absolute; width: 400px; height: 500px; background: rgba(10,14,12,.9); border: 4px solid rgba(239,236,226,.35); border-radius: 22px; }"
             ".tc-card .ano { position: absolute; left: 24px; top: -30px; }"
             ".tc-card .nm { position: absolute; left: 0; width: 400px; top: 210px; text-align: center; font-size: 60px; }"
             ".tc-card .ft { position: absolute; left: 0; width: 400px; top: 300px; text-align: center; font-size: 44px; line-height: 1.1; white-space: normal; }"
             ".tc-card svg { position: absolute; left: 90px; top: 50px; }")
c.body.append(f'<svg id="tc-linha" class="ab clip" data-start="{t0}" data-duration="{round(c.dur - t0, 3)}" data-track-index="2" style="left:100px;top:250px" width="1300" height="40" viewBox="0 0 1300 40"><path id="tc-lp" d="M 10 20 L 1270 20 M 1250 5 L 1280 20 L 1250 35" fill="none" stroke="{GIZ}" stroke-width="6" stroke-linecap="round" opacity=".6"/></svg>')
risca(c, "#tc-lp", t0, 1400, 0.8)
tm = L("tres", "macete")
for i, (k, nm, ano, ft, tok) in enumerate(nomes):
    t = L("tres", tok)
    c.clip(f"tc-{k}", t, c.dur, f'<div class="pil ano" style="background:{H}">{ano}</div><svg width="220" height="140" viewBox="0 0 220 140">{icones[i]}</svg><div class="tit nm">{nm}</div><div class="mao ft">{ft}</div>',
           cls="tc-card", style=f"left:{110 + i * 440}px;top:330px")
    bate(c, f"#tc-{k}", t, 1.3, -4 + 4 * i)
mac_t = [L("tres", "so", 3), L("tres", "cli", 2), L("tres", "pe", 2)]
c.t(f'tl.to(".tc-card",{{opacity:0.35,scale:0.62,y:-60,transformOrigin:"50% 0%",duration:0.35,ease:"power3.inOut"}},{tm:.3f});tl.to("#tc-linha",{{opacity:0,duration:0.2}},{tm:.3f});')
c.clip("tc-mac", tm, c.dur, f'<span id="tc-m1">SÓ</span> <span id="tc-m2">CLICA</span> <span id="tc-m3">PÉ!</span>', cls="mk ab", style="left:0;width:1400px;text-align:center;top:640px;font-size:150px;color:#fff;text-shadow:0 10px 30px rgba(0,0,0,.7)", extra=" data-layout-allow-overlap data-layout-allow-occlusion")
bate(c, "#tc-mac", tm, 1.6, -6, "stamp")
c.clip("tc-mlab", tm, c.dur, "MACETE DA ORDEM", cls="pil", style=f"left:540px;top:590px;background:{AM}")
for i, t in enumerate(mac_t):
    c.t(f'tl.to("#tc-m{i+1}",{{color:"{AM}",scale:1.25,duration:0.15,ease:"back.out(3)"}},{t:.3f});tl.to("#tc-m{i+1}",{{scale:1,duration:0.2}},{t+0.25:.3f});')
    c.t(f'tl.to("#tc-{nomes[i][0]}",{{opacity:1,borderColor:"{AM}",duration:0.2}},{t:.3f});')
    c.sfx("pop", t)
cursor = f'<svg width="90" height="120" viewBox="0 0 90 120"><path d="M 10 10 L 10 95 L 32 75 L 48 110 L 62 104 L 46 70 L 78 70 Z" fill="#fff" stroke="#0C1411" stroke-width="6" stroke-linejoin="round"/></svg>'
c.clip("tc-cur", mac_t[1], c.dur, cursor, style="left:880px;top:780px")
c.t(f'tl.fromTo("#tc-cur",{{x:200,y:200,opacity:0}},{{x:0,y:0,opacity:1,duration:0.4,ease:"power2.out"}},{mac_t[1]:.3f});tl.to("#tc-cur",{{scale:0.8,duration:0.08,yoyo:true,repeat:1}},{mac_t[2]:.3f});')
c.sfx("click", mac_t[2])
c.salvar()

# =============================================================== 5 COMO FUNCIONAVA
c = Cena("funciona", 9)
t0 = 3.0; t_ecl = L("funciona", "eclesia"); t_mac = L("funciona", "macete"); t_bul = L("funciona", "bule")
t_sor = L("funciona", "sorteada"); t_ele = L("funciona", "eleicao"); t_gen = L("funciona", "general"); t_ost = L("funciona", "ostracismo")
t_caco = L("funciona", "caco"); t_dez = L("funciona", "dez"); t_exp = L("funciona", "expressao")
c.clip("fu-q", t0, t_mac, '<div class="in"><img src="assets/img/pericles.jpg" alt="O discurso fúnebre de Péricles, Philipp Foltz (gravura do Rijksmuseum)" /></div><div class="fita" style="left:-40px;top:-10px;transform:rotate(-35deg)"></div><div class="fita" style="right:-40px;top:-10px;transform:rotate(35deg)"></div>',
       cls="quadro", style="left:110px;top:90px;width:1200px;height:720px;transform:rotate(-1.2deg)")
c.t(f'tl.fromTo("#fu-q",{{y:60,opacity:0}},{{y:0,opacity:1,duration:0.45,ease:"back.out(1.4)"}},{t0:.2f});tl.fromTo("#fu-q img",{{scale:1}},{{scale:1.12,duration:{t_mac - t0:.2f},ease:"none"}},{t0:.2f});')
c.sfx("whoosh", t0)
c.clip("fu-ecl", t_ecl, t_mac, '<small>O CORAÇÃO</small><b>ECLÉSIA</b><span>assembleia: todo cidadão vota, de mão levantada</span>', cls="card", style="left:140px;top:640px")
sobe(c, "#fu-ecl", t_ecl, som="pop")
c.clip("fu-mac", t_mac, t_bul, f'<div class="pil" style="position:absolute;left:470px;top:0;background:{AM}">MACETE</div><div class="tit" style="position:absolute;left:0;width:1400px;top:120px;text-align:center;font-size:140px">ECLÉSIA</div><div class="mk" style="position:absolute;left:0;width:1400px;top:290px;text-align:center;font-size:110px;color:{AM}">→ IGREJA</div><div class="mao" style="position:absolute;left:0;width:1400px;top:450px;text-align:center;font-size:58px">o lugar onde todo mundo se reúne</div>',
       style="left:0;top:180px;width:1400px;height:600px")
bate(c, "#fu-mac", t_mac, 1.4, -4, "stamp")
# diagrama Eclésia x Bulé
r = random.Random(5)
dots = "".join(f'<circle cx="{350 + r.uniform(-230,230):.0f}" cy="{430 + r.uniform(-230,230):.0f}" r="9" fill="{GIZ}" opacity=".8"/>' for _ in range(160) if True)
diag = (f'<svg width="1400" height="860" viewBox="0 0 1400 860"><defs><clipPath id="fu-cc"><circle cx="350" cy="430" r="270"/></clipPath></defs>'
        f'<circle id="fu-c1" cx="350" cy="430" r="280" fill="rgba(255,212,0,.08)" stroke="{AM}" stroke-width="8"/><g clip-path="url(#fu-cc)">{dots}</g>'
        f'<rect id="fu-r1" x="860" y="300" width="420" height="260" rx="24" fill="rgba(31,200,180,.1)" stroke="{G}" stroke-width="8"/>'
        f'<path id="fu-ar" d="M 850 430 L 650 430 M 680 400 L 645 430 L 680 460" fill="none" stroke="{GIZ}" stroke-width="7" stroke-linecap="round"/></svg>')
c.clip("fu-dg", t_bul, t_ost, diag, style="left:0;top:80px")
c.clip("fu-dl1", t_bul, t_ost, "ECLÉSIA", cls="tit ab", style=f"left:230px;top:100px;font-size:64px;color:{AM}")
c.clip("fu-dl2", t_bul, t_ost, "BULÉ", cls="tit ab", style=f"left:990px;top:290px;font-size:64px;color:{G}")
c.clip("fu-dl3", t_bul, t_ost, "500<br>sorteados", cls="mao ab", style="left:990px;top:420px;font-size:56px;text-align:center;line-height:1")
c.clip("fu-dl4", t_bul + 1.5, t_ost, "prepara as votações", cls="mao ab", style="left:610px;top:440px;font-size:40px")
c.t(f'tl.fromTo("#fu-c1",{{scale:0,svgOrigin:"350 430"}},{{scale:1,duration:0.4,ease:"back.out(1.6)"}},{t_bul:.3f});tl.fromTo("#fu-r1",{{scale:0,svgOrigin:"1070 430"}},{{scale:1,duration:0.4,ease:"back.out(1.6)"}},{t_bul+0.2:.3f});')
c.t(f'tl.fromTo("#fu-dg g circle",{{opacity:0}},{{opacity:0.8,duration:0.02,stagger:0.006}},{t_bul:.3f});')
risca(c, "#fu-ar", t_bul + 1.4, 400, 0.4); sobe(c, "#fu-dl1, #fu-dl2, #fu-dl3", t_bul + 0.2, som="pop")
escreve(c, "#fu-dl4", t_bul + 1.5)
c.clip("fu-sor", t_sor, t_ost, "SORTEIO 🎲 &gt; ELEIÇÃO", cls="tit ab", style=f"left:0;width:1400px;text-align:center;top:780px;font-size:70px;color:#fff")
bate(c, "#fu-sor", t_sor, 1.5, -3, "ding")
c.clip("fu-gen", t_gen, t_ost, "eleição? só pra poucos cargos, como general", cls="mao ab", style=f"left:0;width:1400px;text-align:center;top:870px;font-size:48px;color:{AM}")
escreve(c, "#fu-gen", t_ele + 0.2, 0.8)
# ostracismo: cacos
cacos = [("TEMÍSTOCLES", -8, 140, 150), ("ARISTIDES", 6, 560, 120), ("CÍMON", -3, 960, 180)]
ch = "".join(f'<div id="fu-k{i}" class="ab" style="left:{x}px;top:{y}px;width:360px;height:250px;transform:rotate({rt}deg)"><svg width="360" height="250" viewBox="0 0 360 250"><path d="M 20 60 L 120 12 L 300 30 L 345 130 L 280 230 L 90 238 L 12 160 Z" fill="#B5643C" stroke="#5a2c18" stroke-width="7" stroke-linejoin="round"/></svg><div class="mk" style="position:absolute;left:0;width:360px;top:100px;text-align:center;font-size:40px;color:#FFF3E0">{n}</div></div>' for i, (n, rt, x, y) in enumerate(cacos))
c.clip("fu-ost", t_ost, c.dur, ch, style="inset:0")
c.t(f'tl.fromTo("#fu-ost > div",{{opacity:0,y:-300,rotation:-40}},{{opacity:1,y:0,rotation:0,duration:0.45,stagger:0.18,ease:"back.out(1.4)"}},{t_ost:.3f});')
c.sfx("whoosh", t_ost); c.sfx("clay", t_ost + 0.35); c.sfx("clay", t_ost + 0.53); c.sfx("clay", t_ost + 0.71)
c.clip("fu-ostl", t_caco, c.dur, '<small>O CACO DE CERÂMICA</small><b>ÓSTRACO</b>', cls="card", style="left:140px;top:500px")
sobe(c, "#fu-ostl", t_caco, som="pop")
c.clip("fu-10", t_dez, c.dur, "10 ANOS FORA!", cls="selo", style="left:620px;top:500px;width:640px;height:140px;font-size:70px;line-height:120px", extra=" data-layout-allow-occlusion")
carimbo(c, "#fu-10", t_dez, 8)
c.clip("fu-exp", t_exp, c.dur, '“cair no ostracismo” = ser esquecido', cls="mao ab", style=f"left:0;width:1400px;text-align:center;top:780px;font-size:64px;color:{AM}")
escreve(c, "#fu-exp", t_exp, 0.8)
c.salvar()

# =============================================================== 6 ANOTA AÍ
c = Cena("anota", 11)
t_iso = L("anota", "isonomia"); t_isos = L("anota", "isosceles"); t_iseg = L("anota", "isegoria")
c.css.append(f"#an-n {{ background: #FFE45C; box-shadow: 0 34px 70px rgba(0,0,0,.6); }}")
c.clip("an-n", 0, c.dur, f'<div class="mk" style="position:absolute;left:56px;top:26px;font-size:88px;color:#1B1512">ANOTA AÍ!</div>'
       f'<div id="an-i1" style="position:absolute;left:60px;top:200px"><div class="tit" style="font-size:72px;color:#1B1512;text-shadow:none">ISONOMIA</div><div class="mao" style="font-size:52px;color:#3a2a20">iguais perante a lei</div></div>'
       f'<div id="an-i2" style="position:absolute;left:60px;top:430px"><div class="tit" style="font-size:72px;color:#1B1512;text-shadow:none">ISEGORIA</div><div class="mao" style="font-size:52px;color:#3a2a20">mesmo direito de falar</div></div>'
       f'<svg id="an-tri" style="position:absolute;left:720px;top:190px" width="230" height="210" viewBox="0 0 230 210"><path id="an-tp" d="M 115 15 L 215 195 L 15 195 Z" fill="none" stroke="#1B1512" stroke-width="7" stroke-linejoin="round"/><path d="M 55 100 L 75 112 M 155 112 L 175 100" stroke="{H}" stroke-width="6"/></svg>'
       f'<div id="an-trl" class="mao" style="position:absolute;left:700px;top:405px;font-size:40px;color:{H}">iso = igual</div>',
       style="left:150px;top:110px;width:1060px;height:720px;transform:rotate(-2deg)")
c.t('tl.fromTo("#an-n",{scale:1.35,rotation:-14,opacity:0},{scale:1,rotation:-2,opacity:1,duration:0.32,ease:"back.out(1.5)"},0);')
c.sfx("whoosh", 0)
c.clip("an-sel", 0.9, c.dur, "CAI NO ENEM", cls="selo", style="left:820px;top:70px;width:560px;height:140px;font-size:66px;line-height:120px", extra=" data-layout-allow-occlusion data-layout-allow-overlap")
carimbo(c, "#an-sel", 0.9, 10)
sobe(c, "#an-i1", t_iso, som="pop"); risca(c, "#an-tp", t_isos - 0.2, 700, 0.5); sobe(c, "#an-trl", t_isos); c.sfx("chalk", t_isos - 0.2)
sobe(c, "#an-i2", t_iseg, som="pop")
c.salvar()

# =============================================================== 7 QUEM FICAVA DE FORA
c = Cena("fora", 13)
t0 = 3.0; req = [("homem", "homem"), ("adulto", "adulto"), ("livre", "livre"), ("pai e mãe atenienses", "pai")]
t_fora = L("fora", "fora", 2); t_mul = L("fora", "mulheres"); t_met = L("fora", "metecos"); t_esc = L("fora", "escravizados")
t_pct = L("fora", "dez"); t_mac = L("fora", "macete")
c.clip("fo-cid", t0, t_fora, "CIDADÃO =", cls="tit ab", style="left:140px;top:150px;font-size:110px")
sobe(c, "#fo-cid", t0)
for i, (txt, tok) in enumerate(req):
    t = L("fora", tok)
    c.clip(f"fo-r{i}", t, t_fora, f'<svg width="60" height="60" viewBox="0 0 60 60" style="position:absolute;left:0;top:8px"><path id="fo-c{i}" d="M 8 30 L 24 46 L 54 10" fill="none" stroke="{AM}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="mao" style="position:absolute;left:84px;top:0;font-size:68px">{txt}</span>',
           style=f"left:160px;top:{320 + i * 120}px;width:1000px;height:90px")
    risca(c, f"#fo-c{i}", t, 80, 0.22); escreve(c, f"#fo-r{i} span", t + 0.05, 0.4); c.sfx("pop", t)
# grade de 100 pessoas
r = random.Random(7); idx = list(range(100)); r.shuffle(idx); cid = set(idx[:12])
grade = "".join(boneco(120 + (i % 20) * 60, 200 + (i // 20) * 120, 0.55, AM if i in cid else "#6f7a74", f"fo-g{i}") for i in range(100))
c.clip("fo-gr", t_fora, t_mac, f'<svg width="1400" height="820" viewBox="0 0 1400 820">{grade}</svg>', style="left:20px;top:110px")
c.t(f'tl.fromTo("#fo-gr .bn",{{opacity:0,scale:0.5,transformOrigin:"50% 50%"}},{{opacity:1,scale:1,duration:0.15,stagger:0.006,ease:"back.out(2)"}},{t_fora:.3f});')
c.sfx("whoosh", t_fora)
for i, (lab, t, cor) in enumerate([("MULHERES", t_mul, H), ("METECOS", t_met, G), ("ESCRAVIZADOS", t_esc, FS)]):
    c.clip(f"fo-p{i}", t, t_mac, f'{lab} <span style="color:#fff">✕</span>', cls="pil", style=f"left:{140 + i * 400}px;top:60px;background:{cor};font-size:36px;height:70px;line-height:70px")
    bate(c, f"#fo-p{i}", t, 1.5, -5 + 5 * i)
c.clip("fo-pct", t_pct, t_mac, "SÓ 10–15% VOTAVA", cls="tit ab", style=f"left:220px;width:960px;text-align:center;top:770px;font-size:84px;line-height:130px;color:{AM};background:rgba(10,14,12,.92);border-radius:24px")
bate(c, "#fo-pct", t_pct, 1.4, 0, "stamp")
c.t(f'tl.to("#fo-gr .bn",{{opacity:0.25,duration:0.3}},{t_pct:.3f});')
c.t("".join(f'tl.to("#fo-g{i}",{{opacity:1,duration:0.3}},{t_pct:.3f});' for i in sorted(cid)))
mt = [L("fora", "me", 1), L("fora", "me", 3), L("fora", "es", 1)]
c.clip("fo-mac", t_mac, c.dur, f'<div class="pil" style="position:absolute;left:560px;top:0;background:{AM}">MACETE</div><div class="mk" style="position:absolute;left:0;width:1400px;top:90px;text-align:center;font-size:150px;color:#fff">ME, ME, ESQUECE!</div>'
       + "".join(f'<div id="fo-m{i}" style="position:absolute;left:{170 + i * 380}px;top:360px;width:320px;height:200px;border-radius:24px;background:{cor};text-align:center"><div class="tit" style="font-size:90px;margin-top:22px;color:#0C1411;text-shadow:none">{s}</div><div class="rot" style="font-size:30px;color:#0C1411">{w}</div></div>' for i, (s, w, cor) in enumerate([("ME", "MULHERES", H), ("ME", "METECOS", G), ("ES", "ESCRAVIZADOS", FS)])),
       style="left:0;top:160px;width:1400px;height:700px")
bate(c, "#fo-mac", t_mac, 1.4, -4, "stamp")
mtimes = [L("fora", "me", 2), L("fora", "me", 4), L("fora", "es", 2)] if True else mt
for i, t in enumerate(mtimes): bate(c, f"#fo-m{i}", t, 1.6, -8 + 8 * i)
c.salvar()

# =============================================================== 8 PEGADINHA
c = Cena("pegadinha", 15)
t_d = L("pegadinha", "direta"); t_r = L("pegadinha", "representativa"); t_res = L("pegadinha", "restrita"); t_u = L("pegadinha", "universal")
t_alt = L("pegadinha", "alternativa"); t_ri = L("pegadinha", "risca")
c.clip("pg-alert", 0, 2.0, "", style=f"inset:0;background:{H}")
c.t(f'tl.fromTo("#pg-alert",{{opacity:0}},{{opacity:0.55,duration:0.08,yoyo:true,repeat:5}},0);tl.to("#pg-alert",{{opacity:0,duration:0.2}},1.0);')
c.clip("pg-opa", 0, t_d, "OPA, OPA, OPA!", cls="mk ab", style=f"left:0;width:1400px;text-align:center;top:200px;font-size:150px;color:{AM}")
bate(c, "#pg-opa", 0.05, 2, -8, "alarm")
c.t('tl.fromTo("#pg-opa",{x:-10},{x:10,duration:0.05,yoyo:true,repeat:9,ease:"none"},0.35);')
c.clip("pg-sub", 1.2, t_d, "aqui o ENEM te pega", cls="mao ab", style="left:0;width:1400px;text-align:center;top:420px;font-size:80px")
escreve(c, "#pg-sub", 1.2)
c.css.append(".pg-h { position:absolute; top:150px; width:560px; text-align:center; font-size:64px; }"
             ".pg-c { position:absolute; width:560px; height:130px; border-radius:20px; text-align:center; font-size:58px; line-height:130px; }")
c.clip("pg-ha", t_d, c.dur, "ATENAS", cls="tit pg-h", style=f"left:120px;color:{H}")
c.clip("pg-hh", t_d, c.dur, "HOJE", cls="tit pg-h", style=f"left:760px;color:{G}")
sobe(c, "#pg-ha, #pg-hh", t_d)
for k, (txt, t, x, y, cor) in enumerate([("DIRETA", t_d, 120, 270, H), ("REPRESENTATIVA", t_r, 760, 270, G), ("RESTRITA", t_res, 120, 440, H), ("UNIVERSAL", t_u, 760, 440, G)]):
    c.clip(f"pg-c{k}", t, c.dur, txt, cls="tit pg-c", style=f"left:{x}px;top:{y}px;border:6px solid {cor};background:rgba(10,14,12,.85);font-size:{50 if len(txt) > 10 else 58}px")
    bate(c, f"#pg-c{k}", t, 1.3, 0)
for k, txt in enumerate(["Atenas tinha voto universal", "Atenas elegia representantes"]):
    y = 650 + k * 110
    c.clip(f"pg-a{k}", t_alt + 0.2 * k, c.dur, f'<span class="mao" style="font-size:58px">✗ {txt}</span><svg style="position:absolute;left:-10px;top:30px;overflow:visible" width="900" height="20"><path id="pg-s{k}" d="M 0 10 L 880 4" stroke="{H}" stroke-width="10" stroke-linecap="round"/></svg>',
           style=f"left:200px;top:{y}px;width:900px;height:90px")
    sobe(c, f"#pg-a{k}", t_alt + 0.2 * k); risca(c, f"#pg-s{k}", t_ri + 0.15 * k, 900, 0.25)
c.sfx("scratch", t_ri)
c.salvar()

# =============================================================== 9 QUESTÃO (+ resposta)
c = Cena("questao", 17)
ALTS = [("A", "permitia o voto de todos os moradores da cidade."), ("B", "escolhia os governantes por eleição indireta."),
        ("C", "restringia a cidadania a uma minoria de homens livres."), ("D", "proibia a participação dos cidadãos mais pobres."),
        ("E", "era exercida por representantes eleitos a cada ano.")]
t_pau = L("questao", "pausa"); t_esp = round(fim_palavra("questao", "espero") - INI["questao"] + 0.15, 3)
t_let = L("resposta", "letra", 1, "questao"); t_ae = L("resposta", "letra", 2, "questao"); t_ee = L("resposta", "e", 3, "questao")
c.css.append(f".qu-alt {{ position:absolute; left:120px; width:1180px; height:84px; border-radius:42px; background:#fff; border:4px solid #d8d2c2; }}"
             f".qu-alt b {{ position:absolute; left:14px; top:10px; width:56px; height:56px; border-radius:50%; background:#1B1512; color:#fff; font:900 32px/56px Montserrat; text-align:center; }}"
             f".qu-alt span {{ position:absolute; left:92px; top:0; line-height:76px; font-family:Montserrat,sans-serif; font-weight:600; font-size:32px; color:#1B1512; white-space:nowrap; }}")
c.clip("qu-card", 0, c.dur, "", style="left:80px;top:50px;width:1260px;height:890px;background:#F7F3E8;border-radius:26px;box-shadow:0 30px 70px rgba(0,0,0,.55)")
c.clip("qu-h", 0.2, c.dur, "QUESTÃO ESTILO ENEM", cls="rot ab", style=f"left:130px;top:80px;font-size:32px;letter-spacing:.2em;color:{H}")
c.clip("qu-e", 0.3, c.dur, "“Nossa constituição se chama democracia porque o poder está nas mãos da maioria, e não de poucos.” (Péricles, segundo Tucídides)<br><br>Comparada à democracia atual, a democracia ateniense:",
       style="position:absolute;left:130px;top:130px;width:1160px;font-family:Montserrat,sans-serif;font-weight:700;font-size:35px;line-height:1.3;color:#1B1512")
c.t('tl.fromTo("#qu-card",{y:60,opacity:0},{y:0,opacity:1,duration:0.4,ease:"power3.out"},0);tl.fromTo("#qu-h, #qu-e",{opacity:0,y:16},{opacity:1,y:0,duration:0.3,stagger:0.1},0.2);')
c.sfx("whoosh", 0)
for i, (l, tx) in enumerate(ALTS):
    c.clip(f"qu-a{i}", 1.0 + i * 0.1, c.dur, f"<b>{l}</b><span>{tx}</span>", cls="qu-alt", style=f"top:{430 + i * 100}px")
c.t('tl.fromTo(".qu-alt",{opacity:0,x:-30},{opacity:1,x:0,duration:0.25,stagger:0.1,ease:"back.out(1.6)"},1.0);')
# selo grande de pausa por cima do cartão
c.clip("qu-pz", t_pau, t_let, f'<div class="mk" style="font-size:76px;color:{AM};line-height:1;text-align:center">PAUSA<br>O VÍDEO!</div>', style="left:1400px;top:40px;width:470px;transform:rotate(-6deg);background:rgba(12,20,17,.92);padding:20px;border-radius:24px;border:6px solid #FFD400", extra=" data-layout-allow-overlap data-layout-allow-occlusion")
bate(c, "#qu-pz", t_pau, 1.8, -12, "alarm")
c.clip("qu-tm", t_esp, t_let, f'<svg width="200" height="200" viewBox="0 0 180 180"><circle cx="90" cy="90" r="76" fill="rgba(12,20,17,.9)" stroke="rgba(255,255,255,.2)" stroke-width="14"/><circle id="qu-arc" cx="90" cy="90" r="76" fill="none" stroke="{AM}" stroke-width="14" stroke-linecap="round" transform="rotate(-90 90 90)"/></svg>'
       + "".join(f'<span id="qu-n{k}" class="tit" style="position:absolute;left:0;top:0;width:200px;text-align:center;font-size:96px;line-height:200px;opacity:{1 if k == 5 else 0}">{k}</span>' for k in range(5, 0, -1)),
       style="left:1540px;top:290px;width:200px;height:200px", extra=" data-layout-allow-overlap")
pz = round(t_let - t_esp - 0.2, 3)
c.t(f'tl.fromTo("#qu-arc",{{strokeDasharray:478,strokeDashoffset:0}},{{strokeDashoffset:478,duration:{pz},ease:"none"}},{t_esp:.3f});')
for k in range(5, 0, -1):
    tk = round(t_esp + (5 - k) * pz / 5, 3)
    if k < 5: c.t(f'tl.set("#qu-n{k+1}",{{opacity:0}},{tk});tl.set("#qu-n{k}",{{opacity:1}},{tk});')
    c.sfx("tick", tk)
c.t(f'tl.to("#qu-a0, #qu-a1, #qu-a3, #qu-a4",{{opacity:0.35,duration:0.3}},{t_let:.3f});tl.to("#qu-a2",{{backgroundColor:"#E3F8EC",borderColor:"{VERDE}",scale:1.03,duration:0.3,ease:"back.out(2)"}},{t_let:.3f});')
c.sfx("ding", t_let)
c.clip("qu-ok", t_let, c.dur, f'<svg width="70" height="70" viewBox="0 0 70 70"><circle cx="35" cy="35" r="33" fill="{VERDE}"/><path id="qu-okp" d="M 18 36 L 30 48 L 53 24" fill="none" stroke="#fff" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/></svg>', style="left:1220px;top:637px", extra=" data-layout-allow-overlap")
bate(c, "#qu-ok", t_let, 0.2, 0, None); risca(c, "#qu-okp", t_let + 0.15, 60, 0.25)
for i, t in ((0, t_ae), (4, t_ee)):
    c.clip(f"qu-x{i}", t, c.dur, f'<svg width="60" height="60" viewBox="0 0 60 60"><circle cx="30" cy="30" r="28" fill="{H}"/><path d="M 18 18 L 42 42 M 42 18 L 18 42" stroke="#fff" stroke-width="7" stroke-linecap="round"/></svg>', style=f"left:1225px;top:{442 + i * 100}px", extra=" data-layout-allow-overlap")
    bate(c, f"#qu-x{i}", t, 0.2, 0, "buzz"); c.t(f'tl.to("#qu-a{i}",{{opacity:0.8,borderColor:"{H}",duration:0.2}},{t:.3f});')
c.salvar()

# =============================================================== 10 RESUMO
c = Cena("resumo", 19)
itens = [("Sólon: fim da escravidão por dívidas", "solon"), ("Clístenes: democracia + ostracismo", "clistenes"), ("Péricles: pagou os cargos públicos", "pericles"),
         ("Democracia DIRETA: Eclésia, Bulé, sorteio", "direta"), ("Cidadania restrita: ME, ME, ESQUECE!", "restrita")]
c.clip("rs-t", 0, c.dur, f'RESUM<span style="color:{AM}">ÃO</span>', cls="tit ab", style="left:130px;top:70px;font-size:130px")
bate(c, "#rs-t", 0.05, 1.5, -3, "stamp")
for i, (tx, tok) in enumerate(itens):
    t = L("resumo", tok)
    c.clip(f"rs-i{i}", t, c.dur, f'<svg width="60" height="60" viewBox="0 0 60 60" style="position:absolute;left:0;top:6px"><path id="rs-c{i}" d="M 8 30 L 24 46 L 54 10" fill="none" stroke="{AM}" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></svg><span class="mao" style="position:absolute;left:84px;top:0;font-size:62px">{tx}</span>',
           style=f"left:150px;top:{260 + i * 125}px;width:1240px;height:90px")
    risca(c, f"#rs-c{i}", t, 80, 0.22); escreve(c, f"#rs-i{i} span", t + 0.05, 0.5); c.sfx("pop", t)
c.salvar()

# =============================================================== 11 PRÓXIMA
c = Cena("proxima", 21)
t_ins = L("proxima", "inscreve"); t_sin = L("proxima", "sino"); t_ate = L("proxima", "ate")
c.clip("px-a", 0.1, c.dur, "próxima aula:", cls="mao ab", style="left:150px;top:150px;font-size:64px")
c.clip("px-n", 0.25, c.dur, "AULA 02", cls="tit ab", style="left:150px;top:230px;font-size:170px")
c.clip("px-tag", 0.5, c.dur, "GEOGRAFIA", cls="pil", style=f"left:160px;top:430px;background:{G}")
c.clip("px-t", 0.6, c.dur, "O MAPA MENTE<br>PRA VOCÊ", cls="tit ab", style="left:160px;top:520px;font-size:96px")
sobe(c, "#px-a", 0.1); bate(c, "#px-n", 0.25, 1.4, 0, "whoosh"); bate(c, "#px-tag", 0.5, 1.4); sobe(c, "#px-t", 0.6)
c.clip("px-ins", t_ins, c.dur, "INSCREVA-SE", cls="pil", style="left:160px;top:800px;background:#E62117;color:#fff;font-size:40px;height:84px;line-height:84px;border-radius:42px;padding:0 40px")
c.clip("px-sin", t_sin, c.dur, f'<svg width="84" height="84" viewBox="0 0 84 84"><circle cx="42" cy="42" r="42" fill="{AM}"/><path d="M 42 18 C 30 18 26 28 26 38 L 26 50 L 20 58 L 64 58 L 58 50 L 58 38 C 58 28 54 18 42 18 Z M 36 62 C 36 70 48 70 48 62" fill="#0C1411"/></svg>', style="left:520px;top:800px")
bate(c, "#px-ins", t_ins, 1.5, -4, "click"); bate(c, "#px-sin", t_sin, 1.8, 20, "bell")
c.t(f'tl.fromTo("#px-sin svg",{{rotation:-18}},{{rotation:18,duration:0.1,yoyo:true,repeat:7,ease:"sine.inOut",transformOrigin:"50% 20%"}},{t_sin+0.2:.3f});')
c.clip("px-moe", t_ate, c.dur, '<img src="assets/img/moeda.png" alt="" style="width:100%;height:100%" />', style="left:700px;top:790px;width:110px;height:110px")
c.clip("px-h", t_ate, c.dur, "@curiosidades.historicas.ia", cls="rot ab", style="left:830px;top:822px;font-size:38px")
c.t(f'tl.fromTo("#px-moe",{{scale:0,rotationY:-360}},{{scale:1,rotationY:0,duration:0.5,ease:"back.out(1.6)"}},{t_ate:.3f});'); sobe(c, "#px-h", t_ate + 0.1)
c.salvar()

# =============================================================== PROFESSOR (camada contínua)
import array
raw = subprocess.check_output(["ffmpeg", "-v", "error", "-i", str(ROOT / "assets/audio/narracao.mp3"), "-ac", "1", "-ar", "16000", "-f", "s16le", "-"])
a = array.array("h"); a.frombytes(raw)
FPS = 30; n = 16000 // FPS; rms = []
for i in range(0, len(a) - n, n):
    seg = a[i:i + n]; rms.append(math.sqrt(sum(x * x for x in seg) / n))
srt = sorted(rms); ref = srt[int(len(srt) * 0.95)] or 1
boca = "".join("0" if v < ref * 0.08 else ("1" if v < ref * 0.45 else "2") for v in rms)
# suaviza: ignora mudanças de 1 quadro
b = list(boca)
for i in range(1, len(b) - 1):
    if b[i - 1] == b[i + 1] != b[i]: b[i] = b[i - 1]
boca = "".join(b)
POS = {"fora": (0, 1250, 0.7), "grande": (1250, 150, 1.0), "coluna": (1500, 430, 0.66)}
estados = [(0, "fora"), (INI["vinheta"] + 0.9, "grande"), (INI["crise"] + 0.2, "coluna"), (INI["proxima"], "grande")]
js = []
x0, y0, s0 = 1500, 1250, 0.66
js.append(f'tl.set("#pf-pos",{{x:1500,y:1250,scale:0.66,transformOrigin:"0% 0%"}},0);')
js.append(f'tl.fromTo("#pf-pos",{{x:1250,y:900,scale:1}},{{x:1250,y:150,scale:1,duration:0.45,ease:"back.out(1.5)",immediateRender:false}},{INI["vinheta"] + 0.9:.3f});')
js.append(f'tl.fromTo("#pf-sq",{{scaleX:0.86,scaleY:1.18,transformOrigin:"50% 100%"}},{{scaleX:1,scaleY:1,duration:0.5,ease:"elastic.out(1,0.45)",immediateRender:false}},{INI["vinheta"] + 1.2:.3f});')
SFX.append(("boing", INI["vinheta"] + 0.95))
js.append(f'tl.to("#pf-pos",{{x:1500,y:430,scale:0.66,duration:0.5,ease:"power3.inOut"}},{INI["crise"] + 0.1:.3f});')
js.append(f'tl.to("#pf-pos",{{x:1250,y:150,scale:1,duration:0.5,ease:"power3.inOut"}},{INI["proxima"]:.3f});')
# respiração e medalhão
js.append(f'tl.to("#pp-corpo",{{y:-6,duration:0.8,ease:"sine.inOut",yoyo:true,repeat:{int(TOTAL / 0.8)}}},0);')
js.append(f'tl.fromTo("#pp-moeda",{{rotation:-6,svgOrigin:"300 636"}},{{rotation:6,svgOrigin:"300 636",duration:0.9,ease:"sine.inOut",yoyo:true,repeat:{int(TOTAL / 0.9)}}},0);')
# piscadas
r = random.Random(3); t = 2.0
while t < TOTAL - 1:
    js.append(f'tl.to("#pp-olhoE, #pp-olhoD",{{scaleY:0.1,transformOrigin:"50% 50%",duration:0.06}},{t:.2f});tl.to("#pp-olhoE, #pp-olhoD",{{scaleY:1,duration:0.09}},{t + 0.08:.2f});')
    t += r.uniform(2.6, 4.8)
# eureka nos macetes e alertas
EUR = [cue("tres", "macete"), cue("funciona", "macete"), cue("anota", "anota"), cue("fora", "macete"), cue("pegadinha", "opa"), cue("resposta", "letra"), cue("gancho", "fica") + 999]
for te in EUR:
    if te > TOTAL: continue
    js.append(f'tl.set("#pp-olhos",{{opacity:0}},{te:.2f});tl.set("#pp-esp",{{opacity:1}},{te:.2f});tl.set("#pp-olhos",{{opacity:1}},{te + 2.2:.2f});tl.set("#pp-esp",{{opacity:0}},{te + 2.2:.2f});')
    js.append(f'tl.fromTo("#pp-esp",{{rotation:0,svgOrigin:"300 398"}},{{rotation:25,svgOrigin:"300 398",duration:0.25,ease:"sine.inOut",yoyo:true,repeat:7}},{te:.2f});')
    js.append(f'tl.to("#pp-sobE",{{y:-22,rotation:-8,svgOrigin:"240 330",duration:0.15,ease:"back.out(3)"}},{te:.2f});tl.to("#pp-sobE",{{y:0,rotation:0,svgOrigin:"240 330",duration:0.3}},{te + 2.2:.2f});')
    js.append(f'tl.to("#pp-sobD",{{y:-22,rotation:8,svgOrigin:"360 330",duration:0.15,ease:"back.out(3)"}},{te:.2f});tl.to("#pp-sobD",{{y:0,rotation:0,svgOrigin:"360 330",duration:0.3}},{te + 2.2:.2f});')
    js.append(f'tl.fromTo("#pp-bracoD",{{rotation:0,svgOrigin:"450 650"}},{{rotation:-16,svgOrigin:"450 650",duration:0.12,ease:"power2.out",yoyo:true,repeat:5}},{te:.2f});')
    js.append(f'tl.fromTo("#pf-sq",{{scaleY:1}},{{scaleY:1.06,transformOrigin:"50% 100%",duration:0.12,yoyo:true,repeat:1}},{te:.2f});')
    SFX.append(("boing", round(te, 2)))
# inclinações de cabeça aleatórias enquanto fala
r = random.Random(9); t = 40.0
while t < TOTAL - 3:
    ang = r.choice((-7, -5, 5, 7))
    js.append(f'tl.to("#pp-cab",{{rotation:{ang},svgOrigin:"300 570",duration:0.5,ease:"sine.inOut"}},{t:.2f});tl.to("#pp-cab",{{rotation:0,svgOrigin:"300 570",duration:0.6,ease:"sine.inOut"}},{t + r.uniform(1.2, 2.2):.2f});')
    t += r.uniform(5, 9)
# boca sincronizada pela energia do áudio
js.append(f'''const BOCA="{boca}";
      const bs=[document.querySelector("#pp-b0"),document.querySelector("#pp-b1"),document.querySelector("#pp-b2")];
      tl.to({{v:0}},{{v:1,duration:{TOTAL},ease:"none",onUpdate:function(){{const f=Math.floor(this.time()*{FPS});const e=(f>=0&&f<BOCA.length)?+BOCA[f]:0;for(let k=0;k<3;k++)bs[k].setAttribute("opacity",k===e?1:0);}}}},0);''')
write("professor", TOTAL, "#pf-pos { position:absolute; left:0; top:0; width:600px; height:900px; }",
      f'<div id="pf-pos" class="clip" data-start="0" data-duration="{TOTAL}" data-track-index="1"><div id="pf-sq">{professor("pp", "aponta", 600)}</div></div>', "\n      ".join(js))

# =============================================================== LEGENDAS
HIDE = [(INI["vinheta"], INI["crise"] + 0.1), (INI["questao"], INI["questao"] + 0.0001)]
grupos, cur = [], []
for i, w in enumerate(WORDS):
    if w["sec"] in ("vinheta",):
        if cur: grupos.append(cur); cur = []
        continue
    cur.append(w); nx = WORDS[i + 1] if i + 1 < len(WORDS) else None
    if len(cur) >= 5 or re.search(r"[.,!?:;…]$", w["text"]) or nx is None or nx["start"] - w["end"] > 0.3 or nx["sec"] != w["sec"]:
        grupos.append(cur); cur = []
if cur: grupos.append(cur)
spans, js = [], []; prev = 0.0
for gi, g in enumerate(grupos):
    st = max(prev, g[0]["start"] - 0.05); nxs = grupos[gi + 1][0]["start"] - 0.05 if gi + 1 < len(grupos) else TOTAL
    en = min(g[-1]["end"] + 0.35, nxs); st, en = round(st, 3), round(en, 3); prev = en
    ws = []
    for wi, w in enumerate(g):
        ws.append(f'<span id="lg{gi}w{wi}">{w["text"].upper()}</span>')
        js.append(f'tl.set("#lg{gi}w{wi}",{{color:"{AM}"}},{w["start"]});')
        if wi + 1 < len(g): js.append(f'tl.set("#lg{gi}w{wi}",{{color:"#fff"}},{g[wi + 1]["start"]});')
    top = 975 if g[0]["sec"] in ("questao", "resposta") else 955
    spans.append(f'<div id="lg{gi}" class="grp clip" data-start="{st}" data-duration="{round(en - st, 3)}" data-track-index="1" style="top:{top}px">{" ".join(ws)}</div>')
    js.append(f'tl.fromTo("#lg{gi}",{{scale:0.9,opacity:0}},{{scale:1,opacity:1,duration:0.1,ease:"power2.out"}},{st});')
write("legendas", TOTAL, ".grp { position:absolute; left:40px; width:1400px; text-align:center; font-family:Montserrat,sans-serif; font-weight:900; font-size:52px; line-height:1.1; color:#fff; text-shadow:0 3px 0 rgba(0,0,0,.6), 0 6px 22px rgba(0,0,0,.9); white-space:nowrap; }",
      "\n".join(spans), "\n      ".join(js))

# =============================================================== GRANULAÇÃO + INDEX
gr = (ROOT.parent / "identidade/compositions/granulacao.html").read_text()
gr = re.sub(r'data-duration="[\d.]+"', f'data-duration="{TOTAL}"', gr)
P.joinpath("granulacao.html").write_text(gr)
hosts = []
for i, n in enumerate(ORD):
    hosts.append(f'<div id="s{i:02d}" data-composition-id="{n}" data-composition-src="compositions/{n}.html" data-start="{INI[n]}" data-duration="{DUR[n]}" data-track-index="1" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:1"></div>')
for cid, cena in CAPS:
    hosts.append(f'<div id="h{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{INI[cena]}" data-duration="3.0" data-track-index="4" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:5"></div>')
musica = []; t = 0.0; k = 0
while t < TOTAL:
    dd = round(min(136.6, TOTAL - t), 3)
    musica.append(f'<audio id="mus{k}" class="clip" src="assets/audio/sneaky-snitch.mp3" data-start="{round(t,3)}" data-duration="{dd}" data-track-index="{7 + k}" data-volume="0.075"></audio>')
    t += 136.6; k += 1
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
      {chr(10).join("      " + h for h in hosts)}
      <div id="hprof" data-composition-id="professor" data-composition-src="compositions/professor.html" data-start="0" data-duration="{TOTAL}" data-track-index="2" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:10"></div>
      <div id="hleg" data-composition-id="legendas" data-composition-src="compositions/legendas.html" data-start="0" data-duration="{TOTAL}" data-track-index="3" data-track-kind="captions" data-width="1920" data-height="1080" style="z-index:20"></div>
      <div id="hgr" data-composition-id="granulacao" data-composition-src="compositions/granulacao.html" data-start="0" data-duration="{TOTAL}" data-track-index="5" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:30"></div>
      <audio id="narracao" class="clip" src="assets/audio/narracao.mp3" data-start="0" data-duration="{round(SEC['proxima']['ini'] + SEC['proxima']['dur_audio'], 3)}" data-track-index="6" data-volume="1"></audio>
      {chr(10).join("      " + m for m in musica)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      window.__timelines["main"] = gsap.timeline({{ paused: true }});
    </script>
  </body>
</html>
""")
json.dump(sorted(SFX, key=lambda x: x[1]), open(ROOT / "tools/sfx.json", "w"))
json.dump({n: [INI[n], FIM[n]] for n in ORD}, open(ROOT / "tools/cenas_tempos.json", "w"), indent=1)
print("ok", TOTAL, "s ·", len(SFX), "efeitos")
for n in ORD: print(f"  {n:10s} {INI[n]:7.2f} → {FIM[n]:7.2f}")
