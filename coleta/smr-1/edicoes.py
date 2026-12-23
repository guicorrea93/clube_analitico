"""Temporadas do campeonato samarinês (smr-1), de 1985/86 a 2025/26.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): os 41 títulos da lista de campeões da RSSSF (tabless/sanmchamp.html),
cada um com as fases que decidem o título:
  1985/86            a liga única (17 clubes, turno único);
  1986/87-1995/96    a Serie A1 e o play-off do título (com os clubes da Serie A2 que o jogaram; a tabela da A2 fica fora);
                     1987/88 a 1989/90 só com a tabela final da A1 (nenhuma fonte tem os jogos) e os jogos do play-off;
  1996/97-2017/18    os dois grupos (com os jogos entre clubes de grupos diferentes, que contam na tabela de cada um) e o
                     play-off em eliminação dupla;
  2018/19-2019/20    as três fases (2019/20 interrompida pela covid: o Tre Fiori campeão pela tabela do grupo Q1);
  2020/21-2021/22    a liga e o play-off do título;
  2022/23-2025/26    só a liga (o campeão é o 1º).
Ficam de fora a Serie A2, o play-off do 2º lugar e da vaga europeia de 2022/23 a 2025/26 (como no mlt-1) e 2026/27.
Não há rebaixamento: liga única desde 1996/97 (antes, a A1 caía para a A2, que fica fora).

A chave de cada temporada: "1985/86" ... "1999/00" ... "2025/26".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "smr-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


TEMPORADAS = [_t(a) for a in range(1985, 2026)]
SO_TABELA_LIGA = ["1987/88", "1988/89", "1989/90"]   # a fase de liga só com a tabela final (os jogos do play-off entram)
SERIE_A1 = [_t(a) for a in range(1986, 1996)]          # 1986/87-1995/96: a Serie A1 e o play-off do título
GRUPOS = [_t(a) for a in range(1996, 2018)]            # 1996/97-2017/18: dois grupos e o play-off
TRES_FASES = ["2018/19", "2019/20"]
LIGA_PLAYOFF = ["2020/21", "2021/22"]
SO_LIGA = ["1985/86"] + [_t(a) for a in range(2022, 2026)]
INTERROMPIDA = {"2019/20"}
# a edição do ogol pelo id (as de 1985/86 a 2007/08 e 2009/10 a 2011/12 e 2013/14 a 2017/18 vêm vazias)
OGOL_ID: dict[str, str] = {
    "2008/09": "5391", "2009/10": "30556", "2010/11": "30555", "2011/12": "47195", "2012/13": "52790",
    "2013/14": "72143", "2014/15": "87866", "2015/16": "98209", "2016/17": "109210", "2017/18": "125380",
    "2018/19": "127293", "2019/20": "138460", "2020/21": "147716", "2021/22": "157843", "2022/23": "167109",
    "2023/24": "176623", "2024/25": "189214", "2025/26": "203235",
}
OGOL_COM_JOGOS = ["2008/09", "2012/13"] + [_t(a) for a in range(2018, 2026)]


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1


def janela(t: str) -> tuple[str, str]:
    """Primeiro e último dia possíveis da temporada."""
    return f"{ano_inicio(t)}-07-01", f"{ano_inicio(t) + 1}-08-15"


def nome_oficial(t: str) -> str:
    if t in SERIE_A1:
        return "Campionato Sammarinese di Calcio (Serie A1)"
    return "Campionato Sammarinese di Calcio"


def wiki_titulo(t: str) -> str:
    if t == "1999/00":
        return "1999–2000 Campionato Sammarinese di Calcio"
    return f"{t[:4]}–{t[-2:]} Campionato Sammarinese di Calcio"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF (tabless/), pelo ano do fim: sanm86 ... sanm09 (1999/2000 = sanm00) e, desde 2009/10,
    com 4 dígitos (sanm2010 ... sanm2026)."""
    f = ano_fim(t)
    return f"sanm{str(f)[-2:]}" if f < 2010 else f"sanm{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tabless/{rsssf_nome(t)}.html"
