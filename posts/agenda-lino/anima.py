"""Agenda gravura (coqueiro do som) em loop a 122 BPM, 1080x1920, 30 fps, sem som.

Pedido do Caio: "anima ele em 122 bpm, sutil mas com moving". O loop tem 64 batidas exatas
(16 compassos, 944 quadros = 31,5 s; 122,03 BPM), então emenda sem corte.
- na batida (bumbo): a caixa da cabeça e os woofers das caixinhas bombeiam, o rosto dá uma
  leve cabeçada, os cocos caem um tiquinho, as folhas dão uma vergadinha;
- no contratempo: os tweeters;
- por compasso (4 batidas): a cabeça balança, as folhas ondulam em onda, o barco boia, o peixe vira;
- a cada 2 compassos: o coqueiro inteiro verga (pé firme, topo solto);
- a cada 4 compassos: as luas embalam; o mar corre o tempo todo; gaivotas batem asa;
  as estrelas piscam em roda (uma de cada vez por batida); o rosto pisca 4 vezes;
- parado: cartão, chão de pedrinhas, buraco da agenda, texto e logo.
As camadas saem do próprio desenho (cartao.py), pintado duas vezes (papel e magenta):
onde dá igual é tinta. Mesma textura da estática.
Uso: python3 anima.py [saida.mp4] | python3 anima.py --provas PASTA
"""
import subprocess
import sys
import numpy as np
import cv2
from PIL import Image
import cartao as C

w1, h1 = 1080, 1920
FPS, BATIDAS, N = 30, 64, 944
MAGENTA = (255, 0, 255)
PRETO = np.array(C.PRETO, np.float32)


def camada(desenho):
    C.tela(C.PAPEL); desenho(); a = C.img.copy()
    C.tela(MAGENTA); desenho(); b = C.img
    alfa = (np.abs(a - b).sum(2) < 1).astype(np.float32)
    pm = cv2.resize(a * alfa[..., None], (w1, h1), interpolation=cv2.INTER_AREA)
    al = cv2.resize(alfa, (w1, h1), interpolation=cv2.INTER_AREA)
    return pm, al


class Peca:
    """camada recortada na caixa do que tem tinta (com folga para o movimento)"""

    def __init__(self, pm, al, folga=50):
        ys, xs = np.where(al > 0.003)
        self.y0, self.x0 = max(0, ys.min() - folga), max(0, xs.min() - folga)
        y1, x1 = min(h1, ys.max() + folga + 1), min(w1, xs.max() + folga + 1)
        self.pm, self.al = pm[self.y0:y1, self.x0:x1].copy(), al[self.y0:y1, self.x0:x1].copy()

    def poe(self, q, M=None, recorte=None):
        h, w = self.al.shape
        pm, al = self.pm, self.al
        if M is not None:
            Ml = M.astype(np.float64).copy()
            Ml[0, 2] += M[0, 0] * self.x0 + M[0, 1] * self.y0 - self.x0
            Ml[1, 2] += M[1, 0] * self.x0 + M[1, 1] * self.y0 - self.y0
            pm = cv2.warpAffine(pm, Ml, (w, h), flags=cv2.INTER_LINEAR, borderValue=0)
            al = cv2.warpAffine(al, Ml, (w, h), flags=cv2.INTER_LINEAR, borderValue=0)
        if recorte is not None:
            r = recorte[self.y0:self.y0 + h, self.x0:self.x0 + w]
            pm, al = pm * r[..., None], al * r
        reg = q[self.y0:self.y0 + h, self.x0:self.x0 + w]
        reg *= 1 - al[..., None]
        reg += pm


def M_(centro=(0, 0), ang=0.0, esc=1.0, dx=0.0, dy=0.0, sx=None, sy=None):
    """rotação/escala em volta de centro, depois desloca; sx/sy = escala separada (asa)"""
    if sx is not None or sy is not None:
        cx, cy = centro
        sx, sy = sx or 1.0, sy or 1.0
        return np.array([[sx, 0, cx - sx * cx + dx], [0, sy, cy - sy * cy + dy]], np.float64)
    M = cv2.getRotationMatrix2D((float(centro[0]), float(centro[1])), ang, esc)
    M[0, 2] += dx; M[1, 2] += dy
    return M


def espelho(p):
    return (1080 - p[0], p[1])


# ——— camadas ———
print("camadas…", flush=True)
C.tela(C.PAPEL); C.cartao(); C.mar()
FUNDO = cv2.resize(C.img, (w1, h1), interpolation=cv2.INTER_AREA)
MAR_AL = camada(C.mar)[1]
LUAS = {l: Peca(*camada(lambda l=l: C.luas(l))) for l in "ed"}
ESTRELAS = [Peca(*camada(lambda i=i: C.estrelas(i)), folga=30) for i in range(len(C.ESTRELAS))]
ONDAS = Peca(*camada(lambda: C.ondas(64 - 3 * C.ONDA_PASSO, 1016 + 2 * C.ONDA_PASSO)), folga=0)
BARCO = Peca(*camada(C.barco))
PEIXE = Peca(*camada(C.peixe))
TRONCO = Peca(*camada(C.tronco), folga=20)
FOLHAS = [{l: Peca(*camada(lambda i=i, l=l: C.folha(i, l))) for l in "ed"} for i in range(len(C.FOLHAS))]
COCOS = Peca(*camada(C.cocos))
CABECA = Peca(*camada(C.cabeca))
ROSTOS = {p: Peca(*camada(lambda p=p: C.rosto(p))) for p in (0.0, 0.5, 1.0)}
GAIVOTAS = [(i, l, Peca(*camada(lambda i=i, l=l: C.gaivota(i, l)), folga=40)) for i in range(len(C.GAIVOTAS)) for l in "ed"]
CAIXAS = Peca(*camada(lambda: C.caixas("caixa")), folga=4)
WOOFER = {l: Peca(*camada(lambda l=l: C.caixas("woofer", l)), folga=20) for l in "ed"}
TWEETER = {l: Peca(*camada(lambda l=l: C.caixas("tweeter", l)), folga=20) for l in "ed"}


def _frente():
    C.chao(); C.logo()
    ap = (np.abs(C.img - PRETO).sum(2) < 4)
    C.img[ap & C.mascara_falha()] = np.array(C.PAPEL, np.float32) * 0.9
    C.texto()


FRENTE = Peca(*camada(_frente), folga=0)
C.tela(C.PAPEL)
FALHA = cv2.resize(C.mascara_falha().astype(np.float32), (w1, h1), interpolation=cv2.INTER_AREA)
PAPEL_F = np.array(C.PAPEL, np.float32) * 0.9

# grade para vergar o tronco
_th, _tw = TRONCO.al.shape
_ty = (np.arange(_th, dtype=np.float32) + TRONCO.y0)[:, None]
ALTURA = (np.clip((C.TRONCO_Y[1] - _ty) / (C.TRONCO_Y[1] - C.TRONCO_Y[0]), 0, 1) ** 1.6).astype(np.float32)
GX = np.tile(np.arange(_tw, dtype=np.float32)[None, :], (_th, 1))
GY = np.tile(np.arange(_th, dtype=np.float32)[:, None], (1, _tw))

PISCADAS = [7.0, 23.5, 39.0, 55.5]       # em batidas


def bumbo(b, atraso=0.0):
    return np.exp(-5.5 * ((b - atraso) % 1.0))


def onda(b, periodo, fase=0.0):
    return np.sin(2 * np.pi * b / periodo + fase)


def palpebra(i):
    for pb in PISCADAS:
        k = i - round(pb * N / BATIDAS)
        if 0 <= k < 4:
            return (0.5, 1.0, 1.0, 0.5)[k]
    return 0.0


def quadro(i):
    b = BATIDAS * i / N
    k = bumbo(b)
    q = FUNDO.copy()
    # luas embalam (4 compassos), espelhadas
    for l, s in (("e", 1), ("d", -1)):
        c = C.LUA if l == "e" else espelho(C.LUA)
        LUAS[l].poe(q, M_(c, s * 4 * onda(b, 16), dy=3 * onda(b, 16, np.pi / 2)))
    # estrelas piscam em roda: uma por batida
    for j, e in enumerate(ESTRELAS):
        x, y = C.ESTRELAS[j][:2]
        brilho = 0.38 * k if int(b) % 4 == j % 4 else 0.0
        e.poe(q, M_((x, y), 6 * onda(b, 16, j), 1 + brilho))
    # mar corre (1 onda a cada 4 compassos de distância… 44 px por 16 batidas) e sobe e desce
    dx = (C.ONDA_PASSO * b / 16) % C.ONDA_PASSO
    ONDAS.poe(q, M_(dx=dx, dy=1.5 * onda(b, 2)), recorte=MAR_AL)
    BARCO.poe(q, M_(C.BARCO_C, 3.5 * onda(b, 4), dy=2.5 * onda(b, 4, np.pi / 2)))
    PEIXE.poe(q, M_(C.PEIXE_C, 7 * onda(b, 4, np.pi), dy=-4 * onda(b, 4, np.pi * 1.5)))
    # o coqueiro verga (2 compassos): pé firme, topo solto
    A = 5 * onda(b, 8)
    mx = (GX - np.float32(A) * ALTURA).astype(np.float32)
    pm = cv2.remap(TRONCO.pm, mx, GY, cv2.INTER_LINEAR, borderValue=0)
    al = cv2.remap(TRONCO.al, mx, GY, cv2.INTER_LINEAR, borderValue=0)
    reg = q[TRONCO.y0:TRONCO.y0 + _th, TRONCO.x0:TRONCO.x0 + _tw]
    reg *= 1 - al[..., None]; reg += pm
    # folhas: onda que passa de folha em folha (1 compasso) + vergadinha no bumbo
    for n_, par in enumerate(FOLHAS):
        p0 = C.FOLHAS[n_][0]
        for l, s in (("e", 1), ("d", -1)):
            c = p0 if l == "e" else espelho(p0)
            ang = s * (2.6 * onda(b, 4, -n_ * 0.55 + (0.3 if l == "d" else 0)) + 1.3 * k)
            par[l].poe(q, M_(c, ang, dx=A))
    COCOS.poe(q, M_(dx=A, dy=2.2 * k))
    # cabeça: bombeia no bumbo e balança por compasso
    th = 2.2 * onda(b, 4, np.pi / 3)
    CABECA.poe(q, M_((C.HX, C.HY), th, 1 + 0.032 * k, dx=A))
    ROSTOS[palpebra(i)].poe(q, M_((C.HX, C.HY), th * 1.4, 1 + 0.012 * k, dx=A, dy=1.6 * k))
    # gaivotas batem asa (2 batidas) e passeiam
    for j, (g, l, p) in enumerate(GAIVOTAS):
        x, y, r = C.GAIVOTAS[g]
        c = (x, y) if l == "e" else espelho((x, y))
        s = 1 if l == "e" else -1
        asa = 0.78 + 0.22 * onda(b, 2, j * 1.7)
        p.poe(q, M_(c, sx=1.0, sy=asa, dx=s * 7 * onda(b, 16, j), dy=4 * onda(b, 8, j * 0.9)))
    # caixinhas: woofer no bumbo, tweeter no contratempo
    CAIXAS.poe(q)
    for l in "ed":
        cw = C.WOOFER if l == "e" else espelho(C.WOOFER)
        ct = C.TWEETER if l == "e" else espelho(C.TWEETER)
        WOOFER[l].poe(q, M_(cw, 0, 1 + 0.075 * k))
        TWEETER[l].poe(q, M_(ct, 0, 1 + 0.06 * bumbo(b, 0.5)))
    # falhas brancas da tinta onde ficou preto (fixas, como o papel)
    preto = (np.abs(q - PRETO).sum(2) < 12).astype(np.float32) * FALHA
    q += (PAPEL_F - q) * preto[..., None]
    FRENTE.poe(q)
    return np.clip(q, 0, 255).astype(np.uint8)


if __name__ == "__main__":
    if "--provas" in sys.argv:  # quadros soltos para conferir: --provas PASTA
        pasta = sys.argv[sys.argv.index("--provas") + 1]
        for bb in (0, 0.12, 1.5, 2.0, 7.03, 12.0):
            i = int(round(bb * N / BATIDAS))
            Image.fromarray(quadro(i)).save(f"{pasta}/prova-lino-{bb:05.2f}.png")
        print("provas ok")
        sys.exit()
    saida = sys.argv[1] if len(sys.argv) > 1 else "agenda-lino-loop.mp4"
    print("renderizando", N, "quadros", flush=True)
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w1}x{h1}", "-r", str(FPS), "-i", "-",
                           "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", saida],
                          stdin=subprocess.PIPE)
    for i in range(N):
        ff.stdin.write(quadro(i).tobytes())
        if i % 100 == 0:
            print(i, flush=True)
    ff.stdin.close(); ff.wait()
    print("ok", saida)
