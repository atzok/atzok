"""ÄTZØK UNRELEASED: um episódio = uma faixa inédita, 1 min, uma paleta.

Visual: estilo A (marmorizado em gravura, psico.py modo "contornos") com a tag Ätzøk no meio
soltando os próprios anéis; texto "ÄTZØK UNRELEASED", "#00N" e o nome da faixa em tarjas
do corte com borda de goiva, dentro da área segura do Reels.
Config em episodios/NNN.json: {"n", "faixa", "inicio", "duracao", "paleta", "destaque"}, e "master": true
para masterizar o trecho antes (master.py, alvo -10,5 LUFS ou "alvo_lufs"); aí o vídeo reage ao áudio masterizado.
Uso: python3 episodio.py episodios/001.json AUDIO [--prova QUADRO] [--previa]
"""
import json
import os
import subprocess
import sys
import urllib.parse
import numpy as np
import cv2
from PIL import Image

import psico as P
import analisa as AN

AQUI = os.path.dirname(os.path.abspath(__file__))
TAG = (640, 800)                     # largura da tag e centro vertical (px)
FADE = 2.5                           # fim: o som desce nos últimos segundos


def camada_texto(cfg, papel, tinta, corte, destino):
    q = urllib.parse.urlencode({"n": cfg["n"], "faixa": cfg["faixa"], "papel": papel, "tinta": tinta})
    subprocess.run(["node", os.path.join(AQUI, "titulo.js"), q, destino], check=True, capture_output=True)
    rgba = np.asarray(Image.open(destino).convert("RGBA")).astype(np.float32) / 255
    al2 = rgba[..., 3]
    pm = cv2.resize(rgba[..., :3] * al2[..., None] * 255, (P.W, P.H), interpolation=cv2.INTER_AREA)
    al = cv2.resize(al2, (P.W, P.H), interpolation=cv2.INTER_AREA)
    # tarjas: uma por faixa horizontal de texto (linhas separadas por vazio), com folga e borda áspera
    linhas = np.where(al.max(1) > 0.05)[0]
    grupos = np.split(linhas, np.where(np.diff(linhas) > 6)[0] + 1)
    msk = np.zeros((P.H, P.W), np.float32)
    for g in grupos:
        cols = np.where(al[g[0]:g[-1] + 1].max(0) > 0.05)[0]
        cv2.rectangle(msk, (int(cols[0]) - 24, int(g[0]) - 18), (int(cols[-1]) + 24, int(g[-1]) + 18), 1.0, -1)
    rug = P.ruido(5, semente=40) * 0.6 + P.ruido(14, semente=41) * 0.4
    tarja = (cv2.GaussianBlur(msk, (0, 0), 5) + 0.10 * rug > 0.5).astype(np.float32)
    tarja = cv2.GaussianBlur(tarja, (0, 0), 0.7)
    return pm, al, tarja


def audio(src, ini, dur, destino, normaliza=True):
    """trecho com o volume acertado para -14 LUFS (só ganho, sem compressão) e o fim descendo;
    com normaliza=False (áudio já masterizado) só corta e faz as rampas"""
    if not normaliza:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ini), "-t", str(dur), "-i", src, "-af",
                        "afade=t=in:d=0.04,afade=t=out:st=%.2f:d=%.2f" % (dur - FADE, FADE),
                        "-c:a", "pcm_s24le", destino], check=True)
        return None, 0.0
    med = subprocess.run(["ffmpeg", "-hide_banner", "-ss", str(ini), "-t", str(dur), "-i", src,
                          "-af", "ebur128=framelog=quiet", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs = float([ln for ln in med.splitlines() if ln.strip().startswith("I:")][-1].split()[1])
    ganho = -14.0 - lufs
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(ini), "-t", str(dur), "-i", src, "-af",
                    "volume=%.2fdB,alimiter=limit=0.97:level=false,afade=t=in:d=0.04,afade=t=out:st=%.2f:d=%.2f"
                    % (ganho, dur - FADE, FADE), "-c:a", "pcm_s16le", destino], check=True)
    return lufs, ganho


def main():
    cfg = json.load(open(sys.argv[1]))
    src = sys.argv[2]
    nome = os.path.splitext(sys.argv[1])[0]
    ini = cfg["inicio"]
    if cfg.get("master"):
        mst = nome + "-master.wav"
        if not os.path.exists(mst):
            subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), "master.py"), src,
                            str(ini), str(cfg["duracao"]), mst, str(cfg.get("alvo_lufs", -10.5))], check=True)
        src, ini = mst, 0.0
    npz = nome + ".npz"
    if not os.path.exists(npz):
        np.savez(npz, **AN.analisa(AN.carrega(src, ini, cfg["duracao"])))
    a = dict(np.load(npz))
    tintas, corte, papel = P.PALETAS[cfg["paleta"]]
    tinta = tintas[cfg.get("destaque", 0)]
    pm, al, tarja = camada_texto(cfg, papel, tinta, corte, nome + "-texto.png")
    cor_corte = np.array(P.hx(corte), np.float32)
    m = P.Motor("contornos", a, cfg["paleta"], tag=TAG)

    def quadro(i):
        q = m.quadro(i)
        q *= 1 - tarja[..., None]
        q += cor_corte * tarja[..., None]
        q *= 1 - al[..., None]
        q += pm
        return np.clip(q, 0, 255).astype(np.uint8)

    if "--prova" in sys.argv:
        n = int(sys.argv[sys.argv.index("--prova") + 1])
        for i in range(n + 1):
            m.passo(i)
        Image.fromarray(quadro(n)).save("%s-prova-%04d.png" % (nome, n))
        print("ok prova", n)
        return
    wav = nome + "-audio.wav"
    lufs, ganho = audio(src, ini, cfg["duracao"], wav, normaliza=not cfg.get("master"))
    print("áudio masterizado" if lufs is None else "áudio: %.1f LUFS, ganho %+.1f dB" % (lufs, ganho))
    saida = "%s-%s.mp4" % (nome, cfg["paleta"])
    n = int(a["n"])
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "%dx%d" % (P.W, P.H),
                           "-r", str(P.FPS), "-i", "-", "-i", wav, "-map", "0:v", "-map", "1:a", "-c:a", "aac", "-b:a", "256k", "-aac_is", "0", "-aac_pns", "0",
                           "-shortest", "-c:v", "libx264", "-preset", "slow", "-crf", "20", "-pix_fmt", "yuv420p",
                           "-movflags", "+faststart", saida], stdin=subprocess.PIPE)
    for i in range(n):
        m.passo(i)
        ff.stdin.write(quadro(i).tobytes())
        if i % 300 == 0:
            print(i, flush=True)
    ff.stdin.close()
    ff.wait()
    if "--previa" in sys.argv:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", saida, "-vf", "scale=720:1280:flags=lanczos", "-c:v", "libx264",
                        "-preset", "slow", "-crf", "28", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "256k", "-aac_is", "0", "-aac_pns", "0",
                        "-movflags", "+faststart", saida.replace(".mp4", "-previa.mp4")], check=True)
    print("ok", saida)


if __name__ == "__main__":
    main()
