"""Correções e casos especiais da liga dos Emirados, com a prova de cada um (revisão de 03/12/2026).

- OGOL_CORRIGE: placares do ogol com erro: chave (ano em que a temporada termina, mandante, visitante) -> {"gm", "gv",
  "motivo"}.
- AWD: jogos do ogol decididos fora de campo: mesma chave -> {"gm", "gv" (o placar dado), "campo" (o de campo),
  "motivo"}.
- TABELA_RSSSF: números da tabela da RSSSF trocados na classificação: chave (ano em que a temporada termina, clube) ->
  {campo da tabela: valor, "motivo"}. O tabelas_publicadas.csv continua com o número da RSSSF.
"""
from __future__ import annotations

OGOL_CORRIGE = {
    (2011, "Ittihad Kalba", "Al-Nasr de Dubai"): {
        "gm": 1, "gv": 2,
        "motivo": "o ogol dá 1-3; o transfermarkt (gesamtspielplan UAE1 2010) dá 1-2 e com ele a tabela da RSSSF fecha: "
                  "Al-Nasr 34-30, Kalba 39-56 (UAE1-005)"},
}

AWD = {
    (2023, "Al-Wasl", "Al-Nasr de Dubai"): {
        "gm": 3, "gv": 0, "campo": (2, 0),
        "motivo": "a comissão disciplinar deu 3-0 ao Al-Wasl porque o Al-Nasr violou a regra de "
                  "substituições (Emirates 24|7, 22/02/2023); pontos e posições não mudam (UAE1-004)"},
}

TABELA_RSSSF = {
    (2023, "Al-Wasl"): {"gp": 53, "motivo": "a RSSSF conta o 2-0 de campo contra o Al-Nasr de Dubai; com o 3-0 dado, 53 "
                                            "gols pró, como na tabela da Wikipédia en (UAE1-004)"},
    (2023, "Al-Nasr de Dubai"): {"gc": 43, "motivo": "a RSSSF conta o 2-0 de campo contra o Al-Wasl; com o 3-0 dado, 43 "
                                                     "gols contra, como na tabela da Wikipédia en (UAE1-004)"},
}
