"""Correções e explicações da coleta da 1ª divisão de Trinidad e Tobago, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("trin98", 150): ("Rounds 20-21 missing", "Rounds 20 and 21 missing",
                      "aviso de rodadas que faltam; o leitor lia \"Rounds 20-21 missing\" como jogo"),
    # TRI1-004: a página não tem os gols contra do Local Forces ("19- ?"); o leitor tomava o 19 (gols pró) por pontos e o
    # Local Forces ia a vice com 19. A linha fica sem os gols (J V E D e os 9 pontos), como as tabelas só com pontos
    ("trin1908", 23): ("19- ?   9", "9", "gols contra do Local Forces desconhecidos (NB da página): a linha fica sem os gols"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_SO_RESULTADO = ("a página traz jogos só com o resultado (\"bt\", \"drw\") ou sem resultado (\"-\"); ficam fora, e a tabela "
                 "publicada os conta: clubes com um ou dois jogos a menos")
EXPLICACOES: dict[str, list[str]] = {
    "1999": [_SO_RESULTADO],
    "2003": [_SO_RESULTADO, "a tabela da página é \"based on known and inferred results\" (a própria RSSSF deduziu parte dos "
                            "resultados)"],
    "2006": ["San Juan Jabloteh, Caledonia AIA, St. Ann's Rangers e Starworld Strikers: um placar da página difere da tabela "
             "(a página avisa que três clubes têm o saldo de outro site)"],
    "2008": ["Caledonia AIA e St. Ann's Rangers: um resultado invertido entre os jogos da página e a tabela"],
}
