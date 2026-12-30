"""Correções e explicações da coleta da 2ª divisão venezuelana (ven-2), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
_SW = "Soccerway (data/coleta/ven-2/soccerway/)"
_LF = "Liga FUTVE (data/coleta/ven-2/ligafutve/)"
# CORRIGE: além de gm/gv/esp/descartar, aceita data, pen_m, pen_v e inverte (mando trocado: troca clubes e placar)
CORRIGE: dict[tuple[str, str], dict] = {
    # VEN2-012 (parecer de 23/12/2026, parte 3b): três placares da Wikipédia de 2020 que não fecham com a tabela do grupo A
    # da própria página (es_2020: Academia Rey 3-3-4 7-8, Angostura 1-5-4 6-9, UCV 10-4, Llaneros 14-8); o Soccerway dá
    # os três placares que fecham a tabela
    ("2020", "wiki-es_2020:440"): {"gm": 2, "gv": 1, "motivo": f"VEN2-012: 2-1 pelo {_SW} e pela tabela do grupo A da página "
                                                              "(a lista da Wikipédia dá 2-0)"},
    ("2020", "wiki-es_2020:468"): {"gm": 2, "gv": 0, "motivo": f"VEN2-012: 2-0 pelo {_SW} e pela tabela do grupo A da página "
                                                              "(a lista da Wikipédia dá 1-0)"},
    ("2020", "wiki-es_2020:473"): {"gm": 1, "gv": 1, "motivo": f"VEN2-012: 1-1 pelo {_SW} e pela tabela do grupo A da página "
                                                              "(a lista da Wikipédia dá 0-1)"},
    # VEN2-014: os dois jogos estão na 3ª e na 4ª rodada do quadrangular final da página, mas com a data da 2ª e da 1ª
    # (cópia errada; com ela os dois clubes jogavam duas vezes no mesmo dia): vale a data da rodada
    ("2010/11", "wiki-es_2010-11:1058"): {"data": "2011-05-29", "motivo": "VEN2-014: data da 3.ª jornada (29/05/2011); a "
                                                                          "página repete a da 2.ª (22/05), dia em que os dois clubes "
                                                                          "já têm outro jogo"},
    ("2010/11", "wiki-es_2010-11:1088"): {"data": "2011-06-05", "motivo": "VEN2-014: data da 4.ª jornada (05/06/2011); a "
                                                                          "página repete a da 1.ª (15/05), dia em que os dois clubes "
                                                                          "já têm outro jogo"},
    # VEN2-002: as rodadas 32 e 33 do grupo Centro-Occidental de 2026 estão trocadas na Wikipédia (três jogos que não
    # existem, um com o mando invertido, um na rodada e na data erradas); com os jogos da página até a 31ª rodada e os do
    # Soccerway da 32ª à 36ª, a tabela oficial da Liga FUTVE fecha nas 9 linhas (J, V, E, D, GP e GC): saem os cinco, e os
    # jogos certos entram pelo Soccerway (SOCCERWAY_COMPLETA)
    **{("2026", f"wiki-es_2026:{n}"): {"descartar": True, "motivo": f"VEN2-002: {txt}; não está no {_SW}, e sem ele a tabela "
                                                                  "oficial do grupo (Liga FUTVE) fecha nas 9 linhas"}
       for n, txt in ((1941, "Atlético El Vigía 1-1 Barquisimeto SC (rodada 32, 30/09/2026)"),
                      (1947, "Real Frontera 1-2 Atlético Barinas (rodada 32, 30/09/2026)"),
                      (1953, "Deportivo Lara 0-1 Ureña SC (rodada 32, 30/09/2026)"))},
    ("2026", "wiki-es_2026:1970"): {"descartar": True, "motivo": f"VEN2-002: Atlético El Vigía 2-4 Barquisimeto SC (03/10/2026) "
                                                                  f"está com o mando invertido: no {_SW} é Barquisimeto SC 2-4 "
                                                                  "Atlético El Vigía, que fecha a tabela oficial; entra o do Soccerway"},
    ("2026", "wiki-es_2026:1977"): {"descartar": True, "motivo": f"VEN2-002: Deportivo Lara 4-0 Real Frontera é da 32ª rodada, "
                                                                  f"em 30/09/2026 ({_SW}); a página o põe na 33ª, em 04/10; entra o "
                                                                  "do Soccerway"},
    # VEN2-006: a final de 2026 foi decidida nos pênaltis (6-5 para o Barquisimeto) em 28/11 e 06/12/2026 (a Wikipédia não dá
    # datas nem pênaltis)
    ("2026", "wiki-es_2026:2561"): {"data": "2026-11-28", "motivo": f"VEN2-006: data pelo {_SW}"},
    ("2026", "wiki-es_2026:2576"): {"data": "2026-12-06", "pen_m": 6, "pen_v": 5,
                                    "motivo": f"VEN2-006: data pelo {_SW}; pênaltis 6-5 para o Barquisimeto SC pela {_LF} "
                                              "(\"VUELTA: Barquisimeto 1-0 Lara (p. 6-5)\") e pela notícia da liga de 06/12/2026 "
                                              "(\"sellaron el 6-5 final\")"},
    # RC5-495 (30/12/2026): "Minervén FC awd América FC [awarded 3-0, America dns; annulled, América withdrew]": a vitória
    # dada caiu com a desistência do América FC; a tabela do Clausura da página (AC Minervén FC Bolívar 14 8 4 2 37-15 28;
    # "América FC withdrew") não conta o jogo: com ele seriam 15 J e 31 pontos
    ("2007/08", "venez08:1470"): {"esp": "anulado", "gm": None, "gv": None,
                                  "motivo": "RC5-495: \"awarded 3-0, America dns; annulled, América withdrew\" (RSSSF venez08): "
                                            "jogo anulado, não conta; a tabela do Clausura dá ao Minervén 14 J, 8-4-2, 37-15, "
                                            "28 pontos, sem ele"},
}
# VEN2-001, VEN2-017: tabelas da Wikipédia que saem (a fase regular está noutra tabela)
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2024", "wiki-es_2024:218"): "VEN2-001: a tabela \"Apertura\" (14 jogos) é a 1ª metade da fase regular, que a tabela "
                                  "\"Clausura\" (28 jogos) já tem inteira",
    ("2024", "wiki-es_2024:264"): "VEN2-001: a tabela \"Apertura\" (14 jogos) é a 1ª metade da fase regular, que a tabela "
                                  "\"Clausura\" (28 jogos) já tem inteira",
    ("2025", "wiki-es_2025:230"): f"VEN2-017: a fase regular vai pela tabela oficial da {_LF}; a da Wikipédia tem erros de "
                                  "digitação (Angostura FC com 27 pontos, são 22)",
    ("2025", "wiki-es_2025:332"): f"VEN2-017: a fase regular vai pela tabela oficial da {_LF}; a da Wikipédia tem erros de "
                                  "digitação (Real Frontera com 2 derrotas, são 12; Ureña SC 5-10-13, é 4-10-14)",
}
# VEN2-017 (parte 3b): linha de tabela publicada com erro de digitação (V + E + D diferente de J), corrigida pelo que fecha
# com os pontos e o saldo da própria linha: (temporada, "fonte:linha da tabela", nome na página) -> (troca, motivo)
CORRIGE_TABELA: dict[tuple[str, str, str], tuple[dict, str]] = {
    ("2018", "wiki-es_2018:403", "F.A. El Vigía F.C."): (
        {"d": 14}, "VEN2-017: a página dá 36 jogos com 9 vitórias, 13 empates e 18 derrotas (40 jogos); os 40 pontos (9 x 3 + 13) "
                   "e os 36 jogos fecham com 14 derrotas"),
    ("2019", "wiki-es_2019:415", "Fundación AIFI"): (
        {"v": 5}, "VEN2-017: a página dá 12 jogos com 4 vitórias, 1 empate e 6 derrotas (11 jogos); os 16 pontos (5 x 3 + 1), os 12 "
                  "jogos e a tabela acumulada da mesma página (es_2019:481, 12-3-9, com o Apertura 7-2-3) fecham com 5 vitórias"),
    # RC5-403 (parecer de 29/12/2026): mais três linhas com J diferente de V + E + D, corrigidas pelo que fecha com os pontos
    # da própria linha, com o número de jogos do grupo e com os jogos do pacote
    ("2011/12", "wiki-es_2011-12:877", "Atlético Venezuela"): (
        {"v": 12}, "RC5-403: a página dá 18 jogos com 13 vitórias, 6 empates e 0 derrotas (19 jogos); os 42 pontos (12 x 3 + 6), "
                   "os 18 jogos e os jogos do Clausura no pacote (12-6-0, 31-11) fecham com 12 vitórias"),
    ("2014/15", "wiki-es_2014-15:371", "Atlético El Vigía"): (
        {"d": 8}, "RC5-403: a página dá 16 jogos com 7 vitórias, 1 empate e 6 derrotas (14 jogos); os 22 pontos (7 x 3 + 1), os 16 "
                  "jogos de cada clube do grupo (9 clubes, 2 turnos) e os 16 jogos do pacote (7-1-8) fecham com 8 derrotas; os gols "
                  "contra (31 na página, 35 nos jogos) ficam como a página dá"),
    ("2016", "wiki-es_2016:628", "Mineros de Guayana B"): (
        {"d": 18}, "RC5-403: a página dá 28 jogos com 3 vitórias, 7 empates e 19 derrotas (29 jogos); os 16 pontos (3 x 3 + 7), os "
                   "28 jogos de cada clube do grupo Oriental (8 clubes, 4 turnos) e o saldo da linha (23-61, -38) fecham com 18 "
                   "derrotas"),
}
# VEN2-001: a tabela "Clausura" de 2024 da Wikipédia é a fase regular inteira (28 jogos), igual clube a clube à tabela oficial
# da Liga FUTVE (14 de 14 linhas; a página da liga perdeu as dos dois promovidos): fase "" (a fase regular)
FASE_TABELA: dict[tuple[str, str], str] = {("2024", "wiki-es_2024:310"): "", ("2024", "wiki-es_2024:356"): ""}
# VEN2-015, VEN2-022: fase (e grupo) pela faixa de linhas da página da RSSSF, onde o título não basta:
# temporada -> [(página, linha inicial, linha final, fase ou None, grupo ou None)]
FASE_LINHAS: dict[str, list[tuple[str, int, int, str | None, str | None]]] = {
    # "Final" (venez04:826, a final do Torneo Apertura, "Apertura winners: UD Marítimo") fechava o torneio
    "2003/04": [("venez04", 826, 838, "Apertura: Final", None)],
    # a 1ª fase se chama "Ascenso" na página ("Apertura Champions: Deportivo Maracaibo", venez05:1026); a final do ano
    # ("Ascenso Final 2004-05", venez05:1371, "Champions: Aragua FC (promoted)") ficava na 22ª rodada do Clausura
    "2004/05": [("venez05", 639, 1028, "Apertura", None), ("venez05", 1371, 1383, "Final", None)],
    # "Apertura Final [Nov 29, Caracas]" (venez07:1040, "Dep. Anzoátegui SC Apertura Champions"); os grupos da 1ª fase com o
    # nome da página ("Group Centro-Occidental", "Group Centro-Oriental"; antes "A" e "B")
    "2006/07": [("venez07", 1040, 1049, "Apertura: Final", None),
                ("venez07", 637, 650, None, "Centro-Occidental"), ("venez07", 651, 700, None, "Centro-Oriental"),
                ("venez07", 1010, 1023, None, "Centro-Occidental"), ("venez07", 1024, 1039, None, "Centro-Oriental")],
}
# Liga FUTVE (ligafutve.py): edições com as tabelas oficiais da fase regular (VEN2-002, VEN2-017) e com o quadro da fase
# final no lugar dos jogos da Wikipédia (VEN2-003: fases trocadas)
LIGAFUTVE_TABELAS = {"2025", "2026"}
LIGAFUTVE_JOGOS: dict[str, set[str]] = {"2025": {"Quartas de final", "Semifinal", "Final"}}
# Soccerway (soccerway.py): edições em que os jogos da fase regular que faltam na Wikipédia entram pelo Soccerway
# (VEN2-002: as rodadas 19 a 36 de 2026 que a página não tem) e edições com data pelo Soccerway nos jogos de mata-mata sem
# data (VEN2-019; o Soccerway começa em 2019)
SOCCERWAY_COMPLETA = {"2026"}
# VEN2-002 (parecer de 29/12/2026; D-02, D-74): edição -> fase cujos números entram na campanha da classificação pelas tabelas
# oficiais da Liga FUTVE, e não pela soma dos jogos (2026: faltam 4 W.O. 0-3 do CS Marítimo, sem mando nem data nas fontes)
FASE_PELA_TABELA: dict[str, str] = {"2026": ""}
# VEN2-004 (parecer de 29/12/2026): rebaixados que a regra comum (rebaixados_sul) não pega, com a prova: temporada ->
# {clube: nota}. 2005/06: o Torneo de Ascenso y Permanencia (venez06:1296 em diante) fica de fora da edição (é a fase final
# da ven-3), mas é nele que os clubes da 2ª caíram
REBAIXADOS_EXTRA: dict[str, dict[str, str]] = {
    "2005/06": {
        "Unión Atlético El Vigía": "VEN2-004: rebaixado (\"Relegated\" na RSSSF, venez06:1400: 5º do grupo 1, Centro "
                                   "Occidental, do Torneo de Ascenso y Permanencia, 10 jogos 3-2-5, 11 pontos); não joga a 2006/07",
        "Hermandad Gallega": "VEN2-004: rebaixado (\"Relegated\" na RSSSF, venez06:1496: 5º do grupo 2, Centro Oriental, do "
                             "Torneo de Ascenso y Permanencia, 10 jogos 2-5-3, 11 pontos); não joga a 2006/07",
    },
}
SOCCERWAY_DATAS = {"2019", "2020", "2021", "2022", "2023", "2024", "2025", "2026"}
# VEN2-016 (D-75): artilheiro da ficha da Wikipédia só onde a lista "Topscorers" da RSSSF confere (2ª fonte)
TOPS_CONFERIDOS: dict[str, str] = {
    "2002/03": "venez03:933", "2003/04": "venez04:1077", "2004/05": "venez05:1385", "2005/06": "venez06:1288",
    "2006/07": "venez07:1358", "2008/09": "venez09:1684", "2009/10": "venez2010:1353",
}
_TAB_WIKI = "a tabela da Wikipédia em espanhol não bate com os resultados da própria página (diferenças de 1 gol ou de um " \
            "resultado; sem outra fonte com os jogos)"
_TAB_RSSSF = "a tabela da RSSSF não bate com os resultados da própria página (sem outra fonte com os jogos)"
_SO_CAMPEAO = "Sem jogos nem tabelas nas fontes: o campeão e o vice são os da lista da RSSSF (venez2champ.html)."
EXPLICACOES: dict[str, list[str]] = {
    "1944": ["Era amadora: a página da RSSSF de 1943/44 (venez43.html) diz só \"Segunda División 1944 — Champions: La "
             "Salle\". Entra pelo escopo A (o 2º nível de cada época)."],
    "1962": ["O Unión Deportiva Canarias campeão vem só do historial do artigo \"Segunda División de Venezuela\" da Wikipédia "
             "em espanhol (sem vice, sem página da temporada); a lista da RSSSF começa em 1979 (\"the 1979 edition was the "
             "first\"). Entra pelo escopo A, com a fonte única anotada."],
    "1979": ["A RSSSF (venez79.html) dá os 8 participantes e só o primeiro jogo (Aragua FC 1-1 \"Lara\", sem dizer se é o "
             "Endeca-Lara ou o Polisport-Lara): o jogo fica de fora. " + _SO_CAMPEAO],
    "1980": ["O vice é o Unión Deportiva Valera na lista da RSSSF; a Wikipédia em espanhol dá a Unión Deportiva Lara: fica a "
             "RSSSF. " + _SO_CAMPEAO],
    "1986/87": ["VEN2-023 (D-129 A, 16/12/2026): o Peninsulares de Araya (vice) e o Salineros de Araya (campeão de 1990/91) "
                "seguem como clubes separados até uma 2ª fonte (só a Wikipédia em inglês os junta)."],
    "1990/91": ["VEN2-023 (D-129 A, 16/12/2026): o Salineros de Araya (campeão) e o Peninsulares de Araya (vice de 1986/87) "
                "seguem como clubes separados até uma 2ª fonte (só a Wikipédia em inglês os junta)."],
    "1991/92": ["Só a tabela da liguilla final e o desempate do 2º lugar (Llaneros x UD Falcón) na RSSSF (venez92.html)."],
    "1992/93": ["Só as tabelas da primeira fase e da fase final (venez93.html).",
                "VEN2-009 (D-127 A, 16/12/2026): o El Vigía FC (campeão) e o Unión Atlético El Vigía (campeão de 2002/03) "
                "seguem separados até uma 2ª fonte; o Atlético El Vigía (2006/07 em diante) comprou outra licença (RSSSF venez07). "
                "Na ven-copa, o \"El Vigía\" de 2014 em diante passou a ser o Atlético El Vigía, como na ven-1 e na ven-2."],
    "1993/94": ["Só as tabelas do Torneo Apertura (com jogos não disputados) e do Torneo Oficial (venez94.html)."],
    "1994/95": ["A página da RSSSF de 1994/95 traz o \"Torneo Ascenso y Permanencia\", que mistura clubes da 1ª e da 2ª "
                "divisão (a final ULA x Atlético Zamora é a do título da lista): fica de fora. " + _SO_CAMPEAO],
    "1996/97": ["O \"Torneo de Promoción 1997\" da página da RSSSF mistura clubes da 1ª e da 2ª divisão (o Nacional "
                "Táchira, campeão da lista, ganhou o triangular): fica de fora. " + _SO_CAMPEAO],
    "2004/05": ["Os \"Aspirantes 2004-05 (Third Level)\" da página (linha 1401 em diante) são o 3º nível: ficam de fora. A "
                "tabela do Clausura (venez05:1033) dá 20 jogos ao Aragua FC e ao Deportivo Maracaibo, que têm 22 na página "
                "(a final do Clausura): a tabela é só da fase de pontos.",
                "VEN2-015 (parte 3b): a 1ª fase se chama \"Ascenso\" na página, mas é o Torneo Apertura (\"Apertura "
                "Champions: Deportivo Maracaibo\", venez05:1026): fase \"Apertura\"; a final do ano (\"Ascenso Final "
                "2004-05\", Aragua FC 2-0 e 3-2 Deportivo Maracaibo, 08 e 14/05/2005) é a fase \"Final\" (antes ficava na "
                "22ª rodada do Clausura)."],
    "2003/04": ["VEN2-015 (parte 3b): a \"Final\" de dezembro de 2003 (venez04:826, UD Marítimo x Unión Lara FC, "
                "\"Apertura winners: UD Marítimo\") é a final do Torneo Apertura: fase \"Apertura: Final\"; a \"Final\" "
                "do ano é a de maio de 2004 (\"Final 2003-04\", UD Marítimo x Deportivo Anzoátegui)."],
    "2006/07": ["VEN2-015 (parte 3b): a \"Final\" de 29/11/2006 (\"Apertura Final\", venez07:1040, Deportivo Anzoátegui "
                "2-1 Llaneros) é a final do Apertura: fase \"Apertura: Final\". VEN2-022: os grupos da 1ª fase com o nome da "
                "página (\"Centro-Occidental\" e \"Centro-Oriental\"; antes \"A\" e \"B\").",
                "VEN2-010 (parte 3b): o título e o acesso saem da tabela do Clausura (a última fase de liga, 10 clubes, "
                "venez07:1061): abaixo do campeão e do vice, a ordem dela, e depois os que não jogaram o Clausura; a final do "
                "Apertura não passa mais à frente.",
                "VEN2-016 (D-75, parte 3b): o artilheiro (22 gols) fica com a grafia da ficha da Wikipédia, \"Zamir Valoyes\" (o nome do jogador colombiano); a RSSSF escreve \"Samir Baloyes\" na lista (venez07:1358) e nos gols."],
    "2005/06": ["O \"Torneo de Ascenso y Permanencia\" (venez06, linha 1295 em diante) junta os últimos da 2ª divisão com os "
                "primeiros dos Aspirantes (3º nível): fica de fora (como os playoffs contra a 3ª divisão da 2ª argentina). "
                "O \"Trujillanos FC\" desta temporada é o time B (o Trujillanos jogou a 1ª divisão).",
                "VEN2-010 (parte 3b): o título e o acesso saem da tabela do Clausura (\"Championship Zone\", 10 clubes, "
                "venez06:1009): abaixo do campeão e do vice, a ordem dela, e depois os que não jogaram o Clausura; a final do "
                "Apertura (UPEL Nacional x Deportivo Galicia) não passa mais à frente.",
                "VEN2-004 (parecer de 29/12/2026): o Unión Atlético El Vigía e o Hermandad Gallega são rebaixados: \"Relegated\" "
                "no Torneo de Ascenso y Permanencia (RSSSF venez06:1400, grupo 1, e venez06:1496, grupo 2), que fica de fora da "
                "edição; nenhum dos dois joga a 2006/07. O UCV FC, também \"Relegated\" no grupo 2, veio do 3º nível e não "
                "está na edição."],
    "2007/08": ["Os jogos do América FC (a EF San Tomé levada a Barcelona) e do Caracas FC B com W.O. contam na tabela da "
                "RSSSF de outro jeito (sem o jogo ou com os gols do campo); as outras linhas que não fecham são de 1 gol ou "
                "de um resultado entre a tabela e os jogos da página: " + _TAB_RSSSF + "."],
    "2010/11": ["A página da RSSSF de 2010/11 só tem o Torneo Apertura (o Clausura e a final ficam só no título): o Clausura "
                "e o quadrangular final (\"Serie Final\", campeão Llaneros de Guanare) vêm da Wikipédia em espanhol. Na "
                "matriz do Clausura há jogos sem placar (\"PC\"), que ficam de fora."],
    "2011/12": [f"Diferenças de gols em 5 linhas do Apertura: {_TAB_WIKI}."],
    "2012/13": ["A \"Serie de Promoción y Permanencia\" (os últimos da 2ª com os primeiros da Segunda División B, o 3º nível) "
                f"fica de fora. O \"Mineros de Guayana\" da Serie de Ascenso é o time B (o Mineros jogou a 1ª). {_TAB_WIKI}."],
    "2013/14": [f"A \"Serie de Promoción y Permanencia\" fica de fora (como em 2012/13). {_TAB_WIKI}."],
    "2014/15": [f"O \"Torneo de Promoción y Permanencia 2015\" fica de fora (como em 2012/13). {_TAB_WIKI}; faltam na "
                "página 2 jogos do grupo Centro-Occidental (Atlético Socopó e Policía de Lara)."],
    "2015": ["Torneo de Adecuación: a fase de grupos só tem as tabelas na Wikipédia (os números delas entram na campanha); "
             "os jogos são os da Serie de Ascenso. A \"Permanencia\" (playoff com a Segunda B) fica de fora.",
             "VEN2-024 (D-128 A, 16/12/2026): o Torneo de Adecuación conta título na 2ª divisão (Monagas SC campeão, Deportivo "
             "JBL Zulia vice): a lista da RSSSF, a Wikipédia em espanhol e a em inglês contam, e o torneio deu acesso; a D-47 "
             "(a Adecuación 2015 sem título) vale só para a 1ª divisão.",
             "VEN2-021 (parte 3b): a tabela da Serie de Ascenso (es_2015:492) agora é lida: Monagas SC 25, Deportivo JBL Zulia "
             "17 (saldo +7) e UCV 17 (+4); o JBL é o vice e foi ao playoff de promoção contra o penúltimo da 1ª. Os jogos da "
             "página dão 18 pontos à UCV: a diferença é o Atlético Socopó 1-1 UCV de 14/11/2015 (es_2015:894), que a tabela conta "
             "como vitória de 1-0 do Socopó (fecham as duas linhas; sem outra fonte com os jogos, fica o placar da lista): a "
             "ordem fica JBL 2º (vice da lista e da tabela) e UCV 3º. O playoff do JBL não está na página nem na ven-1."],
    "2016": ["A fase de grupos só tem a tabela na Wikipédia; os jogos são os dos quadrangulares finais e da final.",
             "VEN2-005 (parte 3b): a fase de grupos vai pela \"Tabla acumulada 2016\" de cada grupo (Apertura + Clausura, 28 "
             "jogos; Occidental, Central e Oriental, 24 clubes; antes não era lida e a classificação tinha só os 8 dos "
             "quadrangulares); a tabela geral de 24 clubes da mesma seção repete as três e fica de fora."],
    "2017": ["As tabelas dos hexagonais finais da Wikipédia param na 9ª rodada; os jogos da página têm as 10 rodadas (cada "
             "clube tem um jogo a mais que a tabela). O \"Atlético Falcón\" dos jogos é o UA Falcón das tabelas e o \"Zamora "
             "FC\" do grupo do rebaixamento é o time B. A fase de grupos só tem as tabelas."],
    "2018": ["A Wikipédia só tem as tabelas da fase de grupos e a final (os números das tabelas entram na campanha)."],
    "2019": ["A Wikipédia só tem as tabelas do Apertura e do Clausura e a final."],
    "2023": ["Duas tabelas da Wikipédia diferem de 1 gol ou de um resultado dos jogos da página; a outra tabela da mesma "
             "fase fecha com os jogos."],
    "2024": ["A Wikipédia só tem as tabelas e o mata-mata. VEN2-001 (parte 3b): a tabela \"Clausura\" de cada grupo é a "
             "fase regular inteira (28 jogos), igual clube a clube à tabela oficial da Liga FUTVE nas 14 linhas que a página da "
             "liga mostra (ela perdeu as dos dois promovidos, Yaracuyanos e Anzoátegui FC; revisao/VEN2/oficial_x_pacote.txt); "
             "a \"Apertura\" (14 jogos) é a 1ª metade dela e sai. Antes as duas eram somadas (48 jogos para os finalistas)."],
    "2025": ["A Wikipédia só tem as tabelas da fase regular e parte do mata-mata. Parte 3b: a fase regular vai pelas tabelas "
             "oficiais da Liga FUTVE (as da Wikipédia têm 3 linhas com erro de digitação: VEN2-017) e o mata-mata pelo quadro "
             "da fase final da Liga FUTVE (14 jogos: 8 das quartas, 4 das semifinais e a final), com as datas do Soccerway "
             "(VEN2-003). A Wikipédia lia as semifinais como quartas, não lia as quartas (moldes numa linha só) e dava a final "
             "1-0 e 3-1 sem datas; a Liga FUTVE e o Soccerway dão Titanes FC 1-2 Trujillanos (08/11/2025) e Trujillanos 2-1 "
             "Titanes FC (16/11/2025). O campeão (Trujillanos) e o vice (Titanes FC) são os mesmos."],
    "2026": ["Final Absoluta: Deportivo Lara 1-0 Barquisimeto SC (28/11/2026) e Barquisimeto SC 1-0 Deportivo Lara "
             "(06/12/2026), 6-5 nos pênaltis para o Barquisimeto SC (Liga FUTVE e Soccerway; VEN2-006). Antes, sem datas nem "
             "pênaltis (a Wikipédia não dá).",
             "VEN2-002 (parte 3b): a fase regular vai pelos jogos da Wikipédia (que vêm sem grupo e param antes do fim) e por "
             "31 jogos do Soccerway (as rodadas que a página não tem; 10 deles W.O. contra o CS Marítimo, 0-3), com o grupo de "
             "cada jogo pelas tabelas oficiais da Liga FUTVE (Centro-Occidental, 9 clubes, 32 jogos; Centro-Oriental, 8 "
             "clubes, 28 jogos). No Centro-Occidental, as rodadas 32 e 33 da página estão trocadas (5 jogos saem, ver as "
             "correções) e o grupo fecha com a tabela oficial nas 9 linhas. No Centro-Oriental faltam 4 jogos do CS Marítimo "
             "(contra Monagas SC B, Aragua FC, Deportivo Miranda e Atlético Ávila: derrotas pela tabela oficial, que dá ao "
             "Marítimo 28 jogos, 5-5-18, 16-55; nenhuma fonte baixada tem o mando e a data): ficam de fora, e as 5 linhas desses "
             "clubes não fecham por um jogo. As tabelas da Wikipédia (es_2026:2025 e 2140) são de antes da última rodada (31 e "
             "27 jogos) e não entram.",
             "VEN2-002 (parecer de 29/12/2026; D-02, D-74): na classificação, os números da fase regular são os das tabelas "
             "oficiais da Liga FUTVE (17 clubes; os 4 W.O. 0-3 do CS Marítimo que faltam nos jogos estão nelas), somados aos "
             "jogos das fases finais; antes eram a soma dos jogos. Muda a ordem de quem tem os mesmos pontos de antes: o "
             "Deportivo Italia (51 pontos) passa à frente do Zamora FC B (49), e o Atlético Ávila (20, saldo -17) à frente do CS "
             "Marítimo (20, saldo -39), como no grupo Centro-Oriental. Campeão, vice e 3º não mudam."],
}
