"""Correções e explicações da coleta do campeonato nacional de Ruanda, edição a edição (entram no relatório).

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
    # 2020/21: o segundo play-off da temporada refeita vem com o título "Championship Playoff", mas é o do rebaixamento
    # (os 3º e 4º dos grupos; a tabela marca "Relegated" nos dois últimos)
    ("rwan2021", 329): ("Championship Playoff", "Relegation Playoff",
                        "o título do play-off do rebaixamento repete \"Championship Playoff\" (a tabela de baixo tem "
                        "os 3º e 4º dos grupos e os rebaixados)"),
    # 2006/07: "[date?; before Jul 8]" (o título de data do jogo de baixo, Jeunesse x AS Kigali) era lido como os autores
    # do jogo de cima, e o Jeunesse x AS Kigali ficava com a data de 22/4
    ("rwan07", 144): ("[date?; before Jul 8]", "[date?]",
                      "o título de data \"[date?; before Jul 8]\" era lido como os autores do jogo de cima (o jogo de "
                      "baixo, Jeunesse x AS Kigali, fica sem data: antes de 8/7/2007)"),
    # 2007/08: Military 0-13 APR, com os autores em três linhas (o leitor só junta uma linha de continuação)
    ("rwan08", 182): ("64pen,", "64pen, Mbuyu Twite 15, 58, 67, Elias Uzamukunda 34, 43, Kabange Twite 38, Hegman Ngoma 71, "
                                "Sadou Boubakary 80]",
                      "os autores do 13-0 vêm em três linhas: juntados numa (o leitor só junta uma linha)"),
    ("rwan08", 183): ("Mbuyu Twite 15, 58, 67, Elias Uzamukunda 34, 43,", "", "continuação juntada na linha 182"),
    ("rwan08", 184): ("Kabange Twite 38, Hegman Ngoma 71, Sadou Boubakary 80]", "", "continuação juntada na linha 182"),
    # 2018/19: a rodada 19 (entre a 18 e a 20) vem como "Round 9"
    ("rwan2019", 311): ("Round 9", "Round 19", "a rodada entre a 18ª e a 20ª vem como \"Round 9\" (a 9ª já está na linha "
                                               "154)"),
    # 2019/20: "Rund 9" (a rodada 9): sem o "o", o título não era lido e os jogos ficavam na rodada 8
    ("rwan2020", 142): ("Rund 9", "Round 9", "\"Rund 9\": o título da 9ª rodada sem o \"o\""),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2004: "[date, home/away unknown] Kigali City drw Kiyovu Sport" aparece duas vezes (depois da rodada 11 e depois da
    # 14); o returno é o "SC Kiyovu Sport 1-1 Kigali City" de 2/12: o segundo "drw" é o mesmo jogo repetido
    ("2004", "rwan04:101"): {"descartar": True,
                             "motivo": "a linha \"Kigali City drw Kiyovu Sport\" (data e mando desconhecidos) repete a "
                                       "da linha 90; o returno é o 1-1 de 2/12: fica um só"},
    # 2020/21, grupo C: "AS Kigali 2-1 Etincelles [possibly awarded 3-0]": a tabela do grupo conta o 2-1 (AS Kigali
    # 12-7, Etincelles 7-15); fica o placar de campo
    ("2020/21", "rwan2021:174"): {"oficial": None,
                                  "motivo": "a nota diz \"possibly awarded 3-0\", mas a tabela do grupo conta o 2-1 "
                                            "de campo (AS Kigali 12-7, Etincelles 7-15): fica o 2-1"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    # 2005: a tabela "based on known results" é a soma dos jogos que a página conhece (sem alguns gols); a oficial é a
    # "Reported Final Table" (decisão do Guilherme, 23/12)
    ("2005", "rwan05:17"): "tabela da soma dos jogos conhecidos (\"based on known results\", sem alguns gols): a "
                           "classificação é a \"Reported Final Table\" (decisão do Guilherme, 23/12)",
    ("2005", "rwan05:372"): "tabela da soma dos jogos conhecidos (\"based on known results\", repetida no fim da "
                            "página): a classificação é a \"Reported Final Table\"",
}
_INV = "O ogol troca o mandante e o visitante (mesma data e mesmo placar) em {n}{q}; fica o mando da RSSSF."
_ZERO = ("O ogol dá 0-0 em {n} jogos que a RSSSF tem com outro placar ({q}): é o placar que o ogol põe no jogo sem "
         "resultado; fica o da RSSSF, que fecha com a tabela.")
EXPLICACOES: dict[str, list[str]] = {
    "1989/90": ["A lista da RSSSF dá o Kiyovu Sports campeão, 2-1 na final contra o Panthères Noires (fonte: "
                "sports24ghana), como a Wikipédia en (\"1990\"); a Wikipédia fr, a pt e o ogol dão \"não disputado\". "
                "Entra como edição separada da de 1989, sem jogos (decisão do Guilherme, 23/12)."],
    "2005": ["A soma dos jogos lidos (151 com placar, 31 só com o vencedor) fecha com a tabela \"based on known "
             "results\" da página, menos um gol contra a mais do Kigali City FC, do Renaissance de Kigali e do Mukungwa "
             "FC (a página dá \"[?-0]\" e \"also reported\" em alguns jogos deles); a classificação é a \"Reported Final "
             "Table\", que tem mais gols (os placares que faltam)."],
    "2014/15": [_INV.format(n="1 jogo", q=" (Kiyovu Sports x Musanze FC, 7/3/2015, 2-0)"),
                "O ogol tem 5 jogos sem data e sem rodada com um placar falso (\"19-0\", \"20-0\"), que ficam fora do "
                "casamento (outras_fontes); a RSSSF tem os 5. Datas do ogol diferentes em 3 jogos, casados pelo par de "
                "clubes e pelo placar."],
    "2017/18": ["O ogol tem datas diferentes em 32 jogos (8 com \"2017-02-17\", um ano antes da rodada de 17 e 18/2/2018; "
                "os outros com a data marcada, antes do adiamento), casados pelo par de clubes e pelo placar; fica a data "
                "da RSSSF."],
    "2018/19": ["O ogol tem datas diferentes em 39 jogos (a data marcada, antes do adiamento: várias rodadas inteiras em "
                "14/12/2018, 18/12/2018 e 30/05/2019), casados pelo par de clubes e pelo placar; fica a data da RSSSF."],
    "2023/24": ["O ogol chama o Muhazi United de \"Rwamagana City FC\" (o nome antigo: \"Rwamagana City FC rebranded to "
                "Muhazi United FC\")." ,
                _ZERO.format(n="6", q="a rodada de 8 e 9/12/2023 e AS Kigali x APR, 15/4/2024"),
                "Placar diferente no ogol em 2 jogos (Rayon Sports 2-0 Muhazi United, 6/12/2023: ogol 1-0; Etoile de "
                "l'Est 0-3 Police, 8/12/2023: ogol 0-2): fica o da RSSSF, que fecha com a tabela."],
    "2024/25": ["O ogol chama o Muhazi United de \"Rwamagana City FC\". Nos dois jogos Musanze x Muhazi, o ogol troca as "
                "datas dos dois turnos e dá 1-1 nos dois (a RSSSF: 1-1 no 1º turno, 18/8/2024, e 0-1 para o Musanze no "
                "returno, 26/4/2025); o returno fica sem par no ogol.",
                "Dois jogos suspensos e completados depois (\"remaining 30'\", \"remaining 33'\"): Mukura x Gorilla "
                "(suspenso em 9/3/2025 com 1-0, terminado em 10/3 com 2-0) e Bugesera x Rayon Sports (suspenso em 17/5 "
                "com 2-0, terminado em 21/5 com 2-1). O jogo suspenso fica como abandonado (não vale na tabela) e o "
                "completado com o placar final; o ogol tem só o placar da suspensão (1-0 e 2-0) e os dois ficam sem par.",
                _ZERO.format(n="1", q="Mukura x Muhazi United, 8/2/2025"),
                "Placar diferente no ogol em 2 jogos (Musanze 1-1 Mukura, 19/10/2024: ogol 0-1; Marines 3-1 Mukura, "
                "1/3/2025: ogol 2-1); datas do ogol diferentes em 2 jogos (Gorilla x Etincelles e Police x Rayon Sports, "
                "adiados de março para maio de 2025): fica a RSSSF, que fecha com a tabela."],
    "2025/26": ["A Wikipédia en dá o Al-Hilal de Omdurman campeão (\"league champions\"); a RSSSF, a Wikipédia fr e a "
                "pt dão o APR (o título nacional, decidido pela federação; o mesmo caso da Mauritânia 2024/25). O "
                "Al-Hilal e o Al-Merreikh ficam na tabela, na posição da página, sem situação; o vice é o Rayon Sports, "
                "4º, o melhor ruandês depois do APR."],
}
