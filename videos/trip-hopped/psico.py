"""Trip Hopped (Ätzøk): vídeo psicodélico que reage às frequências da faixa. 1080x1920, 30 fps.

Ideia: gravura psicodélica. Um campo de "fase" vive num buffer com realimentação (cada quadro
é o anterior ampliado, girado e ondulado) e recebe, num emissor, a fase do momento. Cada anel
que sai do emissor é um instante da música; o campo é pintado em faixas chapadas com as 4
tintas da agenda gravura (vermelho, amarelo, lilás, verde) separadas por cortes pretos, com
borda áspera de goiva e falhas brancas no preto. Nada é degradê: tudo é tinta.

O som manda (analisa.py):
  grave e bumbo -> o zoom (os anéis correm para fora a cada batida) e o passo da fase (anéis
                   mais apertados quando bate)
  médio-grave   -> a ondulação líquida e a torção em espiral
  médio         -> o giro
  agudo         -> a aspereza das bordas e as falhas que piscam

Modos: contornos (só o campo, com emissores que dançam), coqueiro (a cabeça de caixa de som
com o rosto em transe no centro, emitindo os anéis), espectro (o espectro da faixa em roda,
espelhado em caleidoscópio, com o logo no meio).
Uso: python3 psico.py MODO --quadro N [saida.png]   (simula do início até N)
     python3 psico.py MODO --video saida.mp4 [audio]
"""
import os
import subprocess
import sys
import numpy as np
import cv2
from PIL import Image

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.dirname(os.path.dirname(AQUI))
W, H = 1080, 1920                 # saída
LW, LH = 540, 960                 # buffer de realimentação
FPS = 30

PRETO = np.array((23, 23, 22), np.float32)
PAPEL = np.array((248, 246, 238), np.float32)
VERMELHO = (236, 71, 69)
AMARELO = (238, 242, 157)
LILAS = (213, 202, 245)
VERDE = (95, 137, 99)


def hx(c):
    return tuple(int(c[i:i + 2], 16) for i in (1, 3, 5))


# ——— paletas da série: 4 tintas, o corte (o "preto" de cada uma) e o papel (falhas e tag) ———
PALETAS = {
    "gravura": (["#EC4745", "#EEF29D", "#D5CAF5", "#5F8963"], "#171716", "#F8F6EE"),
    "mare": (["#F07F5F", "#F3E2BE", "#79C7BD", "#2E6E8E"], "#0F1B26", "#F6EBD3"),
    "ferrugem": (["#C9553A", "#EBB54A", "#E6C3BA", "#7E8C5A"], "#24160F", "#F2E6D8"),
    "acido": (["#FF4FA0", "#D9F84A", "#6A5CFF", "#FF9A2E"], "#150B22", "#F6F0FF"),
    "noite": (["#5FE3D1", "#B58CFF", "#FF6F61", "#FFE56B"], "#0B0D26", "#E9F3FF"),
    "mate": (["#9CBF5E", "#F2E8C9", "#D9893F", "#3F6F5E"], "#18201A", "#F7F0DA"),
}
LARG_TINTA, LARG_CORTE = 1.0, 0.8


def faixas(paleta):
    tintas, corte, _ = PALETAS[paleta]
    f = []
    for t in tintas:
        f += [(hx(t), LARG_TINTA), (hx(corte), LARG_CORTE)]
    return f


def lut(paleta="gravura", n=2048):
    fx = faixas(paleta)
    larg = np.array([w for _, w in fx])
    bordas = np.r_[0, np.cumsum(larg)] / larg.sum()
    u = (np.arange(n) + 0.5) / n
    k = np.searchsorted(bordas, u, side="right") - 1
    return np.array([fx[j][0] for j in k], np.float32)


INICIO = (LARG_TINTA + LARG_CORTE / 2) / (4 * (LARG_TINTA + LARG_CORTE))   # meio do primeiro corte

_rg = np.random.default_rng(7)


def ruido(esc, w=W, h=H, semente=None):
    g = np.random.default_rng(semente) if semente is not None else _rg
    r = g.standard_normal((h // esc + 3, w // esc + 3)).astype(np.float32)
    r = cv2.resize(r, (w + 3 * esc, h + 3 * esc), interpolation=cv2.INTER_CUBIC)[:h, :w]
    return (r - r.mean()) / (r.std() + 1e-9)


ASPERO = 0.75 * ruido(16, semente=1) + 0.25 * ruido(6, semente=2)   # borda de goiva (ondula, não chuvisca)
FALHA_A = ruido(2, semente=3) + 0.5 * ruido(7, semente=4)            # falhas brancas no preto
FALHA_B = ruido(2, semente=5) + 0.5 * ruido(7, semente=6)

MARM = [ruido(150, LW, LH, semente=10 + j) for j in range(3)]
X, Y = np.meshgrid(np.arange(LW, dtype=np.float32), np.arange(LH, dtype=np.float32))


class Motor:
    def __init__(self, modo, a, paleta="gravura", tag=None):
        """tag: None ou (largura_px, centro_y_px) da tag Ätzøk no meio, que solta os próprios anéis"""
        self.modo, self.a = modo, a
        self.lut = lut(paleta)
        _, corte, papel = PALETAS[paleta]
        self.corte, self.papel = np.array(hx(corte), np.float32), np.array(hx(papel), np.float32)
        self.fase = INICIO                     # começa no meio de um corte preto: o cartão preto
        self.F = np.full((LH, LW), INICIO, np.float32)
        self.cx, self.cy = LW / 2, LH * (0.46 if modo == "coqueiro" else 0.5)
        self.tag = None
        if tag:
            larg, cy = tag
            self.cy = cy / 2
            self.tag = carrega_logo(larg)
            th, tw = self.tag.shape
            m = np.zeros((LH, LW), np.float32)
            pq = cv2.resize(self.tag, (tw // 2, th // 2), interpolation=cv2.INTER_AREA)
            y0, x0 = int(self.cy - th / 4), int(self.cx - tw / 4)
            m[y0:y0 + pq.shape[0], x0:x0 + pq.shape[1]] = pq
            # emissor = silhueta cheia da tag (escorridos e pingos somem dentro dela), senão os
            # detalhes finos viram rachaduras compridas na correnteza
            pts = cv2.findNonZero((m > 0.1).astype(np.uint8))
            casco = np.zeros_like(m)
            cv2.fillPoly(casco, [cv2.convexHull(pts)], 1.0, cv2.LINE_AA)
            self.tag_msk = cv2.GaussianBlur(casco, (0, 0), 3)
        if modo == "coqueiro":
            self.cabeca = Cabeca()
        if modo == "espectro":
            self.logo = carrega_logo()

    def tem(self, nome, i):
        v = self.a[nome]
        return float(v[min(i, len(v) - 1)])

    # ——— um passo da realimentação ———
    def passo(self, i):
        t = i / FPS
        sub, g, mg, m, ag, k = (self.tem(n, i) for n in ("sub", "grave", "medio_grave", "medio", "agudo", "bumbo"))
        # anéis andam para fora num passo quase constante (faixas iguais) com um pouco de perspectiva
        dr = 0.7 + 1.5 * g + 0.5 * sub + 5.0 * k
        z = 1.002 + 0.006 * k
        rot = 0.0035 * np.sin(2 * np.pi * t / 23) + 0.004 * (m - 0.5)
        tor = 0.010 * (mg - 0.4)
        amp = 0.35 + 1.1 * mg
        px, py = X - self.cx, Y - self.cy
        rr = np.sqrt(px * px + py * py) + 1e-6
        r = rr / LH
        fator = np.maximum(rr / z - dr, 0) / rr
        ang = rot + tor * r
        c, s = np.cos(ang), np.sin(ang)
        dx = amp * np.sin(2 * np.pi * (Y / LH * 2.3 + t * 0.11)) + 0.5 * amp * np.sin(2 * np.pi * (Y / LH * 5.1 - t * 0.07))
        dy = amp * np.sin(2 * np.pi * (X / LW * 1.7 - t * 0.09)) + 0.5 * amp * np.sin(2 * np.pi * (X / LW * 4.3 + t * 0.13))
        sx = (self.cx + (c * px + s * py) * fator + dx).astype(np.float32)
        sy = (self.cy + (-s * px + c * py) * fator + dy).astype(np.float32)
        self.F = cv2.remap(self.F, sx, sy, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        self.fase += 0.008 + 0.010 * g + 0.045 * k
        if self.modo == "contornos":
            w = 0.5 + 0.5 * (np.cos(t * 0.21) * MARM[0] + np.sin(t * 0.21) * MARM[1] + 0.6 * np.sin(t * 0.13) * MARM[2])
            self.F += (0.007 + 0.010 * g + 0.035 * k) * np.clip(w, 0, 1.4)
            self.F += 0.08 * (cv2.GaussianBlur(self.F, (0, 0), 5) - self.F)
            if self.tag is not None:                   # a tag solta anéis no formato dela
                e = 1 + 0.05 * k + 0.015 * g
                M = np.float32([[e, 0, self.cx * (1 - e)], [0, e, self.cy * (1 - e)]])
                msk = cv2.warpAffine(self.tag_msk, M, (LW, LH), flags=cv2.INTER_LINEAR)
                self.F += (self.fase - self.F) * msk * 0.9
            return
        msk = self.emissor(i, t, g, mg, m, ag, k)
        self.F += (self.fase - self.F) * msk

    def emissor(self, i, t, g, mg, m, ag, k):
        msk = np.zeros((LH, LW), np.float32)
        if self.modo == "contornos":
            fontes = [((0.50, 0.50), (0.10, 0.07), (0.31, 0.23)),
                      ((0.30, 0.30), (0.14, 0.10), (0.17, 0.29)),
                      ((0.70, 0.72), (0.13, 0.10), (0.23, 0.13))]
            for (x0, y0), (ax, ay), (fx, fy) in fontes:
                x = (x0 + ax * np.sin(2 * np.pi * fx * t / 4)) * LW
                y = (y0 + ay * np.cos(2 * np.pi * fy * t / 4)) * LH
                cv2.circle(msk, (int(x * 16), int(y * 16)), 3 * 16, 1.0, -1, cv2.LINE_AA, 4)
        elif self.modo == "coqueiro":
            esc = 1 + 0.06 * k + 0.02 * g
            msk = self.cabeca.silhueta(esc, self.cx, self.cy)
        elif self.modo == "espectro":
            esp = self.a["espectro"][min(i, len(self.a["espectro"]) - 1)]
            n = 48
            ang = np.linspace(0, np.pi, n)
            raio = (0.075 + 0.02 * g + 0.03 * k) * LH + 0.085 * LH * esp ** 1.3
            pts = [(self.cx + rr * np.sin(a), self.cy - rr * np.cos(a)) for a, rr in zip(ang, raio)]
            pts += [(2 * self.cx - x, y) for x, y in pts[::-1]]
            cv2.fillPoly(msk, [np.round(np.array(pts) * 16).astype(np.int32)], 1.0, cv2.LINE_AA, 4)
        return msk

    # ——— pinta o quadro ———
    def quadro(self, i):
        g, ag, k = self.tem("grave", i), self.tem("agudo", i), self.tem("bumbo", i)
        F = self.F
        if self.modo == "espectro":
            F = caleidoscopio(F, 6, self.cx, self.cy)
        Fa = cv2.resize(F, (W, H), interpolation=cv2.INTER_CUBIC)
        # borda de goiva: desloca a borda alguns pixels (proporcional à inclinação do campo,
        # assim as áreas lisas não racham)
        gx, gy = cv2.Sobel(F, cv2.CV_32F, 1, 0, ksize=3) / 8, cv2.Sobel(F, cv2.CV_32F, 0, 1, ksize=3) / 8
        incl = cv2.resize(np.sqrt(gx * gx + gy * gy), (W, H), interpolation=cv2.INTER_LINEAR) / 2
        u = Fa + ASPERO * incl * (1.6 + 2.4 * ag)
        q = self.lut[(np.mod(u, 1.0) * (len(self.lut) - 1)).astype(np.int32)]
        preto = np.abs(q - self.corte).sum(2) < 1
        falha = (FALHA_A if (i // 10) % 2 else FALHA_B) > (3.0 - 0.45 * ag)
        q[preto & falha] = self.papel * 0.92 + self.corte * 0.08
        if self.modo == "coqueiro":
            self.cabeca.poe(q, i, 1 + 0.05 * k + 0.015 * g, self.cx * 2, self.cy * 2)
        if self.modo == "espectro":
            poe_logo(q, self.logo, 1 + 0.05 * k)
        if self.tag is not None:
            poe_logo(q, self.tag, 1 + 0.05 * k + 0.015 * g, self.cy * 2, self.papel, self.corte)
        return q


def caleidoscopio(F, n, cx, cy):
    px, py = X - cx, Y - cy
    r = np.sqrt(px * px + py * py)
    a = np.arctan2(px, -py)
    w = 2 * np.pi / n
    af = np.mod(a, w)
    af = np.where(af > w / 2, w - af, af)
    return cv2.remap(F, (cx + r * np.sin(af)).astype(np.float32), (cy - r * np.cos(af)).astype(np.float32),
                     cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


# ——— a cabeça do coqueiro (da agenda gravura), com o rosto em transe ———
class Cabeca:
    ESC = 1.75

    def __init__(self):
        cache = os.path.join(AQUI, "cabeca.npz")
        if not os.path.exists(cache):
            constroi_cabeca(cache)
        d = np.load(cache)
        self.pm = {p: d["pm%d" % j] for j, p in enumerate((0.0, 0.5, 1.0))}
        self.al = {p: d["al%d" % j] for j, p in enumerate((0.0, 0.5, 1.0))}
        self.sil = d["sil"]

    def silhueta(self, esc, cx, cy):
        h, w = self.sil.shape
        s = esc * self.ESC / 2                       # a silhueta está em 1x; o buffer é meia escala
        M = np.float32([[s, 0, cx - s * w / 2], [0, s, cy - s * h / 2]])
        return cv2.warpAffine(self.sil, M, (LW, LH), flags=cv2.INTER_LINEAR)

    def poe(self, q, i, esc, cx, cy):
        p = palpebra(i)
        pm, al = self.pm[p], self.al[p]
        h, w = al.shape
        s = esc * self.ESC / 2                       # a camada está em 2x
        ang = 3.0 * np.sin(2 * np.pi * i / FPS / 7.3)
        M = cv2.getRotationMatrix2D((w / 2, h / 2), ang, s)
        M[0, 2] += cx - w / 2
        M[1, 2] += cy - h / 2
        pm = cv2.warpAffine(pm, M, (W, H), flags=cv2.INTER_LINEAR)
        al = cv2.warpAffine(al, M, (W, H), flags=cv2.INTER_LINEAR)
        q *= 1 - al[..., None]
        q += pm


def palpebra(i):
    """pisca a cada ~6 s (4 quadros: meio, fechado, fechado, meio)"""
    j = i % 187
    return {0: 0.5, 1: 1.0, 2: 1.0, 3: 0.5}.get(j - 150, 0.0)


def constroi_cabeca(destino):
    lino = os.path.join(RAIZ, "posts", "agenda-lino")
    sys.path.insert(0, os.path.join(RAIZ, "posts", "agenda-xerox"))
    sys.path.insert(0, lino)
    volta = os.getcwd()
    os.chdir(lino)
    import cartao as C
    MAG = (255, 0, 255)
    x0, y0, lado = C.HX - 170, C.HY - 170, 340
    out = {}

    def camada(desenho):
        C.tela(C.PAPEL); desenho(); a = C.img.copy()
        C.tela(MAG); desenho(); b = C.img
        alfa = (np.abs(a - b).sum(2) < 1).astype(np.float32)
        y, x = slice(2 * y0, 2 * (y0 + lado)), slice(2 * x0, 2 * (x0 + lado))   # recorte em 2x
        return (a * alfa[..., None])[y, x].copy(), alfa[y, x].copy()

    for j, p in enumerate((0.0, 0.5, 1.0)):
        pm, al = camada(lambda: (C.cabeca(), C.rosto(p)))
        out["pm%d" % j], out["al%d" % j] = pm.astype(np.float32), al.astype(np.float32)
        if j == 0:
            out["sil"] = (cv2.resize(al, (lado, lado), interpolation=cv2.INTER_AREA) > 0.5).astype(np.float32)
    os.chdir(volta)
    np.savez_compressed(destino, **out)


# ——— logo (wordmark) para o modo espectro ———
def carrega_logo(larg=300):
    im = Image.open(os.path.join(RAIZ, "videos", "apresentacao", "assets", "wordmark-branco.png")).convert("RGBA")
    al = np.asarray(im).astype(np.float32)[..., 3] / 255
    ys, xs = np.where(al > 0.02)
    al = al[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    return cv2.resize(al, (larg, int(al.shape[0] * larg / al.shape[1])), interpolation=cv2.INTER_AREA)


def poe_logo(q, al, esc, cy=H / 2, cor=AMARELO, halo_cor=PRETO):
    h, w = al.shape
    M = np.float32([[esc, 0, W / 2 - esc * w / 2], [0, esc, cy - esc * h / 2]])
    a = cv2.warpAffine(al, M, (W, H), flags=cv2.INTER_LINEAR)
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (25, 25))
    halo = cv2.GaussianBlur(cv2.dilate((a > 0.5).astype(np.float32), k), (0, 0), 0.8)    # contorno duro, de goiva
    q[:] = q * (1 - halo[..., None]) + np.asarray(halo_cor, np.float32) * halo[..., None]
    q[:] = q * (1 - a[..., None]) + np.asarray(cor, np.float32) * a[..., None]


if __name__ == "__main__":
    modo = sys.argv[1]
    a = dict(np.load(os.path.join(AQUI, "analise.npz")))
    m = Motor(modo, a)  # (paleta e tag: ver episodio.py)
    if "--quadro" in sys.argv:
        n = int(sys.argv[sys.argv.index("--quadro") + 1])
        saida = sys.argv[-1] if sys.argv[-1].endswith(".png") else "prova-%s-%04d.png" % (modo, n)
        for i in range(n + 1):
            m.passo(i)
        Image.fromarray(np.clip(m.quadro(n), 0, 255).astype(np.uint8)).save(saida)
        print("ok", saida)
    elif "--video" in sys.argv:
        saida = sys.argv[sys.argv.index("--video") + 1]
        audio = sys.argv[sys.argv.index("--video") + 2] if len(sys.argv) > sys.argv.index("--video") + 2 else None
        n = int(a["n"])
        cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (W, H),
               "-r", str(FPS), "-i", "-"]
        if audio:
            cmd += ["-i", audio, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "256k", "-shortest"]
        cmd += ["-c:v", "libx264", "-preset", "slow", "-crf", "18", "-pix_fmt", "yuv420p", "-movflags", "+faststart", saida]
        ff = subprocess.Popen(cmd, stdin=subprocess.PIPE)
        for i in range(n):
            m.passo(i)
            ff.stdin.write(np.clip(m.quadro(i), 0, 255).astype(np.uint8).tobytes())
            if i % 300 == 0:
                print(i, flush=True)
        ff.stdin.close()
        ff.wait()
        print("ok", saida)
