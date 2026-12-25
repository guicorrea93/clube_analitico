"""Correções e explicações da coleta da 1ª divisão de Granada, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
- NOTAS_JOGO: observação de um jogo lido: (temporada, "página:linha") -> texto (entra na observação do jogo).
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
    # (as datas na linha do título da rodada também: "Round 2 [May 15]"; o ogol dá os 40 jogos em 2021, com os mesmos
    # placares; GRN1-003)
    ("grenada2021", 61): ("[May 15]", "[May 15, 2021]", _ANO_2021),
    ("grenada2021", 68): ("[May 22]", "[May 22, 2021]", _ANO_2021),
    ("grenada2021", 75): ("[May 29]", "[May 29, 2021]", _ANO_2021),
    ("grenada2021", 82): ("[Jun 12]", "[Jun 12, 2021]", _ANO_2021),
    ("grenada2021", 89): ("[Jun 19]", "[Jun 19, 2021]", _ANO_2021),
    ("grenada2021", 107): ("[Jul 24]", "[Jul 24, 2021]", _ANO_2021),
    ("grenada2021", 140): ("[Jul 31]", "[Jul 31, 2021]", _ANO_2021),
    ("grenada2021", 147): ("[Aug 7]", "[Aug 7, 2021]", _ANO_2021),
    # 2014: "[Apr 24]" entre "[Aug 23]" e "[Sep 10]" na rodada 10 (antes do 1º jogo da temporada, 31/05): é 24/08, como o
    # ogol dá aos dois jogos, com os mesmos placares (edição 74995; GRN1-018)
    ("grenada2014", 136): ("[Apr 24]", "[Aug 24]", "erro de digitação da página (o ogol dá 24/08/2014)"),
    # 2016: "[Aug 17?]": o ogol dá 17/08/2016 aos dois jogos (Mount Rich 2-2 Paradise, Chantimelle 1-1 St. John's), com os
    # mesmos placares (GRN1-021)
    ("grenada2016", 60): ("[Aug 17?]", "[Aug 17]", "a data com \"?\" da página é a do ogol (17/08/2016)"),
    ("grenada2016", 89): ("[Aug 17?]", "[Aug 17]", "a data com \"?\" da página é a do ogol (17/08/2016)"),
    # 2013: "[Aug 3?]": o ogol dá 04/08/2013 aos dois jogos da rodada 9, com os mesmos placares (GRN1-021)
    ("grenada2013", 121): ("[Aug 3?]", "[Aug 4]", "a página põe \"Aug 3?\"; o ogol dá 04/08/2013"),
    # 1995: o único resultado conhecido ("Known result [just before Oct 18]"): sem data (pouco antes de 18/10/1995; GRN1-012)
    ("grenada95", 12): ("Known result [just before Oct 18]", "[date unknown]", "resultado sem data (pouco antes de 18/10/1995)"),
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
    "2005": ["St. John's Sports x Hurricanes \"drw\" entra como empate sem placar (\"[0-0?, 1-1?, 2-2?]\"); Springs \"lt\" "
             "Hurricane (vitória sem placar) fica sem gols, e a tabela diverge nos gols do Hurricanes e do Springs",
             "artilheiro: Nigel Bishop (GBSS), 15 gols (RSSSF, \"Topscorers\", e Wikipédia en, GFA Premier League; GRN1-007)"],
    "2014": ["os dois jogos de \"[Apr 24]\" da rodada 10 são de 24/08/2014 (erro de digitação da página; o ogol dá 24/08; "
             "GRN1-018)"],
    "2000": ["Paradise rebaixado (8º e último): em 2001 está na 2ª divisão (grenada01, \"Second Level\": \"3.Paradise\"; "
             "GRN1-001)"],
    "1995": ["o único resultado conhecido (\"Known result [just before Oct 18]\"): Queens Park Rangers 1-0 Eagles Super "
             "Strikers, sem data (GRN1-012)"],
    "2009": ["campeonato abandonado: a página tem 3 jogos"],
    "2010": ["campeonato abandonado (o Paradise ficou com o prêmio do 1º lugar): a classificação é a tabela da página",
             "os últimos jogos são de 22 e 23/01/2011 (\"[Jan 22]\"): a edição vai de 2010 a 2011 (GRN1-011)"],
    "2016": ["sem final: a fase regular completa e a decisão (\"Championship Playoff\") entre os quatro primeiros, que só "
             "dois jogaram; a lista não dá o título a ninguém (D-214: sem título, com a dúvida na observação da edição)",
             "classificação pela D-02 (GRN1-005): números de todos os jogos (a semifinal entra) e a fase alcançada: o Hard Rock, "
             "que venceu a semifinal, em 1º; os outros semifinalistas depois, pelos pontos"],
    "2018/19": ["Eagles Super Strikers x Happy Hill: \"declared void; awarded as a 0-0 loss to both clubs\": fica como "
                "decidido fora de campo, sem gols, e conta derrota para os dois, como a tabela (GRN1-019)"],
    "2019/20": ["campeonato abandonado depois de um jogo; a GFA Club Championship de 2020, que ficou no lugar, fica de fora",
                "a classificação é a \"Table at abandonment\" da página, com os 8 clubes (GRN1-010)"],
    "2021/22": ["três vitórias do Chantimelle foram dadas aos adversários depois da temporada (\"awarded 0-3, originally "
                "...\"); vale a \"Final Table\" da página, e a \"Original Final Table\" fica fora da conferência",
                "as rodadas 1 a 12 (maio a agosto, sem o ano na página) são de 2021, como o ogol dá (GRN1-003)"],
    "2023/24": ["Happy Hill SC e Sunsetters saíram (ou foram excluídos) no meio: os resultados deles no 2º turno foram anulados, "
                "e eles ficam no fim da classificação, sem posição na página",
                "Happy Hill SC rebaixado: em 2024/25 joga a 2ª divisão (grenada2024, \"Division I\": \"8.Happy Hill SC ... [R]\"); "
                "o Sunsetters some sem prova de rebaixamento e fica sem a marca (GRN1-001)"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    # GRN1-001: os rebaixados que a página da temporada não diz e a da temporada seguinte mostra na divisão de baixo
    "2000": ("Paradise", "8º e último; em 2001 está na 2ª divisão (grenada01, \"Second Level\": \"3.Paradise\")"),
    "2023/24": ("Happy Hill", "excluído ou desistiu no meio (\"Happy Hill and Sunsetters both excluded or withdrew\", "
                              "grenada2023); em 2024/25 está na 2ª divisão (grenada2024, \"Division I\": \"8.Happy Hill SC ... [R]\")"),
}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
# observação de jogos lidos: (temporada, "página:linha") -> texto
NOTAS_JOGO: dict[tuple[str, str], str] = {
    ("1995", "grenada95:13"): "sem data: pouco antes de 18/10/1995 (\"Known result [just before Oct 18]\"); a página diz que os "
                              "dois estavam invictos antes do jogo",
    ("2012", "grenada2012:56"): "sem data: a página põe \"[Jul 4?]\" e o ogol dá 17/06/2012 (as fontes divergem; GRN1-021)",
    ("2013", "grenada2013:122"): "data do ogol (04/08/2013); a página põe \"[Aug 3?]\" (GRN1-021)",
    ("2013", "grenada2013:123"): "data do ogol (04/08/2013); a página põe \"[Aug 3?]\" (GRN1-021)",
    ("2016", "grenada2016:61"): "a página põe \"[Aug 17?]\"; o ogol confirma 17/08/2016 (GRN1-021)",
    ("2016", "grenada2016:90"): "a página põe \"[Aug 17?]\"; o ogol confirma 17/08/2016 (GRN1-021)",
    ("2014", "grenada2014:137"): "a página põe \"[Apr 24]\" (erro de digitação); o ogol dá 24/08/2014 (GRN1-018)",
    ("2014", "grenada2014:138"): "a página põe \"[Apr 24]\" (erro de digitação); o ogol dá 24/08/2014 (GRN1-018)",
}
