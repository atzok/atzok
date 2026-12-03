"""Cenas do reel APP (04/12/2026) para producao/pipeline/gerar_reel.py.

Roteiro em reel.json; plano de cenas em ../03-cenas.md. Cada entrada é presa a uma palavra da fala
(âncora), então o mesmo código serve para o animatic (tempos estimados) e para o final (Whisper).

Transições com intenção (uma por troca de cena):
  hook -> pedido      o ícone do app cresce até cobrir a tela de laranja; o laranja encolhe e vira a barra da conversa
  pedido -> revelacao corte invisível: a revelação começa com a conversa no mesmo lugar
  revelacao -> aviso  cortina laranja varre da esquerda e sai pela direita
  aviso -> cta        o cartão preto da regra cresce até a tela inteira; o laranja abre em círculo de dentro dele
"""
from __future__ import annotations

PAPEL, TINTA, LARANJA, VERDE = "#F3EFE6", "#141414", "#EB4E12", "#1F9D55"
CLARO = "#FBF9F4"

# Bonequinho alongando (ícone do app de exemplo), pixel art própria.
BONECO = [
    "#...###...#",
    ".#..###..#.",
    "..#.###.#..",
    "...#####...",
    "....###....",
    "....###....",
    "....###....",
    "...##.##...",
    "...#...#...",
    "..##...##..",
]
# Seta do mouse em pixel: 1 = contorno, 2 = miolo.
SETA = [
    "1.........",
    "11........",
    "121.......",
    "1221......",
    "12221.....",
    "122221....",
    "1222221...",
    "12222221..",
    "122222221.",
    "1222211111",
    "12212221..",
    "121.1221..",
    "11...1221.",
    "......11..",
]


def pixel(grade: list[str], cel: int, cores: dict, extra: str = "") -> str:
    w, h = len(grade[0]) * cel, len(grade) * cel
    rects = []
    for y, linha in enumerate(grade):
        for x, ch in enumerate(linha):
            if ch in cores:
                rects.append(f'<rect x="{x * cel}" y="{y * cel}" width="{cel}" height="{cel}" fill="{cores[ch]}"/>')
    return (f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" shape-rendering="crispEdges" {extra}>'
            + "".join(rects) + "</svg>")


def boneco(cel: int, cor: str = TINTA) -> str:
    return pixel(BONECO, cel, {"#": cor})


def seta(cel: int = 5) -> str:
    return pixel(SETA, cel, {"1": TINTA, "2": PAPEL})


def icone_app(px: int, glifo: int, extra_style: str = "", id_: str = "") -> str:
    """Ícone do app de exemplo: quadrado arredondado laranja com o bonequinho."""
    cel = max(2, glifo // 11)
    gw, gh = 11 * cel, 10 * cel
    idattr = f'id="{id_}" ' if id_ else ""
    return (f'<div {idattr}class="abs" style="width:{px}px;height:{px}px;border-radius:{int(px * 0.24)}px;'
            f'background:{LARANJA};border:{max(3, px // 40)}px solid {TINTA};{extra_style}">'
            f'<div class="abs" style="left:{(px - gw) / 2 - max(3, px // 40):.0f}px;top:{(px - gh) / 2 - max(3, px // 40):.0f}px">'
            f'{boneco(cel)}</div></div>')


def tt(a, *palavras, frac: float | None = None, fim: bool = False) -> float:
    """Âncora com alternativas (para o gancho B) e, no último caso, fração da cena."""
    for p in palavras:
        try:
            return a.t(p, fim=fim)
        except KeyError:
            continue
    if frac is not None:
        return round(a.fim * frac, 3)
    raise KeyError(f"nenhuma âncora {palavras} na cena {a.c['id']}")


def digitar(G, prefixo: str, texto: str, t0: float, passo: float) -> tuple[str, str, float]:
    """Como G.digitar, mas com espaço normal (o texto quebra linha dentro do balão)."""
    spans, js = [], []
    for k, ch in enumerate(texto):
        cid = f"{prefixo}{k}"
        spans.append(f'<span id="{cid}" style="display:none">{G.E(ch)}</span>')
        js.append(f'      tl.set("#{cid}", {{ display: "inline" }}, {t0 + k * passo:.3f});')
    return "".join(spans), "\n".join(js), t0 + len(texto) * passo


def f3(x: float) -> str:
    return f"{max(0.0, x):.3f}"


# ------------------------------------------------------------------ peças reaproveitadas
PEDIDO = "faz um app que me lembra de alongar a cada hora"
JANELA = dict(left=120, top=300, w=768, h=760)          # janela da conversa
PAINEL = dict(left=30, top=300, w=708, h=430)           # artefato, relativo à janela


def css_comum() -> str:
    return f"""
    #root .win {{ border:4px solid {TINTA}; border-radius:28px; background:{CLARO}; overflow:hidden; }}
    #root .head {{ left:0; top:0; width:100%; height:64px; background:{TINTA}; }}
    #root .dot {{ position:absolute; top:22px; width:20px; height:20px; border-radius:50%; background:{PAPEL}; opacity:.55; }}
    #root .balao {{ left:208px; top:92px; width:530px; padding:18px 26px 20px; background:{TINTA}; color:{PAPEL};
      border-radius:28px 28px 8px 28px; font-weight:700; font-size:34px; line-height:1.24; }}
    #root .painel {{ border:3px solid {TINTA}; border-radius:22px; background:#FFFFFF; overflow:hidden; }}
    #root .ph {{ left:0; top:0; width:100%; height:58px; border-bottom:3px solid {TINTA}; background:{PAPEL}; }}
    #root .sk {{ background:rgba(20,20,20,.12); border-radius:12px; }}
    #root .pill {{ border:4px solid {TINTA}; border-radius:44px; font-weight:900; }}
    """


def cabecalho(rotulo: str) -> str:
    return (f'<div class="abs head"><div class="dot" style="left:24px"></div><div class="dot" style="left:56px"></div>'
            f'<div class="dot" style="left:88px"></div>'
            f'<div class="abs mono" style="left:130px;top:12px;font-size:28px;color:{PAPEL}">{rotulo}</div></div>')


def ui_app(pre: str, visivel: bool) -> str:
    """Interface do app de exemplo dentro do painel (título, cronômetro, boneco, botão)."""
    op = "" if visivel else "opacity:0;"
    return f"""
        <div id="{pre}-r0" class="abs" style="left:30px;top:78px;font-weight:900;font-size:40px;{op}">Hora de alongar</div>
        <div id="{pre}-r1" class="abs wm" style="left:28px;top:142px;font-size:118px;line-height:1;{op}"><span id="{pre}-tm">60:00</span></div>
        <div id="{pre}-r2" class="abs" style="left:500px;top:120px;{op}">{boneco(16, LARANJA)}</div>
        <div id="{pre}-r3" class="abs pill" style="left:30px;top:300px;width:230px;height:84px;background:{LARANJA};{op}">
          <div class="abs" style="left:0;top:18px;width:100%;text-align:center;font-size:34px">pausar</div></div>
        <div id="{pre}-r4" class="abs mono" style="left:290px;top:322px;font-size:28px;{op}">a cada 1 hora</div>"""


def contagem(pre: str, t0: float, t1: float, inicio: int = 3600) -> str:
    """Cronômetro do app descendo 1 s por segundo entre t0 e t1 (tempo local da cena)."""
    js, k = [], 0
    while t0 + k <= t1:
        s = inicio - k
        js.append(f'      tl.set("#{pre}-tm", {{ textContent: "{s // 60:02d}:{s % 60:02d}" }}, {t0 + k:.3f});')
        k += 1
    return "\n".join(js)


# ------------------------------------------------------------------ cena 1 · hook
def cena_hook(G, a):
    t_frase = tt(a, "frase", frac=0.35)
    t_app = tt(a, "app", "aplicativo", frac=0.2)
    t_vira = max(tt(a, "vira", "instalar", frac=0.55) - 0.2, t_app + 0.6)
    t_ico = tt(a, "icone", "computador", frac=0.72)
    t_comp = tt(a, "computador", frac=0.85)
    linha1, js1, _ = digitar(G, "hk-c", "faz um app que me lembra", 0.05, 0.034)
    linha2, js2, t_fim_tipo = digitar(G, "hk-d", "de alongar a cada hora", 0.05 + 24 * 0.034, 0.034)
    px_app = G.M.pixel_svg("APP", cel=16, cor=LARANJA, id_prefixo="hk-px", classe_px="hk-px")
    n_px = G.M.pixel_count("APP")
    # dock (barra de apps) e posições
    dock_y, slot = 936, 3
    icons = ""
    for k in range(5):
        x = 30 + k * 136
        if k == slot:
            continue
        icons += f'<div id="hk-di{k}" class="abs" style="left:{x}px;top:18px;width:100px;height:100px;border-radius:26px;background:rgba(20,20,20,{0.10 + 0.04 * k:.2f});border:3px solid rgba(20,20,20,.25)"></div>'
    slot_x = 170 + 30 + slot * 136          # absoluto
    confete = ""
    for k in range(10):
        confete += f'<div id="hk-cf{k}" class="abs hk-cf" style="left:530px;top:820px"></div>'
    corpo = f"""
    <div id="hk-rot" class="abs mono" style="left:120px;top:300px;font-size:28px;letter-spacing:.14em;opacity:.75">DÁ PRA FAZER HOJE</div>
    <div id="hk-t1" class="abs wm" style="left:120px;top:348px;font-size:104px">UMA FRASE</div>
    <svg id="hk-risco" class="abs" style="left:356px;top:446px" width="420" height="40" viewBox="0 0 420 40">
      <path id="hk-risco-p" d="M6 26 C 120 10, 260 8, 414 18" fill="none" stroke="{LARANJA}" stroke-width="11" stroke-linecap="round" stroke-dasharray="440" stroke-dashoffset="440"/>
    </svg>
    <div id="hk-t2" class="abs wm" style="left:120px;top:500px;font-size:104px;opacity:0">VIRA</div>
    <div id="hk-px" class="abs" style="left:478px;top:478px;width:272px">{px_app}</div>
    <div id="hk-box" class="abs" style="left:120px;top:690px;width:768px;height:170px;border:4px solid {TINTA};border-radius:22px;background:{CLARO}">
      <div id="hk-txt" class="abs mono" style="left:28px;top:26px;font-size:36px;line-height:1.5">{linha1}<br>{linha2}<span id="hk-cur" style="display:inline-block;width:20px;height:36px;background:{LARANJA};vertical-align:-6px;margin-left:4px"></span></div>
    </div>
    <div id="hk-ico" class="abs" style="left:440px;top:700px;width:200px;height:200px;opacity:0">{icone_app(200, 132)}</div>
    <div id="hk-onda" class="abs" style="left:440px;top:700px;width:200px;height:200px;border-radius:50%;border:6px solid {LARANJA};opacity:0"></div>
    {confete}
    <div id="hk-dock" class="abs" style="left:170px;top:{dock_y}px;width:740px;height:136px;border-radius:40px;background:rgba(20,20,20,.07);border:3px solid rgba(20,20,20,.3);opacity:0">
      {icons}
      <div id="hk-dot" class="abs" style="left:{30 + slot * 136 + 42}px;top:124px;width:16px;height:6px;border-radius:3px;background:{LARANJA};opacity:0"></div>
    </div>
    <div id="hk-zoom" class="abs" style="left:{slot_x}px;top:{dock_y + 18}px;width:100px;height:100px;border-radius:26px;background:{LARANJA};opacity:0"></div>"""
    css = f"""
    #root .hk-cf {{ width:22px; height:22px; background:{LARANJA}; opacity:0; }}
    """
    # trajetórias do confete (determinísticas)
    import math
    js_cf = []
    for k in range(10):
        ang = math.radians(k * 36 + 18)
        dx, dy = math.cos(ang) * (190 + 30 * (k % 3)), math.sin(ang) * (170 + 30 * (k % 2))
        js_cf.append(f'      tl.fromTo("#hk-cf{k}", {{ opacity: 1, x: 0, y: 0, rotation: 0 }}, {{ opacity: 0, x: {dx:.0f}, y: {dy:.0f}, rotation: {90 + k * 20}, duration: 0.6, ease: "power3.out", immediateRender: false }}, {f3(t_vira + 0.42)});')
    ico_x, ico_y = 440, 700
    alvo_x, alvo_y = slot_x, dock_y + 18       # ícone pousa no espaço vazio da dock
    js = "\n".join([
        # quadro 0 já legível: título assentando, caixa digitando
        f'      tl.fromTo("#hk-t1", {{ scale: 1.08, transformOrigin: "0% 50%" }}, {{ scale: 1, duration: 0.5, ease: "expo.out" }}, 0);',
        f'      tl.fromTo("#hk-box", {{ y: 26 }}, {{ y: 0, duration: 0.45, ease: "expo.out" }}, 0);',
        js1, js2,
        f'      tl.fromTo("#hk-risco-p", {{ strokeDashoffset: 440 }}, {{ strokeDashoffset: 0, duration: 0.4, ease: "power2.out" }}, {f3(t_frase)});',
        # "vira": VIRA bate, APP monta em pixel, a caixa vira ícone
        f'      tl.fromTo("#hk-t2", {{ opacity: 0, scale: 1.7, transformOrigin: "0% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.32, ease: "back.out(2.2)" }}, {f3(t_app - 0.08)});',
        f'      tl.fromTo(".hk-px", {{ opacity: 0, scale: 0, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.18, ease: "back.out(3)", stagger: {{ each: {0.38 / n_px:.4f}, from: "start" }} }}, {f3(t_app)});',
        f'      tl.to("#hk-txt", {{ opacity: 0, duration: 0.12 }}, {f3(t_vira)});',
        f'      tl.to("#hk-box", {{ x: {ico_x + 100 - 504}, y: {ico_y + 100 - 775}, scaleX: {200 / 768:.4f}, scaleY: {200 / 170:.4f}, backgroundColor: "{LARANJA}", duration: 0.42, ease: "power4.inOut" }}, {f3(t_vira)});',
        f'      tl.fromTo("#hk-ico", {{ opacity: 0, scale: 0.9 }}, {{ opacity: 1, scale: 1, duration: 0.16 }}, {f3(t_vira + 0.36)});',
        f'      tl.set("#hk-box", {{ opacity: 0 }}, {f3(t_vira + 0.5)});',
        f'      tl.fromTo("#hk-onda", {{ opacity: 0.9, scale: 1 }}, {{ opacity: 0, scale: 2.4, duration: 0.55, ease: "power2.out", immediateRender: false }}, {f3(t_vira + 0.42)});',
        *js_cf,
        # "ícone": a dock sobe e o ícone pula para dentro dela
        f'      tl.fromTo("#hk-dock", {{ opacity: 0, y: 120 }}, {{ opacity: 1, y: 0, duration: 0.4, ease: "expo.out" }}, {f3(t_ico - 0.1)});',
        f'      tl.to("#hk-ico", {{ keyframes: [ {{ y: -60, scale: 1.06, duration: 0.22, ease: "power2.out" }}, '
        f'{{ x: {alvo_x - ico_x - 50}, y: {alvo_y - ico_y - 50}, scale: 0.5, duration: 0.32, ease: "power2.in" }}, '
        f'{{ scaleY: 0.42, scaleX: 0.58, duration: 0.07 }}, {{ scaleY: 0.5, scaleX: 0.5, duration: 0.22, ease: "back.out(4)" }} ] }}, {f3(t_ico)});',
        f'      tl.fromTo("#hk-dot", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.15 }}, {f3(t_ico + 0.62)});',
        f'      tl.fromTo("#hk-di0, #hk-di1, #hk-di2, #hk-di4", {{ y: 0 }}, {{ y: -10, duration: 0.12, yoyo: true, repeat: 1, stagger: 0.04 }}, {f3(t_ico + 0.6)});',
        f'      tl.fromTo("#hk-cur", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.01, repeat: 3, yoyo: true, repeatDelay: 0.25 }}, {f3(t_fim_tipo)});',
        # saída: o ícone cresce até cobrir a tela (vira o laranja da próxima cena)
        f'      tl.set("#hk-zoom", {{ opacity: 1 }}, {f3(max(t_comp + 0.2, a.fim - 0.34))});',
        f'      tl.to("#hk-zoom", {{ scale: 24, borderRadius: 4, duration: 0.34, ease: "power3.in" }}, {f3(max(t_comp + 0.2, a.fim - 0.34))});',
    ])
    return corpo, css, js


# ------------------------------------------------------------------ cena 2 · pedido
def cena_pedido(G, a):
    t_faz = tt(a, "faz", frac=0.08)
    t_hora = tt(a, "hora", frac=0.55, fim=True)
    t_claude = tt(a, "claude", frac=0.62)
    t_monta = tt(a, "monta", frac=0.7)
    t_conv = tt(a, "conversa", frac=0.85)
    passo = max(0.02, (t_hora - t_faz) / len(PEDIDO))
    tipo, js_tipo, _ = digitar(G, "pd-c", PEDIDO, t_faz, passo)
    J, P = JANELA, PAINEL
    sk = [(30, 80, 300, 40), (30, 142, 420, 130), (480, 120, 200, 170), (30, 300, 230, 84), (290, 322, 260, 34)]
    skel = "".join(f'<div id="pd-sk{k}" class="abs sk" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;opacity:0"></div>'
                   for k, (x, y, w, h) in enumerate(sk))
    codigo = ["&lt;div class=\"timer\"&gt;", "lembrar(60 * 60)", "notificar(\"Hora de alongar\")",
              "&lt;button&gt;pausar&lt;/button&gt;", "boneco.alongar()", "salvar(\"feitos hoje\")"]
    linhas_cod = "".join(f'<div style="height:44px;white-space:nowrap">{c}</div>' for c in codigo * 2)
    corpo = f"""
    <div id="pd-win" class="abs win" style="left:{J['left']}px;top:{J['top']}px;width:{J['w']}px;height:{J['h']}px;opacity:0">
      {cabecalho("nova conversa")}
      <div id="pd-bal" class="abs balao" style="opacity:0">{tipo}</div>
      <div id="pd-ai" class="abs mono" style="left:30px;top:244px;font-size:28px;font-weight:700;opacity:0">Claude
        <span id="pd-pz0" class="pd-pz"></span><span id="pd-pz1" class="pd-pz"></span><span id="pd-pz2" class="pd-pz"></span></div>
      <div id="pd-pan" class="abs painel" style="left:{P['left']}px;top:{P['top']}px;width:{P['w']}px;height:{P['h']}px;opacity:0">
        <div class="abs ph"><div class="abs mono" style="left:22px;top:12px;font-size:28px">lembrete-de-alongar</div>
          <div class="abs" style="right:18px;top:10px;width:58px;height:34px;border-radius:10px;border:3px solid {TINTA};text-align:center;font-weight:900;font-size:28px;line-height:22px">···</div></div>
        <div id="pd-cod" class="abs mono" style="left:30px;top:76px;width:640px;height:340px;overflow:hidden;font-size:28px;color:{TINTA};opacity:0">
          <div id="pd-codi">{linhas_cod}</div></div>
        {skel}
        {ui_app("pd", False)}
        <div id="pd-shine" class="abs" style="left:-260px;top:0;width:200px;height:100%;background:linear-gradient(100deg,rgba(255,255,255,0),rgba(235,78,18,.28),rgba(255,255,255,0));transform:skewX(-14deg)"></div>
      </div>
    </div>
    <div id="pd-zoom" class="abs" style="left:0;top:0;width:1080px;height:1920px;background:{LARANJA}"></div>"""
    css = css_comum() + f"""
    #root .pd-pz {{ display:inline-block; width:14px; height:14px; margin-left:8px; background:{LARANJA}; vertical-align:2px; opacity:.25; }}
    """
    t_real = max(t_conv - 0.05, t_monta + 0.9)
    js = [
        # entrada: o laranja da cena anterior encolhe e vira a barra da conversa
        f'      tl.set("#pd-win", {{ opacity: 1 }}, 0);',
        f'      tl.fromTo("#pd-zoom", {{ x: 0, y: 0, scaleX: 1, scaleY: 1, transformOrigin: "0% 0%" }}, {{ x: {J["left"]}, y: {J["top"]}, scaleX: {J["w"] / 1080:.4f}, scaleY: {64 / 1920:.4f}, duration: 0.42, ease: "power4.inOut" }}, 0);',
        f'      tl.to("#pd-zoom", {{ backgroundColor: "{TINTA}", duration: 0.2 }}, 0.3);',
        f'      tl.to("#pd-zoom", {{ opacity: 0, duration: 0.1 }}, 0.5);',
        f'      tl.fromTo("#pd-win", {{ clipPath: "inset(0 0 100% 0 round 28px)" }}, {{ clipPath: "inset(0 0 0% 0 round 28px)", duration: 0.5, ease: "power3.out" }}, 0.28);',
        f'      tl.fromTo("#pd-bal", {{ opacity: 0, scale: 0.6, transformOrigin: "100% 100%" }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2)" }}, {f3(t_faz - 0.2)});',
        js_tipo,
        # Claude "pensando"
        f'      tl.fromTo("#pd-ai", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.25, ease: "expo.out" }}, {f3(t_claude - 0.1)});',
        f'      tl.fromTo(".pd-pz", {{ opacity: 0.25 }}, {{ opacity: 1, duration: 0.12, stagger: 0.1, repeat: 3, yoyo: true }}, {f3(t_claude)});',
        # "monta": o painel abre, código corre, esqueleto aparece peça por peça
        f'      tl.fromTo("#pd-pan", {{ opacity: 0, scaleY: 0.2, transformOrigin: "50% 0%" }}, {{ opacity: 1, scaleY: 1, duration: 0.38, ease: "expo.out" }}, {f3(t_monta - 0.15)});',
        f'      tl.fromTo("#pd-cod", {{ opacity: 0 }}, {{ opacity: 0.28, duration: 0.15 }}, {f3(t_monta)});',
        f'      tl.fromTo("#pd-codi", {{ y: 0 }}, {{ y: -264, duration: {max(0.6, t_real - t_monta):.3f}, ease: "none" }}, {f3(t_monta)});',
    ]
    for k in range(len(sk)):
        js.append(f'      tl.fromTo("#pd-sk{k}", {{ opacity: 0, scaleX: 0.3, transformOrigin: "0% 50%" }}, {{ opacity: 1, scaleX: 1, duration: 0.22, ease: "expo.out" }}, {f3(t_monta + 0.12 + k * 0.11)});')
    # "conversa": o esqueleto vira a interface de verdade, com brilho passando
    js += [
        f'      tl.to("#pd-cod", {{ opacity: 0, duration: 0.15 }}, {f3(t_real)});',
        f'      tl.to(".sk", {{ opacity: 0, duration: 0.18, stagger: 0.05 }}, {f3(t_real)});',
    ]
    for k in range(5):
        js.append(f'      tl.fromTo("#pd-r{k}", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.26, ease: "back.out(2)" }}, {f3(t_real + 0.04 + k * 0.06)});')
    js += [
        f'      tl.fromTo("#pd-shine", {{ x: 0 }}, {{ x: 1100, duration: 0.6, ease: "power2.inOut" }}, {f3(t_real + 0.2)});',
        contagem("pd", t_real + 0.6, a.fim),
    ]
    return corpo, css, "\n".join(js)


# ------------------------------------------------------------------ cena 3 · revelação
def cena_revelacao(G, a):
    t_abre = tt(a, "abre", frac=0.05)
    t_menu = tt(a, "menu", frac=0.1)
    t_clica = tt(a, "clica", frac=0.18)
    t_inst = tt(a, "instalar", frac=0.25)
    t_app = tt(a, "app", frac=0.32)
    t_pronto = tt(a, "pronto", frac=0.45)
    t_ico = tt(a, "icone", frac=0.55)
    t_jan = tt(a, "janela", frac=0.65)
    t_prog = tt(a, "programa", frac=0.85)
    J, P = JANELA, PAINEL
    # janela da conversa já pronta (corte invisível com a cena anterior)
    itens = ["Copiar", "Compartilhar", "Instalar como app"]
    menu = "".join(
        f'<div id="rv-it{k}" class="abs rv-it" style="top:{12 + k * 74}px">{"<b>" if k == 2 else ""}{t}{"</b>" if k == 2 else ""}</div>'
        for k, t in enumerate(itens))
    dock_y = 940
    slot = 3
    icons = "".join(
        f'<div class="abs" style="left:{30 + k * 136}px;top:18px;width:100px;height:100px;border-radius:26px;'
        f'background:rgba(20,20,20,{0.10 + 0.04 * k:.2f});border:3px solid rgba(20,20,20,.25)"></div>'
        for k in range(5) if k != slot)
    corpo = f"""
    <div id="rv-win" class="abs win" style="left:{J['left']}px;top:{J['top']}px;width:{J['w']}px;height:{J['h']}px">
      {cabecalho("nova conversa")}
      <div class="abs balao">{G.E(PEDIDO)}</div>
      <div class="abs mono" style="left:30px;top:244px;font-size:28px;font-weight:700">Claude</div>
      <div id="rv-pan" class="abs painel" style="left:{P['left']}px;top:{P['top']}px;width:{P['w']}px;height:{P['h']}px">
        <div class="abs ph"><div class="abs mono" style="left:22px;top:12px;font-size:28px">lembrete-de-alongar</div>
          <div id="rv-dots" class="abs" style="right:18px;top:10px;width:58px;height:34px;border-radius:10px;border:3px solid {TINTA};text-align:center;font-weight:900;font-size:28px;line-height:22px">···</div></div>
        {ui_app("rv", True)}
      </div>
      <div id="rv-menu" class="abs" data-layout-allow-overlap data-layout-allow-occlusion style="left:300px;top:364px;width:430px;height:240px;border:4px solid {TINTA};border-radius:20px;background:{CLARO};box-shadow:10px 10px 0 rgba(20,20,20,.9);opacity:0">
        <div id="rv-hl" class="abs" style="left:8px;top:160px;width:406px;height:68px;border-radius:12px;background:{LARANJA};opacity:0"></div>
        {menu}
      </div>
      <div id="rv-modal" class="abs" data-layout-allow-overlap data-layout-allow-occlusion style="left:84px;top:300px;width:600px;height:250px;border:4px solid {TINTA};border-radius:24px;background:#FFFFFF;box-shadow:12px 12px 0 {TINTA};opacity:0">
        <div class="abs" style="left:34px;top:34px;font-weight:900;font-size:40px">Instalar como app?</div>
        <div class="abs pill" style="left:34px;top:130px;width:230px;height:80px;background:#FFFFFF"><div class="abs" style="left:0;top:16px;width:100%;text-align:center;font-size:32px">Cancelar</div></div>
        <div id="rv-ok" class="abs pill" style="left:290px;top:130px;width:270px;height:80px;background:{TINTA};color:{PAPEL}"><div class="abs" style="left:0;top:16px;width:100%;text-align:center;font-size:32px">Instalar</div></div>
      </div>
    </div>
    <div id="rv-cur" class="abs" style="left:640px;top:1140px;opacity:0">{seta(6)}</div>
    <div id="rv-rip" class="abs" style="left:0;top:0;width:60px;height:60px;border-radius:50%;border:5px solid {LARANJA};opacity:0"></div>

    <div id="rv-dock" class="abs" style="left:170px;top:{dock_y}px;width:740px;height:136px;border-radius:40px;background:rgba(20,20,20,.07);border:3px solid rgba(20,20,20,.3);opacity:0">
      {icons}
      <div id="rv-dico" class="abs" style="left:{30 + slot * 136}px;top:18px;width:100px;height:100px;opacity:0">{icone_app(100, 66)}</div>
      <div class="abs" style="left:{30 + slot * 136 + 42}px;top:124px;width:16px;height:6px;border-radius:3px;background:{LARANJA}"></div>
    </div>
    <div id="rv-aw" class="abs win" style="left:150px;top:340px;width:708px;height:520px;opacity:0;background:#FFFFFF">
      <div class="abs" style="left:0;top:0;width:100%;height:72px;background:{PAPEL};border-bottom:3px solid {TINTA}">
        <div class="abs" style="left:18px;top:10px">{icone_app(48, 33)}</div>
        <div class="abs" style="left:84px;top:14px;font-weight:800;font-size:32px">Lembrete de alongar</div>
      </div>
      <div class="abs" style="left:0;top:40px;width:100%;height:480px">{ui_app("rw", True)}</div>
    </div>
    <svg id="rv-c1" class="abs" style="left:528px;top:913px" width="260" height="190" viewBox="0 0 260 190">
      <path id="rv-c1p" d="M130 10 C 220 8, 252 70, 240 110 C 226 168, 120 186, 50 160 C 4 140, 6 60, 60 28 C 84 14, 110 10, 150 12" fill="none" stroke="{LARANJA}" stroke-width="9" stroke-linecap="round" stroke-dasharray="760" stroke-dashoffset="760"/>
    </svg>
    <div id="rv-a1" class="abs mono" style="left:572px;top:872px;font-size:28px;font-weight:700;opacity:0">ícone ↓</div>
    <svg id="rv-c2" class="abs" style="left:132px;top:322px" width="746" height="560" viewBox="0 0 746 560">
      <path id="rv-c2p" d="M20 30 L 726 18 L 732 536 L 14 544 Z" fill="none" stroke="{LARANJA}" stroke-width="9" stroke-linejoin="round" stroke-dasharray="2560" stroke-dashoffset="2560"/>
    </svg>
    <div id="rv-a2" class="abs mono" style="left:120px;top:290px;font-size:28px;font-weight:700;opacity:0">janela própria ↓</div>
    <div id="rv-wipe" class="abs" style="left:0;top:0;width:1080px;height:1920px;background:{LARANJA}"></div>"""
    css = css_comum() + f"""
    #root .rv-it {{ left:28px; width:380px; height:64px; font-size:32px; font-weight:700; line-height:64px; }}
    """
    cx0, cy0 = J["left"] + 300 + 340, J["top"] + P["top"] + 10       # botão ··· (absoluto, aprox.)
    item_y = J["top"] + 364 + 12 + 2 * 74 + 20
    ok_x, ok_y = J["left"] + 290 + 150, J["top"] + 300 + 150
    t_ok = t_app + 0.45
    t_sai = max(t_pronto - 0.15, t_ok + 0.3)
    js = [
        contagem("rv", 0, a.fim, 3600 - 4),
        contagem("rw", t_sai + 1.2, a.fim, 3600),
        # cursor vai ao menu
        f'      tl.fromTo("#rv-cur", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.15 }}, {f3(t_abre - 0.3)});',
        f'      tl.to("#rv-cur", {{ x: {cx0 + 40 - 640}, y: {cy0 + 380 - 360 - 1140}, duration: 0.38, ease: "power3.inOut" }}, {f3(t_abre - 0.15)});',
        f'      tl.fromTo("#rv-dots", {{ backgroundColor: "rgba(235,78,18,0)" }}, {{ backgroundColor: "{LARANJA}", duration: 0.1 }}, {f3(t_menu)});',
        f'      tl.fromTo("#rv-menu", {{ opacity: 0, scale: 0.85, y: -16, transformOrigin: "100% 0%" }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.26, ease: "back.out(2)" }}, {f3(t_menu + 0.05)});',
        f'      tl.fromTo(".rv-it", {{ opacity: 0, x: 16 }}, {{ opacity: 1, x: 0, duration: 0.2, stagger: 0.05 }}, {f3(t_menu + 0.1)});',
        # "clica": cursor desce até "Instalar como app"
        f'      tl.to("#rv-cur", {{ x: {J["left"] + 300 + 250 - 640}, y: {item_y - 1140}, duration: 0.34, ease: "power3.inOut" }}, {f3(t_clica - 0.1)});',
        f'      tl.fromTo("#rv-hl", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.1 }}, {f3(t_inst)});',
        f'      tl.fromTo("#rv-it2", {{ scale: 1 }}, {{ scale: 0.95, duration: 0.08, yoyo: true, repeat: 1 }}, {f3(t_inst)});',
        f'      tl.set("#rv-rip", {{ x: {J["left"] + 300 + 250 - 30}, y: {item_y - 30} }}, {f3(t_inst)});',
        f'      tl.fromTo("#rv-rip", {{ opacity: 1, scale: 0.4 }}, {{ opacity: 0, scale: 2.2, duration: 0.4, ease: "power2.out", immediateRender: false }}, {f3(t_inst)});',
        # "app": confirmação
        f'      tl.to("#rv-menu", {{ opacity: 0, duration: 0.12 }}, {f3(t_app)});',
        f'      tl.fromTo("#rv-modal", {{ opacity: 0, scale: 0.8 }}, {{ opacity: 1, scale: 1, duration: 0.28, ease: "back.out(2.2)" }}, {f3(t_app)});',
        f'      tl.to("#rv-cur", {{ x: {ok_x - 640}, y: {ok_y - 1140}, duration: 0.3, ease: "power3.inOut" }}, {f3(t_app + 0.08)});',
        f'      tl.fromTo("#rv-ok", {{ backgroundColor: "{TINTA}" }}, {{ backgroundColor: "{LARANJA}", scale: 0.94, duration: 0.1, yoyo: true, repeat: 1 }}, {f3(t_ok)});',
        f'      tl.set("#rv-rip", {{ x: {ok_x - 30}, y: {ok_y - 30} }}, {f3(t_ok)});',
        f'      tl.fromTo("#rv-rip", {{ opacity: 1, scale: 0.4 }}, {{ opacity: 0, scale: 2.4, duration: 0.4, ease: "power2.out", immediateRender: false }}, {f3(t_ok)});',
        # "pronto": a conversa sai, a dock sobe, o app abre de dentro do ícone
        f'      tl.to("#rv-cur", {{ opacity: 0, duration: 0.1 }}, {f3(t_sai)});',
        f'      tl.to("#rv-win", {{ x: -980, rotation: -6, scale: 0.86, duration: 0.5, ease: "power3.in" }}, {f3(t_sai)});',
        f'      tl.fromTo("#rv-dock", {{ opacity: 0, y: 140 }}, {{ opacity: 1, y: 0, duration: 0.38, ease: "expo.out" }}, {f3(t_sai + 0.2)});',
        f'      tl.fromTo("#rv-dico", {{ opacity: 0, y: -90, scale: 0.6 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.45, ease: "bounce.out" }}, {f3(t_sai + 0.35)});',
        f'      tl.fromTo("#rv-aw", {{ opacity: 0, scale: 0.08, x: 154, y: 148, transformOrigin: "50% 100%" }}, {{ opacity: 1, scale: 1, x: 0, y: 0, duration: 0.55, ease: "back.out(1.4)" }}, {f3(t_sai + 0.7)});',
        # "ícone" e "janela": círculos à mão
        f'      tl.fromTo("#rv-c1p", {{ strokeDashoffset: 760 }}, {{ strokeDashoffset: 0, duration: 0.45, ease: "power2.out" }}, {f3(max(t_ico, t_sai + 0.9))});',
        f'      tl.fromTo("#rv-a1", {{ opacity: 0, x: 20 }}, {{ opacity: 1, x: 0, duration: 0.25 }}, {f3(max(t_ico, t_sai + 0.9) + 0.2)});',
        f'      tl.fromTo("#rv-c2p", {{ strokeDashoffset: 2560 }}, {{ strokeDashoffset: 0, duration: 0.55, ease: "power2.inOut" }}, {f3(max(t_jan, t_sai + 1.2))});',
        f'      tl.fromTo("#rv-a2", {{ opacity: 0, y: -10 }}, {{ opacity: 1, y: 0, duration: 0.25 }}, {f3(max(t_jan, t_sai + 1.2) + 0.15)});',
        f'      tl.fromTo("#rv-aw", {{ rotation: 0 }}, {{ rotation: -1.5, duration: 0.12, yoyo: true, repeat: 3, ease: "sine.inOut" }}, {f3(t_prog)});',
        # saída: cortina laranja da esquerda
        f'      tl.fromTo("#rv-wipe", {{ x: -1080 }}, {{ x: 0, duration: 0.3, ease: "power3.in" }}, {f3(a.fim - 0.3)});',
    ]
    return corpo, css, "\n".join(js)


# ------------------------------------------------------------------ cena 4 · aviso
def cena_aviso(G, a):
    t_func = tt(a, "funciona", frac=0.02)
    t_plano = tt(a, "plano", frac=0.08)
    t_gratis = tt(a, "gratis", frac=0.12)
    t_mac = tt(a, "mac", frac=0.22)
    t_win = tt(a, "windows", frac=0.26)
    t_teste = tt(a, "teste", frac=0.36)
    t_poucos = tt(a, "liberando", frac=0.42)
    t_regra = tt(a, "regra", frac=0.6)
    t_acesso = tt(a, "acesso", frac=0.7)
    t_nao = tt(a, "nao", frac=0.66)
    t_outra = tt(a, "outra", frac=0.82)
    t_pessoa = tt(a, "pessoa", frac=0.88)
    cad = G.cadeado(PAPEL)
    tela = ('<svg width="34" height="30" viewBox="0 0 17 15" shape-rendering="crispEdges" fill="currentColor">'
            '<rect x="0" y="0" width="17" height="2"/><rect x="0" y="0" width="2" height="11"/><rect x="15" y="0" width="2" height="11"/>'
            '<rect x="0" y="9" width="17" height="2"/><rect x="7" y="11" width="3" height="2"/><rect x="4" y="13" width="9" height="2"/></svg>')
    corpo = f"""
    <div id="av-stage" class="abs" style="left:0;top:0;width:1080px;height:1920px">
      <div id="av-rot" class="abs mono" style="left:120px;top:300px;font-size:30px;letter-spacing:.12em;opacity:0">FUNCIONA ATÉ NO</div>
      <div id="av-plano" class="abs wm" style="left:120px;top:348px;font-size:112px;opacity:0">PLANO</div>
      <div id="av-gratis" class="abs wm" style="left:120px;top:458px;font-size:150px;color:{LARANJA};opacity:0">GRÁTIS</div>
      <div id="av-beta" class="abs" style="left:640px;top:330px;width:230px;height:104px;background:{TINTA};color:{PAPEL};border-radius:14px;opacity:0">
        <div class="abs wm" style="left:0;top:22px;width:100%;text-align:center;font-size:64px">BETA</div></div>
      <div id="av-chip0" class="abs av-chip" style="left:120px;top:660px;width:250px">{tela}<span>Mac</span></div>
      <div id="av-chip1" class="abs av-chip" style="left:394px;top:660px;width:330px">{tela}<span>Windows</span></div>
      <div id="av-teste" class="abs mono" style="left:120px;top:792px;font-size:30px;opacity:0">em teste · liberando aos poucos</div>
    </div>
    <div id="av-card" class="abs" data-layout-allow-overlap data-layout-allow-occlusion style="left:120px;top:590px;width:768px;height:480px;border-radius:28px;background:{TINTA};color:{PAPEL};opacity:0">
      <div id="av-cin" class="abs" data-layout-allow-overlap data-layout-allow-occlusion style="left:0;top:0;width:768px;height:480px">
        <div class="abs mono" style="left:40px;top:34px;font-size:30px;letter-spacing:.12em">UMA REGRA</div>
        <div class="abs" style="left:40px;top:96px;width:470px;font-weight:800;font-size:40px;line-height:1.12">Acesso total ao computador</div>
        <div id="av-tog" class="abs" style="left:560px;top:100px;width:150px;height:80px;border-radius:40px;border:4px solid {PAPEL};background:{TINTA}">
          <div id="av-knob" class="abs" style="left:8px;top:8px;width:56px;height:56px;border-radius:50%;background:{PAPEL}"></div></div>
        <div id="av-nao" class="abs wm" style="left:36px;top:196px;font-size:136px;color:{LARANJA};opacity:0">NÃO</div>
        <div id="av-cad" class="abs" style="left:420px;top:214px;opacity:0;transform:scale(1.5);transform-origin:0 0">{cad}</div>
        <div id="av-outra" class="abs" style="left:40px;top:370px;font-weight:900;font-size:44px;opacity:0">pra app de outra pessoa</div>
      </div>
    </div>
    <div id="av-wipe" class="abs" style="left:0;top:0;width:1080px;height:1920px;background:{LARANJA}"></div>"""
    css = f"""
    #root .av-chip {{ height:96px; border:4px solid {TINTA}; border-radius:48px; background:{CLARO}; display:flex; align-items:center;
      gap:16px; padding-left:30px; font-weight:900; font-size:44px; opacity:0; }}
    """
    js = [
        f'      tl.to("#av-wipe", {{ x: 1080, duration: 0.36, ease: "power3.out" }}, 0);',
        f'      tl.fromTo("#av-rot", {{ opacity: 0, y: 10 }}, {{ opacity: 0.8, y: 0, duration: 0.25 }}, {f3(t_func)});',
        f'      tl.fromTo("#av-plano", {{ opacity: 0, x: -40 }}, {{ opacity: 1, x: 0, duration: 0.3, ease: "expo.out" }}, {f3(t_plano - 0.05)});',
        # GRÁTIS carimba e a tela treme
        f'      tl.fromTo("#av-gratis", {{ opacity: 0, scale: 2.3, rotation: -6, transformOrigin: "30% 50%" }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.3, ease: "power4.in" }}, {f3(t_gratis - 0.12)});',
        f'      tl.to("#av-stage", {{ keyframes: [ {{ x: 10, y: -6, duration: 0.04 }}, {{ x: -8, y: 5, duration: 0.04 }}, {{ x: 5, y: -3, duration: 0.04 }}, {{ x: 0, y: 0, duration: 0.05 }} ] }}, {f3(t_gratis + 0.18)});',
        f'      tl.fromTo("#av-chip0", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, {f3(t_mac - 0.05)});',
        f'      tl.fromTo("#av-chip1", {{ opacity: 0, scale: 0.4 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, {f3(t_win - 0.05)});',
        # BETA cola como adesivo
        f'      tl.fromTo("#av-beta", {{ opacity: 0, scale: 1.8, rotation: 14 }}, {{ opacity: 1, scale: 1, rotation: -7, duration: 0.28, ease: "power4.in" }}, {f3(t_teste - 0.1)});',
        f'      tl.fromTo("#av-teste", {{ opacity: 0, x: -20 }}, {{ opacity: 1, x: 0, duration: 0.3 }}, {f3(t_poucos)});',
        # a regra: cartão preto sobe por cima
        f'      tl.fromTo("#av-card", {{ opacity: 1, y: 1400 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: "expo.out" }}, {f3(t_regra - 0.3)});',
        f'      tl.fromTo("#av-nao", {{ opacity: 0, scale: 1.9, transformOrigin: "0% 50%" }}, {{ opacity: 1, scale: 1, duration: 0.24, ease: "power4.in" }}, {f3(t_nao - 0.12)});',
        f'      tl.fromTo("#av-cad", {{ opacity: 0, y: -30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "bounce.out" }}, {f3(t_nao + 0.1)});',
        f'      tl.to("#av-knob", {{ x: 50, duration: 0.25, ease: "power2.out" }}, {f3(t_acesso)});',
        f'      tl.to("#av-tog", {{ backgroundColor: "rgba(235,78,18,.55)", duration: 0.25 }}, {f3(t_acesso)});',
        f'      tl.to("#av-knob", {{ x: 0, duration: 0.16, ease: "back.out(3)" }}, {f3(t_acesso + 0.35)});',
        f'      tl.to("#av-tog", {{ backgroundColor: "{TINTA}", duration: 0.12 }}, {f3(t_acesso + 0.35)});',
        f'      tl.fromTo("#av-outra", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.25 }}, {f3(t_outra - 0.2)});',
        f'      tl.fromTo("#av-outra", {{ color: "{PAPEL}" }}, {{ color: "{LARANJA}", duration: 0.15 }}, {f3(t_pessoa)});',
    ]
    return corpo, css, "\n".join(js)


# ------------------------------------------------------------------ cena 5 · CTA
def cena_cta(G, a, numerais: dict):
    tc, tag = tt(a, "comenta", frac=0.02), tt(a, "app", frac=0.08)
    t5 = tt(a, "cinco", frac=0.7)
    t_id = tt(a, "ideias", frac=0.8)
    t_cop = tt(a, "copiar", frac=0.9)
    n_px = G.M.pixel_count("APP")
    px = G.M.pixel_svg("APP", cel=34, cor=TINTA, id_prefixo="ct-x", classe_px="ct-x")
    frase = "Comenta APP que eu te mando o passo a passo com cinco ideias pra copiar."
    spans, js_w, vistos = [], [], {}
    for k, tok in enumerate(frase.split()):
        limpo = tok.strip(".,")
        vistos[G.norm(limpo)] = vistos.get(G.norm(limpo), 0) + 1
        disp = numerais.get(limpo.lower(), limpo)
        cor = f"color:{PAPEL};" if limpo == "APP" else ""
        spans.append(f'<span id="ct-w{k}" style="opacity:.25;{cor}">{G.E(disp)}</span>')
        try:
            tw = a.t(limpo, vistos[G.norm(limpo)])
        except KeyError:
            tw = tc + 0.2 * k
        js_w.append(f'      tl.fromTo("#ct-w{k}", {{ opacity: 0.25 }}, {{ opacity: 1, duration: 0.12 }}, {f3(tw)});')
    tipo, js_tipo, _ = G.digitar("ct-c", "APP", tag + 0.5, 0.09)
    paginas = ""
    for k in range(5):
        paginas += (f'<div id="ct-pg{k}" class="abs ct-pg" style="left:444px;top:900px;z-index:{5 - abs(k - 2)}">'
                    f'<div class="abs" style="left:0;top:0;width:100%;height:46px;background:{LARANJA};border-bottom:3px solid {TINTA}"></div>'
                    f'<div class="abs wm" style="left:14px;top:54px;font-size:56px">{k + 1}</div>'
                    f'<div class="abs" style="left:14px;top:124px;width:90px;height:8px;background:rgba(20,20,20,.3)"></div>'
                    f'<div class="abs" style="left:14px;top:140px;width:70px;height:8px;background:rgba(20,20,20,.3)"></div></div>')
    corpo = f"""
    <div id="ct-card" class="abs" style="left:120px;top:590px;width:768px;height:480px;border-radius:28px;background:{TINTA}"></div>
    <div id="ct-flood" class="abs" style="left:0;top:0;width:1080px;height:1920px;background:{LARANJA};{G.M.grade_css('rgba(20,20,20,.07)')}clip-path:circle(0% at 504px 830px)"></div>
    <div id="ct-rot" class="abs mono" style="left:120px;top:300px;font-size:30px;letter-spacing:.14em;opacity:0">COMENTA A PALAVRA</div>
    <div id="ct-px" class="abs" style="left:120px;top:300px">{px}</div>
    <div id="ct-frase" class="abs" style="opacity:0;left:120px;top:668px;width:768px;font-weight:900;font-size:58px;line-height:1.06;letter-spacing:-.01em">{' '.join(spans)}</div>
    {paginas}
    <div id="ct-box" class="abs" style="left:120px;top:1110px;width:768px;height:112px;border-radius:56px;border:4px solid {TINTA};background:{PAPEL};opacity:0">
      <div class="abs mono" style="left:40px;top:30px;font-size:40px;font-weight:700;white-space:nowrap">{tipo}<span style="display:inline-block;width:20px;height:38px;background:{LARANJA};vertical-align:-6px;margin-left:3px"></span></div>
      <div class="abs" style="right:16px;top:14px;width:76px;height:76px;border-radius:50%;background:{TINTA}"></div>
      <svg class="abs" style="right:36px;top:34px" width="36" height="36" viewBox="0 0 12 12" shape-rendering="crispEdges" fill="{PAPEL}"><rect x="5" y="1" width="2" height="10"/><rect x="3" y="3" width="2" height="2"/><rect x="7" y="3" width="2" height="2"/><rect x="1" y="5" width="2" height="2"/><rect x="9" y="5" width="2" height="2"/></svg>
    </div>"""
    css = f"""
    #root {{ background:{PAPEL}; }}
    #root .ct-pg {{ width:120px; height:160px; border:3px solid {TINTA}; border-radius:10px; background:{PAPEL}; overflow:hidden; opacity:0; }}
    """
    leque = [(-250, -14), (-125, -7), (0, 0), (125, 7), (250, 14)]
    js = [
        # o cartão preto da regra vira a tela inteira; o laranja abre em círculo de dentro dele
        f'      tl.fromTo("#ct-card", {{ x: 0, y: 0, scaleX: 1, scaleY: 1, borderRadius: 28, transformOrigin: "0% 0%" }}, {{ x: -120, y: -590, scaleX: {1080 / 768:.4f}, scaleY: 4, borderRadius: 0, duration: 0.32, ease: "power3.inOut" }}, 0);',
        f'      tl.to("#ct-flood", {{ clipPath: "circle(130% at 504px 830px)", duration: 0.6, ease: "power3.in" }}, {f3(min(0.14, tc))});',
        f'      tl.fromTo("#ct-rot", {{ opacity: 0, y: 12 }}, {{ opacity: 1, y: 0, duration: 0.3 }}, {f3(tc + 0.4)});',
        f'      tl.fromTo(".ct-x", {{ opacity: 0, scale: 0, rotation: 90, transformOrigin: "50% 50%" }}, {{ opacity: 1, scale: 1, rotation: 0, duration: 0.24, ease: "back.out(3)", stagger: {{ each: {0.55 / n_px:.4f}, from: "center" }} }}, {f3(max(tag - 0.1, 0.55))});',
        f'      tl.to("#ct-frase", {{ opacity: 1, duration: 0.2 }}, {f3(min(0.45, tc + 0.3))});',
        *js_w,
    ]
    for k, (dx, rot) in enumerate(leque):
        js.append(f'      tl.fromTo("#ct-pg{k}", {{ opacity: 0, x: 0, y: 60, rotation: 0 }}, {{ opacity: 1, x: {dx}, y: {abs(dx) // 12}, rotation: {rot}, duration: 0.42, ease: "back.out(1.8)" }}, {f3(t5 + 0.05 * k)});')
    for k, (dx, rot) in enumerate(leque):
        js.append(f'      tl.to("#ct-pg{k}", {{ y: {abs(dx) // 12 - 18}, duration: 0.16, yoyo: true, repeat: 1 }}, {f3(max(t_id + 0.1, t5 + 0.5) + 0.05 * k)});')
    js += [
        f'      tl.fromTo("#ct-box", {{ opacity: 0, y: 30 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "back.out(2)" }}, {f3(tag + 0.3)});',
        js_tipo,
        f'      tl.fromTo("#ct-box", {{ scale: 1 }}, {{ scale: 1.04, duration: 0.12, yoyo: true, repeat: 1 }}, {f3(t_cop)});',
    ]
    return corpo, css, "\n".join(js)


def construtores(G, cfg):
    numerais = cfg.get("numerais", {})
    return {
        "hook": lambda a: cena_hook(G, a),
        "pedido": lambda a: cena_pedido(G, a),
        "revelacao": lambda a: cena_revelacao(G, a),
        "aviso": lambda a: cena_aviso(G, a),
        "cta": lambda a: cena_cta(G, a, numerais),
    }
