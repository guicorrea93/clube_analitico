"""Temporadas do campeonato norte-irlandês (nir-1), de 1890/91 a 2025/26.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): os 125 títulos oficiais da lista da RSSSF (tablesn/nilchamp.html):
1890/91 a 1914/15 (25), 1919/20 a 1939/40 (21) e 1947/48 a 2025/26 (79). Entra a Irish League da ilha inteira de 1890/91
a 1920/21 (a RSSSF a põe na lista da Irlanda do Norte; o irl-1 a deixou de fora). Ficam de fora as 11 temporadas não
oficiais das guerras (Belfast & District League de 1915/16 a 1918/19 e Northern Regional League de 1940/41 a 1946/47), as
barragens com a 2ª divisão, o play-off da vaga na Conference League e 2026/27. Os desempates pelo título entram como
"Desempate"; 1905/06 tem o título dividido (Cliftonville e Distillery). Desde 2008/09, o split (Section A e B) em fases,
com os pontos acumulados. 2019/20 foi interrompida (classificação pela média de pontos).

A chave de cada temporada: "1890/91" (outono-primavera, em todas).
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "nir-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


# (não oficiais: 1915/16 a 1918/19 e 1940/41 a 1946/47, as ligas da guerra; RSSSF, nilchamp.html: "unofficial")
NAO_OFICIAIS = set(range(1915, 1919)) | set(range(1940, 1947))
TEMPORADAS = [_t(a) for a in range(1890, 2026) if a not in NAO_OFICIAIS]
GRUPOS: list[str] = []
# 2019/20: parou na 31ª rodada (a covid); a classificação final pela média de pontos por jogo (RSSSF, nil2020.html)
INTERROMPIDA: set = {"2019/20"}
OGOL_COMPETICAO = "liga-norte-irlandesa/264"
OGOL_DESDE = "2003/04"   # o ogol só tem os jogos desde 2003/04 (as edições de antes vêm vazias)
PROXIMA = "2026/27"
# a página da competição no ogol não tem o seletor de edições (ogol.edicoes devolve []): os ids, pelos links dela
OGOL_ID: dict[str, str] = {
    "2003/04": "145495", "2004/05": "20397", "2005/06": "20395", "2006/07": "20342", "2007/08": "20193",
    "2008/09": "2263", "2009/10": "8636", "2010/11": "15294", "2011/12": "22915", "2012/13": "47389",
    "2013/14": "59352", "2014/15": "70819", "2015/16": "89106", "2016/17": "98403", "2017/18": "108126",
    "2018/19": "125195", "2019/20": "135843", "2020/21": "147935", "2021/22": "156443", "2022/23": "165704",
    "2023/24": "175754", "2024/25": "187565", "2025/26": "215441", "2026/27": "219926",
}
ESPN_DESDE = "2008/09"   # a ESPN ("nir.1") tem a liga desde 16/08/2008


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1


def nome_oficial(t: str) -> str:
    """Irish League até 2002/03; Irish Premier League (2003/04 a 2007/08); IFA Premiership (2008/09 a 2012/13); NIFL
    Premiership desde 2013/14 (os títulos dos artigos da Wikipédia)."""
    a = ano_inicio(t)
    return ("Irish League" if a <= 2002 else "Irish Premier League" if a <= 2007 else "IFA Premiership" if a <= 2012
            else "NIFL Premiership")


def wiki_titulo(t: str) -> str:
    """"1890–91 Irish League", "1899–1900 Irish League", "1999–2000 Irish League", "2008–09 IFA Premiership"."""
    a = ano_inicio(t)
    yy = str(a + 1) if a % 100 == 99 else str(a + 1)[-2:]
    return f"{a}–{yy} {nome_oficial(t)}"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF (tablesn), pelo ano do FIM: nil78 (1977/78) ... nil99, nil00 (1999/2000) ... nil09
    (2008/09), nil2010 (2009/10) ... nil2026 (2025/26). Antes, só a nilhist.html (as tabelas finais de 1890/91 a
    1997/98). (O "nil91" é o de 1990/91: as páginas de dois dígitos só servem de 1950/51 em diante.)"""
    f = ano_fim(t)
    return f"nil{str(f)[-2:]}" if f < 2010 else f"nil{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesn/{rsssf_nome(t)}.html"
