"""Soccerway (pendências de fonte, 26/12/2026): os jogos da página de resultados
https://www.soccerway.com/bahrain/premier-league-<rótulo>/results/ (formato Flashscore).

A página traz embutido o feed "results" (~AA÷id ¬AD÷início unix em UTC ¬ER÷rodada ¬AE÷mandante ¬AF÷visitante ¬AG÷gols do
mandante ¬AH÷gols do visitante), só com os ~90 a 104 últimos jogos da temporada. Cache: data/cache/sw-bhr-1/<rótulo>.html
(fora do git). Os nomes passam pelo clubes_bhr.clube; a "Rele Final" (repescagem) fica fora.

- jogos(tp): [{"id", "data", "hora", "rodada", "mandante", "visitante", "gm", "gv"}], com a data e a hora do Bahrein
  (Asia/Bahrain, UTC+3); [] sem o cache.

Uso no importar.py (só onde fecha com a tabela da RSSSF, como o resto da liga):
- 2010/11: os jogos (a RSSSF só tem a tabela): os 55 entre os 8 clubes da tabela fecham a tabela da RSSSF clube a
  clube; os do Al-Shabab e do Malkiya (anulados) e o Al-Hala 1-0 Al-Najma (explicacoes.SW_FORA) ficam fora;
- 2011/12: a data dos jogos da matriz da Wikipédia (o mesmo par e placar), 2 jogos que a matriz não tem e 1 placar
  (explicacoes.SW_PLACAR);
- 2025/26: a data e a hora do jogo que o ogol copiou de outra rodada (o mesmo par e placar da matriz).

Uso: python coleta/bhr-1/soccerway.py <rótulo ...>   (baixa; ex.: 2010-2011 2011-2012)
"""
from __future__ import annotations

import datetime as dt
import re
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_bhr import clube  # noqa: E402

RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "sw-bhr-1"
URL = "https://www.soccerway.com/bahrain/premier-league-{}/results/"
BAH = ZoneInfo("Asia/Bahrain")


def rotulo(tp: str) -> str:
    """"2011/12" -> "2011-2012"."""
    ini = int(tp[:4])
    return f"{ini}-{ini + 1}" if "/" in tp else str(ini)


def baixar(rot: str) -> Path:
    sys.path.insert(0, str(AQUI.parent / "comum-asia"))
    from baixar import pegar   # noqa: E402
    arq = CACHE / f"{rot}.html"
    pegar(URL.format(rot), arq, espera=3)
    return arq


def jogos(tp: str) -> list[dict]:
    arq = CACHE / f"{rotulo(tp)}.html"
    if not arq.exists():
        return []
    t = arq.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"initialFeeds\[['\"]results['\"]\]\s*=\s*\{\s*data:\s*`([^`]*)`", t)
    if not m:
        return []
    saida, fase = [], ""
    for parte in re.split(r"~(?=ZA÷|AA÷)", m.group(1)):
        if parte.startswith("ZA÷"):
            fase = parte[3:].split("¬", 1)[0].strip()
            continue
        if not parte.startswith("AA÷") or fase != "BAHRAIN: Premier League":   # sem a "Rele Final"
            continue
        c = dict(x.split("÷", 1) for x in parte.split("¬") if "÷" in x)
        if not c.get("AG", "").isdigit() or not c.get("AH", "").isdigit():
            continue
        quando = dt.datetime.fromtimestamp(int(c["AD"]), dt.timezone.utc).astimezone(BAH)
        rod = re.match(r"Round (\d+)$", c.get("ER", ""))
        saida.append({"id": c["AA"], "data": quando.date().isoformat(), "hora": quando.strftime("%H:%M"),
                      "rodada": int(rod.group(1)) if rod else None, "mandante": clube(c["AE"]) or c["AE"],
                      "visitante": clube(c["AF"]) or c["AF"], "gm": int(c["AG"]), "gv": int(c["AH"])})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for r in sys.argv[1:]:
        print(r, baixar(r))
