# Mapa do Metrô de SP — Promessa vs Realidade (design curto)

## Intenção
Cidadão comum vê a rede do Metrô de SP (só metrô: Metrô, ViaQuatro, ViaMobilidade, Linha Uni; SEM CPTM)
e responde: "o metrô está progredindo de verdade?" — medido por PROMESSAS (datas anunciadas) vs REALIDADE (entrega).

## Abordagem escolhida (opção 1)
- Mapa Leaflet + OpenStreetMap, linhas nas cores oficiais; estilo do traço = status
  (sólido = operando, tracejado = obras, pontilhado cinza/vermelho = paralisada, fino translúcido = planejada).
- Clique em trecho/linha → painel lateral com histórico de promessas (cada uma com fonte clicável),
  entrega real ou previsão atual, e "anos de atraso".
- Aba "Promessas": gráfico tipo Gantt (barra prometida vs barra real/previsão) por trecho.
- Placar no topo: km operando / em obras / paralisados / planejados, % de promessas cumpridas no prazo,
  atraso médio (anos).
- Filtros por status. Página única, autocontida (Leaflet via cdnjs), publicada como artifact.

## Não-objetivos
CPTM, ônibus, BRT, horários, lotação, traçado geográfico exato dos trilhos (traçado = ligação entre estações em ordem).

## Anti-objetivos
Dado sem fonte; tom panfletário (mostrar fatos, deixar o cidadão julgar).

## Contrato de dados (ver schema.md)
Os dados entram num <script id="dados" type="application/json"> no index.html, substituindo o marcador
/*__DADOS__*/. O builder usa data/mock.json enquanto a pesquisa não termina.
