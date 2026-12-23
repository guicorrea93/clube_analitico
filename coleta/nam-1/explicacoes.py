"""Correções e explicações da coleta do campeonato da Namíbia, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados e fica no pacote: temporada -> (clube, motivo).
- EXCLUI_CLUBE: clube expulso cujos jogos ficam de fora do pacote (decisão do Guilherme): temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
_DOIS = "a página dá dois placares possíveis (\"{x}\"): fica só o resultado, sem placar"
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2003/04, rodadas 5 e 6 ("inferred"): "Civics  1-0 or 2-1  Life Fighters" (dois placares possíveis, o mesmo
    # resultado): vira "w-l" / "drw", com os dois placares na nota
    ("nami04", 100): ("1-0 or 2-1  Life Fighters", "w-l  Life Fighters  [bt; 1-0 or 2-1]", _DOIS.format(x="1-0 or 2-1")),
    ("nami04", 101): ("3-1 or 2-0  Ramblers", "w-l  Ramblers  [bt; 3-1 or 2-0]", _DOIS.format(x="3-1 or 2-0")),
    ("nami04", 102): ("0-0 or 1-1  Ramblers", "drw  Ramblers  [0-0 or 1-1]", _DOIS.format(x="0-0 or 1-1")),
    ("nami04", 103): ("3-2 or 2-1  African Stars", "w-l  African Stars  [bt; 3-2 or 2-1]", _DOIS.format(x="3-2 or 2-1")),
    # 2008/09: "11.Chief Santos  22  2  7 14  15-39  12" (2+7+14 = 23 jogos): a soma dos jogos da página dá 2 vitórias, 6
    # empates e 14 derrotas, e os 12 pontos fecham com 2-6-14 (o leitor recusava a linha e o clube saía da tabela)
    **{("nami09", n): ("22  2  7 14  15-39", "22  2  6 14  15-39",
                       "a linha diz 7 empates (2+7+14 = 23 jogos); a soma dos jogos da página e os 12 pontos dão 6")
       for n in (27, 289)},
    # 1997/98, "Missing Matches" (os jogos que faltavam, sem data, entre o [Jun 28] e o [Jul 4]): os jogos herdavam a data
    # de 28/jun; o título vira um cabeçalho sem dia
    ("nami98", 238): ("Missing Matches", "[dates unknown]", "os \"Missing Matches\" não têm data (herdavam a de 28/jun)"),
    # "Rollers v Chief Santos  [away win]" e "Liverpool v Blue Waters  [home win]" (4/jul): o leitor não lia o "v"; viram
    # "l-w" / "w-l" (só o vencedor, sem placar)
    ("nami98", 247): ("Rollers v Chief Santos         [away win]", "Rollers  l-w  Chief Santos  [lt; away win]",
                      "a página dá só o vencedor (\"away win\")"),
    ("nami98", 248): ("Liverpool v Blue Waters        [home win]", "Liverpool  w-l  Blue Waters  [bt; home win]",
                      "a página dá só o vencedor (\"home win\")"),
}
_MANDO = ("mando trocado na RSSSF: o mesmo confronto aparece com o mesmo mando nos dois turnos ({a} e {b}), e o ogol dá "
          "este jogo com o mando ao contrário (mesma data e mesmo placar)")
CORRIGE: dict[tuple[str, str], dict] = {
    # 2013/14, rodada 1: "Orlando Pirates  2-1 African Stars" (18/out); o jogo da rodada 12 (abandonado em 16/abr e
    # completado em 2/jul) também é Orlando Pirates x African Stars; o ogol dá a rodada 1 como African Stars 1-2 Orlando
    # Pirates (19/out)
    ("2013/14", "nami2014:48"): {"inverte": True, "motivo": _MANDO.format(a="18/out", b="2/jul")},
    # 2014/15, rodadas 29 e 30 (1 a 3/mai): os 4 jogos repetem o mando do turno (10 a 14/dez); o ogol dá os 4 com o mando
    # ao contrário
    ("2014/15", "nami2015:361"): {"inverte": True, "motivo": _MANDO.format(a="10/dez", b="1/mai")},
    ("2014/15", "nami2015:364"): {"inverte": True, "motivo": _MANDO.format(a="12/dez", b="2/mai")},
    ("2014/15", "nami2015:372"): {"inverte": True, "motivo": _MANDO.format(a="14/dez", b="3/mai")},
    ("2014/15", "nami2015:375"): {"inverte": True, "motivo": _MANDO.format(a="14/dez", b="3/mai")},
    # 1994, final do playoff do título: "African Stars  awd Liverpool  [abandoned at 2-0 in penalty shoot-out]" ("match
    # finished 0-0; ... the Liverpool keeper refused to continue ...; match awarded to African Stars")
    ("1994", "nami94:62"): {"nota": "match finished 0-0; abandoned at 2-0 in the penalty shoot-out (the Liverpool keeper "
                                    "refused to continue); awarded to African Stars",
                            "motivo": "a nota de baixo da página: 0-0 no tempo normal e a final dada ao African Stars"},
    # 1997/98, "Missing Matches": "Blue Waters  abd Chief Santos  [see Apr 25, awarded to Blue Waters?]" é o mesmo jogo de
    # 25/abr (abandonado), citado de novo: sai
    ("1997/98", "nami98:242"): {"descartar": True, "motivo": "linha que repete o jogo abandonado de 25/abr (\"see Apr "
                                                            "25\")"},
    # 2013/14, rodada 12: "Orlando Pirates  awd African Stars  [remaining 8'; African Stars dns; awarded 2-0; later
    # annulled]": a decisão foi anulada e os 8 minutos que faltavam foram jogados em 2/jul (o "2-0" de baixo, que a
    # tabela conta)
    ("2013/14", "nami2014:191"): {"esp": "anulado", "motivo": "os pontos dados (2-0, \"later annulled\") foram anulados; "
                                                          "os 8 minutos que faltavam foram jogados em 2/jul (2-0), como "
                                                          "a tabela conta"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
EXCLUI_CLUBE: dict[str, tuple[str, str]] = {
    "2018/19": ("Young African de Gobabis", "expulso em 21/jan, com todos os resultados anulados (escalou na temporada "
                                            "anterior um jogador com documentos falsos); vale a tabela oficial, com 15 "
                                            "clubes (decisão do Guilherme, 23/12/2026)"),
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_REP = ("A RSSSF dá {n} com o mesmo mando nos dois turnos ({q}); sem 2ª fonte para dizer qual dos dois tem o mando "
        "trocado, fica como a página.")
_INV = "O ogol troca o mandante e o visitante (mesma data e mesmo placar) em {n}{q}; fica o mando da RSSSF."
EXPLICACOES: dict[str, list[str]] = {
    "1985": ["A RSSSF dá a ordem do 5º ao 8º com Black Africa, Orlando Pirates e Benfica empatados (\" 5.Black Africa / "
             ".Orlando Pirates / .Benfica / 8.Eleven Arrows\"): os três ficam em 5º."],
    "1990": ["A lista de campeões da RSSSF e a Wikipédia en (\"Previous champions\") dão o Orlando Pirates; a Wikipédia "
             "fr começa a lista em 1991."],
    "1994": ["Final do playoff do título: 0-0 no tempo normal; na disputa de pênaltis, com 2-0 para o African Stars, o "
             "goleiro do Liverpool se recusou a continuar e a final foi dada ao Stars (ver CORRIGE). O 3º lugar (Ramblers "
             "3-2 Tigers) e a final dão as quatro primeiras posições (ORDEM_FINAL); os outros vêm pela posição no grupo "
             "e pelos pontos.",
             "A Wikipédia pt (sem fontes, desatualizada) dá o Black Africa campeão; a RSSSF, a Wikipédia en e a fr dão o "
             "African Stars: fica a RSSSF."],
    "1996": ["\"Explorers Eleven Arrows\" (só na lista de participantes) fica como o Eleven Arrows (o Explorer XI não "
             "aparece depois de 1990); a conferir."],
    "2001/02": [_REP.format(n="15 confrontos", q="United Africa Tigers x Civics, African Stars x Touch & Go, Life Fighters x Young Ones de Windhoek, Hotflames x Touch & Go, Civics x Bee Bob Brothers, United Africa Tigers x Orlando Pirates de Windhoek, Liverpool de Okahandja x Orlando Pirates de Windhoek, Civics x Touch & Go, Ramblers de Windhoek x Black Africa, Ramblers de Windhoek x Hotflames, Liverpool de Okahandja x United Stars de Rundu, Liverpool de Okahandja x Touch & Go, African Stars x Ramblers de Windhoek, Blue Waters x Bee Bob Brothers e Life Fighters x United Stars de Rundu"), "O \"Final Ranking\" traz o Black Africa depois de uma linha em branco, sem a posição (30 jogos, 38 "
                "pontos): fica logo depois do 4º, com a observação; os 4 rebaixados vêm como \"13. / . / . / .\" e ficam "
                "todos em 13º."],
    "2003/04": [_REP.format(n="11 confrontos", q="Blue Waters x United Africa Tigers, Friends de Rehoboth x Oshakati City, Orlando Pirates de Windhoek x Benfica de Tsumeb, Blue Waters x Friends de Rehoboth, Eleven Arrows x Friends de Rehoboth, Life Fighters x African Stars, Liverpool de Okahandja x Oshakati City, Civics x African Stars, United Africa Tigers x Liverpool de Okahandja, My Dae Chiefs x Black Africa e Civics x Eleven Arrows"), "Rodadas 5 e 6: a página dá dois placares possíveis em 4 jogos (\"1-0 or 2-1\"): entram só com o resultado (CONSERTA_TEXTO).", "O Liverpool e o SK Windhoek se juntaram em 17/mai (\"Liverpool merged with Sport Klub Windhoek\"); o "
                "\"Liverpool/SKW\" do fim da temporada fica como o Liverpool de Okahandja."],
    "1997/98": [_REP.format(n="11 confrontos", q="Liverpool de Okahandja x Blue Waters, Chief Santos x Young Ones de Windhoek, Blue Waters x African Stars, Blue Waters x Young Ones de Windhoek, Oshakati City x Civics, Chief Santos x Civics, Orlando Pirates de Windhoek x Young Ones de Windhoek, African Stars x Orlando Pirates de Windhoek, Oshakati City x Liverpool de Okahandja, Orlando Pirates de Windhoek x Desert Rollers e Desert Rollers x Liverpool de Okahandja"), "Os \"Missing Matches\" do fim da página ficam sem data (CONSERTA_TEXTO); a linha que repete o Blue Waters x Chief Santos abandonado de 25/abr sai (CORRIGE); \"Rollers v Chief Santos [away win]\" e \"Liverpool v Blue Waters [home win]\" (4/jul) entram só com o vencedor."],
    "1999": [_REP.format(n="1 confronto", q="Orlando Pirates de Windhoek x Life Fighters, em 14/jun e 1/nov")],
    "2002/03": [_REP.format(n="4 confrontos", q="Blue Waters x Eleven Arrows, Civics x United Africa Tigers, Liverpool de Okahandja x Friends de Rehoboth e Liverpool de Okahandja x Life Fighters"), "\"Liverpool lost 0-3 at home (to Ramblers?)\" fica de fora: a página não tem certeza do adversário."],
    "2004/05": [_REP.format(n="3 confrontos", q="Ramblers de Windhoek x Civics, Ramblers de Windhoek x Benfica de Tsumeb e Ramblers de Windhoek x Chief Santos"), "O 11º (Golden Bees) foi ao play-off de acesso e rebaixamento e do 12º ao 16º a um play-off a mais (\"Qualifying Playoff\"), os dois fora do pacote: os seis caíram (SITUACAO_FIXA); o Friends ganhou o \"Qualifying Playoff\" e perdeu o play-off."],
    "2005/06": [_REP.format(n="1 confronto", q="Ramblers de Windhoek x United Africa Tigers, em 12/nov e 27/mai")],
    "2012/13": [_INV.format(n="3 jogos", q=" (Black Africa x African Stars, Civics x Orlando Pirates de Windhoek e FC "
                                           "Ongos, que a RSSSF chama de Tura Magic, x SK Windhoek)")],
    "2013/14": [_INV.format(n="4 jogos", q=" (African Stars x Ramblers de Windhoek, United Africa Tigers x African "
                                           "Stars, Black Africa x Ramblers de Windhoek e African Stars x United Africa "
                                           "Tigers; nos 4 o ogol também dá outra data, de 1 a 10 dias de diferença)"),
                "Orlando Pirates de Windhoek x African Stars da rodada 1: a RSSSF dá o mesmo mando da rodada 12 e o ogol o "
                "mando ao contrário; fica o do ogol (CORRIGE).",
                "O 11º (Rundu Chiefs) perdeu o play-off de acesso e rebaixamento (fora do pacote) e caiu (SITUACAO_FIXA). O "
                "Ramblers vendeu a franquia à Universidade da Namíbia (o UNAM de 2014/15): ficam clubes separados."],
    "2014/15": [_INV.format(n="9 jogos", q=" (Rebels de Windhoek x United Africa Tigers e Julinho Athletic x United "
                                           "Stars de Rundu em 1/nov, UNAM x Orlando Pirates de Windhoek em 8/nov, Civics x "
                                           "Julinho Athletic e Citizens de Windhoek x United Stars de Rundu em 16/nov, "
                                           "Benfica de Tsumeb x Mighty Gunners em 22/nov, Mighty Gunners x Benfica de "
                                           "Tsumeb em 14/mar e United Africa Tigers x Rebels de Windhoek e United Stars de "
                                           "Rundu x Julinho Athletic em 9/mai)"),
                "Os 4 jogos de 1 a 3/mai (Black Africa x Citizens de Windhoek, UNAM x Civics, Black Africa x Civics e UNAM "
                "x Citizens de Windhoek): a RSSSF repete o mando do turno e o ogol dá o mando ao contrário; fica o do ogol "
                "(CORRIGE).",
                "O ogol repete 4 jogos do turno com dois ids (United Stars de Rundu x United Africa Tigers, Orlando Pirates "
                "de Windhoek x UNAM, Julinho Athletic x Civics e United Stars de Rundu x Citizens de Windhoek) e não tem 4 "
                "jogos do returno que a RSSSF traz (United Africa Tigers x United Stars de Rundu em 15/fev; Orlando "
                "Pirates de Windhoek x UNAM, Julinho Athletic x Civics e United Stars de Rundu x Citizens de Windhoek em 7 "
                "e 8/mar); a soma dos jogos da RSSSF fecha com a tabela final."],
    "2015/16": [_INV.format(n="4 jogos", q=" (Citizens de Windhoek x UNAM em 19/nov; Civics x United Africa Tigers, "
                                           "United Stars de Rundu x Eleven Arrows e Orlando Pirates de Windhoek x African "
                                           "Stars em 31/jan)")],
    "2017/18": ["O ogol dá as datas de duas rodadas inteiras com 6 a 9 dias de diferença (22/out e 26/nov na RSSSF): fica a "
                "da RSSSF."],
    "2018/19": ["O ogol chama o Okahandja United de \"Liverpool Okahandja\" (com o código do Liverpool): fica o nome da "
                "RSSSF e da Wikipédia; a identidade dos dois clubes fica para a revisão."],
    "2024/25": ["\"Civics\" (rodadas 1 a 7) e \"Bucks Buccaneers\" (da 8ª em diante) são o mesmo clube: \"Orlando Pirates "
                "purchased the premier league status of Civics but initially played as Civics before being renamed Bucks "
                "Buccaneers after round 7\"; o Civics de antes (que foi para a 2ª divisão) fica separado, como as "
                "franquias vendidas do zim-1. O Julinho Sporting passou a se chamar Julinho Athletic depois da 7ª "
                "rodada."],
}
