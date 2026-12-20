"""Prof. Anacrônico: rig SVG do professor da série Humanas Sem Sono.

professor(p, pose) devolve um <svg> (viewBox 0 0 600 900, recortado na cintura)
com ids prefixados por `p`, para usar mais de um por composição sem colisão.
Funções *_js devolvem tweens GSAP deterministas (sem Math.random).

Peças animáveis (ids):
  {p}-corpo  corpo inteiro (respiração, entrada)
  {p}-cab    cabeça (inclinação; pivô no pescoço 300 540)
  {p}-olhoE / {p}-olhoD   pupilas (piscar = scaleY)
  {p}-esp    olhos em espiral (modo "eureka")
  {p}-sobE / {p}-sobD     sobrancelhas
  {p}-b0 / {p}-b1 / {p}-b2  boca fechada / meio aberta / bem aberta
  {p}-bracoD  braço que aponta (pivô no ombro 450 650)
  {p}-bracoE  braço do giz (pivô no ombro 150 650)
  {p}-moeda   medalhão do tempo (pêndulo; pivô 300 610)
"""
import random

INK = "#1B1512"
PELE, PELE2 = "#F5C9A0", "#E3A47C"
CABELO, CABELO2 = "#F6F2E8", "#CFC8B8"
PALETO, PALETO2 = "#6B4423", "#4E3018"
AMARELO = "#FFD400"

def _tufo(lado):
    # tufo lateral de cabelo "explodido"; lado=1 esquerda, -1 espelhado
    d = ("M 205 300 C 160 230 80 240 96 300 C 40 300 38 372 96 382 C 40 410 70 478 132 456 "
         "C 110 500 170 520 196 470 C 200 430 190 360 205 300 Z")
    t = "" if lado == 1 else ' transform="translate(600 0) scale(-1 1)"'
    return f'<path d="{d}" fill="{CABELO}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"{t}/>'

def professor(p, pose="aponta", w=600):
    h = w * 1.5
    braco_d = {
        # pivô do ombro em 450 650
        "aponta": f'''<g id="{p}-bracoD">
          <path d="M 430 640 C 470 600 520 520 545 470 L 600 492 C 575 560 520 650 470 700 Z" fill="{PALETO}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
          <circle cx="572" cy="468" r="34" fill="{PELE}" stroke="{INK}" stroke-width="6"/>
          <rect x="560" y="370" width="22" height="80" rx="11" fill="{PELE}" stroke="{INK}" stroke-width="6"/>
        </g>''',
        "pausa": f'''<g id="{p}-bracoD">
          <path d="M 430 640 C 480 610 520 560 540 520 L 596 540 C 575 600 520 670 470 700 Z" fill="{PALETO}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
          <path d="M 528 520 C 520 470 530 420 548 420 C 552 400 572 398 578 418 C 584 400 604 402 606 424 C 616 412 634 420 630 444 C 640 470 630 520 600 540 Z" fill="{PELE}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
        </g>''',
    }[pose if pose in ("aponta", "pausa") else "aponta"]
    return f'''<svg viewBox="0 0 600 900" width="{w}" height="{h:.0f}" style="overflow:visible">
  <g id="{p}-corpo">
    <!-- tronco -->
    <path d="M 110 900 C 112 730 170 620 300 600 C 430 620 488 730 490 900 Z" fill="{PALETO}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
    <path d="M 252 606 L 300 760 L 348 606 Z" fill="#FBF7EE" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
    <path d="M 238 610 L 300 800 L 214 700 Z M 362 610 L 300 800 L 386 700 Z" fill="{PALETO2}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
    <path d="M 150 760 L 160 860 M 450 760 L 440 860" stroke="{PALETO2}" stroke-width="5" stroke-dasharray="4 10"/>
    <!-- gravata-borboleta -->
    <path d="M 300 622 L 250 596 L 254 654 Z M 300 622 L 350 596 L 346 654 Z" fill="{AMARELO}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
    <circle cx="300" cy="624" r="13" fill="{AMARELO}" stroke="{INK}" stroke-width="5"/>
    <!-- medalhão do tempo -->
    <g id="{p}-moeda">
      <path d="M 300 636 L 300 690" stroke="#B8860B" stroke-width="5" stroke-dasharray="6 5"/>
      <image href="assets/img/moeda.png" x="262" y="684" width="76" height="76"/>
    </g>
    <!-- braço do giz -->
    <g id="{p}-bracoE">
      <path d="M 176 646 C 128 700 118 772 150 828 L 210 806 C 192 768 196 716 222 684 Z" fill="{PALETO2}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
      <rect x="196" y="790" width="66" height="18" rx="7" fill="#fff" stroke="{INK}" stroke-width="4" transform="rotate(-30 196 800)"/>
      <circle cx="186" cy="824" r="32" fill="{PELE}" stroke="{INK}" stroke-width="6"/>
    </g>
    {braco_d}
    <!-- pescoço -->
    <rect x="262" y="540" width="76" height="70" fill="{PELE2}" stroke="{INK}" stroke-width="6"/>
    <!-- cabeça -->
    <g transform="translate(0 30)"><g id="{p}-cab">
      {_tufo(1)}{_tufo(-1)}
      <circle cx="176" cy="398" r="28" fill="{PELE}" stroke="{INK}" stroke-width="6"/>
      <circle cx="424" cy="398" r="28" fill="{PELE}" stroke="{INK}" stroke-width="6"/>
      <ellipse cx="300" cy="380" rx="128" ry="150" fill="{PELE}" stroke="{INK}" stroke-width="6"/>
      <path d="M 196 300 C 230 230 370 230 404 300" fill="none" stroke="{PELE2}" stroke-width="10" stroke-linecap="round" opacity=".6"/>
      <!-- topete em mola -->
      <path d="M 300 236 C 270 170 330 140 344 182 C 356 218 300 222 312 186 C 320 160 372 150 380 196" fill="none" stroke="{INK}" stroke-width="20" stroke-linecap="round"/>
      <path d="M 300 236 C 270 170 330 140 344 182 C 356 218 300 222 312 186 C 320 160 372 150 380 196" fill="none" stroke="{CABELO}" stroke-width="10" stroke-linecap="round"/>
      <!-- sobrancelhas -->
      <path id="{p}-sobE" d="M 196 306 C 214 278 262 274 288 300 C 262 296 228 300 200 318 Z" fill="{CABELO}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
      <path id="{p}-sobD" d="M 404 306 C 386 278 338 274 312 300 C 338 296 372 300 400 318 Z" fill="{CABELO}" stroke="{INK}" stroke-width="5" stroke-linejoin="round"/>
      <!-- óculos -->
      <circle cx="246" cy="368" r="50" fill="#EAF5FF" stroke="{INK}" stroke-width="10"/>
      <circle cx="354" cy="368" r="50" fill="#EAF5FF" stroke="{INK}" stroke-width="10"/>
      <path d="M 294 362 C 298 352 302 352 306 362" fill="none" stroke="{INK}" stroke-width="8"/>
      <path d="M 214 342 L 228 334 M 322 342 L 336 334" stroke="#fff" stroke-width="7" stroke-linecap="round"/>
      <g id="{p}-olhos">
        <g id="{p}-olhoE"><circle cx="252" cy="374" r="16" fill="{INK}"/><circle cx="257" cy="368" r="5" fill="#fff"/></g>
        <g id="{p}-olhoD"><circle cx="348" cy="374" r="16" fill="{INK}"/><circle cx="353" cy="368" r="5" fill="#fff"/></g>
      </g>
      <g id="{p}-esp" opacity="0">
        <path d="M 246 368 m -4 0 a 4 4 0 1 1 8 0 a 9 9 0 1 1 -18 0 a 14 14 0 1 1 28 0 a 20 20 0 1 1 -40 0 a 26 26 0 1 1 52 0" fill="none" stroke="{INK}" stroke-width="5"/>
        <path d="M 354 368 m -4 0 a 4 4 0 1 1 8 0 a 9 9 0 1 1 -18 0 a 14 14 0 1 1 28 0 a 20 20 0 1 1 -40 0 a 26 26 0 1 1 52 0" fill="none" stroke="{INK}" stroke-width="5"/>
      </g>
      <!-- nariz -->
      <ellipse cx="300" cy="430" rx="28" ry="24" fill="{PELE2}" stroke="{INK}" stroke-width="6"/>
      <!-- bocas (uma visível por vez) -->
      <g id="{p}-b0"><path d="M 262 488 C 280 506 320 506 338 488" fill="none" stroke="{INK}" stroke-width="7" stroke-linecap="round"/></g>
      <g id="{p}-b1" opacity="0"><path d="M 262 482 C 270 520 330 520 338 482 Z" fill="#7A1F1F" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><path d="M 282 506 C 292 498 308 498 318 506" fill="#E86A6A"/></g>
      <g id="{p}-b2" opacity="0"><path d="M 252 478 C 258 548 342 548 348 478 Z" fill="#7A1F1F" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><path d="M 272 520 C 288 506 312 506 328 520 C 318 534 282 534 272 520 Z" fill="#E86A6A"/><rect x="270" y="478" width="60" height="12" fill="#fff"/></g>
      <!-- bigodão -->
      <path d="M 300 452 C 270 440 228 446 210 478 C 200 496 176 492 178 474 C 186 510 250 500 300 470 C 350 500 414 510 422 474 C 424 492 400 496 390 478 C 372 446 330 440 300 452 Z" fill="{CABELO}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/>
    </g></g>
  </g>
</svg>'''


def fala_js(p, t0, t1, seed=7):
    """Boca abrindo e fechando entre t0 e t1 (s, tempo local da cena)."""
    r = random.Random(seed); t = t0; out = []
    seq = []
    while t < t1:
        estado = r.choice((1, 2, 1, 0, 2, 1))
        seq.append((round(t, 3), estado)); t += r.uniform(0.09, 0.16)
    seq.append((round(t1, 3), 0))
    for tt, e in seq:
        for k in range(3):
            out.append(f'tl.set("#{p}-b{k}",{{opacity:{1 if k == e else 0}}},{tt});')
    return "\n      ".join(out)

def pisca_js(p, tempos):
    return "\n      ".join(
        f'tl.to("#{p}-olhoE, #{p}-olhoD",{{scaleY:0.1,transformOrigin:"50% 50%",duration:0.06,ease:"power1.in"}},{t});'
        f'tl.to("#{p}-olhoE, #{p}-olhoD",{{scaleY:1,duration:0.09,ease:"power1.out"}},{round(t + 0.08, 3)});'
        for t in tempos)

def respira_js(p, dur):
    n = max(1, int(dur / 1.6))
    return (f'tl.to("#{p}-corpo",{{y:-6,duration:0.8,ease:"sine.inOut",yoyo:true,repeat:{n * 2 - 1}}},0);'
            f'tl.fromTo("#{p}-moeda",{{rotation:-6,svgOrigin:"300 636"}},{{rotation:6,svgOrigin:"300 636",duration:0.9,ease:"sine.inOut",yoyo:true,repeat:{max(1, int(dur / 0.9)) - 1}}},0);')

def eureka_js(p, t):
    """Olhos em espiral, sobrancelhas sobem, braço dá um tranco."""
    return (f'tl.to("#{p}-olhos",{{opacity:0,duration:0.05}},{t});'
            f'tl.to("#{p}-esp",{{opacity:1,duration:0.05}},{t});'
            f'tl.fromTo("#{p}-esp",{{rotation:0,svgOrigin:"300 368"}},{{rotation:20,svgOrigin:"300 368",duration:0.25,ease:"sine.inOut",yoyo:true,repeat:5}},{t});'
            f'tl.to("#{p}-sobE",{{y:-22,rotation:-8,svgOrigin:"240 300",duration:0.15,ease:"back.out(3)"}},{t});'
            f'tl.to("#{p}-sobD",{{y:-22,rotation:8,svgOrigin:"360 300",duration:0.15,ease:"back.out(3)"}},{t});'
            f'tl.fromTo("#{p}-bracoD",{{rotation:0,svgOrigin:"450 650"}},{{rotation:-14,svgOrigin:"450 650",duration:0.12,ease:"power2.out",yoyo:true,repeat:3}},{t});')

def entra_js(p, t):
    """Antecipação, estica, assenta: o professor salta de baixo para cima."""
    return (f'tl.fromTo("#{p}-wrap",{{y:700}},{{y:0,duration:0.42,ease:"back.out(1.6)"}},{t});'
            f'tl.fromTo("#{p}-wrap",{{scaleX:0.86,scaleY:1.18,transformOrigin:"50% 100%"}},{{scaleX:1,scaleY:1,duration:0.5,ease:"elastic.out(1,0.45)"}},{round(t + 0.3, 3)});'
            f'tl.fromTo("#{p}-cab",{{rotation:-10,svgOrigin:"300 540"}},{{rotation:0,svgOrigin:"300 540",duration:0.7,ease:"elastic.out(1,0.4)"}},{round(t + 0.35, 3)});')
