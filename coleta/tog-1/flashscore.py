"""Flashscore (jogos da 2011/12, que a RSSSF não traz): o feed de resultados da página
https://www.flashscore.com/football/togo/championnat-national-2011-2012/results/ (240 jogos, 34 rodadas).

- 2011/12: a página da RSSSF (togo2012) só tem a tabela final; os 240 jogos entram do Flashscore, com data e rodada, e a
  classificação continua a da tabela da RSSSF (Dynamic Togolais campeão, AS OTR, então AS Douane, vice). 12 das 16 linhas
  da tabela fecham com os jogos; as de AS OTR, Gomido, AC Barracuda (então AS Togo-Port), Foadan e Okiti não fecham nos
  gols, e a divergência fica na observação (decisão do Guilherme, 26/12/2026; pesquisa de pendências de fonte de 25/12);
- 2016/17: o Flashscore foi a 2ª fonte da pesquisa de 25/12 (182 jogos, todos com o mesmo placar da RSSSF; 22 com outra
  data): não é baixado aqui, só registrado no relatório (explicacoes.py).

- baixar(): baixa a página (o HTML traz 132 jogos: o feed "results", 110, e o "summary-results", 22) e as duas páginas
  seguintes do feed (global.flashscore.ninja/2/x/feed/tr_1_187_MmBUyqPu_80_<n>_0_en_1, com o cabeçalho x-fsign da
  página) e grava só os feeds em data/coleta/tog-1/flashscore/fs_2011-2012.txt (um bloco por parte, com a URL e o dia
  em que foi baixado), para o importar rodar sem rede;
- jogos(temporada): [{"id", "data", "rodada", "fase", "m", "v", "gm", "gv"}] com os nomes de exibição do pacote
  (clubes_tog); o dia é o do Togo (UTC+0). O id aparece em mais de uma parte do feed: conta uma vez.

Uso: python coleta/tog-1/flashscore.py          (mostra quantos jogos e os nomes não reconhecidos)
     python coleta/tog-1/flashscore.py baixar   (baixa de novo e grava o arquivo)
"""
from __future__ import annotations

import datetime as dt
import re
import sys
import time
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "tog-1" / "flashscore"
URL = "https://www.flashscore.com/football/togo/championnat-national-{rot}/results/"
FEED = "https://global.flashscore.ninja/2/x/feed/tr_1_187_MmBUyqPu_80_{n}_0_en_1"
FSIGN = "SW9D1eZo"   # o x-fsign que a página usa para o feed (visto em 25/12/2026)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
# rótulo do Flashscore -> temporada do pacote (e as páginas do feed além do HTML)
TEMPORADA = {"2011-2012": "2011/12"}
PAGINAS_FEED = {"2011-2012": (1, 2)}
# grafia do Flashscore -> nome de exibição do pacote (clubes_tog). O Flashscore usa os nomes de hoje: "Barracuda" é o AS
# Togo-Port da tabela da RSSSF e "Douanes Lome" o AS Douane (hoje AS OTR); "Kara" é o ASKO de Kara (o ASC Kara só
# subiu em 2017/18). Os 16 clubes da tabela, com 30 jogos cada; o Etoile Filante e o US Masséda, que desistiram, não
# aparecem
NOMES = {
    "Abou-Osse": "Abou Ossé", "Agaza": "OC Agaza", "Barracuda": "AC Barracuda", "Douanes Lome": "AS OTR",
    "Dynamic Togolais": "Dynamic Togolais", "Foadan": "Foadan", "Gomido": "Gomido", "Kara": "ASKO Kara",
    "Koroki Metete": "US Koroki", "Kotoko": "Kotoko de Lavié", "Maranatha": "Maranatha", "Okiti": "Okiti",
    "Sara Sport": "Sara Sport", "Semassi": "AC Semassi", "Tchaoudjo Athletic": "Tchaoudjo AC",
    "Unisport": "Unisport de Sokodé",
}


def _get(url: str, cab: dict[str, str]) -> str:
    for t in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA, **cab}), timeout=45) as r:
                return r.read().decode("utf-8", errors="replace")
        except Exception:   # (rede: tenta de novo, com pausa)
            if t == 3:
                raise
            time.sleep(5 * (t + 1))
    return ""


def baixar(rot: str) -> Path:
    hoje = dt.date.today().isoformat()
    pag = _get(URL.format(rot=rot), {})
    partes = []
    for nome in ("results", "summary-results"):
        m = re.search(rf"initialFeeds\[['\"]{nome}['\"]\]\s*=\s*\{{\s*data:\s*`([^`]*)`", pag)
        if not m:
            raise RuntimeError(f"{rot}: feed {nome!r} não achado na página")
        partes.append((f"{URL.format(rot=rot)} (feed \"{nome}\" do HTML)", m.group(1)))
    for n in PAGINAS_FEED.get(rot, ()):
        time.sleep(1.5)
        partes.append((f"{FEED.format(n=n)} (x-fsign: {FSIGN})", _get(FEED.format(n=n), {"x-fsign": FSIGN})))
    PASTA.mkdir(parents=True, exist_ok=True)
    arq = PASTA / f"fs_{rot}.txt"
    arq.write_text("".join(f"# {u} (baixado em {hoje})\n{d}\n" for u, d in partes), encoding="utf-8")
    return arq


def jogos(temporada: str) -> list[dict]:
    rot = next((r for r, t in TEMPORADA.items() if t == temporada), None)
    arq = PASTA / f"fs_{rot}.txt"
    if rot is None or not arq.exists():
        return []
    t = arq.read_text(encoding="utf-8")
    saida, vistos = [], set()
    for bloco in t.split("~AA÷")[1:]:
        bloco = bloco.split("\n# ", 1)[0]   # (o fim da parte: a linha da URL da parte seguinte)
        jid = bloco.split("¬", 1)[0]
        if jid in vistos:   # o mesmo jogo em duas partes do feed: conta uma vez
            continue
        vistos.add(jid)
        c = dict(x.split("÷", 1) for x in bloco.split("¬") if "÷" in x)
        if "AE" not in c or "AF" not in c:
            continue
        ts = int(c.get("AD") or 0)
        dia = dt.datetime.fromtimestamp(ts, dt.timezone.utc).date().isoformat() if ts else None
        gm, gv = c.get("AG", ""), c.get("AH", "")
        er = c.get("ER", "")
        saida.append({"id": jid, "data": dia, "rodada": int(r.group(1)) if (r := re.fullmatch(r"Round (\d+)", er)) else None,
                      "fase": "" if er.startswith("Round") else er, "m": NOMES.get(c["AE"], "?" + c["AE"]),
                      "v": NOMES.get(c["AF"], "?" + c["AF"]),
                      "gm": int(gm) if gm.isdigit() else None, "gv": int(gv) if gv.isdigit() else None})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for rot, temp in TEMPORADA.items():
        if "baixar" in sys.argv[1:]:
            print("gravado", baixar(rot))
        js = jogos(temp)
        print(temp, len(js), "jogos", sorted({x for j in js for x in (j["m"], j["v"]) if x.startswith("?")}),
              sorted({j["fase"] for j in js}), sum(j["gm"] is None for j in js), "sem placar", flush=True)
