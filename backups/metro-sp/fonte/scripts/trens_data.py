# ================= v3: TRENS (CPTM, concessões e Trem Intercidades) — pesquisa de 13/12/2026 =================
# Incluído por build_metro.py (exec). Usa F, P, T, C, PAR, PB, est, E, GOV, DT, linhas.

def add_linha_est(sid, lid, status=None, inaug=None):
    """Adiciona a linha `lid` a uma estação já existente (integração)."""
    s = E[sid]
    if lid not in s["linhas"]:
        s["linhas"].append(lid)
    if status:
        s["status"] = status
    if inaug and not s.get("inauguracao"):
        s["inauguracao"] = inaug

# ---------- fontes ----------
WP = "Wikipedia"
ft_wl7 = F("Line 7 (CPTM)", WP, "https://en.wikipedia.org/wiki/Line_7_(CPTM)")
ft_wl8 = F("Line 8 (CPTM)", WP, "https://en.wikipedia.org/wiki/Line_8_(CPTM)")
ft_wl9 = F("Line 9 (CPTM)", WP, "https://en.wikipedia.org/wiki/Line_9_(CPTM)")
ft_wl10 = F("Line 10 (CPTM)", WP, "https://en.wikipedia.org/wiki/Line_10_(CPTM)")
ft_wl11 = F("Line 11 (CPTM)", WP, "https://en.wikipedia.org/wiki/Line_11_(CPTM)")
ft_wl12 = F("Line 12 (CPTM)", WP, "https://en.wikipedia.org/wiki/Line_12_(CPTM)")

ft_l7_tic = F("Linha 7-Rubi deixa CPTM e passa a ser operada pela TIC Trens nesta quarta", "Exame",
    "https://exame.com/brasil/linha-7-rubi-deixa-cptm-e-passa-a-ser-operada-pela-tic-trens-nesta-quarta")
ft_l7_falha = F("Falha em trem afetou Linha 7-Rubi no início da operação nesta sexta-feira (2)", DT,
    "https://diariodotransporte.com.br/2026/10/02/falha-em-trem-afetou-linha-7-rubi-no-inicio-da-operacao-nesta-sexta-feira-2/")
ft_710 = F("Serviço 710 chega ao fim até 28 de agosto, aponta concessionária", "Diário do Grande ABC",
    "https://www.dgabc.com.br/Noticia/4243322/servico-710-chega-ao-fim-ate-28-de-agosto-aponta-concessionaria")

ft_vm_outorga = F("Outorga de R$ 980 milhões pela concessão das linhas 8 e 9 da CPTM é depositada nesta quarta-feira (30)", DT,
    "https://diariodotransporte.com.br/2021/06/30/outorga-de-r-980-milhoes-pela-concessao-das-linhas-8-e-9-da-cptm-e-depositada-nesta-quarta-feira-30/")
ft_vm_assume = F("ViaMobilidade assume Linhas 8-Diamante e 9-Esmeralda e anuncia compra de 36 novos trens da Alstom", DT,
    "https://diariodotransporte.com.br/2022/01/27/viamobilidade-assume-linhas-8-diamante-e-9-esmeralda-e-anuncia-compra-de-36-novos-trens-da-alstom/")
ft_vm_mp23 = F("MP decide pedir extinção de contrato da ViaMobilidade pelas linhas 8 e 9 de trens", DT,
    "https://diariodotransporte.com.br/2023/03/30/mp-decide-pedir-extincao-de-contrato-da-viamobilidade-pelas-linhas-8-e-9-de-trens/")
ft_vm_mp26 = F("MP-SP abre novo inquérito para apurar falhas da ViaMobilidade nas linhas 8 e 9", "IstoÉ",
    "https://istoe.com.br/mp-sp-abre-novo-inquerito-para-apurar-falhas-da-viamobilidade-nas-linhas-8-e-9")
ft_vm_desc = F("Descarrilamento pode render multa de até R$ 4 milhões à ViaMobilidade", "Metrópoles",
    "https://metropoles.com/sao-paulo/multa-4-milhoes-viamobilidade")
ft_vm_arq = F("Artesp arquiva processo contra ViaMobilidade sobre manutenção e segurança nas linhas 8 e 9", DT,
    "https://diariodotransporte.com.br/2026/10/16/artesp-arquiva-processo-contra-viamobilidade-sobre-manutencao-e-seguranca-nas-linhas-8-e-9/")
ft_vm_nov = F("Após falha na Linha 8-Diamante nesta quinta-feira (12), Tarcísio cobra ViaMobilidade e admite possibilidade de extinção do contrato", DT,
    "https://diariodotransporte.com.br/2026/11/12/apos-falha-na-linhas-8-diamante-nesta-quinta-feira-12-tarcisio-cobra-viamobilidade-e-admite-possibilidade-de-extincao-do-contrato/")
ft_vm_multa = F("Artesp aplica multa de R$ 200 mil à ViaMobilidade em meio à cobrança por melhorias nos trens de SP", "NC News",
    "https://ncnews.com.br/2026/12/10/artesp-aplica-multa-de-r-200-mil-a-viamobilidade-em-meio-a-cobranca-por-melhorias-nos-trens-de-sp/")
ft_ambuita = F("Nova estação de trem começa a operar e deve atender 65 mil passageiros por mês", "Gazeta de S.Paulo",
    "https://www.gazetasp.com.br/cotidiano/nova-estacao-trem-comeca-operar-deve-atender-65-mil-passageiros-mes/")

ft_l9_varg25 = F("Estação Varginha da Linha 9-Esmeralda é inaugurada nesta segunda (27) após mais de dez anos de atraso", DT,
    "https://diariodotransporte.com.br/2025/01/26/estacao-varginha-da-linha-9-esmeralda-e-inaugurada-nesta-segunda-27-apos-mais-de-dez-anos-de-atraso/")
ft_l9_varg25b = F("Estação Varginha de trens metropolitanos é entregue; Tarcísio encomenda estudo de extensão de cinco quilômetros na Linha 9-Esmeralda", DT,
    "https://diariodotransporte.com.br/2025/01/27/estacao-varginha-de-trens-metropolitanos-e-entregue-nesta-segunda-feira-27-governador-tarcisio-de-freitas-encomenda-estudo-de-extensao-de-cinco-quilometros-na-linha-9-esmeralda/")
ft_l9_parel = F("Motiva está concluindo os estudos para levar a linha 9-Esmeralda para Parelheiros, diz Tarcísio", DT,
    "https://diariodotransporte.com.br/2026/04/13/motiva-esta-concluindo-os-estudos-para-levar-a-linha-9-esmeralda-para-parelheiros-diz-tarcisio/")
ft_l9_2019 = F("Governo anuncia início das obras da estação Varginha da Linha 9-Esmeralda da CPTM", DT,
    "https://diariodotransporte.com.br/2019/05/11/governo-anuncia-inicio-das-obras-da-estacao-varginha-da-linha-9-esmeralda-da-cptm/")
ft_l9_mendes = F("Governo de SP inaugura Estação Mendes-Vila Natal da Linha 9-Esmeralda da CPTM", "ABC do ABC",
    "https://abcdoabc.com.br/governo-de-sp-inaugura-estacao-mendes-vila-natal-da-linha-9-esmeralda-da-cptm/")
ft_l9_atraso16 = F("Atraso na extensão da linha nove da CPTM", "ABC do ABC",
    "https://abcdoabc.com.br/atraso-na-extensao-da-linha-nove-da-cptm/")
ft_l9_adia24 = F("Nova estação de trem da zona sul de SP tem entrega adiada", "Gazeta de S.Paulo",
    "https://www.gazetasp.com.br/brasil/nova-estacao-de-trem-da-zona-sul-de-sp-tem-entrega-adiada/")

ft_l10_edital = F("Previsão de edital da Linha 10 da CPTM é repassada para 2027", "Diário do Grande ABC",
    "https://www.dgabc.com.br/Noticia/4336663/previsao-de-edital-da-linha-10-da-cptm-e-repassado-para-2027")
ft_cptm_so10 = F("CPTM passa a operar apenas a Linha 10-Turquesa a partir desta terça", "ABC do ABC",
    "https://abcdoabc.com.br/cptm-passa-operar-apenas-linha-10-turquesa")

ft_trivia = F("Concessão da Trivia Trens prevê ampliação das Linhas 11, 12 e 13, novas estações e R$ 14,3 bilhões em investimentos", DT,
    "https://diariodotransporte.com.br/2026/07/21/concessao-da-trivia-trens-preve-ampliacao-das-linhas-11-12-e-13-novas-estacoes-e-r-143-bilhoes-em-investimentos/")
ft_leilao_at = F("Governo de São Paulo privatiza três linhas de trens da CPTM", "Agência Brasil",
    "https://agenciabrasil.ebc.com.br/economia/noticia/2025-03/governo-de-sao-paulo-privatiza-tres-linhas-de-trens-da-cptm/")
ft_trivia_2034 = F("Grupo Comporte obtém enquadramento federal para financiar R$ 14,3 bilhões em investimentos nas linhas 11, 12 e 13 de trens de São Paulo", DT,
    "https://diariodotransporte.com.br/2026/11/03/grupo-comporte-obtem-enquadramento-federal-para-financiar-r-143-bilhoes-em-investimentos-nas-linhas-11-12-e-13-de-trens-de-sao-paulo/")
ft_cesar = F("Audiência confirma construção de estação de trem em Mogi das Cruzes até 2030", "Gazeta de S.Paulo",
    "https://www.gazetasp.com.br/cotidiano/audiencia-confirma-construcao-de-estacao-de-trem-em-mogi-das-cruzes/1139423")
ft_trivia_caos = F("CPTM assume linhas de trens em SP após caos da Trivia Trens", "IstoÉ",
    "https://istoe.com.br/cptm-assume-linhas-trens-sp-apos-caos-trivia-trens")
ft_trivia_tarc = F("Tarcísio ameaça encerrar contrato da Trivia Trens após incêndio em trem", "CNN Brasil",
    "https://www.cnnbrasil.com.br/nacional/sudeste/sp/tarcisio-ameaca-encerrar-contrato-da-trivia-trens-apos-incendio-em-trem/")
ft_trivia_tce = F("TCE cobra explicação do governo de SP e da Trivia sobre fogo em trens", "CNN Brasil",
    "https://www.cnnbrasil.com.br/nacional/sudeste/sp/tce-cobra-explicacao-do-governo-de-sp-e-da-trivia-sobre-fogo-em-trens/")
ft_trivia_volta = F("Trivia reassume linhas 11 e 12 da CPTM 4 meses após incêndio", "SBT News",
    "https://sbtnews.sbt.com.br/noticia/brasil/trivia-reassume-linhas-11-e-12-da-cptm-4-meses-apos-incendio")

ft_l13_2016 = F("Uma das obras mais importantes para mobilidade em São Paulo, Linha 13 da CPTM até aeroporto em Guarulhos só deve ficar pronta em 2019", DT,
    "https://diariodotransporte.com.br/2016/03/05/uma-das-obras-mais-importantes-para-mobilidade-em-sao-paulo-linha-13-da-cptm-ate-aeroporto-em-guarulhos-so-deve-ficar-pronta-em-2019/")
ft_l13_2017 = F("Governo Alckmin estuda conceder operação da Linha 13 da CPTM para iniciativa privada e promete conclusão da obra para março de 2018", DT,
    "https://diariodotransporte.com.br/2017/06/07/governo-alckmin-estuda-conceder-operacao-da-linha-13-da-cptm-para-iniciativa-privada-e-promete-conclusao-da-obra-para-marco-de-2018/")
ft_l13_inaug = F("Com críticas à GRU Airport e promessa de Expresso a R$ 8, Alckmin inaugura linha 13-Jade", DT,
    "https://diariodotransporte.com.br/2018/03/31/alckmin-inaugura-linha-13-jade/")
ft_l13_catraca = F("Com dez anos de atraso, trem para aeroporto deve sair em 2015", "Catraca Livre",
    "https://catracalivre.com.br/arquivo/com-dez-anos-de-atraso-trem-para-aeroporto-deve-sair-em-2015/")
ft_l13_estudo = F("CPTM contrata estudos e projetos de extensão da linha 13-Jade até distritos de Guarulhos, como Bonsucesso", DT,
    "https://diariodotransporte.com.br/2022/06/24/cptm-contrata-estudos-e-projetos-de-extensao-da-linha-13-jade-sentido-guarulhos/")
ft_expr_2009 = F("SP vai lançar edital para Expresso Aeroporto", "Panrotas",
    "https://www.panrotas.com.br/noticia-turismo/destinos/2009/06/sp-vai-lancar-edital-para-expresso-aeroporto_47882.html")
ft_expr_2008 = F("SP maintains project of train to Guarulhos (Valor Econômico)", "Investe SP",
    "https://www.en.investe.sp.gov.br/news/post/sp-maintains-project-of-train-to-guarulhos")
ft_aosfatos = F("Alckmin cumpre 6 de 10 promessas de 2014, mas não entrega trem, metrô nem hospital", "Aos Fatos / UOL",
    "https://aosfatos.org/noticias/alckmin-cumpre-6-de-10-promessas-de-2014-mas-nao-entrega-trem-metro-nem-hospital/")

ft_tic_2011 = F("A volta dos trens regionais: um sonho que pode virar realidade", DT,
    "https://diariodotransporte.com.br/2011/12/04/a-volta-dos-trens-regionais-um-sonho-que-pode-virar-realidade/")
ft_tic_2016 = F("Governo de SP quer PPP de Trens Intercidades para 2017", DT,
    "https://diariodotransporte.com.br/2016/12/01/governo-de-sp-quer-ppp-de-trens-intercidades-para-2017/")
ft_tic_2022 = F("Governo de SP promete, em cinco anos, trem ligando Capital a Campinas", "Gazeta de S.Paulo",
    "https://www.gazetasp.com.br/estado/governo-de-sp-promete-ligacao-trem-capital-a-campinas/")
ft_tic_leilao = F("TIC: Grupo Comporte (C2 Mobilidade sobre Trilhos) vence leilão do Trem Intercidades entre São Paulo e Campinas via Jundiaí; desconto só de 0,01%", DT,
    "https://diariodotransporte.com.br/2024/03/01/tic-grupo-comporte-c2-mobilidade-sobre-trilhos-vence-leilao-do-tic-trem-intercidades-entre-sao-paulo-e-campinas-via-jundiai-nesta-quinta-29-desconto-so-de-001/")
ft_tic_2031 = F("Entrega do Trem Intercidades é mantida para 2031 apesar da Linha 7", "Correio da Manhã",
    "https://www.correiodamanha.com.br/nacional/sao-paulo/campinas/correio-de-campinas/2026/11/334937-entrega-do-trem-intercidades-e-mantida-para-2031-apesar-da-linha-7.html")
ft_tic_vinhedo = F("Obras do Trem Intercidades Eixo Norte começam em Vinhedo (SP) e avançam rumo à capital paulista", DT,
    "https://diariodotransporte.com.br/2026/03/27/obras-do-trem-intercidades-eixo-norte-comecam-em-vinhedo-sp-e-avancam-rumo-a-capital-paulista/")
ft_ab = F("Estação Água Branca será ponto de conexão entre linhas metropolitanas do metrô e dos trens intercidades", DT,
    "https://diariodotransporte.com.br/2026/07/02/estacao-agua-branca-sera-ponto-de-conexao-entre-linhas-metropolitanas-do-metro-e-dos-trens-intercidades-inicio-das-obras-e-previsto-para-este-ano/")

ft_tico_exame = F("Governo Tarcísio abre consulta pública para Trem Intercidades São Paulo e Sorocaba", "Exame",
    "https://exame.com/brasil/governo-tarcisio-abre-consulta-publica-para-trem-intercidades-sao-paulo-e-sorocaba")
ft_tico_gazeta = F("TIC Sorocaba–São Paulo muda de novo e perde estação prevista", "Gazeta de S.Paulo",
    "https://www.gazetasp.com.br/mobilidade/tic-sorocabasao-paulo-muda-de-novo-e-perde-estacao-prevista-no/1170737/")
ft_tico_cnn = F("Trem de SP a Sorocaba prevê investimento de R$ 10,5 bilhões (Estadão Conteúdo)", "CNN Brasil",
    "https://www.cnnbrasil.com.br/infra/trem-de-sp-a-sorocaba-preve-investimento-de-r-105-bilhoes/")
ft_tico_adia = F("Lançamento do edital de concessão do TIC Eixo Oeste é adiado para o primeiro semestre de 2027", DT,
    "https://diariodotransporte.com.br/2026/07/20/lancamento-do-edital-de-concessao-do-tic-eixo-oeste-e-adiado-para-o-primeiro-semestre-de-2027/")

ALCK = f"{GOV} (gestão Geraldo Alckmin)"
TARC = f"{GOV} (gestão Tarcísio de Freitas)"

# ---------- estações ----------
# Integrações com o metrô: reusar ids existentes.
for sid, lids in {
    "palmeiras-barra-funda": ["7","8","10","11","TIC-norte"],
    "luz": ["10","11","13"],
    "bras": ["10","11","12"],
    "tamanduatei": ["10"],
    "tatuape": ["11","12"],
    "corinthians-itaquera": ["11"],
    "pinheiros": ["9"],
    "santo-amaro": ["9"],
    "morumbi-cptm": ["9"],
    "agua-branca": ["7","TIC-oeste"],
    "lapa": ["7"],
    "penha": ["11"],
    "gabriela-mistral": ["13"],
}.items():
    for lid in lids:
        add_linha_est(sid, lid)
add_linha_est("ipiranga", "10", status="operando")
add_linha_est("celso-daniel-santo-andre", "10", status="operando")

# Coordenadas ESTIMADAS (ver NOTAS.md, seção Trens) — nomes oficiais completos para casar com coords reais.
OP = "operando"; PL = "planejada"; OB = "obras"
# Linha 7-Rubi
for sid, nome, lat, lng in [
    ("piqueri","Piqueri",-23.5075,-46.7245), ("pirituba","Pirituba",-23.4890,-46.7275),
    ("vila-clarice","Vila Clarice",-23.4747,-46.7420), ("jaragua","Jaraguá",-23.4580,-46.7450),
    ("vila-aurora","Vila Aurora",-23.4440,-46.7590), ("perus","Perus",-23.4045,-46.7545),
    ("caieiras","Caieiras",-23.3645,-46.7425), ("franco-da-rocha","Franco da Rocha",-23.3290,-46.7270),
    ("baltazar-fidelis","Baltazar Fidélis",-23.3070,-46.7380), ("francisco-morato","Francisco Morato",-23.2810,-46.7450),
    ("botujuru","Botujuru",-23.2560,-46.7720), ("campo-limpo-paulista","Campo Limpo Paulista",-23.2070,-46.7840),
    ("varzea-paulista","Várzea Paulista",-23.2115,-46.8250)]:
    est(sid, nome, ["7"], lat, lng, OP)
est("jundiai","Jundiaí",["7","TIC-norte"],-23.1880,-46.8780,OP)
# Linha 8-Diamante
est("julio-prestes","Júlio Prestes",["8"],-23.5340,-46.6400,OP)
est("lapa-linha-8","Lapa",["8"],-23.5250,-46.7090,OP)
for sid, nome, lat, lng in [
    ("domingos-de-moraes","Domingos de Moraes",-23.5235,-46.7240), ("imperatriz-leopoldina","Imperatriz Leopoldina",-23.5280,-46.7400)]:
    est(sid, nome, ["8"], lat, lng, OP)
est("presidente-altino","Presidente Altino",["8","9"],-23.5310,-46.7620,OP)
est("osasco","Osasco",["8","9"],-23.5280,-46.7760,OP)
for sid, nome, lat, lng in [
    ("comandante-sampaio","Comandante Sampaio",-23.5310,-46.7900), ("quitauna","Quitaúna",-23.5300,-46.8020),
    ("general-miguel-costa","General Miguel Costa",-23.5310,-46.8180)]:
    est(sid, nome, ["8"], lat, lng, OP)
est("carapicuiba","Carapicuíba",["8","TIC-oeste"],-23.5230,-46.8370,OP)
for sid, nome, lat, lng in [
    ("santa-terezinha","Santa Terezinha",-23.5170,-46.8500), ("antonio-joao","Antônio João",-23.5110,-46.8620),
    ("barueri","Barueri",-23.5110,-46.8770), ("jardim-belval","Jardim Belval",-23.5150,-46.8920),
    ("jardim-silveira","Jardim Silveira",-23.5190,-46.9000), ("jandira","Jandira",-23.5270,-46.9030),
    ("sagrado-coracao","Sagrado Coração",-23.5310,-46.9150), ("engenheiro-cardoso","Engenheiro Cardoso",-23.5350,-46.9300),
    ("itapevi","Itapevi",-23.5480,-46.9330), ("santa-rita","Santa Rita",-23.5550,-46.9490)]:
    est(sid, nome, ["8"], lat, lng, OP)
est("ambuita","Ambuitá",["8"],-23.5560,-46.9690,OP,"2025-05-05")
est("amador-bueno","Amador Bueno",["8","TIC-oeste"],-23.5550,-46.9930,OP)
# Linha 9-Esmeralda
for sid, nome, lat, lng in [
    ("ceasa","Ceasa",-23.5380,-46.7440), ("villa-lobos-jaguare","Villa Lobos-Jaguaré",-23.5470,-46.7300),
    ("cidade-universitaria","Cidade Universitária",-23.5560,-46.7120), ("hebraica-reboucas","Hebraica-Rebouças",-23.5770,-46.6970),
    ("cidade-jardim","Cidade Jardim",-23.5870,-46.6940), ("vila-olimpia","Vila Olímpia",-23.5940,-46.6930),
    ("berrini","Berrini",-23.6080,-46.6970), ("granja-julieta","Granja Julieta",-23.6340,-46.7050),
    ("joao-dias","João Dias",-23.6420,-46.7130), ("socorro","Socorro",-23.6670,-46.7110),
    ("jurubatuba-senac","Jurubatuba-Senac",-23.6800,-46.7000), ("autodromo","Autódromo",-23.6990,-46.6960),
    ("primavera-interlagos","Primavera-Interlagos",-23.7140,-46.6960), ("grajau","Grajaú",-23.7360,-46.6960)]:
    est(sid, nome, ["9"], lat, lng, OP)
est("mendes-vila-natal","Bruno Covas/Mendes-Vila Natal",["9"],-23.7520,-46.6930,OP,"2021-08-10")
est("varginha","Varginha",["9"],-23.7720,-46.6950,OP,"2025-01-27")
# Linha 10-Turquesa
for sid, nome, lat, lng in [
    ("juventus-mooca","Juventus-Mooca",-23.5560,-46.6010),
    ("sao-caetano-do-sul","São Caetano do Sul-Prefeito Walter Braido",-23.6190,-46.5650),
    ("utinga","Utinga",-23.6350,-46.5420), ("prefeito-saladino","Prefeito Saladino",-23.6460,-46.5370),
    ("capuava","Capuava",-23.6690,-46.4970), ("maua","Mauá",-23.6680,-46.4610),
    ("guapituba","Guapituba",-23.6890,-46.4400), ("ribeirao-pires","Ribeirão Pires-Antônio Bespalec",-23.7120,-46.4120),
    ("rio-grande-da-serra","Rio Grande da Serra",-23.7440,-46.3980)]:
    est(sid, nome, ["10"], lat, lng, OP)
# Linha 11-Coral
est("bom-retiro","Bom Retiro",["11"],-23.5290,-46.6470,PL)
for sid, nome, lat, lng in [
    ("dom-bosco","Dom Bosco",-23.5450,-46.4520), ("jose-bonifacio","José Bonifácio",-23.5490,-46.4330),
    ("guaianases","Guaianases",-23.5420,-46.4150)]:
    est(sid, nome, ["11"], lat, lng, OP)
est("lajeado","Lajeado",["11"],-23.5390,-46.3990,PL)
for sid, nome, lat, lng in [
    ("antonio-gianetti-neto","Antonio Gianetti Neto",-23.5360,-46.3870), ("ferraz-de-vasconcelos","Ferraz de Vasconcelos",-23.5420,-46.3700),
    ("poa","Poá",-23.5280,-46.3460)]:
    est(sid, nome, ["11"], lat, lng, OP)
est("calmon-viana","Calmon Viana",["11","12"],-23.5240,-46.3290,OP)
est("suzano","Suzano",["11","12"],-23.5430,-46.3110,OP)
for sid, nome, lat, lng in [
    ("jundiapeba","Jundiapeba",-23.5520,-46.2550), ("braz-cubas","Braz Cubas",-23.5340,-46.2210),
    ("mogi-das-cruzes","Mogi das Cruzes",-23.5200,-46.1880), ("estudantes","Estudantes",-23.5160,-46.1700)]:
    est(sid, nome, ["11"], lat, lng, OP)
est("cesar-de-souza","César de Souza",["11"],-23.5100,-46.1450,PL)
# Linha 12-Safira
est("cangaiba","Cangaíba",["12","13"],-23.5110,-46.5270,PL)
est("engenheiro-goulart","Engenheiro Goulart",["12","13"],-23.4940,-46.5180,OP)
for sid, nome, lat, lng in [
    ("usp-leste","USP Leste",-23.4850,-46.4990), ("comendador-ermelino","Comendador Ermelino",-23.4890,-46.4790),
    ("sao-miguel-paulista","São Miguel Paulista",-23.4925,-46.4460), ("jardim-helena-vila-mara","Jardim Helena-Vila Mara",-23.4840,-46.4210),
    ("itaim-paulista","Itaim Paulista",-23.4960,-46.3990), ("jardim-romano","Jardim Romano",-23.4930,-46.3800),
    ("engenheiro-manoel-feio","Engenheiro Manoel Feio",-23.4900,-46.3600), ("itaquaquecetuba","Itaquaquecetuba",-23.4870,-46.3460),
    ("aracare","Aracaré",-23.4970,-46.3330)]:
    est(sid, nome, ["12"], lat, lng, OP)
# Linha 13-Jade
est("guarulhos-cecap","Guarulhos-Cecap",["13"],-23.4520,-46.5000,OP,"2018-03-31")
est("aeroporto-guarulhos","Aeroporto-Guarulhos",["13"],-23.4370,-46.4850,OP,"2018-03-31")
est("sao-joao-guarulhos","São João",["13"],-23.4330,-46.4650,PL)
est("jardim-presidente-dutra","Jardim Presidente Dutra",["13"],-23.4280,-46.4400,PL)
est("bonsucesso","Bonsucesso",["13"],-23.4250,-46.4120,PL)
# TIC Eixo Norte
est("louveira","Louveira",["TIC-norte"],-23.0860,-46.9500,OB)
est("vinhedo","Vinhedo",["TIC-norte"],-23.0300,-46.9750,OB)
est("valinhos","Valinhos",["TIC-norte"],-22.9710,-46.9960,OB)
est("campinas","Campinas",["TIC-norte"],-22.9070,-47.0640,OB)
# TIC Eixo Oeste
est("sao-roque","São Roque",["TIC-oeste"],-23.5290,-47.1350,PL)
est("sorocaba","Sorocaba",["TIC-oeste"],-23.4960,-47.4540,PL)

# ---------- linhas ----------
L7_EST = ["palmeiras-barra-funda","agua-branca","lapa","piqueri","pirituba","vila-clarice","jaragua","vila-aurora","perus","caieiras",
          "franco-da-rocha","baltazar-fidelis","francisco-morato","botujuru","campo-limpo-paulista","varzea-paulista","jundiai"]
linhas.append({"id":"7","nome":"Linha 7-Rubi","cor":"#CA016B","operador":"TIC Trens (Grupo Comporte)","modo":"trem","trechos":[
  T("7-principal","Palmeiras-Barra Funda – Jundiaí","operando",57.0, L7_EST,
    [], "1867-02-16", None,
    "Operada pela TIC Trens desde 26/11/2025, como parte da PPP do Trem Intercidades Eixo Norte; deixou a rede da CPTM. A linha está sendo reconstruída para o TIC (obras com janela noturna de cerca de 2 horas), com conclusão das obras da Linha 7 prevista para abril de 2031.",
    [ft_l7_tic, ft_tic_2031, ft_wl7, ft_710], "1867"),
]})

L8_EST = ["julio-prestes","palmeiras-barra-funda","lapa-linha-8","domingos-de-moraes","imperatriz-leopoldina","presidente-altino","osasco",
          "comandante-sampaio","quitauna","general-miguel-costa","carapicuiba","santa-terezinha","antonio-joao","barueri","jardim-belval",
          "jardim-silveira","jandira","sagrado-coracao","engenheiro-cardoso","itapevi","santa-rita","ambuita","amador-bueno"]
linhas.append({"id":"8","nome":"Linha 8-Diamante","cor":"#97A098","operador":"ViaMobilidade (Motiva)","modo":"trem","trechos":[
  T("8-principal","Júlio Prestes – Amador Bueno","operando",42.0, L8_EST,
    [], "1875-07-10", None,
    "Concedida (com a Linha 9) à ViaMobilidade, que opera desde 27/01/2022 por 30 anos. Desde então acumula descarrilamentos e panes: o MP-SP pediu a extinção do contrato em 2023, abriu novo inquérito em 2026 e, em nov/2026, o governador admitiu a possibilidade de encerrar a concessão. Única estação nova no período: Ambuitá (mai/2025).",
    [ft_vm_assume, ft_vm_nov, ft_vm_multa, ft_wl8, ft_ambuita], "1875"),
]})

L9_EST = ["osasco","presidente-altino","ceasa","villa-lobos-jaguare","cidade-universitaria","pinheiros","hebraica-reboucas","cidade-jardim",
          "vila-olimpia","berrini","morumbi-cptm","granja-julieta","joao-dias","santo-amaro","socorro","jurubatuba-senac","autodromo",
          "primavera-interlagos","grajau"]
p_l9_varg = [
  P("2013-09","2016-01",f"{ALCK} – CPTM",ft_l9_atraso16,"Contratos de set/2013 com prazo de 27 meses (fim de 2015) e operação prevista para janeiro de 2016. Data de 'feita_em' = assinatura dos contratos."),
  P("2016-09-30","2018",f"{ALCK} – CPTM",ft_l9_atraso16,"Após decisão de encerrar contratos e relicitar, conclusão estimada para o 2º semestre de 2018."),
  P("2019-05-11","2021-11",f"{GOV} (gestão João Doria; governador em exercício Rodrigo Garcia, secretário Alexandre Baldy)",ft_l9_2019,"Mendes-Vila Natal em nov/2020 e Varginha em nov/2021."),
  P("2024-07-15","2024-09","CPTM (gestão Tarcísio de Freitas)",ft_l9_adia24,"Nova data de operação assistida após reforço de fundações no acesso oeste."),
]
linhas.append({"id":"9","nome":"Linha 9-Esmeralda","cor":"#01A9A7","operador":"ViaMobilidade (Motiva)","modo":"trem","trechos":[
  T("9-principal","Osasco – Grajaú","operando",34.6, L9_EST,
    [], "1957-01-25", None,
    "Concedida à ViaMobilidade (com a Linha 8) desde 27/01/2022. Opera integralmente; falhas recorrentes são alvo de inquérito do MP-SP aberto em abr/2026.",
    [ft_vm_assume, ft_vm_mp26, ft_wl9], "1957"),
  T("9-varginha","Grajaú – Varginha (extensão)","operando",4.5, ["grajau","mendes-vila-natal","varginha"],
    p_l9_varg, "2025-01-27", None,
    "Extensão de 4,5 km com duas estações, obra da CPTM iniciada em 2013 para entrega no fim de 2015. Mendes-Vila Natal abriu em 10/08/2021 e Varginha em 27/01/2025, em horário reduzido, só chegando ao horário integral em 25/10/2025.",
    [ft_l9_varg25, ft_l9_varg25b, ft_l9_parel, ft_l9_mendes], "2013"),
  T("9-parelheiros","Varginha – extensão sul (rumo a Parelheiros)","planejada",None, ["varginha"],
    [], None, None,
    "Em estudo pela concessionária (Motiva). Extensão de cerca de 3,5 a 5 km, cruzando o Rodoanel, terminando a cerca de 7 km do centro de Parelheiros; sem estações, custo ou prazo definidos (abr/2026).",
    [ft_l9_parel, ft_l9_varg25b], "2025"),
]})

L10_EST = ["palmeiras-barra-funda","luz","bras","juventus-mooca","ipiranga","tamanduatei","sao-caetano-do-sul","utinga","prefeito-saladino",
           "celso-daniel-santo-andre","capuava","maua","guapituba","ribeirao-pires","rio-grande-da-serra"]
linhas.append({"id":"10","nome":"Linha 10-Turquesa","cor":"#049FC3","operador":"CPTM","modo":"trem","trechos":[
  T("10-principal","Palmeiras-Barra Funda – Rio Grande da Serra","operando",35.0, L10_EST,
    [], None, None,
    "Única linha ainda operada pela CPTM desde 21/07/2026. A concessão, cujo edital o governo previa para 2026, foi adiada para o 1º semestre de 2027. Não há extensão com projeto contratado.",
    [ft_cptm_so10, ft_l10_edital, ft_wl10], None),
]})

L11_EST = ["palmeiras-barra-funda","bom-retiro","luz","bras","tatuape","penha","corinthians-itaquera","dom-bosco","jose-bonifacio","guaianases",
           "lajeado","antonio-gianetti-neto","ferraz-de-vasconcelos","poa","calmon-viana","suzano","jundiapeba","braz-cubas","mogi-das-cruzes","estudantes"]
linhas.append({"id":"11","nome":"Linha 11-Coral","cor":"#F68368","operador":"Trivia Trens (Grupo Comporte)","modo":"trem","trechos":[
  T("11-principal","Palmeiras-Barra Funda – Estudantes","operando",50.5, L11_EST,
    [], "2000-05", None,
    "Concedida à Trivia Trens (contrato de 25 anos), que assumiu em 21/07/2026. Após incêndio e falhas em 23/07, a operação voltou à CPTM por intervenção da Artesp; a Trivia só reassumiu as linhas 11 e 12 em 26/11/2026. O contrato prevê novas estações Bom Retiro, Penha e Lajeado (planejadas, sem data por estação).",
    [ft_trivia, ft_trivia_caos, ft_trivia_volta, ft_cesar, ft_wl11], None),
  T("11-cesar-de-souza","Estudantes – César de Souza (extensão)","planejada",4.0, ["estudantes","cesar-de-souza"],
    [P("2024-06-21","2030",TARC,ft_cesar,"Audiência pública da concessão do Lote Alto Tietê.")],
    None, "2034",
    "Obrigação da concessão da Trivia Trens (~4 km). Em nov/2026 nenhuma obra de expansão havia começado; o documento federal de enquadramento dá 2034 como prazo dos investimentos de longo prazo, sem data por extensão.",
    [ft_trivia_2034, ft_leilao_at, ft_trivia], "2024"),
]})

L12_EST = ["bras","tatuape","cangaiba","engenheiro-goulart","usp-leste","comendador-ermelino","sao-miguel-paulista","jardim-helena-vila-mara",
           "itaim-paulista","jardim-romano","engenheiro-manoel-feio","itaquaquecetuba","aracare","calmon-viana"]
linhas.append({"id":"12","nome":"Linha 12-Safira","cor":"#133C8D","operador":"Trivia Trens (Grupo Comporte)","modo":"trem","trechos":[
  T("12-principal","Brás – Calmon Viana","operando",39.0, L12_EST,
    [], "1934-04-01", None,
    "Concedida à Trivia Trens; operação devolvida à CPTM de 24/07 a 26/11/2026 após incêndio em trem da linha. Nova estação Cangaíba prevista no contrato (planejada).",
    [ft_trivia, ft_trivia_volta, ft_wl12], None),
  T("12-suzano","Calmon Viana – Suzano (extensão)","planejada",2.7, ["calmon-viana","suzano"],
    [], None, "2034",
    "Obrigação da concessão (~2,7 km, integração com a Linha 11 em Suzano). Sem obra iniciada até nov/2026; prazo geral dos investimentos de longo prazo é 2034.",
    [ft_leilao_at, ft_trivia_2034], "2024"),
]})

p_l13 = [
  P("2011","2014",ALCK,ft_l13_catraca,"Alckmin trocou o expresso por trens comuns para que a linha ficasse pronta antes da Copa de 2014. Data aproximada."),
  P("2013-12","2015",ALCK,ft_l13_catraca),
  P("2014-11","2016",ALCK,ft_l13_2016),
  P("2015","2017",ALCK,ft_l13_2016,"'Início de 2015'."),
  P("2016-02-19","2019-01",f"{GOV} (gestão Geraldo Alckmin; secretário Clodoaldo Pelissioni)",ft_l13_2016,"Dois aditivos com o consórcio CST."),
  P("2017-06-07","2018-03",ALCK,ft_l13_2017),
]
p_expr = [
  P("2002","2005","Geraldo Alckmin (candidato à reeleição ao governo)",ft_l13_catraca,"Expresso Luz–Cumbica, R$ 20, 22 minutos."),
  P("2007","2010",f"{GOV} (gestão José Serra)",ft_l13_catraca),
  P("2009-05-07","2013",f"{GOV} (gestão José Serra) – STM",ft_expr_2009,"Decreto de concessão; operação prevista 'entre 2012 e 2013'."),
]
linhas.append({"id":"13","nome":"Linha 13-Jade","cor":"#00B352","operador":"Trivia Trens (Grupo Comporte)","modo":"trem","trechos":[
  T("13-principal","Engenheiro Goulart – Aeroporto-Guarulhos","operando",12.2, ["engenheiro-goulart","guarulhos-cecap","aeroporto-guarulhos"],
    p_l13, "2018-03-31", None,
    "Prometida para antes da Copa de 2014 e inaugurada em 31/03/2018. A estação Aeroporto-Guarulhos não chega aos terminais (o people mover prometido não foi feito; há ônibus). O serviço Expresso Aeroporto (Barra Funda–Aeroporto) usa os trilhos compartilhados. Concedida à Trivia Trens, que a reassumiu em 26/10/2026.",
    [ft_l13_inaug, ft_l13_2016, ft_aosfatos, ft_trivia_volta], "2002"),
  T("13-bonsucesso","Aeroporto-Guarulhos – Bonsucesso (extensão)","planejada",9.5,
    ["aeroporto-guarulhos","sao-joao-guarulhos","jardim-presidente-dutra","bonsucesso"],
    [], None, "2034",
    "Obrigação da concessão da Trivia Trens. A CPTM contratou estudos de 9,5 km em 2022; o leilão fala em 15,6 km de novas vias na Linha 13 (somando os dois sentidos). Sem obra iniciada até nov/2026; prazo geral 2034.",
    [ft_trivia, ft_l13_estudo, ft_leilao_at, ft_trivia_2034], "2022"),
  T("13-gabriela-mistral","Engenheiro Goulart – Gabriela Mistral (extensão)","planejada",None,
    ["engenheiro-goulart","cangaiba","gabriela-mistral"],
    [], None, "2034",
    "Obrigação da concessão: extensão até a futura estação Gabriela Mistral da Linha 2-Verde, passando por Cangaíba. Sem obra iniciada até nov/2026.",
    [ft_trivia, ft_cesar, ft_trivia_2034], "2024"),
  T("13-expresso-dedicado","Expresso Aeroporto dedicado Luz – Cumbica (projeto abandonado)","planejada",28.3,
    ["luz","aeroporto-guarulhos"],
    p_expr, None, None,
    "Trem expresso exclusivo prometido desde 2002, licitado pela gestão Serra em 2009 sem interessados e abandonado em 2011, quando o governo optou pela Linha 13 com trens comuns. Nunca saiu do papel.",
    [ft_l13_catraca, ft_expr_2009, ft_expr_2008], "2002"),
]})
linhas[-1]["trechos"][-1]["abandonado"] = True

p_tic = [
  P("2011-12-04","2014",f"{GOV} (gestão Geraldo Alckmin)",ft_tic_2011,"Estimativa condicionada ('se não houver atrasos…, aditivos ou problemas de licença') para o trecho São Paulo (Água Branca)–Jundiaí, com obras a partir do fim de 2012."),
  P("2022-04-18","2027",f"{GOV} (gestão Rodrigo Garcia)",ft_tic_2022,"'Em cinco anos', podendo ser estendido 'se necessário'."),
  P("2024-02-29","2031",TARC,ft_tic_leilao,"Leilão: conclusão total prevista para 2031."),
  P("2026-11-12","2031","Tarcísio de Freitas (governador)",ft_tic_2031),
]
p_tim = [
  P("2025-11-26","2029-05",TARC,ft_l7_tic,"TIM (Jundiaí–Campinas) com conclusão em maio de 2029."),
  P("2026-11-12","2029","Tarcísio de Freitas (governador)",ft_tic_2031),
]
linhas.append({"id":"TIC-norte","nome":"Trem Intercidades Eixo Norte (São Paulo–Campinas)","cor":"#6B2D8C","operador":"TIC Trens (Grupo Comporte) — em obras","modo":"trem","trechos":[
  T("TIC-norte-expresso","TIC Expresso: Palmeiras-Barra Funda – Jundiaí – Campinas","obras",101.0,
    ["palmeiras-barra-funda","jundiai","campinas"],
    p_tic, None, "2031",
    "Leilão em 29/02/2024 com um único participante (consórcio C2: Grupo Comporte + CRRC) e deságio de 0,01%. Obras começaram em Vinhedo em mar/2026; o trecho Jundiaí–São Paulo só deve começar em 2027 e convive com a operação da Linha 7. O governo mantém 2031 para o TIC.",
    [ft_tic_leilao, ft_tic_vinhedo, ft_tic_2031, ft_l7_tic], "2011"),
  T("TIC-norte-tim","TIM (Trem Intermetropolitano): Jundiaí – Campinas","obras",44.0,
    ["jundiai","louveira","vinhedo","valinhos","campinas"],
    p_tim, None, "2029",
    "Serviço parador entre Jundiaí e Campinas, parte do mesmo contrato. Obras em andamento entre Vinhedo e Campinas em 2026; previsão de 2029.",
    [ft_tic_vinhedo, ft_tic_2031, ft_tic_leilao], "2024"),
]})

p_tico = [
  P("2011-12-04","2018",f"{GOV} (gestão Geraldo Alckmin)",ft_tic_2011,"Estimativa condicionada ('se não houver atrasos…'): obras concluídas 'entre 2017 e 2018', com projeto funcional em 2012."),
  P("2026-01-16","2031",TARC,ft_tico_gazeta,"Operação comercial prevista para 2031."),
  P("2026-07-20","2031",f"{TARC} – SPI",ft_tico_adia,"Mantida após adiamento do edital."),
]
# km sobrepostos (schema v4): serviços que correm em corredor já contado em outro trecho
_tn = linhas[-1]["trechos"][0]; assert _tn["id"] == "TIC-norte-expresso"
_tn["km_sobreposto"] = 101.0
_tn["km_sobreposto_nota"] = ("Serviço expresso sobre corredores já contados: Palmeiras-Barra Funda–Jundiaí é o corredor da Linha 7 "
    "(57 km, em operação) e Jundiaí–Campinas é o do TIM (44 km, trecho TIC-norte-tim). Por isso conta 0 km de via nova.")
_tn["km_sobreposto_fonte"] = ft_tic_2031

linhas.append({"id":"TIC-oeste","nome":"Trem Intercidades Eixo Oeste (São Paulo–Sorocaba)","cor":"#A0522D","operador":"A licitar (PPP)","modo":"trem","trechos":[
  T("TIC-oeste-principal","Água Branca – Sorocaba","planejada",89.6,
    ["agua-branca","carapicuiba","amador-bueno","sao-roque","sorocaba"],
    p_tico, None, "2031",
    "PPP de 30 anos ainda sem edital: o leilão era esperado até o fim de 2025, o projeto foi retirado de pauta em mai/2026 e o edital adiado para o 1º semestre de 2027. Operação prevista para 2031. A ordem das estações é inferida do traçado.",
    [ft_tico_adia, ft_tico_gazeta, ft_tico_cnn, ft_tico_exame], "2011"),
]})
_to = linhas[-1]["trechos"][0]; assert _to["id"] == "TIC-oeste-principal"
_to["km_sobreposto"] = 24.0
_to["km_sobreposto_nota"] = ("Estimativa: entre Água Branca e Barueri o TIC vai compartilhar infraestrutura com a Linha 8-Diamante "
    "(Correio da Manhã, ago/2026). A distância (~24 km) foi medida pelas estações da Linha 8, sem fonte oficial; "
    "os outros ~65,6 km contam como via nova.")
_to["km_sobreposto_fonte"] = F("TIC Sorocaba avança, mas há entraves antes do leilão em SP", "Correio da Manhã",
    "https://www.correiodamanha.com.br/nacional/sao-paulo/campinas/interior-de-sao-paulo/2026/08/314426-tic-sorocaba-avanca-mas-ha-entraves-antes-do-leilao-em-sp.html")

# ---------- v2 para trens ----------
V2_TRENS = {
 "7-principal": {
  "problemas": [
   PB("2026-10","outro","Falha em trem entre Piqueri e Vila Clarice obrigou circulação em via única no início da operação de 02/10/2026.",ft_l7_falha),
  ],
 },
 "8-principal": {
  "custos": [
   C("2022-01","contrato",3.8,"investimentos previstos na concessão das linhas 8 e 9 juntas, em 30 anos (não inclui outorga de R$ 980 mi paga ao Estado)",ft_vm_assume,
     "Em 2021 o Diário do Transporte citava ~R$ 3,35 bi previstos (ft. outorga de 30/06/2021)."),
  ],
  "problemas": [
   PB("2022-03","acidente","Em 10/03/2022 um trem bateu contra a plataforma da estação Júlio Prestes (L8) e um trabalhador morreu eletrocutado em Pinheiros (L9).",ft_vm_mp23),
   PB("2023-03","investigacao","MP-SP decidiu pedir a extinção do contrato da ViaMobilidade após ao menos sete descarrilamentos desde jan/2022 (seis na L8 e um na L9).",ft_vm_mp23),
   PB("2023","outro","TAC com o Estado e o MP-SP previu R$ 150 milhões de indenização e cerca de R$ 636 milhões em investimentos antecipados nas linhas 8 e 9.",ft_vm_mp26),
   PB("2026-08","acidente","Descarrilamento entre Comandante Sampaio e Osasco em 14/08/2026, o segundo em dois dias; Artesp apurou com multa possível de R$ 40 mil a R$ 4 milhões.",ft_vm_desc),
   PB("2026-10","outro","Técnicos da Artesp recomendaram em 20/10/2026 abrir processo de pré-caducidade, citando oito descarrilamentos e quase 100 acidentes com passageiros no ano; a diretoria não aprovou.",ft_vm_nov),
   PB("2026-10","outro","Artesp arquivou processo sancionador de 2023 sobre manutenção e segurança, deixando de aplicar multa de R$ 200 mil.",ft_vm_arq),
   PB("2026-11","outro","Pane entre Carapicuíba e General Miguel Costa em 12/11/2026 afetou as linhas 8 e 9 inteiras; o governador cobrou a concessionária e admitiu encerrar o contrato.",ft_vm_nov),
   PB("2026-12","outro","Artesp publicou multa de valor-base R$ 200 mil (processo de 2025); em reunião de novembro a agência disse que as multas potenciais superam R$ 500 milhões.",ft_vm_multa),
  ],
 },
 "9-principal": {
  "problemas": [
   PB("2026-04","investigacao","MP-SP abriu novo inquérito (portaria de 30/04/2026) sobre falhas e descarrilamentos nas linhas 8 e 9, incluindo um na L9 em 26/04, e sobre possível omissão da Artesp.",ft_vm_mp26),
  ],
 },
 "9-varginha": {
  "custos": [
   C("2013-09","contrato",0.2739,"contratos originais de obras da extensão (dois consórcios)",ft_l9_atraso16),
   C("2015","aditivo",0.3389,"contratos de obras após aditivo de 23,7%",ft_l9_atraso16),
   C("2016-09","estimativa_atualizada",0.79,"projeto total da extensão Grajaú–Varginha",ft_l9_atraso16),
   C("2019-05","estimativa_atualizada",0.945,"extensão Grajaú–Varginha (4,5 km): R$ 500 mi federais + R$ 445 mi estaduais",ft_l9_2019),
   C("2021-08","estimativa_atualizada",0.975,"investimento total do projeto de extensão",ft_l9_mendes),
   C("2025-01","estimativa_atualizada",0.952,"investimento total da extensão (a estação Varginha custou R$ 153 mi)",ft_l9_varg25b),
  ],
  "paralisacoes": [
   PAR("2016-12","2018-12","CPTM encerrou os contratos originais e parou as obras físicas para relicitar.",ft_l9_atraso16,
       "Início e fim aproximados: decisão anunciada em set/2016 para o fim daquele ano; em mai/2019 o DT relata obras de Mendes-Vila Natal em andamento desde o fim de 2018."),
  ],
  "problemas": [
   PB("2016-09","contrato_rescindido","CPTM decidiu encerrar os contratos com os dois consórcios de 2013 e relicitar a obra.",ft_l9_atraso16),
   PB("2024-07","outro","Entrega de Varginha adiada para set/2024 por reforço de fundações em rocha no acesso oeste.",ft_l9_adia24),
   PB("2025-01","outro","Varginha foi inaugurada com operação assistida das 10h às 14h; o horário integral só veio em 25/10/2025.",ft_l9_parel),
  ],
 },
 "10-principal": {
  "custos": [
   C("2026-07","estimativa_atualizada",19.0,"investimentos estimados da futura concessão da Linha 10 em 30 anos (SPI), não contratados",ft_l10_edital),
  ],
  "problemas": [
   PB("2026-07","outro","Edital de concessão da Linha 10, confirmado pelo Estado para 2026 até maio, foi adiado para o 1º semestre de 2027.",ft_l10_edital),
  ],
 },
 "11-principal": {
  "custos": [
   C("2025-03","contrato",14.3,"investimentos da concessão das linhas 11, 12 e 13 em 25 anos (além de aporte público de ~R$ 10 bi)",ft_leilao_at),
  ],
  "problemas": [
   PB("2026-07","outro","Dois dias após a Trivia Trens assumir, Artesp e governo devolveram as linhas 11, 12 e 13 e o Expresso Aeroporto à CPTM por até 90 dias, intervenção inédita em SP.",ft_trivia_caos),
   PB("2026-07","investigacao","TCE-SP deu cinco dias ao governo e à Trivia para explicar as falhas e informar quem autorizou a operação independente.",ft_trivia_tce),
   PB("2026-11","outro","Trivia reassumiu as linhas 11 e 12 em 26/11/2026, após retreinamento exigido pela Artesp, que contratou o IPT (R$ 745 mil) para investigação complementar.",ft_trivia_volta),
  ],
 },
 "12-principal": {
  "problemas": [
   PB("2026-07","acidente","Falha em um trem provocou incêndio na madrugada de 23/07/2026 e parou as linhas 11, 12 e 13 entre Tatuapé e Brás; passageiros andaram pelos trilhos. A causa estava sob investigação. O governador disse que a concessão poderia sofrer caducidade se o contrato não fosse cumprido.",ft_trivia_tarc),
  ],
 },
 "13-principal": {
  "custos": [
   C("2013-12","estimativa_atualizada",2.1,"conclusão da linha (Catraca Livre, 2013)",ft_l13_catraca),
   C("2016-03","estimativa_atualizada",1.9,"linha inteira, incluindo oito trens",ft_l13_2016,"Valor menor que o de 2013 por diferença de escopo/fonte."),
   C("2018-03","custo_final",2.3,"linha inteira (12,2 km), com financiamentos AFD, BEI e BNDES",ft_l13_inaug),
  ],
  "problemas": [
   PB("2016-03","aditivo","Aditivos com o consórcio CST estenderam o prazo para jan/2019 e elevaram o custo em R$ 101 milhões.",ft_l13_2016),
   PB("2016-03","outro","O governo atribuiu os atrasos à troca de verba federal (PAC, R$ 250 mi) por empréstimo do BNDES, a desapropriações lentas e a mudanças em viadutos.",ft_l13_2016),
   PB("2018-03","outro","Inaugurada sem ligação direta aos terminais: o people mover prometido não foi construído e o Terminal 3 fica a 2,5 km.",ft_l13_inaug),
  ],
 },
 "13-expresso-dedicado": {
  "custos": [
   C("2007","orcamento_inicial",3.4,"Expresso Aeroporto dedicado Luz–Cumbica (plano de 2007)",ft_l13_catraca),
   C("2008-04","estimativa_atualizada",2.0,"Expresso Aeroporto Luz–Cumbica, 31 km: R$ 0,7 bi públicos + R$ 1,3 bi privados",ft_expr_2008),
  ],
  "problemas": [
   PB("2009","outro","Licitação do expresso, incluída nas obras da Copa, não atraiu interessados, segundo o governo.",ft_l13_catraca),
  ],
 },
 "TIC-norte-expresso": {
  "custos": [
   C("2011-12","orcamento_inicial",3.0,"trem regional São Paulo (Água Branca)–Jundiaí, 45 km (estimativa)",ft_tic_2011),
   C("2016-12","estimativa_atualizada",5.4,"trecho prioritário Americana–São Paulo, 135 km",ft_tic_2016),
   C("2022-04","estimativa_atualizada",10.0,"projeto do TIC São Paulo–Campinas ('mais de R$ 10 bilhões')",ft_tic_2022),
   C("2024-02","contrato",14.2,"investimento total do TIC Eixo Norte (TIC + TIM + Linha 7), corrigido pelo IPCA a 2024",ft_tic_leilao,
     "A mesma matéria também cita ~R$ 13,5 bi."),
   C("2025-11","estimativa_atualizada",16.85,"total do TIC Eixo Norte segundo a Exame (o Estado aporta R$ 9,5 bi)",ft_l7_tic),
  ],
  "problemas": [
   PB("2024-02","outro","Leilão teve um único participante (consórcio C2: Grupo Comporte + CRRC), com deságio de 0,01% sobre a contraprestação máxima.",ft_tic_leilao),
   PB("2026-11","outro","Obras no trecho São Paulo–Jundiaí só podem ocorrer numa janela de cerca de 2 horas por noite (1h–3h), porque a Linha 7 opera das 4h à meia-noite.",ft_tic_2031),
  ],
 },
 "TIC-oeste-principal": {
  "custos": [
   C("2025-04","orcamento_inicial",10.0,"PPP do TIC Eixo Oeste (~100 km), estimativa",ft_tico_exame),
   C("2026-01","estimativa_atualizada",10.3,"PPP revisada (89,6 km); antes R$ 11,9 bi",ft_tico_gazeta),
   C("2026-05","estimativa_atualizada",10.5,"PPP de 30 anos (88,7 km)",ft_tico_cnn),
   C("2026-07","estimativa_atualizada",12.0,"investimento ao longo da concessão de 30 anos",ft_tico_adia),
  ],
  "problemas": [
   PB("2025-04","outro","Em abr/2025 o governo previa o leilão até o fim de 2025; até dez/2026 nem o edital havia sido publicado.",ft_tico_exame),
   PB("2026-01","outro","Traçado revisto: estação Brigadeiro Tobias excluída e extensão reduzida de ~100 km para 89,6 km.",ft_tico_gazeta),
   PB("2026-07","outro","Lançamento do edital, previsto para o fim de 2026, foi adiado para o 1º semestre de 2027.",ft_tico_adia),
  ],
 },
}
V2.update(V2_TRENS)

for l in linhas:
    l.setdefault("modo", "metro")
