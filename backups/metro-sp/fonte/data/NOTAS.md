# NOTAS — lacunas e incertezas do metro.json (pesquisa até 13/12/2026)

Gerado por `scripts/build_metro.py`; validado por `scripts/validate.py`.

## Status que merecem atenção
- **Linha 19-Celeste: continua `planejada` (confirmado).** Em 16/10/2026 Tarcísio disse que os contratos das obras ainda não estavam assinados (um ano após os pregões, depois de disputas judiciais) e que as obras começam em 2027, com entrega em 2032 (Revista Ferroviária, 19/10/2026; Via Trólebus, 16/10/2026). `previsao_atual` 2032 agora tem fonte.
- **Linha 6, Brasilândia e Itaberaba: NÃO inauguradas em 2026 (confirmado).** Matéria de 08/12/2026 (Revista Ferroviária, reproduzindo O Globo) diz que a abertura passou para janeiro (de 2027); 96,3% e 87,7% concluídas. `previsao_atual` = 2027-01. Maristela ficou para 2027.
- **Linha 17:** opera sem cobrar tarifa, das 6h às 22h, desde 30/09/2026. Mesmo assim está como `operando`. A ligação em "Y" com o ramal Washington Luís saindo de Brooklin Paulista é uma inferência minha, e a posição da bifurcação é estimada.
- **Linha 17, trechos Jabaquara e Morumbi (via Paraisópolis):** nunca tiveram obra, por isso estão como `planejada` e não `paralisada`. Nenhuma estação intermediária do trecho via Paraisópolis foi definida.
- **Linha 5 até Jardim Ângela:** `planejada`. Um termo aditivo de estudos e projetos foi assinado em 21/06/2024 (ABC do ABC; Câmara Municipal), mas o aditivo das obras não estava assinado até abr/2026. A previsão de 2028 vem de estudo de 2025 e pode estar desatualizada. Pendente: a promessa 2024-06-21 → 2028 (Tarcísio) não foi incluída porque a URL da fonte não foi aberta nesta rodada.
- **Linha 1, extensão norte:** não achei projeto ativo, por isso não foi incluída.

## Promessas
- Metrô: 72 entradas de promessa, 49 distintas (trens: 23 e 23). As promessas da linha inteira se repetem nos trechos da L6 (3 trechos) e da L17 (fase 1 e ramal Washington Luís). Para métricas globais, o front deduplica por (url, feita_em, previsao); adiamentos por (linha, de, para, feita_em).
- **Datas aproximadas de `feita_em`** (há uma nota em cada promessa):
  - L17, Copa 2014: registrei "2010", a matriz da Copa. A fonte não dá a data exata. A mesma fonte também cita uma previsão original de 2012 para a entrega total.
  - L5, "2014 previsão inicial": registrei "2009".
  - L4: "2001", "2010", "2015".
  - L4 Taboão: "2010", "2012".
  - L6: "2013".
- **Promessas com a Wikipédia como fonte (último recurso):**
  - L6, mar/2008 → 2012 (Serra/Kassab). Não achei matéria de 2008 com prazo; nota da Prefeitura de 28/05/2008 só cita repasse de R$ 75 mi para a linha.
  - L6, fev/2022 → 2027.
  - L4, 2001 → 2009.
  - L4 Taboão, 2012 → 2016.
  - **Trocada:** L4 "2015 → 2018" agora é Gazeta do Povo/Estadão Conteúdo de 30/07/2015 (Pelissioni mantém 2018 após rescisão).
  - **Adicionada:** L6 nov/2013 → 2020 (Estadão de 29/11/2013, via hemeroteca Unisanta), primeira fonte de imprensa da época do contrato. **Checagem de 13/12/2026:** a promessa "2013 → 2018" (Metrópoles) foi retirada e citada na nota da de 2013-11-29, porque é o mesmo contrato e a divergência entre fontes virava um "adiamento".
- **Sem promessa datada com fonte:**
  - L15 Ipiranga, que só tem a previsão de 2026–2027 do Metrô.
  - Trechos originais das L1, L2, L3 e o trecho original da L5.
- **L2 Penha:** a promessa de Alckmin em 2012 era fase 1 até Vila Formosa em 2020 e fase 2, passando pela Penha, em 2025. Usei 2025.
- **L6:** há fontes divergentes sobre o prazo do contrato de 2013 (Metrópoles: 2018; Estadão 2013 e DT 2017: 2020). Fica só a do Estadão (contemporânea); a outra está na nota. A promessa "2017-06-13 → 2020 (Pelissioni)" foi removida: o DT de 16/06/2017 diz que não havia data firme e só cita a "previsão inicial" de 2020.
- **L6 Brasilândia:** out/2026 foi dito por Tarcísio em 13/03/2026 (DT); em 02/07/2026 ele disse "até o final do ano" (2026-12). A promessa de 10/06/2024 ("Vila Brasilândia–Sesc-Pompeia em 2026") agora também está em `6-brasilandia`.
- **Excluí** fontes de veículos claramente partidários (vermelho.org).

## Coordenadas
- Todas as coordenadas foram escritas à mão com base em conhecimento geográfico. Overpass e Wikidata estavam bloqueados. Para estações em operação o erro esperado é de até ~200 m.
- **Estações planejadas ou em obras têm localização ESTIMADA:**
  - L2 Orfanato → Dutra.
  - L4 Chácara do Jockey e Taboão.
  - L5 Comendador Sant'Anna e Jardim Ângela.
  - L6 Brasilândia, Maristela, Itaberaba, PUC, FAAP, 14 Bis e Bela Vista.
  - L15 Ipiranga, Boa Esperança e as estações até Hospital Cidade Tiradentes.
  - L17 Washington Luís e o ramal Jabaquara.
  - Todas as estações das L16, L19 e L20, com erro possível de 300 a 800 m.
- A estação "Teodoro Sampaio" da L16 aparece assim na matéria de set/2026 do Diário do Transporte. O nome e a posição devem ser confirmados.

## Datas de inauguração
- Algumas datas estão só com o ano, porque não consegui confirmar o dia:
  - L3: Barra Funda, Marechal Deodoro, Santa Cecília, República, Anhangabaú, Carrão, Penha e o trecho Vila Matilde–Itaquera.
  - L2: Clínicas, Chácara Klabin e Santos-Imigrantes.
- Datas de estações das L1–L5 vêm da Wikipédia e de memória. Conferir:
  - L4: Higienópolis em 23/01/2018 e SP-Morumbi em 27/10/2018.
  - L5: AACD-Servidor em 31/08/2018.
  - L15: estações de 06/04/2018.

## km
- Os totais por linha vêm de fontes. A divisão de km entre trechos é aproximada:
  - L15: 2,9 / 9,4 / 2,3 / 2,2 / 2,3 / 7,5.
  - L6: 3,0 / 6,5 / 5,8, num total de 15,3.
  - L17: 5,9 + 0,8 = 6,7 operando; Jabaquara 6,4 (por diferença com os 17,7 km do projeto original); Paraisópolis 4,6.
- A L4 Taboão tem 3,3 km (túneis). A CNN cita cerca de 4 km.

## Cores
- As cores são as passadas no briefing. Não verifiquei códigos oficiais para L16, L19 e L20.

## Schema v2 — custos, paralisações e problemas (pesquisa de 13/12/2026)
- Totais: 20 custos, 5 paralisações, 31 problemas, em 13 trechos. Todos com URL vista na pesquisa.
- Itens da linha inteira ficam num único trecho: L6 → `6-jp-perdizes`; L15 → `15-oratorio-sao-mateus`; L17 → `17-fase1`; L4 → `4-principal`.
- **Escopos não somáveis.** Exemplos: L5 tem R$ 5,1 bi (só obras civis) e R$ 9,0 bi (obras + sistemas + trens) na mesma data; L16 tem R$ 125,1 bi, que é o valor da PPP em 31 anos (aporte + contraprestações), não custo de obra.
- **Divergências de valor:**
  - L17: Forbes/governo dão R$ 5,97 bi para o ramal de 6,7 km. O Diário do Transporte, no mesmo dia, cita "novo custo do sistema" de R$ 6,2 bi. Registrei R$ 5,97 bi com nota.
  - L17, contrato da Agis (2023): o extrato diz R$ 595,9 mi, e o texto cita R$ 847 mi corrigidos. Ficou só na descrição do problema.
  - L2: a estimativa STM de 2019 (R$ 6,37 bi para Vila Prudente–Penha) cita 3,8 km e 4 estações, diferente dos 8,3 km atuais. A cifra do BNDES de 2025 (R$ 7,8 bi em obras civis) não deixa claro se cobre só a fase 1.
  - L6: R$ 9,6 bi (2013) é a PPP original. R$ 19 bi (2026) é o "investimento total" divulgado, sem detalhar o escopo.
- **Paralisações com datas aproximadas:**
  - L17 2023: o início não foi informado. A CNN diz que a rescisão de mai/2023 se deu por "paralisação das obras".
  - L4 2015–2016: o fim é a data do novo contrato (jun/2016), não a da retomada física.
  - L2 2015–2020: o fim é a ordem de serviço de 17/01/2020.
- **Fora do registro, por falta de dado bom:**
  - L5: as investigações sobre os trens (cartel Siemens/Alstom) envolvem a CPTM e não achei ligação clara com a L5.
  - L5: não achei a data em que a liminar de 2011 que suspendeu contratos foi derrubada, por isso não registrei paralisação.
  - L1 e L3: sem custos nem problemas.
  - L20: nenhuma fonte com custo.
  - L15: sem custo total da linha; só o contrato de 2010 (R$ 2,46 bi).
- Fontes partidárias (vermelho.org, pt.org.br, Brasil de Fato) apareceram nas buscas e não foram usadas.

## Trens (v3 — pesquisa de 13/12/2026)
Dados em `scripts/trens_data.py`, incluído por `build_metro.py` via `exec`. Todas as linhas têm agora `modo`: 11 com `metro` e 9 com `trem`. O validador checa `modo` ∈ {metro, trem}, checa se a linha citada em cada estação existe e usa uma caixa de coordenadas mais larga (lat −24,1 a −22,7; lng −47,6 a −46,0) para estações de trem, porque Jundiaí, Campinas, Sorocaba e Mogi caem fora da caixa do metrô.
- **Totais dos trens:** 9 linhas, 17 trechos, 113 estações com trem (98 novas e 15 integrações que reusam ids do metrô), 23 promessas, 23 custos, 1 paralisação e 27 problemas.
- **Operadores em dez/2026:**
  - L7: TIC Trens, desde 26/11/2025.
  - L8 e L9: ViaMobilidade (Motiva), desde 27/01/2022.
  - L10: CPTM, a única linha que ela ainda opera.
  - L11, L12, L13 e Expresso Aeroporto: Trivia Trens (Grupo Comporte), desde 21/07/2026. A operação esteve devolvida à CPTM de 24/07 até 26/10 (L13) e até 26/11 (L11 e L12).
- **Cores:** as do briefing para as linhas 7 a 13. As cores do TIC-norte (#6B2D8C) e do TIC-oeste (#A0522D) foram escolhidas por mim e não são oficiais.

### Coordenadas (TODAS ESTIMADAS — reconciliar com coords_reais.json)
- Todas as 98 estações novas de trem foram estimadas de memória: erro esperado de 200 a 500 m nas que operam, mais nas planejadas.
- **Planejadas, com posição chutada pelo bairro:** Bom Retiro, Lajeado, César de Souza, Cangaíba, São João (id `sao-joao-guarulhos`), Jardim Presidente Dutra, Bonsucesso, São Roque e Sorocaba.
- **TIC Eixo Norte:** as estações (Louveira, Vinhedo, Valinhos, Campinas) estão no ponto aproximado do centro de cada cidade, porque os locais exatos ainda não foram publicados.
- **Lapa:** a Lapa da L7 reusa o id `lapa`, que vinha da L20 planejada. A Lapa da L8 é outro prédio e ganhou o id `lapa-linha-8`, com o mesmo nome "Lapa". Na hora de casar por nome, use a linha para desempatar.
- **Água Branca:** o id `agua-branca` (L6) agora também serve à L7 e ao TIC-oeste. Fisicamente são prédios separados; hoje a integração L6–L7 exige sair da estação.
- **Morumbi:** reusa `morumbi-cptm` (L17). A Wikipedia chama a estação da L9 de "Morumbi-Claro".
- **Status alterados por integração:** `ipiranga` (L15 planejada) e `celso-daniel-santo-andre` (L20 planejada) passaram a `operando`, porque já são estações da L10.
- **Datas de inauguração:** só as novas têm data. São Ambuitá (05/05/2025), Mendes-Vila Natal (10/08/2021), Varginha (27/01/2025), Guarulhos-Cecap e Aeroporto-Guarulhos (31/03/2018).

### Incertezas de traçado e status
- **Terminais das L10 e L11:** segui a Wikipedia (lida em dez/2026), que dá Palmeiras-Barra Funda para as duas. O DGABC (jul/2025) dizia que a L10 voltaria a terminar na Luz após o fim do Serviço 710. O DT (jul/2026) chama de "provisória" a extensão da L11 até a Barra Funda.
- **Mooca (L10):** a Wikipedia não lista uma estação "Mooca" separada, só Juventus-Mooca. Segui a Wikipedia.
- **Estações planejadas dentro de trechos `operando`:** Bom Retiro, Penha e Lajeado (L11) e Cangaíba (L12) foram postas no traçado da linha principal. O front deve desenhar a estação conforme o status dela.
- **Ordem das estações do TIC-oeste** (Água Branca → Carapicuíba → Amador Bueno → São Roque → Sorocaba): inferida, porque as fontes só listam as estações.
- **Terminal do TIC Expresso:** o contrato fala em Barra Funda e o governador fala em transformar a Água Branca em hub. Usei `palmeiras-barra-funda`.
- **`13-expresso-dedicado`** (Luz–Cumbica exclusivo): prometido desde 2002 e abandonado em 2011. Ficou como `planejada`, com `"abandonado": true` (schema v4). O front o mostra como "projeto abandonado" e o tira de km, atraso médio, % e dívidas. Só tem as duas pontas, então o mapa desenha uma reta.
- **`9-parelheiros`:** só tem a estação Varginha, porque o ponto final não foi definido. `km` = null.
- **`13-gabriela-mistral`:** `km` = null. O leilão dá 15,6 km de novas vias na L13 somando os dois lados, e os estudos da CPTM (2022) dão 9,5 km para Bonsucesso.
- **`previsao_atual` = 2034 nas extensões da Trivia** (L11 César de Souza, L12 Suzano, L13 Bonsucesso e Gabriela Mistral): 2034 é o prazo geral dos investimentos de longo prazo no documento federal, não uma data por obra. Para César de Souza houve promessa de 2030 (audiência de 2024).
- **km das linhas:**
  - L7: 57 km (Exame); a Wikipedia diz 62,7.
  - L11: 50,5 km (DT, dado da Trivia); a Wikipedia diz 54,1.
  - L9 principal: 34,6 km, calculado como 39,1 − 4,5.
- **`entrega_real` dos trechos principais** é a data de abertura histórica da Wikipedia: L7 1867, L8 1875, L9 1957, L12 1934 e L11 05/2000 (Expresso Leste). A L10 ficou sem data.

### Promessas (feita_em aproximadas)
- **L13, "antes da Copa":** `feita_em` = 2011. Segundo a Catraca Livre, foi em 2011 que Alckmin trocou o expresso por trens comuns para entregar antes da Copa.
- **L13 "início de 2015" → 2017 e L9 "2013-09"** (data dos contratos): ambas são datas aproximadas.
- **Expresso dedicado:** 2002 (Alckmin, para 2005) e 2007 (Serra, para 2010) vêm só da Catraca Livre.
- **Não incluídos por falta de dado:** promessa datada para L7, L8, L10 e L12 principal, e para as extensões da L12 e da L13. A L10 não tem extensão com projeto.

### Custos — escopos que NÃO se somam
- **8-principal:** R$ 3,8 bi é o investimento das linhas 8 e 9 juntas, em 30 anos. A outorga de R$ 980 mi ficou fora, porque é receita do Estado.
- **11-principal:** R$ 14,3 bi são os investimentos das linhas 11, 12 e 13 em 25 anos. Há ainda um aporte público de ~R$ 10 bi.
- **10-principal:** R$ 19 bi é estimativa da SPI para uma concessão que ainda não existe.
- **TIC-norte, valores que não são comparáveis entre si:**
  - R$ 3 bi (2011): só o trecho SP–Jundiaí.
  - R$ 5,4 bi (2016): trecho Americana–SP.
  - R$ 10 bi+ (2022): fala do governador.
  - R$ 14,2 bi (2024): contrato, corrigido pelo IPCA.
  - R$ 16,85 bi (2025): Exame, total do eixo.
- **TIC-oeste:** quatro estimativas em 15 meses, de R$ 10 bi a R$ 12 bi.
- **L13:** R$ 2,1 bi em 2013 e R$ 1,9 bi em 2016, contra R$ 2,3 bi no custo final de 2018. As fontes e os escopos divergem.
- **9-varginha:** R$ 0,79 bi em 2016 e R$ 0,945–0,975 bi em 2019–2021.

### Problemas e paralisações
- **Paralisação da L9-Varginha (dez/2016–dez/2018):** as datas são aproximadas (ver nota no item).
- **Intervenção na Trivia:** a devolução da operação à CPTM (jul–nov/2026) foi registrada como `problema`, não como `paralisacao`, porque não foi parada de obra.
- **ViaMobilidade:** em nov/2026 a Artesp falou em "multas potenciais acima de R$ 500 mi". Esse valor vem do NC News e não é multa aplicada nem paga.
- **Fora do registro:**
  - Mais de 10 falhas da L7 em 2026 noticiadas pelo DT: registrei só uma, a de 02/10, porque foi a única que abri.
  - Notícia de que a L10 recebe trens mais antigos porque os novos foram para a concessão: não abri a matéria.
  - Pesquisa de satisfação com nota 57 (mínimo 70): ficou só no texto da fonte.
- **TIC Eixo Sul (SP–Santos):** não incluído. O projeto foi qualificado no PPI em jun/2024 (R$ 15 bi preliminares, 80–130 km, licitação "até 2028"), mas não tem traçado nem estações definidos (Gazeta SP, 28/01/2025).
- **TIC Eixo Leste (Vale do Paraíba):** não incluído; não achei projeto com fonte.

## Checagem de 13/12/2026 — decisões e pendências
Ver a seção "Correções aplicadas" em `docs/checagem.md`. Decisões de dado que não estão em outra parte:
- **km sobreposto (schema v4).** TIC Expresso: 101 km sobre o corredor da L7 (57 km) + o do TIM (44 km) → 0 km de via nova. TIC Oeste: 24 km **estimados** de compartilhamento com a L8 entre Água Branca e Barueri (Correio da Manhã, ago/2026, diz que o TIC "precisará compartilhar infraestrutura com a Linha 8-Diamante" nesse trecho; a distância foi medida pelas coordenadas das estações da L8 e escalada para os 42 km oficiais da linha). Não achei fonte com a quilometragem oficial de via nova do TIC Oeste.
- **L2 2015–2020** saiu de `paralisacoes` e virou `problemas` (tipo `outro`): era início de obra congelado, não obra parada.
- **L20:** `previsao_atual` = null. A data de 2033 vale só para a 1ª fase (8 estações) e não é comparável com a promessa de 2035 (linha inteira).
- **Promessas de 2011 do TIC (Norte e Oeste):** mantidas, mas marcadas na nota como "estimativa condicionada". Pendente (decisão editorial): excluí-las de `vencida` mudaria o placar de trem para 2 trechos.

### Pendências (não resolvidas com dados)
- **A11 — L4 e L5 entregues em etapas.** Dividir `4-principal` (fase 1 Luz–Butantã 2010–2011; fase 2 2014–2021) e `5-extensao` (2014–2019) exige separar estações intercaladas, km por fase e datas de abertura com fonte. Não feito; o atraso desses trechos continua medido pela última estação.
- **A3 — trechos que herdam a promessa da linha.** Mantida a contagem por trecho (22); a regra está explicada na metodologia. Sem fatiamento, seriam cerca de 12 histórias distintas (estimativa da checagem).
- **A4/D59 — L11 César de Souza `previsao_atual` 2034** é prazo genérico da concessão. Não afeta mais o atraso médio (só conta trecho vencido), mas a ficha ainda mostra "previsão 2034".
- **A14 — viés de seleção:** linhas antigas sem promessa datada continuam fora; explicado na metodologia.
- **L17 Morumbi/Paraisópolis:** a fonte nova da L17 (Mercado & Eventos, 16/07/2026) diz que a meta é concluir a linha inteira (18 estações) até 2034 e nomeia Panamby, Paraisópolis, Américo Maurano e Vila Paulista. `17-morumbi` continua sem previsão e com "estações intermediárias não definidas" — revisar.
- **URLs:** o portal de transparência do Metrô (relatório GPM jun/2026 e a alternativa de dez/2025) respondeu HTTP 503 em 13/12/2026; mantido o link de junho. O link da Investe SP (custo de 2008 do Expresso) não tem cópia no web.archive.org; mantido.
- **E2/E4:** situação de tarifa e horário da L6 e da L17 em dez/2026 não verificável; o texto da L6 agora diz "inicialmente".
