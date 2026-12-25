"""Jogos do feed embutido na página de resultados do Soccerway (formato Flashscore: ~AA÷id ¬AD÷hora unix ¬ER÷rodada
¬AE÷mandante ¬AF÷visitante ¬AG÷gols do mandante ¬AH÷gols do visitante), para 2011 e 2012 (pendências de fonte,
25/12/2026). Leitor copiado da revisão (revisao/MAS1/sw_ler.py). As páginas ficam em data/cache/sw-mas-1/<ano>.html
(fora do git): https://int.soccerway.com/malaysia/super-league-<ano>/results/. O feed só traz as últimas rodadas da
temporada (2011: as rodadas 7 e 11 a 26, 113 jogos). A data é a do dia em Kuala Lumpur (UTC+8).

Uso: jogos(ano) -> [{"id", "data", "hora", "rodada", "m", "v", "gm", "gv"}] (nomes do Soccerway).
"""
from __future__ import annotations

import datetime as dt
from pathlib import Path

CACHE = Path(__file__).resolve().parent.parent.parent / "data" / "cache" / "sw-mas-1"
UTC8 = dt.timezone(dt.timedelta(hours=8))


def jogos(ano: int) -> list[dict]:
    arq = CACHE / f"{ano}.html"
    if not arq.exists():
        return []
    t = arq.read_text(encoding="utf-8", errors="replace")
    saida, vistos = [], set()
    for bloco in t.split("~AA÷")[1:]:
        jid = bloco.split("¬", 1)[0]
        if jid in vistos:   # o feed repete a última rodada (mesmo id): conta uma vez
            continue
        vistos.add(jid)
        c = dict(x.split("÷", 1) for x in bloco.split("¬") if "÷" in x)
        if "AE" not in c or "AF" not in c or not (c.get("AG", "").isdigit() and c.get("AH", "").isdigit()):
            continue
        ts = int(c.get("AD", "0") or 0)
        quando = dt.datetime.fromtimestamp(ts, UTC8) if ts else None
        rod = c.get("ER", "")
        saida.append({"id": jid, "data": quando.date().isoformat() if quando else None,
                      "hora": quando.strftime("%H:%M") if quando else None,
                      "rodada": int(rod.split()[-1]) if rod.startswith("Round ") and rod.split()[-1].isdigit() else None,
                      "m": c["AE"], "v": c["AF"], "gm": int(c["AG"]), "gv": int(c["AH"])})
    return saida
