"""Correções e explicações da coleta da 2ª divisão boliviana (bol-2), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {
    # BOL2-006 (23/12/2026): a volta da promoção de 2024 (Wikipédia em espanhol: "Abandonado", que o leitor descarta;
    # RSSSF bol2024: "Totora Real Oruro abd Royal Pari [abandoned at 3-0 in 81', Royal Pari walked off]", "CD Totora Real
    # Oruro promoted, Royal Pari relegated")
    "2024": [{"mandante": "Real Oruro", "visitante": "Royal Pari", "gm": 3, "gv": 0, "esp": "abd", "data": "2024-12-23",
              "fonte_id": "rsssf:bol2024:1110",
              "fase": "Desempate da promoção (contra a 1ª divisão)",
              "obs": "abandonado aos 81' com 3-0, o Royal Pari saiu de campo; o Real Oruro subiu (RSSSF bol2024 e Wikipédia em "
                     "espanhol, que dá os gols de Bravo 9', Pérez 34' contra e Gustavo Ribeiro 38')"}],
}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("bol2025", 1357): ("4.3 der Febrero", "4.3 de Febrero",
                        "\"3 der Febrero\" (erro de digitação): a linha da tabela não era lida (revisão de 23/12, item 3)"),
    ("bol99", 930): ("Second Leg [Dec 15 or 16]", "Second Leg",
                     "a data da volta da promoção é incerta (15 ou 16/12): fica sem data, e não com a da ida"),
    ("bol01", 979): ("", "Promotion Playoff",
                     "a página não põe título antes da promoção contra o Iberoamericana (24/11 e 01/12): sem ele, os dois jogos "
                     "iam para a Final"),
    ("bol03", 1122): ("3.1º de Mayo", "3.Primero de Mayo",
                      "\"3.1º de Mayo\": o número do clube grudado na posição partia a tabela do grupo C em duas"),
    ("bol2021", 913): ("Round 2", "Third Round",
                       "a segunda rodada da Segunda Fase (as llaves da \"Tercera fase\" da Wikipédia) vem só como \"Round 2\""),
    ("bol2023", 1371): ("Gropo B", "Grupo B", "erro de digitação"),
    # BOL2-022 (25/12/2026): a volta da final de 2009 tem duas colunas emendadas (os autores à esquerda e a nota à direita):
    # a nota fica numa linha só e os autores saem limpos
    ("bol09", 1235): ("[awarded to Guabirá;", "[awarded to Guabirá]", "nota em duas colunas (BOL2-022)"),
    ("bol09", 1236): ("                            originally 3-2,", "", "nota em duas colunas (BOL2-022)"),
    ("bol09", 1237): ("                   Ciclón fielded 5", "", "nota em duas colunas (BOL2-022)"),
    ("bol09", 1238): ("              foreigners]", "", "nota em duas colunas (BOL2-022)"),
}
_PEN_DUPLO = ("a página repete na ida os pênaltis da volta (a série foi decidida nos pênaltis só na volta; o Soccerway dá os "
              "pênaltis só na volta) (BOL2-012)")
CORRIGE: dict[tuple[str, str], dict] = {
    # BOL2-004 (23/12/2026): os dois placares de 2012/13 em dúvida na RSSSF ("[3-1?]", "[0-0?]"): o Soccerway dá os da RSSSF
    # (1-2 e 2-2), e com eles as tabelas dos grupos B e C da RSSSF fecham: duas fontes contra a Wikipédia
    ("2012/13", "wiki-es_2012-13:832"): {"gm": 1, "gv": 2, "obs": "placar da RSSSF e do Soccerway; a Wikipédia em espanhol dá 3-1",
                                         "motivo": "RSSSF (1-2) e Soccerway contra a Wikipédia (3-1); a tabela do grupo B da "
                                                   "RSSSF fecha com 1-2 (BOL2-004)"},
    ("2012/13", "wiki-es_2012-13:1124"): {"gm": 2, "gv": 2, "obs": "placar da RSSSF e do Soccerway; a Wikipédia em espanhol dá 0-0",
                                          "motivo": "RSSSF (2-2) e Soccerway contra a Wikipédia (0-0); a tabela do grupo C da "
                                                    "RSSSF fecha com 2-2 (BOL2-004)"},
    # BOL2-005: semifinal de 2020, volta: a Wikipédia dá 0-1 no campo "resultado", mas os gols dela mesma são 2 do Tomayapo
    # (Javier Martínez 67', Matías Vicedo 90+4') e 1 do Fancesa (Ronald Gallegos 58'); a RSSSF dá 2-1 [5-4 pen]; e só há
    # pênaltis se a série empatou (a ida foi 1-2)
    ("2020", "wiki-es_2020:1639"): {"gm": 2, "gv": 1, "obs": "placar da RSSSF e dos gols da própria Wikipédia, que dá 0-1 no "
                                                            "resultado",
                                    "motivo": "RSSSF 2-1 [5-4 pen] e os três gols da Wikipédia contra o \"0:1\" do campo "
                                              "resultado dela (BOL2-005)"},
    # BOL2-012 (25/12/2026): a semifinal de 2019, volta: a Wikipédia dá "resultado penalti= 3:4", mas a lista de cobranças
    # dela mesma tem 2 gols do Tomayapo (Martínez e Silos; Figueroa e Valencia perderam) e 4 do Real Santa Cruz; a RSSSF
    # (bol2019:1285) dá [2-4 pen]
    ("2019", "wiki-es_2019:2834"): {"x": {"pen_m": 2, "pen_v": 4},
                                    "obs": "pênaltis 2-4 (RSSSF e a lista de cobranças da Wikipédia; o campo do resultado "
                                           "dos pênaltis da Wikipédia dá 3-4)",
                                    "motivo": "pênaltis 2-4 da RSSSF (bol2019:1285) e das cobranças da Wikipédia, contra o "
                                              "3:4 do campo \"resultado penalti\" (BOL2-012)"},
    # os pênaltis repetidos na ida: na página da RSSSF a mesma disputa vem nas duas linhas da série
    **{(t, k): {"x": {"pen_m": None, "pen_v": None, "nota": ""}, "motivo": _PEN_DUPLO}
       for t, k in (("2020", "bol2020:678"), ("2021", "bol2021:888"), ("2022", "bol2022:1243"))},
    # BOL2-003: o empate de 09/03/2013 conta na tabela, mas os pontos foram dados ao Sport Boys (RSSSF bol2013:1050)
    ("2012/13", "wiki-es_2012-13:1528"): {"obs": "o empate conta na tabela, mas os 3 pontos foram dados ao Sport Boys (o "
                                                 "Flamengo usou estrangeiros demais) e o Flamengo perdeu mais 2 pontos (RSSSF "
                                                 "bol2013:1050)",
                                          "motivo": "pontos do Flamengo x Sport Boys dados ao Sport Boys (BOL2-003)"},
    # BOL2-010 (25/12/2026): o PSJ La Palmera com 2 jogos em 15/11/2013 na Wikipédia; o Soccerway dá este em 16/11
    ("2013/14", "wiki-es_2013-14:544"): {"x": {"data": "2013-11-16"},
                                         "obs": "data do Soccerway (16/11/2013); a Wikipédia dá 15/11, o mesmo dia do "
                                                "Universitario de Pando 4-0 PSJ La Palmera",
                                         "motivo": "o PSJ La Palmera com 2 jogos no mesmo dia; o Soccerway dá 16/11 (BOL2-010)"},
    # BOL2-022: a final de 2000 nos pênaltis (RSSSF 4-2; a Wikipédia es dá 6-5) e a volta da final de 2009 (W.O.)
    ("2000", "bol00:972"): {"obs": "pênaltis 4-2 pela RSSSF (bol00 e bolcuphist); a Wikipédia em espanhol dá 6-5 (sem 3ª fonte, "
                                   "fica a RSSSF)",
                            "motivo": "divergência dos pênaltis da final (BOL2-022)"},
    ("2009", "bol09:1235"): {"x": {"nota": ""},
                             "obs": "o Ciclón venceu 3-2 em campo; a vitória foi dada ao Guabirá porque o Ciclón escalou 5 "
                                    "estrangeiros (RSSSF bol09:1235; Wikipédia es e en)",
                             "motivo": "nota da vitória dada ao Guabirá em português (BOL2-022)"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2012/13": [
        "Fase de grupos: os jogos são os da Wikipédia (ela tem os 60; a RSSSF, 56). Dois placares divergem entre as fontes, "
        "e a própria RSSSF marca a dúvida: Universitario de Cochabamba x Guabirá, 1-2 na RSSSF (\"[3-1?]\") e 3-1 na "
        "Wikipédia; Ciclón x García Agreda, 2-2 na RSSSF (\"[0-0?]\") e 0-0 na Wikipédia. O Soccerway dá os da RSSSF, e com "
        "eles as tabelas dos grupos B e C da RSSSF fecham: ficam 1-2 e 2-2 (BOL2-004, 23/12/2026; antes ficava o da "
        "Wikipédia).",
        "Mandos que o Soccerway dá ao contrário (BOL2-011, 25/12/2026): Vaca Díez x Universitario de Beni e Real Mamoré x Real "
        "Santa Cruz (07/11), Vaca Díez x Real Santa Cruz (05/11), Universitario de Beni x Real Santa Cruz e Vaca Díez x Sport "
        "Boys (01/11/2012): a RSSSF (bol2013:914-929, Serie A) dá o mesmo mando da Wikipédia; ficam (duas fontes contra uma). "
        "A data do Flamengo x Oruro Royal do hexagonal (Wikipédia 23/03/2013, Soccerway 04/04; BOL2-010) fica a da Wikipédia, "
        "que traz a data na linha do jogo (sem 3ª fonte).",
        "Sport Boys Warnes +2 e Flamengo de Sucre -3 na classificação (BOL2-003): o Flamengo x Sport Boys de 09/03/2013 (1-1) "
        "contou como empate, mas os 3 pontos foram dados ao Sport Boys (o Flamengo usou estrangeiros demais) e o Flamengo "
        "perdeu mais 2 pontos (RSSSF bol2013:1043-1052, \"[+2]\" e \"[-3]\" na tabela do hexagonal).",
    ],
    "2013/14": [
        "Datas da 1ª fase que o Soccerway dá diferentes (BOL2-010, 25/12/2026): Universidad Cruceña 9-0 Municipalidad de "
        "Yacuiba (Wikipédia 18/11/2013, Soccerway 29/11) e PSJ La Palmera 0-2 Universitario de Pando (29/11 e 18/11): as duas "
        "datas parecem trocadas entre as duas linhas da Fecha 1, mas nenhuma 3ª fonte decide e a Wikipédia dá a data na linha "
        "de cada jogo (coluna \"Fecha\"): ficam as da Wikipédia; o mesmo no Municipalidad de Yacuiba 1-7 PSJ La Palmera "
        "(11/11 e 13/11). O PSJ La Palmera tinha 2 jogos em 15/11/2013 na Wikipédia (Universitario de Pando 4-0 e 2-2 "
        "Municipalidad de Yacuiba): o 2º vai para 16/11, a data do Soccerway (um clube não joga duas vezes no dia). O mando do García Agreda x Ciclón (20/10, o Soccerway dá o García Agreda em "
        "casa; BOL2-011) fica o da Wikipédia: a RSSSF (bol2014) só tem as tabelas desta fase.",
    ],
    "2014/15": [
        "Universitario de Beni 3-0 Real Mapajo (Wikipédia, 30/11/2014): o Soccerway dá 1-0 em 05/11 (BOL2-010 e BOL2-012); "
        "pode ser o outro jogo do par; sem 3ª fonte, fica a Wikipédia.",
    ],
    "2017": [
        "Flamengo de Sucre 1-11 Ciclón: Wikipédia 12/11/2017, Soccerway 10/11 (BOL2-010); fica a Wikipédia (sem 3ª fonte). A "
        "final extra Deportivo Kala x Royal Pari (20/12): o Soccerway dá o Royal Pari em casa em 21/12 (BOL2-011); a RSSSF "
        "(bol2017:1488, \"Deportivo Kala 2-6 Royal Pari FC\") dá o mesmo mando da Wikipédia: fica.",
    ],
    "2018": [
        "Final extra Always Ready x Avilés Industrial (18/12): o Soccerway dá o Avilés em casa (BOL2-011); a RSSSF "
        "(bol2018:1190, \"Always Ready 3-0 Avilés Industrial\") dá o mesmo mando da Wikipédia: fica.",
    ],
    "2022": [
        "Final única Vaca Díez 2-2 Libertad Gran Mamoré (24/11, 4-2 nos pênaltis): o Soccerway dá o Libertad como mandante "
        "(BOL2-011); fica a RSSSF (bol2022:1291-1292).",
    ],
    "2023": [
        "Huayna Potosí Palcoco (grupo 4, La Paz): a tabela da RSSSF (bol2023:1322) dá \"-2 [-3]\" com 0 vitórias e 0 "
        "empates: os pontos não fecham com a punição (0 - 3 = -3) e o leitor de tabela comum perde o sinal (grava 2): a "
        "punição fica de fora da classificação (BOL2-003; o sinal é do código comum). O River 66 1-2 Universidad Cruceña de "
        "18/06 não é o jogo de 16/07 que o Soccerway dá (2-2, com o mando ao contrário): é o outro jogo do par (BOL2-011).",
    ],
    "2024": [
        "Mata-mata departamental (Cochabamba, La Paz, Potosí e Tarija): fase da 1ª etapa, que conta na campanha de todos os "
        "clubes dela (era \"Desempate departamental\", que não contava para quem só jogou a 1ª etapa; BOL2-002). Quartas, "
        "semifinais e final com a data da Wikipédia (\"{{fecha|6|11|}}\", sem o ano: BOL2-009), que bate com o Soccerway.",
    ],
    "2025": [
        "Mata-mata (oitavas à final): a RSSSF não dá as datas; ficam as do Soccerway, jogo a jogo pelo par e pelo placar "
        "(BOL2-009).",
    ],
    "2026": [
        "Mata-mata (oitavas à final, 30 jogos): o chaveamento da Wikipédia não dá data nem mando; data e mando são os do "
        "Soccerway (o mesmo placar nos 30; 22 com o mando trocado em relação ao presumido; BOL2-008).",
    ],
}
