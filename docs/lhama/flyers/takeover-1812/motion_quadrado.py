"""Motion quadrado (1080x1080, ~40 s, loop) do flyer aprovado.
Uso: python3 motion_quadrado.py <saida> [escala=1] [segundos=40] [fps=24]
Base: flyer final (rodada 12): t1 da rodada 10, com azeitona, data em tags cheias
e o símbolo da Lhama (lhama no arco, logo-pb sem o nome) + "LHAMA BOOKINGS" no rodapé.
Rodada 10 · variações da opção amarela (retícula + explosão de luz) com uma taça
de martini realista: vidro com fresnel nas bordas, reflexos, líquido com menisco,
azeitona com pimentão e palito. A taça é renderizada em tons de cinza e depois
impressa em retícula, junto com o resto do cartaz.
Uso: python3 martini_real.py <saida> [escala=1]"""
import sys, os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

OUT = sys.argv[1]
S = float(sys.argv[2]) if len(sys.argv) > 2 else 1
os.makedirs(OUT, exist_ok=True)
W, H = int(1080 * S), int(1080 * S)
HERE = os.path.dirname(os.path.abspath(__file__))
F_ADCA = os.path.join(HERE, "../../carrossel-onde-o-clube/Adca.ttf")
F_MONO = os.path.join(HERE, "../../carrossel-onde-o-clube/DMMono-Regular.ttf")
hx = lambda h: np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
YEL, PINK, NIGHT = hx("#EEE27A"), hx("#E679D3"), hx("#17141C")
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
X, Y = xx / S, yy / S  # coordenadas no espaço 1080x1350


def font(p, s):
    return ImageFont.truetype(p, int(s * S))


def blur(a, r):
    return np.asarray(Image.fromarray((np.clip(a, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r * S))).astype(np.float32) / 255


def sstep(e0, e1, v):
    t = np.clip((v - e0) / (e1 - e0), 0, 1)
    return t * t * (3 - 2 * t)


def screen(val, cell=9, angle=45):
    a = math.radians(angle)
    u = (xx * math.cos(a) + yy * math.sin(a)) / (cell * S) * 2 * math.pi
    v = (-xx * math.sin(a) + yy * math.cos(a)) / (cell * S) * 2 * math.pi
    t = 0.5 - 0.25 * (np.cos(u) + np.cos(v))
    return np.clip((val - t) * 9 + 0.5, 0, 1)


def spray(val, seed=5):
    n = np.random.default_rng(seed).random(val.shape).astype(np.float32)
    return (n < np.clip(val, 0, 1)).astype(np.float32)


def text(lines, anchor="mm"):
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m)
    for t, f, x, y in lines:
        d.text((x * S, y * S), t, font=f, fill=255, anchor=anchor)
    return np.asarray(m).astype(np.float32) / 255


def tags(items, x0, y, f, pad=12, gap=14, h=52):
    m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m); x = x0 * S
    for t in items:
        tw = d.textlength(t, font=f)
        box = [x, y * S, x + tw + 2 * pad * S, (y + h) * S]
        d.rounded_rectangle(box, radius=8 * S, outline=255, width=int(3 * S))
        d.text((x + pad * S, (y + h / 2) * S), t, font=f, fill=255, anchor="lm")
        x = box[2] + gap * S
    return np.asarray(m).astype(np.float32) / 255


def burst(cx, cy, k=1.0):
    r = np.sqrt((X - cx) ** 2 + ((Y - cy) / 0.55) ** 2)
    st = np.exp(-r / 330) * 1.15 + 0.7 * np.exp(-np.abs(Y - cy) / 40) * np.exp(-np.abs(X - cx) / 700)
    ang = np.arctan2(Y - cy, X - cx)
    st *= 0.8 + 0.35 * np.cos(ang * 8) ** 2
    b = np.clip(st * 1.35 * k, 0, 1)
    return np.maximum(spray(b ** 1.4 * 1.15), (b > 0.82).astype(np.float32))


def glass(cx, top, rim, depth, stem, foot, level=0.72, tilt=0.0):
    """Devolve (luminância 0..1, alfa 0..1) de uma taça de martini realista."""
    ca, sa = math.cos(tilt), math.sin(tilt)
    pivot_y = top + depth
    lx = (X - cx) * ca + (Y - pivot_y) * sa + cx          # coordenadas locais (taça "em pé")
    ly = -(X - cx) * sa + (Y - pivot_y) * ca + pivot_y
    L = np.zeros_like(X); A = np.zeros_like(X)
    ery = rim * 0.13                                       # elipse da boca
    # ---- taça (cone)
    t = (ly - top) / depth
    half = rim * (1 - t) + 9 * t
    inside = (t >= 0) & (t <= 1) & (np.abs(lx - cx) <= half)
    rim_ell = ((lx - cx) / rim) ** 2 + ((ly - top) / ery) ** 2 <= 1
    bowl = inside | rim_ell
    u = np.clip((lx - cx) / np.maximum(half, 1), -1, 1)
    fres = sstep(0.72, 1.0, np.abs(u))                     # bordas claras (vidro)
    spec1 = np.exp(-((u + 0.58) / 0.07) ** 2) * sstep(0.02, 0.2, t) * (1 - sstep(0.75, 0.95, t))
    spec2 = np.exp(-((u - 0.45) / 0.04) ** 2) * 0.55 * sstep(0.1, 0.3, t) * (1 - sstep(0.6, 0.8, t))
    gl = 0.10 + 0.55 * fres + 0.95 * spec1 + spec2
    # líquido
    yl = top + depth * (1 - level)
    hl = rim * level + 9 * (1 - level)
    surf = ((lx - cx) / hl) ** 2 + ((ly - yl) / (hl * 0.13)) ** 2
    liq = inside & ((ly > yl) | (surf <= 1))
    liq_l = 0.30 + 0.22 * (1 - u ** 2) + 0.12 * np.sin(u * 9 + t * 6) * 0.5
    liq_l += 0.35 * np.exp(-((u + 0.4) / 0.18) ** 2) * sstep(0.3, 0.7, t)   # cáustica
    meniscus = np.exp(-((np.sqrt(np.maximum(surf, 0)) - 1) / 0.05) ** 2) * (np.abs(ly - yl) < hl * 0.2)
    top_surf = (surf <= 1) * (0.55 + 0.3 * (lx - cx) / hl)
    lum = np.where(liq, np.maximum(liq_l, top_surf), gl)
    lum = np.maximum(lum, meniscus * 0.95)
    # boca: linha de luz da frente e de trás
    rd = np.sqrt(((lx - cx) / rim) ** 2 + ((ly - top) / ery) ** 2)
    rimline = np.exp(-((rd - 1) / 0.018) ** 2) * (0.55 + 0.45 * (ly > top))
    L = np.where(bowl, lum, 0); A = bowl.astype(np.float32)
    L = np.maximum(L, rimline); A = np.maximum(A, rimline)
    # ---- haste
    sw = 9 + 5 * sstep(0.85, 1.0, (ly - pivot_y) / stem)
    sx = (lx - cx) / sw
    st = (np.abs(sx) <= 1) & (ly >= pivot_y - 4) & (ly <= pivot_y + stem)
    st_l = 0.18 + 0.6 * np.exp(-((sx + 0.4) / 0.25) ** 2) + 0.4 * sstep(0.7, 1, np.abs(sx))
    L = np.where(st, st_l, L); A = np.maximum(A, st.astype(np.float32))
    # ---- pé
    fy = pivot_y + stem + 10
    fd = ((lx - cx) / foot) ** 2 + ((ly - fy) / (foot * 0.17)) ** 2
    ft = fd <= 1
    ft_l = 0.2 + 0.55 * sstep(0.75, 1, fd) + 0.5 * np.exp(-((lx - cx + foot * 0.45) / (foot * 0.12)) ** 2) * (ly < fy)
    L = np.where(ft, ft_l, L); A = np.maximum(A, ft.astype(np.float32))
    # ---- azeitona com pimentão + palito
    ox, oy, orr = cx + rim * 0.12, yl + depth * 0.26, rim * 0.15
    od = ((lx - ox) / orr) ** 2 + ((ly - oy) / (orr * 0.88)) ** 2
    ol = od <= 1
    nz = np.sqrt(np.clip(1 - od, 0, 1))
    shade = np.clip(0.25 + 0.6 * (-(lx - ox) / orr * 0.5 - (ly - oy) / orr * 0.6 + nz * 0.6), 0, 1)
    spec = np.exp(-(((lx - ox + orr * 0.35) ** 2 + (ly - oy + orr * 0.4) ** 2) / (orr * 0.16) ** 2))
    pim = ((lx - ox - orr * 0.15) / (orr * 0.34)) ** 2 + ((ly - oy + orr * 0.05) / (orr * 0.3)) ** 2 <= 1
    olive_l = np.where(pim, 0.12, 0.15 + shade * 0.85 + spec)
    olive_l = olive_l * 0.92
    L = np.where(ol, olive_l, L)
    # palito: da azeitona até acima da boca, com brilho
    px0, py0, px1, py1 = ox - orr * 0.9, oy + orr * 0.5, cx + rim * 0.8, top - rim * 0.45
    vx, vy = px1 - px0, py1 - py0; ln = math.hypot(vx, vy)
    tt = np.clip(((lx - px0) * vx + (ly - py0) * vy) / ln ** 2, 0, 1)
    dd = np.hypot(lx - (px0 + tt * vx), ly - (py0 + tt * vy))
    pick = (dd < 6) & ~(ol & (tt > 0.05) & (tt < 0.3))
    pick_l = 0.35 + 0.6 * np.exp(-((dd - 1) / 2.2) ** 2)
    L = np.where(pick, np.where(liq & pick, pick_l * 0.7, pick_l), L); A = np.maximum(A, pick.astype(np.float32))
    return np.clip(L, 0, 1), np.clip(A, 0, 1)


def photo_glass(path, cx, top, height, gamma=1.0, gain=1.15):
    """Taça a partir de foto P&B em fundo preto: luminância vira tinta e a silhueta corta a explosão."""
    from scipy import ndimage
    im = Image.open(path).convert("L")
    g = np.asarray(im).astype(np.float32) / 255
    rows = np.where(g.max(1) > 0.25)[0]; cols = np.where(g.max(0) > 0.25)[0]
    im = im.crop((max(cols[0] - 20, 0), max(rows[0] - 20, 0), min(cols[-1] + 20, im.width), min(rows[-1] + 20, im.height)))
    w = height * im.width / im.height
    im = im.resize((int(w * S), int(height * S)), Image.LANCZOS)
    a = np.asarray(im).astype(np.float32) / 255
    L = np.zeros((H, W), np.float32)
    x0, y0 = int((cx - w / 2) * S), int(top * S)
    L[y0:y0 + a.shape[0], x0:x0 + a.shape[1]] = a[:H - y0, :W - x0]
    L = np.clip((L ** gamma) * gain, 0, 1)
    sil = ndimage.binary_closing(L > 0.12, iterations=int(6 * S))
    sil = ndimage.binary_fill_holes(sil).astype(np.float32)
    return L, sil


big = lambda s: font(F_ADCA, s)
mono = font(F_MONO, 24)


def halftone_title(lines, cell=15):
    return screen(blur(text(lines), 5) * 1.08, cell=cell)



def solid_tags(items, x0, y, f, pad=14, gap=14, h=52, anchor="l"):
    """Tags cheias (tinta) com o texto vazado: devolve (fill, vazado)."""
    m = Image.new("L", (W, H), 0); k = Image.new("L", (W, H), 0)
    d, dk = ImageDraw.Draw(m), ImageDraw.Draw(k)
    ws = [d.textlength(t, font=f) + 2 * pad * S for t in items]
    x = x0 * S if anchor == "l" else x0 * S - sum(ws) - gap * S * (len(ws) - 1)
    for t, w in zip(items, ws):
        box = [x, y * S, x + w, (y + h) * S]
        d.rounded_rectangle(box, radius=8 * S, fill=255)
        dk.text((x + pad * S, (y + h / 2) * S), t, font=f, fill=255, anchor="lm")
        x += w + gap * S
    return np.asarray(m).astype(np.float32) / 255, np.asarray(k).astype(np.float32) / 255


def symbol(cx, cy, h):
    """Símbolo da Lhama (lhama no arco, traço) como máscara de tinta."""
    im = Image.open(os.path.join(HERE, "../../direcionamento/img/logo-pb.png")).convert("RGBA").crop((0, 0, 1400, 1046))
    im = im.crop(im.getbbox())
    w = h * im.width / im.height
    a = im.split()[3].resize((int(w * S), int(h * S)), Image.LANCZOS)
    m = Image.new("L", (W, H), 0); m.paste(a, (int((cx - w / 2) * S), int((cy - h / 2) * S)))
    return np.asarray(m).astype(np.float32) / 255



SECS = float(sys.argv[3]) if len(sys.argv) > 3 else 40
FPS = int(sys.argv[4]) if len(sys.argv) > 4 else 24
from scipy import ndimage
import subprocess

mono = font(F_MONO, 24)
fill1, k1 = solid_tags(["18.12", "22H"], 52, 232, font(F_MONO, 24), h=44)
fill3, k3 = solid_tags(["A ÚLTIMA DO ANO"], 1028, 232, font(F_MONO, 24), h=44, anchor="r")
fill2, k2 = solid_tags(["CARMEM BAR"], 52, 744, font(F_MONO, 24), h=44)
knock = np.clip(k1 + k2 + k3, 0, 1)
info = text([("RUA SILVA PINTO, 429", font(F_MONO, 21), 1028, 756), ("BOM RETIRO · SP", font(F_MONO, 21), 1028, 784)], "rm")
title_soft = blur(text([("LHAMA", big(228), 540, 120), ("TAKEOVER", big(150), 540, 872)]), 4)
static = np.clip(fill1 + fill2 + fill3 + info + symbol(540, 985, 74) + text([("LHAMA BOOKINGS", font(F_MONO, 19), 540, 1046)]), 0, 1)

# taça (foto) pré-impressa, e silhueta
gL, gA = photo_glass(os.path.join(HERE, "taca-foto.png"), 540, 292, 440)
gA_s = blur(gA, 1.5)
glass_ink = screen(blur(gL, 0.6) * 1.05, cell=5.5) * np.maximum(gA_s, gL)
sil_soft = blur(gA, 10)
halo_v = blur(gA, 18) * 0.6 * (1 - gA)

# explosão: geometria fixa, intensidade e grão variam
cx, cy = 540, 470
r = np.sqrt((X - cx) ** 2 + ((Y - cy) / 0.55) ** 2)
ang = np.arctan2(Y - cy, X - cx)
st_base = np.exp(-r / 300) * 1.15 + 0.7 * np.exp(-np.abs(Y - cy) / 36) * np.exp(-np.abs(X - cx) / 640)

def shift(a, dy):
    return np.roll(a, dy, 0)

GRAIN = 1 + 0.07 * np.random.default_rng(7).standard_normal((H, W, 1)).astype(np.float32)
N = int(SECS * FPS)
ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-preset", "slow", "-crf", "23", "-pix_fmt", "yuv420p", "-movflags", "+faststart",
                       os.path.join(OUT, "lhama-takeover-quadrado.mp4")], stdin=subprocess.PIPE)
TAU = 2 * math.pi
for f in range(N):
    t = f / FPS
    g = f // 6                                    # textura troca a 4 qps (stop-motion de riso)
    rng = np.random.default_rng(1000 + g)
    tq = (f // 3) * 3 / FPS                         # luz e retícula andam a 8 qps
    k = 1.0 + 0.10 * math.sin(TAU * tq / 8)        # explosão respira (8 s)
    rot = 0.06 * math.sin(TAU * tq / 20)           # raios giram de leve (20 s)
    st = st_base * (0.8 + 0.35 * np.cos((ang + rot) * 8) ** 2)
    b = np.clip(st * 1.35 * k, 0, 1)
    nb = rng.random((H, W), dtype=np.float32)
    b = np.maximum((nb < np.clip(b ** 1.4 * 1.15, 0, 1)).astype(np.float32), (b > 0.82).astype(np.float32))
    dy = int(round(5 * S * math.sin(TAU * t / 5)))   # taça flutua (5 s)
    b = b * (1 - shift(sil_soft, dy))
    halo = (rng.random((H, W), dtype=np.float32) < shift(halo_v, dy)).astype(np.float32)
    title = screen(title_soft * 1.08, cell=15, angle=45 + 4 * math.sin(TAU * tq / 10))  # pontos respiram (10 s)
    ink = np.clip(b + shift(glass_ink, dy) + halo + title + static, 0, 1) * (1 - knock)
    out = NIGHT * (1 - ink[..., None]) + YEL * ink[..., None]
    out *= GRAIN
    frame = np.clip(out, 0, 255).astype(np.uint8)
    ff.stdin.write(frame.tobytes())
    if f == 0:
        Image.fromarray(frame).save(os.path.join(OUT, "frame0.png"))
    if f % (FPS * 5) == 0:
        print(f"{t:.0f}s", flush=True)
ff.stdin.close(); ff.wait()
print("ok")
