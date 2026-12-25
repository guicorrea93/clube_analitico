"""Correções e explicações da coleta da 1ª divisão dos EUA, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

# jogos que a página e a ESPN não têm (USA1-009)
EXTRAS: dict[str, list[dict]] = {
    "2004": [
        {"mandante": "New York Red Bulls", "visitante": "DC United", "gm": 0, "gv": 1, "fase": "", "data": "2004-10-01",
         "fonte_id": "transfermarkt:MLS1/2003", "obs": "jogo que a ESPN não tem: MetroStars 0-1 D.C. United (transfermarkt, "
                                                      "gesamtspielplan MLS1 2004; a data no fuso do site)"},
        {"mandante": "DC United", "visitante": "New England Revolution", "gm": 3, "gv": 3, "pen_m": 4, "pen_v": 3,
         "fase": "Final de conferência", "data": "2004-11-06", "estadio": "RFK Stadium", "cidade": "Washington",
         "fonte_id": "wikipedia:2004_Major_League_Soccer_season",
         "obs": "final do Leste que a ESPN não tem (Wikipédia en, 2004 Major League Soccer season: New England 3-3 D.C. "
                "United, 3-4 nos pênaltis, RFK Stadium)"},
    ],
}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # USA1-001: 25 V e 7 E dão 57 pontos (o .648 da página confere); o "55" é erro de digitação (Wikipédia en: 57, 2º lugar)
    ("asli", 169): ("  90  59   55  .648", "  90  59   57  .648", "Boston 1926/27: 57 pontos (25V 7E), não 55"),
    # USA1-003: 19 V e 6 E dão 44 pontos; o "14" é erro de digitação (Wikipédia en: Fall River 44)
    ("asli", 97): ("  59  19   14", "  59  19   44", "Fall River 1923/24: 44 pontos (19V 6E), não 14"),
    # USA1-014: o último colocado com saldo positivo; a Wikipédia en (1968 North American Soccer League season) dá 48-65
    ("nasl", 151): ("  65  40   88", "  48  65   88", "Detroit Cougars 1968: gols 48-65 (Wikipédia en), não 65-40"),
    # USA1-003: 5 V e 8 E dão 23 pontos; a Wikipédia en (2001 Major League Soccer season table) também, sem punição
    ("usa01", 32): ("36-47  21", "36-47  23", "Colorado Rapids 2001: 23 pontos (5V 8E), não 21"),
    ("usa01", 317): ("36-47  21", "36-47  23", "Colorado Rapids 2001: 23 pontos (5V 8E), não 21"),
    # RC5-058: 9 + 8 + 14 = 31 jogos e 2x9 + 8 = 26 pontos (o .419 = 26/62 confere); o "0" é erro de digitação de 9
    ("asli", 355): ("31   0   8  14", "31   9   8  14", "Pawtucket Rangers (J&P Coats) 1930: 9 V (a página traz 0; 9 pela soma dos jogos e pelos pontos)"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # trava de jogo em dobro (revisão de 24/12): a semifinal do Oeste de 2000 empatou em pontos nos três jogos e teve no
    # mesmo dia o "Third Leg Minigame" (usa00 l.451-452: "Third Leg Minigame [Oct 6] / Kansas City 1-0 Los Angeles"), um
    # jogo à parte, depois do 3º jogo (também 1-0)
    ("2000", "usa00:455"): {"extra": {"obs": "minijogo de desempate da série, no mesmo dia do 3º jogo (a página: \"Third "
                                              "Leg Minigame\")"},
                            "motivo": "minijogo de desempate (\"Third Leg Minigame\"), jogo à parte no dia do 3º jogo"},
}
# jogo em dobro que existe de verdade (trava do testar_carga): (temporada, data, mandante, visitante, motivo)
DOBROS_OK: list[tuple[str, str, str, str, str]] = [
    ("2000", "2000-10-06", "Sporting Kansas City", "Los Angeles Galaxy",
     "3º jogo da semifinal (1-0) e o minijogo de desempate (\"Third Leg Minigame [Oct 6]\", 1-0) no mesmo dia: usa00 l.448-452"),
]
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2020", "usa2020:107"): "tabela de quando a liga parou pela pandemia (março de 2020, duas rodadas)",
    ("2020", "usa2020:124"): "tabela de quando a liga parou pela pandemia (março de 2020, duas rodadas)",
}
EXPLICACOES_2020 = ("a temporada parou em março (pandemia) e voltou com o torneio MLS is Back (Flórida, julho e agosto), cuja "
                    "fase de grupos contou para a fase regular; o mata-mata do torneio não é da liga e fica fora; a "
                    "classificação foi por pontos por jogo, e 7 jogos do Oeste não foram disputados")
_PTS_IGUAIS = ("pontos diferentes da conta das vitórias e empates, como a RSSSF e a Wikipédia en (as duas dão o mesmo número; "
               "a punição não está explicada): o \"ajuste de pontos\" é a diferença (USA1-003)")
# Artilheiros de outra fonte onde a RSSSF não tem a lista e os gols com autor não bastam (USA1-010; D-33 A): os mais gols da
# fase regular pelas páginas de temporada da Wikipédia en ("YYYY Major League Soccer season", quadro "Top goalscorer"; a
# "MLS Golden Boot" de 1996 a 2004 é por pontos, gol 2 e assistência 1, e não serve para artilheiro). temporada -> [(jogador, clube, gols)]
ARTILHEIROS_OUTRAS_FONTES: dict[str, list[tuple[str, str, int]]] = {
    "1996": [("Roy Lassiter", "Tampa Bay Mutiny", 27)],
    "1997": [("Jaime Moreno", "DC United", 16)],
    "1998": [("Stern John", "Columbus Crew", 26)],
    "1999": [("Stern John", "Columbus Crew", 18), ("Roy Lassiter", "DC United", 18),   # clube: o D.C. United de 1998 e 1999 (Wikipédia en, Roy Lassiter)
             ("Jason Kreis", "Dallas Burn", 18)],
    "2000": [("Mamadou Diallo", "Tampa Bay Mutiny", 26)],
    "2001": [("Alex Pineda Chacón", "Miami Fusion", 19)],
    "2002": [("Carlos Ruiz", "Los Angeles Galaxy", 24)],
    "2006": [("Jeff Cunningham", "Real Salt Lake", 16)],
    "2007": [("Luciano Emilio", "DC United", 20)],
}
EXPLICACOES: dict[str, list[str]] = {
    "2020": [EXPLICACOES_2020],
    "1921/22": ["Jersey City Celtics: deixou a liga depois de 5 jogos (\"Early in the season, Jersey City folded\", RSSSF); a "
                "Wikipédia en o tira da tabela oficial; aqui fica em 8º, como a tabela da RSSSF (USA1-003)"],
    "1924/25": [f"Philadelphia Field Club: 8 {_PTS_IGUAIS}"],
    "1925/26": [f"Newark Skeeters: 15 {_PTS_IGUAIS}; a Wikipédia lista os W.O. da temporada"],
    "1928/29": [f"Newark Skeeters (7 jogos, 0 V, 1 E, 6 D, 0 pontos; deixou a liga no 1º turno): {_PTS_IGUAIS}"],
    "1930": [f"New York Giants: 27 {_PTS_IGUAIS}",
             "Pawtucket Rangers (J&P Coats): a página traz 0 V; ficam 9, pela soma dos jogos (9 + 8 + 14 = 31) e pelos pontos "
             "(2x9 + 8 = 26), sem \"ajuste de pontos\" (RC5-058)"],
    "1932": [f"Boston Bears: 5 {_PTS_IGUAIS}"],
    "1932/33": [f"New York Americans (14) e Queens Bohemians (5): {_PTS_IGUAIS}"],
}
