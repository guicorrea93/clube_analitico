"""Correções e casos especiais da liga do Afeganistão, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (temporada, nº) -> (texto
  da página, texto corrigido, motivo).
- JOGO_CORRIGE: jogos da RSSSF com mando ou placar a corrigir: chave (temporada, data, mandante, visitante) -> {"gm",
  "gv", "mandante", "visitante" (os que mudam), "motivo"}.
- TABELA_RSSSF: as diferenças das outras fontes que ficam explicadas, por temporada (a tabela da RSSSF fecha com os jogos
  da RSSSF em todas as edições com os jogos inteiros).
- ARTILHEIRO: o artilheiro publicado (o quadro do artigo da temporada na Wikipédia, nos anos com o número de gols).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2013", 1): (" 4.De Spinghar Bazan FC", " 3.De Spinghar Bazan FC",
                  "grupo 1: a tabela dá \"4.\" ao De Spinghar Bazan (3 pontos) e \"3.\" ao Mawjhai Amu (1 ponto), nessa "
                  "ordem; pelos pontos e pela Wikipédia o De Spinghar Bazan é o 3º e o Mawjhai Amu o 4º"),
    ("2013", 2): (" 3.Mawjhai Amu FC", " 4.Mawjhai Amu FC", "grupo 1: a outra metade da troca das posições"),
}
_VOLTA_2013 = ("ida e volta nas semifinais, todos os jogos no estádio de Cabul: a RSSSF e a Wikipédia repetem no jogo "
               "de volta o mandante do jogo de ida; o ogol dá o mando trocado, como em todas as outras semifinais de ida e "
               "volta (2014 a 2017)")
JOGO_CORRIGE: dict = {
    ("2013", "2013-10-06", "Toofan Harirod", "Shaheen Asmayee"): {
        "mandante": "Shaheen Asmayee", "visitante": "Toofan Harirod", "gm": 3, "gv": 0,
        "motivo": _VOLTA_2013 + " (Shaheen Asmayee 3-0 Toofan Harirod, 06/10/2013)"},
    ("2013", "2013-10-07", "Oqaban Hindukush", "Simorgh Alborz"): {
        "mandante": "Simorgh Alborz", "visitante": "Oqaban Hindukush", "gm": 3, "gv": 1,
        "motivo": _VOLTA_2013 + " (Simorgh Alborz 3-1 Oqaban Hindukush, 07/10/2013, com prorrogação)"},
}
TABELA_RSSSF: dict = {
    "2013": "a tabela da Wikipédia dá 0-2-1 ao Mawjhai Amu no grupo 1 (com 1 ponto: a soma não fecha) e 8-2 de gols ao "
            "Oqaban Hindukush no grupo 2; a RSSSF dá 0-1-2 e 8-3, que os jogos confirmam (Simorgh 2-2 Mawjhai, Toofan "
            "3-0 Mawjhai, Mawjhai 1-2 Spinghar; Shaheen 1-1 Oqaban, Maiwand 1-2 Oqaban, Abasin 1-5 Oqaban); o ogol dá "
            "Simorgh Alborz 12-0 Mawjhai Amu (29/08; a RSSSF e a caixa da Wikipédia 2-2, que fecha a tabela) e só tem o "
            "Shaheen 3-1 Oqaban anulado de 23/08, sem o jogo de novo de 23/09; fica a RSSSF",
    "2014": "a caixa de jogo e a tabela da Wikipédia dão Toofan Harirod 0-2 De Maiwand Atalan (11/09); a RSSSF e o ogol "
            "dão 0-1, que fecha a tabela da RSSSF; a Wikipédia também dá 10 gols sofridos ao Mawjhai Amu (a RSSSF 9, que "
            "os jogos confirmam: Oqaban 5-2, Shaheen 4-2 e 2-0 no Abasin); fica a RSSSF",
    "2015": "a tabela da Wikipédia dá 2-1-0 ao Mawjhai Amu e 1-1-2 em 3 jogos ao Oqaban Hindukush no grupo A, e 2 pontos "
            "ao Simorgh Alborz (1-0-2) no grupo B (as somas não fecham); a RSSSF dá 1-1-1, 1-1-1 e 3 pontos, que os jogos "
            "(os mesmos 18 placares no ogol e nas caixas da Wikipédia) confirmam; fica a RSSSF",
    "2024/25": "a matriz de resultados da Wikipédia (de um turno, com cada par numa casa só) dá 1-2 no Jawanan Perozi x "
               "Abu Muslim de 30/12 (a RSSSF 2-3) e põe o Adalat 2-3 Khurasan de 07/01 na casa do Khurasan; a tabela da "
               "Wikipédia é igual à da RSSSF, que fecha com os jogos da RSSSF; fica a RSSSF",
    "2025": "a tabela da Wikipédia dá 10-11 de gols ao Khurasan (a RSSSF 9-10, que os 9 jogos da RSSSF confirmam); fica "
            "a RSSSF",
}
ARTILHEIRO: dict = {
    "2012": [{"jogador": "Hamidullah Karimi", "clube": "", "gols": 9,
              "fonte": "Wikipédia (2012 Afghan Premier League, quadro: \"top_goalscorer\")"}],
    "2013": [{"jogador": "Hamidullah Karimi", "clube": "", "gols": 7,
              "fonte": "Wikipédia (2013 Afghan Premier League, quadro: \"7 goals each\")"},
             {"jogador": "Hashmatullah Barakzai", "clube": "", "gols": 7,
              "fonte": "Wikipédia (2013 Afghan Premier League, quadro: \"7 goals each\")"}],
    "2014": [{"jogador": "M. Riza Rizayee", "clube": "", "gols": 6,
              "fonte": "Wikipédia (2014 Afghan Premier League, quadro: \"top_goalscorer\")"}],
    "2015": [{"jogador": "Mustafa Afshar", "clube": "", "gols": 5,
              "fonte": "Wikipédia (2015 Afghan Premier League, quadro: \"top_goalscorer\")"}],
    "2020": [{"jogador": "Javid Mirzad", "clube": "Oqaban Hindukush", "gols": 3,
              "fonte": "Wikipédia (2020 Afghan Premier League, quadro: \"3 goals each\")"},
             {"jogador": "Mostafa Rezaei", "clube": "Simorgh Alborz", "gols": 3,
              "fonte": "Wikipédia (2020 Afghan Premier League, quadro: \"3 goals each\")"}],
    "2024/25": [{"jogador": "Farhad Alizada", "clube": "Sorkh Poshan", "gols": 18,
                 "fonte": "Wikipédia (2024–25 Afghanistan Champions League, quadro: \"top_goalscorer\")"}],
    "2025": [{"jogador": "Farhad Alizada", "clube": "Abu Muslim", "gols": 9,
              "fonte": "Wikipédia (2025 Afghanistan Champions League, quadro: \"top_goalscorer\")"}],
}
