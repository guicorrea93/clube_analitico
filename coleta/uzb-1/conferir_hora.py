"""Confere a hora local do site da liga (pfl.uz, baixar_pfl.py) com a das páginas de temporada dos clubes na Wikipédia en
(data/coleta/uzb-1/wikipedia/clubes/<ano>_FC_Bunyodkor_season.txt e <ano>_Pakhtakor_..._season.txt, baixadas com
action=raw em 25/12/2026). Essas páginas dão, em cada "football box collapsible", a data, a hora em "UZT (UTC+5)", os
dois clubes e o placar. Pendências de fonte de 25/12/2026 (UZB1-020: a hora só volta com uma fonte da hora local
conferida).

O jogo é o mesmo quando a data e o placar são iguais e o clube da página está no jogo do site. Imprime, por temporada,
quantos têm a mesma hora e os que não têm.

Uso: python coleta/uzb-1/conferir_hora.py
"""
from __future__ import annotations

import json
import re
import sys
from collections import Counter
from datetime import datetime, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
DADOS = AQUI.parent.parent / "data" / "coleta" / "uzb-1"
MESES = "january february march april may june july august september october november december".split()


def caixas(txt: str) -> list[dict]:
    saida = []
    for b in re.split(r"\{\{\s*football box collapsible", txt, flags=re.I)[1:]:
        campo = {}
        for k in ("date", "time", "team1", "team2", "score"):
            m = re.search(rf"\|\s*{k}\s*=\s*([^\n|]*(?:\[\[[^\]]*\]\][^\n|]*)*)", b)
            campo[k] = m.group(1).strip() if m else ""
        d = re.search(r"(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})", campo["date"])
        h = re.match(r"(\d{1,2}):(\d{2})", campo["time"])
        sc = re.search(r"(\d+)\s*(?:&ndash;|–|-|:)\s*(\d+)", campo["score"])
        if not (d and h and sc) or d.group(2).lower() not in MESES:
            continue
        data = f"{d.group(3)}-{MESES.index(d.group(2).lower()) + 1:02d}-{int(d.group(1)):02d}"
        saida.append({"data": data, "hora": f"{int(h.group(1)):02d}:{h.group(2)}", "gm": int(sc.group(1)),
                      "gv": int(sc.group(2)), "t1": campo["team1"], "t2": campo["team2"]})
    return saida


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    for arq in sorted((DADOS / "wikipedia" / "clubes").glob("*_season.txt")):
        ano = arq.name[:4]
        site = DADOS / "pfl" / f"{ano}.json"
        if not site.exists():
            continue
        clube = "Bunyodkor" if "Bunyodkor" in arq.name else "Pakhtakor"
        jogos = []
        for p in json.loads(site.read_text(encoding="utf-8")):
            if not p["inicio_utc"]:
                continue
            h = datetime.fromisoformat(p["inicio_utc"].replace("Z", "+00:00")) + timedelta(hours=5)
            jogos.append(dict(p, data=h.date().isoformat(), hora=h.strftime("%H:%M")))
        c, difs = Counter(), []
        for x in caixas(arq.read_text(encoding="utf-8")):
            p = next((p for p in jogos if p["data"] == x["data"] and (p["gm"], p["gv"]) == (x["gm"], x["gv"])
                      and clube in (p["m"] + " " + p["v"])), None)
            if not p:
                c["sem par no site"] += 1
                continue
            if p["hora"] == x["hora"]:
                c["mesma hora"] += 1
            else:
                c["outra hora"] += 1
                difs.append(f"{x['data']} {p['m']} x {p['v']}: site {p['hora']}, Wikipédia {x['hora']}")
        print(ano, clube, dict(c), difs[:5])


if __name__ == "__main__":
    main()
