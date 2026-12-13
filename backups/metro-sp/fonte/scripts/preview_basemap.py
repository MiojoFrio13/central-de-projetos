#!/usr/bin/env python3
"""Renderiza basemap/*.svg em PNG no Chrome (headless, via Playwright).
preview-<nome>.png: o mapa; preview-<nome>-controle.png: com os pontos de controle visíveis e rotulados.
Opcional: FONTES=/caminho/para/woff2 da Barlow (@fontsource/barlow) para usar a fonte real."""
import os, re, pathlib
from playwright.sync_api import sync_playwright
D = pathlib.Path(__file__).resolve().parent.parent / "basemap"
FONTES = os.environ.get("FONTES", "/tmp/fonts/package/files")
ff = "".join(f"@font-face{{font-family:Barlow;font-weight:{w};font-style:{s};src:url(file://{FONTES}/barlow-latin-{w}-{s}.woff2)}}"
             for w in (400, 500, 600) for s in ("normal", "italic"))

def com_controle(svg, nome):
    def rot(m):
        c = m.group(0)
        x = float(re.search(r'cx="([\d.]+)"', c).group(1)); y = float(re.search(r'cy="([\d.]+)"', c).group(1))
        n = re.search(r'data-nome="([^"]+)"', c).group(1)
        r, fs = {"sp": (7, 20), "regiao": (5, 14)}.get(nome, (4, 10))
        return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="#E0115F" stroke="#fff" stroke-width="2"/>'
                f'<text x="{x+r+3}" y="{y}" style="font:700 {fs}px sans-serif;fill:#E0115F;text-anchor:start;stroke:#fff;stroke-width:3;paint-order:stroke">{n}</text>')
    return re.sub(r'<circle [^>]*data-nome[^>]*/>', rot, svg).replace('<g id="controle" display="none"', '<g id="controle"')

with sync_playwright() as p:
    b = p.chromium.launch(channel="chrome")
    for nome, largura in [(n, l) for n, l in (("brasil", 1000), ("sp", 1600), ("regiao", 1400))
                          if n in os.environ.get("MAPAS", "brasil,sp,regiao").split(",")]:
        svg = (D / f"{nome}.svg").read_text(encoding="utf-8")
        svg = svg[svg.index("<svg"):]
        vb = [float(v) for v in re.search(r'viewBox="([^"]+)"', svg).group(1).split()]
        alt = round(largura * vb[3] / vb[2])
        for suf, s in (("", svg), ("-controle", com_controle(svg, nome))):
            s = re.sub(r'width="[\d.]+" height="[\d.]+"', f'width="{largura}" height="{alt}"', s, count=1)
            pg = b.new_page(viewport={"width": largura, "height": alt})
            pg.set_content(f"<html><head><style>{ff} body{{margin:0}} svg{{display:block}}</style></head><body>{s}</body></html>")
            pg.wait_for_timeout(400)
            pg.screenshot(path=str(D / f"preview-{nome}{suf}.png"))
            pg.close()
        print("ok", nome)
    b.close()
