"""Baixa o placar diário da ESPN (liga arg.2) para data/coleta/arg-2/espn/arg.2_<ano>.json (cópia do baixar_espn.py da
arg-1; os arquivos de 2007 a 2025 já estavam na pasta). ARG2-013 (23/12/2026): 2026, segunda fonte dos jogos da Wikipédia es.

A API responde um dia por pedido; cada dia fica guardado em data/cache/espn-sulamerica/arg.2/<AAAAMMDD>.json
(rodar de novo não baixa outra vez).

Uso: python coleta/arg-2/baixar_espn.py [ano ...]   (sem ano: 2026)
"""
from __future__ import annotations

import json
import sys
from datetime import date, timedelta
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-sulamerica"))
from baixar import pegar  # noqa: E402
from espn import URL, resumir  # noqa: E402

RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "espn-sulamerica" / "arg.2"
PASTA = RAIZ / "data" / "coleta" / "arg-2" / "espn"

if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for ano in [int(a) for a in sys.argv[1:]] or [2026]:
        jogos, vistos, dia = [], set(), date(ano, 1, 1)
        fim = min(date(ano, 12, 31), date.today() - timedelta(days=1))
        while dia <= fim:
            bruto = pegar(URL.format(liga="arg.2", dia=dia.strftime("%Y%m%d")), CACHE / f"{dia:%Y%m%d}.json", espera=0.25)
            for ev in json.loads(bruto or b"{}").get("events", []):
                if ev["id"] not in vistos:
                    vistos.add(ev["id"])
                    jogos.append(resumir(ev))
            dia += timedelta(days=1)
        jogos.sort(key=lambda j: j["data_hora"])
        (PASTA / f"arg.2_{ano}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        print(ano, len(jogos), "jogos", sum(1 for j in jogos if j["lances"]), "com lances", flush=True)
