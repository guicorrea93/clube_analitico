"""Temporadas do campeonato moldavo (mda-1), de 1992 a 2025/26.

Escopo (Guilherme, 23/12/2026, opção A e identidade 1): a liga da Moldávia independente, os 35 títulos "since
independence" da RSSSF (tablesm/moldchamp.html): 1992, 1992/93 a 2016/17, 2017, 2018, 2019 e 2020/21 a 2025/26 (Divizia
Națională até 2021/22, Super Liga de 2022/23 a 2024/25, Liga em 2025/26). Entram as fases dentro da liga (1998/99 com os
grupos do título e do rebaixamento; Faza 1 e Faza 2 desde 2022/23) e o desempate pelo título de 2016/17 (Sheriff x Dacia,
30/05/2017). Ficam de fora o campeonato da RSS da Moldávia (1940, 1945 a 1991/92), as barragens e 2026/27.

1992: primavera, a 1ª temporada do país independente; outono-primavera de 1992/93 a 2016/17; o outono de transição de
2017 (julho a novembro); ano civil em 2018 e 2019; outono-primavera desde 2020/21 (começou em julho de 2020).

A chave de cada temporada: "1992", "1992/93" ... "2016/17", "2017", "2018", "2019", "2020/21" ... "2025/26".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "mda-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


TEMPORADAS = (["1992"] + [_t(a) for a in range(1992, 2017)] + ["2017", "2018", "2019"]
              + [_t(a) for a in range(2020, 2026)])
GRUPOS: list[str] = []
INTERROMPIDA: set = set()
# a edição do ogol pelo id (o rótulo é o ano do fim até 2014/15, e há dois "2017": 99495 = 2016/17, 111690 = 2017); as de
# 1992 a 2006/07 vêm vazias
OGOL_ID: dict[str, str] = {
    "2007/08": "2014", "2008/09": "2294", "2009/10": "14698", "2010/11": "15517", "2011/12": "23801", "2012/13": "53170",
    "2013/14": "59396", "2014/15": "70438", "2015/16": "88524", "2016/17": "99495", "2017": "111690", "2018": "123087",
    "2019": "132311", "2020/21": "142737", "2021/22": "156077", "2022/23": "165995", "2023/24": "175892",
    "2024/25": "187472", "2025/26": "212931", "2026/27": "220405",
}
OGOL_ROTULO: dict[str, str] = {}
RSSSF_PAGINA: dict[str, str] = {"2017": "mold2017a", "2018": "mold2018", "2019": "mold2019", "2020/21": "mold2020"}
OGOL_DESDE = "2007/08"   # o ogol tem os jogos desde 2007/08 (as edições de 1992 a 2006/07 vêm vazias)


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ogol_competicao(t: str) -> str:
    return "liga-moldava"


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1 if "/" in t else int(t[:4])


def janela(t: str) -> tuple[str, str]:
    """Primeiro e último dia possíveis da temporada (para achar data do ogol com o ano errado)."""
    if "/" in t:
        return f"{ano_inicio(t)}-06-15", f"{ano_inicio(t) + 1}-07-31"
    if t == "2017":
        return "2017-06-15", "2017-12-31"
    return f"{t}-01-01", f"{t}-12-31"


def nome_oficial(t: str) -> str:
    if t == "2025/26":
        return "Liga da Moldávia"
    return "Super Liga da Moldávia" if ano_inicio(t) >= 2022 else "Divizia Națională"


def wiki_titulo(t: str) -> str:
    fim = "Moldovan Liga" if t == "2025/26" else "Moldovan Super Liga" if ano_inicio(t) >= 2022 else \
        "Moldovan National Division"
    if t == "1999/00":
        return f"1999–2000 {fim}"
    if "/" in t:
        return f"{t[:4]}–{t[-2:]} {fim}"
    return f"{t} {fim}"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF (tablesm/): pelo ano do fim, mold92 ... mold09 (1992 = mold92, 1992/93 = mold93,
    1999/2000 = mold00) e, desde 2009/10, com 4 dígitos (mold2010 ... mold2017); depois, 2017 = mold2017a, 2018 e 2019 pelo
    ano, 2020/21 = mold2020 e, desde 2021/22, de novo pelo ano do fim (mold2022 ... mold2026)."""
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    f = ano_fim(t)
    return f"mold{str(f)[-2:]}" if f < 2010 else f"mold{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesm/{rsssf_nome(t)}.html"
