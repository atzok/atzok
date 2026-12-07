"""Opção C: retrato do Caio (foto analógica do Augusto) posterizado em xerox, fundo salmão com anéis."""
import sys
import numpy as np
import cv2
from PIL import Image
from xerox import Tela, W, H, TINTA, PAPEL, CREME, CEU, SALMAO, AMARELO, LIMA

RECORTE = sys.argv[1]  # PNG com fundo transparente (recorte da foto f08)
t = Tela(sementes=(31, 32, 33))
yy, xx = t.yy, t.xx
P0, P1 = (150, 470), (2010, 1965)

painel = t.nova(); cv2.rectangle(painel, P0, P1, 255, -1)
t.pinta(painel, SALMAO, contorno=18, brancos=0.22, pretos=0.05)
miolo = t.nova(); cv2.rectangle(miolo, (P0[0] + 6, P0[1] + 6), (P1[0] - 6, P1[1] - 6), 255, -1)

# figura: limpa o resto de cortina vermelha, corta da cabeça à cintura
im = np.array(Image.open(RECORTE).convert("RGBA")).astype(np.float32)
R, G, B, A = im[..., 0], im[..., 1], im[..., 2], im[..., 3]
cortina = (R - G > 45) & (G < 95) & (B < 110)
A[cortina] = 0
ys, xs_ = np.nonzero(A > 128)
y0, y1, x0, x1 = ys.min(), ys.max(), xs_.min(), xs_.max()
y1 = y0 + int((y1 - y0) * 0.6)
fig = im[y0:y1, x0:x1]
alt = 1420
larg = int(fig.shape[1] * alt / fig.shape[0])
fig = cv2.resize(fig, (larg, alt), interpolation=cv2.INTER_AREA)
fx, fy = (W - larg) // 2, P1[1] - alt
lum = np.zeros((H, W), np.float32)
alfa = np.zeros((H, W), np.uint8)
L = (0.3 * fig[..., 0] + 0.59 * fig[..., 1] + 0.11 * fig[..., 2]).astype(np.uint8)
# contraste local: o rosto (mais escuro) ganha detalhe sem estourar a jaqueta
L = cv2.createCLAHE(clipLimit=2.6, tileGridSize=(6, 6)).apply(L).astype(np.float32) / 255
L = cv2.GaussianBlur(L, (0, 0), 2.4)
lum[fy:fy + alt, fx:fx + larg] = L
alfa[fy:fy + alt, fx:fx + larg] = np.where(fig[..., 3] > 128, 255, 0)
alfa = cv2.bitwise_and(alfa, miolo)

# halo de anéis atrás da cabeça
cab = (W // 2, fy + int(alt * 0.17))
an = t.nova()
for r in range(240, 1300, 36):
    cv2.circle(an, cab, r, 255, 9)
t.tinta(cv2.bitwise_and(an, miolo), 1.3, 0.35)

# brilhos amarelos
for (x, y, s) in [(420, 760, 44), (1760, 860, 36), (1820, 1420, 30)]:
    m = t.nova()
    pts = [[x + np.cos(i * np.pi / 4 - np.pi / 2) * (s if i % 2 == 0 else s * 0.28), y + np.sin(i * np.pi / 4 - np.pi / 2) * (s if i % 2 == 0 else s * 0.28)] for i in range(8)]
    cv2.fillPoly(m, [np.array(pts, np.int32)], 255)
    t.pinta(m, AMARELO, contorno=7, brancos=0.1, pretos=0)

# contorno preto grosso da figura
kk = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (31, 31))
contorno = t.aspero(cv2.bitwise_and(cv2.dilate(alfa, kk), miolo))
t.img[contorno] = TINTA
dentro = t.aspero(alfa, 2.0, 0.5)

# posteriza em 4 tons com transição pontilhada
Lq = lum + 0.035 * t.NM + 0.015 * t.NF
q1, q2, q3 = 0.22, 0.55, 0.92
tons = [(-9, TINTA), (q1, CEU), (q2, CREME), (q3, PAPEL)]
for lim, cor in tons:
    t.img[dentro & (Lq >= lim)] = cor
# pontinhos brancos nas cores e pretos nas transições, como nas refs
q_b = float(np.quantile(t.NF2[::9, ::9], 0.82))
t.img[dentro & (Lq > q1) & (Lq < q3) & (t.NF2 > q_b)] = PAPEL
t.img[dentro & (np.abs(Lq - q1) < 0.03) & (t.NF > 0.3)] = TINTA
t.img[dentro & (np.abs(Lq - q2) < 0.02) & (t.NF > 0.6)] = TINTA
# linhas de contorno internas (traço de desenho)
Lb = (cv2.GaussianBlur(lum, (0, 0), 3) * 255).astype(np.uint8)
bordas = cv2.Canny(Lb, 24, 60)
bordas = cv2.dilate(bordas, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
bordas[~dentro] = 0
t.tinta(bordas, 1.4, 0.4)

t.logo(470, 60)
t.agenda(cor_up=AMARELO, cor_aberta=CEU)
t.salva("agenda-xerox-c.png")
print("ok")
