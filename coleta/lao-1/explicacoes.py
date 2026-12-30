"""Correções e casos especiais da liga de Laos, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e notas partidas da página da RSSSF, corrigidos antes da leitura: chave (temporada,
  nº) -> (texto da página, texto corrigido, motivo).
- JOGO_CORRIGE: jogos da RSSSF com placar, mando ou data a corrigir (ou só a divergência anotada): chave (temporada,
  data, mandante, visitante) -> {"gm", "gv", "data", "mandante", "visitante" (os que mudam), "motivo"}.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos ou as outras fontes que ficam (explicadas), por temporada.
- ARTILHEIRO: o artilheiro publicado, só onde duas fontes se conferem (D-75: o quadro do artigo da temporada na Wikipédia
  e a lista do transfermarkt); SEM_ARTILHEIRO: os anos com uma fonte só ou fontes que não batem, com o motivo.
- DIA_CONFIRMADO: o dia com "?" da página (D-246) que uma 3ª fonte confirma contra o dia do ogol: (temporada, mandante,
  visitante, dia) -> nota.
- SEM_HORA: os jogos em que o transfermarkt não confirma a hora do ogol (ficam sem hora, com a nota).
- REBAIXADO: a marca de rebaixado que muda em relação à coluna da tabela da RSSSF (só com prova): (temporada, clube) ->
  (rebaixado?, nota).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2004", 1): ("National University          [earlier reported 2-3;\nPublic Health Ministry    0-1  National Public "
                  "Security      awarded?]",
                  "National University          [earlier reported 2-3; awarded?]\nPublic Health Ministry    0-1  "
                  "National Public Security",
                  "a nota \"[earlier reported 2-3; awarded?]\" do Bank 3-0 National University (16/06) continua na "
                  "linha de baixo, na coluna da direita do Public Health Ministry 0-1 National Public Security: "
                  "juntada na linha do jogo a que pertence"),
    ("2005", 1): ("Na Video                  [awarded 0-3, \nVientiane FC              2-2  MCTPC                      "
                  "University dns]",
                  "Na Video                  [awarded 0-3, University dns]\nVientiane FC              2-2  MCTPC",
                  "a nota do jogo dado National University awd Na Video (13/02, \"[awarded 0-3, University dns]\") "
                  "continua na linha de baixo, na coluna da direita do Vientiane FC 2-2 MCTPC: juntada na linha do "
                  "jogo dado"),
    ("2018", 1): ("Police                     [postponed from Mar 11 due\n"
                  "                                                           to crash Police bus on way\n"
                  "Round 4                                                    to Luang Prabang on Mar 8]",
                  "Police                     [postponed from Mar 11 due to crash Police bus on way to Luang "
                  "Prabang on Mar 8]\nRound 4",
                  "a nota do Luang Prabang United 2-2 Police (17/05, adiado de 11/03) continua em duas linhas, a "
                  "última na linha do título da 4ª rodada: juntada na linha do jogo"),
    ("2022", 1): ("LFF Lao Ford Cup Cup 2022", "LFF Lao Ford Cup 2022",
                  "o índice do topo da página escreve \"LFF Lao Ford Cup Cup 2022\" (\"Cup\" repetido) e o título da "
                  "copa é \"LFF Lao Ford Cup 2022\": sem a correção, os jogos da copa entravam na liga"),
    ("2022", 2): ("Rouund 17 [Aug 7]", "Round 17 [Aug 7]", "\"Rouund 17\" é a 17ª rodada"),
    ("2023", 1): ("Round 14 [Apr 2]", "Round 14 [Jul 2]",
                  "a 14ª rodada (a última) foi em 2 de julho, e não em 2 de abril (\"Round 14 [Apr 2]\"; com 2 de abril "
                  "o Namtha United e o Champasak jogavam duas vezes no mesmo dia, também na 6ª rodada): o artigo da "
                  "temporada na Wikipédia (\"Viengchanh 0–18 Luang Prabang (2 July 2023)\") e os do Luang Prabang FC e "
                  "do Mazda GB (\"On 2 July 2023, Luang Prabang defeated Viengchanh FC 18–0\"); o ogol copia o 2 de "
                  "abril"),
}
JOGO_CORRIGE: dict = {}
# as diferenças das outras fontes que ficam explicadas (a tabela da RSSSF fecha com os jogos da RSSSF em todas as
# temporadas com os jogos inteiros: 2004, 2005, de 2013 a 2020 e de 2022 a 2025/26): temporada -> nota
TABELA_RSSSF: dict = {
    "2004": "a matriz de resultados do artigo da Wikipédia tem 15 casas diferentes da RSSSF e não fecha com a tabela do "
            "próprio artigo (que é a da RSSSF, igual nos 11 clubes): fica a RSSSF; o Bank 3-0 National University de "
            "16/06 tem a nota \"earlier reported 2-3; awarded?\" (com o 3-0 a tabela fecha)",
    "2005": "nenhuma outra fonte tem os jogos; a tabela da Wikipédia (copiada da RSSSF) troca os gols do Bank (16-33; a "
            "RSSSF 35-16, que os jogos confirmam)",
    "2013": "o ogol dá Hoang Anh Attapeu 2-1 Eastern Star (a RSSSF 6-2) e Lao Police 10-0 Pheuanphatthana (a RSSSF "
            "19-3), os dois em 12/06; com os placares da RSSSF a tabela dela fecha; fica a RSSSF",
    "2014": "o ogol dá outro placar em 6 jogos, não tem 2 e dá outras datas em 55 (quase sempre um dia antes); a tabela "
            "da Wikipédia tem um gol a mais ou a menos em 4 clubes; com os placares da RSSSF a tabela dela fecha; fica a "
            "RSSSF; o SHB Champasak x Hoang Anh Attapeu de 27/04 foi abandonado com 0-0 e jogado de novo em 08/05 "
            "(0-3, \"replay\")",
    "2015": "o ogol dá ao IDSEA Champasak United o nome do SHB Vientiane (os 20 jogos dele e 4 do SHB ficam sem par) e "
            "outro placar em 3 jogos; a tabela da Wikipédia tem um gol a mais no SHB Vientiane e no EDL; com os "
            "placares da RSSSF a tabela dela fecha; fica a RSSSF; Lao Toyota e Lanexang United empataram em pontos "
            "(48), e o título foi pelo confronto direto (\"[2 1 1 0 3-1 4]\", RSSSF)",
    "2016": "o ogol não tem jogos; a tabela da Wikipédia dá 60-83 de gols ao IDSEA Champasak United (a RSSSF 19-60, que "
            "os jogos confirmam)",
    "2017": "a tabela da Wikipédia dá 46-10 ao Lao Toyota e 21-31 ao Vientiane United (a RSSSF 48-12 e 21-39, que os "
            "jogos da RSSSF e do ogol confirmam); o Police x TIP Savan de 01/07 foi abandonado (\"at 1-1?\") e jogado de "
            "novo em 02/08 (3-2, \"replay\")",
    "2018": "o Luang Prabang United 2-2 Police (17/05, \"postponed from Mar 11 due to crash Police bus on way to Luang "
            "Prabang on Mar 8\", RSSSF) e o Lao Army 3-2 Police (09/05) o ogol dá em 10/03, sem par na conferência",
    "2019": "o Young Elephant x Lao Army de 17/08 foi interrompido pela chuva aos 81 minutos, com 3-1, e os 9 minutos "
            "restantes foram jogados em 18/08 (4-1, o placar final, como a RSSSF e o ogol); o ogol dá 4 jogos do "
            "Lao Toyota de março a maio, e a RSSSF de junho a julho (adiados, ao que parece), sem par na conferência",
    "2022": "o ogol não tem jogos; a tabela da Wikipédia (\"update=20 August 2022\") tem outros gols em todos os 7 clubes, "
            "com as mesmas vitórias, empates e derrotas; com os placares da RSSSF a tabela dela fecha; fica a RSSSF",
    "2024/25": "o ogol dá outro placar em 10 jogos (6 deles 0-0, que parecem jogos sem o placar lançado, e o Ezra 12-0 "
               "Viengchanh de 03/11 invertido); a tabela da Wikipédia tem outros gols no Lao Army e no Namtha United; "
               "com os placares da RSSSF a tabela dela fecha; fica a RSSSF",
    "2025/26": "o ogol não tem o Savannakhet FC 0-4 Lao Army de 14/02/2026; a matriz da Wikipédia dá Master 7 1-2 Namtha "
               "United (a RSSSF e o ogol 0-2); a tabela da Wikipédia tem um gol a mais ou a menos em 4 clubes; com os "
               "placares da RSSSF a tabela dela fecha; fica a RSSSF",
}
# D-75 (artilheiro só com duas fontes que se conferem), conferido em 30/12/2026 com o transfermarkt (torschuetzenliste,
# wettbewerb LAO1: saison_id 2021 = 2022, 2022 = 2023, 2024 = 2024/25, 2025 = 2025/26; nada antes de 2020)
_TM = "transfermarkt (Lao League 1, lista de artilheiros, saison_id {s}: {j}, {c}, {g})"
ARTILHEIRO: dict = {
    "2022": [{"jogador": "Keoviengphet Liththideth", "clube": "Master 7", "gols": 15,
              "fonte": "Wikipédia (2022 Lao League 1, quadro: \"top_goalscorer\") e "
                       + _TM.format(s=2021, j="Keoviengphet Lithideth", c="Master 7 FC", g=15)}],
    "2023": [{"jogador": "Rafinha", "clube": "Master 7", "gols": 18,
              "fonte": "Wikipédia (2023 Lao League 1, quadro: \"top_goalscorer\") e "
                       + _TM.format(s=2022, j="Rafinha", c="Master 7 FC", g=18)}],
    "2024/25": [{"jogador": "Takumu Nishihara", "clube": "Young Elephant", "gols": 26,
                 "fonte": "Wikipédia (2024–25 Lao League 1, quadro: \"top_goalscorer\") e "
                          + _TM.format(s=2024, j="Takumu Nishihara", c="Young Elephants", g=26)}],
    "2025/26": [{"jogador": "Koki Narita", "clube": "Ezra", "gols": 22,
                 "fonte": "Wikipédia (2025–26 Lao League 1, quadro: \"top_goalscorer\") e "
                          + _TM.format(s=2025, j="Koki Narita", c="Ezra FC", g=22)}],
}
SEM_ARTILHEIRO: dict = {
    "2004": "só a RSSSF (laos04: \"Topscorers: 24 Bounlap Khenkittisack (MCTPC)\"); a Wikipédia e o transfermarkt não têm",
    "2005": "só a RSSSF (laos05: \"Topscorer: 24 Vongsackda Chansavang (Lao Journalists' Association)\")",
    "2010": "só a RSSSF (laos2010: \"Topscorer: 17 Lamnao Singto (MPWT)\")",
    "2015": "só a Wikipédia (2015 Lao Premier League: Kazuo Homma, Lao Toyota, 17); o transfermarkt não tem a lista",
    "2016": "só a Wikipédia (2016 Lao Premier League: Abu Kamara, 19); o transfermarkt não tem a lista",
    "2020": "a Wikipédia (2020 Lao League 1) dá o Keoviengphet Liththideth com 10 e o transfermarkt (saison_id 2019) dá o "
            "Laércio (Lao Toyota) e o Keoviengphet Lithideth (Master 7) com 12",
}
# a marca de rebaixado conferida com a página e a temporada seguinte (30/12/2026)
REBAIXADO: dict = {
    ("2004", "Thongkahnkham South"): (True, "caiu: a RSSSF (laos04) dá \"Relegation Playoff\" (sem o resultado) e o clube "
                                            "jogou a Lao League 2 de 2005 (RSSSF laos05: \"Thongkahnkham South (village)\", "
                                            "5º na \"Top Final Table\")"),
    ("2012", "Eastern Star (Laos)"): (False, "a RSSSF (laos2012) o dá como \"Relegated\", mas ele foi readmitido: \"top "
                                             "level extended to 12 clubs 2013; ... as Eastern Star FC were readmitted\" "
                                             "(jogou a liga de 2013)"),
}

# a hora do ogol (já no fuso de Laos) que o transfermarkt (gesamtspielplan, hora da Europa Central) não confirma: o jogo
# fica sem hora, com a nota (conferência de 30/12/2026; fontes.FUSO)
SEM_HORA: dict = {
    ("2024/25", "2024-10-02", "Young Elephant", "Champasak Avenir"): "o ogol dá 16:00 e o transfermarkt 19:00",
    ("2025/26", "2025-10-01", "Ezra", "Luang Prabang FC"): "o ogol dá 16:00 e o transfermarkt 15:00",
    ("2025/26", "2025-10-04", "Ezra", "Salavan United"): "o ogol dá 15:30 e o transfermarkt 16:00",
    ("2025/26", "2025-10-04", "Luang Prabang FC", "Viengchanh"): "o ogol dá 15:30 e o transfermarkt 16:00",
    ("2025/26", "2025-10-18", "Ezra", "Lao Army"): "o ogol dá 15:30 e o transfermarkt 16:00",
    ("2025/26", "2025-10-19", "Savannakhet FC", "Salavan United"): "o ogol dá 15:30 e o transfermarkt 16:00",
    ("2025/26", "2025-10-19", "Namtha United", "Luang Prabang FC"): "o ogol dá 15:30 e o transfermarkt 16:00",
    ("2025/26", "2025-10-19", "Champasak Avenir", "Young Elephant"): "o ogol dá 15:30 e o transfermarkt 16:00",
    ("2025/26", "2025-10-19", "Viengchanh", "Master 7"): "o ogol dá 15:30 e o transfermarkt 16:00",
    ("2025/26", "2025-10-25", "Lao Army", "Salavan United"): "o ogol dá 15:30 e o transfermarkt 16:00",
    ("2025/26", "2025-10-26", "Viengchanh", "Champasak Avenir"): "o ogol dá 15:30 e o transfermarkt 16:00",
    ("2025/26", "2025-11-01", "Lao Army", "Master 7"): "o ogol dá 15:30 e o transfermarkt 16:00",
    ("2025/26", "2025-11-01", "Young Elephant", "Namtha United"): "o ogol dá 15:30 e o transfermarkt 16:00",
    ("2025/26", "2025-11-02", "Viengchanh", "Salavan United"): "o ogol dá 15:30 e o transfermarkt 16:00",
    ("2025/26", "2025-11-02", "Champasak Avenir", "Savannakhet FC"): "o ogol dá 15:30 e o transfermarkt 16:00",
    ("2025/26", "2025-11-05", "Viengchanh", "Namtha United"): "o ogol dá 15:30 e o transfermarkt 16:00",
    ("2025/26", "2025-11-06", "Salavan United", "Master 7"): "o ogol dá 15:30 e o transfermarkt 16:00",
    ("2025/26", "2025-11-06", "Young Elephant", "Ezra"): "o ogol dá 15:30 e o transfermarkt 16:00",
}

# 2014-0090 (pedido da revisão de 30/12/2026): Savan United 0-0 Ezra vem na página como "[May 18?]" logo depois dos jogos
# da 3ª rodada; o ogol dá 08/03 (o dia da 3ª rodada, com o mando trocado), mas o ogol põe todos os jogos do Savannakhet
# do começo da liga no dia da rodada (1ª, 2ª e 4ª: 22/02, 01/03 e 15/03), que a RSSSF dá adiados (25/05, 22/04 e
# 24/04). O transfermarkt (gesamtspielplan 2014, 3ª rodada) dá Savannakhet FC x Ezra FC em 18/05/2014: o jogo foi adiado
DIA_CONFIRMADO: dict = {
    ("2014", "Savan United", "Ezra", "2014-05-18"):
        "adiado da 3ª rodada para 18/05/2014: a página dá \"[May 18?]\" e o transfermarkt (3ª rodada, Savannakhet FC x "
        "Ezra FC) 18/05/2014; o ogol dá o dia da rodada (08/03), com o mando trocado",
}
