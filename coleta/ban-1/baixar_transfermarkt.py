"""Baixa do transfermarkt o calendário com os placares ("gesamtspielplan", competição BGD1) das temporadas em que a
RSSSF não tem todos os jogos, para data/coleta/ban-1/transfermarkt/<saison>.html (pendências de fonte de 30/12/2026):

- 2012 (a "11/12" do transfermarkt, saison 2011): a RSSSF e a Wikipédia só têm a tabela final e o ogol não tem a
  edição; os 110 jogos do transfermarkt fecham a tabela final da RSSSF em todas as linhas;
- 2010/11 (saison 2010): a RSSSF só tem o 1º turno e o 2º vinha só do ogol; os 132 jogos do transfermarkt dão os
  mesmos placares e as mesmas datas do ogol (segunda fonte).

O transfermarkt não tem os autores dos gols da liga de Bangladesh (a súmula, "spielbericht", vem sem os gols).

Uso: python coleta/ban-1/baixar_transfermarkt.py
"""
from __future__ import annotations

import sys
import time
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "ban-1" / "transfermarkt"
URL = "https://www.transfermarkt.com/bangladesh-football-league/gesamtspielplan/wettbewerb/BGD1/saison_id/{}"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"}
# temporada da lista de campeões -> saison_id do transfermarkt (o ano em que a temporada começa)
SAISON = {"2010/11": 2010, "2012": 2011}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for tp, s in SAISON.items():
        destino = PASTA / f"{s}.html"
        if destino.exists():
            print(tp, destino.name, "(já baixado)")
            continue
        with urllib.request.urlopen(urllib.request.Request(URL.format(s), headers=UA), timeout=45) as r:
            destino.write_bytes(r.read())
        print(tp, destino.name, destino.stat().st_size)
        time.sleep(2)
