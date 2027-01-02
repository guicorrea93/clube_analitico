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
    # RC5-648 (02/01/2027): "[Oct 289" (o ")" sem o shift) derrubava a leitura até "[Nov 3]": o Amanat Baghdad 0-1
    # Al-Sinaa de 28/10 sumia (o jogo que faltava: 90 dos 91) e os 4 primeiros da 5ª rodada ("Round 5 [Oct 31]") ficavam
    # na 4ª, em 25/10 (o Salahaddin com dois jogos no dia: Jaish 3-1 Salahaddin e Salahaddin 0-0 Hilla)
    ("1977/78", 1): ("[Oct 289", "[Oct 28]",
                     "erro de digitação (\"[Oct 289\"): o dia é 28/10; com ele entram o Amanat Baghdad 0-1 Al-Sinaa e a 5ª "
                     "rodada de 31/10 (RC5-648)"),
    # com os 91 jogos, a tabela calculada foi conferida contra a da RSSSF pela primeira vez: três jogos da lista vêm com o
    # mando trocado (o vencedor em casa na matriz de resultados da Wikipédia en); com a troca, as linhas dos seis clubes
    # fecham com a tabela da RSSSF (Al-Zawraa 9-1-3 31-9, Al-Thawra 3-4-6 9-16, Amana 7-3-3 14-6, Tayaran 5-4-4 19-11,
    # Jami'a 4-6-3 8-10, Iktisad 3-4-6 11-17); antes, 4-5 jogos de erro em cada um (RC5-648, 02/01/2027)
    ("1977/78", 2): ("Thawra     5-0 Zawraa", "Zawraa     5-0 Thawra",
                     "rodada 3: a matriz da Wikipédia dá Al-Zawraa 5-0 Al-Thawra, e com ele a tabela da RSSSF fecha nos dois"),
    ("1977/78", 3): ("Amana      2-0 Tayaran", "Tayaran    2-0 Amana",
                     "rodada 1: a matriz da Wikipédia dá Al-Quwa Al-Jawiya 2-0 Amanat Baghdad, e com ele a tabela da RSSSF "
                     "fecha nos dois"),
    ("1977/78", 4): ("Iktisad    1-0 Jami'a", "Jami'a     1-0 Iktisad",
                     "rodada 3: a matriz da Wikipédia dá Al-Talaba 1-0 Al-Tijara, e com ele a tabela da RSSSF fecha nos dois"),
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
NO_FIM: set = {("2003/04", "Al-Minaa", "Al-Samawa", "2004-01-09"),
               # RC5-648 (02/01/2027): o jogo que a "[Oct 289" engolia (CONSERTA_TEXTO 1977/78)
               ("1977/78", "Amanat Baghdad", "Al-Sinaa", "1977-10-28"),
               # revisão de 30/12/2026 (IRQ1-006): com o "11-0" lido certo, a célula da linha do Al-Ramadi na coluna do
               # Al-Diwaniya ("0-1", antes engolida pela célula de 4 caracteres) entra: o jogo que faltava (551 -> 552)
               ("1994/95", "Al-Ramadi", "Al-Diwaniya", None)}
# D-259 (30/12/2026): jogo suspenso e completado depois (do minuto em que parou), um jogo só, com o placar final e a data
# do início; a ordem e o id seguem a data de antes. Chave (temporada, mandante, visitante, data de antes) -> (início, fim)
SUSPENSO: dict = {
    # RSSSF: "Match abandoned at half-time with Ramadi leading 1-0 ... Second half played on May 20, with the game ending
    # 1-0 to Ramadi"
    ("2010/11", "Al-Ramadi", "Al-Sinaa", "2011-04-11"): ("2011-04-11", "2011-05-20"),
    # RSSSF: "[Apr 27] Hudod abd Shurta [abandoned at 0-1 at half-time]" e "[Apr 30] Hudod 0-1 Shurta [second half]"
    ("2017/18", "Al-Hudood", "Al-Shorta", "2018-04-30"): ("2018-04-27", "2018-04-30"),
}
# RC5-648 (02/01/2027; D-245, D-246): clube com dois jogos no mesmo dia pela data da página. Sem outra fonte com o dia
# (a Wikipédia en só tem a matriz, sem datas; o ogol começa em 2018/19; busca por goalzz/kooora sem a página do jogo),
# fica sem data, com a nota; a ordem e o id seguem a data de antes. Chave (temporada, mandante, visitante, data da
# página[, fase]) -> (data que fica ou None, nota)
_MESMO_DIA = "a página dá a mesma data de outro jogo do clube"
DATA_MESMO_DIA: dict = {
    # rodada 28: "[Mar ? (after Mar 21)] Basra 1-1 Al-Zawraa" (o dia não é dado; o leitor pegava o 21/03) e, na rodada 29,
    # "[Mar 21] Al-Zawraa 3-0 Samarra"
    ("2002/03", "Basra", "Al-Zawraa", "2003-03-21"): (
        None, f"{_MESMO_DIA} (21/03/2003: Al-Zawraa 3-0 Samarra); a página dá \"[Mar ? (after Mar 21)]\": data incerta, "
              "depois de 21/03/2003 (D-246)"),
    # grupo 2 (Centro 1): as rodadas 12 e 16 com "[Mar 3]" para os jogos do Al-Jaish e do Babil; não se sabe qual está
    # errado (as rodadas 13 a 15 também saem da ordem): os quatro ficam sem data
    ("2004/05", "Al-Jaish", "Al-Shuala", "2005-03-03"): (
        None, f"{_MESMO_DIA} (03/03/2005, rodadas 12 e 16: Al-Jaish 2-1 Al-Najaf); sem outra fonte com o dia"),
    ("2004/05", "Al-Jaish", "Al-Najaf", "2005-03-03"): (
        None, f"{_MESMO_DIA} (03/03/2005, rodadas 12 e 16: Al-Jaish 5-2 Al-Shuala); sem outra fonte com o dia"),
    ("2004/05", "Babil", "Al-Sinaa", "2005-03-03"): (
        None, f"{_MESMO_DIA} (03/03/2005, rodadas 12 e 16: Babil 1-0 Al-Kadhimiya); sem outra fonte com o dia"),
    ("2004/05", "Babil", "Al-Kadhimiya", "2005-03-03"): (
        None, f"{_MESMO_DIA} (03/03/2005, rodadas 12 e 16: Babil 1-4 Al-Sinaa); sem outra fonte com o dia"),
    # o desempate do 1º lugar da repescagem das semifinais no mesmo dia: a prorrogação do jogo da 3ª rodada valeu como
    # desempate ("First Place Playoff [Aug 18] Quwa Jawiya 1-1 Najaf [extra time match round 3; 8-7 pen]"): a data fica
    ("2007/08", "Al-Quwa Al-Jawiya", "Al-Najaf", "2008-08-18", "Desempate da repescagem"): (
        "2008-08-18", "no mesmo dia do jogo da 3ª rodada da repescagem (Al-Quwa Al-Jawiya 2-1 Al-Najaf): a RSSSF dá o "
                      "desempate como a prorrogação desse jogo (\"extra time match round 3; 8-7 pen\")"),
}
# jogos que faltam na RSSSF, de outra fonte (parte 2): temporada -> [{fase, grupo, mandante, visitante, gm, gv, motivo}]
JOGO_A_MAIS: dict = {
    "2010/11": [{"fase": "Fase de grupos", "grupo": "Grupo Norte", "mandante": "Samarra", "visitante": "Zakho", "gm": 1,
                 "gv": 2, "motivo": "o returno que falta na RSSSF, da matriz de resultados da Wikipédia (sem a data); com "
                                    "ele os 182 jogos do grupo fecham a tabela da RSSSF"}],
}
OGOL_CORRIGE: dict = {}
AWD: dict = {
    # revisão de 30/12/2026 (IRQ1-004): o ogol dá 2-2 e os gols do transfermarkt chegam a 2-2, mas o placar do
    # transfermarkt e o da matriz de resultados da Wikipédia é 0-3 (placar dado; as fontes não dizem a causa); com 0-3 a
    # tabela da RSSSF fecha
    ("2025/26", "Naft Maysan", "Al-Shorta"): {
        "gm": 0, "gv": 3, "campo": (2, 2),
        "motivo": "placar dado 0-3 pelo transfermarkt e pela matriz de resultados da Wikipédia (o ogol dá 2-2, o placar de "
                  "campo, e os gols do transfermarkt chegam a 2-2); com 0-3 a tabela da RSSSF fecha"},
}
# jogos que o ogol marca "DA" (decisão administrativa), sem placar: o placar pelo transfermarkt (calendário da IRQ1,
# saison_id 2025) e pela matriz de resultados da Wikipédia, que dão o mesmo; com eles a tabela da RSSSF fecha (revisão de
# 30/12/2026, IRQ1-004). Chave (temporada, mandante, visitante, data do ogol) -> {"gm", "gv", "awd" (placar dado ou de
# campo), "motivo"}. Entram no fim da temporada (os ids dos outros não mudam).
_DA = "o ogol marca \"DA\" (decisão administrativa) e não dá o placar; "
JOGO_DA: dict = {
    ("2025/26", "Al-Naft", "Al-Talaba", "2025-09-25"): {"gm": 3, "gv": 0, "awd": True, "motivo": _DA +
        "3-0 dado pelo transfermarkt (só um pênalti perdido nos lances) e pela matriz da Wikipédia"},
    ("2025/26", "Al-Mosul", "Diyala", "2025-10-05"): {"gm": 0, "gv": 3, "awd": True, "motivo": _DA +
        "0-3 dado pelo transfermarkt (os gols dele chegam a 2-2) e pela matriz da Wikipédia"},
    ("2025/26", "Amanat Baghdad", "Erbil", "2026-01-31"): {"gm": 3, "gv": 0, "awd": True, "motivo": _DA +
        "3-0 dado pelo transfermarkt (os gols dele chegam a 1-1) e pela matriz da Wikipédia"},
    ("2025/26", "Al-Najaf", "Al-Qasim", "2026-02-05"): {"gm": 3, "gv": 0, "awd": True, "motivo": _DA +
        "3-0 dado pelo transfermarkt (os gols dele chegam a 1-1) e pela matriz da Wikipédia"},
    ("2025/26", "Amanat Baghdad", "Zakho", "2026-04-03"): {"gm": 3, "gv": 0, "awd": True, "motivo": _DA +
        "3-0 dado pelo transfermarkt (os gols dele chegam a 1-2) e pela matriz da Wikipédia"},
    ("2025/26", "Al-Kahrabaa", "Naft Maysan", "2026-04-17"): {"gm": 1, "gv": 3, "awd": False, "motivo": _DA +
        "1-3 do transfermarkt (com os quatro gols, até o placar final) e da matriz da Wikipédia"},
    ("2025/26", "Al-Kahrabaa", "Al-Najaf", "2026-05-02"): {"gm": 3, "gv": 0, "awd": True, "motivo": _DA +
        "3-0 dado pelo transfermarkt (sem lances) e pela matriz da Wikipédia"},
    ("2025/26", "Al-Mosul", "Al-Qasim", "2026-06-01"): {"gm": 3, "gv": 0, "awd": True, "motivo": _DA +
        "3-0 dado pelo transfermarkt (sem lances) e pela matriz da Wikipédia"},
    ("2025/26", "Al-Kahrabaa", "Al-Karma", "2026-06-02"): {"gm": 0, "gv": 3, "awd": True, "motivo": _DA +
        "0-3 dado pelo transfermarkt (sem lances) e pela matriz da Wikipédia"},
}
JOGO_CORRIGE: dict = {
    # revisão de 30/12/2026 (IRQ1-004)
    ("2025/26", "2025-09-20", "Newroz", "Naft Maysan"): {
        "mandante": "Naft Maysan", "visitante": "Newroz", "gm": 2, "gv": 1,
        "motivo": "mando do transfermarkt (Naft Missan 2-1 Newroz, rodada 2) e da matriz de resultados da Wikipédia (o "
                  "Naft Maysan em casa, 2-1; o Newroz recebe o Naft Maysan em 31/03/2026, 2-0); o ogol dá Newroz 1-2 Naft "
                  "Maysan"},
    ("2025/26", "2026-03-21", "Al-Shorta", "Al-Naft"): {
        "gm": 1, "gv": 1,
        "motivo": "fica 1-1, o placar do ogol e do transfermarkt (com os dois gols); a matriz de resultados da Wikipédia dá "
                  "1-0, o placar do outro jogo do Al-Shorta em casa contra o Al-Naft (01/05/2026; o transfermarkt também "
                  "põe o Al-Shorta em casa nos dois); com 1-1 a tabela da RSSSF fecha"},
}
AWD_SEM_GOLS: set = set()
# rebaixados pela repescagem que a página diz de outro jeito (sem o "NB: X relegated"): (temporada, clube) -> a nota
# (revisão de 30/12/2026; o rebaixamento pela repescagem antes não era lido)
_R8586 = ("perdeu a repescagem (RSSSF 1985/86: \"bottom-6 played off with top-4 from second level\"; \"both finalists "
          "qualified for top level 1986/87\": só o Al-Naft e o Al-Bahri); não está na liga de 1986/87")
REPESCAGEM_PERDEU: dict = {
    ("1985/86", "Al-Sulaikh"): _R8586, ("1985/86", "Amanat Baghdad"): _R8586, ("1985/86", "Kirkuk"): _R8586,
    ("1985/86", "Al-Minaa"): _R8586, ("1985/86", "Al-Tijara"): _R8586,
    ("1991/92", "Al-Sulaikh"): "perdeu a repescagem (RSSSF 1991/92: \"Al-Tijara, Al-Sulaikh and Arbil played off with "
                               "Al-Bahri (Basra) for 2 places, won by Al-Tijara and Arbil\"); não está na liga de 1992/93",
}
# placares da RSSSF trocados pelos da matriz de resultados do artigo da temporada na Wikipédia en: com eles a tabela da
# RSSSF fecha (1999/00: 26 de 26 linhas; 1996/97: 16 de 16; 1991/92: o par Al-Minaa/Al-Salam), a regra já usada em
# 1979/80 (Al-Bahri x Al-Talaba) e 2010/11 (Al-Diwaniya x Al-Hasanain). Revisão de 30/12/2026, IRQ1-005. Chave
# (temporada, mandante, visitante) -> (placar da RSSSF, placar da matriz)
PLACAR_MATRIZ: dict = {
    ("1991/92", "Al-Minaa", "Al-Salam"): ((0, 1), (1, 0)),
    ("1996/97", "Al-Shorta", "Samarra"): ((2, 0), (5, 0)),
    ("1996/97", "Al-Mosul", "Al-Sinaa"): ((2, 1), (1, 0)),
    ("1999/00", "Haifa", "Al-Diwaniya"): ((1, 0), (2, 0)),   # a tabela de confrontos da RSSSF também dá 2-0
    ("1999/00", "Al-Talaba", "Haifa"): ((2, 2), (2, 0)),
    ("1999/00", "Haifa", "Al-Nasiriya"): ((0, 0), (1, 1)),
    ("1999/00", "Salahaddin", "Al-Kadhimiya"): ((2, 0), (2, 1)),
    ("1999/00", "Al-Zawraa", "Diyala"): ((3, 2), (3, 0)),
    ("1999/00", "Al-Zawraa", "Samarra"): ((2, 0), (2, 1)),
    ("1999/00", "Al-Nasiriya", "Al-Difaa Al-Jawi"): ((0, 0), (0, 1)),
    ("1999/00", "Diyala", "Al-Kut"): ((0, 0), (0, 1)),
    ("1999/00", "Erbil", "Al-Zawraa"): ((0, 2), (1, 2)),
    ("1999/00", "Diyala", "Maysan"): ((2, 1), (0, 0)),
    ("1999/00", "Salahaddin", "Al-Samawa"): ((3, 1), (2, 1)),
    ("1999/00", "Al-Kut", "Maysan"): ((2, 0), (3, 0)),
    ("1999/00", "Al-Difaa Al-Jawi", "Haifa"): ((3, 0), (2, 1)),
}
# a linha da classificação que fica pelos jogos e pela Wikipédia, e não pela tabela da RSSSF (a tabela publicada fica a da
# página): (temporada, clube) -> {"v", "e", "d", "motivo"}. Revisão de 30/12/2026, IRQ1-010
LINHA_CORRIGE: dict = {
    ("1979/80", "Al-Sinaa"): {"v": 7, "e": 8, "d": 7,
                              "motivo": "a tabela da RSSSF dá 6-10-6; os 22 jogos (lista da RSSSF) e a tabela da Wikipédia "
                                        "dão 7-8-7, com os mesmos 22 pontos e 16-27 de gols"},
}
# artilheiro pela D-75 (duas fontes que se conferem): o 1º da lista "Topscorers" da RSSSF e o "top_goalscorer" do artigo
# da temporada na Wikipédia en dão o mesmo jogador e os mesmos gols (revisão de 30/12/2026, IRQ1-011). Temporada ->
# [(nome na Wikipédia, nome na RSSSF, clube na RSSSF, gols)]; o importar confere os dois textos
ARTILHEIRO_2F: dict = {
    "1975/76": [("Thamer Yousif", "Thamir Yosif", "Al-Zawraa", 13)],
    "1976/77": [("Zahrawi Jaber", "Zahrawi Jabir", "Al-Shurta", 6)],
    "1977/78": [("Jalil Hanoon", "Jalil Hanoon", "Al-Minaa", 11)],
    "1978/79": [("Falah Hassan", "Falah Hassan", "Al-Zawraa", 7)],
    "1979/80": [("Ali Hussein Mahmoud", "Ali Husain Mahmud", "Al-Shurta", 18)],
    "1980/81": [("Hussein Saeed", "Husain Saeed", "Al-Talaba", 11)],
    "1981/82": [("Thamer Yousif", "Thamir Yousef", "Al-Zawraa", 14)],
    "1982/83": [("Hussein Saeed", "Husain Saeed", "Al-Talaba", 17)],
    "1985/86": [("Hussein Saeed", "Husain Saeed", "Talaba", 9), ("Ahmed Radhi", "Ahmed Radi", "Rasheed", 9),
                ("Rahim Hameed", "Raheem Hameed", "Jaish", 9)],
    "1986/87": [("Rahim Hameed", "Raheem Hameed", "Al-Jaish", 14)],
    "1988/89": [("Karim Saddam", "Kareem Saddam", "Zawraa", 22)],
    "1989/90": [("Karim Saddam", "Kareem Saddam", "Zawraa", 13), ("Majeed Abdul-Ridha", "Majeed Abdul Rida", "Shabab", 13)],
    "1990/91": [("Karim Saddam", "Kareem Saddam", "Al-Zawraa", 20)],
    "1991/92": [("Ahmed Radhi", "Ahmed Radi", "Al-Zawraa", 34)],
    "1993/94": [("Younis Abid Ali", "Yonis Abid Ali", "Shurta", 36)],
    "1994/95": [("Muayad Judi", "Muaid Judi", "Karkh", 30)],
    "1995/96": [("Hussam Fawzi", "Husam Fauzi", "Zawraa", 11), ("Ali Hassan", "Ali Hassan", "Karkh", 11)],
    "1996/97": [("Ali Hashim", "Ali Hashim", "Najaf", 19)],
    "1997/98": [("Mahmoud Majeed", "Mahmud Majeed", "Shurta", 22)],
    "1998/99": [("Ahmed Khudhair", "Ahmed Khudhair", "Al-Quwa Al-Jawiya", 19), ("Hashim Ridha", "Hashim Ridha", "Al-Shurta", 19)],
    "1999/00": [("Haidar Ayed", "Haider Aid", "Nasiriya", 28)],
    "2000/01": [("Hussein Abdullah", "Husain Abdulla", "Duhok", 21)],
    "2001/02": [("Hashim Ridha", "Hashim Ridha", "Al-Shurta", 32)],
    "2004/05": [("Mustafa Karim", "Mustafa Karim", "Kahraba", 16)],
}
TABELA_RSSSF = {
    "1977/78": "a lista de jogos da RSSSF tem \"[Oct 289\"; lido como 28/10, entram o Amanat Baghdad 0-1 Al-Sinaa (o jogo "
               "que faltava) e a 5ª rodada de 31/10 (antes na 4ª, em 25/10, com dois jogos do Salahaddin no dia); três jogos "
               "com o mando trocado pela matriz da Wikipédia (Al-Zawraa 5-0 Al-Thawra, Al-Quwa Al-Jawiya 2-0 Amanat "
               "Baghdad, Al-Talaba 1-0 Al-Tijara), que fecham a tabela da RSSSF (RC5-648)",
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
