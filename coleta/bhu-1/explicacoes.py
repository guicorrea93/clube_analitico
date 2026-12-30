"""Correções e casos especiais da liga do Butão, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (temporada, nº) -> (texto
  da página, texto corrigido, motivo).
- JOGO_CORRIGE: jogos da RSSSF com placar, mando ou data a corrigir (ou só a divergência anotada): chave (temporada,
  mandante, visitante) -> {"gm", "gv", "data", "mandante", "visitante" (os que mudam), "motivo"}.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada.
- ARTILHEIRO: o artilheiro publicado (a RSSSF em 2007 e 2016; o quadro do artigo da temporada na Wikipédia nos anos com
  o número de gols). Nenhuma fonte tem os autores dos gols da liga, fora 2001 e um jogo de 2007.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2001", 1): ("[Auf 13]", "[Aug 13]", "grupo B, 2ª rodada: \"[Auf 13]\" é 13 de agosto (o grupo A jogou em 12, 13 e 14/08)"),
}
JOGO_CORRIGE: dict = {
    # a conferência com o Soccerway (pendência de fonte de 30/12/2026): só a divergência anotada
    ("2014", "2014-08-06", "Druk United", "Bhutan Clearing"): {
        "motivo": "o Soccerway dá 4-0, a versão \"also reported\" da RSSSF; fica o 4-1 da RSSSF (a tabela não muda)"},
    ("2014", "2014-08-19", "Bhutan Clearing", "Druk United"): {
        "motivo": "o Soccerway dá 1-5, a versão \"also reported\" da RSSSF; fica o 0-5 da RSSSF (a tabela não muda)"},
    ("2016", "2016-08-02", "Paro United", "Ugyen Academy"): {"motivo": "o Soccerway dá a data 17/07/2016"},
    ("2016", "2016-08-11", "Thimphu City", "Druk United"): {"motivo": "o Soccerway dá a data 13/08/2016"},
    ("2019", "2019-06-28", "BFF Academy", "Phuentsholing United"): {"motivo": "o Soccerway dá a data 29/06/2019"},
    ("2019", "2019-09-12", "Thimphu City", "Druk Stars"): {"motivo": "o Soccerway dá a data 11/09/2019"},
    ("2019", "2019-10-24", "High Quality United", "Transport United"): {
        "motivo": "o Soccerway dá o mando trocado (Transport United 4-3 High Quality United)"},
    # pendência de fonte (30/12/2026): o jogo da 1ª rodada que a RSSSF e o ogol põem em 03/06, um mês antes das outras
    ("2016", "2016-06-03", "Paro United", "Druk United"): {
        "data": "2016-07-03", "data_ordem": "2016-06-03",
        "motivo": "data 03/07/2016 pelo Soccerway (Premier League 2016, \"Paro United 1-3 Druk United\", 03/07/2016, 1ª "
                  "rodada, um dia depois dos outros dois jogos da rodada); a RSSSF e o ogol dão 03/06/2016, um mês antes da "
                  "1ª rodada (02/07) e durante a Thimphu League (03/04 a 19/06, Wikipédia en), em que o Druk United jogava"},
    ("2013", "2013-11-03", "Druk Pol", "Thimphu City"): {
        "mandante": "Thimphu City", "visitante": "Druk Pol",
        "motivo": "mando do ogol (Thimphu City 3-3 Druk Pol FC, 03/11/2013): a lista da RSSSF põe o Druk Pol na frente "
                  "nos dois jogos do par (o outro, 1-1 em 28/09, o ogol também dá com o Druk Pol em casa); o empate não "
                  "muda a tabela"},
}
# as diferenças das outras fontes que ficam explicadas (a tabela da RSSSF fecha com os jogos da RSSSF em todas as
# temporadas com os jogos inteiros): temporada -> nota
# (o Soccerway: o feed de resultados das páginas, guardado em data/coleta/bhu-1/soccerway/<ano>.json em 30/12/2026)
TABELA_RSSSF: dict = {
    "2010": "o ogol dá Druk Stars 1-12 Druk Athletic (01/07; a RSSSF 12-1, que fecha a tabela) e as datas um dia antes "
            "das da RSSSF em todos os 42 jogos; fica a RSSSF",
    "2012/13": "o ogol não tem 3 jogos e dá 1-1 em Thimphu City x Ugyen Academy (23/12/2012; a RSSSF 0-1, que fecha a "
               "tabela); fica a RSSSF",
    "2013": "o ogol dá outros placares em 4 jogos (Druk Pol 2-2 Thimphu City, Phuentsholing FC 0-0 Yeedzin, Druk Pol "
            "0-4 Ugyen Academy, Phuentsholing FC 1-0 Thimphu City; a RSSSF 1-1, 1-10, 0-5 e 1-2, que fecham a tabela); "
            "a tabela da Wikipédia dá 15-17 de gols ao Druk Pol (a RSSSF 26-18, que os jogos confirmam, com o 15-1 no "
            "Phuentsholing FC); fica a RSSSF",
    "2014": "o ogol não tem a National League de 2014; o Soccerway tem os 30 jogos, com o mando e a data iguais e o "
            "placar igual em 28 (nos 2 outros, Druk United x Bhutan Clearing, o Soccerway dá a versão \"also reported\" da "
            "RSSSF, 4-0 e 1-5; a tabela não muda)",
    "2015": "a tabela da Wikipédia dá 26-11 ao Thimphu City e 11-37 ao Bhutan Clearing (a RSSSF 27-11 e 11-38, que os "
            "jogos da RSSSF e do ogol confirmam: os 30 placares são iguais); fica a RSSSF",
    "2016": "a tabela da Wikipédia conta a vitória dada ao Ugyen Academy sobre o Paro United (0-3), que a RSSSF diz que "
            "foi revogada (\"1-1 [award of 0-3 revoked]\"), e tem outros gols em 3 clubes; os 25 placares jogados "
            "batem com o ogol; fica a RSSSF; o Soccerway tem os 30, com os placares e os mandos iguais e 2 datas diferentes (02/08 e 11/08)",
    "2017": "o ogol só tem 20 dos 30 jogos, com datas diferentes em 13; o Soccerway tem os 30, com o placar, o mando e a data "
            "iguais aos da RSSSF",
    "2018": "o ogol só tem 12 dos 30 jogos; o Soccerway tem os 30, com o placar, o mando e a data iguais aos da RSSSF (o "
            "Paro FC é \"Paro United\" no Soccerway)",
    "2019": "o ogol só tem 72 dos 90 jogos e dá a toda a rodada a data do primeiro jogo dela (55 datas diferentes); "
            "fica a data da RSSSF; o Soccerway tem os 90, com os placares iguais, 2 datas a um dia (28/06 e 12/09) e 1 mando "
            "trocado (24/10)",
    "2021": "o ogol só tem 72 dos 90 jogos; o Soccerway tem os 90, com o placar, o mando e a data iguais aos da RSSSF (o FC "
            "Gelephu é \"Gel-Sar United\" no Soccerway)",
    "2022": "o ogol dá Royal Thimphu College 1-3 Ugyen Academy (03/11/2022; a RSSSF 1-2, que fecha a tabela) e os dois "
            "jogos do Ugyen Academy com o Paro Rinpung com o Ugyen em casa, o de 01/01/2023 como 6-7 (a RSSSF dá Paro "
            "Rinpung 6-7 Ugyen Academy, que fecha a tabela); fica a RSSSF",
    "2024": "o ogol dá Samtse 0-0 Phuentsholing Heroes (09/10; a RSSSF 1-0, que fecha a tabela); o Phuentsholing Heroes x "
            "Tsirang de 21/08 foi interrompido no intervalo, com 1-3, pela chuva, e o 2º tempo foi jogado em 22/08 "
            "(RSSSF: \"1-6 [second half]\"; o 1-6 é o placar final, como o ogol e a tabela da RSSSF); o Transport United "
            "x Thimphu City de 05/10 (5-5 em campo) foi dado 3-0 ao Transport United (\"Thimphu City fielded five foreign "
            "players simultaneously\")",
    "2025": "o RTC x Paro de 15/09 foi interrompido aos 33 minutos, com 0-0, pela chuva, e os 57 minutos restantes foram "
            "jogados em 16/09 (RSSSF: \"2-0 [remaining 57']\"; o placar final, como o ogol)",
}
ARTILHEIRO: dict = {
    "2007": [{"jogador": "Passang Tshering", "clube": "Transport United", "gols": 28,
              "fonte": "RSSSF (bhutan07: \"Topscorer: Passang Tshering (Transport) 28 goals\")"}],
    "2015": [{"jogador": "Chencho Gyeltshen", "clube": "", "gols": 17,
              "fonte": "Wikipédia (2015 Bhutan National League, quadro: \"top_goalscorer\")"}],
    "2016": [{"jogador": "Chencho Gyeltshen", "clube": "Thimphu FC", "gols": 15,
              "fonte": "RSSSF (bhutan2016: \"15 Tochencho Gyeltshen (Thimphu FC)\"; a Wikipédia dá \"Chencho Gyeltshen\", 15)"}],
    "2017": [{"jogador": "Chencho Gyeltshen", "clube": "", "gols": 22,
              "fonte": "Wikipédia (2017 Bhutan National League, quadro: \"top_goalscorer\")"}],
    "2019": [{"jogador": "Ellon Maxwell", "clube": "", "gols": 39,
              "fonte": "Wikipédia (2019 Bhutan Premier League, quadro: \"top_goalscorer\")"}],
    "2021": [{"jogador": "Yeshi Dorji", "clube": "", "gols": 24,
              "fonte": "Wikipédia (2021 Bhutan Premier League, quadro: \"top_goalscorer\", com a Kuensel)"}],
    "2022": [{"jogador": "Kazuo Homma", "clube": "", "gols": 34,
              "fonte": "Wikipédia (2022 Bhutan Premier League, quadro: \"top_goalscorer\")"}],
    "2024": [{"jogador": "Richard Gadze", "clube": "", "gols": 27,
              "fonte": "Wikipédia (2024 Bhutan Premier League, quadro: \"top_goalscorer\")"}],
}
# REBAIXAMENTO (parecer da revisão de 30/12/2026): o rebaixado que a tabela não marca; temporada -> {clube: (rebaixado,
# a prova)}. De 2019 em diante a RSSSF não diz "Relegated" na Premier League: os de baixo perdem a vaga automática
# ("To Requalify", "not automatically qualified") e vão ao qualificatório da temporada seguinte; só entra o que tem a
# palavra numa fonte (a Wikipédia en, ou a RSSSF no qualificatório) e o clube fora da liga seguinte. 2019 a 2022 ficam
# sem a marca (a RSSSF só diz que não ficaram com a vaga automática, e a Wikipédia não dá o rebaixado).
REBAIXAMENTO: dict = {
    "2007": {"RIHS": (True, "rebaixado na repescagem (RSSSF: \"Promotion/Relegation Playoff\", \"3.RIHS FC ... Relegated\"; "
                            "o Rigzhung, 2º, ficou)")},
    "2023": {c: (True, "rebaixado: sem a vaga automática (RSSSF: \"bottom-4 not automatically qualified for 2024 season\") e "
                       "\"Relegated\" no qualificatório de 2024 (RSSSF bhutan2024, \"Premier League Qualifiers 2024\"); não "
                       "está na liga de 2024")
             for c in ("Ugyen Academy", "Thimphu Raven", "Drukpa")},
    "2024": {c: (True, "rebaixado (Wikipédia en, 2024 Bhutan Premier League: \"R\", \"Relegation\"; a RSSSF: \"To "
                       "Requalify\", e o clube não passou no qualificatório de 2025); não está na liga de 2025")
             for c in ("Phuentsholing Heroes", "Daga United")},
    "2025": {c: (True, "rebaixado (Wikipédia en, 2025 Bhutan Premier League: \"relegated = Samtse, Southern City\"; a "
                       "RSSSF: \"To Requalify\"); não está na liga de 2026")
             for c in ("Southern City", "Samtse FC")},
}
