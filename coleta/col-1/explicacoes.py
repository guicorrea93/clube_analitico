"""Correções e explicações da coleta da 1ª divisão colombiana, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {
    # CO-022 (23/12/2026): na 10ª rodada a página grudou o jogo no fim da linha dos gols de Nacional 5-0 Cali ("[Víctor
    # Aristizábal 8, 11, 43, 63, Gerardo Bedoya 32] Once Caldas 0-0 Bucaramanga", col05:811) e o leitor não o pega; a ESPN
    # (jogo 189764) dá o mesmo 0-0 em 11/09/2005, no Palogrande, e a tabela da RSSSF (col05:583) só fecha com ele
    "2005 Finalización": [{"mandante": "Once Caldas", "visitante": "Atlético Bucaramanga", "gm": 0, "gv": 0, "fase": "",
                           "data": "2005-09-11", "estadio": "Palogrande", "cidade": "Manizales",
                           "fonte_id": "rsssf:col05:811 espn:189764",
                           "obs": "jogo grudado na linha dos gols de Nacional 5-0 Cali na página da RSSSF (col05:811); "
                                  "confirmado pela ESPN (CO-022)"}],
}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # RC5-410 (29/12/2026): na rodada de 24/03/96 da Copa Mustang II a página escreve "ATLTICO BUCARAMANGA - ENVIGADO F.C.
    # 0-0" (col96:555); o nome não era reconhecido e a linha saía calada. Com o jogo, Bucaramanga e Envigado ficam com os 30
    # jogos da tabela da página (col96:360)
    ("col96", 555): ("ATLTICO BUCARAMANGA ", "ATLETICO BUCARAMANGA",
                     "erro de digitação da página (\"ATLTICO\"): o jogo Atlético Bucaramanga 0-0 Envigado de 24/03/1996 "
                     "sumia (RC5-410)"),
    # RC5-411 (29/12/2026): o título da rodada "21/02/96 (first 2 matches 7/03/96)" (col96:469) não era lido como data e os
    # 8 jogos herdavam a de 19/02; fica a data da rodada, e os 2 primeiros jogos levam 07/03/1996 (CORRIGE)
    ("col96", 469): ("21/02/96 (first 2 matches 7/03/96)", "21/02/96",
                     "título da rodada com texto depois da data: a data da rodada é 21/02/1996; os 2 primeiros jogos foram "
                     "em 07/03/1996 (RC5-411)"),
}
_FINAL_AP = "final do Apertura (julho), não decide o título do ano: nível 0 (CO-014)"
CORRIGE: dict[tuple[str, str], dict] = {
    # CO-013 (1957, Wikipédia em espanhol): octogonal cancelado, hexagonais com grupo, desempate do grupo A e final dos hexagonais
    **{("1957", f"wiki-es_1957:{n}"): {"esp": "anulado", "fase": "Octogonal (cancelado)",
                                        "motivo": "octogonal cancelado depois de 3 rodadas (\"Octogonal (Cancelado)\") (CO-013)"}
       for n in (1090, 1094, 1114, 1118, 1122, 1126, 1140, 1144)},
    **{("1957", f"wiki-es_1957:{n}"): {"grupo": g, "motivo": f"hexagonal do grupo {g} (CO-013)"}
       for g, ns in (("A", (1312, 1316, 1320, 1332, 1336, 1340, 1354, 1358, 1362, 1374, 1378, 1382, 1396, 1400, 1404, 1416, 1420, 1424, 1438, 1442, 1446, 1458, 1462, 1466, 1480, 1484, 1488, 1500, 1504, 1508)),
                     ("B", (1713, 1717, 1721, 1733, 1737, 1741, 1755, 1759, 1763, 1775, 1779, 1783, 1797, 1801, 1805, 1817, 1821, 1825, 1839, 1843, 1847, 1859, 1863, 1867, 1881, 1885, 1889, 1901, 1905, 1909))) for n in ns},
    **{("1957", f"wiki-es_1957:{n}"): {"fase": "Desempate do grupo", "grupo": "A",
                                        "motivo": "desempate do grupo A (Medellín, Pereira e Tolima), não do título (CO-013)"}
       for n in (1650, 1655, 1660)},
    **{("1957", f"wiki-es_1957:{n}"): {"fase": "Final dos hexagonais", "grupo": "",
                                        "motivo": "final entre os vencedores dos hexagonais (Cúcuta x Tolima) (CO-013)"}
       for n in (1992, 1998, 2004)},
    ("1971", "wiki-es_1971:585"): {"m": "América de Cali",
                                    "motivo": "a Wikipédia escreve \"Santa Fe 0 – 1 Santa Fe\" na rodada 23: o mandante é o "
                                              "América de Cali, o único clube fora da rodada e o único jogo do Santa Fe que "
                                              "falta no Apertura (fora de casa contra o América) (CL4-026)"},
    ("1974", "wiki-es_1974:935"): {"fase": "Final do Apertura", "motivo": _FINAL_AP},
    ("1974", "wiki-es_1974:941"): {"fase": "Final do Apertura", "motivo": _FINAL_AP},
    ("1976", "wiki-es_1976:409"): {"fase": "Final do Apertura", "motivo": _FINAL_AP},
    ("1976", "wiki-es_1976:415"): {"fase": "Final do Apertura", "motivo": _FINAL_AP},
    ("1979", "wiki-es_1979:1375"): {"fase": "Final do Apertura", "motivo": _FINAL_AP},
    ("1979", "wiki-es_1979:1381"): {"fase": "Final do Apertura", "motivo": _FINAL_AP},
    ("1980", "wiki-es_1980:400"): {"fase": "Final do Apertura", "motivo": _FINAL_AP},
    ("1980", "wiki-es_1980:406"): {"fase": "Final do Apertura", "motivo": _FINAL_AP},
    ("1982", "wiki-es_1982:1375"): {"fase": "Final do Apertura", "motivo": _FINAL_AP},
    ("1982", "wiki-es_1982:1381"): {"fase": "Final do Apertura", "motivo": _FINAL_AP},
    # CO-022 (23/12/2026): o desempate do Finalización de 1972 (Cali, Millonarios e Nacional empatados com 36 pontos; seção
    # "==== Desempate ====" da Wikipédia, que o leitor deixava no Finalización) é outra fase: sem ele, a tabela do
    # Finalización da RSSSF (col72:35) fecha nos três clubes
    **{("1972", f"wiki-es_1972:{n}"): {"fase": "Triangular de desempate do Finalización",
                                        "motivo": "desempate do 1º lugar do Finalización (Cali, Millonarios, Nacional; RSSSF "
                                                  "\"Tie-breaker serie\", col72:50): fase própria, nível 0 (CO-022)"}
       for n in (734, 739, 744)},
    # CO-015 (23/12/2026): placares das fases finais pelos jogos da RSSSF, quando a tabela publicada da fase só fecha com eles
    ("1977", "wiki-es_1977:814"): {"gm": 2, "gv": 0,
                                   "motivo": "hexagonal final, 2ª rodada (16/11): a Wikipédia em espanhol dá Nacional 2-1 Cali; "
                                             "a RSSSF (col77:66) dá 2-0, e a tabela do hexagonal da RSSSF (col77:110) só fecha "
                                             "com o 2-0 (Cali 20-13 gols, Nacional 10 gols contra) (CO-015)"},
    ("1979", "wiki-es_1979:2777"): {"gm": 0, "gv": 0,
                                    "motivo": "quadrangular semifinal B, 2ª rodada (07/11): a Wikipédia em espanhol dá Cali 1-1 "
                                              "Magdalena; a RSSSF (col79:67) dá 0-0, e a tabela do grupo na RSSSF (col79:103) só "
                                              "fecha com o 0-0 (Magdalena 5-2, Cali 5-4) (CO-015)"},
    ("1999", "col99:675"): {"fase": "Final do Finalización", "motivo": "final do Clausura (Medellín x Nacional), não a do ano (CO-014)"},
    ("1999", "col99:678"): {"fase": "Final do Finalización", "motivo": "final do Clausura (Medellín x Nacional), não a do ano (CO-014)"},
    # RC5-459 (revisão de 30/12/2026): a final de 1999 (col99:702-739) traz embaixo de cada jogo os colchetes de estádio e
    # público, árbitro e escalações, e o leitor juntava tudo aos autores ("34' Jairo Castillo; 87' Oswaldo McKenzie Stadium:
    # Pascual Guerrero, ..." e, no 0-0, "Stadium: Atanasio Girardot, ... lines-ups:"). Pela página: os autores só do
    # colchete deles, o estádio e o público do colchete "Stadium" e, na volta, os pênaltis de "Nacional won 4-2 on penalties"
    ("1999", "col99:705"): {"gols_texto": "34' Jairo Castillo; 87' Oswaldo McKenzie", "estadio": "Pascual Guerrero",
                            "cidade": "Cali", "publico": 31395,
                            "motivo": "final, ida: autores do colchete da página (col99:706), estádio e público do colchete "
                                      "\"Stadium: Pascual Guerrero, Cali - 31.395 persons\" (col99:707), que o leitor juntava "
                                      "aos autores com o \"lines-ups:\" (RC5-459)"},
    ("1999", "col99:721"): {"gols_texto": "", "estadio": "Atanasio Girardot", "cidade": "Medellín", "publico": 41568,
                            "pm": 4, "pv": 2,
                            "motivo": "final, volta (0-0): sem autores; estádio e público do colchete \"Stadium: Atanasio "
                                      "Girardot, Medellín - 41.568 persons\" (col99:722), que o leitor punha nos autores com o "
                                      "árbitro e o \"lines-ups:\"; pênaltis 4-2 do \"Nacional won 4-2 on penalties\" (col99:739) "
                                      "(RC5-459)"},
    # revisão de 30/12/2026 (parte 3): Junior 1-0 Tuluá, 18ª rodada do Finalización de 2003 (col03:948-951): a nota da página
    # embaixo do colchete dos autores ("[After this match one galery of the stadium fall down with two persons dead and other
    # 35 injured]") ia grudada nos autores e o gol ficava sem autor. Os autores só do colchete deles; a nota em português
    ("2003 Finalización", "col03:950"): {"gols_texto": "Emerson Acuña 61",
                                         "obs": "depois do jogo, uma arquibancada do estádio desabou: dois mortos e 35 "
                                                "feridos (nota da página)",
                                         "motivo": "nota da página (col03:950-951) grudada nos autores (\"Emerson Acuña 61 "
                                                   "After this match one galery...\"): autores do colchete deles, a nota na "
                                                   "observação, em português"},
    ("2008 Apertura", "col08:328"): {"descartar": True, "motivo": "jogo suspenso e completado depois: fica a linha do jogo completo (CO-021)"},
    ("2013 Finalización", "col2013:795"): {"descartar": True, "motivo": "jogo suspenso pela chuva e completado depois (CO-021)"},
    # CO-015 (29/12/2026, parte 4): semifinal de ida do Finalización de 2018 (21/11/2018, Atanasio Girardot); a RSSSF
    # (col2018:784) dá Independiente Medellín 2-1 Deportes Tolima; a ESPN (jogo 528530) e o El Comercio
    # (https://www.elcomercio.com/deportes/medellin-tolima-empate-semifinales-colombia/) dão 2-2: Marco Pérez aos 8' e
    # Rafael Carrascal, de pênalti, aos 90' pelo Tolima; Larry Angulo e Juan Fernando Caicedo pelo Medellín. Com o 2-2 os
    # autores saem da ESPN (os 4 gols batem com o placar). Agregado: Medellín 4-2 (era 4-1), segue na final
    ("2018 Finalización", "col2018:784"): {"gm": 2, "gv": 2,
                                           "obs": "placar 2-2 pela ESPN e pelo El Comercio (a RSSSF dá 2-1) (CO-015)",
                                           "motivo": "semifinal de ida (21/11/2018): a RSSSF (col2018:784) dá 2-1; a ESPN e o "
                                                     "El Comercio dão 2-2 (Pérez 8' e Carrascal 90' pên.; Angulo e Caicedo); "
                                                     "o Medellín passa do mesmo jeito (agregado 4-2) (CO-015)"},
    # RC5-028 (resto, 25/12/2026): a "Fecha 16 (derbies)" da Copa Mustang I é interzonal (A x B) e a página a lista nas duas
    # seções de grupo (col96:155-162 no grupo A e col96:277-284 no grupo B), mesmos jogos e placares, sem data; fica a 1ª
    # cópia (como a "Oct 10 (A vs B)", que o conferir.py já tira pela data). Com ela, cada clube tem 16 jogos no seu grupo
    # (as tabelas col96:288 do grupo B: 16 J)
    **{("1995/96", f"col96:{n}"): {"descartar": True,
                                    "motivo": "2ª cópia da \"Fecha 16 (derbies)\", rodada interzonal listada também na seção do "
                                              "grupo A (col96:155-162) (RC5-028)"}
       for n in range(277, 285)},
    # RC5-411 (29/12/2026): jogos da Copa Mustang II jogados fora da data da rodada, com a data escrita na página; a chave
    # "data" troca a data do jogo (importar.montar). Os 2 primeiros da rodada de 21/02 ("first 2 matches 7/03/96",
    # col96:469) e o Pereira x América da rodada de 17/03, jogado antes ("Played ahead (7/03/96)", col96:509, e
    # "[Deportivo Pereira - America played 7/03/96]", col96:533); antes os três herdavam a data da rodada de cima
    **{("1995/96", f"col96:{n}"): {"data": "1996-03-07",
                                    "obs": "jogado em 07/03/1996, fora da data da rodada de 21/02/1996 (RSSSF: \"21/02/96 "
                                           "(first 2 matches 7/03/96)\") (RC5-411)",
                                    "motivo": "data própria do jogo, 07/03/1996, escrita no título da rodada de 21/02 (RC5-411)"}
       for n in (470, 471)},
    ("1995/96", "col96:510"): {"data": "1996-03-07",
                               "obs": "jogo da rodada de 17/03/1996 jogado antes, em 07/03/1996 (RSSSF: \"Played ahead "
                                      "(7/03/96)\" e \"[Deportivo Pereira - America played 7/03/96]\" na rodada de 17/03) "
                                      "(RC5-411)",
                               "motivo": "jogo antecipado para 07/03/1996 (\"Played ahead (7/03/96)\", col96:509) (RC5-411)"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2006 Finalización", "col06:484"): "tabela depois da 17ª rodada, no topo da seção (o Finalización teve 18 rodadas; a "
                                        "tabela completa, que fecha com os jogos, é a col06:738) (CO-022)",
}
_SEM_FONTE = ("{o_que}: nem a RSSSF nem a Wikipédia em espanhol (baixada de novo em 24/11/2026, igual) trazem os jogos que "
              "faltam, e a pesquisa por uma 3ª fonte não achou outra ({id})")
EXPLICACOES: dict[str, list[str]] = {
    "1966": ["CO-004 (23/12/2026): a lista por rodada da Wikipédia em espanhol tem 350 dos 364 jogos (as fechas 11, 15, 22 e 46 "
             "vêm incompletas); os 14 que faltam saem da tabela de confrontos do fim da mesma página (dois placares por célula, "
             "364 no total), sem rodada nem data. Com eles, 10 dos 14 clubes fecham com a tabela da RSSSF (col66:14) e os 14 "
             "fecham com a tabela da Wikipédia em espanhol",
             "a tabela da RSSSF (col66:14) não fecha consigo mesma: gols pró somam 1187 e gols contra 1178 (Quindío 74:101, "
             "nos jogos e na Wikipédia 74:110), vitórias 274 e derrotas 273, empates 181 (ímpar: América de Cali 17-15-20, nos "
             "jogos e na Wikipédia 16-16-20, 48 pontos e não 49); Pereira 90:83 e Magdalena 76:79 (nos jogos e na Wikipédia 91:83 "
             "e 76:80) é um gol num jogo entre os dois que a página não diz qual; Once Caldas 24-11-17 com 61 pontos (2 por vitória dão 59, como na Wikipédia; sem punição nem bônus na página). Ficam os números dos jogos, na ordem da RSSSF "
             "e da Wikipédia (Santa Fe, Medellín, Pereira, Once Caldas...: o critério de desempate não é dito)",
             "Medellín x Nacional: a lista por rodada dá Nacional 1-3 Medellín (fecha 12) e Medellín 1-2 Nacional (fecha 25); a "
             "tabela de confrontos dá os mesmos placares com o mando trocado (Medellín 3-1 e Nacional 2-1). Sem 3ª fonte, fica "
             "o mando da lista (CO-004)"],
    "1986": [_SEM_FONTE.format(o_que="só 21 jogos do octogonal e 8 dos 14 clubes na classificação", id="CO-006")],
    "1988": [_SEM_FONTE.format(o_que="Finalización com 12 jogos por clube (de 28)", id="CO-006")],
    "2001": ["América de Cali 2-2 Once Caldas (1ª rodada dos quadrangulares, 18/11): a Wikipédia em espanhol dá 0-0; fica o "
             "2-2 da RSSSF, confirmado por uma 3ª fonte (arquivo da FutbolRed: 2-2 no Pascual Guerrero, gols de David Ferreira "
             "e Julián Vásquez) (CO-015)"],
    # CO-015 (23/12/2026): os jogos das fases finais da RSSSF (1974-1979, "Round N [data]") comparados um a um com os da
    # Wikipédia em espanhol, rodada por rodada
    "1974": ["CO-015: os 30 jogos do hexagonal final da RSSSF (col74:73-121) batem com os da Wikipédia em espanhol; só a 4ª "
             "rodada (04/12) troca o mando: RSSSF \"Cali 0-0 América\", Wikipédia América 0-0 Cali. Fica o da Wikipédia: a "
             "RSSSF põe o Cali em casa contra o América na 4ª e na 9ª rodadas (1-0), e no hexagonal de ida e volta cada clube "
             "recebe o outro uma vez. O \"Apertura: Cali 2-2 América x 0-0\" da amostra da revisão comparava o jogo do Apertura "
             "com esse do hexagonal; o 2-2 do Apertura fecha com a tabela do Apertura da RSSSF (col74:15) no Cali"],
    "1977": ["CO-015: os 30 jogos do hexagonal final da RSSSF (col77:59-107) batem com os da Wikipédia em espanhol menos a "
             "2ª rodada (Nacional 2-1 Cali na Wikipédia, 2-0 na RSSSF): corrigido para 2-0, que fecha a tabela do hexagonal "
             "(col77:110) no Cali e nos gols contra do Nacional. O \"Apertura: Nacional 1-0 Cali x 2-0\" da amostra da revisão "
             "é esse jogo do hexagonal; o 1-0 do Apertura fica",
             "tabela do hexagonal (col77:110): Nacional 12 gols pró e Bucaramanga 24 contra, mas os jogos da própria RSSSF "
             "somam 13 e 25 (Nacional 4-1 Bucaramanga na 9ª rodada, nas duas fontes): o erro é da tabela"],
    "1979": ["CO-015: os 36 jogos das fases finais da RSSSF (col79, da linha 56 em diante) batem com os da Wikipédia em espanhol menos a 2ª "
             "rodada do quadrangular B (Cali 1-1 Magdalena na Wikipédia, 0-0 na RSSSF): corrigido para 0-0, que fecha a "
             "tabela do grupo (col79:103). A 1ª rodada do grupo B troca o mando (RSSSF Santa Fe 1-1 Cali, Wikipédia Cali 1-1 "
             "Santa Fe): sem 3ª fonte, fica o da Wikipédia. O \"Apertura: Cali 2-0 Magdalena x 0-0\" da amostra da revisão é "
             "esse jogo do quadrangular; o 2-0 do Apertura fica"],
    "2005 Finalización": ["América de Cali 3-2 Once Caldas (4ª rodada do quadrangular A, 27/11): a ESPN dá 2-1; fica o 3-2 "
                          "da RSSSF, com o qual a tabela do grupo na RSSSF (col05:1037) fecha (CO-015)"],
    "2006 Apertura": ["Envigado 2-0 Pereira (16/04) e Millonarios 1-1 Cúcuta (quadrangular, 31/05): a ESPN dá 1-0 nos dois; "
                      "ficam os da RSSSF, com os quais as tabelas da 1ª fase e do quadrangular na RSSSF fecham (CO-015)"],
    "2007 Finalización": ["Nacional 2-0 América (4ª rodada do quadrangular A, 05/12): a ESPN dá 1-0; fica o 2-0 da RSSSF, com "
                          "o qual a tabela do grupo na RSSSF (col07:881) fecha (CO-015)"],
    "2010 Apertura": ["Pereira 1-2 Cali (08/05): a ESPN dá 1-3 no placar, mas os gols que ela mesma lista são 1 a 2 (León Darío "
                      "Muñoz; Diego Álvarez, Armando Carrillo); fica o 1-2 da RSSSF, com o qual a tabela da RSSSF fecha (CO-015)"],
    "2018 Finalización": ["Medellín 2-1 Tolima (semifinal, ida, 21/11): a ESPN dá 2-2; mata-mata, sem tabela para conferir, e "
                          "nenhuma 3ª fonte local (o Medellín passa com os dois placares: 2-0 na volta). Fica o 2-1 da RSSSF "
                          "(CO-015)"],
}

# CO-020 (23/12/2026): datas lidas dos títulos das rodadas da Wikipédia em espanhol ("Fecha 01 (abril 19)", "Fecha 01 mayo
# 11", "3 de febrero de 1963" embaixo do título) e, nos jogos da tabela de confrontos, a data do mesmo jogo na lista por
# rodada (1948, 1968). Nestes anos a página não traz a data das rodadas (só o placar, em lista ou em tabela de confrontos), e
# a RSSSF desses anos só tem as tabelas (de 1974 a 1979, também os jogos das fases finais, com data): os jogos ficam sem data
_SEM_DATA = ("CO-020: a Wikipédia em espanhol não traz a data das rodadas{o_que} e a RSSSF só tem as tabelas: os jogos ficam "
             "sem data")
for _t, _o in (("1950", ""), ("1951", ""), ("1952", ""), ("1969", " (só a das finais)"), ("1970", ""),
               ("1971", " (só a das finais)"), ("1972", ""), ("1973", ""), ("1976", " (só a das finais)"),
               ("1980", " (só a das finais)"), ("1981", ""), ("1984", ""), ("1985", ""), ("1986", ""), ("1988", ""),
               ("1974", " em parte do ano (só 10 dos 36 títulos de rodada têm data)"),
               ("1982", " em parte do ano (26 dos 61 títulos de rodada)"), ("1983", " em parte do ano (14 dos 54 títulos de rodada)")):
    EXPLICACOES.setdefault(_t, []).append(_SEM_DATA.format(o_que=_o))
EXPLICACOES.setdefault("1949", []).append(
    "CO-020: os jogos vêm da tabela de confrontos da RSSSF, sem data; os do ogol trazem a data (134 de 184). A lista por rodada "
    "da Wikipédia em espanhol dá datas que diferem de 1 a 4 dias das do ogol em 34 jogos e põe o América e o Boca Juniors duas "
    "vezes no dia 1/5: sem 3ª fonte, as datas do ogol ficam e os outros 50 jogos seguem sem data")

# CO-022 (23/12/2026): divergências de tabela que os números deixam explicar (o relatório diz, linha a linha, quando a
# diferença de um clube é a de outro ao contrário, um jogo só, ou quando a tabela não fecha consigo mesma)
for _t, _x in (
    ("1952", "CO-022: falta um jogo Samarios x Bucaramanga (a tabela de confrontos da Wikipédia tem 1 dos 2; a lista por rodada "
             "da mesma página dá outros placares e não reconhece o Deportivo Manizales): as diferenças dos dois clubes na "
             "tabela da RSSSF (Samarios +1 vitória, 1 gol pró; Bucaramanga +1 vitória, 3 gols pró e 2 contra) não cabem num "
             "jogo só entre eles, então há também placar diferente ou erro da tabela; sem fonte do jogo, fica de fora"),
    ("1959", "CO-022: falta um Quindío x Tolima (o par tem 3 dos 4 jogos; o Tolima recebeu duas vezes): pela tabela da RSSSF "
             "(col59:20) o Quindío ganhou 1-0 em casa; nenhuma fonte traz o jogo, que fica de fora"),
    ("1964", "CO-022: falta um Quindío x Cali (o par tem 3 dos 4 jogos; o Cali recebeu duas vezes): pela tabela da RSSSF "
             "(col64:14) foi 3-3; nenhuma fonte traz o jogo, que fica de fora"),
    ("1990", "CO-022: falta um Pereira x Cúcuta no Apertura (só o Cúcuta 0-1 Pereira da 13ª rodada; o Pereira não recebe o "
             "Cúcuta): pela tabela da RSSSF (col90:17 e a geral col90:55) o Pereira ganhou 1-0; nenhuma fonte traz o jogo, que "
             "fica de fora"),
    ("1979", "CO-022: a tabela do Apertura da RSSSF (col79:14) traz \"Independiente Santa Fe 26 5 17 3\" (5+17+3 = 25 jogos): "
             "o leitor não aceita a linha e a tabela fica em duas (col79:15, 6 clubes, e col79:22, 7 clubes), cada uma "
             "comparada com a campanha dos clubes dela; nenhum dos 13 clubes fecha, com diferenças que não cabem num jogo só: "
             "os jogos do Apertura da Wikipédia em espanhol têm vários placares que a tabela da RSSSF não confirma, e a RSSSF "
             "não lista esses jogos (sem 2ª fonte dos jogos, ficam os da Wikipédia)"),
    ("1988", "CO-022: a tabela col88:78 é a do Finalización (28 jogos por clube); a Wikipédia em espanhol tem só parte dos jogos "
             "dele (CO-006) e a soma mais próxima mistura jogos de outras fases: por isso \"faltam\" e \"sobram\" jogos em "
             "todas as linhas. A classificação de 1988 é a soma das tabelas da RSSSF (CO-006)"),
    ("1995/96", "CO-022 e RC5-028: as tabelas dos grupos A e B da Copa Mustang I depois das fechas de bônus (col96:324 e :337, "
                "18 jogos por clube) fecham com os jogos, sem a 2ª cópia da \"Fecha 16 (derbies)\" (col96:277-284). As "
                "tabelas de antes do bônus (col96:167 e :288, 16 jogos) contam as duas rodadas interzonais (\"Oct 10 (A vs B)\" "
                "e a Fecha 16, contra clubes do outro grupo), e a conferência só soma os jogos entre os clubes da tabela: por isso dá \"faltam 2 jogos\" em todos"),
    ("1972", "CO-022: a tabela do Apertura da RSSSF (col72:15) não fecha consigo mesma (gols pró 431 x contra 399, vitórias "
             "125 x derrotas 109): a linha do Unión Magdalena (12-10-4, 28:22) é a dos jogos ao contrário (4-10-12, 18:32), "
             "erro de digitação provável da tabela; os jogos do Magdalena ficam como a Wikipédia dá"),
):
    EXPLICACOES.setdefault(_t, []).append(_x)


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS: dict[str, str] = {
    # leitor da Wikipédia (item 5 do parecer de 23/12/2026: célula de placar que o leitor não entende para o importador)
    "wiki-es_1982:1971 '''2 - 0 (2-3)'''":
        "es_1982:1973 (Finalización, fecha 14 intergrupos, Bucaramanga x Santa Fe): o par (2-3) vem sem marca e sem nota; "
        "não é o 1º tempo nem pênaltis; fica o 2-0 de antes (a conferir com outra fonte)",
    "4. Dep. Caldas    26   16    0   10     69.53    32      [Manizales]":
        "col49:17: tabela com a média (\"69.53\") no lugar dos gols: formato que o leitor não lê; fica fora da "
        "conferência",
    "4. Dep. Cali      34   19   10    5     82.46    48      [Cali]":
        "col51:17: tabela com a média (\"69.53\") no lugar dos gols: formato que o leitor não lê; fica fora da "
        "conferência",
    "18. Huracán        34    2    3   27     33:93     9      [Medellín]":
        "col51:31: V+E+D (2+3+27 = 32) diferente de J (34) na própria página (erro de digitação da RSSSF, sem "
        "como saber qual número está errado): a linha fica fora da tabela",
    "4. Pereira       44   18   10   15   94:91   46    [Pereira]":
        "col59:17: V+E+D (18+10+15 = 43) diferente de J (44) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "5. Nacional      44   16   10   17   87:87   42    [Medellín]":
        "col59:18: V+E+D (16+10+17 = 43) diferente de J (44) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "6. Santa Fe      44   15   12   15   78:68   42    [Bogotá]":
        "col59:19: V+E+D (15+12+15 = 42) diferente de J (44) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "14. Deportes Tolima         26       5      10      13     22-44   16":
        "col73:28: V+E+D (5+10+13 = 28) diferente de J (26) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "3. Unión Magdalena          21       9       8       6     28-23   24":
        "col78:48: V+E+D (9+8+6 = 23) diferente de J (21) na própria página (erro de digitação da RSSSF, sem "
        "como saber qual número está errado): a linha fica fora da tabela",
    "7. Independiente Santa Fe  26       5      17       3     31-27   27":
        "col79:21: V+E+D (5+17+3 = 25) diferente de J (26) na própria página (erro de digitação da RSSSF, sem "
        "como saber qual número está errado): a linha fica fora da tabela",
    "1. Atlético Junior         26      12      11       5     35-15   35":
        "col80:15: V+E+D (12+11+5 = 28) diferente de J (26) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "12. Deportes Tolima         26       4       7      10     26-41   19":
        "col80:27: V+E+D (4+7+10 = 21) diferente de J (26) na própria página (erro de digitação da RSSSF, sem "
        "como saber qual número está errado): a linha fica fora da tabela",
    "7. Atlético Junior         21       2       6      11     12-28   10":
        "col80:44: V+E+D (2+6+11 = 19) diferente de J (21) na própria página (erro de digitação da RSSSF, sem "
        "como saber qual número está errado): a linha fica fora da tabela",
    "1. Deportes Quindío        21       8       9       6     33-31   25":
        "col81:39: V+E+D (8+9+6 = 23) diferente de J (21) na própria página (erro de digitação da RSSSF, sem "
        "como saber qual número está errado): a linha fica fora da tabela",
    "2. Deportes Tolima     14       6       5       2      16-11   18":
        "col84:27: V+E+D (6+5+2 = 13) diferente de J (14) na própria página (erro de digitação da RSSSF, sem "
        "como saber qual número está errado): a linha fica fora da tabela",
    "8. Cúcuta Deportivo     14      2       4       5       11-25    3":
        "col93:34: V+E+D (2+4+5 = 11) diferente de J (14) na própria página (erro de digitação da RSSSF, sem "
        "como saber qual número está errado): a linha fica fora da tabela",
    "3       Alianza Llanos   10   5   2   3   15  15    17    1.0    18.0":
        "col95:67: tabela com bônus e total decimais e a posição sem ponto: formato que o leitor não lê; fica "
        "fora da conferência",
    "2.   Cali       6      2      1      3      6      9      7      4     11":
        "col96:785: tabela com as colunas \"PTS. BONUS TOTAL\" (bônus inteiro): a linha não é lida; fica fora "
        "da conferência",
    "3.   Magdalena  6      3      1      2      7      7     10      0     10":
        "col96:786: tabela com as colunas \"PTS. BONUS TOTAL\" (bônus inteiro): a linha não é lida; fica fora "
        "da conferência",
    "1.   Millonarios 6     4      0      2     11      7     12      0     12":
        "col96:821: tabela com as colunas \"PTS. BONUS TOTAL\" (bônus inteiro): a linha não é lida; fica fora "
        "da conferência",
    "4.   Junior      6     2      1      3      6      8      7      0      7":
        "col96:824: tabela com as colunas \"PTS. BONUS TOTAL\" (bônus inteiro): a linha não é lida; fica fora "
        "da conferência",
    "11.Un. Magdalena          32 11  7 15  35-46  40":
        "col97:51: V+E+D (11+7+15 = 33) diferente de J (32) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "1.Once Caldas            36 21  4/6  5  66-34  77  Qualified for Copa Libertadores":
        "col98:35: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), formato "
        "que o leitor não lê; a tabela fica fora da conferência",
    "2.Atl. Nacional          36 17  7/4  8  63-35  69":
        "col98:36: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), formato "
        "que o leitor não lê; a tabela fica fora da conferência",
    "3.Indep. Santa Fé        36 17  6/5  8  48-32  68":
        "col98:37: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), formato "
        "que o leitor não lê; a tabela fica fora da conferência",
    "4.Dep. Indep. Medellín   36 16  4/8  8  51-29  64":
        "col98:38: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), formato "
        "que o leitor não lê; a tabela fica fora da conferência",
    "5.Dep. Cali              36 15  6/4 11  60-49  61":
        "col98:39: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), formato "
        "que o leitor não lê; a tabela fica fora da conferência",
    "6.CD América Cali        36 11 10/5 10  54-39  58":
        "col98:40: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), formato "
        "que o leitor não lê; a tabela fica fora da conferência",
    "7.Atl. Junior            36 11  8/6 11  51-55  55":
        "col98:41: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), formato "
        "que o leitor não lê; a tabela fica fora da conferência",
    "8.Atl. Huila             36 13  4/7 12  54-47  54":
        "col98:42: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), formato "
        "que o leitor não lê; a tabela fica fora da conferência",
    "9.Millonarios            36 11  6/8 11  42-43  53":
        "col98:43: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), formato "
        "que o leitor não lê; a tabela fica fora da conferência",
    "10.Dep. Tolima            36  9 11/2 14  42-51  51":
        "col98:44: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), formato "
        "que o leitor não lê; a tabela fica fora da conferência",
    "11.Dep. Quindío           36 11  4/8 13  43-47  49":
        "col98:45: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), formato "
        "que o leitor não lê; a tabela fica fora da conferência",
    "12.Dep. Tuluá             36 10  5/7 14  42-59  47":
        "col98:46: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), formato "
        "que o leitor não lê; a tabela fica fora da conferência",
    "13.Envigado FC            36 11  4/5 16  40-50  46":
        "col98:47: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), formato "
        "que o leitor não lê; a tabela fica fora da conferência",
    "14.Atl. Bucaramanga       36 10  4/8 14  37-54  46":
        "col98:48: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), formato "
        "que o leitor não lê; a tabela fica fora da conferência",
    "15.Un. Magdalena          36  7  6/3 20  40-72  36":
        "col98:49: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), formato "
        "que o leitor não lê; a tabela fica fora da conferência",
    "16.Dep. Unicosta          36  8  1/4 23  42-79  30":
        "col98:50: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), formato "
        "que o leitor não lê; a tabela fica fora da conferência",
    "1.Indep. Santa Fé         6  4  1/0  1  11- 5  14":
        "col98:558: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Millonarios             6  2  1/2  1   8- 8  10":
        "col98:559: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Atl. Huila              6  1  1/2  2  10-11   7":
        "col98:560: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Dep. Tolima             6  0  2/1  3   5-10   5":
        "col98:561: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Dep. Quindío            6  3  0/1  2  11-11  10":
        "col98:564: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Dep. Tuluá              6  3  0/1  2   9- 9  10":
        "col98:565: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.CD América Cali         6  1  3/0  2   5- 5   9":
        "col98:566: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Dep. Cali               6  2  0/1  3  10-10   7":
        "col98:567: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Dep. Indep. Medellín    6  3  1/1  1  10- 5  12":
        "col98:570: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Once Caldas             6  3  1/1  1   6- 5  12":
        "col98:571: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Atl. Nacional           6  1  2/1  2   7- 8   8":
        "col98:572: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Envigado FC             6  0  1/2  3   2- 7   4":
        "col98:573: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Atl. Junior             6  3  2/1  0  16- 9  14":
        "col98:576: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Atl. Bucaramanga        6  2  2/2  0  10- 6  12":
        "col98:577: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Dep. Unicosta           6  1  1/2  2  11-11   7":
        "col98:578: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Un. Magdalena           6  0  1/1  4   8-19   3":
        "col98:579: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Once Caldas            14  8  4/1  1  27-11  33":
        "col98:592: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Dep. Cali              14  6  2/3  3  17-12  25":
        "col98:593: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Dep. Quindío           14  6  4/1  3  25-18  27":
        "col98:594: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Envigado FC            14  5  3/2  4  14-14  23":
        "col98:595: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "5.Millonarios            14  5  2/3  4  15-16  22":
        "col98:596: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "6.Un. Magdalena          14  4  0/3  7  18-24  15":
        "col98:597: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "7.Atl. Junior            14  1  3/2  8  20-30  11":
        "col98:598: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "8.Indep. Santa Fé        14  2  1/4  7   8-19  12":
        "col98:599: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Atl. Nacional          14  8  4/1  1  30-16  33":
        "col98:602: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Dep. Indep. Medellín   14  7  3/2  2  28-16  29":
        "col98:603: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Dep. Tuluá             14  4  3/4  3  22-20  22":
        "col98:604: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Atl. Bucaramanga       14  4  3/3  4  22-21  21":
        "col98:605: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "5.CD América Cali        14  5  0/4  5  17-20  19":
        "col98:606: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "6.Dep. Tolima            14  3  4/3  4  15-19  19":
        "col98:607: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "7.Atl. Huila             14  4  2/1  7  20-21  17":
        "col98:608: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "8.Dep. Unicosta          14  2  0/1 11  15-36   7":
        "col98:609: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Dep. Indep. Medellín   50 23  7/10 10  80- 45  93              [79-45]":
        "col98:805: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "8.Millonarios            50 16  8/11 15  57- 59  75":
        "col98:810: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "12.Dep. Tuluá             50 14  8/11 17  64- 79  69":
        "col98:815: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "13.Atl. Bucaramanga       50 14  7/11 18  59- 75  67":
        "col98:816: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Atl. Junior            50 24 13 15 72-68 79":
        "col99:747: V+E+D (24+13+15 = 52) diferente de J (50) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "4.Dep. Indep. Medellín   50 19 19 13 68-58 76":
        "col99:749: V+E+D (19+19+13 = 51) diferente de J (50) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
}
