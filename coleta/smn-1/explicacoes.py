"""Correções e explicações da coleta da 1ª divisão de Saint-Martin, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
- DOBROS_OK: jogo em dobro que fica (a página dá os dois): [(temporada, data, mandante, visitante, motivo)] (testar_carga.py).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {
    # 1999/00: Jah Rebels x Orléans Attackers do quadrangular final, os dois perderam por W.O. (a tabela de confrontos dá 0-3
    # dos dois lados; a célula sai na leitura, CONSERTA_TEXTO): entra como jogo não disputado
    "1999/00": [{"mandante": "Jah Rebels", "visitante": "Orléans Attackers", "gm": None, "gv": None, "fase": "Fase final",
                 "esp": "n/p", "fonte_id": "rsssf:stmartin00:42",
                 "obs": ("os dois clubes perderam por W.O. (\"Orléans and Rebels both forfeited their encounter\"; 0-3 para "
                         "os dois, sem pontos); mando não conhecido (tabela de confrontos simétrica)")}],
}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 1999/00: na tabela de confrontos do quadrangular final, Sporting Club x Orléans Attackers 3-0 foi W.O. ("Orléans
    # forfeated against Sporting Club"): "*" marca o placar dado fora de campo; Jah Rebels x Orléans Attackers, os dois
    # perderam por W.O. (0-3 dos dois lados): a célula sai e o jogo entra em EXTRAS
    # (o leitor da tabela de confrontos toma a 2ª palavra do título como as siglas das colunas)
    ("stmartin00", 38): ("Cross-Table Playoff", "Cross-Table", "título da tabela de confrontos (as siglas vêm na linha de baixo)"),
    ("stmartin00", 41): ("0-2 3-0", "0-2 3*0", "W.O. do Orléans Attackers (\"Orléans forfeated against Sporting Club\")"),
    ("stmartin00", 42): ("xxx 0-3", "xxx ---", "os dois perderam por W.O. (\"Orléans and Rebels both forfeited\"): vai para EXTRAS"),
    # 2013/14: a nota do W.O. de United Stars x Saint-Louis quebra a linha, e a 2ª parte ia para a linha de baixo; e uma chave
    # no lugar do colchete
    ("frant2014", 1585): ("[awarded 0-0 win to St.-Louis,", "[awarded win to St.-Louis; United Stars forfeited]",
                          "nota quebrada em duas linhas (a vitória dada sem gols, \"0-0 win\")"),
    ("frant2014", 1586): ("United Stars forfeited]", "", "nota quebrada em duas linhas"),
    ("frant2014", 1726): ("{awarded 0-3, Marigot forfeited]", "[awarded 0-3, Marigot forfeited]", "chave no lugar do colchete"),
    # 2015/16: no SMFA Playoff, o título "Group 1" levava os jogos de volta à fase regular (o leitor comum zera a fase final no
    # título de grupo): vira "Groupe 1", que não é lido como grupo (o grupo 2 não tem jogos conhecidos)
    ("frant2016", 1145): ("Group 1", "Groupe 1", "título do grupo do SMFA Playoff (a fase final continua)"),
    ("frant2016", 1160): ("Group 2", "Groupe 2", "título do grupo do SMFA Playoff (a fase final continua)"),
    # 2015/16: a 3ª rodada foi de 22 a 24 de janeiro; "Jun 23" é erro de digitação
    ("frant2016", 1065): ("[Jun 23]", "[Jan 23]", "erro de digitação: a 3ª rodada foi de 22 a 24 de janeiro"),
    # 2016/17: chave no lugar do colchete na data
    ("frant2017", 1020): ("{Feb 8]", "[Feb 8]", "chave no lugar do colchete"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    ("2013/14", "frant2014:1585"): {"esp": "wo_m", "gm": None, "gv": None,
                                    "motivo": "vitória dada ao Saint-Louis Stars sem gols (\"awarded 0-0 win to St.-Louis, "
                                              "United Stars forfeited\"; o leitor não achava o lado no \"St.\"), como a tabela conta"},
    ("2018/19", "frant2019:1181"): {"esp": "awd",
                                    "motivo": "\"[forfeit Marigot]\": W.O. do FC Marigot, com o placar dado de 3-0 (a tabela conta "
                                              "os gols)"},
    ("2020/21", "frant2021:741"): {"esp": "",
                                   "motivo": "\"possibly annulled\": a tabela final conta o jogo (Junior Stars 4-2 Saint-Louis "
                                             "Stars), e ele fica valendo"},
    ("2010/11", "frant2011:1466"): {"esp": "wo_m", "gm": None, "gv": None,
                                    "motivo": "\"Attackers w/o St-Louis Stars\": W.O. a favor do Attackers (o Saint-Louis Stars "
                                              "perdeu todos os jogos menos um empate)"},
    # 2015/16 (SMN1-003, revisão de 24/12): FC Concordia x Orléans Attackers em 19/03/2016 na 5ª rodada (3-0) e na 10ª (W.O.
    # de 3-0), os dois com o Concordia em casa; a tabela final conta os dois e não há outra fonte (o ogol de 2015/16 tem só um
    # jogo): ficam os dois, com a observação (e em DOBROS_OK)
    ("2015/16", "frant2016:1084"): {"obs_extra": "a página lista o jogo em duas rodadas (5ª, 3-0, e 10ª, W.O. de 3-0, as duas em "
                                                 "19/03/2016 e com o FC Concordia em casa); a tabela final conta os dois",
                                    "motivo": "o jogo aparece também na 10ª rodada (SMN1-003): fica, com a observação"},
    ("2015/16", "frant2016:1122"): {"obs_extra": "a página lista o jogo em duas rodadas (5ª, 3-0, e 10ª, W.O. de 3-0, as duas em "
                                                 "19/03/2016 e com o FC Concordia em casa); a tabela final conta os dois",
                                    "motivo": "o jogo aparece também na 5ª rodada (SMN1-003): fica, com a observação"},
    ("2015/16", "frant2016:1171"): {"esp": "wo_m", "gm": None, "gv": None,
                                    "motivo": "\"w/o\" na disputa do 3º lugar: W.O. a favor do Junior Stars (\"Saint-Louis "
                                              "forfeited\")"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1970": ["a página: 2 grupos de 5 clubes, os 2 primeiros de cada um às semifinais; o grupo B tinha 2 clubes do lado holandês "
             "da ilha (Sint Maarten), o A.R.C. (Antillian Racing Club) e o Shell, que ficam com o país SXM; os grupos iam até "
             "14/07 e o campeão não é conhecido (\"eventual champions not known, A.R.C. presumably reached at least the "
             "semifinals\")",
             "a classificação são os dois grupos lado a lado (1º do A, 1º do B, 2º do A...), sem números: só o A.R.C. (12) e o "
             "Shell (8) têm os pontos; o Juniors desistiu (presumido o Junior Stars, campeão de 1970/71) e o Concordia é "
             "presumido o FC Concordia (a página não diz)"],
    "1999/00": ["\"3-2-1 point system\" (a página): 3 pontos por vitória, 2 pelo empate e 1 pela derrota; o W.O. dá a derrota por "
                "0-3 sem o ponto (\"forfeiting teams receive a 0-3 loss without points\"): daí o -1 do Jah Rebels e o -2 do "
                "Orléans Attackers no quadrangular",
                "o título saiu do quadrangular final (\"Championship Playoff\"), em turno único: a página dá os jogos numa "
                "tabela de confrontos simétrica (cada jogo aparece dos dois lados), sem o mando; Sporting Club x Orléans "
                "Attackers (3-0) foi W.O., e no Jah Rebels x Orléans Attackers os dois perderam por W.O. (entra como não "
                "disputado)",
                "a classificação é a tabela do quadrangular e, depois, os 2 clubes que ficaram na 1ª fase (United Stars e "
                "Saint-Louis Stars), com a tabela da 1ª fase; a linha do United Stars dá 17 pontos para 1 vitória, 5 empates e 3 "
                "derrotas (16 pela conta), daí o ajuste de +1",
                "a página não tem os jogos da 1ª fase; as copas (Coupe de Saint-Martin, Coupe du 11 Novembre, Coupe de Noël, "
                "Coupe du 14 Juillet) ficam de fora"],
    "2000/01": ["\"3-2-1 point system\", com pontos de bônus entre colchetes (Sporting Club e Saint-Louis Stars 4, United Stars "
                "3): é o ajuste da classificação; o Orléans Attackers tem 2 pontos a menos que a conta (23 para 5-2-6), e a "
                "página não diz por quê",
                "o campeão vem com dúvida na página (\"Champions (?)\"); a lista dá o Sporting Club",
                "Junior Stars e Jah Rebels desistiram depois do 1º turno (os jogos do 2º turno contra eles entraram como W.O. de "
                "3-0, \"entered as 3:0 forfeits\"): ficam no fim da classificação, com a campanha do 1º turno, que a página diz "
                "que não fecha (\"table does not add up\"; 16 pontos para 3 vitórias, 2 empates e 2 derrotas, 15 pela conta)",
                "a Coupe de Saint-Martin, a Coupe de France e o torneio de clubes de Saint-Martin e Sint Maarten (\"Club "
                "Tournament Saint-Martin/Sint Maarten\") ficam de fora"],
    "2001/02": ["a lista dá \"Attackers\": é o Orléans Attackers (clubes_smn.py)"],
    "2002/03": ["a página: o último jogo (18ª rodada, 06/04/2003: o Junior Stars venceu o FC Marigot, sem placar) e parte da "
                "tabela final (1º Junior Stars, 2º Attackers, 8º FC Marigot); 10 participantes"],
    "2004/05": ["participantes (10, a página): United Stars, FC Concordia, Jah Rebels, Junior Stars, Juventus, FC Marigot, "
                "Orleans Attackers, ASC St-Louis Stars, Sporting Club e Tigers; a classificação tem só o campeão",
                "a Coupe des Îles du Nord (com clubes de Saint-Barthélemy) e a liga de Saint-Barthélemy ficam de fora"],
    "2005/06": ["participantes (10, a página, com a cidade): FC Concordia (Concordia), Jah Rebels, Junior Stars, Juventus de "
                "Saint-Martin, FC Marigot, Sporting Club e Tigers (Marigot), Orléans Attackers (Orléans), St-Louis Stars "
                "(St-Louis) e United Star (Grand-Case); a classificação tem só o campeão",
                "campeão: a lista dá o Orleans Attackers, com a nota \"other sources: Junior Stars\", e a página \"Champions: "
                "Attackers (other sources: Junior Stars)\"; a CONCACAF (\"Signals\") deu o FC Beach-Hôtel, de "
                "Saint-Barthélemy, o que a RSSSF acha errado: fica o da lista"],
    "2008/09": ["a página (\"Championnat de Saint-Martin 2009\") tem só as rodadas 8 e 9 e a tabela final com interrogação "
                "(\"Final (?) Table\"), com 9 jogos por clube (turno único de 10 clubes): a classificação é essa tabela",
                "4 pontos por vitória, 2 pelo empate e 1 pela derrota (a tabela fecha assim); o Mixte Stars tem 1 ponto a menos "
                "(\"[-1]\")",
                "a Ligue du Nord (o registro dos 17 clubes de Saint-Martin e Saint-Barthélemy), a liga e as copas de "
                "Saint-Barthélemy ficam de fora"],
    "2009/10": ["a página tem as rodadas 1, 2 e 6 e duas tabelas: a da 2ª rodada (\"table suggest 3-2-1 point system\") e a da "
                "6ª, só com os jogos e os pontos (\"table suggest 4-2-1 point system\"): a classificação é a da 6ª rodada, sem "
                "vice (o 2º depois de 6 rodadas não é o vice); o campeão vem declarado (\"Champions: Attackers\")",
                "a Coupe de Saint-Martin, a Coupe de Noël e a liga de Saint-Barthélemy ficam de fora"],
    "2010/11": ["a classificação é o topo da tabela final (\"Top Final Table\": Junior Stars, Juventus de Saint-Martin, FC "
                "Marigot, sem números) e, depois, os outros na ordem da tabela dos jogos conhecidos (\"based on known results\", "
                "sem os gols de parte dos jogos); as rodadas 12 a 14 estão quase todas sem placar",
                "parte dos jogos vem só com o vencedor (\"bt\"/\"lt\"; a diferença de gols que alguns trazem, \"by 3 goals\", "
                "não entra) e um foi W.O. (\"Attackers w/o St-Louis Stars\"); Attackers x FC Marigot (\"drw\") entra como "
                "empate sem placar conhecido",
                "\"Note that the point system in Saint-Martin and Saint-Barthélemy is 4/win, 2/draw, 1/loss\" (a página); 5 "
                "datas em dúvida (\"[Jan 29,30]\", \"[Mar 25?]\", \"[Mar ?]\", \"[May ?]\", \"[May 26?]\") ficam sem data",
                "artilheiros: a página dá John Addi \"Cham\" e Ryan Steward (Junior Stars), 14 gols (\"Topscorers\"); ficam fora "
                "do pacote, por serem de uma fonte só (D-75; a Wikipédia en não tem 2010-11: revisão de 24/12)",
                "a Coupe de Noël e a Coupe CCISM ficam de fora"],
    "2011/12": ["a classificação é o topo final (\"Top Final Table\": FC Concordia 42 pontos e Attackers 39, os dois com 12 "
                "jogos) e os outros pela tabela dos jogos conhecidos (\"Table with other know results\", 6 ou 7 jogos), sem os "
                "gols; o FC Marigot perdeu 1 ponto (\"FC Marigot 1 point deducted\")",
                "Attackers 3-0 FC Concordia e FC Concordia 3-5 Attackers vêm com \"[annulled?]\" e ficam anulados: o FC "
                "Concordia terminou sem derrota (9 vitórias e 3 empates), como a tabela final mostra",
                "FC Marigot x FC Concordia (\"awarded 0-4 (inferred)\") e Junior Stars x United Stars (\"awarded 4-0\") foram "
                "decididos fora de campo; parte dos jogos vem só com o vencedor (\"bt\"/\"lt\"), e o empate sem placar (\"drw\") "
                "entra como empate sem placar conhecido; não há as rodadas 12 e 13",
                "os dois primeiros foram à Division d'Excellence 2012/13 (com clubes de Sint Maarten e Saint-Barthélemy), que "
                "fica de fora, como o Trophée des Clubs Champions, a Coupe de Saint-Martin, a Coupe CCISM e a Coupe des Îles "
                "du Nord"],
    "2012/13": ["a página tem só as 3 primeiras rodadas (10 jogos com placar; Saint-Louis Stars x Flamingo e Juventus x "
                "Flamingo sem placar) e a tabela delas; o resto do calendário (rodadas 4 a 14) vem sem placar e o campeão vem "
                "declarado (\"Champions: Attackers\"): a classificação é a tabela das 3 rodadas, sem vice",
                "Juventus de Saint-Martin 1-3 Attackers: o placar é o deduzido pela RSSSF (\"inferred; reported 3-1\")",
                "a Division d'Excellence 2012/13, a Coupe de Saint-Martin e a Coupe des Îles du Nord ficam de fora"],
    "2013/14": ["a tabela final fecha com os 63 jogos (turno triplo de 7 clubes, 18 jogos cada); 8 jogos foram decididos fora "
                "de campo (W.O.), um deles a vitória dada sem gols ao Saint-Louis Stars (\"awarded 0-0 win\")",
                "os jogos remarcados para o fim de junho de 2014 ficam com a data da página; 7 jogos ficam sem data (\"[Dec "
                "7?]\", \"[date?]\", \"[dates?; originally fixtured Jan 24-26]\", \"[date?; originally fixtured for Mar 22]\", "
                "\"[date?; originally fixtured for Apr 5]\")",
                "Saint-Louis Stars 3-4 FC Marigot: o placar é o deduzido pela RSSSF (\"inferred, reported 2-4\")",
                "a Division d'Excellence 2013/14 (provavelmente cancelada, sem resultado) e a Coupe de l'Alliance des Îles du "
                "Nord ficam de fora"],
    "2014/15": ["a página tem parte da fase regular (as rodadas 5 e 6 \"not known, possibly postponed\", sem a 11ª, e as 13 e 14 "
                "sem placar) e a tabela da 4ª rodada; o título saiu dos playoffs (semifinais e final: Attackers 3-1 St.-Louis "
                "Stars): a classificação vai pela fase alcançada (campeão, vice, semifinalistas) e, dentro dela, pela tabela da "
                "4ª rodada",
                "as semifinais vêm só com o vencedor (\"lt\"); 2 jogos com a data em dúvida (\"[Apr ?]\", \"[May 11?]\") ficam "
                "sem data",
                "a Coupe de Saint-Martin e a Cup Tournament 2015 ficam de fora"],
    "2015/16": ["o título saiu do \"SMFA Playoff\" (grupos, semifinais, disputa do 3º lugar e final: FC Concordia 3-1 FC Marigot) "
                "depois da fase regular, que o FC Marigot venceu: a lista dá o FC Concordia",
                "o grupo 2 do playoff não tem resultados (\"Junior Stars and Saint-Louis Stars qualified for semifinals\"); FC "
                "Marigot x Junior Stars (semifinal) vem só com o vencedor e a disputa do 3º lugar foi W.O. (\"Saint-Louis "
                "forfeited\")",
                "a fase regular fecha com a tabela final; o Orléans Attackers, com 5 W.O., tem 6 pontos a menos que a conta e o "
                "Saint-Louis Stars, com 1, tem 1 a menos (\"[-6]\", \"[-1]\")",
                "FC Concordia x Orléans Attackers aparece duas vezes em 19/03/2016, na 5ª rodada (3-0) e na 10ª (W.O. de 3-0), "
                "as duas com o Concordia em casa: as duas contam na tabela e ficam como a página dá, com a observação \"a "
                "página lista o jogo em duas rodadas\" (provavelmente a página repete o jogo da 10ª rodada na 5ª, mas não há "
                "outra fonte; SMN1-003)",
                "\"Jun 23\" na 3ª rodada é erro de digitação por 23/01 (corrigido)"],
    "2016/17": ["a tabela final fecha com os 42 jogos (turno duplo de 7 clubes); o FC Marigot teve dois times, o A (o campeão, que "
                "fica como FC Marigot) e o B (FC Marigot B, à parte)",
                "Saint-Louis Stars e Junior Stars empatam com 32 pontos: o Saint-Louis fica em 2º pelo confronto direto, que a "
                "página dá entre colchetes",
                "a tabela da metade (\"Halfway Table\") fica fora da conferência"],
    "2018/19": ["campeonato interrompido (a lista: \"abandoned\"); o Junior Stars é o campeão declarado (D-225, opção A; "
                "SMN1-001): o Le Pélican de 03/12/2019 (\"Les équipes engagées Saint-Martin : Junior Stars (Champion "
                "2018/2019)\") e a Wikipédia en (Saint-Martin Senior League) dão o título a ele, e a página diz \"according to "
                "some sources Junior were declared champions\"; sem vice; a página tem só 5 jogos de janeiro e fevereiro de "
                "2019 e uma tabela",
                "a tabela não traz o FC Flamingo (6-0 no United Stars em 27/01), que entra na classificação pela soma do jogo; a "
                "linha do United Stars (2 jogos, 1-9 nos gols) não fecha com os jogos (1-3 e 0-2 dão 1-5; com o 0-6 seriam 3 "
                "jogos e 1-11): a divergência é da página",
                "\"Junior\" é o Junior Stars (\"formerly Junior Stars\")"],
    "2020/21": ["o título saiu das semifinais e da final depois da fase regular; a página tem só uma semifinal (FC Concordia 0-2 "
                "Junior Stars; Phoenicks x Attackers não está) e a final só com o vencedor (\"Junior Stars bt Phoenicks\")",
                "a fase regular fecha com a tabela final (30 jogos); Flamingo x Attackers (1-1) teve a vitória dada ao Flamingo, "
                "com os gols mantidos (\"awarded win to Flamingo; originally 1-1; goals stood\"); o Flamingo perdeu 7 jogos por "
                "W.O. e tem 7 pontos a menos"],
    "2023": ["a temporada de janeiro a abril de 2023 (o ogol a chama de 2022/23): a página tem só o calendário das rodadas 1 e 10 "
             "e 1 placar (Junior Stars 5-2 Orléans Attackers, 30/04); participantes (6): Elite U-20, United Stars, Orléans "
             "Attackers, St.-Louis Stars, Phoenicks e Junior Stars",
             "a classificação tem só o campeão (\"Champions: Junior Stars\"); a Rencontre des Champions (Junior Stars 7-0 FC "
             "Arawak, de Saint-Barthélemy) fica de fora"],
    "2024/25": ["a página chama de \"2025\" a temporada; tabela final com 4 clubes; Junior Stars e Orléans Attackers com 1 ponto "
                "a menos (\"[-1]\")",
                "\"Saint-Louis ACSM\" é o Saint-Louis Stars"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
# jogo em dobro que fica (testar_carga.py): os 4 primeiros campos aparecem no texto da trava
DOBROS_OK: list[tuple[str, str, str, str, str]] = [
    ("2015/16", "2016-03-19", "FC Concordia", "Orléans Attackers",
     "a página lista o jogo em duas rodadas (5ª, 3-0, e 10ª, W.O. de 3-0), e a tabela final conta os dois (SMN1-003)"),
]
