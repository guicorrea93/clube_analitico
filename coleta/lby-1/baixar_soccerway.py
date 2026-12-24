"""Jogos do Soccerway (página de resultados da Premier League líbia) para data/coleta/lby-1/soccerway/<rótulo>.json.

A página traz embutido o feed no formato do Flashscore (~AA÷id ¬AD÷hora unix ¬ER÷rodada ¬AE÷mandante ¬AF÷visitante
¬AG÷gols do mandante ¬AH÷gols do visitante), com os ~105 últimos jogos da temporada. A revisão de 16/12 (revisao/LBY1/)
guardou as páginas em data/cache/revisao/LBY1/sw_<rótulo>.html; sem a cópia, a página é baixada (um pedido só).

Usado onde a RSSSF e o ogol não têm o jogo (decisões D-88 e LBY1-008): 2010-2011 (a temporada abandonada: só a tabela na
RSSSF) e 2025-2026 (5 jogos sem placar no ogol).

Uso: python coleta/lby-1/baixar_soccerway.py [rótulo ...]   (padrão: 2010-2011 2025-2026)
"""
from __future__ import annotations

import datetime as dt
import json
import sys
import time
import urllib.request
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent.parent
PASTA = RAIZ / "data" / "coleta" / "lby-1" / "soccerway"
CACHE = RAIZ / "data" / "cache" / "revisao" / "LBY1"
URL = "https://int.soccerway.com/libya/premier-league-{}/results/"
UA = "clube-analitico-coleta/1.0 (uso pessoal)"
ROTULOS = ["2010-2011", "2025-2026"]


def pagina(rotulo: str) -> str:
    arq = CACHE / f"sw_{rotulo}.html"
    if arq.exists() and arq.stat().st_size > 0:
        return arq.read_text(encoding="utf-8", errors="replace")
    time.sleep(2)
    req = urllib.request.Request(URL.format(rotulo), headers={"User-Agent": UA})
    dados = urllib.request.urlopen(req, timeout=60).read()
    CACHE.mkdir(parents=True, exist_ok=True)
    arq.write_bytes(dados)
    return dados.decode("utf-8", "replace")


def jogos(texto: str) -> list[dict]:
    """Os jogos do feed (o feed repete a última rodada com o mesmo id: conta uma vez). Data no dia da Líbia (UTC+2)."""
    saida, vistos = [], set()
    for bloco in texto.split("~AA÷")[1:]:
        jid = bloco.split("¬", 1)[0]
        if jid in vistos:
            continue
        vistos.add(jid)
        c = dict(x.split("÷", 1) for x in bloco.split("¬") if "÷" in x)
        if "AE" not in c or "AF" not in c:
            continue
        ts = int(c.get("AD", "0") or 0)
        dia = dt.datetime.fromtimestamp(ts, dt.timezone(dt.timedelta(hours=2))).date().isoformat() if ts else None
        gm = int(c["AG"]) if c.get("AG", "").isdigit() else None
        gv = int(c["AH"]) if c.get("AH", "").isdigit() else None
        saida.append({"id": jid, "data": dia, "rodada": c.get("ER", ""), "mandante": c["AE"], "visitante": c["AF"],
                      "gols_mandante": gm, "gols_visitante": gv})
    return sorted(saida, key=lambda g: (g["data"] or "", g["id"]))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for r in sys.argv[1:] or ROTULOS:
        js = jogos(pagina(r))
        (PASTA / f"{r}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{r}: {len(js)} jogos ({js[0]['data']} a {js[-1]['data']})" if js else f"{r}: nenhum jogo", flush=True)
