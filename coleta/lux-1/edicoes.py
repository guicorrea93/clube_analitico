"""Temporadas do campeonato luxemburguês (lux-1), de 1909/10 a 2025/26.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): os 111 títulos da lista da RSSSF (tablesl/luxchamp.html), de
1909/10 a 2025/26; ficam de fora 1912/13 e 1940/41 a 1943/44 (não disputados; a Gauliga Moselland, liga alemã da
ocupação, também), 2019/20 (abandonada pela covid, sem campeão, como no gib-1), as barragens com a 2ª divisão (1934/35,
1959/60 e as recentes) e 2026/27. Cada edição com todas as fases: os 5 grupos e os jogos do título de 1914/15; a fase
final e a do rebaixamento de 1987/88 a 1993/94 e de 1999/00 a 2005/06; os desempates do título (1910/11, 1911/12 por
W.O., 1931/32, os triangulares de 1936/37 e 1960/61) e os de rebaixamento entre clubes da 1ª divisão (1930/31, 1931/32,
1948/49, 1952/53, 1961/62) como "Desempate". 1909/10 com a tabela e os jogos conhecidos das rodadas da RSSSF
(lux1910.html, decisão do Guilherme, 24/12/2026; antes só o jogo final, Racing 3-2 Hollerich); 1944/45 com os 11 jogos
da Coupe de la Libération e da qualificação regional. Base: a matriz da RSSSF (luxhist.html) de 1910/11 a 1998/99,
conferida com a da Wikipédia desde 1915/16; a matriz da Wikipédia de 1999/00 a 2005/06, com as rodadas datadas da
RSSSF; o ogol desde 2006/07, conferido com a Wikipédia e a RSSSF.

A chave de cada temporada: "1909/10" (outono-primavera, em todas).
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "lux-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


# (sem campeonato: 1912/13 e 1940/41 a 1943/44; 2019/20 abandonada sem campeão; RSSSF, luxchamp.html)
NAO_DISPUTADAS = {1912, 1940, 1941, 1942, 1943}
FORA = {2019}
TEMPORADAS = [_t(a) for a in range(1909, 2026) if a not in NAO_DISPUTADAS | FORA]
SO_TABELA = {"1909/10"}   # a classificação pela tabela publicada; os jogos conhecidos não são todos (como no gib-1)
MATA_MATA = {"1944/45"}   # a Coupe de la Libération e a qualificação regional (sem liga)
RSSSF_ATE = "1998/99"     # a matriz da RSSSF (luxhist.html) é a base até aqui
OGOL_COMPETICAO = "liga-luxemburguesa"
OGOL_DESDE = "2006/07"    # o ogol só tem os jogos completos desde 2006/07
PROXIMA = "2026/27"
# ids das edições do ogol (pesquisa de escopo, 23/12/2026: o seletor da página "liga-luxemburguesa")
OGOL_ID: dict[str, str] = {
    "2006/07": "43906", "2007/08": "22669", "2008/09": "2314", "2009/10": "8744", "2010/11": "15939",
    "2011/12": "23820", "2012/13": "47592", "2013/14": "58922", "2014/15": "70049", "2015/16": "87454",
    "2016/17": "98276", "2017/18": "110442", "2018/19": "125198", "2019/20": "135806", "2020/21": "146098",
    "2021/22": "156459", "2022/23": "166128", "2023/24": "175543", "2024/25": "187603", "2025/26": "202567",
    "2026/27": "220063",
}


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1


def nome_oficial(t: str) -> str:
    """Os nomes da 1ª divisão (RSSSF, luxhist.html, e Wikipédia, "Luxembourg National Division"): Championnat (até
    1913/14), Première Division (1914/15 a 1931/32), Division d'Honneur (1932/33 a 1956/57), Division Nationale (desde
    1957/58; BGL Ligue desde 2007/08, pelo patrocínio)."""
    a = ano_inicio(t)
    if a <= 1913:
        return "Championnat de Luxembourg"
    if a <= 1931:
        return "Première Division"
    if a <= 1956:
        return "Division d'Honneur"
    return "BGL Ligue" if a >= 2007 else "Division Nationale"


def wiki_titulo(t: str) -> str:
    """"1909–10 Luxembourg National Division" em todas as temporadas; "1999–2000"."""
    a = ano_inicio(t)
    yy = str(a + 1) if a == 1999 else str(a + 1)[-2:]
    return f"{a}–{yy} Luxembourg National Division"


def rsssf_nome(t: str) -> str | None:
    """A página da temporada na RSSSF (tablesl), pelo ano do FIM: lux1910 (1909/10) a lux1916 (1915/16, sem a lux1913),
    lux94 (1993/94) ... lux99, lux00 (1999/2000) ... lux09, lux2010 (2009/10) ... lux2026 (2025/26). De 1916/17 a 1992/93
    só a luxhist.html."""
    f = ano_fim(t)
    if f <= 1916:
        return f"lux{f}" if f != 1913 else None
    if f < 1994:
        return None
    return f"lux{str(f)[-2:]}" if f < 2010 else f"lux{f}"


def rsssf_url(t: str) -> str | None:
    n = rsssf_nome(t)
    return f"https://www.rsssf.org/tablesl/{n}.html" if n else None
