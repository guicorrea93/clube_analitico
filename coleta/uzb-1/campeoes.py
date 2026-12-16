"""Campeão de cada temporada da liga uzbeque pela lista da RSSSF (data/coleta/uzb-1/rsssf/oezchamp.html, parte "since
independence": "1993    Neftchi Ferghana"), de 1992 em diante (escopo de 16/12/2026; o campeonato da república
soviética, de 1926 a 1991, fica de fora). A lista não tem o vice (vem da tabela; importar.py).

1992: título dividido ("Neftchi Ferghana and Pakhtakor Toshkent (shared)"; os dois com 51 pontos, sem jogo extra).
Pela D-07, o campeão é o primeiro da tabela da RSSSF (o Pakhtakor, pelo saldo de gols), o outro vai em co_campeao e o
vice fica vazio.

Uso como biblioteca: lista() -> [{"temporada": "1992", "campeao", "co_campeao", "vice": nome de exibição ou None}];
para conferir: python coleta/uzb-1/campeoes.py
"""
from __future__ import annotations

import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_uzb import clube  # noqa: E402

DADOS = AQUI.parent.parent / "data" / "coleta" / "uzb-1"
DIVIDIDO = {"1992": ("Pakhtakor", "Neftchi Fergana")}   # (campeão: o 1º da tabela; co-campeão)


def _c(txt: str | None, tp: str) -> str | None:
    if not txt:
        return None
    c = clube(txt, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na lista de campeões: {txt!r} ({tp}; acrescente em clubes_uzb.REGRAS)")
    return c


def lista() -> list[dict]:
    b = (DADOS / "rsssf" / "oezchamp.html").read_bytes()
    t = html.unescape(re.sub(r"<[^>]+>", "", b.decode("latin-1")))
    t = t[t.find("since independence"):t.find("Number of Titles")]
    saida = []
    for linha in t.split("\n"):
        m = re.match(r"^(\d{4})\s+(.+?)\s*$", linha)
        if not m:
            continue
        tp = m.group(1)
        if re.search(r"(?i)\(shared\)", m.group(2)):
            nomes = [_c(n.strip(), tp) for n in re.sub(r"(?i)\(shared\)", "", m.group(2)).split(" and ")]
            camp, co = DIVIDIDO[tp]
            assert sorted(nomes) == sorted([camp, co]), (tp, nomes)
            saida.append({"temporada": tp, "campeao": camp, "co_campeao": co, "vice": None})
            continue
        saida.append({"temporada": tp, "campeao": _c(m.group(2).strip(), tp), "co_campeao": None, "vice": None})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in lista():
        print(x["temporada"], "|", x["campeao"], "|", x["co_campeao"] or "")
