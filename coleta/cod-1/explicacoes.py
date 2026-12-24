"""Correções e explicações da coleta do campeonato nacional da RD Congo, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha" ou "ogol:<id>").
- ANULA_CLUBE: clube que desistiu ou foi excluído no meio do campeonato (jogos anulados): (clube, motivo) ou lista.
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
_NOTA = "nota sobre resultados dados lida como jogo"
CORRIGE: dict[tuple[str, str], dict] = {
    **{("2013", f"zaire2013:{n}"): {"descartar": True, "motivo": _NOTA + " (\"TC Elima had all 13 matches awarded 0-3 "
                                    "losses against them\")"} for n in (44, 256)},
    **{("2023/24", f"zaire2024:{n}"): {"descartar": True, "motivo": _NOTA} for n in (325, 430)},
    # notas da página entre colchetes, em várias linhas, logo abaixo do jogo: o leitor as tomava pelos autores dos gols
    # (gols_texto); a nota vai inteira para a observação (RC5-080, reconferência de 16/12)
    ("2001", "zaire01:163"): {"gols_texto": "", "motivo": "a nota da página (linhas 164 a 172) estava como autores dos gols",
                              "nota": "the match was originally scheduled for Oct 14, but DCMP had asked for it to be "
                                      "postponed (without sending Lupopo a copy of the request); LINAFOOT (national league) "
                                      "granted the postponement but sent match officials to Lubumbashi for the match on Oct "
                                      "14, who then noted that DCMP did not show; LINAFOOT set a new date of Oct 18 but were "
                                      "overruled by the Fécofa (national FA), who disqualified DCMP based on the reports "
                                      "(i.e. DCMP not showing) of the match officials of LINAFOOT in spite of the latter "
                                      "organisation having granted a postponement; Fécofa suspended the LINAFOOT "
                                      "organisation committee upon which the vice-president of LINAFOOT has appealed to the "
                                      "sports minister"},
    ("2007/08", "zaire08:121"): {"gols_texto": "", "nota": "stade Lumumba, Kindu; match cancelled; both clubs progress to "
                                                           "second stage (qualifying round)",
                                 "motivo": "a nota da página estava como autores dos gols"},
    ("2007/08", "zaire08:135"): {"gols_texto": "", "nota": "stade de la Kenya, Lubumbashi; match cancelled; both clubs "
                                                           "progress to second stage (qualifying round)",
                                 "motivo": "a nota da página estava como autores dos gols"},
    ("2023/24", "zaire2024:378"): {"gols_texto": "",
                                   "nota": "awarded 0-3; abandoned at 1-2 in 87'; match initially stopped by referee after "
                                           "87' due to error in time keeping; after some minutes he wanted to restart the "
                                           "match for the remaining time but Rangers refused to continue",
                                   "motivo": "a nota da página (linhas 379 a 381) estava como autores dos gols"},
    # 2006/07: nota em duas colunas ao lado dos autores ("Kabasha awd V. Club [awarded 0-3; originally 2-1," / "[Taddi
    # Amisi 45, Djuma 55;  Kabasha fielded ineligible" / " Kabengele 34]  player Ikuku Ajiribonda]"): o autor do gol do Vita
    # (Kabengele 34) ia para a observação (RC5-122)
    ("2006/07", "zaire07:288"): {"gols_texto": "Taddi Amisi 45, Djuma 55; Kabengele 34",
                                 "nota": "awarded 0-3; originally 2-1, Kabasha fielded ineligible player Ikuku Ajiribonda",
                                 "motivo": "nota em duas colunas: o autor Kabengele 34 (da coluna da esquerda) estava na "
                                           "observação (RC5-122)"},
    # 2006/07: o mesmo jogo não jogado duas vezes ("Kabasha n/p DCMP" em 12/08 e, de novo, "[Oct 3, in Lukala, closed
    # doors]"); a nota em duas colunas perdia o meio e a 2ª linha ficava com a data de 12/08 (RC5-124)
    ("2006/07", "zaire07:343"): {"nota": "DCMP were late for the match in Aug 12 due to a delay with their flight; Kabasha "
                                         "refused to play on Aug 13",
                                 "motivo": "nota em duas colunas: o meio da nota (\"to a delay with their flight; Kabasha\") "
                                           "estava perdido (RC5-124)"},
    ("2006/07", "zaire07:345"): {"data": "2007-10-03",
                                 "nota": "remarcado para 3/10/2007, em Lukala, com portões fechados; de novo não jogado",
                                 "motivo": "o jogo remarcado é de 3/10/2007 (\"[Oct 3, in Lukala, closed doors]\", na coluna "
                                           "da esquerda, entre as duas linhas do jogo); estava com a data de 12/08 (RC5-124)"},
    ("2013", "zaire2013:79"): {"esp": "awd", "gm": None, "gv": None, "nota": "derrota dada aos dois; 2-2 em campo",
                               "motivo": "\"awarded 0-3 against both, originally 2-2\": derrota para os dois (o leitor "
                               "tinha lido vitória do TC Elima)"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2020/21", "zaire2021:455"): ("tabela de 30/06/2021, antes de o CAS anular os três resultados dados contra o AS Vita "
                                   "Club (8/10/2021)"),
    ("2020/21", "zaire2021:507"): "tabela publicada pela LINAFOOT em junho de 2022, que a RSSSF aponta como errada",
}
EXPLICACOES: dict[str, list[str]] = {
    "2013": ["O TC Elima perdeu no tribunal os 13 jogos (\"had all 13 matches awarded 0-3 losses against them\"); um "
             "deles foi derrota dada aos dois (TP Molunge x TC Elima). As linhas do OC Muungano e do DC Virunga não fecham "
             "com os jogos contra o Elima (a página não diz o motivo)."],
    "2020/21": ["O CAS anulou em 8/10/2021 os três resultados dados contra o AS Vita Club (3-0 para os adversários): vale "
                "o placar de campo, e a classificação é a tabela final depois da decisão (o Vita campeão, invicto)."],
}

# divergências de campeão com a lista da Wikipédia (2ª fonte, NGA1-003): fica a RSSSF
EXPLICACOES.setdefault('1987', []).append('A Wikipédia dá o TP Mazembe campeão; a RSSSF traz a final, DC Motema Pembe 1-0 e 4-0 TP Mazembe. Fica a RSSSF.')
EXPLICACOES.setdefault('1994', []).append('A Wikipédia dá o DC Motema Pembe campeão; a RSSSF traz a final, AS Vita Club 1-2 e 4-2 SM Sanga Balende. Fica a RSSSF.')
EXPLICACOES.setdefault("1971", []).append(
    "Vice: FC Renaissance de Kananga (hoje Tshipepele), como a lista e a página da temporada da RSSSF (zaire71: \"NB: "
    "Renaissance later renamed Tshipepele\"). A Wikipédia fr (palmarès da Coupe du Congo) escreve \"FC Renaissance "
    "(Kisangani)\"; sem 3ª fonte, fica a RSSSF (COD1-007).")
