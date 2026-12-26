"""Conferência do Soccerway e do globalsportsarchive (pendências de fonte, 26/12/2026): os jogos de 2009, 2010, 2011 e
2014 contra o pacote, para o mando e as datas. Não entra no importar.py (as duas fontes não decidem o mando: ver
explicacoes.TABELA_RSSSF); serve de prova da data de 2011 (explicacoes.JOGO_CORRIGE).

- Soccerway: https://www.soccerway.com/cambodia/cpl-<ano>/results/ (temporadas desde 2010). A página traz o feed
  "results" embutido (formato Flashscore: ~AA÷id ¬AD÷início unix ¬ER÷rodada ¬AE÷mandante ¬AF÷visitante ¬AG÷gols ¬AH÷gols),
  só com os ~105 últimos jogos da temporada. Cache: data/cache/sw-cam-1/<ano>.html.
- globalsportsarchive (Data Sports Group): a página da competição (ids em GSA: 2009 3516, 2010 3515, 2011 3514, 2014
  3125; 2006 a 2008 sem jogos) e as rodadas pelo POST /en/widget/match_competition_round_gameweek (roundKey, competitionId,
  activeSubRoundKey "<roundKey>_<rodada>"), na hora de Phnom Penh. Cache: data/cache/gsa-cam-1/gw_<comp>_<rk>_<n>.html.

Achados (26/12/2026): o globalsportsarchive de 2009 é igual à RSSSF (os 90 jogos, o mando e as datas: cópia); o
Soccerway e o globalsportsarchive de 2011 são iguais ao ogol (os mesmos 20 pares com o mesmo mandante), menos a data de
Phnom Penh Crown 3-3 Nagaworld (04/09, não 04/08); em 2014 os dois dão o mando do ogol.

Uso: python -I coleta/cam-1/conferir_sw_gsa.py [2009 2011 2014]
"""
from __future__ import annotations

import csv
import datetime as dt
import html
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import Counter
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import UA, pegar  # noqa: E402
from clubes_cam import clube  # noqa: E402

RAIZ = AQUI.parent.parent
SW, GSA = RAIZ / "data" / "cache" / "sw-cam-1", RAIZ / "data" / "cache" / "gsa-cam-1"
UTC7 = dt.timezone(dt.timedelta(hours=7))
# temporada -> (id da competição, roundKey da fase regular, rodadas)
GSA_ID = {"2009": (3516, 3550, 18), "2010": (3515, None, 0), "2011": (3514, 3545, 18), "2014": (3125, 3048, 22)}
# grafias do Soccerway e do globalsportsarchive que o clubes_cam não tem
NOMES = {"rithisen": "Rithy Sen", "albirex niigata pp": "Albirex Niigata Phnom Penh"}


def _clube(nome: str, tp: str) -> str | None:
    k = nome.lower().replace("-", " ").strip()
    k = re.sub(r"\s+fc$", "", k)
    if tp == "2010" and k == "chhlam sakmut":   # o Soccerway dá o Wat Phnom de 2010 com o nome do Chhlam (como o ogol)
        return "Wat Phnom"
    return NOMES.get(k) or clube(nome, tp)


def soccerway(tp: str) -> list[dict]:
    b = pegar(f"https://www.soccerway.com/cambodia/cpl-{tp}/results/", SW / f"{tp}.html", espera=2.0)
    t = (b or b"").decode("utf-8", "replace")
    saida, vistos = [], set()
    for bloco in t.split("~AA÷")[1:]:
        jid = bloco.split("¬", 1)[0]
        if jid in vistos:
            continue
        vistos.add(jid)
        c = dict(x.split("÷", 1) for x in bloco.split("¬") if "÷" in x)
        rod = c.get("ER", "")
        if "AE" not in c or (rod and not rod.startswith("Round")):   # fora o playoff
            continue
        q = dt.datetime.fromtimestamp(int(c.get("AD") or 0), UTC7)
        saida.append({"data": q.date().isoformat(), "mandante": _clube(c["AE"], tp), "visitante": _clube(c["AF"], tp),
                      "gm": int(c["AG"]), "gv": int(c["AH"])})
    return saida


def _post(comp: int, rk: int, n: int) -> str:
    dest = GSA / f"gw_{comp}_{rk}_{n}.html"
    if not dest.exists():
        dados = urllib.parse.urlencode({"sport": "soccer", "roundKey": rk, "activeSubRoundKey": f"{rk}_{n}", "wid": "",
                                        "client_brand": "", "client_brand_version": "", "user_timezone": "Asia/Phnom_Penh",
                                        "isActiveRound": "", "competitionId": comp}).encode()
        req = urllib.request.Request("https://globalsportsarchive.com/en/widget/match_competition_round_gameweek", data=dados,
                                     headers=dict(UA, **{"X-Requested-With": "XMLHttpRequest"}))
        with urllib.request.urlopen(req, timeout=45) as r:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(r.read())
        time.sleep(2)
    return dest.read_text(encoding="utf-8", errors="replace")


def gsa(tp: str) -> list[dict]:
    comp, rk, n = GSA_ID.get(tp, (None, None, 0))
    saida = []
    for k in range(1, n + 1):
        for url, corpo in re.findall(r'(?s)<a [^>]*href="https://globalsportsarchive.com/en/soccer/match/([^"]+)"[^>]*>(.*?)</a>',
                                     _post(comp, rk, k)):
            s = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", corpo))).strip()
            m = re.match(r"(\d\d)\.(\d\d)\.(\d{4}) .*? (\d+) : (\d+) ", s)
            a, b = url.split("/")[1].split("-vs-")
            if m:
                saida.append({"data": f"{m.group(3)}-{m.group(2)}-{m.group(1)}", "rodada": k, "mandante": _clube(a, tp),
                              "visitante": _clube(b, tp), "gm": int(m.group(4)), "gv": int(m.group(5))})
    return saida


def comparar(tp: str, outra: list[dict], nome: str) -> None:
    pk = [r for r in csv.DictReader((RAIZ / "data" / "coleta" / "cam-1" / "pacote" / "partidas.csv").open(encoding="utf-8"))
          if r["temporada"] == tp and r["fase"] in ("Liga", "Primeira fase")]
    usados, ig, inv, sem, datas = set(), 0, 0, [], []
    for p in pk:
        m, v, gm, gv = p["mandante"], p["visitante"], int(p["gols_mandante"]), int(p["gols_visitante"])
        for alvo, conta in (((m, v, gm, gv), "ig"), ((v, m, gv, gm), "inv")):
            cands = [i for i, x in enumerate(outra) if i not in usados and (x["mandante"], x["visitante"], x["gm"], x["gv"]) == alvo]
            longe = lambda i: abs((dt.date.fromisoformat(outra[i]["data"]) - dt.date.fromisoformat(p["data"])).days) if p["data"] else 0
            k = min(cands, key=longe) if cands else None
            if k is not None:
                usados.add(k)
                ig, inv = (ig + 1, inv) if conta == "ig" else (ig, inv + 1)
                if p["data"] and outra[k]["data"] != p["data"]:
                    datas.append((p["id"], p["data"], outra[k]["data"]))
                break
        else:
            sem.append(p["id"])
    rep = Counter((x["mandante"], x["visitante"]) for x in outra)
    print(f"{tp} {nome}: {len(outra)} jogos; iguais {ig}, mando trocado {inv}, sem par {len(sem)} {sem[:5]}; "
          f"pares com o mesmo mandante {sum(1 for n in rep.values() if n > 1)}; datas diferentes {datas[:5]}")


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    for tp in sys.argv[1:] or ["2009", "2011", "2014"]:
        if int(tp) >= 2010:
            comparar(tp, soccerway(tp), "Soccerway")
        if GSA_ID.get(tp, (0, None))[1]:
            comparar(tp, gsa(tp), "globalsportsarchive")


if __name__ == "__main__":
    main()
