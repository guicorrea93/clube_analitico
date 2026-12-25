"""Correções e explicações da coleta da 1ª divisão da Costa do Marfim, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
_MANDO_FR = "mando pela matriz de resultados da Wikipédia fr (a RSSSF repete o mandante do outro jogo do par)"
_R6_2001 = ("a página dá a rodada 6 em \"Mar 7-9\", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): provável erro de "
            "digitação de 7 a 9/04; data deixada em branco")
CORRIGE: dict[tuple[str, str], dict] = {
    ("2002", "ivo02:232"): {"esp": "wo_v", "gm": None, "gv": None,
                            "motivo": "\"awarded to Daloa; originally 3-1\" sem placar: vitória do Daloa sem gols, como a tabela "
                                      "conta (\"[*14] w/o goals awarded match round 14\")"},
    ("2006", "ivo06:71"): {"oficial": (0, 3), "motivo": "\"n/p\" na página, mas com \"awarded 0-3; Africa forfait\": o 0-3 dado "
                                                      "vale (a tabela conta o jogo)"},
    # mando: a página repete o mandante do turno no returno; as matrizes de resultados da Wikipédia fr dão o jogo com o
    # mando invertido (revisão CIV1-006, revisao/CIV1/comparar_frmatriz.txt); as tabelas não mudam
    **{(t, k): {"troca_mando": True, "obs": _MANDO_FR, "motivo": "mando pela matriz de resultados da Wikipédia fr (a RSSSF "
                                                                  "repete o mandante do outro jogo do par)"}
       for t, k in (("1998", "ivo98:176"), ("1999", "ivo99:379"), ("1999", "ivo99:419"), ("1999", "ivo99:421"),
                    ("1999", "ivo99:425"), ("1999", "ivo99:434"), ("1999", "ivo99:435"), ("2000", "ivo00:118"),
                    ("2000", "ivo00:126"), ("2000", "ivo00:130"), ("2000", "ivo00:203"), ("2000", "ivo00:205"),
                    ("2000", "ivo00:263"), ("2001", "ivo01:151"), ("2001", "ivo01:186"))},
    # placar (CIV1-007): com 1-4 as linhas do Korhogo e do Bassam fecham com a tabela da página; a matriz da Wikipédia fr dá 1-4
    ("1999", "ivo99:440"): {"gm": 1, "gv": 4, "obs": "RSSSF 4-1; a tabela da RSSSF e a matriz da Wikipédia fr dão 1-4",
                            "motivo": "a página dá 4-1, mas a tabela dela (Bassam 8-21, Korhogo 8-26) só fecha com 1-4, o "
                                      "placar da matriz de resultados da Wikipédia fr"},
    # placar (CIV1-008): Soccerway e as tabelas da Wikipédia (en e fr) dão 3-0 (SOL 32-31, ASI 27-47)
    ("2023/24", "ivo2024:440"): {"gm": 3, "gv": 0, "obs": "RSSSF 2-0; Soccerway e as tabelas da Wikipédia (en e fr) dão 3-0",
                                 "motivo": "a RSSSF dá 2-0 (e a tabela dela segue o 2-0); o Soccerway dá 3-0 e as tabelas da "
                                           "Wikipédia en e fr (SOL 32-31, ASI 27-47) fecham com o 3-0"},
    # 2012, grupo do rebaixamento: "the match ASI-SOA (which finished 2-2) was awarded as a win (with 2-2 goals) to ASI and a
    # 0-5 loss to SOA" (ivo2012:76); o Soccerway dá 3-0
    ("2012", "soccerway:dU2hZrCc"): {"esp": "wo_m", "gm": 2, "gv": 2, "gcp": (0, 5),
                                     "obs": "Soccerway 3-0; a tabela da RSSSF conta 2-2 para o ASI e 0-5 para o SOA",
                                     "motivo": "2-2 em campo, vitória dada ao ASI (com 2-2) e derrota por 0-5 ao SOA (nota da "
                                               "RSSSF); o Soccerway dá 3-0"},
    # abandonado (CIV1-009): "[abandoned]" sem resultado mantido nem placar dado: não vale
    ("1999", "ivo99:194"): {"esp": "abd", "motivo": "\"[abandoned]\" sem \"result stood\" nem placar dado: abandonado, não vale na "
                                                   "tabela (como os outros abandonados)"},
    # 1999, rodada 16 (CIV1-015): a nota do asterisco ("[* The match originally ended in a 0-0 tie; Gagnoa fielded an
    # ineligible player, however, and were later (Aug. 19) penalized with a loss]") é do Gagnoa x San Pedro ("[awarded*]"); o
    # leitor a colava nos autores do Oumé x Anyama, o último jogo antes dela
    ("1999", "ivo99:271"): {"esp": "wo_v", "gm": 0, "gv": 0,
                            "nota": "o Gagnoa escalou um jogador irregular e perdeu os pontos (decisão de 19/08)",
                            "motivo": "\"[awarded*]\": 0-0 em campo e derrota do Gagnoa por jogador irregular (nota do asterisco)"},
    ("1999", "ivo99:281"): {"gols_texto": "", "motivo": "a nota do asterisco do Gagnoa x San Pedro não é autor de gol"},
    # datas que a nota do jogo dá (CIV1-012): "played Mar 18" etc.; "played later"/"later": sem data
    ("1997", "ivo97:84"): {"data": "1997-03-18", "motivo": "\"played Mar 18\""},
    ("1997", "ivo97:102"): {"data": "1997-04-10", "motivo": "\"played Apr 10\""},
    ("1997", "ivo97:172"): {"data": "1997-05-21", "motivo": "\"played May 21\""},
    ("1997", "ivo97:191"): {"data": "1997-06-04", "motivo": "\"played Jun 4\""},
    ("1999", "ivo99:196"): {"data": "1999-06-03", "motivo": "\"[Jun 3 - inferred]\""},
    **{(t, k): {"data": None, "motivo": "\"played later\" / \"later\": jogado depois, sem data na página"}
       for t, k in (("1997", "ivo97:90"), ("1997", "ivo97:101"), ("1997", "ivo97:126"), ("1999", "ivo99:245"),
                    ("2000", "ivo00:145"))},
    # 1999, rodada 8: o asterisco de "[Aug 19 *]" é do Daoukro x Stade (o replay); a nota foi para o Korhogo x Anyama
    ("1999", "ivo99:154"): {"data": "1999-08-19",
                            "nota": "replay em 19/08; o 1º jogo (22/05) foi abandonado aos 75 min, com o Stade vencendo por 1-0, "
                                    "quando o assistente foi ferido por um objeto atirado da arquibancada",
                            "motivo": "\"[Aug 19 *]\": o 0-2 é o do replay de 19/08 (nota do asterisco)"},
    ("1999", "ivo99:164"): {"nota": "", "motivo": "a nota do asterisco (replay em 19/08) é do Daoukro x Stade"},
    # 2001, rodada 6: "Round 6 [Mar 7-9]", entre a rodada 5 (31/03 a 06/04) e a 7 (14/04): provável erro de digitação de
    # "Apr 7-9"; sem data
    **{("2001", f"ivo01:{k}"): {"data": None, "nota": _R6_2001, "motivo": "\"Round 6 [Mar 7-9]\", entre a rodada 5 (31/03 a "
                                                                        "06/04) e a 7 (14/04): data deixada em branco"}
       for k in range(76, 82)},
    # datas pela 3ª fonte (CIV1-013, pesquisa de 25/12): o Soccerway dava outra data e a imprensa marfinense decide
    ("2019/20", "ivo2020:253"): {"data": "2020-02-07",
                                 "motivo": "a RSSSF dá 07/01/2020; o Soccerway e o Le Kpakpato Sportif (prévia de 06/02 e "
                                           "crônica de 07/02/2020, \"match inaugural de la 16e journée\") dão 07/02/2020 "
                                           "(CIV1-013)"},
    **{("2012/13", f"ivo2013:{k}"): {"data": "2013-01-27",
                                     "motivo": "a RSSSF dá 26/01/2013; o Soccerway e a Xinhua (Abidjan.net, 28/01/2013: a "
                                               "12ª rodada foi \"disputée vendredi et dimanche\", sem jogo no sábado) dão "
                                               "27/01/2013 (CIV1-013)"}
       for k in range(174, 179)},
    ("2017/18", "ivo2018:256"): {"data": None,
                                 "nota": "jogo adiado em março; a tabela do Fraternité Matin de 16/04/2018 ainda não o "
                                         "conta e a de 31/05 já conta: jogado entre 17/04 e 30/05/2018, dia sem fonte",
                                 "motivo": "a RSSSF dá 11/04 e o Soccerway 12/03, as duas erradas pelas tabelas do "
                                           "Fraternité Matin (16/04 sem o jogo; 31/05 com ele): sem data (CIV1-013)"},
    # mando pela 3ª fonte (CIV1-013, D do Guilherme 25/12, opção A): sport-ivoire, mondialsport, ami-sportif e afad.ci
    # dão o ISCA como mandante na 18ª rodada, como o Soccerway (a RSSSF e o Eurosport dão o SOL)
    ("2024/25", "ivo2025:296"): {"troca_mando": True,
                                 "obs": "mando pela imprensa marfinense e pelo Soccerway (a RSSSF dá SOL FC x Inova SCA)",
                                 "motivo": "mando do ISCA (sport-ivoire 16/02/2025, mondialsport, ami-sportif, afad.ci e o "
                                           "Soccerway); a RSSSF e o Eurosport dão o SOL (CIV1-013)"},
}
ANULA_CLUBE: dict[str, tuple[str, str]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_REGRA_05 = ("W.O. com dois placares (regra da federação marfinense): o vencedor fica com o placar dado a ele (\"awarded "
             "2-0 to the winners\") e a tabela conta 0-5 contra o perdedor (\"and 0-5 against the losers\"). O jogo fica "
             "com o placar do vencedor e a observação diz os 0-5; a conferência conta os 5 gols sofridos do perdedor")
EXPLICACOES: dict[str, list[str]] = {
    **{t: [_REGRA_05] for t in ("1998", "2003", "2004", "2008", "2009", "2012/13")},
    "2015/16": [_REGRA_05 + " (cinco jogos com 3-0 e 0-5). A tabela da Wikipédia conta 0-3 para o perdedor"],
    "1997": ["as tabelas dos dois grupos da 1ª fase só têm pontos e saldo (e os jogos têm muitos \"w-l\" e \"tie\" sem "
             "placar): os clubes que não foram à \"Super Division\" entram com os pontos da página, sem os números "
             "calculados com os jogos (classificação parcial, CIV1-004), na ordem dos pontos e do saldo (D-02); o Lazer, "
             "que desistiu (\"withdrew\"), fica no fim; os rebaixados (Daloa, Oumé, Bassam e Lazer) vêm da página",
             "o \"Bassam\" rebaixado é o JS Bassam, não o USC Bassam, que estava na 2ª divisão e subiu para 1998 (decisão "
             "D-76; Wikipédia fr 1997)"],
    "1999": ["as listas dos dois grupos da 1ª fase só têm a ordem e os pontos (o grupo B nem os pontos: \"There were too "
             "many missing results to reconstruct the final table in Pool B\"): os clubes que não foram à \"Super "
             "Division\" entram com a posição no grupo e os pontos que a página dá, sem os números calculados com os jogos "
             "(classificação parcial, CIV1-004); sem os pontos do grupo B, a ordem é a da posição no grupo (o 4º do A, o "
             "4º do B, o 5º do A...); os seis rebaixados vêm da página (\"[relegated]\")",
             "faltam 9 jogos da 1ª fase (a página marca as rodadas sem resultado: \"[*15,18]\"): 171 de 180 (CIV1-005)",
             "na \"Super Division\" os autores dos gols vêm sem colchetes, numa coluna à direita do placar",
             "Korhogo x Bassam da última rodada: a página dá 4-1, mas a tabela da \"Super Division\" só fecha com 1-4, o "
             "placar da matriz de resultados da Wikipédia fr; fica 1-4 (CIV1-007)"],
    "2000": ["o Alliance Bouaké não fecha com a tabela do grupo A: a própria página avisa que \"other tables suggest 1st "
             "round match SOA vs Alliance finished 0-4 instead of 4-4\" (o jogo traz \"[0-4?]\"), mas nem com 0-4 a linha "
             "fecha; o placar fica o da página (4-4)",
             "Africa Sports e Sabé terminaram a fase final com 16 pontos; o desempate do 2º lugar (Africa 2-2 Sabé, 3-0 nos "
             "pênaltis, 28/11) dá o 2º lugar ao Africa (CIV1-001); a classificação fica com os números da fase final"],
    "2011": ["os jogos vêm do Soccerway (decisão D-78): 105 dos 120; o grupo do título tem os 30 jogos e fecha com a "
             "tabela da RSSSF; da 1ª fase faltam 9 jogos (75 de 84) e do grupo do rebaixamento os 6. Os jogos que o feed "
             "traz fecham com as tabelas dos grupos da RSSSF (as diferenças são só os jogos que faltam). A classificação "
             "segue as tabelas da RSSSF"],
    "2012": ["os jogos vêm do Soccerway (decisão D-78): 106 dos 120; o grupo do título (30) e o do rebaixamento (6) estão "
             "completos e fecham com a RSSSF, fora o ASI x SOA (Soccerway 3-0): a RSSSF diz que o jogo terminou 2-2 e foi "
             "dado ao ASI (vitória com 2-2 para ele, derrota por 0-5 para o SOA); da 1ª fase faltam 14 jogos (70 de 84). "
             "A classificação segue as tabelas da RSSSF",
             "grupo A da 1ª fase: a RSSSF diz que o Africa Sports e o EF Yéo Martial tiveram um jogo dado por 0-5 contra eles "
             "que tinha terminado em vitória de 1-0 do adversário; o Soccerway não diz qual (o Africa perdeu por 1-0 do "
             "Bassam e do ASI) e os jogos ficam com o placar de campo"],
    "2023/24": ["SOL FC x AS Indenié da última rodada: a RSSSF dá 2-0, o Soccerway dá 3-0 e as tabelas da Wikipédia en e fr "
                "(SOL 32-31, ASI 27-47) fecham com o 3-0; fica 3-0 (CIV1-008). A tabela da RSSSF segue o 2-0 e não fecha nas "
                "linhas dos dois; a classificação usa os números dos jogos, e o SOL (32-31) fica em 9º, à frente do CO "
                "Korhogo (31-31), os dois com 40 pontos"],
    "2003": ["ASEC Mimosas e SOA não fecham com a tabela por um gol: com o ASEC 8-1 SOA ou o SOA 1-3 ASEC sem o gol do "
             "SOA (8-0 ou 0-3) as duas linhas fechariam; só a tabela indica isso e não diz qual dos dois jogos, então o "
             "placar fica o da página"],
    "2005": ["Stade d'Abidjan e Stella Club d'Adjamé não fecham com a tabela (uma vitória e 3 gols trocados entre eles), "
             "mas nenhum dos dois jogos entre eles (1-1 e 1-0) explica a diferença sozinho; sem outra fonte, os placares "
             "ficam os da página"],
    "2006": ["o Africa Sports x Stella Club d'Adjamé não foi jogado: 0-3 dado ao Stella e \"5 goals deducted\" do Africa; a "
             "tabela tira os 5 gols marcados do Africa (19 em vez dos 24 dos jogos), o que nenhum placar mostra"],
}
