#!/usr/bin/env python3
"""Injeta os dados JSON no index.html.

Uso: python3 build.py data/mock.json out/preview.html [index.html]
"""
import json
import os
import sys
from pathlib import Path

MARCADOR = "/*__DADOS__*/"


def main(argv):
    if len(argv) not in (3, 4):
        sys.exit("uso: python3 build.py <dados.json> <saida.html> [template.html]")
    dados_path, saida_path = argv[1], argv[2]
    raiz = os.path.dirname(os.path.abspath(__file__))
    template_path = argv[3] if len(argv) == 4 else os.path.join(raiz, "template.html")

    with open(dados_path, encoding="utf-8") as f:
        dados = json.load(f)  # valida o JSON
    # anexos opcionais: IPCA (IBGE) e comparações de custo curadas
    _raiz = Path(__file__).resolve().parent
    # coordenadas reais das estações (OSM/GTFS) por cima das estimadas
    _ov = Path(__file__).resolve().parent / "data/coords_override.json"
    if _ov.exists():
        _o = json.loads(_ov.read_text(encoding="utf-8"))
        for _e in dados.get("estacoes", []):
            if _e["id"] in _o["coords"]:
                _e["lat"], _e["lng"] = _o["coords"][_e["id"]]
            if _e["id"] in _o.get("status", {}):
                _e["status"] = _o["status"][_e["id"]]
    for _arq in ("data/ipca.json", "data/comparacoes.json"):
        _p = _raiz / _arq
        if _p.exists():
            _extra = json.loads(_p.read_text(encoding="utf-8"))
            if _arq.endswith("ipca.json"):
                dados["ipca"] = _extra
            else:
                dados.update(_extra)
    with open(template_path, encoding="utf-8") as f:
        html = f.read()

    n = html.count(MARCADOR)
    if n != 1:
        sys.exit(f"erro: marcador {MARCADOR} aparece {n} vezes em {template_path} (esperado 1)")

    js = json.dumps(dados, ensure_ascii=False, separators=(",", ":"))
    # Evita fechar a tag <script> ou abrir comentário HTML dentro do bloco de dados.
    js = js.replace("</", "<\\/").replace("<!--", "<\\u0021--")

    saida = html.replace(MARCADOR, js, 1)
    # mapas-base SVG (opcionais): basemap/brasil.svg e basemap/sp.svg
    import re
    raiz = Path(__file__).resolve().parent
    for marca, arq in (("/*__SVG_BR__*/", "basemap/brasil.svg"), ("/*__SVG_SP__*/", "basemap/sp.svg"), ("/*__SVG_RG__*/", "basemap/regiao.svg")):
        f = raiz / arq
        svg = f.read_text(encoding="utf-8") if f.exists() else ""
        svg = re.sub(r"<\?xml[^>]*\?>", "", svg)
        svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S).strip()
        saida = saida.replace(marca, svg, 1)
    os.makedirs(os.path.dirname(os.path.abspath(saida_path)), exist_ok=True)
    with open(saida_path, "w", encoding="utf-8") as f:
        f.write(saida)
    print(f"ok: {saida_path} ({len(saida)} bytes, {len(dados.get('linhas', []))} linhas)")


if __name__ == "__main__":
    main(sys.argv)
