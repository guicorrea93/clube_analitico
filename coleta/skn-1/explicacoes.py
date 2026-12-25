"""Correções e explicações da coleta da 1ª divisão de São Cristóvão e Névis, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2006/07, tabela da fase final: Newtown United com 3 jogos e "2 0 2" (os jogos da página: 2 vitórias e 1 derrota, 5-1)
    ("stkitts07", 187): ("3  2  0  2  5- 1", "3  2  0  1  5- 1", "derrotas da tabela: 2 no lugar de 1 (3 jogos)"),
    # 2010/11: a nota do St Pauls 4-2 St Peters ("abandoned ... result stood") está em quatro linhas, ao lado dos autores
    ("stkitts2011", 228): ("[abandoned at 4-2 in 42'",
                           "[abandoned at 4-2 in 42' as St Peters keeper was sent off but refused to go; result stood]",
                           "nota quebrada em quatro linhas"),
    ("stkitts2011", 229): ("      as St Peters keeper was", "", "pedaço da nota ao lado dos autores"),
    ("stkitts2011", 230): ("      sent off but refused to", "", "pedaço da nota ao lado dos autores"),
    ("stkitts2011", 231): ("go; result stood]", "", "pedaço da nota"),
    # 2008/09: a nota do Newtown United 2-1 Conaree ("abandoned ... result apparently stood") ao lado dos autores e da data
    ("stkitts09", 231): ("[abandoned at 2-1 in 74'",
                         "[abandoned at 2-1 in 74' after attack on referee by Conaree player; result apparently stood]",
                         "nota quebrada em quatro linhas"),
    ("stkitts09", 232): ("      after attack on referee", "", "pedaço da nota ao lado dos autores"),
    ("stkitts09", 233): ("                       by Conaree player;", "", "pedaço da nota ao lado dos autores"),
    ("stkitts09", 234): ("                                          result apparently stood]", "", "pedaço da nota ao lado da data"),
}
# 2019/20: o Super Six e a final foram jogados em novembro e dezembro de 2020 (a temporada parou em março, na pandemia); a
# página dá as datas sem o ano, e o leitor as punha em 2019
for _n in (341, 344, 348, 351, 355, 357, 362, 365, 369, 371, 387, 390):
    CONSERTA_TEXTO[("stkitts2020", _n)] = ("]", ", 2020]", "Super Six e final em 2020 (a data sem o ano ia para 2019)")
CONSERTA_TEXTO[("stkitts2020", 393)] = ("[Dec 19, if necessary]", "[Dec 19, 2020, if necessary]", "final em 2020")
# 2001/02: o turno do Final Four ("Playoffs", "Round 1") vem sem data e herdava a da última rodada da fase de liga
CONSERTA_TEXTO[("stkitts02", 55)] = ("Playoff First Round", "Playoff First Round [date unknown]", "rodada do Final Four sem data")
# 2005/06: a 15ª rodada repete, com a mesma data, os dois jogos da 14ª ("St Paul's United 1-3 St Peter's [inferred; reported
# 0-1]"): a data da 15ª fica desconhecida
CONSERTA_TEXTO[("stkitts06", 156)] = ("[Mar 12]", "[date unknown]", "a 15ª rodada repete a data e os jogos da 14ª")
# 2001/02: "Garden Hotspurs 0-2 Cayon  Rockets" (dois espaços): o leitor punha "Rockets" na observação (SKN1-009)
CONSERTA_TEXTO[("stkitts02", 60)] = ("Cayon  Rockets", "Cayon Rockets", "dois espaços no nome do visitante")
# 1996 e 1997: a nota do jogo em três linhas logo abaixo dele (SKN1-008): vira uma linha só
CONSERTA_TEXTO[("stkitts96", 14)] = ("[Cayon had beaten Newtown in the first half of the season;",
                                     "[Cayon had beaten Newtown in the first half of the season; red card for Mickey Dunrod who "
                                     "thereby was suspended for first match 1997 season]", "nota quebrada em três linhas")
CONSERTA_TEXTO[("stkitts96", 15)] = ("red card for Mickey Dunrod who thereby was suspended for", "", "pedaço da nota")
CONSERTA_TEXTO[("stkitts96", 16)] = ("first match 1997 season]", "", "pedaço da nota")
CONSERTA_TEXTO[("stkitts97", 15)] = ("[match temporarily awarded to Cayon due to suspension of",
                                     "[match temporarily awarded to Cayon due to suspension of Mickey Dunrod, fielded by Cayon; "
                                     "later points awarded to Cayon anyway]", "nota quebrada em três linhas")
CONSERTA_TEXTO[("stkitts97", 16)] = ("Mickey Dunrod, fielded by Cayon; later points awarded to", "", "pedaço da nota")
CONSERTA_TEXTO[("stkitts97", 17)] = ("Cayon anyway]", "", "pedaço da nota")
# 1978: os autores de Chelsea 3-6 Superstars em duas linhas (a 2ª no começo da linha)
CONSERTA_TEXTO[("stkitts78", 42)] = ("Livingstone Ward,", "Livingstone Ward, Christopher Dasent, Phillip, ?, ?]",
                                     "autores em duas linhas")
CONSERTA_TEXTO[("stkitts78", 43)] = ("Christopher Dasent, Phillip, ?, ?]", "", "pedaço dos autores")
CORRIGE: dict[tuple[str, str], dict] = {
    # 2001/02: "Pre-Season Match ? [Sep 23]": jogo de pré-temporada, antes da Round 1 (SKN1-006)
    ("2001/02", "stkitts02:21"): {"descartar": True, "motivo": "jogo de pré-temporada (\"Pre-Season Match ? [Sep 23]\"), "
                                                             "fora da liga"},
    # 2008/09: "Challengers United 3-0 Parsons [not played; apparently awarded]": não foi jogado (SKN1-007)
    ("2008/09", "stkitts09:266"): {"esp": "awd", "motivo": "não disputado; os pontos (3-0) aparentemente dados ao Challengers "
                                                         "United (\"not played; apparently awarded\")"},
}
# rodada que o leitor não acerta: "página:linha" -> (rodada, motivo) (SKN1-009)
RODADAS: dict[str, tuple[int | None, str]] = {
    # 2001/02: os jogos de fevereiro vêm depois de uma tabela parcial, sem rodada (herdavam a "Round 3 [Nov 11]")
    "stkitts02:37": (None, "jogo de fevereiro sem rodada na página"),
    "stkitts02:39": (None, "jogo de fevereiro sem rodada na página"),
    "stkitts02:40": (None, "jogo de fevereiro sem rodada na página"),
    # 2001/02: a "Round 1" do Final Four (o leitor herdava a rodada 3)
    "stkitts02:56": (1, "Round 1 do Final Four"),
    "stkitts02:57": (1, "Round 1 do Final Four"),
}
# observação a mais em jogos: (temporada, "página:linha") -> texto
OBS_JOGO: dict[tuple[str, str], str] = {
    ("2008/09", "stkitts09:266"): "não disputado; aparentemente dado ao Challengers United",
    # SKN1-019: "[Javien Blanchette (also credited to Rasheed Hodge) 2, ...]"
    ("2008/09", "stkitts09:428"): "o gol dos 2' é do Javien Blanchette, também creditado ao Rasheed Hodge (página da RSSSF)",
    # SKN1-012: placar diferente na SKNFA (sknfa.com, eventos da Premier League); fica o da RSSSF até uma 3ª fonte
    ("2015/16", "stkitts2016:52"): "a SKNFA (sknfa.com) dá 4-2; fica o placar da RSSSF",
    ("2016/17", "stkitts2017:59"): "a SKNFA (sknfa.com) dá United Old Road Jets 1-2 Village Superstars (o vencedor muda); fica o "
                                   "placar da RSSSF",
    ("2017/18", "stkitts2018:235"): "a SKNFA (sknfa.com) dá 1-0; fica o placar da RSSSF",
    ("2017/18", "stkitts2018:257"): "a SKNFA (sknfa.com) dá 3-0; fica o placar da RSSSF",
    ("2021/22", "stkitts2021:72"): "a SKNFA (sknfa.com) dá 5-0; fica o placar da RSSSF",
    ("2021/22", "stkitts2021:109"): "a SKNFA (sknfa.com) dá 11-0; fica o placar da RSSSF",
    ("2024", "stkitts2024:229"): "a SKNFA (sknfa.com) dá 3-1; fica o placar da RSSSF",
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    # 2001/02: " 1.Garden Hotspurs 3 3 0 0 10- 2 9" é a tabela depois da 3ª rodada, só com o 1º (SKN1-005)
    ("2001/02", "stkitts02:33"): "tabela depois da 3ª rodada, só com o 1º colocado (não é a final)",
}
# número de clubes da edição quando a página não tem jogo de todos (SKN1-005): temporada -> (número, motivo)
NUM_CLUBES: dict[str, tuple[int, str]] = {
    "2001/02": (7, "a Premier Division tinha 7 clubes; o Blackburns não tem jogo na página"),
}
# 3º colocado que a página dá nas edições sem jogos: temporada -> (nome, fonte) (SKN1-017)
TERCEIROS: dict[str, tuple[str, str]] = {
    "1963": ("Rivals", "RSSSF (stkitts63: \"with Blackpool 2nd, Rivals 3rd\")"),
}
_BT = ("vitória sem placar (\"bt\", \"beat\"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)")
EXPLICACOES: dict[str, list[str]] = {
    "1963": ["campeão e vice pela lista da RSSSF; a página (stkitts63) dá também o 3º, Rivals: entra em 3º, sem números "
             "(SKN1-017)"],
    "1978": ["a página stkitts78 (\"St Kitts league championship 1978 (Carib football league) - First Division\") tem a tabela "
             "de 9 clubes e os jogos de 10/08 a 25/10/1978: 27 com placar, 6 só com o vencedor (\"bt\") e 3 sem resultado "
             "(ficam de fora); a própria página avisa \"table missing three results and nine scores\": a classificação é a "
             "tabela (2 pontos por vitória), com Electrofab Soho e Sun Island Chelsea rebaixados (SKN1-017)",
             "datas no começo da linha (\"10- 8-78\"); o Newtown United 4-3 Santos vem sem data (\"  -  -78\")",
             "clubes: Del Monte Rovers = Rovers FC; Sun Island Chelsea = Chelsea; Electrofab Soho = Soho (clube novo, de Sandy "
             "Point: \"Electrofab Soho (Sandy Point league champions)\", stkitts78)"],
    "1999": ["Premier Division interrompida por um furacão; a página só tem alguns resultados da fase de liga (\"only known "
             "results\") e a final em três jogos (St. Paul's United x Garden Hotspurs)",
             "St. Peter's rebaixado pela página de 2000/01 (\"Relegated to First Division: St. Peter's FC\"): entra no fim da "
             "classificação, sem posição (SKN1-003)"],
    "1976": ["a classificação é a tabela da página (\"final standings or almost\"; uma tabela com um gol a menos que os "
             "sofridos), sem os jogos; 2 pontos por vitória"],
    "1996": ["a página só tem um jogo da fase final (Newtown 1-1 Cayon); campeão Newtown pela página e pela lista"],
    "1997": ["a página só tem a 1ª rodada (Cayon 5-0 Newtown, \"temporarily awarded to Cayon\"); campeão Newtown"],
    "2000/01": ["2 pontos por vitória; \"Championship Playoff\" é o turno entre os quatro primeiros, e a final é em três jogos; "
                "a Division 1 da página fica de fora"],
    "2001/02": ["os \"Playoffs\" são o turno do Final Four (a 3ª rodada sem placar na página); final em dois jogos",
                "o jogo de pré-temporada (\"Pre-Season Match ? [Sep 23]\", Cayon Rockets 1-1 Garden Hotspurs) fica de fora "
                "(SKN1-006); os jogos de fevereiro ficam sem rodada e a \"Round 1\" do Final Four com a rodada 1 (SKN1-009)",
                "a tabela \" 1.Garden Hotspurs 3 3 0 0 10- 2 9\" é a da 3ª rodada (só o 1º): campeão e vice pela lista, sem "
                "números; a Premier Division tinha 7 clubes (o Blackburns não tem jogo na página); rebaixados pela página "
                "(\"Relegated: Blackburns FC and St. Peter's FC\"): o St. Peter's entra no fim, sem posição; o Blackburns "
                "jogou 2002/03 na 1ª divisão e fica sem a marca (SKN1-003, SKN1-005)",
                f"Cayon Rockets bt Village Superstars e Garden Hotspurs bt Newtown United: {_BT}"],
    "2004/05": [f"1º jogo da final St Peter's bt Village Superstars: {_BT}", "o jogo extra da final (\"Final Playoff\") vem "
                "com \"[0-3?]\" na página: fica o placar de campo (1-2)",
                "St. Paul's United com 13 pontos na tabela (3 V, 6 E: seriam 15) e sem nota na página: o ajuste de -2 fica"],
    "2005/06": ["\"Championship Playoff\" é o turno entre os quatro primeiros; o 3º jogo da final não foi jogado (Village "
                "Superstars já tinha vencido os dois)",
                "a 15ª rodada repete os dois jogos da 14ª com a mesma data (St Paul's x St Peter's \"inferred; reported 0-1\" e "
                "Newtown x Garden Hotspurs): ficam os dois, e a data da 15ª fica desconhecida; a classificação é a tabela"],
    "2006/07": ["a tabela da fase final dá ao Newtown United 3 jogos e \"2 0 2\" (os jogos: 2 vitórias e 1 derrota): consertada",
                "28/03/2007: a página põe o Cayon em dois jogos (St Peters 2-1 Cayon e WAHS x Cayon, abandonado): ficam os dois"],
    "2019/20": ["a temporada parou em março de 2020 (pandemia); o Super Six e a final foram jogados em novembro e dezembro de "
                "2020 (a página dá as datas sem o ano)"],
    "2008/09": ["só a SKNFA Digicel Super League 2009: a Premier League da temporada (sem os clubes rebeldes) foi anulada "
                "depois da eleição da federação, e a \"Continuation of Premier League\" ficou de fora"],
    "2010/11": ["St Pauls 4-2 St Peters, abandonado aos 42' (o goleiro do St Peters, expulso, não quis sair): \"result stood\", "
                "o placar vale"],
    "2011/12": ["a página só tem a tabela da fase de liga, o Final Four e a final: a classificação é a tabela publicada"],
    "2023": ["o playoff de acesso e descenso vem no meio da página (antes do Super Six e da final) e fica de fora"],
    "2025/26": ["pontos tirados na tabela: Village Superstars 2 e St. Paul's United 6 (nota da página)"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    # SKN1-003: a frase da página do ano seguinte (a classificação de 1999 só tem campeão e vice: entra no fim, sem números)
    "1999": ("St. Peter's", "RSSSF stkitts00, abertura de 2000/01: \"Relegated to First Division: St. Peter's FC\""),
    # SKN1-004: rebaixados sem a palavra na página, que jogam a 2ª divisão no ano seguinte
    "2002/03": ("Blackburns", "último colocado; joga a Division I de 2003/04 (RSSSF stkitts04, \"7.Blackburns FC 12 0 0 12\")"),
    "2003/04": ("Cayon Rockets", "último colocado; joga a Division I de 2004/05 e sobe (RSSSF stkitts05, \"Cayon promoted\")"),
    "2006/07": ("Cayon Rockets", "Wikipédia en (Cayon Rockets): \"They were relegated from the Saint Kitts Premier Division in "
                                 "2006/07\"; último colocado e fora da tabela de 2007/08 (RSSSF stkitts08)"),
    "2008/09": ("St. Thomas Trinity Strikers", "abaixo da linha de corte da tabela da Super League (RSSSF stkitts09); joga a "
                                               "Division One de 2009/10 e sobe (stkitts2010, \"St. Thomas Strikers promoted\")"),
    "2009/10": [("Clarence Fitzroy Bryant College", "penúltimo colocado; na Division One de 2010/11 (RSSSF stkitts2011, \"CFB "
                                                    "United withdrew\")"),
                ("Washington Archibald High School", "último colocado; joga a Division One de 2010/11 (RSSSF stkitts2011, "
                                                     "\"14.Washington Archibald High School FC\")")],
}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    # SKN1-003: "Relegated: Blackburns FC and St. Peter's FC" (stkitts02), mas o Blackburns joga a Premier de 2002/03 (stkitts03)
    "2001/02": ("Blackburns", "a página dá rebaixado, mas jogou 2002/03 na 1ª divisão"),
}
