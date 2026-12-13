# Checagem independente: "Metrô e trens de São Paulo: Promessa vs Realidade"

Data da checagem: 13/12/2026. Nenhum arquivo do projeto foi alterado; este documento é o único produto.

**Método:**
- O placar foi recalculado em Python a partir de `data/metro.json`, seguindo as regras de `docs/schema.md`.
- A página `out/metro-sp.html` (igual byte a byte ao build atual) foi aberta com Playwright nos modos Todos, Metrô e Trens.
- O IPCA foi conferido na API do SIDRA/IBGE (tabela 1737): os índices de 2009-09, 2010-06, 2013-11, 2015-11, 2026-03, 2026-06 e 2026-11 batem exatamente com `ipca.json`.
- As fontes foram abertas com WebFetch e as notícias recentes, procuradas com WebSearch.
- As 150 URLs foram testadas com curl.

**Números que a página mostra hoje (modo Todos):**
- Manchete: "Nenhum dos 23 trechos com prazo vencido foi entregue na data prometida. Atraso médio: 8,9 anos."
- Placar: 0% (0 de 23), 8,9 anos, 57 adiamentos, 12,6 anos de obra parada e 9 rescisões.
- Extensão por situação: 392,3 km operando, 175,7 km em obras, 0 km paralisados e 227,1 km planejados.
- Balanço: "339,7 km prometidos até hoje / 68,9 km entregues / faltam 270,8 km". Das 73 datas, 43 foram quebradas, 7 cumpridas e 23 estão no prazo. 13 trechos (270,8 km) aparecem como "dívidas".

O recálculo em Python reproduz todos esses números: o JS não tem bug de aritmética. Os problemas estão nas **regras de contagem**, nos **rótulos** e em alguns **dados**.

Legenda dos vereditos:
- **OK**: a fonte sustenta o que o site diz.
- **ERRADO**: a fonte contradiz, ou a regra produz um número falso para o rótulo.
- **IMPRECISO**: o essencial está certo, mas há exagero, atribuição ou data imprecisas.
- **NÃO VERIFICÁVEL**: não consegui abrir a fonte, ou não há notícia de dez/2026.

---

## A. Manchete, placar e métricas do balanço (maior destaque)

| # | Item | O que o site diz | O que os dados/fontes mostram | Veredito | Correção sugerida exata |
|---|---|---|---|---|---|
| A1 | Rótulo do placar `p-prazo` (index.html l.442) | "0% das promessas vencidas foram cumpridas no prazo" | O número conta **trechos** pela **primeira** promessa (0 de 23). Na mesma página, o balanço diz que "7 [datas] foram cumpridas": L4 2021-04→dez/2021, L13 2016→jan/2019, L13 2017→mar/2018, L17 2024→jun/2026, L6 2022→2027, L6 2024→2026 e L15 2019→2021. Por isso o site se contradiz. | ERRADO | Trocar o rótulo para: "dos trechos com prazo vencido foram entregues até a **primeira** data prometida". |
| A2 | Manchete (`placar()`) | "Nenhum dos 23 trechos com prazo vencido foi entregue na data prometida." | A frase vale só para a **primeira** data. Sete trechos foram entregues dentro de uma data prometida depois: 4-principal, 15-vp-oratorio, 15-sao-mateus-jd-colonial, 6-jp-perdizes, 17-fase1, 17-washington-luis e 13-principal. | IMPRECISO | Texto do JS: `"Nenhum dos "+n+" trechos com prazo vencido foi entregue na primeira data prometida."` |
| A3 | Contagem "23 trechos" | 23 trechos com prazo vencido | A mesma promessa é contada várias vezes porque a linha foi fatiada em trechos: L6 conta 3 vezes (2008→2012), L17 4 vezes (2010→2014), L15 4 vezes (2009→2012, Câmara) e L2 2 vezes (2012→2025). Entra também o `13-expresso-dedicado`, projeto **abandonado** em 2011 e substituído pela L13, entregue em 2018. São cerca de 12 histórias distintas de promessa. A contagem é defensável, mas infla a impressão de escala. | IMPRECISO | Explicar no "Como o atraso é calculado": "trechos de uma mesma linha que herdaram a mesma promessa contam separadamente". Outra opção é tirar `13-expresso-dedicado` de `vencida` (campo `abandonado: true`). Sem ele, o número fica 22. |
| A4 | Atraso médio 8,9 anos | "Atraso médio: 8,9 anos" logo depois de "Nenhum dos 23…" | A média é feita sobre **25** trechos. Cinco deles ainda **não venceram**: L16 (0), L19 (3), L20 (−2, contado como 0), L11 César de Souza (4) e TIM (0). O atraso da L11 usa 2034, que segundo NOTAS é "prazo geral dos investimentos" e não data da obra. O atraso da L20 compara a linha inteira em 2035 com a 1ª fase em 2033. Só entre os 20 trechos vencidos com data, a média é **10,8 anos**. | IMPRECISO | Calcular a média só com `x.vencida && x.atraso!=null` (10,8) ou rotular "atraso médio (inclui previsões de trechos ainda no prazo)". Em `20-principal`, a nota da promessa de 2026-11-05 deve dizer "1ª fase"; não calcular atraso entre escopos diferentes. |
| A5 | "57 vezes que a data de entrega foi adiada" | 57 | A regra conta **qualquer mudança** de data, e o problema tem três partes:<br>(a) 5 mudanças são **antecipações** ou ajustes de precisão: L6 2027→2026 (2×), L13 jan/2019→mar/2018, L20 2035→2033 e TIM mai/2029→2029.<br>(b) 2 são só refinamento de precisão: 2027→2027-10 e 2026→2026-06.<br>(c) A deduplicação só pega históricos idênticos, então as mesmas mudanças da L6 contam em 3 trechos. Duas fontes divergentes sobre o **mesmo** contrato de 2013 (2018 vs 2020) também viram "adiamento".<br>Contando só adiamentos reais, únicos por linha, saem cerca de **42**. | ERRADO | Contar só quando `ano(prev_nova) > ano(prev_anterior)` (ou mês maior, quando as duas têm mês), deduplicando por linha `(linha, de, para, feita_em)`. O resultado será perto de 40 a 42. Outra opção é trocar o rótulo para "vezes que a data de entrega mudou". |
| A6 | "12,6 anos somados de obra parada" | 12,6 | A soma bate: L2 5,0 + L6 4,1 + L9 2,0 + L17 0,7 + L4 0,5 + L15 0,3. Mas os **5,0 anos da L2 (2015–2020)** são de início de obra **congelado**. A fonte (DT 17/01/2017) diz que "o início das construções estava congelado", não que havia obra em andamento parada. Sem a L2, o total cai para 7,6. | IMPRECISO | Rótulo "anos somados de obra parada ou com início congelado", ou mudar a paralisação `2-penha` 2015→2020 para `problemas` (tipo `outro`). |
| A7 | "9 contratos rescindidos ou anulados" | 9 | Os 9 são: L4 2015, L15 2018, L6 2018 (caducidade), L17 2016, 2019, 2020 (anulação), 2022 e 2023, e L9 2016. Todos estão nas fontes abertas. | OK | — |
| A8 | Extensão "Em obras 175,7 km" | 175,7 km | **Há dupla contagem.** `TIC-norte-expresso` (101 km, SP–Jundiaí–Campinas) cobre o mesmo corredor de `7-principal` (57 km, operando) e de `TIC-norte-tim` (44 km, Jundiaí–Campinas, em obras). Os 101 km estão inteiramente somados em dobro. Sem eles, ficam cerca de 74,7 km em obras. | ERRADO | No placar, não somar km de trechos sobrepostos. Opções: `km` do `TIC-norte-expresso` = 0 (ou `km_novos: 0`, porque é serviço novo sobre via existente ou duplicada) ou nota "inclui serviço sobre a via da L7". |
| A9 | Extensão "Planejada 227,1 km" | 227,1 km | Inclui `13-expresso-dedicado` (28,3 km), projeto **abandonado** cujo corredor hoje é atendido por L12 e L13. Inclui também `TIC-oeste` (89,6 km), que corre junto da L8 entre Água Branca e Amador Bueno. | IMPRECISO | Excluir do placar os trechos com `abandonado: true`. Para o TIC-oeste, indicar o trecho sobreposto ou usar só o km novo. |
| A10 | Gráfico de km / lead "Faltam 270,8 km que já deveriam estar servindo a população" e "13 trechos, somando 270,8 km" | 270,8 km | **218,9 km (81%)** vêm de três trechos de trem que não são "linha faltando":<br>• TIC-norte expresso, 101 km: o corredor SP–Jundiaí já tem a L7, e o pedaço Jundiaí–Campinas são os 44 km do TIM.<br>• TIC-oeste, 89,6 km: a "promessa" de 2018 é uma **estimativa condicionada** de 2011, ver C21.<br>• Expresso dedicado, 28,3 km: abandonado; a L13 foi entregue em 2018.<br>Só no metrô, o número é **51,9 km**. Um leitor pode derrubar o "270 km" apontando a sobreposição com a L7. | ERRADO | Excluir `13-expresso-dedicado` e usar só o km sem sobreposição dos TICs. Com Jundiaí–Campinas (44 km) e o km novo do TIC-oeste, o total fica entre ~100 e 140 km, não 270,8. No mínimo, mostrar metrô e trem separados no lead, com nota sobre o TIC. |
| A11 | Gráfico de km: L4 e L5 entregues em etapas | 12,8 km da L4 contados como entregues só em dez/2021 (promessa de 2009, atraso de 12 anos) | A fase 1 da L4 (Luz–Butantã) abriu em 2010–2011. Só a fase 2 terminou em 2021. Do mesmo modo, os 11,6 km da L5 extensão contam só a partir de abr/2019, embora tenham sido entregues de 2014 a 2019. | IMPRECISO | Dividir `4-principal` em `4-fase1` (Luz–Butantã, `entrega_real` 2011) e `4-fase2` (Higienópolis…Vila Sônia, 2021-12-17), com a promessa de 2001 dividida (fase 1 2006, fase 2 2009), como já diz a nota da própria promessa. |
| A12 | Bolinhas "7 cumpridas" | L6 2022-02→2027 e L6 2024-06→2026 marcadas como "Cumprida" | A deduplicação atribui a promessa ao **primeiro** trecho que aparece (`6-jp-perdizes`). A de 2022 era "operação parcial em 2026 e **total** em 2027", ou seja, ainda está no prazo. A de 2024 era "Vila Brasilândia–Sesc-Pompeia em 2026", e Brasilândia **não** foi entregue. A primeira deveria ser "no prazo" e a segunda, "quebrada". O erro favorece o governo, mas é erro. | IMPRECISO | Em `promessasQuebradas`, usar o status do trecho **mais atrasado** entre os que compartilham a promessa (ou o da linha inteira). |
| A13 | Metodologia, item "Custos" | "valores nominais… **sem correção pela inflação**" | A seção "Prometido × entregue" corrige pelo IPCA. A metodologia contradiz a página. | ERRADO | Trocar por: "Custos: valores nominais na ficha de cada trecho; nas comparações, corrigidos pelo IPCA (IBGE, tabela 1737) até o último mês disponível." |
| A14 | Seleção de trechos com promessa | Só trechos com promessa entram em "% cumpridas" e "atraso" | As linhas antigas sem promessa registrada (L1, L2, L3, L5 original e L7–L12) ficam fora. Isso não distorce o 0%, mas é viés de seleção: só os trechos problemáticos tiveram promessas pesquisadas. | IMPRECISO | Uma frase na metodologia: "Trechos sem promessa datada com fonte não entram nas porcentagens; isso inclui as linhas mais antigas." |

## B. Afirmações sobre pessoas, empresas, condenações, multas e investigações

| # | Item | O que o site diz | O que a fonte diz | Veredito | Correção sugerida exata |
|---|---|---|---|---|---|
| B1 | `12-principal` problema 2026-07 (CNN) | "**Curto-circuito** em trem da **Linha 12** causou incêndio na região do **Brás** em 23/07/2026; passageiros andaram pelos trilhos e o governador ameaçou declarar a caducidade da concessão." | A CNN fala de uma "falha em um trem", com causa **sob investigação** e sem dizer a linha do trem. As linhas 11, 12 e 13 pararam entre Tatuapé e Brás. Tarcísio disse que poderia "aplicar uma caducidade" se o contrato não fosse cumprido, depois do período de 90 dias com a CPTM. | ERRADO | `descricao`: "Falha em um trem provocou incêndio na madrugada de 23/07/2026 e parou as linhas 11, 12 e 13 entre Tatuapé e Brás; passageiros andaram pelos trilhos. O governador disse que a concessão poderia sofrer caducidade se o contrato não fosse cumprido." |
| B2 | `4-principal` problema 2015-07 | "Gestão Alckmin rescindiu o contrato do consórcio Isolux Corsán–Corviam **por atrasos e abandono**; R$ 201 milhões já haviam sido pagos." | Segundo a fonte, foi o **Metrô** que disse que a empresa "não respeitou os prazos… abandonou as obras", e a **Corsán afirma que ela pediu a rescisão**. O valor de R$ 201 mi está correto. | IMPRECISO | "…rescindiu o contrato alegando descumprimento de prazos e abandono das obras (a Corsán disse ter pedido a rescisão); R$ 201 milhões já haviam sido pagos." |
| B3 | `5-extensao` problema 2010-11 (Exame) | "a Folha apontou que o resultado da licitação era conhecido **antes da abertura das propostas**" | A Exame diz só que a Folha "levantou suspeita de fraude… pois o resultado foi conhecido com antecedência". | IMPRECISO | "Reportagem da Folha levantou suspeita de fraude porque o resultado da licitação foi conhecido com antecedência; contratos assinados em 20/10/2010." |
| B4 | `5-extensao` problema 2023-05 (TJSP 91561) | TJ-SP manteve a condenação de ex-diretor do Metrô por improbidade no direcionamento da licitação de 2010, com multa de R$ 2,5 mi e ressarcimento de 17% | A 1ª Câmara de Direito Público **manteve** a condenação (08/05/2023) do ex-diretor e de um sócio de consultoria. As penas são multa civil de R$ 2,5 mi, ressarcimento solidário de 17% do valor do contrato e 4 anos de suspensão de direitos políticos. | OK | Opcional: "(e de um sócio de consultoria)". |
| B5 | `5-extensao` problema 2011-11 / cartão R$ 327 mi (Exame 18/11/2011) | Liminar afastou o presidente do Metrô e suspendeu contratos; o MP estimou prejuízo de R$ 327 mi, valor contestado pelo governo | A fonte confirma tudo: Sérgio Avelleda foi afastado, a 9ª Vara da Fazenda suspendeu contratos e pagamentos, o MP falou em R$ 327 mi e a STM chamou o cálculo de "equivocado e rudimentar". | OK | — |
| B6 | `4-principal` problema 2007-01 (TJSP 97302) | Em 2024 a Justiça condenou 6 pessoas e 7 empresas por improbidade (cabe recurso) | Sentença de 1ª instância de 16/02/2024 (5ª Vara da Fazenda Pública); 7 mortos; cabe recurso. | OK | — |
| B7 | `6-jp-perdizes` problema 2018-12 | O governo Márcio França declarou a caducidade (decreto 63.915/2018) e multou o Move SP em R$ 259,2 mi; tinham sido gastos R$ 1,7 bi | Confirmado no DT de 13/12/2018. A multa é atribuída à STM. A fonte não diz **quem** gastou o R$ 1,7 bi. | OK | — |
| B8 | `6-jp-perdizes` paralisação | Move SP (Odebrecht, Queiroz Galvão, UTC) parou com ~15% feitos, alegando falta de financiamento de longo prazo do BNDES após a Lava Jato | Confirmado: parada em 02/09/2016, com ~15% feitos. | OK | — |
| B9 | `6-jp-perdizes` problema 2022-02-01 (CNN) | Cratera na Marginal Tietê, túnel inundado, sem vítimas graves, MP-SP abriu inquérito civil | Confirmado: "não há registro de vítimas" e a Promotoria de Habitação instaurou inquérito civil. | OK | — |
| B10 | `17-fase1` problema 2019-03 | A gestão Doria rescindiu o contrato do Consórcio Monotrilho Integração por lentidão; a Scomi **faliu** | Foi o Metrô que rescindiu (o governador era Doria). A fonte fala da "falência da fábrica dos trens, a Scomi da Malásia" e diz que a Scomi "desistiu da obra". | OK | Opcional: "a fábrica de trens da Scomi faliu". |
| B11 | `17-fase1` problema 2020-05 | Por decisão judicial, o Metrô retirou a multa de R$ 88 mi e a suspensão de licitar do CMI | Confirmado (DT 07/05/2020). | OK | — |
| B12 | `17-fase1` problema 2020-08 | Contrato com a Constran anulado depois que o TJ-SP invalidou sua habilitação | Confirmado (decisão de 20/07/2020, ação da Coesa). | OK | — |
| B13 | `17-fase1` problema 2023-05 / paralisação 2023 | Rescisão do Consórcio Monotrilho Ouro com 80% das obras civis prontas e multa de R$ 118 mi | Confirmado (CNN 22/05/2023). A fonte não dá a data em que a obra parou. | OK | A paralisação com `inicio: "2023"` é uma estimativa; ver A6. |
| B14 | `17-fase1` problema 2023-01 | "62,6% dos contratos… rescindidos ou anulados, **segundo nota do Metrô à imprensa**" | A Gazeta atribui o número ao **SP2/TV Globo (g1)**, não a uma nota do Metrô. | IMPRECISO | "…segundo levantamento do SP2/TV Globo citado pela Gazeta de S.Paulo." |
| B15 | `17-fase1` problema 2016 | O Metrô rescindiu contratos de dois lotes de estações por descumprimento de cronograma | Confirmado (DT 01/09/2023). | OK | — |
| B16 | `17-fase1` troca 2023-08 (Agis) | Extrato de R$ 595,9 mi e R$ 847 mi corrigidos | Confirmado; a própria fonte não reconcilia os dois valores. | OK | — |
| B17 | `15-oratorio-sao-mateus` problema 2018-11 | Rescisão com Azevedo & Travassos depois da redução de efetivo; multas acima de R$ 7,7 mi | Confirmado. | OK | — |
| B18 | `15-oratorio-sao-mateus` problema 2025-09 | O CEML (Alstom e Queiroz Galvão/Álya) firmou TAC de R$ 41,2 mi com o MP-SP pelas falhas de 2020 e 2023, além de acordo de R$ 27,3 mi com o Metrô | Confirmado (Agência Brasil). | OK | — |
| B19 | `15-oratorio-sao-mateus` paralisação 2020 vs cartão | Na paralisação: "ao custo de R$ 28,**7** milhões"; no cartão: "R$ 28,**6** mi" | A fonte dá R$ 28.675.099,89: a manchete arredonda para 28,6 e o valor exato fica mais perto de 28,7. Hoje o site mostra os dois números. | IMPRECISO | Padronizar `custo_do_fracasso[4].valor_bi` = 0.0287 e o texto da paralisação "R$ 28,7 milhões". Ou usar 28,6 nos dois lugares, citando a manchete. |
| B20 | `8-principal` problemas ViaMobilidade (2022-03, 2023-03, 2026-08, 2026-10 ×2, 2026-11, 2026-12) | MP pediu a extinção (7 descarrilamentos); morte de trabalhador em Pinheiros; técnicos da Artesp recomendaram pré-caducidade e a diretoria não aprovou; processo arquivado (R$ 200 mil); multa de R$ 200 mil; "multas potenciais acima de R$ 500 mi" | Tudo confirmado nas fontes. O NC News deixa claro que os R$ 500 mi são **potenciais**, e o site ressalva isso em NOTAS e no texto. Detalhe: em Júlio Prestes o trem "bateu contra a plataforma", não "no para-choque". | OK | Opcional: em 2022-03, "trem bateu contra a plataforma da estação Júlio Prestes"; "trabalhador morreu eletrocutado". |
| B21 | `8-principal` problema 2023 (TAC) | "TAC… previu R$ 786 milhões" | A IstoÉ fala em R$ 150 mi de indenização + "cerca de R$ 636 mi" em investimentos. A soma de R$ 786 mi é do site. | IMPRECISO | "…previu R$ 150 milhões de indenização e cerca de R$ 636 milhões em investimentos antecipados." |
| B22 | `11-principal` problemas Trivia (IstoÉ, CNN-TCE, SBT) | Intervenção "inédita" por até 90 dias, dois dias depois de a Trivia assumir; TCE deu 5 dias; Trivia reassumiu L11/L12 em 26/11/2026; IPT contratado por R$ 745 mil | Confirmado. A Trivia assumiu em 21/07 e a devolução foi decidida em 23–24/07. A SBT não usa a palavra "perícia" ("investigação complementar"). | OK | — |
| B23 | `2-penha` problema 2025-09 | 8º aditivo do lote 3, de R$ 625,1 mi para R$ 687,9 mi; Mendes Júnior em recuperação judicial | Confirmado. | OK | — |
| B24 | `2-penha` problema 2026-10 | 10º aditivo do lote 2 (Penha): +R$ 56 mi (data-base 2014) e prazo até mar/2032 | Confirmado (R$ 55.968.814,22; prazo até 31/03/2032). | OK | — |
| B25 | `2-penha` paralisação 2015→2020 (motivo) | "Expansão congelada **por falta de verbas**; a União retirou o trecho… do PAC" | A fonte diz que a União retirou o trecho do PAC porque o Estado **não venceu as etapas** para contratar. Não fala em falta de verbas. | IMPRECISO | `motivo`: "Início das obras congelado; a União retirou o trecho Vila Prudente–Vila Formosa do PAC, alegando que o Estado não cumpriu as etapas para contratar." (ver também A6) |

## C. Cartões de "custo do fracasso" e comparações de custo (IPCA)

| # | Item | O que o site diz | O que a fonte diz | Veredito | Correção sugerida exata |
|---|---|---|---|---|---|
| C1 | Cartão L6 R$ 1,70 bi (dez/2018) | "gastos na Linha 6 **até a obra ser abandonada**"; ~15% feitos quando o consórcio parou em 2016; PPP caduca em 2018 | "Até o momento [dez/2018], foram gastos R$ 1,7 bilhão no empreendimento." O valor vai **até a caducidade**, sem dizer quem gastou. | IMPRECISO | `titulo`: "gastos na Linha 6 até a caducidade da PPP". |
| C2 | Cartão L6 R$ 3,69 bi (dez/2025) | "de aporte extra do Estado"; detalhe: "**O item tinha orçamento original de R$ 230 milhões**." | Gazeta, 30/12/2025: R$ 3.692.726.066,99 (valores de mar/2025), aprovados pela Artesp. O texto diz "cerca de 15 vezes maior do que os R$ 230 milhões originalmente previstos", sem falar em "item". O DT de 10/06/2024 mostra que R$ 230 mi era o aditivo pedido pela Linha Uni. | IMPRECISO | `detalhe`: "Valor cerca de 15 vezes maior que os R$ 230 milhões previstos originalmente para esse reforço. Sem ele, a conclusão iria a out/2028." |
| C3 | `6-jp-perdizes` custo 2025-12, nota | "O Estado repassou R$ 5,6 bi… entre 2020 e **set/2025**" | O artigo, de dez/2025, diz "até setembro do ano passado", ou seja, **set/2024**. | ERRADO | `nota`: "…entre 2020 e set/2024." |
| C4 | Cartão L17 R$ 270 mi (jan/2023) | "gastos para concluir só 5% das obras" | "consumidos… R$ 270 milhões" até jan/2023 e "avanço total de apenas 5% no processo de conclusão". | OK | — |
| C5 | Cartão L4 R$ 201 mi (jul/2015) | pagos antes da rescisão; nova licitação de R$ 858,7 mi | Confirmado ("recebeu por tudo o que executou… R$ 201 milhões"). O IRJ (R$ 858,7 mi) bloqueia robôs (403); a cifra aparece também em NOTAS. | OK | — |
| C6 | Cartão L15 R$ 28,6 mi | ônibus durante 94 dias de parada | Confirmado (ver B19 sobre 28,6 vs 28,7). | OK | — |
| C7 | Cartão L5 R$ 327 mi | prejuízo estimado pelo MP, contestado; TJ-SP manteve a condenação de ex-diretor em 2023 | Confirmado (B4, B5). | OK | — |
| C8 | Comparação L6 (IPCA) | Nov/2013 R$ 9,6 bi → R$ 19,6 bi corrigidos; jun/2026 R$ 19,0 bi → R$ 19,2 bi; "Praticamente igual à inflação. **Mesmo escopo**… a perda está nos **9 anos** de atraso" | Os números estão certos: 9,6 × 7734,33/3780,61 = 19,64 e 19,0 × 7734,33/7652,37 = 19,20 (−2,2%). Estadão de 29/11/2013: "investimento de R$ 9,6 bilhões", 15 estações em 2020. DT de 30/06/2026: "investimento total… R$ 19 bilhões", **sem detalhar o escopo**, como o próprio NOTAS admite. "9 anos" também não bate com o resto do site, que mostra 14–15 anos contra a promessa de 2012, e o contrato previa 2018 ou 2020 contra out/2027. | IMPRECISO | `nota`: "Escopo comparável (linha inteira, 15 estações), mas a fonte de 2026 não detalha o que entra nos R$ 19 bi. Corrigido pela inflação, o valor é parecido; a perda está nos anos de atraso (o contrato de 2013 previa 2018–2020; a previsão atual é out/2027) e no dinheiro gasto antes da caducidade." |
| C9 | Comparação L5 (IPCA) | Set/2009 R$ 3,4 bi → R$ 8,81 bi; nov/2015 R$ 5,1 bi → R$ 8,86 bi; "Praticamente igual"; "Mesmo escopo: obras civis dos 11,5 km" | Os números estão certos (+0,6%). TCE, 28/06/2016: "primeiro orçamento, setembro de 2009, R$ 3,4 bilhões" para os 8 lotes e 11,5 km. O TCE não usa o termo "obras civis". O Estadão (24/11/2015) diz que a estimativa original **só de engenharia civil** era de R$ 4,2 bi e chegou a R$ 5,1 bi. Pelo contrato de set/2010 (R$ 4,3 bi, que vale R$ 10,64 bi corrigidos), o custo ficou **17% abaixo** da inflação. | OK | Opcional, na `nota`: "Comparado ao contrato de 2010 (R$ 4,3 bi), o valor ficou abaixo da inflação." |
| C10 | Comparação L17 por km (IPCA) | Jun/2010 R$ 2,64 bi para 17,7 km → R$ 371 mi/km; mar/2026 R$ 5,97 bi para 6,7 km → R$ 913 mi/km; "**146% acima da inflação por km**" | A conta está certa, mas o lead da seção diz "Só comparamos valores com o mesmo escopo", e aqui o escopo é outro. O DT de 22/03/2019 diz "valor orçado em junho de 2010… R$ 2,64 bilhões" para 17,7 km e 18 estações, sem itemizar (exclui reajustes e aditivos). Dividir por km supõe custo linear. **Existe uma comparação de mesmo escopo nos próprios dados**: os 6,7 km custavam R$ 3,74 bi em jun/2018 (DT 29/08/2020, que vale R$ 5,73 bi corrigidos) e custam R$ 5,97 bi em mar/2026 (R$ 6,12 bi corrigidos), ou seja, **+6,7%** acima da inflação. O "146%" é o número mais frágil do site. | IMPRECISO (risco alto) | Trocar `comparacoes_custo[2]` por: `{"titulo":"Linha 17-Ouro: trecho de 6,7 km","trecho":"17-fase1","de":{"data":"2018-06","valor_bi":3.74},"para":{"data":"2026-03","valor_bi":5.97},"nota":"Mesmo escopo: os 6,7 km entregues. O projeto de 2010 (R$ 2,64 bi) previa 17,7 km; só 6,7 km foram feitos."}`. Se o por-km for mantido, a nota deve dizer "escopos diferentes; comparação aproximada". |
| C11 | Série do IPCA (`ipca.json`) | Índice dez/93=100, último nov/2026 = 7734,33 | A API do SIDRA dá os mesmos valores para os 7 meses usados. | OK | — |

## D. Promessas (amostra de 67 entradas distintas checadas na fonte)

| # | Trecho / promessa | O que o site diz | O que a fonte diz | Veredito | Correção sugerida exata |
|---|---|---|---|---|---|
| D1 | `6-brasilandia` 2026-07-02 → 2026-10 (Tarcísio; fonte DT 02/11/2026) | Tarcísio prometeu em 02/07/2026 entregar em out/2026 | Em **02/07/2026** Tarcísio disse "**até o final do ano**", ou seja, 2026-12 (DT 02/07/2026). A data de **outubro** foi dita por ele em **13/03/2026**: "operação comercial… em outubro desse ano, Brasilândia-Perdizes" (DT 13/03/2026). A matéria de 02/11 não atribui a data a Tarcísio. | ERRADO | Trocar por duas promessas: `{"feita_em":"2026-03-13","previsao":"2026-10","quem":"Governo do Estado de SP (gestão Tarcísio de Freitas)","fonte":{DT 13/03/2026 …/linha-6-opera-em-outubro/}}` e `{"feita_em":"2026-07-02","previsao":"2026-12","quem":"Tarcísio de Freitas (governador)","fonte":{DT 02/07/2026}}`. |
| D2 | L6 (3 trechos) 2017-06-13 → 2020 (Pelissioni) | Pelissioni prometeu 2020 em jun/2017 | O DT de 16/06/2017 diz que a L6 **não tinha data firme** e que "a previsão inicial era 2020"; a obra estava parada desde set/2016. Não houve promessa nova. | ERRADO | Remover a promessa 2017-06-13 dos três trechos da L6. Assim a L6 perde uma "reprogramação" falsa, e o placar perde 1 a 3 adiamentos. |
| D3 | L6 2013 → 2018 (Metrópoles) e 2013-11-29 → 2020 (Estadão) | Duas promessas | O mesmo contrato, com duas fontes que divergem. O front conta isso como adiamento 2018→2020. | IMPRECISO | Manter só uma (a do Estadão de 2013, contemporânea) e pôr a outra numa `nota`; ou marcar `"divergencia": true` e ignorá-la nos adiamentos. |
| D4 | L6 2008-03 → 2012 (Wikipedia) | Serra e Kassab prometeram 2012 | A Wikipedia (en) diz: "On March 25, 2008, the State Governor and the mayor… pledged to deliver… by 2012." | OK | `feita_em` pode ser "2008-03-25". A fonte é fraca (Wikipedia), como o próprio NOTAS reconhece. |
| D5 | L6 2020-10-05 → 2025-10 (Doria) | — | "previsão de conclusão em cinco anos, ou seja, outubro de 2025", na coletiva de Doria. | OK | — |
| D6 | L6 2022-02-01 → 2027 (Wikipedia) | — | "partial operation by 2026, with full operation by 2027". | OK | — |
| D7 | L6 2024-06-10 → 2026 (Tarcísio) | — | "o primeiro trecho, entre Vila Brasilândia e Sesc-Pompeia… pronto em 2026". | OK | Ver A12: Brasilândia não foi entregue, então a promessa não deve contar como cumprida. |
| D8 | `6-perdizes-sao-joaquim` 2026-03-13 → 2027-10 | — | "em outubro do ano que vem… operação completa até a Estação São Joaquim". | OK | Acrescentar a mesma promessa (2026-03-13 → 2026-10) a `6-brasilandia` (ver D1). |
| D9 | `2-penha`/`2-guarulhos` 2012-10-15 → 2025 (Alckmin) | — | Revista Ferroviária, 15/10/2012: fase 1 (até Vila Formosa) em 2020 e fase 2 (Vila Formosa–Dutra) em 2025. Que a Penha fica na fase 2 é inferência geográfica. | OK | — |
| D10 | `2-penha` 2019-04-01 → 2025 ("gestão Doria – STM") | Promessa do governo | O DT diz que se trata de uma apresentação atribuída à STM e que **"a STM desconhece o relatório"**. | IMPRECISO | `quem`: "Apresentação atribuída à STM (a secretaria disse desconhecer o relatório)", ou remover. |
| D11 | `2-penha` 2020-01-17 → 2026 (Doria/Baldy) | — | "devem ser concluídas em seis anos". 2026 é inferência. | OK | — |
| D12 | `2-penha` 2021-08-19 → 2026 e `2-guarulhos` → 2028 (Baldy) | — | Confirmado. | OK | — |
| D13 | `2-penha` 2024-08-06 → 2027 | — | "2026 até a Vila Formosa e 2027 até a Penha", atribuído ao governo estadual. | OK | — |
| D14 | `2-penha` 2026-10-16 → 2029 e `2-guarulhos` → 2032 (Tarcísio) | — | Confirmado. | OK | — |
| D15 | `4-principal` 2001 → 2009 (Wikipedia) | — | "estimativa de entrega da primeira fase para 2006 e da segunda para 2009". | OK | Ver A11 sobre dividir a L4 em fases. |
| D16 | `4-principal` 2010 → 2014 (Correio Braziliense) | Promessa de 2010 | A fonte diz que a linha foi "prometida pela gestão Geraldo Alckmin para 2014", sem dar o ano da promessa. Alckmin só voltou ao governo em jan/2011. Uma promessa "de 2010" seria da gestão Serra/Goldman. | IMPRECISO | `feita_em`: "2011" (gestão Alckmin) com nota "data aproximada", ou `quem`: "Governo do Estado de SP" sem nomear a gestão. |
| D17 | `4-principal` 2015-07-30 → 2018 (Pelissioni) | — | "fica mantida a última previsão… 2018". | OK | — |
| D18 | `4-principal` 2017-06-13 → 2019 | — | Vila Sônia no fim de 2019. O mesmo texto diz que a linha foi "prometida primeiro para 2010". | OK | — |
| D19 | `4-principal` 2021-04-19 → 2021-12 (Baldy) | — | Confirmado. | OK | — |
| D20 | `4-taboao` 2010 → 2014 (Gazeta) | Promessa de 2010 (gestão Alckmin) | "As primeiras notícias vieram à tona em 2010, quando era previsto que o ramal chegaria… em 2014." A Gazeta liga isso a Alckmin. | OK | Mesma ressalva de D16 sobre gestão e ano. |
| D21 | `4-taboao` 2012 → 2016 (Wikipedia) | — | "prometida para 2016 em anúncio do então governador Geraldo Alckmin em maio de 2012". | OK | `feita_em`: "2012-05". |
| D22 | `4-taboao` 2026-04-17 → 2031 (Motiva) | — | André Salcedo (CEO Motiva Trilhos): entregas a partir de 2028 e conclusão até 2031; ~R$ 4 bi, 75% do Estado. | OK | — |
| D23 | `5-extensao` 2009 → 2014 | — | DT 2017: "a previsão inicial para o trecho completo era 2014". | OK | — |
| D24 | `5-extensao` 2017-06-13 → 2017-12 | — | Confirmado. | OK | — |
| D25 | `5-extensao` 2017-11 → 2018-04 | Promessa de nov/2017 | Segundo o DT de 12/07/2018, abril/2018 (Santa Cruz e Chácara Klabin) foi definido em **jan/2018**. Em nov/2017, a previsão era Campo Belo até dez/2018. | IMPRECISO | `feita_em`: "2018-01". |
| D26 | `5-extensao` 2018-07 → 2018-08 (Márcio França) | — | "já sob a administração de Marcio França", para agosto. | OK | — |
| D27 | `5-jardim-angela` 2019-05-23 → 2024 (Baldy) | — | Confirmado. | OK | — |
| D28 | `5-jardim-angela` 2025-07-17 → 2028 | — | Metrópoles: "A expectativa é que as obras terminem em 2028", com pedido da ViaMobilidade. | OK | — |
| D29 | `15-*` 2009-06-03 → 2010/2011/2012 (Metrô) | — | Câmara, 03/06/2009: o arquiteto Ivan Picoli (Metrô) deu 2010 (VP–Oratório), 2011 (até São Mateus) e 2012 (até Cidade Tiradentes). | OK | — |
| D30 | `15-vp-oratorio` 2013-08-30 → 2014-01 (Alckmin) | — | "operação por visita controlada a partir de janeiro de 2014". | OK | — |
| D31 | `15-oratorio-sao-mateus` 2017-06-13 → 2018-03 | — | Confirmado. | OK | — |
| D32 | `15-sao-mateus-jd-colonial` 2019-12-16 → 2021 ("gestão João Doria") | Promessa de Doria | Não é fala de Doria: vem de um **quadro de previsões** no artigo ("Jardim Colonial – Exercício de 2021"). | IMPRECISO | `quem`: "Metrô / Governo do Estado (quadro de previsões, gestão Doria)". |
| D33 | `15-jacu-pessego`/`15-cidade-tiradentes` 2019-12-16 → 2022-12 (Doria) | — | "até dezembro de 2022 as intervenções devem ser realizadas no segundo trecho". | OK | — |
| D34 | `17-*` 2010 → 2014 | — | DT 31/03/2017: "deveria ser entregue até a Copa do Mundo em 2014". O mesmo texto cita "previsão de entrega total em 2012". | OK | — |
| D35 | `17-*` 2015 → 2018 | — | Só há menção de que a atualização de custo de 2015 previa 8 estações em 2018. | OK | (nota já existe) |
| D36 | `17-*` 2017-03-30 → 2019-07 (Pelissioni) | — | Confirmado: "terceiro adiamento". | OK | — |
| D37 | `17-*` 2017-06-13 → 2019-12 | — | Confirmado. | OK | — |
| D38 | `17-*` 2019-01-15 → 2020-12 (Rodrigo Garcia) | — | Vice-governador e secretário de governo, à Jovem Pan: "até o final de 2020". | OK | — |
| D39 | `17-*` 2024-06-10 → 2026 (Tarcísio) | — | "operação comercial com passageiros em 2026". | OK | — |
| D40 | `17-*` 2024-07-02 → 2026-06 | — | Gazeta: "entrega adiada para junho de 2026", segundo o Metrô e o g1. | OK | — |
| D41 | `19-fase1` 2021-12-21 → 2029 | — | "previsão de quando será entregue: 2029", em coletiva do governo Doria. | OK | — |
| D42 | `19-fase1` 2026-10-16 → 2032 | — | Confirmado (RF 19/10/2026). | OK | — |
| D43 | `20-principal` 2024-01-22 → 2035 | — | Metrô (Epaminondas Duarte Jr.): linha inteira até 2035, cronograma preliminar. | OK | — |
| D44 | `20-principal` 2026-11-05 → 2033 | Usada como `previsao_atual` da linha inteira | A data vale para a "**primeira fase** com oito estações". | IMPRECISO | Ver A4: não calcular "antes do prazo" com escopos diferentes. `previsao_atual` deve ficar `null` (linha inteira) ou o trecho deve ser dividido. |
| D45 | `16-fase1` 2025-10-09 → 2035 | Nota: "leilão previsto para o 1º semestre de 2026" | InfoMoney: entrega da 1ª fase em 2035 ✓, mas o 1º semestre de 2026 era o prazo para publicar o **edital**, não para o leilão. | IMPRECISO | `nota`: "Primeira fase; edital previsto para o 1º semestre de 2026." |
| D46 | `9-varginha` 2013-09 → 2016-01 | — | Contratos de set/2013 com 27 meses de prazo e operação prevista para janeiro. | OK | — |
| D47 | `9-varginha` 2016-09-30 → 2018 | — | "só deve ser concluída no segundo semestre de 2018". | OK | — |
| D48 | `9-varginha` 2019-05-11 → 2021-11 (Rodrigo Garcia, em exercício) | — | Confirmado. | OK | — |
| D49 | `9-varginha` 2024-07-15 → 2024-09 (CPTM) | — | Confirmado. | OK | — |
| D50 | `13-principal` 2011 → 2014; 2013-12 → 2015 | — | Catraca Livre, 16/12/2013: confirmado. | OK | — |
| D51 | `13-principal` 2014-11 → 2016; 2015 → 2017; 2016-02-19 → 2019-01 | — | DT 05/03/2016: confirmado (aditivos de 19/02/2016 com o CST). | OK | — |
| D52 | `13-principal` 2017-06-07 → 2018-03 (Alckmin) | — | "o próprio governador Alckmin promete… até março de 2018". | OK | — |
| D53 | `13-expresso-dedicado` 2002 → 2005; 2007 → 2010; 2009 → 2013 | — | A Catraca confirma as duas primeiras. O custo de 2008 (Investe SP, R$ 2 bi para 31 km) também confere. | OK | Ver A3, A9 e A10 sobre o trecho abandonado. |
| D54 | `TIC-norte-expresso` 2011-12-04 → 2014 ("gestão Alckmin; secretário Jurandir Fernandes") | Promessa | DT 04/12/2011: "previsão de estar finalizada em 2014… **Se não houver atrasos…, aditivos ou problemas de licença**". As datas são atribuídas ao "Governo do Estado", sem citação direta de Jurandir. É uma **estimativa condicionada**, não uma promessa firme. | IMPRECISO | `quem`: "Governo do Estado de SP (gestão Alckmin)"; `nota`: "Estimativa condicionada ('se não houver atrasos…')". Avaliar excluir de `vencida` e do gráfico de km (ver A10). |
| D55 | `TIC-oeste-principal` 2011-12-04 → 2018 | — | Mesma matéria: obras "entre 2017 e 2018" e projeto funcional para 2012. Também é estimativa condicionada. | IMPRECISO | Igual a D54. |
| D56 | `TIC-norte-expresso` 2022-04-18 → 2027 (Rodrigo Garcia) | — | "prometido para ser entregue em cinco anos… prorrogação se necessário". 2027 é inferência. | OK | — |
| D57 | TIC 2024-02-29 → 2031; 2026-11-12 → 2031; TIM 2026-11-12 → 2029; TIM 2025-11-26 → 2029-05 | — | Confirmados (Correio da Manhã de 12/11/2026, Exame de 26/11/2025). | OK | — |
| D58 | `TIC-oeste` 2026-01-16 → 2031; 2026-07-20 → 2031 | — | Confirmados (Gazeta; DT/SPI: edital adiado para o 1º semestre de 2027, operação mantida em 2031). | OK | — |
| D59 | `11-cesar-de-souza` 2024-06-21 → 2030 | — | "programada para ser concluída até 2030", segundo o Estado. | OK | `previsao_atual` 2034 é prazo genérico (ver A4). |

## E. Situação atual (dez/2026) dos trechos em obras, planejados e recém-entregues

| # | Trecho | O que o site diz | O que as fontes mais recentes dizem | Veredito | Correção sugerida exata |
|---|---|---|---|---|---|
| E1 | `6-brasilandia` | Não aberto em 2026; previsão jan/2027; 96,3% e 87,7% concluídos | Revista Ferroviária (O Globo), 08/12/2026: "abrir as duas paradas… somente em janeiro"; 96,34% e 87,72%. | OK | — |
| E2 | `6-jp-perdizes` | 6 estações abertas em 02/07/2026, em operação assistida, sem tarifa e com horário reduzido | A inauguração foi em 02/07. A Agência Brasil diz que a operação **com passageiros** começou na sexta, 03/07, das 10h às 15h, de graça. Não achei notícia de mudança de horário ou tarifa até dez/2026. | NÃO VERIFICÁVEL (estado em dez) | Opcional: "inaugurada em 2/7/2026 (passageiros a partir de 3/7)". |
| E3 | `6-perdizes-sao-joaquim` | Linha completa em out/2027 | DT 02/11/2026: "conclusão integral… outubro de 2027". | OK | — |
| E4 | `17-fase1`/`17-washington-luis` | Aberta em 31/03/2026; Washington Luís em 30/06/2026; das 6h às 22h desde 30/09; sem tarifa | Confirmado por DT, Forbes e Correio (set/2026: "mantém viagens gratuitas"). Não achei notícia de cobrança até dez/2026. | OK (dez/2026 NÃO VERIFICÁVEL) | — |
| E5 | `17-jabaquara` | Previsão 2034 | Várias fontes citam "ampliar Linha 17 até 2034". O link usado (Mercado & Eventos) **não abriu** (erro do site). | OK (link frágil) | Trocar ou acrescentar a URL `mercadoeeventos.com.br/transportes-terrestres/metro-de-sao-paulo-recebe-quatro-propostas-para-ampliar-linha-17-ouro-ate-2034/`. |
| E6 | `15-jacu-pessego`/`15-ipiranga` | Obras; previsão 2027 | DT 21/09/2026: o Metrô situa as ampliações "em 2026 a 2027"; o contrato foi prorrogado até abr/2027 e, em nov/2026, até jun/2032 (20º aditivo). Não achei notícia de inauguração em dez/2026. | OK | — |
| E7 | `15-cidade-tiradentes` | "permanece em análise"; depende do alargamento da Estrada do Iguatemi | Confirmado (DT 21/09/2026). | OK | — |
| E8 | `2-penha` | ~85% do túnel escavado em dez/2026; operação entre o fim de 2028 e o início de 2029 | Correio da Manhã, 09/12/2026: "quase 85% da escavação" Vila Prudente–Penha; o tatuzão chegou à Guilherme Giorgi. Tarcísio, em 16/10/2026: fim de 2028 ou início de 2029. | OK | — |
| E9 | `2-guarulhos` | Previsão 2032 | DT 16/10/2026: "conclusão… até Guarulhos… 2032". | OK | — |
| E10 | `4-taboao` | Escavações desde mar/2026; conclusão até 2031 | CNN 17/04/2026 ("no mês passado"), confirmado. | OK | — |
| E11 | `5-jardim-angela` | "o aditivo com a concessionária ainda não havia sido formalizado em abr/2026" | Um **termo aditivo** (estudos e projetos executivos) **foi assinado** por Tarcísio em 21/06/2024 (ABC do ABC; Câmara Municipal), com promessa de obras no 1º tri de 2025 e operação em 2028. Pendente estava o aditivo de investimento/obras: segundo Bradesco BBI (mar/2026), "deve ser assinado nos próximos meses". Não achei notícia de assinatura até dez/2026. | IMPRECISO | `situacao_texto`: "Termo aditivo para estudos e projetos assinado em jun/2024; o aditivo das obras ainda não tinha sido assinado até abr/2026 (pendente de financiamento). Não há obras." Opcional: acrescentar a promessa 2024-06-21 → 2028 (Tarcísio, ABC do ABC). |
| E12 | `16-fase1` nome | "Oscar Freire – Anália Franco (fase 1)" | InfoMoney e DT 24/09/2026: 16 estações, de **Teodoro Sampaio** a **Abel Ferreira**, ~19 km. A própria lista de estações do trecho começa em Teodoro Sampaio e termina em Abel Ferreira. | ERRADO | `nome`: "Teodoro Sampaio – Abel Ferreira (fase 1)". |
| E13 | `16-fase1` situação | "Leilão da PPP previsto para 2026 não havia ocorrido" | As fontes não falam de leilão; a meta de 2026 era o edital (InfoMoney). A Cetesb exigiu EIA/Rima em set/2026. | IMPRECISO | "Edital da PPP previsto para 2026 não havia sido publicado, segundo as fontes consultadas." |
| E14 | `19-fase1` | Planejada; contratos não assinados em out/2026; obras em 2027 e entrega em 2032 | Revista Ferroviária, 19/10/2026: confirmado (lote 1 com o Metrô no TJ-SP; lotes 2 e 3 sob liminar da AG). Não achei notícia de assinatura em nov–dez/2026. | OK | — |
| E15 | `20-principal` | Projeto básico até jun/2027; obras em 2028; 1ª fase em 2033 | DT 05/11/2026: confirmado. | OK | Ver D44. |
| E16 | `TIC-norte-expresso` status `obras` | Em obras | 18 frentes de obra em andamento (Tarcísio, 12/11/2026), mas o trecho SP–Jundiaí só começa em 2027 (janela de 1h às 3h). | OK | Ver A8 sobre km. |
| E17 | `7-principal` | "conclusão das obras da Linha 7 prevista para abril de 2031" | Exame (26/11/2025): "As obras da Linha-7 e do serviço expresso… abril de 2031". O Correio não dá essa data. | OK | — |
| E18 | `13-expresso-dedicado` status | `planejada` | Abandonado em 2011, como diz o próprio texto. "Planejada" não descreve a situação, e o km entra no placar como planejado. | IMPRECISO | Excluir do placar de km e das "dívidas", ou criar o rótulo "abandonado" no front (o campo `abandonado: true` já existe). |
| E19 | `9-varginha` | Varginha em 27/01/2025, das 10h às 14h; horário integral em 25/10/2025 | DT 26/01/2025: confirmado (promessa inicial de 2015). | OK | — |
| E20 | `11/12/13` operador | Trivia; devolução à CPTM; L13 reassumida em 26/10/2026; L11 e L12 em 26/11/2026 | SBT: confirmado. | OK | — |

## F. URLs

| # | Item | O que o site diz | O que a checagem achou | Veredito | Correção sugerida |
|---|---|---|---|---|---|
| F1 | 150 URLs distintas (metro.json + comparacoes.json) | — | 111 responderam HTTP 200 ao curl. 37 deram 403 ou 429, por bloqueio anti-robô (Gazeta SP, Diário do Transporte, pt.wikipedia, Band, railjournal); destas, abri pelo WebFetch todas as citadas nas tabelas acima, e elas funcionam. | OK | — |
| F2 | `mercadoeeventos.com.br/uncategorized/a-verdade-sobre-a-linha-17-ouro…` | Fonte da previsão de 2034 (L17 Jabaquara/Morumbi) | Não abriu no WebFetch (erro do site) e deu 403 no curl. | NÃO VERIFICÁVEL | Ver E5. |
| F3 | `transparencia.metrosp.com.br/…17.07.2026-Relatorio_Portal_Transparencia-GPM-Junho.pdf` | Fonte de L2 e L15 | HTTP 503 no momento do teste. | NÃO VERIFICÁVEL | Testar de novo. Existe a versão de dezembro (`14.01.2026-…-Dezembro.pdf`) como alternativa. |
| F4 | `en.investe.sp.gov.br/…sp-maintains-project-of-train-to-guarulhos` | Custo de 2008 do Expresso Aeroporto | O curl falhou na conexão (código 000), mas o WebFetch trouxe uma cópia guardada que confirma R$ 2 bi / 31 km (23/04/2008). | IMPRECISO (link instável) | Considerar um link de arquivo (web.archive.org). |
| F5 | `sites.unisanta.br/hemeroteca/arquivos/a1008.pdf` | Fonte de 9,6 bi / 2020 (L6) | O curl recebeu "Acesso Bloqueado – FortiGuard", mas o WebFetch confirmou o conteúdo. Leitores em redes com filtro podem não conseguir abrir. | OK | — |
| F6 | `diariodotransporte.com.br/2026/06/30/linha-6-laranja-inicia-operacao-assistida…` | Fonte dos R$ 19 bi | Redireciona para outro slug ("tarcisio-entrega-linha-6-laranja…"), mas o conteúdo confere. | OK | Atualizar para a URL final. |
| F7 | `jovempan.com.br/?p=32780` | L19 R$ 19,5 bi (2024-12) | Redireciona para "Metrô de São Paulo inicia obras da linha Celeste…" (16/12/2024), que traz "orçamento estimado… R$ 19,5 bilhões". | OK | Usar a URL final. |

---

## Contagem

- **Itens checados:** 136 (A 14, B 25, C 11, D 59, E 20, F 7).
- **Por veredito:** OK 92, IMPRECISO 31, ERRADO 10, NÃO VERIFICÁVEL 3.

  Os NÃO VERIFICÁVEIS são E2 e as URLs F2 e F3. As ressalvas parciais em E4 e E5 estão marcadas como "OK (…)". F4 está contado como IMPRECISO (link instável).

## Os 10 problemas mais graves, em ordem

1. **A10: "Faltam 270,8 km".** 81% desse número vem do TIC-norte (101 km sobre o corredor da L7 já existente), do TIC-oeste (89,6 km, com "promessa" que era estimativa condicionada de 2011) e de um expresso **abandonado** (28,3 km). Só no metrô são 51,9 km. É a cifra mais fácil de derrubar.
2. **A8: dupla contagem de km.** O TIC Expresso (101 km) repete os km da L7 e do TIM: "Em obras 175,7 km" seria cerca de 74,7 km sem sobreposição.
3. **A1: rótulo do placar.** "0% das promessas vencidas foram cumpridas" contradiz o balanço da mesma página, que mostra 7 datas cumpridas. Trocar para "trechos… até a primeira data prometida".
4. **C10: "146% acima da inflação por km" na L17.** Compara escopos diferentes. Com o mesmo escopo (6,7 km, R$ 3,74 bi em 2018 → R$ 5,97 bi em 2026), a alta é de **+6,7%** acima da inflação.
5. **A5: "57 vezes adiada".** Conta antecipações, ajustes de precisão e históricos da L6 repetidos; adiamentos reais, únicos, são cerca de 42.
6. **B1: L12, incêndio por "curto-circuito".** A fonte diz "falha em um trem", com causa sob investigação. Atribuir causa técnica a uma empresa nomeada sem fonte é o maior risco jurídico do site.
7. **D1 e D2: promessas da L6 com data ou autor errados.** "Tarcísio prometeu out/2026 em 02/07/2026": a promessa de outubro é de 13/03/2026, e em 02/07 ele disse "até o fim do ano". "Pelissioni prometeu 2020 em 2017": a fonte diz que não havia data.
8. **A2 e A4: manchete.** Acrescentar "primeira data prometida". O atraso médio de 8,9 anos mistura 5 trechos ainda no prazo, inclusive o 2034 genérico da L11 e escopos diferentes na L20; só entre os vencidos, a média é 10,8.
9. **A13: metodologia.** Diz que os custos estão "sem correção pela inflação", mas a seção de custos corrige pelo IPCA.
10. **E12: L16 com terminais errados.** "Oscar Freire – Anália Franco" deveria ser "Teodoro Sampaio – Abel Ferreira". Vale corrigir também, no mesmo lote, as atribuições imprecisas: B2 (Isolux), B14 (62,6% é do SP2/TV Globo, não do Metrô), C3 (set/2024, não set/2025) e C2 ("item de R$ 230 mi").

---

## Correções aplicadas (13/12/2026)

Arquivos alterados: `scripts/build_metro.py`, `scripts/trens_data.py`, `data/comparacoes.json`, `index.html` (JS e textos da metodologia; ids e visual mantidos), `scripts/validate.py`, `docs/schema-v2.md` (seção v4), `data/NOTAS.md`. Novo: `scripts/recalcula.py` (recálculo independente em Python). `data/metro.json` e `out/metro-sp.html` foram regenerados; o validador passa e o teste com Playwright (1440×900 e 390×844; abas Prometido × entregue, Mapa e Linha do tempo; modos Tudo, Metrô e Trem) não registrou erros de console. Os números da página batem com `recalcula.py` nos três modos.

### Números antes → depois (modo Tudo)

| Métrica | Antes | Depois |
|---|---|---|
| Manchete | "Nenhum dos 23 trechos com prazo vencido foi entregue na data prometida. Atraso médio: 8,9 anos." | "Nenhum dos 22 trechos com prazo vencido foi entregue na primeira data prometida. Atraso médio desses trechos: 10,8 anos." |
| Placar: entregues no 1º prazo | 0% (0 de 23) | 0% (0 de 22) |
| Atraso médio | 8,9 anos (25 trechos, incluindo 5 no prazo) | 10,8 anos (20 trechos vencidos com data) |
| Adiamentos | 57 | 41 |
| Obra parada | 12,6 anos | 7,6 anos |
| Rescisões | 9 | 9 |
| Extensão: operando / obras / paralisada / planejada | 392,3 / 175,7 / 0 / 227,1 km | 392,3 / 74,7 / 0 / 174,8 km |
| Balanço km: prometidos / entregues / faltam | 339,7 / 68,9 / 270,8 | 186,4 / 68,9 / 117,5 (51,9 no metrô e 65,6 nos trens) |
| Datas no cemitério: total / quebradas / cumpridas / no prazo | 73 / 43 / 7 / 23 | 72 / 41 / 5 / 26 |
| Dívidas | 13 trechos, 270,8 km | 12 trechos, 117,5 km de via nova (+ expresso abandonado à parte, 28,3 km) |
| Comparação L6 (IPCA) | praticamente igual (−2%) | igual; só a nota mudou |
| Comparação L5 (IPCA) | praticamente igual (+0,6%) | sem mudança |
| Comparação L17 | +146% acima da inflação por km (2010 × 2026, escopos diferentes) | +7% acima da inflação (6,7 km, jun/2018 R$ 3,74 bi → mar/2026 R$ 5,97 bi) |

Modo Metrô: 0 de 18, 10,8 anos, 29 adiamentos, 5,6 anos parados, 8 rescisões, faltam 51,9 km. Modo Trem: 0 de 4, 10,8 anos, 12 adiamentos, 2,0 anos parados, 1 rescisão, faltam 65,6 km.

### Item → o que mudou

| # | O que mudou |
|---|---|
| A1 | Rótulo `p-prazo`: "dos trechos com prazo vencido foram entregues até a primeira data prometida". |
| A2 | Manchete: "…foi entregue na primeira data prometida. Atraso médio desses trechos: X anos." |
| A3 | `13-expresso-dedicado` (`abandonado: true`) saiu de `vencida` (23 → 22). Metodologia explica que trechos herdam a promessa da linha e contam separadamente. |
| A4 | Atraso médio só com `vencida && atraso != null`; rótulo "de atraso médio nos trechos com prazo vencido"; regra na metodologia. |
| A5 | Adiamento só quando a nova data é posterior (ano maior, ou mês maior no mesmo ano quando as duas têm mês); dedup por (linha, de, para, feita_em). Também vale para o contador "N adiamentos" da linha do tempo. |
| A6 / B25 | Paralisação `2-penha` 2015–2020 virou `problema` (tipo `outro`) com o motivo da fonte ("a União retirou o trecho… do PAC, alegando que o Estado não cumpriu as etapas para contratar"). Metodologia: só conta obra já iniciada. |
| A8 / A9 / A10 | Novo campo `km_sobreposto` (schema v4, validado). TIC Expresso: 101 km sobrepostos (L7 + TIM) → 0 km novos. TIC Oeste: 24 km sobrepostos (estimativa, com fonte do compartilhamento com a L8) → 65,6 km novos. Placar, gráfico e dívidas somam só km de via nova; abandonados ficam fora e aparecem à parte. O lead do gráfico e o das dívidas separam metrô e trem no modo Tudo. |
| A12 | Bolinha de promessa compartilhada usa a situação do trecho mais atrasado. A promessa de 10/06/2024 (Vila Brasilândia–Sesc-Pompeia em 2026) foi acrescentada a `6-brasilandia`. L6 2022→2027 e 2024→2026 agora aparecem "no prazo" (a dica informa que a previsão oficial atual, jan/2027, já é posterior). |
| A13 | Metodologia de custos: nominais na ficha; corrigidos pelo IPCA nas comparações. |
| A14 | Frase sobre seleção (trechos sem promessa datada não entram) na metodologia e no rodapé do gráfico. |
| B1 | Descrição do incidente de 23/07/2026 reescrita conforme a CNN: falha em um trem, causa sob investigação, linhas 11, 12 e 13 paradas entre Tatuapé e Brás; caducidade "se o contrato não fosse cumprido". |
| B2 | L4 2015: "alegando descumprimento de prazos e abandono das obras, segundo o Metrô (a Corsán disse ter pedido a rescisão)". |
| B3 | L5 2010: "levantou suspeita de fraude porque o resultado… foi conhecido com antecedência". |
| B4, B10, B20, B22 (opcionais) | "(e de um sócio de consultoria)"; "a fábrica de trens da Scomi faliu"; "bateu contra a plataforma… morreu eletrocutado"; "investigação complementar" (em vez de "perícia"). |
| B14 | 62,6%: "segundo levantamento do SP2/TV Globo citado pela Gazeta de S.Paulo" (problema e cartão). |
| B19 / C6 | Padronizado em R$ 28,7 milhões (`valor_bi` 0,0287), com o valor exato e a nota de que a manchete da fonte arredonda para 28,6. |
| B21 | TAC ViaMobilidade: "R$ 150 milhões de indenização e cerca de R$ 636 milhões em investimentos antecipados" (sem a soma). |
| C1 | Cartão: "gastos na Linha 6 até a caducidade da PPP". |
| C2 | Cartão do aporte: "Valor cerca de 15 vezes maior que os R$ 230 milhões previstos originalmente para esse reforço. Sem ele, a conclusão iria a out/2028." |
| C3 | Nota do custo 2025-12 da L6: "entre 2020 e set/2024" (e mesma redação do item C2). |
| C8 | Nota da comparação da L6 com a redação sugerida (escopo comparável, fonte de 2026 sem detalhe, contrato previa 2018–2020). |
| C10 | `comparacoes_custo[2]` trocado pelo objeto sugerido (mesmo escopo, 6,7 km): +7% acima da inflação. |
| D1 / D8 | `6-brasilandia`: 2026-03-13 → 2026-10 (DT 13/03/2026) e 2026-07-02 → 2026-12 (Tarcísio, DT 02/07/2026); a de 02/11 ficou atribuída ao "Governo do Estado de SP". |
| D2 | Removida a promessa 2017-06-13 → 2020 dos três trechos da L6. |
| D3 | Removida a promessa "2013 → 2018" (Metrópoles); a divergência está na nota da promessa do Estadão de 29/11/2013. |
| D4, D21 (opcionais) | `feita_em` 2008-03-25 (L6) e 2012-05 (L4 Taboão). |
| D10 | `quem`: "Apresentação atribuída à STM (a secretaria disse desconhecer o relatório)". |
| D16 / D20 | L4 2010 → `feita_em` 2011 com nota "data aproximada"; L4 Taboão 2010 → `quem` "Governo do Estado de SP", sem nomear gestão. |
| D25 | L5: `feita_em` 2018-01, nota ajustada. |
| D32 | `quem`: "Metrô / Governo do Estado (quadro de previsões, gestão Doria)". |
| D44 | L20: `previsao_atual` = null; a nota da promessa de 2033 diz que é só a 1ª fase. A ficha mostra "Sem previsão atual" (prazo original 2035). |
| D45 / E13 | L16: "edital previsto para o 1º semestre de 2026"; situação: "Edital da PPP… não havia sido publicado". |
| D54 / D55 | Promessas de 2011 do TIC Norte e Oeste: `quem` "Governo do Estado de SP (gestão Alckmin)", nota "Estimativa condicionada". |
| E2 (opcional) | L6: "inauguradas em 2/7/2026 (passageiros a partir de 3/7), inicialmente em operação assistida…". |
| E5 / F2 | Fonte da L17 2034 trocada pela matéria de 16/07/2026 do Mercado & Eventos (aberta via WebFetch). |
| E11 | L5 Jardim Ângela: texto da situação com o aditivo de estudos de jun/2024 e o aditivo de obras pendente. |
| E12 | L16: "Teodoro Sampaio – Abel Ferreira (fase 1)". |
| E18 | Expresso dedicado mostrado como "Projeto abandonado" na lista, na ficha e na linha do tempo; fora do placar de km e das dívidas. |
| F6 / F7 | URLs finais (DT da L6 e Jovem Pan da L19). |

### Pendente (registrado em `data/NOTAS.md`)
- **A11:** divisão da L4 e da L5 em etapas de entrega. Não feita, por falta de km e datas por fase com fonte e porque as estações das fases se intercalam.
- **TIC Oeste:** os 24 km sobrepostos são estimativa; não há fonte com a quilometragem oficial de via nova. A decisão editorial de tirar as estimativas condicionadas de 2011 (D54/D55) de `vencida` ficou em aberto; se tiradas, o placar de trem cai para 2 trechos.
- **A4/D59:** L11 César de Souza segue com `previsao_atual` 2034 genérico (não entra mais na média).
- **E11 (opcional):** promessa 2024-06-21 → 2028 da L5 Jardim Ângela não incluída (fonte não aberta nesta rodada).
- **F3 / F4:** portal de transparência do Metrô deu 503 também para a versão de dezembro; Investe SP sem cópia no web.archive.org. Links mantidos.
- **E2 / E4:** tarifa e horário de L6 e L17 em dez/2026 continuam não verificáveis.
- **Achado novo:** a matéria do Mercado & Eventos (16/07/2026) cita a meta de concluir as 18 estações da L17 até 2034, nomeando estações do trecho via Paraisópolis; `17-morumbi` continua "sem data" e deve ser revisto.
- **C9 (opcional):** nota sobre o contrato de 2010 da L5 não acrescentada.
