"""Correções e casos especiais da liga de Singapura, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (temporada, nº) -> (texto
  da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo que a fonte não marca: chave (temporada, mandante, visitante) -> {"gm", "gv" (o
  placar dado), "campo" (o de campo), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- PLACAR_CORRIGE: placares da lista da RSSSF trocados pelo que fecha a tabela, com uma 2ª fonte (o transfermarkt).
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
- CAMPEAO: o campeão da lista da RSSSF trocado: temporada -> (campeão, motivo).
- VICE: o vice das temporadas sem a tabela inteira (a lista da RSSSF só tem o campeão): temporada -> (vice, motivo).
- REBAIXADOS, NAO_REBAIXADO, OBS_LINHA: a marca de rebaixado que a tabela não dá (ou dá a mais), com a prova
  (2º parecer da revisão, 30/12/2026).
- DATA_CORRIGE, NOTA_JOGO: datas da RSSSF trocadas pela do transfermarkt e do ogol; nota de um jogo.
- ARTILHEIRO_NOTA: a nota do artilheiro quando outra fonte dá outro número (D-253); ARTILHEIRO_LISTA: a 2ª fonte do
  artilheiro da soma, a Wikipédia en (D-324).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("1985", 1): (" 3.Singapore Armed Forces SA 18   9  1  8  25-25  38",
                  " 3.Singapore Armed Forces SA 18   9  1  8  25-25  28",
                  "o SAFSA com 38 pontos em 9 vitórias e 1 empate (3 pontos por vitória desde 1981): são 28 (9 x 3 + 1), "
                  "o que também o deixa entre o 2º (38) e o 4º (27), como está na tabela"),
    ("1994", 1): ("{Jun ?]", "[date ?]",
                  "a data do Jurong Town 0-3 Perth Kangaroos (\"{Jun ?]\", com chave) não era lida e o jogo ficava com a "
                  "data do anterior (11/06), com o Perth em dois jogos no dia: fica sem a data (junho de 1994)"),
    ("2001", 1): ("Clementi Khalsa        0-0 Tampines Rovers         \n[May 25]",
                  "Clementi Khalsa        0-0 Tampines Rovers         \n[date ?]",
                  "a 22ª rodada (de 08 a 10/08) traz o Gombak United 0-3 Home United e o Geylang United 2-1 Jurong em "
                  "\"[May 25]\", o dia dos jogos dos quatro na 11ª rodada (Home United 2-0 Gombak United e Jurong 3-2 "
                  "Geylang United): a data está errada e os dois ficam sem a data (agosto de 2001)"),
    ("2005", 1): ("[May 19}", "[May 19]",
                  "a data do Tampines Rovers 1-0 Young Lions e do Home United 0-1 SAFFC (11ª rodada, \"[May 19}\", com "
                  "chave) não era lida e os dois ficavam com a data do jogo anterior (18/05); o transfermarkt também dá "
                  "19/05 (ids 1150666 e 1150667; SGP1-006, 30/12/2026)"),
    ("2004", 1): ("Masrezwan Masturi 87\n[Aug 25]", "Masrezwan Masturi 87]\n[Aug 25]",
                  "o colchete dos autores do Tanjong Pagar United 3-3 Woodlands Wellington (24/08) não fecha e engolia a "
                  "data da linha de baixo"),
    ("2010", 1): ("Young Lions            1-1 Beijing Guoan          [abandoned at 1-1 in 88';\n"
                  "[Sep 8]                                            result stood; both clubs \n"
                  "Tampines Rovers        1-2 Etoile                  5 points deducted]",
                  "Young Lions            1-1 Beijing Guoan          [abandoned at 1-1 in 88'; result stood; both clubs "
                  "5 points deducted]\n[Sep 8]\nTampines Rovers        1-2 Etoile",
                  "a nota do Young Lions 1-1 Beijing Guoan (abandonado aos 88 minutos, \"result stood\", 5 pontos a menos "
                  "aos dois) vem partida em três linhas, ao lado da data e do jogo seguintes: o jogo ficava de fora como "
                  "abandonado"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {
    ("2020", "Tanjong Pagar United", "Geylang International"): {
        "gm": 0, "gv": 3, "campo": (0, 1), "data": "2020-11-04",
        "motivo": "a RSSSF dá o placar de campo (0-1) sem marcar o jogo dado; a matriz da Wikipédia dá 0-3, com a nota da "
                  "liga \"Tanjong Pagar United sanctioned for infringement of substitution regulations\" "
                  "(spl.sg/tanjong-pagar-sanctioned-geylang-3-0-awarded), e a tabela da Wikipédia conta o 0-3 (Geylang "
                  "18-22, Tanjong Pagar 14-33); a da RSSSF, o 0-1 (16-22 e 14-31)"},
}
JOGO_CORRIGE: dict = {}
# placares da lista da RSSSF trocados pelo que fecha a tabela (com uma 2ª fonte): (temporada, mandante, visitante,
# data) -> {"gm", "gv", "motivo"}
PLACAR_CORRIGE: dict = {
    ("2005", "Lion City Sailors", "Balestier Khalsa", "2005-05-31"): {
        "gm": 3, "gv": 3,
        "motivo": "a lista da RSSSF dá 3-2 (com 5 autores: Peres De Oliveira, Indra Sahdan Daud e Egmar Goncalves - Azhar "
                  "Jamil e Kengne Ludovick); o transfermarkt (rodada 12, 31/05/2005) dá 3-3, e a tabela da RSSSF e a da "
                  "Wikipédia contam o 3-3 (pendência de fonte de 26/12/2026): fica 3-3, sem os autores (falta um gol do "
                  "Balestier)"},
}
AWD_SEM_GOLS: set = set()
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
CAMPEAO: dict = {
    "1995": ("Geylang International",
             "decisão do Guilherme (23/12/2026): a lista da RSSSF dá o título às Singapore Lions (a seleção de Singapura, "
             "1ª da tabela), mas a seleção não podia ser campeã pelo regulamento (\"not entitled to the league's prize if "
             "they won the league\") e o título ficou com o Geylang International, 2º colocado (Wikipédia, \"FAS Premier "
             "League\", com o Straits Times de 11/03 e 02/10/1995)"),
}
VICE: dict = {
    "1975": ("Warriors", "a lista da RSSSF só tem o campeão; o vice SAFSA pela Wikipédia (\"Singapore National Football "
                         "League\", com o Straits Times de 13/04/1976)"),
    "1976": ("Farrer Park United", "a lista da RSSSF só tem o campeão; o vice pela Wikipédia (\"Singapore National "
                                   "Football League\", com o GIFFA e o Straits Times de 15/03/1977)"),
    "1977": ("Toa Payoh United", "a lista da RSSSF só tem o campeão; o vice pela Wikipédia (\"Singapore National Football "
                                 "League\", com o Straits Times de 12/08/1977)"),
    "1978": ("Tampines Rovers", "a lista da RSSSF só tem o campeão; o vice pela Wikipédia (\"Singapore National Football "
                                "League\", com o New Nation de 06/09/1978 e o Straits Times de 02/01/1979)"),
    "1980": ("Warriors", "a lista da RSSSF só tem o campeão; o vice SAFSA pela Wikipédia (\"Singapore National Football "
                         "League\", com o Straits Times de 18/08/1980, \"Rovers are NFL champions again\") e pela página "
                         "sing74 da RSSSF (ver a observação da temporada)"),
    "1981": ("Farrer Park United", "a lista da RSSSF só tem o campeão; o vice pela Wikipédia (\"Singapore National "
                                   "Football League\", com o Straits Times de 05/11/1981, \"Police's loss is F.Park's "
                                   "gain\")"),
    # D-286 (decisão do Guilherme, 30/12/2026; SGP1-004 e SGP1-005)
    "1987": ("Tampines Rovers", "decisão do Guilherme (D-286, 30/12/2026): o perdedor da final do mata-mata que decidiu o "
                                "título (Tiong Bahru 2-1 Tampines Rovers, Straits Times de 26/03/1987, pela Wikipédia en "
                                "\"Singapore Football League\"); a lista da Wikipédia dá o Police SA, 2º da primeira fase"),
    "1988": ("Balestier Khalsa", "decisão do Guilherme (D-286, 30/12/2026): o 2º da tabela final do fórum GIFFA "
                                 "(giffas.proboards.com/post/96545, \"The final Premier League table\"; Balestier United, o "
                                 "Balestier Khalsa), a mesma da lista da Wikipédia en, que cita o GIFFA"),
    "1990": ("Jurong FC", "decisão do Guilherme (D-286, 30/12/2026): o 2º da tabela do Straits Times de 31/03/1990 no fórum "
                          "GIFFA (giffas.proboards.com/post/96569; Jurong Town, 22 pontos, atrás do Geylang International "
                          "no saldo de gols), como a lista da Wikipédia en e o artigo do Jurong FC na en (\"finished second "
                          "in the Premier League with goal difference to Geylang United\"); a tabela não entra (o SAFSA "
                          "com 3-5-7 em 14 jogos: não fecha)"),
    "1993": ("Tanjong Pagar United", "a RSSSF dá só os dois primeiros (\"Top Final Table\": Geylang International, Tiong "
                                     "Bahru), como a tabela do Straits Times de 27/12/1993 no fórum GIFFA"),
    "1995": ("Singapore FA", "a seleção de Singapura (\"Singapore Lions\"), 1ª da tabela da RSSSF e fora da disputa do "
                             "título: fica em 2º, atrás do campeão; o 2º com direito ao título foi o Tiong Bahru (o "
                             "Tanjong Pagar United), 3º da tabela"),
}
# rebaixados que a tabela da RSSSF não marca (ou marca só "Relegation Playoff"), com a prova: (temporada, clube) ->
# nota. Cada um conferido com a temporada seguinte do pacote (o clube não está na 1ª divisão do ano seguinte).
# 2º parecer da revisão de 30/12/2026 (SGP1-001, SGP1-003, D-286)
REBAIXADOS: dict = {
    ("1976", "Jalan Besar"): "9º, saiu da 1ª divisão (a RSSSF não tem a página da temporada): não está na tabela de 1977 do "
                             "GIFFA (post 96550), em que entram o Changi United e o Sembawang, campeão e vice da Division "
                             "Two de 1976 (Wikipédia en, \"Singapore Football League\")",
    ("1976", "Jurong FC"): "10º e último, saiu da 1ª divisão: não está na tabela de 1977 do GIFFA (post 96550), em que entram "
                           "o Changi United e o Sembawang, campeão e vice da Division Two de 1976 (Wikipédia en, \"Singapore "
                           "Football League\"); o artigo do Jurong FC na en: \"relegated to Division Two till 1987\"",
    ("1979", "Cairnhill"): "9º, saiu da 1ª divisão (a tabela da RSSSF, sing79, não marca): não está na tabela de 1980 do "
                           "GIFFA (post 96579), em que entram o Tiong Bahru e o Mountbatten, 1º e 2º da Division 2 de 1979 "
                           "(RSSSF sing79 e Wikipédia en, \"Singapore Football League\")",
    ("1979", "Ponggol"): "10º e último, saiu da 1ª divisão (a tabela da RSSSF, sing79, não marca): não está na tabela de 1980 "
                         "do GIFFA (post 96579), em que entram o Tiong Bahru e o Mountbatten, 1º e 2º da Division 2 de 1979 "
                         "(RSSSF sing79 e Wikipédia en, \"Singapore Football League\")",
    ("1985", "Changi United"): "9º, saiu da 1ª divisão (a tabela da RSSSF, sing85, não marca): não está na de 1986 (RSSSF "
                               "sing86), em que entram o Changi CSC (Changi Constituency) e o Ayer Rajah Wanderers, "
                               "campeão e vice da Division Two de 1985 (Wikipédia en, \"Singapore Football League\")",
    ("1985", "South Avenue"): "10º e último, saiu da 1ª divisão (a tabela da RSSSF, sing85, não marca): não está na de 1986 "
                              "(RSSSF sing86), em que entram o Changi CSC (Changi Constituency) e o Ayer Rajah Wanderers, "
                              "campeão e vice da Division Two de 1985 (Wikipédia en, \"Singapore Football League\")",
    ("1988", "Tampines Rovers"): "8º e último da tabela do GIFFA (post 96545); o artigo do clube na Wikipédia en: \"Tampines "
                                 "Rovers were relegated to the second tier in 1988\" (D-286)",
    ("1991", "Jurong FC"): "perdeu a repescagem contra o Redhill Rangers, campeão da NFL Division 1 (RSSSF sing91: "
                           "\"Promotion/Relegation Playoff ... Promoted: Redhill Rangers / Relegated: Jurong Town\"; o artigo "
                           "do Jurong FC na Wikipédia en: \"In 1991, Jurong Town was relegated\"); a repescagem fica fora "
                           "da tabela",
}
# a observação da linha da classificação, sem mudar a situação: quem foi à repescagem e ficou, e quem saiu da 1ª
# divisão sem prova de rebaixamento (D-266, SGP1-003): (temporada, clube) -> nota
OBS_LINHA: dict = {
    ("1991", "Gibraltar Crescent"): "foi à repescagem (\"Relegation Playoff\") e ficou na 1ª divisão: a RSSSF dá só o "
                                    "Jurong Town rebaixado",
    ("1992", "Gombak United"): "o Redhill Rangers não está na 1ª divisão de 1993 (tabela do GIFFA, post 96608), em que entra "
                               "o Jurong Town, vice da NFL Division 1 de 1992 (Wikipédia en); o 8º (SAFSA) ficou e nenhuma "
                               "fonte diz se ele caiu ou perdeu uma repescagem: sem a marca de rebaixado (D-266, falta de "
                               "prova)",
    ("1994", "Tyrwhitt Soccerites"): "não está na 1ª divisão de 1995 (RSSSF sing95), em que entram a seleção (Singapore "
                                     "Lions) e o Tampines Rovers, campeão da NFL Division 1 de 1994; o 9º (Balestier "
                                     "United) ficou e nenhuma fonte diz se ele caiu ou saiu: sem a marca de rebaixado "
                                     "(D-266, falta de prova)",
    ("1994", "Jurong FC"): "não está na 1ª divisão de 1995 (RSSSF sing95), em que entram a seleção (Singapore Lions) e o "
                           "Tampines Rovers, campeão da NFL Division 1 de 1994; o 9º (Balestier United) ficou e nenhuma "
                           "fonte diz se ele caiu ou saiu: sem a marca de rebaixado (D-266, falta de prova)",
}
# marcados "Relegated" na tabela da RSSSF que ficaram na 1ª divisão: (temporada, clube) -> nota
NAO_REBAIXADO: dict = {
    ("1999", "Hougang United"): "a RSSSF dá o rebaixamento (\"Relegated\"), mas ele foi anulado (\"Marine Castle United's "
                                "relegation apparently annulled\"): o clube jogou a 1ª divisão de 2000 (SGP1-002)",
}
# datas da RSSSF trocadas pela do transfermarkt e do ogol (a RSSSF põe o jogo sob o cabeçalho do dia anterior):
# (temporada, mandante, visitante, data da RSSSF) -> (data, motivo). A data da RSSSF fica por dentro (data_ordem), para
# a ordem e os ids dos jogos. SGP1-006 (30/12/2026)
DATA_CORRIGE: dict = {
    ("2014", "Tanjong Pagar United", "Hougang United", "2014-02-26"): (
        "2014-02-27", "transfermarkt (id 2437872) e ogol (jogo 3345337)"),
    ("2019", "Geylang International", "Tampines Rovers", "2019-08-13"): (
        "2019-08-14", "transfermarkt (id 3236083) e ogol (jogo 6485430); a página da RSSSF repete o cabeçalho \"[Aug 13]\""),
    ("2019", "Lion City Sailors", "Balestier Khalsa", "2019-08-13"): (
        "2019-08-14", "transfermarkt (id 3236082) e ogol (jogo 6485431); a página da RSSSF repete o cabeçalho \"[Aug 13]\""),
    ("2022", "Geylang International", "Balestier Khalsa", "2022-08-20"): (
        "2022-08-21", "transfermarkt (id 3739402) e ogol (jogo 8524748); a página da RSSSF repete o cabeçalho \"[Aug 20]\""),
    ("2023", "Geylang International", "Balestier Khalsa", "2023-08-11"): (
        "2023-08-12", "transfermarkt (id 4016190) e ogol (jogo 9234996)"),
}
# a observação de um jogo (sem mudar nada nele): (temporada, mandante, visitante, data) -> nota
NOTA_JOGO: dict = {
    ("2005", "Tampines Rovers", "Young Lions", "2005-05-19"): "a data da página da RSSSF (\"[May 19}\", com chave) passou "
        "a ser lida (antes ficava 18/05, a do jogo anterior); o transfermarkt também dá 19/05 (id 1150666; SGP1-006)",
    ("2005", "Lion City Sailors", "Warriors", "2005-05-19"): "a data da página da RSSSF (\"[May 19}\", com chave) passou "
        "a ser lida (antes ficava 18/05, a do jogo anterior); o transfermarkt também dá 19/05 (id 1150667; SGP1-006)",
}
# nota do artilheiro quando o número de outra fonte não bate (D-253: fica a soma, que cobre 95% ou mais): temporada ->
# nota (SGP1-007, 30/12/2026)
ARTILHEIRO_NOTA: dict = {
    "2002": "a Wikipédia en dá 36, \"all domestic competitions\": o mesmo jogador, fica a soma, que cobre 95% (D-324, D-253)",
    "2003": "a Wikipédia en dá 37 (\"Top scorers\"; o infobox: \"37 - all domestic competitions\") e a lista \"Leading "
            "goalscorers\" da RSSSF também 37: o mesmo jogador, fica a soma, que cobre 95% (D-324, D-253); falta 1 dos 198 "
            "jogos (Warriors x Tampines Rovers, sem o Home United)",
}
# D-324 (02/01/2027, RC5-647): a 2ª fonte do artilheiro da soma (a soma só fica com uma lista que não seja a página dos
# jogos: a lista "Leading goalscorers" da RSSSF, quando os autores vêm da RSSSF, e a do transfermarkt, quando vêm do
# transfermarkt, são a mesma fonte): a tabela "Top scorers" do artigo da temporada na Wikipédia en
# (data/coleta/sgp-1/wikipedia/temporadas/<temporada>.txt), com o mesmo jogador e os mesmos gols: temporada -> (o nome
# na Wikipédia, os gols). O importar confere o nome e os gols no texto da tabela. 2002 e 2003 ficam em ARTILHEIRO_NOTA
# (o mesmo jogador, outro número: D-253). 2018: o infobox dá 18, a tabela 19.
ARTILHEIRO_LISTA: dict = {
    "2004": ("Egmar Goncalves", 30), "2005": ("Mirko Grabovac", 26), "2008": ("Aleksandar Duric", 28),
    "2010": ("Frédéric Mendy", 21), "2011": ("Mislav Karoglan", 33), "2012": ("Frédéric Mendy", 20),
    "2015": ("Rafael Ramazotti", 21), "2016": ("Rafael Ramazotti", 20), "2017": ("Tsubasa Sano", 26),
    "2018": ("Shuhei Hoshino", 19), "2019": ("Andrey Varankow", 21), "2021": ("Tomoyuki Doi", 19),
    "2022": ("Boris Kopitović", 35), "2023": ("Maxime Lestienne", 25), "2024/25": ("Tomoyuki Doi", 44),
    "2025/26": ("Shingo Nakano", 20),
}
# os pontos tirados na tabela, com o motivo: (temporada, clube) -> motivo
PUNICAO: dict = {
    ("2005", "Sinchi"): "RSSSF: \"3 points deducted for gross misconduct\"",
    ("2007", "Woodlands Wellington"): "RSSSF: \"6 points deducted for abandoning match on Sep 5\" (o Woodlands Wellington x "
                                      "Tampines Rovers, dado 0-2)",
    ("2010", "Young Lions"): "RSSSF: \"5 points deducted because of incidents in their match on Sep 7\" (o Young Lions 1-1 "
                             "Beijing Guoan Talent, abandonado aos 88 minutos)",
    ("2010", "Beijing Guoan Talent"): "RSSSF: \"5 points deducted because of incidents in their match on Sep 7\" (o Young "
                                      "Lions 1-1 Beijing Guoan Talent, abandonado aos 88 minutos)",
    ("2011", "Étoile FC"): "Wikipédia: \"deducted five points each for gross misconduct and bringing the game into "
                           "disrepute which led to their match on 23 May 2011 being called off before kick-off\" (o jogo com "
                           "o Hougang United)",
    ("2011", "Hougang United"): "Wikipédia: \"deducted five points each for gross misconduct and bringing the game into "
                                "disrepute which led to their match on 23 May 2011 being called off before kick-off\" (o "
                                "jogo com o Étoile FC)",
}
# os números da tabela da RSSSF que mudam com um jogo dado que ela não marca (AWD): a classificação fica com os
# corrigidos e o tabelas_publicadas.csv com os da RSSSF: temporada -> {clube: {campo: valor}}
TABELA_CORRIGE: dict = {
    "2020": {"Geylang International": {"gp": 18}, "Tanjong Pagar United": {"gc": 33}},
}
TABELA_RSSSF: dict = {
    "2020": "a tabela da RSSSF conta o Tanjong Pagar United 0-1 Geylang International (04/11) com o placar de campo; o "
            "jogo foi dado 0-3 ao Geylang (a matriz e a tabela da Wikipédia, com a nota da liga): a classificação fica "
            "com os gols do 0-3 (Geylang 18-22, Tanjong Pagar 14-33) e a tabela publicada, com os da RSSSF (16-22 e 14-31)",
    "2005": "os jogos da RSSSF dão o Home United (o Lion City Sailors) 3-2 Balestier Khalsa (31/05, com os 5 autores) e a "
            "tabela dela conta esse jogo como empate por 3-3 (o Home United com 14-4-9 e 62-44 na tabela e 15-3-9 e 62-43 "
            "nos jogos; o Balestier com 10-6-11 e 45-52 na tabela e 10-5-12 e 44-52 nos jogos), como a da Wikipédia; o "
            "transfermarkt (26/12/2026) dá 3-3: fica 3-3 (explicacoes.PLACAR_CORRIGE), e os jogos fecham a tabela",
    "2003": "o Singapore Armed Forces (o Warriors) x Tampines Rovers da 19ª rodada foi adiado (\"p-p\", 13/08) e a RSSSF "
            "não dá o placar do jogo remarcado: ficam 197 dos 198 jogos (pela tabela da RSSSF, foi 1-3, a confirmar; em "
            "26/12/2026 sem fonte: o transfermarkt só tem a 1ª rodada de 2003, a Wikipédia não tem a matriz e o "
            "NewspaperSG barra a leitura automática)",
    "2008": "o ogol dá outro placar em 5 jogos (Tampines Rovers x Home United e Balestier Khalsa x Gombak United em 27/02, "
            "Geylang United x Home United em 01/07, Gombak United x Tampines Rovers em 29/08, Gombak United x Young Lions "
            "em 18/09): ficam os da RSSSF, que fecham a tabela dela e a da Wikipédia",
    "2009": "o ogol dá Singapore Armed Forces 1-1 Albirex Niigata (S) (23/09) e a RSSSF 2-1, que fecha a tabela dela e a da "
            "Wikipédia: fica a RSSSF",
    "2010": "o ogol dá outro placar em 4 jogos (Hougang United x Singapore Armed Forces em 08/06, Woodlands Wellington x "
            "Albirex Niigata (S) em 15/07, Singapore Armed Forces x Hougang United em 02/09, Singapore Armed Forces 5-2 "
            "Young Lions em 07/10, 0-1 no ogol): ficam os da RSSSF, que fecham a tabela dela e a da Wikipédia",
    "2011": "a RSSSF só tem a tabela: os 198 jogos são do ogol e fecham a tabela da RSSSF sem nenhuma diferença; a matriz da "
            "Wikipédia tem só dois dos três turnos; as datas do ogol (que às vezes grava o dia seguinte nos jogos da noite) "
            "conferidas com o transfermarkt em 26/12/2026: as 198 iguais",
    "2020/transfermarkt": "o transfermarkt dá outro placar em 3 jogos da 11ª rodada (17/11/2020): Albirex Niigata (S) "
                          "0-2 Balestier Khalsa, Hougang United 3-0 Lion City Sailors e Young Lions 1-0 Tampines Rovers; "
                          "ficam os da RSSSF (2-0, 1-3 e 1-3), iguais aos do ogol e da matriz da Wikipédia, e esses jogos "
                          "ficam sem os autores do transfermarkt",
    "2018": "o ogol dá Warriors 0-3 DPMM (15/09) e Balestier Khalsa 2-2 DPMM (29/09); a RSSSF, 1-2 e 0-0, que fecham a "
            "tabela dela e a da Wikipédia: fica a RSSSF",
    "2025/26": "o ogol repete o Albirex Niigata (S) 3-0 Young Lions de 16/05 e não tem o Albirex Niigata (S) 1-0 Young Lions "
               "de 04/05 (a RSSSF tem os dois, e a tabela dela e a da Wikipédia fecham com eles); o Hougang United 2-0 "
               "Young Lions de 30/01 foi dado 0-3 por escalação irregular (Gloire Amanda; a RSSSF, \"awarded 0-3\", e a "
               "Wikipédia)",
    "2001": "a tabela da Wikipédia dá ao Woodlands Wellington 27 jogos (3-5-19, 40-64); a da RSSSF, 33 (5-9-19, 40-64), "
            "que fecha com os jogos",
    "2016": "a tabela da Wikipédia dá ao Hougang United 35 gols pró; a da RSSSF, 33, que fecha com os jogos",
    "1984": "a RSSSF dá entre colchetes, como de outra fonte ([Sim 85]), outros gols para o Farrer Park United (37-16), o "
            "Tiong Bahru (24-19) e o Jubilee SA (12-35); ficam os da tabela",
    "1985": "a RSSSF anota \"total goal difference -5\" (a soma dos saldos da tabela não fecha em zero); ficam os números "
            "da tabela, com os 28 pontos do SAFSA (ver CONSERTA_TEXTO)",
    "1992": "a soma dos saldos da tabela da RSSSF dá -10: o Gibraltar Crescent e o Police SA têm os mesmos gols (21-45), e "
            "o Tyrwhitt Soccerites e o Redhill Rangers também (15-33), o que sugere linhas copiadas; sem outra fonte, ficam "
            "os números da tabela",
    "1994": "a RSSSF anota \"total goal difference +6\" (a soma dos saldos da tabela não fecha em zero); ficam os números "
            "da tabela",
}
