"""Correções e explicações da coleta da 1ª divisão de Guadalupe, edição a edição (entram no relatório).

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
    # 1987/88 e 1988/89: a tabela só com jogos e pontos vem sem título (só a nota da pontuação): o título deixa a tabela só
    # com pontos ser lida
    ("guad88", 12): ("[4-2-1 point system]", "Final Table: [4-2-1 point system]", "a tabela final sem título"),
    ("guad89", 12): ("[4-2-1 point system]", "Final Table: [4-2-1 point system]", "a tabela final sem título"),
    # jogo "jogado depois" sem data ("[played later]", 1999/00; "[inferred; played later?]", 2006/07): herdava a data da rodada
    ("guad00", 171): ("[played later]", "[date unknown; played later]", "jogo jogado depois, sem data na página"),
    ("guad07", 95): ("[inferred; played later?]", "[date unknown; inferred; played later?]",
                     "jogo jogado depois (\"played later?\"), sem data na página"),
    # 2021/22: o mata-mata do rebaixamento ("Relegation Playoff") tem os títulos "Semifinals" e "Final", que eram lidos como
    # o mata-mata do título
    ("frant2022", 168): ("Semifinals", "Relegation Playoff Semifinals", "as semifinais do playoff do rebaixamento"),
    ("frant2022", 180): ("Final [Jun 28]", "Relegation Playoff Final [Jun 28]", "a final do playoff do rebaixamento"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 1953/54: "Red Star abd Arsenal [abandoned at 0-1 due to pitch invasion; result apparently stood]" (a nota quebra na linha
    # de baixo): o placar valeu, como a tabela do Arsenal conta
    ("1953/54", "guad54:43"): {"esp": "", "gm": 0, "gv": 1, "motivo": "abandonado com 0-1 (invasão de campo), e o placar valeu "
                                                                     "(\"result apparently stood\"; a página conta assim a "
                                                                     "campanha do Arsenal)"},
    # 2002/03: a rodada 18 traz "Phare 2-1 Arsenal" duas vezes (a 1ª e a última linha da rodada, com os 14 clubes já nas
    # outras sete): a segunda é repetição
    ("2002/03", "guad03:223"): {"descartar": True, "motivo": "linha repetida da rodada 18 (\"Phare 2-1 Arsenal\" duas "
                                                           "vezes; a rodada tem os 14 clubes sem ela)"},
    # 2005/06: "Phare 0-3 CSM [inferred; awarded?; reported 1-0]": o 0-3 é o placar deduzido da tabela (vitória dada ao CSM?);
    # o leitor pegava o "1-0" do jornal como o placar oficial
    ("2005/06", "guad06:244"): {"esp": "", "gm_of": 0, "gv_of": 3, "motivo": "o 0-3 da página é o placar deduzido da tabela "
                                                                            "(\"inferred; awarded?\"); o jornal deu 1-0 para o "
                                                                            "Phare (\"reported 1-0\"): fica o 0-3, que a "
                                                                            "tabela conta"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_ETOILE = ("só o campeão e as posições que a página do Etoile de Morne-à-l'Eau (guadetoile, \"1966-81 (various data)\") "
           "dá, com os pontos quando ela diz (\"Champions: Juventus 53 pts\"; \"(4 points behind)\" dá os do outro clube); a "
           "pontuação do ano não é conhecida")
_D_O_M = ("a nota [*1] da lista diz que, pela Coupe D.O.M., o campeão teria sido outro ({0}), mas que não se sabe se o torneio "
          "teve sempre os campeões: fica o campeão da lista")
EXPLICACOES: dict[str, list[str]] = {
    "1937": ["os campeonatos de 1937 a 1943 são de antes e de logo depois da fusão das ligas de Grande-Terre (1931) e de "
             "Basse-Terre (1933) na Fédération Sportive de Guadeloupe (1939); a RSSSF tem só o campeão; 1938 não foi "
             "disputado (\"not played\") e fica fora"],
    "1939": ["uma final: Racing Club bt AS Redoutable (a lista, sem o placar)"],
    "1941": ["a nota [*4] da lista: vice o AS Redoutable; 9 participantes, entre eles o CS Moulien; organizado pelo Comité "
             "d'Education Physique e o primeiro campeonato da ilha inteira"],
    "1944/45": ["12 clubes em dois grupos de 6; a página tem só a final entre os vencedores dos grupos (CS Moulien 6-3 Racing "
                "Club): a classificação são os dois finalistas"],
    "1945/46": ["campeão desconhecido (lista: \"unknown\"); a lista diz que o CS Moulien foi o 4º, que fica na classificação "
                "com essa posição"],
    "1946/47": ["a 1ª temporada em grupo único (antes, as ligas de Grande-Terre e de Basse-Terre) e a 1ª do Juventus na 1ª "
                "divisão; a página tem só o 1º (CS Moulien: 14 jogos, 11 vitórias, 3 empates, 25 pontos, o que dá 2 pontos "
                "por vitória) e o 5º (Juventus), que ficam na classificação com essas posições"],
    "1951/52": ["a página tem só os 9 participantes (Arsenal, C.S.C, CSM, Cygne Noir, Gauloise, Juventus, Racing, Redoubtable "
                "e Red-Star) e o campeão; os outros ficam fora da classificação, que não tem a ordem deles"],
    "1952/53": ["a tabela final da página tem só o 1º, o 2º, o 7º e o 8º, sem números; o Juventus (7º) perdeu a repescagem "
                "com o Arsenal (6-3, da Promotion d'Honneur, fora) e caiu, com o Jeunesse de Trois-Rivières (8º)"],
    "1953/54": ["a página tem só os 14 jogos do campeão, o Arsenal (e dois de outros clubes: CSM 2-1 Racing Club e CSC 2-1 "
                "CSM), e o topo da tabela; 3 pontos por vitória, 2 por empate e 1 por derrota (a linha do Arsenal: 14 jogos, "
                "9-2-3, 34 pontos)",
                "dois jogos do Arsenal foram abandonados por invasão de campo: Gauloise x Arsenal (2-1), jogado de novo "
                "(Gauloise 2-1), e Red Star x Arsenal (0-1), em que o placar valeu (a página supõe que não foi jogado de "
                "novo); o CS Moulien foi o 8º e último, depois de vários W.O., e não caiu (a 1ª divisão passou a 10 clubes)"],
    "1954/55": ["a página diz só o campeão e que o Juventus, que subiu em 1954, foi o 3º"],
    "1957/58": ["o 1º título do Juventus (\"first ever title\")"],
    "1958/59": ["campeão desconhecido (lista: \"unknown\"); a página de 1959/60 diz que o Juventus, campeão de 1957/58, foi o "
                "último em 1958/59 e caiu (sem a posição em número: a edição fica sem classificação)"],
    "1962/63": ["o Cygne Noir foi campeão invicto (lista: \"unbeaten\")"],
    "1965/66": ["a nota [*5] da lista: o US Baie-Mahaultienne (o US Baie-Mahault) foi o 4º"],
    "1966/67": [_ETOILE], "1967/68": [_ETOILE + "; a página dá o 3º (Etoile), sem o 2º"], "1968/69": [_ETOILE],
    "1969/70": [_ETOILE + "; o Juventus caiu como campeão (sem a posição: fica fora da classificação)"],
    "1970/71": [_ETOILE + "; o Juventus foi campeão da Promotion d'Honneur e subiu"], "1971/72": [_ETOILE],
    "1972/73": [_ETOILE], "1973/74": [_ETOILE], "1974/75": [_ETOILE], "1975/76": [_ETOILE],
    "1976/77": ["só o campeão: a página do Etoile (guadetoile) não tem 1976/77"], "1977/78": [_ETOILE], "1978/79": [_ETOILE],
    "1979/80": [_ETOILE + "; a página dá só um jogo, o da última rodada (Etoile 4-0 AS Gosier), que fica fora"],
    "1980/81": [_ETOILE + "; o Juventus caiu (sem a posição: fica fora da classificação)"],
    "1987/88": ["só a tabela final, com os jogos e os pontos (\"[4-2-1 point system]\"); os empatados vêm na página sem o "
                "número da posição e levam o de quem está empatado com eles; AZ 83, Indomptable e o Sporting (o mesmo nome "
                "do SC Baie-Mahault, sem fonte que os ligue) só aparecem aqui"],
    "1988/89": ["só a tabela final, com os jogos e os pontos (\"[4-2-1 point system]\"); os empatados vêm na página sem o "
                "número da posição e levam o de quem está empatado com eles"],
    "1989/90": [_D_O_M.format("o Etoile")],
    "1991/92": ["a página tem só o topo de uma tabela com uma rodada a jogar (o Solidarité Scolaire seis pontos à frente do "
                "Olympic Morne-à-l'Eau, \"only one game left\"): fica só o campeão", _D_O_M.format("o Etoile")],
    "1993/94": ["a nota [*3] da lista dá o vice, o Arsenal"],
    "1995/96": [_D_O_M.format("o Red Star")],
    "1996/97": ["a liga conjunta das Antilhas (\"combined first level of Guadeloupe and Martinique\"; tablesm/martinguad97): 6 "
                "clubes de Guadalupe e 6 da Martinica; o campeão foi o Club Franciscain (Martinica), e a lista dá como campeão "
                "de Guadalupe o Etoile, o clube de Guadalupe mais bem colocado (3º; nota [*2])",
                "a classificação são os 6 clubes de Guadalupe na ordem da tabela conjunta (a posição nela vai na observação); "
                "os 6 da Martinica (Club Franciscain, Aiglon du Lamentin, Rapid Club Lorrain, RC Rivière-Pilote, US Robert e CS Vauclinois) ficam só nos "
                "jogos, como adversários (país MTQ); o vice é o Red Star, 2º clube de Guadalupe (4º na tabela conjunta; D-218 b A)",
                "jogos: só os 83 com pelo menos um clube de Guadalupe (60 contra clubes da Martinica e 23 entre dois de Guadalupe); "
                "os 24 entre dois clubes da Martinica ficam só no campeonato da Martinica (mtq-1), que tem a liga inteira (D-218 a "
                "B)",
                "a página não tem as rodadas 1, 7 e 13, e seis jogos adiados ficam sem placar; a tabela só dá os pontos (o "
                "Club Franciscain com 72 em 22 jogos, o que só fecha com 4 por vitória); a 2ª divisão de Guadalupe (o grupo "
                "1 da 2ª divisão das Antilhas, campeão o Phare) fica de fora"],
    "1999/00": ["o Racing Club e o Juventus terminaram empatados com 69 pontos, o Racing com saldo melhor; o campeão é o "
                "Juventus (\"Champions: ASG Juventus\", e a lista), e a página não diz o desempate",
                "dois jogos da rodada 6 não têm placar (\"-\") e a tabela também não os conta (21 jogos para o Phare, o CS "
                "Moulien, o Solidarité Scolaire e o US Baie-Mahault); a nota da página: a France Football dá uma tabela com "
                "um empate a menos para cada clube"],
    "2000/01": ["a página não tem parte das rodadas (\"missing\") e vários jogos adiados (\"ppd\") ou sem placar (\"-\"): a "
                "classificação é a tabela final da página (22 jogos por clube), que não dá para conferir; a nota dela: "
                "\"1 more loss than win; odd number of draws\"", "\"US Rosienne\" é o USR (Union Sportive Rosienne) e \"US "
                "Gosier\" é o AS Gosier (presumido: o mesmo clube das outras temporadas)"],
    "2001/02": ["os pontos da tabela têm descontos: Arsenal \"presumably 1 point deducted\", Racing Club, Frégate (a página "
                "marca [-1], mas os números dão 2 a menos) e Juventus [-1], Phare \"6 points deducted?\"; o AS Dragon entrou "
                "no lugar do US Rosienne (\"replacing US Rosienne?\")"],
    "2002/03": ["a greve dos funcionários municipais cancelou parte da rodada 16 e de outras; a tabela final tem 24 jogos por "
                "clube (23 para o Red Star e o Evolucas) e só o saldo de gols (o saldo vai na observação); a classificação é "
                "essa tabela, sem conferência",
                "a nota da página: \"total goal difference +2; apparently various matches were awarded, in particular "
                "involving Evolucas, and the 3 points deduction for Jeunesse Evolution was revoked\""],
    "2003/04": ["a tabela dá ao Etoile um gol a mais (38 a 23; os jogos dão 37 a 23): os gols pró da tabela somam 460 e os "
                "contra 459, o erro é da tabela", "seis jogos dados fora de campo (o JS Capesterre e o Phare, com jogadores "
                "irregulares), vários deles deduzidos pela RSSSF da tabela (\"inferred\")"],
    "2005/06": ["Phare x CSM: o 0-3 da página é o placar deduzido da tabela (\"inferred; awarded?\"), e o jornal deu 1-0 para o "
                "Phare (\"reported 1-0\"): fica o 0-3, que a tabela conta"],
    "2006/07": ["a tabela dá ao CS Moulien dois gols pró a mais e ao Phare dois gols contra a mais (CSM 43-14 e Phare 18-35; "
                "os jogos dão 41-14 e 18-33), com as mesmas vitórias, empates e derrotas: a diferença está num jogo entre os "
                "dois (provavelmente o CSM 3-0 Phare de 7 de março; o outro, Phare 3-0 CSM, é deduzido pela RSSSF, "
                "\"inferred\"); a página não diz qual",
                "AJSS x Gauloise foi abandonado com 3-0 e o placar valeu (\"result apparently stood\")"],
    "2007/08": ["Gauloise 2-0 Red Star foi anulado e jogado de novo em 13 de abril (Gauloise 1-0)"],
    "2010/11": ["a página dá 18 de março a dois jogos do CS Moulien e do AS Dragon (CSM 0-1 AS Dragon, da rodada 18, e "
                "Juventus 0-1 CSM e AS Dragon 1-0 Gauloise, da 19): fica como na página"],
    "2011/12": ["Stade Lamentinois 0-1 Etoile foi anulado e jogado de novo em 14 de março (0-2, deduzido pela RSSSF, "
                "\"inferred\")"],
    "2019/20": ["campeonato abandonado (pandemia de covid-19), com o título dado ao AS Gosier (a lista): a classificação é a "
                "tabela da parada (\"Table at abandonment\"); a página não tem os jogos"],
    "2020/21": ["dois grupos de 9 e, depois, o playoff do título (os 4 primeiros de cada grupo) e o do rebaixamento (os outros "
                "10), abandonados; o título foi dado ao AS Gosier (a lista): a classificação é a tabela do playoff do título "
                "na parada e, depois, a do rebaixamento (a página numera de 1 a 18); a página não tem os jogos; o CERFA foi "
                "admitido (\"[N]\")"],
    "2021/22": ["dois grupos de 10; os dois primeiros de cada grupo jogaram o playoff do título (semifinais, disputa do 3º "
                "lugar e final: Solidarité Scolaire 1-1 La Gauloise, 5-4 nos pênaltis) e o 8º e o 9º, o do rebaixamento "
                "(o USR e o CA Marquisat caíram nas semifinais e o Amical Club na final; o Arsenal e o Racing Club, 10ºs, "
                "caíram direto); a página não tem os jogos dos grupos",
                "a classificação vai pela fase alcançada (campeão, vice, o vencedor da disputa do 3º lugar), depois pela "
                "ordem das tabelas dos grupos; a disputa do 3º lugar e a final foram no mesmo dia (29 de junho)"],
    "2022/23": ["dois grupos de 9; os 4 primeiros de cada grupo jogaram o playoff do título e os outros o \"Playdown\", contra "
                "os do outro grupo, com os pontos da 1ª fase; o CERFA é isento de rebaixamento",
                "Solidarité Scolaire x USBM foi abandonado com 1-1 e jogado de novo (4-0); Red Star x Siroco e Siroco x CSC "
                "não foram jogados (\"n/p\")"],
    "2023/24": ["a tabela final numera os clubes fora da ordem das linhas (o 5º, Etoile, com 78 pontos, vem antes do 4º, SC "
                "Baie-Mahault, com 75 e 1 ponto a menos; o 8º, Phare, com 68 e 4 a menos, vem antes do 6º e do 7º): vale o "
                "número da página; o CERFA é isento de rebaixamento"],
    "2024/25": ["só a tabela final; o US Cambrefort foi excluído (\"excluded\", sem números) e fica fora da classificação; o "
                "CERFA é isento de rebaixamento"],
    "2025/26": ["só a tabela final; o CERFA é isento de rebaixamento"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
