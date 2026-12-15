"""Correções e explicações da coleta da 1ª divisão do Mali, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha" ou "ogol:<id>").
- ANULA_CLUBE: clube que desistiu ou foi excluído no meio do campeonato (jogos anulados): (clube, motivo) ou lista.
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("mali05", 295): ("Débo            1t  Sigui", "Débo            l-w Sigui",
                      "\"1t\" é \"lt\" (derrota do Débo, sem placar), erro de digitação; a tabela conta a vitória do Sigui"),
}
_BOICOTE_2002 = ("\"apart from Nianan, none of the teams showed ... All clubs were awarded a loss\" (boicote por apoio da "
                 "federação): derrota para os dois")
CORRIGE: dict[tuple[str, str], dict] = {
    **{("2002", f"mali02:{n}"): {"esp": "awd", "gm": None, "gv": None, "nota": "derrota dada aos dois (boicote dos clubes)",
                                 "motivo": _BOICOTE_2002} for n in (75, 76, 78, 79, 82, 83)},
    **{("2009/10", f"mali2010:{n}"): {"esp": "awd", "gm": None, "gv": None, "nota": "derrota dada aos dois",
                                      "motivo": "\"awarded 0-2 against both\" (\"5 matches in round 14 were awarded 0-2 "
                                                "losses against both clubs\"): derrota para os dois (o leitor tinha lido "
                                                "vitória do visitante)"} for n in (246, 249, 250, 253, 255)},
    **{("2005", f"mali05:{n}"): {"esp": "wo_v", "gm": None, "gv": None, "nota": "vitória dada ao Commune II, sem gols",
                                 "motivo": "\"0-0 awarded; originally 1-0\": a tabela conta vitória do Commune II (é o 0-0 "
                                           "de vitória dada, como o \"awarded 0-0 win to\" das outras páginas), não empate"}
       for n in (91, 112)},
    ("2002", "mali02:80"): {"esp": "wo_v", "gm": None, "gv": None, "nota": "o Sigui não compareceu; vitória dada ao Nianan",
                            "motivo": "o Nianan foi a Kayes e não houve jogo; a tabela conta a vitória do Nianan, sem gols"},
}
# clube que desistiu ou foi excluído: (clube, motivo), ou uma lista deles
_DESQ_2015 = ("desclassificado no meio do campeonato, com todos os jogos anulados (\"disqualified and all their "
              "matches were annulled\"); rebaixado à força e readmitido no início de 2016")
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    "2014/15": [(c, _DESQ_2015) for c in ("Djoliba AC", "CO Bamako", "Centre Salif Keita", "AS Avenir de Tombouctou")],
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2000/01": ["Faltam as rodadas 2 a 4 (\"Rounds 2-4 missing\") e parte dos resultados; a classificação é a tabela "
                "final da página. Na rodada 5, \"CESFA 0-1 Nianan\" tem um clube que não existe na tabela (erro de "
                "digitação sem como saber qual): o jogo fica de fora."],
    "2002": ["Na rodada 4 os clubes boicotaram (pediam apoio de 10 milhões de FCFA cada à federação): todos levaram "
             "derrota, menos o Nianan, que foi a Kayes e ganhou os pontos do Sigui. A página traz os jogos como \"n/p\"; "
             "no pacote são derrota para os dois (e vitória do Nianan, sem gols)."],
    "2009/10": ["Na rodada 14 só o Onze Créateurs, o USFAS e o Djoliba não boicotaram: os outros cinco jogos foram dados "
                "como derrota para os dois (\"awarded 0-2 losses against both clubs\"). A tabela conta os 2 gols sofridos "
                "de cada lado; o pacote, sem placar, não conta gols nesses jogos (as linhas de gols sofridos dos dez "
                "clubes ficam com 2 a menos). O AS Police x ASKO da rodada 21 está como \"drw\" (empate sem placar) e "
                "entra como empate sem placar (resultado especial \"emp\", RC5-084)."],
}
