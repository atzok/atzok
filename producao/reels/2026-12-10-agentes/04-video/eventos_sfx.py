"""Eventos de efeito do AGENTES (mesmos tempos do anim.html). Uso: python3 eventos_sfx.py timing.json eventos.json"""
import json, sys, re, unicodedata
tm = json.load(open(sys.argv[1])); C = {c["id"]: c for c in tm["cenas"]}; P = tm["palavras"]
norm = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
def pw(c, t):
    l = [p for p in P if p["cena"] == c and norm(p["texto"]) == norm(t)]; return l[0]["start"] if l else C[c]["start"]
ev = [["pop", pw("hook", "segundo"), 0.8]]
ev += [["tic", C[f"a{i:02d}"]["start"], 0.45 + 0.02 * i] for i in range(1, 18)]   # 1 tic por agente, sobe de leve
ev += [["whoosh", C["v1"]["start"] - 0.05, 0.8], ["tic", pw("v1", "curso") + 0.15, 0.5]]
ev += [["tic", C["v2"]["start"], 0.35], ["pop", pw("v2", "agencia"), 0.9]]
ev += [["tic", C["v3"]["start"], 0.35], ["pop", pw("v3", "segue"), 0.8], ["plim", pw("v3", "segue") + 0.15, 0.4]]
ev += [["whoosh", C["cta"]["start"] - 0.05, 0.6]]
ta = pw("cta", "agencia") - 0.05; ev += [["digitacao", ta, 0.7, 0.45], ["plim", ta + 0.55, 0.5]]
ev += [["tic", C["assinatura"]["start"], 0.35]]
json.dump(sorted(ev, key=lambda e: e[1]), open(sys.argv[2], "w")); print(len(ev), "eventos")
