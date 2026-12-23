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
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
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
    ("2008 Apertura", "col08:328"): {"descartar": True, "motivo": "jogo suspenso e completado depois: fica a linha do jogo completo (CO-021)"},
    ("2013 Finalización", "col2013:795"): {"descartar": True, "motivo": "jogo suspenso pela chuva e completado depois (CO-021)"},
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
    ("1995/96", "CO-022: as tabelas dos grupos A e B da Copa Mustang I (col96:324 e :337) contam 18 jogos por clube; os jogos "
                "da página dão 19 (as 18 fechas e a fecha 18 de bônus, \"bonus round, returns Fecha 17\", col96:309), e tirar "
                "a fecha de bônus não fecha as tabelas: a página não diz que jogo cada tabela deixa de fora"),
    ("1972", "CO-022: a tabela do Apertura da RSSSF (col72:15) não fecha consigo mesma (gols pró 431 x contra 399, vitórias "
             "125 x derrotas 109): a linha do Unión Magdalena (12-10-4, 28:22) é a dos jogos ao contrário (4-10-12, 18:32), "
             "erro de digitação provável da tabela; os jogos do Magdalena ficam como a Wikipédia dá"),
):
    EXPLICACOES.setdefault(_t, []).append(_x)
