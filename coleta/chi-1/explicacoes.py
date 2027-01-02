"""Correções e explicações da coleta da 1ª divisão chilena, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
_TROCA = "clube trocado na rodada (um clube aparece duas vezes, o outro nenhuma); com a troca a tabela publicada fecha (CH-002)"
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("chile44", 167): ("Everton                 0-2 Santiago Morning", "Everton                 0-2 Universidad Católica", _TROCA),
    ("chile43", 186): ("Audax Italiano          3-4 Santiago Morning", "Audax Italiano          3-4 Badminton", _TROCA),
    ("chile53", 198): ("Magallanes              1-1 Rangers", "Unión Española          1-1 Rangers", _TROCA),
    ("chile72", 214): ("Universidad Católica    2-0 Unión San Felipe", "Unión Española          2-0 Unión San Felipe", _TROCA),
    ("chiletops", 16): ("Costa Rica Audax", "Costa Rica  Audax", "um espaço só entre o país e o clube: a linha não era lida (CH-018)"),
    ("chiletops", 17): ("Costa Rica Audax", "Costa Rica  Audax", "um espaço só entre o país e o clube (CH-018)"),
    # RC5-618 (02/01/2027): a final de 1970 ("Final", chile70: "  - 1-71 Colo Colo 2-1 Unión Española (in Santiago de
    # Chile)") tem a data sem o dia e o leitor não pegava o jogo; a data, 27/01/1971, vem do solofutbol.cl
    # (1970_liguilla_final:84, "Definición Campeonato Nacional 1970", Colo Colo 2-1 Unión Española no Nacional)
    ("chile70", 667): ("  - 1-71 Colo Colo", "Colo Colo", "a data \"- 1-71\" (janeiro de 1971, sem o dia) não deixava o "
                                                          "leitor pegar a final do título (RC5-618); o dia vem do solofutbol.cl"),
}
_TM = "o ogol erra; Transfermarkt e a tabela da RSSSF concordam (CH-013)"
_OBS_TM = "placar do Transfermarkt e da tabela da RSSSF (CH-013); o ogol traz "
_LN85 = "ficha do jogo no La Nación de "
_CH007 = ("; a matriz de resultados da Wikipédia em inglês (1985 Campeonato Nacional Primera División) dá o mesmo placar, e "
          "com os 4 jogos a tabela da chilehist fecha (CH-007)")
_OBS_LN = "o ogol traz "
_WIKI_EN = "matriz de resultados da Wikipédia em inglês ("
_FECHA = (" Campeonato Nacional Primera División), com o placar que fecha a tabela da chilehist dos dois clubes; a base do ano "
          "é o próprio ogol, então o \"mesmo placar no ogol\" não provava erro da tabela (CH-013)")
_OBS_WIKI = "o ogol traz "
_CH014 = ("adversários trocados no ogol na última rodada de 1986 (25/01/1987); com os jogos dos rounds 5/22 e 7/24, os que "
          "faltam são o returno do round 17 (Cobreloa x San Luis e Rangers x Cobresal), e a tabela da chilehist decide o "
          "placar (Cobreloa 53-28 e Cobresal 53-35 só fecham assim) (CH-014)")
_BT = ("vitória sem placar (\"bt\") num desempate, que o leitor comum passou a ler como W.O. (revisão de 23/12/2026): fica fora, "
       "como antes, porque sem placar ela tira do ogol as datas dos outros jogos do mesmo par na edição (outras_fontes); "
       "pendência: entrar com o vencedor quando o casamento com o ogol aceitar o 3º jogo")
CORRIGE: dict[tuple[str, str], dict] = {
    ("1968", "chile68:656"): {"descartar": True, "motivo": "Second Place Playoff, U. Católica bt U. de Chile: " + _BT},
    ("1969", "chile69:133"): {"descartar": True, "motivo": "Fifth Place Playoff, Audax Italiano bt U. Católica: " + _BT},
    ("1986", "ogol:5324357"): {"m": "Cobreloa", "v": "San Luis de Quillota", "motivo": "Cobreloa 1-1 San Luis: " + _CH014},
    ("1986", "ogol:5324358"): {"v": "Cobresal", "motivo": "Rangers 0-0 Cobresal: " + _CH014},
    **{("1968", f"chile68:{n}"): {"fase": "Desempate do 5º lugar do Provincial", "grupo": "",
                                  "motivo": "quadrangular do 5º lugar do Provincial (\"Fifth Place Playoff:\"), não a 1ª fase "
                                            "(CH-022)"} for n in (294, 295, 298, 299, 302, 303)},
    ("1990", "ogol:5257815"): {"gm": 2, "gv": 1, "motivo": "Universidad Católica 2-1 Everton: " + _TM, "obs": _OBS_TM + "2-0"},
    ("1990", "ogol:5257902"): {"gm": 1, "gv": 1, "motivo": "Unión Española 1-1 La Serena: " + _TM, "obs": _OBS_TM + "0-0"},
    ("1990", "ogol:5257949"): {"gm": 0, "gv": 0, "motivo": "Huachipato 0-0 Palestino: " + _TM, "obs": _OBS_TM + "1-1"},
    ("1991", "ogol:5249721"): {"gm": 4, "gv": 2, "motivo": "O'Higgins 4-2 Deportes Concepción: " + _TM, "obs": _OBS_TM + "4-1"},
    ("1993", "ogol:5247516"): {"gm": 2, "gv": 1, "motivo": "Everton 2-1 Unión Española: " + _TM, "obs": _OBS_TM + "3-1"},
    ("1994", "ogol:5241920"): {"gm": 1, "gv": 0, "motivo": "Universidad Católica 1-0 Universidad de Chile: " + _TM,
                               "obs": _OBS_TM + "0-1"},
    # (a data fica 11/06/1995, do ogol e da Wikipédia em espanhol, Fecha 9; só o Transfermarkt dá 10/06)
    ("1995", "ogol:5237549"): {"gm": 2, "gv": 0, "motivo": "Palestino 2-0 La Serena: " + _TM + "; a data fica 11/06/1995 (ogol e "
                                                         "Wikipédia em espanhol; o Transfermarkt dá 10/06)",
                               "obs": _OBS_TM + "2-1; data 11/06 do ogol e da Wikipédia em espanhol (o Transfermarkt dá 10/06)"},
    # CH-007 (23/12/2026): os 4 jogos de 1985 que o ogol erra; o La Nación do dia seguinte (arpa.udp.cl, ficha de cada jogo
    # com público e gols) e a matriz de resultados da Wikipédia em inglês dão os placares, e com eles a tabela da chilehist
    # fecha (Everton 19-12-7 43-33, San Luis 8-12-18, Arica 7-13-18, O'Higgins 5-11-22). O ogol pôs 2 gols do Everton
    # contra o Arica no jogo errado (0-0 e 5-1 em vez de 0-2 e 3-1) e 1 do O'Higgins contra o San Luis (4-0 e 2-1 em vez
    # de 3-0 e 2-2): os totais de gols dos clubes não mudam
    ("1985", "ogol:5326708"): {"gm": 0, "gv": 2, "motivo": "Deportes Arica 0-2 Everton (04/08/1985): " + _LN85 + "05/08/1985 "
                                                         "(Arica 0, Everton 2; gols 57' Baeza e 89' P.P. Díaz)" + _CH007,
                               "obs": _OBS_LN + "0-0; La Nación de 05/08/1985 e Wikipédia em inglês: 0-2 (CH-007)"},
    ("1985", "ogol:5326898"): {"gm": 3, "gv": 1, "motivo": "Everton 3-1 Deportes Arica (04/12/1985): " + _LN85 + "05/12/1985 "
                                                         "(gols 24' P.P. Díaz, 65' e 72' Figueroa; 74' Cabrera)" + _CH007,
                               "obs": _OBS_LN + "5-1; La Nación de 05/12/1985 e Wikipédia em inglês: 3-1 (CH-007)"},
    ("1985", "ogol:5326634"): {"gm": 3, "gv": 0, "motivo": "O'Higgins 3-0 San Luis (23/06/1985): " + _LN85 + "24/06/1985 "
                                                         "(gols 35' e 65' Aníbal González, 77' Butti)" + _CH007,
                               "obs": _OBS_LN + "4-0; La Nación de 24/06/1985 e Wikipédia em inglês: 3-0 (CH-007)"},
    ("1985", "ogol:5326822"): {"gm": 2, "gv": 2, "motivo": "San Luis 2-2 O'Higgins (20/10/1985): " + _LN85 + "21/10/1985 "
                                                         "(gols 43' Arancibia, 52' Quiroz, 71' Garrido, 89' Orellana de "
                                                         "pênalti)" + _CH007,
                               "obs": _OBS_LN + "2-1; La Nación de 21/10/1985 e Wikipédia em inglês: 2-2 (CH-007)"},
    # (mando: o ogol põe o Palestino em casa nos dois jogos com o Audax; o La Nación de 17/11/1985 traz "Italiano (1)" antes
    # de "Palestino (5)", no Santa Laura, e a matriz da Wikipédia em inglês dá Audax 1-5 Palestino e Palestino 0-0 Audax)
    ("1985", "ogol:5326870"): {"m": "Audax Italiano", "v": "Palestino", "gm": 1, "gv": 5,
                               "motivo": "Audax Italiano 1-5 Palestino (16/11/1985): o ogol põe o Palestino em casa nos dois "
                                         "jogos com o Audax; La Nación de 17/11/1985 (Audax Italiano 1, Palestino 5, Santa "
                                         "Laura) e a matriz da Wikipédia em inglês dão o Audax como mandante (CH-007)",
                               "obs": "o ogol traz Palestino 5-1 Audax Italiano; La Nación de 17/11/1985 e Wikipédia em "
                                      "inglês dão o Audax como mandante (CH-007)"},
    # CH-013 (23/12/2026): divergências de 1986-1990 que o relatório punha na "tabela publicada" (a base desses anos é o
    # próprio ogol); a matriz de resultados da Wikipédia em inglês dá o placar que fecha a tabela da chilehist, e o La
    # Nación de 31/12/1988 confirma o de Unión Española x Concepción
    ("1986", "ogol:5324237"): {"gm": 3, "gv": 0, "motivo": "Everton 3-0 Rangers (09/11/1986): " + _WIKI_EN + "1986" + _FECHA,
                               "obs": _OBS_WIKI + "1-0; Wikipédia em inglês: 3-0, que fecha a tabela da RSSSF (CH-013)"},
    ("1988", "ogol:5276042"): {"gm": 3, "gv": 1, "motivo": "Unión Española 3-1 Deportes Concepción (30/12/1988): La Nación de "
                                                         "31/12/1988 (\"Hispanos ganaron 3 a 1 a Concepción\", ficha com o gol "
                                                         "de pênalti de Carlos Díaz aos 83') e " + _WIKI_EN + "1988" + _FECHA,
                               "obs": _OBS_WIKI + "3-0; La Nación de 31/12/1988 e Wikipédia em inglês: 3-1 (CH-013)"},
    ("1988", "ogol:5276064"): {"gm": 4, "gv": 2, "motivo": "Deportes Iquique 4-2 Everton (15/01/1989): " + _WIKI_EN + "1988" + _FECHA,
                               "obs": _OBS_WIKI + "4-1; Wikipédia em inglês: 4-2, que fecha a tabela da RSSSF (CH-013)"},
    ("1989", "ogol:5272402"): {"gm": 2, "gv": 2, "motivo": "Unión Española 2-2 Fernández Vial (11/11/1989): " + _WIKI_EN + "1989"
                                                         + _FECHA,
                               "obs": _OBS_WIKI + "1-1; Wikipédia em inglês: 2-2, que fecha a tabela da RSSSF (CH-013)"},
    ("1990", "ogol:5258048"): {"gm": 0, "gv": 0, "motivo": "O'Higgins 0-0 Cobresal (29/12/1990): " + _WIKI_EN + "1990" + _FECHA
                                                         + "; o Transfermarkt não serve aqui (na 28ª rodada põe O'Higgins 1-0 "
                                                           "Huachipato, o 3º jogo do par, e Universidad Católica 1-0 Cobresal)",
                               "obs": _OBS_WIKI + "1-0; Wikipédia em inglês: 0-0, que fecha a tabela da RSSSF (CH-013)"},
    ("1988", "ogol:5293713"): {"m": "Naval de Talcahuano", "v": "O'Higgins", "gm": 1, "gv": 1, "data": None, "rodada": None,
                               "motivo": "o ogol repete O'Higgins 0-2 Naval (com a mesma data, 28/08/1988, e a rodada 8); o jogo "
                                         "que falta é Naval 1-1 O'Higgins, de data desconhecida (CH-014)"},
    # RC5-622 (02/01/2027): 1970, Nacional, Serie B, 11ª rodada: a RSSSF dá Deportes Temuco 0-3 Everton; o solofutbol.cl
    # (1970_2a_fase:324, 18/10/1970, em Temuco) dá 2-3, e só com ele a tabela do Nacional da página (chile70:304 e :581) e a
    # da chilehist (:912) fecham no Temuco (24:21; com o 0-3, 22:21)
    ("1970", "chile70:463"): {"gm": 2, "gv": 3,
                              "motivo": "Deportes Temuco 2-3 Everton (18/10/1970): placar do solofutbol.cl, que fecha a "
                                        "tabela do Nacional da página e a da chilehist no Temuco (24:21); a RSSSF dá 0-3 "
                                        "(RC5-622)",
                              "obs": "placar do solofutbol.cl (2-3), que fecha a tabela do Nacional da RSSSF e a da "
                                     "chilehist; a RSSSF dá 0-3 (RC5-622)"},
    # RC5-622 (02/01/2027): 1969, Metropolitano, 8ª rodada: a linha do solofutbol.cl que dava a data (04/06/1969) não é deste
    # jogo (solofutbol.NAO_E_O_MESMO): fica sem data, com a nota
    ("1969", "chile69:80"): {"motivo": "Magallanes 0-1 Universidad Católica (8ª rodada do Metropolitano): sem data; o "
                                       "solofutbol.cl dá Universidad Católica 1-3 Magallanes em 04/06/1969, com outro placar e "
                                       "6 semanas depois da rodada: não é o mesmo jogo (RC5-622)",
                             "obs": "sem data: o solofutbol.cl dá Universidad Católica 1-3 Magallanes em 04/06/1969 (Santa "
                                    "Laura), com outro placar e 6 semanas depois da 8ª rodada (26-27/04); pode ser outro "
                                    "jogo (RC5-622)"},
    ("2011 Apertura", "chile2011:67"): {"esp": "", "gm": 2, "gv": 0,
                                       "motivo": "Ñublense 2-0 Wanderers: a decisão do tribunal foi revogada (\"award revoked\") (CH-015)"},
}
# 2020 (temporada até fev/2021): nas rodadas 1-8 (jan-mar/2020) os jogos adiados para ago-set no meio das rodadas faziam o
# leitor (ano pelo mês) pôr fevereiro e março em 2021 (rodadas 3-7, e a data inválida "2021-02-29"); o ano vai escrito
_D2020 = {47: "Jan 24", 50: "Jan 25", 53: "Jan 26", 57: "Jan 28", 62: "Jan 31", 64: "Feb 1", 68: "Feb 2", 72: "Feb 3",
          78: "Feb 7", 80: "Feb 8", 84: "Feb 9", 88: "Feb 10", 93: "Feb 14", 95: "Feb 15", 99: "Feb 16", 103: "Feb 17",
          109: "Feb 21", 112: "Feb 22", 115: "Feb 23", 119: "Feb 24", 124: "Feb 28", 126: "Feb 29", 130: "Mar 1", 134: "Mar 2",
          136: "Mar 3", 140: "Mar 5", 143: "Mar 7", 147: "Mar 9", 149: "Mar 10", 156: "Mar 14", 159: "Mar 15"}
for _n, _d in _D2020.items():
    assert ("chile2020", _n) not in CONSERTA_TEXTO
    CONSERTA_TEXTO[("chile2020", _n)] = (f"[{_d}]", f"[{_d}, 2020]", "rodadas 1-8 de 2020 jogadas em jan-mar/2020, antes da "
                                                                     "pausa da pandemia")
TABELAS_FORA: dict[tuple[str, str], str] = {}
# CH-013 (23/12/2026): de 1984 a 1995 a base dos jogos é o próprio ogol, e "o ogol traz os mesmos placares" não prova que o
# erro é da tabela publicada. O que as outras fontes de jogos dizem nos anos em que a tabela ainda não fecha:
BASE_OGOL: dict[str, str] = {
    "1987": ("a matriz de resultados da Wikipédia em inglês traz os mesmos placares do ogol em todos os jogos do Everton: duas "
             "fontes de jogos contra a tabela; fica o placar do ogol"),
    "1991": ("o ogol e o Transfermarkt dão Fernández Vial 1-0 Colo Colo (15/08/1991); a matriz da Wikipédia em inglês dá 0-1, "
             "que fecha a tabela: duas fontes contra duas e sem jornal da época (o arquivo do La Nación na arpa.udp.cl não "
             "tem 1991), fica o placar do ogol"),
    "1993": ("o Transfermarkt e a matriz de resultados da Wikipédia em inglês trazem os mesmos placares do ogol em todos os "
             "jogos do clube: três fontes de jogos contra a tabela; o erro é da tabela publicada"),
}
_BASE_OGOL_SEM = ("a base deste ano é o próprio calendário do ogol e nenhuma outra fonte de jogos foi conferida: fica o placar "
                  "do ogol (a tabela pode estar certa)")
EXPLICACOES: dict[str, list[str]] = {
    "1998": ["Artilheiro Pedro González 23 (RSSSF chiletops; o próprio jogador, em entrevista à Cooperativa de 2005, diz 23); "
             "a Wikipédia em espanhol e o national-football-teams dão 25 (CH-018, D-17 d)."],
    "1968": ["Artilheiro Eladio Zárate 32 (Wikipédia em espanhol, campeonatochileno.cl e national-football-teams); a RSSSF "
             "chiletops dá Carlos Reinoso 21 (CH-018, D-17 d)."],
    "1986": ["Everton e Rangers: a tabela da chilehist dá ao Everton 2 gols a mais contra o Rangers (33-38 e 33-42); só cabe "
             "no Everton 1-0 Rangers de 09/11/1986, e a matriz de resultados da Wikipédia em inglês dá 3-0: o placar foi "
             "corrigido (CH-013, 23/12/2026; o La Nación de 10 e 11/11/1986 não traz a ficha legível)"],
    "1985": ["CH-007 (23/12/2026): vice Everton (19-12-7, 50 pontos), como a chilehist e a Wikipédia em espanhol. Os jogos "
             "do ogol davam Everton 18-13-7 e San Luis 9-11-18: o ogol erra 4 placares (Arica 0-0 Everton e Everton 5-1 "
             "Arica, que são 0-2 e 3-1; O'Higgins 4-0 San Luis e San Luis 2-1 O'Higgins, que são 3-0 e 2-2), conferidos na "
             "ficha de cada jogo no La Nación do dia seguinte (arpa.udp.cl) e na matriz de resultados da Wikipédia em "
             "inglês; com eles, a tabela da chilehist fecha com os jogos. O mando de Audax Italiano 1-5 Palestino "
             "(16/11/1985) também vem dessas duas fontes (o ogol punha o Palestino em casa nos dois jogos)."],
    "1984": ["duas zonas (Norte e Sul) de 13 clubes e um quadrangular final. As tabelas das zonas (chilehist.html) dão 26 jogos "
             "por clube: os 24 da zona e 2 interzonais. O calendário do ogol, a base deste ano, não tem os 26 jogos "
             "interzonais; nenhuma outra fonte que baixamos os traz. A classificação é calculada com os jogos que há"],
    # CH-028 (02/01/2027): o ogol baixado de novo (igual: 0 a 2 links de jogo por página); 1967, 1969 e 1970 com as datas
    # do solofutbol.cl (solofutbol.py); os outros anos fecham sem data por falta de prova (D-266)
    **{a: ["CH-028 (23/12/2026 e 02/01/2027): os jogos ficam sem data, por falta de prova (D-266). O calendário do ogol "
           "desta edição não tem os jogos da temporada (a página 1 vem certa, com o título da edição, e sem jogos ou só com o "
           "desempate do fim; baixada de novo em 23/12/2026 e em 02/01/2027, igual); a RSSSF não traz as datas; a Wikipédia "
           "em espanhol só dá a data da final ou do desempate; o solofutbol.cl (cópia do Wayback Machine) só tem a tabela "
           "cruzada dos resultados, sem data; o La Nación (arpa.udp.cl) e a revista Estadio são páginas escaneadas, dia a "
           "dia. A pendência reabre com fonte nova"]
       for a in ("1951", "1952", "1953", "1954", "1955", "1956", "1957", "1959")},
    **{a: ["CH-028 (02/01/2027): o calendário do ogol desta edição não tem os jogos da temporada (baixado de novo em "
           "02/01/2027, igual) e a RSSSF não traz as datas; as datas vêm do solofutbol.cl (cópia do Wayback Machine, "
           "solofutbol.py), rodada por rodada, só nos jogos sem data" +
           (". Ficam sem data, por falta de prova (D-266), os 162 jogos da 2ª fase (Nacional; a página do solofutbol dela "
            "não está no Wayback Machine), os 2 do desempate do rebaixamento (fora do solofutbol) e 2 da 10ª rodada do "
            "Metropolitano, que o solofutbol traz com outros pares de clubes (Universidad Católica 4-3 Magallanes e Unión "
            "Española 3-3 Santiago Morning; na RSSSF, Santiago Morning 3-4 Universidad Católica e Magallanes 3-3 Unión "
            "Española)" if a == "1969" else
            ". Ficam sem data 4 jogos com a data errada no solofutbol (\"1900-07-28\" na 14ª rodada do Metropolitano e "
            "\"1970-09-12\" na 1ª da liguilla final, jogada de 9 a 16 de dezembro)" if a == "1970" else "")]
       for a in ("1967", "1969", "1970")},
    "1999": ["o octogonal final (\"Championship Playoff\") somou aos clubes um quarto dos pontos e todos os gols da 1ª fase: "
             "a tabela publicada mostra esses gols acumulados. Vitórias, empates e derrotas fecham com os jogos"],
}
# RC5-619 (02/01/2027; decisão da revisão, prova de duas fontes): o mando do solofutbol.cl
for _a in ("1967", "1969", "1970"):
    EXPLICACOES[_a].append(
        "RC5-619 (02/01/2027): o mando é o do solofutbol.cl nos jogos ligados a ele. No site o 1º clube joga sempre no "
        "próprio estádio (1967: Everton 17 de 17 em Sausalito, O'Higgins 17 de 17 no Braden; 1969: Green Cross 9 de 9 em "
        "Temuco; 1970: Huachipato 10 de 10 em Las Higueras) e o ogol da liguilla de 1969 dá o mesmo mando em 6 dos 8 jogos "
        "em que o site e a RSSSF diferem; a RSSSF não põe o mandante primeiro. Nesses jogos mandante e visitante (e os "
        "gols) foram trocados, com o mesmo id e a nota; a classificação não muda" +
        ("; nos 2 da liguilla em que o ogol dá o mando da RSSSF (Unión Española 0-2 Green Cross e Unión Española 2-2 "
         "Rangers), duas fontes contra uma, fica o da RSSSF" if _a == "1969" else ""))
# RC5-623 (02/01/2027): a troca do RC5-619 não vale quando o estádio da própria linha do site desmente o mando dele
EXPLICACOES["1970"].append(
    "RC5-623 (02/01/2027): em 2 jogos da 2ª fase o solofutbol.cl põe primeiro o clube de fora, e o estádio da própria "
    "linha mostra o mando da RSSSF: \"La Calera | Audax Italiano 2 / Unión Calera 1\" (6ª rodada, 06/09/1970) e "
    "\"Nacional | Concepción 2 / Audax Italiano 0\" (9ª rodada, 27/09/1970; o Nacional é a casa do Audax). Ficam Unión "
    "La Calera 1-2 Audax Italiano e Audax Italiano 0-2 Deportes Concepción, como na RSSSF (chile70). A regra (solofutbol.py): "
    "não troca o mando quando o estádio da linha está na cidade do 2º clube e não na do 1º, salvo em campo neutro (a "
    "liguilla final, quase toda no Nacional) e nos clássicos de Santiago; nos 244 jogos do RC5-619, só esses 2")
# RC5-624 (02/01/2027): o site e a RSSSF põem a Unión Española primeiro, mas o estádio é Temuco, e a 3ª fonte confirma
EXPLICACOES["1967"].append(
    "RC5-624 (02/01/2027): Deportes Temuco 2-4 Unión Española (18ª rodada, 27/08/1967, a 1ª do 2º turno): a RSSSF (chile67) "
    "e o solofutbol.cl põem a Unión Española primeiro, mas a linha do site dá o jogo em Temuco (\"Temuco | Union Española 4 "
    "/ Green Cross 2\") e a revista Estadio nº 1264 (1º/09/1967, \"Para la historia\", Memoria Chilena) dá \"Estadio "
    "Municipal de Temuco. Público: 5.783\"; a 1ª rodada (Unión Española 1-2 Green Cross, 09/04/1967) foi no Nacional. "
    "Mandante e visitante (e os gols) trocados, com o mesmo id, o estádio e a cidade; a classificação não muda. Nos 791 "
    "jogos ligados ao site, é o único em que o estádio da linha é a cidade do 2º clube sem troca do RC5-619")
EXPLICACOES["1969"].append(
    "RC5-622 (02/01/2027): Magallanes 0-1 Universidad Católica (8ª rodada do Metropolitano) fica sem data: a linha do "
    "solofutbol.cl que dava 04/06/1969 traz Universidad Católica 1-3 Magallanes, com outro placar, 6 semanas depois da "
    "rodada (26-27/04) e depois da última (31/05-01/06); o site traz o par 3 vezes (1ª, 8ª e 10ª rodadas) e o 0-1 da "
    "RSSSF fecha a tabela do Metropolitano: não é o mesmo jogo (talvez um jogo repetido)")
EXPLICACOES["1970"] += [
    "RC5-618 (02/01/2027): a final do título (\"Final\", chile70: Unión Española e Colo Colo empataram em 12 pontos na "
    "liguilla) entrou: Colo Colo 2-1 Unión Española, 27/01/1971, em Santiago (a RSSSF dá só \"- 1-71\"; o dia vem do "
    "ogol, jogo 7416012, e do solofutbol.cl, 1970_liguilla_final:84, iguais). Campeão e vice não mudam.",
    "RC5-622 (02/01/2027): Deportes Temuco 2-3 Everton (Nacional, 11ª rodada) pelo solofutbol.cl; a RSSSF dá 0-3, e só o "
    "2-3 fecha a tabela do Temuco (24:21) na página e na chilehist. Santiago Wanderers 2-1 Temuco (16ª rodada) fica o da "
    "RSSSF (o 1-1 do solofutbol não fecha o 6-6-6 do Temuco).",
    "RC5-622 (02/01/2027): Nacional, Serie A: as duas tabelas da página (chile70:293 e :570) dão Audax Italiano 7-2-9 "
    "(18:21, 16 pontos) e a 1ª dá Universidad Católica 32 gols pró (a 2ª, 35); a chilehist (Sector A) dá Audax 6-4-8 e "
    "Universidad Católica 35-27, como os jogos da RSSSF e do solofutbol.cl (iguais em todos os 18 jogos do Audax): o erro é "
    "das tabelas da página, nenhum jogo muda. Serie B: Everton (33:21 nos jogos, 34:22 na página e na chilehist) e "
    "Magallanes (28:29 e 29:30) ainda não fecham; caberia um 2-2 no Magallanes 1-1 Everton de 26/08/1970 (4ª rodada), mas "
    "a RSSSF e o solofutbol dão 1-1: fica, sem prova.",
]


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS: dict[str, str] = {
    "4.Ñublense                   18   3  7  7  21-29  17":
        "chile08:698: V+E+D (3+7+7 = 17) diferente de J (18) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "2.Universidad de Chile 34 16 12  4  38-21  1  45":
        "chile80:245: V+E+D (16+12+4 = 32) diferente de J (34) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
}
