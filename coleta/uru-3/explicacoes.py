"""Correções e explicações da coleta do 3º nível uruguaio (uru-3), edição a edição (entram no relatório).

- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- EXTRAS: jogos que a página traz em texto corrido (à mão, com a fonte).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2009/10: o Basáñez foi desclassificado (todos os resultados anulados); a linha de baixo da tabela é o retrospecto dele
    # na hora da desclassificação, não um clube
    ("uru2010", 1451): ("record at disqualification:", "", "retrospecto do Basáñez desclassificado (não é linha da tabela)"),
    ("uru2010", 1669): ("record at disqualification:", "", "retrospecto do Basáñez desclassificado (não é linha da tabela)"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    # 2021: a Segunda Fase começa com os pontos e os gols da Primera Fase (os do Grupo A multiplicados por 10/9): a tabela
    # "at start" e a final dela somam as duas fases, com pontos ajustados, e não fecham com os jogos de uma fase só
    ("2021", "uru2021:1696"): "tabela de início da Segunda Fase (pontos e gols trazidos da Primera Fase, sem jogos)",
    ("2021", "uru2021:1785"): "tabela final da Segunda Fase com os pontos e os gols trazidos da Primera Fase (ajustados)",
}
EXPLICACOES: dict[str, list[str]] = {
    "1996": ["A página da RSSSF começa na 3ª rodada da 1ª fase: faltam as rodadas 1 e 2 (por isso a tabela da 1ª fase tem 1 "
             "ou 2 jogos a mais por clube)."],
    "2021": ["Segunda Fase em turno único com os pontos e os gols trazidos da Primera Fase (os do Grupo A multiplicados por "
             "10/9): as tabelas dela somam as duas fases e ficam fora da conferência."],
    "2026": ["Torneo Inicial (três séries e mata-mata) e Torneo Final (turno único entre os 6 primeiros de cada série): a "
             "última rodada do Torneo Final e o Segundo Ascenso ainda sem resultado na página (D-30); os Repechajes foram "
             "cancelados."],
}
