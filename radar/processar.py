"""Radar de clientes: limpa a coleta bruta, calcula distância da casa e potencial.
Uso: python3 -I radar/processar.py
Lê radar/dados/bruto.jsonl (+ radar/dados/detalhes.json, se existir).
Grava radar/dados/clinicas.json e radar/dados/clinicas.csv.
"""
import csv, json, math, os, re
from datetime import date

R = os.path.dirname(os.path.abspath(__file__))
cfg = json.load(open(os.path.join(R, "config.json"), encoding="utf-8"))
H = cfg["casa"]
REDE = re.compile(cfg["redes"], re.I)
RELEV = re.compile(r"odont|dent|ortod|implant|est[eé]tic|harmoniza|dermat|biom[eé]d|cl[ií]nica|depila|laser|spa|beleza|facial|botox|sorriso", re.I)


def km(la, lo):
    p = math.pi / 180
    a = math.sin((la - H["lat"]) * p / 2) ** 2 + math.cos(H["lat"] * p) * math.cos(la * p) * math.sin((lo - H["lng"]) * p / 2) ** 2
    return 6371 * 2 * math.asin(math.sqrt(a))


def partes(texto, nome):
    seg = [s.strip() for s in texto.split("|") if s.strip() and s.strip() != nome]
    cat = end = tel = ""
    for s in seg:
        if "·" in s and not cat:
            bits = [b.strip() for b in s.split("·") if b.strip() and b.strip() not in ("", "\ue934")]
            bits = [b for b in bits if not re.fullmatch(r"[\W\d,]+", b)]
            if bits:
                cat = bits[0]
                for b in bits[1:]:
                    if re.search(r"\d", b) and not re.search(r"(Abre|Fecha|Aberto|horas)", b, re.I):
                        end = b
        m = re.search(r"\+55[\d \-]{8,}", s)
        if m:
            tel = m.group(0).strip()
    return cat, end, tel


det = {}
dp = os.path.join(R, "dados", "detalhes.json")
if os.path.exists(dp):
    det = json.load(open(dp, encoding="utf-8"))

lugares = {}
for linha in open(os.path.join(R, "dados", "bruto.jsonl"), encoding="utf-8"):
    it = json.loads(linha)
    m = re.search(r"!1s(0x[0-9a-f]+:0x[0-9a-f]+)", it["href"])
    c = re.search(r"!3d(-?[\d.]+)!4d(-?[\d.]+)", it["href"])
    if not m or not c:
        continue
    pid = m.group(1)
    la, lo = float(c.group(1)), float(c.group(2))
    nota = None
    if it.get("nota"):
        n = re.match(r"([\d,]+)", it["nota"])
        nota = float(n.group(1).replace(",", ".")) if n else None
    cat, end, tel = partes(it["texto"], it["nome"])
    if pid not in lugares:
        lugares[pid] = dict(id=pid, nome=it["nome"], lat=round(la, 6), lng=round(lo, 6), km=round(km(la, lo), 2),
                            nota=nota, categoria=cat, endereco=end, telefone=tel, nichos=set(),
                            rede=bool(REDE.search(it["nome"])), maps="https://www.google.com/maps/place/?q=place_id:" + pid,
                            link=it["href"].split("?")[0])
    L = lugares[pid]
    L["nichos"].add(it["nicho"])
    for k, v in (("categoria", cat), ("endereco", end), ("telefone", tel)):
        if v and not L[k]:
            L[k] = v

saida = []
for L in lugares.values():
    if L["km"] > cfg["raioColetaKm"] + 0.5:
        continue
    if not RELEV.search(L["nome"] + " " + L["categoria"]):
        continue
    L["nichos"] = sorted(L["nichos"])
    d = det.get(L["id"], {})
    L["site"] = d.get("site", "")
    L["tipoSite"] = d.get("tipoSite", "não verificado")
    L["reivindicado"] = d.get("reivindicado")
    if d.get("telefone") and not L["telefone"]:
        L["telefone"] = d["telefone"]
    if d.get("endereco"):
        L["endereco"] = d["endereco"]
    # Potencial (0 a 100): nota boa, perto de casa, lacuna digital, independente.
    n = L["nota"]
    sn = 30 if n and 4.8 <= n <= 4.9 else 24 if n and 4.6 <= n < 4.8 else 22 if n == 5.0 else 16 if n and n >= 4.4 else 6
    sd = max(0, 25 * (1 - L["km"] / cfg["raioColetaKm"]))
    sl = {"sem site": 25, "só rede social": 18, "página simples": 12, "site próprio": 0}.get(L["tipoSite"], 8)
    if L["reivindicado"] is False:
        sl += 8
    si = 0 if L["rede"] else 12
    L["potencial"] = round(min(100, sn + sd + sl + si))
    saida.append(L)

saida.sort(key=lambda x: x["km"])
meta = dict(casa=H, geradoEm=date.today().isoformat(), total=len(saida), raioKm=cfg["raioColetaKm"],
            fonte="Google Maps (visualização pública), coleta automática")
os.makedirs(os.path.join(R, "dados"), exist_ok=True)
json.dump(dict(meta=meta, clinicas=saida), open(os.path.join(R, "dados", "clinicas.json"), "w", encoding="utf-8"), ensure_ascii=False)
with open(os.path.join(R, "dados", "clinicas.csv"), "w", newline="", encoding="utf-8-sig") as f:
    w = csv.writer(f, delimiter=";")
    w.writerow(["nome", "nichos", "categoria", "km_de_casa", "nota", "rede_ou_franquia", "site", "tipo_site", "perfil_reivindicado", "potencial", "endereco", "telefone", "link_maps"])
    for L in saida:
        w.writerow([L["nome"], ", ".join(L["nichos"]), L["categoria"], str(L["km"]).replace(".", ","), str(L["nota"] or "").replace(".", ","),
                    "sim" if L["rede"] else "", L["site"], L["tipoSite"], {True: "sim", False: "não", None: ""}[L["reivindicado"]],
                    L["potencial"], L["endereco"], L["telefone"], L["link"]])
print(f"{len(lugares)} lugares únicos, {len(saida)} relevantes até {cfg['raioColetaKm']} km")
