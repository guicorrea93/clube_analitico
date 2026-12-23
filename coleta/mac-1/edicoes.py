"""As fases de cada edição da liga de Macau e o trecho da página da RSSSF de cada uma.

A página da RSSSF de cada ano traz todo o futebol de Macau: a 1ª divisão, a copa (Taça da Associação de Futebol de
Macau, antes "Cup", "Macao Cup", "'Bolinha'"), o Torneio de Abertura, a 2ª, a 3ª e a 4ª divisão, o futsal e os juniores.
A liga é lida só no trecho de cada fase: do título "ini" até o título "fim" (regex no começo da linha, sem contar as
linhas com "|"); "n" é a ocorrência do "ini" na página (2 quando o título aparece antes no índice do começo da página,
de 2010 em diante).

Tipos de fase:
- "liga": pontos corridos; a tabela final é a última do trecho;
- "acumulada": a fase final em dois grupos (o "Championship Playoff" e o "Relegation Playoff" de 5 clubes cada, em
  turno e returno), com os pontos e os números da fase regular levados (a tabela da RSSSF de cada grupo soma as duas
  fases: 17 jogos = 9 + 8). Só em 2024 e 2025.

Edições com a página da RSSSF (de 1999/00 em diante; de 1984/85 a 1998/99 não há página e a edição só tem o campeão):
- tabela única: 1999/00 a 2023 e 2026 (2000/01 sem os grupos A e B do começo, que a própria RSSSF dá como "apparently
  concerning some cup competition?");
- fase regular e fase final em dois grupos, com os pontos levados: 2024 e 2025.
"""
from __future__ import annotations

FIM = r"(Taça da Associação|Cup 20\d\d|Macao Cup|Macau Cup - 2a|Torneio de Abertura|Second Level|2a Divisão|" \
      r"Campeonato da 2|II Divis|Divisão II|'Bolinha'|Futsal)"

_UMA = {
    "1999/00": (r"I Divisão$", 1),
    "2000/01": (r"I Divisão$", 1),
    "2001/02": (r"Start Dec 4", 1),
    "2002/03": (r"Start: Nov 23", 1),
    "2003/04": (r"Table \(Mar 14\)", 1),
    "2005": (r"Campeonato da 1ª Divisão", 1),
    "2006": (r"Campeonato da 1ª Divisão", 1),
    "2007": (r"Campeonato da 1a Divisão", 1),
    "2007/08": (r"Primeira Divisão do Campeonato", 1),
    "2009": (r"Primeira Divisão do Campeonato", 1),
    "2010": (r"1a Divisão$", 2),
    "2020": (r"Macau Cup - 1a Divisão$", 2),
}
for _a in range(2011, 2020):
    _UMA[str(_a)] = (r"Liga de Elite$", 2)
for _a in (2021, 2022, 2023, 2026):
    _UMA[str(_a)] = (r"1a Divisão$", 2)

FASES: dict[str, list[dict]] = {tp: [{"fase": "Liga", "tipo": "liga", "ini": ini, "n": n, "fim": FIM}]
                                for tp, (ini, n) in _UMA.items()}
for _tp in ("2024", "2025"):
    FASES[_tp] = [
        {"fase": "Fase regular", "tipo": "liga", "ini": r"Regular Stage$", "n": 1, "fim": r"Playoff Stage$"},
        {"fase": "Fase final", "grupo": "Grupo do título", "tipo": "acumulada", "ini": r"Championship Playoff$", "n": 1,
         "fim": r"Relegation Playoff$"},
        {"fase": "Fase final", "grupo": "Grupo do rebaixamento", "tipo": "acumulada", "ini": r"Relegation Playoff$",
         "n": 1, "fim": FIM},
    ]
