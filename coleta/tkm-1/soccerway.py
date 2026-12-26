"""Soccerway (D-228, 26/12/2026): os jogos de 2010 da página de resultados
https://www.soccerway.com/turkmenistan/yokary-liga-2010/results/ (formato Flashscore). Cópia adaptada do
coleta/jor-1/soccerway.py.

A página traz embutido o feed "results" (~AA÷id ¬AD÷início unix em UTC ¬ER÷rodada ¬AE÷mandante ¬AF÷visitante ¬AG÷gols do
mandante ¬AH÷gols do visitante). Em 2010 o feed tem os 90 jogos. O arquivo do Soccerway começa em 2010 (não tem 2008 nem
2009). Cache: data/cache/sw-tkm-1/<ano>.html (fora do git; a lista das temporadas em data/cache/sw-tkm-1/archive.html).
Saída: data/coleta/tkm-1/soccerway/<ano>.json.

- jogos(tp): [{"id", "data", "hora", "rodada", "mandante", "visitante", "gm", "gv"}] com os nomes do Soccerway; data e
  hora na hora de Aşgabat (Asia/Ashgabat).

Uso no importar.py: só o dia dos jogos da RSSSF de rodada com intervalo de datas ("[Nov 6,7]", "Round 17 [Dec 4,5]"),
com o mesmo mando e o mesmo placar e o dia dentro do intervalo (D-228). Conferência (26/12/2026): nos 87 jogos de 2010
com um dia só na RSSSF e o mesmo par no Soccerway, 77 com o mesmo dia e o mesmo placar e 10 com o dia 1 ou 2 depois
(rodadas 12, 13 e 18); o Soccerway dá o Altyn Asyr x FK Aşgabat da rodada 17 com o mando trocado (fica sem o dia).

Uso: python coleta/tkm-1/soccerway.py [ano ...]   (padrão: 2010)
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
CACHE = RAIZ / "data" / "cache" / "sw-tkm-1"
PASTA = RAIZ / "data" / "coleta" / "tkm-1" / "soccerway"
URL = "https://www.soccerway.com/turkmenistan/yokary-liga-{}/results/"
ROTULOS = ["2010"]
ASB = ZoneInfo("Asia/Ashgabat")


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
    saida, vistos = [], set()
    for parte in re.split(r"~(?=ZA÷|AA÷)", m.group(1)):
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
        local = dt.datetime.fromtimestamp(ts, dt.timezone.utc).astimezone(ASB) if ts else None
        gm, gv = c.get("AG", ""), c.get("AH", "")
        saida.append({"id": jid, "data": local.date().isoformat() if local else None,
                      "hora": local.strftime("%H:%M") if local else None, "rodada": c.get("ER", ""),
                      "mandante": c["AE"], "visitante": c["AF"],
                      "gm": int(gm) if gm.isdigit() else None, "gv": int(gv) if gv.isdigit() else None})
    return sorted(saida, key=lambda g: (g["data"] or "", g["id"]))


def jogos(tp: str) -> list[dict]:
    arq = PASTA / f"{tp}.json"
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
