"""Correções e explicações da coleta da 1ª divisão de Bonaire, edição a edição (entram no relatório).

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
_NOTA = "a nota do jogo de cima, que quebra na coluna da direita, vai inteira para a linha do jogo"
_SEM_NOTA = "a linha sem a nota do jogo de cima (a data e o jogo de baixo voltam a ser lidos)"
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 1968/69: a nota de S.U.N.T. x Vitesse quebra ao lado da data de baixo ("[Feb 2?]")
    ("aruba68", 380): ("[replay or homologation", "[replay or homologation abandoned match?]", _NOTA),
    ("aruba68", 381): ("abandoned match?]", "", _SEM_NOTA),
    # 1967/68: o bairro do S.U.N.T. com barra ("(Nikiboko/Tera Corà)") não era lido na tabela só com a ordem
    ("aruba67", 122): ("(Nikiboko/Tera Corà)", "(Nikiboko-Tera Corà)", "a barra no bairro cortava a tabela só com a ordem"),
    # 2004/05: "[Mar]" e "[Apr]" (só o mês) não são datas: os jogos de baixo herdavam a data de cima
    ("nedant05", 432): ("[Mar]", "[date unknown]", "só o mês (\"Mar\"): data desconhecida"),
    ("nedant05", 448): ("[Apr]", "[date unknown]", "só o mês (\"Apr\"): data desconhecida"),
    # 2006/07: a nota de Juventus x Real Rincon (pontos para o Juventus) quebra em três linhas, ao lado da data de 01/11 e
    # do jogo Vitesse x ATC
    ("nedant07", 568): ("[points awarded to Juventus; Rincon", "[points awarded to Juventus; Rincon used ineligible player "
                        "Juan Zuninga; goal record unchanged]", _NOTA),
    ("nedant07", 569): ("used ineligible player Juan Zuninga;", "", _SEM_NOTA),
    ("nedant07", 570): ("goal record unchanged]", "", _SEM_NOTA),
    # 2007/08: "Moved Matches [Apr/May]" (só os meses): os sete jogos herdavam o 17/04 de cima
    ("nedant08", 565): ("Moved Matches [Apr/May]", "Moved Matches [date unknown]", "só os meses (\"Apr/May\"): data desconhecida"),
    # 2007/08: Uruguay 4-3 ATC foi dado ao ATC em 29/07, mas a decisão foi revogada em 08/08 (vale o 4-3, como a tabela):
    # a nota sem o "awarded 0-3", que o leitor lia como placar oficial; o fim da nota saía na linha dos autores
    ("nedant08", 692): ("[awarded 0-3 on Jul 29; award]", "[result stood: the 0-3 award of Jul 29 was revoked on Aug 8]",
                        "a decisão foi revogada (\"award revoked on Aug 8\"): vale o placar de campo"),
    ("nedant08", 693): ("     revoked on Aug 8]", "", "a linha dos autores sem o fim da nota do jogo"),
    # 2007/08: a nota de Vespo x Uruguay (dado ao Uruguay) quebra ao lado da data de 10/07 e do jogo de baixo
    ("nedant08", 736): ("[awarded 0-3; originally 0-0;", "[awarded 0-3; originally 0-0; Vespo listed 7 (instead of 6) "
                        "subsitute players]", _NOTA),
    ("nedant08", 737): ("Vespo listed 7 (instead of 6)", "", _SEM_NOTA),
    ("nedant08", 738): ("subsitute players]", "", _SEM_NOTA),
    # 2007/08: "[Jul 29-Aug 3]" (intervalo de datas) não é data: os jogos de baixo herdavam a data de cima
    ("nedant08", 782): ("[Jul 29-Aug 3]", "[date unknown]", "intervalo de datas (\"Jul 29-Aug 3\"): data desconhecida"),
    ("nedant08", 788): ("[Jul 29-Aug 3]", "[date unknown]", "intervalo de datas (\"Jul 29-Aug 3\"): data desconhecida"),
    # 2001/02: ATC x Real Rincon (W.O., depois da tabela revista de 12/09) não tem data: herdava o 25/08 de cima
    ("nedant02", 415): ("", "[date unknown]", "o jogo depois da tabela revista não tem data na página"),
    # 2009 e 2010: notas que quebram ao lado da data de baixo
    ("nedant09", 790): ("[awarded 3-0; Flamingo showed with", "[awarded 3-0; Flamingo showed with insufficiently many players]",
                        _NOTA),
    ("nedant09", 791): ("insufficiently many players}", "", _SEM_NOTA),
    ("nedant2010", 727): ("[awarded 2-0; abandoned at 1-0", "[awarded 2-0; abandoned at 1-0 in 90']", _NOTA),
    ("nedant2010", 728): ("in 90']", "", _SEM_NOTA),
    ("nedant2010", 735): ("[abandoned at 2-1 in 86' after", "[abandoned at 2-1 in 86' after linesman was insulted]", _NOTA),
    ("nedant2010", 736): ("linesman was insulted]", "", _SEM_NOTA),
    ("nedant2010", 743): ("[remaining 4' (and 4' injury", "[remaining 4' (and 4' injury time)]", _NOTA),
    ("nedant2010", 744): ("time)]", "", _SEM_NOTA),
    ("nedant2010", 749): ("[abandoned at 1-2 at half-time", "[abandoned at 1-2 at half-time due to power failure]", _NOTA),
    ("nedant2010", 750): ("due to power failure]", "", _SEM_NOTA),
    # 2014, 2016/17 e 2024/25: o mesmo
    ("bonaire2014", 205): ("[abandoned at 2-0 in 75' as Arriba Perú had", "[abandoned at 2-0 in 75' as Arriba Perú had only 7 "
                           "players left; result stood]", _NOTA),
    ("bonaire2014", 206): ("only 7 players left; result stood]", "", _SEM_NOTA),
    ("bonaire2017", 344): ("[awarded 0-3; abandoned at 0-2 at half-time,", "[awarded 0-3; abandoned at 0-2 at half-time, "
                           "Uruguay walked off]", _NOTA),
    ("bonaire2017", 345): ("Uruguay walked off]", "", _SEM_NOTA),
    ("bonaire2024", 114): ("[abandoned at 1-0 in 68' after attack", "[abandoned at 1-0 in 68' after attack Vespo player on "
                           "referee; result stood]", _NOTA),
    ("bonaire2024", 115): ("Vespo player on referee; result stood]", "", _SEM_NOTA),
    ("bonaire2024", 116): ("[awarded 3-0; originally 2-3,", "[awarded 3-0; originally 2-3, Independiente fielded ineligible "
                           "player]", _NOTA),
    ("bonaire2024", 117): ("Independiente fielded ineligible player]", "", _SEM_NOTA),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2006/07: "Juventus 1-2 Real Rincon [points awarded to Juventus; Rincon used ineligible player ...; goal record unchanged]"
    ("2006/07", "nedant07:568"): {"esp": "wo_m", "motivo": "pontos para o Juventus: jogador irregular do Real Rincon (\"points "
                                                           "awarded to Juventus\"); os gols do campo ficam na tabela (\"goal "
                                                           "record unchanged\")"},
    # 2001/02: o Uruguay foi excluído do playoff pelos incidentes de 25/08 ("their results were annulled")
    ("2001/02", "nedant02:395"): {"esp": "anulado", "motivo": "o Uruguay foi excluído do playoff em 12/09 e os resultados dele "
                                                              "foram anulados"},
    ("2001/02", "nedant02:399"): {"esp": "anulado", "motivo": "o Uruguay foi excluído do playoff em 12/09 e os resultados dele "
                                                              "foram anulados"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2007/08", "nedant08:554"): "tabela das três primeiras rodadas do campeonato da FFB (só com os quatro clubes que ficaram "
                                 "na FFB), antes da liga unificada; a tabela final soma esses jogos com os da liga unificada",
}
_ANTILHAS = "a liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora)"
_ANTILHAS_M = "A liga de Bonaire numa seção da página das Antilhas Holandesas (Curaçao, Aruba e a Kopa Antiano ficam de fora)"
EXPLICACOES: dict[str, list[str]] = {
    "1960/61": ["a 1ª liga da B.V.B. atual (fundada em 31/05/1960 por oito clubes; a lista: \"its first league competition "
                "finished in 1961\"); as federações de mesmo nome de 1933-37 e 1954 não deixaram dados"],
    "1967/68": ["só a ordem dos quatro primeiros (\"Top Final Table\", sem números): " + _ANTILHAS + " (aruba67); os outros "
                "três (Flamingo, Vespo e Uruguay) caíram para a nova B-Klasse (\"the other 3 participants (Flamingo, Vespo, "
                "Uruguay) were relegated to the new B-Klasse\") e entram no fim da classificação, sem posição conhecida entre "
                "eles, como rebaixados"],
    "1968/69": [_ANTILHAS_M + " (aruba68): os quatro clubes do Hoofdklasse em três turnos (18 jogos); S.U.N.T. x Vitesse foi "
                "abandonado com 1-1 (\"due to darkness\") e o 1-1 seguinte é o jogo de novo ou a homologação do placar (a página "
                "não sabe: \"replay or homologation abandoned match?\"), como a tabela conta; o A-Klasse, de baixo, fica fora"],
    "1969/70": ["o vice é o Estrellas: o Real Rincon foi o 2º até um protesto do Estrellas ser aceito, os dois ficaram "
                "empatados e o Real Rincon não quis jogar o desempate (a nota da nedant70)"],
    "1973": ["só a tabela: " + _ANTILHAS + " (nedant73); a tabela dá 6 pontos ao S.U.N.T. (3 vitórias e 2 empates dariam 8), "
             "sem nota na página: fica o publicado"],
    "1974/75": ["só a tabela: " + _ANTILHAS + " (nedant75)"],
    "1976": [_ANTILHAS_M + " (nedant76): só o 1º jogo do campeonato (Estrellas 1-0 Vespo) e a decisão do título entre o "
             "Juventus e o Real Rincon, empatados em pontos (\"Championship Playoff\": 3-2 e 2-1 para o Juventus); sem tabela, "
             "a classificação são o campeão e o vice da lista"],
    "1977": [_ANTILHAS_M + " (nedant77): a tabela de 7 de outubro, os dois jogos que faltavam e a tabela final da fase "
             "regular (sem os gols); os três primeiros jogaram três triangulares pelo título: os dois primeiros só com empates "
             "(o \"Real Rincon drw Juventus\" do 2º, sem placar, entra como empate sem gols conhecidos e sem data: a "
             "página dá \"[Nov 20?]\"); o 3º, com prorrogação e pênaltis previstos "
             "para os empates, foi ganho pelo Juventus (duas vitórias); a classificação é a tabela do 3º triangular e, depois, a da fase regular"],
    "1983": [_ANTILHAS_M + " (nedant83): só uma tabela de 5 de outubro (2 a 4 jogos por clube, turno único) e a final "
             "(Uruguay 2-0 e 3-0 Estrellas); a classificação é o campeão e o vice e, depois, a ordem dessa tabela"],
    "1988": [_ANTILHAS_M + " (nedant88): a tabela da fase regular, a do desempate do 2º lugar (\"Second Place Playoff\", com o "
             "Flamingo admitido \"for unclear reasons\") e a final, sem placar (\"Juventus lt Estrellas\": o Estrellas venceu); "
             "a classificação é o campeão e o vice e, depois, a ordem da tabela da fase regular"],
    "1996": ["a lista dá o placar da final (Real Rincon 0-0 e 1-0 Vespo), sem datas nem mando: os jogos ficam fora"],
    "1997": [_ANTILHAS_M + " (nedant97, \"Bonaire Championship\"): só a final (Real Rincon 1-0 Estrellas)"],
    "1999/00": ["só as tabelas: " + _ANTILHAS + " (nedant00, \"Bonaire Championship 2000\"): a fase regular, a 2ª fase (\"Final "
                "di Playoff\"; a página: \"total GD -2\") e a final (\"Kampeonato\", dois jogos, 4-1 no agregado); a "
                "classificação é a tabela da final, depois a da 2ª fase e, depois, a da fase regular; a Juventus foi à Kopa "
                "Antiano no lugar do campeão Estrellas (\"following 'irregularities'\")"],
    "2001/02": [_ANTILHAS_M + " (nedant02, \"Bonaire 2002\"; o \"Bonaire 2001\" da mesma página é o torneio de transição "
                "2000/01, fora): só uma tabela da fase regular de 20 de agosto, o playoff e a final (Estrellas 1-0 Real "
                "Rincon); o Uruguay foi excluído do playoff pelos incidentes de 25 de agosto e os resultados dele foram "
                "anulados; o ATC não apareceu contra o Real Rincon (dado por 0-3); a classificação é a tabela final do playoff "
                "e, depois, a ordem da tabela de 20 de agosto"],
    "2003/04": ["Estrellas x Uruguay, da última rodada do playoff, não foi jogado (\"-\" na página; a tabela tem 5 jogos para "
                "os dois)"],
    "2004/05": [_ANTILHAS_M + " (nedant05): só os jogos conhecidos da fase regular e do playoff, as tabelas e a final, que "
                "teve três jogos (0-0, 0-0 e Juventus 1-0); a classificação é a tabela do playoff e, depois, a da fase regular"],
    "2006/07": ["Juventus 1-2 Real Rincon deu os pontos ao Juventus (jogador irregular do Real Rincon), com os gols do campo na "
                "tabela; Uruguay x Estrellas foi dado ao Estrellas por 0-3 (\"Uruguay dns\"); a Super Cup de setembro fica fora"],
    "2007/08": ["o campeonato da FFB começou com os quatro clubes que ficaram na federação (Juventus, Vitesse, Estrellas e ATC, "
                "três rodadas); os cinco clubes da FDF (Vespo, Real Rincon, Uruguay, Arriba Perú e Atlétiko Flamingo) voltaram "
                "à FFB em abril e entraram na liga unificada, em que os jogos de antes valeram (\"matches played in FFB "
                "championship prior to unification remain valid\"); a Pre-Temporada e a liga da FDF, abandonada, ficam fora",
                "Uruguay 4-3 ATC foi dado ao ATC por 0-3 em 29/07, mas a decisão foi revogada em 08/08: vale o 4-3, como a "
                "tabela; Vespo x Uruguay (0-0 no campo) foi dado ao Uruguay por 0-3",
                "a tabela final da página dá 34 pontos ao Juventus, 3 a mais do que as 10 vitórias e o empate (31), sem nota "
                "(a soma dos pontos da tabela passa em 3 a dos jogos): fica o publicado, e a ordem não muda"],
    "2009": ["o Atlétiko Flamingo perdeu 3 pontos por não ter jogado a 1ª rodada (o jogo foi dado ao Arriba Perú por 3-0); a "
             "final teve dois jogos (Juventus 2-1 e 2-1)"],
    "2010": ["dois jogos do Vitesse abandonados foram completados no mesmo dia, 21 de abril (os 4 minutos que faltavam contra o "
             "Atlétiko Flamingo e o 2º tempo contra o ATC), como a página põe; Juventus x ATC, abandonado com 1-0 aos 90', foi "
             "dado ao Juventus por 2-0; o 3º jogo da final não foi preciso"],
    "2012": ["a lista dá o placar da final (Juventus 2-0 Estrellas), sem data nem mando: o jogo fica fora"],
    "2015/16": ["o Estrellas desistiu (ou foi excluído) no fim do 1º turno e os oito jogos dele foram anulados: fica fora da "
                "classificação; a fase regular é seguida da Buelta di 6, da Buelta di 4 e da final; a Kopa MCB 2015, na "
                "mesma página, fica fora"],
    "2016/17": ["Uruguay x Vespo, abandonado com 0-2 no intervalo (o Uruguay saiu de campo), foi dado ao Vespo por 0-3"],
    "2018/19": ["turno e returno sem playoff (o campeão é o 1º da tabela); Atlétiko Flamingo x Juventus não foi jogado "
                "(\"remaining match not played\")"],
    "2019/20": ["campeonato abandonado (pandemia de covid-19), sem campeão: a classificação é a tabela da parada (\"Table at "
                "abandonment\", 11 rodadas); o Torneo 60 Aña FFB 2020, na mesma página, fica fora"],
    "2021": ["Young Boys 4-2 Estrellas, de 04/06, foi anulado e jogado de novo em 19/08 (2-2); dois jogos foram dados fora de "
             "campo (Juventus 4-2 ATC, dado ao ATC por 0-3; Vespo 1-1 Young Boys, dado ao Vespo por 3-0); a FFB Cup, na "
             "mesma página, fica fora"],
    "2024/25": ["Young Boys x Independiente (2-3 no campo) foi dado ao Young Boys por 3-0 (jogador irregular do Independiente)"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
