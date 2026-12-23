"""Campeão de cada temporada da liga de Mianmar pela lista da RSSSF (data/coleta/mya-1/rsssf/myanchamp.html, de
09/11/2026, seção "Club Championship": "1995/96 Finance and Revenue (Yangon)", "2010    Yadanarbon FC"), de 1995/96 a
2025/26 (escopo de 23/12/2026, opção A: as 30 edições da contagem "Number of Titles (30, since 1995/96)").

A lista tem dois blocos: a Premier League de Rangum (1995/96 a 2008/09, 14 edições, os rótulos de dois anos da RSSSF; a
Wikipédia usa um ano só, o de fim: "1996" é a 1995/96) e a Myanmar National League (2009/10 em diante). 2021 ("not held":
cancelada antes de começar, pelo golpe militar de fevereiro de 2021) fica sem edição (decisão do Guilherme de
23/12/2026), e 2026/27 (em andamento) fica fora. A lista não dá o vice: ele sai da tabela final, quando há.

Fica fora o que a mesma página traz e não é a 1ª divisão de clubes: o "Interstate and Divisional Championship" (seleções
dos estados e das divisões, 1952 a 2007) e a "Rangoon League Championship" (a liga da cidade, 1947 a 1987/88, com 11
campeões conhecidos).

Uso como biblioteca: lista() -> [{"temporada": "1995/96", "campeao": nome de exibição, "co_campeao": None, "vice": None,
"sem_campeao": ""}]; para conferir: python coleta/mya-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_mya import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "mya-1"
# as temporadas sem edição (decisão do Guilherme de 23/12/2026) e as que ficam fora do escopo
SEM_EDICAO = {"2021", "2026/27"}


def _c(txt: str, tp: str) -> str:
    c = clube(re.sub(r"\s*\(Yangon\)$", "", txt.strip()), tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_mya.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "myanchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1"))).replace("\r", "")
    t = t[t.find("Club Championship"):t.find("Number of Titles")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4}(?:/\d{2})?)\s+(.*?)\s*$", linha)
        if not m or m.group(1) in SEM_EDICAO:
            continue
        tp, camp = m.group(1), m.group(2)
        if not camp or re.search(r"(?i)not held", camp):
            raise SystemExit(f"temporada sem campeão na lista: {tp} ({camp!r}); decida e ponha em SEM_EDICAO")
        saida.append({"temporada": tp, "campeao": _c(camp, tp), "co_campeao": None, "vice": None, "sem_campeao": ""})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    from collections import Counter
    xs = lista()
    for x in xs:
        print(x["temporada"], "|", x["campeao"])
    print(len(xs), Counter(x["campeao"] for x in xs).most_common())
