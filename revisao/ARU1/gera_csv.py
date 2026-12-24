"""Revisão do grupo de 24/12/2026: grava os achados das dez ligas (ARU1, BON1, SXM1, SMN1, TCA1, VIR1, BAH1, VGB1, AIA1, MSR1)
em <SCRATCH>/RC6/achados_<PREFIXO>.csv, no cabeçalho do docs/revisao/achados.csv.
Uso (raiz): python -I revisao/ARU1/gera_csv.py <SCRATCH>"""
import csv, os, sys

R = 'https://www.rsssf.org/'
W = 'https://en.wikipedia.org/wiki/'
CAB = ['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade',
       'quem_corrige', 'situacao']
CC = 'coleta-concacaf'
A = {}

A['ARU1'] = [
    ('aru-1', 'B rebaixados (repescagem)', '2009/10; 2011/12; 2013/14; 2022/23',
     'Brazil Juniors; Sportboys; Independiente Caravel; Caiquetio; SC United; Independiente Porto Caravel',
     'Sem a marca "rebaixado" (nenhum rebaixado em 2022/23; só o 10º nas outras): 2009/10 Brazil Juniors (8º) e Sportboys (9º); '
     '2011/12 Independiente Caravel (9º); 2013/14 Caiquetio (9º); 2022/23 SC United (9º) e Independiente Porto Caravel (10º). '
     'Nenhum deles joga a edição seguinte. É o defeito comum da repescagem ("Relegation Playoff"/Silver League), CUB1-002.',
     'aruba2010 l.359-364: "both SV Juventud Tanki Leendert and SV Sporting were promoted ... while SV Brazil Juniors and SV Sportboys '
     'were both relegated"; aruba2012: "(after promotion/relegation playoff in which SV Independiente Caravel were relegated)"; '
     'aruba2014: "SV Bubali and FC San Nicolas qualified for Division di Honor 2014/15" (o Caiquetio jogou e não ficou); aruba2023: '
     'Silver League Pool A, United 3º e Caravel 6º, "Bubali" e "Caiquetio" sobem; Wikipédia en 2022–23 "relegated: Caravel, United" '
     '(e a pap, "degradacion: Caravel, United (2022-23)"). A conferir na página (sem texto de rebaixamento): 2003/04 Riverplate '
     '(10º, 2 pontos) e 2005/06 Sportboys e Estudiantes (9º e 10º). Não são rebaixados: 2016/17 Caravel (desistiu) e La Fama '
     '(ficou), 2024/25 SC United (desistiu), 2023/24 Santa Fe (desistiu) | SUGESTÃO: marcar os 6 como rebaixados, com a observação '
     '"rebaixado na repescagem com a 2ª divisão (RSSSF arubaAAAA)"; o REBAIXADOS_OUTRAS_FONTES aceita um nome por temporada e precisa '
     'virar lista (2009/10 e 2022/23 têm dois); no comum, ler a seção "Promotion/Relegation Playoff" (resultado em texto) antes de '
     'qualquer liga nova; fonte: ' + R + 'tablesa/aruba2010.html ; ' + R + 'tablesa/aruba2012.html ; ' + R + 'tablesa/aruba2014.html ; '
     + R + 'tablesa/aruba2023.html ; ' + W + '2022%E2%80%9323_Aruban_Division_di_Honor ; mexer em: coleta/aru-1/explicacoes.py '
     '(REBAIXADOS_OUTRAS_FONTES) e coleta/aru-1/importar.py (l.219-224); comum: coleta/comum-concacaf/classificacao_comum.py '
     '(rebaixados_do_ano)',
     R + 'tablesa/aruba2010.html ; ' + R + 'tablesa/aruba2023.html ; ' + W + '2022%E2%80%9323_Aruban_Division_di_Honor',
     'alta', CC, 'aberto'),
    ('aru-1', 'B classificação (ajuste de pontos)', '2002', 'Estrella (Aruba); Independiente Caravel; Dakota',
     '4º Estrella 10 jogos 2-5-3 e 35 pontos (ajuste +24); 5º Caravel 2-4-4 e 32 (+22); 6º Dakota 2-4-4 e 22 (+12), com a nota '
     '"punição/bônus de pontos (tabela publicada)".',
     'aruba02, "Semifinal Phase - Final Table": a coluna de pontos repete a da fase regular (RCA 47, Nacional 33, Britannia 27, '
     'Estrella 35, Caravel 32, Dakota 22, os mesmos números da tabela de 18 jogos); não há punição nem bônus. Com 3 pontos por '
     'vitória a fase semifinal dá Estrella 11, Caravel 10 e Dakota 10 | SUGESTÃO: pontos 11, 10 e 10, ajuste 0, e a observação "a '
     'página repete na fase semifinal os pontos da fase regular"; nada de "punição/bônus" quando a diferença é dessa ordem; fonte: '
     + R + 'tablesa/aruba02.html ; mexer em: coleta/aru-1/importar.py (COMPLETA_COM de 2002 e o cálculo de ajuste_pontos da tabela '
     'publicada)', R + 'tablesa/aruba02.html', 'media', CC, 'aberto'),
    ('aru-1; smn-1', 'E homônimos (D-35)', '1933/34 a 2025/26', 'Riverplate; Sportboys; Pan Am',
     'Nomes que, sem acento, caixa e espaço (D-35), são iguais aos de clubes de outro país: "Riverplate" (Aruba) = "River Plate" '
     '(Argentina, no banco); "Sportboys" (Aruba) = "Sport Boys" (Peru, no banco); "Pan Am" (Aruba, 1933/34) = "Panam" (Saint-Martin, '
     'smn-1 1970).',
     'D-35 (nome único comparado sem acento, caixa e pontuação; o escudo sai da mesma chave): o Riverplate pegaria o escudo e a '
     'cor do River Plate, e o painel juntaria os dois na tela do clube (como o Nautico do Suriname) | SUGESTÃO: "Riverplate (Aruba)", '
     '"Sportboys (Aruba)", "Pan Am (Aruba)" (e "Panam (Saint-Martin)" na smn-1, SMN1-002); fonte: docs/revisao/decisoes-guilherme.md '
     '(D-35); revisao/ARU1/homonimos.txt; mexer em: coleta/aru-1/clubes_aru.py',
     'revisao/ARU1/homonimos.py', 'media', CC, 'aberto'),
    ('aru-1', 'B classificação (ajuste de pontos)', '1951; 1953/54', 'San Nicolas Juniors; Hollandia (Aruba); Volharding (Aruba)',
     '1953/54 San Nicolas Juniors 2-1-15, 0 pontos, ajuste -5; todos os ajustes com a nota genérica "punição/bônus de pontos (tabela '
     'publicada)".',
     'aruba53: "10.San Nicolas Juniors ... 0 [-10]" e "withdrew from the league before their last match (after failing to honour four '
     'earlier fixtures)"; aruba51: "Hollandia and Volharding had all their points deducted for abandoning matches" | SUGESTÃO: '
     'ajuste -10 (como a página; os pontos ficam 0) e o motivo da página na observação; fonte: ' + R + 'tablesa/aruba53.html ; '
     + R + 'tablesa/aruba51.html ; mexer em: coleta/aru-1/explicacoes.py (EXPLICACOES por linha) e importar.py',
     R + 'tablesa/aruba53.html', 'baixa', CC, 'aberto'),
    ('aru-1', 'A edições (anos)', '2000', 'Deportivo Nacional (Aruba); Dakota',
     'Edição 2000 com ano_fim 2000; a final (3 jogos Nacional x Dakota) está em 06, 10 e 17/03/2001, fora dos anos da edição.',
     'aruba00: "First Leg [Mar 6, 2001] ... Deportivo Nacional champions 2000 (2000/01)" | SUGESTÃO: ano_fim 2001 (o rótulo "2000" '
     'fica, como a lista); fonte: ' + R + 'tablesa/aruba00.html ; mexer em: coleta/aru-1/edicoes.py',
     R + 'tablesa/aruba00.html', 'baixa', CC, 'aberto'),
    ('aru-1', 'A campeões', '1960 a 2025/26; 2020/21', '',
     '64 títulos de 1960 a 2025/26 e 2019/20 abandonado; 2020/21 fora (Torneo AVB 2021, não oficial).',
     'Wikipédia en (lista de 1960 a 2025–26) e fr: 64 de 64 iguais. A en conta 2020–21 (Nacional) como o 60º título, mas a fonte '
     'dela é a própria aruba2021, que diz "not an official championship", e a pap diz "2021: campeonato no oficial": fica fora, como '
     'no escopo A. De 1930/31 a 1959 (Escudo Rodger, 24 títulos) só a RSSSF tem a lista; a pap dá outros anos para o R.C.A. (1944, '
     '1958), sem fonte. Vices só na RSSSF (nas edições com tabela, o vice é o 2º).',
     W + 'Aruban_Division_di_Honor ; https://fr.wikipedia.org/wiki/Championnat_d%27Aruba_de_football ; '
     'https://pap.wikipedia.org/wiki/Division_di_Honor_(Aruba) ; ' + R + 'tablesa/arubachamp.html', 'baixa', CC, 'nao-e-erro'),
]

A['BON1'] = [
    ('bon-1', 'A campeões', '1960/61 a 2024/25; 2025/26', '',
     '51 títulos e 2019/20 abandonado; fora os torneios de transição (2000/01, 2002/03, 2005/06) e a 2025/26.',
     'Wikipédia en, fr e pap: 48 de 48 iguais nas edições que as três têm (só o rótulo muda: fr "1977-1978" = 1978, en "1991–92" = '
     '1992). As três contam os torneios de transição; a RSSSF não ("no official championships", e a fr marca 2005-06 "non '
     'officiel"): fica como no escopo A. 2025/26: a en dá o Vespo e a pap o Atlétiko Flamingo, mas a bonaire2026 (23/08/2026) diz '
     '"league suspended" no meio da Eredivisie: fica fora até uma fonte fechar a temporada. O Atlétiko Flamingo foi fundado em 2008 '
     '(infobox da en), o que confirma a separação do Flamingo antigo.',
     W + 'Bonaire_League ; https://fr.wikipedia.org/wiki/Championnat_de_Bonaire_de_football ; https://pap.wikipedia.org/wiki/Liga_Boneiru ; '
     + R + 'tablesb/bonaire2026.html ; ' + W + 'SV_Atl%C3%A9tiko_Flamingo', 'baixa', CC, 'nao-e-erro'),
    ('bon-1', 'C jogos (ogol, fonte nova)', '2014; 2016/17 a 2022', '',
     '346 jogos do pacote casados com o ogol.',
     'ogol (cache da coleta, só usado para escudos): 340 de 346 placares iguais (2017/18, 2021 e 2022 todos). As 5 diferenças são de '
     '2014 e do ogol (Uruguay 10-0 Vespo, Juventus 18-0 Vespo, Vespo 15-0 Vitesse, contra 2-1, 2-0 e 3-0 da página e das '
     'tabelas). Saída em revisao/BON1/comparar_ogol.txt.', 'https://www.ogol.com.br/competicao/liga-bonaire/2861', 'baixa', CC,
     'nao-e-erro'),
]

A['SXM1'] = [
    ('sxm-1', 'E homônimos (D-35)', '2016/17 a 2022/23', 'Hot Spurs',
     '"Hot Spurs" sem o país.',
     'Sem espaço e caixa (D-35) é igual ao "Hotspurs" de Gana (gha-1, no banco); por isso o da vin-1 virou "Hotspurs (São Vicente)" | '
     'SUGESTÃO: "Hot Spurs (Sint Maarten)"; fonte: revisao/SXM1/homonimos.txt; mexer em: coleta/sxm-1/clubes_sxm.py',
     'revisao/ARU1/homonimos.py', 'media', CC, 'aberto'),
    ('sxm-1; smn-1', 'E clubes (o mesmo cadastro em dois pacotes)', '1970; 1975/76', 'Antillian Racing Club; Shell (Sint Maarten)',
     'O A.R.C. e o Shell têm um cadastro só nas duas ligas (mesmo nome, país SXM), mas a cidade é "Cul de Sac" na smn-1 e vazia '
     'na sxm-1.',
     'stmaartenchamp: "A.R.C. competed there between 1970 and (at least) 1973, hosting their matches in Cul de Sac" | SUGESTÃO: '
     '"Cul de Sac" nos dois clubes.csv (o carregador fica com o que vier primeiro); fonte: ' + R + 'tabless/stmaartenchamp.html ; '
     'mexer em: coleta/sxm-1/clubes_sxm.py', R + 'tabless/stmaartenchamp.html', 'baixa', CC, 'aberto'),
    ('sxm-1', 'E escudos (nome do ogol)', '2016/17', 'Veendam (Sint Maarten)',
     'clubes.csv sem o nome do ogol do Veendam.',
     'ogol 2016/17 (edição 125620): "Veendam FC" tem 16 jogos com as mesmas datas, adversários e placares do Veendam (Sint Maarten) '
     '| SUGESTÃO: acrescentar "ogol:Veendam FC:2016" aos nomes_fonte (escudo); fonte: data/cache/ogol-sxm-1/125620.json; mexer em: '
     'coleta/sxm-1/clubes_sxm.py (nomes do ogol, 81bd364e)', 'https://www.ogol.com.br/edicao/smsa-soccer-league-2017/125620',
     'baixa', CC, 'aberto'),
    ('sxm-1', 'A campeões', '1975/76 a 2025/26; 2001; 2004', '',
     '14 títulos; 2001 com o campeão desconhecido; 2004 não entra.',
     'Wikipédia en: 13 de 14 iguais (2006–07: a en dá C&D, a RSSSF e a nl dão D&P Connection, como o pacote); nl: 7 de 7. As duas '
     'dão 2001 Sporting Club e 2004 Juventus, mas o Sporting Club venceu o "Club Tournament Saint Martin/Sint Maarten" (stmaarten01, '
     'clube do lado francês) e o Juventus é o Juventus de Saint-Martin, campeão de Saint-Martin 2003/04 (Wikipédia en, 2004 CFU Club '
     'Championship): o pacote está certo. 2005 e 2005/06 aparecem separados na en e na nl: ficam, como no escopo.',
     W + 'Sint_Maarten_Premier_League ; https://nl.wikipedia.org/wiki/Kampioenschap_van_Sint_Maarten ; ' + W + '2004_CFU_Club_Championship ; '
     + R + 'tabless/stmaarten01.html', 'baixa', CC, 'nao-e-erro'),
    ('sxm-1; smn-1', 'E clubes de Saint-Martin na sxm-1 e países novos', '1970; 1975/76', 'Antillian Racing Club; Shell; Flamingo (Saint-Martin)',
     'A.R.C. e Shell: um cadastro cada, o mesmo nas duas ligas. Flamingo (Saint-Martin) de 1975/76: cadastro à parte do FC Flamingo da '
     'smn-1. paises.csv igual nos dois pacotes (SXM Sint Maarten e SMN Saint-Martin, CONCACAF).',
     'Nenhuma fonte liga o Flamingo de 1975/76 ao FC Flamingo da smn-1 (que aparece de 2008/09 em diante): separado, como no caso Pas '
     'Hamedan; o nome leva o país pela regra dos homônimos. Os dois países não estão no banco e não têm bandeira em painel/bandeiras/ '
     '(é do agente 1).', 'revisao/ARU1/homonimos.py', 'baixa', CC, 'nao-e-erro'),
    ('sxm-1', 'C jogos (ogol, fonte nova)', '2016/17 a 2021/22', '',
     '190 jogos casados com o ogol.',
     'ogol (cache da coleta): 190 de 190 placares e datas iguais (2016/17, 2020/21, 2021/22 e 2 de 2018/19); 16 jogos de 2016/17 só '
     'casam pelo nome do ogol que falta (SXM1-003). Saída em revisao/SXM1/comparar_ogol.txt.',
     'https://www.ogol.com.br/competicao/campeonato-de-sao-martinho-paises-baixos/2998', 'baixa', CC, 'nao-e-erro'),
]

A['SMN1'] = [
    ('smn-1', 'A campeões (edição abandonada)', '2018/19', 'Junior Stars',
     '2018/19 sem campeão (abandonada); a observação cita "according to some sources Junior were declared champions".',
     'Le Pélican (03/12/2019, sobre a Sxm Unity Champions League): "Les équipes engagées Saint-Martin : Junior Stars (Champion '
     '2018/2019)"; a Wikipédia en lista o Junior Stars em 2018–19 com essa referência; a RSSSF diz que algumas fontes dão o título '
     'ao Junior. Decisão SMN1-D1 | SUGESTÃO (se A): Junior Stars campeão declarado de 2018/19, sem vice (D-31 não se aplica: há '
     'campeão), observação "campeonato interrompido; campeão declarado (Le Pélican 03/12/2019)", como o Roaring Lions de 2021 na '
     'aia-1; fonte: http://www.lepelican-journal.com/saint-martin/sport/Sxm-Unity-Champions-League-une-nouvelle-competition-pour-promouvoir-le-foot-local-18087.html ; '
     + W + 'Saint-Martin_Senior_League ; mexer em: coleta/smn-1/edicoes.py (campeão da edição) e explicacoes.py',
     'http://www.lepelican-journal.com/saint-martin/sport/Sxm-Unity-Champions-League-une-nouvelle-competition-pour-promouvoir-le-foot-local-18087.html',
     'alta', CC, 'aberto'),
    ('smn-1', 'E homônimos (D-35)', '1970', 'Panam',
     '"Panam" sem o país.',
     'Sem espaço e caixa (D-35) é igual ao "Pan Am" de Aruba (aru-1, 1933/34) | SUGESTÃO: "Panam (Saint-Martin)" (e "Pan Am (Aruba)", '
     'ARU1-003); fonte: revisao/SMN1/homonimos.txt; mexer em: coleta/smn-1/clubes_smn.py', 'revisao/ARU1/homonimos.py',
     'media', CC, 'aberto'),
    ('smn-1', 'C jogos (jogo em dobro)', '2015/16', 'FC Concordia; Orléans Attackers',
     'FC Concordia x Orléans Attackers duas vezes em 19/03/2016, com o mesmo mando e o mesmo 3-0 (5ª rodada, 3-0; 10ª rodada, awd '
     '3-0). O teste comum (coleta/comum/testar_carga.py) TRAVA a carga por "jogo em dobro"; o teste da CONCACAF não olha isso.',
     'frant2016 l.1040-1041 ("Round 5 ... [Mar 19] Concordia 3-0 Attackers") e l.1078-1079 ("Round 10 [Mar 19] Concordia awd '
     'Attackers [awarded 3-0, Attackers forfeited]"); os dois com o Concordia em casa num turno e returno: provavelmente a página '
     'repete o jogo da 10ª rodada na 5ª. A tabela final conta os dois | SUGESTÃO: confirmar com outra fonte (ogol 2015/16 tem só 1 '
     'jogo); até lá, manter com a observação "a página lista o jogo em duas rodadas" e pôr a exceção na trava; fonte: '
     + R + 'tablesf/frant2016.html ; mexer em: coleta/smn-1/explicacoes.py (EXPLICACOES) e coleta/comum/testar_carga.py (exceção)',
     R + 'tablesf/frant2016.html', 'baixa', CC, 'aberto'),
    ('smn-1', 'A campeões', '1970/71 a 2024/25', '',
     '52 títulos; 1970 e 2018/19 sem campeão.',
     'Wikipédia en: 52 de 52 iguais (com imprensa em 2021–22, faxinfo, e globalsportsarchive); fr: 30 de 30 (1970/71 a 1999/00); a '
     'CFU 2004 confirma o Juventus de Saint-Martin campeão de 2003/04. A diferença é 2018/19 (SMN1-001).',
     W + 'Saint-Martin_Senior_League ; https://fr.wikipedia.org/wiki/Championnat_de_Saint-Martin_de_football ; ' + W + '2004_CFU_Club_Championship',
     'baixa', CC, 'nao-e-erro'),
    ('smn-1', 'C jogos (ogol, fonte nova)', '2013/14; 2015/16; 2016/17; 2020/21', '',
     '117 jogos casados com o ogol.',
     'ogol: 2016/17 42 de 42 e 2020/21 29 de 30 iguais (1 sem placar no ogol); 2013/14 só 31 de 44, com datas do ogol de outro mês e '
     '19 sem par: o ogol de 2013/14 não serve (o pacote segue a frant2014, conferida à mão em 6 jogos). Saída em revisao/SMN1/comparar_ogol.txt.',
     'https://www.ogol.com.br/competicao/liga-sao-martinho-franca/2869', 'baixa', CC, 'nao-e-erro'),
]

A['TCA1'] = [
    ('tca-1', 'E clubes (identidade e nome do ogol)', '2018 a 2025/26', 'Academy Eagles; Academy Eagles (2018)',
     'O clube "Academy Eagles" (AFC Academy/Academy Jaguars) leva os títulos de 2023/24 e 2025/26; o júnior de 2018 a 2019/20 é '
     '"Academy Eagles (2018)". O nome do ogol "Academy Eagles" está nos dois cadastros (clubes.csv: ogol:Academy Eagles:2017-2025 e '
     'ogol:Academy Eagles:2018).',
     'ogol: em 2018 e 2019 há dois clubes, "AFC Academy" (id 62325, o campeão de 2010 a 2019) e "Academy Eagles" (id 224537, novo em '
     '2018); de 2021/22 em diante só o 224537 joga. A RSSSF conta junto ("8 Academy Eagles (includes AFC Academy, Academy Jaguars)", '
     'citada em coleta/tca-1/clubes_tca.py) e a Wikipédia en também (8 títulos). Decisão TCA1-D1 | SUGESTÃO: (B, como está) tirar '
     '"ogol:Academy Eagles:2018" do júnior ou do principal, para o escudo não ir aos dois; (A) passar 2021/22 a 2025/26 para o '
     '"Academy Eagles (2018)"; fonte: data/cache/ogol-tca-1/120832.json, 141640.json, 181741.json; ' + R + 'tablest/turkscaicoschamp.html ; '
     'mexer em: coleta/tca-1/clubes_tca.py', 'https://www.ogol.com.br/edicao/liga-ilhas-turcas-e-caicos-2021-22/181741',
     'media', CC, 'aberto'),
    ('tca-1', 'C jogos (jogo em dobro)', '2012', 'HAB FC; SWA Sharks FC',
     'HAB FC x SWA Sharks FC e SWA Sharks FC x HAB FC no mesmo 07/04/2012, os dois awd 0-3/3-0. O teste comum '
     '(coleta/comum/testar_carga.py) TRAVA a carga ("jogo em dobro").',
     'turkscaicos2012: "both matches between HAB and SWA Sharks FC were to be played at Apr 7 over one half of 45 minutes each ... HAB '
     'could not field a team and forfeited both fixtures": os dois jogos existem | SUGESTÃO: manter os dois, com a observação da '
     'página, e a exceção na trava (os dois mandos); fonte: ' + R + 'tablest/turkscaicos2012.html ; mexer em: coleta/comum/testar_carga.py '
     '(travas) e coleta/tca-1/explicacoes.py', R + 'tablest/turkscaicos2012.html', 'baixa', CC, 'aberto'),
    ('tca-1', 'E escudos (nome do ogol)', '2012; 2017', 'HAB FC; Teachers FC; Small World United FC',
     'clubes.csv sem os nomes do ogol "Hab" e "Pedagogue" (2012) e "Small World" (2017).',
     'ogol 2012 (48642): "Hab" e "Pedagogue" têm 7 jogos cada, iguais aos do HAB FC e do Teachers FC (Pedagogue FC na página); ogol '
     '2017 (103586): "Small World" tem 6 jogos, 4 casados com o Small World United FC, mesmas datas e placares | SUGESTÃO: acrescentar '
     'os três aos nomes_fonte; fonte: data/cache/ogol-tca-1/48642.json e 103586.json; mexer em: coleta/tca-1/clubes_tca.py',
     'https://www.ogol.com.br/edicao/wiv-provo-premier-league-2011-12/48642', 'baixa', CC, 'aberto'),
    ('tca-1', 'A campeões e identidades', '1999 a 2025/26', 'Tropic All Stars; Caribbean All Stars FC; PWC Athletic',
     '27 títulos; Tropic All Stars e Caribbean All Stars separados; PWC Athletic = KPMG United.',
     'Wikipédia en: 27 de 27 iguais. A tabela da en liga o "Caribbean All Stars" ao artigo "Tropic All Stars", mas o artigo não fala '
     'do Caribbean: sem prova, ficam separados. O artigo "KPMG United FC" diz "renamed PWC Athletic in 2006": confirma a identidade.',
     W + 'Provo_Premier_League ; ' + W + 'Tropic_All_Stars ; ' + W + 'KPMG_United_FC', 'baixa', CC, 'nao-e-erro'),
    ('tca-1', 'C jogos (ogol, fonte nova)', '2010/11 a 2025/26', '',
     '397 jogos casados com o ogol.',
     'ogol: 375 de 397 placares iguais. As diferenças: 2010/11, o ogol põe os jogos de janeiro de 2011 em janeiro de 2010 e o par '
     'casa errado (os placares batem com a data certa); 2025/26, 7 (3 com 0-0 do ogol, placar não lançado); 1 por edição nas outras. '
     'O pacote segue a página. Saída em revisao/TCA1/comparar_ogol.txt.', 'https://www.ogol.com.br/', 'baixa', CC, 'nao-e-erro'),
]

A['VIR1'] = [
    ('vir-1', 'D artilheiros', '2008/09; 2013/14; 2015/16; 2018/19',
     'Brian Charlery (New Vibes); Carlton Daniel (Helenites); Alanje Rogers (Raymix); Trevol Smith (Haitian Victory); Amon Bascome (United We Stand)',
     'artilheiros.csv: 2008/09 Charlery 3, 2013/14 Daniel 2, 2015/16 Rogers e Smith 3, todos "contagem dos gols com autor"; 2018/19 '
     'Bascome 30 ("Topscorer" da RSSSF).',
     'As três primeiras edições têm 4 jogos (ou 2) da fase nacional: a contagem não é o artilheiro do campeonato e é uma fonte só '
     '(D-75; regra do PAN1-007: contagem só com 10 jogos ou mais; LCA1-003, VIN1-007). 2018/19: a Wikipédia en (2018–19 U.S. Virgin '
     'Islands Premier League) deixa "top_goalscorer" em branco: uma fonte só | SUGESTÃO: tirar as 4 linhas da contagem; 2018/19 só '
     'com uma 2ª fonte; fonte: ' + W + '2018%E2%80%9319_U.S._Virgin_Islands_Premier_League ; mexer em: coleta/vir-1/importar.py (l.413-431, '
     'artilheiros pela contagem)', R + 'tablesu/usamaagdchamp.html', 'media', CC, 'aberto'),
    ('vir-1', 'A edições (temporada incerta)', '1997/98', 'MI Roc Masters; Helenites',
     'Edição 1997/98 (campeão MI Roc Masters, vice Helenites), sem dizer que a temporada é incerta.',
     'usamaagdchamp: "1  1997/98?   MI Roc Masters   Helenites" (com interrogação); a Wikipédia en põe o título em 1998–99 e dá '
     '1997–98 como "not played" | SUGESTÃO: manter 1997/98 (a lista), com a observação "a lista marca a temporada com ?; a '
     'Wikipédia en dá 1998/99"; fonte: ' + R + 'tablesu/usamaagdchamp.html ; ' + W + 'USVISF_Premier_League ; mexer em: coleta/vir-1/edicoes.py',
     W + 'USVISF_Premier_League', 'baixa', CC, 'aberto'),
    ('vir-1', 'A campeões e vices; B tabela 2018/19', '1997/98 a 2025', '',
     '18 títulos com o vice e 2019/20 abandonado.',
     'Wikipédia en (USVISF Premier League): 18 de 18 campeões e vices iguais, menos a temporada do 1º título (VIR1-002); a en cita '
     'a RSSSF (mesma linhagem). Tabela de 2018/19 igual à da en em 5 de 8 linhas; as outras 3 são nome (Prankton United) e o W.O. '
     'Rovers x Raymix, que o pacote grava sem placar e a classificação conta com os 3 gols da página. Identidades (Positive Vibes '
     'Victory, Haitian Stars x Haitian Victory): sem fonte nova.', W + 'USVISF_Premier_League', 'baixa', CC, 'nao-e-erro'),
]

A['BAH1'] = [
    ('bah-1', 'D artilheiros', '2000/01', 'B. Monestone (Abacom United); K. Davies (Cavalier FC); L. Havven (Cavalier FC)',
     'artilheiros.csv de 2000/01: os três autores da final (1 gol cada), "contagem dos gols com autor".',
     'A edição 2000/01 é só a final (1 jogo): a contagem dá os autores do jogo, não um artilheiro, e é uma fonte só (D-75; regra do '
     'PAN1-007: contagem só com 10 jogos ou mais; LCA1-003) | SUGESTÃO: tirar as 3 linhas; a Wikipédia en tem artilheiros de 2008–09, '
     '2010–11 e 2022–23 a 2024–25, que entram só se outra fonte conferir; fonte: ' + W + 'BFA_Senior_League ; mexer em: '
     'coleta/bah-1/importar.py (l.434-452)', R + 'tablesb/bahama01.html', 'media', CC, 'aberto'),
    ('bah-1', 'E escudos (nome do ogol)', '2008/09', 'Caledonia FC',
     'clubes.csv sem o nome do ogol do Caledonia FC; o recado diz que nada liga o "Caledonia Celtic" do ogol ao Caledonia FC.',
     'ogol 2008/09 (edição 6301): o "Caledonia Celtic" tem 12 jogos, com as mesmas datas, adversários e placares dos 12 do Caledonia '
     'FC no pacote | SUGESTÃO: "ogol:Caledonia Celtic:2008" nos nomes_fonte do Caledonia FC; fonte: data/cache/ogol-bah-1/6301.json; '
     'mexer em: coleta/bah-1/clubes_bah.py', 'https://www.ogol.com.br/edicao/national-championship-2008-2009/6301', 'baixa', CC, 'aberto'),
    ('bah-1', 'A campeões e identidades', '1991/92 a 2025/26', 'United FC; University of the West Indies (Bahamas)',
     '26 títulos e 2020 abandonado; United FC = JS Johnson United = Britam United ("apparently" na RSSSF); UWI (Bahamas) à parte do '
     'UWI de Barbados e do University of the Bahamas.',
     'Wikipédia en: 26 de 26 iguais, com bahamasfa.com em 2015–16 e 2016–17 e o Nassau Guardian em 2017–18. A en liga "JS Johnson '
     'United" e "Britam United" ao artigo United F.C. (fundado em 1974): reforça a identidade. Tabelas de 2013/14 (pontos por jogo, '
     '"teams ranked on points per match ratio") e 2024/25 (Division 1 e 2 do playoff) iguais à ordem da página.',
     W + 'BFA_Senior_League ; ' + W + 'United_F.C._(The_Bahamas)', 'baixa', CC, 'nao-e-erro'),
    ('bah-1', 'C jogos (ogol, fonte nova)', '2008/09; 2011; 2011/12; 2017/18; 2022/23', '',
     '267 jogos casados com o ogol.',
     'ogol: 2017/18 45 de 45 (o ogol sem datas), 2022/23 90 de 90, 2008/09 30 de 30 (+12 do Caledonia, BAH1-002), 2011 40 de 42, '
     '2011/12 46 de 56 (7 adiados no ogol, 3 diferentes, de datas muito distantes). Saída em revisao/BAH1/comparar_ogol.txt.',
     'https://www.ogol.com.br/', 'baixa', CC, 'nao-e-erro'),
]

A['VGB1'] = [
    ('vgb-1', 'E clubes (ilha)', '2009/10 a 2025/26', 'Wolues FC',
     'Wolues FC com a ilha em branco (a página de 2009/10 diz "[from Tortola]", a lista diz Virgin Gorda).',
     'Wikipédia en (Wolues FC): "club based in Road Town" (Tortola) | SUGESTÃO: ilha Tortola, cidade Road Town (duas fontes contra '
     'uma); se é o antigo VP Wolves continua sem fonte; fonte: ' + W + 'Wolues_FC ; ' + R + 'tablesb/brmaagd09.html ; mexer em: '
     'coleta/vgb-1/clubes_vgb.py', W + 'Wolues_FC', 'baixa', CC, 'aberto'),
    ('vgb-1', 'E escudos (nome do ogol)', '2022/23', 'Positive FC',
     'clubes.csv sem o nome do ogol "Rhe Vibe CT105" (o recado: "seria o Positive FC só por eliminação").',
     'ogol 2022/23 (edição 184127): o "Rhe Vibe CT105" tem 17 jogos com as mesmas datas, adversários e placares do Positive FC | '
     'SUGESTÃO: "ogol:Rhe Vibe CT105:2022" nos nomes_fonte do Positive FC; fonte: data/cache/ogol-vgb-1/184127.json; mexer em: '
     'coleta/vgb-1/clubes_vgb.py', 'https://www.ogol.com.br/edicao/bvifa-national-league-2022-23/184127', 'baixa', CC, 'aberto'),
    ('vgb-1', 'A campeões; B rebaixados de 2012/13', '2009/10 a 2025/26', '',
     '16 títulos; 6 rebaixados em 2012/13.',
     'Wikipédia en: 16 de 16 iguais; a final de 2012/13 (Islanders 3-2 One Love) bate com o Virgin Islands News Online citado pela '
     'en. Os 6 rebaixados de 2012/13 são os da página ("bottom-3 of both groups relegated").',
     W + 'BVIFA_National_Football_League ; ' + R + 'tablesb/brmaagd2013.html', 'baixa', CC, 'nao-e-erro'),
    ('vgb-1', 'C jogos (ogol, fonte nova)', '2017/18 a 2025/26', '',
     '612 jogos casados com o ogol.',
     'ogol: 600 de 612 placares iguais (2017/18, 2019/20, 2021, 2021/22 e 2022/23 todos). Das 9 diferenças, 5 são 0-0 do ogol sem '
     'placar lançado e 4 (2024/25 e 2025/26) não têm 3ª fonte; o pacote segue a página (brmaagd2025 l.124-244). Em 2024/25 e 2025/26 '
     'o ogol troca o mando em 52 jogos. Saída em revisao/VGB1/comparar_ogol.txt.', 'https://www.ogol.com.br/', 'baixa', CC, 'nao-e-erro'),
]

A['AIA1'] = [
    ('aia-1', 'A pontuação da edição', '1998/99; 2000/01', '',
     'edicoes.csv só com pontos_vitoria (5 em 2000/01, 3 em 1998/99); o empate valendo 3 (2000/01) e 2 ou 1 (1998/99) só na '
     'observação.',
     'aia-1 recado: "2000/01 5-3-0"; "1998/99 3-2-1 (empate com gols 2, 0-0 1)". A smn-1 e a glp-1 já têm as colunas pontos_empate e '
     'pontos_derrota | SUGESTÃO: pontos_empate 3 em 2000/01 (2 em 1998/99, com a nota do 0-0); fonte: ' + R + 'tablesa/anguilla01.html ; '
     'mexer em: coleta/aia-1/edicoes.py e importar.py', R + 'tablesa/anguillachamp.html', 'baixa', CC, 'aberto'),
    ('aia-1', 'D artilheiros', '2010/11', 'Glenville Allen (Kicks United)',
     'artilheiro de 2010/11 só pela RSSSF ("Topscorer").',
     'D-75: artilheiro só com duas fontes que se conferem; a Wikipédia en não dá o número de 2010/11 | SUGESTÃO: tirar até haver 2ª '
     'fonte (ou nota "uma fonte"); fonte: ' + R + 'tablesa/anguilla2011.html ; mexer em: coleta/aia-1/importar.py (artilheiros)',
     R + 'tablesa/anguilla2011.html', 'baixa', CC, 'aberto'),
    ('aia-1', 'A campeões e identidades; B tabelas', '1997/98 a 2026', 'Spartans International; ALHCS Spartans',
     '26 títulos; 2019 sem campeão; 1997/98 e 2004 do Spartans International, separado do ALHCS Spartans.',
     'Wikipédia en: 24 de 26 com o mesmo nome. 1997/98 e 2004: a en dá ao "ALHCS Spartan FC", mas o artigo dele diz que é a academia '
     'da escola, na categoria "fundados em 2014": a separação está certa. 2019: a lista da en dá Kicks United sem fonte, e a página '
     '"2019 AFA Senior Male League" não tem campeão: fica sem campeão. Tabelas de 2020 e 2022 iguais à en (21 de 21 linhas).',
     W + 'AFA_Senior_Male_League ; ' + W + 'ALHCS_Spartan_FC ; ' + W + '2019_AFA_Senior_Male_League', 'baixa', CC, 'nao-e-erro'),
]

A['MSR1'] = [
    ('msr-1', 'D artilheiros', '2001; 2002/03', 'Ottley Laborde (Royal Montserrat Police Force)',
     'artilheiro de 2001 (21) e 2002/03 (8) só pela RSSSF.',
     'D-75: a Wikipédia en (Montserrat Championship, "Topscorers") dá os mesmos dois, mas cita montserrat00 e montserrat02 da RSSSF: é '
     'a mesma fonte | SUGESTÃO: tirar até haver 2ª fonte (ou nota "uma fonte"); fonte: ' + W + 'Montserrat_Championship ; mexer em: '
     'coleta/msr-1/importar.py (artilheiros)', W + 'Montserrat_Championship', 'baixa', CC, 'aberto'),
    ('msr-1', 'A campeões', '1974 a 2016', 'Police (Montserrat); Royal Montserrat Police Force',
     '8 títulos e 1996/97 abandonado.',
     'Wikipédia en: 9 de 9 iguais (1996–97 "abandoned"), mas ela cita a RSSSF (mesma linhagem); a outra fonte da en (keltia.ch) é de '
     'escudos. Police (1974) x Royal Montserrat Police Force: sem fonte nova, ficam separados como a RSSSF conta.',
     W + 'Montserrat_Championship', 'baixa', CC, 'nao-e-erro'),
]

if __name__ == '__main__':
    pasta = os.path.join(sys.argv[1], 'RC6')
    for pref, linhas in A.items():
        with open(os.path.join(pasta, f'achados_{pref}.csv'), 'w', encoding='utf-8', newline='') as f:
            w = csv.writer(f)
            w.writerow(CAB)
            for i, l in enumerate(linhas, 1):
                w.writerow([f'{pref}-{i:03d}', *l])
        print(pref, len(linhas))
