"""Jogos da ISL de 2010/11 e 2011/12 pelo site da PT Liga Indonesia (liga-indonesia.co.id, fora do ar; as cópias do
Internet Archive), e o calendário do transfermarkt de 2011/12 (pendências de fonte, 26/12/2026).

- Site da liga: a página "HASIL PERTANDINGAN" (news.matchfull) traz todos os jogos da temporada, um por linha: o número
  do jogo ("NP"), a data ("26-09-2010"), os clubes ("PSPS- PERSIJA") e o placar ("2: 2"). Cópias usadas (as de depois do
  fim de cada temporada): divisi=19 (ISL 2010/11) de 14/07/2011 e divisi=26 (ISL 2011/12) de 11/07/2012:
  https://web.archive.org/web/20110714183041id_/http://www.liga-indonesia.co.id:80/bli/index.php?go=news.matchfull&divisi=19
  https://web.archive.org/web/20120711154448id_/http://www.liga-indonesia.co.id:80/bli/index.php?go=news.matchfull&divisi=26
  (o link é o da Wikipédia em inglês, "Results at liga-indonesia.co.id"). Ficam em data/cache/arquivo-idn-1/ (fora do git).
- transfermarkt: a página "gesamtspielplan" de saison_id 2011 (= 2011/12), em data/cache/tm-idn-1/2011.html; dá a data
  e a rodada. Não tem 2010/11 (a saison 2010 vem vazia), nem os anos de 1993 a 1997 (as saisons 1993 a 1997 vêm vazias).
  O leitor é o da Malásia (coleta/mas-1/tm_rodadas.calendario).

`python coleta/idn-1/site_liga.py baixar` baixa as páginas (coleta/comum-asia/baixar.py, educado);
`python coleta/idn-1/site_liga.py` grava data/coleta/idn-1/site_liga/<temporada>.json (vai para o git):
[{"np", "data", "m", "v", "gm", "gv"}] (os nomes como no site) e data/coleta/idn-1/transfermarkt/calendario_2011.json:
[{"data", "m", "v", "gm", "gv", "rodada"}].
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "arquivo-idn-1"
CACHE_TM = RAIZ / "data" / "cache" / "tm-idn-1"
SAIDA = RAIZ / "data" / "coleta" / "idn-1" / "site_liga"
SAIDA_TM = RAIZ / "data" / "coleta" / "idn-1" / "transfermarkt"
ARQUIVO = "https://web.archive.org/web/{ts}id_/http://www.liga-indonesia.co.id:80/bli/index.php?go=news.matchfull&divisi={d}"
# temporada -> (divisi do site, data da cópia do Internet Archive)
PAGINAS = {"2010/11": (19, "20110714183041"), "2011/12": (26, "20120711154448")}
TM = {"2011/12": 2011}
TM_URL = "https://www.transfermarkt.com/liga-1-indonesia/gesamtspielplan/wettbewerb/IN1L/saison_id/{s}"
LINHA = re.compile(r"(\d+) (\d\d)-(\d\d)-(\d{4}) ([A-Z0-9 .]+?)- ([A-Z0-9 .]+?) (\d+): (\d+) Detail")


def arquivo(tp: str) -> Path:
    d, ts = PAGINAS[tp]
    return CACHE / f"matchfull_d{d}_{ts[:8]}.html"


def ler(tp: str) -> list[dict]:
    t = arquivo(tp).read_text(encoding="latin-1")
    t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", t)))
    return [{"np": int(n), "data": f"{a}-{m}-{d}", "m": h.strip(), "v": v.strip(), "gm": int(gm), "gv": int(gv)}
            for n, d, m, a, h, v, gm, gv in LINHA.findall(t)]


def baixar() -> None:
    sys.path.insert(0, str(AQUI.parent / "comum-asia"))
    from baixar import pegar
    for tp, (d, ts) in PAGINAS.items():
        pegar(ARQUIVO.format(ts=ts, d=d), arquivo(tp), espera=2.5)
    for s in TM.values():
        pegar(TM_URL.format(s=s), CACHE_TM / f"{s}.html", espera=2.5)


def main() -> None:
    SAIDA.mkdir(parents=True, exist_ok=True)
    for tp in PAGINAS:
        js = sorted(ler(tp), key=lambda x: x["np"])
        (SAIDA / f"{tp.replace('/', '-')}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(tp, len(js), "jogos do site da liga")
    sys.path.insert(0, str(AQUI.parent / "mas-1"))
    import tm_rodadas
    tm_rodadas.CACHE = CACHE_TM
    SAIDA_TM.mkdir(parents=True, exist_ok=True)
    for tp, s in TM.items():
        js = tm_rodadas.calendario(s)
        (SAIDA_TM / f"calendario_{s}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(tp, len(js), "jogos do transfermarkt")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    if sys.argv[1:2] == ["baixar"]:
        baixar()
    else:
        main()
