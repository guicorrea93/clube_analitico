"""Correções e explicações da coleta da 1ª divisão de Aruba, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2002: a última rodada da fase regular vem com o título "Final Round" (que é a fase final em 1981)
    ("aruba02", 89): ("Final Round", "Round 18", "a última rodada da fase regular, com o título de fase final"),
    # 1990: a linha do Jong San Nicolas no topo da tabela tem jogos, gols e pontos, sem V-E-D: os gols (23-18) saem para a
    # tabela só com pontos ler a linha (com o C.D.R.A., o Jong Aruba, o Arsenal e o Sportboys, que vêm só com o nome)
    ("aruba90", 65): ("15           23-18  17", "15  17", "linha só com jogos, gols e pontos (os gols, 23-18, ficam no relatório)"),
    # 2004/05: "Round 10 start Feb 25" (o 2º turno, que a página não tem) era lido como a data da final, com o ano de 2004
    ("aruba05", 80): ("Round 10 start Feb 25", "[date unknown]", "a linha não é data de jogo: a final não tem data na página"),
    # 1934/35: o 3º jogo da melhor de três (não jogado) não tem data: herdava a do 2º jogo (13/01/1935)
    ("aruba35", 91): ("Third Match", "Third Match [date unknown]", "o 3º jogo, não jogado, não tem data na página"),
    # 1954: a nota de Aruba Juniors x R.C.A. (19/06) quebra em quatro linhas, ao lado das datas de 22/06 e 29/06, que o leitor
    # não pegava (Atomic x Lasalle e R.C.A. x Atomic ficavam com 19/06): a nota vai inteira para a linha do jogo
    ("aruba54", 28): ("[following a protest by Aruba Juniors,", "[following a protest by Aruba Juniors, the last 12 minutes "
                      "were to be replayed; this either did not happen or did not change the score; result annulled]",
                      "a nota inteira na linha do jogo (ela quebrava ao lado das datas de baixo)"),
    ("aruba54", 29): ("the last 12 minutes were to be replayed;", "", "a data de 22/06 sem a nota do jogo de cima"),
    ("aruba54", 30): ("this either did not happen or did not", "", "o jogo sem a nota do jogo de cima"),
    ("aruba54", 31): ("change the score; result annulled]", "", "a data de 29/06 sem a nota do jogo de cima"),
    # 1991: "[Aiug 13]" (erro de digitação): San Luis Deportivo x Arsenal ficava com a data de cima (11/08)
    ("aruba91", 34): ("[Aiug 13]", "[Aug 13]", "erro de digitação no mês (\"Aiug\")"),
    # 1999: "[June ?]" (mês sem dia, com interrogação) não era lido como data incerta: os cinco jogos de baixo herdavam 18/06
    ("aruba99", 32): ("[June ?]", "[date unknown]", "só o mês, com interrogação (\"June ?\"): data desconhecida"),
    # 2001: "[Jun/Jul]", "[Jul]", "[?]" e "[Aug]" (só o mês) não são datas: 18 jogos herdavam o 30/06 de cima
    ("aruba01", 34): ("[Jun/Jul]", "[date unknown]", "só os meses (\"Jun/Jul\"): data desconhecida"),
    ("aruba01", 39): ("[Jul]", "[date unknown]", "só o mês (\"Jul\"): data desconhecida"),
    ("aruba01", 43): ("[?]", "[date unknown]", "data desconhecida (\"?\")"),
    ("aruba01", 53): ("[Aug]", "[date unknown]", "só o mês (\"Aug\"): data desconhecida"),
    # 2010/11: "[tba]" (jogo não jogado, sem data): herdava a data de cima (29/03/2011)
    ("aruba2011", 205): ("[tba]", "[date unknown]", "jogo não jogado sem data (\"tba\")"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 1947: "R.C.A. n/p Trappers [awarded 0-0 win to R.C.A.; Trappers dns]": o leitor não acha o lado pela sigla
    ("1947", "aruba47:67"): {"esp": "wo_m", "gm": None, "gv": None, "motivo": "W.O. para o R.C.A. (\"awarded 0-0 win to "
                                                                            "R.C.A.; Trappers dns\")"},
    # 1950: o último jogo do Aruba Juniors antes da expulsão não foi homologado
    ("1950", "aruba50:64"): {"esp": "anulado", "motivo": "\"under protest Hollandia; not homologated\": o Aruba Juniors foi "
                                                         "expulso dois dias depois e os resultados dele foram anulados"},
    # 1954: "Aruba Juniors 1-1 R.C.A. [following a protest ... result annulled]" (a nota quebra em quatro linhas, entre as datas)
    ("1954", "aruba54:28"): {"esp": "anulado", "motivo": "o Aruba Juniors desistiu e os jogos dele foram anulados (\"result "
                                                         "annulled\")"},
    # 1954: o 2º tempo de R.C.A. x Lasalle de 11/09 foi jogado de novo depois do protesto do Lasalle ("2nd half replayed after
    # protest Lasalle"; o jogo de novo: "R.C.A. 4-1 Lasalle [replay 2nd half Sep 11; started at 1-0]"): fica só o placar final
    ("1954", "aruba54:74"): {"descartar": True, "motivo": "o 2º tempo foi jogado de novo (\"2nd half replayed after protest "
                                                          "Lasalle\"): vale o 4-1 do jogo refeito"},
    # 1983: o 1º jogo da final, abandonado com 1-1, foi dado ao Dakota (a nota quebra na linha de baixo: "awarded to Dakota")
    ("1983", "nedant83:104"): {"esp": "wo_m", "gm": 1, "gv": 1, "motivo": "abandonado com 1-1 (\"R.C.A. assaulted referee\") e "
                                                                       "dado ao Dakota (\"awarded to Dakota\"; a lista: \"w/o\")"},
    # 1985: o 2º jogo da final de novo foi abandonado com 1-0 para o Dakota, que saiu de campo; o título foi dado ao Estrella
    ("1985", "aruba85:194"): {"esp": "wo_v", "gm": 1, "gv": 0, "motivo": "abandonado com 1-0 aos 25' (o Dakota saiu de campo) "
                                                                      "e o título dado ao Estrella (\"Estrella were then of "
                                                                      "course handed the trophy\")"},
    # 1990 e 1991: "A w/o B" sem o lado na nota: W.O. para o mandante (a convenção da RSSSF; 1991: "[Jong Aruba dns]")
    ("1990", "aruba90:112"): {"esp": "wo_m", "motivo": "W.O. para o Jong San Nicolas (\"Jong San Nicolas w/o C.D.R.A.\")"},
    ("1991", "aruba91:53"): {"esp": "wo_m", "motivo": "W.O. para o Dakota (\"Jong Aruba dns\")"},
    # 2000: dois jogos da fase semifinal dados ao adversário (jogador irregular do Estrella; a nota vem na linha de baixo)
    ("2000", "aruba00:61"): {"esp": "wo_v", "motivo": "pontos para o Dakota: jogador irregular do Estrella (\"Eddy Landbrug "
                                                      "(Estrella) ineligible; awarded to Dakota\")"},
    ("2000", "aruba00:65"): {"esp": "wo_m", "motivo": "pontos para o Nacional: jogador irregular do Estrella (\"awarded to "
                                                      "Nacional\")"},
    # 2009/10: "Bubali 1-2 Sportboys [abandoned at 1-2 in 90' ...; result stood, Bubali 1 point deducted]": o placar vale
    ("2009/10", "aruba2010:119"): {"esp": "", "motivo": "abandonado aos 90', mas o placar valeu (\"result stood\")"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("1934/35", "aruba35:34"): "tabela de 3 de setembro de 1934 (\"Table (Sep 3)\"), no meio do campeonato, com o Republiek e o "
                               "Velocitas, que desistiram depois",
    ("2025/26", "aruba2026:263"): "tabela da Calle 4 de 17 de junho (\"Final Table (Jun 17)\"), com os placares de campo, antes "
                                  "dos recursos de 14 de julho; a de 15 de julho fecha com os jogos",
}
_ANTILHAS = "a liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora)"
_ANTILHAS_M = "A liga de Aruba numa seção da página das Antilhas Holandesas (a Kopa Antiano e Curaçao ficam de fora)"
EXPLICACOES: dict[str, list[str]] = {
    "1930/31": ["a 1ª edição do Escudo Rodger, antes da fundação da A.V.B. (1932); a página tem só os participantes (Lago FC, "
                "campeão, Hollandia, Vitesse, Pan Am SA, Eagle FC e Nederlandse Mariniers)"],
    "1933/34": ["campeonato abandonado (\"competition apparently abandoned as a new competition started on Jun 17\"), sem "
                "campeão; a página tem 23 jogos e duas tabelas (9 de abril e 21 de maio de 1934): a classificação é a de 21 de "
                "maio, que tem mais jogos do que a página"],
    "1934/35": ["o Republiek e o Velocitas desistiram e os resultados deles foram anulados; o Trappers e o Valeria desistiram "
                "no 2º turno e os jogos que faltavam foram dados por 0-5 ao Aruba Juniors e ao Hollandia",
                "o título foi decidido numa melhor de três entre os dois primeiros (\"Championship Playoff\": Hollandia 1-0 e "
                "1-0; o 1º depois de protesto, \"originally 1-1\"; o 3º jogo não foi preciso)",
                "a nota [*1] da lista: um jornal de Curaçao de 1944 diz que o Eagle ganhou o escudo em 1934, mas o clube não "
                "aparece nos jornais de Aruba de 1934; fica o Hollandia, como a lista"],
    "1942": ["a página tem só uma tabela de 5 de agosto de 1942, sem os gols, ordenada pela média de pontos por jogo (\"points/"
             "match ratio\"), e os três jogos que faltavam; o La Fama desistiu (fora); a nota da página: \"R.C.A. won "
             "championship\"; a A.S.U. 1942, na mesma página, é outra federação e fica de fora"],
    "1944": ["campeão desconhecido: a lista diz que foi o Aruba Juniors ou o Hollandia (nota [*2]); a edição fica sem campeão, "
             "sem vice e sem classificação"],
    "1947": ["o Jong Holland desistiu depois de dois jogos, anulados; o Trappers não apareceu (\"dns\") em três jogos, dados ao "
             "adversário sem gols (\"awarded 0-0 win\"), como a tabela conta",
             "Aruba Juniors 2-2 R.C.A. foi abandonado faltando 10 minutos, e o placar valeu (\"result stood\")"],
    "1949": ["só a tabela; o La Fama iria à repescagem com o Ajax, que não foi jogada (o A-Klasse foi reduzido a seis clubes): "
             "o La Fama, abaixo da linha de corte e fora de 1950, fica como rebaixado (a regra da linha de corte, revisão de "
             "24/12)"],
    "1950": ["o Aruba Juniors foi expulso em 17 de outubro (jogadores do San Nicolas Juniors) e o Arsenal desistiu: os "
             "resultados dos dois foram anulados; o San Nicolas Juniors desistiu sem jogar; a classificação são os três que "
             "ficaram, e o Aruba Juniors fica de fora"],
    "1951": ["tabela sem os gols; o Hollandia e o Volharding perderam todos os pontos por abandonar jogos; o San Nicolas "
             "Juniors desistiu ou foi excluído (fica fora)"],
    "1953/54": ["o A-Klasse ainda era a 1ª divisão; os cinco primeiros foram para a nova Hoofdklasse de 1954"],
    "1954": ["o Aruba Juniors desistiu em 18 de agosto e todos os jogos dele foram anulados (fica fora da classificação)",
             "Trappers e Atomic, empatados em 2º, jogaram um desempate (\"Second Place Playoff\": Trappers 4-1); o vice da "
             "lista é o Trappers"],
    "1955/56": ["só a tabela; o Hollandia desistiu e os resultados dele foram anulados (fica fora)"],
    "1956": ["só a tabela; a repescagem do Hollandia com o Jong Aruba, do A-Klasse, fica fora"],
    "1958": ["só a tabela; a repescagem do La Fama com o Jong Aruba, do A-Klasse, fica fora (o La Fama caiu)"],
    "1959": ["só a tabela: " + _ANTILHAS + " (nedant60); a repescagem do Estrella com o Bubali fica fora"],
    "1960": ["só a tabela: " + _ANTILHAS + " (nedant61); a tabela da página não fecha (\"total goal difference -1\")"],
    "1961": ["só a tabela: " + _ANTILHAS + " (nedant62)"],
    "1962/63": ["só a tabela: " + _ANTILHAS + " (nedant63); a tabela não fecha (\"2 more losses than wins; total goal "
                "difference -2\")"],
    "1963/64": ["só a tabela: " + _ANTILHAS + " (nedant64); a tabela não fecha (\"total goal difference -4\")"],
    "1964/65": ["só a tabela: " + _ANTILHAS + " (aruba64, que é uma página das Antilhas)"],
    "1965/66": ["só a tabela: " + _ANTILHAS + " (nedant66); o desempate do 2º lugar (\"Playoff for Subkampioenschap\": "
                "Estrella 2-1 Jong Aruba) fica fora; o vice é o Estrella, como a lista"],
    "1966/67": ["só a tabela: " + _ANTILHAS + " (nedant67)"],
    "1967/68": ["só a tabela: " + _ANTILHAS + " (aruba67); a tabela não fecha (\"total goal difference -1\"); o desempate "
                "do rebaixamento (Sport Boys x Tropical) fica fora"],
    "1968/69": [_ANTILHAS_M + " (aruba68), com todos os 56 jogos"],
    "1969/70": ["só a tabela: " + _ANTILHAS + " (nedant70, seção #aruba)"],
    "1970/71": ["só a tabela: " + _ANTILHAS + " (nedant70, seção #aruba71)"],
    "1973": ["só as tabelas: " + _ANTILHAS + " (nedant73): uma tabela de 27 de setembro (\"not all results Oct 1973 "
             "known\") e o topo da tabela final (\"Top Final Table\": os cinco primeiros, os dois primeiros sem números); a "
             "classificação é o topo da tabela final e, depois, os outros três na ordem da tabela de 27 de setembro"],
    "1974": ["só a tabela, só com os pontos (o Dakota e o Sportboys com V-E-D): " + _ANTILHAS + " (nedant75, seção #aruba); "
             "a repescagem do S.C.A. com o Independiente fica fora"],
    "1975": [_ANTILHAS_M + " (nedant75, seção #arubb): a tabela da fase regular, sem os gols, as semifinais e a final; a "
             "repescagem (Atlantico x Jong San Nicolas) fica fora",
             "a semifinal Bubali x R.C.A. teve um 3º jogo (1-1 na prorrogação; \"Bubali qualified on better overall "
             "record\"); \"S.C.A. bt Dakota\" sem placar"],
    "1976": ["só as tabelas: " + _ANTILHAS + " (nedant76); a classificação é a tabela da fase semifinal e, depois, a da "
             "fase regular; o desempate com o 7º (S.C.A. x La Fama) e a repescagem do La Fama com o Sportboys ficam fora"],
    "1977": [_ANTILHAS_M + " (nedant77); a classificação é a tabela da fase semifinal e, depois, a da fase regular; o título "
             "foi decidido na final entre os dois primeiros da fase semifinal (Estrella 0-0 e 2-1 R.C.A.); a repescagem do "
             "S.C.A. com o La Fama fica fora"],
    "1978": [_ANTILHAS_M + " (nedant78): só a final (R.C.A. 2-1 e 2-0 Estrella)"],
    "1981": ["a página (aruba81, das Antilhas) tem uma tabela da fase regular de 9 de setembro, antes do fim, e todos os jogos "
             "da fase final (\"Final Round\"): a classificação é a tabela da fase final e, depois, a de 9 de setembro; a "
             "repescagem dos três últimos com o C.D.R.A. fica fora"],
    "1983": [_ANTILHAS_M + " (nedant83): a tabela da fase regular, as semifinais e a final; a semifinal R.C.A. x Estrella não "
             "tem resultados (\"R.C.A. eliminated Estrella; results not known\")"],
    "1984": [_ANTILHAS_M + " (nedant84): só a fase semifinal (a tabela sem os gols da última rodada, \"missing goals last "
             "round\") e a final, em jogo único"],
    "1985": ["a final (Estrella 3-0 e 1-2 Dakota) foi jogada de novo, porque cada um venceu um jogo; o 2º jogo da final de "
             "novo foi abandonado e o título dado ao Estrella; a tabela da fase semifinal começa no 2º lugar (o Dakota, 1º da "
             "fase regular, já estava na final)"],
    "1990": ["Bubali, Dakota, La Fama, R.C.A. e San Luis Deportivo saíram da A.V.B. e jogaram a LIPROF (fora); a classificação "
             "é o topo da tabela da fase regular (\"Top Final Table\"; o Jong San Nicolas com 15 jogos, 23-18 e 17 pontos), com "
             "o Jong San Nicolas, vice, em 2º; o 3º jogo da final não foi preciso"],
    "1991": ["turno único com 11 clubes; a página tem 32 jogos e só o topo da tabela (R.C.A. e Dakota; o Jong Aruba e o "
             "Arsenal sem posição): a classificação são os dois primeiros"],
    "1993": ["a classificação é a tabela da fase semifinal (\"Play-off Semi Final\") e, depois, a da fase regular; a final "
             "teve três jogos (2-2, 1-1 e Riverplate 3-2)"],
    "1994": ["a classificação é a tabela da fase semifinal (\"Play-off Semi Final\") e, depois, a da fase regular"],
    "1998": ["só a fase semifinal (\"Partial Results\"; a tabela sem os gols) e a final, em jogo único"],
    "1999": ["só os jogos conhecidos; a tabela da fase final tem gols faltando (\"missing goals of 1 match\")"],
    "2000": ["dois jogos da fase semifinal foram dados ao adversário do Estrella por jogador irregular (as notas da página); a "
             "final teve três jogos (1-1, 1-1 e Nacional 1-0), em março de 2001: a edição acaba em 2001 (o rótulo \"2000\" "
             "fica, como a lista; ARU1-005)"],
    "2001": ["só os jogos conhecidos; a tabela da fase regular é a dos jogos conhecidos (\"based on known results\"), e a da "
             "fase final tem só a ordem: a classificação é essa ordem"],
    "2002": ["a fase semifinal (\"Buelta di 6\") e a fase final levam os pontos da fase regular; a classificação é a tabela "
             "da fase final, depois a da fase semifinal e, depois, a da fase regular",
             "a tabela da fase semifinal repete os pontos da fase regular (Estrella 35, Caravel 32, Dakota 22): na classificação "
             "o 4º, o 5º e o 6º ficam com os pontos da fase semifinal (11, 10 e 10), sem ajuste, com a nota (ARU1-002)"],
    "2003/04": ["Caravel x Estrella (0-0) foi dado 0-2 ao Estrella, depois de recursos; o Britannia e o Estrella, empatados em "
                "2º na fase final, jogaram um desempate de três jogos (\"'Additional Playoff'\") pela vaga na final",
                "a página põe a data na frente do jogo, com o ano de dois dígitos (às vezes errado, \"11-07-06\"): fica o dia "
                "e o mês, com o ano da temporada",
                "o Riverplate, 10º abaixo da linha de corte da tabela e fora de 2004/05, fica como rebaixado (ARU1-001); o "
                "Sportboys, 9º, joga 2004/05"],
    "2004/05": ["a página tem só o 1º turno da fase regular (9 rodadas; \"Round 10 start Feb 25\") e a final (Britannia 2-1 e "
                "1-0 R.C.A.); a página diz que o Nacional foi o 3º e o Dakota o 4º (\"Third Place: Nacional\"), ao contrário da "
                "tabela do 1º turno: fica a ordem da tabela"],
    "2005/06": ["a tabela da fase regular tem os gols em dúvida para o Dakota e o Sportboys (\"[31-18?]\", \"[12-61?]\"); a "
                "final teve três jogos"],
    "2009/10": ["Bubali 1-2 Sportboys foi abandonado aos 90', mas o placar valeu e o Bubali perdeu 1 ponto",
                "o Brazil Juniors e o Sportboys caíram na repescagem com a 2ª divisão (\"SV Brazil Juniors and SV Sportboys were "
                "both relegated from Division di Honor to Division Uno\"; ARU1-001)"],
    "2006/07": ["o Juventud Tanki Leendert, 10º abaixo da linha de corte da tabela e fora de 2007/08, fica como rebaixado; o "
                "Caiquetio caiu na repescagem (\"Relegated\" na tabela dela)"],
    "2013/14": ["o Caiquetio jogou a repescagem com a 2ª divisão e não ficou (\"SV Bubali and FC San Nicolas qualified for "
                "Division di Honor 2014/15\"): rebaixado (ARU1-001)"],
    "2010/11": ["Sporting x Bubali não foi jogado, por não valer mais nada (\"not played due to irrelevance\")"],
    "2011/12": ["a página tem só as tabelas e a final: a classificação é a tabela da fase final e, depois, a da fase regular"],
    "2012/13": ["o Sporting desistiu e os jogos dele foram anulados (fica fora); a fase regular é seguida da Calle 6, da Calle "
                "4 e da final"],
    "2016/17": ["o Jong Aruba desistiu depois de nove jogos, que foram anulados (fica fora)"],
    "2019/20": ["campeonato abandonado (pandemia de covid-19), sem campeão: a classificação é a tabela da parada (\"Table at "
                "abandonment\", 11 rodadas)"],
    "2022/23": ["Nacional x Dakota foi abandonado com 1-1 aos 81' (falta de luz) e jogado de novo; depois da fase regular, a "
                "Gold League (os seis primeiros), a Calle 4 e a final; a Silver League (os quatro últimos com clubes da Division "
                "Uno) é a repescagem e fica fora; o SC United e o Independiente Porto Caravel, abaixo da linha de corte e fora de "
                "2023/24, ficam como rebaixados (Wikipédia en: \"relegated: Caravel, United\"; ARU1-001)"],
    "2025/26": ["dois jogos da Calle 4 foram dados ao adversário depois de recursos (14 de julho), o que trocou os finalistas: a "
                "tabela de 17 de junho, com os placares de campo, fica fora da conferência"],
}
# rebaixados na repescagem com a 2ª divisão ("Promotion/Relegation Playoff", Silver League), que a tabela marca só como
# "Relegation Playoff" (ARU1-001); nenhum deles joga a edição seguinte
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    # RC5-184: a página de 2005/06 não fala em rebaixamento nem tem a linha de corte, mas a de 2006/07 (aruba07, "Second Level
    # 2006/07, Division Uno") tem os dois na 2ª divisão, e a 1ª de 2006/07 tem 10 clubes sem eles
    "2005/06": [("Sportboys", "a RSSSF põe o clube na Division Uno de 2006/07 (aruba07: \"4.SV Sportboys 17 7 4 6 28-25 25\"); "
                              "a página de 2005/06 não fala em rebaixamento"),
                ("Estudiantes", "a RSSSF põe o clube na Division Uno de 2006/07 (aruba07: \"2.SV Estudiantes 17 13 2 2 45-22 41\"); "
                                "a página de 2005/06 não fala em rebaixamento")],
    "2009/10": [("Brazil Juniors", "rebaixado na repescagem com a 2ª divisão (RSSSF aruba2010: \"SV Brazil Juniors and SV Sportboys "
                                   "were both relegated from Division di Honor to Division Uno\")"),
                ("Sportboys", "rebaixado na repescagem com a 2ª divisão (RSSSF aruba2010: \"SV Brazil Juniors and SV Sportboys were "
                              "both relegated from Division di Honor to Division Uno\")")],
    "2013/14": ("Caiquetio", "rebaixado na repescagem com a 2ª divisão (RSSSF aruba2014: \"SV Bubali and FC San Nicolas qualified "
                             "for Division di Honor 2014/15\"; o Caiquetio jogou a repescagem e não ficou)"),
}
# rebaixamento que a página marca (ou a linha de corte dá, CORTE_REBAIXA) e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    "2023/24": ("Atletico Santa Fe", "ficou na 1ª pela repescagem (RSSSF aruba2024: \"Santa Fe remain at first level\") e depois "
                                     "desistiu da Division di Honor 2024/25 (\"Santa Fe withdrawing\"): não caiu (ARU1-001)"),
    "2024/25": ("SC United", "ficou na 1ª pela repescagem e depois desistiu da Division di Honor 2025/26 (RSSSF aruba2025: \"after "
                             "the season, United withdrew from the Division Honor for 2025/26\"): não caiu (ARU1-001)"),
}
