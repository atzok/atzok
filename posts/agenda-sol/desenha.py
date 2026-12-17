"""Agenda Ätzøk dez/jan, versão "sol" (refs do Caio, 2026-12-17).

Refs: sóis com rosto impressos em vermelho sobre papel amarelo picotado, sol em
espiral desenhado à mão, pôster folk "Stay Warm" (fundo verde, sol laranja).
Desenho original: uma cartela de papel amarelo com picote em grade e borda de selo,
sobre fundo verde-oliva; no papel, um sol com rosto em tinta vermelha e a agenda.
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
VERDE = np.array([62, 74, 32], np.float32)
AMARELO = (245, 205, 80)
LARANJA = (236, 158, 48)
VERMELHO = (210, 64, 27)
X.PAPEL = AMARELO  # os pontinhos da tinta mostram o papel amarelo

t = X.Tela(sementes=(61, 62, 63))
yy, xx = t.yy, t.xx
img = t.img
img[:] = VERDE
img *= (1 + 0.035 * t.NM)[..., None]

# ——— a cartela: borda de selo (mordidas redondas) e sombra no verde ———
x0, y0, x1, y1 = 80, 80, W - 80, H - 80
folha = t.nova(); cv2.rectangle(folha, (x0, y0), (x1, y1), 255, -1)
passo, raio = 46, 15
for x in range(x0, x1 + 1, passo):
    cv2.circle(folha, (x, y0), raio, 0, -1); cv2.circle(folha, (x, y1), raio, 0, -1)
for y in range(y0, y1 + 1, passo):
    cv2.circle(folha, (x0, y), raio, 0, -1); cv2.circle(folha, (x1, y), raio, 0, -1)
sombra = cv2.GaussianBlur(np.roll(np.roll(folha, 22, 0), 14, 1).astype(np.float32) / 255, (0, 0), 18)
img *= (1 - 0.55 * sombra)[..., None]
dentro = t.aspero(folha, 1.5, 0.4)
# papel: amarelo no meio, laranja nas bordas, fibra e manchas
cx, cy = W / 2, H / 2
vin = np.clip(np.hypot((xx - cx) / (W * 0.55), (yy - cy) / (H * 0.55)), 0, 1) ** 2.2
papel = (np.array(AMARELO, np.float32) * (1 - vin[..., None]) + np.array(LARANJA, np.float32) * vin[..., None])
papel *= (1 + 0.016 * t.NM + 0.007 * t.NF2)[..., None]
img[dentro] = papel[dentro]
fibra = dentro & (t.NF2 > np.quantile(t.NF2[::9, ::9], 0.985))
img[fibra] = np.clip(img[fibra] * 1.06, 0, 255)

# ——— picote em grade (traços finos, mais escuros que o papel) ———
pic = t.nova()
for k in range(1, 4):
    x = x0 + k * 500
    for y in range(y0 + 10, y1 - 10, 30):
        cv2.line(pic, (x, y), (x, y + 17), 255, 3)
for k in range(1, 8):
    y = y0 + k * 500
    for x in range(x0 + 10, x1 - 10, 30):
        cv2.line(pic, (x, y), (x + 17, y), 255, 3)
d = t.aspero(pic, 0.8, 0.2) & dentro
img[d] = img[d] * 0.86

# ——— o sol ———
SC = (1080, 1210)
sx, sy = SC
R = 330
raios = t.nova()
fendas = t.nova()
n = 16
for i in range(n):
    a0 = -np.pi / 2 + i * 2 * np.pi / n
    longo = i % 2 == 0
    L = 610 if longo else 505
    larg = (2 * np.pi * (R + 10) / n) * (0.95 if longo else 0.8)
    esq, dir_, meio = [], [], []
    for k in range(31):
        u = k / 30
        r = R + 6 + (L - R - 6) * u
        onda = (26 if longo else 18) * np.sin(u * np.pi * 1.6 + i) * u
        a = a0 + onda / r
        w = larg * (1 - u) ** 1.25
        px, py = sx + np.cos(a) * r, sy + np.sin(a) * r
        nx, ny = -np.sin(a), np.cos(a)
        esq.append((px + nx * w / 2, py + ny * w / 2)); dir_.append((px - nx * w / 2, py - ny * w / 2)); meio.append((px, py))
    cv2.fillPoly(raios, [np.array(esq + dir_[::-1], np.int32)], 255)
    if longo:  # fenda de papel dentro do raio longo (como nas refs)
        cv2.polylines(fendas, [np.array(meio[6:22], np.int32)], False, 255, 9)
t.pinta(raios, VERMELHO, contorno=0, brancos=0.07, pretos=0)
t.tinta(fendas, 1.2, 0.3, AMARELO)
# anel do rosto e pontinhos por dentro
anel = t.nova(); cv2.circle(anel, SC, R, 255, 24)
t.pinta(anel, VERMELHO, contorno=0, brancos=0.05, pretos=0)
pts = t.nova()
for k in range(40):
    a = k * 2 * np.pi / 40
    cv2.circle(pts, (int(sx + np.cos(a) * (R - 38)), int(sy + np.sin(a) * (R - 38))), 6, 255, -1)
t.tinta(pts, 1.0, 0.2, VERMELHO)

# rosto
traco = t.nova()
for lado in (-1, 1):
    ex, ey = sx + lado * 122, sy - 40
    # sobrancelha
    tt = np.linspace(-1, 1, 30)
    cv2.polylines(traco, [np.stack([ex + tt * 92, ey - 82 - 26 * (1 - tt ** 2)], 1).astype(np.int32)], False, 255, 15)
    # pálpebra de cima (grossa) e de baixo (fina)
    cima = np.stack([ex + tt * 84, ey - 34 * (1 - tt ** 2) ** 0.9], 1)
    baixo = np.stack([ex + tt * 84, ey + 24 * (1 - tt ** 2) ** 0.9], 1)
    cv2.polylines(traco, [cima.astype(np.int32)], False, 255, 21)
    cv2.polylines(traco, [baixo.astype(np.int32)], False, 255, 8)
    cv2.circle(traco, (int(ex + lado * -6), int(ey - 4)), 25, 255, -1)
    # bochecha pontilhada
    for k in range(26):
        r = 46 * np.sqrt(k / 26); a = k * 2.399
        cv2.circle(traco, (int(ex + lado * 62 + np.cos(a) * r), int(sy + 108 + np.sin(a) * r)), 5, 255, -1)
# nariz: um traço que desce e faz a narina
tt = np.linspace(0, 1, 40)
nariz = np.stack([sx - 6 + 18 * np.sin(tt * np.pi * 0.9), sy - 96 + 170 * tt], 1)
cv2.polylines(traco, [nariz.astype(np.int32)], False, 255, 13)
cv2.ellipse(traco, (int(sx - 18), int(sy + 76)), (30, 16), 0, 200, 360, 255, 12)
# boca: lábio de cima em dois gomos e lábio de baixo
bx, by = sx, sy + 168
tt = np.linspace(-1, 1, 60)
cima = np.stack([bx + tt * 118, by - 10 - 26 * np.abs(np.sin(tt * np.pi)) * (1 - tt ** 2) ** 0.5], 1)
meio = np.stack([bx + tt[::-1] * 118, by + 6 * (1 - tt[::-1] ** 2)], 1)
baixo = np.stack([bx + tt * 112, by + 8 + 46 * (1 - tt ** 2) ** 0.8], 1)
cv2.fillPoly(traco, [np.vstack([cima, meio]).astype(np.int32)], 255)
cv2.fillPoly(traco, [np.vstack([meio[::-1] + [0, 10], baixo[::-1]]).astype(np.int32)], 255)
# três pontinhos na testa
for dx, dy in [(-30, -232), (0, -250), (30, -232)]:
    cv2.circle(traco, (sx + dx, sy + dy), 9, 255, -1)
t.pinta(traco, VERMELHO, contorno=0, brancos=0.06, pretos=0)
brilho = t.nova()
for lado in (-1, 1):
    cv2.circle(brilho, (int(sx + lado * 122 + lado * -6 + 9), int(sy - 40 - 14)), 7, 255, -1)
t.tinta(brilho, 1.0, 0.2, AMARELO)

# estrelinhas de quatro pontas
est = t.nova()
for (x, y, s_) in [(330, 760, 46), (1840, 700, 40), (300, 1620, 34), (1860, 1660, 42), (560, 1880, 28)]:
    p4 = []
    for i in range(8):
        a = i * np.pi / 4 - np.pi / 2
        r = s_ if i % 2 == 0 else s_ * 0.26
        p4.append([x + np.cos(a) * r, y + np.sin(a) * r])
    cv2.fillPoly(est, [np.array(p4, np.int32)], 255)
t.pinta(est, VERMELHO, contorno=0, brancos=0.05, pretos=0)

# ——— logo em vermelho ———
t.logo(500, 210, VERMELHO)

# ——— faixa da agenda aberta, texto e riscos ———
cx_ = json.load(open("caixas.json"))
x, y, w, h = [v * S for v in cx_["aberta"]]
m = t.nova(); cv2.rectangle(m, (int(x), int(y)), (int(x + w), int(y + h)), 255, -1)
t.pinta(m, VERMELHO, contorno=0, brancos=0.06, pretos=0)
txt = np.array(Image.open("texto.png").convert("RGBA")).astype(np.float32)
alfa = (txt[:, :, 3] > 100).astype(np.uint8) * 255
mt = t.aspero(alfa, 0.9, 0.2)
img[mt] = txt[:, :, :3][mt]
rr = np.random.default_rng(5)
for ln in cx_["linhas"]:
    if not ln["foi"]:
        continue
    x, y, w, h = [v * S for v in ln["caixa"]]
    ym = y + h * 0.58
    xs = np.linspace(x - 16, x + w + 16, 60)
    ys = ym + 6 * np.sin(xs / 85 + rr.uniform(0, 6)) + (xs - x) * rr.uniform(-0.012, 0.012)
    r = t.nova(); cv2.polylines(r, [np.stack([xs, ys], 1).astype(np.int32)], False, 255, 12)
    t.tinta(r, 1.5, 0.4, VERMELHO)

out = cv2.resize(np.clip(img, 0, 255).astype(np.uint8), (1080, 1920), interpolation=cv2.INTER_AREA)
Image.fromarray(out).save("agenda-sol.png", optimize=True)
print("ok")
