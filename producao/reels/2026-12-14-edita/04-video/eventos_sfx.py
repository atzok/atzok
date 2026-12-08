"""Eventos de efeito do EDITA (mesmos tempos do anim.html). Uso: python3 eventos_sfx.py timing.json eventos.json"""
import json, sys, re, unicodedata
tm = json.load(open(sys.argv[1])); C = {c["id"]: c for c in tm["cenas"]}; P = tm["palavras"]
norm = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
def pw(c, t):
    l = [p for p in P if p["cena"] == c and norm(p["texto"]) == norm(t)]; return l[0]["start"] if l else C[c]["start"]
ev = [["whoosh", 0.0, 0.5], ["pop", pw("s1", "nao"), 1.0], ["pop", pw("s1", "assiste"), 0.6]]
ev += [["whoosh", C["s2"]["start"] - 0.05, 0.7], ["pop", pw("s2", "inteiro"), 0.9]]
ev += [["tic", C["s3"]["start"], 0.35], ["digitacao", pw("s3", "pede") - 0.3, 0.6, C["s3"]["end"] - pw("s3", "pede") + 0.2]]
ev += [["tic", C["s4"]["start"], 0.35]] + [["tic", p["start"], 0.3] for p in P if p["cena"] == "s4"]
tc = pw("s5", "corta"); ev += [["tic", C["s5"]["start"], 0.35]] + [["whoosh", tc + 0.35 + k * 0.4, 0.35] for k in range(3)] + [["tic", tc + 0.75 + k * 0.4, 0.4] for k in range(3)]
ev += [["tic", C["s6"]["start"], 0.35]] + [["pop", p["start"], 0.25] for p in P if p["cena"] == "s6"]
ev += [["digitacao", C["s7"]["start"] + 0.1, 0.6, pw("s7", "codigo") + 0.2 - C["s7"]["start"]], ["pop", pw("s7", "aqui"), 0.9]]
ev += [["tic", C["s8"]["start"], 0.35], ["plim", pw("s8", "nivela") + 0.9, 0.5]]
ev += [["whoosh", C["s9"]["start"] - 0.05, 0.7], ["pop", pw("s9", "claude"), 1.0], ["pop", pw("s9", "pro"), 0.6]]
ev += [["whoosh", C["s10"]["start"] - 0.05, 0.6], ["pop", pw("s10", "assim"), 0.9]]
ev += [["tic", C["s11"]["start"], 0.35], ["pop", pw("s11", "magica"), 0.9], ["tic", pw("s11", "cada"), 0.4], ["plim", pw("s11", "postar"), 0.6]]
ta = pw("s12", "edita") - 0.05; ev += [["whoosh", C["s12"]["start"] - 0.05, 0.6], ["digitacao", ta, 0.7, 0.4], ["plim", ta + 0.5, 0.5], ["whoosh", pw("s12", "passo") - 0.2, 0.4]]
ev += [["tic", C["assinatura"]["start"], 0.35]]
json.dump(sorted(ev, key=lambda e: e[1]), open(sys.argv[2], "w")); print(len(ev), "eventos")
