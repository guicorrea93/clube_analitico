"""Correções e explicações da coleta da 2ª divisão boliviana (bol-2), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("bol2025", 1357): ("4.3 der Febrero", "4.3 de Febrero",
                        "\"3 der Febrero\" (erro de digitação): a linha da tabela não era lida (revisão de 23/12, item 3)"),
    ("bol99", 930): ("Second Leg [Dec 15 or 16]", "Second Leg",
                     "a data da volta da promoção é incerta (15 ou 16/12): fica sem data, e não com a da ida"),
    ("bol01", 979): ("", "Promotion Playoff",
                     "a página não põe título antes da promoção contra o Iberoamericana (24/11 e 01/12): sem ele, os dois jogos "
                     "iam para a Final"),
    ("bol03", 1122): ("3.1º de Mayo", "3.Primero de Mayo",
                      "\"3.1º de Mayo\": o número do clube grudado na posição partia a tabela do grupo C em duas"),
    ("bol2021", 913): ("Round 2", "Third Round",
                       "a segunda rodada da Segunda Fase (as llaves da \"Tercera fase\" da Wikipédia) vem só como \"Round 2\""),
    ("bol2023", 1371): ("Gropo B", "Grupo B", "erro de digitação"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2012/13": [
        "Fase de grupos: os jogos são os da Wikipédia (ela tem os 60; a RSSSF, 56). Dois placares divergem entre as fontes, "
        "e a própria RSSSF marca a dúvida: Universitario de Cochabamba x Guabirá, 1-2 na RSSSF (\"[3-1?]\") e 3-1 na "
        "Wikipédia; Ciclón x García Agreda, 2-2 na RSSSF (\"[0-0?]\") e 0-0 na Wikipédia. Fica o da Wikipédia (o placar "
        "que a RSSSF aponta como possível); por isso as quatro linhas da tabela da RSSSF não fecham com os jogos.",
    ],
}
