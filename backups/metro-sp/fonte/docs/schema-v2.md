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
