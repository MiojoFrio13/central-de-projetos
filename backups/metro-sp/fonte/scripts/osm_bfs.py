# Coleta estações de metrô/trem de SP via API OSM 0.6 (dados ODbL), percorrendo route_masters -> routes -> stop_areas.
import os, sys, json, time, hashlib, urllib.request, xml.etree.ElementTree as ET
CACHE="/tmp/osm/cache"; os.makedirs(CACHE,exist_ok=True)
API="https://api.openstreetmap.org/api/0.6/"
def get(path):
    f=os.path.join(CACHE,hashlib.md5(path.encode()).hexdigest())
    if not os.path.exists(f):
        for k in range(4):
            try:
                req=urllib.request.Request(API+path,headers={"User-Agent":"mapa-base-script/1.0"})
                data=urllib.request.urlopen(req,timeout=60).read(); break
            except Exception as e:
                print("retry",path,e,file=sys.stderr); time.sleep(3*(k+1))
        else: raise SystemExit("falhou "+path)
        open(f,"wb").write(data); time.sleep(0.15)
    return ET.parse(f).getroot()
def tags(el): return {t.get("k"):t.get("v") for t in el.findall("tag")}
MODOS={"subway","train","monorail","light_rail"}
def interessa(t):
    if t.get("route") not in MODOS and t.get("route_master") not in MODOS: return False
    s=" ".join(t.get(k,"") for k in ("network","operator","name"))
    return any(x in s for x in ("Metrô de São Paulo","CPTM","Trens Metropolitanos","ViaQuatro","ViaMobilidade","Metropolitano de São Paulo","Linha"))
masters=set(map(int,sys.argv[1:])); routes={}; feitos_m=set(); nos_feitos=set(); stopareas={}; stations={}; stopnodes={}
fila=list(masters)
while fila:
    m=fila.pop()
    if m in feitos_m: continue
    feitos_m.add(m)
    r=get(f"relation/{m}").find("relation"); tm=tags(r)
    if not interessa(tm): continue
    print("master",m,tm.get("name"),file=sys.stderr)
    for mem in r.findall("member"):
        if mem.get("type")!="relation": continue
        rid=int(mem.get("ref"))
        if rid in routes: continue
        full=get(f"relation/{rid}/full")
        nodes={int(n.get("id")):n for n in full.findall("node")}
        rel=[x for x in full.findall("relation") if int(x.get("id"))==rid][0]
        routes[rid]=dict(tags(rel),master=m,master_name=tm.get("name"),master_ref=tm.get("ref"))
        for mm in rel.findall("member"):
            if mm.get("type")!="node" or not mm.get("role","").startswith("stop"): continue
            nid=int(mm.get("ref")); n=nodes[nid]
            stopnodes.setdefault(nid,dict(lat=float(n.get("lat")),lng=float(n.get("lon")),tags=tags(n),routes=set()))["routes"].add(rid)
            if nid in nos_feitos: continue
            nos_feitos.add(nid)
            for pr in get(f"node/{nid}/relations").findall("relation"):
                tp=tags(pr); pid=int(pr.get("id"))
                if tp.get("public_transport")=="stop_area" and pid not in stopareas:
                    sa=get(f"relation/{pid}/full")
                    stopareas[pid]=tp
                    for n2 in sa.findall("node"):
                        t2=tags(n2)
                        if t2.get("railway") in ("station","halt") or t2.get("public_transport")=="station":
                            stations.setdefault(int(n2.get("id")),dict(lat=float(n2.get("lat")),lng=float(n2.get("lon")),tags=t2,stop_areas=set(),tipo="node"))["stop_areas"].add(pid)
                    for w in sa.findall("way"):
                        t2=tags(w)
                        if t2.get("railway")=="station" or t2.get("public_transport")=="station":
                            nd={int(n.get("id")):(float(n.get("lon")),float(n.get("lat"))) for n in sa.findall("node")}
                            pts=[nd[int(x.get("ref"))] for x in w.findall("nd") if int(x.get("ref")) in nd]
                            if pts:
                                lo=sum(p[0] for p in pts)/len(pts); la=sum(p[1] for p in pts)/len(pts)
                                stations.setdefault(-int(w.get("id")),dict(lat=la,lng=lo,tags=t2,stop_areas=set(),tipo="way"))["stop_areas"].add(pid)
                    # outras linhas que param nesta stop_area
                    for n2 in sa.findall("node"):
                        t2=tags(n2)
                        if t2.get("public_transport")=="stop_position" and (t2.get("train")=="yes" or t2.get("subway")=="yes" or t2.get("monorail")=="yes" or t2.get("railway")=="stop"):
                            nid2=int(n2.get("id"))
                            if nid2 in nos_feitos: continue
                            for rr in get(f"node/{nid2}/relations").findall("relation"):
                                trr=tags(rr)
                                if trr.get("type")=="route" and interessa(trr) and int(rr.get("id")) not in routes:
                                    for par in get(f"relation/{rr.get('id')}/relations").findall("relation"):
                                        if tags(par).get("type")=="route_master" and int(par.get("id")) not in feitos_m:
                                            fila.append(int(par.get("id")))
                elif tp.get("type")=="route" and interessa(tp) and pid not in routes:
                    for par in get(f"relation/{pid}/relations").findall("relation"):
                        if tags(par).get("type")=="route_master" and int(par.get("id")) not in feitos_m:
                            fila.append(int(par.get("id")))
def ser(o):
    if isinstance(o,set): return sorted(o)
    raise TypeError
json.dump(dict(routes=routes,stopareas=stopareas,stations=stations,stopnodes=stopnodes),open("/tmp/osm/osm_rail.json","w"),default=ser,ensure_ascii=False)
print(len(routes),"routes",len(stopareas),"stop_areas",len(stations),"stations",len(stopnodes),"stopnodes",file=sys.stderr)
