"""Textura de impressão xerox/riso para as agendas do Ätzøk (refs @redaderr).

Tudo é desenhado em 2x (2160x3840) e reduzido no fim.
"""
import json
import numpy as np
import cv2
from PIL import Image

S = 2
W, H = 1080 * S, 1920 * S
PAPEL = (251, 248, 240)
TINTA = (31, 26, 28)
LIMA = (196, 236, 74)
SALMAO = (239, 110, 90)
VERMELHO = (226, 64, 52)
ROSA = (236, 108, 162)
CEU = (150, 196, 236)
CREME = (244, 226, 186)
LILAS = (190, 160, 236)
AMARELO = (247, 228, 70)


def _ruido(escala, semente):
    r = np.random.default_rng(semente)
    n = r.random((int(H / escala) + 3, int(W / escala) + 3)).astype(np.float32)
    n = cv2.resize(n, (W, H), interpolation=cv2.INTER_CUBIC)
    a = n[::7, ::7]
    return (n - a.mean()) / a.std()


class Tela:
    def __init__(self, sementes=(1, 2, 3), fundo=PAPEL, base=None):
        """base: outra Tela cujo grão é reaproveitado (mesma textura, sem recalcular)"""
        if base is not None:
            self.NF, self.NF2, self.NM, self.NB = base.NF, base.NF2, base.NM, base.NB
            self.qB, self.yy, self.xx = base.qB, base.yy, base.xx
        else:
            self.NF = _ruido(2.6, sementes[0])
            self.NF2 = _ruido(4.6, sementes[1])
            self.NM = _ruido(14, sementes[2])
            self.NB = _ruido(7.5, sementes[0] + 50)   # manchas brancas gordas (minhocas das refs)
            self.qB = {}  # cache de quantis
            self.yy, self.xx = np.mgrid[0:H, 0:W].astype(np.float32)
        self.titulo_aspero = False
        self.img = np.empty((H, W, 3), np.float32)
        self.img[:] = fundo

    @staticmethod
    def nova():
        return np.zeros((H, W), np.uint8)

    def _q(self, campo, q):
        k = (id(campo), q)
        if k not in self.qB:
            self.qB[k] = float(np.quantile(campo[::9, ::9], q))
        return self.qB[k]

    def aspero(self, m, sig=3.0, amp=0.85):
        f = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), sig)
        return (f + amp * 0.12 * self.NM + 0.05 * self.NF) > 0.5

    def tinta(self, m, sig=1.4, amp=0.35, cor=TINTA):
        d = self.aspero(m, sig, amp)
        self.img[d] = cor
        return d

    def pinta(self, m, cor, contorno=16, brancos=0.19, pretos=0.035, manchas=None):
        if contorno:
            k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * contorno + 1, 2 * contorno + 1))
            self.img[self.aspero(cv2.dilate(m, k))] = TINTA
        d = self.aspero(m)
        self.img[d] = cor
        if manchas is not None:
            cor2, q = manchas
            self.img[d & (self.NM + 0.6 * self.NF > q)] = cor2
        if brancos:
            self.img[d & (self.NF2 > self._q(self.NF2, 1 - brancos))] = PAPEL
        if pretos:
            self.img[d & (self.NF < self._q(self.NF, pretos))] = TINTA
        return d

    def minhocas(self, d, quanto=0.12, cor=PAPEL):
        """pontinhos brancos gordos e irregulares dentro da área d"""
        lim = self._q(self.NB, 1 - quanto)
        self.img[d & (self.NB + 0.35 * self.NF > lim + 0.1)] = cor

    def entorta(self, y_ate, amp=9.0, amp_fino=2.2, semente=90):
        """treme tudo acima de y_ate como desenho à mão (deslocamento suave)"""
        rg = np.random.default_rng(semente)
        def campo(esc, n):
            c = rg.random((int(H / esc) + 3, int(W / esc) + 3)).astype(np.float32) - 0.5
            return cv2.resize(c, (W, H), interpolation=cv2.INTER_CUBIC) * n
        dx = campo(160, amp * 2) + campo(22, amp_fino * 2)
        dy = campo(160, amp * 2) + campo(22, amp_fino * 2)
        mx = (self.xx + dx).astype(np.float32)
        my = (self.yy + dy).astype(np.float32)
        torto = cv2.remap(self.img, mx, my, cv2.INTER_NEAREST, borderMode=cv2.BORDER_REPLICATE)
        self.img[:y_ate] = torto[:y_ate]

    def sombra(self, dentro, g, forca=1.0):
        self.img[dentro & (g * forca + 0.22 * self.NF > 0.62)] = TINTA

    def logo(self, largura=470, y0=70, cor=TINTA, x0=None):
        logo = Image.open("../../site/public/fotos/wordmark-preto.png").convert("RGBA")
        lh = round(logo.height * largura / logo.width)
        a = np.array(logo.resize((largura, lh), Image.LANCZOS))[:, :, 3]
        m = self.nova()
        x0 = (W - largura) // 2 if x0 is None else x0
        m[y0:y0 + lh, x0:x0 + largura] = np.where(a > 110, 255, 0)
        self.tinta(m, 1.2, 0.25, cor)

    def agenda(self, cor_up=LIMA, cor_aberta=SALMAO):
        """caixas coloridas, camada de texto e o risco na Ferve"""
        cx = json.load(open("caixas.json"))
        x, y, w, h = [v * S for v in cx["up"]]
        m = self.nova(); cv2.rectangle(m, (int(x - 14), int(y + 12)), (int(x + w + 14), int(y + h - 6)), 255, -1)
        self.pinta(m, cor_up, contorno=0, brancos=0.2, pretos=0)
        x, y, w, h = [v * S for v in cx["aberta"]]
        m = self.nova(); cv2.rectangle(m, (int(x), int(y)), (int(x + w), int(y + h)), 255, -1)
        self.pinta(m, cor_aberta, contorno=10, brancos=0.14, pretos=0.03)
        txt = np.array(Image.open("texto.png").convert("RGBA")).astype(np.float32)
        alfa = (txt[:, :, 3] > 100).astype(np.uint8) * 255
        mt = self.aspero(alfa, 0.9, 0.18)
        if self.titulo_aspero:  # o título grande ganha borda e miolo de xerox; a lista fica limpa
            faixa = np.zeros_like(mt); faixa[int(980 * S):int(1180 * S)] = True
            tit = self.aspero(alfa, 2.2, 1.0) & faixa
            mt = (mt & ~faixa) | tit
            self.img[mt] = np.where(faixa[mt][:, None], np.array(TINTA, np.float32), txt[:, :, :3][mt])
            self.minhocas(tit, 0.07)
        else:
            self.img[mt] = txt[:, :, :3][mt]
        x, y, w, h = [v * S for v in cx["ferve"]]
        ym = y + h * 0.56
        xs = np.linspace(x - 20, x + w + 20, 60)
        ys = ym + 7 * np.sin(xs / 90) + (xs - x) * -0.012
        r = self.nova(); cv2.polylines(r, [np.stack([xs, ys], 1).astype(np.int32)], False, 255, 13)
        self.tinta(r, 1.6, 0.4)

    def salva(self, nome):
        out = cv2.resize(np.clip(self.img, 0, 255).astype(np.uint8), (1080, 1920), interpolation=cv2.INTER_AREA)
        Image.fromarray(out).save(nome, optimize=True)
