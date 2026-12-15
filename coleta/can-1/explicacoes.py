"""Correções e explicações da coleta da 1ª divisão do Canadá, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
# CAN1-004: na página do CSL (colunas G W T L) empates e derrotas trocados, e uma vitória a menos; os números da Wikipédia en
# (temporadas 1987, 1988 e 1990 do CSL; texto em data/coleta/can-1/wiki/) fecham com os pontos publicados, sem ajuste
_CSL = "V/E/D como a Wikipédia en (fecham com os pontos publicados): "
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("csl", 39): ("20   6   6   8", "20   6   8   6", _CSL + "Toronto Blizzard 1987, 6-8-6"),
    ("csl", 45): ("20   7   7   6", "20   7   6   7", _CSL + "Edmonton Brickmen 1987, 7-6-7"),
    ("csl", 62): ("28   7  13   7", "28   8  13   7", _CSL + "Toronto Blizzard 1988, 8-13-7"),
    ("csl", 128): ("26  17   3   6", "26  17   6   3", _CSL + "Vancouver 86ers 1990, 17-6-3"),
    ("csl", 130): ("26   7  11   8", "26   7   8  11", _CSL + "Winnipeg Fury 1990, 7-8-11"),
    ("csl", 131): ("26   6  14   6", "26   6   6  14", _CSL + "Edmonton Brick Men 1990, 6-6-14"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    # CAN1-007: 3ª fonte, as páginas de temporada dos clubes na Wikipédia en (data local; data/coleta/can-1/wiki/clube_2026_*)
    "2026": ["28 jogos com a data local das páginas de temporada dos clubes na Wikipédia en (Atlético Ottawa, Forge, HFX "
             "Wanderers e Vancouver FC), um dia antes da do ogol (fuso: jogo da noite cai no dia seguinte), entre eles os 4 em que "
             "o transfermarkt dá 2 dias antes do ogol: Vancouver FC x HFX Wanderers 04/04, Vancouver FC x Forge 12/04, Inter "
             "Toronto x Atlético Ottawa 01/05 e Forge x Vancouver FC 07/08; HFX Wanderers x Forge (0-0) fica 02/08, do ogol: a "
             "página do HFX dá 02/08 e a do Forge 03/08 (CAN1-007)"],
}

# artilheiro da CPL pela lista de cada temporada na Wikipédia en ("Top scorers", com a fonte canpl.ca; texto em
# data/coleta/can-1/wiki/); as páginas da RSSSF não têm os autores (CAN1-006): (jogador, clube, gols)
ARTILHEIROS_CPL: dict[str, list[tuple[str, str, int]]] = {
    "2019": [("Tristan Borges", "Forge FC", 13)],
    "2020": [("Akeem Garcia", "HFX Wanderers", 6)],
    "2021": [("João Morelli", "HFX Wanderers", 14)],
    "2022": [("Alejandro Díaz", "Pacific", 13)],
    "2023": [("Ollie Bassett", "Atlético Ottawa", 11), ("Myer Bevan", "Cavalry", 11)],
    "2024": [("Tobias Warschewski", "Cavalry", 14)],
    "2025": [("Samuel Salter", "Atlético Ottawa", 20)],
    "2026": [("Loïc Kwemi", "Supra", 15)],
}
