"""Correções e explicações da coleta do 3º nível colombiano (col-3, Categoría Primera C), edição a edição (entram no
relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- TABELAS_SEM_GOLS: tabelas da RSSSF sem as colunas de gols ("1.Once Caldas  3  3  0  0  9"), que o leitor comum não lê e
  que dão a classificação da edição: temporada -> [(página, linha inicial, linha final, rótulo)], na ordem da
  classificação (a fase final primeiro; os clubes já listados não se repetem).
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).

O explicacoes.py foi copiado da col-2 na coleta (16/12/2026) e trazia as correções e explicações da Primera B (parecer da
revisão de 23/12/2026, item 8, e COL3-008): saíram; ficam só as da Primera C.
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
TABELAS_SEM_GOLS: dict[str, list[tuple[str, int, int, str]]] = {
    # COL3-007: "División C Final Tournament (in Manizales)", os 4 clubes do torneio final
    "2003": [("col03", 1349, 1360, "torneio final (em Manizales)")],
    # COL3-006: a tabela final do "Championship Playoff" (em Barranquilla) e, abaixo, os eliminados do grupo A (tabela final
    # dele, 5 jogos por clube); os do grupo B ficam de fora: a página só tem a tabela parcial de 28/08 (sem os jogos de
    # vários clubes)
    "2007": [("col07", 1786, 1793, "quadrangular final (em Barranquilla)"), ("col07", 1750, 1760, "grupo A")],
}
EXPLICACOES: dict[str, list[str]] = {
    "2000": ["A página da RSSSF (col00) foi feita antes do fim do torneio: só a 1ª rodada do grupo A da semifinal (2 jogos) e a "
             "nota \"Chicó FC (Bogotá) were champions of 3rd level 2000\". Pela D-205 B (23/12/2026) o campeão é o El Cerrito "
             "(Wikipédia em espanhol; subiu à Primera B 2001), sem vice e sem classificação; os 2 jogos ficam na lista."],
    "2003": ["Classificação pela tabela do torneio final da RSSSF (col03), que não tem gols: só jogos, vitórias, empates, "
             "derrotas e pontos (COL3-007)."],
    "2007": ["Classificação: os 4 do quadrangular final pela tabela final dele e os 4 eliminados do grupo A pela tabela final "
             "do grupo (tabelas sem gols da RSSSF, col07; COL3-006). O grupo B só tem uma tabela parcial (28/08): Sampdoria "
             "Puerto Boyacá, La Equidad e Millonarios ficam de fora. Dos 6 jogos do quadrangular final, a página só tem os "
             "placares da 3ª rodada."],
}
