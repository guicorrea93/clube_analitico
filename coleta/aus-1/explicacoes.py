"""Correções e casos especiais da liga australiana, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo: chave (temporada, mandante, visitante) -> {"gm", "gv" (o placar dado), "campo"
  (o de campo, quando o ogol tem outro), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada.
- NOTA_DATAS e NOTA_MATRIZ (pendências de fonte de 25/12/2026): as datas do ogol sem 3ª fonte (AUS1-019) e os placares
  que diferem da matriz de resultados da Wikipédia en, por temporada.
"""
from __future__ import annotations

CONSERTA_TEXTO = {
    ("1999/00", 1): ("Major Semifinal [Jun 4]", "Preliminary Final [Jun 4]",
                     "a RSSSF (aus00) chama de \"Major Semifinal\" o Wollongong x Carlton de 04/06/2000: o Wollongong tinha "
                     "perdido a semifinal maior para o Perth Glory (1-0 e 0-2) e o Carlton vencido a menor; é a Preliminary "
                     "Final"),
    ("1999/00", 2): ("Grand Final [Perth, Jun 11;", "Grand Final [Jun 11, Perth;",
                     "com a cidade antes da data (\"[Perth, Jun 11\"), a data da Grand Final não era lida e o jogo ficava "
                     "com a da Preliminary Final"),
    ("2002/03", 1): ('Round 25\n[Feb 12]\nSouth Melbourne     1-0 Brisbane Strikers\n[Feb 7]\nAdelaide Force      2-1 Wollongong Wolves  \nNewcastle United    1-2 Football Kingz      \nNorthern Spirit     2-1 Marconi Stallions  \n[Feb 8]\nPerth Glory         3-1 Melbourne Knights  \n[Feb 9]',
                     'Round 25\n[Mar 12]\nSouth Melbourne     1-0 Brisbane Strikers\n[Mar 7]\nAdelaide Force      2-1 Wollongong Wolves  \nNewcastle United    1-2 Football Kingz      \nNorthern Spirit     2-1 Marconi Stallions  \n[Mar 8]\nPerth Glory         3-1 Melbourne Knights  \n[Mar 9]',
                     "a RSSSF (aus03) dá a rodada 25 em fevereiro ([Feb 7], [Feb 8], [Feb 9], [Feb 12]), entre a rodada 24 "
                     "(28/02 a 02/03) e a 26: é março (com fevereiro, 5 clubes ficavam com 2 jogos no mesmo dia)"),
    # revisão de 16/12/2026 (AUS1-006): na aushist o nome vem colado no número de jogos ("Wollongong Makedonia26") e a
    # linha era lida como "3 jogos e 9 pontos"; o ozfootball (tabela de 1990/91) dá 26 jogos, 3-9-14, 23-53, 15 pontos
    ("1990/91", 1): ("14. Wollongong Makedonia26     3", "14. Wollongong Makedonia 26     3",
                     "na aushist o nome do 14º vem colado no número de jogos (\"Wollongong Makedonia26\"); com o espaço, a linha "
                     "é a do ozfootball (26 jogos, 3-9-14, 23-53, 15 pontos; AUS1-006)"),
    # revisão de 16/12/2026 (AUS1-017): 1983, os jogos do pacote (ogol), a tabela do ozfootball e a da Wikipédia en dão
    # APIA 43-36 e West Adelaide 25-37; a RSSSF (aus1983) escreve 42 e 36: três contra um
    ("1983", 1): (" 8. APIA Leichhardt          30  11  6 13  42-36  39", " 8. APIA Leichhardt          30  11  6 13  43-36  39",
                  "a RSSSF dá o APIA com 42 gols pró; os jogos (ogol), o ozfootball e a Wikipédia en dão 43 (AUS1-017)"),
    ("1983", 2): ("13. West Adelaide Hellas     30   7 12 11  25-36  33", "13. West Adelaide Hellas     30   7 12 11  25-37  33",
                  "a RSSSF dá o West Adelaide com 36 gols contra; os jogos (ogol), o ozfootball e a Wikipédia en dão 37 "
                  "(AUS1-017)"),
}
# Erros de digitação das páginas de resultados do ozfootball (fonte da D-124), consertados antes da leitura: chave
# (temporada, nº) -> (texto, texto corrigido, motivo). O placar consertado é o único que fecha a tabela da RSSSF dos dois
# clubes (o resto dos jogos deles já fecha).
CONSERTA_OZ = {
    ("1979", 1): ("3\n-\n!\nWest Adelaide", "3\n-\n1\nWest Adelaide",
                  "o ozfootball escreve \"3 - !\" no Heidelberg United x West Adelaide de 08/07/1979; com 3-1 as linhas dos dois "
                  "na tabela da RSSSF fecham (Heidelberg 44-30, West Adelaide 28-31)"),
    ("1987", 1): ("Sunday September 13 1987Referee: Don Campbell", "Sunday September 13 1987\nReferee: Don Campbell",
                  "a data vem colada no árbitro no Sunshine George Cross 2-2 Marconi de 13/09/1987 (rodada 22): o jogo não era "
                  "lido"),
    ("1989/90", 1): ("Tuesday Decemver 26 1989", "Tuesday December 26 1989",
                     "\"Decemver\" no Preston Makedonia 3-0 Adelaide City de 26/12/1989: o jogo não era lido"),
    ("1990/91", 1): ("Sunday March 3 1991\nSt. George Stadium, Rockdale, Sydney\nReferee: Gary Power\nAttendance: 8,120\nSydney Olympic",
                     "SEM DATA\nSydney Olympic",
                     "o Sydney Olympic 0-1 Parramatta (rodada 22, adiado: vem depois dos jogos de 13/03 e 27/03) está com a data "
                     "03/03/1991, mas nesse dia os dois jogaram em Melbourne (Sunshine 0-3 Sydney Olympic e Heidelberg 2-1 "
                     "Parramatta): entra sem data"),
    ("1991/92", 1): ("Goals: Wade 19, Taliadoros 82\nHeidelberg United", "Goals: Wade 19, Taliadoros 82\nSEM DATA\nHeidelberg United",
                     "o Heidelberg United 2-1 Brisbane United está sem a linha da data e do estádio (entre dois jogos de 05/01/1992); "
                     "entra sem data; com ele as linhas dos dois na tabela da RSSSF fecham"),
    ("1993/94", 1): ("1\n-\n`\nParramatta Eagles", "1\n-\n1\nParramatta Eagles",
                     "o ozfootball escreve \"1 - `\" no Newcastle Breakers x Parramatta Eagles de 18/02/1994; com 1-1 as linhas dos "
                     "dois na tabela da RSSSF fecham (Breakers 30-47, Parramatta 27-29)"),
}
# RC5-312 (revisão de 26/12/2026): o ozfootball repete no lado de um clube a linha de gols do adversário (o mesmo jogador e
# minuto nos dois lados). Chave (temporada, data, mandante, visitante) -> (clube do lado copiado, prova). Os gols repetidos
# no lado copiado ficam sem autor e sem minuto (a contagem do lado é a do placar); o jogador está na escalação do outro clube.
OZ_GOLS_COPIADOS = {
    ("1984", "1984-03-18", "South Melbourne", "Footscray JUST"):
        ("Footscray JUST", "Charlie Egan e John Yzendoorn estão na escalação do South Melbourne; no Footscray JUST a página "
                           "repete também o técnico do South Melbourne (Len McKendry)"),
    ("1992/93", "1992-12-06", "Eastern Pride", "Parramatta FC"):
        ("Parramatta FC", "Gary McMullen está na escalação do Morwell Falcons (Eastern Pride)"),
    ("1993/94", "1994-03-27", "Melbourne Knights", "Eastern Pride"):
        ("Eastern Pride", "Vlado Vanis está na escalação do Melbourne Knights"),
}
# RC5-346 (revisão de 29/12/2026): jogador com 2 amarelos da ESPN e sem vermelho (ou 1 amarelo e 1 vermelho), conferido
# numa 2ª fonte. (data, mandante, visitante, jogador do pacote) -> (o que fazer, motivo). "tira": sai o amarelo do minuto
# dado (é repetição ou é de outro jogador; a 2ª fonte dá 1 amarelo só); "vermelho": entra o vermelho do 2º amarelo no
# minuto dado (minuto, acréscimo), como a ESPN dá a expulsão; "amarelo": entra o amarelo que falta, sem minuto. As páginas
# das 2ªs fontes ficam em data/cache/tm-aus-1/spielbericht_<id>.html e data/cache/cartoes-aus-1/.
CARTOES_CORRIGE = {
    ("2007-11-02", "Perth Glory", "Wellington Phoenix", "Richard Johnson"):
        (("tira", 81, None), "o relato do jogo do ultimatenzsoccer.com dá 1 amarelo de Richard Johnson, aos 78, e nenhuma "
                             "expulsão: o amarelo aos 81 da ESPN sai"),
    ("2009-12-05", "Sydney FC", "North Queensland Fury", "Matthew Smith"):
        (("tira", 57, None), "o sfcstatistics.com (aos 54) e o transfermarkt dão 1 amarelo de Matthew Smith e nenhum vermelho: "
                             "o amarelo aos 57 da ESPN sai"),
    ("2010-01-22", "Perth Glory", "Wellington Phoenix", "Manny Muscat"):
        (("tira", 8, None), "o ultimatenzsoccer.com (aos 60) e o transfermarkt dão 1 amarelo de Manny Muscat e nenhum vermelho: "
                            "o amarelo aos 8 da ESPN sai (o ultimatenzsoccer.com dá aos 8 o de Tim Brown)"),
    ("2010-03-20", "Melbourne Victory", "Sydney FC", "Sebastian Ryall"):
        (("tira", 82, None), "o sfcstatistics.com e a Wikipédia en (2010 A-League Grand Final) dão 1 amarelo de Sebastian Ryall, "
                             "aos 26, e nenhum vermelho: o amarelo aos 82 da ESPN sai"),
    ("2010-08-29", "Melbourne City", "Perth Glory", "Matt Thompson"):
        (("tira", 52, None), "a ficha do jogo do perthglory.com.au (Srhoj 52, Thompson 82) e o transfermarkt dão 1 amarelo de "
                             "Matt Thompson e nenhum vermelho: o amarelo aos 52 da ESPN sai"),
    ("2012-02-11", "Newcastle Jets", "Melbourne City", "Curtis Good"):
        (("vermelho", 90, 4), "o transfermarkt dá a expulsão de Curtis Good pelo 2º amarelo (aos 90): entra o vermelho no "
                              "minuto do 2º amarelo da ESPN (90+4)"),
    ("2015-02-22", "Wellington Phoenix", "Newcastle Jets", "Edson Montano"):
        (("tira", 0, None), "o ultimatenzsoccer.com dá 1 amarelo de Edson Montano (aos 17) e nenhum vermelho (o transfermarkt "
                            "não dá cartão dele): o amarelo do minuto 0 da ESPN sai e fica o dos 13"),
    ("2007-01-20", "Brisbane Roar", "Sydney FC", "Ufuk Talay"):
        (("amarelo", None, None), "o sfcstatistics.com dá a expulsão de Ufuk Talay pelo 2º amarelo (amarelos aos 14 e aos 81); a "
                                  "ESPN dá amarelo aos 82 e vermelho aos 84: entra o 1º amarelo, sem minuto (o 14 só no "
                                  "sfcstatistics.com)"),
}
_LIONS = ("o ogol põe o \"Brisbane Roar\" na NSL de {t}, mas o Roar só nasceu em 2004 (A-League); a tabela da RSSSF tem o "
          "Brisbane Lions (o Queensland Lions de hoje, que segue existindo à parte do Roar)")
_FURY = ("o ogol põe o \"North Queensland Thunder\" na A-League de {t}; quem jogou foi o North Queensland Fury (2009-2011, "
         "tabela da RSSSF)")
OGOL_CORRIGE = {(t, "Brisbane Roar"): {"clube": "Brisbane Lions", "motivo": _LIONS.format(t=t)}
                for t in ("1977", "1978", "1979", "1980", "1981", "1982", "1983")}
OGOL_CORRIGE.update({(t, "North Queensland Thunder"): {"clube": "North Queensland Fury", "motivo": _FURY.format(t=t)}
                     for t in ("2009/10", "2010/11")})
OGOL_CORRIGE[("1983", "Sydney FC")] = {"clube": "Hakoah Sydney City East", "motivo": "o ogol põe o \"Sydney FC\" (de 2004) na NSL "
                                       "de 1983; a tabela da RSSSF tem o Sydney City (o Hakoah Sydney City East de hoje)"}
# AUS1-012 (revisão de 16/12/2026), prova no ozfootball (Results de 1979, 1985 e 1987) e na matriz da Wikipédia en (1987)
_TURNER = "jogo dado ao adversário: o South Melbourne usou um jogador sem condição (Tony Turner; ozfootball 1979)"
AWD: dict = {
    ("1979", "Newcastle KB United", "South Melbourne"): {"gm": 3, "gv": 0, "campo": (2, 1), "motivo": _TURNER},
    ("1979", "South Melbourne", "Sydney Olympic"): {"gm": 0, "gv": 3, "campo": (1, 0), "motivo": _TURNER},
    ("1979", "Heidelberg United", "South Melbourne"): {"gm": 3, "gv": 0, "campo": (2, 2), "motivo": _TURNER},
    ("1987", "Heidelberg United", "Footscray JUST"): {"gm": 0, "gv": 3, "campo": (3, 0), "motivo": "jogo dado ao Footscray JUST: o "
                                                      "Heidelberg usou um jogador sem registro (Scott Fraser; ozfootball 1987; a "
                                                      "matriz da Wikipédia en dá 0-3)"},
    ("1987", "APIA Leichhardt", "Melbourne Knights"): {"gm": 3, "gv": 0, "campo": (1, 1), "motivo": "jogo dado ao APIA: o Melbourne "
                                                       "Croatia usou um jogador sem registro (Matthew Tomas; ozfootball 1987)"},
    # 1985: "Points awarded to APIA Leichhardt" (de campo 4-0 para o Marconi): a tabela da RSSSF conta a vitória do APIA sem
    # os gols (Marconi 44-23, APIA 20-34): vitória sem gols (D-15), como o W.O.
    ("1985", "Marconi Stallions", "APIA Leichhardt"): {"esp": "wo_v", "gm": None, "gv": None, "campo": (4, 0),
                                                       "motivo": "pontos dados ao APIA: o Marconi usou um jogador suspenso (Tony "
                                                                 "Henderson; ozfootball 1985); a tabela da RSSSF conta a vitória "
                                                                 "do APIA sem os gols"},
}
# jogos do ogol com placar, mando ou data errados (chave: temporada, data no ogol, mandante, visitante)
# D-246 (26/12/2026): jogos da RSSSF com o dia marcado "?" ("[Mar 7?]", os adiados de 1999/00 e 2000/01). Fica o dia
# da página, com a nota; onde o ozfootball (página da rodada, "Played (dd/mm/aaaa)", mesmo par e placar) dá o dia, fica
# o dele. Chave (temporada, data lida, mandante, visitante) -> (dia do ozfootball ou None)
DATA_INCERTA = {
    ("1999/00", "2000-03-01", "Marconi Stallions", "Parramatta Power"): "2000-03-01",
    ("2000/01", "2001-03-07", "Wollongong Wolves", "Northern Spirit"): "2001-02-27",
    ("2000/01", "2001-03-14", "Brisbane Strikers", "South Melbourne"): "2001-03-04",
    ("2000/01", "2001-03-21", "Adelaide City", "Wollongong Wolves"): "2001-03-25",
    ("2000/01", "2001-04-18", "Eastern Pride", "Wollongong Wolves"): None,
}
# D-259 (29/12/2026): jogo suspenso e completado depois, do minuto em que parou: um jogo só, com o placar final e a data
# do início. 2022/23: o dérbi de Melbourne parou aos 22' (1-0, invasão de campo, 17/12/2022) e foi completado em
# 05/04/2023 (RSSSF aus2023: "abd ... [remaining 67']"; Wikipédia en: "resumed on 5 April 2023 from the 21st minute").
# O id segue a ordem pela data do complemento (a de antes). Chave (temporada, data do complemento, mandante,
# visitante) -> data do início
SUSPENSOS = {
    ("2022/23", "2023-04-05", "Melbourne City", "Melbourne Victory"): "2022-12-17",
}
# parecer da revisão de 26/12 (RC5-222), 1994/95: a página da rodada do ozfootball só dá os dias da rodada, mas o
# comentário do jogo diz o dia (D-245: o dia de outra fonte dentro do intervalo fica, com a nota). Chave (temporada,
# mandante, visitante) -> (dia, o comentário)
DIA_COMENTARIO = {
    ("1994/95", "Sydney United", "Adelaide City"): ("1994-10-30", "\"This was the televised game on Sunday\" (domingo, "
                                                    "30/10)"),
    ("1994/95", "Wollongong Wolves", "Sydney Olympic"): ("1995-01-13", "\"Friday the 13th was a very good day for the "
                                                         "Wolves\" (sexta, 13/01)"),
}
JOGO_CORRIGE: dict = {
    # AUS1-004: o ogol grava "0000-00-00"; o ozfootball (Results de 1983, rodada 20) dá 30/09/1983
    ("1983", "0000-00-00", "St George", "APIA Leichhardt"): {"data": "1983-09-30", "motivo": "o ogol não tem a data; a do "
                                                             "ozfootball (rodada 20, 30/09/1983)"},
    # AUS1-019: datas do ogol contra as do ozfootball, sem 3ª fonte: ficam as do ogol, com a divergência
    ("1981", "1981-06-17", "Marconi Stallions", "Newcastle KB United"): {"motivo": "o ozfootball dá 17/05/1981; sem 3ª fonte, "
                                                                         "fica a do ogol"},
    ("1981", "1981-08-26", "Marconi Stallions", "Blacktown City"): {"motivo": "o ozfootball dá 16/08/1981; sem 3ª fonte, fica a "
                                                                    "do ogol"},
    ("1982", "1982-03-23", "Canberra City", "Wollongong Wolves"): {"motivo": "o ozfootball dá 28/03/1982; sem 3ª fonte, fica a do "
                                                                   "ogol"},
    # AUS1-011: o ogol dá a data marcada antes do adiamento; a RSSSF (aus2022) e o transfermarkt dão 09/01/2022
    ("2021/22", "2021-12-22", "Melbourne City", "Western Sydney Wanderers"): {
        "data": "2022-01-09", "motivo": "o ogol dá 22/12/2021 (data marcada antes do adiamento); a RSSSF e o transfermarkt dão "
                                        "09/01/2022"},
}
# AUS1-011: jogos em que a data do ogol fica, contra a RSSSF (a regra do "dia seguinte" trocava): o transfermarkt
# (gesamtspielplan da temporada; revisao/AUS1/datas_rsssf_tm.txt) dá a mesma data do ogol. Chave: temporada, data no
# ogol, mandante, visitante
DATA_OGOL_FICA = {
    ("2010/11", "2010-08-08", "Gold Coast United", "Brisbane Roar"): "a RSSSF dá 07/08/2010",
    ("2013/14", "2014-01-18", "Wellington Phoenix", "Melbourne Victory"): "a RSSSF dá 19/01/2014",
    ("2021/22", "2022-02-08", "Newcastle Jets", "Melbourne City"): "a RSSSF dá 09/02/2022",
    ("2021/22", "2022-03-05", "Western United de Melbourne", "Newcastle Jets"): "a RSSSF dá 04/03/2022",
    ("2023/24", "2023-10-20", "Adelaide United", "Central Coast Mariners"): "a RSSSF dá 21/10/2023",
    ("2023/24", "2023-10-22", "Western Sydney Wanderers", "Wellington Phoenix"): "a RSSSF dá 21/10/2023",
    ("2023/24", "2023-10-22", "Perth Glory", "Newcastle Jets"): "a RSSSF dá 21/10/2023",
}
# jogos da RSSSF (fase final e temporadas sem o ogol) com dado errado: chave (temporada, data na RSSSF, mandante,
# visitante) -> os campos que mudam e o motivo
RSSSF_CORRIGE = {
    # parecer da revisão de 26/12 (AUS1-004): a RSSSF não dá a data; o ozfootball (Playoff.html de 1999/00) dá "1st leg
    # Played (21/05/2000) Brandon Park"
    ("1999/00", None, "Wollongong Wolves", "Perth Glory"): {"data": "2000-05-21", "motivo": "a RSSSF não dá a data; o "
                                                         "ozfootball dá 21/05/2000 (1st leg, Brandon Park)"},
    # AUS1-011: o ogol e a Wikipédia en dão 05/05/2019
    ("2018/19", "2019-05-04", "Adelaide United", "Melbourne City"): {"data": "2019-05-05", "motivo": "a RSSSF dá 04/05/2019; o "
                                                                    "ogol e a Wikipédia en dão 05/05/2019"},
}
# AUS1-029: os dois jogos dados de 2021/22 (só a RSSSF dizia "awarded"): o Sydney FC teve menos de três jogadores sub-23
# no banco e o resultado virou 3-0 para o adversário (APL; https://sydneyfc.com/news/sydney-fc-accept-apl-u23s-sanction/)
AWD_FONTE = {("2021/22", "Western United de Melbourne", "Sydney FC"): "Sydney FC com menos de 3 sub-23 no banco (APL; "
                                                                     "sydneyfc.com, \"Sydney FC accept APL U23s sanction\")",
             ("2021/22", "Sydney FC", "Melbourne City"): "Sydney FC com menos de 3 sub-23 no banco (APL; sydneyfc.com, \"Sydney "
                                                         "FC accept APL U23s sanction\")"}
# AUS1-010 e AUS1-014: o motivo de cada ponto a mais ou a menos na tabela (chave: temporada, clube)
_BONUS79 = "bônus de 1 ponto por vitória por 4 gols ou mais (regra de 1979; ozfootball e Wikipédia en)"
AJUSTE_MOTIVO = {
    ("1992/93", "Preston Lions"): "4 pontos tirados por punição disciplinar (briga de torcida; Wikipédia en: \"Preston Makedonia "
                                  "deducted 4 points for crowd disturbances\"; ozfootball)",
    ("2000/01", "Eastern Pride"): "perdeu todos os pontos por quebra de regulamento (RSSSF aus01: \"stripped of all their points "
                                  "following a breach of regulations\")",
    ("2006/07", "Sydney FC"): "3 pontos tirados por estourar o teto salarial (Wikipédia en: \"penalised three competition points "
                              "following round 18 due to salary cap breaches\")",
}
AJUSTE_MOTIVO.update({("1979", c): _BONUS79 for c in ("Marconi Stallions", "Heidelberg United", "Brisbane City", "Adelaide City",
                                                       "Hakoah Sydney City East", "West Adelaide", "Footscray JUST",
                                                       "South Melbourne", "Newcastle KB United", "Canberra City",
                                                       "St George", "APIA Leichhardt", "Brisbane Lions", "Sydney Olympic")})
# AUS1-007: rebaixados que a tabela não marca (prova: as linhas "Relegated:" da aushist da RSSSF e as notas das tabelas
# do ozfootball). Em 1988 a aushist põe também o Footscray, que jogou a 1989: fica sem a marca
REBAIXADOS = {
    "1979": ["Sydney Olympic"],   # ozfootball: "Sydney Olympic were relegated to the 1980 New South Wales State League"
    "1981": ["Blacktown City"],   # aushist "Relegated: Blacktown"; ozfootball
    "1984": ["Parramatta FC"],   # ozfootball: "Parramatta Eagles were relegated to the 1985 New South Wales State League"
    "1985": ["Penrith City"],   # ozfootball: "Penrith City were relegated to the 1986 New South Wales State League"
    "1989/90": ["West Adelaide", "Blacktown City"],   # aushist "Relegated: Blacktown and West Adelaide"; ozfootball
    "1990/91": ["Sunshine George Cross", "Wollongong United", "St George"],   # aushist "Relegated: Sunshine George Cross,
    #                                                                           Wollongong Makedonia and St. George"
    "1991/92": ["APIA Leichhardt"],   # ozfootball: "relegated ... after having financial issues"
    "1992/93": ["Preston Lions"],   # ozfootball: "Preston was relegated to the 1994 Victorian Mens Premier League"
    # RC5-602 (revisão de 02/01/2027): a reforma de 1987 (uma liga só, de 14 clubes) mandou 10 clubes às ligas estaduais;
    # ozfootball 1986 ("Newcastle Rosebud United, Wollongong City, Blacktown City, Canberra City Olympians, Canterbury
    # Marrickville & Inter Monaro relegated to the 1987 New South Wales State League First Division"; "Brisbane Lions &
    # Brisbane City relegated to the 1987 Queensland State League"; West Adelaide e Green Gully idem) e Wikipédia en 1986
    # (status R nos 10); nenhum deles está na 1987. O Hakoah Sydney City East ficou na liga e desistiu depois da 1ª rodada
    # de 1987 (ozfootball e Wikipédia en 1987): sem a marca
    "1986": ["Newcastle Rosebud United", "Wollongong Wolves", "Blacktown City", "Canberra City", "Canterbury-Marrickville",
             "Inter Monaro", "Brisbane Lions", "Brisbane City", "West Adelaide", "Green Gully"],
}
# 02/01/2027: o rebaixamento conferido edição a edição (RSSSF aushist, ozfootball e Wikipédia en da temporada): a prova
# de cada edição, na observação da linha. 1993/94: o Newcastle Breakers sai da lista (era só o ozfootball, "relegated due
# to financial issues"; a RSSSF aus94 e a Wikipédia en 1994-95 dizem que desistiu, e ele voltou em 1995/96): ver SAIDAS
REBAIXADOS_PROVA = {
    "1979": "rebaixado (ozfootball; Wikipédia en 1979)",
    "1981": "rebaixado (RSSSF aushist e ozfootball)",
    "1984": "rebaixado (ozfootball; Wikipédia en 1984)",
    "1985": "rebaixado (ozfootball; Wikipédia en 1985)",
    "1986": "rebaixado: a NSL de 1987 voltou a uma liga só, de 14 clubes (Wikipédia en 1986 e 1987; ozfootball 1986)",
    "1989/90": "rebaixado (RSSSF aushist e ozfootball)",
    "1990/91": "rebaixado (RSSSF aushist e ozfootball)",
    "1991/92": "rebaixado (ozfootball: \"after having financial issues\"; Wikipédia en 1991-92)",
    "1992/93": "rebaixado (ozfootball; Wikipédia en 1992-93)",
}
# AUS1-008 e AUS1-025: clubes que saem da liga (ou mudam no meio dela) sem ser pela tabela, com a prova
SAIDAS = {
    "1978": "o Western Suburbs se juntou ao APIA Leichhardt depois da temporada (ozfootball: \"Western Suburbs amalgamated with "
            "APIA Leichhardt\")",
    "1984": "o Newcastle KB United jogou as 7 primeiras rodadas e o Adamstown Rosebud assumiu o time, que seguiu como Newcastle "
            "Rosebud United (ozfootball, tabela de 1984; Wikipédia en Newcastle KB United); a linha e os jogos ficam com o "
            "Rosebud (D-29 e B)",
    "1986": "a NSL de 1987 voltou a uma liga só, de 14 clubes (Wikipédia en 1987: \"returned to a single league of fourteen "
            "teams\"): 10 clubes foram rebaixados às ligas estaduais (ozfootball 1986; Wikipédia en 1986): Newcastle Rosebud "
            "United, Wollongong Wolves, Blacktown City, Canberra City, Canterbury-Marrickville, Inter Monaro, Brisbane Lions, "
            "Brisbane City, West Adelaide e Green Gully; o Hakoah Sydney City East ficou e desistiu depois da 1ª rodada de 1987 "
            "(o jogo foi anulado; ozfootball e Wikipédia en 1987)",
    "1993/94": "o Newcastle Breakers desistiu da liga depois da temporada, por dificuldades financeiras (RSSSF aus94: \"Newcastle "
               "Breakers withdrew after the season\"; Wikipédia en 1994-95: \"withdrew from the competition citing financial "
               "difficulties\"; o ozfootball diz \"relegated due to financial issues\"), e voltou em 1995/96: sem a marca de "
               "rebaixado",
    "1994/95": "Parramatta FC, Brunswick Zebras (Melbourne SC) e Heidelberg United foram excluídos da liga depois da temporada "
               "(Wikipédia en 1995-96: \"Parramatta Eagles, Melbourne SC and Heidelberg United were excluded from the national "
               "league\")",
    "1996/97": "o Collingwood Warriors desistiu depois da temporada (RSSSF aus97: \"Collingwood Warriors withdrew after the "
               "season\")",
    "1998/99": "o West Adelaide desistiu depois da temporada (RSSSF aus99: \"West Adelaide Sharks withdrew after the season\")",
    "1999/00": "os Newcastle Breakers foram desfeitos: a Soccer Australia cassou a licença (Wikipédia en Newcastle Jets); o "
               "Newcastle United de 2000/01 é outro clube (D-126 a)",
    "2000/01": "saíram depois da temporada o Canberra Cosmos (excluído; RSSSF aus01) e o Eastern Pride (rebaixado e desfeito; "
               "Wikipédia en Falcons 2000 SC); o Carlton desistiu no meio dela",
    "2002/03": "o Adelaide City saiu da liga depois da temporada (Wikipédia en Adelaide City FC)",
    "2006/07": "o New Zealand Knights perdeu a licença depois da temporada (Wikipédia en New Zealand Knights FC)",
    "2010/11": "o North Queensland Fury foi tirado da liga em 01/03/2011, depois da temporada (Wikipédia en)",
    "2011/12": "o Gold Coast United perdeu a licença em 29/02/2012 (\"FFA revoked Palmer's Gold Coast United A-League licence\"; "
               "Wikipédia en)",
    "2024/25": "o Western United de Melbourne não jogou a 2025/26 (transfermarkt: \"Western United FC (- 2026)\")",
}
# AUS1-016: fase pós-temporada que não valia título (os jogos não entram)
FASE_SEM_TITULO = {
    "1978": "houve uma fase final depois da tabela (vencedor: Eastern Suburbs), que não valia o título (Wikipédia en, National "
            "Soccer League); os jogos dela não entram",
    "1979": "houve uma fase final com Grand Final em ida e volta (vencedor: Sydney City), que não valia o título (Wikipédia en); "
            "os jogos dela não entram",
    "1980": "houve uma fase final depois da tabela (vencedor: Heidelberg United), que não valia o título (Wikipédia en); os "
            "jogos dela não entram",
    "1982": "houve uma fase final depois da tabela (vencedor: St George), que não valia o título (Wikipédia en); os jogos dela "
            "não entram",
    "1987":"sem fase final pelo título (Wikipédia en: \"the league also dispensed with finals for the 1987 season\"); a Grand "
            "Final pós-temporada (St George 4-0 APIA Leichhardt) não valia o título (ozfootball) e não entra",
}
# AUS1-019: datas do ogol um dia depois das do ozfootball, sem 3ª fonte (o infobox da Wikipédia en de 1977 fica 2 a 2)
# Pendências de fonte de 25/12/2026: os artigos de temporada dos clubes na Wikipédia en ("1977 West Adelaide SC season"...,
# 98 artigos de 1977 a 1983, em data/cache/wikiclubes-aus-1/) dão as datas do ozfootball, mas citam o próprio ozfootball em
# todos os jogos: não são uma 3ª fonte. O Trove (jornais) pede chave na API (401) e a busca do site é em JavaScript
_CLUBES_WIKI = ("; os artigos de temporada dos clubes na Wikipédia en dão as do ozfootball, mas copiam o ozfootball (citado em "
                "todos os jogos): não são 3ª fonte")
NOTA_DATAS = {
    "1977": "datas do ogol; o ozfootball dá um dia antes em 158 dos 182 jogos, e sem 3ª fonte elas ficam (AUS1-019)"
            + _CLUBES_WIKI,
    "1979": "datas do ogol; o ozfootball dá um dia antes nas rodadas 1 a 6 (16 jogos), e sem 3ª fonte elas ficam (AUS1-019)"
            + _CLUBES_WIKI,
}
# Pendências de fonte de 25/12/2026: os placares do pacote que diferem da matriz de resultados da Wikipédia en. Em todos,
# o placar do pacote (ogol) é o do ozfootball (o escrito ou o da lista de gols) e fecha a tabela da RSSSF; os artigos dos
# clubes na Wikipédia en (que copiam o ozfootball) dão o mesmo. A matriz fica sozinha: é ela que erra
_MATRIZ = ("os {n} placares que diferem da matriz de resultados da Wikipédia en ficam: são os do ogol e os do ozfootball ({x}) "
           "e fecham a tabela da RSSSF; a matriz fica sozinha")
NOTA_MATRIZ = {
    "1977": _MATRIZ.format(n=6, x="placar e lista de gols"),
    "1979": _MATRIZ.format(n=1, x="APIA Leichhardt 1-2 Brisbane City: a lista de gols dá 1-2; o placar escrito, 1-1"),
    "1980": _MATRIZ.format(n=1, x="placar"),
    "1983": _MATRIZ.format(n=2, x="pela lista de gols: St George 1-1 Preston Lions, com o gol contra de Odzakov, e Brisbane "
                                  "City 3-0 South Melbourne, com Glockner e Hamilton 2; o placar escrito dá 1-2 e 2-0"),
}
# AUS1-005: artilheiros da fase regular onde duas fontes conferem (D-75): ozfootball (Goalscorers/TopScore), Wikipédia en
# (infobox da temporada) e, de 1994/95 a 1998/99, a RSSSF (revisao/AUS1/artilheiros.txt). Divergem e ficam de fora: 1985,
# 1986, 1987, 1989, 1993/94, 1999/00 (só o ozfootball), 2000/01 e 2001/02 (só a Wikipédia); a A-League espera a 2ª fonte
_OW = "ozfootball e Wikipédia en"
_OR = "ozfootball, RSSSF e Wikipédia en"
ARTILHEIROS = [
    ("1977", "John Deans", "Adelaide City", 16, _OW), ("1978", "Ken Boden", "Newcastle KB United", 14, _OW),
    ("1978", "Clive Eaton", "Western Suburbs de Sydney", 14, _OW), ("1979", "Mark Jankovics", "Marconi Stallions", 18, _OW),
    ("1980", "Gary Cole", "Heidelberg United", 21, _OW), ("1981", "Gary Cole", "Heidelberg United", 16, _OW),
    ("1982", "John Kosmina", "Hakoah Sydney City East", 23, _OW), ("1983", "Doug Brown", "South Melbourne", 16, _OW),
    ("1984", "Doug Brown", "South Melbourne", 22, _OW), ("1988", "Frank Farina", "Marconi Stallions", 17, _OW),
    ("1989/90", "David Seal", "Sydney United", 15, _OW), ("1990/91", "David Seal", "Marconi Stallions", 19, _OW),
    ("1991/92", "Tim Bredbury", "Sydney Olympic", 15, _OW), ("1991/92", "Kimon Taliadoros", "South Melbourne", 15, _OW),
    ("1992/93", "Francis Awaritefe", "South Melbourne", 19, _OW), ("1994/95", "Mark Viduka", "Melbourne Knights", 18, _OR),
    ("1995/96", "Damian Mori", "Adelaide City", 31, _OR), ("1996/97", "David Zdrilic", "Sydney United", 21, _OR),
    ("1997/98", "Damian Mori", "Adelaide City", 19, _OR),
    ("1998/99", "Pablo Cardozo", "Sydney Olympic", 18, "ozfootball e RSSSF (a Wikipédia en soma os jogos da fase final)"),
    ("2002/03", "Damian Mori", "Perth Glory", 24, _OW), ("2003/04", "Ante Milicic", "Parramatta Power", 20, _OW),
]
# D-324 (02/01/2027): na A-League a soma dos gols com autor só vale como fonte do artilheiro com 95% ou mais dos gols da
# fase regular com autor. Em 2008/09 ela cobre 235 de 249 (94,4%): a 2ª fonte é a lista de artilheiros do transfermarkt
# (https://www.transfermarkt.com/a-league-men/torschuetzenliste/wettbewerb/AUS1/saison_id/2008, baixada em 02/01/2027
# para data/cache/tm-aus-1/torschuetzenliste_2008.html: "1 Shane Smeltz ... Wellington Phoenix ... 20 [jogos] 12 [gols]"),
# outra página que as rodadas de onde vêm os autores, contra o infobox da Wikipédia en (12). A lista do transfermarkt
# desta temporada é parcial (o Eugène Dadi, 2º, aparece com 7 jogos e 5 gols), mas dá o 1º igual à Wikipédia
# temporada -> ([jogadores], gols, fonte)
ARTILHEIRO_2A_LISTA = {
    "2008/09": (["Shane Smeltz"], 12, "transfermarkt (torschuetzenliste AUS1, saison_id 2008: Shane Smeltz 12)"),
}
TABELA_RSSSF = {
    # AUS1-010: o Eastern Pride jogou as 30 rodadas (só o último jogo, 27/04/2001, foi dado ao Sydney Olympic); o texto
    # antigo dizia que ele "também saiu no meio da temporada"
    "2000/01": "O Carlton desistiu depois da rodada 8; a RSSSF dá todos os jogos do Carlton como 3-0 para o adversário "
               "(\"all matches vs Carlton awarded 3-0 to opponents\") e tira o Carlton da tabela; os jogos ficam como \"awd\"",
}
