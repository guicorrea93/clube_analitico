"""Soccerway (3ª fonte da par-2, achada pela revisão em 10/12/2026): o feed de resultados embutido na página
https://int.soccerway.com/paraguay/division-intermedia-<ano>/results/ (formato Flashscore), 2010-2024. A página só traz a
parte final da temporada (o 2º turno, mais ou menos: 103 a 112 jogos por ano, de 240); o resto o site carrega por JavaScript.

- baixar: grava só o feed (data/coleta/par-2/soccerway/sw_<ano>.txt), não a página inteira;
- jogos(ano): [{"data", "rodada", "m", "v", "gm", "gv"}] com os nomes do Soccerway; o dia é o do Paraguai (hora UTC - 4: os
  jogos de verão, UTC-3, ficam no mesmo dia).

Uso: python coleta/par-2/soccerway.py [ano ...]   (sem ano: baixa 2010-2024, menos 2020)
"""
from __future__ import annotations

import datetime as dt
import re
import sys
import time
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "par-2" / "soccerway"
URL = "https://int.soccerway.com/paraguay/division-intermedia-{ano}/results/"
ANOS = [a for a in range(2010, 2025) if a != 2020]
# grafias do Soccerway que clubes_par2.clube() não reconhece -> grafia que ele reconhece (conferidas pelos clubes de cada ano)
NOMES = {"Cora": "Cerro Corá", "Diaz": "General Díaz", "Dep. Capiata": "Deportivo Capiatá", "29 de Septiembre FBC": "29 de Setiembre",
         "Sociedad D. P.": "Paranaense FC", "Deportivo Caacupe": "Caacupé FBC", "Cristobal Colon FC": "Cristóbal Colón Ñemby",
         "RI 3 Corrales": "R.I. 3 Corrales", "Encarnacion FC": "Encarnacion"}


def baixar(ano: int) -> Path:
    req = urllib.request.Request(URL.format(ano=ano), headers={"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                                                                             "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"})
    t = urllib.request.urlopen(req, timeout=60).read().decode("utf-8", errors="replace")
    # o feed "results" tem a lista inteira que a página mostra; o "summary-results" é só o resumo (os ~20 últimos jogos)
    m = re.search(r"initialFeeds\[['\"]results['\"]\]\s*=\s*\{\s*data:\s*`([^`]*)`", t)
    if not m:
        raise RuntimeError(f"{ano}: feed não achado na página")
    PASTA.mkdir(parents=True, exist_ok=True)
    arq = PASTA / f"sw_{ano}.txt"
    arq.write_text(f"# {URL.format(ano=ano)} (baixado em {dt.date.today().isoformat()})\n" + m.group(1), encoding="utf-8")
    return arq


def jogos(ano: int | str) -> list[dict]:
    arq = PASTA / f"sw_{ano}.txt"
    if not arq.exists():
        return []
    t = arq.read_text(encoding="utf-8")
    saida = []
    for bloco in t.split("~AA÷")[1:]:
        c = dict(x.split("÷", 1) for x in bloco.split("¬") if "÷" in x)
        if "AE" not in c or "AF" not in c:
            continue
        ts = int(c.get("AD") or 0)
        dia = (dt.datetime.fromtimestamp(ts, dt.timezone.utc) - dt.timedelta(hours=4)).date().isoformat() if ts else None
        gm, gv = c.get("AG", ""), c.get("AH", "")
        saida.append({"data": dia, "rodada": int(r.group(1)) if (r := re.search(r"(\d+)", c.get("ER", ""))) else None,
                      "m": NOMES.get(c["AE"], c["AE"]), "v": NOMES.get(c["AF"], c["AF"]), "gm": int(gm) if gm.isdigit() else None, "gv": int(gv) if gv.isdigit() else None})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for a in [int(x) for x in sys.argv[1:]] or ANOS:
        arq = baixar(a)
        print(a, len(jogos(a)), "jogos ->", arq.name, flush=True)
        time.sleep(2)
