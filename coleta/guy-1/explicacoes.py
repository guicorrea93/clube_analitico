"""Correções e explicações da coleta da 1ª divisão da Guiana, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
- OBS_EDICAO: o que entra na observação da edição (edicoes.csv), além do obs de edicoes.py: temporada -> [textos].
- MOTIVO_AJUSTE: texto do ajuste de pontos de um clube quando não é punição: (temporada, clube) -> texto.
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
_NOTA_2L = ("nota de várias linhas: a continuação da nota vem na coluna da direita, ao lado da data do dia seguinte ou dos "
            "autores dos gols, e o leitor comum não a junta; a nota inteira vai para a linha do jogo (GUY1-004)")
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2000/01, Topp XX awd Beacon G. (26/10/2000): "[abd at 2-1 in 70'; Beacon walked off; / awarded to Beacon due to ineligible /
    # player Topp XX; on appeal awarded loss / to both teams]". O jogo segue "awd" sem gols (derrota para os dois: CORRIGE)
    ("guyana01", 414): ("Beacon walked off;", "Beacon walked off; awarded to Beacon due to ineligible player Topp XX; on appeal "
                        "awarded loss to both teams]", _NOTA_2L),
    ("guyana01", 415): ("awarded to Beacon due to ineligible", "", _NOTA_2L),
    ("guyana01", 416): ("player Topp XX; on appeal awarded loss", "", _NOTA_2L),
    ("guyana01", 417): ("to both teams]", "", _NOTA_2L),
    # 2019, GDF 2-1 Victoria Kings (05/04/2019): "[abandoned at 2-1 at half-time; / Victoria Kings withdrew after / discovering
    # their dressing room / had been ransacked and money stolen]", ao lado dos autores dos gols (o 2-1 vale na tabela)
    ("guyana2019", 71): ("half-time;", "half-time; Victoria Kings withdrew after discovering their dressing room had been "
                         "ransacked and money stolen]", _NOTA_2L),
    ("guyana2019", 72): ("Victoria Kings withdrew after", "", _NOTA_2L),
    ("guyana2019", 73): ("discovering their dressing room", "", _NOTA_2L),
    ("guyana2019", 74): ("had been ransacked and money stolen]", "", _NOTA_2L),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # a nota inteira diz "awarded to Beacon ... on appeal awarded loss to both teams": fica "awd" sem gols (derrota para os dois,
    # plano 2.2), não W.O. para o Beacon
    ("2000/01", "guyana01:414"): {"esp": "awd", "gm": None, "gv": None,
                                  "motivo": "Topp XX x Beacon FC: dado ao Beacon e, na apelação, derrota para os dois (sem gols)"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2015/16", "guyana2015:381"): "tabela acumulada das fases regulares do Genesis e do Finale (sem os playoffs)",
}
_BT = ("vitória sem placar (\"bt\", \"beat\"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)")
EXPLICACOES: dict[str, list[str]] = {
    "1991/92": ["Champions of Champions 1991/92 (\"national championship\"): a página só tem um resultado (Pele lt Santos) e as "
                "semifinais sem placar; campeão Santos pela página e pela lista",
                f"Pele lt Santos: {_BT}"],
    "1992": ["Champion of Champions 1992, mata-mata entre dez campeões regionais (o Round 1 é a 1ª fase de mata-mata, "
             "jogo único; GUY1-006)",
             "quartas Topp XX x Pouderoyen \"drw\" (\"aet, Topp XX on pen\"): empate sem placar, fica de fora (os empates sem "
             "placar não entram)",
             f"Topp XX bt Beacons, Thomas United bt Uitvlugt e a final Topp XX bt Thomas United: {_BT}"],
    "1994/95": ["Carib National League (\"considered the national club championship\", nota da lista): da 1ª fase em dois "
                "grupos, só parte dos resultados; semifinais e final completas",
                "1ª fase em dois grupos: a página dá só o topo das tabelas (\"Group A\" e \"Group B\"), sem o grupo de todos os "
                "clubes; os jogos ficam sem grupo (GUY1-006)"],
    "1995/96": ["Carib National League: só parte dos resultados da 1ª fase; final Milerock bt Pele FC",
                f"\"bt\" e \"lt\": {_BT}",
                "1ª fase em dois grupos: a página dá só o topo das tabelas (\"Group A\" e \"Group B\"), sem o grupo de todos os "
                "clubes; os jogos ficam sem grupo (GUY1-006)"],
    "1998": ["NBIC Football Tournament 1998/99 (mata-mata nacional, final em 24/01/1999): a lista o dá como o título de 1998",
             "a página: \"it reportedly was Santos' third consecutive title: they also won 1990 and 1991\"",
             "mata-mata do começo ao fim (\"two-legged knock-out system\"): o Round 1 é a 1ª fase de mata-mata, de ida e volta "
             "(GUY1-006)",
             "\"YSM Beacons\": fica com o Beacons de Bartica (D-100 A; a página da Kashif & Shanghai do mesmo ano diz \"YSM Beacon "
             "(Bartica)\"), mas \"YSM Beacon\" era o nome do Beacon FC de Georgetown até 1992 (GUY1-002)"],
    "2000/01": ["National Football League (\"Federation Cup\"), 1ª edição: o torneio classificatório (Qualifying Tournament) "
                "fica de fora; a página tem 101 dos 132 jogos do turno final, e a classificação é a tabela publicada",
                "Paradise FC com \"22 (?)\" na tabela da RSSSF: a página põe dúvida nos 22 pontos (a conta V/E/D dá 23) e não "
                "fala de punição; o ajuste de -1 é só a diferença (GUY1-009)",
                "Real Victoria Kings e Camptown com \"[15 2 5 47?]\" na tabela: a página dá outra campanha possível (15 V, 2 E, "
                "5 D, 47 pontos) para os dois; fica a da tabela (GUY1-009)",
                "Milerock n/p Santos (05/12/2000) \"[Santos dns]\": o Santos não compareceu, W.O. para o Milerock (GUY1-004)",
                "artilheiro: Matthew Pollard (Netrockers), 16 gols, na RSSSF (\"Top Scorers\") e na Wikipédia en (GFF National "
                "Super League, \"Best scorers\"): duas fontes (D-75; GUY1-007)"],
    "2009/10": ["GFF Super League 2009: os playoffs classificatórios regionais ficam de fora; fase de liga, semifinais, 3º "
                "lugar e final",
                "o torneio é a \"Guyana Football Federation Super League 2009\" (agosto a 29/11/2009); o rótulo 2009/10 é o da "
                "lista de campeões (GUY1-011)",
                "Seawall United: \"[*] Seawall FC were formerly called Pouderoyen FC\" (nota da tabela): o mesmo clube do "
                "Pouderoyen de 1992 a 1998 (D-99 A; GUY1-001)"],
    "2010": ["sem marca de rebaixado: a Wikipédia en (2010 GFF National Super League) dá Topp XX e Liquid Gold como "
             "rebaixados, mas a tabela da RSSSF não marca; uma fonte contra a outra, fica sem marca até uma 3ª fonte (GUY1-008)"],
    "2012": ["National Football League 2012: o playoff classificatório fica de fora; a página só tem as duas primeiras "
             "rodadas e a tabela final (o \"Top 8\" está sem resultados): a classificação é a tabela publicada"],
    "2013/14": ["Premier League 2013/14: empate decidido nos pênaltis, e o vencedor ganha um ponto a mais; a tabela dá os "
                "empates como \"vencidos/perdidos nos pênaltis\" (\"1/2\"), que viram a soma, e o ponto extra entra no ajuste"],
    "2015/16": ["Elite League 2015/16: League Genesis e League Finale (fases da edição, cada uma com fase de liga, semifinais, "
                "3º lugar e final) e o Championship Playoff entre os dois campeões (Slingerz FC 1-0 Alpha United) decide o "
                "título; a tabela acumulada (sem os playoffs) fica fora da conferência",
                "o Finale é fase de liga (14 rodadas, turno e returno entre os 8), como o Genesis (GUY1-005)"],
    "2016/17": ["Elite League 2016/17: só a fase de liga (o campeão é o 1º da tabela); o \"League Leaders Tournament\" e o "
                "\"Big Four\" (\"not for the championship\") ficam de fora",
                "sem marca de rebaixado: a Wikipédia en (2016-17 GFF Elite League) dá o Topp XX como rebaixado, mas a RSSSF não "
                "marca e diz, na página de 2017/18, \"Topp XX and Monedderlust FC were replaced by ...\"; fica sem marca até uma "
                "3ª fonte (GUY1-008)"],
    "2019": ["artilheiro: Delon Lanferman (Den Amstel), 9 gols, na RSSSF (\"Topscorers\") e na Wikipédia en (GFF Elite League): "
             "duas fontes (D-75; GUY1-007)",
             "GDF 2-1 Victoria Kings (05/04/2019): abandonado no intervalo (\"Victoria Kings withdrew after discovering their "
             "dressing room had been ransacked and money stolen\"); o 2-1 vale na tabela (GUY1-004)"],
}
# observação da edição (edicoes.csv, o que o painel mostra); o importar.py junta a contagem dos clubes com jogos fora da
# classificação nas edições com tabela parcial (GUY1-010)
OBS_EDICAO: dict[str, list[str]] = {
    "1994/95": ["1ª fase em dois grupos (Group A e Group B; a página dá só o topo das tabelas e não diz o grupo de todos os "
                "clubes)"],
    "1995/96": ["1ª fase em dois grupos (Group A e Group B; a página dá só o topo das tabelas e não diz o grupo de todos os "
                "clubes)"],
    "1998": ["\"YSM Beacons\" fica com o Beacons de Bartica (a página da Kashif & Shanghai do mesmo ano diz \"YSM Beacon "
             "(Bartica)\"); dúvida: \"YSM Beacon\" era o nome do Beacon FC de Georgetown até 1992"],
    "2000/01": ["Paradise FC: a RSSSF põe dúvida nos 22 pontos (\"22 (?)\"; a conta V/E/D dá 23); Real Victoria Kings e "
                "Camptown com outra campanha possível na tabela da RSSSF (\"[15 2 5 47?]\")"],
    "2009/10": ["torneio de 2009 (GFF Super League 2009, agosto a novembro); o rótulo 2009/10 é o da lista de campeões"],
    "2010": ["a Wikipédia en dá Topp XX e Liquid Gold como rebaixados; a RSSSF não marca (sem marca até uma 3ª fonte)"],
    "2016/17": ["a Wikipédia en dá o Topp XX como rebaixado; a RSSSF não marca e diz que ele foi substituído (\"replaced\") na "
                "edição seguinte (sem marca até uma 3ª fonte)"],
}
MOTIVO_AJUSTE: dict[tuple[str, str], str] = {
    ("2000/01", "Paradise"): "pontos da tabela com (?) na RSSSF; a conta V/E/D dá 23 (não é punição)",
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
