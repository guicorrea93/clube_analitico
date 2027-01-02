"""Correções e casos especiais da K League, com a prova de cada um (chave: "<ano>_<meetSeq>_<gameId>" do portal).

- WO: jogos que a K League deu por W.O. (기권패). O portal registra 0-0 sem lances; entram com `resultado_especial` = "wo"
  e o vencedor na observação: em 1987 sem placar (a tabela oficial conta a vitória sem gols), em 2012 com o 2-0 dado
  (a tabela oficial conta os gols).
- GOL_FALTANDO: gols que o boletim do portal não tem, com a fonte que os dá (o placar segue a fonte e as tabelas).
"""
from __future__ import annotations

_WO_1987 = ("o Hyundai Horang-i não jogou (\"현대 호랑이 기권패\"; a K League "
            "dá 2-0, sem contar os gols na tabela; Wikipédia em coreano, 1987년 K리그의 경기 결과); no portal, 0-0 sem lances")
_WO_2012 = ("o Sangju Sangmu se recusou a jogar o resto de 2012 depois de ser rebaixado à força (o time do Exército não "
            "cumpria as regras de clube da K League); a K League deu 2-0 ao adversário e conta os gols (tabela oficial do "
            "Sangju: 7-6-31, 29-74); no portal, 0-0 sem lances, público nem árbitro")
WO = {
    "1987_1_79": {"esp": "wo", "vencedor": "m", "motivo": _WO_1987},
    "1987_1_80": {"esp": "wo", "vencedor": "m", "motivo": _WO_1987},
}
for _g, _lado in ((247, "m"), (256, "v"), (262, "v"), (270, "m"), (278, "v"), (286, "m"), (294, "v"), (302, "m"), (312, "v"),
                  (320, "m"), (326, "v"), (333, "m"), (344, "m"), (351, "v")):
    WO[f"2012_1_{_g}"] = {"esp": "wo", "vencedor": _lado, "gm_of": 2 if _lado == "m" else 0, "gv_of": 0 if _lado == "m" else 2,
                          "motivo": _WO_2012}

# (lado, jogador em hangul, tempo, minuto contado do começo do tempo, acréscimo, tipo)
GOL_FALTANDO = {
    "1990_1_76": ([("v", "변병주", 2, 45, 1, "normal")],
                  "o 3º gol do Ulsan Hyundai (Byeon Byeong-ju, 90+1) não está no boletim do portal (que dá 2-2); 2-3 na RSSSF e "
                  "na Wikipédia em coreano (1990년 K리그의 경기 결과), e as duas tabelas do ano fecham com 2-3"),
}

# 24/12/2026: os 23 jogos de 1984 a 2002 em que o boletim tem um autor a menos que o placar (quase sempre o gol do
# acréscimo). O autor que falta vem das páginas "NNNN년 K리그의 경기 결과" da Wikipédia em coreano (cache em
# data/cache/wikipedia-ko-kor-1/): o placar e os outros autores do jogo são os mesmos do boletim, e o que falta fecha o
# placar. Onde a RSSSF tem os autores (1991, 1993, 1995, 1996, 1999, 2001, 2002), ela confirma o mesmo jogador; o
# pênalti vem da RSSSF (a Wikipédia não marca). O minuto é o da Wikipédia (a RSSSF escreve "90" ou "90+").
_KO = "Wikipédia em coreano, {a}년 K리그의 경기 결과"
# fonte do gol no gols.csv (RC5-332, 26/12/2026): a de onde o autor veio, não a do portal; o gol de 1990 (acima) entrou
# em 30/12/2026 (RC5-354, abaixo)
FONTE_GOL: dict[str, str] = {}
for _chave, _gol, _fonte in (
        ("1984_1_16", ("m", "김용세", 2, 45, 1, "normal"), "Kim Yong-se, 90+1"),
        ("1985_1_4", ("m", "오필환", 2, 45, 3, "normal"), "Oh Pil-hwan, 90+3"),
        ("1986_1_30", ("v", "함현기", 2, 38, None, "normal"), "Ham Hyeon-gi, 83"),
        ("1989_1_65", ("v", "이인재", 2, 45, 1, "normal"), "Lee In-jae, 90+1"),
        ("1989_1_109", ("m", "최문식", 2, 42, None, "normal"), "Choi Mun-sik, 87"),
        ("1990_1_42", ("m", "김준현", 2, 45, 2, "normal"), "Kim Jun-hyeon, 90+2"),
        ("1991_1_22", ("v", "황영우", 2, 45, 1, "normal"), "Hwang Yeong-u, 90+1; RSSSF: \"Hwang Yeong-U 90+\""),
        ("1993_1_47", ("v", "차상해", 1, 45, 3, "penalti"), "Cha Sang-hae, 45+3; RSSSF: \"Cha Sang-Hae 45 PK\""),
        ("1993_1_58", ("v", "박남열", 2, 45, 1, "normal"), "Park Nam-yeol, 90+1; RSSSF: \"Park Nam-Yeol 90\""),
        ("1993_1_71", ("m", "박현용", 2, 45, None, "penalti"), "Park Hyeon-yong, 90; RSSSF: \"Park Hyeon-Yong 90 PK\""),
        ("1995_1_6", ("m", "김현석", 1, 45, 1, "normal"), "Kim Hyeon-seok, 45+1; RSSSF: \"Kim Hyeon-Seok 45\""),
        ("1995_1_48", ("v", "이광종", 1, 45, None, "normal"), "Lee Gwang-jong, 45; RSSSF: \"Lee Gwang-Jong 45\""),
        ("1996_1_71", ("v", "데니스", 2, 45, 2, "normal"), "Denis, 90+2; RSSSF: \"Denis Laktionov 62, 90+\""),
        ("1997_1_20", ("m", "김판근", 1, 45, 1, "normal"), "Kim Pan-geun, 45+1"),
        ("1997_1_29", ("m", "올레그", 1, 45, 1, "normal"), "Oleg, 45+1"),
        ("1997_1_30", ("v", "김현석", 1, 45, 1, "normal"), "Kim Hyeon-seok, 45+1"),
        ("1997_1_48", ("m", "올레그", 2, 45, 1, "normal"), "Oleg, 90+1"),
        ("1997_1_74", ("m", "자심", 2, 45, 2, "normal"), "Jasim, 90+2"),
        ("1997_1_75", ("v", "미첼", 2, 45, 2, "normal"), "Mitchell, 90+2"),
        ("1997_1_79", ("m", "신성환", 2, 45, 4, "normal"), "Shin Seong-hwan, 90+4"),
        ("1999_1_38", ("m", "우성문", 2, 45, None, "normal"), "Woo Seong-mun, 90; RSSSF: \"Woo Seong-Mun 90\""),
        ("2001_1_56", ("m", "찌코", 2, 45, 3, "normal"), "Tico, 90+3; RSSSF: \"Tico Mineiro 90+\" (a Wikipédia põe o Tico e o Jeon "
                                                    "Gyeong-jun, 87', trocados de lado; o boletim e a RSSSF dão o Jeon pelo Bucheon)"),
        ("2002_1_129", ("v", "이원식", 2, 45, None, "normal"), "Lee Won-sik, 90; RSSSF: \"Lee Won-Sik 90\""),
):
    GOL_FALTANDO[_chave] = ([_gol], f"um gol que o boletim do portal não tem ({_fonte}) entra pela {_KO.format(a=_chave[:4])}: "
                                    "o placar e os outros autores são os mesmos do boletim")
    FONTE_GOL[_chave] = f"Wikipédia ko ({_chave[:4]}년 K리그의 경기 결과)"

# 2026, Gwangju FC 2-5 FC Seoul (30/08): o boletim do portal não tem o 4º gol do FC Seoul; a linha do tempo do site oficial
# (2026_1_153, "득점 이승모", 1º tempo, minuto 53, e o resumo de gols, "time" 53) e a OSEN ("전반 추가시간 이승모") dão o Lee
# Seung-mo nos acréscimos do 1º tempo.
GOL_FALTANDO["2026_1_153"] = ([("v", "이승모", 1, 45, 8, "normal")],
                              "o 4º gol do FC Seoul (Lee Seung-mo, 45+8) não está no boletim do portal; está na linha do tempo do "
                              "site oficial da K League (1º tempo, minuto 53) e na OSEN (\"전반 추가시간\", acréscimo do 1º tempo)")
FONTE_GOL["2026_1_153"] = "site oficial da K League"
# RC5-354 (30/12/2026): o gol de 1990 (acima, fora dos 24) também não está no boletim; vem da RSSSF e da Wikipédia ko
FONTE_GOL["1990_1_76"] = "RSSSF e Wikipédia ko (1990년 K리그의 경기 결과)"

# data do jogo contra a do portal, com a prova (RC5-353, 30/12/2026): chave -> (data, nota). O id do jogo não muda (a ordem
# por data continua a mesma: o jogo seguinte do ano é de 26/04).
DATA_CORRIGIDA = {
    "1987_1_17": ("1987-04-25", "o portal dá 22/04; 25/04 na RSSSF (skor87.html: \"1987/04/25 POSCO Atoms 1-5 Yukong Elephants "
                                "[Pohang]\") e na Wikipédia em coreano (1987년 K리그의 경기 결과, 9라운드, 4월 25일); no "
                                "22/04 o Pohang jogou em Seul (FC Seoul 1-0 Pohang)"),
}

# linhas da tabela da RSSSF que não fecham com os jogos, e o que a Wikipédia em coreano (tabela do ano) diz
TABELA_RSSSF = {
    1987: "A Wikipédia em coreano (1987년 K리그) dá os mesmos números daqui para o FC Seoul (Lucky-Goldstar): 7-7-18, 26-55, "
          "21 pontos; a RSSSF tem 56 gols sofridos e um placar diferente (Pohang 2-1 Lucky-Goldstar em 31/10; o portal e a Wikipédia em coreano dão 2-3).",
    1989: "A Wikipédia em coreano (1989년 K리그) dá 47 pontos ao FC Seoul (Lucky-Goldstar), como aqui (15 vitórias e 17 "
          "empates); os 42 da RSSSF são erro de conta.",
    1991: "A Wikipédia em coreano (1991년 K리그) dá ao Jeju United (Yukong) 10-17-13, 38-40, 37 pontos, como aqui.",
    1997: "A RSSSF dá ao Jeju United (Puchon SK) 18-35 e aqui são 19-36 (mesmos pontos); a RSSSF não tem os jogos de 1997, "
          "mas a Wikipédia em coreano (1997년 K리그의 경기 결과) tem os 90 jogos, com os mesmos 90 placares daqui, e os 18 "
          "jogos do Puchon SK somam 19-36: a linha da RSSSF tem um gol a menos de cada lado (erro de conta).",
    2007: "Erro de digitação da skorhist.html: 27-53 para o Jeju United; a página de 2007 da RSSSF dá 27-35, como aqui e como a "
          "tabela oficial da K League.",
    2016: "O Jeonbuk Hyundai perdeu 9 pontos (suborno de árbitros por um olheiro do clube, em 2013): 69 nos jogos, 60 na "
          "RSSSF e na tabela oficial (ajuste_pontos -9).",
}

# empate nos pênaltis decidido no sorteio: (vencedor "m"/"v", motivo); os pênaltis ficam como foram
SORTEIO = {
    "1998_1_29": ("m", "1-1 na prorrogação e 5-5 nos pênaltis; o estádio de Cheonan não tinha refletores para seguir com as "
                       "cobranças e o jogo foi decidido no sorteio, que o Chunan Ilhwa Chunma (Seongnam FC) ganhou (Wikipédia em "
                       "coreano, 1998년 K리그 e 1998년 K리그의 경기 결과; RSSSF: \"5TK5\", e a tabela dá a vitória ao Chunan)"),
}

# observação na classificação final: saídas da liga que não foram rebaixamento comum (antes de 2012 não havia queda)
OBS_CLASSIFICACAO = {
    (1984, "Kookmin Bank"): "saiu da liga depois de 1984 (time amador de banco)",
    (1985, "Hallelujah FC"): "saiu da liga depois de 1985 (virou amador)",
    (1985, "Sangmu"): "saiu da liga depois de 1985 (time do Exército)",
    (1986, "Hanil Bank"): "saiu da liga depois de 1986 (time amador de banco)",
    (1994, "Chonbuk Buffalo"): "fechou no fim de 1994",
    (2010, "Gwangju Sangmu"): "o time do Exército mudou para Sangju em 2011 (Sangju Sangmu, outro código na K League)",
    (2012, "Sangju Sangmu"): "rebaixado por decisão da liga (o time do Exército não cumpria as regras de clube); abandonou "
                             "o resto da temporada (14 derrotas por W.O.)",
    (2020, "Sangju Sangmu"): "rebaixado por decisão da liga: o time do Exército mudou para Gimcheon e recomeçou na K League 2 "
                             "(Gimcheon Sangmu, outro código na K League)",
    (2026, "Gwangju FC"): "12º; ganhou a repescagem contra o Seoul E-Land (2º da repescagem da K League 2): 1-1 em 09/12 e 2-1 "
                          "na prorrogação em 12/12/2026, e ficou na K League 1 (Wikipédia en, 2026 K League 1, e ko, 2026년 "
                          "K리그1)",
}

# rebaixado da última edição do pacote (sem a edição seguinte para conferir): só com a prova da página (2 fontes)
REBAIXADO_ULTIMA = {
    (2026, "Gimcheon Sangmu"): "rebaixado por decisão da liga, fora da tabela: o acordo do time do Exército com Gimcheon "
                               "acabou em 2026 e o clube recomeça na K League 2 em 2027 (Wikipédia en, 2026 K League 1: "
                               "\"They were relegated to the K League 2 regardless of the league table\"; ko, 2026년 K리그1: "
                               "\"순위에 상관 없이 K리그2(2027년 시즌)로 자동강등\")",
}

# parecer da revisão de 02/01/2027 (RC5-665): a zona de rebaixamento da classificação por rodada vem da posição (os
# últimos, tantos quantos os rebaixados). Em 2026 ninguém caiu pela posição: o Gimcheon Sangmu (10º) caiu por decisão da
# liga e o 12º foi à repescagem e ficou (Wikipédia en, modelo 2026 K League 1 table: "result10=REL", "result12=RPO";
# wikipedia/en_Template_2026_K_League_1_table.txt). O pacote não tem zona de repescagem (as zonas da liga são titulo,
# meio e rebaixamento): o 12º fica "meio". {ano: rebaixados pela posição}
ZONA_REBAIXADOS = {2026: 0}

# jogos decididos fora de campo: placar oficial (gm_of, gv_of); os autores de campo vão para o gols_texto
AWD = {
    "1996_1_111": {"esp": "awd", "gm_of": 3, "gv_of": 0, "campo": "1-1, parado aos 68'",
                   "motivo": "o Suwon Samsung escalou um estrangeiro a mais que o permitido; o jogo parou aos 68' com 1-1 e a K "
                             "League deu 3-0 ao Pohang (\"수원 삼성 몰수패\"; RSSSF e Wikipédia em coreano, 1996년 K리그의 "
                             "경기 결과); o portal registra 1-0, só com o gol do Hwang Seon-hong"},
    "2021_1_176": {"esp": "awd", "gm_of": 0, "gv_of": 3, "campo": "1-1",
                   "motivo": "o Gwangju FC fez mais substituições que o permitido; a K League deu 3-0 ao Jeju United (\"교체 "
                             "횟수 초과\", News1, 24/09/2021; Wikipédia em inglês e em coreano; o site oficial dá 0-3)"},
}

# por que a soma dos boletins (só a liga) não dá o artilheiro da lista oficial (24/12/2026; vale a lista oficial)
_DESEMPATE = "empate na soma dos gols; a K League desempata pelo número de jogos (o de menos jogos fica com o prêmio)"
ARTILHEIRO = {
    1985: "empate em 12 gols e 21 jogos com o Kim Yong-se; a K League desempatou pelos gols por minuto jogado (Wikipédia em "
          "coreano, 1985년 K리그: \"'경기당 득점'이 동률인 경우에는 '시간당 득점'\"); os autores do jogo Hallelujah 2-3 Yukong, "
          "que faltavam, entraram em 24/12/2026",
    1999: "a lista oficial conta o playoff neste ano: o Saša tem 17 gols na liga (boletins e Wikipédia em coreano, 1999년 K리그의 "
          "경기 결과) e 1 na final (31/10)",
    2005: "a lista oficial conta o playoff neste ano: o Leandro Machado tem 10 gols na liga (boletins e Wikipédia em coreano) e "
          "3 no playoff (20/11 e 27/11)",
    2006: "a lista oficial conta o playoff neste ano: o Woo Sung-yong tem 15 gols na liga (boletins e Wikipédia em coreano) e 1 "
          "no playoff (19/11)",
    2013: _DESEMPATE + ": Dejan 19 gols em 29 jogos",
    2021: "a lista oficial conta o gol de campo do Joo Min-kyu (pênalti aos 90') no Gwangju x Jeju de 18/09, decidido fora de "
          "campo (0-3); a soma dos boletins não conta os gols de campo desse jogo",
    2022: _DESEMPATE + ": Cho Gue-sung 17 gols em 31 jogos",
    2023: _DESEMPATE + ": Joo Min-kyu 17 gols em 36 jogos",
}
