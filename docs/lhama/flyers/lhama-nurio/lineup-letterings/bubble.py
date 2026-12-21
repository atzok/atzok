"""Lettering 'bolha' no estilo do FESTA NO BARCO!: fonte pesada inflada + contorno rosa."""
import sys, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage

YEL = (246, 232, 92); PINK = (236, 64, 182)

def mask_text(txt, font_path, size, track=0, sx=1.0):
    f = ImageFont.truetype(font_path, size)
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    ws = [d.textlength(c, font=f) for c in txt]
    W = int(sum(ws) + track * len(txt) + size * 2); H = int(size * 2.2)
    m = Image.new("L", (W, H), 0); dd = ImageDraw.Draw(m); x = size
    for c, w in zip(txt, ws):
        dd.text((x, size * 0.3), c, font=f, fill=255); x += w + track
    if sx != 1.0:
        m = m.resize((int(W * sx), H), Image.LANCZOS)
    return np.asarray(m).astype(np.float32) / 255

def bubble(m, grow, soft):
    """Infla e arredonda: distância > -grow, depois suaviza com blur + limiar."""
    inside = m > 0.5
    if grow >= 0:
        g = (ndimage.distance_transform_edt(~inside) <= grow).astype(np.float32)
    else:
        g = (ndimage.distance_transform_edt(inside) > -grow).astype(np.float32)
    g = ndimage.gaussian_filter(g, soft)
    return g

def render(m, out_w, stroke):
    """m: campo suave (0..1), limiar 0.5. Devolve RGBA com preenchimento amarelo e contorno rosa."""
    fill = m > 0.5
    dist = ndimage.distance_transform_edt(~fill)
    outer = dist <= stroke
    ys, xs = np.where(outer)
    pad = 4
    y0, y1, x0, x1 = ys.min() - pad, ys.max() + pad, xs.min() - pad, xs.max() + pad
    # antialias: usa os campos contínuos
    sd = ndimage.distance_transform_edt(fill) - ndimage.distance_transform_edt(~fill)
    a_fill = np.clip(sd + 0.5, 0, 1)
    a_out = np.clip(stroke + 0.5 + np.minimum(sd, 0), 0, 1)
    a_out = np.maximum(a_out, a_fill)
    rgb = np.zeros(m.shape + (3,), np.float32)
    for i in range(3):
        rgb[..., i] = PINK[i] * (1 - a_fill) + YEL[i] * a_fill
    rgba = np.dstack([rgb, a_out * 255]).clip(0, 255).astype(np.uint8)[y0:y1, x0:x1]
    im = Image.fromarray(rgba, "RGBA")
    return im


def mask_kern(txt, font_path, size, sx=1.0):
    """Texto inteiro com kerning da fonte (raqm/GPOS)."""
    f = ImageFont.truetype(font_path, size, layout_engine=ImageFont.Layout.RAQM)
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    w = d.textlength(txt, font=f)
    W, H = int(w + size * 2), int(size * 2.2)
    m = Image.new("L", (W, H), 0)
    ImageDraw.Draw(m).text((size, size * 0.3), txt, font=f, fill=255)
    if sx != 1.0:
        m = m.resize((int(W * sx), H), Image.LANCZOS)
    return np.asarray(m).astype(np.float32) / 255
