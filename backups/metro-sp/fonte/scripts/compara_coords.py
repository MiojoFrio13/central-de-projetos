#!/usr/bin/env python3
"""Compara data/metro.json (estacoes) com data/coords_reais.json e escreve data/coords_relatorio.md.
Casamento: nome normalizado (sem acento/hífen/maiúsculas, sem patrocínio) + pelo menos uma linha em comum."""
import json, os, re, sys, statistics
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_coords_reais import norm, sem_patrocinio, dist

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
m = json.load(open(os.path.join(RAIZ, "data/metro.json"), encoding="utf-8"))["estacoes"]
real = json.load(open(os.path.join(RAIZ, "data/coords_reais.json"), encoding="utf-8"))["estacoes"]


def nomes(r):
    out = {norm(r["nome"])}
    for k in ("nome_osm", "nome_gtfs"):
        if r.get(k):
            out.add(norm(sem_patrocinio(r[k])))
    return out


def compat(a, b):
    if a == b:
        return True
    ta, tb = set(a.split()), set(b.split())
    return len(a) > 3 and len(b) > 3 and (ta <= tb or tb <= ta)


casados, sem_par = [], []
for e in m:
    n = norm(e["nome"])
    lin = set(map(str, e.get("linhas", [])))
    cands = []
    for r in real:
        rl = set(r["linhas"]) | set(r.get("linhas_so_no_gtfs", []))
        if lin.isdisjoint(rl):
            continue
        exato = any(x == n for x in nomes(r))
        if exato or any(compat(n, x) for x in nomes(r)):
            cands.append((0 if exato else 1, dist((e["lat"], e["lng"]), (r["lat"], r["lng"])), r))
    if cands:
        cands.sort(key=lambda c: (c[0], c[1]))
        _, d, r = cands[0]
        casados.append((e, r, d))
    else:
        sem_par.append(e)

ds = [d for _, _, d in casados]
op = [c for c in casados if c[0].get("status") == "operando"]
L = []
L.append("# Coordenadas: metro.json x datasets reais\n")
L.append("Gerado por `scripts/compara_coords.py` em 13/12/2026. Coordenadas reais em `data/coords_reais.json` "
         "(OpenStreetMap, ODbL; complemento GTFS SPTrans ago/2026; conferência com GeoSampa PDE 2014).\n")
L.append("Casamento: nome normalizado (sem acento, hífen, maiúsculas e sufixo de patrocínio) **e** ao menos uma linha em comum. "
         "Assim homônimos como Santo Amaro (L5 x L9), Pinheiros (L4 x L9), Lapa (L7 x L8), Santa Cruz (L1 x L5) e Vila Prudente (L2 x L15) "
         "casam com a estação da linha certa. Quando a estação do metro.json tem várias linhas (ex.: Luz), vale a estação real de mesmo nome mais próxima entre as que compartilham linha.\n")
L.append("## Resumo\n")
L.append(f"- Estações em metro.json: **{len(m)}** ({sum(e.get('status') == 'operando' for e in m)} com status `operando`)")
L.append(f"- Casadas com coordenada real: **{len(casados)}** ({len(op)} operando)")
L.append(f"- Distância coordenada atual → real: média **{statistics.mean(ds):.0f} m**, mediana {statistics.median(ds):.0f} m, máxima **{max(ds):.0f} m**")
for lim in (100, 200, 300, 500):
    L.append(f"  - acima de {lim} m: {sum(d > lim for d in ds)}")
st = {}
for e in sem_par:
    st[e.get("status", "?")] = st.get(e.get("status", "?"), 0) + 1
L.append(f"- Sem par no dataset: {len(sem_par)} (por status: {', '.join(f'{k} {v}' for k, v in sorted(st.items()))})\n")
L.append("## 15 piores\n")
L.append("| # | id (metro.json) | nome | linhas | atual (lat, lng) | real (lat, lng) | fonte | distância |")
L.append("|---|---|---|---|---|---|---|---|")
for i, (e, r, d) in enumerate(sorted(casados, key=lambda c: -c[2])[:15], 1):
    L.append(f"| {i} | `{e['id']}` | {e['nome']} | {','.join(map(str, e['linhas']))} | {e['lat']}, {e['lng']} | "
             f"{r['lat']}, {r['lng']} | {r['fonte']} ({r['nome']}) | {d:.0f} m |")
L.append("\n## Erro médio por linha (casadas)\n")
porl = {}
for e, r, d in casados:
    for l in e["linhas"]:
        porl.setdefault(str(l), []).append(d)
L.append("| linha | casadas | média | máxima |\n|---|---|---|---|")
for l in sorted(porl, key=lambda x: int(re.sub(r"\D", "", x) or 0)):
    L.append(f"| {l} | {len(porl[l])} | {statistics.mean(porl[l]):.0f} m | {max(porl[l]):.0f} m |")
L.append("\n## Estações sem par\n")
L.append("Operando/em obras sem par no dataset (conferir nome):\n")
for e in sem_par:
    if e.get("status") != "planejada":
        L.append(f"- `{e['id']}` {e['nome']} (L{','.join(map(str, e['linhas']))}, {e.get('status')})")
L.append("\nPlanejadas (esperado não ter par): " + ", ".join(f"`{e['id']}`" for e in sem_par if e.get("status") == "planejada"))
L.append("\n## Tabela completa (id → coordenada real)\n")
L.append("Para aplicar: substituir `lat`/`lng` do metro.json pelos valores abaixo (6 casas).\n")
L.append("| id | nome real | lat | lng | distância atual |\n|---|---|---|---|---|")
for e, r, d in sorted(casados, key=lambda c: c[0]["id"]):
    L.append(f"| `{e['id']}` | {r['nome']} | {r['lat']} | {r['lng']} | {d:.0f} m |")
L.append("\n## Observações\n")
L.append("- OSM: a coordenada é a do nó/área `railway=station`; sem ele, a média das `stop_position` da linha. "
         "Em estações grandes (Barra Funda, Luz, Brás) o OSM tem nós separados por operadora; o casamento pega o mais próximo que compartilha linha.")
L.append("- `conferencia` em coords_reais.json mostra a distância até a mesma estação no GTFS SPTrans e no GeoSampa (PDE 2014): "
         "a mediana fica em dezenas de metros, então a incerteza das coordenadas reais é bem menor que os erros listados acima.")
L.append("- Registros de integração do metro.json com várias linhas (ex.: `bras` L3/10/11/12, `palmeiras-barra-funda`, `luz`, `santo-amaro` L5/9, `pinheiros` L4/9) "
         "correspondem a 2 ou mais estações físicas no dataset (ex.: Brás do metrô x Brás da CPTM, ~250 m). O casamento usa a mais próxima; "
         "se o site desenhar cada linha passando pelo ponto da sua própria plataforma, consulte coords_reais.json por linha.")
L.append("- `lapa` está como `planejada` (L20/L7) no metro.json, mas a Lapa da L7 opera; a Lapa da L8 é outro registro no dataset. "
         "`ipiranga` (L15/L10) foi casada com a Ipiranga da CPTM (1,1 km): a coordenada atual parece ser a da futura estação da L15.")
L.append("- Estação Jundiaí: o dataset dá -23.195337, -46.872349; o valor de referência -23.1857, -46.8838 fica a ~1,6 km dele (centro da cidade, não a estação).")
p = os.path.join(RAIZ, "data/coords_relatorio.md")
open(p, "w", encoding="utf-8").write("\n".join(L) + "\n")
print(f"ok {p}: {len(casados)} casadas, média {statistics.mean(ds):.0f} m, máx {max(ds):.0f} m, sem par {len(sem_par)}")
