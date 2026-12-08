"""Trilha ambiente original + efeitos sonoros para um reel já renderizado.

Uso:
    python3 producao/pipeline/trilha_sfx.py <pasta 04-video/final ou animatic> [--mp4 ENTRADA] [--saida SAIDA] [--sfx PASTA]

Padrões: ENTRADA = <id do meta.json>.mp4 (ex.: reel-agencia-final.mp4), SAIDA = <id>-som.mp4,
efeitos em <pasta>/.media/audio/sfx (se não existir, usa os do reel AGÊNCIA).
Onde cada efeito entra vem da chave "sfx" do ../reel.json; sem ela, valem os eventos do reel AGÊNCIA.
Sem voz no MP4 (animatic), a trilha e os efeitos entram no mesmo nível relativo que teriam sob a voz,
sem normalizar para −14 LUFS (isso só faz sentido com a voz).

Lê timing.json e compositions/*.html da pasta (tempos das animações), gera:
- assets/trilha.wav: trilha original feita aqui em código (chiptune leve, sem licença de terceiros)
- assets/sfx-mix.wav: efeitos posicionados (tecla, tic, whoosh dos arquivos CC0 em .media/audio/sfx; "plim" 8-bit gerado aqui)
e remonta o MP4 com voz + trilha (abaixando sob a voz) + efeitos, normalizado em −14 LUFS.
"""
import argparse, json, re, subprocess, sys
from pathlib import Path
import numpy as np

SR = 48000
_ap = argparse.ArgumentParser()
_ap.add_argument("pasta", type=Path)
_ap.add_argument("--mp4", type=Path)
_ap.add_argument("--saida", type=Path)
_ap.add_argument("--sfx", type=Path)
_ap.add_argument("--eventos", type=Path, help="JSON com [[tipo, segundos, ganho], ...] (tipo: whoosh, digitacao, tic, plim, pop); substitui a chave sfx")
_args = _ap.parse_args()
PASTA = _args.pasta.resolve()
_meta = json.loads((PASTA / "meta.json").read_text()) if (PASTA / "meta.json").exists() else {"id": "reel-agencia-final"}
MP4 = (_args.mp4 or PASTA / f"{_meta['id']}.mp4").resolve()
SAIDA = (_args.saida or PASTA / f"{_meta['id']}-som.mp4").resolve()
SFX = _args.sfx or PASTA / ".media/audio/sfx"
if not SFX.exists():
    SFX = Path(__file__).resolve().parents[1] / "reels/2026-12-07-agencia/04-video/final/.media/audio/sfx"

# Eventos do reel AGÊNCIA (padrão quando o reel.json não tem a chave "sfx").
SPEC_AGENCIA = {
    "whoosh": ["time", "revelacao", "aprovar", "cta"],
    "digitacao": [["hook", r"#hk-c\d+"], ["revelacao", r"#rv-c\d+"], ["cta", r"#ct-c\d+"]],
    "tic": [["time", r"#tm-num", 0.7], ["time", r"#tm-d\d+", 0.7], ["revelacao", r"#rv-f\d+", 0.7], ["aprovar", r"#ap-selo", 0.7]],
    "plim": [["revelacao", r"#rv-ok\d+", 0.35], ["aprovar", r"#ap-ok\d+", 0.6]],
    "pop": [],
    "assinatura": 0.6,
}
_rj = PASTA.parent / "reel.json"
SPEC = (json.loads(_rj.read_text(encoding="utf-8")).get("sfx") if _rj.exists() else None) or SPEC_AGENCIA


def ler(p, dur=None):
    cmd = ["ffmpeg", "-v", "error", "-i", str(p), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]
    if dur:
        cmd[3:3] = ["-t", str(dur)]
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).copy()


def gravar(p, x):
    x = np.clip(x, -1, 1).astype(np.float32)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", str(p)],
                   input=x.tobytes(), check=True)


def env(n, a=0.005, r=0.1):
    t = np.arange(n) / SR
    e = np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / r)
    return e


def lp(x, k):  # passa-baixa de um polo
    y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x):
        acc += k * (v - acc); y[i] = acc
    return y


def nota(f, dur, forma="pulso", duty=0.25, a=0.004, r=0.15):
    n = int(dur * SR); t = np.arange(n) / SR
    fase = (f * t) % 1
    if forma == "pulso":
        w = np.where(fase < duty, 1.0, -1.0)
    else:  # triângulo
        w = 4 * np.abs(fase - 0.5) - 1
    return w * env(n, a, r)


def hz(m):
    return 440 * 2 ** ((m - 69) / 12)


# ---------- tempos ----------
tim = json.loads((PASTA / "timing.json").read_text())
cena = {c["id"]: c["start"] for c in tim["cenas"]}
DUR = tim["duracao_total_s"]


def eventos(comp, padrao):
    html = (PASTA / "compositions" / f"{comp}.html").read_text()
    out = []
    for m in re.finditer(r'tl\.(?:fromTo|set|to)\("' + padrao + r'"[^;]*?([0-9.]+)\);', html):
        out.append(cena[comp] + float(m.group(1)))
    return sorted(out)


# ---------- trilha (ambiente) ----------
# Pad suave: acordes longos (Am9, Fmaj7, Cmaj7, G6) com ataque lento, leve desafinação e um brilho alto bem baixo.
acordes = [[45, 57, 64, 67, 71], [41, 53, 60, 64, 69], [36, 48, 55, 59, 64], [43, 55, 62, 64, 71]]
PASSO = 5.0  # segundos por acorde
n = int(DUR * SR) + SR
mus = np.zeros(n)
t_all = np.arange(n) / SR
def pad(freqs, t0, dur):
    m = int((dur + 2.5) * SR); tt = np.arange(m) / SR
    e = np.minimum(1, tt / 1.8) * np.where(tt > dur, np.exp(-(tt - dur) / 1.0), 1.0)
    x = np.zeros(m)
    for k, f in enumerate(freqs):
        for det in (-0.12, 0.12):
            ff = hz(f + det * 0.1)
            x += np.sin(2 * np.pi * ff * tt + k) * (0.7 if f < 50 else 0.35)
    s0 = int(t0 * SR); x = x * e
    mus[s0:s0 + m] += x[: n - s0]
t = 0.0; i = 0
while t < DUR:
    pad(acordes[i % 4], t, PASSO); t += PASSO; i += 1
# brilho: notas altas esparsas, bem suaves
rng = np.random.default_rng(7)
for tt in np.arange(1.5, DUR - 1, 2.5):
    f = hz(rng.choice([76, 79, 81, 83, 84]))
    m = int(3 * SR); x = np.sin(2 * np.pi * f * np.arange(m) / SR) * env(m, 0.4, 0.9) * 0.08
    s0 = int(tt * SR); mus[s0:s0 + m] += x[: n - s0]
mus *= 1 + 0.15 * np.sin(2 * np.pi * 0.11 * t_all)  # respiração lenta
mus = lp(mus, 0.12)
fi = int(1.5 * SR); mus[:fi] *= np.linspace(0, 1, fi)
fo = int(2.0 * SR); mus = mus[: int(DUR * SR)]; mus[-fo:] *= np.linspace(1, 0, fo)
mus /= np.max(np.abs(mus)) + 1e-9
(PASTA / "assets").mkdir(exist_ok=True)
gravar(PASTA / "assets/trilha.wav", mus * 0.8)

# ---------- efeitos ----------
fx = np.zeros(int(DUR * SR) + SR)


def pos(x, tt, g):
    s = int(max(0, tt) * SR); x = x[: len(fx) - s]; fx[s:s + len(x)] += x * g


tecla = ler(SFX / "sfx_001.mp3"); tic = ler(SFX / "sfx_002.mp3")
whoosh = ler(SFX / "sfx_003.mp3", 0.7); whoosh *= np.linspace(1, 0, len(whoosh)) ** 1.5


def plim():
    a = nota(hz(88), 0.09, "pulso", duty=0.5, r=0.05); b2 = nota(hz(95), 0.25, "pulso", duty=0.5, r=0.08)
    out = np.zeros(len(a) + len(b2)); out[: len(a)] += a; out[len(a):] += b2
    return lp(out, 0.5) * 0.5


def digitacao(ts):
    if not ts: return
    t0, t1 = ts[0], ts[-1] + 0.06
    pos(tecla[: int((t1 - t0) * SR)] * np.linspace(1, 0.6, int((t1 - t0) * SR))[: len(tecla)], t0, 0.9)


def pop():
    m = int(0.12 * SR); t = np.arange(m) / SR
    f = 900 * np.exp(-t * 18) + 180
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * env(m, 0.002, 0.04) * 0.6


if _args.eventos:  # eventos já em segundos (ex.: vídeo 3D, sem compositions/)
    for tipo, tt, g, *resto in json.loads(_args.eventos.read_text()):
        if tipo == "digitacao": pos(tecla[: int(resto[0] * SR)] * np.linspace(1, 0.6, len(tecla[: int(resto[0] * SR)])), tt, g)
        else: pos({"whoosh": whoosh, "tic": tic}.get(tipo) if tipo in ("whoosh", "tic") else (plim() if tipo == "plim" else pop()), tt, g)
    SPEC = {"whoosh": [], "digitacao": [], "tic": [], "plim": [], "pop": [], "assinatura": SPEC.get("assinatura", 0.6)}
# trocas de cena
for c in SPEC["whoosh"]:
    pos(whoosh, cena[c] - 0.12, 0.8)
# digitação: um trecho contínuo por grupo de caracteres
for comp, padrao in SPEC["digitacao"]:
    digitacao(eventos(comp, padrao))
for comp, padrao, g in SPEC["tic"]:
    for tt in eventos(comp, padrao):
        pos(tic, tt, g)
for comp, padrao, g in SPEC["plim"]:
    for tt in eventos(comp, padrao):
        pos(plim(), tt, g)
for comp, padrao, g in SPEC.get("pop", []):
    for tt in eventos(comp, padrao):
        pos(pop(), tt, g)
if "assinatura" in cena:  # peças sem assinatura (ex.: anúncio) pulam o plim final
    pos(plim(), cena["assinatura"] + 0.15, SPEC.get("assinatura", 0.6))
fx = fx[: int(DUR * SR)]
gravar(PASTA / "assets/sfx-mix.wav", fx / (np.max(np.abs(fx)) + 1e-9) * 0.9)

# ---------- mix ----------
voz = PASTA / "voz-render.wav"
tem_voz = bool(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a", "-show_entries", "stream=index",
                               "-of", "csv=p=0", str(MP4)], capture_output=True, text=True).stdout.strip())
if tem_voz:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(MP4), "-vn", "-ac", "1", "-ar", str(SR), str(voz)], check=True)
else:  # animatic: voz em silêncio
    gravar(voz, np.zeros(int(DUR * SR)))
graf = (
    "[0:a]asplit=2[v][sc];"
    "[1:a]volume=-17dB[m];[m][sc]sidechaincompress=threshold=0.03:ratio=3:attack=20:release=350[md];"
    "[2:a]volume=-12dB[f];"
    "[v][md][f]amix=inputs=3:normalize=0:duration=first[mix]"
)
pre = PASTA / "mix-pre.wav"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(voz), "-i", str(PASTA / "assets/trilha.wav"), "-i", str(PASTA / "assets/sfx-mix.wav"),
                "-filter_complex", graf, "-map", "[mix]", str(pre)], check=True)
if not tem_voz:
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(MP4), "-i", str(pre), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), "-shortest", str(SAIDA)], check=True)
    for p in (voz, pre): p.unlink()
    print("ok (sem voz, sem normalizar)", SAIDA)
    sys.exit(0)
med = subprocess.run(["ffmpeg", "-i", str(pre), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"],
                     capture_output=True, text=True).stderr
d = json.loads(med[med.rindex("{"):med.rindex("}") + 1])
ln = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={d['input_i']}:measured_TP={d['input_tp']}:"
      f"measured_LRA={d['input_lra']}:measured_thresh={d['input_thresh']}:offset={d['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(MP4), "-i", str(pre), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                "-af", ln, "-c:a", "aac", "-b:a", "192k", "-ar", str(SR), str(SAIDA)], check=True)
for p in (voz, pre): p.unlink()
print("ok", SAIDA)
