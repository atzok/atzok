"""Lê a faixa e tira, quadro a quadro (30 fps), o que o vídeo usa para reagir ao som.

Bandas (energia normalizada 0..1 na própria faixa, com ataque rápido e soltura lenta):
  sub 20-60 Hz · grave 60-200 · medio_grave 200-800 · medio 800-3k · agudo 3k-12k
  bumbo: pico de fluxo espectral no grave (as batidas), 1 no ataque e caindo
  espectro: 48 faixas em escala logarítmica de 40 Hz a 12 kHz (para desenhar)
Uso: python3 analisa.py FAIXA [inicio_s] [duracao_s] [saida.npz]  (padrão: analise.npz)
"""
import subprocess
import sys
import numpy as np

SR, FPS, JANELA = 22050, 30, 4096
BANDAS = {"sub": (20, 60), "grave": (60, 200), "medio_grave": (200, 800),
          "medio": (800, 3000), "agudo": (3000, 12000)}


def carrega(caminho, ini=0.0, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-ss", str(ini)] + (["-t", str(dur)] if dur else []) + \
          ["-i", caminho, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32)


def envelope(x, ataque, soltura):
    y, v = np.empty_like(x), 0.0
    for i, a in enumerate(x):
        v += (a - v) * (ataque if a > v else soltura)
        y[i] = v
    return y


def normaliza(x, baixo=5, alto=98):
    lo, hi = np.percentile(x, [baixo, alto])
    return np.clip((x - lo) / (hi - lo + 1e-9), 0, 1)


def analisa(x):
    hop = SR / FPS
    n = int(len(x) / hop)
    pad = np.pad(x, (JANELA, JANELA))
    centros = (np.arange(n) * hop + hop / 2 + JANELA).astype(int)
    idx = centros[:, None] + np.arange(-JANELA // 2, JANELA // 2)[None]
    mag = np.abs(np.fft.rfft(pad[idx] * np.hanning(JANELA).astype(np.float32), axis=1)).astype(np.float32)
    f = np.fft.rfftfreq(JANELA, 1 / SR)
    out = {}
    for nome, (a, b) in BANDAS.items():
        e = 20 * np.log10(np.sqrt((mag[:, (f >= a) & (f < b)] ** 2).mean(1)) + 1e-6)
        # por posição (rank): toda faixa usa a escala inteira do mesmo jeito, então o vídeo tem a
        # mesma densidade em qualquer música (uma faixa de grave sempre alto não "lota" a tela)
        rank = np.argsort(np.argsort(e)).astype(np.float32) / max(len(e) - 1, 1)
        out[nome] = envelope(rank, 0.7, 0.12).astype(np.float32)
    lg = np.log1p(mag[:, (f >= 40) & (f < 200)])
    fluxo = np.maximum(np.diff(lg, axis=0, prepend=lg[:1]), 0).sum(1)
    fluxo = normaliza(fluxo, 50, 99.5)
    picos = (fluxo > 0.45) & (fluxo >= np.roll(fluxo, 1)) & (fluxo >= np.roll(fluxo, -1))
    b, ult = np.zeros(n, np.float32), -99
    for i in np.where(picos)[0]:            # no máximo um bumbo a cada 8 quadros
        if i - ult >= 8:
            b[i], ult = fluxo[i], i
    out["bumbo"] = envelope(b, 1.0, 0.16).astype(np.float32)
    bordas = np.geomspace(40, 12000, 49)
    esp = np.stack([np.sqrt((mag[:, (f >= bordas[k]) & (f < bordas[k + 1])] ** 2).mean(1) + 1e-12)
                    for k in range(48)], 1)
    esp = 20 * np.log10(esp)
    esp = np.clip((esp - np.percentile(esp, 20)) / (np.percentile(esp, 99.5) - np.percentile(esp, 20)), 0, 1)
    for k in range(48):
        esp[:, k] = envelope(esp[:, k], 0.8, 0.2)
    out["espectro"] = esp.astype(np.float32)
    out["n"] = np.int32(n)
    return out


if __name__ == "__main__":
    ini = float(sys.argv[2]) if len(sys.argv) > 2 else 0.0
    dur = float(sys.argv[3]) if len(sys.argv) > 3 else None
    a = analisa(carrega(sys.argv[1], ini, dur))
    np.savez(sys.argv[4] if len(sys.argv) > 4 else "analise.npz", **a)
    print(a["n"], "quadros;", "bumbos:", int((a["bumbo"] > 0.99 * a["bumbo"].max()).sum()),
          {k: round(float(a[k].mean()), 2) for k in BANDAS})
