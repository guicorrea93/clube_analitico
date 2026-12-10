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
