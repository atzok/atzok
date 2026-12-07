"""Agenda Ätzøk dez/jan em estilo xerox/riso (refs do Caio, 2026-12-07).

Desenha a ilustração (templo do som na praia: falante-olho com raios, palmeiras,
pedestal em degraus, mar em linhas) em vetor, aplica a textura de impressão
(contorno áspero, cor chapada com pontinhos, sombra em pontilhado) e compõe com a
camada de texto renderizada de texto.html (texto.png, 2x).
Uso: python3 desenha.py  ->  agenda-xerox.png (1080x1920)
"""
import json
import numpy as np
import cv2
from PIL import Image

S = 2
W, H = 1080 * S, 1920 * S
PAPEL = np.array([251, 248, 240], np.float32)
TINTA = np.array([31, 26, 28], np.float32)
LIMA = (196, 236, 74)
SALMAO = (239, 110, 90)
ROSA = (236, 108, 162)
CEU = (150, 196, 236)
CREME = (244, 226, 186)


def ruido(escala, semente):
    r = np.random.default_rng(semente)
    n = r.random((int(H / escala) + 3, int(W / escala) + 3)).astype(np.float32)
    n = cv2.resize(n, (W, H), interpolation=cv2.INTER_CUBIC)
    amostra = n[::7, ::7]
    return (n - amostra.mean()) / amostra.std()  # média 0, desvio 1


NF = ruido(2.6, 1)    # grão fino (pontinhos)
NF2 = ruido(4.6, 2)   # grão fino 2 (pontinhos brancos mais gordos)
NM = ruido(14, 3)     # irregularidade de borda e manchas
NG = ruido(70, 4)     # variação larga
img = np.empty((H, W, 3), np.float32)
img[:] = PAPEL


def novo():
    return np.zeros((H, W), np.uint8)


def aspero(m, sig=3.0, amp=0.85):
    f = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), sig)
    return (f + amp * 0.12 * NM + 0.05 * NF) > 0.5


def pinta(m, cor, contorno=16, brancos=0.19, pretos=0.035, manchas=None):
    if contorno:
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * contorno + 1, 2 * contorno + 1))
        img[aspero(cv2.dilate(m, k))] = TINTA
    d = aspero(m)
    img[d] = np.array(cor, np.float32)
    if manchas is not None:  # manchas de uma segunda cor (pele salpicada das refs)
        cor2, q = manchas
        img[d & (NM + 0.6 * NF > q)] = np.array(cor2, np.float32)
    if brancos:
        img[d & (NF2 > np.quantile(NF2[::9, ::9], 1 - brancos))] = PAPEL
    if pretos:
        img[d & (NF < np.quantile(NF[::9, ::9], pretos))] = TINTA
    return d


def sombra(dentro, g, forca=1.0):
    """pontilhado: g 0..1 vira pontos pretos cada vez mais densos"""
    img[dentro & (g * forca + 0.22 * NF > 0.62)] = TINTA


yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)

# ——— mar em linhas onduladas, do horizonte até a base ———
mar = novo()
for k, y0 in enumerate(range(1612, 1962, 26)):
    xs = np.arange(-20, W + 40, 16)
    ys = y0 + 10 * np.sin(xs / 95)
    cv2.polylines(mar, [np.stack([xs, ys], 1).astype(np.int32)], False, 255, 10)
img[aspero(mar, 1.4, 0.4)] = TINTA

# ——— raios do sol-falante ———
C = (1080, 1110)
r_in, n_raios = 470, 46
rr = np.random.default_rng(11)
pts = []
for i in range(n_raios * 2):
    a = -np.pi / 2 + i * np.pi / n_raios + rr.normal(0, 0.015)
    r = (rr.uniform(590, 650) if i % 2 == 0 else r_in - 10)
    pts.append([C[0] + np.cos(a) * r, C[1] + np.sin(a) * r])
raios = novo()
cv2.fillPoly(raios, [np.array(pts, np.int32)], 255)
d = pinta(raios, TINTA, contorno=0, brancos=0, pretos=0)
u = np.clip((np.hypot(xx - C[0], yy - C[1]) - r_in) / 180, 0, 1)
img[d & (NF2 > 1.1 - 1.4 * u)] = PAPEL  # pontinhos brancos que crescem para as pontas


# ——— palmeiras ———
def palmeira(espelho):
    def X(x):
        return W - x if espelho else x
    base, topo = (300, 1990), (430, 900)
    n = 15
    for i in range(n):
        t0, t1 = i / n, (i + 1) / n
        def p(t):
            x = base[0] + (topo[0] - base[0]) * t + 60 * np.sin(np.pi * t)
            y = base[1] + (topo[1] - base[1]) * t
            return x, y
        (x0, y0), (x1, y1) = p(t0), p(t1)
        w0, w1 = 52 - 18 * t0, 52 - 18 * t1
        q = np.array([[X(x0 - w0), y0], [X(x0 + w0), y0], [X(x1 + w1), y1 + 4], [X(x1 - w1), y1 + 4]], np.int32)
        m = novo(); cv2.fillPoly(m, [q], 255)
        pinta(m, ROSA if i % 2 else CREME, contorno=7, brancos=0.12)
    ang = [-172, -146, -118, -84, -52, -24, 6]
    for j, a in enumerate(ang):
        L = 400 + 40 * np.cos(j)
        a = np.radians(a)
        cx, cy = topo
        cen, esq, dir_ = [], [], []
        for k in range(41):
            t = k / 40
            x = cx + np.cos(a) * L * t
            y = cy + np.sin(a) * L * t + 170 * t * t
            nx, ny = -np.sin(a), np.cos(a)
            w = 74 * np.sin(np.pi * min(t * 1.1, 1)) ** 0.75
            dente = 1.0 if k % 4 < 2 else 0.55  # folíolos serrilhados
            cen.append((x, y)); esq.append((x + nx * w * dente, y + ny * w * dente)); dir_.append((x - nx * w * dente, y - ny * w * dente))
        poli = np.array([(X(x), y) for x, y in esq + dir_[::-1]], np.int32)
        m = novo(); cv2.fillPoly(m, [poli], 255)
        pinta(m, LIMA, contorno=9, brancos=0.14, pretos=0.02)
        nerv = novo(); cv2.polylines(nerv, [np.array([(X(x), y) for x, y in cen[2:-4]], np.int32)], False, 255, 7)
        img[aspero(nerv, 1.2, 0.3)] = TINTA
    for dx, dy in [(-40, 40), (10, 62), (52, 30)]:
        m = novo(); cv2.circle(m, (int(X(topo[0] + dx)), topo[1] + dy), 30, 255, -1)
        pinta(m, SALMAO, contorno=7, brancos=0.1, pretos=0.08)


palmeira(False)
palmeira(True)

# ——— o falante-olho ———
cx, cy = C
m = novo(); cv2.circle(m, C, 470, 255, -1)
pinta(m, LIMA, contorno=16, brancos=0.15, pretos=0.03)
m = novo(); cv2.circle(m, C, 420, 255, -1)
pinta(m, PAPEL, contorno=10, brancos=0, pretos=0)
an = novo()
for r in range(398, 262, -24):
    cv2.circle(an, C, r, 255, 9)
img[aspero(an, 1.3, 0.35)] = TINTA
m = novo(); cv2.circle(m, C, 262, 255, -1)
cone = pinta(m, CREME, contorno=11, brancos=0.12, pretos=0.02, manchas=(SALMAO, 1.25))
sombra(cone, np.clip(((xx - cx) + (yy - cy)) / 520, 0, 1) ** 1.6, 1.0)
for k in range(8):
    a = k * np.pi / 4 + np.pi / 8
    m = novo(); cv2.circle(m, (int(cx + 446 * np.cos(a)), int(cy + 446 * np.sin(a))), 13, 255, -1)
    img[aspero(m, 1.5, 0.3)] = TINTA
# olho
t = np.linspace(-1, 1, 80)
cima = np.stack([cx + 190 * t, cy - 112 * (1 - t ** 2) ** 0.85], 1)
baixo = np.stack([cx + 190 * t[::-1], cy + 86 * (1 - t[::-1] ** 2) ** 0.9], 1)
olho = novo(); cv2.fillPoly(olho, [np.vstack([cima, baixo]).astype(np.int32)], 255)
dentro_olho = pinta(olho, PAPEL, contorno=12, brancos=0, pretos=0)
iris = novo(); cv2.circle(iris, (cx, cy - 8), 88, 255, -1); iris = cv2.bitwise_and(iris, olho)
pinta(iris, SALMAO, contorno=8, brancos=0.14, pretos=0.04)
pup = novo(); cv2.circle(pup, (cx, cy - 8), 42, 255, -1)
img[aspero(pup, 1.5, 0.3)] = TINTA
brilho = novo(); cv2.circle(brilho, (cx + 22, cy - 30), 14, 255, -1)
img[aspero(brilho, 1.2, 0.2)] = PAPEL
cil = novo()
for k in range(9):
    tk = -0.8 + k * 0.2
    x0, y0 = cx + 190 * tk, cy - 112 * (1 - tk ** 2) ** 0.85
    ang = np.arctan2(-1, tk * 1.4)
    cv2.line(cil, (int(x0), int(y0 - 8)), (int(x0 + 46 * np.cos(ang)), int(y0 - 8 + 46 * np.sin(ang))), 255, 10)
img[aspero(cil, 1.3, 0.3)] = TINTA

# ——— pedestal em degraus ———
degraus = [(380, 1780, 1780, 1975), (560, 1640, 1600, 1780), (740, 1532, 1420, 1640)]
for x0, y0, x1, y1 in degraus:
    m = novo(); cv2.rectangle(m, (x0, y0), (x1, y1), 255, -1)
    d = pinta(m, CEU, contorno=13, brancos=0.14, pretos=0.03)
    sombra(d, np.clip((yy - y0) / (y1 - y0), 0, 1) ** 2.2, 0.95)
m = novo(); cv2.rectangle(m, (970, 1830), (1190, 1975), 255, -1)
d = pinta(m, SALMAO, contorno=11, brancos=0.12, pretos=0.04)
sombra(d, np.clip((yy - 1830) / 150, 0, 1) ** 1.5, 0.9)
chao = novo(); cv2.line(chao, (150, 1985), (2010, 1985), 255, 16)
img[aspero(chao, 2, 0.5)] = TINTA

# ——— logo no topo ———
logo = Image.open("../../site/public/fotos/wordmark-preto.png").convert("RGBA")
lw = 470
lh = round(logo.height * lw / logo.width)
a = np.array(logo.resize((lw, lh), Image.LANCZOS))[:, :, 3]
m = novo(); x0, y0 = (W - lw) // 2, 70
m[y0:y0 + lh, x0:x0 + lw] = np.where(a > 110, 255, 0)
img[aspero(m, 1.2, 0.25)] = TINTA

# ——— caixas atrás do texto: Universo Paralello em limão, agenda aberta em salmão ———
cx_ = json.load(open("caixas.json"))
x, y, w, h = [v * S for v in cx_["up"]]
m = novo(); cv2.rectangle(m, (int(x - 14), int(y + 12)), (int(x + w + 14), int(y + h - 6)), 255, -1)
pinta(m, LIMA, contorno=0, brancos=0.2, pretos=0)
x, y, w, h = [v * S for v in cx_["aberta"]]
m = novo(); cv2.rectangle(m, (int(x), int(y)), (int(x + w), int(y + h)), 255, -1)
pinta(m, SALMAO, contorno=10, brancos=0.14, pretos=0.03)

# ——— texto (camada HTML), com borda levemente áspera ———
txt = np.array(Image.open("texto.png").convert("RGBA")).astype(np.float32)
alfa = (txt[:, :, 3] > 100).astype(np.uint8) * 255
mt = aspero(alfa, 0.9, 0.18)
img[mt] = txt[:, :, :3][mt]

# ——— risco na Ferve (já foi) ———
x, y, w, h = [v * S for v in cx_["ferve"]]
ym = y + h * 0.56
xs = np.linspace(x - 20, x + w + 20, 60)
ys = ym + 7 * np.sin(xs / 90) + (xs - x) * -0.012
risco = novo(); cv2.polylines(risco, [np.stack([xs, ys], 1).astype(np.int32)], False, 255, 13)
img[aspero(risco, 1.6, 0.4)] = TINTA

out = cv2.resize(np.clip(img, 0, 255).astype(np.uint8), (1080, 1920), interpolation=cv2.INTER_AREA)
Image.fromarray(out).save("agenda-xerox.png", optimize=True)
Image.fromarray(np.clip(img, 0, 255).astype(np.uint8)).save("agenda-xerox-2x.png", optimize=True)
print("ok")
