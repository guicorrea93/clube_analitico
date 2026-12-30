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
- OBS_RSSSF: a observação de um jogo da RSSSF; NO_FIM: jogos da RSSSF que entraram depois (vão para o fim da temporada,
  para os ids dos outros não mudarem); JOGO_A_MAIS: jogos que faltam na RSSSF, de outra fonte (parte 2). Pendências de
  fonte de 25/12/2026.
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
    # ("2010/11", 6) saiu em 25/12/2026: o Masafi recebe o Naft Al-Basra duas vezes na RSSSF (1-3 na rodada 6, 0-0 no
    # returno); a matriz de resultados da Wikipédia dá Naft Al-Basra 3-1 Masafi e Masafi 0-0 Naft Al-Basra, e o mando
    # agora vem dela (parte2._mando_pela_matriz), e não mais da suposição de que o returno espelha o turno
    ("2010/11", 9): ("Diwaniya          3-2 Al-Hassanin", "Diwaniya          3-0 Al-Hassanin",
                     "grupo sul, 29/04/2011: a RSSSF dá 3-2 com cinco autores, mas a tabela dela dá ao Al-Hasanain 7 gols pró "
                     "e ao Al-Diwaniya 45 contra, o que só fecha com 3-0, e a matriz de resultados da Wikipédia também dá "
                     "3-0 (pendência de fonte de 25/12/2026)"),
    ("2003/04", 1): ("[Hussain Farhud, Saad Imshawi[", "[Hussain Farhud, Saad Imshawi]",
                     "grupo 4 (sul), rodada 1: o colchete dos autores de Karbala 2-0 Al-Nassriya fecha com \"[\" e engolia o "
                     "jogo de baixo, Al-Minaa 1-0 Samawa (o 24º jogo do grupo; com ele os jogos fecham a tabela da RSSSF; a "
                     "matriz das Wikipédias en e ar também tem o 1-0)"),
    ("2010/11", 8): ("Mosul             1-2 Duhok\nAhmed Manajid", "Duhok             2-1 Mosul\nAhmed Manajid",
                     "13/02/2011: o Mosul recebe o Duhok duas vezes (1-2 em fevereiro e em junho) e o Duhok não o recebe; os "
                     "autores de fevereiro vêm com os do Duhok primeiro (\"Ahmed Manajid 45 pen, Nadim Karim 88; Rakan "
                     "Abdul-Qadir 42\"): o jogo é Duhok 2-1 Mosul"),
    ("2010/11", 7): ("Al-Hindiya        4-2 Al-Quwa Al-Jawiya", "Al-Hindiya        2-4 Al-Quwa Al-Jawiya",
                     "placar invertido: os autores são 2 do Hindiya e 4 do Quwa Jawiya (\"Raad Mohammed 32, Haidar Malik 93; "
                     "Razzaq Farhan 34, Ali Abdul-Jabar 68, Amjad Radhi 88, 91\"), e 2-4 fecha a tabela da RSSSF dos dois"),
}
# observação de um jogo da RSSSF: chave (temporada, mandante, visitante, data) -> texto
OBS_RSSSF: dict = {
    ("2010/11", "Al-Diwaniya", "Al-Hasanain", "2011-04-29"):
        "placar 3-0 (a RSSSF dá 3-2, com os autores Ahmed Sharshab 15 pen, 70, Ahmed Hassan 80; Maitham Khalid 55, Alaa "
        "Shaker 60; a tabela da RSSSF e a matriz da Wikipédia dão 3-0)",
}
# jogos da RSSSF que entraram depois da coleta (o leitor não os via): vão para o fim da temporada, para os ids dos outros
# não mudarem; chave (temporada, mandante, visitante, data)
NO_FIM: set = {("2003/04", "Al-Minaa", "Al-Samawa", "2004-01-09")}
# D-259 (30/12/2026): jogo suspenso e completado depois (do minuto em que parou), um jogo só, com o placar final e a data
# do início; a ordem e o id seguem a data de antes. Chave (temporada, mandante, visitante, data de antes) -> (início, fim)
SUSPENSO: dict = {
    # RSSSF: "Match abandoned at half-time with Ramadi leading 1-0 ... Second half played on May 20, with the game ending
    # 1-0 to Ramadi"
    ("2010/11", "Al-Ramadi", "Al-Sinaa", "2011-04-11"): ("2011-04-11", "2011-05-20"),
    # RSSSF: "[Apr 27] Hudod abd Shurta [abandoned at 0-1 at half-time]" e "[Apr 30] Hudod 0-1 Shurta [second half]"
    ("2017/18", "Al-Hudood", "Al-Shorta", "2018-04-30"): ("2018-04-27", "2018-04-30"),
}
# jogos que faltam na RSSSF, de outra fonte (parte 2): temporada -> [{fase, grupo, mandante, visitante, gm, gv, motivo}]
JOGO_A_MAIS: dict = {
    "2010/11": [{"fase": "Fase de grupos", "grupo": "Grupo Norte", "mandante": "Samarra", "visitante": "Zakho", "gm": 1,
                 "gv": 2, "motivo": "o returno que falta na RSSSF, da matriz de resultados da Wikipédia (sem a data); com "
                                    "ele os 182 jogos do grupo fecham a tabela da RSSSF"}],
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
                     "Al-Kahrabaa (jogos em campo neutro, em Bagdá: \"[at Zawraa]\", \"[at Sinaa]\"); o mando do 2º jogo, "
                     "como nos outros pares com o mesmo clube em casa duas vezes, pela matriz de resultados da Wikipédia; Al-Kut "
                     "x Al-Minaa (grupo 4, o Al-Kut em casa nos dois) fica como na RSSSF (a matriz não tem o par)",
    "2010/11/mando": "grupo norte: a RSSSF põe o Erbil em casa nos dois jogos contra o Al-Jaish e não tem o returno Samarra x "
                     "Zakho; grupo sul: o Al-Quwa Al-Jawiya em casa nos dois contra o Al-Zawraa e o Masafi nos dois contra o "
                     "Naft Al-Basra; o mando e o Samarra 1-2 Zakho (sem a data) pela matriz de resultados da Wikipédia",
    "2010/11": "grupo sul: Al-Diwaniya 3-0 Al-Hasanain (29/04/2011), como a tabela da RSSSF e a matriz da Wikipédia; a lista "
               "da RSSSF dá 3-2, com cinco autores (na observação do jogo)",
    "1979/80": "em 22 dos 66 pares, a matriz de resultados da Wikipédia (en e ar, do arquivo de Ali Al-Sabti) dá os dois "
               "resultados com o mando trocado; fica o mando da RSSSF, que o diz (\"first team mentioned home in first "
               "match\") e dá as datas; Al-Bahri 0-0 Al-Talaba pela RSSSF (a matriz dá 1-1; a tabela da RSSSF fecha com 0-0)",
    "1989/90": "Samarra 0-1 Al-Shorta (25/01/1990) pela RSSSF, que fecha a tabela dela (a matriz da Wikipédia dá 1-2)",
    "2002/03": "a RSSSF põe dois jogos do Al-Zawraa no mesmo dia (21/03/2003, rodadas 28 e 29); sem outra fonte, fica assim",
}
