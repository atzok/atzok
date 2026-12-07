"""Opção A, versão 2: o templo do som mais perto das refs.

O que muda em relação à v1 (desenha.py): raios em chama com pontilhado esfarelando,
mais massa de preto (laterais do pedestal, monte pontilhado no chão, sombras),
mar em faixas grossas, grão em "minhocas", título com tinta de xerox e o desenho
inteiro tremido como feito à mão.
"""
import numpy as np
import cv2
from xerox import Tela, W, H, S, TINTA, PAPEL, LIMA, SALMAO, ROSA, CEU, CREME

t = Tela(sementes=(41, 42, 43))
t.titulo_aspero = True
yy, xx = t.yy, t.xx
C = (1080, 1110)
cx, cy = C
rr = np.random.default_rng(7)
dist = np.hypot(xx - cx, yy - cy)

# ——— monte pontilhado no chão (massa preta que esfarela para cima) ———
monte = t.nova()
xs = np.arange(0, W + 20, 20)
topo = 1930 - 120 * np.exp(-((xs - cx) / 700) ** 2) + 10 * np.sin(xs / 60)
cv2.fillPoly(monte, [np.vstack([np.stack([xs, topo], 1), [[W, 2010], [0, 2010]]]).astype(np.int32)], 255)
d = t.aspero(monte, 3, 1.0)
g = np.clip((yy - 1790) / 200, 0, 1)
t.img[d & (g * 1.1 + 0.25 * t.NF > 0.55)] = TINTA

# ——— mar em faixas grossas ———
mar = t.nova()
for y0 in range(1600, 1930, 30):
    xs2 = np.arange(-20, W + 40, 14)
    ys2 = y0 + 11 * np.sin(xs2 / 88)
    cv2.polylines(mar, [np.stack([xs2, ys2], 1).astype(np.int32)], False, 255, 14)
t.tinta(mar, 1.6, 0.6)

# ——— raios em chama ———
raios = t.nova()
n = 30
for i in range(n):
    a0 = -np.pi / 2 + i * 2 * np.pi / n + rr.normal(0, 0.02)
    L = rr.uniform(600, 780)
    curva = rr.choice([-1, 1]) * rr.uniform(0.15, 0.35)
    esq, dir_ = [], []
    for k in range(25):
        u = k / 24
        r = 430 + (L - 430) * u
        a = a0 + curva * u * u
        w = (2 * np.pi * 430 / n) * 0.98 * (1 - u) ** 1.05
        px, py = cx + np.cos(a) * r, cy + np.sin(a) * r
        nx, ny = -np.sin(a), np.cos(a)
        esq.append((px + nx * w / 2, py + ny * w / 2)); dir_.append((px - nx * w / 2, py - ny * w / 2))
    cv2.fillPoly(raios, [np.array(esq + dir_[::-1], np.int32)], 255)
d = t.aspero(raios, 2.4, 0.9)
t.img[d] = TINTA
u = np.clip((dist - 470) / 260, 0, 1)
t.img[d & (t.NB + 0.4 * t.NF > 2.1 - 1.5 * u)] = PAPEL  # esfarela para as pontas


# ——— palmeiras ———
def palmeira(esp):
    def X(x):
        return W - x if esp else x
    base, topo_ = (290, 1990), (440, 880)
    n = 16
    tronco = t.nova()
    def p(tt):
        return base[0] + (topo_[0] - base[0]) * tt + 70 * np.sin(np.pi * tt), base[1] + (topo_[1] - base[1]) * tt
    for i in range(n):
        t0, t1 = i / n, (i + 1) / n
        (x0, y0), (x1, y1) = p(t0), p(t1)
        w0, w1 = 58 - 22 * t0, 58 - 22 * t1
        q = np.array([[X(x0 - w0), y0], [X(x0 + w0), y0], [X(x1 + w1 + 6), y1 + 6], [X(x1 - w1 - 6), y1 + 6]], np.int32)
        m = t.nova(); cv2.fillPoly(m, [q], 255)
        cv2.fillPoly(tronco, [q], 255)
        d = t.pinta(m, ROSA if i % 2 else CREME, contorno=8, brancos=0.1, pretos=0.03)
        t.minhocas(d, 0.06)
    # sombra do lado de dentro do tronco
    dentro = t.aspero(tronco)
    cxs = np.interp(yy, [topo_[1], base[1]], [X(topo_[0]), X(base[0])])
    gg = np.clip(((cxs - xx) if esp else (xx - cxs)) / 80, 0, 1) ** 1.8
    t.sombra(dentro, gg, 0.85)
    ang = [-176, -150, -122, -92, -60, -30, -4, 18]
    for j, a in enumerate(ang):
        L = 430 + 50 * np.cos(j * 1.3)
        a = np.radians(a)
        cen, esq, dir_ = [], [], []
        for k in range(45):
            tt = k / 44
            x = topo_[0] + np.cos(a) * L * tt
            y = topo_[1] + np.sin(a) * L * tt + 190 * tt * tt
            nx, ny = -np.sin(a), np.cos(a)
            w = 82 * np.sin(np.pi * min(tt * 1.08, 1)) ** 0.7
            dente = 1.0 if k % 4 < 2 else 0.5
            cen.append((x, y)); esq.append((x + nx * w * dente, y + ny * w * dente)); dir_.append((x - nx * w * dente, y - ny * w * dente))
        m = t.nova(); cv2.fillPoly(m, [np.array([(X(x), y) for x, y in esq + dir_[::-1]], np.int32)], 255)
        d = t.pinta(m, LIMA, contorno=10, brancos=0.08, pretos=0.03)
        t.minhocas(d, 0.08)
        tb = np.hypot(xx - X(topo_[0]), yy - topo_[1])
        t.sombra(d, np.clip(1 - tb / 230, 0, 1) ** 1.3, 1.05)  # escurece perto do tronco
        nerv = t.nova(); cv2.polylines(nerv, [np.array([(X(x), y) for x, y in cen[2:-4]], np.int32)], False, 255, 8)
        t.tinta(nerv, 1.3, 0.4)
    for dx, dy in [(-46, 44), (8, 70), (54, 34)]:
        m = t.nova(); cv2.circle(m, (int(X(topo_[0] + dx)), topo_[1] + dy), 34, 255, -1)
        d = t.pinta(m, SALMAO, contorno=8, brancos=0.06, pretos=0.06)
        t.sombra(d, np.clip((yy - (topo_[1] + dy - 10)) / 50, 0, 1), 0.9)


palmeira(False)
palmeira(True)

# ——— o falante-olho ———
m = t.nova(); cv2.circle(m, C, 478, 255, -1)
d = t.pinta(m, LIMA, contorno=20, brancos=0.1, pretos=0.04)
t.minhocas(d, 0.1)
t.sombra(d, np.clip((yy - cy - 150) / 330, 0, 1) ** 1.4, 1.0)
m = t.nova(); cv2.circle(m, C, 424, 255, -1)
t.pinta(m, PAPEL, contorno=12, brancos=0, pretos=0)
an = t.nova()
for r in range(402, 262, -21):
    cv2.circle(an, C, r, 255, 11)
t.tinta(an, 1.3, 0.45)
# sombra pontilhada nos sulcos (lado de baixo)
anel = t.aspero(m) & (dist > 265)
t.sombra(anel, np.clip((yy - cy) / 420, 0, 1) ** 1.6, 0.9)
m = t.nova(); cv2.circle(m, C, 262, 255, -1)
cone = t.pinta(m, CREME, contorno=13, brancos=0.08, pretos=0.03, manchas=(SALMAO, 1.0))
t.minhocas(cone, 0.08)
t.sombra(cone, np.clip(((xx - cx) + (yy - cy)) / 470, 0, 1) ** 1.3, 1.05)
for k in range(8):
    a = k * np.pi / 4 + np.pi / 8
    m = t.nova(); cv2.circle(m, (int(cx + 451 * np.cos(a)), int(cy + 451 * np.sin(a))), 15, 255, -1)
    t.tinta(m, 1.5, 0.3)
# olho
tt = np.linspace(-1, 1, 80)
cima = np.stack([cx + 198 * tt, cy - 118 * (1 - tt ** 2) ** 0.85], 1)
baixo = np.stack([cx + 198 * tt[::-1], cy + 90 * (1 - tt[::-1] ** 2) ** 0.9], 1)
olho = t.nova(); cv2.fillPoly(olho, [np.vstack([cima, baixo]).astype(np.int32)], 255)
do = t.pinta(olho, PAPEL, contorno=14, brancos=0, pretos=0)
t.sombra(do, np.clip(1 - (yy - (cy - 118)) / 70, 0, 1) ** 1.5, 0.9)  # pálpebra de cima
iris = t.nova(); cv2.circle(iris, (cx, cy - 6), 94, 255, -1); iris = cv2.bitwise_and(iris, olho)
di = t.pinta(iris, SALMAO, contorno=9, brancos=0.06, pretos=0.04)
raiosi = t.nova()
for k in range(28):
    a = k * 2 * np.pi / 28
    cv2.line(raiosi, (int(cx + 50 * np.cos(a)), int(cy - 6 + 50 * np.sin(a))), (int(cx + 86 * np.cos(a)), int(cy - 6 + 86 * np.sin(a))), 255, 5)
t.tinta(cv2.bitwise_and(raiosi, iris), 1.0, 0.3)
pup = t.nova(); cv2.circle(pup, (cx, cy - 6), 46, 255, -1)
t.tinta(pup, 1.5, 0.3)
brilho = t.nova(); cv2.circle(brilho, (cx + 24, cy - 30), 15, 255, -1)
t.tinta(brilho, 1.2, 0.2, PAPEL)
cil = t.nova()
for k in range(11):
    tk = -0.85 + k * 0.17
    x0, y0 = cx + 198 * tk, cy - 118 * (1 - tk ** 2) ** 0.85
    ang = np.arctan2(-1, tk * 1.5)
    cv2.line(cil, (int(x0), int(y0 - 8)), (int(x0 + 54 * np.cos(ang)), int(y0 - 8 + 54 * np.sin(ang))), 255, 12)
t.tinta(cil, 1.3, 0.4)

# ——— pedestal em degraus, com lateral preta pontilhada ———
degraus = [(380, 1785, 1780, 1975), (560, 1648, 1600, 1785), (740, 1540, 1420, 1648)]
for x0, y0, x1, y1 in degraus:
    lat = t.nova()
    cv2.fillPoly(lat, [np.array([[x1, y0], [x1 + 46, y0 + 26], [x1 + 46, y1 + 20], [x1, y1]], np.int32)], 255)
    dl = t.aspero(lat, 2, 0.8); t.img[dl] = TINTA
    t.img[dl & (t.NB + 0.4 * t.NF > 1.6)] = PAPEL
    m = t.nova(); cv2.rectangle(m, (x0, y0), (x1, y1), 255, -1)
    d = t.pinta(m, CEU, contorno=14, brancos=0.08, pretos=0.04)
    t.minhocas(d, 0.1)
    t.sombra(d, np.clip((yy - y0) / (y1 - y0), 0, 1) ** 1.8, 1.05)
m = t.nova(); cv2.rectangle(m, (970, 1830), (1190, 1975), 255, -1)
d = t.pinta(m, TINTA, contorno=12, brancos=0, pretos=0)
t.img[d & (t.NB + 0.4 * t.NF > 1.5 + (yy - 1830) / 160)] = SALMAO  # porta escura com luz salmão saindo
chao = t.nova(); cv2.line(chao, (120, 1990), (2040, 1990), 255, 18)
t.tinta(chao, 2, 0.6)

# ——— tudo tremido como desenho à mão (só a ilustração) ———
t.entorta(2010, amp=8.0, amp_fino=2.4)

t.logo(470, 50)
t.agenda(cor_up=LIMA, cor_aberta=SALMAO)
t.salva("agenda-xerox-a2.png")
print("ok")
