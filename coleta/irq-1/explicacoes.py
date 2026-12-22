"""Correções e casos especiais da liga iraquiana, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo: chave (temporada, mandante, visitante) -> {"gm", "gv" (o placar dado), "campo"
  (o de campo, quando o ogol tem outro), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2000/01", 1): ("Quwa Jawiya     1-1 Shurta          [played later]", "Quwa Jawiya     1-1 Difaa Jawi      [played later]",
                     "rodada 6: o Al-Shorta aparece duas vezes (Ramadi 0-2 Shurta) e o Al-Difaa Al-Jawi, nenhuma; a tabela de "
                     "confrontos da RSSSF dá Quwa Jawiya 1-1 Difaa Jawi e Quwa Jawiya 1-0 Shurta (rodada 3)"),
    ("2004/05", 1): ("Balad             awd Kahrabaa        [abandoned at 0-2 in 88' by security\n[Mar 21]                               guards; awarded 0-3]",
                     "Balad             awd Kahrabaa        [abandoned at 0-2 in 88' by security guards; awarded 0-3]\n[Mar 21]",
                     "o fim da nota do jogo dado (\"guards; awarded 0-3]\") está na linha da data de baixo"),
    ("2005/06", 1): ("Samawa            0-0 Nafit", "Samawa            0-0 Nafit al-Janob",
                     "grupo 1 (sul): o \"Nafit\" é o Nafit al-Janob (o Al-Naft de Bagdá não está no grupo; é o único jogo do "
                     "Samawa em casa contra ele que falta)"),
    ("2010/11", 1): ("Peshmerga         3-0 Bersiyr", "Peshmerga         3-0 Al-Jaish",
                     "\"Bersiyr\" não é clube da liga: é o único jogo do Peshmerga em casa que falta (contra o Al-Jaish, o "
                     "único clube do grupo norte fora da rodada)"),
    ("2010/11", 2): ("Diwaniya 0-1 Karbaba", "Diwaniya 0-1 Karbala", "erro de digitação (\"Karbaba\")"),
    # grupo sul: o Naft Al-Basra ("Naft Al-Janoub") aparece duas vezes nas rodadas 2, 4 e 5 e o Naft Maysan, nenhuma; os
    # três jogos que faltam ao Naft Maysan (em Najaf, no Talaba e em casa contra o Zawraa) fecham a campanha dos dois na
    # tabela da RSSSF (Naft Maysan 6-7-13, 20-29; Naft Al-Basra 9-10-7, 28-24)
    ("2010/11", 3): ("Al-Najaf          2-1 Nafat Al-Janoub", "Al-Najaf          2-1 Naft Maysan",
                     "rodada 2: o Naft Al-Basra joga também em Hasanain; é o jogo do Naft Maysan em Najaf"),
    ("2010/11", 4): ("Al-Talaba         2-2 Naft Al-Janoub", "Al-Talaba         2-2 Naft Maysan",
                     "rodada 4: o Naft Al-Basra joga também em Najaf; é o jogo do Naft Maysan no Talaba"),
    ("2010/11", 5): ("Naft Al-Janoub    1-1 Al-Zawraa", "Naft Maysan       1-1 Al-Zawraa",
                     "rodada 5: o Naft Al-Basra joga também em Karbala; é o jogo do Naft Maysan contra o Zawraa"),
    ("2010/11", 6): ("Al-Masafi         0-0 Naft Al-Janoub", "Naft Al-Janoub    0-0 Al-Masafi",
                     "o Masafi recebe o Naft Al-Basra duas vezes (1-3 na rodada 6, 0-0 no returno) e o Naft Al-Basra não o "
                     "recebe: o 0-0 do returno é o jogo em Basra (o returno espelha o turno)"),
    ("2010/11", 8): ("Mosul             1-2 Duhok\nAhmed Manajid", "Duhok             2-1 Mosul\nAhmed Manajid",
                     "13/02/2011: o Mosul recebe o Duhok duas vezes (1-2 em fevereiro e em junho) e o Duhok não o recebe; os "
                     "autores de fevereiro vêm com os do Duhok primeiro (\"Ahmed Manajid 45 pen, Nadim Karim 88; Rakan "
                     "Abdul-Qadir 42\"): o jogo é Duhok 2-1 Mosul"),
    ("2010/11", 7): ("Al-Hindiya        4-2 Al-Quwa Al-Jawiya", "Al-Hindiya        2-4 Al-Quwa Al-Jawiya",
                     "placar invertido: os autores são 2 do Hindiya e 4 do Quwa Jawiya (\"Raad Mohammed 32, Haidar Malik 93; "
                     "Razzaq Farhan 34, Ali Abdul-Jabar 68, Amjad Radhi 88, 91\"), e 2-4 fecha a tabela da RSSSF dos dois"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
AWD_SEM_GOLS: set = set()
TABELA_RSSSF = {
    "1977/78": "a RSSSF põe dois jogos do Salahaddin no mesmo dia (25/10/1977, rodada 4); sem outra fonte, fica assim",
    "1991/92": "a RSSSF avisa que na lista de jogos o mando nem sempre segue a ordem dos times; os jogos da lista ficam a 22 "
               "pontos de erro da tabela da RSSSF (8 clubes) e a matriz de resultados da Wikipédia, a 96: ficam os da lista",
    "1993/94": "a tabela da RSSSF junta o Babil e a seleção sub-19 numa linha só (\"Babil/Iraq U-19\"); os jogos separam os dois",
    "2004/05": "primeira fase, grupo 2: os jogos dão ao Karbala 24-18 e ao Al-Sinaa 23-20 de gols, e a tabela da RSSSF, 24-19 "
               "e 23-19 (um gol sofrido que muda de clube; os dois jogos entre eles não explicam): ficam os jogos",
    "2004/05/datas": "primeira fase, grupo 2: a RSSSF dá a mesma data (03/03/2005) às rodadas 12 e 16, e o Al-Jaish e o Babil "
                     "ficam com dois jogos no dia; sem outra fonte, fica assim",
    "2004/05/mando":"primeira fase, grupo 3: o Al-Ramadi aparece como mandante nos dois jogos contra Al-Karkh, Al-Naft e "
                     "Al-Kahrabaa (jogos em campo neutro, em Bagdá: \"[at Zawraa]\", \"[at Sinaa]\"); fica como na RSSSF",
    "2010/11/mando": "grupo norte: o Erbil aparece como mandante nos dois jogos contra o Al-Jaish (5-0 em 10/12/2010 e 3-0 em "
                     "29/03/2011), sem o jogo na casa do Al-Jaish; fica como na RSSSF. Samarra x Zakho (o returno) não está na "
                     "RSSSF",
    "2010/11": "grupo sul: o Diwaniya 3-2 Al-Hasanain tem os 5 autores dos gols, mas a tabela da RSSSF dá ao Hasanain 7 gols "
               "pró e ao Diwaniya 45 contra (os jogos, 9 e 47): fica o jogo",
    "2002/03": "a RSSSF põe dois jogos do Al-Zawraa no mesmo dia (21/03/2003, rodadas 28 e 29); sem outra fonte, fica assim",
}
