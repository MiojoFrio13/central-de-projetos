# Teste ponta a ponta: o SVG via L.svgOverlay + círculos do próprio Leaflet nas mesmas coordenadas.
import re, json, pathlib
from playwright.sync_api import sync_playwright
LF="/tmp/fonts/lf/package/dist"; D=pathlib.Path("/home/claude/metro-sp/basemap")
import os
cfg={"sp":[[-23.85,-46.95],[-23.30,-46.30]],"brasil":[[-34.5,-74.5],[6.0,-33.5]],"regiao":[[-24.05,-47.25],[-22.70,-45.95]]}
cfg={k:v for k,v in cfg.items() if k in os.environ.get("MAPAS","brasil,sp,regiao").split(",")}
PTS={"regiao":[["Sé",-23.5503,-46.6339],["Jundiaí",-23.195337,-46.872349],["Campinas",-22.9056,-47.0608],["Santos",-23.9336,-46.3250]]}
pts0=[["Sé",-23.5503,-46.6339],["Luz",-23.5346,-46.6353],["Congonhas",-23.6273,-46.6566],["Jaraguá",-23.4564,-46.7667]]
with sync_playwright() as p:
    b=p.chromium.launch(channel="chrome")
    for nome,bd in cfg.items():
        pts=PTS.get(nome,pts0)
        svg=(D/f"{nome}.svg").read_text(); svg=svg[svg.index("<svg"):].replace('<g id="controle" display="none"','<g id="controle"')
        html=f"""<html><head><link rel=stylesheet href="file://{LF}/leaflet.css"><script src="file://{LF}/leaflet.js"></script>
<style>body{{margin:0}}#m{{width:1100px;height:1000px;background:#fff}}</style></head><body><div id=m></div>
<template id=t>{svg}</template><script>
const m=L.map('m',{{zoomSnap:0,attributionControl:false,zoomControl:false}});
const el=document.getElementById('t').content.querySelector('svg');
const b={json.dumps(bd)}; L.svgOverlay(el,b).addTo(m); m.fitBounds(b);
const out=[];
for(const [n,la,lo] of {json.dumps(pts)}){{L.circleMarker([la,lo],{{radius:14,color:'#0050ff',weight:3,fill:false}}).addTo(m);
 const lp=m.latLngToContainerPoint([la,lo]);
 const c=[...el.querySelectorAll('#controle circle')].find(c=>c.dataset.nome.startsWith(n.slice(0,3))||c.dataset.nome.includes(n));
 const r=c.getBoundingClientRect(); out.push([n,+(r.x+r.width/2-lp.x).toFixed(2),+(r.y+r.height/2-lp.y).toFixed(2)]);}}
window.R=out;
</script></body></html>"""
        f=pathlib.Path(f"/tmp/work/lf_{nome}.html"); f.write_text(html)
        pg=b.new_page(viewport={"width":1100,"height":1000}); pg.goto(f"file://{f}"); pg.wait_for_timeout(800)
        print(nome,"desvio SVG vs Leaflet (px):",pg.evaluate("window.R")); pg.screenshot(path=f"/tmp/work/lf_{nome}.png")
        if nome=="regiao": pg.screenshot(path=str(D/"preview-regiao-leaflet.png"))
        pg.close()
    b.close()
