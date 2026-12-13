import json, re, sys
d = json.load(open(sys.argv[1], encoding="utf-8"))
ST = {"operando","obras","paralisada","planejada"}
DATE = re.compile(r"^\d{4}(-\d{2}(-\d{2})?)?$")
err = []
ids = [s["id"] for s in d["estacoes"]]
if len(ids) != len(set(ids)): err.append("ids de estação duplicados")
ids = set(ids)
used = set()
np = nt = nc = npa = npb = 0
TC = {"orcamento_inicial","contrato","aditivo","estimativa_atualizada","custo_final"}
TP = {"contrato_rescindido","investigacao","acidente","aditivo","troca_empreiteira","outro"}
def okurl(x):
    return str(x.get("fonte", {}).get("url", "")).startswith("http")
MODOS = {"metro","trem"}
modo = {}
for l in d["linhas"]:
    if l.get("modo") not in MODOS: err.append(f"linha {l['id']} modo={l.get('modo')}")
    modo[l["id"]] = l.get("modo")
for s in d["estacoes"]:
    if s["status"] not in ST: err.append(f"status estação {s['id']}")
    if not re.match(r"^[a-z0-9-]+$", s["id"]): err.append(f"slug {s['id']}")
    if s.get("inauguracao") and not DATE.match(s["inauguracao"]): err.append(f"data {s['id']}")
    trem = any(modo.get(x) == "trem" for x in s["linhas"])
    # trens chegam a Jundiaí, Campinas, Sorocaba e Mogi: caixa mais larga
    box = (-24.1, -22.7, -47.6, -46.0) if trem else (-24, -23.3, -47, -46.2)
    if not (box[0] < s["lat"] < box[1] and box[2] < s["lng"] < box[3]): err.append(f"coord {s['id']}")
    for x in s["linhas"]:
        if x not in modo: err.append(f"{s['id']}: linha {x} inexistente")
for l in d["linhas"]:
    for t in l["trechos"]:
        nt += 1
        if t["status"] not in ST: err.append(f"status {t['id']}")
        for e in t["estacoes"]:
            used.add(e)
            if e not in ids: err.append(f"{t['id']}: estação {e} inexistente")
            else:
                st = next(s for s in d["estacoes"] if s["id"] == e)
                if l["id"] not in st["linhas"]: err.append(f"{e} sem linha {l['id']}")
        # ---- schema v4: km sobreposto e projeto abandonado ----
        if "km_sobreposto" in t:
            ks = t["km_sobreposto"]
            if isinstance(ks, bool) or not isinstance(ks, (int, float)) or ks < 0: err.append(f"{t['id']} km_sobreposto={ks}")
            elif not isinstance(t.get("km"), (int, float)) or ks > t["km"]: err.append(f"{t['id']} km_sobreposto > km")
            if not str(t.get("km_sobreposto_nota", "")).strip(): err.append(f"{t['id']} km_sobreposto sem nota")
            if not str(t.get("km_sobreposto_fonte", {}).get("url", "")).startswith("http"): err.append(f"{t['id']} km_sobreposto sem fonte")
        if "abandonado" in t and not isinstance(t["abandonado"], bool): err.append(f"{t['id']} abandonado não booleano")
        if t.get("abandonado") and t.get("entrega_real"): err.append(f"{t['id']} abandonado com entrega_real")
        for k in ("entrega_real","previsao_atual","anuncio_original"):
            if t.get(k) and not DATE.match(t[k]): err.append(f"{t['id']} {k}={t[k]}")
        for p in t["promessas"]:
            np += 1
            if not p.get("fonte", {}).get("url", "").startswith("http"): err.append(f"{t['id']} promessa sem url")
            for k in ("feita_em","previsao"):
                if not DATE.match(p[k]): err.append(f"{t['id']} {k}={p[k]}")
        # ---- schema v2 ----
        for c in t.get("custos", []):
            nc += 1
            if c.get("tipo") not in TC: err.append(f"{t['id']} custo tipo={c.get('tipo')}")
            v = c.get("valor_bi")
            if isinstance(v, bool) or not isinstance(v, (int, float)) or not v > 0: err.append(f"{t['id']} custo valor_bi={v}")
            if not str(c.get("escopo", "")).strip(): err.append(f"{t['id']} custo sem escopo")
            if not DATE.match(str(c.get("data", ""))): err.append(f"{t['id']} custo data={c.get('data')}")
            if not okurl(c): err.append(f"{t['id']} custo sem url")
        for pa in t.get("paralisacoes", []):
            npa += 1
            if not DATE.match(str(pa.get("inicio", ""))): err.append(f"{t['id']} paralisação inicio={pa.get('inicio')}")
            if pa.get("fim") is not None and not DATE.match(str(pa["fim"])): err.append(f"{t['id']} paralisação fim={pa['fim']}")
            if pa.get("fim") and pa["fim"][:4] < pa["inicio"][:4]: err.append(f"{t['id']} paralisação fim<inicio")
            if not str(pa.get("motivo", "")).strip(): err.append(f"{t['id']} paralisação sem motivo")
            if not okurl(pa): err.append(f"{t['id']} paralisação sem url")
        for pb in t.get("problemas", []):
            npb += 1
            if pb.get("tipo") not in TP: err.append(f"{t['id']} problema tipo={pb.get('tipo')}")
            if not DATE.match(str(pb.get("data", ""))): err.append(f"{t['id']} problema data={pb.get('data')}")
            if not str(pb.get("descricao", "")).strip(): err.append(f"{t['id']} problema sem descricao")
            if not okurl(pb): err.append(f"{t['id']} problema sem url")
        for f in t["fontes_situacao"]:
            if not f.get("url","").startswith("http"): err.append(f"{t['id']} fonte sem url")
orf = ids - used
if orf: err.append(f"estações órfãs: {orf}")
nl = {m: sum(1 for v in modo.values() if v == m) for m in MODOS}
print("modos:", nl)
print(f"linhas={len(d['linhas'])} trechos={nt} estacoes={len(ids)} promessas={np} custos={nc} paralisacoes={npa} problemas={npb}")
print("ERROS:" if err else "OK", *err, sep="\n")
