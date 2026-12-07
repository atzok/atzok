"""Agenda xerox (templo do som v2) em loop de 40 s, 1080x1920, 30 fps, sem som.

Movimento mínimo (skill motion-design: calma, curvas em seno, regra do terço):
- principal: o olho dá olhadas rápidas (0,35 s) para os lados e pisca 5 vezes;
- secundário: palmeiras vergam (base firme, topo solto, folhas tremendo) em 5 s; raios oscilam em 10 s e respiram;
  o falante pulsa de leve a 120 BPM (80 batidas em 40 s);
- ambiente: o mar corre (4 comprimentos de onda em 40 s) e as ondas sobem e descem;
- parado: logo, título, lista, pedestal.
Uso: python3 anima.py [saida.mp4] [--quadros N]
"""
import subprocess
import sys
import numpy as np
import cv2
from PIL import Image
import xerox as X
import templo as T

S, W, H = X.S, X.W, X.H
w1, h1 = 1080, 1920
FPS, DUR = 30, 40.0
MAGENTA = (255, 0, 255)

base = X.Tela(sementes=(41, 42, 43))

# mesmo entortamento da imagem aprovada (semente 90)
rg = np.random.default_rng(90)
def _campo(esc, n):
    c = rg.random((int(H / esc) + 3, int(W / esc) + 3)).astype(np.float32) - 0.5
    return cv2.resize(c, (W, H), interpolation=cv2.INTER_CUBIC) * n
_dx = _campo(160, 16.0) + _campo(22, 4.8)
_dy = _campo(160, 16.0) + _campo(22, 4.8)
MX, MY = (base.xx + _dx).astype(np.float32), (base.yy + _dy).astype(np.float32)


def entorta(a):
    return cv2.remap(a, MX, MY, cv2.INTER_NEAREST, borderMode=cv2.BORDER_CONSTANT, borderValue=0)


def camada(desenho, torto=True):
    """desenha o grupo duas vezes (fundo papel e magenta): onde dá igual, é tinta -> alfa"""
    a, b = X.Tela(base=base), X.Tela(base=base, fundo=MAGENTA)
    a.titulo_aspero = b.titulo_aspero = True
    desenho(a); desenho(b)
    alfa = (np.abs(a.img - b.img).sum(2) < 1).astype(np.float32)
    rgb = a.img
    if torto:
        rgb, alfa = entorta(rgb), entorta(alfa)
    # reduz para 1x com alfa pré-multiplicado
    pm = cv2.resize(rgb * alfa[..., None], (w1, h1), interpolation=cv2.INTER_AREA)
    al = cv2.resize(alfa, (w1, h1), interpolation=cv2.INTER_AREA)
    return pm, al


def sobre(fundo, pm, al):
    return fundo * (1 - al[..., None]) + pm


print("camadas…", flush=True)
# fundo: papel + monte pontilhado
t0 = X.Tela(base=base); T.monte(t0)
fundo = cv2.resize(entorta(t0.img - np.array(X.PAPEL, np.float32)) + np.array(X.PAPEL, np.float32), (w1, h1), interpolation=cv2.INTER_AREA)
RAIOS = camada(T.raios)
PALM_E = camada(lambda t: T.palmeira(t, False))
PALM_D = camada(lambda t: T.palmeira(t, True))
FALANTE = camada(T.falante)
IRIS = camada(T.iris)
FECHADO = camada(lambda t: T.cone(t, so_amendoa=True))
ped = camada(T.pedestal)
def _texto(t):
    t.logo(470, 50); t.agenda(cor_up=X.LIMA, cor_aberta=X.SALMAO)
txt = camada(_texto, torto=False)
FRENTE = (txt[0] + ped[0] * (1 - txt[1][..., None]), 1 - (1 - txt[1]) * (1 - ped[1]))
# amêndoa do olho (entortada igual ao falante), em 1x
ta = X.Tela(base=base)
AMENDOA = cv2.resize(entorta(T.amendoa(ta).astype(np.float32) / 255), (w1, h1), interpolation=cv2.INTER_AREA)
del t0, ta

# geometria em 1x
cx, cy = T.C[0] / S, T.C[1] / S
xs_olho = np.linspace(-1, 1, 200)
CIMA = cy - 59 * (1 - xs_olho ** 2) ** 0.85
BAIXO = cy + 45 * (1 - xs_olho ** 2) ** 0.9
XO = cx + 99 * xs_olho
yy1, xx1 = np.mgrid[0:h1, 0:w1].astype(np.float32)
NM1 = cv2.resize(base.NM, (w1, h1), interpolation=cv2.INTER_AREA)
NF1 = cv2.resize(base.NF, (w1, h1), interpolation=cv2.INTER_AREA)
TINTA = np.array(X.TINTA, np.float32)


def suave(x):
    x = np.clip(x, 0, 1)
    return x * x * (3 - 2 * x)


def olhar(t):
    """deslocamento da íris em px (1x): centro, esquerda, centro, direita, centro"""
    k = [(0, 0), (2.6, 0), (2.95, -15), (6.0, -15), (6.35, 3), (6.7, 0), (9.8, 0), (10.15, 14), (14.6, 14), (14.95, -8), (17.5, -8), (17.85, 0),
         (22.4, 0), (22.75, -15), (25.6, -15), (25.95, 10), (29.8, 10), (30.15, 0), (33.2, 0), (33.5, 6), (36.2, 6), (36.55, 0), (40.0, 0)]
    for (ta, va), (tb, vb) in zip(k, k[1:]):
        if ta <= t <= tb:
            return va + (vb - va) * suave((t - ta) / (tb - ta)) if tb > ta else vb
    return 0.0


def piscada(t):
    """0 aberto … 1 fechado; fecha rápido (0,12 s), segura, abre devagar (0,24 s)"""
    p = 0.0
    for tb in (4.6, 12.1, 20.3, 27.7, 35.0):
        d = t - tb
        if 0 <= d < 0.08:
            p = max(p, (d / 0.08) ** 2)
        elif 0.08 <= d < 0.12:
            p = 1.0
        elif 0.12 <= d < 0.3:
            p = max(p, 1 - suave((d - 0.12) / 0.18))
    return p


def gira(pm, al, ang, centro):
    M = cv2.getRotationMatrix2D(centro, ang, 1.0)
    return (cv2.warpAffine(pm, M, (w1, h1), flags=cv2.INTER_LINEAR),
            cv2.warpAffine(al, M, (w1, h1), flags=cv2.INTER_LINEAR))


def escala(pm, al, s):
    M = cv2.getRotationMatrix2D((cx, cy), 0, s)
    return (cv2.warpAffine(pm, M, (w1, h1), flags=cv2.INTER_LINEAR),
            cv2.warpAffine(al, M, (w1, h1), flags=cv2.INTER_LINEAR))


def verga(pm, al, t, base, fase, espelho):
    """a palmeira curva: base firme, topo vai mais longe; folhas tremem um pouco"""
    bx, by = base
    alt = by - 430
    h = np.clip((by - yy1) / alt, 0, 1.25)
    a = 15 * np.sin(2 * np.pi * t / 5 + fase) + 4 * np.sin(2 * np.pi * t / 2.5 + fase * 1.7)
    copa = np.clip((560 - yy1) / 130, 0, 1)
    treme = 2.6 * np.sin(2 * np.pi * t / 1.25 + xx1 / 55 + fase) * copa
    dx = a * h ** 1.7 + treme
    dy = -np.abs(a) * 0.06 * h ** 2
    mx, my = (xx1 - dx).astype(np.float32), (yy1 - dy).astype(np.float32)
    return (cv2.remap(pm, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0),
            cv2.remap(al, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0))


def pulso(t):
    """grave a 120 BPM: 80 batidas exatas em 40 s"""
    f = (t * 2.0) % 1.0
    return 1 + 0.013 * np.exp(-f * 7)


def mar(t):
    m = np.zeros((h1, w1), np.uint8)
    desl = 280 * 4 * t / DUR
    xs = np.arange(-20, w1 + 20, 6, dtype=np.float32)
    for linha, y0 in enumerate(range(800, 966, 15)):
        amp = 5.5 * (1 + 0.3 * np.sin(2 * np.pi * t / 5 + linha * 0.55))
        ys = y0 + amp * np.sin(2 * np.pi * (xs + desl) / 280 + linha * 0.35)
        cv2.polylines(m, [np.stack([xs, ys], 1).astype(np.int32)], False, 255, 7)
    f = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 0.8)
    return (f + 0.07 * NM1 + 0.03 * NF1) > 0.5


def quadro(t):
    img = fundo.copy()
    img[mar(t)] = TINTA
    ang = 3.0 * np.sin(2 * np.pi * t / 10)
    M = cv2.getRotationMatrix2D((cx, cy), ang, 1 + 0.022 * np.sin(2 * np.pi * t / 5))
    img = sobre(img, cv2.warpAffine(RAIOS[0], M, (w1, h1)), cv2.warpAffine(RAIOS[1], M, (w1, h1)))
    by = T.BASE_PALMEIRA[1] / S
    img = sobre(img, *verga(*PALM_E, t, (T.BASE_PALMEIRA[0] / S, by), 0.0, False))
    img = sobre(img, *verga(*PALM_D, t, ((W - T.BASE_PALMEIRA[0]) / S, by), 2.1, True))
    s = pulso(t)
    am = escala(AMENDOA, AMENDOA, s)[1] if s != 1 else AMENDOA
    img = sobre(img, *escala(*FALANTE, s))
    dx = olhar(t)
    M = cv2.getRotationMatrix2D((cx, cy), 0, s); M[0, 2] += dx * s
    ip = cv2.warpAffine(IRIS[0], M, (w1, h1), flags=cv2.INTER_LINEAR)
    ia = cv2.warpAffine(IRIS[1], M, (w1, h1), flags=cv2.INTER_LINEAR)
    img = sobre(img, ip * am[..., None], ia * am)
    p = piscada(t)
    if p > 0.001:
        xo = cx + (XO - cx) * s
        yl = cy + (CIMA + p * (BAIXO - CIMA + 4) - cy) * s
        lid = np.interp(xx1[0], xo, yl, left=0, right=0)
        cob = (yy1 < lid[None, :]).astype(np.float32) * am
        fp, fa = escala(*FECHADO, s)
        img = sobre(img, fp * cob[..., None], fa * cob)
        borda = np.zeros((h1, w1), np.uint8)
        pts = np.stack([xo, yl], 1).astype(np.int32)
        cv2.polylines(borda, [pts[8:-8]], False, 255, 6)
        img[(borda > 0) & (am > 0.3)] = TINTA
    img = sobre(img, *FRENTE)
    return np.clip(img, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    saida = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "agenda-xerox-loop.mp4"
    n = int(sys.argv[sys.argv.index("--quadros") + 1]) if "--quadros" in sys.argv else int(FPS * DUR)
    if "--provas" in sys.argv:  # quadros soltos para conferir
        for tt in (0, 1.25, 2.5, 3.75, 4.66, 6.2):
            Image.fromarray(quadro(tt)).save(f"prova-{tt:05.2f}.png")
        sys.exit()
    print("renderizando", n, "quadros", flush=True)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w1}x{h1}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", saida], stdin=subprocess.PIPE)
    for i in range(n):
        ff.stdin.write(quadro(i / FPS).tobytes())
        if i % 150 == 0:
            print(i, flush=True)
    ff.stdin.close(); ff.wait()
    print("ok", saida)
