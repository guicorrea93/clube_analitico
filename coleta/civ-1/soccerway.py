"""Soccerway (2ª fonte dos jogos de 2011 e 2012, decisão D-78 / D-CIV1-3 do Guilherme, 16/12/2026): o feed de resultados
embutido na página https://int.soccerway.com/ivory-coast/ligue-1-<ano>/results/ (formato Flashscore). A RSSSF só traz as
tabelas desses dois anos; o feed traz os jogos que a página mostra (105 em 2011, 106 em 2012, de 120), com data e rodada.

- extrair: grava só o feed (data/coleta/civ-1/soccerway/sw_<ano>.txt) a partir da página baixada pela revisão em 16/12/2026
  (data/cache/revisao/CIV1/sw_<ano>.html, revisao/CIV1/baixar_sw.py), sem baixar de novo;
- jogos(ano): [{"id", "data", "rodada", "m", "v", "gm", "gv"}] com os nomes do Soccerway; o dia é o da Costa do Marfim (UTC+0).
  A rodada é a do Soccerway ("Round 3"), que recomeça no grupo do título.

Uso: python coleta/civ-1/soccerway.py [ano ...]   (sem ano: 2011 e 2012)
"""
from __future__ import annotations

import datetime as dt
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "civ-1" / "soccerway"
CACHE = RAIZ / "data" / "cache" / "revisao" / "CIV1"
URL = "https://int.soccerway.com/ivory-coast/ligue-1-{ano}/results/"
ANOS = [2011, 2012]
# grafias do Soccerway que clubes_civ.clube() não reconhece -> grafia que ele reconhece
NOMES = {"Stella Adjame": "Stella Club d'Adjamé", "Academie de FAD": "AFAD", "ASI d'Abengourou": "ASI",
         "SO Armee": "SOA", "Bassam": "USC Bassam"}


def extrair(ano: int) -> Path:
    t = (CACHE / f"sw_{ano}.html").read_text(encoding="utf-8", errors="replace")
    # o feed "results" tem a lista inteira que a página mostra; o "summary-results" é só o resumo
    m = re.search(r"initialFeeds\[['\"]results['\"]\]\s*=\s*\{\s*data:\s*`([^`]*)`", t)
    if not m:
        raise RuntimeError(f"{ano}: feed não achado na página")
    PASTA.mkdir(parents=True, exist_ok=True)
    arq = PASTA / f"sw_{ano}.txt"
    arq.write_text(f"# {URL.format(ano=ano)} (baixado pela revisão em 2026-12-16)\n" + m.group(1), encoding="utf-8")
    return arq


def jogos(ano: int | str) -> list[dict]:
    arq = PASTA / f"sw_{ano}.txt"
    if not arq.exists():
        return []
    t = arq.read_text(encoding="utf-8")
    saida, vistos = [], set()
    for bloco in t.split("~AA÷")[1:]:
        jid = bloco.split("¬", 1)[0]
        if jid in vistos:   # o feed repete a última rodada (mesmo id): conta uma vez
            continue
        vistos.add(jid)
        c = dict(x.split("÷", 1) for x in bloco.split("¬") if "÷" in x)
        if "AE" not in c or "AF" not in c:
            continue
        ts = int(c.get("AD") or 0)
        dia = dt.datetime.fromtimestamp(ts, dt.timezone.utc).date().isoformat() if ts else None
        gm, gv = c.get("AG", ""), c.get("AH", "")
        saida.append({"id": jid, "data": dia, "rodada": int(r.group(1)) if (r := re.search(r"(\d+)", c.get("ER", ""))) else None,
                      "m": NOMES.get(c["AE"], c["AE"]), "v": NOMES.get(c["AF"], c["AF"]),
                      "gm": int(gm) if gm.isdigit() else None, "gv": int(gv) if gv.isdigit() else None})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for a in [int(x) for x in sys.argv[1:]] or ANOS:
        arq = extrair(a)
        print(a, len(jogos(a)), "jogos ->", arq.name, flush=True)
