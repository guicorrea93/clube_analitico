"""Soccerway (pendências de fonte, 25/12/2026): os jogos de 2010/11, 2011/12 e 2012/13 da página de resultados
https://www.soccerway.com/jordan/premier-league-<rótulo>/results/ (formato Flashscore).

A página traz embutido o feed "results" (~AA÷id ¬AD÷início unix em UTC ¬ER÷rodada ¬AE÷mandante ¬AF÷visitante ¬AG÷gols do
mandante ¬AH÷gols do visitante), só com os ~104 últimos jogos da temporada (a página não mostra o começo: o resto vem por
um feed que pede assinatura e não é baixado). Cache: data/cache/sw-jor-1/<rótulo>.html (fora do git; a lista das
temporadas em data/cache/sw-jor-1/archive.html). Saída: data/coleta/jor-1/soccerway/<rótulo>.json.

- jogos(tp): [{"id", "data", "hora", "rodada", "fase", "mandante", "visitante", "gm", "gv"}] com os nomes do Soccerway;
  data e hora na hora de Amã (Asia/Amman). A "Play Out" do Soccerway é o desempate do título (2011/12) ou a repescagem
  (2010/11), que ficam fora da liga.

Uso no importar.py (só onde fecha com a RSSSF, como o resto da liga):
- 2012/13: a data dos 6 jogos da rodada 15 (a RSSSF repete a da 14), com o mesmo mando e placar;
- 2011/12: a data dos jogos da matriz da Wikipédia (o mesmo mando e placar) e os jogos que faltam nela;
- 2010/11: os jogos (a RSSSF só tem a tabela), quando fecham com a tabela da RSSSF.

Uso: python coleta/jor-1/soccerway.py [rótulo ...]   (padrão: 2010-2011 2011-2012 2012-2013)
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "sw-jor-1"
PASTA = RAIZ / "data" / "coleta" / "jor-1" / "soccerway"
URL = "https://www.soccerway.com/jordan/premier-league-{}/results/"
ROTULOS = ["2010-2011", "2011-2012", "2012-2013"]
AMA = ZoneInfo("Asia/Amman")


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


def extrair(rot: str) -> list[dict]:
    t = (CACHE / f"{rot}.html").read_text(encoding="utf-8", errors="replace")
    m = re.search(r"initialFeeds\[['\"]results['\"]\]\s*=\s*\{\s*data:\s*`([^`]*)`", t)
    if not m:
        raise RuntimeError(f"{rot}: feed não achado na página")
    saida, vistos, fase = [], set(), ""
    for parte in re.split(r"~(?=ZA÷|AA÷)", m.group(1)):
        if parte.startswith("ZA÷"):
            fase = parte[3:].split("¬", 1)[0]
            continue
        if not parte.startswith("AA÷"):
            continue
        jid = parte[3:].split("¬", 1)[0]
        if jid in vistos:   # o feed repete a última rodada (o mesmo id): conta uma vez
            continue
        vistos.add(jid)
        c = dict(x.split("÷", 1) for x in parte.split("¬") if "÷" in x)
        if "AE" not in c or "AF" not in c:
            continue
        ts = int(c.get("AD") or 0)
        local = dt.datetime.fromtimestamp(ts, dt.timezone.utc).astimezone(AMA) if ts else None
        gm, gv = c.get("AG", ""), c.get("AH", "")
        saida.append({"id": jid, "data": local.date().isoformat() if local else None,
                      "hora": local.strftime("%H:%M") if local else None, "rodada": c.get("ER", ""),
                      "fase": fase, "mandante": c["AE"], "visitante": c["AF"],
                      "gm": int(gm) if gm.isdigit() else None, "gv": int(gv) if gv.isdigit() else None})
    return sorted(saida, key=lambda g: (g["data"] or "", g["id"]))


def jogos(tp: str) -> list[dict]:
    arq = PASTA / f"{rotulo(tp)}.json"
    return json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else []


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for r in sys.argv[1:] or ROTULOS:
        if not (CACHE / f"{r}.html").exists():
            baixar(r)
        js = extrair(r)
        (PASTA / f"{r}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{r}: {len(js)} jogos ({js[0]['data']} a {js[-1]['data']})" if js else f"{r}: nenhum jogo", flush=True)
