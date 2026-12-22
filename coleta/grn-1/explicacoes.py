"""Correções e explicações da coleta da 1ª divisão de Granada, edição a edição (entram no relatório).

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
# 2021/22: as rodadas 1 a 12 (maio a agosto, sem o ano na página) vêm antes das datas de fevereiro de 2022: são de 2021 (o
# leitor punha 2022)
_ANO_2021 = "data sem o ano, antes das de 2022 na página"
# 1999: os blocos de data das rodadas ("[Jul 11-13]", "[Mid-July]", "[remaining match first 9 rounds]", "[Aug - Sep 5]") juntam
# várias rodadas: os jogos ficam sem data (cada clube tinha até 5 jogos no mesmo dia)
_BLOCO = "bloco de várias rodadas numa data só"
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("grenada2021", 52): ("[May 8]", "[May 8, 2021]", _ANO_2021),
    ("grenada2021", 54): ("[Jun 29]", "[Jun 29, 2021]", _ANO_2021),
    ("grenada2021", 56): ("[Jul 14]", "[Jul 14, 2021]", _ANO_2021),
    ("grenada2021", 99): ("[Jul 10]", "[Jul 10, 2021]", _ANO_2021),
    ("grenada2021", 104): ("[Jul 21]", "[Jul 21, 2021]", _ANO_2021),
    ("grenada2021", 115): ("[Jul 27]", "[Jul 27, 2021]", _ANO_2021),
    ("grenada2021", 118): ("[Jul 28]", "[Jul 28, 2021]", _ANO_2021),
    ("grenada2021", 155): ("[Aug 14]", "[Aug 14, 2021]", _ANO_2021),
    ("grenada2021", 160): ("[Aug 17]", "[Aug 17, 2021]", _ANO_2021),
    ("grenada99", 27): ("[Jul 11-13]", "[date unknown]", _BLOCO),
    ("grenada99", 36): ("[Mid-July]", "[date unknown]", _BLOCO),
    ("grenada99", 50): ("[remaining match first 9 rounds]", "[date unknown]", _BLOCO),
    ("grenada99", 59): ("[Aug - Sep 5]", "[date unknown]", _BLOCO),
}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2002", "grenada02:28"): "tabela depois da 1ª rodada: não é a classificação",
    ("2021/22", "grenada2021:220"): "a \"Original Final Table\", de antes de três vitórias do Chantimelle serem dadas aos "
                                    "adversários (a \"Final Table\" da página, a de depois, é a que vale)",
}
EXPLICACOES: dict[str, list[str]] = {
    "1986": ["só a tabela final da página (grenada86, da \"The Grenadian Voice\" de 1987), com os nomes como a fonte dá; 2 "
             "pontos por vitória"],
    "1998": ["a página só tem a final da Heineken League (Fontenoy United 3-2 St. Andrew's Football League)"],
    "1999": ["a página tem a tabela (16 ou 17 jogos dos 18) e parte dos jogos; o campeão da lista, \"St. Andrews Football "
             "League\", é o clube SAFL (\"Cable Vision SAFL won the championship\")"],
    "2001": ["só a tabela final da página (grenada01), sem os jogos"],
    "2002": ["a página tem só a 1ª rodada e o campeão (Queens Park Rangers)"],
    "2004": ["campeonato abandonado: a página tem poucos jogos e uma tabela do começo"],
    "2005": ["Hurricanes x St. John's Sports \"drw\" (empate sem placar) e Springs \"lt\" Hurricane (vitória sem placar): "
             "o empate fica de fora, e a tabela diverge do Hurricanes, do St. John's Sports e do Springs"],
    "2009": ["campeonato abandonado: a página tem 3 jogos"],
    "2010": ["campeonato abandonado (o Paradise ficou com o prêmio do 1º lugar): a classificação é a tabela da página"],
    "2016": ["sem final: a fase regular completa e a decisão (\"Championship Playoff\") entre os quatro primeiros, que só "
             "dois jogaram; a lista não dá o título a ninguém"],
    "2018/19": ["Eagles Super Strikers x Happy Hill: \"declared void; awarded as a 0-0 loss to both clubs\": fica como "
                "decidido fora de campo, 0-0 (como no plano 2.2), e a tabela, que conta derrota para os dois, diverge em um "
                "empate dos dois clubes"],
    "2019/20": ["campeonato abandonado depois de um jogo; a GFA Club Championship de 2020, que ficou no lugar, fica de fora"],
    "2021/22": ["três vitórias do Chantimelle foram dadas aos adversários depois da temporada (\"awarded 0-3, originally "
                "...\"); vale a \"Final Table\" da página, e a \"Original Final Table\" fica fora da conferência"],
    "2023/24": ["Happy Hill SC e Sunsetters saíram (ou foram excluídos) no meio: os resultados deles no 2º turno foram anulados, "
                "e eles ficam no fim da classificação, sem posição na página"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
