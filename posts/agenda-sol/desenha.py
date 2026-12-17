"""Agenda Ätzøk dez/jan, versão "sol" (refs do Caio, 2026-12-17).

Refs: cartelas de papel amarelo picotado com sóis de rosto impressos em vermelho
(o sol grande de chamas: coroa vermelha cheia, raios ondulados como labaredas com
um rasgo de papel dentro, rosto claro desenhado em negativo, olhos pesados, boca
cheia), sol em espiral à mão, pôster folk "Stay Warm" (fundo verde-oliva).
v2 (pedido do Caio): sem a borda de selo e com o sol mais perto das cartelas.
Uso: python3 desenha.py -> agenda-sol.png (1080x1920)
"""
import json
import sys
import numpy as np
import cv2
from PIL import Image

sys.path.insert(0, "../agenda-xerox")
import xerox as X  # noqa: E402  (textura de impressão compartilhada)

S, W, H = X.S, X.W, X.H
VERDE = (62, 74, 32)
AMARELO = (245, 205, 80)
LARANJA = (236, 158, 48)
CLARO = (249, 224, 134)
VERMELHO = (210, 64, 27)
X.PAPEL = AMARELO  # os pontinhos da tinta mostram o papel

t = X.Tela(sementes=(61, 62, 63), fundo=VERDE)
yy, xx = t.yy, t.xx
img = t.img
img *= (1 + 0.035 * t.NM)[..., None]

# ——— a cartela: corte reto, cantos um pouco gastos, sombra no verde ———
x0, y0, x1, y1 = 80, 80, W - 80, H - 80
rc = 26
folha = t.nova()
cv2.rectangle(folha, (x0 + rc, y0), (x1 - rc, y1), 255, -1)
cv2.rectangle(folha, (x0, y0 + rc), (x1, y1 - rc), 255, -1)
for cx_, cy_ in [(x0 + rc, y0 + rc), (x1 - rc, y0 + rc), (x0 + rc, y1 - rc), (x1 - rc, y1 - rc)]:
    cv2.circle(folha, (cx_, cy_), rc, 255, -1)
sombra = cv2.GaussianBlur(np.roll(np.roll(folha, 22, 0), 14, 1).astype(np.float32) / 255, (0, 0), 18)
img *= (1 - 0.55 * sombra)[..., None]
dentro = t.aspero(folha, 1.5, 0.4)
cx, cy = W / 2, H / 2
vin = np.clip(np.hypot((xx - cx) / (W * 0.55), (yy - cy) / (H * 0.55)), 0, 1) ** 2.2
papel = np.array(AMARELO, np.float32) * (1 - vin[..., None]) + np.array(LARANJA, np.float32) * vin[..., None]
papel *= (1 + 0.016 * t.NM + 0.007 * t.NF2)[..., None]
img[dentro] = papel[dentro]
claro = np.array(CLARO, np.float32) * (1 + 0.014 * t.NM + 0.007 * t.NF2)[..., None]

# ——— tremido de mão (mesmo campo para todas as partes do sol) ———
rg = np.random.default_rng(90)


def _campo(esc, n):
    c = rg.random((int(H / esc) + 3, int(W / esc) + 3)).astype(np.float32) - 0.5
    return cv2.resize(c, (W, H), interpolation=cv2.INTER_CUBIC) * n


MX = (xx + _campo(170, 14) + _campo(24, 3.5)).astype(np.float32)
MY = (yy + _campo(170, 14) + _campo(24, 3.5)).astype(np.float32)


def treme(m):
    return cv2.remap(m, MX, MY, cv2.INTER_LINEAR, borderValue=0)


def poli(m, pts):
    cv2.fillPoly(m, [np.round(np.asarray(pts)).astype(np.int32)], 255)


def chapa(m, cor_arr):
    d = t.aspero(treme(m), 1.6, 0.35)
    img[d] = cor_arr[d] if cor_arr.ndim == 3 else cor_arr
    return d


# ——— o sol ———
SX, SY = 1080, 1205
R = 268            # rosto
RR = R + 50        # coroa cheia em volta do rosto
rr = np.random.default_rng(11)
coroa = t.nova()
rasgos = t.nova()
cv2.circle(coroa, (SX, SY), RR, 255, -1)


def raio(a0, ponta, larg, onda, fase, rasgo):
    """labareda: linha central em onda (S), base larga, barriga e ponta fina"""
    u = np.linspace(0, 1, 80)
    r = (R + 8) + (ponta - R - 8) * u
    lat = onda * u ** 0.85 * np.sin(2 * np.pi * 0.85 * u + fase)
    px = SX + np.cos(a0) * r - np.sin(a0) * lat
    py = SY + np.sin(a0) * r + np.cos(a0) * lat
    tx, ty = np.gradient(px), np.gradient(py)
    nn = np.hypot(tx, ty)
    nx, ny = -ty / nn, tx / nn
    w = larg * (1 - u) ** 0.95 * (1 + 0.35 * np.sin(np.pi * u))
    poli(coroa, np.concatenate([np.stack([px + nx * w / 2, py + ny * w / 2], 1),
                                np.stack([px - nx * w / 2, py - ny * w / 2], 1)[::-1]]))
    if rasgo:  # o rasgo de papel dentro da labareda, seguindo a onda
        k0, k1 = 10, 54
        v = np.linspace(0, 1, k1 - k0)
        hw = larg * 0.10 * (1 - v) ** 1.1 * np.minimum(1, v * 4 + 0.35)
        qx, qy = px[k0:k1], py[k0:k1]
        poli(rasgos, np.concatenate([np.stack([qx + nx[k0:k1] * hw, qy + ny[k0:k1] * hw], 1),
                                     np.stack([qx - nx[k0:k1] * hw, qy - ny[k0:k1] * hw], 1)[::-1]]))


N = 16
larg = 2 * RR * np.sin(np.pi / N) * 1.0
for i in range(N):
    a0 = -np.pi / 2 + i * 2 * np.pi / N + rr.uniform(-0.04, 0.04)
    teto = 590 + 120 * np.cos(a0) ** 2          # cabe entre o logo e o título; mais longo nos lados
    ponta = min(RR + rr.uniform(240, 340), teto)
    sinal = 1 if rr.random() > 0.5 else -1
    raio(a0, ponta, larg, sinal * rr.uniform(50, 85), rr.uniform(-0.5, 0.5), True)
    # labareda fina entre as grandes
    a1 = a0 + np.pi / N + rr.uniform(-0.03, 0.03)
    teto1 = 560 + 110 * np.cos(a1) ** 2
    raio(a1, min(RR + rr.uniform(150, 230), teto1), larg * 0.34, (1 if rr.random() > 0.5 else -1) * rr.uniform(22, 40),
         rr.uniform(-0.5, 0.5), False)

d = chapa(coroa, np.array(VERMELHO, np.float32))
g = d & (t.NF2 > t._q(t.NF2, 0.90))
img[g] = papel[g]  # grão do papel aparecendo na tinta
chapa(rasgos, papel)
rosto = t.nova()
cv2.circle(rosto, (SX, SY), R, 255, -1)
chapa(rosto, claro)

# rosto em negativo: só massas vermelhas, sem contorno
traco = t.nova()
recorte = t.nova()   # partes que voltam a ser papel claro dentro das massas
iris = t.nova()
P = lambda dx, dy: (SX + dx * R, SY + dy * R)  # noqa: E731
for s in (-1, 1):
    ex, ey = 0.45 * s, -0.22
    u = np.linspace(-1, 1, 50)          # -1 = lado do nariz, 1 = lado de fora
    xs = ex + s * u * 0.42
    cima = ey - 0.06 - 0.21 * (1 - u ** 2) ** 0.6 + 0.03 * u
    baixo = ey + 0.10 * (1 - u ** 2) ** 0.8
    poli(traco, [P(a, b) for a, b in zip(np.r_[xs, xs[::-1]], np.r_[cima, baixo[::-1]])])
    v = np.linspace(-1, 1, 40)
    xo = ex + s * v * 0.27
    poli(recorte, [P(a, b) for a, b in zip(np.r_[xo, xo[::-1]],
                                           np.r_[ey + 0.01 - 0.05 * (1 - v ** 2), (ey + 0.085 * (1 - v ** 2) ** 0.8)[::-1]])])
    cv2.circle(iris, tuple(int(c) for c in P(ex - s * 0.02, ey + 0.03)), int(0.072 * R), 255, -1)
# nariz: um traço de sombra que desce do olho e a base escura com a ponta clara
v = np.linspace(0, 1, 30)
ponte = np.array([P(-0.08 - 0.04 * np.sin(np.pi * a), -0.18 + 0.36 * a) for a in v])
cv2.polylines(traco, [np.round(ponte).astype(np.int32)], False, 255, 13)
poli(traco, [P(a, b) for a, b in [(-0.08, 0.10), (-0.17, 0.21), (-0.21, 0.29), (-0.13, 0.34), (-0.05, 0.31),
                                  (0.0, 0.34), (0.05, 0.31), (0.13, 0.34), (0.21, 0.29), (0.15, 0.20), (0.06, 0.15)]])
# boca cheia: lábio de cima com arco no meio, fresta de papel, lábio de baixo
u = np.linspace(-1, 1, 70)
my = 0.56
arco = (1 - u ** 2) ** 0.7 * (1 - 0.38 * np.exp(-(u / 0.17) ** 2))
fresta = my + 0.012 * (1 - u ** 2) - 0.045 * u ** 2
poli(traco, [P(a, b) for a, b in zip(np.r_[u * 0.44, u[::-1] * 0.44], np.r_[my - 0.035 - 0.13 * arco, fresta[::-1]])])
u2 = np.linspace(-1, 1, 60)
f2 = my + 0.012 * (1 - u2 ** 2) - 0.045 * u2 ** 2 + 0.03
poli(traco, [P(a, b) for a, b in zip(np.r_[u2 * 0.39, u2[::-1] * 0.39], np.r_[f2, (my + 0.05 + 0.19 * (1 - u2 ** 2) ** 0.75)[::-1]])])

vermelho = np.array(VERMELHO, np.float32)
dt = chapa(traco, vermelho)
dr = chapa(recorte, claro)
di = t.aspero(treme(iris), 1.4, 0.3) & dr
img[di] = vermelho
img[(dt | di) & (t.NF2 > t._q(t.NF2, 0.92))] = claro[(dt | di) & (t.NF2 > t._q(t.NF2, 0.92))]

# ——— picote da cartela: cortes em grade, um deles cruzando o rosto ———
pic = t.nova()
for x in (SX - 500, SX, SX + 500):
    for y in range(y0 + 12, y1 - 12, 25):
        cv2.line(pic, (x, y), (x, y + 15), 255, 3)
for y in range(SY - 1000, y1, 500):
    if y <= y0 + 20:
        continue
    for x in range(x0 + 12, x1 - 12, 25):
        cv2.line(pic, (x, y), (x + 15, y), 255, 3)
d = t.aspero(pic, 0.8, 0.2) & dentro
img[d] = img[d] * 0.87

# ——— logo em vermelho ———
t.logo(460, 168, VERMELHO)

# ——— faixa da agenda aberta, texto e riscos ———
cx_ = json.load(open("caixas.json"))
x, y, w, h = [v * S for v in cx_["aberta"]]
m = t.nova(); cv2.rectangle(m, (int(x), int(y)), (int(x + w), int(y + h)), 255, -1)
t.pinta(m, VERMELHO, contorno=0, brancos=0.06, pretos=0)
txt = np.array(Image.open("texto.png").convert("RGBA")).astype(np.float32)
alfa = (txt[:, :, 3] > 100).astype(np.uint8) * 255
mt = t.aspero(alfa, 0.9, 0.2)
img[mt] = txt[:, :, :3][mt]
rs = np.random.default_rng(5)
for ln in cx_["linhas"]:
    if not ln["foi"]:
        continue
    x, y, w, h = [v * S for v in ln["caixa"]]
    ym = y + h * 0.58
    xs = np.linspace(x - 16, x + w + 16, 60)
    ys = ym + 6 * np.sin(xs / 85 + rs.uniform(0, 6)) + (xs - x) * rs.uniform(-0.012, 0.012)
    r = t.nova(); cv2.polylines(r, [np.stack([xs, ys], 1).astype(np.int32)], False, 255, 12)
    t.tinta(r, 1.5, 0.4, VERMELHO)

out = cv2.resize(np.clip(img, 0, 255).astype(np.uint8), (1080, 1920), interpolation=cv2.INTER_AREA)
Image.fromarray(out).save("agenda-sol.png", optimize=True)
print("ok")
