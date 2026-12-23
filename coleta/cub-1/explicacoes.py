"""Correções e explicações da coleta da 1ª divisão de Cuba, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca na linha da tabela: temporada -> [(nome, fonte)].
- NOTAS_CLASSIFICACAO: nota de uma linha da classificação: temporada -> [(nome, nota)].
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2008/09 e 2009/10: a 2ª linha da nota ("... qualify for / quarterfinals") parecia o título das quartas, e a fase de
    # grupos inteira ia para as quartas de final
    ("cuba09", 49): ("quarterfinals", "quarterfinals (end of note)", "2ª linha de nota lida como título de fase"),
    ("cuba2010", 57): ("quarterfinals", "quarterfinals (end of note)", "2ª linha de nota lida como título de fase"),
    ("cuba2010", 649): ("quarterfinals", "quarterfinals (end of note)", "2ª linha de nota lida como título de fase"),
    ("cuba2010", 672): ("quarterfinals", "quarterfinals (end of note)", "2ª linha de nota lida como título de fase"),
    # 2002/03: uma nota com "48-38" e "86-15" (os gols do Ciudad La Habana) era lida como jogo
    ("cuba03", 500): ("record of 48-38 (adding", "record of 48 to 38 (adding", "nota lida como jogo"),
    ("cuba03", 501): ("obtains 86-15", "obtains 86 to 15", "nota lida como jogo"),
    # jogos sem data que herdavam a de cima: 2001/02, a disputa do 3º lugar (a data era a das semifinais); 2003, "Other
    # known results rounds 4-5" (a data era a da rodada anterior)
    ("cuba02", 415): ("Third Place Match", "Third Place Match [date unknown]", "jogos sem data"),
    ("cuba03a", 56): ("Other known results rounds 4-5", "Other known results rounds 4-5 [date unknown]", "jogos sem data"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # CUB1-007: jogo decidido fora de campo em que a nota diz o vencedor (pela sigla ou "w/o"): W.O. para esse lado, sem placar
    ("1980", "cuba80:175"): {"esp": "wo_m", "motivo": "desempate do 8º lugar: \"Guantánamo w/o Santiago\" (W.O. do Guantánamo)"},
    ("2001/02", "cuba02:74"): {"esp": "wo_m", "motivo": "\"awarded to HOL (GTM?)\": pontos para o Holguín (a página põe a "
                                                       "dúvida \"GTM?\" ao lado)"},
    ("2001/02", "cuba02:83"): {"esp": "wo_m", "motivo": "\"awarded to SSP, GRM showed late\": pontos para o Sancti Spíritus"},
    ("2001/02", "cuba02:134"): {"esp": "wo_v", "motivo": "\"awarded to CFG, LHA dns\": pontos para o Cienfuegos"},
    ("2001/02", "cuba02:149"): {"esp": "wo_v", "motivo": "\"awarded to CFG; IJV did not organise transportation\": pontos para o "
                                                        "Cienfuegos"},
    ("2001/02", "cuba02:257"): {"esp": "wo_m", "motivo": "\"awarded to IND, VCL dns\": pontos para o Industriales"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("1912", "cuba12:39"): "tabela de depois da 2ª rodada (a 3ª rodada vem depois; CUB1-018)",
    ("2003", "cuba03a:157"): "tabela do grupo A da 1ª fase (a página só tem parte dos resultados da 1ª fase)",
    ("2003", "cuba03a:163"): "tabela do grupo B da 1ª fase (a página só tem parte dos resultados da 1ª fase)",
    ("2003", "cuba03a:169"): "tabela do grupo C da 1ª fase (a página só tem parte dos resultados da 1ª fase)",
    ("2003", "cuba03a:175"): "tabela do grupo D da 1ª fase (a página só tem parte dos resultados da 1ª fase)",
    ("2003", "cuba03a:177"): "tabela do grupo D da 1ª fase (a página só tem parte dos resultados da 1ª fase)",
    # 1999/00 a 2002/03 e 2004/05: as páginas não têm todos os jogos (e os empates decididos nos pênaltis às vezes não dizem
    # quem ganhou): as tabelas que não fecham com os jogos ficam fora da conferência
    ("1999/00", "cuba00:36"): "grupo C: faltam jogos na página", ("1999/00", "cuba00:43"): "grupo D: faltam jogos na página",
    ("1999/00", "cuba00:410"): "tabela repetida do grupo D: faltam jogos na página",
    ("1999/00", "cuba00:251"): "tabela repetida do grupo C: faltam jogos na página",
    ("1999/00", "cuba00:258"): "tabela repetida do grupo D: faltam jogos na página",
    ("2000/01", "cuba01:249"): "tabela repetida da 2ª fase: faltam jogos na página",
    ("2000/01", "cuba01:44"): "grupo A da 1ª fase: a página só tem alguns resultados",
    ("2000/01", "cuba01:51"): "grupo B da 1ª fase: a página só tem alguns resultados",
    ("2000/01", "cuba01:58"): "grupo C da 1ª fase: a página só tem alguns resultados",
    ("2000/01", "cuba01:65"): "grupo D da 1ª fase: a página só tem alguns resultados",
    ("2000/01", "cuba01:81"): "2ª fase: faltam jogos na página",
    ("2001/02", "cuba02:18"): "grupo A da 1ª fase: faltam jogos na página", ("2001/02", "cuba02:25"): "grupo B: faltam jogos",
    ("2001/02", "cuba02:32"): "grupo C: faltam jogos", ("2001/02", "cuba02:39"): "grupo D: faltam jogos",
    ("2001/02", "cuba02:225"): "2ª fase: faltam jogos na página",
    ("2002/03", "cuba03:241"): "2ª fase: faltam jogos na página", ("2002/03", "cuba03:258"): "tabela repetida da 2ª fase",
    ("2001/02", "cuba02:193"): "tabela repetida do grupo A", ("2001/02", "cuba02:200"): "tabela repetida do grupo B",
    ("2001/02", "cuba02:207"): "tabela repetida do grupo C", ("2001/02", "cuba02:214"): "tabela repetida do grupo D",
    ("2001/02", "cuba02:390"): "tabela repetida da 2ª fase",
    ("2002/03", "cuba03:442"): "tabela repetida da 2ª fase", ("2002/03", "cuba03:459"): "tabela repetida da 2ª fase",
}
_BT = ("vitória sem placar (\"bt\", \"beat\"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)")
EXPLICACOES: dict[str, list[str]] = {
    "1917": ["a página só tem dois jogos da 1ª rodada e a tabela final; campeão Real Iberia (Iberia FBC na lista)"],
    "1927": ["Juventud Asturiana e Fortuna empataram em 1º; os quatro jogos de desempate (o 3º anulado depois de protesto)"],
    "1930": ["o Campeonato Nacional 1930 da página: Deportivo Español (campeão de Oriente) bt Juventud Asturiana (campeão de "
             f"La Habana); {_BT}"],
    "1932": ["o desempate do Campeonato de La Habana: Centro Gallego 3-1 Iberia"],
    "1956": ["o título de 1956 da lista (Casino Español) é o Torneo Nacional de la Confederación de Balompié de dezembro de "
             "1955 (semifinais e final); o Campeonato Cubano Profesional de 1956, na mesma página, fica de fora"],
    "1966": ["as datas vêm no começo do jogo na página (\"20-Nov-66 Matanzas 6-3 Vegueros\")"],
    "1967": ["as datas vêm no começo do jogo na página (\"8-Oct-67 Habana 0-0 Oriente\")"],
    "1980": ["a tabela final põe Guantánamo e Santiago de Cuba em \"=8.\" (12 pontos); o desempate do 8º lugar foi "
             "\"Guantánamo w/o Santiago\": 8º Guantánamo, 9º Santiago de Cuba (CUB1-001)",
             "os 6 de baixo (9º a 14º) foram para a Segunda División de 1981, quando a liga passou de 14 para 8: rebaixados "
             "(D-113, CUB1-002)"],
    "1982": ["só a tabela final da página (a lista dá também o vice e o 3º), na ordem da página",
             "o Matanzas (7º) perdeu o \"Promotion/Relegation Playoff\" para o Santiago de Cuba: rebaixado (CUB1-002)"],
    "1997": ["a página tem só parte dos jogos do hexagonal final, a tabela com os pontos e a final: a classificação é a "
             "tabela (só os pontos), com o campeão e o vice da lista; 3 pontos por vitória (o Villa Clara tem 26 pontos; "
             "CUB1-008)"],
    "1998": ["a página tem as tabelas da 1ª fase (só os pontos, sem os jogos), o hexagonal final (\"Hexagonal\", pontos "
             "corridos, 15 rodadas; parte dos resultados) e a final: a classificação é a tabela do hexagonal, com o campeão e o "
             "vice da lista; 3 pontos por vitória (Villa Clara 11-3-1 = 36; CUB1-008)"],
    "1999/00": ["empates decididos nos pênaltis com ponto extra (3-2-1-0); a página não tem todos os jogos: as tabelas dos "
                "grupos C e D ficam fora da conferência",
                "classificação: soma das tabelas publicadas (grupos da 1ª fase e Octogonal) mais os jogos das semifinais, do 3º "
                "lugar e da final; o ajuste é o que os pênaltis deram (CUB1-005)"],
    "2000/01": ["da 1ª fase a página só tem alguns resultados: as tabelas dos grupos ficam fora da conferência; empates nos "
                "pênaltis (3-2-1-0)",
                "classificação: soma das tabelas publicadas (grupos da 1ª fase e 2ª fase) mais os jogos das semifinais, do 3º "
                "lugar e da final; o ajuste é o que os pênaltis deram (CUB1-005)"],
    "2001/02": ["empates nos pênaltis (3-2-1-0); faltam jogos na página: as tabelas ficam fora da conferência",
                "classificação: soma das tabelas publicadas (grupos da 1ª fase e 2ª fase) mais os jogos das semifinais, do 3º "
                "lugar e da final; o ajuste é o que os pênaltis deram (CUB1-005)"],
    "2002/03": ["empates nos pênaltis (3-2-1-0); faltam jogos da 2ª fase: a tabela fica fora da conferência",
                "uma nota com \"48-38\" e \"86-15\" (os gols do Ciudad La Habana) era lida como jogo: consertada",
                "3º Cienfuegos e 4º Pinar del Río, pela lista e pela página (\"Cienfuegos finished third, presumably after "
                "defeating Pinar del Río\"; CUB1-004)"],
    "2003": ["da 1ª fase a página só tem parte dos resultados e as tabelas dos grupos quase só com os pontos: ficam fora da "
             "conferência; a tabela da 2ª fase fecha com os jogos (a nota de duas linhas do Matanzas x Cienfuegos, \"awarded "
             "0-3\", estava indo para o Ciego de Ávila 3-0 Santiago de Cuba de baixo; CUB1-006)",
             "classificação: a tabela da 2ª fase mais os jogos das semifinais e da final; os 6 eliminados na 1ª fase, pela "
             "tabela do grupo (a maioria só com os pontos) (CUB1-005)"],
    "2004/05": ["a nota de duas linhas do Ciego de Ávila x Las Tunas (\"awarded 0-3 due to incidents; abandoned at 0-2 in "
                "80'\") estava indo para o Sancti Spíritus 1-1 Santiago de Cuba de baixo, que ficava anulado: consertado, as "
                "tabelas fecham (CUB1-006)"],
    "2009/10": ["a 2ª linha de três notas (\"quarterfinals\") parecia o título das quartas: consertada",
                "rebaixados os 8 de baixo da tabela geral (\"Ascenso\") e o Santiago de Cuba, que perdeu a repescagem de "
                "dezembro de 2010; o Cienfuegos, rebaixado, voltou por ela (CUB1-002)"],
    "2025": ["Apertura (4 grupos), Play-In (repescagem dos 2ºs colocados para o Clausura), Clausura (6 clubes), disputa do 3º "
             "lugar e final: o Clausura fica acima do Apertura na classificação (CUB1-003)"],
    "2008/09": ["a 2ª linha de uma nota (\"quarterfinals\") parecia o título das quartas: consertada"],
}
# CUB1-002: a página diz quem caiu numa frase ou no resultado de um desempate, não na linha da tabela
_R80 = ("a liga passou de 14 para 8 clubes; cuba80: \"top eight teams to comprise the Primera División 1981; bottom six teams "
        "the Segunda División\" (D-113)")
_R10 = "cuba2010: \"for 2010/11, the bottom-8 clubs were relegated to the Liga de Ascenso\" (\"Ascenso\" na tabela geral)"
REBAIXADOS_OUTRAS_FONTES: dict[str, list[tuple[str, str]]] = {
    "1980": [(c, _R80) for c in ("Santiago de Cuba", "Holguín", "Sancti Spíritus", "Matanzas", "Ciego de Avila", "Granma")],
    "1982": [("Matanzas", "perdeu o \"Promotion/Relegation Playoff\" (cuba82: \"Santiago de Cuba beat Matanzas\"); o Santiago "
                          "de Cuba e o Las Tunas sobem")],
    "2009/10": [(c, _R10) for c in ("Granma", "Cienfuegos", "Sancti Spíritus", "Pinar del Río", "Holguín", "Isla de la Juventud",
                                    "Industriales", "Matanzas")] +
               [("Santiago de Cuba", "perdeu a repescagem contra o Cienfuegos (\"Repechage\" de dezembro de 2010, cuba2011: "
                                     "\"Santiago de Cuba and Sancti Spíritus to Torneo de Ascenso 2011\"; cuba2010: os dois "
                                     "piores eliminados nas quartas \"are to play promotion/relegation playoffs\")")],
}
NOTAS_CLASSIFICACAO: dict[str, list[tuple[str, str]]] = {
    "2009/10": [("Cienfuegos", "voltou à 1ª divisão pela repescagem de dezembro de 2010 (2º do Torneo de Ascenso 2010, eliminou o "
                               "Santiago de Cuba; cuba2011)")],
}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
