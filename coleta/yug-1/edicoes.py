"""Temporadas do campeonato iugoslavo (yug-1), de 1923 a 1991/92.

Escopo (Guilherme, 22/12/2026, opção A e identidade 1): os títulos da lista de campeões da RSSSF (tablesj/joegchamp.html)
de 1923 a 1990/91 (os 62 "tradicionais", que a RSSSF conta sem o 1945), mais o torneio das seleções de 1945 (campeã: a
Sérvia), o 1945/46 (Crvena zvezda: só o grupo final sérvio, título reconhecido pela federação sérvia em 2019) e o 1991/92
(sem os clubes croatas e eslovenos; a srb-1 começa em 1992/93). São 65 edições. No entreguerras entram todas as fases
nacionais da RSSSF (qualificação, grupos e fase final), sem as ligas regionais (podsavez). Ficam de fora o 1934
(cancelado), o torneio de 1935/36 (abandonado em 15/12/1935, antes do mata-mata de 1936), 1940/41 a 1944/45, as copas de
inverno, o Opozicioni Kup, as qualificações para a temporada seguinte e as barragens com a 2ª divisão.

A chave de cada temporada é texto: "1936" (o mata-mata de 1936) e "1936/37" (a liga) não colidem; o mesmo com "1952" e
"1952/53".
"""
from __future__ import annotations

from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
DADOS = RAIZ / "data" / "coleta" / "yug-1"
CACHE = RAIZ / "data" / "cache"


def _t(a: int) -> str:
    return f"{a}/{str(a + 1)[-2:]}"


ENTREGUERRAS = [str(a) for a in range(1923, 1934)] + ["1934/35", "1936", "1936/37", "1937/38", "1938/39", "1939/40"]
LIGA = [_t(a) for a in (1946, 1947, 1948)] + ["1950", "1951", "1952"] + [_t(a) for a in range(1952, 1992)]
TEMPORADAS = ENTREGUERRAS + ["1945", "1945/46"] + LIGA
# a base de 1923 a 1986/87 é a RSSSF jogo a jogo; de 1987/88 a 1991/92, a matriz da Wikipédia (a RSSSF não tem os jogos)
SO_MATRIZ = {"1987/88", "1988/89", "1989/90", "1990/91", "1991/92"}
# empate decidido nos pênaltis (os "pênaltis do Šajber"): 1 ponto para quem venceu a disputa, 0 para quem perdeu
PENALTIS = {"1988/89", "1989/90", "1990/91", "1991/92"}


def ano_inicio(t: str) -> int:
    return int(t[:4])


def ano_fim(t: str) -> int:
    return int(t[:4]) + 1 if "/" in t else int(t[:4])


def nome_oficial(t: str) -> str:
    a = ano_inicio(t)
    if t == "1945":
        return "Torneio Federal de 1945"
    if t == "1945/46":
        return "Campeonato da Sérvia de 1945/46 (grupo final)"
    if a < 1940:
        return "Campeonato Estatal (Državno prvenstvo)"
    return "Prva savezna liga"


def pais_liga(t: str) -> str:
    a = ano_inicio(t)
    return ("Reino dos Sérvios, Croatas e Eslovenos" if a < 1930 else "Reino da Iugoslávia" if a < 1941 else
            "Iugoslávia Federal Democrática" if a < 1946 else "RFS Iugoslávia" if a < 1992 else "RF Iugoslávia")


def wiki_titulo(t: str) -> str:
    """"1923 Yugoslav Football Championship" a "1933"; "1935" (o 1934/35); "1936"; "1936–37" a "1939–40"; "1945
    Yugoslav Football Tournament"; "1946–47 Yugoslav First League" ... "1991–92", com "1950", "1951" e "1952" no ano civil.
    O 1945/46 não tem artigo."""
    if t == "1945/46":
        return ""
    if t == "1945":
        return "1945 Yugoslav Football Tournament"
    a = ano_inicio(t)
    if a < 1946:
        rot = "1935" if t == "1934/35" else f"{t[:4]}–{t[-2:]}" if "/" in t else t
        return f"{rot} Yugoslav Football Championship"
    rot = t if "/" not in t else f"{t[:4]}–{t[-2:]}"
    return f"{rot} Yugoslav First League"


def rsssf_nome(t: str) -> str:
    """A página da temporada na RSSSF, pelo ano do fim: tabless/shs23.html (1923), tablesj/joeg24.html ... joeg92.html
    (1934/35 = joeg35; 1936 = joeg36, com o torneio abandonado de 1935/36; 1950, 1951, 1952 = joeg50, joeg51, joeg52)."""
    if t == "1923":
        return "shs23"
    return f"joeg{str(ano_fim(t))[-2:]}"


def rsssf_url(t: str) -> str:
    n = rsssf_nome(t)
    return f"https://www.rsssf.org/{'tabless' if n.startswith('shs') else 'tablesj'}/{n}.html"
