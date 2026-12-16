"""Correções e explicações da coleta da 1ª divisão da Zâmbia, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # o leitor fica com a 1ª data do cabeçalho; a rodada foi jogada na data nova
    ("zamb00", 35): ("[Mar 11, ppd to Apr 21]", "[Apr 21, ppd from Mar 11]", "rodada 1 adiada de 11/03 para 21/04"),
    ("zamb00", 52): ("[Mar 13, ppd to May 6]", "[May 6, ppd from Mar 13]", "rodada 2 adiada de 13/03 para 06/05"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("1999", "zamb99:103"): "tabela do meio da temporada (depois da rodada 18)",
    ("1999", "zamb99:233"): "tabela do meio da temporada (\"Table around this stage\")",
    ("1999", "zamb99:236"): "tabela do meio da temporada (\"Table around this stage\", continuação)",
}
EXPLICACOES: dict[str, list[str]] = {
    "2006": ["Nkwazi não fecha com a tabela por um gol (27-36 x 28-37); sem terceira fonte (o ogol não tem a liga), os "
             "placares ficam os da página"],
}
