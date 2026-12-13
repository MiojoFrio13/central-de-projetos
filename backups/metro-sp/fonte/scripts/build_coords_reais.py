#!/usr/bin/env python3
"""Gera data/coords_reais.json: coordenadas de estações EXISTENTES de metrô/monotrilho e CPTM tiradas de datasets.

Fontes (ver campo "fonte" de cada registro e o bloco "fontes" do JSON):
  osm      OpenStreetMap (API 0.6, coleta em dez/2026; ODbL). Percorre os route_master das linhas 1,2,3,4,5,15,17
           (Metrô/ViaQuatro/ViaMobilidade) e 7-13 (CPTM/ViaMobilidade) -> rotas -> paradas -> stop_area -> nó/área
           railway=station. Sem nó de estação, usa a média das stop_positions da linha com o mesmo nome.
  gtfs     GTFS SPTrans (ago/2026) espelhado em github.com/pabsantos/2026_sptrans_gtfs: stops das rotas
           route_type 1/2 (METRÔ L1-L6, 15, 17; CPTM L07-L13).
  geosampa GeoSampa / Prefeitura de SP, camadas do PDE 2014 (09_Metro_Estacao_Existente, 09_Trem_Estacao_Existente)
           via github.com/nucleo-digital/sp-mapas (situação de 2014).
Cada estação vem do OSM quando possível; o GTFS só entra para estações que o OSM não trouxe. As outras fontes
servem de conferência (campo "conferencia": distância em metros até a coordenada da outra fonte).

Uso: python3 scripts/build_coords_reais.py   (precisa de /tmp/osm/osm_rail.json + /tmp/osm/cache, gerados por
/tmp/coords/osm_bfs.py, de /tmp/coords/gtfs_rail.json e de /tmp/dl/spm/mapas/09_*.geojson)
"""
import json, math, os, re, sys, unicodedata, hashlib
import xml.etree.ElementTree as ET

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CACHE = "/tmp/osm/cache"


def cache_get(path):
    return ET.parse(os.path.join(CACHE, hashlib.md5(path.encode()).hexdigest())).getroot()


def tags(el):
    return {t.get("k"): t.get("v") for t in el.findall("tag")}


def dist(a, b):  # metros (haversine)
    la1, lo1, la2, lo2 = map(math.radians, (a[0], a[1], b[0], b[1]))
    h = math.sin((la2 - la1) / 2) ** 2 + math.cos(la1) * math.cos(la2) * math.sin((lo2 - lo1) / 2) ** 2
    return 2 * 6371008.8 * math.asin(math.sqrt(h))


def norm(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\(.*?\)", " ", s)
    s = re.sub(r"^(estacao|terminal intermodal( da)?|metro|cptm)\s+", "", s)
    s = re.sub(r"[^a-z0-9]+", " ", s).strip()
    s = re.sub(r"\beng\b", "engenheiro", s)
    s = re.sub(r"\bbraz\b", "bras", s)
    s = s.replace("mooca", "mooca")
    s = {"s n sra de fatima sumare": "santuario nossa senhora de fatima sumare",
         "bruno covas mendes vila natal": "mendes vila natal", "oratorio": "oratorio"}.get(s, s)
    return s


# patrocínios/sufixos comerciais que o OSM carrega no name (naming rights) -> não fazem parte do nome oficial
PATROCINIO = ["casas bahia", "claro", "ultrafarma", "senac", "pagbank", "pernambucanas", "lojas besni", "sebrae",
              "assai atacadista", "leo madeiras", "comite paralimpico brasileiro", "unisa", "antonio bespalec"]


def sem_patrocinio(nome):
    n = nome
    for sep in (" – ", " - ", "- ", " • "):
        partes = n.split(sep)
        if len(partes) > 1 and norm(partes[-1]) in PATROCINIO:
            n = sep.join(partes[:-1])
    return n.strip()


def osm():
    d = json.load(open("/tmp/osm/osm_rail.json"))
    stations = {int(k): v for k, v in d["stations"].items()}
    por_sa = {}
    for sid, s in stations.items():
        for sa in s["stop_areas"]:
            por_sa.setdefault(sa, []).append(sid)
    excluir = {"8447458", "9881313", "17624758", "17624759"}  # Expresso Aeroporto / Expresso Linha 10 (serviços)
    reg = {}
    for rid, r in d["routes"].items():
        if rid in excluir:
            continue
        linha = r["master_ref"]
        full = cache_get(f"relation/{rid}/full")
        rel = [x for x in full.findall("relation") if x.get("id") == rid][0]
        nodes = {x.get("id"): x for x in full.findall("node")}
        for m in rel.findall("member"):
            if m.get("type") != "node" or not m.get("role", "").startswith("stop"):
                continue
            n = nodes[m.get("ref")]
            tn = tags(n)
            p = (float(n.get("lat")), float(n.get("lon")))
            sas = [int(x.get("id")) for x in cache_get(f"node/{m.get('ref')}/relations").findall("relation")
                   if tags(x).get("public_transport") == "stop_area"]
            cands = [sid for sa in sas for sid in por_sa.get(sa, [])]
            if cands:
                sid = min(cands, key=lambda c: dist(p, (stations[c]["lat"], stations[c]["lng"])))
                st = stations[sid]
                if dist(p, (st["lat"], st["lng"])) > 600:  # stop_area grande demais (terminal): ignora
                    cands = []
            if cands:
                chave = ("st", sid)
                e = reg.setdefault(chave, dict(nome_osm=st["tags"].get("name") or tn.get("name"), lat=st["lat"],
                                                lng=st["lng"], linhas=set(), metodo=f"railway=station ({st['tipo']} {abs(sid)})",
                                                pts=[]))
            else:
                nome = tn.get("name") or "?"
                chave = ("sp", linha, norm(sem_patrocinio(nome)))
                e = reg.setdefault(chave, dict(nome_osm=nome, linhas=set(), metodo="média das stop_positions", pts=[]))
            e["linhas"].add(linha)
            e["pts"].append(p)
    out = []
    for k, e in reg.items():
        if k[0] == "sp":
            e["lat"] = sum(p[0] for p in e["pts"]) / len(e["pts"])
            e["lng"] = sum(p[1] for p in e["pts"]) / len(e["pts"])
        out.append(e)
    # funde registros por stop_position que caem a < 250 m de uma estação com o mesmo nome (outra linha)
    fim = []
    for e in sorted(out, key=lambda e: e["metodo"].startswith("média")):
        alvo = None
        for f in fim:
            if norm(sem_patrocinio(f["nome_osm"])) == norm(sem_patrocinio(e["nome_osm"])) and \
                    dist((f["lat"], f["lng"]), (e["lat"], e["lng"])) < 250:
                alvo = f
                break
        if alvo and e["metodo"].startswith("média"):
            alvo["linhas"] |= e["linhas"]
        else:
            fim.append(e)
    return fim


def gtfs():
    g = json.load(open("/tmp/coords/gtfs_rail.json"))
    out = []
    for s in g:
        linhas = sorted({re.sub(r"^(CPTM L0?|METRÔ ?L?)", "", r).rstrip("AW") for r in s["rotas"]}, key=lambda x: int(x))
        out.append(dict(nome=s["stop_name"], lat=float(s["stop_lat"]), lng=float(s["stop_lon"]), linhas=linhas))
    return out


def geosampa():
    out = []
    for f, campo in (("09_Metro_Estacao_Existente", "ESTACAO"), ("09_Trem_Estacao_Existente", "NOME")):
        for ft in json.load(open(f"/tmp/dl/spm/mapas/{f}.geojson"))["features"]:
            lo, la = ft["geometry"]["coordinates"][:2]
            out.append(dict(nome=ft["properties"][campo], lat=la, lng=lo, camada=f))
    return out


def casa(e, lista, raio=1200):
    """Melhor correspondente em `lista` para o registro e: nome normalizado compatível e mais próximo."""
    n = norm(sem_patrocinio(e["nome_osm"]))
    melhor = None
    for x in lista:
        nx = norm(x["nome"])
        ok = nx == n or (len(n) > 3 and (nx.startswith(n) or n.startswith(nx))) or \
            set(nx.split()) >= set(n.split()) or set(n.split()) >= set(nx.split())
        if not ok:
            continue
        dd = dist((e["lat"], e["lng"]), (x["lat"], x["lng"]))
        if dd <= raio and (melhor is None or dd < melhor[1]):
            melhor = (x, dd)
    return melhor


def main():
    o, g, gs = osm(), gtfs(), geosampa()
    regs = []
    usados_g = set()
    for e in o:
        nome = sem_patrocinio(e["nome_osm"])
        nome = re.sub(r"^Estação ", "", nome)
        r = dict(nome=nome, linhas=sorted(e["linhas"], key=int), lat=round(e["lat"], 6), lng=round(e["lng"], 6),
                 fonte="OpenStreetMap", metodo=e["metodo"])
        if nome != e["nome_osm"]:
            r["nome_osm"] = e["nome_osm"]
        conf = {}
        m = casa(e, g)
        if m:
            conf["gtfs_sptrans_m"] = round(m[1])
            r["nome_gtfs"] = m[0]["nome"]
            usados_g.add(id(m[0]))
            r["_g"] = set(m[0]["linhas"])
        m = casa(e, gs)
        if m:
            conf["geosampa_pde2014_m"] = round(m[1])
        r["conferencia"] = conf
        regs.append(r)
    # estações do GTFS sem par no OSM. Se houver registro OSM de mesmo nome a < 400 m, o stop do GTFS é a mesma
    # estação (outra linha no GTFS): só acrescenta as linhas. Exceção: linhas diferentes com estação própria
    # (ex.: Água Branca L6 x L7) quando o OSM não tem nenhuma linha em comum e a distância passa de 150 m.
    for x in g:
        if id(x) in usados_g:
            continue
        par = [r for r in regs if dist((x["lat"], x["lng"]), (r["lat"], r["lng"])) < 400 and
               (norm(x["nome"]) in norm(r["nome"]) or norm(r["nome"]) in norm(x["nome"]))]
        par.sort(key=lambda r: dist((x["lat"], x["lng"]), (r["lat"], r["lng"])))
        if par and not (set(x["linhas"]).isdisjoint(par[0]["linhas"]) and
                        dist((x["lat"], x["lng"]), (par[0]["lat"], par[0]["lng"])) > 150):
            par[0].setdefault("_g", set()).update(x["linhas"])
            continue
        regs.append(dict(nome=x["nome"], linhas=x["linhas"], lat=x["lat"], lng=x["lng"], fonte="GTFS SPTrans",
                         metodo="stops.txt", conferencia={}))
    for r in regs:
        extra = r.pop("_g", set()) - set(r["linhas"])
        if extra:
            r["linhas_so_no_gtfs"] = sorted(extra, key=int)
    regs.sort(key=lambda r: (int(r["linhas"][0]) if r["linhas"] else 99, r["nome"]))
    saida = dict(
        gerado_em="2026-12-13",
        descricao="Coordenadas de estações existentes de metrô/monotrilho e CPTM, tiradas de datasets (nada digitado à mão). "
                  "linhas = linhas cujas rotas param na estação segundo a fonte. conferencia = distância (m) até a mesma "
                  "estação em outra fonte.",
        fontes={
            "OpenStreetMap": "© colaboradores do OpenStreetMap, ODbL 1.0 (https://www.openstreetmap.org/copyright). "
                             "Coleta via API 0.6 em 13/12/2026: route_master das linhas -> stop_area -> railway=station.",
            "GTFS SPTrans": "GTFS da SPTrans (versão de ago/2026), espelhado em github.com/pabsantos/2026_sptrans_gtfs "
                            "(repositório Apache-2.0; dados sujeitos aos termos de uso da SPTrans, área do desenvolvedor).",
            "GeoSampa PDE 2014": "Prefeitura de São Paulo / GeoSampa, camadas do Plano Diretor 2014 "
                                 "(09_Metro_Estacao_Existente, 09_Trem_Estacao_Existente), via github.com/nucleo-digital/sp-mapas. "
                                 "Usado só para conferência (retrato de 2014).",
        },
        estacoes=regs,
    )
    p = os.path.join(RAIZ, "data", "coords_reais.json")
    json.dump(saida, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("ok", p, len(regs), "estações;", sum(r["fonte"] == "OpenStreetMap" for r in regs), "do OSM")


if __name__ == "__main__":
    main()
