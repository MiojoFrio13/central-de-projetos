# Coordenadas: metro.json x datasets reais

Gerado por `scripts/compara_coords.py` em 13/12/2026. Coordenadas reais em `data/coords_reais.json` (OpenStreetMap, ODbL; complemento GTFS SPTrans ago/2026; conferência com GeoSampa PDE 2014).

Casamento: nome normalizado (sem acento, hífen, maiúsculas e sufixo de patrocínio) **e** ao menos uma linha em comum. Assim homônimos como Santo Amaro (L5 x L9), Pinheiros (L4 x L9), Lapa (L7 x L8), Santa Cruz (L1 x L5) e Vila Prudente (L2 x L15) casam com a estação da linha certa. Quando a estação do metro.json tem várias linhas (ex.: Luz), vale a estação real de mesmo nome mais próxima entre as que compartilham linha.

## Resumo

- Estações em metro.json: **276** (186 com status `operando`)
- Casadas com coordenada real: **187** (186 operando)
- Distância coordenada atual → real: média **485 m**, mediana 256 m, máxima **2891 m**
  - acima de 100 m: 117
  - acima de 200 m: 99
  - acima de 300 m: 89
  - acima de 500 m: 66
- Sem par no dataset: 89 (por status: obras 27, planejada 62)

## 15 piores

| # | id (metro.json) | nome | linhas | atual (lat, lng) | real (lat, lng) | fonte | distância |
|---|---|---|---|---|---|---|---|
| 1 | `ambuita` | Ambuitá | 8 | -23.556, -46.969 | -23.530235, -46.972772 | OpenStreetMap (Ambuitá) | 2891 m |
| 2 | `amador-bueno` | Amador Bueno | 8,TIC-oeste | -23.555, -46.993 | -23.530556, -46.98394 | OpenStreetMap (Amador Bueno) | 2871 m |
| 3 | `vila-uniao` | Vila União | 15 | -23.6092, -46.537 | -23.602965, -46.515557 | OpenStreetMap (Vila União) | 2292 m |
| 4 | `botujuru` | Botujuru | 7 | -23.256, -46.772 | -23.235868, -46.767605 | OpenStreetMap (Botujuru) | 2283 m |
| 5 | `sao-lucas` | São Lucas | 15 | -23.596, -46.564 | -23.588935, -46.544635 | OpenStreetMap (São Lucas) | 2124 m |
| 6 | `antonio-gianetti-neto` | Antonio Gianetti Neto | 11 | -23.536, -46.387 | -23.554412, -46.383631 | OpenStreetMap (Antonio Gianetti Neto) | 2076 m |
| 7 | `vila-tolstoi` | Vila Tolstói | 15 | -23.6058, -46.5455 | -23.600835, -46.527217 | OpenStreetMap (Vila Tolstói) | 1943 m |
| 8 | `jardim-planalto` | Jardim Planalto | 15 | -23.6118, -46.5255 | -23.606538, -46.507614 | OpenStreetMap (Jardim Planalto) | 1914 m |
| 9 | `camilo-haddad` | Camilo Haddad | 15 | -23.6015, -46.5545 | -23.59554, -46.537576 | OpenStreetMap (Camilo Haddad) | 1847 m |
| 10 | `varginha` | Varginha | 9 | -23.772, -46.695 | -23.7702, -46.711951 | OpenStreetMap (Varginha) | 1737 m |
| 11 | `mendes-vila-natal` | Bruno Covas/Mendes-Vila Natal | 9 | -23.752, -46.693 | -23.754244, -46.70924 | OpenStreetMap (Mendes - Vila Natal) | 1672 m |
| 12 | `baltazar-fidelis` | Baltazar Fidélis | 7 | -23.307, -46.738 | -23.310124, -46.723343 | OpenStreetMap (Baltazar Fidélis) | 1537 m |
| 13 | `estudantes` | Estudantes | 11 | -23.516, -46.17 | -23.515383, -46.18417 | OpenStreetMap (Estudantes) | 1446 m |
| 14 | `engenheiro-manoel-feio` | Engenheiro Manoel Feio | 12 | -23.49, -46.36 | -23.479227, -46.367778 | OpenStreetMap (Engenheiro Manoel Feio) | 1437 m |
| 15 | `capuava` | Capuava | 10 | -23.669, -46.497 | -23.658271, -46.490002 | OpenStreetMap (Capuava) | 1390 m |

## Erro médio por linha (casadas)

| linha | casadas | média | máxima |
|---|---|---|---|
| TIC-norte | 2 | 507 m | 1000 m |
| TIC-oeste | 3 | 1221 m | 2871 m |
| 1 | 23 | 53 m | 193 m |
| 2 | 15 | 89 m | 320 m |
| 3 | 18 | 49 m | 176 m |
| 4 | 11 | 131 m | 696 m |
| 5 | 17 | 99 m | 424 m |
| 6 | 8 | 289 m | 620 m |
| 7 | 17 | 675 m | 2283 m |
| 8 | 23 | 686 m | 2891 m |
| 9 | 21 | 521 m | 1737 m |
| 10 | 15 | 610 m | 1390 m |
| 11 | 18 | 570 m | 2076 m |
| 12 | 14 | 569 m | 1437 m |
| 13 | 4 | 613 m | 1010 m |
| 15 | 12 | 1275 m | 2292 m |
| 16 | 2 | 63 m | 88 m |
| 17 | 10 | 436 m | 907 m |
| 19 | 2 | 64 m | 73 m |
| 20 | 6 | 242 m | 645 m |

## Estações sem par

Operando/em obras sem par no dataset (conferir nome):

- `orfanato` Orfanato (L2, obras)
- `santa-clara` Santa Clara (L2, obras)
- `analia-franco` Anália Franco (L2,16, obras)
- `vila-formosa` Vila Formosa (L2, obras)
- `santa-isabel` Santa Isabel (L2, obras)
- `guilherme-giorgi` Guilherme Giorgi (L2, obras)
- `aricanduva` Aricanduva (L2, obras)
- `penha-de-franca` Penha de França (L2, obras)
- `gabriela-mistral` Gabriela Mistral (L2,13, obras)
- `fernao-dias` Fernão Dias (L2, obras)
- `ponte-grande` Ponte Grande (L2, obras)
- `dutra` Dutra (L2,19, obras)
- `chacara-do-jockey` Chácara do Jockey (L4, obras)
- `taboao-da-serra` Taboão da Serra (L4, obras)
- `boa-esperanca` Boa Esperança (L15, obras)
- `jacu-pessego` Jacu-Pêssego (L15, obras)
- `brasilandia` Brasilândia (L6, obras)
- `maristela` Maristela (L6, obras)
- `itaberaba` Itaberaba-Hospital Vila Penteado (L6, obras)
- `puc-cardoso-de-almeida` PUC-Cardoso de Almeida (L6, obras)
- `faap-pacaembu` FAAP-Pacaembu (L6, obras)
- `14-bis-saracura` 14 Bis-Saracura (L6, obras)
- `bela-vista` Bela Vista (L6, obras)
- `louveira` Louveira (LTIC-norte, obras)
- `vinhedo` Vinhedo (LTIC-norte, obras)
- `valinhos` Valinhos (LTIC-norte, obras)
- `campinas` Campinas (LTIC-norte, obras)

Planejadas (esperado não ter par): `comendador-santana`, `jardim-angela`, `jardim-marilu`, `jardim-pedra-branca`, `cidade-tiradentes`, `hospital-cidade-tiradentes`, `vila-paulista`, `vila-babilonia`, `cidade-leonor`, `hospital-saboia`, `teodoro-sampaio`, `nove-de-julho`, `jardim-paulista`, `parque-ibirapuera`, `dante-pazzanese`, `parque-aclimacao`, `parque-independencia`, `sao-carlos`, `paes-de-barros`, `vila-bertioga`, `alvaro-ramos`, `regente-feijo`, `abel-ferreira`, `bosque-maia`, `guarulhos-centro`, `vila-augusta`, `itapegica`, `jardim-julieta`, `vila-sabrina`, `cerejeiras`, `santo-eduardo`, `vila-maria`, `catumbi`, `silva-teles`, `cerealista`, `vila-romana`, `cerro-cora`, `girassol`, `cardeal-arcoverde`, `tabapua`, `jk`, `vila-nova-conceicao`, `rubem-berta`, `indianopolis`, `abraao-de-morais`, `cursino`, `jardim-climax`, `liviero`, `taboao-pauliceia`, `rudge-ramos`, `afonsina`, `principe-de-gales`, `portugal`, `bom-retiro`, `lajeado`, `cesar-de-souza`, `cangaiba`, `sao-joao-guarulhos`, `jardim-presidente-dutra`, `bonsucesso`, `sao-roque`, `sorocaba`

## Tabela completa (id → coordenada real)

Para aplicar: substituir `lat`/`lng` do metro.json pelos valores abaixo (6 casas).

| id | nome real | lat | lng | distância atual |
|---|---|---|---|---|
| `aacd-servidor` | AACD – Servidor | -23.597823 | -46.652305 | 47 m |
| `adolfo-pinheiro` | Adolfo Pinheiro | -23.650073 | -46.704206 | 52 m |
| `aeroporto-de-congonhas` | Aeroporto de Congonhas | -23.627002 | -46.66189 | 448 m |
| `aeroporto-guarulhos` | Aeroporto-Guarulhos | -23.432681 | -46.493709 | 1010 m |
| `agua-branca` | Água Branca | -23.521348 | -46.6887 | 267 m |
| `alto-da-boa-vista` | Alto da Boa Vista | -23.641634 | -46.69942 | 17 m |
| `alto-do-ipiranga` | Alto do Ipiranga | -23.602237 | -46.612486 | 35 m |
| `amador-bueno` | Amador Bueno | -23.530556 | -46.98394 | 2871 m |
| `ambuita` | Ambuitá | -23.530235 | -46.972772 | 2891 m |
| `ana-rosa` | Ana Rosa | -23.581442 | -46.638379 | 39 m |
| `anhangabau` | Anhangabaú | -23.547769 | -46.639324 | 54 m |
| `antonio-gianetti-neto` | Antonio Gianetti Neto | -23.554412 | -46.383631 | 2076 m |
| `antonio-joao` | Antônio João | -23.517073 | -46.85833 | 772 m |
| `aracare` | Aracaré | -23.500077 | -46.339107 | 711 m |
| `armenia` | Armênia | -23.525361 | -46.629153 | 8 m |
| `artur-alvim` | Artur Alvim | -23.540244 | -46.484706 | 58 m |
| `autodromo` | Autódromo | -23.705977 | -46.688323 | 1101 m |
| `baltazar-fidelis` | Baltazar Fidélis | -23.310124 | -46.723343 | 1537 m |
| `barueri` | Barueri | -23.512608 | -46.875075 | 266 m |
| `belem` | Belém | -23.542872 | -46.589615 | 42 m |
| `berrini` | Berrini | -23.60471 | -46.69678 | 367 m |
| `borba-gato` | Borba Gato | -23.633466 | -46.692867 | 26 m |
| `botujuru` | Botujuru | -23.235868 | -46.767605 | 2283 m |
| `bras` | Brás | -23.547858 | -46.61592 | 140 m |
| `braz-cubas` | Braz Cubas | -23.53626 | -46.225164 | 493 m |
| `bresser-mooca` | Bresser-Mooca | -23.546504 | -46.60693 | 59 m |
| `brigadeiro` | Brigadeiro | -23.568589 | -46.647763 | 38 m |
| `brooklin` | Brooklin | -23.626802 | -46.688128 | 44 m |
| `brooklin-paulista` | Brooklin Paulista | -23.629539 | -46.673607 | 907 m |
| `butanta` | Butantã | -23.5719 | -46.70809 | 24 m |
| `caieiras` | Caieiras | -23.366149 | -46.751653 | 952 m |
| `calmon-viana` | Calmon Viana | -23.525445 | -46.332771 | 417 m |
| `camilo-haddad` | Camilo Haddad | -23.59554 | -46.537576 | 1847 m |
| `campo-belo` | Campo Belo | -23.618574 | -46.682314 | 54 m |
| `campo-limpo` | Campo Limpo | -23.649287 | -46.758948 | 50 m |
| `campo-limpo-paulista` | Campo Limpo Paulista | -23.20669 | -46.785421 | 149 m |
| `capao-redondo` | Capão Redondo | -23.659169 | -46.768001 | 91 m |
| `capuava` | Capuava | -23.658271 | -46.490002 | 1390 m |
| `carandiru` | Carandiru | -23.509176 | -46.624987 | 21 m |
| `carapicuiba` | Carapicuíba | -23.518537 | -46.835277 | 526 m |
| `carrao` | Carrão | -23.537887 | -46.564262 | 14 m |
| `ceasa` | Ceasa | -23.53749 | -46.742528 | 160 m |
| `celso-daniel-santo-andre` | Prefeito Celso Daniel - Santo André | -23.652104 | -46.52818 | 645 m |
| `chacara-klabin` | Chácara Klabin | -23.592681 | -46.630681 | 151 m |
| `chucri-zaidan` | Chucri Zaidan | -23.613984 | -46.695561 | 829 m |
| `cidade-jardim` | Cidade Jardim | -23.585239 | -46.691183 | 347 m |
| `cidade-universitaria` | Cidade Universitária | -23.557597 | -46.711874 | 178 m |
| `clinicas` | Clínicas | -23.554051 | -46.670884 | 40 m |
| `comandante-sampaio` | Comandante Sampaio | -23.525746 | -46.795705 | 824 m |
| `comendador-ermelino` | Comendador Ermelino | -23.485115 | -46.482288 | 547 m |
| `conceicao` | Conceição | -23.635011 | -46.641295 | 68 m |
| `consolacao` | Consolação | -23.557117 | -46.661433 | 124 m |
| `corinthians-itaquera` | Corinthians-Itaquera | -23.542299 | -46.471207 | 30 m |
| `dom-bosco` | Dom Bosco | -23.541767 | -46.448131 | 534 m |
| `domingos-de-moraes` | Domingos de Moraes | -23.518787 | -46.721672 | 575 m |
| `engenheiro-cardoso` | Engenheiro Cardoso | -23.535202 | -46.928673 | 137 m |
| `engenheiro-goulart` | Engenheiro Goulart | -23.498095 | -46.519895 | 495 m |
| `engenheiro-manoel-feio` | Engenheiro Manoel Feio | -23.479227 | -46.367778 | 1437 m |
| `estudantes` | Estudantes | -23.515383 | -46.18417 | 1446 m |
| `eucaliptos` | Eucaliptos | -23.609739 | -46.668531 | 99 m |
| `faria-lima` | Faria Lima | -23.566904 | -46.693424 | 23 m |
| `fazenda-da-juta` | Fazenda da Juta | -23.611818 | -46.48747 | 632 m |
| `ferraz-de-vasconcelos` | Ferraz de Vasconcelos | -23.540811 | -46.368376 | 212 m |
| `fradique-coutinho` | Fradique Coutinho | -23.566352 | -46.684086 | 13 m |
| `francisco-morato` | Francisco Morato | -23.282077 | -46.742446 | 287 m |
| `franco-da-rocha` | Franco da Rocha | -23.32979 | -46.726405 | 107 m |
| `freguesia-do-o` | Freguesia Do Ó | -23.501756 | -46.693714 | 333 m |
| `general-miguel-costa` | General Miguel Costa | -23.523457 | -46.815897 | 866 m |
| `giovanni-gronchi` | Giovanni Gronchi | -23.643939 | -46.734117 | 114 m |
| `grajau` | Grajaú | -23.736393 | -46.697 | 111 m |
| `granja-julieta` | Granja Julieta | -23.627533 | -46.712001 | 1013 m |
| `guaianases` | Guaianases | -23.542331 | -46.415701 | 80 m |
| `guapituba` | Guapituba | -23.692097 | -46.448723 | 953 m |
| `guarulhos-cecap` | Guarulhos-Cecap | -23.447412 | -46.493766 | 815 m |
| `guilhermina-esperanca` | Guilhermina-Esperança | -23.529305 | -46.51664 | 18 m |
| `hebraica-reboucas` | Hebraica - Rebouças | -23.573574 | -46.698645 | 416 m |
| `higienopolis-mackenzie` | Higienópolis-Mackenzie | -23.548703 | -46.652332 | 134 m |
| `hospital-sao-paulo` | Hospital São Paulo | -23.598523 | -46.64558 | 100 m |
| `imperatriz-leopoldina` | Imperatriz Leopoldina | -23.523724 | -46.737601 | 535 m |
| `ipiranga` | Ipiranga | -23.582486 | -46.596628 | 1065 m |
| `itaim-paulista` | Itaim Paulista | -23.493985 | -46.402162 | 393 m |
| `itapevi` | Itapevi | -23.545531 | -46.935256 | 358 m |
| `itaquaquecetuba` | Itaquaquecetuba | -23.486039 | -46.348016 | 232 m |
| `jabaquara` | Jabaquara | -23.646338 | -46.641046 | 100 m |
| `jandira` | Jandira | -23.527604 | -46.902373 | 93 m |
| `japao-liberdade` | Japão - Liberdade | -23.555229 | -46.635862 | 48 m |
| `jaragua` | Jaraguá | -23.455098 | -46.738874 | 703 m |
| `jardim-belval` | Jardim Belval | -23.514211 | -46.889319 | 287 m |
| `jardim-colonial` | Jardim Colonial | -23.599214 | -46.469065 | 524 m |
| `jardim-helena-vila-mara` | Jardim Helena - Vila Mara | -23.492686 | -46.421472 | 967 m |
| `jardim-planalto` | Jardim Planalto | -23.606538 | -46.507614 | 1914 m |
| `jardim-romano` | Jardim Romano | -23.485026 | -46.38574 | 1062 m |
| `jardim-sao-paulo` | Jardim São Paulo - Ayrton Senna | -23.492403 | -46.61701 | 72 m |
| `jardim-silveira` | Jardim Silveira | -23.523495 | -46.893527 | 828 m |
| `joao-dias` | João Dias | -23.639923 | -46.723509 | 1095 m |
| `joao-paulo-i` | João Paulo I | -23.493626 | -46.691468 | 620 m |
| `jose-bonifacio` | José Bonifácio | -23.539123 | -46.431673 | 1107 m |
| `julio-prestes` | Júlio Prestes | -23.533217 | -46.640565 | 104 m |
| `jundiai` | Jundiaí | -23.195337 | -46.872349 | 1000 m |
| `jundiapeba` | Jundiapeba | -23.542728 | -46.258132 | 1079 m |
| `jurubatuba-senac` | Jurubatuba | -23.677304 | -46.702312 | 381 m |
| `juventus-mooca` | Moóca | -23.557799 | -46.608419 | 782 m |
| `lapa` | Lapa | -23.517712 | -46.70379 | 320 m |
| `lapa-linha-8` | Lapa | -23.519981 | -46.699179 | 1146 m |
| `largo-treze` | Largo Treze | -23.654458 | -46.710166 | 171 m |
| `luz` | Luz | -23.535389 | -46.634438 | 133 m |
| `marechal-deodoro` | Marechal Deodoro | -23.533981 | -46.655899 | 20 m |
| `maua` | Mauá | -23.66826 | -46.461554 | 63 m |
| `mendes-vila-natal` | Mendes - Vila Natal | -23.754244 | -46.70924 | 1672 m |
| `moema` | Moema | -23.603839 | -46.662194 | 28 m |
| `mogi-das-cruzes` | Mogi das Cruzes | -23.521489 | -46.197846 | 1017 m |
| `morumbi-cptm` | Morumbi | -23.621593 | -46.701643 | 219 m |
| `oratorio` | Oratório | -23.582102 | -46.561639 | 1299 m |
| `osasco` | Osasco | -23.527701 | -46.775923 | 34 m |
| `oscar-freire` | Oscar Freire | -23.560849 | -46.671985 | 88 m |
| `palmeiras-barra-funda` | Terminal Intermodal da Barra Funda | -23.525403 | -46.667351 | 15 m |
| `parada-inglesa` | Parada Inglesa | -23.487071 | -46.608842 | 193 m |
| `paraiso` | Paraíso | -23.575386 | -46.64096 | 59 m |
| `patriarca` | Patriarca • Vila Ré | -23.531046 | -46.501577 | 42 m |
| `paulista` | Paulista | -23.555269 | -46.662273 | 38 m |
| `pedro-ii` | Pedro II | -23.549699 | -46.625982 | 54 m |
| `penha` | Penha | -23.533495 | -46.542669 | 22 m |
| `perdizes` | Perdizes | -23.53208 | -46.676621 | 404 m |
| `perus` | Perus | -23.404922 | -46.753696 | 95 m |
| `pinheiros` | Pinheiros | -23.567249 | -46.701951 | 17 m |
| `piqueri` | Piqueri | -23.503115 | -46.714968 | 1087 m |
| `pirituba` | Pirituba | -23.48852 | -46.726066 | 156 m |
| `poa` | Poá | -23.525232 | -46.343257 | 416 m |
| `portuguesa-tiete` | Portuguesa - Tietê | -23.516205 | -46.625046 | 34 m |
| `praca-da-arvore` | Praça da Árvore | -23.610568 | -46.6379 | 11 m |
| `prefeito-saladino` | Prefeito Saladino | -23.638368 | -46.536699 | 849 m |
| `presidente-altino` | Presidente Altino | -23.531234 | -46.761743 | 37 m |
| `primavera-interlagos` | Primavera - Interlagos | -23.722867 | -46.691768 | 1076 m |
| `quitauna` | Quitaúna | -23.522717 | -46.807074 | 961 m |
| `republica` | República | -23.542957 | -46.643987 | 176 m |
| `ribeirao-pires` | Ribeirão Pires | -23.713977 | -46.414419 | 330 m |
| `rio-grande-da-serra` | Rio Grande da Serra | -23.743376 | -46.391799 | 635 m |
| `sacoma` | Sacomã | -23.601282 | -46.602555 | 62 m |
| `sagrado-coracao` | Sagrado Coração | -23.529137 | -46.917279 | 311 m |
| `santa-cecilia` | Santa Cecília | -23.539324 | -46.648957 | 39 m |
| `santa-cruz` | Santa Cruz | -23.599035 | -46.636675 | 35 m |
| `santa-marina` | Santa Marina | -23.514102 | -46.691658 | 418 m |
| `santa-rita` | Santa Rita | -23.544967 | -46.947479 | 1126 m |
| `santa-terezinha` | Santa Terezinha | -23.516618 | -46.847957 | 213 m |
| `santana` | Santana | -23.502561 | -46.62476 | 25 m |
| `santo-amaro` | Santo Amaro | -23.6563 | -46.719106 | 172 m |
| `santos-imigrantes` | Santos - Imigrantes | -23.595817 | -46.620894 | 320 m |
| `sao-bento` | São Bento | -23.544036 | -46.634317 | 73 m |
| `sao-caetano-do-sul` | São Caetano do Sul - Prefeito Walter Braido | -23.610062 | -46.570055 | 1119 m |
| `sao-joaquim` | São Joaquim | -23.561816 | -46.638657 | 39 m |
| `sao-judas` | São Judas | -23.625584 | -46.640817 | 35 m |
| `sao-lucas` | São Lucas | -23.588935 | -46.544635 | 2124 m |
| `sao-mateus` | São Mateus | -23.612319 | -46.477304 | 510 m |
| `sao-miguel-paulista` | São Miguel Paulista | -23.490514 | -46.443892 | 308 m |
| `sao-paulo-morumbi` | São Paulo – Morumbi | -23.586137 | -46.723912 | 97 m |
| `sapopemba` | Sapopemba | -23.614706 | -46.500831 | 1085 m |
| `saude` | Saúde | -23.618426 | -46.639204 | 27 m |
| `se` | Sé | -23.550443 | -46.633446 | 49 m |
| `sesc-pompeia` | Sesc-pompeia | -23.527248 | -46.683295 | 95 m |
| `socorro` | Socorro | -23.663262 | -46.710956 | 416 m |
| `sumare` | Santuário Nossa Senhora de Fátima - Sumaré | -23.551028 | -46.677587 | 56 m |
| `suzano` | Suzano | -23.534323 | -46.307992 | 1012 m |
| `tamanduatei` | Tamanduateí | -23.592782 | -46.589511 | 31 m |
| `tatuape` | Tatuapé | -23.540252 | -46.576642 | 22 m |
| `tiradentes` | Tiradentes | -23.530911 | -46.632538 | 96 m |
| `trianon-masp` | Trianon-Masp | -23.563312 | -46.654203 | 256 m |
| `tucuruvi` | Tucuruvi | -23.480075 | -46.60327 | 4 m |
| `usp-leste` | USP Leste | -23.485499 | -46.501059 | 217 m |
| `utinga` | Utinga | -23.626178 | -46.544063 | 1003 m |
| `varginha` | Varginha | -23.7702 | -46.711951 | 1737 m |
| `varzea-paulista` | Várzea Paulista | -23.208919 | -46.829279 | 523 m |
| `vereador-jose-diniz` | Vereador José Diniz | -23.622025 | -46.678934 | 452 m |
| `vergueiro` | Vergueiro | -23.568816 | -46.639921 | 39 m |
| `vila-aurora` | Vila Aurora | -23.437905 | -46.747269 | 1375 m |
| `vila-clarice` | Vila Clarice | -23.469605 | -46.744597 | 625 m |
| `vila-cordeiro` | Vila Cordeiro | -23.615565 | -46.688656 | 660 m |
| `vila-das-belezas` | Vila das Belezas | -23.640248 | -46.745769 | 424 m |
| `vila-madalena` | Vila Madalena | -23.546496 | -46.691124 | 40 m |
| `vila-mariana` | Vila Mariana | -23.589153 | -46.634664 | 18 m |
| `vila-matilde` | Vila Matilde | -23.531917 | -46.530873 | 24 m |
| `vila-olimpia` | Vila Olímpia | -23.593369 | -46.692732 | 75 m |
| `vila-prudente` | Vila Prudente | -23.584427 | -46.581938 | 63 m |
| `vila-sonia` | Vila Sônia - Professora Elizabeth Tenreiro | -23.593434 | -46.734809 | 696 m |
| `vila-tolstoi` | Vila Tolstói | -23.600835 | -46.527217 | 1943 m |
| `vila-uniao` | Vila União | -23.602965 | -46.515557 | 2292 m |
| `villa-lobos-jaguare` | Villa Lobos - Jaguaré | -23.545987 | -46.732853 | 312 m |
| `washington-luis` | Washington Luís | -23.634483 | -46.668348 | 595 m |

## Observações

- OSM: a coordenada é a do nó/área `railway=station`; sem ele, a média das `stop_position` da linha. Em estações grandes (Barra Funda, Luz, Brás) o OSM tem nós separados por operadora; o casamento pega o mais próximo que compartilha linha.
- `conferencia` em coords_reais.json mostra a distância até a mesma estação no GTFS SPTrans e no GeoSampa (PDE 2014): a mediana fica em dezenas de metros, então a incerteza das coordenadas reais é bem menor que os erros listados acima.
- Registros de integração do metro.json com várias linhas (ex.: `bras` L3/10/11/12, `palmeiras-barra-funda`, `luz`, `santo-amaro` L5/9, `pinheiros` L4/9) correspondem a 2 ou mais estações físicas no dataset (ex.: Brás do metrô x Brás da CPTM, ~250 m). O casamento usa a mais próxima; se o site desenhar cada linha passando pelo ponto da sua própria plataforma, consulte coords_reais.json por linha.
- `lapa` está como `planejada` (L20/L7) no metro.json, mas a Lapa da L7 opera; a Lapa da L8 é outro registro no dataset. `ipiranga` (L15/L10) foi casada com a Ipiranga da CPTM (1,1 km): a coordenada atual parece ser a da futura estação da L15.
- Estação Jundiaí: o dataset dá -23.195337, -46.872349; o valor de referência -23.1857, -46.8838 fica a ~1,6 km dele (centro da cidade, não a estação).
