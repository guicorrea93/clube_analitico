"""Correções e casos especiais da liga dos Emirados, com a prova de cada um (revisão de 03/12/2026).

- OGOL_CORRIGE: placares do ogol com erro: chave (ano em que a temporada termina, mandante, visitante) -> {"gm", "gv",
  "motivo"}.
- AWD: jogos do ogol decididos fora de campo: mesma chave -> {"gm", "gv" (o placar dado), "campo" (o de campo),
  "motivo"}.
- TABELA_RSSSF: números da tabela da RSSSF trocados na classificação: chave (ano em que a temporada termina, clube) ->
  {campo da tabela: valor, "motivo"}. O tabelas_publicadas.csv continua com o número da RSSSF.
- OGOL_MANDO: jogos do ogol com o mando trocado (pendências de fonte, 25/12/2026): chave (ano em que a temporada termina,
  id do jogo no ogol) -> {"mandante", "visitante", "gm", "gv", "data" (se muda), "motivo"}. A prova é o site oficial da
  liga (uaeproleague.ae, baixar_uaepl.py) com a RSSSF; o ogol repete o mando do 1º turno no 2º. Os pontos e os gols de
  cada clube não mudam.
- SITE_DIFERENTE: placares e mandos em que o site oficial discorda do pacote e o pacote fica (o motivo vai para o
  relatório): mesma chave do OGOL_CORRIGE -> motivo.
"""
from __future__ import annotations

_SITE = "site oficial da liga (uaeproleague.ae)"
OGOL_MANDO = {
    (2009, 669759): {
        "mandante": "Al-Wahda de Abu Dhabi", "visitante": "Al-Jazira", "gm": 1, "gv": 1, "data": "2008-09-20",
        "motivo": f"o ogol e a RSSSF põem o Al-Jazira em casa nos dois turnos; o {_SITE} dá Al-Wahda 1-1 Al-Jazira em "
                  "20/09/2008 no estádio Al Nahyan (o do Al-Wahda) e Al-Jazira 4-0 Al-Wahda no 2º turno; a RSSSF também "
                  "dá 20/09 (o ogol, 19/09)"},
    (2010, 957416): {
        "mandante": "Ajman", "visitante": "Al-Dhafra", "gm": 4, "gv": 1,
        "motivo": f"o ogol repete o mando do 1º turno (Al-Dhafra 1-4 Ajman); o {_SITE}, a RSSSF e a matriz da Wikipédia en "
                  "dão Ajman 4-1 Al-Dhafra"},
    (2010, 957414): {
        "mandante": "Al-Shabab de Dubai", "visitante": "Al-Jazira", "gm": 1, "gv": 2,
        "motivo": "o ogol põe o Al-Jazira em casa (2-1) nos dois turnos; a RSSSF dá Al-Shabab 1-2 Al-Jazira no 2º turno "
                  f"(28/01/2010) e o 1º turno com o Al-Jazira em casa, como o ogol; o {_SITE} troca os dois mandos (o "
                  "resultado de cada jogo é o mesmo)"},
    (2010, 957415): {
        "mandante": "Sharjah", "visitante": "Emirates Club", "gm": 1, "gv": 1,
        "motivo": f"o ogol repete o mando do 1º turno (Emirates 1-1 Sharjah); o {_SITE}, a RSSSF e a matriz da Wikipédia en "
                  "dão Sharjah 1-1 Emirates"},
    (2010, 957417): {
        "mandante": "Al-Nasr de Dubai", "visitante": "Al-Ain", "gm": 0, "gv": 2,
        "motivo": f"o ogol repete o mando do 1º turno (Al-Ain 2-0 Al-Nasr); o {_SITE}, a RSSSF e a matriz da Wikipédia en "
                  "dão Al-Nasr 0-2 Al-Ain"},
    (2010, 957413): {
        "mandante": "Baniyas", "visitante": "Al-Wasl", "gm": 2, "gv": 1,
        "motivo": f"o ogol repete o mando do 1º turno (Al-Wasl 1-2 Baniyas); o {_SITE}, a RSSSF e a matriz da Wikipédia en "
                  "dão Baniyas 2-1 Al-Wasl"},
}

SITE_DIFERENTE = {
    (2009, "Al-Shabab de Dubai", "Al-Wahda de Abu Dhabi"): "fica o placar do ogol e da RSSSF (2-1), com que a tabela da "
                                                           "RSSSF fecha",
    (2009, "Al-Nasr de Dubai", "Al-Shaab"): "fica o placar do ogol e da RSSSF (1-3), com que a tabela da RSSSF fecha",
    (2009, "Sharjah", "Al-Nasr de Dubai"): "fica o placar do ogol e da RSSSF (2-3), com que a tabela da RSSSF fecha",
    (2010, "Shabab Al-Ahli", "Al-Wahda de Abu Dhabi"): "mando trocado no site e na RSSSF (Al-Wahda 3-1 em 28/09/2009, "
                                                       "Shabab Al-Ahli 1-2 em 03/02/2010); fica o do ogol e da matriz da "
                                                       "Wikipédia en; a tabela é a mesma",
    (2010, "Al-Wahda de Abu Dhabi", "Shabab Al-Ahli"): "mando trocado no site e na RSSSF (ver o jogo do 1º turno)",
    (2010, "Al-Jazira", "Al-Shabab de Dubai"): "o site troca os mandos dos dois jogos (ver OGOL_MANDO)",
    (2010, "Al-Shabab de Dubai", "Al-Jazira"): "o site troca os mandos dos dois jogos (ver OGOL_MANDO)",
    (2012, "Al-Ain", "Ajman"): "o ogol e o site põem o Al-Ain em casa nos dois turnos (4-1 na 11ª rodada, 4-0 na 22ª; o "
                               "site dá a data de 26/05/2012 aos dois); a matriz da Wikipédia en dá Ajman 1-4 Al-Ain; sem "
                               "segunda fonte do mando, fica o do ogol",
}

OGOL_CORRIGE = {
    (2011, "Ittihad Kalba", "Al-Nasr de Dubai"): {
        "gm": 1, "gv": 2,
        "motivo": "o ogol dá 1-3; o transfermarkt (gesamtspielplan UAE1 2010) dá 1-2 e com ele a tabela da RSSSF fecha: "
                  "Al-Nasr 34-30, Kalba 39-56 (UAE1-005)"},
}

AWD = {
    (2023, "Al-Wasl", "Al-Nasr de Dubai"): {
        "gm": 3, "gv": 0, "campo": (2, 0),
        "motivo": "a comissão disciplinar deu 3-0 ao Al-Wasl porque o Al-Nasr violou a regra de "
                  "substituições (Emirates 24|7, 22/02/2023); pontos e posições não mudam (UAE1-004)"},
}

TABELA_RSSSF = {
    (1999, "Sharjah"): {"gc": 60, "motivo": "a tabela da RSSSF (e a da Wikipédia en, cópia dela) dá 58 gols contra, mas soma "
                                            "657 gols pró e 655 contra; os 198 jogos da RSSSF dão 60, e os outros 11 clubes "
                                            "fecham com a tabela: erro de digitação na tabela (pendências de fonte, 25/12/2026)"},
    (2023, "Al-Wasl"): {"gp": 53, "motivo": "a RSSSF conta o 2-0 de campo contra o Al-Nasr de Dubai; com o 3-0 dado, 53 "
                                            "gols pró, como na tabela da Wikipédia en (UAE1-004)"},
    (2023, "Al-Nasr de Dubai"): {"gc": 43, "motivo": "a RSSSF conta o 2-0 de campo contra o Al-Wasl; com o 3-0 dado, 43 "
                                                     "gols contra, como na tabela da Wikipédia en (UAE1-004)"},
}

# Artilheiro da ficha de cada temporada na Wikipédia en ("top_goalscorer"/"scorer"; 2016/17 com a fonte agleague.ae, a
# liga): conferência do artilheiro do pacote, que é a soma dos gols com autor (pendências de fonte, 25/12/2026). Onde
# discorda, a observação da edição diz; o pacote fica com a soma (os autores de cada jogo fecham com o placar).
# Chave: ano em que a temporada termina -> (jogador, gols).
ARTILHEIRO_WIKI = {
    2009: ("Fernando Baiano", 25), 2010: ("José Sand", 23), 2011: ("André Senghor", 16), 2012: ("Asamoah Gyan", 22),
    2013: ("Asamoah Gyan", 31), 2014: ("Asamoah Gyan", 29), 2015: ("Mirko Vučinić", 25), 2016: ("Sebastián Tagliabué", 25),
    2017: ("Ali Mabkhout", 33), 2018: ("Marcus Berg", 25), 2019: ("Sebastián Tagliabué", 27), 2020: ("Kodjo Laba", 19),
    2021: ("Ali Mabkhout", 25), 2022: ("Kodjo Laba", 26), 2023: ("Kodjo Laba", 28), 2024: ("Omar Khribin", 19),
    2026: ("Kodjo Laba", 25),
}

# RC5-329 (revisão de 26/12/2026, D-75): nas 5 temporadas abaixo a soma dos gols com autor não confere com a Wikipédia en
# (ou só a ficha da temporada tinha o número). 3ª fonte: o site oficial da liga, notícia "Golden Boot Legends: the strikers
# who defined the ADNOC Pro League" (uaeproleague.ae, 08/2026; cópia em data/cache/uaepl-uae-1/noticia_golden_boot_legends.html),
# que dá o artilheiro de cada temporada; e o transfermarkt (torschuetzenliste UAE1; cópias em data/cache/tm-uae-1/). O
# artilheiro fica o do site oficial quando a Wikipédia en dá o mesmo nome e número (2 fontes que se conferem); os gols
# dele na soma ficam na observação. Chave: ano em que a temporada termina -> (jogador, gols, o que as outras fontes dão).
ARTILHEIRO_OFICIAL = {
    2012: ("Asamoah Gyan", 22, "o transfermarkt dá 21"),
    2017: ("Ali Mabkhout", 33, "o transfermarkt dá 31, como a soma (os autores de 2016/17 são os do transfermarkt)"),
    2021: ("Ali Mabkhout", 25, "o transfermarkt também dá 25"),
    2023: ("Kodjo Laba", 28, "o transfermarkt também dá 28 a ele e 27 ao Ali Mabkhout"),
    2026: ("Kodjo Laba", 25, "o transfermarkt dá 23"),
}

# D-324 (02/01/2027): a lista oficial do artilheiro de cada temporada, do site da liga (a mesma notícia "Golden Boot
# Legends", uaeproleague.ae, 11/08/2026; cópia em data/cache/uaepl-uae-1/noticia_golden_boot_legends.html), transcrita da
# notícia: ano em que a temporada termina -> (jogador, gols). A notícia não dá 2019/20 (temporada cancelada pela covid).
GOLDEN_BOOT = {
    2009: ("Fernando Baiano", 25), 2010: ("José Sand", 24), 2011: ("André Senghor", 18), 2012: ("Asamoah Gyan", 22),
    2013: ("Asamoah Gyan", 31), 2014: ("Asamoah Gyan", 29), 2015: ("Mirko Vučinić", 25), 2016: ("Sebastián Tagliabúe", 25),
    2017: ("Ali Mabkhout", 33), 2018: ("Marcus Berg", 25), 2019: ("Sebastián Tagliabúe", 27), 2021: ("Ali Mabkhout", 25),
    2022: ("Kodjo Laba", 26), 2023: ("Kodjo Laba", 28), 2024: ("Omar Khribin", 18), 2025: ("Kodjo Laba", 20),
    2026: ("Kodjo Laba", 25),
}

# ----------------------------------------------------------------------------------------------------- rebaixamento
# Recado da revisão de 02/01/2027 (RC5-601). O leitor só marca a linha com "Relegated" (não a "Relegation Playoff" nem o
# "Playoff"); a repescagem, a "Promotion/Relegation League" e a temporada seguinte ficam aqui, cada um com a prova (a
# página da RSSSF, a temporada seguinte do pacote, a Wikipédia en da temporada quando dá o campo "relegated").
# Chave: ano em que a temporada termina -> {clube do pacote: prova}.
REBAIXADO = {
    1992: {"Emirates Club": "perdeu a repescagem (RSSSF uae92: \"Relegation Playoff: Kalba Utd. 1-1 Al Emirates [aet, 5-4 "
                            "pen]\"); fora de 1992/93"},
    1994: {"Baniyas": "último da tabela (RSSSF uae94); fora da tabela de 1994/95 e \"Promoted: Bani Yas\" depois dela (uae95: "
                      "estava na 2ª divisão em 1994/95)"},
    1997: {"Khor Fakkan": "foi à 2ª fase da 2ª divisão (RSSSF uae97: \"Bottom-4 enter second phase second division\") e "
                          "ficou em 5º, abaixo da linha dos 4 que sobem (\"5.Khaleej 18 8 5 5 18-17 29\"; \"Promoted: Kalba "
                          "Union, Al-Ahli, Jazeera, and Bani Yas\"); fora de 1997/98",
           "Al-Shaab": "foi à 2ª fase da 2ª divisão (RSSSF uae97: \"Bottom-4 enter second phase second division\") e ficou em "
                       "6º, abaixo da linha dos 4 que sobem (\"6.Al-Sha'ab 18 6 6 6 24-27 24\"; \"Promoted: Kalba Union, "
                       "Al-Ahli, Jazeera, and Bani Yas\"); fora de 1997/98"},
    2000: {"Baniyas": "perdeu a repescagem (RSSSF uae00: Emirates e Bani Yas na \"Relegation Playoff\", o Bani Yas abaixo da "
                      "linha de corte; Wikipédia en 1999–2000: relegated Baniyas e Al Khaleej); fora de 2000/01, e o "
                      "Emirates joga 2000/01"},
    2001: {"Emirates Club": "perdeu a repescagem (RSSSF uae01: \"Relegation Playoff [Mar 20] Sharjah 1-1 Emirates [6-5 pen]\" "
                            "e \"Al-Emirates relegated\"); fora de 2001/02"},
    2005: {"Dubai CSC": "perdeu a repescagem (RSSSF uae05: \"Promotion/Relegation Playoff [May 26] Dibba Al-H. 1-1 Dubai\"; "
                        "o Dibba Al-Hisn joga a 1ª divisão em 2005/06 e o Dubai a 2ª: uae06, \"3.Dubai ... Promotion "
                        "Playoff\" na 2ª divisão)"},
    2012: {"Emirates Club": "4º da repescagem com a 2ª divisão (RSSSF uae2012: \"Promotion/Relegation Playoff\", \"4.Emirates "
                            "3 0 0 3 3- 9 0 Relegated\"); fora de 2012/13",
           "Sharjah": "3º da repescagem com a 2ª divisão (RSSSF uae2012: \"Promotion/Relegation Playoff\", \"3.Sharjah 3 2 0 1 "
                      "3- 2 6 Relegated\"); fora de 2012/13"},
}
# marcado na tabela e ficou na 1ª divisão (sem a marca, com a nota)
NAO_REBAIXADO = {
    1992: {"Ittihad Kalba": "ganhou a repescagem (RSSSF uae92: \"Relegation Playoff: Kalba Utd. 1-1 Al Emirates [aet, 5-4 "
                            "pen]\"); joga 1992/93"},
    1998: {"Baniyas": "a marca \"Relegated\" da 1ª fase levou à \"Promotion/Relegation League\", que ele ganhou (RSSSF uae98: "
                      "\"1.Bani Yas 16 10 5 1 31-13 35\" e \"Promoted: Al-Khaleej, Bani Yas (remain in first division)\"; "
                      "\"Relegated: Kalba Union.\"); joga 1998/99"},
    2000: {"Emirates Club": "ganhou a repescagem (RSSSF uae00: Emirates e Bani Yas na \"Relegation Playoff\"; Wikipédia en "
                            "1999–2000: relegated Baniyas e Al Khaleej); joga 2000/01"},
}
# nota na linha da classificação (sem mudar a marca)
NOTA_LINHA = {
    1997: {"Ittihad Kalba": "foi à 2ª fase da 2ª divisão (RSSSF uae97: \"Bottom-4 enter second phase second division\") e "
                            "voltou em 1º (\"Promoted: Kalba Union, Al-Ahli, Jazeera, and Bani Yas\"): joga 1997/98",
           "Baniyas": "foi à 2ª fase da 2ª divisão (RSSSF uae97: \"Bottom-4 enter second phase second division\") e voltou "
                      "em 4º (\"Promoted: Kalba Union, Al-Ahli, Jazeera, and Bani Yas\"): joga 1997/98"},
    # RC5-664 (revisão de 02/01/2027): sem a marca, por falta de prova (D-266; RSSSF uae93 e uae94 e Wikipédia en, ver
    # docs/coleta/pedidos-asia.md, "Fechados por falta de prova"), com a nota
    1993: dict.fromkeys(("Khor Fakkan", "Ittihad Kalba", "Al-Urooba de Fujairah"),
                        "fora da 1ª divisão em 1993/94 (a liga passou de 12 para 10 clubes); as fontes não dizem se caíram"),
    2017: {"Al-Shabab de Dubai": "fora de 2017/18: fundiu-se com o Al-Ahli e o Dubai no Shabab Al-Ahli (RSSSF uae2018: "
                                 "\"Al-Ahli, Al-Shabab Al-Arabi and Dubai merged into Shabab Al-Ahli Dubai\")"},
}
# vice que muda por decisão do Guilherme: ano em que a temporada termina -> (clube, nota)
VICE = {
    2004: ("Shabab Al-Ahli", "vice: Shabab Al-Ahli (D-309, 02/01/2027), 2º da tabela do grupo do título na RSSSF (uae04: 13 "
                             "pontos contra 7 do Al-Shabab; D-74) e um dos dois clubes da vaga na Liga dos Campeões da AFC "
                             "de 2005 na Wikipédia en (2003–04 UAE Football League), com o Al-Ain; a lista de campeões da "
                             "Wikipédia en dá o Al-Shabab"),
}
