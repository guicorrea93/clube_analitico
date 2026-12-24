"""Correções e explicações da coleta da 1ª divisão do Congo (Brazzaville), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- APAGA_LINHAS: linhas da página que não são jogo, autor nem data (escalação, árbitro) e o leitor juntava ao texto dos
  gols: (página, primeira linha, última linha) -> motivo.
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- AJUSTA_JOGO: texto dos gols e observação do jogo (nota que o leitor tomou por autor, local que vem num cabeçalho):
  (temporada, "página:linha") -> {"gols_texto": novo texto, "obs": acrescenta à observação, "motivo"}.
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2002: "[datas unknown, before Nov 7]" é cabeçalho de data (os dois jogos de baixo não têm data); o leitor dava a data
    # de 04/11 aos dois e punha o texto como autor do Union Sport 4-1 Olympic (CGO1-022, CGO1-023)
    ("kong02", 29): ("[datas unknown, before Nov 7]", "[dates unknown]",
                     "cabeçalho de data sem dia (\"before Nov 7\"): os dois jogos de baixo ficam sem data"),
    # 2003: "[Sep ?]" sem jogo embaixo (a linha de baixo é texto): saía como autor do SMO 7-1 Socobois (CGO1-022)
    ("kong03", 23): ("[Sep ?]", "", "cabeçalho de data sem dia e sem jogo embaixo"),
    # 2003: a linha do Socobois soma 0-0-2 em 3 jogos; os 3 jogos da página são derrotas (1-7, 1-5, 2-16 = 4-28, 0 pts)
    ("kong03", 61): ("3  0  0  2  4-28", "3  0  0  3  4-28",
                     "a página erra o V+E+D do Socobois (0-0-2 em 3 jogos); os 3 jogos dela são derrotas, 4-28 (CGO1-009)"),
    # 2005: "[at complexe sportif Alphonse Massamba-Débat]" é o local dos dois jogos de baixo, não autor do jogo de cima
    # (o local vai na observação dos dois, AJUSTA_JOGO; CGO1-022)
    ("kong05", 78): ("[at complexe sportif Alphonse Massamba-Débat]", "",
                     "local dos dois jogos de baixo (vai na observação deles), não autor do AS Police 2-0 V.Club"),
    # 2009: "[tba]" ("to be announced") é a data do jogo de baixo, não autor do de cima (CGO1-022)
    ("kong09", 702): ("[tba]", "[date?]", "\"tba\": data do jogo de baixo não conhecida"),
    # 2015: a temporada parou na metade ("the second half was cancelled"): a tabela da metade é a tabela final da edição
    # (o título "Halfway" a tirava da classificação e da conferência, CGO1-006)
    ("kong2015", 22): ("Halfway Table (May 14; based on known results):",
                       "Final Table (season abandoned after 17 rounds, May 14; based on known results):",
                       "a temporada foi abandonada depois do 1º turno: a tabela da metade é a final"),
    ("kong2015", 316): ("Halfway Table (May 14; based on known results):",
                        "Final Table (season abandoned after 17 rounds, May 14; based on known results):",
                        "a temporada foi abandonada depois do 1º turno: a tabela da metade é a final"),
    # 2008: os grupos dos dois "Groupes" (Groupe 1, Pointe-Noire; Groupe 2, Brazzaville) com as mesmas letras viravam um
    # grupo só (o "B" com 6 clubes): 8 grupos, 1A a 2D (CGO1-010)
    ("kong08", 907): ("Group A", "Group 1A", "poule A do Groupe 1 (Pointe-Noire)"),
    ("kong08", 917): ("Group B", "Group 1B", "poule B do Groupe 1 (Pointe-Noire)"),
    ("kong08", 925): ("Group C", "Group 1C", "poule C do Groupe 1 (Pointe-Noire)"),
    ("kong08", 931): ("Group D", "Group 1D", "poule D do Groupe 1 (Pointe-Noire)"),
    ("kong08", 940): ("Group A", "Group 2A", "poule A do Groupe 2 (Brazzaville)"),
    ("kong08", 946): ("Group B", "Group 2B", "poule B do Groupe 2 (Brazzaville)"),
    ("kong08", 955): ("Group C", "Group 2C", "poule C do Groupe 2 (Brazzaville)"),
    ("kong08", 961): ("Group D", "Group 2D", "poule D do Groupe 2 (Brazzaville)"),
}
APAGA_LINHAS: dict[tuple[str, int, int], str] = {
    # 2008: a final com as escalações, os técnicos e o árbitro depois dos autores: o leitor juntava tudo ao texto dos gols
    # e os autores não eram lidos (CGO1-022)
    ("kong08", 988, 995): "escalações e árbitro da final (não são autores de gol)",
}
_KAHOUNGA = ("a página escreve \"Kotoko de Mfoa\"; a tabela de 12 tem o CS Kahounga, não o Kotoko (rebaixado em 1988 e na "
             "repescagem de acesso de 1989): decisão D-104 c")
CORRIGE: dict[tuple[str, str], dict] = {
    # 2008: os 3 jogos da poule A de Pointe-Noire (a tabela tem só 2 clubes; o CARA de Djambala foi para a poule B de
    # Brazzaville depois de faltar ao 1º jogo): o grupo não sai da tabela (CGO1-010)
    ("2008", "kong08:867"): {"grupo": "1A", "motivo": "jogo da poule A do Groupe 1 (Pointe-Noire); CARA de Djambala não compareceu"},
    ("2008", "kong08:881"): {"grupo": "1A", "motivo": "jogo da poule A do Groupe 1 (Pointe-Noire)"},
    ("2008", "kong08:894"): {"grupo": "1A", "motivo": "jogo da poule A do Groupe 1 (Pointe-Noire)"},
    # 2008: o desempate da poule B de Pointe-Noire (ASP x TP Zala, empatados): fase própria (o título como fase deixava as
    # tabelas de baixo nela, CGO1-010)
    ("2008", "kong08:923"): {"fase": "Desempate do grupo", "grupo": "",
                             "motivo": "desempate da poule B do Groupe 1 (\"Pointe-Noire Poule B Playoff\")"},
    # 1989: os 4 jogos do "Kotoko de Mfoa" são do CS Kahounga (Edicao.nomes; decisão D-104 c, CGO1-018)
    ("1989", "kong89:33"): {"nota": _KAHOUNGA, "motivo": "\"Kotoko de Mfoa\" = CS Kahounga (D-104 c)"},
    ("1989", "kong89:40"): {"nota": _KAHOUNGA, "motivo": "\"Kotoko de Mfoa\" = CS Kahounga (D-104 c)"},
    ("1989", "kong89:51"): {"nota": _KAHOUNGA, "motivo": "\"Kotoko de Mfoa\" = CS Kahounga (D-104 c)"},
    ("1989", "kong89:59"): {"nota": _KAHOUNGA, "motivo": "\"Kotoko de Mfoa\" = CS Kahounga (D-104 c)"},
    # 1991: o "Final Match" é o jogo da última rodada, decisivo do título (CGO1-011)
    ("1991", "kong91:13"): {"nota": "jogo decisivo do título: a última rodada, adiada duas vezes (o Etoile seria campeão "
                                    "com o empate)",
                            "motivo": "\"Final Match\": jogo da liga, não uma final"},
}
AJUSTA_JOGO: dict[tuple[str, str], dict] = {
    ("2005", "kong05:79"): {"obs": "no complexe sportif Alphonse Massamba-Débat",
                            "motivo": "local do cabeçalho \"[at complexe sportif Alphonse Massamba-Débat]\""},
    ("2005", "kong05:80"): {"obs": "no complexe sportif Alphonse Massamba-Débat",
                            "motivo": "local do cabeçalho \"[at complexe sportif Alphonse Massamba-Débat]\""},
    ("2013", "kong2013:212"): {"gols_texto": "", "obs": "jogo valeu também pela Coupe du Cinquantenaire de l'Union "
                                                        "Africaine, vencida pelo SMO nos pênaltis (4-2)",
                               "motivo": "a nota do jogo estava no texto dos gols (CGO1-022)"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2011": ["Pigeon Vert: os jogos do Soccerway dão 2 empates (JS Bougainvillées 0-0 e AS Ponténégrine 1-1) e a tabela da "
             "RSSSF só 1 (\"22 10 1 11 28-33 31\", como a da Wikipédia fr): um desses placares é diferente numa das fontes; "
             "sem 3ª fonte, ficam os dois (o jogo do Soccerway e a tabela da RSSSF, que é a classificação)"],
}
