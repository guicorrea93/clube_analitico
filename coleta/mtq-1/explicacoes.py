"""Correções e explicações da coleta da 1ª divisão de Martinica, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
"""
from __future__ import annotations

_CF = "Club Franciscain"
_CC = "Club Colonial"
_GS = "Golden Star (Martinica)"
_GA = "La Gauloise de Trinité"
_SS = "Stade Spiritain"
_IN = "Intrépide"
_ES = "Essor (Le Robert)"


def _x(linha: int, m: str, v: str, gm: int | None, gv: int | None, fase: str = "Final", data: str | None = None,
       obs: str = "", esp: str = "") -> dict:
    """Jogo da martinpre61 escrito em texto corrido ("Martinique Final: Club Colonial 4-1 Stade Spiritaine")."""
    return {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "fase": fase, "data": data, "obs": obs, "esp": esp,
            "fonte_id": f"rsssf:martinpre61:{linha}"}


# a final do campeonato da Martinica (o campeão de Fort-de-France contra o do resto da ilha), na linha "Martinique Final"
EXTRAS: dict[str, list[dict]] = {
    "1923": [_x(117, _CC, _SS, 4, 1)],
    "1924": [_x(127, _CC, _GA, 4, 0, obs="em Fort-de-France")],
    "1925": [_x(135, _GA, _IN, 2, 4, obs="em Trinité; na prorrogação (\"aet\")")],
    "1926": [_x(143, _CC, _GA, 3, 0, data="1926-06-27")],
    # 1927: o campeonato de Fort-de-France foi anulado e o Club Colonial e o Golden Star, empatados, foram à final, que virou
    # um triangular com a Gauloise ("Final Triangular")
    "1927": [_x(164, _GS, _CC, 2, 0, "Fase final", "1927-06-12"), _x(165, _CC, _GA, 1, 0, "Fase final", "1927-06-19"),
             _x(166, _GS, _GA, 9, 2, "Fase final", "1927-06-26")],
    "1928": [_x(175, _GS, _SS, 3, 1)],
    "1929": [_x(183, _GS, _SS, 2, 1)],
    "1930": [_x(191, _CC, _ES, 5, 0)],
    "1931": [_x(199, _CC, _ES, 2, 0)],
    "1932": [_x(219, _SS, _GS, 2, 1, data="1932-07-03", obs="o primeiro título de um clube de fora de Fort-de-France")],
    "1933": [_x(237, _IN, _SS, 3, 1)],
    "1939": [_x(296, _GS, _SS, 0, 0, obs="o 1º jogo da final (\"replay after 0-0 draw\")"),
             _x(296, _GS, _SS, 2, 0, obs="o jogo de desempate da final (\"replay\")")],
    "1940": [_x(323, _CC, _CF, 7, 0)],
    "1942": [_x(373, _CC, _GA, 1, 1), _x(374, _CC, _GA, 2, 0, data="1942-06-14", obs="o jogo de desempate da final (\"Replay\")")],
    "1943": [_x(407, _CC, _GA, None, None, esp="wo_m", obs="W.O.: a Gauloise não conseguiu formar um time (\"Gauloise unable "
                                                            "to raise a team\")")],
    "1944": [_x(422, _GA, _CC, 2, 1)],
    "1945": [_x(472, "Good Luck", _GA, 2, 0)],
}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 1954/55: "4.Club  Colonial" (dois espaços no nome): o leitor separava "Club" do resto
    ("martinpre61", 913): ("Club  Colonial", "Club Colonial", "dois espaços no meio do nome"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2009/10: "Club Franciscain awd Club Colonial [awarded 0-0 win to Club Colonial; abandoned at 2-4 in 75' after stone
    # throw from crowd]": o leitor não acha o lado (os dois nomes começam por "Club")
    ("2009/10", "frant2010:1478"): {"esp": "wo_v", "gm": None, "gv": None,
                                    "motivo": "vitória dada ao Club Colonial (\"awarded 0-0 win to Club Colonial\"; abandonado "
                                              "com 2-4 aos 75'), como a tabela conta"},
    # 2023/24: "Aiglon abd RC Saint-Joseph [abandoned at 0-1 around 85' ...; result presumably to stand]": a tabela da
    # página é "under assumption result of abandoned match May 18 stood"
    ("2023/24", "frant2024:980"): {"esp": "", "gm": 0, "gv": 1,
                                   "motivo": "abandonado com 0-1 aos 85' (\"result presumably to stand\"); a tabela da página "
                                             "conta o 0-1 (\"under assumption result of abandoned match May 18 stood\")"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_FINAL = ("o título saiu da final entre o campeão de Fort-de-France (Championnat de la Ville) e o do resto da ilha "
          "(Championnat de la Commune): a edição tem só a final (\"Martinique Final\"); os resultados soltos dos dois "
          "campeonatos regionais ficam de fora")
_DH = ("Division d'Honneur em liga única; a página tem só os resultados conhecidos (\"Known results\") e a tabela final, só "
       "com os jogos e os pontos (3-2-1): a classificação é a tabela; a repescagem com os campeões da 1ère Division fica de "
       "fora")
_SO_TAB = "só a tabela final, só com os jogos e os pontos (3-2-1); a 2ª divisão (Première Division) e a repescagem ficam de fora"
_GRUPOS = ("três grupos (Nord, Sud e Centre) e o \"Championship play-off\" entre os campeões dos grupos; a página tem só os "
           "resultados conhecidos dos grupos e os jogos do playoff: a classificação são os do playoff, pelos pontos dele, e "
           "depois a tabela que houver de algum grupo; os clubes que só aparecem nos resultados conhecidos ficam fora da "
           "classificação")
_FINAL_GRUPOS = ("dois grupos de 10 e a final de ida e volta entre os campeões dos grupos; a página tem só as tabelas dos "
                 "grupos (só com os pontos) e a final: a classificação são os finalistas e depois os dois grupos juntos, "
                 "pelos pontos")
EXPLICACOES: dict[str, list[str]] = {
    "1919": ["só os clubes de Fort-de-France (\"3 clubs\"); a página tem só \"Final: Intrépide beat Club Colonial\", sem o "
             "placar: o Club Colonial é o vice"],
    **{t: [_FINAL] for t in ("1923", "1924", "1925", "1926", "1928", "1929", "1930", "1931", "1933", "1944", "1945")},
    "1927": ["o campeonato de Fort-de-France foi anulado (Club Colonial x Golden Star abandonado depois que o Club Colonial foi "
             "todo expulso; o Good Luck não jogou com o Intrépide) e o Club Colonial e o Golden Star, empatados, foram os dois "
             "à final, que virou um triangular com a Gauloise (\"Final Triangular\"): a classificação é a do triangular"],
    "1932": [_FINAL, "o Stade Spiritain foi o primeiro campeão de fora de Fort-de-France"],
    "1934": ["campeonato anulado com o Intrépide na frente do campeonato de Fort-de-France: sem campeão, sem jogos e sem "
             "classificação"],
    "1935": ["campeonato da ilha inteira, com 1ª e 2ª divisão: a 1ª teve 4 clubes; a página tem a tabela do meio do "
             "campeonato (6 jogos, só os pontos), 3 jogos depois dela e o topo da tabela final (Club Colonial e Golden Star): a "
             "classificação é a tabela do meio do campeonato, que já tem os dois primeiros da tabela final em 1º e 2º"],
    "1939": [_FINAL, "a final teve dois jogos (0-0 e Golden Star 2-0 no desempate, \"replay after 0-0 draw\")"],
    "1940": [_FINAL, "a página diz que outras fontes dão o Club Franciscain como campeão da Commune (é o finalista)"],
    "1941": ["liga única de 7 clubes em turno único; a página tem 7 dos 21 jogos e a tabela final completa (\"3 points for win, "
             "2 for draw, 1 for defeat\"; \"NB: total goal difference +6\"): a classificação é a tabela"],
    "1942": ["dois grupos da 1ª divisão (West e East) e a final entre os campeões (1-1 e Club Colonial 2-0 no desempate); a "
             "página tem 6 jogos do grupo West, as tabelas dos dois grupos (a do West sem os gols; a do East com os gols só dos "
             "dois primeiros) e a final: a classificação são os finalistas e depois os dois grupos juntos, pelos pontos"],
    "1943": ["grupos A (6 clubes) e B (3; o grupo C foi cancelado, \"cancelled due to transportation problems\"); a página tem "
             "parte dos jogos e só a linha do 1º de cada grupo; a final foi W.O. para o Club Colonial (\"Gauloise unable to "
             "raise a team\"): a classificação são os dois finalistas, e os outros clubes dos jogos conhecidos ficam fora"],
    **{t: [_GRUPOS] for t in ("1946", "1948", "1949", "1949/50")},
    "1947": [_GRUPOS, "o vice não é conhecido: o play-off do título (\"Championship play-off: Aigle Sportif champions; Other "
             "participants: Assaut, Club Franciscain\") não tem os jogos; o Assaut e o Club Franciscain (campeões dos grupos Nord "
             "e Sud) ficam logo abaixo do campeão, sem ordem e sem ser vice, e depois o Groupe Centre (\"Final Ranking\"), com "
             "o Good Luck, que não jogou o play-off (revisão de 24/12, MTQ1-003; D-02 e D-31)"],
    "1950/51": [_GRUPOS, "a tabela do Groupe Centre tem os números só do 1º, os gols dos três primeiros e os pontos de todos, "
                "com um erro que a própria página aponta (\"point totals apparently contain error\")"],
    **{t: [_DH] for t in ("1951/52", "1952/53", "1955/56", "1956/57", "1958/59", "1959/60", "1960/61")},
    "1953/54": [_DH, "a tabela final tem só a ordem, com o 3º ao 5º empatados (\".Club Colonial, Gauloise, Stade Spiritain\"), "
                "na ordem da página"],
    "1954/55": [_DH, "o SC Lamentin está num resultado conhecido (Gauloise 5-1 SC Lamentin), mas não na tabela final: fica fora "
                "da classificação"],
    "1957/58": [_DH, "a tabela final tem só o 1º, o 5º, o 9º e o 10º (\"Final placings\"): a classificação são esses quatro, "
                "com a posição da página"],
    **{t: [_SO_TAB] for t in ("1961/62", "1962/63", "1963/64", "1964/65", "1965/66", "1966/67", "1967/68", "1968/69",
                              "1971/72", "1972/73", "1973/74", "1974/75", "1975/76")},
    "1969/70": ["o CS Vauclinois, o Stade Spiritain, o Eclair e o Olympique foram desclassificados no meio do campeonato; a "
                "tabela final tem só os 6 que ficaram, só com os pontos: a classificação é ela; a tabela depois de 15 rodadas "
                "(\"Table after 15 rounds\", com os 10) não entra"],
    "1970/71": ["4 grupos de 11 clubes e o playoff dos campeões dos grupos; a página tem só os 4 ou 5 primeiros de cada grupo "
                "(só os pontos; os outros clubes só pelo nome, \"other entrants\") e os 6 jogos do playoff, com a tabela: "
                "a classificação é a tabela do playoff e depois os outros dos grupos, pelos pontos; a tabela do playoff conta 2 "
                "pontos por vitória e 1 por empate"],
    **{t: [_FINAL_GRUPOS] for t in ("1976/77", "1977/78", "1979/80")},
    "1978/79": [_FINAL_GRUPOS, "os dois jogos da final terminaram 1-1, e o jogo extra (\"Playoff\") também, decidido nos "
                "pênaltis (Renaissance 4-3)"],
    "1982": ["a lista dá o RC Rivière-Pilote em \"1982\", sem saber se é 1981/82 ou 1982/83 (\"[1981/82 or 1982/83?]\"); a "
             "página tem só os participantes"],
    "1983": ["campeão desconhecido (\"not known\"): é a outra das duas temporadas de 1981/82 e 1982/83 (a de \"1982\" é do RC "
             "Rivière-Pilote); sem jogos e sem classificação; a Wikipédia fr e o ogol dão o RC Rivière-Pilote, que fica na "
             "observação (D-217 A)"],
    "1986/87": ["campeão desconhecido (\"not known\"): sem jogos e sem classificação; a Wikipédia fr e o ogol dão o Excelsior, "
                "que fica na observação (D-217 A)"],
    "1987/88": ["só a tabela depois de 25 das 26 rodadas, só com os jogos e os pontos, com posições empatadas sem número; a "
                "página: \"NB: Excelsior won championship\""],
    "1988/89": ["só a tabela final, só com os jogos e os pontos"],
    "1991/92": ["a página tem só a 26ª rodada e a tabela final completa (\"3 points for win, 2 for draw, 1 for loss\")",
                "a linha do RC Arlésien (\"7.RC Arlesian 26 10 4 10 25-34 50\") soma 24 jogos em 26: é a linha da página que "
                "não fecha, e não um bônus de pontos; fica sem ajuste, com a nota (MTQ1-010)"],
    "1992/93": ["só a tabela final completa (3-2-1); a linha do Espoir (\"6.Espoirs 25 11 4 11\") soma 26 jogos em 25, que fica "
                "na nota (MTQ1-010)"],
    "1996/97": ["o título da lista (Club Franciscain) é o da liga das Antilhas (\"combined first level of Guadeloupe and "
                "Martinique\"), com 6 clubes de Martinica e 6 de Guadalupe (Arsenal, Etoile, Racing, Red Star, Siroco e CS "
                "Bouillante); a liga local de Martinica foi a 2ª divisão (\"Antilles Second Division Group 2\") e fica de "
                "fora, como a 2ª divisão de Guadalupe",
                "a página não tem as rodadas 1, 7 e 13, tem só 2 jogos da 3ª e não tem o placar de 10 jogos adiados; a "
                "tabela final só tem os pontos: a "
                "classificação é ela; a pontuação 4-2-1 é presumida (a de Guadalupe e a da Martinica de 1999/00 a 2001/02)"],
    "1999/00": ["a página não tem os placares das rodadas 13 e 14 (\"[home win?]\", \"[draw?]\") nem os de 2 jogos adiados; a "
                "tabela da página fecha com os jogos conhecidos e vem na ordem dos totais da France Football (entre colchetes, "
                "\"[87]\"): a classificação é a ordem da tabela"],
    "2000/01": ["a página não tem a 22ª rodada (\"missing\") nem os placares de parte dos jogos (adiados, \"ppd\", ou sem "
                "resultado): são 158 dos 182 jogos; a tabela final é a do campeonato inteiro (26 jogos): a classificação é ela"],
    "2001/02": ["Rapid Club Lorrain x US Robert (2-0) foi anulado e jogado de novo (1-1); Stade Spiritain x US Ducos e Emulation x "
                "US Robert foram dados sem gols (\"awarded 0-0 win\"), como a tabela conta"],
    "2002/03": ["New Club x Club Franciscain (1-2) foi anulado por jogadores irregulares e jogado de novo (0-1, 14 de maio)"],
    "2003/04": ["Golden Star x Club Franciscain (1-3) e Santana x Club Colonial (0-0) foram anulados e jogados de novo; três jogos "
                "foram dados fora de campo (\"awarded\"), com o placar oficial na tabela",
                "a página dá o mesmo dia (25 de abril) ao jogo de novo de Golden Star x Club Franciscain e a US Robert x Club "
                "Franciscain: fica como a página"],
    "2005/06": ["Aiglon x RC Rivière-Pilote (2-2) foi anulado (jogador irregular do Aiglon) e jogado de novo (0-1, 2 de maio)"],
    "2019/20": ["campeonato abandonado (pandemia de covid-19) depois de 15 rodadas, com o título dado à Samaritaine, como a lista: "
                "só a tabela da parada (\"Table at abandonment\")"],
    "2020/21": ["dois grupos de 8 e a fase final (\"Compétition 6 MAJO\") com os três primeiros de cada grupo, em turno único "
                "contra os do outro grupo; a página tem só as tabelas dos grupos e os 9 jogos da fase final: a classificação é a "
                "tabela da fase final e depois os dois grupos juntos, pelos pontos"],
    "2021/22": ["dois grupos de 10 e o mata-mata do título (\"Championship Playoff\", com os três primeiros de cada grupo); a "
                "página tem só as tabelas dos grupos e os 5 jogos do mata-mata: a classificação vai pela fase alcançada e, "
                "dentro dela, pelos pontos dos grupos; a repescagem com a 2ª divisão fica de fora"],
    "2022/23": ["dois grupos de 8 e depois a Poule Haute (os três primeiros de cada grupo, que levam os pontos da 1ª fase) e a "
                "Poule Basse (os outros 10, que levam os resultados entre eles da 1ª fase): a classificação é a ordem das "
                "tabelas da Poule Haute e da Poule Basse, com os números de todos os jogos"],
    "2005/06": ["a tabela da página tem os gols de 7 clubes diferentes da soma dos jogos, e ela mesma dá a soma entre "
                "colchetes (\"goal records between square brackets based on reported results\": RC Rivière-Pilote [61-21?], "
                "Aiglon [45-33?], RC Saint-Joseph [29-30?], Golden Star [27-29?], Eclair [21-41?], Silver Star [17-49?] e CS "
                "Vauclinois [18-67?]): os jogos fecham com os números entre colchetes"],
    "2006/07": ["o Réveil Sportif tem 33-21 na tabela e 35-23 nos jogos; a página dá outros gols entre parênteses para 8 "
                "clubes (\"differently reported goal records\"), mas não para ele, e Assaut 2-2 Réveil Sportif é \"[inferred; "
                "reported 2-1]\": a diferença é da página"],
    "2009/10": ["Club Franciscain x Club Colonial (12/03/2010) foi abandonado com 2-4 e dado ao Club Colonial sem gols "
                "(\"awarded 0-0 win\"), como a tabela conta; a tabela não tira os 2 pontos do Club Franciscain pelo jogador "
                "irregular contra o mesmo Club Colonial (30/10/2009): fica a ordem da tabela"],
    "2023/24": ["Aiglon x RC Saint-Joseph (18/05/2024) foi abandonado com 0-1 aos 85'; a tabela da página conta o 0-1 "
                "(\"under assumption result of abandoned match May 18 stood\")"],
}
# rebaixados que a linha de corte do comum (CORTE_REBAIXA) não pega (revisão de 24/12, MTQ1-001): a tabela da página vem
# cortada por uma linha só com o ponto ou com empatados sem posição (" .Club Colonial, Gauloise, Stade Spiritain", " .") e o
# comum só lê a linha de corte dentro de um bloco de linhas "N.Nome"; e o que fica entre as duas linhas de corte e perde a
# repescagem ("Promotion play-off") com o campeão da 1ère Division. Todos estão fora da edição seguinte da página
_NAO_JOGA = "não joga a {}"
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    # 1952/53: " 6.Intrépide" entre as duas linhas de corte; "Promotion play-off: Renouveau 1-0 Intrépide / Renouveau
    # promoted"; a 1953/54 tem o Renouveau, o Club Franciscain e o Excelsior, sem o Intrépide
    "1952/53": [("Intrépide", "perdeu a repescagem com o Renouveau (\"Promotion play-off: Renouveau 1-0 Intrépide\"), entre as "
                              "duas linhas de corte da tabela da RSSSF; " + _NAO_JOGA.format("1953/54"))],
    # 1953/54: " 6.Renouveau" entre as linhas e " 7.Club Franciscain", " 8.Excelsior" abaixo da 2ª (a tabela começa com
    # " .Club Colonial, Gauloise, Stade Spiritain", empatados sem posição); "Promotion play-off: US Robert 4-1 Renouveau / US
    # Robert promoted"; a 1954/55 tem US Robert, Aigle Sportif e Aiglon no lugar dos três
    "1953/54": [("Renouveau", "perdeu a repescagem com o US Robert (\"Promotion play-off: US Robert 4-1 Renouveau\"), entre as "
                              "duas linhas de corte da tabela da RSSSF; " + _NAO_JOGA.format("1954/55")),
                ("Club Franciscain", "abaixo da linha de corte da tabela da RSSSF; " + _NAO_JOGA.format("1954/55")),
                ("Excelsior", "abaixo da linha de corte da tabela da RSSSF; " + _NAO_JOGA.format("1954/55"))],
    # 1957/58: "Final placings" só com o 1º, o 5º e, abaixo da linha de corte, " 9.Gauloise" e "10.Excelsior"; a 1958/59 não
    # tem os dois (o Excelsior é o campeão Nord da 1ère Division de 1958/59: "Nord Champions: Excelsior (promoted) (2nd -
    # Gauloise)")
    "1957/58": [("Gauloise", "abaixo da linha de corte da tabela da RSSSF; " + _NAO_JOGA.format("1958/59")),
                ("Excelsior", "abaixo da linha de corte da tabela da RSSSF; " + _NAO_JOGA.format("1958/59"))],
}
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
# mando trocado pelo ogol (revisão de 24/12, MTQ1-005): (temporada, "página:linha") -> id do jogo no ogol. Nos três primeiros a
# página dá o mesmo mando nos dois turnos e o ogol desfaz a repetição; nos dois pares o ogol dá o mando invertido nos dois
# turnos. O placar é o mesmo nas duas fontes (só muda o lado)
MANDO_OGOL: dict[tuple[str, str], int] = {
    ("2011/12", "frant2012:725"): 2025066,   # Golden Lion x RC Rivière-Pilote (23/10/2011; a página repete o mando na r20)
    ("2012/13", "frant2013:803"): 2513278,   # Aiglon du Lamentin x Golden Star (05/01/2013; a página repete o mando na r21)
    ("2013/14", "frant2014:763"): 3287608,   # US Robert x RC Rivière-Pilote (04/12/2013; a página repete o mando na r17)
    ("2012/13", "frant2013:744"): 2513148,   # Good Luck x RC Rivière-Pilote (r3)
    ("2012/13", "frant2013:881"): 2513237,   # RC Rivière-Pilote x Good Luck (r16)
    ("2013/14", "frant2014:738"): 3287557,   # Golden Lion x US Marinoise (r2)
    ("2013/14", "frant2014:910"): 3287649,   # US Marinoise x Golden Lion (r15)
}
# placar diferente no ogol (revisão de 24/12, MTQ1-006): fica o da RSSSF, com que a tabela da página fecha (a Wikipédia fr copia
# a RSSSF: não há 3ª fonte), e a observação diz o do ogol. (temporada, "página:linha") -> (placar do ogol na ordem do jogo, id)
PLACAR_OGOL: dict[tuple[str, str], tuple[str, int]] = {
    ("2011/12", "frant2012:669"): ("4-2", 2025023),   # Club Colonial x Essor-Préchotain
    ("2011/12", "frant2012:685"): ("1-0", 2025035),   # Essor-Préchotain x Etoile de Basse-Pointe
    ("2011/12", "frant2012:882"): ("1-0", 2025169),   # Golden Star x Essor-Préchotain
    ("2011/12", "frant2012:898"): ("3-0", 2025185),   # US Diamantinoise x Essor-Préchotain
    ("2012/13", "frant2013:839"): ("3-1", 2513209),   # Aiglon du Lamentin x Good Luck
    ("2013/14", "frant2014:818"): ("4-0", 3287603),   # US Marinoise x Essor-Préchotain
    ("2014/15", "frant2015:950"): ("4-1", 4447750),   # Aiglon du Lamentin x Samaritaine
    ("2023/24", "frant2024:928"): ("6-1", 10302917),  # US Riveraine x Club Péléen
}
