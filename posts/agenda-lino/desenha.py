"""Agenda Ätzøk dez/jan, versão gravura (refs do Caio, 2026-12-17).

Refs: cartas em linóleo/serigrafia (flor com rosto, figura-sol, cogumelo). O que vem delas:
cartão preto que o desenho ocupa inteiro, simetria com um eixo no meio e pares nos lados,
4 cores chapadas (vermelho, amarelo-claro, lilás, verde), detalhes cavados a goiva (cunhas
que afinam, não linhas de espessura igual), folhas em fita ondulada, rosto feliz,
chão de pedrinhas na base com formas pretas cavadas dentro, falhas brancas da tinta no preto.
Desenho original: "coqueiro do som". Palmeira com a cabeça de caixa de som e rosto, cocos,
caixinhas de som nos lados, mar com um barquinho e um peixe, duas luas, estrelas. A agenda
fica num buraco preto cavado no chão de pedrinhas (como o ovo da primeira ref).
Coordenadas em 1x (1080x1920); o desenho é feito em 2x.
Uso: python3 desenha.py -> agenda-lino.png (1080x1920)
"""
import json
import sys
import numpy as np
import cv2
from PIL import Image

sys.path.insert(0, "../agenda-xerox")
import xerox as X  # noqa: E402  (ruídos e borda áspera compartilhados)

Z, W, H = X.S, X.W, X.H
PAPEL = (248, 246, 238)
PRETO = (23, 23, 22)
VERMELHO = (236, 71, 69)
AMARELO = (238, 242, 157)
LILAS = (213, 202, 245)
VERDE = (95, 137, 99)
CX = 540

t = X.Tela(sementes=(71, 72, 73), fundo=PAPEL)
yy, xx = t.yy, t.xx
img = t.img

# ——— tremido de mão: o mesmo campo para todas as formas ———
rg = np.random.default_rng(31)


def _campo(esc, n):
    c = rg.random((int(H / esc) + 3, int(W / esc) + 3)).astype(np.float32) - 0.5
    return cv2.resize(c, (W, H), interpolation=cv2.INTER_CUBIC) * n


MX = (xx + _campo(200, 10) + _campo(30, 2.6)).astype(np.float32)
MY = (yy + _campo(200, 10) + _campo(30, 2.6)).astype(np.float32)


def treme(m):
    return cv2.remap(m, MX, MY, cv2.INTER_LINEAR, borderValue=0)


def nova():
    return np.zeros((H, W), np.uint8)


def Q(p):
    return np.round(np.asarray(p, np.float64) * Z).astype(np.int32)


def poli(m, pts):
    cv2.fillPoly(m, [Q(pts)], 255)


def disco(m, c, r, v=255):
    cv2.circle(m, tuple(int(a) for a in Q(c)), int(r * Z), v, -1)


def anel(m, c, r, w):
    cv2.circle(m, tuple(int(a) for a in Q(c)), int(r * Z), 255, int(w * Z))


def pinta(m, cor, contorno=0, espelha=True, sig=1.5):
    if espelha:
        m = np.maximum(m, m[:, ::-1])
    m = treme(m)
    if contorno:
        k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * contorno * Z + 1, 2 * contorno * Z + 1))
        img[t.aspero(cv2.dilate(m, k), sig, 0.3)] = PRETO
    d = t.aspero(m, sig, 0.3)
    img[d] = cor
    return d


def normais(c):
    g = np.gradient(c, axis=0)
    g /= np.linalg.norm(g, axis=1)[:, None] + 1e-9
    return g, np.stack([-g[:, 1], g[:, 0]], 1)


def fita(c, w):
    """faixa de largura w (por ponto) em volta da linha central c"""
    _, nn = normais(c)
    return np.r_[c + nn * w[:, None] / 2, (c - nn * w[:, None] / 2)[::-1]]


def goiva(m, a, b, w0, curva=0.0, n=24):
    """corte de goiva: cunha que nasce larga em a e termina em ponta em b, um pouco curva"""
    a, b = np.asarray(a, float), np.asarray(b, float)
    u = np.linspace(0, 1, n)[:, None]
    d = b - a
    nr = np.array([-d[1], d[0]])
    c = a + d * u + nr * curva * np.sin(np.pi * u)
    w = w0 * (1 - u[:, 0]) ** 0.9 + 0.6
    poli(m, fita(c, w))


def cub(p0, c1, c2, p3, n=160):
    u = np.linspace(0, 1, n)[:, None]
    p0, c1, c2, p3 = (np.asarray(p, float) for p in (p0, c1, c2, p3))
    return (1 - u) ** 3 * p0 + 3 * (1 - u) ** 2 * u * c1 + 3 * (1 - u) * u ** 2 * c2 + u ** 3 * p3, u[:, 0]


# ——— o cartão preto impresso no papel ———
bloco = nova()
cv2.rectangle(bloco, tuple(Q((40, 40))), tuple(Q((1040, 1880))), 255, -1)
preto = t.aspero(bloco, 2.2, 0.7)
img[preto] = PRETO

# ——— duas luas lilás nos cantos de cima, olho fechado ———
lua = nova()
disco(lua, (170, 196), 104)
disco(lua, (214, 168), 92, 0)
pinta(lua, LILAS)
olho_lua = nova()
v = np.linspace(0, 1, 20)
for k in range(1):
    goiva(olho_lua, (96, 196), (132, 214), 7, curva=0.25)
    for j in range(3):
        goiva(olho_lua, (104 + j * 11, 205 + j * 4), (98 + j * 11, 222 + j * 4), 4)
pinta(olho_lua, PRETO, sig=1.2)
boch = nova(); disco(boch, (122, 246), 9)
pinta(boch, VERMELHO, sig=1.2)

# ——— estrelas de braços finos ———
est = nova()
re = np.random.default_rng(8)
for x, y, r in [(330, 92, 22), (372, 300, 15), (70 + 22, 360, 20), (300, 640, 18), (120, 470, 14), (420, 190, 12)]:
    for xm in (x, 1080 - x + re.uniform(-6, 6)):
        n = int(re.integers(5, 8))
        rot0 = re.uniform(0, np.pi)
        for i in range(n):
            a = rot0 + i * 2 * np.pi / n
            L = r * re.uniform(0.8, 1.25)
            goiva(est, (xm, y), (xm + np.cos(a) * L, y + np.sin(a) * L), r * 0.34, curva=re.uniform(-0.12, 0.12))
pinta(est, AMARELO, espelha=False, sig=1.1)

# ——— mar lilás atrás de tudo, com ondas cavadas ———
mar = nova()
poli(mar, [(64, 1046), (1016, 1046), (1016, 1150), (64, 1150)])
pinta(mar, LILAS)
ondas = nova()
for j, y in enumerate([1066, 1094, 1122]):
    for x in np.arange(64 + (j % 2) * 22, 1016, 44):
        goiva(ondas, (x, y), (x + 34, y - 2), 7, curva=-0.3)
pinta(ondas, PRETO, espelha=False, sig=1.2)
# barquinho vermelho (lado direito) e peixe pulando (lado esquerdo): os detalhes fora do espelho
barco = nova()
poli(barco, [(668, 1052), (812, 1052), (790, 1080), (690, 1080)])
pinta(barco, VERMELHO, contorno=3, espelha=False)
vela = nova()
poli(vela, [(742, 960), (742, 1044), (690, 1044)])
poli(vela, [(750, 972), (750, 1044), (796, 1044)])
pinta(vela, AMARELO, contorno=3, espelha=False)
mastro = nova(); goiva(mastro, (746, 1050), (746, 950), 5); goiva(mastro, (700, 1066), (760, 1066), 5)
pinta(mastro, PRETO, espelha=False, sig=1.1)
peixe = nova()
c, u = cub((280, 1060), (300, 990), (370, 980), (400, 1030), 80)
w = 34 * np.sin(np.pi * np.clip(u * 1.05, 0, 1)) ** 0.7
poli(peixe, fita(c, w))
poli(peixe, [(280, 1060), (256, 1080), (262, 1046)])
pinta(peixe, VERMELHO, contorno=3, espelha=False)
det = nova()
disco(det, (382, 1004), 4)
for k in range(3):
    goiva(det, (318 + k * 16, 1012 - k * 8), (330 + k * 16, 1030 - k * 8), 6)
pinta(det, PRETO, espelha=False, sig=1.1)

# ——— tronco: amarelo, ondulando de leve, com cortes em V ———
ty0, ty1 = 600, 1160
v = np.linspace(0, 1, 80)
yt = ty1 - (ty1 - ty0) * v
xt = CX + 6 * np.sin(v * np.pi * 2.2)
hw = 44 - 14 * v + 2.5 * np.sin(v * 40)
tronco = nova()
poli(tronco, np.r_[np.stack([xt - hw, yt], 1), np.stack([xt + hw, yt], 1)[::-1]])
pinta(tronco, AMARELO, contorno=5, espelha=False)
esc = nova()
for y in np.arange(ty1 - 22, ty0 + 40, -26):
    vv = (ty1 - y) / (ty1 - ty0)
    x0 = CX + 6 * np.sin(vv * np.pi * 2.2)
    h_ = 44 - 14 * vv
    goiva(esc, (x0 - h_ - 2, y - 6), (x0 - 3, y + 10), 9, curva=0.1)
    goiva(esc, (x0 + h_ + 2, y - 6), (x0 + 3, y + 10), 9, curva=-0.1)
pinta(esc, PRETO, espelha=False, sig=1.2)

# ——— folhas de palmeira: fitas onduladas com pontas que viram, cortes de goiva na beira ———
FOLHAS = [  # p0, c1, c2, p3, largura, lado dos cortes fundos (+1/-1)
    ((520, 440), (470, 240), (330, 170), (262, 300), 58, 1),
    ((512, 470), (360, 300), (170, 300), (96, 420), 62, 1),
    ((508, 500), (330, 440), (150, 470), (104, 610), 60, 1),
    ((512, 530), (380, 580), (240, 610), (214, 760), 56, -1),
    ((520, 560), (450, 660), (330, 690), (350, 830), 50, -1),
]
for p0, c1, c2, p3, lg, lado in FOLHAS:
    c, u = cub(p0, c1, c2, p3)
    w = lg * np.minimum(1, (1 - u) / 0.38) ** 0.75 * np.minimum(1, 0.55 + u / 0.12)
    m = nova()
    poli(m, fita(c, w))
    pinta(m, VERDE, contorno=5)
    g, nn = normais(c)
    corte = nova()
    for k in range(22, 150, 9):
        for sg, fundo in ((lado, 0.62), (-lado, 0.3)):
            a = c[k] + sg * nn[k] * w[k] * 0.56
            b = c[k] + sg * nn[k] * w[k] * (0.5 - fundo) + g[k] * w[k] * 0.55
            goiva(corte, a, b, w[k] * 0.2, curva=0.08 * sg)
    pinta(corte, PRETO, sig=1.2)

# ——— cocos ———
coco = nova()
for x, y in [(CX - 44, 640), (CX + 44, 640), (CX, 664)]:
    disco(coco, (x, y), 28)
pinta(coco, VERMELHO, contorno=4)
bc = nova()
for x, y in [(CX - 44, 640), (CX, 664)]:
    goiva(bc, (x - 16, y - 2), (x - 4, y - 18), 7, curva=0.2)
pinta(bc, PRETO, sig=1.1)

# ——— a cabeça: caixa de som lilás com nervuras cavadas e o rosto no miolo ———
HX, HY = CX, 470
cab = nova(); disco(cab, (HX, HY), 150)
pinta(cab, LILAS, contorno=6)
nerv = nova()
for k in range(30):
    a = k * 2 * np.pi / 30
    goiva(nerv, (HX + np.cos(a) * 147, HY + np.sin(a) * 147), (HX + np.cos(a + 0.05) * 110, HY + np.sin(a + 0.05) * 110), 9)
pinta(nerv, PRETO, sig=1.2)
rosto = nova(); disco(rosto, (HX, HY), 96)
pinta(rosto, AMARELO, contorno=6)
# rosto do coqueiro. D = o do primeiro rascunho (olho meio fechado de íris vermelha, cílios,
# sobrancelha fina, bochecha de pontinhos, sorriso com língua). E = o enviado primeiro (olho
# vermelho arregalado: "parece que tá sofrendo"). A/B/C = os fofos ("muito fofo").
ROSTO = __import__("os").environ.get("ROSTO", "D")
if ROSTO == "D":
    ex, ey = HX - 37, HY - 11
    u = np.linspace(-1, 1, 50)
    amendoa = np.r_[np.stack([ex + 27 * u, ey - 11 * (1 - u ** 2) ** 0.75], 1),
                    np.stack([ex + 27 * u, ey + 9 * (1 - u ** 2) ** 0.75], 1)[::-1]]
    op = nova(); poli(op, amendoa)
    op = treme(np.maximum(op, op[:, ::-1]))
    k9 = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (19, 19))
    img[t.aspero(cv2.dilate(op, k9), 1.3, 0.25)] = PRETO
    dolho = t.aspero(op, 1.3, 0.25)
    img[dolho] = AMARELO
    iris = nova(); disco(iris, (ex + 1, ey + 2), 10.5)
    img[dolho & t.aspero(treme(np.maximum(iris, iris[:, ::-1])), 1.3, 0.25)] = VERMELHO
    pup = nova(); cv2.ellipse(pup, tuple(Q((ex + 1, ey + 2))), (7, 12), 0, 0, 360, 255, -1)
    img[dolho & t.aspero(treme(np.maximum(pup, pup[:, ::-1])), 1.2, 0.25)] = PRETO
    img[dolho & (yy < (ey - 0.5) * Z)] = PRETO          # pálpebra caída até o meio do olho
    fino = nova()
    goiva(fino, (ex + 26, ey - 25), (ex - 30, ey - 27), 6, curva=-0.16)   # sobrancelha fina
    for k in range(4):                                                     # cílios pra baixo
        x = ex - 18 + k * 12
        goiva(fino, (x, ey + 8), (x - 2, ey + 17), 3.5)
    pinta(fino, PRETO, sig=1.1)
    boch = nova()
    for k in range(5):
        disco(boch, (HX - 64 + (k % 3) * 8 - 8, HY + 24 + (k // 3) * 8), 3)
    pinta(boch, VERMELHO, sig=1.0)
    nb = nova()
    goiva(nb, (HX - 3, HY - 5), (HX - 8, HY + 26), 5, curva=0.05)
    goiva(nb, (HX - 9, HY + 26), (HX + 8, HY + 27), 5, curva=0.35)
    pinta(nb, PRETO, espelha=False, sig=1.1)
    boca = nova()
    u = np.linspace(-1, 1, 60)
    poli(boca, np.r_[np.stack([HX + 37 * u, HY + 46 - 4 * (1 - u ** 2) + 5 * u ** 2], 1),
                     np.stack([HX + 37 * u, HY + 46 + 23 * (1 - u ** 2) ** 0.8], 1)[::-1]])
    dboca = pinta(boca, PRETO, sig=1.1)
    labio = nova(); cv2.ellipse(labio, tuple(Q((HX, HY + 62))), (int(20 * Z), int(11 * Z)), 0, 180, 360, 255, -1)
    img[dboca & t.aspero(treme(labio), 1.0, 0.2)] = VERMELHO
elif ROSTO == "E":
    u = np.linspace(-1, 1, 50)
    ex, ey = HX - 39, HY - 14
    amendoa = np.r_[np.stack([ex + 28 * u, ey - 15 * (1 - u ** 2) ** 0.85], 1), np.stack([ex + 28 * u, ey + 12 * (1 - u ** 2) ** 0.85], 1)[::-1]]
    olho = nova(); poli(olho, amendoa)
    pinta(olho, VERMELHO, contorno=3, sig=1.2)
    fino = nova()
    disco(fino, (ex + 2, ey - 2), 8)
    goiva(fino, (ex + 20, ey - 25), (ex - 32, ey - 33), 8, curva=-0.22)
    for j in range(3):
        goiva(fino, (HX - 12 + j * 12, HY - 70), (HX - 12 + j * 12 + 1, HY - 56), 4)
    pinta(fino, PRETO, sig=1.1)
    nb = nova()
    goiva(nb, (HX - 1, HY - 6), (HX - 5, HY + 20), 6, curva=0.1)
    cv2.ellipse(nb, tuple(Q((HX - 2, HY + 25))), (int(12 * Z), int(6 * Z)), 0, 0, 360, 255, -1)
    pinta(nb, PRETO, espelha=False, sig=1.1)
    boca = nova()
    u = np.linspace(-1, 1, 60)
    poli(boca, np.r_[np.stack([HX + 38 * u, HY + 46 - 13 * u ** 2], 1),
                     np.stack([HX + 38 * u, HY + 48 + 16 * (1 - u ** 2) ** 0.8 - 11 * u ** 2], 1)[::-1]])
    pinta(boca, PRETO, sig=1.1)
    labio = nova(); cv2.ellipse(labio, tuple(Q((HX, HY + 62))), (int(16 * Z), int(7 * Z)), 0, 180, 360, 255, -1)
    pinta(labio, VERMELHO, sig=1.0)
else:
    fino = nova()
    for sx in (-1, 1):
        ex, ey = HX + sx * 38, HY - 12
        if ROSTO == "A":    # olhos fechados de riso (^ ^) com cílio no canto
            goiva(fino, (ex - sx * 24, ey + 4), (ex, ey - 9), 8, curva=0.12 * sx)
            goiva(fino, (ex + sx * 24, ey + 4), (ex, ey - 9), 8, curva=-0.12 * sx)
            goiva(fino, (ex + sx * 22, ey + 1), (ex + sx * 33, ey - 4), 4)
        elif ROSTO == "B":  # olhos fechados em transe, cílios pra baixo
            u = np.linspace(-1, 1, 30)
            poli(fino, fita(np.stack([ex + 24 * u, ey + 8 * (1 - u ** 2)], 1), 7 * (1 - u ** 2) ** 0.5 + 1.5))
            for j in (-1, 0, 1):
                goiva(fino, (ex + j * 12, ey + 6 + 2 * (j == 0)), (ex + j * 15, ey + 18), 4)
        else:               # olho bolinha com brilho e arco por cima (como o cogumelo)
            disco(fino, (ex, ey), 9)
            u = np.linspace(-1, 1, 30)
            poli(fino, fita(np.stack([ex + 22 * u, ey - 4 - 16 * (1 - u ** 2) ** 0.8], 1), 5 * (1 - u ** 2) ** 0.4 + 1))
    pinta(fino, PRETO, espelha=False, sig=1.1)
    if ROSTO == "C":
        bri = nova()
        for sx in (-1, 1):
            disco(bri, (HX + sx * 38 + 3, HY - 15), 2.6)
        pinta(bri, AMARELO, espelha=False, sig=0.9)
    boch = nova()
    for sx in (-1, 1):
        disco(boch, (HX + sx * 58, HY + 20), 13)
    pinta(boch, VERMELHO, espelha=False, sig=1.1)
    # nariz pequeno e sorriso aberto
    nb = nova()
    goiva(nb, (HX + 2, HY + 4), (HX - 6, HY + 22), 6, curva=0.25)
    pinta(nb, PRETO, espelha=False, sig=1.1)
    boca = nova()
    u = np.linspace(-1, 1, 60)
    poli(boca, np.r_[np.stack([HX + 40 * u, HY + 40 - 8 * u ** 2], 1),
                     np.stack([HX + 40 * u, HY + 41 + 28 * (1 - u ** 2) ** 0.9 - 8 * u ** 2], 1)[::-1]])
    dboca = pinta(boca, PRETO, sig=1.1)
    labio = nova(); cv2.ellipse(labio, tuple(Q((HX, HY + 66))), (int(20 * Z), int(11 * Z)), 0, 180, 360, 255, -1)
    img[dboca & t.aspero(treme(labio), 1.0, 0.2)] = VERMELHO

# ——— gaivotas amarelas sobre o mar ———
gai = nova()
for x, y, r in [(300, 880, 30), (380, 930, 20)]:
    goiva(gai, (x, y), (x - r, y - r * 0.45), r * 0.42, curva=0.25)
    goiva(gai, (x, y), (x + r, y - r * 0.45), r * 0.42, curva=-0.25)
    disco(gai, (x, y + 2), r * 0.18)
pinta(gai, AMARELO, sig=1.1)

# ——— caixinhas de som nos lados, em pé no chão ———
caixa = nova()
cv2.rectangle(caixa, tuple(Q((82, 900))), tuple(Q((216, 1146))), 255, -1)
pinta(caixa, LILAS, contorno=4)
cone = nova()
anel(cone, (149, 1066), 44, 9)
disco(cone, (149, 1066), 15)
anel(cone, (149, 952), 20, 6)
disco(cone, (149, 952), 6)
for dx, dy in [(94, 912), (204, 912), (94, 1134), (204, 1134)]:
    disco(cone, (dx, dy), 4)
goiva(cone, (118, 1030), (132, 1016), 6, curva=0.2)
pinta(cone, PRETO, sig=1.1)

# ——— chão de pedrinhas amarelas e o buraco preto da agenda ———
gx0, gy0, gx1, gy1 = 64, 1150, 1016, 1858
rp = np.random.default_rng(4)
sem = np.full((H, W), 255, np.uint8)
passo = 16 * Z
for j, y in enumerate(np.arange(gy0 * Z - passo, gy1 * Z + passo, passo * 0.87)):
    for x in np.arange(gx0 * Z - passo, gx1 * Z + passo, passo):
        px = int(x + (j % 2) * passo / 2 + rp.uniform(-0.28, 0.28) * passo)
        py = int(y + rp.uniform(-0.24, 0.24) * passo)
        if 0 <= px < W and 0 <= py < H:
            sem[py, px] = 0
_, rot = cv2.distanceTransformWithLabels(sem, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
borda = ((rot != np.roll(rot, 1, 0)) | (rot != np.roll(rot, 1, 1))).astype(np.uint8) * 255
borda = cv2.dilate(borda, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (7, 7)))
chao = nova()
cv2.rectangle(chao, tuple(Q((gx0, gy0))), tuple(Q((gx1, gy1))), 255, -1)
cel = cv2.GaussianBlur(((chao > 0) & (borda == 0)).astype(np.float32), (0, 0), 2.0) > 0.55
dchao = t.aspero(treme(chao), 1.5, 0.3)
img[dchao] = PRETO
img[dchao & treme(cel.astype(np.uint8) * 255).astype(bool)] = AMARELO
# buraco cavado: topo em arco, cantos redondos
x = np.linspace(100, 980, 120)
topo = 1215 - 66 * np.sqrt(np.clip(1 - ((x - 540) / 440) ** 2, 0, 1))
buraco = nova()
poli(buraco, np.r_[np.stack([x, topo], 1), [(980, 1800), (954, 1826), (126, 1826), (100, 1800)]])
# o pé do coqueiro desce preto e abre em raízes por cima do arco
v = np.linspace(0, 1, 40)
poli(buraco, np.r_[np.stack([CX - 40 - 70 * v ** 2, 1146 + 30 * v], 1), np.stack([CX + 40 + 70 * v ** 2, 1146 + 30 * v], 1)[::-1]])
for k, (dx, dy, onda) in enumerate([(150, 34, 6), (260, 46, 7), (370, 62, 6)]):
    c = np.stack([CX - 40 - dx * v, 1160 + dy * v ** 1.4 - 30 * v + onda * np.sin(v * np.pi * 3 + k)], 1)
    w = 15 * (1 - v) + 2
    poli(buraco, fita(c, w))
pinta(buraco, PRETO)

# ——— logo ———
t.logo(440, 130, AMARELO)

# ——— falhas brancas da tinta no preto (em manchas, como na gravura) ———
ainda_preto = preto & (np.abs(img - np.array(PRETO, np.float32)).sum(2) < 4)
falha = ainda_preto & (t.NF2 > t._q(t.NF2, 0.985)) & (t.NM + 0.3 * t.NF > 0.9)
img[falha] = np.array(PAPEL, np.float32) * 0.9
pingo = ~ainda_preto & preto & (t.NF2 < t._q(t.NF2, 0.004)) & (t.NM > 1.0)
img[pingo] = PRETO

# ——— faixa da agenda aberta, texto e riscos ———
cx = json.load(open("caixas.json"))
x, y, w, h = cx["aberta"]
m = nova(); cv2.rectangle(m, tuple(Q((x, y))), tuple(Q((x + w, y + h))), 255, -1)
pinta(m, LILAS, espelha=False)
txt = np.array(Image.open("texto.png").convert("RGBA")).astype(np.float32)
alfa = (txt[:, :, 3] > 100).astype(np.uint8) * 255
mt = t.aspero(alfa, 0.9, 0.2)
img[mt] = txt[:, :, :3][mt]
rs = np.random.default_rng(5)
for ln in cx["linhas"]:
    if not ln["foi"]:
        continue
    x, y, w, h = ln["caixa"]
    ym = y + h * 0.6
    xs = np.linspace(x - 10, x + w + 10, 60)
    ys = ym + 4 * np.sin(xs / 70 + rs.uniform(0, 6)) + (xs - x) * rs.uniform(-0.008, 0.008)
    r = nova(); cv2.polylines(r, [Q(np.stack([xs, ys], 1))], False, 255, 9)
    t.tinta(r, 1.4, 0.35, VERMELHO)

out = cv2.resize(np.clip(img, 0, 255).astype(np.uint8), (1080, 1920), interpolation=cv2.INTER_AREA)
Image.fromarray(out).save("agenda-lino.png", optimize=True)
print("ok")
