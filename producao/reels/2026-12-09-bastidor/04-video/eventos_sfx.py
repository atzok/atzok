"""Eventos de efeito do BASTIDOR (mesmos tempos do anim.html). Uso: python3 eventos_sfx.py timing.json eventos.json"""
import json, sys, re, unicodedata
tm = json.load(open(sys.argv[1])); C = {c["id"]: c for c in tm["cenas"]}; P = tm["palavras"]
norm = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
def pw(c, t):
    l = [p for p in P if p["cena"] == c and norm(p["texto"]) == norm(t)]; return l[0]["start"] if l else C[c]["start"]
ev = [["tic", C[c]["start"], 0.35] for c in ["s2", "s3", "s4", "s5", "s6", "s7", "s8", "assinatura"]]
ev += [["pop", pw("s1", "video"), 0.7]]
s2 = [p for p in P if p["cena"] == "s2"]; t0 = pw("s2", "funciona") - 0.1; ev += [["digitacao", t0, 0.7, s2[-1]["end"] - t0]]
ev += [["pop", pw("s3", "devolveu") + 0.05, 1.0], ["tic", pw("s3", "sem"), 0.4]]
ev += [["pop", pw("s4", "oficial"), 0.5], ["pop", pw("s4", "teste"), 0.8]]
ev += [["whoosh", C["s5"]["start"] - 0.05, 0.7]]
tb = pw("s6", "efeitos") - 0.15
ev += [["tic", C["s6"]["start"] + 0.3 + i * 0.25 + 0.1, 0.3] for i in range(4)] + [["whoosh", tb - 0.1, 0.5]] + [["tic", tb + 0.4 + i * 0.18 + 0.08, 0.5] for i in range(4)]
ev += [["pop", pw("s7", "eu"), 0.9]]
ta = pw("s8", "agencia") - 0.05; ev += [["digitacao", ta, 0.7, 0.45], ["plim", ta + 0.55, 0.5]]
json.dump(sorted(ev, key=lambda e: e[1]), open(sys.argv[2], "w")); print(len(ev), "eventos")
