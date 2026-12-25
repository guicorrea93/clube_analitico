"""Correções e explicações da coleta da 1ª divisão de Porto Rico, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
- SOMA_TABELAS: edição com só as tabelas dos torneios do ano: a classificação é a soma delas (D-02/D-74).
- GOLS_FORA: edição cuja tabela publicada traz gols errados: a classificação fica sem gols pró e contra.
- OBS_JOGO: observação a mais num jogo: (temporada, "página:linha") -> texto.
- OBS_EDICAO: observação a mais na edição (entra no edicoes.csv): temporada -> texto.
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2001/02: "Sporting 5-1 Quintana", mas a tabela (Quintana sem derrota, 75-12; Sporting 67-13) fecha com o Quintana
    # vencendo por 5-1: o placar fica do lado do Quintana
    ("p-rico02", 48): ("Sporting        5-1     Quintana", "Sporting        1-5     Quintana",
                       "placar invertido (a tabela: Quintana sem derrota)"),
    # 2013: "3-0 [probably awarded; originally reported 0-0]": vale o 3-0 dado fora de campo (a tabela o conta)
    ("p-rico2013", 130): ("3-0 Atlético Levittown    [probably awarded; originally reported 0-0]",
                          "awd Atlético Levittown    [awarded 3-0; probably awarded; originally reported 0-0]",
                          "vitória dada fora de campo (a tabela conta o 3-0)"),
    # 2014: "n/p [awarded 0-0]": empate dado fora de campo (a tabela conta o jogo como empate)
    ("p-rico2014", 93): ("Fenix SC              n/p Universitarios FC", "Fenix SC              awd Universitarios FC",
                         "empate dado fora de campo (a tabela conta o jogo)"),
    # 2005: as rodadas 1 e 2 do grupo 2 vêm sem data ("[inferred]") e herdavam a da 4ª rodada do grupo 1 (27/11)
    ("p-rico05", 204): ("Rounds 1-2 [inferred]", "Rounds 1-2 [date unknown]", "rodadas sem data"),
    # 2005: "Round 1 [Oct 23; inferred]" do grupo 1: data deduzida pela RSSSF, não publicada; fica sem data, como o grupo 2
    # (PUR1-010)
    ("p-rico05", 179): ("Round 1 [Oct 23; inferred]", "Round 1 [date unknown]", "data inferida, não publicada"),
    # 2023 Clausura: o "Round 1" do "Playoff Stage" (3º x 6º e 4º x 5º; os vencedores vão à semifinal com o 1º e o 2º) é
    # mata-mata, não fase de liga (PUR1-012)
    ("p-rico2023", 172): ("Round 1 [May 20]", "Quarterfinals [May 20]", "1ª fase dos playoffs (mata-mata)"),
    # 2025 Apertura: o mando dos dois Edusoccer x San Juan FC está trocado na página; o transfermarkt dá os dois ao contrário e
    # o ogol dá o de 04/10 ao Edusoccer; placar igual nas três fontes (PUR1-011)
    ("p-rico2026", 38): ("DS Edusoccer        2-2 San Juan", "San Juan            2-2 DS Edusoccer",
                         "mando trocado (transfermarkt: San Juan FC em casa)"),
    ("p-rico2026", 119): ("San Juan            2-3 DS Edusoccer", "DS Edusoccer        3-2 San Juan",
                          "mando trocado (transfermarkt e ogol: Edusoccer em casa)"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # RC5-205: a rodada 1 do grupo 1 fica sem data (PUR1-010), mas com a data que a página deduz na observação
    **{("2005", f"p-rico05:{k}"): {"extra": {"obs": "data provável 23/10/2005 (a página: \"[Oct 23; inferred]\")"},
                                   "motivo": "data deduzida pela RSSSF, não publicada (RC5-205)"} for k in (180, 181)},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_BT = ("vitória sem placar (\"bt\", \"beat\"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)")
EXPLICACOES: dict[str, list[str]] = {
    "1957": ["a página p-rico58 (1957/58) tem a tabela final com só jogos e pontos (Caribes FC 8, Arqueros Verdes 7, "
             "Millonarios FC 6, Diablos Rojos 3): não entra; fica o campeão da lista"],
    "1963 Apertura": ["1963 com dois títulos na lista: Apertura (Don Bosco FC) e Clausura (Deportivo Español)"],
    "1982": ["a lista da RSSSF diz \"not known\": o campeão (Brujos de Guayama, o Guayama FC) é do futbolboricua e da "
             "Wikipédia en (D-118 A, PUR1-002)"],
    "1990": ["a lista da RSSSF não tem o ano: o campeão (Guayama Cruz Azul, o Guayama FC) é do futbolboricua e das Wikipédias "
             "en e es (D-118 A, PUR1-002)"],
    "1994": ["as Wikipédias en e es dão também um \"Rafael Santiago\" campeão (es: 1993-94), que o futbolboricua não tem: "
             "fica o Don Bosco da lista da RSSSF (D-118 A)"],
    "1998/99": ["Torneo Nacional Superior 1998/99: a página só tem resultados parciais e a tabela incompleta (o topo e o "
                "resto depois de 13 rodadas, só os pontos): a classificação é o campeão (Nacional de Carolina, 36 pontos) e o "
                "vice (Academia Quintana, 33), o topo da tabela final (PUR1-007); os outros 7, só com os pontos de 13 "
                "rodadas, ficam fora (D-38)",
                "3 pontos por vitória: com 9 clubes em turno e returno (16 jogos), os 36 pontos do Nacional não cabem com 2 "
                "(o máximo seria 32; PUR1-007)",
                "\"Atléticos Fraigcomar (Rio Piedras)\" e \"Atléticos (Rio Piedras)\" são dois clubes (Fraigcomar e Atléticos "
                "de Río Piedras); \"Carolina\" nos jogos é o Nacional de Carolina"],
    "1999/00": ["só a tabela final (a página não tem os jogos); 2 pontos por vitória",
                "a tabela da página não fecha (gols pró 276 x contra 286; \"NB: 18 more losses than wins, overall GD -10\"): "
                "fica como publicada"],
    "2000/01": ["só a tabela final (a página não tem os jogos); a Liga Mayor dissidente da mesma página fica de fora",
                "os gols pró e contra da tabela repetem, linha a linha, os de 1999/00 (55-8, 31-19, 30-21...), e a página "
                "avisa \"goal differences obviously incorrect for bottom 3 clubs\": a classificação fica sem os gols; a "
                "tabela publicada guarda o que a página escreve (PUR1-009)"],
    "2001/02": ["\"Sporting 5-1 Quintana\" na página: a tabela (Quintana sem derrota, 75-12) fecha com o Quintana vencendo "
                "por 5-1 (consertado)"],
    "2005": ["Campeonato Nacional (\"National League Championship 2005\"), da federação: grupos 1 e 2, 3º lugar e final; o "
             "grupo 3 (2º nível) e a Liga Mayor da mesma página ficam de fora",
             "as rodadas 1 e 2 do grupo 2 vêm juntas e sem data (\"Rounds 1-2 [inferred]\"): ficam sem data e sem rodada; a "
             "rodada 1 do grupo 1 (\"[Oct 23; inferred]\", data deduzida) fica sem data (PUR1-010)"],
    "2010": ["Supercopa DirecTV 2010, a temporada 2010 da Puerto Rico Soccer League (Wikipédias en e es; D-117 A, PUR1-001): "
             "grupos A e B (ida e volta), semifinais de ida e volta, 3º lugar e final (River Plate 1-0 e 2-0 Puerto Rico "
             "Islanders); a lista da RSSSF dá o campeão na linha da PRSL e a final no bloco da Supercopa DirecTV",
             "Puerto Rico Islanders (o clube da USL, de Bayamón) e Fajardo FC entram como clubes novos; Fajardo FC e Atlético "
             "Fajardo (2016) ficam separados (nenhuma fonte liga os dois)"],
    "2006": ["a Liga Mayor de Fútbol Nacional (LMFN) de 2006 é o Campeonato Nacional da lista (final Fraigcomar 4-1 Quintana)"],
    "2007": ["a Liga Mayor (LMFN; First Level) de 2007 é o Campeonato Nacional da lista (final Fraigcomar 2-1 Atléticos)"],
    "2011": ["a página só tem a tabela da fase de grupos e três jogos do mata-mata: a classificação é a tabela, com o campeão "
             "(Leones FC, de Ponce) no topo",
             "mata-mata em playoff de Page: \"Match Against Fourth Place\" (3º x 4º) como quartas de final e \"Match Against "
             "Third Place\" (o vencedor x 2º) como semifinal; a final com o 1º (PUR1-012)"],
    "2012": ["só a tabela final (a página não tem os jogos)"],
    "2013": ["Caguas Criollos 3-0 Atlético Levittown \"[probably awarded; originally reported 0-0]\": vale o 3-0 dado fora de "
             "campo, como a tabela conta"],
    "2014": ["Fenix SC x Universitarios FC \"n/p [awarded 0-0]\": empate dado fora de campo (a tabela conta o jogo)",
             "PR United: a tabela dá 20 gols pró e os jogos 23 (a vitória sobre o Universitarios, \"possibly by award\", "
             "entra como 3-0 dado; a tabela não conta os gols)",
             "o \"FC Leones (Ponce)\" (7º) fica no Leones FC de Ponce, pela cidade que a RSSSF dá; a Wikipédia en (2014 Liga "
             "Nacional) liga o mesmo time, com os mesmos números (4-3-4, 23-18), ao Leones de Maunabo; sem 3ª fonte (PUR1-019)"],
    "2016": ["Puerto Rico Soccer League 2016: Apertura e Clausura (só as tabelas na página) e a final entre os campeões "
             "(Metropolitan FA 2-2 Bayamón FC, 3-1 nos pênaltis)",
             "classificação com os 14 clubes (D-02/D-74, PUR1-008): campeão e vice no topo e os outros pela soma das duas "
             "tabelas publicadas (pontos, saldo, gols pró); a do Apertura não fecha (\"one more win than loss\"); a "
             "Wikipédia en dá no Clausura Mayagüez 5-0-5 24-27 e Ballista 0-1-8 8-37 (a RSSSF: 6-0-4 30-30 e 0-1-9 8-40): "
             "fica a RSSSF"],
    "2023 Clausura": ["o \"Round 1\" do \"Playoff Stage\" (Puerto Rico Sol 5-1 Caguas Sporting, Don Bosco 3-2 Mayagüez) é "
                      "mata-mata: quartas de final (PUR1-012)"],
    "2023 Apertura": ["o \"Guaynabo\" da página é o Guaynabo Gol (Wikipédia en 2023-24: \"Guaynabo Gol SC\"; o ogol dá os 7 "
                      "jogos ao Guaynabo Gol); o Guaynabo FC só entra no Clausura 2024 (D-122 A, PUR1-006)"],
    "2024 Apertura": ["a lista da RSSSF escreve \"2024\": é o Apertura 2024 da temporada 2024-25 (Wikipédia en, futbolboricua, "
                      "transfermarkt PRA1 24/25; PUR1-014)"],
    "2025 Clausura": ["a lista da RSSSF escreve \"2025\": é o Clausura 2025 da temporada 2024-25, sem playoffs (Wikipédia en: "
                      "\"No playoff tournament was played, Metropolitan FA was named champions of the Clausura season\"; "
                      "PUR1-014)"],
    "2025 Apertura": ["DS Edusoccer x San Juan FC: o mando dos dois jogos (10/08 e 04/10) está trocado na página; vale o do "
                      "transfermarkt (e do ogol, no de 04/10), com o placar igual (PUR1-011)"],
    "2026 Apertura": ["Caguas Sporting FC 5-0 Academia Quintana (28/10/2026, \"awarded 5-0, originally 2-3\"): fica o 5-0 da "
                      "página, que a tabela conta; o transfermarkt dá 3-0 e a Wikipédia en o placar de campo 2-3; conferir "
                      "quando a federação publicar (PUR1-018)"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
# 2016: só as tabelas do Apertura e do Clausura (e a final): a classificação é a soma delas (PUR1-008)
SOMA_TABELAS: dict[str, str] = {"2016": "soma das tabelas publicadas do Apertura e do Clausura"}
# 2000/01: os gols da tabela são os de 1999/00, posição a posição, e a página avisa que estão errados (PUR1-009)
GOLS_FORA: dict[str, str] = {
    "2000/01": "gols pró e contra fora: a tabela da RSSSF repete os de 1999/00 e avisa \"goal differences obviously "
               "incorrect\" (PUR1-009)",
}
OBS_JOGO: dict[tuple[str, str], str] = {
    ("2026 Apertura", "p-rico2026b:154"): "o transfermarkt dá 3-0 e a Wikipédia en o placar de campo 2-3; fica o 5-0 da página, "
                                          "que a tabela conta (PUR1-018)",
}
OBS_EDICAO: dict[str, str] = {
    "2014": "o \"FC Leones (Ponce)\" fica no Leones FC de Ponce pela cidade da RSSSF; a Wikipédia en liga o mesmo time ao "
            "Leones de Maunabo (PUR1-019)",
    "2000/01": GOLS_FORA["2000/01"],
    "2016": "classificação: campeão e vice da final e os outros pela soma das tabelas do Apertura e do Clausura (PUR1-008)",
}
