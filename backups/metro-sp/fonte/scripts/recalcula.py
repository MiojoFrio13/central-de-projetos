"""Recalcula de forma independente o placar e o balanço (regras de docs/schema-v2.md, v4).
Uso: python3 scripts/recalcula.py data/metro.json [modo] [AAAA-MM]"""
import json, re, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
MODO = sys.argv[2] if len(sys.argv) > 2 else "todos"
hoje = sys.argv[3] if len(sys.argv) > 3 else "2026-12"
AA, MM = int(hoje[:4]), int(hoje[5:7])
AGORA = AA + (MM - 1) / 12
def ano(s): return int(str(s)[:4]) if s else None
def mes(s):
    m = re.match(r"^\d{4}-(\d{2})", str(s or "")); return int(m.group(1)) if m else None
def fracA(s):  # fim do ano quando só há ano
    return ano(s) + ((mes(s) - 1) / 12 if mes(s) else .99)
def fracP(s):  # paralisações: início do período
    return ano(s) + ((mes(s) - 1) / 12 if mes(s) else 0)
def depois(a, b):
    if ano(b) != ano(a): return ano(b) > ano(a)
    return mes(a) is not None and mes(b) is not None and mes(b) > mes(a)

T = []
for l in d["linhas"]:
    if MODO != "todos" and l["modo"] != MODO: continue
    for t in l["trechos"]:
        ps = sorted([p for p in t["promessas"] if not p.get("condicionada")], key=lambda p: (ano(p["feita_em"]), (mes(p["feita_em"]) or 0)))
        prim = ano(ps[0]["previsao"]) if ps else None
        alvo = t.get("entrega_real") or t.get("previsao_atual")
        ab = bool(t.get("abandonado"))
        km = t["km"] or 0
        T.append(dict(l=l, t=t, ps=ps, prim=prim, ab=ab,
                      novo=max(0, km - (t.get("km_sobreposto") or 0)),
                      atraso=(ano(alvo) - prim) if (prim is not None and alvo) else None,
                      venc=(not ab and prim is not None and (bool(t.get("entrega_real")) or prim < AA))))
venc = [x for x in T if x["venc"]]
ok = [x for x in venc if x["t"].get("entrega_real") and ano(x["t"]["entrega_real"]) <= x["prim"]]
at = [max(0, x["atraso"]) for x in venc if x["atraso"] is not None]
adi = set()
for x in T:
    ult = None
    for p in x["ps"]:
        if ult is not None and depois(ult, p["previsao"]): adi.add((x["l"]["id"], ult, p["previsao"], p["feita_em"]))
        ult = p["previsao"]
par = {}
for x in T:
    for p in x["t"].get("paralisacoes", []):
        k = (p["inicio"], p["fonte"]["url"])
        if k in par: continue
        i = fracP(p["inicio"]); f = fracP(p["fim"]) if p.get("fim") else AGORA
        par[k] = max(0, f - i)
resc = sum(1 for x in T for p in x["t"].get("problemas", []) if p["tipo"] == "contrato_rescindido")
kms = {s: 0.0 for s in ("operando", "obras", "paralisada", "planejada")}
for x in T:
    if not x["ab"]: kms[x["t"]["status"]] += x["novo"]
print(f"MODO={MODO}  AGORA={AGORA:.4f}")
print(f"placar: {round(100*len(ok)/len(venc)) if venc else '-'}% ({len(ok)} de {len(venc)}) | atraso médio {sum(at)/len(at):.1f} anos (n={len(at)}) | adiamentos {len(adi)} | parado {sum(par.values()):.1f} | rescisões {resc}")
print("km: " + ", ".join(f"{k} {v:.1f}" for k, v in kms.items()))
# balanço: km
base = [x for x in T if x["prim"] is not None and not x["ab"] and x["novo"] > 0]
def due(B): return sum(x["novo"] for x in B if x["prim"] <= AGORA)
def ent(B): return sum(x["novo"] for x in B if x["t"].get("entrega_real") and fracA(x["t"]["entrega_real"]) <= AGORA)
P, E = due(base), ent(base)
bm = [x for x in base if x["l"]["modo"] == "metro"]; bt = [x for x in base if x["l"]["modo"] == "trem"]
print(f"balanço km: prometidos {P:.1f} / entregues {E:.1f} / faltam {P-E:.1f} (metrô {due(bm)-ent(bm):.1f}, trem {due(bt)-ent(bt):.1f})")
# promessas (bolinhas)
W = {"q": 3, "p": 2, "c": 1}; st = {}
for x in T:
    fim = fracA(x["t"]["entrega_real"]) if x["t"].get("entrega_real") else None
    for p in x["ps"]:
        pv = fracA(p["previsao"])
        s = ("c" if fim <= pv + 1e-6 else "q") if fim is not None else ("q" if pv < AGORA else "p")
        k = (p["fonte"]["url"], p["feita_em"], p["previsao"])
        if k not in st or W[s] > W[st[k]]: st[k] = s
from collections import Counter
c = Counter(st.values())
print(f"datas: {len(st)} | quebradas {c['q']} | cumpridas {c['c']} | no prazo {c['p']}")
dv = [x for x in T if not x["t"].get("entrega_real") and x["prim"] is not None and x["prim"] < AGORA]
dva = [x for x in dv if not x["ab"]]
print(f"dívidas: {len(dva)} trechos, {sum(x['novo'] for x in dva):.1f} km (metrô {sum(x['novo'] for x in dva if x['l']['modo']=='metro'):.1f}, trem {sum(x['novo'] for x in dva if x['l']['modo']=='trem'):.1f}); abandonados à parte: {[x['t']['id'] for x in dv if x['ab']]}")
print("adiamentos por linha:", dict(Counter(a[0] for a in adi)))
