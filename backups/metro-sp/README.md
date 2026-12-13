# Metrô e trens de São Paulo — Promessa vs Realidade

Mapa interativo que compara as datas prometidas para cada linha e extensão de metrô e trem de São Paulo com o que foi de fato entregue: atrasos, adiamentos, obras paradas, contratos rescindidos e custos corrigidos pela inflação. Toda promessa, custo e problema tem fonte.

- **Versão mais recente (Claude):** https://claude.ai/artifact/E55DLgYvQ4TA3hK7xyPR51
- **Cópia no GitHub Pages:** https://miojofrio13.github.io/central-de-projetos/backups/metro-sp/

## Como atualizar
```
cd fonte
python3 build.py data/metro.json ../index.html
```
`template.html` é a página com o marcador de dados; `build.py` injeta `data/metro.json`, as coordenadas reais (`data/coords_override.json`), o IPCA (`data/ipca.json`), as comparações de custo (`data/comparacoes.json`) e os mapas-base em `basemap/`.

## Fontes dos dados
Notícias e documentos citados item a item na página; IPCA: IBGE/SIDRA tabela 1737; mapas-base: IBGE (Malha Municipal 2024, BC250 2023), Prefeitura de SP/GeoSampa, OpenStreetMap (ODbL), Natural Earth; coordenadas das estações: OpenStreetMap e GTFS SPTrans. Detalhes e incertezas em `fonte/data/NOTAS.md`.
