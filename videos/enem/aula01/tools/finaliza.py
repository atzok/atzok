"""Mixa os efeitos de tools/sfx.json sobre o render, normaliza a -14 LUFS e codifica.
Uso: python3 tools/finaliza.py renders/raw.mp4 renders/aula01.mp4"""
import json, pathlib, subprocess, sys, tempfile
ROOT = pathlib.Path(__file__).resolve().parent.parent
IN, OUT = sys.argv[1], sys.argv[2]
T = pathlib.Path(tempfile.mkdtemp())
R = 48000
GER = {  # tipo: (fonte lavfi, filtros, volume)
    "pop":     ("aevalsrc='sin(2*PI*(900-500*t/0.08)*t)*exp(-40*t)':s=48000:d=0.12", "", 0.35),
    "whoosh":  ("anoisesrc=d=0.45:c=pink:a=0.8:r=48000", "bandpass=f=1200:width_type=o:w=2,afade=t=in:d=0.2,afade=t=out:st=0.2:d=0.25", 0.30),
    "stamp":   ("aevalsrc='sin(2*PI*70*t)*exp(-18*t)+0.4*sin(2*PI*140*t)*exp(-25*t)':s=48000:d=0.3", "", 0.55),
    "chalk":   ("anoisesrc=d=0.5:c=white:a=0.5:r=48000", "highpass=f=2500,lowpass=f=7000,tremolo=f=22:d=0.8,afade=t=out:st=0.3:d=0.2", 0.18),
    "boing":   ("aevalsrc='sin(2*PI*(180+120*sin(2*PI*9*t))*t)*exp(-5*t)':s=48000:d=0.5", "", 0.25),
    "tick":    ("aevalsrc='sin(2*PI*2400*t)*exp(-90*t)':s=48000:d=0.06", "", 0.45),
    "ding":    ("aevalsrc='0.6*sin(2*PI*1318*t)*exp(-4*t)+0.3*sin(2*PI*2637*t)*exp(-6*t)':s=48000:d=1.0", "", 0.35),
    "clay":    ("anoisesrc=d=0.12:c=brown:a=0.9:r=48000", "bandpass=f=600:width_type=o:w=1.5,afade=t=out:d=0.12", 0.6),
    "click":   ("anoisesrc=d=0.04:c=white:a=0.9:r=48000", "highpass=f=1500,afade=t=out:st=0:d=0.04", 0.5),
    "alarm":   ("aevalsrc='0.5*sin(2*PI*880*t)*(lt(mod(t,0.25),0.12))+0.5*sin(2*PI*660*t)*(gte(mod(t,0.25),0.12))':s=48000:d=0.9", "afade=t=out:st=0.7:d=0.2", 0.22),
    "buzz":    ("aevalsrc='0.5*sgn(sin(2*PI*110*t))':s=48000:d=0.35", "lowpass=f=1200,afade=t=out:st=0.25:d=0.1", 0.22),
    "chain":   ("anoisesrc=d=0.7:c=white:a=0.6:r=48000", "bandpass=f=4000:width_type=o:w=1,tremolo=f=14:d=1,afade=t=out:st=0.4:d=0.3", 0.25),
    "scratch": ("anoisesrc=d=0.35:c=white:a=0.6:r=48000", "bandpass=f=3000:width_type=o:w=1,afade=t=out:st=0.2:d=0.15", 0.3),
    "bell":    ("aevalsrc='0.5*sin(2*PI*1568*t)*exp(-4*t)+0.25*sin(2*PI*3136*t)*exp(-6*t)+0.15*sin(2*PI*2093*t)*exp(-5*t)':s=48000:d=1.4", "", 0.35),
}
def run(a): subprocess.run(a, check=True)
for k, (src, flt, _) in GER.items():
    a = ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-f", "lavfi", "-i", src]
    if flt: a += ["-af", flt]
    run(a + ["-ac", "2", "-ar", str(R), str(T / f"{k}.wav")])
sfx = json.load(open(ROOT / "tools/sfx.json"))
# faixa de efeitos: cada tipo vira um único stream com todos os atrasos (amix por tipo)
ins, parts, labels = [], [], []
for k in GER:
    ts = [t for tp, t in sfx if tp == k]
    if not ts: continue
    base = len(ins) // 2
    for i, t in enumerate(ts):
        ins += ["-i", str(T / f"{k}.wav")]
        ms = int(max(t, 0) * 1000)
        parts.append(f"[{base + i}]adelay={ms}|{ms},volume={GER[k][2]}[{k}{i}]")
        labels.append(f"[{k}{i}]")
fc = ";".join(parts) + ";" + "".join(labels) + f"amix=inputs={len(labels)}:normalize=0[sfx]"
run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *ins, "-filter_complex", fc, "-map", "[sfx]", "-ac", "2", "-ar", str(R), str(T / "sfx.wav")])
run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", IN, "-i", str(T / "sfx.wav"), "-filter_complex",
     "[0:a]aresample=48000[a0];[a0][1:a]amix=inputs=2:normalize=0:duration=first[a]", "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "pcm_s16le", str(T / "mix.mov")])
m = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(T / "mix.mov"), "-af", "loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
j = json.loads(m[m.rindex("{"):m.rindex("}") + 1])
af = (f"loudnorm=I=-14:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}"
      f":measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000")
run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(T / "mix.mov"), "-af", af, "-c:v", "libx264", "-preset", "slow", "-b:v", "8M",
     "-maxrate", "10M", "-bufsize", "16M", "-pix_fmt", "yuv420p", "-movflags", "+faststart", "-c:a", "aac", "-b:a", "192k", OUT])
print(subprocess.run(["ffmpeg", "-hide_banner", "-i", OUT, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr[-400:])
