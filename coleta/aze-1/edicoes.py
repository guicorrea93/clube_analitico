"""Temporadas do campeonato azerbaijano (aze-1), de 1992 a 2025/26.

Escopo (Guilherme, 16/12/2026, opção A e identidade 1): a Top League (1992 a 2006/07) e a Premier League (desde 2007/08),
as 33 temporadas com campeão desde a independência (Qarabağ 12, Neftçi 9, Kəpəz 3, FK Bakı, İnter Bakı e Şamkir 2,
Turan, Xəzər-Lənkəran e Sabah 1). Ficam de fora 2001/02 (abandonado, com os resultados anulados), 2002/03 (não houve),
os campeonatos da república soviética do Azerbaijão (1928 a 1991, abaixo da liga soviética), as barragens e 2026/27.

A chave de cada temporada: "1992" e "1993" (ano civil) ou "1993/94".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "aze-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


TEMPORADAS = ["1992", "1993"] + [_t(a) for a in range(1993, 2001)] + [_t(a) for a in range(2003, 2026)]
GRUPOS = ["1992", "1993"]   # grupos e depois os grupos finais (1992) ou as semifinais e a final (1993)
INTERROMPIDA: set = set()
# o ogol rotula as temporadas de ano civil pela anterior ("1991/92" = 1992, "1992/93" = 1993): conferido pelas datas
OGOL_ROTULO = {"1992": "1991/92", "1993": "1992/93"}
# a RSSSF: a página de cada temporada pelo ano do fim (azer92.html = 1992, azer93.html = 1993, azer94.html = 1993/94);
# 2003/04 é azer03a.html (azer03.html é a de 2002/03, que não houve)
RSSSF_PAGINA = {"2003/04": "azer03a"}


def ogol_rotulo(t: str) -> str:
    return OGOL_ROTULO.get(t, t)


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + (1 if "/" in t else 0)


def nome_oficial(t: str) -> str:
    return "Premier League" if ano_inicio(t) >= 2007 else "Top League"


def wiki_titulo(t: str) -> str:
    a = ano_inicio(t)
    base = "Azerbaijan Premier League" if a >= 2007 else "Azerbaijan Top League"
    if "/" not in t:
        return f"{a} {base}"
    return f"{a}–{a + 1 if a == 1999 else str(a + 1)[-2:]} {base}"


def rsssf_nome(t: str) -> str:
    if t in RSSSF_PAGINA:
        return RSSSF_PAGINA[t]
    f = ano_fim(t)
    return f"azer{str(f)[-2:]}" if f < 2010 else f"azer{f}"


def rsssf_url(t: str) -> str:
    return f"https://www.rsssf.org/tablesa/{rsssf_nome(t)}.html"
