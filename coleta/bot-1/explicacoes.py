"""Correções e explicações da coleta da 1ª divisão de Botswana, edição a edição (entram no relatório).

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
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2011/12": ["os jogos vêm do ogol (a página da RSSSF só traz a tabela final); seis clubes não fecham com a tabela da "
                "RSSSF por 1 a 4 gols (Mochudi Centre Chiefs, BDF XI, Mogoditshane Fighters, Union Flamengo Santos, Great "
                "North Tigers, FC Satmos): placares diferentes entre as duas fontes, sem terceira fonte para dizer qual"],
    "2003": ["\"Tafic lost 2-3\" (rodada 4): a página não diz o adversário, o jogo fica de fora"],
    "2023/24": ["as rodadas 13 e 14 foram boicotadas pela maioria dos clubes: 12 jogos com derrota por 0-0 para os dois "
                "(\"awarded 0-0 loss to both\"), que a tabela conta"],
}
