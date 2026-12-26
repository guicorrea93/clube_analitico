"""Correções e explicações da coleta da 1ª divisão do Quênia, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte ("fonte": o nome
  que vai para a coluna fonte da partida; sem ele, RSSSF).
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha"), o fonte_id da partida sem o
  "rsssf:". "oficial": placar dado fora de campo ((gm, gv); None: o dado não valeu e fica o de campo); "descartar": o
  jogo sai; "inverte": mando e placar trocados; "data": a data certa; "obs": vai para a observação da partida.
- NOTA_JOGO: nota que vai para a observação da partida, sem mudar o jogo: (temporada, "página:linha") -> nota.
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).

Pesquisa de pendências de fonte de 25/12/2026 (agente de pesquisa; decisões do Guilherme de 26/12): A1 a A4, B1 a B9,
C e D1, cada um no lugar dele abaixo (B1 no clubes_ken.py, B9 no ler_rsssf.py e no conferir.py, D1 no edicoes.py).
"""
from __future__ import annotations

_NATION_181099 = "Daily Nation de 18/10/1999 (nationaudio.com, 181099/Sports/Sports10.html)"
EXTRAS: dict[str, list[dict]] = {
    # (B2) a rodada 34 de 1999 só com os clubes na página ("Gor Mahia  -  Brooke Bond", "Eldoret KCC  -  Ulinzi"); o
    # resultado vem do Daily Nation. A edição tem jogos incompletos (a classificação é a tabela reportada)
    "1999": [
        {"mandante": "Gor Mahia", "visitante": "Brooke Bond", "gm": 1, "gv": 0, "rodada": 34, "data": "1999-10-17",
         "fonte": "Daily Nation", "fonte_id": "rsssf:kenya99:512 nation:181099/Sports/Sports10.html",
         "obs": f"resultado do {_NATION_181099}: City Stadium, Nairóbi, gol de Odidi (12'); a página da RSSSF traz o jogo "
                "sem placar"},
        {"mandante": "Eldoret KCC", "visitante": "Ulinzi Stars", "gm": 1, "gv": 1, "rodada": 34, "data": None,
         "fonte": "Daily Nation", "fonte_id": "rsssf:kenya99:510 nation:181099/Sports/Sports10.html",
         "obs": f"resultado do {_NATION_181099}: estádio Kipchoge Keino, Eldoret, gols de Nyangweso (46') e Kilibwa (68'); "
                "rodada de 16 a 18/10/1999; a página da RSSSF traz o jogo sem placar"},
    ],
}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
_FIFA_2008 = ("o tribunal da KFF (IDAT) deu o jogo ao Coast Stars em 23/01/2008, mas a FIFA derrubou a decisão em "
              "28/02/2008 (\"KCB therefore remain at the top level\"): vale o placar de campo, como na tabela da página")
_TORNEIO_2004 = ("o torneio de 8 clubes foi de 11 a 19/09/2004 (\"Sep 11 to 19\", depois da liga oficial, que acabou em "
                 "agosto de 2004; final em 18/09/2004): o ano é 2004, não 2003")
CORRIGE: dict[tuple[str, str], dict] = {
    # (A1) "awarded 2-0 by KPL ... a ruling by FKF to award the match 2-0 to Muhoroni declared void by the KPL": o leitor
    # pegava o 2-0 da decisão anulada (0-2); as tabelas da RSSSF e da Wikipédia contam a vitória do Tusker
    ("2014", "kenya2014:400"): {"oficial": (2, 0),
                                "motivo": "vale o 2-0 dado pela KPL ao Tusker (\"awarded 2-0 by KPL\"); o 2-0 ao Muhoroni "
                                          "dado pela FKF foi anulado pela KPL (\"declared void by the KPL\"); com isso o "
                                          "Tusker e o Muhoroni fecham com a tabela da RSSSF e a da Wikipédia (pesquisa de "
                                          "25/12, A1)"},
    # (A3) 2006/07
    ("2006/07", "kenya07:403"): {"descartar": True,
                                 "motivo": "linha repetida: o Coast Stars 2-3 Red Berets de 15/04/2007 já está na linha "
                                           "400; a tabela conta um jogo só (pesquisa de 25/12, A3)"},
    ("2006/07", "kenya07:455"): {"oficial": None, "obs": _FIFA_2008,
                                 "motivo": "fica o 2-0 de campo do Sony: " + _FIFA_2008 + " (pesquisa de 25/12, A3)"},
    ("2006/07", "kenya07:617"): {"oficial": None, "obs": _FIFA_2008,
                                 "motivo": "fica o 1-1 de campo: " + _FIFA_2008 + " (pesquisa de 25/12, A3)"},
    # (B5) mando: "Nzoia Sugar defeat hosts Kisima Bombers 2-1 in Meru" (Daily Nation de 24/06/2002)
    ("2002", "kenya02:328"): {"inverte": True,
                              "obs": "mando pelo Daily Nation de 24/06/2002 (\"defeat hosts Kisima Bombers 2-1 in Meru\"); "
                                     "a página da RSSSF põe o Nzoia como mandante",
                              "motivo": "mando invertido na página: o Kisima Bombers era o dono da casa, em Meru (Daily "
                                        "Nation de 24/06/2002, \"defeat hosts Kisima Bombers 2-1 in Meru\"; pesquisa de "
                                        "25/12, B5)"},
    # (B8) os 6 jogos dos grupos do torneio de 8 clubes de 2003/04 saíam com o ano de 2003
    **{("2003/04", f"kenya04:{_l}"): {"data": _d, "motivo": _TORNEIO_2004 + " (pesquisa de 25/12, B8)"}
       for _l, _d in ((679, "2004-09-11"), (681, "2004-09-13"), (684, "2004-09-15"), (694, "2004-09-12"),
                      (697, "2004-09-14"), (700, "2004-09-16"))},
}
# nota de jogo (vai para a observação da partida), sem mudar o jogo: (temporada, "página:linha") -> nota
NOTA_JOGO: dict[tuple[str, str], str] = {
    # (B3) RSSSF "abandoned at 2-0"; o Daily Nation de 17/05/1999 dá o jogo inteiro, 2-1, em 16/05: uma contra uma
    ("1999", "kenya99:235"): "o Daily Nation de 17/05/1999 dá o jogo completo, Coast Stars 2-1 Rivatex, em 16/05/1999 "
                             "(a RSSSF: abandonado com 2-0); sem 3ª fonte, fica a RSSSF",
    # (B4) RSSSF 1-2; Daily Nation 0-2
    ("2002", "kenya02:70"): "o Daily Nation dá 0-2 (a RSSSF: 1-2); sem 3ª fonte, fica a RSSSF",
    # (B7) o Mumias x Kangemi aparece três vezes no grupo A de 2004/05 (num turno e returno são dois jogos)
    ("2004/05", "kenya05:126"): "a página traz o Mumias x Kangemi três vezes no grupo A (11/10/2004, 16/01/2005 e "
                                "05/03/2005); este 3-1 e o de 16/01/2005 (mando trocado) podem ser o mesmo jogo, sem fonte "
                                "para dizer qual",
    ("2004/05", "kenya05:386"): "a página traz o Mumias x Kangemi três vezes no grupo A (11/10/2004, 16/01/2005 e "
                                "05/03/2005); este 3-1 e o de 11/10/2004 (mando trocado) podem ser o mesmo jogo, sem fonte "
                                "para dizer qual",
    ("2004/05", "kenya05:500"): "a página traz o Mumias x Kangemi três vezes no grupo A (11/10/2004, 16/01/2005 e "
                                "05/03/2005); sem fonte para dizer qual dos três sobra",
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    "2003/04": [("Nairobi City Stars", "Kawangware excluído em 11 de novembro, sem jogar (\"Kawangware were excluded on Nov "
                                       "11 after failing to play a match\")"),
                ("Mombasa Heroes", "Cook 'N Lite excluído em meados de janeiro por não ir aos jogos fora (\"Cook 'N Lite "
                                   "were excluded mid-January\"); a tabela da página não conta os jogos dele")],
    "2006/07": [("Kangemi United", "desclassificado, com todos os resultados anulados (\"disqualied; all results "
                                   "annulled\")"),
                ("Mumias Sugar", "dissolvido em junho de 2007, com todos os resultados anulados (\"disbanded; all "
                                 "results annulled\")"),
                ("AFC Leopards", "os jogos da liga paralela (KFF PL) não entram na liga unificada (\"all matches from "
                                 "previous leagues are included in the standings, apart from those involving AFC Leopards "
                                 "and Shabana\")"),
                ("Shabana", "os jogos da liga paralela (KFF PL) não entram na liga unificada")],
    "2019/20": ("Sony Sugar", "expulso por não ir a três jogos, com todos os resultados anulados (\"expelled; all results "
                              "annulled\")"),
    "2020/21": ("Zoo FC", "excluído, com todos os resultados anulados (\"excluded; all results annulled\")"),
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1999": [
        "a tabela final \"reportada\" (os 21 clubes com 40 jogos) entra no lugar da tabela do African Soccer do meio da "
        "temporada, que vinha partida em duas, sem o KCB e o Kisumu All Stars (pesquisa de 25/12, D1); o título é do Tusker FC, como na lista da RSSSF (o Mumias, com os "
        "mesmos 73 pontos e na frente pelo saldo, foi punido pelo 10-0 armado contra o Kisumu All Stars: \"the title is "
        "awarded to Tusker\"), e o Mumias segue em 2º",
        "\"Eldoret FC\" é o Rivatex renomeado (\"Rivatex changed name to Eldoret FC during the season\"; Daily Nation de "
        "17/05 e 19/07/1999), não o Eldoret KCC: o Eldoret KCC 1-2 Eldoret FC de 30/10 era lido como KCC x KCC (pesquisa "
        "de 25/12, B1)",
        "dois jogos da rodada 34 que a página traz sem placar entram com o resultado do Daily Nation de 18/10/1999 "
        "(pesquisa de 25/12, B2)",
    ],
    "2000": [
        "\"Eldoret FC\" (o Rivatex renomeado em 1999) é um clube, e o Eldoret KCC é outro: os 9 jogos e a linha do grupo B "
        "do Eldoret FC iam para o Eldoret KCC (pesquisa de 25/12, B1)",
        "grupo de cada jogo pelas tabelas dos dois grupos (as rodadas da página misturam os grupos sem dizer qual é "
        "qual; o título \"Group B\" da tabela do topo marcava todos os jogos como do grupo B; pesquisa de 25/12, B9)",
    ],
    "2001": [
        "a tabela da página é a da RSSSF \"based on known results\" (os números entre colchetes são os da fonte da "
        "página, que não fecham): ela conta os dois jogos abandonados do Coast Stars (3-0 contra o Shabana, \"result "
        "apparently stood\"; 0-2 contra o Mathare United, \"apparently awarded 0-2\") e não conta o Coast Stars 3-2 Sony "
        "Sugar e o AFC Leopards 1-0 Ulinzi Stars de 13-14/10 (linhas 445 e 446); por isso o Coast Stars, o Shabana, o "
        "Mathare, o Sony, o AFC Leopards e o Ulinzi não fecham, e os gols somam 731 na tabela e 733 nos jogos. Os dois "
        "abandonados seguem sem valer (decisão do Guilherme, 26/12; pesquisa de 25/12, A4)",
    ],
    "2002": [
        "o Brooke Bond x Utalii (16/06) e o Shabana x Utalii (15/06), adiados na página (\"ppd\"), não foram jogados "
        "(Daily Nation de 17/06/2002): são dois dos jogos que faltam na tabela (\"missing Brooke Bond vs Utalii, Shabana "
        "vs Utalii\"; pesquisa de 25/12, B6)",
        "grupo de cada jogo pelas tabelas dos dois grupos (as rodadas da página misturam os grupos: o título \"Group B\" "
        "da 1ª rodada marcava 201 jogos como do grupo B; pesquisa de 25/12, B9)",
    ],
    "2003/04": [
        "o torneio de 8 clubes (\"African Competitions Qualifying Playoff\", setembro de 2004) é a fase final, com os "
        "dois grupos de 3, o 3º lugar e a final; os jogos dos grupos iam para a 1ª fase da liga oficial, com o ano de "
        "2003, e davam grupo a jogos da liga (Sony x Chemelil, Coast Stars x Ulinzi; pesquisa de 25/12, B8)",
    ],
    "2004/05": [
        "o Mumias Sugar x Kangemi United aparece três vezes no grupo A (11/10/2004 3-1 para o Mumias fora, 16/01/2005 "
        "3-1 em casa, 05/03/2005 1-0 em casa); dois são iguais com o mando trocado, sem fonte para dizer qual sobra: "
        "ficam os três, com nota (pesquisa de 25/12, B7)",
    ],
    "2020/21": [
        "o AFC Leopards e o Gor Mahia perderam 3 pontos e 2 gols marcados cada um pelo jogo entre eles a que nenhum dos "
        "dois foi (\"both deducted 3 points and 2 goals scored\"): por isso os dois têm 2 gols a menos na tabela que nos "
        "jogos (pesquisa de 25/12, A2)",
    ],
}
