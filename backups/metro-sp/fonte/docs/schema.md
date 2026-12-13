# Schema de dados — metro.json

```json
{
  "atualizado_em": "2026-12-13",
  "linhas": [
    {
      "id": "6",
      "nome": "Linha 6-Laranja",
      "cor": "#F28C28",
      "operador": "Linha Uni",
      "trechos": [
        {
          "id": "6-principal",
          "nome": "Brasilândia – São Joaquim",
          "status": "obras",
          "km": 15.3,
          "estacoes": ["brasilandia", "...", "sao-joaquim"],
          "anuncio_original": "2008-01-01",
          "promessas": [
            {
              "feita_em": "2008-01-01",
              "previsao": "2012",
              "quem": "Governo do Estado (gestão X)",
              "fonte": { "titulo": "...", "veiculo": "G1", "url": "https://..." },
              "nota": "opcional"
            }
          ],
          "entrega_real": null,
          "previsao_atual": "2026-12",
          "situacao_texto": "Resumo neutro de 1-3 frases sobre a situação atual.",
          "fontes_situacao": [{ "titulo": "...", "veiculo": "...", "url": "https://..." }]
        }
      ]
    }
  ],
  "estacoes": [
    {
      "id": "sao-joaquim",
      "nome": "São Joaquim",
      "linhas": ["1", "6"],
      "lat": -23.5613,
      "lng": -46.6384,
      "status": "operando",
      "inauguracao": "1975-02-17"
    }
  ]
}
```

## Regras
- `status` ∈ "operando" | "obras" | "paralisada" | "planejada".
- Datas: "YYYY", "YYYY-MM" ou "YYYY-MM-DD" (strings). O front usa o ano para cálculos.
- `estacoes` (dentro do trecho) = ids em ORDEM do traçado; o mapa desenha a polyline ligando-as.
  Uma estação compartilhada entre trechos/linhas aparece uma vez no array global `estacoes`.
- Linha operando inteira pode ser um único trecho; extensões/obras viram trechos separados.
- Atraso (anos) = ano(entrega_real ?? previsao_atual) − ano(primeira promessa.previsao). Sem previsão → "sem data".
- "Cumprida no prazo" = entrega_real existe e ano(entrega_real) ≤ ano(primeira previsao).
- `id` de estação: slug minúsculo sem acento, hífens.
- Toda promessa DEVE ter fonte com url. Se não houver fonte confiável, não incluir a promessa.
