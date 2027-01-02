"""Correções e casos especiais da liga do Turcomenistão, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo que a fonte não marca: chave (temporada, mandante, visitante) -> {"gm", "gv" (o
  placar dado), "campo" (o de campo), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência ("fixo": o jogo do ogol fica como está, sem a troca automática pelo placar que fecha a tabela da
  RSSSF).
- VICE, TABELA_FINAL: o vice e a tabela final de outra fonte (1997/98: o Sport-Express, D-285).
- REBAIXADO: o rebaixado que a página da RSSSF não marca, provado por outra fonte e pela temporada seguinte.
- ARTILHEIRO, ARTILHEIRO_CONFERE: o artilheiro pela lista da página e a 2ª fonte que confere o artilheiro (D-75).
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
- NOTA_CLUBE, OBS_LINHA: notas de todas as linhas de um clube e de uma linha da classificação (notas_clube junta as duas).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2003", 1): ("Garagum   0-5 Misa ", "Garagum   0-5 Nisa ",
                  "\"Misa\" no lugar de \"Nisa\" (2ª volta: não há clube Misa; o Nisa é o único que falta jogar com o "
                  "Garagum na rodada)"),
    ("2006", 1): ("Merw     awd Nebitçi           [awarded; Merw dns]",
                  "Merw     awd Nebitçi           [awarded 0-3; Merw dns]",
                  "o jogo dado sem o placar (o Merw não compareceu): as páginas da RSSSF de 2002 a 2011 dão os jogos dados "
                  "por 3-0 (a de 2005 conta os \"AWARDED GOALS: 15\" de 5 jogos), e o Nebitçi é o vencedor"),
    ("2009", 1): (" 9.Bagtyýarlyk (Türkmenabat) 16   1  3 13   6-30   5",
                  " 9.Bagtyýarlyk (Türkmenabat) 16   1  2 13   6-30   5",
                  "a tabela da RSSSF dá ao Bagtyýarlyk (o Lebap) 1-3-13 em 16 jogos (17) e 5 pontos (1 vitória e 2 "
                  "empates); os jogos da RSSSF e a tabela da Wikipédia dão 1-2-13"),
}
# os jogos dados que a página não lista um a um: temporada -> {"clube" (o que perdeu todos), "pro", "contra" (o placar
# dado, do lado dele), "nota" (o texto da RSSSF), "motivo"}
DADOS_SEM_LISTA: dict = {
    "2003": {"clube": "Lebap", "pro": 0, "contra": 3,
             "nota": "After second leg, Garagum were suspended due to repeated failures to show up. All their 3rd and 4th "
                     "leg games are awarded 0-3 to them.",
             "motivo": "jogo do 3º ou do 4º turno dado 0-3 contra o Garagum (o Lebap), suspenso depois do 2º turno (RSSSF: "
                       "\"All their 3rd and 4th leg games are awarded 0-3 to them\"); a página não lista esses jogos: um "
                       "em cada mando contra cada adversário, sem a data"},
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
# 2015 (revisão de 30/12/2026, TKM1-005): nos três jogos em que a RSSSF e o ogol divergem, fica o placar da maioria das
# fontes (ogol, a RSSSF, as duas matrizes de resultados da Wikipédia en e o Soccerway); com eles a tabela da RSSSF dá 1 gol
# a mais ao Ahal (68-55; os jogos dão 67-54, como a tabela da Wikipédia). "fixo": o placar fica, sem a troca automática
# pelo placar que fecha a tabela da RSSSF (importar.erros()).
_T2015 = "a tabela da RSSSF (Ahal 68-55) fecha com os placares dela; com este, o Ahal fica com 67-54, como na tabela da Wikipédia"
JOGO_CORRIGE: dict = {
    ("2012", "2012-04-10", "FK Aşgabat", "Ahal"): {
        "mandante": "Ahal", "visitante": "FK Aşgabat", "gm": 4, "gv": 3,
        "motivo": "mando da RSSSF (Ahal 4-3 FK Aşgabat, 1ª rodada): o ogol dá FK Aşgabat 3-4 Ahal, e com ele o FK Aşgabat "
                  "teria 3 dos 4 jogos do par em casa; com o da RSSSF, 2 em cada mando"},
    # revisão de 30/12/2026 (TKM1-008): o mando do ogol e do Soccerway, duas fontes contra a lista da RSSSF
    ("2012", "2012-10-03", "Altyn Asyr", "Ahal"): {
        "fixo": True,
        "motivo": "mando do ogol e do Soccerway (Altyn Asyr 2-2 Ahal); a RSSSF dá Ahal 2-2 Altyn Asyr (31ª rodada), e com o "
                  "mando do ogol o Altyn Asyr fica com 3 dos 4 jogos do par em casa (os dois mandam os jogos em Aşgabat)"},
    ("2015", "2015-06-23", "Ahal", "Altyn Asyr"): {
        "fixo": True,
        "motivo": "placar do ogol e da matriz da Wikipédia en (turnos 1 e 2: Ahal 0–1 Altyn Asyr); a RSSSF dá 0-2; " + _T2015},
    ("2015", "2015-09-25", "Ahal", "FK Aşgabat"): {
        "fixo": True,
        "motivo": "placar do ogol, da matriz da Wikipédia en (turnos 3 e 4: Ahal 2–5 FK Aşgabat) e do Soccerway; a RSSSF dá "
                  "3-5; " + _T2015},
    ("2015", "2015-11-24", "Altyn Asyr", "FK Aşgabat"): {
        "gm": 2, "gv": 1,
        "motivo": "placar da RSSSF e da matriz da Wikipédia en (turnos 3 e 4: Altyn Asyr 2–1 FK Aşgabat); o ogol e o "
                  "Soccerway dão 3-1 (duas fontes contra duas: fica o da RSSSF, que fecha a tabela dela)"},
}
AWD_SEM_GOLS: set = set()
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
# o artilheiro pela lista da página (a soma dos gols com autor fica abaixo): temporada -> (jogador, clube, gols, fonte)
ARTILHEIRO: dict = {
    "2005": ("Berdimyrat Samyradow", "HTTU", 30,
             "RSSSF (turkm05, \"Top scorers\": 30 gols; a soma dos gols com autor dá 27, com a grafia de alguns jogos e 15 "
             "gols sem autor); confere com a Wikipédia en (artigo de 2005, top_goalscorer: Berdi Şamyradow, 30; revisão "
             "de 30/12/2026, TKM1-007: as duas fontes, D-75)"),
}
# a 2ª fonte que confere o artilheiro da soma dos gols com autor (D-75): temporada -> texto
ARTILHEIRO_CONFERE: dict = {
    "2025": "a Wikipédia en (artigo de 2025, \"Top scorers\", do globalsportsarchive: Didar Durdyýew, Arkadag, 27)",
    "2026": "a Wikipédia en (artigo de 2026, \"Top scorers\" e top_goalscorer: Didar Durdyýew, Arkadag, 24)",
}
# o vice trocado por outra fonte: temporada -> (vice, motivo)
VICE: dict = {
    "1997/98": ("Dagdan", "o Dagdan (time B do Köpetdag, clube à parte: D-51, D-69 a) pela tabela final de 28 rodadas do "
                          "Sport-Express (D-285, decisão do Guilherme de 30/12/2026; TABELA_FINAL)"),
}
# a tabela final de outra fonte no lugar da tabela parcial da RSSSF: temporada -> {"fonte", "fase", "linhas" (nome na
# fonte, clube, jogos, v, e, d, gp, gc, pontos), "corrige" (clube -> (o campo, o valor certo, o motivo)), "motivo"}
TABELA_FINAL: dict = {
    "1997/98": {
        "fonte": "Sport-Express de 20/08/1998 (\"ТУРКМЕНИСТАН\", tabela final de 28 rodadas; "
                 "https://web.archive.org/web/20230317193326/https://www.sport-express.ru/newspaper/1998-08-20/14_1/)",
        "fase": "Campeonato",
        "linhas": [("Копетдаг", "Köpetdag", 28, 24, 3, 1, 105, 20, 75),
                   ("Дагдан", "Dagdan", 28, 21, 1, 6, 63, 24, 64),
                   ("Нисса", "Nisa", 28, 18, 6, 4, 77, 17, 60),
                   ("Небитчи", "Nebitçi", 28, 13, 2, 13, 43, 48, 41),
                   ("Сейхун", "Lebap", 28, 9, 2, 17, 26, 64, 29),
                   ("Бюзмейин", "Büzmeýin", 28, 7, 5, 16, 29, 52, 26),
                   ("Мере", "Merw", 28, 7, 3, 18, 33, 64, 24),
                   ("Шагадам", "Şagadam", 28, 1, 2, 24, 10, 97, 5)],
        "corrige": {"Şagadam": ("derrotas", 25, "o Sport-Express dá ao Şagadam 1-2-24 (27 jogos) em 28 jogos: digitação; "
                                               "com 1-2-25 a tabela fecha (100 vitórias e 100 derrotas, 386 gols pró e 386 "
                                               "contra)")},
        "motivo": "a RSSSF só tem a tabela de 20 das 28 rodadas (\"Final table unavailable\"); a do Sport-Express é a "
                  "continuação dela (nenhum número desce, e as 8 rodadas que faltam fecham: 29 vitórias e 29 derrotas, 119 "
                  "gols pró e 119 contra; revisão de 30/12/2026, TKM1-004) e dá o Dagdan em 2º e o Nisa em 3º (do 4º ao 8º, "
                  "a mesma ordem); as Wikipédias ru e en copiam o Sport-Express. Decisão do Guilherme de 30/12/2026 (D-285)",
    },
}
# rebaixado que a página da RSSSF não marca, provado por outra fonte e pela temporada seguinte (o clube não está nela):
# (temporada, clube) -> a prova (vai na observação da linha). Revisão de 30/12/2026, TKM1-002. O "Relegated: X" que a
# RSSSF dá depois da tabela (1997/98: "Relegated: Bezmeyin") vem da página (importar.rebaixados_pagina).
REBAIXADO: dict = {
    ("2006", "Nisa"): "rebaixado (Wikipédia en, artigo de 2006: status R) e fora da 1ª divisão em 2007 (RSSSF)",
    ("2010", "Talyp Sporty"): "rebaixado (Wikipédia en, artigo de 2011: \"Talyp Sporty Aşgabat were relegated\") e fora "
                              "da 1ª divisão em 2011 (RSSSF)",
    ("2014", "Talyp Sporty"): "rebaixado (Wikipédia en, artigo de 2014: \"relegated = Talyp Sporty, Lebap\", status R) e "
                              "fora da 1ª divisão em 2015 (RSSSF)",
    ("2014", "Lebap"): "rebaixado (Wikipédia en, artigo de 2014: \"relegated = Talyp Sporty, Lebap\", status R) e fora da "
                       "1ª divisão em 2015 (RSSSF)",
    # D-319 (RC5-650): o último caiu no campo e ficou pela saída de outro clube: com a marca e a nota (a cópia da
    # Wikipédia ru de 2016 em data/coleta/tkm-1/wikipedia/temporadas_ru/2016.txt)
    ("2015", "Turan Daşoguz"): "rebaixado (D-319): último, caiu no campo e ficou na 1ª divisão em 2016 pela dissolução do "
                               "Hazyna (Wikipédia ru, artigo de 2016: «В межсезонье был расформирован футбольный клуб "
                               "«Хазына», поэтому «Туран» сохранил место в элите»)",
    ("2016", "Turan Daşoguz"): "rebaixado (D-319): último, caiu no campo e ficou na 1ª divisão em 2017 pela exclusão do "
                               "Ýedigen (Wikipédia en, artigo de 2016: \"Yedigen were denied an entry for the 2017 season "
                               "..., therefore Turan avoided relegation and were admitted to participate in the 2017 season\")",
}
TABELA_RSSSF: dict = {
    "1993": "na classificação, o 5º (Turan Daşoguz, 23 pontos nas duas fases) fica acima do 6º (Balkan Nebit-Dag, 30): o "
            "5º é o último do grupo do título e o 6º o primeiro do grupo do rebaixamento, como a RSSSF numera",
    "1992": "a tabela de confrontos da RSSSF não fecha com a tabela final dela em 4 clubes, por 1 gol (3 no Nebitçi): o "
            "Nebitçi tem 96 gols pró na tabela e 93 nos confrontos, e o TSHT Aşgabat, o Lebap e o Umyt Baýramaly, 1 gol "
            "contra a mais na tabela (os três jogaram com o Nebitçi; três casas com 1 gol a menos para o Nebitçi, sem dizer "
            "quais); sem outra fonte (a tabela da Wikipédia é cópia da RSSSF, com o Büzmeýin 63-55 no lugar de 49-37), "
            "ficam os confrontos",
    "1997/98": "a classificação é a tabela final de 28 rodadas do Sport-Express de 20/08/1998 (D-285; TABELA_FINAL), e a "
               "RSSSF só tem a de 20 rodadas (\"Final table unavailable\"); a tabela da Wikipédia en (28 jogos por clube) é "
               "cópia do Sport-Express com o Nebitçi 43-38 e não fecha (100 vitórias para 99 derrotas, 386 gols pró para 376 "
               "contra)",
    "2003": "a RSSSF dá três dos quatro jogos entre Asudalyk e Şagadam com o Asudalyk em casa (o 3-0 dado da 6ª rodada, \"for "
            "Shagadam's breach of regulations\", o 0-2 da 15ª e o 2-2 da 33ª); um deve ter o mando trocado, sem dizer qual: "
            "fica como na RSSSF (a tabela fecha com os jogos)",
    "2008": "a tabela da Wikipédia tem outros gols no FK Aşgabat (48-4) e no Şagadam (20-19); fica a da RSSSF",
    "2010": "a tabela da Wikipédia dá 15 gols pró ao Şagadam, e a da RSSSF 12 (a da RSSSF fecha com os jogos)",
    "2011": "a RSSSF conta o FK Aşgabat x Altyn Asyr da 7ª rodada como derrota dos dois (\"2 more losses than wins\"), e a "
            "Wikipédia como empate com 1 ponto a menos para cada um: os pontos são os mesmos; fica a RSSSF",
    "2012": "a RSSSF dá o Şagadam x HTTU da 33ª rodada só com o vencedor (\"Şagadam bt HTTU\"; \"[*] missing goals match rd "
            "33\"), e a tabela dela não conta os gols desse jogo: o jogo é o do ogol (1-0), com o qual o HTTU fica com 48-20 "
            "e o Şagadam com 43-39, como na tabela da Wikipédia; a tabela da Wikipédia tem outros gols no Lebap (30-69) e no "
            "FK Aşgabat (28-80)",
    "2013": "a tabela da Wikipédia tem outros gols em 5 clubes (Nebitçi 86-25, Merw 52-37, Şagadam 44-54, Lebap 40-82, Talyp "
            "Sporty 22-108); fica a da RSSSF, que fecha com os jogos",
    "2015": "a tabela da Wikipédia dá ao Ahal 16-10-10 e 67-54, e a da RSSSF 15-10-11 e 68-55; nos dois jogos em que a RSSSF "
            "fica sozinha (Ahal 0-1 Altyn Asyr em 24/6, do ogol e da matriz da Wikipédia en; Ahal 2-5 FK Aşgabat em 26/9, do "
            "ogol, da matriz e do Soccerway; revisão de 30/12/2026, TKM1-005), fica o placar da maioria: a tabela da RSSSF dá 1 gol a mais "
            "ao Ahal (pró e contra), 1 gol pró a mais ao Altyn Asyr e 1 gol contra a mais ao FK Aşgabat; a classificação "
            "fica a da RSSSF",
    "2016": "a tabela da Wikipédia tem 35 jogos do Köpetdag (11-6-18) e 20 gols pró do Şagadam; fica a da RSSSF, que fecha "
            "com os jogos",
    "2017": "a tabela da Wikipédia tem 54 gols pró do Nebitçi e 89 contra do Turan Daşoguz; fica a da RSSSF, que fecha com os "
            "jogos",
    "2026": "a tabela da Wikipédia é de antes da última rodada (26 e 27 jogos por clube); fica a da RSSSF, que fecha com os "
            "jogos",
}
# Khazar ≠ Şagadam (decisão do Guilherme de 24/12/2026): a nota nos dois
_KHAZAR = ("o Şagadam conta o Hazar/Khazar de 1992 e 1993 na sua história (Wikipédias en e ru), mas em 1993 os dois "
           "jogaram ao mesmo tempo, o Khazar na 1ª divisão e o Shagadam na 2ª (RSSSF turkm93; a \"История футбольных "
           "клубов\" traz dois clubes), e em 1994 o Shagadam subiu no lugar do Khazar, que \"disappeared\": dois cadastros "
           "(D-29 a; decisão do Guilherme de 24/12/2026)")
NOTA_CLUBE = {"Khazar Türkmenbaşy": _KHAZAR, "Şagadam": _KHAZAR}
OBS_LINHA = {
    ("1997/98", "Balkan Nebit-Dag"): "o \"Balkan\" da fase preliminar é o Balkan Nebit-Dag, ex-Arlan e Shazada (a "
                                     "\"История футбольных клубов\": «Балкан» (Небит-Даг) 1992-1998), e não o Nebitçi "
                                     "(decisão do Guilherme de 24/12/2026)",
    # 1997/98: a tabela final do Sport-Express (D-285)
    ("1997/98", "Dagdan"): "time B do Köpetdag (RSSSF: \"Dagdan is in fact Kopet-Dag's B-team\"); vice pela tabela final "
                           "de 28 rodadas do Sport-Express (D-285); na de 20 rodadas da RSSSF, 3º",
    ("1997/98", "Nisa"): "3º pela tabela final de 28 rodadas do Sport-Express (D-285); na de 20 rodadas da RSSSF, 2º",
    ("1997/98", "Büzmeýin"): "rebaixado (RSSSF, depois da tabela: \"Relegated: Bezmeyin\"; a Wikipédia ru o pinta de "
                             "vermelho) e fora em 1998/99",
    # 2002: a repescagem (revisão de 30/12/2026, TKM1-001)
    ("2002", "Ahal"): "jogou a repescagem (RSSSF: \"Relegation play-off\"; \"no direct relegation, the bottom team to play "
                      "promotion/relegation games with the first (very amateur) league winners\") e ficou na 1ª divisão "
                      "(joga 2003, RSSSF turkm03); a Wikipédia en o marca rebaixado",
    # as saídas da liga sem rebaixamento (revisão de 30/12/2026, TKM1-002 e TKM1-003)
    ("1992", "Ahal"): "desistiu do campeonato de 1993 (RSSSF: \"Akhal Akdashayak withdrew from the 1993 championship\")",
    **{("1993", c): "sumiu da liga em 1994 (RSSSF: \"Balkan, Khazar, Kolkozchi, and TSHT disappeared\", trocados por "
                    "clubes da 1ª divisão; a Wikipédia en marca os quatro como rebaixados, a RSSSF não)"
       for c in ("Balkan Nebit-Dag", "Khazar Türkmenbaşy", "Kolhozçy Türkmengala", "TSHT Aşgabat")},
    **{("1994", c): "fora da tabela de 1995, que só tem os 6 da segunda fase (RSSSF e Wikipédia); a Wikipédia ru dá 10 "
                    "clubes em 1995, em duas fases, e a RSSSF de 1994: \"No team relegated because of league expansion\""
       for c in ("Babadaýhan", "Pagtaçy Çärjew", "Şagadam", "Lebap")},
    **{("1996", c): "fora em 1997/98 (nem na fase preliminar, RSSSF), sem fonte para o motivo"
       for c in ("Turan Daşoguz", "Pagtaçy Çärjew")},
    **{("2000", c): "fora em 2001, sem fonte para o motivo" for c in ("SMM+ Garatamak", "Dagdan")},
    ("2003", "Lebap"): "o Garagum (o Lebap) foi suspenso depois do 2º turno e desistiu antes do campeonato de 2004, por "
                       "problemas financeiros (RSSSF turkm03 e turkm04)",
    ("2004", "Asudalyk"): "desistiu antes do campeonato de 2005 (RSSSF turkm05: \"Asudalyk Asgabat apparently withdrew\")",
    **{("2005", c): "fora em 2006, sem fonte para o motivo (a RSSSF de 2005: \"There is no promotion/relegation between "
                    "first and second levels\")" for c in ("Gazçy Gazojak", "Ahal")},
    ("2007", "Köpetdag"): "desistiu antes do campeonato de 2008, por problemas financeiros (RSSSF turkm08)",
    **{("2008", c): "desistiu da liga antes de 2009 (Wikipédia en, artigo de 2009: \"Gara Altyn Balkanabat and FC Ahal "
                    "withdrew from the league\")" for c in ("Gara Altyn", "Ahal")},
    **{("2011", c): "saiu da liga depois de 2011 (Wikipédia ru, artigo de 2012: \"По итогам сезона-2011 чемпионат "
                    "покинули\"), sem dizer o motivo" for c in ("Gara Altyn", "Turan Daşoguz")},
    ("2015", "Hazyna"): "fora em 2016: o clube foi dissolvido no intervalo, e por isso o Turan Daşoguz ficou na 1ª divisão "
                        "(Wikipédia ru, artigo de 2016: «В межсезонье был расформирован футбольный клуб «Хазына»»); a "
                        "Wikipédia en o dá como rebaixado, sem dizer o motivo: sem a marca",
    ("2016", "HTTU"): "o Ýedigen (o HTTU) desistiu depois da pausa do meio da temporada (RSSSF) e ficou sem inscrição para "
                      "2017 (Wikipédia en: \"Yedigen were denied an entry for the 2017 season\"): fora, sem a marca de "
                      "rebaixado",
    ("2017", "Turan Daşoguz"): "fora em 2018, sem fonte para o motivo (a Wikipédia en de 2017: \"Exceptionally there will "
                               "be no relegation\")",
}


def notas_clube(tp: str, c: str) -> list[str]:
    """As notas de uma linha da classificação: a da linha (OBS_LINHA), a do rebaixado (REBAIXADO) e a do clube
    (NOTA_CLUBE)."""
    return [n for n in (OBS_LINHA.get((tp, c)), REBAIXADO.get((tp, c)), NOTA_CLUBE.get(c)) if n]
