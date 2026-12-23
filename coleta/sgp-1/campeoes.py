"""Campeão de cada temporada da liga de Singapura pela lista da RSSSF (data/coleta/sgp-1/rsssf/singchamp.html), de 1975
a 2025/26 (escopo de 23/12/2026, opção A: a National Football League Division One de 1975 a 1987, a FAS Premier
League de 1988 a 1995 e a S.League/Singapore Premier League de 1996 a 2025/26; 2026/27, em andamento, fica de fora). A
lista vem em blocos com o nome de cada liga ("Singapore National Football League", "FAS Premier League", "S-League") e
uma linha por temporada ("1975    Geylang Internationals"); a liga da FAS de 1904 a 1974, antes, não entra ("NB: in
1975 the Football League was revamped from 118 clubs to 30").

A lista só tem o campeão: o vice vem da tabela (importar.py) ou da Wikipédia (explicacoes.VICE). 1995: o campeão é o
Geylang International (decisão do Guilherme de 23/12/2026; explicacoes.CAMPEAO), e não a seleção de Singapura
("Singapore Lions (national team)"), que a lista dá.

Uso como biblioteca: lista() -> [{"temporada": "1975" | "2024/25", "campeao", "co_campeao", "vice", "placar",
"sem_campeao", "campeao_motivo"}]; para conferir: python coleta/sgp-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_sgp import clube  # noqa: E402
from explicacoes import CAMPEAO  # noqa: E402
from ler_rsssf import PASTA  # noqa: E402


def _c(txt: str | None, tp: str) -> str | None:
    if not txt:
        return None
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_sgp.REGRAS)")
    return c


def _texto() -> str:
    t = (PASTA / "singchamp.html").read_bytes().decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


def lista_rsssf() -> list[dict]:
    """As linhas da lista como a RSSSF dá (sem as trocas de explicacoes.CAMPEAO)."""
    t = _texto()
    t = t[t.find("Singapore National Football League"):t.find("Number of Titles")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.*?)\s*$", linha)
        if not m:
            continue
        tp, camp = m.group(1), re.sub(r"\s*\(national team\)", "", m.group(2))
        saida.append({"temporada": tp, "campeao": _c(camp, tp), "nome_lista": m.group(2), "co_campeao": None,
                      "vice": None, "placar": "", "sem_campeao": "", "campeao_motivo": ""})
    return saida


def lista() -> list[dict]:
    saida = lista_rsssf()
    for x in saida:
        if x["temporada"] in CAMPEAO:
            x["campeao"], x["campeao_motivo"] = CAMPEAO[x["temporada"]]
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"], "|", x["nome_lista"], "|", x["campeao_motivo"][:40])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
