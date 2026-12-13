#!/usr/bin/env python3
"""Gera os mapas-base SVG (Brasil e Grande São Paulo) a partir de dados geográficos reais.

Saídas:
  basemap/brasil.svg  — lat 6.0 a -34.5, lng -74.5 a -33.5
  basemap/sp.svg      — lat -23.30 a -23.85, lng -46.95 a -46.30
  basemap/regiao.svg  — lat -22.70 a -24.05, lng -47.25 a -45.95 (macrometrópole; zoom 8–10)

Projeção Web Mercator (EPSG:3857); o viewBox cobre exatamente os limites, sem margem,
para alinhar com L.svgOverlay (que estica o SVG linearmente em coordenadas Mercator).

Fontes (baixadas para SRC antes de rodar; ver docstring de cada carregador):
  IBGE  Malha Municipal 2024 (BR_UF_2024, SP_Municipios_2024)  geoftp.ibge.gov.br
  IBGE  BC250 versão 2023 (hid_massa_dagua_a, lml_area_densamente_edificada_a,
        rod_trecho_rodoviario_l, lml_capital_p)                 geoftp.ibge.gov.br
  Natural Earth 10m admin_0_countries (domínio público)          github.com/nvkelso/natural-earth-vector
  Prefeitura de SP / GeoSampa – camadas do PDE 2014 em GeoJSON   github.com/nucleo-digital/sp-mapas
  Prefeitura de SP / GeoSampa – distritos                         github.com/codigourbano/distritos-sp
  OpenStreetMap (ODbL) – extrato do centro de SP do r5py          github.com/r5py/r5py.sampledata.sao_paulo
  OpenStreetMap (ODbL) – relações de rios (regiao.svg), API 0.6   api.openstreetmap.org/api/0.6/relation/<id>/full
        salvas como $RIOS_OSM/r<id>.xml (padrão /tmp/rios); ids em RIOS_OSM

Uso: python3 scripts/build_basemap.py [SRC]   (SRC padrão: /tmp/src; MAPAS=regiao para gerar só um)
"""
import json
import math
import os
import sys

import shapefile  # pyshp
from shapely.geometry import (box, shape, mapping, Polygon, MultiPolygon, LineString,
                              MultiLineString, GeometryCollection, Point)
from shapely.ops import unary_union, polylabel, linemerge, transform
from shapely import make_valid

SRC = sys.argv[1] if len(sys.argv) > 1 else "/tmp/src"
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(RAIZ, "basemap")
FONTE = 'font-family="Barlow, sans-serif"'

# ---------------------------------------------------------------- projeção

R = 6378137.0


def merc(lon, lat):
    return (R * math.radians(lon), R * math.log(math.tan(math.pi / 4 + math.radians(lat) / 2)))


class Quadro:
    """Converte lon/lat -> unidades do viewBox (Web Mercator linear)."""

    def __init__(self, lat_n, lat_s, lng_w, lng_e, largura):
        self.lat_n, self.lat_s, self.lng_w, self.lng_e = lat_n, lat_s, lng_w, lng_e
        self.x0, self.y1 = merc(lng_w, lat_n)
        self.x1, self.y0 = merc(lng_e, lat_s)
        self.s = largura / (self.x1 - self.x0)
        self.W = largura
        self.H = (self.y1 - self.y0) * self.s

    def xy(self, lon, lat):
        X, Y = merc(lon, lat)
        return ((X - self.x0) * self.s, (self.y1 - Y) * self.s)

    def proj(self, geom):
        def f(x, y, z=None):
            X = [self.xy(a, b) for a, b in zip(x, y)]
            return tuple(p[0] for p in X), tuple(p[1] for p in X)
        return transform(f, geom)

    def caixa(self, margem=0.0):
        dx = (self.lng_e - self.lng_w) * margem
        dy = (self.lat_n - self.lat_s) * margem
        return box(self.lng_w - dx, self.lat_s - dy, self.lng_e + dx, self.lat_n + dy)


# ---------------------------------------------------------------- leitura

def ler_shp(caminho, filtro=None, enc=None):
    r = shapefile.Reader(caminho, encoding=enc) if enc else shapefile.Reader(caminho)
    out = []
    for sr in r.iterShapeRecords():
        rec = sr.record.as_dict()
        if filtro and not filtro(rec, sr.shape):
            continue
        if not sr.shape.points:
            continue
        out.append((make_valid(shape(sr.shape.__geo_interface__)), rec))
    return out


def ler_geojson(caminho, filtro=None):
    d = json.load(open(caminho, encoding="utf-8"))
    out = []
    for f in d["features"]:
        if f["geometry"] is None:
            continue
        if filtro and not filtro(f["properties"]):
            continue
        out.append((make_valid(shape(f["geometry"])), f["properties"]))
    return out


def bbox_toca(bb):
    def f(rec, shp):
        b = shp.bbox
        return b[2] >= bb[0] and b[0] <= bb[2] and b[3] >= bb[1] and b[1] <= bb[3]
    return f


# ---------------------------------------------------------------- SVG

def so_poligonos(g):
    if g.is_empty:
        return []
    if isinstance(g, Polygon):
        return [g]
    if isinstance(g, (MultiPolygon, GeometryCollection)):
        return [p for x in g.geoms for p in so_poligonos(x)]
    return []


def so_linhas(g):
    if g.is_empty:
        return []
    if isinstance(g, LineString):
        return [g]
    if isinstance(g, (MultiLineString, GeometryCollection)):
        return [p for x in g.geoms for p in so_linhas(x)]
    return []


def _num(v):  # v em décimos (int)
    s = f"{v / 10:.1f}"
    if s.endswith(".0"):
        s = s[:-2]
    if s.startswith("0."):
        s = s[1:]
    elif s.startswith("-0."):
        s = "-" + s[2:]
    return s


def _anel(coords, fechar):
    pts = [(round(x * 10), round(y * 10)) for x, y in coords]
    limp = [pts[0]]
    for p in pts[1:]:
        if p != limp[-1]:
            limp.append(p)
    if fechar and len(limp) > 1 and limp[-1] == limp[0]:
        limp.pop()
    if len(limp) < (3 if fechar else 2):
        return ""
    s = f"M{_num(limp[0][0])} {_num(limp[0][1])}l"
    partes = []
    for (ax, ay), (bx, by) in zip(limp, limp[1:]):
        dx, dy = bx - ax, by - ay
        partes.append(_num(dx) + ("" if _num(dy).startswith("-") else " ") + _num(dy))
    # compacta: separador só quando necessário
    s += " ".join(partes).replace(" -", "-")
    return s + ("z" if fechar else "")


def d_poligonos(polys):
    out = []
    for p in polys:
        out.append(_anel(p.exterior.coords, True))
        for i in p.interiors:
            out.append(_anel(i.coords, True))
    return "".join(out)


def d_linhas(linhas):
    return "".join(_anel(l.coords, False) for l in linhas)


def simplifica_pol(g, tol, area_min):
    g = g.simplify(tol, preserve_topology=True)
    ps = []
    for p in so_poligonos(g):
        if p.area < area_min:
            continue
        ints = [i for i in p.interiors if Polygon(i).area >= area_min]
        ps.append(Polygon(p.exterior, ints))
    return ps


# Estilos dos rótulos como atributos de apresentação (sem <style>: o SVG vai embutido na página
# e um <style> interno vazaria para o documento inteiro).
_BASE = ('font-family="Barlow, sans-serif" text-anchor="middle" dominant-baseline="central" '
         'paint-order="stroke" stroke-linejoin="round"')
ESTILOS = {
    # brasil
    "uf": 'font-weight="600" font-size="13" letter-spacing="0.8" fill="#9C917C" stroke="#F7F3EA" stroke-width="3"',
    "uf sp": 'font-weight="600" font-size="14" letter-spacing="0.8" fill="#8A5A1E" stroke="#F6E3C6" stroke-width="3"',
    "viz": 'font-style="italic" font-weight="500" font-size="13" letter-spacing="1.6" fill="#BDB6A8"',
    "mar": 'font-style="italic" font-weight="500" font-size="15" letter-spacing="4.5" fill="#9EBFD0"',
    # sp
    "mun": 'font-weight="600" font-size="19" letter-spacing="2.7" fill="#ADA390" stroke="#ECE8DD" stroke-width="4"',
    "bai": 'font-weight="500" font-size="17" letter-spacing="0.9" fill="#8E8573" stroke="#FCFBF7" stroke-width="4"',
    "agu": 'font-style="italic" font-weight="500" font-size="17" letter-spacing="1" fill="#6E9DB8" stroke="#CFE4EF" stroke-width="3"',
    "agl": 'font-style="italic" font-weight="500" font-size="15" letter-spacing="0.9" fill="#6E9DB8" stroke="#FCFBF7" stroke-width="4"',
    "par": 'font-style="italic" font-weight="500" font-size="15" fill="#6F9A5B" stroke="#FCFBF7" stroke-width="4"',
    # regiao (viewBox de 1000 de largura: ~0,95 px por unidade no zoom 10, ~0,47 no zoom 9)
    "cid1": 'font-weight="600" font-size="25" letter-spacing="2.5" fill="#8A7E68" stroke="#F7F4EC" stroke-width="5"',
    "cid2": 'font-weight="600" font-size="19" letter-spacing="1.6" fill="#9C917C" stroke="#F7F4EC" stroke-width="4"',
    "cid3": 'font-weight="500" font-size="15" letter-spacing="1" fill="#A89E89" stroke="#F7F4EC" stroke-width="3.5"',
    "uf2": 'font-weight="600" font-size="20" letter-spacing="6" fill="#BDB6A8" stroke="#ECE9E2" stroke-width="3"',
    "mar2": 'font-style="italic" font-weight="500" font-size="18" letter-spacing="5" fill="#8FB4C8"',
    "agu2": 'font-style="italic" font-weight="500" font-size="14" letter-spacing="0.8" fill="#6E9DB8" stroke="#F3F0E8" stroke-width="3"',
}


def texto(x, y, t, cls, extra=""):
    t = t.replace("&", "&amp;")
    return f'<text x="{x:.1f}" y="{y:.1f}" {_BASE} {ESTILOS[cls]}{extra}>{t}</text>'


def controle(q, pts=None):
    pts = pts or [("Praça da Sé", -23.5503, -46.6339), ("Estação da Luz", -23.5346, -46.6353),
                  ("Congonhas", -23.6273, -46.6566), ("Pico do Jaraguá", -23.4564, -46.7667)]
    out = []
    for nome, la, lo in pts:
        x, y = q.xy(lo, la)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{max(q.W, q.H) / 250:.1f}" data-nome="{nome}" '
                   f'data-lat="{la}" data-lng="{lo}"/>')
    return out


def cabecalho(q, titulo, fontes):
    return (f"<!--\n  {titulo}\n"
            f"  Projeção: Web Mercator (EPSG:3857). O viewBox (0 0 {q.W:.0f} {q.H:.1f}) corresponde EXATAMENTE a\n"
            f"  lat {q.lat_n} (topo) a {q.lat_s} (base), lng {q.lng_w} (esq.) a {q.lng_e} (dir.), sem margem.\n"
            f"  Uso: L.svgOverlay(svgEl, [[{q.lat_s}, {q.lng_w}], [{q.lat_n}, {q.lng_e}]]).\n"
            f"  Gerado por scripts/build_basemap.py (geometrias simplificadas; coordenadas com 1 casa decimal).\n"
            f"  Fontes dos dados:\n" + "".join(f"   - {f}\n" for f in fontes) + "-->\n")


# ================================================================ BRASIL

def brasil():
    q = Quadro(6.0, -34.5, -74.5, -33.5, 1000)
    cx = q.caixa(0.03)
    bb = cx.bounds
    tol, amin = 0.45, 1.5

    ufs = ler_shp(f"{SRC}/ibge/uf/BR_UF_2024")
    paises = ler_geojson(f"{SRC}/ne/ne_10m_admin_0_countries.geojson")
    caps = ler_shp(f"{SRC}/ibge/bc250/lml_capital_p", enc="utf-8")

    br = unary_union([g for g, _ in ufs])
    viz = []
    for g, p in paises:
        if p.get("ADM0_A3") == "BRA" or not g.intersects(cx):
            continue
        # estende o vizinho levemente para dentro do Brasil (coberto pelos estados),
        # evitando frestas entre a fronteira do Natural Earth e a do IBGE
        g2 = unary_union([g, g.buffer(0.15).intersection(br.buffer(0.02))]).intersection(cx)
        viz.append((g2, p.get("NAME_PT") or p.get("NAME")))

    def P(g):
        return q.proj(g.intersection(cx))

    est = []
    for g, rec in ufs:
        est.append((rec["SIGLA_UF"], simplifica_pol(P(g), tol, amin), g))
    br_s = simplifica_pol(P(br), tol, amin)

    cores = dict(oceano="#DCEAF1", viz="#EFEDE7", viz_borda="#DEDAD0", uf="#F5F0E4", uf_borda="#D6CBB4",
                 sp="#F3D9B1", sp_borda="#C9A877", br_borda="#BBA984", sombra="#8C7A5B",
                 sigla="#9C917C", cap="#6E6453")

    s = []
    s.append('<?xml version="1.0" encoding="UTF-8"?>\n')
    s.append(cabecalho(q, "Mapa-base: Brasil (estados e capitais)", [
        "IBGE – Malha Municipal 2024, Unidades da Federação (BR_UF_2024). Dados públicos do IBGE (uso livre com citação da fonte).",
        "IBGE – BC250 (Base Cartográfica Contínua 1:250.000, versão 2023), camada lml_capital_p (capitais).",
        "Natural Earth 10m admin_0_countries (países vizinhos) – domínio público.",
    ]))
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
             f'viewBox="0 0 {q.W:.0f} {q.H:.1f}" width="{q.W:.0f}" height="{q.H:.0f}" preserveAspectRatio="none">\n')
    s.append(f'<defs><path id="br-contorno" d="{d_poligonos(br_s)}"/></defs>\n')

    # água: oceano como fundo
    s.append(f'<g id="agua"><rect x="0" y="0" width="{q.W:.0f}" height="{q.H:.1f}" fill="{cores["oceano"]}"/></g>\n')

    # terra
    s.append('<g id="terra" stroke-linejoin="round" stroke-linecap="round">\n')
    s.append(f'<g id="vizinhos" fill="{cores["viz"]}" stroke="{cores["viz_borda"]}" stroke-width="1">')
    for g, nome in viz:
        ps = simplifica_pol(q.proj(g), tol, amin)
        if ps:
            s.append(f'<path d="{d_poligonos(ps)}"/>')
    s.append("</g>\n")
    s.append(f'<use href="#br-contorno" xlink:href="#br-contorno" transform="translate(3 4)" '
             f'fill="{cores["sombra"]}" opacity=".17"/>\n')
    s.append(f'<g id="estados" fill="{cores["uf"]}" fill-rule="evenodd">')
    for sig, ps, _ in est:
        if sig == "SP":
            continue
        s.append(f'<path id="uf-{sig}" d="{d_poligonos(ps)}"/>')
    sp = [e for e in est if e[0] == "SP"][0]
    s.append(f'<path id="uf-SP" fill="{cores["sp"]}" d="{d_poligonos(sp[1])}"/>')
    s.append("</g>\n</g>\n")

    s.append('<g id="parques"/>\n<g id="vias"/>\n')

    # limites
    s.append('<g id="limites" fill="none" stroke-linejoin="round" stroke-linecap="round">\n')
    s.append(f'<g stroke="{cores["uf_borda"]}" stroke-width="1.1">')
    for sig, ps, _ in est:
        s.append(f'<path d="{d_poligonos(ps)}"/>')
    s.append("</g>\n")
    s.append(f'<path d="{d_poligonos(sp[1])}" stroke="{cores["sp_borda"]}" stroke-width="1.8"/>\n')
    s.append(f'<use href="#br-contorno" xlink:href="#br-contorno" stroke="{cores["br_borda"]}" stroke-width="2.2"/>\n')
    s.append("</g>\n")

    # rótulos
    s.append(f'<g id="rotulos" {FONTE}>\n')
    # siglas: polo de inacessibilidade do estado; os estados pequenos do litoral ganham
    # rótulo deslocado para o mar com fio-guia (deslocamentos em unidades do viewBox)
    desloc = {"AL": (30, 18), "SE": (26, 22),
              "ES": (30, 10), "RJ": (26, 22), "DF": (0, 0), "SC": (0, 0)}
    s.append('<g id="siglas">')
    for sig, ps, g in est:
        maior = max(so_poligonos(g), key=lambda p: p.area)
        pl = polylabel(maior, tolerance=0.01)
        x, y = q.xy(pl.x, pl.y)
        if sig == "DF":
            x, y = x + 12, y - 9
        dx, dy = desloc.get(sig, (0, 0))
        if dx or dy:
            s.append(f'<path d="M{x:.1f} {y:.1f}l{dx * .8:.1f} {dy * .8:.1f}" stroke="#C3B8A2" stroke-width="1" fill="none"/>')
        cls = "uf sp" if sig == "SP" else "uf"
        s.append(texto(x + dx, y + dy, sig, cls))
    s.append("</g>\n")
    s.append('<g id="capitais" fill="%s" stroke="#FFFFFF" stroke-width="1.2">' % cores["cap"])
    for g, rec in caps:
        x, y = q.xy(g.x, g.y)
        r = 3.4 if rec["tipocapita"] == "Capital federal" else 2.6
        extra = ' fill="#8A5A1E"' if rec["nome"] == "São Paulo" else ""
        s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}"{extra}><title>{rec["nome"]}</title></circle>')
    s.append("</g>\n")
    # nomes dos vizinhos (apagados) e do oceano
    s.append('<g id="paises">')
    for nome, lo, la in [("ARGENTINA", -61.5, -31.0), ("PARAGUAI", -58.4, -23.3), ("BOLÍVIA", -64.5, -16.5),
                         ("PERU", -72.6, -11.8), ("COLÔMBIA", -71.5, 1.8), ("VENEZUELA", -65.0, 5.2),
                         ("URUGUAI", -55.9, -32.9)]:
        x, y = q.xy(lo, la)
        s.append(texto(x, y, nome, "viz"))
    x, y = q.xy(-40.0, -29.0)
    s.append(texto(x, y, "OCEANO ATLÂNTICO", "mar"))
    s.append("</g>\n</g>\n")

    s.append('<g id="controle" display="none" fill="#E0115F">' + "".join(controle(q)) + "</g>\n")
    s.append("</svg>\n")
    salvar("brasil.svg", "".join(s))
    return q


# ================================================================ SÃO PAULO

def sp():
    q = Quadro(-23.30, -23.85, -46.95, -46.30, 2000)
    cx = q.caixa(0.02)
    bb = cx.bounds
    M = f"{SRC}/sp-mapas/mapas"

    def P(g):
        return q.proj(g.intersection(cx))

    # --- dados
    muns = ler_shp(f"{SRC}/ibge/mun/SP_Municipios_2024", bbox_toca(bb))
    muns = [(g, r) for g, r in muns if g.intersects(cx)]
    msp = [g for g, r in muns if r["CD_MUN"] == "3550308"][0]
    urb = ler_shp(f"{SRC}/ibge/bc250/lml_area_densamente_edificada_a", bbox_toca(bb), enc="utf-8")
    agua = ler_shp(f"{SRC}/ibge/bc250/hid_massa_dagua_a", bbox_toca(bb), enc="utf-8")
    rios = ler_geojson(f"{M}/05_Hidrografia_Rios.geojson",
                       lambda p: p["NOME_RIOS"] in ("Rio Tietê", "Rio Pinheiros", "Rio Tamanduateí"))
    rods = ler_shp(f"{SRC}/ibge/bc250/rod_trecho_rodoviario_l", bbox_toca(bb), enc="utf-8")
    n1 = ler_geojson(f"{M}/15_Viario_Estrutural_N1.geojson")
    rodoanel_pde = ler_geojson(f"{M}/08_Rodoanel.geojson", lambda p: p["TIPO"] == "EXISTENTE")
    parques = []
    for arq in ("05_Parques_Estaduais_Protecao_Integral", "05_Parques_Estaduais_Urbanos",
                "05_Parques_Municipais_existentes"):
        parques += ler_geojson(f"{M}/{arq}.geojson", lambda p: (p.get("AREA_KM2") or 0) >= 0.25)
    distritos = ler_geojson(f"{SRC}/distritos-sp/distritos-sp.geojson")
    osm = ler_osm(f"{SRC}/r5sp/spo_osm.pbf")

    cores = dict(fundo="#E6E2D6", urb="#F0ECE3", msp="#F5F2EA", msp_urb="#FCFBF7", sombra="#8C7A5B",
                 agua="#CFE4EF", agua_borda="#A8CBDD", parque="#D8E8C9", parque_borda="#BCD5A8",
                 casco="#CEC7B8", via="#FFFFFF", lim="#CDC2AC", lim_sp="#B19F7E")

    tol, amin = 0.6, 2.0
    s = []
    s.append('<?xml version="1.0" encoding="UTF-8"?>\n')
    s.append(cabecalho(q, "Mapa-base: Grande São Paulo (município de SP e vizinhos)", [
        "IBGE – Malha Municipal 2024 (SP_Municipios_2024): limites municipais. Dados públicos do IBGE.",
        "IBGE – BC250 versão 2023: massas d'água (represas Billings e Guarapiranga, rio Tietê), área densamente edificada (mancha urbana), rodovias.",
        "Prefeitura de São Paulo / GeoSampa (SMDU) – camadas do Plano Diretor 2014 (hidrografia, parques municipais e estaduais, viário estrutural N1, Rodoanel), via github.com/nucleo-digital/sp-mapas.",
        "Prefeitura de São Paulo / GeoSampa – distritos (posição dos rótulos de bairros), via github.com/codigourbano/distritos-sp.",
        "© colaboradores do OpenStreetMap, licença ODbL – traçado da Av. Paulista (extrato do centro de SP publicado pelo r5py, github.com/r5py/r5py.sampledata.sao_paulo).",
    ]))
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
             f'viewBox="0 0 {q.W:.0f} {q.H:.1f}" width="{q.W:.0f}" height="{q.H:.0f}" preserveAspectRatio="none">\n')
    msp_s = simplifica_pol(P(msp), tol, amin)
    s.append(f'<defs><path id="sp-municipio" d="{d_poligonos(msp_s)}"/></defs>\n')

    # --- terra
    s.append('<g id="terra" stroke-linejoin="round" stroke-linecap="round">\n')
    s.append(f'<rect x="0" y="0" width="{q.W:.0f}" height="{q.H:.1f}" fill="{cores["fundo"]}"/>\n')
    urb_u = unary_union([g for g, _ in urb])
    ps = simplifica_pol(P(urb_u), tol, 6)
    s.append(f'<path id="mancha-urbana" d="{d_poligonos(ps)}" fill="{cores["urb"]}" fill-rule="evenodd"/>\n')
    s.append(f'<use href="#sp-municipio" xlink:href="#sp-municipio" transform="translate(5 7)" '
             f'fill="{cores["sombra"]}" opacity=".13"/>\n')
    s.append(f'<use href="#sp-municipio" xlink:href="#sp-municipio" fill="{cores["msp"]}" '
             f'stroke="{cores["msp"]}" stroke-width="1"/>\n')
    ps = simplifica_pol(P(urb_u.intersection(msp)), tol, 6)
    s.append(f'<path id="mancha-urbana-sp" d="{d_poligonos(ps)}" fill="{cores["msp_urb"]}" fill-rule="evenodd"/>\n')
    s.append("</g>\n")

    # --- água
    s.append(f'<g id="agua" stroke-linejoin="round" stroke-linecap="round">\n')
    linhas_rio = {}
    for g, p in rios:
        linhas_rio.setdefault(p["NOME_RIOS"], []).append(g)
    larg = {"Rio Tietê": 8, "Rio Pinheiros": 7, "Rio Tamanduateí": 5}
    for nome, gs in linhas_rio.items():
        d = d_linhas(so_linhas(P(unary_union(gs)).simplify(0.5)))
        s.append(f'<g data-nome="{nome}" fill="none"><path d="{d}" stroke="{cores["agua_borda"]}" '
                 f'stroke-width="{larg[nome] + 2.8}"/><path d="{d}" stroke="{cores["agua"]}" stroke-width="{larg[nome]}"/></g>')
    s.append("\n")
    corpos = unary_union([g for g, rec in agua if rec.get("nome") != "Oceano Atlântico"])
    ps = simplifica_pol(P(corpos), 0.5, 4)
    s.append(f'<path id="massas-dagua" d="{d_poligonos(ps)}" fill="{cores["agua"]}" stroke="{cores["agua_borda"]}" '
             f'stroke-width="1.4" fill-rule="evenodd"/>\n')
    s.append("</g>\n")

    # --- parques
    s.append(f'<g id="parques" fill="{cores["parque"]}" stroke="{cores["parque_borda"]}" stroke-width="1.4" '
             f'stroke-linejoin="round">')
    for g, p in parques:
        ps = simplifica_pol(P(g), 0.5, 3)
        if ps:
            s.append(f'<path d="{d_poligonos(ps)}"><title>{nome_parque(p["NOME"])}</title></path>')
    s.append("</g>\n")

    # --- vias
    principais = {"SP-021", "SP-348", "SP-330", "SP-015/SP-330", "BR-116", "BR-116/SP-060", "SP-070", "SP-160",
                  "SP-150", "SP-280", "SP-032/SP-280", "SP-270", "BR-381", "SP-015"}
    rodovias = [g for g, rec in rods if (rec.get("sigla") or "") in principais and rec["situacaofi"] == "Construída"]
    rodoanel = [g for g, rec in rods if rec.get("sigla") == "SP-021" and rec["situacaofi"] == "Construída"]
    rodoanel += [g for g, _ in rodoanel_pde]
    vias_exp = unary_union(rodovias + [g for g, _ in n1])
    vias_av = unary_union([g for g, _ in osm])
    rod_u = unary_union(rodoanel)

    def L(g, t=0.6):
        ls = so_linhas(P(g))
        if not ls:
            return ""
        return d_linhas([x.simplify(t) for x in so_linhas(linemerge(ls))])

    s.append('<g id="vias" fill="none" stroke-linejoin="round" stroke-linecap="round">\n')
    s.append(f'<g stroke="{cores["casco"]}"><path d="{L(vias_av)}" stroke-width="5.4"/>'
             f'<path d="{L(vias_exp)}" stroke-width="7"/><path d="{L(rod_u)}" stroke-width="8"/></g>\n')
    s.append(f'<g stroke="{cores["via"]}"><path data-tipo="avenidas" d="{L(vias_av)}" stroke-width="3"/>'
             f'<path data-tipo="vias-expressas-e-rodovias" d="{L(vias_exp)}" stroke-width="4.2"/>'
             f'<path data-tipo="rodoanel" d="{L(rod_u)}" stroke-width="5"/></g>\n')
    s.append("</g>\n")

    # --- limites
    s.append('<g id="limites" fill="none" stroke-linejoin="round" stroke-linecap="round">\n')
    s.append(f'<g stroke="{cores["lim"]}" stroke-width="1.6" stroke-dasharray="7 5">')
    for g, r in muns:
        if r["CD_MUN"] == "3550308":
            continue
        ps = simplifica_pol(P(g), tol, amin)
        if ps:
            s.append(f'<path d="{d_poligonos(ps)}"/>')
    s.append("</g>\n")
    s.append(f'<use href="#sp-municipio" xlink:href="#sp-municipio" stroke="{cores["lim_sp"]}" stroke-width="3"/>\n')
    s.append("</g>\n")

    # --- rótulos
    s.append(f'<g id="rotulos" {FONTE}>\n<g id="rotulos-municipios">')
    nomes_mun = {"Guarulhos", "Osasco", "Taboão da Serra", "Santo André", "São Bernardo do Campo",
                 "São Caetano do Sul", "Diadema", "Mauá", "Barueri", "Carapicuíba", "Cotia", "Embu das Artes",
                 "Mairiporã", "Caieiras", "Itaquaquecetuba", "Ferraz de Vasconcelos", "Poá", "Itapecerica da Serra",
                 "Santana de Parnaíba", "Arujá", "Ribeirão Pires", "Cajamar", "Francisco Morato", "Franco da Rocha"}
    dentro = q.caixa(-0.04)
    for g, r in muns:
        if r["NM_MUN"] not in nomes_mun:
            continue
        gi = g.intersection(dentro)
        polys = so_poligonos(gi)
        if not polys:
            continue
        maior = max(polys, key=lambda p: p.area)
        if maior.area < 2.5e-4:
            continue
        pl = polylabel(maior, tolerance=0.0005)
        x, y = q.xy(pl.x, pl.y)
        nome = r["NM_MUN"].upper()
        if nome == "SÃO BERNARDO DO CAMPO":
            nome = "S. BERNARDO DO CAMPO"
        if nome == "SÃO CAETANO DO SUL":
            nome = "S. CAETANO"
        s.append(texto(x, y, nome, "mun"))
    s.append("</g>\n<g id=\"rotulos-bairros\">")
    escolhidos = {"SANTANA": "Santana", "LAPA": "Lapa", "PINHEIROS": "Pinheiros", "BUTANTA": "Butantã",
                  "SANTO AMARO": "Santo Amaro", "IPIRANGA": "Ipiranga", "MOOCA": "Mooca", "TATUAPE": "Tatuapé",
                  "PENHA": "Penha", "ITAQUERA": "Itaquera", "SAO MIGUEL": "São Miguel", "CAPAO REDONDO": "Capão Redondo",
                  "FREGUESIA DO O": "Freguesia do Ó", "VILA MARIANA": "Vila Mariana", "JABAQUARA": "Jabaquara",
                  "TREMEMBE": "Tremembé", "SAPOPEMBA": "Sapopemba", "GRAJAU": "Grajaú", "PIRITUBA": "Pirituba",
                  "GUAIANASES": "Guaianases", "CIDADE ADEMAR": "Cidade Ademar"}
    for g, p in distritos:
        nome = escolhidos.get(p["ds_nome"])
        if not nome:
            continue
        maior = max(so_poligonos(g), key=lambda x: x.area)
        pl = polylabel(maior, tolerance=0.0003)
        ajuste = {"Butantã": (-0.004, -0.010), "Vila Mariana": (-0.008, 0), "Ipiranga": (0.010, 0.002)}
        ax, ay = ajuste.get(nome, (0, 0))
        x, y = q.xy(pl.x + ax, pl.y + ay)
        s.append(texto(x, y, nome.upper(), "bai"))
    s.append("</g>\n<g id=\"rotulos-agua-parques\">")
    for nome, cls, lo, la in rotulos_agua_parques(agua, parques, rios):
        x, y = q.xy(lo, la)
        s.append(texto(x, y, nome, cls))
    s.append("</g>\n</g>\n")

    s.append('<g id="controle" display="none" fill="#E0115F">' + "".join(controle(q)) + "</g>\n")
    s.append("</svg>\n")
    salvar("sp.svg", "".join(s))
    return q


def nome_parque(n):
    return {"Jarague": "Pico do Jaraguá", "Fontes do Ipiranga": "Parque do Estado (Fontes do Ipiranga)"}.get(n, n.title())


def rotulos_agua_parques(agua, parques, rios):
    """Rótulos posicionados no polo de inacessibilidade da geometria real correspondente."""
    out = []

    def pl_de(gs, recorte=None):
        g = unary_union(gs)
        if recorte is not None:
            g = g.intersection(recorte)
        maior = max(so_poligonos(g), key=lambda p: p.area)
        p = polylabel(maior, tolerance=0.0003)
        return p.x, p.y

    caixa = box(-46.93, -23.83, -46.32, -23.32)
    for nome, alvo in (("Represa Billings", "Represa Billings"), ("Represa Guarapiranga", "Represa Guarapiranga")):
        gs = [g for g, r in agua if r.get("nome") == alvo]
        if gs:
            x, y = pl_de(gs, caixa)
            out.append((nome, "agu", x, y))
    for alvo, rot in (("Serra da Cantareira", "Serra da Cantareira"), ("IBIRAPUERA", "Ibirapuera"),
                      ("Jarague", "Jaraguá"), ("Fontes do Ipiranga", "Parque do Estado"),
                      ("Villa Lobos", "Villa-Lobos"), ("DO CARMO", "Parque do Carmo")):
        gs = [g for g, p in parques if p["NOME"] == alvo]
        if gs:
            x, y = pl_de(gs)
            dy = {"Ibirapuera": -0.012, "Villa-Lobos": -0.009, "Parque do Carmo": 0.012,
                  "Jaraguá": 0.016, "Parque do Estado": 0.014}.get(rot, 0)
            out.append((rot, "par", x, y + dy))
    # rios: ponto ao longo da linha real (fração do comprimento)
    # rios: ponto da linha real que cruza um meridiano/paralelo escolhido, com afastamento lateral
    for nome, eixo, valor, dx, dy in (("Rio Tietê", "lng", -46.585, 0, 0.0075),
                                      ("Rio Pinheiros", "lat", -23.615, -0.021, 0),
                                      ("Rio Tamanduateí", "lat", -23.575, 0.024, 0)):
        gs = [g for g, p in rios if p["NOME_RIOS"] == nome]
        if not gs:
            continue
        corte = (LineString([(valor, -24), (valor, -23)]) if eixo == "lng"
                 else LineString([(-47, valor), (-46, valor)]))
        x = unary_union(gs).intersection(corte)
        if x.is_empty:
            continue
        pt = x.centroid
        out.append((nome, "agl", pt.x + dx, pt.y + dy))
    return out


# ================================================================ REGIÃO (macrometrópole)

RIOS_OSM = {  # relações waterway=river do OpenStreetMap (ODbL), baixadas de api.openstreetmap.org/api/0.6/relation/<id>/full
    421400: "Rio Tietê", 10340362: "Rio Pinheiros", 9791754: "Rio Tamanduateí", 9772316: "Rio Jundiaí",
    3278145: "Rio Atibaia", 8726435: "Rio Capivari", 11307915: "Rio Baquirivu-Guaçu", 8453222: "Rio Sorocaba",
}


def ler_rios_osm(pasta):
    import xml.etree.ElementTree as ET
    out = {}
    for rid, nome in RIOS_OSM.items():
        f = os.path.join(pasta, f"r{rid}.xml")
        if not os.path.exists(f):
            print("aviso: falta", f)
            continue
        r = ET.parse(f).getroot()
        nos = {n.get("id"): (float(n.get("lon")), float(n.get("lat"))) for n in r.findall("node")}
        linhas = []
        for w in r.findall("way"):
            pts = [nos[x.get("ref")] for x in w.findall("nd") if x.get("ref") in nos]
            if len(pts) > 1:
                linhas.append(LineString(pts))
        out[nome] = linemerge(unary_union(linhas))
    return out


def regiao():
    """Macrometrópole: Campinas/Jundiaí ao norte, Santos ao sul, Mogi a leste. Escala para zoom 8–10."""
    q = Quadro(-22.70, -24.05, -47.25, -45.95, 1000)
    cx = q.caixa(0.02)
    bb = cx.bounds

    def P(g):
        return q.proj(g.intersection(cx))

    ufs = ler_shp(f"{SRC}/ibge/uf/BR_UF_2024", bbox_toca(bb))
    muns = ler_shp(f"{SRC}/ibge/mun/SP_Municipios_2024", bbox_toca(bb))
    muns = [(g, r) for g, r in muns if g.intersects(cx)]
    msp = [g for g, r in muns if r["CD_MUN"] == "3550308"][0]
    urb = ler_shp(f"{SRC}/ibge/bc250/lml_area_densamente_edificada_a", bbox_toca(bb), enc="utf-8")
    agua = ler_shp(f"{SRC}/ibge/bc250/hid_massa_dagua_a", bbox_toca(bb), enc="utf-8")
    rods = ler_shp(f"{SRC}/ibge/bc250/rod_trecho_rodoviario_l", bbox_toca(bb), enc="utf-8")
    rodoanel_pde = ler_geojson(f"{SRC}/sp-mapas/mapas/08_Rodoanel.geojson", lambda p: p["TIPO"] == "EXISTENTE")
    rios = ler_rios_osm(os.environ.get("RIOS_OSM", "/tmp/rios"))

    terra = unary_union([g for g, _ in ufs]).intersection(cx)
    sp_uf = [g for g, r in ufs if r["SIGLA_UF"] == "SP"][0]
    mg_uf = [g for g, r in ufs if r["SIGLA_UF"] == "MG"][0]
    oceano = cx.difference(terra)

    cores = dict(fundo="#E6E2D6", urb="#F0ECE3", msp="#F5F2EA", msp_urb="#FCFBF7", sombra="#8C7A5B",
                 mg="#ECE9E2", agua="#CFE4EF", agua_borda="#A8CBDD", casco="#CEC7B8", via="#FFFFFF",
                 lim="#CDC2AC", lim_sp="#B19F7E", lim_uf="#B7A98E")
    tol, amin = 0.35, 0.4

    s = ['<?xml version="1.0" encoding="UTF-8"?>\n']
    s.append(cabecalho(q, "Mapa-base: região (macrometrópole de SP: Campinas, Jundiaí, Mogi das Cruzes, Santos)", [
        "IBGE – Malha Municipal 2024 (SP_Municipios_2024, BR_UF_2024): limites municipais e estaduais, linha de costa. Dados públicos do IBGE.",
        "IBGE – BC250 versão 2023: massas d'água (represas, estuários), área densamente edificada (mancha urbana), rodovias.",
        "© colaboradores do OpenStreetMap, licença ODbL – eixos dos rios Tietê, Pinheiros, Tamanduateí, Jundiaí, Atibaia, Capivari, Baquirivu-Guaçu e Sorocaba (relações waterway=river, API 0.6, dez/2026).",
        "Prefeitura de São Paulo / GeoSampa (PDE 2014) – Rodoanel existente, via github.com/nucleo-digital/sp-mapas.",
    ]))
    s.append(f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" '
             f'viewBox="0 0 {q.W:.0f} {q.H:.1f}" width="{q.W:.0f}" height="{q.H:.0f}" preserveAspectRatio="none">\n')
    msp_s = simplifica_pol(P(msp), tol, amin)
    s.append(f'<defs><path id="sp-municipio" d="{d_poligonos(msp_s)}"/></defs>\n')

    # --- terra (o oceano fica de fora: vai no grupo água)
    s.append('<g id="terra" stroke-linejoin="round" stroke-linecap="round">\n')
    s.append(f'<path id="terra-sp" d="{d_poligonos(simplifica_pol(P(sp_uf), tol, amin))}" fill="{cores["fundo"]}" '
             f'stroke="{cores["fundo"]}" stroke-width=".6"/>\n')
    s.append(f'<path id="terra-mg" d="{d_poligonos(simplifica_pol(P(mg_uf), tol, amin))}" fill="{cores["mg"]}" '
             f'stroke="{cores["mg"]}" stroke-width=".6"/>\n')
    urb_u = unary_union([g for g, _ in urb])
    s.append(f'<path id="mancha-urbana" d="{d_poligonos(simplifica_pol(P(urb_u), tol, 1.0))}" fill="{cores["urb"]}" '
             f'fill-rule="evenodd"/>\n')
    s.append(f'<use href="#sp-municipio" xlink:href="#sp-municipio" transform="translate(2.5 3.5)" '
             f'fill="{cores["sombra"]}" opacity=".13"/>\n')
    s.append(f'<use href="#sp-municipio" xlink:href="#sp-municipio" fill="{cores["msp"]}" stroke="{cores["msp"]}" stroke-width=".5"/>\n')
    s.append(f'<path id="mancha-urbana-sp" d="{d_poligonos(simplifica_pol(P(urb_u.intersection(msp)), tol, 1.0))}" '
             f'fill="{cores["msp_urb"]}" fill-rule="evenodd"/>\n')
    s.append("</g>\n")

    # --- água: rios (linhas OSM), massas d'água (BC250) e oceano (fora da terra do IBGE)
    s.append('<g id="agua" stroke-linejoin="round" stroke-linecap="round">\n')
    larg = {"Rio Tietê": 2.6, "Rio Pinheiros": 2.2}
    for nome, g in rios.items():
        d = d_linhas([x.simplify(0.3) for x in so_linhas(P(g))])
        if not d:
            continue
        w = larg.get(nome, 1.7)
        s.append(f'<g data-nome="{nome}" fill="none"><path d="{d}" stroke="{cores["agua_borda"]}" stroke-width="{w + 1.4:.1f}"/>'
                 f'<path d="{d}" stroke="{cores["agua"]}" stroke-width="{w}"/></g>')
    s.append("\n")
    corpos = unary_union([g for g, rec in agua if rec.get("nome") != "Oceano Atlântico"]).intersection(terra.buffer(0.002))
    s.append(f'<path id="massas-dagua" d="{d_poligonos(simplifica_pol(P(corpos), 0.3, 0.6))}" fill="{cores["agua"]}" '
             f'stroke="{cores["agua_borda"]}" stroke-width=".8" fill-rule="evenodd"/>\n')
    oc = simplifica_pol(P(oceano), tol, amin)
    s.append(f'<path id="oceano" d="{d_poligonos(oc)}" fill="{cores["agua"]}" fill-rule="evenodd"/>\n')
    # linha de costa = contorno da terra sem a moldura do recorte
    costa = P(terra).boundary.difference(box(0.5, 0.5, q.W - 0.5, q.H - 0.5).exterior.buffer(0.6))
    s.append(f'<path id="costa" d="{d_linhas([x.simplify(tol) for x in so_linhas(costa)])}" fill="none" '
             f'stroke="{cores["agua_borda"]}" stroke-width="1.2"/>\n')
    s.append("</g>\n")

    s.append('<g id="parques"/>\n')

    # --- vias (rodovias principais do BC250 + Rodoanel do GeoSampa)
    principais = {"SP-330", "SP-348", "BR-116", "BR-116/SP-060", "SP-060", "BR-381", "SP-070", "SP-280", "SP-270",
                  "SP-160", "SP-150", "SP-065", "SP-055/BR-101", "BR-101", "SP-055", "SP-248/055", "SP-088", "SP-098",
                  "SP-075", "SP-015/SP-330", "SP-015", "SP-032/SP-280", "SP-060/SP-270", "SP-056/SP-060"}
    rodovias = [g for g, rec in rods if (rec.get("sigla") or "").strip() in principais and rec["situacaofi"] != "Abandonada"]
    rodoanel = [g for g, rec in rods if (rec.get("sigla") or "").strip() == "SP-021" and rec["situacaofi"] == "Construída"]
    rodoanel += [g for g, _ in rodoanel_pde]

    def L(g, t=0.4):
        ls = so_linhas(P(g))
        return d_linhas([x.simplify(t) for x in so_linhas(linemerge(ls))]) if ls else ""

    d_rod, d_ane = L(unary_union(rodovias)), L(unary_union(rodoanel))
    s.append('<g id="vias" fill="none" stroke-linejoin="round" stroke-linecap="round">\n')
    s.append(f'<g stroke="{cores["casco"]}"><path d="{d_rod}" stroke-width="4.4"/><path d="{d_ane}" stroke-width="4.8"/></g>\n')
    s.append(f'<g stroke="{cores["via"]}"><path data-tipo="rodovias" d="{d_rod}" stroke-width="2.6"/>'
             f'<path data-tipo="rodoanel" d="{d_ane}" stroke-width="3"/></g>\n')
    s.append("</g>\n")

    # --- limites: municipais (tracejado, sem repetir trechos comuns nem a costa), SP–MG, município de SP
    s.append('<g id="limites" fill="none" stroke-linejoin="round" stroke-linecap="round">\n')
    bord = unary_union([g.boundary for g, _ in muns]).intersection(cx)
    bord = bord.difference(terra.boundary.buffer(0.0008))  # tira a linha de costa
    uf_lim = sp_uf.boundary.intersection(mg_uf.boundary.buffer(0.0008))
    bord = bord.difference(uf_lim.buffer(0.0008))
    s.append(f'<path data-tipo="municipios" d="{L(bord, tol)}" stroke="{cores["lim"]}" stroke-width=".9" stroke-dasharray="4 3"/>\n')
    s.append(f'<path data-tipo="sp-mg" d="{L(uf_lim, tol)}" stroke="{cores["lim_uf"]}" stroke-width="2.2" stroke-dasharray="9 3 2 3"/>\n')
    s.append(f'<use href="#sp-municipio" xlink:href="#sp-municipio" stroke="{cores["lim_sp"]}" stroke-width="1.6"/>\n')
    s.append("</g>\n")

    # --- rótulos: cidades no polo de inacessibilidade da maior mancha urbana do município (centro urbano real)
    s.append(f'<g id="rotulos" {FONTE}>\n<g id="rotulos-cidades">')
    cidades = [  # (nome IBGE, classe, rótulo)
        ("São Paulo", "cid1", "SÃO PAULO"), ("Campinas", "cid1", "CAMPINAS"), ("Santos", "cid1", "SANTOS"),
        ("Jundiaí", "cid2", "JUNDIAÍ"), ("Mogi das Cruzes", "cid2", "MOGI DAS CRUZES"), ("Guarulhos", "cid2", "GUARULHOS"),
        ("Santo André", "cid2", "SANTO ANDRÉ"), ("Osasco", "cid2", "OSASCO"), ("São Bernardo do Campo", "cid2", "S. BERNARDO"),
        ("Atibaia", "cid2", "ATIBAIA"), ("Bragança Paulista", "cid2", "BRAGANÇA PAULISTA"), ("Guarujá", "cid2", "GUARUJÁ"),
        ("Praia Grande", "cid2", "PRAIA GRANDE"), ("Indaiatuba", "cid2", "INDAIATUBA"),
        ("São Vicente", "cid3", "SÃO VICENTE"), ("Cubatão", "cid3", "CUBATÃO"), ("Bertioga", "cid3", "BERTIOGA"),
        ("Valinhos", "cid3", "VALINHOS"), ("Vinhedo", "cid3", "VINHEDO"), ("Louveira", "cid3", "LOUVEIRA"),
        ("Itatiba", "cid3", "ITATIBA"), ("Itupeva", "cid3", "ITUPEVA"), ("Cajamar", "cid3", "CAJAMAR"),
        ("Franco da Rocha", "cid3", "FRANCO DA ROCHA"), ("Francisco Morato", "cid3", "FCO. MORATO"),
        ("Mairiporã", "cid3", "MAIRIPORÃ"), ("Suzano", "cid3", "SUZANO"), ("Mauá", "cid3", "MAUÁ"),
        ("Ribeirão Pires", "cid3", "RIBEIRÃO PIRES"), ("Rio Grande da Serra", "cid3", "RIO GRANDE DA SERRA"),
        ("Cotia", "cid3", "COTIA"), ("Itapevi", "cid3", "ITAPEVI"), ("Barueri", "cid3", "BARUERI"),
        ("São Roque", "cid3", "SÃO ROQUE"), ("Ibiúna", "cid3", "IBIÚNA"), ("Itapecerica da Serra", "cid3", "ITAPECERICA"),
        ("Embu-Guaçu", "cid3", "EMBU-GUAÇU"), ("Santa Isabel", "cid3", "SANTA ISABEL"), ("Arujá", "cid3", "ARUJÁ"),
        ("Itaquaquecetuba", "cid3", "ITAQUAQUECETUBA"), ("Biritiba Mirim", "cid3", "BIRITIBA MIRIM"),
        ("Salesópolis", "cid3", "SALESÓPOLIS"), ("Campo Limpo Paulista", "cid3", "CAMPO LIMPO PTA."),
        ("Várzea Paulista", "cid3", "VÁRZEA PTA."), ("Itu", "cid3", "ITU"), ("Mairinque", "cid3", "MAIRINQUE"),
        ("Nazaré Paulista", "cid3", "NAZARÉ PTA."), ("Piracaia", "cid3", "PIRACAIA"), ("Jarinu", "cid3", "JARINU"),
        ("Extrema", "cid3", "EXTREMA"), ("Cabreúva", "cid3", "CABREÚVA"), ("Pirapora do Bom Jesus", "cid3", "PIRAPORA"),
        ("Santana de Parnaíba", "cid3", "STA. DE PARNAÍBA"), ("Diadema", "cid3", "DIADEMA"),
        ("São Caetano do Sul", "cid3", "S. CAETANO"), ("Taboão da Serra", "cid3", "TABOÃO"),
    ]
    tam = {"cid1": 25, "cid2": 19, "cid3": 15}
    # rótulos fixos (reservam espaço antes das cidades)
    fixos = [("OCEANO ATLÂNTICO", "mar2", -46.13, -24.028, 18 * 0.9), ("MINAS GERAIS", "uf2", -46.18, -22.78, 20 * 1.0)]
    ocupado = []
    for rot, cls, lo, la, k in fixos:
        x, y = q.xy(lo, la)
        ocupado.append((x - len(rot) * k / 2, y - 10, x + len(rot) * k / 2, y + 10))
    # rótulos de rios: ponto da linha real que cruza um meridiano escolhido (reservados antes das cidades)
    rot_rios = []
    for nome, valor, ddy in (("Rio Tietê", -46.10, 11), ("Rio Jundiaí", -46.97, 11), ("Rio Atibaia", -46.75, -9)):
        g = rios.get(nome)
        if g is None:
            continue
        xg = g.intersection(LineString([(valor, -24.1), (valor, -22.6)]))
        if xg.is_empty:
            continue
        x, y = q.xy(xg.centroid.x, xg.centroid.y)
        rot_rios.append((x, y + ddy, nome))
        ocupado.append((x - len(nome) * 4.6, y + ddy - 8, x + len(nome) * 4.6, y + ddy + 8))
    for nome, ufmun_cls, rot in cidades:
        cand = [(g, r) for g, r in muns if r["NM_MUN"] == nome]
        if not cand:
            # Extrema (MG) não está na malha de SP: usa a mancha urbana dentro de MG
            if nome == "Extrema":
                pol = so_poligonos(urb_u.intersection(mg_uf).intersection(box(-46.40, -22.92, -46.25, -22.80)))
            else:
                continue
        else:
            g = cand[0][0]
            if nome == "Guarujá":  # ignora Vicente de Carvalho (lado continental, colado em Santos)
                g = g.intersection(box(-46.29, -24.1, -46.0, -23.9))
            pol = so_poligonos(urb_u.intersection(g))
            if not pol:
                pol = so_poligonos(g)
        pol = [p for p in pol if p.intersects(q.caixa(-0.03))]
        if not pol:
            continue
        maior = max(pol, key=lambda p: p.area)
        pl = polylabel(maior, tolerance=0.0005)
        x, y = q.xy(pl.x, pl.y)
        if nome == "São Paulo":
            x, y = q.xy(-46.66, -23.585)  # centro do município, longe do ponto da Sé
        fs = tam[ufmun_cls]
        w = len(rot) * (fs * 0.66 + {"cid1": 2.5, "cid2": 1.6, "cid3": 1.0}[ufmun_cls]) + 8  # + folga
        # tenta o centro urbano e, se colidir, posições vizinhas (abaixo, acima, à direita, à esquerda)
        livre = None
        for ox, oy in ((0, 0), (0, fs * 1.25), (0, -fs * 1.25), (w * 0.55, 0), (-w * 0.55, 0)):
            caixa = (x + ox - w / 2, y + oy - fs * 0.6, x + ox + w / 2, y + oy + fs * 0.6)
            if caixa[0] < 4 or caixa[2] > q.W - 4 or caixa[1] < 4 or caixa[3] > q.H - 4:
                continue
            if any(not (caixa[2] < o[0] or caixa[0] > o[2] or caixa[3] < o[1] or caixa[1] > o[3]) for o in ocupado):
                continue
            livre = (ox, oy)
            break
        if livre is None:
            if os.environ.get("DEBUG_ROTULOS"):
                print("rótulo omitido por colisão:", rot)
            continue
        x, y = x + livre[0], y + livre[1]
        ocupado.append(caixa)
        s.append(texto(x, y, rot, ufmun_cls))
    s.append("</g>\n<g id=\"rotulos-agua\">")
    for rot, cls, lo, la, _ in fixos:
        x, y = q.xy(lo, la)
        s.append(texto(x, y, rot, cls))
    for alvo in ("Represa Billings", "Represa Guarapiranga"):
        gs = [g for g, r in agua if r.get("nome") == alvo]
        if gs:
            maior = max(so_poligonos(unary_union(gs)), key=lambda p: p.area)
            pl = polylabel(maior, tolerance=0.0003)
            x, y = q.xy(pl.x, pl.y)
            dx = {"Represa Billings": 0, "Represa Guarapiranga": -40}[alvo]
            s.append(texto(x + dx, y + 16, alvo.replace("Represa ", ""), "agu2"))
    for x, y, nome in rot_rios:
        s.append(texto(x, y, nome, "agu2"))
    s.append("</g>\n</g>\n")

    pts = [("Praça da Sé", -23.5503, -46.6339), ("Estação Jundiaí", -23.195337, -46.872349),
           ("Centro de Campinas", -22.9056, -47.0608), ("Centro de Santos", -23.9336, -46.3250)]
    s.append('<g id="controle" display="none" fill="#E0115F">' + "".join(controle(q, pts)) + "</g>\n")
    s.append("</svg>\n")
    salvar("regiao.svg", "".join(s))
    return q


def ler_osm(pbf):
    import osmium
    # O extrato cobre só um polígono pequeno do centro: das avenidas pedidas, apenas a
    # Paulista está completa nele (Rebouças, 23 de Maio e Radial Leste aparecem cortadas e são omitidas).
    nomes = {"Avenida Paulista"}
    classes = {"motorway", "trunk", "primary", "secondary", "trunk_link", "primary_link"}
    out = []

    class H(osmium.SimpleHandler):
        def way(self, w):
            if w.tags.get("name") in nomes and w.tags.get("highway") in classes:
                try:
                    out.append((LineString([(n.lon, n.lat) for n in w.nodes]), {"name": w.tags.get("name")}))
                except Exception:
                    pass

    H().apply_file(pbf, locations=True)
    return out


def salvar(nome, conteudo):
    os.makedirs(OUT, exist_ok=True)
    p = os.path.join(OUT, nome)
    with open(p, "w", encoding="utf-8") as f:
        f.write(conteudo)
    print(f"ok: {p} ({os.path.getsize(p) / 1024:.0f} KB)")


if __name__ == "__main__":
    # MAPAS=regiao python3 scripts/build_basemap.py  -> gera só os mapas pedidos (padrão: todos)
    pedidos = os.environ.get("MAPAS", "brasil,sp,regiao").split(",")
    if "brasil" in pedidos:
        brasil()
    if "sp" in pedidos:
        sp()
    if "regiao" in pedidos:
        regiao()
