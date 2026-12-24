"""Correções e explicações da coleta do campeonato de Seicheles, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- OBS_JOGO: observação de um jogo (o motivo do resultado dado): (temporada, "página:linha") -> texto.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 1999: "May 24[?]" (o colchete no lugar errado): o leitor não via a data, e os três jogos de baixo ficavam com a de
    # cima (May 9)
    ("sey99", 65): ("May 24[?]", "[May 24?]", "o colchete no lugar errado (\"May 24[?]\") escondia a data dos três jogos "
                                              "de baixo"),
    # 1999: "[Oct]" (só o mês): o jogo de baixo ficava com a data de cima (Oct 3); fica sem data
    ("sey99", 178): ("[Oct]", "[Oct ?]", "cabeçalho só com o mês (\"[Oct]\"): o jogo de baixo fica sem data"),
    # 2021/22: "Round 4 {Jun 15]" (chave no lugar do colchete)
    ("sey2022", 479): ("{Jun 15]", "[Jun 15]", "chave no lugar do colchete (\"{Jun 15]\")"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2016: "Plaisance  n/p St Michel United" (rodada 12): o 2º W.O. do Plaisance, que foi excluído; a tabela conta o jogo
    # como 0-2 (o Plaisance tem 22 jogos e 51 gols sofridos; o St Michel, 20 jogos)
    ("2016", "sey2016:174"): {"oficial": (0, 2), "motivo": "o Plaisance não compareceu (o 2º W.O., que o excluiu: \"excluded "
                                                           "after second failure to show\"); a tabela conta o jogo como 0-2"},
    # 2008: "St Michel  2-1 Foresters  [later awarded 2-0?]": a tabela da página fecha com o 2-1 (St Michel 77-15,
    # Foresters 29-59); os números "reported" entre colchetes ([77-14], [28-59]) fecham com o 2-0
    ("2008", "sey08:34"): {"oficial": None, "motivo": "a nota diz \"later awarded 2-0?\" (com interrogação), mas a tabela da "
                                                      "página fecha com o 2-1 de campo; só os números \"reported\" da "
                                                      "página ([77-14], [28-59]) fecham com o 2-0"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_WO_COVID = ("resultado dado (W.O.) depois da parada da Covid-19: Saint Michel, Northern Dynamo, Red Star Defence Forces e "
             "Au Cap não voltaram a jogar, e o Victoria City já tinha sido excluído; a RSSSF dá a estes jogos a data "
             "fictícia de 30/06, e eles ficam sem data (decisão do Guilherme, 24/12)")
_WO_COVID_LINHAS = (216, 242, 277, 278, 279, 280, 288, 289, 290, 291, 299, 300, 301, 302, 303, 309, 310, 311, 312, 320,
                    321, 322, 323)
OBS_JOGO: dict[tuple[str, str], str] = {
    **{("2019/20", f"sey2020:{n}"): _WO_COVID for n in _WO_COVID_LINHAS},
}
# jogos que ficam sem data mesmo quando o ogol tem uma (a data da RSSSF é fictícia; a do ogol, a da rodada marcada)
SEM_DATA: set[tuple[str, str]] = {("2019/20", f"sey2020:{n}") for n in _WO_COVID_LINHAS}
# (os jogos em que o ogol troca o mandante e o visitante entram sozinhos no relatório, pelo importar)
EXPLICACOES: dict[str, list[str]] = {
    "1982": ["Campeão Mont Fleuri (time de distrito, \"Mont Fleuri (Victoria)\" na lista da RSSSF): separado do Foresters "
             "(Mont Fleuri) e do Mont Fleuri FC de 2022/23, como a lista da RSSSF conta os títulos (a Wikipédia en liga o "
             "Mont Fleuri ao Foresters; decisão do Guilherme, 24/12)."],
    "1984": ["Campeão Mont Fleuri (time de distrito): separado do Foresters, como em 1982."],
    "1994": ["Classificação: a tabela parcial da página (os 12 primeiros dos 21); o St. Louis e o Red Star empatam com 36 "
             "pontos, e a página põe o St. Louis em 1º (é o campeão da lista)."],
    "1999": ["A tabela do meio da temporada (\"Table:\", só com os pontos) fica de fora; o \"Ascot - St. Michel\" de 3/9 vem "
             "sem resultado e o \"St Louis 2-0 [?]\" de 24/10, sem o adversário: os dois ficam de fora."],
    "2000": ["Divergência que fica (sem terceira fonte: a tabela da Wikipédia fr é a da RSSSF): o Saint Louis e o Ascot "
             "têm, cada um, um gol a mais de pró e um a mais de contra na tabela do que nos jogos; qualquer um dos quatro "
             "jogos entre os dois fecharia a conta com um gol a mais para cada lado. Nenhum placar foi mudado."],
    "2002": ["O Anse Réunion x St Michel do returno foi jogado (4-1), anulado e mandado repetir; a repetição (17/12) não "
             "foi jogada, e a federação deu o título aos dois líderes: os dois jogos entram como não jogados, e a tabela "
             "(St Michel e Anse Réunion com 31 jogos) fecha assim."],
    "2008": ["A página dá a tabela com os gols contados pelos jogos e, entre colchetes, os números \"reported\" ([77-14] do "
             "St Michel, [34-33] do Anse Réunion, [28-59] do Foresters, [23-79] do Plaisance): a classificação é a tabela "
             "da página, que fecha com os jogos."],
    "2009": ["Depois de 14 rodadas, os 4 primeiros jogam o \"Championship Playoff\" e os 4 últimos o \"Relegation Playoff\" "
             "(turno e returno), com os pontos da fase regular divididos por dois; a classificação é a dos dois playoffs, "
             "com esses pontos (o ajuste de pontos das linhas é a metade levada da fase regular). O St Michel protestou "
             "contra a divisão dos pontos (\"claiming regulations state a win should count for 3\"), sem efeito na página."],
    "2010": ["Ninguém caiu (\"as top level was later extended to 10 clubs for 2011, no club was relegated\"): o Saint Roch "
             "United, último, fica sem a situação de rebaixado."],
    "2012": ["O ogol não tem a 3ª rodada da RSSSF (29 a 31/03) e traz, como \"R10\" (7 a 9/06), cinco jogos que a RSSSF "
             "não tem e que repetem confrontos de outras rodadas (La Passe 7-2 Quincy, Saint Michel 3-2 Lightstars, Anse "
             "Réunion 2-1 Northern Dynamo, Côte d'Or 4-0 St. Roch, Saint Louis 2-0 St. Francis): ficam sem par; fica a "
             "RSSSF, cuja tabela fecha com os 90 jogos."],
    "2013": ["O ogol repete a 13ª rodada como 14ª (os mesmos cinco jogos, uma semana depois) e não tem a 14ª rodada da "
             "RSSSF (17 a 19/10): os cinco jogos repetidos ficam sem par."],
    "2019/20": ["O Victoria City foi excluído em dezembro (\"struck off the list of SFF members and excluded from the "
                "league\"), com o resto dos jogos dado 0-2 contra ele; a tabela da página o põe no fim, sem posição "
                "(\"Excluded\"), e ele fica em 12º. Depois da parada da Covid-19, Saint Michel, Northern Dynamo, Red Star "
                "Defence Forces e Au Cap não voltaram, e os jogos que faltavam deles foram dados 0-2 (o Saint Michel x Au "
                "Cap, derrota para os dois); a página os põe na data fictícia de 30/06, e eles ficam sem data (decisão do "
                "Guilherme).",
                "O ogol dá 11-2 no Northern Dynamo x Lightstars de 30/08/2019 (a RSSSF: 0-2; a tabela fecha com o 0-2)."],
    "2020/21": ["Abandonada com 4 rodadas (o Championship Playoff e o Relegation Playoff foram cancelados): a classificação "
                "junta as duas tabelas da interrupção (Mahé e Inner-Island) pela posição no grupo e pelos pontos, sem "
                "campeão nem rebaixados."],
    "2021/22": ["O \"Promotion/Relegation Playoff\" (Mont Fleuri x Real Maldives, no meio dos playoffs de baixo) foi "
                "cancelado e fica de fora; ninguém caiu da 1ª divisão (\"both Real Maldives and PTL Bazar Brothers remained "
                "at top level\", com a seção de Mahé aumentada para 12): o PTL Bazar Brothers fica sem a situação de "
                "rebaixado que a tabela dá.",
                "Classificação: o Championship Playoff (os 3 primeiros de cada grupo) dá do 1º ao 6º; abaixo, os clubes dos "
                "playoffs de baixo (as tabelas deles somam os jogos do grupo) pela posição e pelos pontos."],
    "2022/23": ["O Anse Royale foi desclassificado depois de dois W.O. (\"all matches were awarded 0-2 losses against "
                "them\"), e a página o põe no fim do Mahé Bottom Playoff, sem posição: fica em 7º dele. No Inner-Island "
                "Bottom Playoff, dois jogos do Santos foram adiados e não foram jogados (\"ppd\"), e o Revengers x Santos de "
                "12/01 foi abandonado (3-0) e não repetido: a tabela da página conta 8 e 7 jogos.",
                "Classificação: a National Champions League dá do 1º ao 8º; abaixo, os clubes dos playoffs de baixo (Mahé e "
                "Inner-Island) pela posição e pelos pontos. O Mont Fleuri FC (promovido em 2022) é separado do Mont "
                "Fleuri dos anos 1980 e do Foresters (decisão do Guilherme)."],
}
