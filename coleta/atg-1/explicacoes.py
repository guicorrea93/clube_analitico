"""Correções e explicações da coleta da 1ª divisão de Antígua e Barbuda, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha"). "obs_extra" acrescenta uma observação ao jogo.
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- TABELAS_FINAIS: tabela que o título faria parecer parcial e é a final da edição: (temporada, "página:linha") -> motivo.
- SEM_RODADA: jogos que a página não põe em rodada: (página, 1ª linha, última linha, motivo).
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixados que a página não marca na linha da tabela: temporada -> [(nome, fonte)].
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> [(nome, motivo)].
- LINHAS_A_MAO: classificação das edições em que a página só dá parte das linhas (sem números ou só com J e pontos):
  temporada -> [linha]; cada linha com a posição da página, o nome como a página escreve, os números que ela dá, a
  observação ("Relegated"), a fonte e a nota.
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2004/05: a 2ª linha dos autores do Villa x English Harbour, com o placar parcial ("Arnold James 4-3 (pen), Everton
    # Gonsalves 5-3;"), era lida como jogo
    ("antig05", 72): ("Arnold James 4-3 (pen), Everton Gonsalves 5-3;", "Arnold James (pen), Everton Gonsalves;",
                      "linha de autores lida como jogo"),
    # 2004/05: o jogo de abertura ("Opening Match (from Round 5)") é o Empire x Hoppers da 5ª rodada, que a página repete lá
    ("antig05", 31): ("Empire          0-3 Hoppers", "(Empire v Hoppers: the Round 5 match, listed there)", "jogo repetido"),
    # 1998/99: dois jogos sem data depois dos de 24/10 (Bassa x Sap, Parham x Liberta) herdavam a data de cima (a linha é vazia)
    ("antig99", 33): ("", "[date unknown]", "jogos sem data"),
    # notas de várias linhas em coluna, ao lado dos jogos de baixo (ATG1-008): a continuação vai para a nota do jogo dela e
    # sai da linha do outro jogo (que ficava com o pedaço da nota alheia)
    ("antig99", 31): ("[originally 2-1, awarded 0-2 to English", "[originally 2-1, awarded 0-2 to English Harbour for "
                      "ineligible player Liberta]", "nota de várias linhas (continua na linha de baixo)"),
    ("antig99", 32): ("Harbour for ineligible player Liberta]", "", "continuação da nota do jogo de cima"),
    # 1998/99: "awraded" (erro de digitação): o placar dado (2-0 para o Parham) não era lido (ATG1-007)
    ("antig99", 35): ("[awraded 2-0", "[awarded 2-0", "erro de digitação (\"awraded\")"),
    ("antig00", 143): ("[players of Liberta were mostly in dressing", "[players of Liberta were mostly in dressing room at "
                       "time of kick-off, claiming to have been informed of other kick-off time]",
                       "nota de várias linhas (continua nas duas linhas de baixo)"),
    ("antig00", 144): ("room at time of kick-off, claiming to have", "", "continuação da nota do jogo de cima"),
    ("antig00", 145): ("been informed of other kick-off time]", "", "continuação da nota do jogo de cima"),
    ("antig05", 239): ("[awarded 0-3; English Harbour did not", "[awarded 0-3; English Harbour did not show up in uniforms]",
                       "nota de várias linhas (continua na linha de baixo)"),
    ("antig05", 240): ("show up in uniforms]", "", "continuação da nota do jogo de cima"),
    ("antig07", 202): ("[awarded 3-0; abandoned at 2-1 in", "[awarded 3-0; abandoned at 2-1 in 79'; referee felt threatened "
                       "by Parham coach]", "nota de várias linhas (continua nas duas linhas de baixo)"),
    ("antig07", 203): ("79'; referee felt threatened by", "", "continuação da nota do jogo de cima"),
    ("antig07", 204): ("Parham coach]", "", "continuação da nota do jogo de cima"),
    ("antig09", 199): ("[awarded 3-0; originally 1-3, Empire", "[awarded 3-0; originally 1-3, Empire fielded ineligible player "
                       "Cahijah Simon]", "nota de várias linhas (continua na linha de baixo)"),
    ("antig09", 200): ("fielded ineligible player Cahijah Simon]", "", "continuação da nota do jogo de cima"),
    ("antig09", 219): ("[abandoned at 3-2 in 81' due to", "[abandoned at 3-2 in 81' due to crowd trouble]",
                       "nota de várias linhas (continua na linha dos autores)"),
    ("antig09", 220): ("crowd trouble]", "", "continuação da nota do jogo de cima"),
    ("antig2011", 193): ("[abandoned at 3-4 in injury", "[abandoned at 3-4 in injury time after All Saints walked off; result "
                         "apparently stood]", "nota de várias linhas (continua nas linhas dos autores)"),
    ("antig2011", 194): ("time after All Saints walked", "", "continuação da nota do jogo"),
    ("antig2011", 195): ("off; result apparently stood]", "", "continuação da nota do jogo"),
    # 2014/15: a continuação da nota do Grenades x Five Islands está na linha da data "[Jan 25]", que se perdia (os 3 jogos de
    # baixo ficavam com 24/01)
    ("antig2015", 166): ("[awarded 0-3; originally 3-0, Grenades", "[awarded 0-3; originally 3-0, Grenades fielded suspended "
                         "player]", "nota de várias linhas (continua na linha da data de baixo)"),
    ("antig2015", 167): ("fielded suspended player]", "", "continuação da nota do jogo de cima (a linha é a data \"[Jan 25]\")"),
    ("antig2015", 169): ("[awarded 3-0; originally 3-1, Urlings", "[awarded 3-0; originally 3-1, Urlings fielded suspended "
                         "player]", "nota de várias linhas (continua na linha de baixo)"),
    ("antig2015", 170): ("fielded suspended player]", "", "continuação da nota do jogo de cima"),
    ("antig2017", 137): ("[awarded 3-0; originally 1-2,", "[awarded 3-0; originally 1-2, Liberta fielded suspended player]",
                         "nota de várias linhas (continua na linha de baixo)"),
    ("antig2017", 138): ("Liberta fielded suspended player]", "", "continuação da nota do jogo de cima"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 1999/00: "Parham awd Liberta [players of Liberta were mostly in dressing room ...]", sem placar: a tabela do grupo B dá
    # ao Parham 5 vitórias (o jogo é uma delas): vitória do Parham por W.O. (ATG1-007)
    ("1999/00", "antig00:143"): {"esp": "wo_m", "motivo": "\"Parham awd Liberta\" sem placar: vitória do Parham (a tabela do "
                                                          "grupo B conta a vitória, sem gols)"},
    # 2014/15: o ogol e a tabela da Wikipédia en dão 3-2; a RSSSF dá 4-2, e a tabela dela fecha com esse placar (ATG1-020)
    ("2014/15", "antig2015:120"): {"obs_extra": "o ogol e a tabela da Wikipédia en de 2014-15 dão 3-2; fica o 4-2 da RSSSF, "
                                               "com que a tabela da página fecha (falta uma 3ª fonte)",
                                  "motivo": "placar divergente entre as fontes (ATG1-020)"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("1998/99", "antig99:40"): "tabela de 20/11/1998, com 6 das 18 rodadas: não é a classificação (a página dá o campeão, o "
                               "vice, os rebaixados e os promovidos)",
}
TABELAS_FINAIS: dict[tuple[str, str], str] = {
    ("2019/20", "antig2020:220"): "\"Table at abandonment\": o campeonato acabou aí (abandonado em 06/10/2020); é a "
                                  "classificação final (ATG1-017)",
}
SEM_RODADA: list[tuple[str, int, int, str]] = [
    ("antig98", 26, 35, "1997/98: os 9 jogos depois da 12ª rodada, sem título de rodada (ATG1-013)"),
    ("antig02", 147, 161, "2001/02: os jogos de dezembro depois da \"Round 15?\", só com a data"),
    ("antig02", 171, 228, "2001/02: os jogos depois da \"Round 18? [Jan 4-7]\", só com a data"),
]
EXPLICACOES: dict[str, list[str]] = {
    "1961": ["a lista de campeões dá o Atomic (\"[*0] Atomic's title in 1961 reportedly was their sixth successive one\")"],
    "1962": ["campeão \"Arsenal\" na lista (\"Arsenal renamed Pan Am Jets between 1962 and 1965\"): o Pan Am Jets, com o "
             "nome da época"],
    "1974/75": ["só a tabela final da página (antig74), com os nomes dos patrocinadores (Instrade Empire, National Supastars, "
                "Seejay Hoppers...); 2 pontos por vitória",
                "o Aston Villa da tabela fica no mesmo clube do Villa Lions / Aston Villa de hoje (D-138 b, opção A): a "
                "Wikipédia en dá o clube como fundado em 1968, como Villa Lions; nenhuma fonte cita o de 1974/75"],
    "1983": ["vice: Empire (\"[*4] Empire finished runners-up 1983, losing out to Lion Hill Spliff on goal difference\", "
             "lista de campeões)"],
    "1983/84": ["a lista de campeões diz que o Empire caiu pela primeira vez em 1984 (\"[*5] ... they were first relegated in "
                "1984 but immediately returned\"): entra rebaixado no fim da classificação, sem posição nem números (a "
                "posição não é conhecida; ATG1-010)"],
    "1984/85": ["3º: Tryum (antig85, \"Tryum FC finished third in their first ever top flight season\")"],
    "1985/86": ["Tryum 9º de 10, rebaixado (antig86, \"Tryum FC finished ninth (from 10) and were relegated\")"],
    "1994/95": ["a página diz que o Tryum caiu (antig95, \"Tryum FC were relegated in spite of winning their first three "
                "matches\"): entra rebaixado no fim da classificação, sem posição nem números (a posição não é conhecida; "
                "ATG1-010)"],
    "1997/98": ["a página começa na 11ª rodada: só parte dos jogos; a classificação é a tabela final da página, com as linhas "
                "que têm posição (1º a 4º, 9º e 10º; o English Harbour, 2º, e o Swamp e o Hoppers só com jogos e pontos); "
                "Parham, Liberta, Glanvilles e Old Road, entre a 5ª e a 8ª posições sem número, ficam na lista dos que jogaram "
                "fora da classificação (D-38); Swamp e Hoppers rebaixados (\"Relegated\")",
                "o Parham x English Harbour da 12ª rodada foi adiado (\"Ppd\") e não entra; os 9 jogos depois da 12ª rodada "
                "ficam sem rodada (a página não diz qual é)"],
    "1998/99": ["\"Partial Results\": só parte dos jogos e uma tabela de 20/11 (6 das 18 rodadas, fora da classificação); "
                "campeão Empire e vice Parham (\"Runners-up\" da página); rebaixados Attackers e Glanvilles (\"Relegated: "
                "Attackers, Glanvilles\"), em 9º e 10º (a página não dá a ordem entre os dois)",
                "Parham 2-0 Liberta dado pelo tribunal (\"awarded 2-0 to Parham, originally draw\"; a página escreve "
                "\"awraded\")"],
    "2000/01": ["a página tem 104 dos 132 jogos (a tabela final, de 22 jogos por clube, é a classificação)",
                "Police e Lion Hill Spliff, 11º e 12º, sem a marca de rebaixado (D-140): a página diz \"after the season, the "
                "relegation of Police and Lion Hill was annulled; they remain at the 1st level\", mas a 1ª de 2001/02 "
                "(antig02) não tem os dois e diz \"Promoted: Liberta and Lion Hill\" (o Lion Hill voltou pela 2ª em 2002)"],
    "2001/02": ["a página tem 90 dos 132 jogos (a tabela final, de 22 jogos por clube, é a classificação)",
                "os jogos de dezembro depois da \"Round 15?\" e os de depois da \"Round 18? [Jan 4-7]\" ficam sem rodada (a "
                "página só dá a data)"],
    "1999/00": ["1ª fase em dois grupos de cinco, com jogos entre os grupos (\"inter-group\"); a página dá algumas rodadas sem "
                "os gols (\"[*i] w/o goals rd i\": vitórias \"bt\"/\"lt\" e empates \"drw\"): as vitórias entram sem placar e "
                "os 7 empates \"drw\" como empate sem placar conhecido",
                "2ª fase (\"Second Stage\") entre os quatro primeiros e três finais (a 1ª abandonada duas vezes, por falta de "
                "luz; o 3-0 dado ao English Harbour foi revogado), com o Empire campeão",
                "Parham x Liberta (06/11): \"Parham awd Liberta\", sem placar: vitória do Parham por W.O. (a tabela do grupo B "
                "conta 5 vitórias do Parham)",
                "rebaixados: a página diz \"Bassa and Liberta relegated\"; o Bassa voltou pela \"Qualifying Playoff 2000\" "
                "(antig01) e jogou a 1ª de 2000/01, por isso fica sem a marca de rebaixado (com a nota)"],
    "2002/03": ["Freemansville x English Harbour e Bassa x Villa Lions \"drw\": empates sem placar conhecido (a tabela, que "
                "os conta, fecha com eles, menos os gols que a página não dá: \"[*i] missing goals of i matches\")",
                "rebaixados os quatro abaixo da linha (7º a 10º): a antig02 diz \"both in 2001/02 and 2002/03, 4 teams will be "
                "relegated\"; a repescagem (\"Promotion/Relegation Playoff\") só manteve o Bassa (6º), e a 1ª de 2003/04 "
                "(antig04) não tem os quatro"],
    "2004/05": ["o jogo de abertura (Empire 0-3 Hoppers) é o da 5ª rodada, que a página repete: entra uma vez",
                "Villa Lions e SAP divergem da tabela em um gol (a página não diz qual placar está errado)"],
    "2005/06": ["a tabela diverge dos jogos nos gols de Empire, Parham, Villa Lions e Hoppers (\"missing goals Dec 30\" e "
                "placares da página que não fecham com a tabela)"],
    "2011/12": ["a página (antig2012) só tem a tabela final, que é a classificação; os 90 jogos vêm do ogol (D-139: edição "
                "2011/12 da Premier Division, cache data/cache/ogol-atg-1/40804.json), só com o placar (as datas do ogol "
                "nas temporadas antigas erram um dia: ficam na observação de cada jogo, a coluna da data fica vazia)",
                "a soma dos jogos do ogol dá a tabela da RSSSF em 7 dos 10 clubes; All Saints United, Willikies e Empire "
                "diferem em um gol (a página não tem os jogos para mostrar em quais placares)"],
    "2014/15": ["SAP 4-2 Urlings (20/12/2014): o ogol e a tabela da Wikipédia en dão 3-2; fica o 4-2 da RSSSF, com que a "
                "tabela da página fecha (falta uma 3ª fonte; ATG1-020)"],
    "2019/20": ["abandonado em 2020 (pandemia de covid-19) com 16 rodadas jogadas, sem campeão; a classificação é a \"Table at "
                "abandonment\" da página"],
    "2022/23": ["fase regular (15 rodadas) e fase final (\"Final Stage\": quatro grupos, rodadas 16 a 18, que levam a "
                "campanha da fase regular); a classificação é a \"Overall Final Table\" (D-74 A)",
                "Liberta 16º, rebaixado: a página diz \"the bottom-2 are relegated\" (só a linha do Five Islands, 15º, tem "
                "\"Relegated\")"],
    "2023/24": ["fase regular (15 rodadas) e fase final (\"Final Stage\": três grupos, rodadas 16 a 20, que levam a campanha "
                "da fase regular); a classificação é a \"Overall Final Table\""],
    "2024/25": ["fase regular (13 rodadas) e fase final (\"Final Stage\": grupos 1 e 2, rodadas 14 a 20, que levam a "
                "campanha da fase regular); a classificação é a \"Overall Final Table\""],
}
# rebaixados que a página não marca na linha da tabela (ATG1-001): temporada -> [(nome, fonte)]
REBAIXADOS_OUTRAS_FONTES: dict[str, list[tuple[str, str]]] = {
    "2002/03": [(n, "antig02 (\"both in 2001/02 and 2002/03, 4 teams will be relegated\"): os quatro abaixo da linha da "
                    "tabela; a repescagem só manteve o Bassa e a 1ª de 2003/04 não tem o clube")
                for n in ("Freemansville", "Villa Lions", "Liberta", "Lion Hill Spliff")],
    "2022/23": [("Liberta", "antig2023 (\"the bottom-2 are relegated\"): o 16º e último")],
    # ATG1-010: edições só com o campeão; o rebaixado da nota entra no fim da classificação, sem posição nem números
    # (listas_rebaixados do código comum, revisão de 24/12; D-38/D-134)
    "1983/84": [("Empire", "lista de campeões da RSSSF (antigchamp, [*5]: \"they were first relegated in 1984 but immediately "
                           "returned\")")],
    "1994/95": [("Tryum", "antig95 (\"Tryum FC were relegated in spite of winning their first three matches\")")],
}
# nota de uma linha da classificação: temporada -> [(nome como a página escreve, nota)]
# ATG1-003 (D-138 b, opção A): a dúvida do Aston Villa de 1974/75, que fica no clube do Villa Lions / Aston Villa de hoje
AV_1974 = ("o Aston Villa desta tabela fica no mesmo clube do Villa Lions / Aston Villa (Antígua) de hoje (D-138 b), com "
           "dúvida: a Wikipédia en dá o clube como fundado em 1968, como Villa Lions, mas nenhuma fonte liga o Aston Villa de "
           "1974/75 a ele")
NOTAS_CLASSIFICACAO: dict[str, list[tuple[str, str]]] = {"1974/75": [("Aston Villa", AV_1974)]}
# rebaixamento que a página marca e depois desfaz: temporada -> [(nome, motivo)]
NAO_REBAIXADOS: dict[str, list[tuple[str, str]]] = {
    "1999/00": [("Bassa", "a página diz \"Bassa and Liberta relegated\", mas o Bassa voltou pela Qualifying Playoff de 2000 "
                          "(antig01) e jogou a 1ª de 2000/01")],
}


def _l(pos, nome, j=None, pts=None, v=None, e=None, d=None, obs="", fonte="", nota=""):
    return {"pos": pos, "nome": nome, "j": j, "v": v, "e": e, "d": d, "gp": None, "gc": None, "pts": pts, "obs": obs,
            "fonte": fonte, "nota": nota}


_LISTA = "lista de campeões da RSSSF (antigchamp.html)"
# classificação das edições em que a página só dá parte das linhas (ATG1-004 e ATG1-010)
LINHAS_A_MAO: dict[str, list[dict]] = {
    "1984/85": [_l(1, "Liberta FC", fonte=_LISTA),
                _l(3, "Tryum", fonte="RSSSF (antig85: \"Tryum FC finished third in their first ever top flight season\")")],
    "1985/86": [_l(1, "Villa Lions", fonte=_LISTA),
                _l(9, "Tryum", obs="Relegated", fonte="RSSSF (antig86: \"Tryum FC finished ninth (from 10) and were relegated\")")],
    "1997/98": [_l(1, "Empire", 18, 32, 8, 8, 2, fonte="RSSSF (antig98)"),
                _l(2, "English Harbour", 18, 29, fonte="RSSSF (antig98: só jogos e pontos)"),
                _l(3, "Sap", 18, 29, 8, 5, 5, fonte="RSSSF (antig98)"),
                _l(4, "Bassa", 17, 26, 7, 5, 5, fonte="RSSSF (antig98)"),
                _l(9, "Swamp", 18, 17, obs="Relegated", fonte="RSSSF (antig98: só jogos e pontos)"),
                _l(10, "Hoppers", 16, 8, obs="Relegated", fonte="RSSSF (antig98: só jogos e pontos)")],
    "1998/99": [_l(1, "Empire", fonte=_LISTA),
                _l(2, "Parham", fonte="RSSSF (antig99: \"Runners-up: Parham\")"),
                _l(9, "Attackers", obs="Relegated", fonte="RSSSF (antig99: \"Relegated: Attackers, Glanvilles\")",
                   nota="posição: a página não tem a tabela final; caíram os dois últimos de 10, em ordem que ela não dá"),
                _l(10, "Glanvilles", obs="Relegated", fonte="RSSSF (antig99: \"Relegated: Attackers, Glanvilles\")",
                   nota="posição: a página não tem a tabela final; caíram os dois últimos de 10, em ordem que ela não dá")],
}
