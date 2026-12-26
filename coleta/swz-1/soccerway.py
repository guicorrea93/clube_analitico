"""Soccerway (base Flashscore): os jogos da 2011/12, que a RSSSF não traz, e a 2ª fonte das temporadas de 2004/05 a
2025/26 (o arquivo https://www.soccerway.com/eswatini/swazi-mtn-premier-league/archive/).

- 2011/12: a página da RSSSF (swaz2012) só tem a tabela final; os 132 jogos (10/09/2011 a 06/05/2012) entram do
  Soccerway, com data (sem rodada: o feed não a dá), e fecham 100% com a tabela da RSSSF, que continua a classificação (Mbabane Swallows
  campeão). Em 6 confrontos o Soccerway põe o mesmo mandante nos dois jogos (Mbabane Swallows x Malanti Chiefs, x Mbabane
  Highlanders, x Moneni Pirates e x Masibini Red Lions; Manzini Sundowns x Manzini Wanderers; Manzini Wanderers x Moneni
  Pirates): o mando desses 12 jogos é incerto e vai na observação (pesquisa de pendências de fonte de 25/12/2026);
- 2004/05 a 2025/26 (menos a 2011/12): o Soccerway foi a 2ª fonte da pesquisa de 25/12 (quase tudo igual à RSSSF; o
  mando dele não é confiável): não é baixado aqui, só registrado no relatório (explicacoes.py).

- baixar(): baixa a página de resultados (o HTML traz 121 jogos: o feed "results", 104, e o "summary-results", 17) e a
  página seguinte do feed (global.flashscore.ninja/2/x/feed/tr_1_180_WKm5jXvU_80_<n>_0_en_1, com o cabeçalho x-fsign
  da página, 32 jogos) e grava só os feeds em data/coleta/swz-1/soccerway/sw_2011-2012.txt (um bloco por parte, com a
  URL e o dia em que foi baixado), para o importar rodar sem rede;
- jogos(temporada): [{"id", "data", "rodada", "fase", "m", "v", "gm", "gv", "m_fonte", "v_fonte"}] com os nomes de
  exibição do pacote (clubes_swz) e a grafia do Soccerway (para o nomes_fonte "soccerway:"); o dia é o de Essuatíni
  (UTC+2). O id aparece em mais de uma parte do feed: conta uma vez;
- mesmo_mando(temporada): os confrontos com o mesmo mandante nos dois jogos (o importar põe a nota de mando incerto).

Uso: python coleta/swz-1/soccerway.py          (mostra quantos jogos e os nomes não reconhecidos)
     python coleta/swz-1/soccerway.py baixar   (baixa de novo e grava o arquivo)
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
PASTA = RAIZ / "data" / "coleta" / "swz-1" / "soccerway"
URL = "https://www.soccerway.com/eswatini/swazi-mtn-premier-league-{rot}/results/"
FEED = "https://global.flashscore.ninja/2/x/feed/tr_1_180_WKm5jXvU_80_{n}_0_en_1"
FSIGN = "SW9D1eZo"   # o x-fsign que a página usa para o feed (visto em 26/12/2026)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Safari/537.36"
# rótulo do Soccerway -> temporada do pacote (e as páginas do feed além do HTML)
TEMPORADA = {"2011-2012": "2011/12"}
PAGINAS_FEED = {"2011-2012": (1,)}
# grafia do Soccerway -> nome de exibição do pacote (clubes_swz)
NOMES = {
    "Green Mamba": "Green Mamba", "Hellenic": "Hellenic (Mangwaneni)", "Malanti Chiefs": "Malanti Chiefs",
    "Manzini Sundowns": "Manzini Sundowns", "Manzini Wanderers": "Manzini Wanderers",
    "Mbabane Highlanders": "Mbabane Highlanders", "Mbabane Swallows": "Mbabane Swallows", "Moneni Pirates": "Moneni Pirates",
    "Red Lions": "Masibini Red Lions", "Royal Leopards": "Royal Leopards", "Tambankulu": "Tambankulu Callies",
    "Young Buffaloes": "Young Buffaloes",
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
    arq = PASTA / f"sw_{rot}.txt"
    arq.write_text("".join(f"# {u} (baixado em {hoje})\n{d}\n" for u, d in partes), encoding="utf-8")
    return arq


def jogos(temporada: str) -> list[dict]:
    rot = next((r for r, t in TEMPORADA.items() if t == temporada), None)
    arq = PASTA / f"sw_{rot}.txt"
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
        dia = dt.datetime.fromtimestamp(ts, dt.timezone(dt.timedelta(hours=2))).date().isoformat() if ts else None
        gm, gv = c.get("AG", ""), c.get("AH", "")
        er = c.get("ER", "")
        saida.append({"id": jid, "data": dia, "rodada": int(r.group(1)) if (r := re.fullmatch(r"Round (\d+)", er)) else None,
                      "fase": "" if er.startswith("Round") else er, "m": NOMES.get(c["AE"], "?" + c["AE"]),
                      "v": NOMES.get(c["AF"], "?" + c["AF"]),
                      "gm": int(gm) if gm.isdigit() else None, "gv": int(gv) if gv.isdigit() else None,
                      "m_fonte": c["AE"], "v_fonte": c["AF"]})
    return saida


def mesmo_mando(temporada: str) -> set[tuple[str, str]]:
    """Confrontos em que o Soccerway põe o mesmo mandante nos dois jogos (o mando de um deles está errado, sem fonte para
    dizer qual): {(mandante, visitante)}."""
    from collections import Counter
    n = Counter((g["m"], g["v"]) for g in jogos(temporada))
    return {par for par, k in n.items() if k > 1}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for rot, temp in TEMPORADA.items():
        if "baixar" in sys.argv[1:]:
            print("gravado", baixar(rot))
        js = jogos(temp)
        print(temp, len(js), "jogos", sorted({x for j in js for x in (j["m"], j["v"]) if x.startswith("?")}),
              sorted({j["fase"] for j in js}), sum(j["gm"] is None for j in js), "sem placar",
              min((j["data"] for j in js), default=None), max((j["data"] for j in js), default=None),
              sorted(mesmo_mando(temp)), flush=True)
