"""Soccerway (pendências de fonte, 30/12/2026): os jogos da liga de 2011 (2011/12), que a RSSSF só tem com a tabela final.

A página de resultados https://www.soccerway.com/pakistan/premier-league-2011/results/ (formato Flashscore) traz embutido
o feed "results" (~AA÷id ¬AD÷início unix em UTC ¬AE÷mandante ¬AF÷visitante ¬AG÷gols do mandante ¬AH÷gols do visitante)
só com os 104 últimos jogos ("allEventsCount: 240"); o resto vem pelas páginas do mesmo feed que o botão "Show more
matches" pede (global.flashscore.ninja/2064/x/feed/tr_1_147_<torneio>_<temporada>_<n>_3_en_1, com a "feed_sign" da
própria página no cabeçalho x-fsign). A página fica em data/cache/sw-pak-1/<rótulo>.html (fora do git); o feed embutido
(<rótulo>_p0.txt) e as páginas seguintes (<rótulo>_p<n>.txt) ficam em data/coleta/pak-1/soccerway/. Os nomes passam pelo
clubes_pak.clube.

- jogos(tp): [{"id", "data", "mandante", "visitante", "gm", "gv"}], com a data do Paquistão (Asia/Karachi, UTC+5); []
  sem os arquivos. A hora não entra: o Soccerway dá 13:30 ou 14:30 em todos os jogos, sem outra fonte que confira.

Uso no importar.py: 2011, os 240 jogos (turno e returno de 16 clubes) fecham a tabela da RSSSF clube a clube (jogos,
vitórias, empates, derrotas, gols pró e contra), e os 25 jogos do KRL de 6/7 a 29/11/2011 têm o dia, o mando e o placar da
página da RSSSF "KRL's series of 32 matches unbeaten in the Pakistani League"
(miscellaneous/unb-krl-32.html, consulta de 30/12/2026).

Uso: python coleta/pak-1/soccerway.py <temporada ...>   (baixa; ex.: 2011)
"""
from __future__ import annotations

import datetime as dt
import re
import sys
import time
import urllib.request
from pathlib import Path
from zoneinfo import ZoneInfo

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_pak import clube  # noqa: E402

RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "sw-pak-1"
PASTA = RAIZ / "data" / "coleta" / "pak-1" / "soccerway"
URL = "https://www.soccerway.com/pakistan/premier-league-{}/results/"
FEED = "https://global.flashscore.ninja/2064/x/feed/tr_1_147_{}_{}_{}_3_en_1"
# temporada -> (rótulo do Soccerway, id do torneio, nº da temporada no feed), da própria página (tournament_id, seasonId)
TEMPORADAS = {"2011": ("2011", "jHOaboMe", 6)}
PKT = ZoneInfo("Asia/Karachi")
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"}


def _pegar(url: str, destino: Path, extra: dict | None = None) -> bytes:
    if destino.exists():
        return destino.read_bytes()
    time.sleep(2)
    with urllib.request.urlopen(urllib.request.Request(url, headers={**UA, **(extra or {})}), timeout=45) as r:
        dados = r.read()
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_bytes(dados)
    return dados


def baixar(tp: str) -> list[Path]:
    rot, torneio, temp = TEMPORADAS[tp]
    pag = CACHE / f"{rot}.html"
    t = _pegar(URL.format(rot), pag).decode("utf-8", "replace")
    assinatura = re.search(r'feed_sign":"([^"]+)"', t).group(1)
    m = re.search(r"initialFeeds\[['\"]results['\"]\]\s*=\s*\{\s*data:\s*`([^`]*)`", t)
    PASTA.mkdir(parents=True, exist_ok=True)
    (PASTA / f"{rot}_p0.txt").write_text(m.group(1), encoding="utf-8")
    saida = [PASTA / f"{rot}_p0.txt"]
    for n in range(1, 10):
        arq = PASTA / f"{rot}_p{n}.txt"
        b = _pegar(FEED.format(torneio, temp, n), arq, {"x-fsign": assinatura, "Referer": "https://www.soccerway.com/"})
        if "~AA÷" not in b.decode("utf-8", "replace"):   # a página vazia: acabou
            arq.unlink()
            break
        saida.append(arq)
    return saida


def _registros(texto: str) -> list[dict]:
    saida, fase = [], ""
    for parte in re.split(r"~(?=ZA÷|AA÷)", texto):
        if parte.startswith("ZA÷"):
            fase = parte[3:].split("¬", 1)[0].strip()
            continue
        if parte.startswith("AA÷") and fase == "PAKISTAN: Premier League":
            saida.append(dict(x.split("÷", 1) for x in parte.split("¬") if "÷" in x))
    return saida


def jogos(tp: str) -> list[dict]:
    if tp not in TEMPORADAS:
        return []
    rot = TEMPORADAS[tp][0]
    textos = [p.read_text(encoding="utf-8", errors="replace") for p in sorted(PASTA.glob(f"{rot}_p*.txt"))]
    por_id: dict[str, dict] = {}
    for texto in textos:
        for c in _registros(texto):
            if c["AA"] in por_id or not c.get("AG", "").isdigit() or not c.get("AH", "").isdigit():
                continue
            quando = dt.datetime.fromtimestamp(int(c["AD"]), dt.timezone.utc).astimezone(PKT)
            por_id[c["AA"]] = {"id": c["AA"], "data": quando.date().isoformat(), "mandante": clube(c["AE"], tp) or c["AE"],
                               "visitante": clube(c["AF"], tp) or c["AF"], "gm": int(c["AG"]), "gv": int(c["AH"])}
    return sorted(por_id.values(), key=lambda j: (j["data"], j["mandante"]))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for tp in sys.argv[1:]:
        print(tp, baixar(tp), len(jogos(tp)))
