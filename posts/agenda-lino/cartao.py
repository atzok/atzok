"""Agenda Ätzøk dez/jan, versão gravura: o desenho, em partes (refs do Caio, 2026-12-17).

Refs: cartas em linóleo/serigrafia (flor com rosto, figura-sol, cogumelo). O que vem delas:
cartão preto que o desenho ocupa inteiro, simetria com um eixo no meio e pares nos lados,
4 cores chapadas (vermelho, amarelo-claro, lilás, verde), detalhes cavados a goiva (cunhas
que afinam, não linhas de espessura igual), folhas em fita, chão de pedrinhas na base com
formas pretas cavadas dentro, falhas brancas da tinta no preto.
Desenho original: "coqueiro do som". Palmeira com a cabeça de caixa de som e rosto em transe
(olho meio fechado de íris vermelha, escolhido pelo Caio), cocos, caixinhas de som nos lados,
mar com barquinho e peixe, gaivotas, duas luas, estrelas. A agenda fica num buraco preto
cavado no chão de pedrinhas (como o ovo da primeira ref).

Cada parte é uma função que pinta na tela atual (`img`), para a estática (desenha.py) e para
as camadas da animação (anima.py). Coordenadas em 1x (1080x1920); o desenho é feito em 2x.
Partes com par espelhado aceitam lado=None (os dois), "e" (esquerda) ou "d" (direita).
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
HX, HY = CX, 470                       # centro da cabeça
TRONCO_Y = (600, 1160)                 # topo e pé do tronco

t = X.Tela(sementes=(71, 72, 73), fundo=PAPEL)
yy, xx = t.yy, t.xx
img = t.img


def tela(fundo=PAPEL):
    """recomeça a tela (para extrair uma camada, pinta-se em dois fundos)"""
    global img
    img = np.empty((H, W, 3), np.float32)
    img[:] = fundo
    t.img = img
    return img


# ——— tremido de mão: o mesmo campo para todas as formas ———
_rg = np.random.default_rng(31)


def _campo(esc, n):
    c = _rg.random((int(H / esc) + 3, int(W / esc) + 3)).astype(np.float32) - 0.5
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


def lado_de(m, lado):
    if lado is None:
        return np.maximum(m, m[:, ::-1])
    return m[:, ::-1].copy() if lado == "d" else m


def pinta(m, cor, contorno=0, lado=None, sig=1.5, espelha=True):
    if espelha:
        m = lado_de(m, lado)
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


# ——— geometrias fixas (sorteadas uma vez, iguais na estática e na animação) ———
_re = np.random.default_rng(8)
ESTRELAS = []   # (x, y, r, [(ângulo, comprimento, curva)])
for _x, _y, _r in [(330, 92, 22), (372, 300, 15), (92, 360, 20), (300, 640, 18), (120, 470, 14), (420, 190, 12)]:
    for _xm in (_x, 1080 - _x + _re.uniform(-6, 6)):
        _n = int(_re.integers(5, 8))
        _rot = _re.uniform(0, np.pi)
        _bracos = []
        for _i in range(_n):
            _bracos.append((_rot + _i * 2 * np.pi / _n, _r * _re.uniform(0.8, 1.25), _re.uniform(-0.12, 0.12)))
        ESTRELAS.append((_xm, _y, _r, _bracos))

FOLHAS = [  # p0, c1, c2, p3, largura, lado dos cortes fundos (+1/-1); lado esquerdo, o direito é espelho
    ((520, 440), (470, 240), (330, 170), (262, 300), 58, 1),
    ((512, 470), (360, 300), (170, 300), (96, 420), 62, 1),
    ((508, 500), (330, 440), (150, 470), (104, 610), 60, 1),
    ((512, 530), (380, 580), (240, 610), (214, 760), 56, -1),
    ((520, 560), (450, 660), (330, 690), (350, 830), 50, -1),
]
GAIVOTAS = [(300, 880, 30), (380, 930, 20)]
LUA = (170, 196)
WOOFER, TWEETER = (149, 1066), (149, 952)
BARCO_C, PEIXE_C = (740, 1060), (330, 1030)
MAR_Y = (1046, 1150)
ONDA_PASSO = 44


# ——— partes ———
def cartao():
    bloco = nova()
    cv2.rectangle(bloco, tuple(Q((40, 40))), tuple(Q((1040, 1880))), 255, -1)
    preto = t.aspero(bloco, 2.2, 0.7)
    img[preto] = PRETO
    return preto


def luas(lado=None):
    lua = nova()
    disco(lua, LUA, 104)
    disco(lua, (214, 168), 92, 0)
    pinta(lua, LILAS, lado=lado)
    olho = nova()
    goiva(olho, (96, 196), (132, 214), 7, curva=0.25)
    for j in range(3):
        goiva(olho, (104 + j * 11, 205 + j * 4), (98 + j * 11, 222 + j * 4), 4)
    pinta(olho, PRETO, lado=lado, sig=1.2)
    boch = nova(); disco(boch, (122, 246), 9)
    pinta(boch, VERMELHO, lado=lado, sig=1.2)


def estrelas(so=None):
    est = nova()
    for i, (x, y, r, bracos) in enumerate(ESTRELAS):
        if so is not None and i != so:
            continue
        for a, L, cv in bracos:
            goiva(est, (x, y), (x + np.cos(a) * L, y + np.sin(a) * L), r * 0.34, curva=cv)
    pinta(est, AMARELO, espelha=False, sig=1.1)


def mar():
    m = nova()
    poli(m, [(64, MAR_Y[0]), (1016, MAR_Y[0]), (1016, MAR_Y[1]), (64, MAR_Y[1])])
    pinta(m, LILAS)


def ondas(x_ini=64, x_fim=1016):
    m = nova()
    for j, y in enumerate([1066, 1094, 1122]):
        for x in np.arange(x_ini + (j % 2) * 22, x_fim, ONDA_PASSO):
            goiva(m, (x, y), (x + 34, y - 2), 7, curva=-0.3)
    pinta(m, PRETO, espelha=False, sig=1.2)


def barco():
    b = nova()
    poli(b, [(668, 1052), (812, 1052), (790, 1080), (690, 1080)])
    pinta(b, VERMELHO, contorno=3, espelha=False)
    vela = nova()
    poli(vela, [(742, 960), (742, 1044), (690, 1044)])
    poli(vela, [(750, 972), (750, 1044), (796, 1044)])
    pinta(vela, AMARELO, contorno=3, espelha=False)
    mastro = nova(); goiva(mastro, (746, 1050), (746, 950), 5); goiva(mastro, (700, 1066), (760, 1066), 5)
    pinta(mastro, PRETO, espelha=False, sig=1.1)


def peixe():
    p = nova()
    c, u = cub((280, 1060), (300, 990), (370, 980), (400, 1030), 80)
    w = 34 * np.sin(np.pi * np.clip(u * 1.05, 0, 1)) ** 0.7
    poli(p, fita(c, w))
    poli(p, [(280, 1060), (256, 1080), (262, 1046)])
    pinta(p, VERMELHO, contorno=3, espelha=False)
    det = nova()
    disco(det, (382, 1004), 4)
    for k in range(3):
        goiva(det, (318 + k * 16, 1012 - k * 8), (330 + k * 16, 1030 - k * 8), 6)
    pinta(det, PRETO, espelha=False, sig=1.1)


def tronco():
    ty0, ty1 = TRONCO_Y
    v = np.linspace(0, 1, 80)
    yt = ty1 - (ty1 - ty0) * v
    xt = CX + 6 * np.sin(v * np.pi * 2.2)
    hw = 44 - 14 * v + 2.5 * np.sin(v * 40)
    m = nova()
    poli(m, np.r_[np.stack([xt - hw, yt], 1), np.stack([xt + hw, yt], 1)[::-1]])
    pinta(m, AMARELO, contorno=5, espelha=False)
    esc = nova()
    for y in np.arange(ty1 - 22, ty0 + 40, -26):
        vv = (ty1 - y) / (ty1 - ty0)
        x0 = CX + 6 * np.sin(vv * np.pi * 2.2)
        h_ = 44 - 14 * vv
        goiva(esc, (x0 - h_ - 2, y - 6), (x0 - 3, y + 10), 9, curva=0.1)
        goiva(esc, (x0 + h_ + 2, y - 6), (x0 + 3, y + 10), 9, curva=-0.1)
    pinta(esc, PRETO, espelha=False, sig=1.2)


def folha(i, lado=None):
    p0, c1, c2, p3, lg, cortes = FOLHAS[i]
    c, u = cub(p0, c1, c2, p3)
    w = lg * np.minimum(1, (1 - u) / 0.38) ** 0.75 * np.minimum(1, 0.55 + u / 0.12)
    m = nova()
    poli(m, fita(c, w))
    pinta(m, VERDE, contorno=5, lado=lado)
    g, nn = normais(c)
    corte = nova()
    for k in range(22, 150, 9):
        for sg, fundo in ((cortes, 0.62), (-cortes, 0.3)):
            a = c[k] + sg * nn[k] * w[k] * 0.56
            b = c[k] + sg * nn[k] * w[k] * (0.5 - fundo) + g[k] * w[k] * 0.55
            goiva(corte, a, b, w[k] * 0.2, curva=0.08 * sg)
    pinta(corte, PRETO, lado=lado, sig=1.2)


def cocos():
    m = nova()
    for x, y in [(CX - 44, 640), (CX + 44, 640), (CX, 664)]:
        disco(m, (x, y), 28)
    pinta(m, VERMELHO, contorno=4)
    bc = nova()
    for x, y in [(CX - 44, 640), (CX, 664)]:
        goiva(bc, (x - 16, y - 2), (x - 4, y - 18), 7, curva=0.2)
    pinta(bc, PRETO, sig=1.1)


def cabeca():
    """a caixa de som lilás com nervuras cavadas (sem o rosto)"""
    cab = nova(); disco(cab, (HX, HY), 150)
    pinta(cab, LILAS, contorno=6)
    nerv = nova()
    for k in range(30):
        a = k * 2 * np.pi / 30
        goiva(nerv, (HX + np.cos(a) * 147, HY + np.sin(a) * 147), (HX + np.cos(a + 0.05) * 110, HY + np.sin(a + 0.05) * 110), 9)
    pinta(nerv, PRETO, sig=1.2)


def rosto(palpebra=0.0):
    """rosto em transe: olho meio fechado de íris vermelha, cílios, sobrancelha fina, bochecha de
    pontinhos, boca aberta com língua. palpebra 0 = como na estática, 1 = olho fechado (piscada)"""
    r = nova(); disco(r, (HX, HY), 96)
    pinta(r, AMARELO, contorno=6)
    ex, ey = HX - 37, HY - 11
    u = np.linspace(-1, 1, 50)
    amendoa = np.r_[np.stack([ex + 27 * u, ey - 11 * (1 - u ** 2) ** 0.75], 1),
                    np.stack([ex + 27 * u, ey + 9 * (1 - u ** 2) ** 0.75], 1)[::-1]]
    if palpebra >= 0.99:                                  # piscada: olho fechado vira um arco com cílios
        uu = np.linspace(-1, 1, 40)
        c = np.stack([ex + 29 * uu, ey + 1 + 8 * (1 - uu ** 2) ** 0.75], 1)
        fe = nova(); poli(fe, fita(c, 2.5 + 5 * (1 - uu ** 2) ** 0.5))
        pinta(fe, PRETO, sig=1.1)
    else:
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
        img[dolho & (yy < (ey - 0.5 + palpebra * 11) * Z)] = PRETO  # pálpebra caída (desce na piscada)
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


def gaivota(i=None, lado=None):
    m = nova()
    for k, (x, y, r) in enumerate(GAIVOTAS):
        if i is not None and k != i:
            continue
        goiva(m, (x, y), (x - r, y - r * 0.45), r * 0.42, curva=0.25)
        goiva(m, (x, y), (x + r, y - r * 0.45), r * 0.42, curva=-0.25)
        disco(m, (x, y + 2), r * 0.18)
    pinta(m, AMARELO, lado=lado, sig=1.1)


def caixas(parte=None, lado=None):
    """parte: None (tudo), "caixa" (corpo e parafusos), "woofer", "tweeter" """
    if parte in (None, "caixa"):
        c = nova()
        cv2.rectangle(c, tuple(Q((82, 900))), tuple(Q((216, 1146))), 255, -1)
        pinta(c, LILAS, contorno=4, lado=lado)
    cone = nova()
    if parte in (None, "woofer"):
        anel(cone, WOOFER, 44, 9)
        disco(cone, WOOFER, 15)
        goiva(cone, (118, 1030), (132, 1016), 6, curva=0.2)
    if parte in (None, "tweeter"):
        anel(cone, TWEETER, 20, 6)
        disco(cone, TWEETER, 6)
    if parte in (None, "caixa"):
        for dx, dy in [(94, 912), (204, 912), (94, 1134), (204, 1134)]:
            disco(cone, (dx, dy), 4)
    pinta(cone, PRETO, lado=lado, sig=1.1)


def chao():
    """chão de pedrinhas amarelas e o buraco preto da agenda, com o pé do coqueiro virando raiz"""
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
    ch = nova()
    cv2.rectangle(ch, tuple(Q((gx0, gy0))), tuple(Q((gx1, gy1))), 255, -1)
    cel = cv2.GaussianBlur(((ch > 0) & (borda == 0)).astype(np.float32), (0, 0), 2.0) > 0.55
    dchao = t.aspero(treme(ch), 1.5, 0.3)
    img[dchao] = PRETO
    img[dchao & treme(cel.astype(np.uint8) * 255).astype(bool)] = AMARELO
    x = np.linspace(100, 980, 120)
    topo = 1215 - 66 * np.sqrt(np.clip(1 - ((x - 540) / 440) ** 2, 0, 1))
    buraco = nova()
    poli(buraco, np.r_[np.stack([x, topo], 1), [(980, 1800), (954, 1826), (126, 1826), (100, 1800)]])
    v = np.linspace(0, 1, 40)
    poli(buraco, np.r_[np.stack([CX - 40 - 70 * v ** 2, 1146 + 30 * v], 1), np.stack([CX + 40 + 70 * v ** 2, 1146 + 30 * v], 1)[::-1]])
    for k, (dx, dy, onda) in enumerate([(150, 34, 6), (260, 46, 7), (370, 62, 6)]):
        c = np.stack([CX - 40 - dx * v, 1160 + dy * v ** 1.4 - 30 * v + onda * np.sin(v * np.pi * 3 + k)], 1)
        w = 15 * (1 - v) + 2
        poli(buraco, fita(c, w))
    pinta(buraco, PRETO)


def logo():
    t.logo(440, 130, AMARELO)


def falhas(onde):
    """falhas brancas da tinta (em manchas, como na gravura) e pingos pretos nas cores"""
    ainda_preto = onde & (np.abs(img - np.array(PRETO, np.float32)).sum(2) < 4)
    falha = ainda_preto & (t.NF2 > t._q(t.NF2, 0.985)) & (t.NM + 0.3 * t.NF > 0.9)
    img[falha] = np.array(PAPEL, np.float32) * 0.9
    pingo = ~ainda_preto & onde & (t.NF2 < t._q(t.NF2, 0.004)) & (t.NM > 1.0)
    img[pingo] = PRETO


def mascara_falha():
    """onde caem as falhas brancas (para pôr por cima de cada quadro da animação)"""
    return (t.NF2 > t._q(t.NF2, 0.985)) & (t.NM + 0.3 * t.NF > 0.9)


def texto():
    """faixa da agenda aberta, tipografia (texto.png) e os riscos das datas que já foram"""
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


def tudo():
    """a estática inteira, na ordem de empilhar"""
    tela()
    preto = cartao()
    luas(); estrelas(); mar(); ondas(); barco(); peixe(); tronco()
    for i in range(len(FOLHAS)):
        folha(i)
    cocos(); cabeca(); rosto(); gaivota(); caixas(); chao(); logo()
    falhas(preto)
    texto()
    return img


def salva(nome):
    out = cv2.resize(np.clip(img, 0, 255).astype(np.uint8), (1080, 1920), interpolation=cv2.INTER_AREA)
    Image.fromarray(out).save(nome, optimize=True)
