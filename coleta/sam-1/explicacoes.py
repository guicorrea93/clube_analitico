"""Correções e decisões da coleta de Samoa (sam-1), sempre com o motivo.

- CONSERTA_TEXTO: (página, linha) -> (trecho, troca, motivo): erro de digitação da página corrigido antes da leitura;
- CORRIGE: (página, linha[, mandante, visitante]) -> ({campo: valor}, motivo), ou None para descartar o jogo;
- TERCEIROS: temporada -> (3º colocado, motivo), quando a disputa do 3º lugar não tem placar na página;
- TABELAS_FORA: (página, linha) das tabelas que não são da edição (ou que não servem de conferência);
- EXPLICACOES: temporada -> texto das divergências que ficam (erro da própria página).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}

CORRIGE: dict[tuple, tuple[dict, str] | None] = {
    ("samoa04", 176): ({"gm": 4, "gv": 0, "especial": ""}, "abandonado com 4-0 para o Kiwi; o resultado ficou (a tabela o conta)"),
    ("samoa00", 38): ({"gm": 1, "gv": 1}, "abandonado aos 45' com 1-1"),
    # samoa2017 131 e 132 (abandonados com 1-5 e 0-0): desde a D-261 (29/12/2026) são um jogo só com a continuação de 27/11
    # (D-259, no leitor comum), e as duas linhas saem
}

TERCEIROS: dict[str, tuple[str, str]] = {}

TABELAS_FORA: dict[tuple[str, int], str] = {}

EXPLICACOES: dict[str, str] = {
    "2009/10": "8 jogos do 2º turno estão na página só com o resultado, sem placar (\"bt\", \"lt\", \"drw\"); a tabela os "
               "conta e eles ficam de fora dos jogos",
}
