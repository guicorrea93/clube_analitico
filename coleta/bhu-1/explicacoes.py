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
    ("2013", "2013-11-03", "Druk Pol", "Thimphu City"): {
        "mandante": "Thimphu City", "visitante": "Druk Pol",
        "motivo": "mando do ogol (Thimphu City 3-3 Druk Pol FC, 03/11/2013): a lista da RSSSF põe o Druk Pol na frente "
                  "nos dois jogos do par (o outro, 1-1 em 28/09, o ogol também dá com o Druk Pol em casa); o empate não "
                  "muda a tabela"},
}
# as diferenças das outras fontes que ficam explicadas (a tabela da RSSSF fecha com os jogos da RSSSF em todas as
# temporadas com os jogos inteiros): temporada -> nota
TABELA_RSSSF: dict = {
    "2010": "o ogol dá Druk Stars 1-12 Druk Athletic (01/07; a RSSSF 12-1, que fecha a tabela) e as datas um dia antes "
            "das da RSSSF em todos os 42 jogos; fica a RSSSF",
    "2012/13": "o ogol não tem 3 jogos e dá 1-1 em Thimphu City x Ugyen Academy (23/12/2012; a RSSSF 0-1, que fecha a "
               "tabela); fica a RSSSF",
    "2013": "o ogol dá outros placares em 4 jogos (Druk Pol 2-2 Thimphu City, Phuentsholing City 0-0 Yeedzin, Druk Pol "
            "0-4 Ugyen Academy, Phuentsholing City 1-0 Thimphu City; a RSSSF 1-1, 1-10, 0-5 e 1-2, que fecham a tabela); "
            "a tabela da Wikipédia dá 15-17 de gols ao Druk Pol (a RSSSF 26-18, que os jogos confirmam, com o 15-1 no "
            "Phuentsholing City); fica a RSSSF",
    "2015": "a tabela da Wikipédia dá 26-11 ao Thimphu City e 11-37 ao Bhutan Clearing (a RSSSF 27-11 e 11-38, que os "
            "jogos da RSSSF e do ogol confirmam: os 30 placares são iguais); fica a RSSSF",
    "2016": "a tabela da Wikipédia conta a vitória dada ao Ugyen Academy sobre o Paro United (0-3), que a RSSSF diz que "
            "foi revogada (\"1-1 [award of 0-3 revoked]\"), e tem outros gols em 3 clubes; os 25 placares jogados "
            "batem com o ogol; fica a RSSSF",
    "2017": "o ogol só tem 20 dos 30 jogos, com datas diferentes em 13",
    "2018": "o ogol só tem 12 dos 30 jogos",
    "2019": "o ogol só tem 72 dos 90 jogos e dá a toda a rodada a data do primeiro jogo dela (55 datas diferentes); "
            "fica a data da RSSSF",
    "2021": "o ogol só tem 72 dos 90 jogos",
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
