"""Correções e explicações da coleta da 1ª divisão de Trinidad e Tobago, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- VICES_OUTRAS_FONTES / CAMPEOES_OUTRAS_FONTES: vice e campeão de outra fonte que a lista da RSSSF: temporada -> (nome, fonte).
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
# TRI1-010: a lista de campeões da RSSSF não traz o vice; vem da Wikipédia en "List of Trinidad and Tobago football champions" (texto guardado em
# data/coleta/tri-1/wiki/lista_campeoes.wikitext, 09/12/2026), conferida com as páginas trinAAAA da RSSSF onde elas trazem o
# 2º; onde a Wikipédia diz "Unknown", a página da RSSSF (1912, 1940). Ficam sem vice: 1919-1937 (a não ser 1931, que tem a
# tabela) e 1939, 1941-1945 ("Unknown" nas duas), 1996 ("Unknown") e 1984 (a página da RSSSF põe ASL Sports 1º e Defence
# Force 2º, a lista dá o título ao Defence Force e a Wikipédia põe ECM Motown em 2º: as fontes não fecham)
VICES_OUTRAS_FONTES: dict[str, tuple[str, str]] = {
    "1912": ("Local Forces", "RSSSF trin1912 (\"2.Local Forces\"; a Wikipédia não sabe)"),
    "1913": ("Clydesdale", "RSSSF trin1913 e Wikipédia"),
    "1914": ("Shamrock", "RSSSF trin1914 e Wikipédia"),
    "1915": ("Shamrock", "Wikipédia"),
    "1938": ("Sporting Club", "RSSSF trin38 e Wikipédia"),
    "1940": ("Belmont Battalion", "RSSSF trin40 (\"2.Belmot Battalion\"; a Wikipédia não sabe)"),
    "1946": ("Sporting Club", "Wikipédia"),
    "1947": ("Malvern United", "Wikipédia"),
    "1949": ("Maple Club", "Wikipédia"),
    "1950": ("Malvern United", "Wikipédia"),
    "1951": ("Notre Dame", "Wikipédia"),
    "1952": ("Malvern United", "Wikipédia"),
    "1953": ("Sporting Club", "Wikipédia"),
    "1954": ("Maple Club", "Wikipédia"),
    "1955": ("Malvern United", "RSSSF trin55 e Wikipédia"),
    "1956": ("Providence", "RSSSF trin56 e Wikipédia"),
    "1957": ("Maple Club", "Wikipédia"),
    "1958": ("Malvern United", "Wikipédia"),
    "1959": ("Malvern United", "Wikipédia"),
    "1960": ("Malvern United", "Wikipédia"),
    "1961": ("Malvern United", "Wikipédia"),
    "1962": ("Shamrock", "Wikipédia"),
    "1963": ("Regiment", "Wikipédia"),
    "1964": ("Maple Club", "Wikipédia"),
    "1965": ("Shamrock", "Wikipédia"),
    "1966": ("Maple Club", "RSSSF trin66 e Wikipédia"),
    "1967": ("Regiment", "Wikipédia"),
    "1968": ("Paragon", "RSSSF trin68 e Wikipédia"),
    "1969": ("Malvern United", "RSSSF trin69 e Wikipédia"),
    "1970": ("Police", "RSSSF trin70 e Wikipédia"),
    "1972": ("Malvern United", "RSSSF trin72 (final Defence Force 3-1 Malvern) e Wikipédia"),
    "1973": ("Maple Club", "Wikipédia"),
    "1974": ("Maple Club", "Wikipédia"),
    "1975": ("Malvern United", "Wikipédia"),
    "1976": ("CCI Falcons", "Wikipédia"),
    "1977": ("Malvern United", "Wikipédia"),
    "1978": ("Tesoro Palo Seco", "Wikipédia (\"Tesero\")"),
    "1979": ("Defence Force", "Wikipédia"),
    "1980": ("ASL Sports Club", "Wikipédia"),
    "1981": ("Tesoro Palo Seco", "RSSSF trin81 e Wikipédia (National League)"),
    "1982": ("Forest Reserve Estate Police", "Wikipédia (National League; D-41)"),
    "1983": ("Forest Reserve Estate Police", "Wikipédia (National League; D-41)"),
    "1985": ("Trintoc", "Wikipédia (National League, \"Trinitoc\")"),
    "1986": ("Defence Force", "Wikipédia"),
    "1987": ("La Brea Angels", "Wikipédia"),
    "1988": ("Defence Force", "Wikipédia"),
    "1989": ("Trintoc", "Wikipédia"),
    "1990": ("Police", "Wikipédia"),
    "1991": ("Defence Force", "Wikipédia"),
    "1992": ("ECM Motown United", "Wikipédia"),
    "1993": ("United Petrotrin", "Wikipédia"),
    "1994": ("Defence Force", "Wikipédia"),
    "1995": ("Police", "Wikipédia"),
    "1997": ("Joe Public", "RSSSF trin97 e Wikipédia"),
}
# TRI1-008 (D-41 B, 09/12/2026): 1982 e 1983, o campeão da National League (liga da federação), não o da TTPSL rival
CAMPEOES_OUTRAS_FONTES: dict[str, tuple[str, str]] = {
    "1982": ("Defence Force", "Wikipédia en, lista de campeões (National League); a lista da RSSSF dá o ASL Sports, campeão da TTPSL, a liga profissional rival (D-41)"),
    "1983": ("Defence Force", "Wikipédia en, lista de campeões (National League); a lista da RSSSF dá o ASL Sports, campeão da TTPSL, a liga profissional rival (D-41)"),
}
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
