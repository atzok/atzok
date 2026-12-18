"""Lettering 'groovy' fiel ao FESTA NO BARCO!: a espessura varia com a altura
(pontas incham, meio afina), cantos derretidos, letras quase encostando, contorno rosa."""
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from fontvar import load
from bubble import render

def mask(txt, f, track=0, sx=1.0):
    size = f.size
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    # largura com kerning, depois tracking manual por pares
    W = int(d.textlength(txt, font=f) + track * len(txt) + size * 2); H = int(size * 2.2)
    m = Image.new("L", (W, H), 0); dd = ImageDraw.Draw(m)
    x = size; y = size * 0.3
    for i, c in enumerate(txt):
        dd.text((x, y), c, font=f, fill=255)
        pair = txt[i:i + 2]
        adv = d.textlength(pair, font=f) - (d.textlength(txt[i + 1], font=f) if i + 1 < len(txt) else 0)
        x += adv + (track if c != " " else -track * 0.5)
    if sx != 1.0:
        m = m.resize((int(W * sx), H), Image.LANCZOS)
    # linha de base e altura das maiúsculas, pelo H
    hb = f.getbbox("H", anchor="la")
    top, bot = y + hb[1], y + hb[3]
    return np.asarray(m).astype(np.float32) / 255, top, bot

def groovy(m, top, bot, r_mid=-4.0, r_end=18.0, power=2.0, soft=6.0, end_extra=0.0, tmax=1.3):
    inside = m > 0.5
    sd = ndimage.distance_transform_edt(~inside) - ndimage.distance_transform_edt(inside)  # >0 fora
    yy = np.arange(m.shape[0], dtype=np.float32)[:, None]
    mid, half = (top + bot) / 2, (bot - top) / 2
    t = np.clip(np.abs(yy - mid) / half, 0, tmax)
    r = r_mid + (r_end - r_mid) * t ** power
    g = (sd <= r).astype(np.float32)
    return ndimage.gaussian_filter(g, soft)
