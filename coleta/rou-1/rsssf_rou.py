"""Leitor da página roemhist.html da RSSSF (Romênia, 1909/10 a 1997/98).

secao(t): o texto da temporada (o bloco que começa na linha "1921/22", a última vez que ela aparece: a primeira é o
índice do topo).
mata(t): os jogos do campeonato nacional em mata-mata (1921/22 a 1931/32), fase a fase, só a parte "(National):" quando
a página separa as fases regionais (fora do escopo):
    Quarterfinal:
    -------------
    Chinezul Timisoara-NSE Sibiu wo.            (W.O.)
    Staruinta Oradea-Victoria Cluj 2-2,0-2      (jogo e desempate; também "2-2 en 4-3" e "5-3 and 0-0")
    Brasovia Brasov-Venus Bucuresti 1-1,wo.     (empate e W.O. no desempate)
    AMTE Arad bye.                              (passou sem jogo)
"""
from __future__ import annotations

import html
import re
from pathlib import Path

FASES = {"preliminary": "Preliminar", "1st preliminary": "Preliminar", "2nd preliminary": "2ª preliminar",
         "1st round": "Primeira fase", "2nd round": "Segunda fase", "quarterfinal": "Quartas de final",
         "repeat quarterfinal": "Quartas de final", "semifinal": "Semifinal", "final": "Final"}
ORDEM = ["Preliminar", "2ª preliminar", "Primeira fase", "Segunda fase", "Quartas de final", "Semifinal", "Final"]
SEP = r"\s*(?:,|\ben\b|\band\b)\s*"
PLACAR = r"(?:\d+-\d+|wo\.?)"
JOGO = re.compile(r"^\s*(\S.*?)-([A-ZĂÂÎȘȚŞŢ].*?)\s+(" + PLACAR + r"(?:" + SEP + PLACAR + r")*)\s*(\(\*+\))?\s*(.*)$")


def texto(arq: Path) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", arq.read_bytes().decode("latin-1"))).replace("\r", "")


def secao(txt: str, t: str) -> str:
    ks = list(re.finditer(rf"(?m)^{re.escape(t)}\s*$", txt))
    if not ks:
        return ""
    i = ks[-1].end()
    prox = re.search(r"(?m)^\d{4}(?:/\d{2})?\s*$", txt[i:])
    return txt[i:i + prox.start()] if prox else txt[i:]


def mata(txt: str, t: str) -> list[dict]:
    """[{fase, nm, nv, placares: [(gm, gv) ou "wo"], nota, bye}] na ordem da página."""
    res, fase = [], None
    sec = secao(txt, t)
    if "(National):" in sec:   # a parte "(Regional):" de antes fica fora do escopo
        sec = sec.split("(National):", 1)[1]
    for l in sec.split("\n"):
        s = l.strip()
        m = re.match(r"^([A-Za-z0-9 ]+):\s*$", s)
        if m:
            k = m.group(1).strip().lower()
            if k not in FASES and k not in ("champions",):
                raise SystemExit(f"{t}: fase do mata-mata sem tradução: {m.group(1)!r}")
            fase = FASES.get(k)
            continue
        if fase is None or not s or s.startswith("-"):
            continue
        b = re.match(r"^(\S.*?)\s+bye\.?\s*$", s)
        if b:
            res.append({"fase": fase, "nm": b.group(1).strip(), "nv": None, "placares": [], "nota": None, "bye": True})
            continue
        m = JOGO.match(s)
        if not m:
            continue
        pl = []
        for p in re.split(SEP, m.group(3)):
            x = re.match(r"(\d+)-(\d+)", p)
            pl.append((int(x.group(1)), int(x.group(2))) if x else "wo")
        nota = " ".join(x for x in (m.group(4), m.group(5)) if x and x.strip()) or None
        res.append({"fase": fase, "nm": m.group(1).strip(), "nv": m.group(2).strip(), "placares": pl, "nota": nota,
                    "bye": False})
    return res


def notas(txt: str, t: str) -> list[str]:
    """As notas "(*) ..." e "NB: ..." da seção da temporada (para o relatório)."""
    return [re.sub(r"\s+", " ", x).strip() for x in re.findall(r"(?ms)^(?:\(\*+\)|NB:)\s*(.*?)(?=^\s*$)", secao(txt, t))]
