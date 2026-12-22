"""Correções e explicações da coleta da 1ª divisão do Quênia, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
CORRIGE: dict[tuple[str, str], dict] = {}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    "2003/04": [("Nairobi City Stars", "Kawangware excluído em 11 de novembro, sem jogar (\"Kawangware were excluded on Nov "
                                       "11 after failing to play a match\")"),
                ("Mombasa Heroes", "Cook 'N Lite excluído em meados de janeiro por não ir aos jogos fora (\"Cook 'N Lite "
                                   "were excluded mid-January\"); a tabela da página não conta os jogos dele")],
    "2006/07": [("Kangemi United", "desclassificado, com todos os resultados anulados (\"disqualied; all results "
                                   "annulled\")"),
                ("Mumias Sugar", "dissolvido em junho de 2007, com todos os resultados anulados (\"disbanded; all "
                                 "results annulled\")"),
                ("AFC Leopards", "os jogos da liga paralela (KFF PL) não entram na liga unificada (\"all matches from "
                                 "previous leagues are included in the standings, apart from those involving AFC Leopards "
                                 "and Shabana\")"),
                ("Shabana", "os jogos da liga paralela (KFF PL) não entram na liga unificada")],
    "2019/20": ("Sony Sugar", "expulso por não ir a três jogos, com todos os resultados anulados (\"expelled; all results "
                              "annulled\")"),
    "2020/21": ("Zoo FC", "excluído, com todos os resultados anulados (\"excluded; all results annulled\")"),
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {}
