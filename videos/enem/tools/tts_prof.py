"""Narração do Prof. Anacrônico (ElevenLabs, voz salva "Prof. Anacrônico").
Uso: python3 tools/tts_prof.py <roteiro.txt> <pasta_saida>
Gera narracao.mp3 e words.json (palavras com start/end em segundos)."""
import json, sys, base64, urllib.request
VOZ = "Rqta1OpE5KCTk1dyFBWk"
txt = open(sys.argv[1]).read().strip(); out = sys.argv[2]
body = json.dumps({"text": txt, "model_id": "eleven_multilingual_v2",
                   "voice_settings": {"stability": 0.45, "similarity_boost": 0.8, "style": 0.3, "use_speaker_boost": True, "speed": 1.12}}).encode()
r = urllib.request.Request(f"https://api.elevenlabs.io/v1/text-to-speech/{VOZ}/with-timestamps", data=body,
                           headers={"xi-api-key": "dummy", "Content-Type": "application/json"})
d = json.load(urllib.request.urlopen(r, timeout=600))
open(out + "/narracao.mp3", "wb").write(base64.b64decode(d["audio_base64"]))
a = d["alignment"]; words, cur = [], None
for c, s, e in zip(a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]):
    if c.isspace():
        if cur: words.append(cur); cur = None
        continue
    if cur is None: cur = {"text": "", "start": s, "end": e}
    cur["text"] += c; cur["end"] = e
if cur: words.append(cur)
for i, w in enumerate(words): w["start"] = round(w["start"], 3); w["end"] = round(w["end"], 3); w["id"] = f"w{i}"
json.dump(words, open(out + "/words.json", "w"), indent=0, ensure_ascii=False)
print(len(words), words[-1]["end"])
