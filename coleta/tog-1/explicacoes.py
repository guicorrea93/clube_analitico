"""Correções e explicações da coleta do campeonato nacional do Togo, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 1997: "11.Gbohloe-su (Aného)  22   3 10  8  11-21  19": vitórias, empates e derrotas somam 21 em 22 jogos (o leitor
    # recusava a linha e o clube sumia da tabela); os pontos (19 = 3 x 3 + 10) e a tabela inteira (79 vitórias e 78
    # derrotas) pedem uma derrota a mais
    ("togo97", 24): ("22   3 10  8", "22   3 10  9",
                     "a linha soma 21 jogos (3 + 10 + 8) em 22; os pontos (19) e a tabela inteira (79 vitórias, 78 derrotas) "
                     "pedem 9 derrotas"),
}
_CAS = ("o resultado dado foi revogado pelo CAS em fevereiro de 2010 (\"awarded revoked by CAS in Feb 2010\"): vale o "
        "placar de campo, como na tabela final (o Maranatha campeão)")
CORRIGE: dict[tuple[str, str], dict] = {
    # 2001, Super Division: "AS Douanes  awd Maranatha  [abandoned at 1-1 in 89' ...; awarded 0-3 to Maranatha]": a nota
    # em três linhas; o leitor lia uma derrota para os dois
    ("2001", "togo01:226"): {"oficial": (0, 3), "motivo": "vitória de 3-0 dada ao Maranatha (\"awarded 0-3 to Maranatha\"; "
                                                          "abandonado com 1-1 aos 89' por invasão de campo), como na tabela"},
    # 2005/06: "Sémassi  n/p Tchaoudjo  [3-0 awarded; Tchaoudjo dns]": o "n/p" é a vitória dada ao Semassi
    ("2005/06", "togo06:309"): {"oficial": (3, 0), "motivo": "vitória de 3-0 dada ao Semassi (\"3-0 awarded; Tchaoudjo "
                                                            "dns\"), como na tabela (28 jogos do Semassi)"},
    # 2009: os dois jogos do Maranatha com jogador irregular, dados aos adversários e devolvidos pelo CAS
    ("2009", "togo09:282"): {"oficial": None, "motivo": _CAS},
    ("2009", "togo09:295"): {"oficial": None, "motivo": _CAS},
    # 2013: "Tchaoudjo  0-3 Maranatha  [apparently awarded; originally reported 0-1]": o 0-3 é o placar dado e o 0-1 o
    # de campo (o leitor lia o contrário)
    ("2013", "togo2013:98"): {"oficial": (0, 3), "campo": (0, 1),
                              "motivo": "o 0-3 é o placar dado (\"apparently awarded\") e o 0-1 o de campo (\"originally "
                                        "reported 0-1\"); a tabela conta o 0-3"},
    # 2014: "ASKO  awd Gbikinti  [awarded 0-3 against both clubs; both forfeited]": a tabela conta 3 gols contra cada um
    ("2014", "togo2014:255"): {"gc_ambos": 3, "motivo": "derrota por 0-3 para os dois (\"awarded 0-3 against both clubs\"): a "
                                                        "tabela conta um jogo, uma derrota e 3 gols contra para cada"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    # 2005/06: "16. Kakadlé FC (Défalé)  Withdrew  Relegated": não jogou nenhum jogo (os três primeiros "n/p", "Kakadlé
    # dns") e não conta na tabela
    "2005/06": ("Kakadlé", "desistiu no começo da temporada (\"Withdrew\"; os jogos com \"Kakadlé dns\") e caiu"),
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_INV = "O ogol troca o mandante e o visitante (mesma data e mesmo placar) em {n}{q}; fica o mando da RSSSF."
_OG_ANO = ("O ogol (2ª fonte) põe {n} jogos um ano depois ({q}) e dá outra data, de dias ou semanas, a outros {m}; fica a "
           "data da RSSSF (os jogos casam pelo par de clubes e pelo placar).")
EXPLICACOES: dict[str, list[str]] = {
    "2017/18": [_OG_ANO.format(n=15, q="as rodadas de 23 a 30 de dezembro de 2017 em dezembro de 2018", m=4),
                "O jogo do ogol que não casa é Kotoko de Lavié x Maranatha (0-3): é o placar dado pelo tribunal; a RSSSF "
                "tem o 0-0 de campo, com o 0-3 dado (\"awarded 0-3; originally 0-0\")."],
    "2018/19": ["O ogol dá outra data (de 4 a 22 dias antes da RSSSF) a 20 jogos; fica a data da RSSSF."],
    "2023/24": ["O ogol dá outra data, de 35 a 48 dias antes da RSSSF, a 39 jogos (31 deles em maio de 2024); fica a "
                "data da RSSSF. Dois jogos do ogol não casam: Gomido x Unisport de Sokodé (0-1, "
                "abandonado pela chuva na RSSSF) e Gbohloé-Su x Gbikinti de Bassar (0-0; 3-0 dado ao Gbohloé-Su na "
                "RSSSF, \"Gbikinti forfeited\")."],
    "2024/25": ["O ogol dá 0-0 em 13 jogos que a RSSSF tem com outro placar (10 deles de janeiro de 2025: parece placar "
                "não lançado) e outro placar em 2 (ASKO Kara x Unisport de Sokodé, 1-0 no ogol e 1-1 na RSSSF; Espoir x "
                "Tambo, 0-1 e 1-1); fica o da RSSSF, que fecha com a tabela final. O ogol dá outra data (7 dias antes) a 6 "
                "jogos de maio de 2025; fica a da RSSSF."],
    "2025/26": ["O ogol dá outro placar em 3 jogos (Gomido x Entente II, 0-0 no ogol e 0-1 na RSSSF; AS OTR x AC "
                "Barracuda, 1-1 e 0-1; ASKO Kara x ASC Kara, 0-1 e 1-1); fica o da RSSSF, que fecha com a tabela final."],
    "1997": ["Linha consertada (ver CONSERTA_TEXTO): o Gbohloé-Su tem 22 jogos e 3 vitórias, 10 empates e 8 derrotas na "
             "página (21); os 19 pontos e a tabela inteira (79 vitórias e 78 derrotas) pedem 9 derrotas. Mesmo assim a "
             "tabela não fecha nos gols (237 marcados e 234 sofridos)."],
    "2004/05": ["Divergência que fica (erro da tabela da RSSSF): na poule A da 1ª fase a tabela dá 4-8 nos gols do OC "
                "Agaza, e a soma da poule não fecha (24 gols marcados e 23 sofridos); os seis jogos do Agaza dão 4-9."],
    "2009": ["Depois da temporada o Maranatha perdeu cerca de 20 jogos por 0-3 (fraude na licença de um jogador) e foi "
             "rebaixado, mas ganhou no CAS em fevereiro de 2010 e ficou campeão (RSSSF; a Wikipédia en cita a RFI: "
             "\"Maranatha sacré champion du Togo sur décision du TAS\"). A página marca como dados só dois jogos (com o "
             "Gomido e com o Etoile Filante), com \"awarded revoked by CAS in Feb 2010\": valem os placares de campo, como "
             "na tabela final (ver CORRIGE)."],
}
