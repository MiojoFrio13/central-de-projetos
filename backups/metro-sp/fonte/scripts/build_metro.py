# Gera data/metro.json a partir dos dados pesquisados (dez/2026).
import json, os

OUT = os.path.join(os.path.dirname(__file__), "..", "data", "metro.json")

def F(titulo, veiculo, url):
    return {"titulo": titulo, "veiculo": veiculo, "url": url}

def P(feita_em, previsao, quem, fonte, nota=None):
    d = {"feita_em": feita_em, "previsao": previsao, "quem": quem, "fonte": fonte}
    if nota:
        d["nota"] = nota
    return d

# ---------------- Fontes ----------------
DT = "Diário do Transporte"
f_l6_inaug = F("Estações Brasilândia e Itaberaba-Hospital Vila Penteado da nova Linha 6-Laranja serão entregues ainda em 2026, diz Tarcísio", DT,
    "https://diariodotransporte.com.br/2026/07/02/estacoes-brasilandia-e-itaberaba-hospital-vila-penteado-da-nova-linha-6-laranja-serao-entregues-ainda-em-2026-diz-governador-tarcisio-de-freitas/?noamp=mobile")
f_l6_adiadas = F("Estações Brasilândia e Itaberaba-Hospital Vila Penteado, da Linha 6-Laranja, têm entregas adiadas para fim de 2026", DT,
    "https://diariodotransporte.com.br/2026/11/02/estacoes-brasilandia-e-itaberaba-hospital-vila-penteado-da-linha-6-laranja-tem-entregas-adiadas-para-fim-de-2026/")
f_l6_metropoles = F("Tarcísio inaugura Linha 6 do metrô com atraso", "Metrópoles", "https://metropoles.com/sao-paulo/tarcisio-linha-6-metro-atrasada")
f_l6_wiki = F("Line 6 (São Paulo Metro)", "Wikipedia", "https://en.wikipedia.org/wiki/Line_6_(S%C3%A3o_Paulo_Metro)")
f_l6_doria = F("Doria confirma início das obras da linha 6 do Metrô para terça (06) com entrega para 2025", DT,
    "https://diariodotransporte.com.br/2020/10/05/doria-confirma-inicio-das-obras-da-linha-6-do-metro-para-terca-06-com-entrega-para-2025/")
f_stm2017 = F("Confira as promessas e previsões da Secretaria de Transportes Metropolitanos para a Grande São Paulo", DT,
    "https://diariodotransporte.com.br/2017/06/16/confira-as-promessas-e-previsoes-da-secretaria-de-transportes-metropolitanos-para-a-grande-sao-paulo/")
f_promessas2024 = F("Promessas para trilhos em SP: monotrilho da Linha 17 com operação em 2026, trecho da Linha 6 em 2026 e aditivo para Linha 5 em Jd. Ângela em breve", DT,
    "https://diariodotransporte.com.br/2024/06/10/ouca-promessas-para-trilhos-em-sp-1-monotrilho-da-linha-17-em-junho-com-operacao-em-2026-trecho-da-linha-6-em-2026-e-aditivo-para-linha-5-em-jd-angela-em-breve/")
f_tarc_mar26 = F("Tarcísio diz que estratégia de expansão do metrô será fechar arco metropolitano; Linha 6 opera em outubro", DT,
    "https://diariodotransporte.com.br/2026/03/13/audio-tarcisio-diz-que-estrategia-de-expansao-do-metro-em-sao-paulo-agora-sera-fechar-arco-metropolitano-com-trilhos-fora-da-capital-linha-6-opera-em-outubro/amp/")
f_l6_pref = F("Linha 6-Laranja inaugura nova fase para a Brasilândia e aproxima a zona norte do centro", "Prefeitura de São Paulo",
    "https://prefeitura.sp.gov.br/web/prefeitura-de-sao-paulo/w/linha-6-laranja-inaugura-nova-fase-para-a-brasil%C3%A2ndia-e-aproxima-a-zona-norte-do-centro-de-s%C3%A3o-paulo")

f_l17_entrega = F("Linha 17-Ouro de monotrilho será entregue à população da capital paulista nesta terça-feira (31)", DT,
    "https://diariodotransporte.com.br/2026/03/30/linha-17-ouro-de-monotrilho-sera-entregue-a-populacao-da-capital-paulista-nesta-terca-feira-31/")
f_l17_wl = F("Linha 17-Ouro tem horário ampliado; estação Washington Luís é inaugurada com 12 anos de atraso", DT,
    "https://diariodotransporte.com.br/2026/06/30/linha-17-ouro-tem-horario-de-operacao-ampliado-em-duas-horas-estacao-washington-luis-e-inaugurada-nesta-terca-30-com-12-anos-de-atraso/")
f_l17_horario = F("Monotrilho da Linha 17-Ouro passa a funcionar das 6h às 22h a partir desta quarta-feira (30)", DT,
    "https://diariodotransporte.com.br/2026/09/29/monotrilho-da-linha-17-ouro-passa-a-funcionar-das-6h-as-22h-a-partir-desta-quarta-feira-30/?noamp=mobile")
f_l17_2017 = F("Monotrilho da linha 17 Ouro tem promessa de entrega adiada pela terceira vez", DT,
    "https://diariodotransporte.com.br/2017/03/31/monotrilho-da-linha-17-ouro-tem-promessa-de-entrega-adiada-pela-terceira-vez/")
f_l17_garcia = F("Vice de Doria promete monotrilho da Linha 17 até 2020", DT,
    "https://diariodotransporte.com.br/2019/01/15/vice-de-doria-promete-monotrilho-da-linha-17-ate-2020/amp/")
f_l17_gazeta24 = F("Conclusão da Linha 17-Ouro do Monotrilho em SP é adiada", "Gazeta de S.Paulo",
    "https://www.gazetasp.com.br/estado/conclusao-da-linha-17-ouro-do-monotrilho-e-adiada-saiba-prazo/")
f_l17_ext = F("Metrô de São Paulo recebe quatro propostas para ampliar Linha 17-Ouro até 2034", "Mercado & Eventos",
    "https://www.mercadoeeventos.com.br/transportes-terrestres/metro-de-sao-paulo-recebe-quatro-propostas-para-ampliar-linha-17-ouro-ate-2034/")
f_l17_paraisopolis = F("Linha 17-Ouro é entregue pelo Governo de SP e terá expansão em Paraisópolis", "ABC do ABC",
    "https://abcdoabc.com.br/linha-17-ouro-entregue-expansao-paraisopolis/")

f_l2_penha26 = F("Extensão da Linha 2-Verde até Penha deve começar a receber passageiros entre final de 2028 e início de 2029, informa Tarcísio", DT,
    "https://diariodotransporte.com.br/2026/10/16/extensao-da-linha-2-verde-ate-penha-deve-comecar-a-receber-passageiros-entre-final-de-2028-e-inicio-de-2029-informa-tarcisio-de-freitas/")
f_l2_cm = F("Linha 2-Verde chega à penúltima estação e se aproxima da conclusão do novo trecho", "Correio da Manhã",
    "https://www.correiodamanha.com.br/nacional/sao-paulo/estado-de-sao-paulo/2026/12/342095-linha-2-verde-chega-a-penultima-estacao-e-se-aproxima-da-conclusao-do-novo-trecho.html")
f_l2_2012 = F("Guarulhos will have extension of Line 2-Green of Metrô SP", "Revista Ferroviária",
    "https://revistaferroviaria.com.br/2012/10/guarulhos-will-have-extension-of-line-2-green-of-metro-sp/")
f_l2_stm2019 = F("Extensão Vila Prudente-Penha da Linha 2-Verde é prevista para a partir de 2025 com R$ 6,3 bilhões, segundo apresentação da STM", DT,
    "https://diariodotransporte.com.br/2019/04/01/extensao-vila-prudente-penha-da-linha-2-verde-e-prevista-para-a-partir-de-2025-com-r-63-bilhoes-segundo-apresentacao-da-stm/")
f_l2_2020 = F("Doria e Baldy dizem que extensão da linha 2-Verde para Penha ficará pronta em seis anos", DT,
    "https://diariodotransporte.com.br/2020/01/17/doria-e-baldy-dizem-que-extensao-da-linha-2-verde-para-penha-ficara-pronta-em-seis-anos/")
f_l2_2021 = F("Gestão Doria prevê que Linha 2-Verde do metrô chegue a Guarulhos (SP) em 2028", DT,
    "https://diariodotransporte.com.br/2021/08/19/gestao-doria-preve-que-linha-2-verde-do-metro-chegue-a-guarulhos-sp-em-2028/")
f_l2_2024 = F("Linha 2-Verde do Metrô deve ter mais oito estações até 2027", "Gazeta de S.Paulo",
    "https://www.gazetasp.com.br/cotidiano/linha-2-verde-do-metro-deve-ter-mais-8-estacoes-ate-2027/")
f_l2_dutra = F("Metrô pede licença para construir trecho da Linha 2-Verde até a Dutra, em Guarulhos (SP)", DT,
    "https://diariodotransporte.com.br/2026/11/19/metro-pede-licenca-para-construir-trecho-da-linha-2-verde-ate-a-dutra-em-guarulhos-sp/")
f_l2_band_dutra = F("Metrô de SP inicia obras da primeira estação da Linha 2-Verde em Guarulhos", "Band",
    "https://www.band.com.br/noticias/metro-de-sp-inicia-obras-da-primeira-estacao-da-linha-2-verde-em-guarulhos-202603231325")
f_l2_estacoes = F("Linha 2-Verde do metrô ganhará novas estações; veja quais", "BNews São Paulo",
    "https://www.bnewssaopaulo.com.br/noticias/politica/linha-2-verde-do-metro-ganhara-novas-estacoes-veja-quais.html")
f_l2_tribuna = F("Doria anuncia projeto até a Penha de metrô prometido para Guarulhos (Estadão Conteúdo)", "Tribuna do Paraná / Estadão Conteúdo",
    "https://www.tribunapr.com.br/noticias/brasil/doria-anuncia-projeto-ate-a-penha-de-metro-prometido-para-guarulhos/")
f_metro_rel = F("Relatório Portal Transparência GPM – Junho/2026", "Metrô CMSP",
    "https://transparencia.metrosp.com.br/sites/default/files/17.07.2026-Relatorio_Portal_Transparencia-GPM-Junho.pdf")

f_l4_cnn = F("Expansão da Linha 4 do Metrô de SP será entregue em 5 anos, diz Motiva", "CNN Brasil",
    "https://www.cnnbrasil.com.br/infra/expansao-da-linha-4-do-metro-sera-entregue-em-5-anos-diz-motiva/")
f_l4_esc = F("Extensão da Linha 4-Amarela avança com escavações da futura Estação Taboão da Serra", DT,
    "https://diariodotransporte.com.br/2026/08/03/extensao-da-linha-4-amarela-avanca-com-escavacoes-da-futura-estacao-taboao-da-serra/")
f_l4_gazeta21 = F("Linha 4-Amarela deve ser concluída este ano, mas extensão até Taboão da Serra ainda é dúvida", "Gazeta de S.Paulo",
    "https://www.gazetasp.com.br/cotidiano/linha-4-amarela-deve-ser-concluida-este-ano-mas-extensao-ate-taboao-da/")
f_l4_wikipt = F("Linha 4 do Metrô de São Paulo", "Wikipédia", "https://pt.wikipedia.org/wiki/Linha_4_do_Metr%C3%B4_de_S%C3%A3o_Paulo")
f_l4_cb = F("Após 17 anos de obras, São Paulo conclui entrega da Linha Amarela do metrô", "Correio Braziliense",
    "https://www.correiobraziliense.com.br/brasil/2021/12/4971683-apos-17-anos-de-obras-sao-paulo-conclui-entrega-da-linha-amarela-do-metro.html")

f_l5_2018 = F("Após novo atraso, estações da Linha 5 do Metrô de São Paulo ficam previstas para agosto", DT,
    "https://diariodotransporte.com.br/2018/07/12/apos-novo-atraso-estacoes-da-linha-5-do-metro-de-sao-paulo-estao-previstas-para-agosto/")
f_l5_wikipt = F("Linha 5 do Metrô de São Paulo", "Wikipédia", "https://pt.wikipedia.org/wiki/Linha_5_do_Metr%C3%B4_de_S%C3%A3o_Paulo")
f_l5_baldy = F("Baldy promete entregar extensão da linha 5-Lilás do Metrô para o Jardim Ângela até 2024", DT,
    "https://diariodotransporte.com.br/2019/05/23/baldy-promete-entregar-extensao-da-linha-5-lilas-do-metro-para-o-jardim-angela-ate-2024/")
f_l5_metropoles = F("Prefeitura aprova projeto de expansão da Linha 5-Lilás até o Jardim Ângela", "Metrópoles",
    "https://www.metropoles.com/sao-paulo/prefeitura-aprova-projeto-expansao")
f_l5_tarc23 = F("Obras de extensão da Linha 5-Lilás até o Jardim Ângela e da Linha 4-Amarela até Taboão da Serra começam em 2024, promete Tarcísio", DT,
    "https://diariodotransporte.com.br/2023/09/30/ouca-obras-de-extensao-da-linha-5-lilas-ate-o-jardim-angela-e-da-linha-4-amarela-ate-taboao-da-serra-comecam-em-2024-promete-tarcisio/")

f_l15_camara = F("Monotrilho chega à Cidade Tiradentes em 2012", "Câmara Municipal de São Paulo",
    "https://www.saopaulo.sp.leg.br/blog/monotrilho-chega-a-cidade-tiradentes-em-2012/")
f_l15_alck13 = F("Alckmin anuncia expansão da Linha 15-Prata do Metrô até o bairro Ipiranga", "ABC do ABC",
    "https://abcdoabc.com.br/alckmin-anuncia-expansao-da-linha-15-prata-do-metro-ate-o-bairro-ipiranga/")
f_l15_doria19 = F("João Doria promete prolongamento do monotrilho até Cidade Tiradentes no ano de 2022", DT,
    "https://diariodotransporte.com.br/2019/12/16/joao-doria-promete-prolongamento-do-monotrilho-ate-cidade-tiradentes-no-ano-de-2022/")
f_l15_contrato26 = F("Metrô prorroga até abril de 2027 contrato com Consórcio Expresso Monotrilho Leste para a Linha 15-Prata", DT,
    "https://diariodotransporte.com.br/2026/09/21/metro-prorroga-ate-abril-de-2027-contrato-com-consorcio-expresso-monotrilho-leste-para-a-linha-15-prata/")
f_l15_jc = F("Estação Jardim Colonial da Linha 15-Prata de monotrilho será entregue nesta quarta (29)", DT,
    "https://diariodotransporte.com.br/2021/12/28/estacao-jardim-colonial-da-linha-15-prata-de-monotrilho-sera-entregue-nesta-quarta-29/")
f_l15_jp = F("Doria e Baldy inauguram estação Jardim Planalto do monotrilho 15-Prata nesta segunda, 26", DT,
    "https://diariodotransporte.com.br/2019/08/25/doria-e-baldy-inauguram-estacao-jardim-planalto-do-monotrilho-15-prata-nesta-segunda-26/")
f_l15_3est = F("Três estações do monotrilho da linha 15-Prata serão inauguradas nesta segunda, 16", DT,
    "https://diariodotransporte.com.br/2019/12/15/tres-estacoes-do-monotrilho-da-linha-15-prata-serao-inauguradas-nesta-segunda-16/")
f_l15_wiki = F("Line 15 (São Paulo Metro)", "Wikipedia", "https://en.wikipedia.org/wiki/Line_15_(S%C3%A3o_Paulo_Metro)")

f_l19_2021 = F("Governo de São Paulo assina autorização para projeto base da Linha 19-Celeste", DT,
    "https://diariodotransporte.com.br/2021/12/21/governo-de-sao-paulo-assina-autorizacao-para-projeto-base-da-linha-19-celeste/")
f_l19_just = F("Justiça rejeita pedido de consórcio e mantém decisão do Metrô na Linha 19-Celeste", DT,
    "https://diariodotransporte.com.br/2026/02/10/justica-rejeita-pedido-de-consorcio-e-mantem-decisao-do-metro-na-linha-19-celeste/")
f_l19_cetesb = F("Cetesb autoriza início das obras da Estação Dutra da Linha 19-Celeste em Guarulhos", DT,
    "https://diariodotransporte.com.br/2026/03/25/cetesb-autoriza-inicio-das-obras-da-estacao-dutra-da-linha-19-celeste-em-guarulhos/")
f_l19_wiki = F("Line 19 (São Paulo Metro)", "Wikipedia", "https://en.wikipedia.org/wiki/Line_19_(S%C3%A3o_Paulo_Metro)")

f_l16_cetesb = F("Linha 16-Violeta do Metrô de São Paulo terá de apresentar estudo de impacto ambiental para avançar no licenciamento, determina Cetesb", DT,
    "https://diariodotransporte.com.br/2026/09/24/linha-16-violeta-do-metro-de-sao-paulo-tera-de-apresentar-estudo-de-impacto-ambiental-para-avancar-no-licenciamento-determina-cetesb/")
f_l16_infomoney = F("Governo de SP entrega estudos da Linha 16 do Metrô e mira leilão para 2026", "InfoMoney", "https://www.infomoney.com.br/?p=3056797")

f_l20_nov26 = F("ABC terá segunda linha de metrô em estudo; consórcio confirma avanço da Linha 21-Vinho e obras da Linha 20-Rosa a partir de Santo André em 2028", DT,
    "https://diariodotransporte.com.br/2026/11/05/video-abc-tera-segunda-linha-de-metro-em-estudo-consorcio-confirma-avanco-da-linha-21-vinho-e-obras-da-linha-20-rosa-a-partir-de-santo-andre-em-2028/")
f_l20_dgabc = F("Linha 20-Rosa vai chegar à região até 2035, estima Metrô", "Diário do Grande ABC",
    "https://www.dgabc.com.br/Noticia/4097294/linha-20-rosa-vai-chegar-a-regiao-ate-2040-estima-metro")
f_l20_wiki = F("Line 20 (São Paulo Metro)", "Wikipedia", "https://en.wikipedia.org/wiki/Line_20_(S%C3%A3o_Paulo_Metro)")

f_wiki_l1 = F("Linha 1 do Metrô de São Paulo", "Wikipédia", "https://pt.wikipedia.org/wiki/Linha_1_do_Metr%C3%B4_de_S%C3%A3o_Paulo")
f_wiki_l2 = F("Linha 2 do Metrô de São Paulo", "Wikipédia", "https://pt.wikipedia.org/wiki/Linha_2_do_Metr%C3%B4_de_S%C3%A3o_Paulo")
f_wiki_l3 = F("Linha 3 do Metrô de São Paulo", "Wikipédia", "https://pt.wikipedia.org/wiki/Linha_3_do_Metr%C3%B4_de_S%C3%A3o_Paulo")

f_l4_gp2015 = F("Rescisão de contrato da Linha 4 do Metrô de SP vai atrasar obras em um ano", "Gazeta do Povo (Estadão Conteúdo)",
    "https://www.gazetadopovo.com.br/vida-e-cidadania/rescisao-de-contrato-da-linha-4-do-metro-de-sp-vai-atrasar-obras-em-um-ano-65r7qou9pow095in7b0ai0rod")
f_l6_estadao2013 = F("Linha 6-Laranja: PPP de R$ 9,6 bilhões, 15 estações previstas para 2020 (caderno Expansão Imobiliária, p. H8, 29/11/2013)", "O Estado de S. Paulo (acervo Hemeroteca Unisanta)",
    "https://sites.unisanta.br/hemeroteca/arquivos/a1008.pdf")
f_l6_janeiro = F("Prometida para outubro, ligação da Linha Laranja até a estação Brasilândia só será entregue em janeiro", "Revista Ferroviária (O Globo)",
    "https://revistaferroviaria.com.br/2026/12/prometida-para-outubro-ligacao-da-linha-laranja-ate-a-estacao-brasilandia-so-sera-entregue-em-janeiro/")
f_l19_out26 = F("Linha 19-Celeste deve ter contratos de obras assinados 'logo', diz Tarcísio", "Revista Ferroviária",
    "https://revistaferroviaria.com.br/2026/10/linha-19-celeste-deve-ter-contratos-de-obras-assinados-logo-diz-tarcisio/")
f_l19_viatrolebus = F("Tarcísio diz que obra da Linha 19 começa no ano que vem", "Via Trólebus",
    "https://viatrolebus.com.br/2026/10/tarcisio-diz-que-obra-da-linha-19-comeca-no-ano-que-vem/")

# ---------------- Estações ----------------
# id: (nome, [linhas], lat, lng, status, inauguracao)
E = {}
def est(id, nome, linhas, lat, lng, status, inaug=None):
    E[id] = {"id": id, "nome": nome, "linhas": linhas, "lat": lat, "lng": lng, "status": status, "inauguracao": inaug}

# Linha 1
est("tucuruvi","Tucuruvi",["1"],-23.4801,-46.6033,"operando","1998-04-29")
est("parada-inglesa","Parada Inglesa",["1"],-23.4888,-46.6087,"operando","1998-04-29")
est("jardim-sao-paulo","Jardim São Paulo-Ayrton Senna",["1"],-23.4924,-46.6163,"operando","1998-04-29")
est("santana","Santana",["1"],-23.5026,-46.6250,"operando","1975-09-26")
est("carandiru","Carandiru",["1"],-23.5090,-46.6249,"operando","1975-09-26")
est("portuguesa-tiete","Portuguesa-Tietê",["1"],-23.5164,-46.6253,"operando","1975-09-26")
est("armenia","Armênia",["1"],-23.5253,-46.6292,"operando","1975-09-26")
est("tiradentes","Tiradentes",["1"],-23.5310,-46.6316,"operando","1975-09-26")
est("luz","Luz",["1","4"],-23.5363,-46.6336,"operando","1975-09-26")
est("sao-bento","São Bento",["1","19"],-23.5440,-46.6336,"operando","1975-09-26")
est("se","Sé",["1","3"],-23.5503,-46.6339,"operando","1978-02-17")
est("japao-liberdade","Japão-Liberdade",["1"],-23.5555,-46.6355,"operando","1975-02-17")
est("sao-joaquim","São Joaquim",["1","6"],-23.5617,-46.6383,"operando","1975-02-17")
est("vergueiro","Vergueiro",["1"],-23.5690,-46.6396,"operando","1975-02-17")
est("paraiso","Paraíso",["1","2"],-23.5759,-46.6408,"operando","1975-02-17")
est("ana-rosa","Ana Rosa",["1","2","16"],-23.5811,-46.6383,"operando","1975-02-17")
est("vila-mariana","Vila Mariana",["1"],-23.5893,-46.6346,"operando","1974-09-14")
est("santa-cruz","Santa Cruz",["1","5"],-23.5988,-46.6369,"operando","1974-09-14")
est("praca-da-arvore","Praça da Árvore",["1"],-23.6106,-46.6378,"operando","1974-09-14")
est("saude","Saúde-Ultrafarma",["1","20"],-23.6182,-46.6393,"operando","1974-09-14")
est("sao-judas","São Judas",["1"],-23.6257,-46.6405,"operando","1974-09-14")
est("conceicao","Conceição",["1"],-23.6355,-46.6409,"operando","1974-09-14")
est("jabaquara","Jabaquara",["1","17"],-23.6456,-46.6416,"operando","1974-09-14")

# Linha 2
est("vila-madalena","Vila Madalena",["2"],-23.5462,-46.6909,"operando","1998-11-21")
est("sumare","Sumaré",["2"],-23.5506,-46.6773,"operando","1998-11-21")
est("clinicas","Clínicas",["2"],-23.5540,-46.6705,"operando","1992")
est("consolacao","Consolação",["2"],-23.5577,-46.6604,"operando","1991-01-25")
est("trianon-masp","Trianon-Masp",["2"],-23.5617,-46.6560,"operando","1991-01-25")
est("brigadeiro","Brigadeiro",["2"],-23.5689,-46.6476,"operando","1991-01-25")
est("chacara-klabin","Chácara Klabin",["2","5"],-23.5926,-46.6292,"operando","2006")
est("santos-imigrantes","Santos-Imigrantes",["2"],-23.5984,-46.6195,"operando","2006")
est("alto-do-ipiranga","Alto do Ipiranga",["2"],-23.6025,-46.6123,"operando","2007-06-30")
est("sacoma","Sacomã",["2"],-23.6015,-46.6020,"operando","2010-01-30")
est("tamanduatei","Tamanduateí",["2"],-23.5927,-46.5898,"operando","2010-09-21")
est("vila-prudente","Vila Prudente",["2","15"],-23.5839,-46.5817,"operando","2010-08")
# Linha 2 – expansão (estimadas)
est("orfanato","Orfanato",["2"],-23.5785,-46.5785,"obras")
est("santa-clara","Santa Clara",["2"],-23.5715,-46.5720,"obras")
est("analia-franco","Anália Franco",["2","16"],-23.5625,-46.5610,"obras")
est("vila-formosa","Vila Formosa",["2"],-23.5665,-46.5490,"obras")
est("santa-isabel","Santa Isabel",["2"],-23.5605,-46.5415,"obras")
est("guilherme-giorgi","Guilherme Giorgi",["2"],-23.5540,-46.5370,"obras")
est("aricanduva","Aricanduva",["2"],-23.5440,-46.5345,"obras")
est("penha","Penha",["2","3"],-23.5333,-46.5427,"operando","1986")
est("penha-de-franca","Penha de França",["2"],-23.5240,-46.5440,"obras")
est("gabriela-mistral","Gabriela Mistral",["2"],-23.5155,-46.5425,"obras")
est("fernao-dias","Fernão Dias",["2"],-23.5065,-46.5400,"obras")
est("ponte-grande","Ponte Grande",["2"],-23.4975,-46.5385,"obras")
est("dutra","Dutra",["2","19"],-23.4880,-46.5335,"obras")

# Linha 3
est("palmeiras-barra-funda","Palmeiras-Barra Funda",["3"],-23.5254,-46.6672,"operando","1988")
est("marechal-deodoro","Marechal Deodoro",["3"],-23.5338,-46.6559,"operando","1983")
est("santa-cecilia","Santa Cecília",["3"],-23.5390,-46.6491,"operando","1983")
est("republica","República",["3","4"],-23.5439,-46.6426,"operando","1982")
est("anhangabau","Anhangabaú",["3","19"],-23.5477,-46.6388,"operando","1983")
est("pedro-ii","Pedro II",["3"],-23.5498,-46.6265,"operando","1979-03-10")
est("bras","Brás",["3"],-23.5466,-46.6158,"operando","1979-03-10")
est("bresser-mooca","Bresser-Mooca",["3"],-23.5466,-46.6075,"operando","1981-11-05")
est("belem","Belém",["3"],-23.5426,-46.5899,"operando","1981-11-05")
est("tatuape","Tatuapé",["3"],-23.5401,-46.5765,"operando","1981-11-05")
est("carrao","Carrão",["3"],-23.5379,-46.5644,"operando","1986")
est("vila-matilde","Vila Matilde",["3"],-23.5317,-46.5309,"operando","1988")
est("guilhermina-esperanca","Guilhermina-Esperança",["3"],-23.5294,-46.5165,"operando","1988")
est("patriarca","Patriarca-Vila Ré",["3"],-23.5312,-46.5012,"operando","1988")
est("artur-alvim","Artur Alvim",["3"],-23.5398,-46.4844,"operando","1988")
est("corinthians-itaquera","Corinthians-Itaquera",["3"],-23.5425,-46.4714,"operando","1988")

# Linha 4
est("higienopolis-mackenzie","Higienópolis-Mackenzie",["4","6"],-23.5475,-46.6523,"operando","2018-01-23")
est("paulista","Paulista",["4"],-23.5550,-46.6625,"operando","2010-05-25")
est("oscar-freire","Oscar Freire",["4","16"],-23.5614,-46.6726,"operando","2018-04-04")
est("fradique-coutinho","Fradique Coutinho",["4","20"],-23.5664,-46.6842,"operando","2014-11-15")
est("faria-lima","Faria Lima",["4"],-23.5671,-46.6935,"operando","2010-05-25")
est("pinheiros","Pinheiros",["4"],-23.5671,-46.7020,"operando","2011-05-16")
est("butanta","Butantã",["4"],-23.5718,-46.7083,"operando","2011-03-28")
est("sao-paulo-morumbi","São Paulo-Morumbi",["4","17"],-23.5868,-46.7233,"operando","2018-10-27")
est("vila-sonia","Vila Sônia",["4"],-23.5996,-46.7360,"operando","2021-12-17")
est("chacara-do-jockey","Chácara do Jockey",["4"],-23.6055,-46.7445,"obras")
est("taboao-da-serra","Taboão da Serra",["4"],-23.6135,-46.7580,"obras")

# Linha 5
est("capao-redondo","Capão Redondo",["5"],-23.6599,-46.7684,"operando","2002-10-20")
est("campo-limpo","Campo Limpo",["5"],-23.6491,-46.7585,"operando","2002-10-20")
est("vila-das-belezas","Vila das Belezas",["5"],-23.6431,-46.7430,"operando","2002-10-20")
est("giovanni-gronchi","Giovanni Gronchi",["5"],-23.6440,-46.7330,"operando","2002-10-20")
est("santo-amaro","Santo Amaro",["5"],-23.6548,-46.7195,"operando","2002-10-20")
est("largo-treze","Largo Treze",["5"],-23.6539,-46.7086,"operando","2002-10-20")
est("adolfo-pinheiro","Adolfo Pinheiro",["5"],-23.6505,-46.7040,"operando","2014-02-12")
est("alto-da-boa-vista","Alto da Boa Vista",["5"],-23.6415,-46.6995,"operando","2017-09-06")
est("borba-gato","Borba Gato",["5"],-23.6337,-46.6929,"operando","2017-09-06")
est("brooklin","Brooklin",["5"],-23.6265,-46.6884,"operando","2017-09-06")
est("campo-belo","Campo Belo",["5","17"],-23.6187,-46.6818,"operando","2019-04-08")
est("eucaliptos","Eucaliptos",["5"],-23.6098,-46.6695,"operando","2018-03-02")
est("moema","Moema",["5","20"],-23.6036,-46.6621,"operando","2018-04-05")
est("aacd-servidor","AACD-Servidor",["5"],-23.5976,-46.6527,"operando","2018-08-31")
est("hospital-sao-paulo","Hospital São Paulo",["5"],-23.5985,-46.6446,"operando","2018-09-28")
est("comendador-santana","Comendador Sant'Anna",["5"],-23.6720,-46.7745,"planejada")
est("jardim-angela","Jardim Ângela",["5"],-23.6920,-46.7720,"planejada")

# Linha 15
est("ipiranga","Ipiranga",["15"],-23.5847,-46.6068,"obras")
est("oratorio","Oratório",["15"],-23.5885,-46.5723,"operando","2014-08-30")
est("sao-lucas","São Lucas",["15"],-23.5960,-46.5640,"operando","2018-04-06")
est("camilo-haddad","Camilo Haddad",["15"],-23.6015,-46.5545,"operando","2018-04-06")
est("vila-tolstoi","Vila Tolstói",["15"],-23.6058,-46.5455,"operando","2018-04-06")
est("vila-uniao","Vila União",["15"],-23.6092,-46.5370,"operando","2018-04-06")
est("jardim-planalto","Jardim Planalto",["15"],-23.6118,-46.5255,"operando","2019-08-26")
est("sapopemba","Sapopemba",["15"],-23.6118,-46.5110,"operando","2019-12-16")
est("fazenda-da-juta","Fazenda da Juta",["15"],-23.6105,-46.4935,"operando","2019-12-16")
est("sao-mateus","São Mateus",["15"],-23.6080,-46.4790,"operando","2019-12-16")
est("jardim-colonial","Jardim Colonial",["15"],-23.6030,-46.4660,"operando","2021-12-29")
est("boa-esperanca","Boa Esperança",["15"],-23.5990,-46.4540,"obras")
est("jacu-pessego","Jacu-Pêssego",["15"],-23.5960,-46.4425,"obras")
est("jardim-marilu","Jardim Marilu",["15"],-23.5900,-46.4260,"planejada")
est("jardim-pedra-branca","Jardim Pedra Branca",["15"],-23.5845,-46.4150,"planejada")
est("cidade-tiradentes","Cidade Tiradentes",["15"],-23.5820,-46.4045,"planejada")
est("hospital-cidade-tiradentes","Hospital Cidade Tiradentes",["15"],-23.5775,-46.3975,"planejada")

# Linha 6
est("brasilandia","Brasilândia",["6"],-23.4690,-46.6880,"obras")
est("maristela","Maristela",["6"],-23.4755,-46.6905,"obras")
est("itaberaba","Itaberaba-Hospital Vila Penteado",["6"],-23.4815,-46.6950,"obras")
est("joao-paulo-i","João Paulo I",["6"],-23.4905,-46.6965,"operando","2026-07-02")
est("freguesia-do-o","Freguesia do Ó",["6"],-23.4990,-46.6950,"operando","2026-07-02")
est("santa-marina","Santa Marina",["6","20"],-23.5105,-46.6905,"operando","2026-07-02")
est("agua-branca","Água Branca",["6"],-23.5196,-46.6869,"operando","2026-07-02")
est("sesc-pompeia","SESC-Pompeia",["6"],-23.5268,-46.6825,"operando","2026-07-02")
est("perdizes","Perdizes",["6"],-23.5357,-46.6770,"operando","2026-07-02")
est("puc-cardoso-de-almeida","PUC-Cardoso de Almeida",["6"],-23.5390,-46.6700,"obras")
est("faap-pacaembu","FAAP-Pacaembu",["6"],-23.5435,-46.6610,"obras")
est("14-bis-saracura","14 Bis-Saracura",["6"],-23.5540,-46.6465,"obras")
est("bela-vista","Bela Vista",["6"],-23.5585,-46.6425,"obras")

# Linha 17
est("morumbi-cptm","Morumbi",["17"],-23.6217,-46.6995,"operando","2026-03-31")
est("chucri-zaidan","Chucri Zaidan",["17"],-23.6212,-46.6935,"operando","2026-03-31")
est("vila-cordeiro","Vila Cordeiro",["17"],-23.6213,-46.6870,"operando","2026-03-31")
est("vereador-jose-diniz","Vereador José Diniz",["17"],-23.6218,-46.6745,"operando","2026-03-31")
est("brooklin-paulista","Brooklin Paulista",["17"],-23.6232,-46.6680,"operando","2026-03-31")
est("aeroporto-de-congonhas","Aeroporto de Congonhas",["17"],-23.6268,-46.6575,"operando","2026-03-31")
est("washington-luis","Washington Luís",["17"],-23.6315,-46.6635,"operando","2026-06-30")
est("vila-paulista","Vila Paulista",["17"],-23.6370,-46.6590,"planejada")
est("vila-babilonia","Vila Babilônia",["17"],-23.6410,-46.6545,"planejada")
est("cidade-leonor","Cidade Leonor",["17"],-23.6440,-46.6500,"planejada")
est("hospital-saboia","Hospital Sabóia",["17"],-23.6460,-46.6455,"planejada")

# Linha 16 (estimadas)
est("teodoro-sampaio","Teodoro Sampaio",["16"],-23.5625,-46.6815,"planejada")
est("nove-de-julho","Nove de Julho",["16"],-23.5715,-46.6670,"planejada")
est("jardim-paulista","Jardim Paulista",["16"],-23.5770,-46.6605,"planejada")
est("parque-ibirapuera","Parque Ibirapuera",["16"],-23.5840,-46.6565,"planejada")
est("dante-pazzanese","Dante Pazzanese",["16"],-23.5856,-46.6490,"planejada")
est("parque-aclimacao","Parque Aclimação",["16"],-23.5725,-46.6300,"planejada")
est("parque-independencia","Parque Independência",["16"],-23.5835,-46.6110,"planejada")
est("sao-carlos","São Carlos",["16"],-23.5775,-46.5990,"planejada")
est("paes-de-barros","Paes de Barros",["16"],-23.5665,-46.5920,"planejada")
est("vila-bertioga","Vila Bertioga",["16"],-23.5600,-46.5830,"planejada")
est("alvaro-ramos","Álvaro Ramos",["16"],-23.5545,-46.5765,"planejada")
est("regente-feijo","Regente Feijó",["16"],-23.5575,-46.5690,"planejada")
est("abel-ferreira","Abel Ferreira",["16"],-23.5590,-46.5470,"planejada")

# Linha 19 (estimadas)
est("bosque-maia","Bosque Maia",["19"],-23.4560,-46.5320,"planejada")
est("guarulhos-centro","Guarulhos Centro",["19"],-23.4650,-46.5300,"planejada")
est("vila-augusta","Vila Augusta",["19"],-23.4765,-46.5320,"planejada")
est("itapegica","Itapegica",["19"],-23.4950,-46.5480,"planejada")
est("jardim-julieta","Jardim Julieta",["19"],-23.4965,-46.5640,"planejada")
est("vila-sabrina","Vila Sabrina",["19"],-23.4930,-46.5800,"planejada")
est("cerejeiras","Cerejeiras",["19"],-23.4995,-46.5870,"planejada")
est("santo-eduardo","Santo Eduardo",["19"],-23.5060,-46.5890,"planejada")
est("vila-maria","Vila Maria",["19"],-23.5135,-46.5905,"planejada")
est("catumbi","Catumbi",["19"],-23.5300,-46.6035,"planejada")
est("silva-teles","Silva Teles",["19"],-23.5360,-46.6150,"planejada")
est("cerealista","Cerealista",["19"],-23.5405,-46.6260,"planejada")

# Linha 20 (estimadas)
est("lapa","Lapa",["20"],-23.5205,-46.7030,"planejada")
est("vila-romana","Vila Romana",["20"],-23.5300,-46.6990,"planejada")
est("cerro-cora","Cerro Corá",["20"],-23.5410,-46.7040,"planejada")
est("girassol","Girassol",["20"],-23.5525,-46.6925,"planejada")
est("cardeal-arcoverde","Cardeal Arcoverde",["20"],-23.5595,-46.6880,"planejada")
est("tabapua","Tabapuã",["20"],-23.5780,-46.6800,"planejada")
est("jk","JK",["20"],-23.5870,-46.6790,"planejada")
est("vila-nova-conceicao","Vila Nova Conceição",["20"],-23.5945,-46.6700,"planejada")
est("rubem-berta","Rubem Berta",["20"],-23.6085,-46.6545,"planejada")
est("indianopolis","Indianópolis",["20"],-23.6130,-46.6475,"planejada")
est("abraao-de-morais","Abraão de Morais",["20"],-23.6250,-46.6290,"planejada")
est("cursino","Cursino",["20"],-23.6330,-46.6180,"planejada")
est("jardim-climax","Jardim Clímax",["20"],-23.6420,-46.6080,"planejada")
est("liviero","Liviero",["20"],-23.6520,-46.5980,"planejada")
est("taboao-pauliceia","Taboão-Paulicéia",["20"],-23.6600,-46.5850,"planejada")
est("rudge-ramos","Rudge Ramos",["20"],-23.6670,-46.5700,"planejada")
est("afonsina","Afonsina",["20"],-23.6655,-46.5520,"planejada")
est("principe-de-gales","Príncipe de Gales",["20"],-23.6635,-46.5450,"planejada")
est("portugal","Portugal",["20"],-23.6600,-46.5375,"planejada")
est("celso-daniel-santo-andre","Prefeito Celso Daniel-Santo André",["20"],-23.6575,-46.5305,"planejada")

# ---------------- Linhas / trechos ----------------
def T(id, nome, status, km, estacoes, promessas, entrega_real, previsao_atual, texto, fontes, anuncio=None):
    return {"id": id, "nome": nome, "status": status, "km": km, "estacoes": estacoes,
            "anuncio_original": anuncio, "promessas": promessas, "entrega_real": entrega_real,
            "previsao_atual": previsao_atual, "situacao_texto": texto, "fontes_situacao": fontes}

GOV = "Governo do Estado de SP"

linhas = []

# L1
linhas.append({"modo":"metro","id":"1","nome":"Linha 1-Azul","cor":"#0455A1","operador":"Metrô","trechos":[
  T("1-principal","Tucuruvi – Jabaquara","operando",20.2,
    ["tucuruvi","parada-inglesa","jardim-sao-paulo","santana","carandiru","portuguesa-tiete","armenia","tiradentes","luz","sao-bento","se","japao-liberdade","sao-joaquim","vergueiro","paraiso","ana-rosa","vila-mariana","santa-cruz","praca-da-arvore","saude","sao-judas","conceicao","jabaquara"],
    [], "1998-04-29", None,
    "Primeira linha do metrô paulistano, aberta entre 1974 e 1975 (Jabaquara–Santana) e estendida até Tucuruvi em 1998. Opera integralmente; não há extensão em obras.",
    [f_wiki_l1], "1968")
]})

# L2
p_l2_penha = [
  P("2012-10-15","2025",f"{GOV} (gestão Geraldo Alckmin)",f_l2_2012,"Previa fase 1 (Vila Prudente–Vila Formosa) em 2020 e fase 2 (Vila Formosa–Dutra, passando pela Penha) em 2025."),
  P("2019-04-01","2025","Apresentação atribuída à STM (a secretaria disse desconhecer o relatório)",f_l2_stm2019,"Apresentação atribuída à STM: extensão 'a partir de 2025'."),
  P("2020-01-17","2026",f"{GOV} (gestão João Doria; secretário Alexandre Baldy)",f_l2_2020,"Prazo de seis anos a partir da ordem de serviço."),
  P("2021-08-19","2026",f"{GOV} (gestão João Doria; secretário Alexandre Baldy)",f_l2_2021),
  P("2024-08-06","2027",f"{GOV} (gestão Tarcísio de Freitas)",f_l2_2024,"Vila Formosa em 2026 e Penha em 2027."),
  P("2026-10-16","2029",f"{GOV} (gestão Tarcísio de Freitas)",f_l2_penha26,"Início da operação 'entre o final de 2028 e o início de 2029'."),
]
p_l2_gru = [
  P("2012-10-15","2025",f"{GOV} (gestão Geraldo Alckmin)",f_l2_2012,"Fase 2 (Vila Formosa–Dutra)."),
  P("2021-08-19","2028",f"{GOV} (gestão João Doria; secretário Alexandre Baldy)",f_l2_2021),
  P("2026-10-16","2032",f"{GOV} (gestão Tarcísio de Freitas)",f_l2_penha26),
]
linhas.append({"modo":"metro","id":"2","nome":"Linha 2-Verde","cor":"#007E5E","operador":"Metrô","trechos":[
  T("2-principal","Vila Madalena – Vila Prudente","operando",14.7,
    ["vila-madalena","sumare","clinicas","consolacao","trianon-masp","brigadeiro","paraiso","ana-rosa","chacara-klabin","santos-imigrantes","alto-do-ipiranga","sacoma","tamanduatei","vila-prudente"],
    [], "2010-08", None,
    "Aberta em etapas entre 1991 (Paraíso–Consolação) e 2010 (Vila Prudente). Opera integralmente entre Vila Madalena e Vila Prudente.",
    [f_wiki_l2], None),
  T("2-penha","Vila Prudente – Penha (expansão)","obras",8.3,
    ["vila-prudente","orfanato","santa-clara","analia-franco","vila-formosa","santa-isabel","guilherme-giorgi","aricanduva","penha"],
    p_l2_penha, None, "2029",
    "Obras em andamento, com cerca de 85% do túnel escavado em dez/2026. O governo estadual prevê início da operação entre o fim de 2028 e o início de 2029. Uma primeira licitação (2014) foi suspensa em 2015 por falta de recursos.",
    [f_l2_penha26, f_l2_cm, f_l2_tribuna, f_metro_rel], "2012"),
  T("2-guarulhos","Penha – Dutra (Guarulhos)","obras",5.8,
    ["penha","penha-de-franca","gabriela-mistral","fernao-dias","ponte-grande","dutra"],
    p_l2_gru, None, "2032",
    "Obras iniciais da Estação Dutra começaram em mar/2026 e o Metrô pediu em nov/2026 licença de instalação do trecho em Guarulhos. Previsão oficial de conclusão até Guarulhos em 2032.",
    [f_l2_band_dutra, f_l2_dutra, f_l2_penha26, f_l2_estacoes], "2012"),
]})

# L3
linhas.append({"modo":"metro","id":"3","nome":"Linha 3-Vermelha","cor":"#EE372F","operador":"Metrô","trechos":[
  T("3-principal","Palmeiras-Barra Funda – Corinthians-Itaquera","operando",22.0,
    ["palmeiras-barra-funda","marechal-deodoro","santa-cecilia","republica","anhangabau","se","pedro-ii","bras","bresser-mooca","belem","tatuape","carrao","penha","vila-matilde","guilhermina-esperanca","patriarca","artur-alvim","corinthians-itaquera"],
    [], "1988", None,
    "Aberta a partir de 1979 (Sé–Brás) e concluída em 1988 entre Barra Funda e Itaquera. Opera integralmente; não há extensão em obras.",
    [f_wiki_l3], None)
]})

# L4
p_l4 = [
  P("2001","2009",f"{GOV} (gestão Geraldo Alckmin)",f_l4_wikipt,"Previsão de 2001: fase 1 em 2006 e fase 2 (até Vila Sônia) em 2009."),
  P("2011","2014",f"{GOV} (gestão Geraldo Alckmin)",f_l4_cb,"Data aproximada: a fonte diz só que a linha foi 'prometida pela gestão Geraldo Alckmin para 2014', sem informar quando; Alckmin voltou ao governo em jan/2011."),
  P("2015-07-30","2018",f"{GOV} (gestão Geraldo Alckmin; secretário Clodoaldo Pelissioni)",f_l4_gp2015,"Após rescindir o contrato com o consórcio Isolux Corsán, o secretário manteve 2018 para concluir a fase 2 (Higienópolis-Mackenzie no começo de 2017, Vila Sônia no início de 2018)."),
  P("2017-06-13","2019",f"{GOV} (gestão Geraldo Alckmin; secretário Clodoaldo Pelissioni)",f_stm2017,"Vila Sônia para o fim de 2019; demais estações ao longo de 2018."),
  P("2021-04-19","2021-12",f"{GOV} (gestão João Doria; secretário Alexandre Baldy)",f_l4_gazeta21,"Vila Sônia para dezembro de 2021, após promessa anterior de fim de 2020."),
]
p_l4_tab = [
  P("2010","2014",GOV,f_l4_gazeta21,"Primeiras notícias da extensão, com chegada a Taboão prevista para 2014; data aproximada (a fonte só diz 'em 2010')."),
  P("2012-05","2016",f"{GOV} (gestão Geraldo Alckmin)",f_l4_wikipt,"Anúncio do governador em maio de 2012."),
  P("2026-04-17","2031","Motiva Trilhos (concessionária)",f_l4_cnn,"CEO da Motiva: entregas parciais a partir de 2028 e conclusão até 2031."),
]
linhas.append({"modo":"metro","id":"4","nome":"Linha 4-Amarela","cor":"#FFD400","operador":"ViaQuatro (Motiva)","trechos":[
  T("4-principal","Luz – Vila Sônia","operando",12.8,
    ["luz","republica","higienopolis-mackenzie","paulista","oscar-freire","fradique-coutinho","faria-lima","pinheiros","butanta","sao-paulo-morumbi","vila-sonia"],
    p_l4, "2021-12-17", None,
    "Primeira linha operada pela iniciativa privada. Aberta a partir de 2010; a última estação prevista (Vila Sônia) foi inaugurada em dez/2021.",
    [f_l4_cb, f_l4_wikipt], "1993"),
  T("4-taboao","Vila Sônia – Taboão da Serra (extensão)","obras",3.3,
    ["vila-sonia","chacara-do-jockey","taboao-da-serra"],
    p_l4_tab, None, "2031",
    "Escavações começaram em mar/2026, executadas pela concessionária (Motiva) com aporte estadual. A Motiva prevê entregas a partir de 2028 e conclusão até 2031.",
    [f_l4_cnn, f_l4_esc], "2010"),
]})

# L5
p_l5_ext = [
  P("2009","2014",GOV,f_stm2017,"Data aproximada da promessa (início da expansão, 2009). A matéria de 2017 diz que 'a previsão inicial para o trecho completo era 2014'; a Wikipédia cita 2013."),
  P("2017-06-13","2017-12",f"{GOV} (gestão Geraldo Alckmin; secretário Clodoaldo Pelissioni)",f_stm2017,"Eucaliptos a Chácara Klabin em dez/2017; Campo Belo em 2018."),
  P("2018-01","2018-04",f"{GOV} (gestão Geraldo Alckmin; secretário Clodoaldo Pelissioni)",f_l5_2018,"Cronograma definido em jan/2018: Santa Cruz e Chácara Klabin em abr/2018."),
  P("2018-07","2018-08",f"{GOV} (gestão Márcio França)",f_l5_2018),
]
p_l5_ja = [
  P("2019-05-23","2024",f"{GOV} (gestão João Doria; secretário Alexandre Baldy)",f_l5_baldy,"Início das obras previsto para 2021."),
  P("2025-07-17","2028","Governo do Estado / ViaMobilidade (projeto aprovado pela Prefeitura)",f_l5_metropoles,"Previsão de término das obras em 2028, segundo estudos iniciais."),
]
linhas.append({"modo":"metro","id":"5","nome":"Linha 5-Lilás","cor":"#9B3894","operador":"ViaMobilidade (Motiva)","trechos":[
  T("5-original","Capão Redondo – Largo Treze","operando",8.4,
    ["capao-redondo","campo-limpo","vila-das-belezas","giovanni-gronchi","santo-amaro","largo-treze"],
    [], "2002-10-20", None,
    "Primeiro trecho, entregue em out/2002 (obras iniciadas em 1998).",
    [f_l5_wikipt], "1998"),
  T("5-extensao","Largo Treze – Chácara Klabin","operando",11.6,
    ["largo-treze","adolfo-pinheiro","alto-da-boa-vista","borba-gato","brooklin","campo-belo","eucaliptos","moema","aacd-servidor","hospital-sao-paulo","santa-cruz","chacara-klabin"],
    p_l5_ext, "2019-04-08", None,
    "Extensão entregue em etapas entre 2014 (Adolfo Pinheiro) e 2018; a última estação, Campo Belo, abriu em abr/2019.",
    [f_l5_wikipt, f_l5_2018], "2009"),
  T("5-jardim-angela","Capão Redondo – Jardim Ângela (extensão)","planejada",4.9,
    ["capao-redondo","comendador-santana","jardim-angela"],
    p_l5_ja, None, "2028",
    "Termo aditivo para estudos e projetos assinado em jun/2024; o aditivo das obras ainda não tinha sido assinado até abr/2026 (pendente de financiamento). Projeto aprovado pela Prefeitura em 2025. Não há obras.",
    [f_l5_metropoles, f_l4_cnn, f_l5_tarc23], "2019"),
]})

# L15
linhas.append({"modo":"metro","id":"15","nome":"Linha 15-Prata","cor":"#9E9E9E","operador":"Metrô","trechos":[
  T("15-vp-oratorio","Vila Prudente – Oratório","operando",2.9,
    ["vila-prudente","oratorio"],
    [P("2009-06-03","2010","Metrô (diretoria de engenharia e construção)",f_l15_camara),
     P("2013-08-30","2014-01",f"{GOV} (gestão Geraldo Alckmin)",f_l15_alck13,"Operação com visita controlada a partir de jan/2014.")],
    "2014-08-30", None,
    "Primeiro trecho do monotrilho, aberto em ago/2014.",
    [f_l15_wiki], "2009"),
  T("15-oratorio-sao-mateus","Oratório – São Mateus","operando",9.4,
    ["oratorio","sao-lucas","camilo-haddad","vila-tolstoi","vila-uniao","jardim-planalto","sapopemba","fazenda-da-juta","sao-mateus"],
    [P("2009-06-03","2011","Metrô (diretoria de engenharia e construção)",f_l15_camara),
     P("2017-06-13","2018-03",f"{GOV} (gestão Geraldo Alckmin; secretário Clodoaldo Pelissioni)",f_stm2017,"Trecho de 9 estações.")],
    "2019-12-16", None,
    "Estações abertas entre abr/2018 e dez/2019, após troca de empreiteira.",
    [f_l15_jp, f_l15_3est, f_l15_doria19], "2009"),
  T("15-sao-mateus-jd-colonial","São Mateus – Jardim Colonial","operando",2.3,
    ["sao-mateus","jardim-colonial"],
    [P("2009-06-03","2012","Metrô (diretoria de engenharia e construção)",f_l15_camara,"Trecho São Mateus–Cidade Tiradentes prometido para 2012."),
     P("2019-12-16","2021","Metrô / Governo do Estado (quadro de previsões, gestão Doria)",f_l15_doria19,"Quadro de previsões publicado na matéria: 'Jardim Colonial – Exercício de 2021'.")],
    "2021-12-29", None,
    "Jardim Colonial, atual terminal leste, foi inaugurada em 29/12/2021.",
    [f_l15_jc], "2009"),
  T("15-ipiranga","Ipiranga – Vila Prudente (extensão oeste)","obras",2.2,
    ["ipiranga","vila-prudente"],
    [], None, "2027",
    "Obras em andamento; o Metrô situa a ampliação no período 2026–2027. Não foi localizada promessa datada de entrega com fonte verificável.",
    [f_l15_contrato26, f_metro_rel], "2013"),
  T("15-jacu-pessego","Jardim Colonial – Jacu-Pêssego (extensão leste)","obras",2.3,
    ["jardim-colonial","boa-esperanca","jacu-pessego"],
    [P("2009-06-03","2012","Metrô (diretoria de engenharia e construção)",f_l15_camara,"Parte do trecho São Mateus–Cidade Tiradentes prometido para 2012."),
     P("2019-12-16","2022-12",f"{GOV} (gestão João Doria)",f_l15_doria19,"Obras entre Jardim Colonial e Hospital Cidade Tiradentes concluídas até dez/2022.")],
    None, "2027",
    "Obras iniciadas em jul/2022; o Metrô prevê as estações Boa Esperança e Jacu-Pêssego entre 2026 e 2027.",
    [f_l15_contrato26, f_metro_rel], "2009"),
  T("15-cidade-tiradentes","Jacu-Pêssego – Hospital Cidade Tiradentes","planejada",7.5,
    ["jacu-pessego","jardim-marilu","jardim-pedra-branca","cidade-tiradentes","hospital-cidade-tiradentes"],
    [P("2009-06-03","2012","Metrô (diretoria de engenharia e construção)",f_l15_camara),
     P("2019-12-16","2022-12",f"{GOV} (gestão João Doria)",f_l15_doria19)],
    None, None,
    "Continuidade após Jacu-Pêssego 'permanece em análise' e depende do alargamento da Estrada do Iguatemi pela Prefeitura; sem previsão de entrega.",
    [f_l15_contrato26], "2009"),
]})

# L6
p_l6 = [
  P("2008-03-25","2012","Governo do Estado (José Serra) e Prefeitura de SP (Gilberto Kassab)",f_l6_wiki,"Fonte: Wikipédia (último recurso)."),
  P("2013-11-29","2020",f"{GOV} (gestão Geraldo Alckmin)",f_l6_estadao2013,"Na escolha do consórcio da PPP (nov/2013), as 15 estações estavam previstas para 2020 e o primeiro trecho (Brasilândia–Água Branca) para quatro anos após o início das obras. A Metrópoles (2026) diz que o contrato de 2013 previa 2018; registramos só a fonte contemporânea, para não contar a divergência entre fontes como adiamento."),
  P("2020-10-05","2025-10",f"{GOV} (gestão João Doria)",f_l6_doria,"Retomada com a Acciona após paralisação desde set/2016."),
  P("2022-02-01","2027",f"{GOV} (gestão João Doria)",f_l6_wiki,"Operação parcial em 2026 e total em 2027. Fonte: Wikipédia (último recurso)."),
]
linhas.append({"modo":"metro","id":"6","nome":"Linha 6-Laranja","cor":"#F68B1F","operador":"Linha Uni (Acciona)","trechos":[
  T("6-jp-perdizes","João Paulo I – Perdizes","operando",6.5,
    ["joao-paulo-i","freguesia-do-o","santa-marina","agua-branca","sesc-pompeia","perdizes"],
    p_l6 + [P("2024-06-10","2026",f"{GOV} (gestão Tarcísio de Freitas)",f_promessas2024,"Primeiro trecho (Vila Brasilândia–Sesc-Pompeia) em 2026.")],
    "2026-07-02", None,
    "Seis estações inauguradas em 2/7/2026 (passageiros a partir de 3/7), inicialmente em operação assistida, sem tarifa e com horário reduzido. As obras haviam ficado paralisadas de 2016 a 2020.",
    [f_l6_inaug, f_l6_pref, f_l6_metropoles], "2008"),
  T("6-brasilandia","Brasilândia – João Paulo I","obras",3.0,
    ["brasilandia","maristela","itaberaba","joao-paulo-i"],
    p_l6 + [P("2024-06-10","2026",f"{GOV} (gestão Tarcísio de Freitas)",f_promessas2024,"Primeiro trecho (Vila Brasilândia–Sesc-Pompeia) em 2026."),
            P("2026-03-13","2026-10",f"{GOV} (gestão Tarcísio de Freitas)",f_tarc_mar26,"'Operação comercial… em outubro desse ano, Brasilândia-Perdizes'."),
            P("2026-07-02","2026-12","Tarcísio de Freitas (governador)",f_l6_inaug,"Brasilândia e Itaberaba 'até o final do ano'."),
            P("2026-11-02","2026-12",GOV,f_l6_adiadas,"Matéria sobre o adiamento: entrega no fim de 2026.")],
    None, "2027-01",
    "Brasilândia e Itaberaba-Hospital Vila Penteado não foram abertas em 2026: em dez/2026 a previsão passou a ser janeiro de 2027 (96,3% e 87,7% concluídas, segundo a concessionária). Maristela está prevista para 2027.",
    [f_l6_janeiro, f_l6_adiadas, f_l6_inaug], "2008"),
  T("6-perdizes-sao-joaquim","Perdizes – São Joaquim","obras",5.8,
    ["perdizes","puc-cardoso-de-almeida","faap-pacaembu","higienopolis-mackenzie","14-bis-saracura","bela-vista","sao-joaquim"],
    p_l6 + [P("2026-03-13","2027-10",f"{GOV} (gestão Tarcísio de Freitas)",f_tarc_mar26,"Linha completa até São Joaquim em out/2027.")],
    None, "2027-10",
    "Trecho central em obras; o governo prevê a linha completa (15 estações) em outubro de 2027.",
    [f_l6_adiadas, f_tarc_mar26], "2008"),
]})

# L17
p_l17 = [
  P("2010","2014",GOV,f_l17_2017,"Obra incluída na matriz de mobilidade da Copa do Mundo de 2014; data da promessa aproximada. A mesma fonte cita previsão original de entrega total em 2012."),
  P("2015","2018",GOV,f_l17_2017,"Oito estações até 2018."),
  P("2017-03-30","2019-07",f"{GOV} (gestão Geraldo Alckmin; secretário Clodoaldo Pelissioni)",f_l17_2017),
  P("2017-06-13","2019-12",f"{GOV} (gestão Geraldo Alckmin; secretário Clodoaldo Pelissioni)",f_stm2017,"Fim de 2019, com extensão menor."),
  P("2019-01-15","2020-12",f"{GOV} (gestão João Doria; vice Rodrigo Garcia)",f_l17_garcia),
  P("2024-06-10","2026",f"{GOV} (gestão Tarcísio de Freitas)",f_promessas2024,"Operação em 2026."),
  P("2024-07-02","2026-06",GOV,f_l17_gazeta24),
]
p_l17_orig = [
  P("2010","2014",GOV,f_l17_2017,"Projeto original de 17,7 km (Jabaquara–Morumbi) para a Copa de 2014; data da promessa aproximada."),
]
linhas.append({"modo":"metro","id":"17","nome":"Linha 17-Ouro","cor":"#F4C430","operador":"Metrô","trechos":[
  T("17-fase1","Morumbi – Aeroporto de Congonhas","operando",5.9,
    ["morumbi-cptm","chucri-zaidan","vila-cordeiro","campo-belo","vereador-jose-diniz","brooklin-paulista","aeroporto-de-congonhas"],
    p_l17, "2026-03-31", None,
    "Monotrilho aberto em 31/3/2026 em operação assistida; desde 30/9/2026 funciona das 6h às 22h, ainda sem cobrança de tarifa. O traçado atual tem 6,7 km, contra 17,7 km do projeto original.",
    [f_l17_entrega, f_l17_horario, f_l17_wl], "2010"),
  T("17-washington-luis","Ramal Washington Luís","operando",0.8,
    ["brooklin-paulista","washington-luis"],
    p_l17, "2026-06-30", None,
    "Estação Washington Luís inaugurada em 30/6/2026, formando o traçado em 'Y' da fase 1. Posição exata da bifurcação estimada.",
    [f_l17_wl], "2010"),
  T("17-jabaquara","Washington Luís – Jabaquara","planejada",6.4,
    ["washington-luis","vila-paulista","vila-babilonia","cidade-leonor","hospital-saboia","jabaquara"],
    p_l17_orig, None, "2034",
    "Trecho do projeto original congelado; o planejamento do Metrô aponta conclusão em 2034, sem obras iniciadas.",
    [f_l17_ext], "2010"),
  T("17-morumbi","Morumbi – São Paulo-Morumbi (via Paraisópolis)","planejada",4.6,
    ["morumbi-cptm","sao-paulo-morumbi"],
    p_l17_orig, None, None,
    "Trecho original até a Linha 4 foi abandonado; o governo autorizou em mar/2026 o projeto de nova extensão via Paraisópolis (~4,6 km), sem data. Estações intermediárias ainda não definidas.",
    [f_l17_paraisopolis, f_l17_ext], "2010"),
]})

# L16
linhas.append({"modo":"metro","id":"16","nome":"Linha 16-Violeta","cor":"#A35DB5","operador":"PPP (a licitar)","trechos":[
  T("16-fase1","Teodoro Sampaio – Abel Ferreira (fase 1)","planejada",19.0,
    ["teodoro-sampaio","oscar-freire","nove-de-julho","jardim-paulista","parque-ibirapuera","dante-pazzanese","ana-rosa","parque-aclimacao","parque-independencia","sao-carlos","paes-de-barros","vila-bertioga","alvaro-ramos","regente-feijo","analia-franco","abel-ferreira"],
    [P("2025-10-09","2035",GOV,f_l16_infomoney,"Primeira fase; edital previsto para o 1º semestre de 2026.")],
    None, "2035",
    "Em licenciamento: em set/2026 a Cetesb exigiu EIA/Rima. Edital da PPP previsto para 2026 não havia sido publicado, segundo as fontes consultadas. Extensão até Cidade Tiradentes em estudo, sem data.",
    [f_l16_cetesb, f_l16_infomoney], "2025"),
]})

# L19
linhas.append({"modo":"metro","id":"19","nome":"Linha 19-Celeste","cor":"#6EC6E6","operador":"Metrô","trechos":[
  T("19-fase1","Bosque Maia (Guarulhos) – Anhangabaú","planejada",17.6,
    ["bosque-maia","guarulhos-centro","vila-augusta","dutra","itapegica","jardim-julieta","vila-sabrina","cerejeiras","santo-eduardo","vila-maria","catumbi","silva-teles","cerealista","sao-bento","anhangabau"],
    [P("2021-12-21","2029",f"{GOV} (gestão João Doria)",f_l19_2021,"Previsão divulgada no anúncio do projeto básico."),
     P("2026-10-16","2032",f"{GOV} (gestão Tarcísio de Freitas)",f_l19_out26,"Obras a partir de 2027 e entrega em 2032.")],
    None, "2032",
    "Licitação das obras civis (3 lotes) concluída, mas os contratos não haviam sido assinados em out/2026, após disputas judiciais entre consórcios. O governador disse que as obras começam em 2027 e que a entrega é prevista para 2032. A Cetesb autorizou em mar/2026 as obras da Estação Dutra.",
    [f_l19_out26, f_l19_viatrolebus, f_l19_just, f_l19_cetesb], "2019"),
]})

# L20
linhas.append({"modo":"metro","id":"20","nome":"Linha 20-Rosa","cor":"#F49AC1","operador":"Metrô","trechos":[
  T("20-principal","Santa Marina – Santo André","planejada",33.0,
    ["santa-marina","lapa","vila-romana","cerro-cora","girassol","cardeal-arcoverde","fradique-coutinho","tabapua","jk","vila-nova-conceicao","moema","rubem-berta","indianopolis","saude","abraao-de-morais","cursino","jardim-climax","liviero","taboao-pauliceia","rudge-ramos","afonsina","principe-de-gales","portugal","celso-daniel-santo-andre"],
    [P("2024-01-22","2035","Metrô (departamento de planejamento de engenharia)",f_l20_dgabc,"'Se tudo ocorrer bem, a linha estará funcionando em 2035.'"),
     P("2026-11-05","2033","Metrô (diretoria) em reunião no Consórcio Grande ABC",f_l20_nov26,"Só a 1ª fase, de oito estações (Santo André–Moema), até 2033; obras a partir de 2028. Escopo diferente da promessa de 2035 (linha inteira), por isso não é usada como previsão da linha inteira.")],
    None, None,
    "Em projeto básico, prorrogado até jun/2027. O Metrô prevê início das obras em 2028 por Santo André e a 1ª fase (oito estações) até 2033; não há data atualizada para a linha inteira.",
    [f_l20_nov26, f_l20_wiki], "2019"),
]})


# ================= schema v2: custos, paralisações, problemas =================
def C(data, tipo, valor_bi, escopo, fonte, nota=None):
    d = {"data": data, "tipo": tipo, "valor_bi": valor_bi, "escopo": escopo, "fonte": fonte}
    if nota: d["nota"] = nota
    return d
def PAR(inicio, fim, motivo, fonte, nota=None):
    d = {"inicio": inicio, "fim": fim, "motivo": motivo, "fonte": fonte}
    if nota: d["nota"] = nota
    return d
def PB(data, tipo, descricao, fonte):
    return {"data": data, "tipo": tipo, "descricao": descricao, "fonte": fonte}

# --- fontes v2 ---
f6_caduc = F("Declarada oficialmente a caducidade da PPP da linha 6 Laranja do Metrô", DT,
    "https://diariodotransporte.com.br/2018/12/13/declarada-oficialmente-a-caducidade-da-ppp-da-linha-6-laranja-do-metro/")
f6_acciona = F("Acciona finalmente assina contrato para assumir linha 6-Laranja do Metrô de São Paulo", DT,
    "https://diariodotransporte.com.br/2020/07/05/acciona-finalmente-assina-contrato-para-assumir-linha-6-laranja-do-metro-de-sao-paulo/")
f6_19bi = F("Tarcísio entrega Linha 6-Laranja de metrô nesta quinta-feira (02), marcando início da operação assistida em seis estações (investimento total de R$ 19 bilhões)", DT,
    "https://diariodotransporte.com.br/2026/06/30/tarcisio-entrega-linha-6-laranja-de-metro-nesta-quinta-feira-02-marcando-inicio-da-operacao-assistida-em-seis-estacoes/")
f6_aporte = F("Governo injeta R$ 3,7 bilhões extras para acelerar entrega da Linha 6-Laranja", "Gazeta de S.Paulo",
    "https://www.gazetasp.com.br/politica/governo-injeta-r-37-bilhoes-extras-para-acelerar-linha-6-laranja/")
f6_cratera = F("Obra do metrô desmorona em São Paulo e interdita Marginal Tietê", "CNN Brasil",
    "https://www.cnnbrasil.com.br/nacional/obra-do-metro-desmorona-em-sao-paulo-e-interdita-marginal-tiete/")

f17_resc19 = F("Governo de SP rescinde contrato de construção do monotrilho da Linha 17-Ouro", DT,
    "https://diariodotransporte.com.br/2019/03/22/governo-de-sp-rescinde-contrato-de-construcao-do-monotrilho-da-linha-17-ouro/")
f17_multa88 = F("Por decisão da Justiça, Metrô retira multa de R$ 88 milhões de consórcio acusado de atrasar monotrilho da linha 17", DT,
    "https://diariodotransporte.com.br/2020/05/07/por-decisao-da-justica-metro-retira-multa-de-r-88-milhoes-de-consorcio-acusado-de-atrasar-monotrilho-da-linha-17/")
f17_constran = F("Contrato das obras de conclusão do monotrilho da linha 17-Ouro é anulado e licitação tem de ser retomada", DT,
    "https://diariodotransporte.com.br/2020/08/29/contrato-das-obras-de-conclusao-do-monotrilho-da-linha-17-ouro-e-anulado-e-licitacao-tem-de-ser-retomada/")
f17_tsea = F("Metrô de SP rescinde contrato de 2021 com o consórcio TSEA–Ferreira Guedes–Adtranz por descumprimento na implantação de sistema de alimentação elétrica da Linha 17-Ouro", DT,
    "https://diariodotransporte.com.br/2022/08/25/metro-de-sp-rescinde-contrato-de-2021-com-o-consorcio-tsea-ferreira-guedes-adtranz-por-descumprimento-na-implantacao-de-sistema-de-alimentacao-eletrica-da-linha-17-ouro/amp/")
f17_gazeta23 = F("SP gastou R$ 270 milhões para concluir apenas 5% das obras da Linha 17-Ouro", "Gazeta de S.Paulo",
    "https://www.gazetasp.com.br/estado/sp-gastou-r-270-milhoes-para-concluir-5-das-obras-da-linha-17-ouro/")
f17_cnn23 = F("Metrô de SP rescinde contrato e multa consórcio responsável por construção de monotrilho", "CNN Brasil",
    "https://www.cnnbrasil.com.br/nacional/metro-de-sp-rescinde-contrato-e-multa-consorcio-responsavel-por-construcao-de-monotrilho/")
f17_retomada23 = F("Obras do monotrilho da linha 17-Ouro serão retomadas, afirma Governo de São Paulo", DT,
    "https://diariodotransporte.com.br/2023/09/01/obras-do-monotrilho-da-linha-17-ouro-serao-retomadas-afirma-governo-de-sao-paulo/")
f17_agis = F("Metrô de SP publica contrato de R$ 600 milhões para conclusão das obras remanescentes do monotrilho da Linha 17-Ouro", DT,
    "https://diariodotransporte.com.br/2023/09/14/metro-de-sp-publica-contrato-de-r-600-milhoes-para-conclusao-das-obras-remanescentes-do-monotrilho-da-linha-17-ouro/")
f17_inaug = F("Governador Tarcísio de Freitas inaugura Linha 17-Ouro de monotrilho e afirma que estudo da Linha 20-Rosa ficará pronto ao final de 2026", DT,
    "https://diariodotransporte.com.br/2026/03/31/governador-tarcisio-de-freitas-inaugura-linha-17-ouro-de-monotrilho-e-afirma-que-estudo-da-linha-20-rosa-ficara-pronto-ao-final-de-2026/")
f17_forbes = F("Monotrilho de Congonhas: os números por trás da linha de R$ 5,97 bilhões em São Paulo", "Forbes Brasil",
    "https://forbes.com.br/forbes-money/2026/04/monotrilho-de-congonhas-os-numeros-por-tras-da-linha-de-r-597-bilhoes-em-sao-paulo/")

f15_pneu = F("EXCLUSIVO: Paralisação de três meses do monotrilho da linha 15-Prata custou R$ 28,6 milhões só em PAESE", DT,
    "https://diariodotransporte.com.br/2020/08/19/exclusivo-paralisacao-de-tres-meses-do-monotrilho-da-linha-15-prata-custou-r-286-milhoes-so-em-paese/")
f15_tac = F("Acordo encerra disputa por falhas em monotrilho em São Paulo", "Agência Brasil",
    "https://agenciabrasil.ebc.com.br/geral/noticia/2025-10/acordo-encerra-disputa-por-falhas-em-monotrilho-em-sao-paulo")
f15_resc18 = F("Metrô rescinde contratos de obras de quatro estações da Linha 15-Prata (monotrilho)", DT,
    "https://diariodotransporte.com.br/2018/11/01/quatro-estacoes-da-linha-15-prata-monotrilho/")
f15_ster = F("Obras da linha 15-Prata de monotrilho são retomadas hoje ao custo R$ 47,5 milhões para finalizar quatro estações", DT,
    "https://diariodotransporte.com.br/2019/04/22/obras-da-linha-15-prata-de-monotrilho-sao-retomadas-hoje-e-ao-custo-r-475-milhoes-para-finalizar-quatro-estacoes/")
f15_adit32 = F("Metrô de São Paulo prorroga contrato do monotrilho da Linha 15-Prata até 2032 e amplia valor de acordo firmado há 16 anos", DT,
    "https://diariodotransporte.com.br/2026/11/03/metro-de-sao-paulo-prorroga-contrato-do-monotrilho-da-linha-15-prata-ate-2032-e-amplia-valor-de-acordo-firmado-ha-16-anos/amp/")

f4_resc15 = F("Após atrasos, Alckmin rompe contratos e obras da Linha 4 do Metrô são paralisadas", "Tribuna do Paraná (Estadão Conteúdo)",
    "https://www.tribunapr.com.br/noticias/brasil/apos-atrasos-alckmin-rompe-contratos-e-obras-da-linha-4-do-metro-sao-paralisadas/")
f4_exame16 = F("Obra da Linha 4 do Metrô de SP deve custar mais R$ 850 milhões", "Exame",
    "https://exame.com/brasil/obra-da-linha-4-do-metro-de-sp-deve-custar-mais-r-850-milhoes/")
f4_rj16 = F("São Paulo metro Line 4 Phase 2 contract awarded", "International Railway Journal",
    "https://www.railjournal.com/regions/central-south-america/so-paulo-metro-line-4-phase-2-contract-awarded/")
f4_tjsp24 = F("Justiça condena seis pessoas e sete empresas por acidente em obra da Linha 4 do Metrô", "Tribunal de Justiça de SP",
    "https://www.tjsp.jus.br/Noticias/Noticia?codigoNoticia=97302")

f5_tce16 = F("Metrô terá 60 dias para explicar valores e serviços na Linha 5-Lilás", "TCE-SP",
    "https://tce.sp.gov.br/6524-metro-tera-60-dias-para-explicar-valores-e-servicos-linha-5-lilas")
f5_1bi = F("Linha 5 fica R$ 1 bilhão mais cara e Metrô de SP culpa o subsolo", "Tribuna do Paraná (Estadão Conteúdo)",
    "https://www.tribunapr.com.br/noticias/brasil/linha-5-fica-r-1-bilhao-mais-cara-e-metro-de-sp-culpa-o-subsolo/")
f5_istoe16 = F("Metrô assina acordo para concluir obras da Linha 5-Lilás", "IstoÉ (Estadão Conteúdo)",
    "https://istoe.com.br/metro-assina-acordo-para-concluir-obras-da-linha-5-lilas/")
f5_exame10 = F("Metrô-SP publica homologação de obra sob suspeita", "Exame",
    "https://exame.com/brasil/metro-sp-publica-homologacao-de-obra-sob-suspeita/")
f5_exame11 = F("Justiça manda afastar presidente do Metrô de São Paulo", "Exame",
    "https://exame.com/economia/justica-manda-afastar-presidente-do-metro-de-sao-paulo/")
f5_tjsp23 = F("Mantida condenação de ex-diretor do Metrô e terceiro por fraude em licitação para obras de expansão da Linha Lilás", "Tribunal de Justiça de SP",
    "https://www.tjsp.jus.br/Noticias/Noticia?codigoNoticia=91561")

f2_paralisada = F("Expansão da Linha 2-Verde segue paralisada por mais um ano", DT,
    "https://diariodotransporte.com.br/2017/01/17/expansao-da-linha-2-verde-segue-paralisada-por-mais-um-ano/")
f2_adia16 = F("Alckmin adia por um ano o início da expansão da linha 2 Verde do metrô até Guarulhos", DT,
    "https://diariodotransporte.com.br/2016/01/08/alckmin-adia-por-um-ano-o-inicio-da-expansao-da-linha-2-verde-do-metro-ate-guarulhos/")
f2_bndes = F("BNDES aprova R$ 2,4 bi para 1ª fase da expansão da Linha 2-Verde do Metrô SP", "Times Brasil (CNBC)",
    "https://timesbrasil.com.br/brasil/bndes-aprova-r-24-bi-para-1a-fase-da-expansao-da-linha-2-verde-do-metro-sp/")
f2_sist = F("Metrô de São Paulo assina contrato de R$ 1,98 bilhão para sistemas elétricos da expansão da Linha 2-Verde", DT,
    "https://diariodotransporte.com.br/2024/07/24/metro-de-sao-paulo-assina-contrato-de-r-198-bilhao-para-sistemas-eletricos-da-expansao-da-linha-2-verde/amp/")
f2_lote3 = F("Linha 2-Verde do Metrô de SP: aditivo eleva contrato em R$ 62,7 milhões para obras entre Vila Prudente e Dutra", DT,
    "https://diariodotransporte.com.br/2025/09/19/linha-2-verde-do-metro-de-sp-aditivo-eleva-contrato-em-r-627-milhoes-para-obras-entre-vila-prudente-e-dutra/amp/")
f2_lote2 = F("Metrô de São Paulo acrescenta R$ 55,97 milhões a contrato da Linha 2-Verde e prorroga execução até 2032", DT,
    "https://diariodotransporte.com.br/2026/10/07/metro-de-sao-paulo-acrescenta-r-5597-milhoes-a-contrato-da-linha-2-verde-e-prorroga-execucao-ate-2032/")

f19_jp = F("Metrô de São Paulo inicia obras da linha Celeste até Guarulhos", "Jovem Pan", "https://jovempan.com.br/brasil/metro-de-sao-paulo-inicia-obras-da-linha-celeste-ate-guarulhos/")
f19_dutra = F("Cetesb autoriza obras da Estação Dutra da Linha 19-Celeste com investimento de R$ 671 mi", "Gazeta de S.Paulo",
    "https://www.gazetasp.com.br/mobilidade/cetesb-autoriza-obras-da-estacao-dutra-da-linha-19-celeste-com/")

V2 = {
 # ---------- Linha 6 (itens da linha inteira no trecho já aberto) ----------
 "6-jp-perdizes": {
  "custos": [
   C("2013-11","orcamento_inicial",9.6,"linha inteira (PPP; R$ 8,9 bi divididos entre governo e consórcio)",f_l6_estadao2013),
   C("2025-12","aditivo",3.69,"aporte extra do Estado à concessionária Linha Uni, reconhecido pela Artesp (valores de mar/2025)",f6_aporte,"Valor cerca de 15 vezes maior que os R$ 230 milhões previstos originalmente para esse reforço. O Estado repassou R$ 5,6 bi à concessionária entre 2020 e set/2024."),
   C("2026-06","estimativa_atualizada",19.0,"linha inteira (15,3 km, 15 estações), investimento total informado",f6_19bi),
  ],
  "paralisacoes": [
   PAR("2016-09","2020-10","Consórcio Move São Paulo (Odebrecht, Queiroz Galvão, UTC) parou as obras com cerca de 15% executados, alegando falta de financiamento de longo prazo do BNDES após a Lava Jato.",f6_caduc,
       "Retomada pela Acciona em 6/10/2020 (Diário do Transporte, 05/10/2020)."),
  ],
  "problemas": [
   PB("2018-12","contrato_rescindido","Governo Márcio França declarou a caducidade da PPP (decreto 63.915/2018) e multou o consórcio Move São Paulo em R$ 259,2 milhões; até então haviam sido gastos R$ 1,7 bilhão.",f6_caduc),
   PB("2020-07","troca_empreiteira","A espanhola Acciona assumiu a concessão da Linha 6 a partir de 7/7/2020, sem nova data de entrega definida na assinatura.",f6_acciona),
   PB("2022-02-01","acidente","Desmoronamento em obra da Linha 6 abriu cratera na Marginal Tietê e inundou o túnel; sem vítimas graves. O MP-SP abriu inquérito civil.",f6_cratera),
   PB("2025-12","aditivo","Artesp aprovou aporte extra de R$ 3,69 bilhões para acelerar a obra; sem aceleração, a conclusão iria a out/2028, três anos após a data contratual de out/2025.",f6_aporte),
  ],
 },
 "6-brasilandia": {
  "problemas": [
   PB("2026-12","outro","Brasilândia e Itaberaba, prometidas para out/2026 e depois para o fim de 2026, tiveram a abertura remarcada para janeiro de 2027.",f_l6_janeiro),
  ],
 },
 # ---------- Linha 17 ----------
 "17-fase1": {
  "custos": [
   C("2010-06","orcamento_inicial",2.64,"projeto original (17,7 km), sem reajustes, aditivos e novas contratações",f17_resc19),
   C("2018-06","estimativa_atualizada",3.74,"trecho 1 (Morumbi–Congonhas, 6,7 km)",f17_constran),
   C("2026-03","estimativa_atualizada",5.97,"ramal de 6,7 km inaugurado (inclui R$ 989 mi em trens), segundo o governo",f17_forbes,"A mesma época, o Diário do Transporte cita 'novo custo do sistema' de R$ 6,2 bi, sem explicar a diferença."),
  ],
  "paralisacoes": [
   PAR("2023","2023-09","Obras paradas pelo Consórcio Monotrilho Ouro; o Metrô rescindiu o contrato em mai/2023 por 'atraso injustificado' e contratou a Agis para retomar em set/2023.",f17_cnn23,
       "Data exata de início da paralisação não informada nas fontes; retomada anunciada em 01/09/2023 (Diário do Transporte)."),
  ],
  "problemas": [
   PB("2016","contrato_rescindido","Metrô rescindiu contratos de dois lotes de estações por descumprimento de cronograma.",f17_retomada23),
   PB("2019-03","contrato_rescindido","Gestão Doria rescindiu o contrato do Consórcio Monotrilho Integração (Andrade Gutierrez, CR Almeida, Scomi, MPE) por lentidão; a fábrica de trens da Scomi faliu.",f17_resc19),
   PB("2020-05","outro","Por decisão judicial, o Metrô retirou multa de R$ 88 milhões e a suspensão de licitar aplicadas ao Consórcio Monotrilho Integração.",f17_multa88),
   PB("2020-08","contrato_rescindido","Contrato com a Constran para concluir as obras foi anulado após o TJ-SP invalidar a habilitação da empresa; a licitação voltou ao início.",f17_constran),
   PB("2022-08","contrato_rescindido","Metrô rescindiu o contrato do sistema de alimentação elétrica com o consórcio TSEA–Ferreira Guedes–Adtranz, que não retomou os trabalhos; antes, a Isolux Corsán também não cumprira esse escopo.",f17_tsea),
   PB("2023-01","outro","Até jan/2023, 62,6% dos contratos da linha estavam rescindidos ou anulados, segundo levantamento do SP2/TV Globo citado pela Gazeta de S.Paulo.",f17_gazeta23),
   PB("2023-05","contrato_rescindido","Metrô rescindiu o contrato do Consórcio Monotrilho Ouro, com 80% das obras civis prontas, e aplicou multa de R$ 118 milhões.",f17_cnn23),
   PB("2023-08","troca_empreiteira","Agis Construção, licitante remanescente de 2019, foi contratada para as obras civis restantes de sete estações, via e pátio (extrato de R$ 595,9 mi; R$ 847 mi corrigidos).",f17_agis),
  ],
 },
 # ---------- Linha 15 (itens da linha no trecho de maior extensão) ----------
 "15-oratorio-sao-mateus": {
  "custos": [
   C("2010-09","contrato",2.46,"contrato do Consórcio Expresso Monotrilho Leste (projetos, material rodante, sistemas e infraestrutura do monotrilho), proposta vencedora",f15_adit32),
  ],
  "paralisacoes": [
   PAR("2020-02","2020-06","Monotrilho inteiro parado 94 dias após estouro de pneu do trem M20 (quebra de peça interna, o 'runflat'); só ônibus PAESE, ao custo de R$ 28,7 milhões (R$ 28.675.099,89; a manchete da fonte arredonda para R$ 28,6 milhões).",f15_pneu,
       "Vila Prudente–Oratório voltou em 1/6/2020 e o restante em 18/6/2020."),
  ],
  "problemas": [
   PB("2018-11","contrato_rescindido","Metrô rescindiu contratos da Azevedo & Travassos para concluir Jardim Planalto, Sapopemba, Fazenda da Juta e São Mateus, após redução de efetivo; multas de mais de R$ 7,7 milhões.",f15_resc18),
   PB("2019-04","troca_empreiteira","STER Engenharia retomou as quatro estações por R$ 47,5 milhões.",f15_ster),
   PB("2020-02-27","acidente","Estouro de pneu de trem do monotrilho levou à paralisação da linha por cerca de três meses.",f15_pneu),
   PB("2023-01-11","acidente","Peças do monotrilho caíram em uma avenida sob a via elevada.",f15_tac),
   PB("2025-09","investigacao","Consórcio CEML (Alstom e Queiroz Galvão/Álya) firmou TAC de R$ 41,2 milhões com o MP-SP pelas falhas de 2020 e 2023, além de acordo anterior de R$ 27,3 milhões com o Metrô.",f15_tac),
  ],
 },
 "15-jacu-pessego": {
  "problemas": [
   PB("2026-11","aditivo","20º aditivo prorrogou até jun/2032 a execução do contrato do monotrilho assinado em 2010 com o Consórcio Expresso Monotrilho Leste.",f15_adit32),
  ],
 },
 # ---------- Linha 4 ----------
 "4-principal": {
  "custos": [
   C("2012","contrato",0.559,"contrato da fase 2 com o consórcio Isolux Corsán (4 estações em 2 lotes), se todas as obras fossem entregues",f_l4_gp2015,"Ano de assinatura (2012) conforme matéria da Tribuna do Paraná/Estadão de 30/07/2015 sobre o lote 1."),
   C("2016-06","contrato",0.8587,"novo contrato para concluir a fase 2 (TC-Linha 4 Amarela: Comsa e Tiisa)",f4_rj16),
  ],
  "paralisacoes": [
   PAR("2015-07","2016","Metrô rescindiu o contrato do consórcio Isolux Corsán e as obras de quatro estações ficaram paradas até nova licitação.",f4_resc15,
       "Novo contrato anunciado em 7/6/2016 (International Railway Journal); data exata da retomada não verificada."),
  ],
  "problemas": [
   PB("2007-01","acidente","Desabamento no canteiro da Estação Pinheiros abriu cratera e matou sete pessoas; em 2024 a Justiça condenou seis pessoas e sete empresas por improbidade (cabe recurso).",f4_tjsp24),
   PB("2015-07","contrato_rescindido","Gestão Alckmin rescindiu o contrato do consórcio Isolux Corsán–Corviam alegando descumprimento de prazos e abandono das obras, segundo o Metrô (a Corsán disse ter pedido a rescisão); R$ 201 milhões já haviam sido pagos.",f_l4_gp2015),
   PB("2016-06","troca_empreiteira","Consórcio TC-Linha 4 Amarela (Comsa e Tiisa) venceu a licitação para concluir as quatro estações por R$ 858,7 milhões.",f4_rj16),
  ],
 },
 "4-taboao": {
  "custos": [
   C("2026-04","estimativa_atualizada",4.0,"extensão Vila Sônia–Taboão da Serra (75% aporte estadual, ~R$ 1 bi da Motiva)",f_l4_cnn),
  ],
 },
 # ---------- Linha 5 ----------
 "5-extensao": {
  "custos": [
   C("2009-09","orcamento_inicial",3.4,"obras civis do trecho de 11,5 km (8 lotes)",f5_tce16),
   C("2010-09","contrato",4.3,"obras civis do trecho de 11,5 km (proposta de contrato final, 8 lotes)",f5_tce16),
   C("2015-11","estimativa_atualizada",5.1,"obras civis da extensão Adolfo Pinheiro–Chácara Klabin (11,5 km)",f5_1bi,"Inclui 60 aditivos contratuais."),
   C("2015-11","estimativa_atualizada",9.0,"investimento total da extensão (obras civis + sinalização + trens)",f5_1bi),
  ],
  "problemas": [
   PB("2010-11","investigacao","Reportagem da Folha levantou suspeita de fraude porque o resultado da licitação da extensão foi conhecido com antecedência; contratos assinados em 20/10/2010.",f5_exame10),
   PB("2011-11","investigacao","Liminar afastou o presidente do Metrô e suspendeu contratos e pagamentos da obra; o MP estimou prejuízo de R$ 327 milhões, valor contestado pelo governo.",f5_exame11),
   PB("2016-06","investigacao","TCE-SP deu 60 dias ao Metrô para explicar diferenças de preços e quantidades entre orçamentos, contratos e aditivos dos 8 lotes.",f5_tce16),
   PB("2016-10","aditivo","Contrato de obras civis subiu de R$ 400,3 milhões para R$ 499,8 milhões, no teto de 25% de acréscimo da Lei de Licitações.",f5_istoe16),
   PB("2023-05","investigacao","TJ-SP manteve condenação de ex-diretor do Metrô (e de um sócio de consultoria) por improbidade no direcionamento da licitação de 2010 (multa de R$ 2,5 milhões e ressarcimento de 17% do contrato).",f5_tjsp23),
  ],
 },
 # ---------- Linha 2 ----------
 "2-penha": {
  "custos": [
   C("2019-04","estimativa_atualizada",6.37,"trecho Vila Prudente–Penha (estimativa da STM, não final)",f_l2_stm2019),
   C("2024-07","contrato",1.98,"sistemas de alimentação elétrica e telecomunicações da expansão Vila Prudente–Penha (Ágis Construção)",f2_sist),
   C("2025-02","estimativa_atualizada",7.8,"obras civis da expansão (fonte não deixa claro se só a fase 1 Vila Prudente–Penha)",f2_bndes),
  ],
  "problemas": [
   PB("2015","outro","Início das obras congelado de 2015 até a ordem de serviço de 17/01/2020; a União retirou o trecho Vila Prudente–Vila Formosa do PAC, alegando que o Estado não cumpriu as etapas para contratar. (Não conta como obra parada: a obra ainda não tinha começado.)",f2_paralisada),
   PB("2016-01","outro","Gestão Alckmin adiou por um ano o início da expansão até Guarulhos, que tinha contratos com oito consórcios, citando falta de repasses federais.",f2_adia16),
   PB("2025-09","aditivo","8º aditivo elevou o contrato do lote 3 (Orfanato–Santa Clara) de R$ 625,1 milhões para R$ 687,9 milhões; o consórcio inclui a Mendes Júnior, em recuperação judicial.",f2_lote3),
   PB("2026-10","aditivo","10º aditivo do lote 2 (Penha) acrescentou R$ 56 milhões (data-base 2014) e prorrogou a execução até mar/2032.",f2_lote2),
  ],
 },
 "2-guarulhos": {
  "custos": [
   C("2019-04","estimativa_atualizada",5.04,"trecho Penha–Dutra (estimativa da STM, não final)",f_l2_stm2019),
  ],
 },
 # ---------- Linhas 16 e 19 ----------
 "16-fase1": {
  "custos": [
   C("2025-10","orcamento_inicial",125.1,"PPP da fase 1 por 31 anos: aporte público de R$ 27,1 bi + R$ 97,9 bi em contraprestações (não é só custo de obra)",f_l16_infomoney),
  ],
 },
 "19-fase1": {
  "custos": [
   C("2024-12","orcamento_inicial",19.5,"linha inteira (Bosque Maia–Anhangabaú), orçamento estimado",f19_jp),
  ],
  "problemas": [
   PB("2026-10","outro","Um ano após os pregões, os contratos das obras não estavam assinados, depois de disputas judiciais sobre os lotes 1, 2 e 3.",f_l19_out26),
  ],
 },
}

# ---- v3: trens (ver scripts/trens_data.py) ----
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "trens_data.py"), encoding="utf-8").read())

_trechos = {t["id"]: t for l in linhas for t in l["trechos"]}
for tid, extra in V2.items():
    assert tid in _trechos, tid
    _trechos[tid].update(extra)

# Estimativas condicionadas ("se não houver atrasos...") não são promessas firmes:
# ficam no histórico, marcadas, mas não contam para prazo vencido, atraso nem adiamentos.
for _l in linhas:
    for _t in _l["trechos"]:
        for _p in _t.get("promessas", []):
            if str(_p.get("nota") or "").startswith("Estimativa condicionada"):
                _p["condicionada"] = True

data = {"atualizado_em": "2026-12-13", "linhas": linhas, "estacoes": list(E.values())}
for s in data["estacoes"]:
    if s["inauguracao"] is None:
        s["inauguracao"] = None
with open(OUT, "w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
print("ok", OUT)
