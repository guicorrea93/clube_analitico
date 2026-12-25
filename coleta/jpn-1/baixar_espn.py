"""Baixa o placar diário da ESPN (liga jpn.1) de 2003 a 2026 para data/coleta/jpn-1/espn/jpn1_<ano>.json (2026 desde
25/12/2026: o torneio especial do 1º semestre; os lances dão o pênalti e o autor do gol contra, espn_gols.py).

A API responde um dia por pedido; cada dia fica guardado em data/cache/espn-asia/jpn.1/<AAAAMMDD>.json
(rodar de novo não baixa outra vez). De cada jogo: data e hora (UTC), times, placar, estádio, cidade, público e os
lances (gols e cartões com minuto e jogador). A cobertura da ESPN para a J1 está no relatório.

Uso: python coleta/jpn-1/baixar_espn.py [ano ...]
"""
from __future__ import annotations

import json
import sys
from datetime import date, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402
from espn import URL, resumir  # noqa: E402

RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "espn-asia" / "jpn.1"
PASTA = RAIZ / "data" / "coleta" / "jpn-1" / "espn"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for ano in [int(a) for a in sys.argv[1:]] or range(2003, 2027):
        jogos, vistos, dia = [], set(), date(ano, 1, 1)
        while dia <= date(ano, 12, 31):
            bruto = pegar(URL.format(liga="jpn.1", dia=dia.strftime("%Y%m%d")), CACHE / f"{dia:%Y%m%d}.json", espera=0.25)
            for ev in json.loads(bruto or b"{}").get("events", []):
                if ev.get("id") and ev["id"] not in vistos:   # (há eventos sem id: ficam de fora)
                    vistos.add(ev["id"])
                    jogos.append(resumir(ev))
            dia += timedelta(days=1)
        jogos.sort(key=lambda j: j["data_hora"])
        (PASTA / f"jpn1_{ano}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        print(ano, len(jogos), "jogos", sum(1 for j in jogos if j["lances"]), "com lances", flush=True)
