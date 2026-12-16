"""Correções e explicações da coleta da 1ª divisão de Porto Rico, edição a edição (entram no relatório).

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
}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_BT = ("vitória sem placar (\"bt\", \"beat\"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)")
EXPLICACOES: dict[str, list[str]] = {
    "1957": ["a página p-rico58 (1957/58) tem a tabela final com só jogos e pontos (Caribes FC 8, Arqueros Verdes 7, "
             "Millonarios FC 6, Diablos Rojos 3): não entra; fica o campeão da lista"],
    "1963 Apertura": ["1963 com dois títulos na lista: Apertura (Don Bosco FC) e Clausura (Deportivo Español)"],
    "1998/99": ["Torneo Nacional Superior 1998/99: a página só tem resultados parciais e a tabela incompleta (o topo e o "
                "resto depois de 13 rodadas, só os pontos): fica o campeão (Nacional de Carolina)",
                "\"Atléticos Fraigcomar (Rio Piedras)\" e \"Atléticos (Rio Piedras)\" são dois clubes (Fraigcomar e Atléticos "
                "de Río Piedras); \"Carolina\" nos jogos é o Nacional de Carolina"],
    "1999/00": ["só a tabela final (a página não tem os jogos); 2 pontos por vitória"],
    "2000/01": ["só a tabela final (a página não tem os jogos); a Liga Mayor dissidente da mesma página fica de fora"],
    "2001/02": ["\"Sporting 5-1 Quintana\" na página: a tabela (Quintana sem derrota, 75-12) fecha com o Quintana vencendo "
                "por 5-1 (consertado)"],
    "2005": ["Campeonato Nacional (\"National League Championship 2005\"), da federação: grupos 1 e 2, 3º lugar e final; o "
             "grupo 3 (2º nível) e a Liga Mayor da mesma página ficam de fora",
             "as rodadas 1 e 2 do grupo 2 vêm sem data (\"[inferred]\"): ficam sem data"],
    "2006": ["a Liga Mayor de Fútbol Nacional (LMFN) de 2006 é o Campeonato Nacional da lista (final Fraigcomar 4-1 Quintana)"],
    "2007": ["a Liga Mayor (LMFN; First Level) de 2007 é o Campeonato Nacional da lista (final Fraigcomar 2-1 Atléticos)"],
    "2011": ["a página só tem a tabela da fase de grupos e três jogos do mata-mata: a classificação é a tabela, com o campeão "
             "(Leones FC, de Ponce) no topo"],
    "2012": ["só a tabela final (a página não tem os jogos)"],
    "2013": ["Caguas Criollos 3-0 Atlético Levittown \"[probably awarded; originally reported 0-0]\": vale o 3-0 dado fora de "
             "campo, como a tabela conta"],
    "2014": ["Fenix SC x Universitarios FC \"n/p [awarded 0-0]\": empate dado fora de campo (a tabela conta o jogo)",
             "PR United: a tabela dá 20 gols pró e os jogos 23 (a vitória sobre o Universitarios, \"possibly by award\", "
             "entra como 3-0 dado; a tabela não conta os gols)"],
    "2016": ["Puerto Rico Soccer League 2016: Apertura e Clausura (só as tabelas na página) e a final entre os campeões "
             "(Metropolitan FA 2-2 Bayamón FC, 3-1 nos pênaltis)"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
