"""Narração por blocos (voz Prof. Anacrônico) + montagem com pausas.
Gera assets/audio/narracao.mp3, assets/audio/words.json (tempos absolutos) e tools/secoes.json."""
import json, base64, urllib.request, subprocess, pathlib
ROOT = pathlib.Path(__file__).resolve().parent.parent
VOZ = "Rqta1OpE5KCTk1dyFBWk"
SEG = ROOT / "assets/audio/seg"; SEG.mkdir(exist_ok=True)
rot = json.load(open(ROOT / "roteiro.json"))
# pausa ANTES de cada bloco (s)
PAUSA = {"gancho": 0.25, "vinheta": 0.9, "crise": 1.4, "tres": 0.6, "funciona": 0.6, "anota": 0.5, "fora": 0.6,
         "pegadinha": 0.6, "questao": 0.6, "resposta": 6.2, "resumo": 0.7, "proxima": 0.5}
def tts(i, nome, txt):
    mp3 = SEG / f"{i:02d}-{nome}.mp3"; wj = SEG / f"{i:02d}-{nome}.json"
    if mp3.exists() and wj.exists(): return json.load(open(wj))
    prev = rot[i-1][1] if i else ""; nxt = rot[i+1][1] if i + 1 < len(rot) else ""
    body = json.dumps({"text": txt, "model_id": "eleven_multilingual_v2", "previous_text": prev, "next_text": nxt,
        "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True, "speed": 1.12}}).encode()
    r = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOZ}/with-timestamps", data=body,
                               headers={"xi-api-key": "dummy", "Content-Type": "application/json"})
    d = json.load(urllib.request.urlopen(r, timeout=600))
    mp3.write_bytes(base64.b64decode(d["audio_base64"]))
    a = d["alignment"]; words, cur = [], None
    for c, s, e in zip(a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]):
        if c.isspace():
            if cur: words.append(cur); cur = None
            continue
        if cur is None: cur = {"text": "", "start": s, "end": e}
        cur["text"] += c; cur["end"] = e
    if cur: words.append(cur)
    json.dump(words, open(wj, "w"), ensure_ascii=False); return words
def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)]))
t = 0; allw = []; sec = []; parts = []
for i, (nome, txt) in enumerate(rot):
    w = tts(i, nome, txt); t += PAUSA[nome]
    mp3 = SEG / f"{i:02d}-{nome}.mp3"; d = dur(mp3)
    sec.append({"nome": nome, "ini": round(t, 3), "fim": round(t + w[-1]["end"], 3), "dur_audio": round(d, 3)})
    for x in w: allw.append({"text": x["text"], "start": round(t + x["start"], 3), "end": round(t + x["end"], 3), "sec": nome})
    parts.append((round(t, 3), mp3)); t += d
# monta com adelay
inp = sum([["-i", str(p)] for _, p in parts], [])
fc = "".join(f"[{k}]adelay={int(s*1000)}|{int(s*1000)}[a{k}];" for k, (s, _) in enumerate(parts))
fc += "".join(f"[a{k}]" for k in range(len(parts))) + f"amix=inputs={len(parts)}:normalize=0[o]"
subprocess.run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", *inp, "-filter_complex", fc, "-map", "[o]", "-ar", "44100", "-b:a", "192k", str(ROOT / "assets/audio/narracao.mp3")], check=True)
json.dump(allw, open(ROOT / "assets/audio/words.json", "w"), indent=0, ensure_ascii=False)
json.dump(sec, open(ROOT / "tools/secoes.json", "w"), indent=1, ensure_ascii=False)
for s in sec: print(s)
print("total", round(t, 2))
