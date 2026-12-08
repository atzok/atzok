"""timing.json do BASTIDOR. Sem transcrição: estima. Com transcrição (Whisper, palavras com start/end): alinha pelo texto.
Uso: python3 tempos.py falas.json timing.json [transcript.json]"""
import json, sys, re, unicodedata, difflib
F = json.load(open(sys.argv[1])); TR = json.load(open(sys.argv[3])) if len(sys.argv) > 3 else None
norm = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
pal = [{"cena": c["id"], "fala": 0, "texto": w} for c in F["cenas"] for w in c["fala"].split()]
if TR is None:
    t = 0.15
    for i, p in enumerate(pal):
        if i and p["cena"] != pal[i - 1]["cena"]: t += 0.35
        d = 0.16 + 0.045 * len(norm(p["texto"])); p["start"], p["end"] = round(t, 3), round(t + d, 3); t += d
else:
    w = TR if isinstance(TR, list) else TR.get("words") or TR["segments"]
    a, b = [norm(p["texto"]) for p in pal], [norm(x["text"]) for x in w]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    for blk in sm.get_matching_blocks():
        for k in range(blk.size): pal[blk.a + k]["start"], pal[blk.a + k]["end"] = w[blk.b + k]["start"], w[blk.b + k]["end"]
    iguais = sum(1 for p in pal if "start" in p)
    for i, p in enumerate(pal):  # interpola as que faltaram
        if "start" not in p:
            j = next((k for k in range(i + 1, len(pal)) if "start" in pal[k]), None)
            t0 = pal[i - 1]["end"] if i else 0.1; t1 = pal[j]["start"] if j is not None else t0 + 0.4
            n = (j if j is not None else i + 1) - i; p["start"] = round(t0 + (t1 - t0) * 0 / n, 3); p["end"] = round(t0 + (t1 - t0) / n, 3)
    print(f"alinhamento: {iguais}/{len(pal)} palavras iguais ao roteiro")
for i, p in enumerate(pal): p["i"] = i
cenas, ids = [], [c["id"] for c in F["cenas"]]
for k, cid in enumerate(ids):
    ps = [p for p in pal if p["cena"] == cid]
    st = 0.0 if k == 0 else round((cenas[-1]["_fim"] + ps[0]["start"]) / 2, 3)
    if k: cenas[-1]["end"] = st; cenas[-1]["dur"] = round(st - cenas[-1]["start"], 3)
    cenas.append({"id": cid, "start": st, "_fim": ps[-1]["end"]})
fim_fala = cenas[-1]["_fim"] + 0.35
cenas[-1]["end"] = round(fim_fala, 3); cenas[-1]["dur"] = round(fim_fala - cenas[-1]["start"], 3)
cenas.append({"id": "assinatura", "start": round(fim_fala, 3), "end": round(fim_fala + F["assinatura_s"], 3), "dur": F["assinatura_s"]})
for c in cenas: c.pop("_fim", None)
json.dump({"modo": "final" if TR else "estimado", "duracao_total_s": cenas[-1]["end"], "cenas": cenas, "palavras": pal},
          open(sys.argv[2], "w"), ensure_ascii=False, indent=1)
print("total", cenas[-1]["end"]); [print(c["id"], c["start"], c["end"]) for c in cenas]
