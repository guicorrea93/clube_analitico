"""Baixa o placar diário da ESPN (liga aus.1, a A-League, 2005/06 em diante) para data/coleta/aus-1/espn/aus1_<ini>.json
(<ini> = ano em que a temporada começa: 2005 é 2005/06).

Pendências de fonte de 25/12/2026: a hora (UTC), o estádio, o público e os lances (gols e cartões, quando a ESPN tem).
A API responde um dia por pedido (o dia dela é o dos Estados Unidos: o jogo da tarde na Austrália cai no dia anterior);
só são pedidos os dias que têm jogo no pacote e a véspera de cada um. Cada dia fica guardado em
data/cache/espn-aus-1/<AAAAMMDD>.json (fora do git). O leitor é o comum (coleta/comum-asia/espn.py).

Uso: python coleta/aus-1/baixar_espn.py [ano de início ...]   (sem argumento: 2005 a 2025; rode depois do importar.py)
"""
from __future__ import annotations

import csv
import gzip
import json
import sys
from datetime import date, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402
from espn import URL, resumir  # noqa: E402

RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "espn-aus-1"
PASTA = RAIZ / "data" / "coleta" / "aus-1" / "espn"
PACOTE = RAIZ / "data" / "coleta" / "aus-1" / "pacote"


def dia_json(dia: date) -> dict:
    b = pegar(URL.format(liga="aus.1", dia=dia.strftime("%Y%m%d")), CACHE / f"{dia:%Y%m%d}.json", espera=0.3)
    if b and b[:2] == b"\x1f\x8b":
        b = gzip.decompress(b)
    return json.loads(b or b"{}")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    with (PACOTE / "partidas.csv").open(encoding="utf-8") as f:
        part = list(csv.DictReader(f))
    for ini in [int(a) for a in sys.argv[1:]] or range(2005, 2026):
        tp = f"{ini}/{(ini + 1) % 100:02d}"
        dias = sorted({date.fromisoformat(p["data"]) - timedelta(days=k) for p in part if p["temporada"] == tp and p["data"]
                       for k in (0, 1)})
        jogos, vistos = [], set()
        for dia in dias:
            for ev in dia_json(dia).get("events", []):
                if ev.get("id") and ev["id"] not in vistos:
                    vistos.add(ev["id"])
                    jogos.append(resumir(ev))
        jogos.sort(key=lambda j: j["data_hora"])
        (PASTA / f"aus1_{ini}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        print(ini, len(dias), "dias,", len(jogos), "jogos,", sum(1 for j in jogos if j["lances"]), "com lances,",
              sum(1 for j in jogos if j["estadio"]), "com estádio,", sum(1 for j in jogos if j["publico"]), "com público",
              flush=True)
