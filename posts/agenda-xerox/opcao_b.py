"""Opção B: cogumelo do som (amanita com o pé virado caixa de som), em moldura lilás."""
import numpy as np
import cv2
from xerox import Tela, W, TINTA, PAPEL, LIMA, VERMELHO, CREME, LILAS, CEU, AMARELO, ROSA, SALMAO

t = Tela(sementes=(21, 22, 23))
yy, xx = t.yy, t.xx
P0, P1 = (150, 470), (2010, 1965)

# moldura com fundo lilás
painel = t.nova(); cv2.rectangle(painel, P0, P1, 255, -1)
dentro = t.pinta(painel, LILAS, contorno=18, brancos=0.24, pretos=0.04)
miolo = t.nova(); cv2.rectangle(miolo, (P0[0] + 6, P0[1] + 6), (P1[0] - 6, P1[1] - 6), 255, -1)

# anéis atrás do chapéu
C = (1080, 1020)
an = t.nova()
for r in range(330, 1200, 38):
    cv2.circle(an, C, r, 255, 9)
t.tinta(cv2.bitwise_and(an, miolo), 1.3, 0.35)

# brilhos
for (x, y, s) in [(380, 700, 46), (1800, 640, 38), (1700, 1180, 30), (440, 1260, 34)]:
    m = t.nova()
    pts = []
    for i in range(8):
        a = i * np.pi / 4 - np.pi / 2
        r = s if i % 2 == 0 else s * 0.28
        pts.append([x + np.cos(a) * r, y + np.sin(a) * r])
    cv2.fillPoly(m, [np.array(pts, np.int32)], 255)
    t.pinta(m, AMARELO, contorno=7, brancos=0.1, pretos=0)

# morro
xs = np.arange(P0[0], P1[0] + 20, 20)
topo = 1700 + 46 * np.sin(xs / 210) + 20 * np.sin(xs / 77)
morro = t.nova()
cv2.fillPoly(morro, [np.vstack([np.stack([xs, topo], 1), [[P1[0], P1[1]], [P0[0], P1[1]]]]).astype(np.int32)], 255)
morro = cv2.bitwise_and(morro, miolo)
d = t.pinta(morro, LIMA, contorno=12, brancos=0.18, pretos=0.03)
t.sombra(d, np.clip((yy - 1720) / 240, 0, 1) ** 1.8, 0.95)


def cogumelo(cx, cy, rx, ry, cor, semente, pe=True, pintas=7):
    rr = np.random.default_rng(semente)
    if pe:
        m = t.nova()
        cv2.fillPoly(m, [np.array([[cx - rx * 0.28, cy], [cx + rx * 0.28, cy], [cx + rx * 0.36, cy + ry * 1.7], [cx - rx * 0.36, cy + ry * 1.7]], np.int32)], 255)
        dd = t.pinta(m, CREME, contorno=8, brancos=0.12)
        t.sombra(dd, np.clip((xx - cx) / (rx * 0.4), 0, 1) ** 2, 0.9)
    a = np.linspace(np.pi, 2 * np.pi, 60)
    cima = np.stack([cx + np.cos(a) * rx, cy + np.sin(a) * ry], 1)
    b = np.linspace(0, np.pi, 30)
    baixo = np.stack([cx + np.cos(b) * rx, cy + np.sin(b) * ry * 0.16], 1)
    m = t.nova(); cv2.fillPoly(m, [np.vstack([cima, baixo]).astype(np.int32)], 255)
    dd = t.pinta(m, cor, contorno=12, brancos=0.12, pretos=0.03)
    t.sombra(dd, np.clip(((xx - cx) / rx + (cy - yy) / ry * -0.4), 0, 1) ** 2.4, 0.9)
    for _ in range(pintas):
        ang = rr.uniform(np.pi * 1.08, np.pi * 1.92)
        dist = rr.uniform(0.25, 0.8)
        px, py = cx + np.cos(ang) * rx * dist, cy + np.sin(ang) * ry * dist
        rad = rr.uniform(0.07, 0.12) * rx
        m2 = t.nova(); cv2.ellipse(m2, (int(px), int(py)), (int(rad), int(rad * 0.75)), rr.uniform(-20, 20), 0, 360, 255, -1)
        t.pinta(cv2.bitwise_and(m2, m), PAPEL, contorno=7, brancos=0, pretos=0.02)


# cogumelinhos no morro
cogumelo(430, 1735, 120, 95, SALMAO, 4, pintas=3)
cogumelo(1740, 1712, 140, 110, ROSA, 5, pintas=3)

# pé: caixa de som
cx = 1080
pe = t.nova()
cv2.fillPoly(pe, [np.array([[cx - 170, 1150], [cx + 170, 1150], [cx + 225, 1800], [cx - 225, 1800]], np.int32)], 255)
d = t.pinta(pe, CREME, contorno=14, brancos=0.14, pretos=0.03, manchas=(SALMAO, 1.3))
t.sombra(d, np.clip((xx - (cx + 40)) / 190, 0, 1) ** 1.7, 1.0)
for (y, r) in [(1420, 112), (1650, 128)]:
    m = t.nova(); cv2.circle(m, (cx, y), r, 255, -1)
    t.pinta(m, PAPEL, contorno=12, brancos=0, pretos=0)
    an = t.nova()
    for k in range(r - 18, int(r * 0.42), -17):
        cv2.circle(an, (cx, y), k, 255, 7)
    t.tinta(an, 1.2, 0.3)
    m = t.nova(); cv2.circle(m, (cx, y), int(r * 0.4), 255, -1)
    t.pinta(m, CEU, contorno=8, brancos=0.16, pretos=0.04)

# lamelas
lam = t.nova(); cv2.ellipse(lam, (cx, 1150), (560, 78), 0, 0, 360, 255, -1)
d = t.pinta(lam, CREME, contorno=12, brancos=0.1, pretos=0.02)
linhas = t.nova()
for k in range(-26, 27):
    a = k / 26
    cv2.line(linhas, (int(cx + a * 120), 1150), (int(cx + a * 560), 1150 + int(40 * (1 - a * a) ** 0.5)), 255, 6)
    cv2.line(linhas, (int(cx + a * 120), 1150), (int(cx + a * 560), 1150 - int(30 * (1 - a * a) ** 0.5)), 255, 6)
t.tinta(cv2.bitwise_and(linhas, lam), 1.1, 0.25)

# chapéu
cogumelo(cx, 1130, 640, 470, VERMELHO, 9, pe=False, pintas=10)

t.logo(470, 60)
t.agenda(cor_up=LILAS, cor_aberta=LIMA)
t.salva("agenda-xerox-b.png")
print("ok")
