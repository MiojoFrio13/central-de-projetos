# Extensão do schema (v2) — custos e paralisações

Novo propósito: o site deve PROBLEMATIZAR a ineficiência na entrega do metrô, para o cidadão
perceber atrasos, custos e promessas não cumpridas. Continua valendo: todo dado com fonte verificável;
fatos, não adjetivos sem base. Críticas se dirigem ao desempenho do poder público ao longo das gestões
(sempre atribuir "quem" prometeu/contratou).

Campos novos OPCIONAIS em cada trecho (além do schema.md):

```json
"custos": [
  {
    "data": "2013",
    "tipo": "orcamento_inicial",      // orcamento_inicial | contrato | aditivo | estimativa_atualizada | custo_final
    "valor_bi": 9.6,                   // R$ bilhões, NOMINAIS (valor da época)
    "escopo": "linha inteira",        // o que o valor cobre (linha inteira, trecho, obras civis, PPP total…)
    "fonte": { "titulo": "...", "veiculo": "...", "url": "https://..." },
    "nota": "opcional"
  }
],
"paralisacoes": [
  {
    "inicio": "2016-09",
    "fim": "2020-07",                  // null se ainda parada
    "motivo": "Consórcio Move São Paulo abandonou a obra (Lava Jato / falta de financiamento)",
    "fonte": { "titulo": "...", "veiculo": "...", "url": "https://..." }
  }
],
"problemas": [
  {
    "data": "2019",
    "tipo": "contrato_rescindido",     // contrato_rescindido | investigacao | acidente | aditivo | troca_empreiteira | outro
    "descricao": "1 frase factual",
    "fonte": { "titulo": "...", "veiculo": "...", "url": "https://..." }
  }
]
```

Regras: valores sempre nominais em R$ bilhões e com `escopo` explícito (não somar coisas de escopo diferente).
Se custos da linha inteira se repetirem em vários trechos, coloque-os SÓ no trecho principal da linha
e marque `"escopo": "linha inteira"`.

## v3 — trens (CPTM e Trem Intercidades)
- Novo campo OBRIGATÓRIO em cada linha: `"modo": "metro"` ou `"modo": "trem"`.
- Linhas de trem entram no mesmo array `linhas`, com ids "7".."13" e "TIC-norte" (Trem Intercidades Eixo Norte) etc.
- Estações de trem entram no mesmo array global `estacoes`; estações de integração (ex.: Luz, Brás, Barra Funda,
  Tamanduateí, Pinheiros, Santo Amaro, Tatuapé) aparecem UMA vez, com `linhas` listando metrô e trem juntos.
- Ids de estação novos não podem colidir com ids existentes de outra estação.

## v4 — km sobrepostos e projetos abandonados (correções da checagem de 13/12/2026)
Campos novos OPCIONAIS em cada trecho:

```json
"km_sobreposto": 101.0,                 // km do trecho que correm sobre via/corredor JÁ contado em outro trecho
"km_sobreposto_nota": "explicação (obrigatória se houver km_sobreposto)",
"km_sobreposto_fonte": { "titulo": "...", "veiculo": "...", "url": "https://..." },
"abandonado": true                      // projeto abandonado oficialmente (booleano)
```

Regras:
- `km` continua sendo a extensão do serviço/trecho (o que a fonte diz). **km de via nova** = `km − km_sobreposto` (mínimo 0).
  Todo somatório de km no front (placar "Extensão por situação", gráfico prometido × entregue, "Obras que já deveriam
  estar funcionando") usa o km de via nova. A ficha do trecho mostra os dois valores e a nota.
- `0 ≤ km_sobreposto ≤ km`; exige `km_sobreposto_nota` e `km_sobreposto_fonte` com URL (o validador checa).
- Exemplos: `TIC-norte-expresso` tem `km_sobreposto` = 101 (corredor da L7, 57 km, + corredor do TIM, 44 km);
  `TIC-oeste-principal` tem `km_sobreposto` = 24 (estimativa do compartilhamento com a L8 entre Água Branca e Barueri).
- Trecho com `"abandonado": true`: não entra em "trechos com prazo vencido", atraso médio, km (placar e balanço) nem
  "dívidas"; aparece à parte como "projeto abandonado" (lista, ficha, linha do tempo e nota no balanço). Suas datas
  prometidas continuam no "Cemitério de promessas" (são datas que passaram sem entrega) e seus adiamentos contam.
  Não pode ter `entrega_real`.

Regras de contagem do placar (front):
- **Entregue até a primeira data prometida**: só trechos com prazo vencido (`vencida`), pela primeira promessa.
- **Atraso médio**: só trechos com prazo vencido e com previsão/entrega (`vencida && atraso != null`).
- **Adiamentos**: mudança para data POSTERIOR à da promessa anterior (ano maior, ou mesmo ano e mês maior quando as duas
  têm mês); deduplicados por (linha, de, para, feita_em).
- **Obra parada**: só paralisações de obra já iniciada. Início congelado de obra que não começou vai em `problemas`.
- **Cemitério de promessas**: uma bolinha por (url, feita_em, previsao); situação do trecho mais atrasado
  (quebrada > no prazo > cumprida).
