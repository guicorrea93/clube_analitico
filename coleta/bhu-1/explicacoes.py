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
# D-75 (BHU1-002, revisão de 02/01/2027): o artilheiro só com duas fontes independentes que batem no nome e nos gols. Só
# 2016 tem duas (a RSSSF e a Wikipédia). 2024: a Wikipédia e a BBS dão 27 (D-324, caso 1); o transfermarkt (BH1L,
# torschuetzenliste saison_id 2023, a de 2024, com os jogos incompletos) dá 23, na fonte. Os de uma
# fonte só saem, com a fonte na observação da edição (ARTILHEIRO_UMA_FONTE); o transfermarkt não tem a lista de 2019 a
# 2023 (saison_id 2018 a 2022 sem dados, consulta de 02/01/2027)
ARTILHEIRO: dict = {
    "2016": [{"jogador": "Chencho Gyeltshen", "clube": "Thimphu FC", "gols": 15,
              "fonte": "RSSSF (bhutan2016: \"15 Tochencho Gyeltshen (Thimphu FC)\"; a Wikipédia dá \"Chencho Gyeltshen\", 15)"}],
    # 2024 (D-324, 02/01/2027): a BBS (a emissora pública do Butão) dá o mesmo número da Wikipédia: duas fontes
    # independentes com o mesmo jogador e os mesmos gols (caso 1); o transfermarkt, com os jogos incompletos, na fonte
    "2024": [{"jogador": "Richard Gadze", "clube": "Paro FC", "gols": 27,
              "fonte": "Wikipédia (2024 Bhutan Premier League, quadro: \"top_goalscorer\", 27 gols) e BBS (bbs.bt/news/"
                       "?p=210276, 21/10/2024, \"Paro FC dominates Bhutan Premier League, secures fourth straight "
                       "championship\": \"their striker Richard Gadze bagging the highest goal scorer award with 27 "
                       "goals\"; Web Archive de 21/10/2024); o transfermarkt (BH1L, torschuetzenliste saison_id 2023, com "
                       "os jogos incompletos) dá 23 (D-75, D-324)"}],
}
_UMA = "; uma fonte só, fica de fora (D-75)"
ARTILHEIRO_UMA_FONTE: dict = {
    "2007": "artilheiro: a RSSSF dá Passang Tshering (Transport United), 28 gols (bhutan07: \"Topscorer: Passang Tshering "
            "(Transport) 28 goals\"); a tabela da Wikipédia cita a RSSSF (a mesma fonte)" + _UMA,
    "2015": "artilheiro: a Wikipédia dá Chencho Gyeltshen, 17 gols (2015 Bhutan National League, \"top_goalscorer\")" + _UMA,
    "2017": "artilheiro: a Wikipédia dá Chencho Gyeltshen, 22 gols (2017 Bhutan National League, \"top_goalscorer\")" + _UMA,
    "2019": "artilheiro: a Wikipédia dá Ellon Maxwell, 39 gols (2019 Bhutan Premier League, \"top_goalscorer\")" + _UMA,
    "2021": "artilheiro: a Wikipédia dá Yeshi Dorji, 24 gols (2021 Bhutan Premier League, \"top_goalscorer\", com a "
            "Kuensel)" + _UMA,
    "2022": "artilheiro: a Wikipédia dá Kazuo Homma, 34 gols (2022 Bhutan Premier League, \"top_goalscorer\", seção sem "
            "fonte)" + _UMA,
}
# REBAIXAMENTO (parecer da revisão de 30/12/2026): o rebaixado que a tabela não marca; temporada -> {clube: (rebaixado,
# a prova)}. De 2019 em diante a RSSSF não diz "Relegated" na Premier League: os de baixo perdem a vaga automática
# ("To Requalify", "not automatically qualified") e vão ao qualificatório da temporada seguinte; entra o que perdeu a
# vaga automática e não voltou pelo qualificatório (fora da liga seguinte). 2020 fica sem a marca (a Wikipédia:
# "relegated = none"; a liga de 2021 veio das ligas distritais).
REBAIXAMENTO: dict = {
    # BHU1-001 (revisão de 02/01/2027): 2019, 2021 e 2022, o mesmo caso de 2023 a 2025, com a mesma prova: sem a vaga
    # automática e fora da liga seguinte (fora do qualificatório ou abaixo das vagas dele). Os que requalificaram (2019
    # High Quality United, Druk Stars, Paro United; 2021 Ugyen Academy, Tensung, Paro Rinpung; 2022 BFF Academy,
    # Tensung) ganharam a vaga no qualificatório e ficam sem a marca (como quem ganha a repescagem)
    "2019": {"Phuentsholing United": (True, "rebaixado (Wikipédia en, 2019 Bhutan Premier League: \"REL\", \"Relegated to "
                                            "2020 Bhutan Super League\"); não jogou o qualificatório (Super League) de 2020 "
                                            "nem a liga de 2020 (RSSSF bhutan2020)")},
    "2021": {"Gomo": (True, "rebaixado: sem a vaga automática (RSSSF: \"bottom-5 not automatically qualified for 2022 "
                            "season\") e fora do qualificatório de 2022 (RSSSF bhutan2022, \"Premier League Qualifiers "
                            "2022\"); não está na liga de 2022"),
             "FC Gelephu": (True, "rebaixado: sem a vaga automática (RSSSF: \"bottom-5 not automatically qualified for 2022 "
                                  "season\") e 7º no qualificatório de 2022 (RSSSF bhutan2022, \"Gel-Sar United FC\"), abaixo "
                                  "das 6 vagas; não está na liga de 2022")},
    "2022": {c: (True, "rebaixado: sem a vaga automática (RSSSF: \"bottom-4 not automatically qualified for 2023 season\") "
                       "e fora do qualificatório de 2023 (RSSSF bhutan2023, \"Premier League Qualifiers 2023\"); não está "
                       "na liga de 2023")
             for c in ("FC Takin", "Paro Rinpung")},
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
