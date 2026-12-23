"""As 43 edições da 1ª divisão da Indonésia (escopo aprovado pelo Guilherme em 23/12/2026, opção A): a página da RSSSF de
cada uma, o trecho da página que é da liga e a janela das datas sem ano.

- ARQUIVO: temporada -> página da RSSSF (data/coleta/idn-1/rsssf/). Os rótulos seguem a lista de campeões da RSSSF
  (indochamp.html), com "/" nos de vários anos: "1980/82" (a Galatama de 11/10/1980 a 13/03/1982, "1980-82" na lista) e
  "1990/92" (a de 11/11/1990 a 1992, página "indo92.html", título "Indonesia 1991/92"); a "1990" é a Galatama de janeiro a
  agosto de 1990 (página "indo90.html", título "Indonesia 1989/90"); a "2007" é a de fevereiro de 2007 a fevereiro de 2008
  (a Wikipédia chama de "2007-08").
- TRECHO: as temporadas de tabela única (importar.edicao): do título `ini` (a n-ésima linha que começa com ele) até o
  título `fim` (a primeira linha depois que começa com ele). Uma página traz a Galatama, a Perserikatan, as copas e as
  divisões de baixo: o trecho deixa só a liga. As temporadas em fases ficam em parte2.FASES.
- ANOS: (ano de início, ano de fim) quando não saem do rótulo; JANELA: o mês em que a temporada começa (as datas sem ano
  de meses antes dele são do ano de fim) e, quando a temporada dura mais de um ano, o último mês do ano de fim
  ("1979/80": de março de 1979 a maio de 1980; depois de passar por janeiro, março a maio são de 1980).
"""
from __future__ import annotations

ARQUIVO: dict[str, str] = {
    "1979/80": "indo80.html", "1980/82": "indo82.html", "1982/83": "indo83.html", "1983/84": "indo84a.html",
    "1984": "indo84.html", "1985": "indo85.html", "1986/87": "indo87.html", "1987/88": "indo88.html",
    "1988/89": "indo89.html", "1990": "indo90.html", "1990/92": "indo92.html", "1992/93": "indo93.html",
    "1993/94": "indo94.html", "1994/95": "indo95.html", "1995/96": "indo96.html", "1996/97": "indo97.html",
    "1997/98": "indo98.html", "1998/99": "indo99.html", "1999/00": "indo00.html", "2001": "indo01.html",
    "2002": "indo02.html", "2003": "indo03.html", "2004": "indo04.html", "2005": "indo05.html", "2006": "indo06.html",
    "2007": "indo07.html", "2008/09": "indo08.html", "2009/10": "indo2010.html", "2010/11": "indo2011.html",
    "2011/12": "indo2012.html", "2013": "indo2013.html", "2014": "indo2014.html", "2015": "indo2015.html",
    "2016": "indo2016.html", "2017": "indo2017.html", "2018": "indo2018.html", "2019": "indo2019.html",
    "2020": "indo2020.html", "2021/22": "indo2022.html", "2022/23": "indo2023.html", "2023/24": "indo2024.html",
    "2024/25": "indo2025.html", "2025/26": "indo2026.html",
}

# temporada -> (título do começo, a ocorrência dele na página, título do fim)
TRECHO: dict[str, tuple[str, int, str]] = {
    "1979/80": ("Divisi Utama 1979/80", 1, "Divisi Satu 1980"),
    "1980/82": ("Divisi Utama 1980-82", 2, "1979/80."),
    "1982/83": ("Divisi Utama 1982/83", 1, "Topscorers:"),
    "1984": ("Divisi Utama 1984", 2, "NB: Yanita"),
    "1985": ("Galatama 1985", 2, "Piala Liga 1985"),
    "1986/87": ("Galatama 1986/87", 2, "Perserikatan 1986/87"),
    "1987/88": ("Galatama 1987/88", 2, "Piala Liga 1987"),
    "1988/89": ("Galatama (professional league) 1988/89", 1, "Piala Liga 1988"),
    "1990": ("Galatama 1990", 2, "Piala Liga 1989"),
    "1990/92": ("Divisi Utama", 1, "Piala Liga"),
    "1992/93": ("XII Galatama", 1, "About this document"),
    "2003": ("Divisi Utama (= Premier Division)", 1, "Promotion/Relegation Playoff"),
    "2004": ("Divisi Utama (= Premier Division)", 1, "Topscorers:"),
    "2008/09": ("Super Liga", 2, "Promotion/Relegation Playoff"),
    "2009/10": ("Regular Season", 1, "Promotion/Relegation Playoff"),
    "2010/11": ("Indonesia Super League", 2, "Promotion/Relegation Playoff"),
    "2011/12": ("Regular Season", 1, "Promotion/Relegation Playoff"),
    "2013": ("Regular Season", 2, "Promotion/Relegation Playoff"),
    "2015": ("Indonesia Super League", 2, "About this document"),
    "2016": ("Torabika Soccer Championship", 2, "Piala Presiden 2015"),
    "2017": ("Liga 1", 2, "Piala Presiden 2017"),
    "2018": ("Final Table:", 1, "Piala Indonesia 2018/19"),
    "2019": ("Final Table:", 1, "Piala Presiden 2019"),
    "2020": ("Table at abandonment:", 1, "About this document"),
    "2021/22": ("Final Table:", 1, "Babak Penyisihan"),
    "2022/23": ("Final Table:", 1, "AFC Champions League 2023/24 Playoff"),
    "2024/25": ("Regular Stage", 1, "Championship Playoff"),
    "2025/26": ("Final Table:", 1, "Piala Presiden 2025"),
}

ANOS: dict[str, tuple[int, int]] = {"1980/82": (1980, 1982), "1990/92": (1990, 1992), "2007": (2007, 2008)}
# temporada -> (mês do começo, último mês do ano de fim quando a temporada dura mais de 12 meses)
JANELA: dict[str, tuple[int, int | None]] = {
    "1979/80": (3, 5),
    "1982/83": (8, None),
    "1983/84": (11, None),
    "1994/95": (11, None),
    "1995/96": (11, None),
    "1996/97": (11, None),
    "1997/98": (11, None),
    "1998/99": (11, None),
    "1999/00": (11, None),
    "2007": (2, 2),
    "2008/09": (7, None),
    "2009/10": (10, None),
    "2010/11": (10, None),
    "2011/12": (12, None),
    "2021/22": (8, None),
    "2022/23": (7, None),
    "2023/24": (7, None),
    "2024/25": (8, None),
    "2025/26": (8, None),
}


def anos(tp: str) -> tuple[int, int]:
    if tp in ANOS:
        return ANOS[tp]
    ini = int(tp[:4])
    return ini, (ini + 1 if "/" in tp else ini)
