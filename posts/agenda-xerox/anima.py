"""Agenda xerox (templo do som v2) em loop de 40 s, 1080x1920, 30 fps, sem som.

Movimento mínimo (skill motion-design: calma, curvas em seno, regra do terço):
- principal: o olho olha devagar para os lados e pisca 3 vezes;
- secundário: palmeiras balançam ~1°, cada uma num tempo; raios oscilam alguns graus;
- ambiente: o mar corre devagar (2 comprimentos de onda em 40 s, fecha o loop);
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
    k = [(0, 0), (4.0, 0), (4.8, -15), (10.5, -15), (11.4, 0), (16.0, 0), (16.9, 14), (25.5, 14), (26.5, 0), (31.0, 0), (31.6, -6), (35.0, -6), (35.8, 0), (40.0, 0)]
    for (ta, va), (tb, vb) in zip(k, k[1:]):
        if ta <= t <= tb:
            return va + (vb - va) * suave((t - ta) / (tb - ta)) if tb > ta else vb
    return 0.0


def piscada(t):
    """0 aberto … 1 fechado; fecha rápido (0,12 s), segura, abre devagar (0,24 s)"""
    p = 0.0
    for tb in (7.2, 20.6, 33.4):
        d = t - tb
        if 0 <= d < 0.12:
            p = max(p, (d / 0.12) ** 2)
        elif 0.12 <= d < 0.18:
            p = 1.0
        elif 0.18 <= d < 0.42:
            p = max(p, 1 - suave((d - 0.18) / 0.24))
    return p


def gira(pm, al, ang, centro):
    M = cv2.getRotationMatrix2D(centro, ang, 1.0)
    return (cv2.warpAffine(pm, M, (w1, h1), flags=cv2.INTER_LINEAR),
            cv2.warpAffine(al, M, (w1, h1), flags=cv2.INTER_LINEAR))


def mar(t):
    m = np.zeros((h1, w1), np.uint8)
    desl = 280 * 2 * t / DUR
    xs = np.arange(-20, w1 + 20, 6, dtype=np.float32)
    for y0 in range(800, 966, 15):
        ys = y0 + 5.5 * np.sin(2 * np.pi * (xs + desl) / 280)
        cv2.polylines(m, [np.stack([xs, ys], 1).astype(np.int32)], False, 255, 7)
    f = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 0.8)
    return (f + 0.07 * NM1 + 0.03 * NF1) > 0.5


def quadro(t):
    img = fundo.copy()
    img[mar(t)] = TINTA
    img = sobre(img, *gira(*RAIOS, 3.5 * np.sin(2 * np.pi * t / DUR), (cx, cy)))
    be = (T.BASE_PALMEIRA[0] / S, T.BASE_PALMEIRA[1] / S)
    bd = ((W - T.BASE_PALMEIRA[0]) / S, T.BASE_PALMEIRA[1] / S)
    img = sobre(img, *gira(*PALM_E, 1.1 * np.sin(2 * np.pi * t / 10), be))
    img = sobre(img, *gira(*PALM_D, 1.1 * np.sin(2 * np.pi * t / 10 + 1.9), bd))
    img = sobre(img, *FALANTE)
    dx = olhar(t)
    M = np.float32([[1, 0, dx], [0, 1, 0]])
    ip = cv2.warpAffine(IRIS[0], M, (w1, h1), flags=cv2.INTER_LINEAR)
    ia = cv2.warpAffine(IRIS[1], M, (w1, h1), flags=cv2.INTER_LINEAR)
    img = sobre(img, ip * AMENDOA[..., None], ia * AMENDOA)
    p = piscada(t)
    if p > 0.001:
        lid = np.interp(xx1[0], XO, CIMA + p * (BAIXO - CIMA + 4), left=0, right=0)
        cob = (yy1 < lid[None, :]).astype(np.float32) * AMENDOA
        img = sobre(img, FECHADO[0] * cob[..., None], FECHADO[1] * cob)
        borda = np.zeros((h1, w1), np.uint8)
        pts = np.stack([XO, CIMA + p * (BAIXO - CIMA + 4)], 1).astype(np.int32)
        cv2.polylines(borda, [pts[8:-8]], False, 255, 6)
        img[(borda > 0) & (AMENDOA > 0.3)] = TINTA
    img = sobre(img, *FRENTE)
    return np.clip(img, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    saida = sys.argv[1] if len(sys.argv) > 1 and not sys.argv[1].startswith("--") else "agenda-xerox-loop.mp4"
    n = int(sys.argv[sys.argv.index("--quadros") + 1]) if "--quadros" in sys.argv else int(FPS * DUR)
    if "--provas" in sys.argv:  # quadros soltos para conferir
        for tt in (0, 4.6, 7.32, 12, 18, 25, 33.5):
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
