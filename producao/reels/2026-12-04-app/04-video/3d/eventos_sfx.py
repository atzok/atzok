"""Gera os eventos de efeito sonoro do vídeo 3D (mesmos tempos do anim.html) a partir de um timing.json.
Uso: python3 eventos_sfx.py ../final/timing.json eventos-3d.json"""
import json, sys, unicodedata, re
tm = json.load(open(sys.argv[1])); C = {c["id"]: c for c in tm["cenas"]}; P = tm["palavras"]
norm = lambda s: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFD", s.lower()).encode("ascii", "ignore").decode())
def pal(cena, txt):
    l = [p for p in P if p["cena"] == cena and norm(p["texto"]) == norm(txt)]
    return l[0]["start"] if l else C[cena]["start"]
def fala(cena, f):
    l = [p for p in P if p["cena"] == cena and p["fala"] == f]
    return l[0]["start"] if l else C[cena]["start"]
ev = []
for c in ("pedido", "revelacao", "aviso", "cta"): ev.append(["whoosh", C[c]["start"] - 0.12, 0.8])
h = C["hook"]["start"]; ev.append(["digitacao", h + 0.5, 0.8, 1.7])
tv = pal("hook", "vira"); ev += [["plim", tv + 0.2, 0.6], ["pop", tv + 0.5, 0.5]]
p0 = C["pedido"]["start"]; ev += [["tic", p0 + 0.2 + i * 0.28 + 0.25, 0.45] for i in range(10)]
tm_, tin, f1 = pal("revelacao", "menu"), pal("revelacao", "instalar"), fala("revelacao", 1)
ev += [["tic", tm_ + 0.15 + i * 0.09, 0.5] for i in range(3)] + [["tic", tin + 0.05, 0.8], ["plim", tin + 0.15, 0.55]]
ev += [["pop", f1 + 0.35 + 0.8 * 0.364, 0.7], ["plim", f1 + 1.05, 0.5]]
a0 = C["aviso"]["start"]; tg = pal("aviso", "gratis"); t0g = min(tg - 0.6, a0 + 0.3)
ev += [["tic", t0g + 0.6 * 0.364 + k / 6 * 0.5, 0.35] for k in range(6)] + [["pop", tg + 0.55, 0.8]]
af1, af2 = fala("aviso", 1), fala("aviso", 2)
ev += [["pop", af1 + 0.15, 0.5]] + [["tic", af1 + 0.5 + (af2 - 0.3 - af1 - 0.5) * i / 9, 0.3] for i in range(10)]
tn = pal("aviso", "nao"); ev += [["pop", tn - 0.25 + 0.6 * 0.364, 0.9]]
ct = C["cta"]["start"]; ev += [["tic", ct + 0.3 + i * 0.12, 0.3] for i in range(7)] + [["plim", ct + 0.8, 0.5], ["pop", pal("cta", "cinco"), 0.5]]
json.dump(sorted(ev, key=lambda e: e[1]), open(sys.argv[2], "w"), indent=0)
print(len(ev), "eventos")
