"""As fases de cada edição da liga das Maldivas e o trecho da página da RSSSF de cada uma.

A página da RSSSF de cada ano traz muita coisa além da liga (a Malé League, os torneios dos atóis, o playoff nacional,
as copas, as divisões de baixo). A liga é lida só no trecho de cada fase: do título "ini" até o título "fim" (regex no
começo da linha, sem contar as linhas de índice com "|"); "n" é a ocorrência do "ini" na página (2 quando o título
aparece antes no índice do começo da página, de 2010 em diante).

Tipos de fase:
- "liga": pontos corridos; a tabela final é a última do trecho;
- "acumulada": a segunda fase entre os primeiros da primeira, com os pontos e os números da primeira levados ("Points
  carried forward", "teams keep records of first stage"); a tabela da RSSSF soma as duas fases; os outros clubes ficam
  com a tabela da primeira fase.

Edições:
- tabela única: 2000 (os 22 jogos conhecidos), 2001 (turno único dos 6 da Dhivehi League), 2009, 2010, 2015 a 2018,
  2020/21, 2022, 2023 e 2025/26;
- primeira fase e segunda fase com os pontos levados: 2002 a 2008 (a "Segunda fase", a "Second Stage" dos 6 primeiros
  de 8, em turno único), 2011 a 2014 e 2019/20 (a "Fase do título", o "Championship Playoff" dos 6 primeiros, em turno
  único; os 2 últimos de 2011 a 2014 iam para a repescagem, que fica de fora). 2005 e 2006 também têm a "Second Stage"
  (na pesquisa de escopo só 2002 a 2004, 2007 e 2008 estavam listadas; o formato é o mesmo e o campeão da lista é o 1º
  da segunda fase, o Hurriyya SC em 2005).
- 2018: um só trecho (o turno de 10 clubes e o segundo turno dos 8 primeiros na mesma tabela da RSSSF, sem a tabela do
  primeiro turno à parte).
Fora do trecho: a Malé League, os torneios dos atóis, o "National Championship" / President's Cup (o playoff nacional,
de 2001 a 2014, que entra depois, com as copas), a repescagem ("Promotion/Relegation Playoff") e as copas.
"""
from __future__ import annotations

FIM_LIGA = r"(President'?s Cup|Promotion/Relegation|Cup Tournaments|FA Cup|Charity Shield|FAM 2nd|National Champ)"

FASES: dict[str, list[dict]] = {
    "2000": [{"fase": "Liga", "tipo": "liga", "ini": r"First Division", "fim": r"FA Cup"}],
    "2001": [{"fase": "Liga", "tipo": "liga", "ini": r"Dhivehi League", "fim": r"National Championship Final"}],
    "2009": [{"fase": "Liga", "tipo": "liga", "ini": r"Wataniya Dhivehi League", "fim": r"National Championship Playoff"}],
    "2010": [{"fase": "Liga", "tipo": "liga", "ini": r"Dhiraagu Dhivehi League 2010", "n": 2, "fim": r"Cup Tournaments"}],
    "2015": [{"fase": "Liga", "tipo": "liga", "ini": r"Dhiraagu Dhivehi League 2015", "n": 2, "fim": FIM_LIGA}],
    "2016": [{"fase": "Liga", "tipo": "liga", "ini": r"Dhiraagu Dhivehi League 2016", "n": 2, "fim": FIM_LIGA}],
    "2017": [{"fase": "Liga", "tipo": "liga", "ini": r"Dhivehi Premier League 2017", "n": 2,
              "fim": r"(Group Stage|FAM 2nd|Cup Tournaments)"}],
    "2018": [{"fase": "Liga", "tipo": "liga", "ini": r"Dhivehi Premier League 2018", "n": 2, "fim": FIM_LIGA}],
    "2020/21": [{"fase": "Liga", "tipo": "liga", "ini": r"Dhivehi Premier League 2020/21", "n": 2, "fim": FIM_LIGA}],
    "2022": [{"fase": "Liga", "tipo": "liga", "ini": r"Dhivehi Premier League 2022", "n": 2, "fim": FIM_LIGA}],
    "2023": [{"fase": "Liga", "tipo": "liga", "ini": r"Dhivehi Premier League 2023", "n": 2, "fim": FIM_LIGA}],
    "2025/26": [{"fase": "Liga", "tipo": "liga", "ini": r"Dhivehi Premier League 2025/26", "n": 2, "fim": FIM_LIGA}],
}
_DUAS = {
    "2002": (r"Dhivehi League", r"Second Stage", r"Dhivehi League leading scorers"),
    "2003": (r"Dhivehi League", r"Second Stage", r"National Championship"),
    "2004": (r"Dhivehi League", r"Second Stage", r"National Championship"),
    "2005": (r"Dhiraagu Dhivehi League", r"Second Stage", r"National Championship"),
    "2006": (r"Dhivehi League", r"Second Stage", r"National Championship"),
    "2007": (r"Dhiraagu Dhivehi League", r"Second Stage", r"National Championship"),
    "2008": (r"Dhiraagu Dhivehi League", r"Second Stage", r"National Championship"),
    "2011": (r"Regular Stage", r"Championship Playoff", r"Promotion/Relegation"),
    "2012": (r"Regular Stage", r"Championship Playoff", r"Promotion/Relegation"),
    "2013": (r"Regular Stage", r"Championship Playoff", r"Promotion/Relegation"),
    "2014": (r"Regular Stage", r"Championship Playoff", r"Promotion/Relegation"),
    "2019/20": (r"Regular Stage", r"Championship Playoff", r"FA Cup"),
}
for _tp, (_a, _b, _c) in _DUAS.items():
    _nome2 = "Fase do título" if _b.startswith("Championship") else "Segunda fase"
    FASES[_tp] = [{"fase": "Primeira fase", "tipo": "liga", "ini": _a, "fim": _b},
                  {"fase": _nome2, "tipo": "acumulada", "ini": _b, "fim": _c}]
