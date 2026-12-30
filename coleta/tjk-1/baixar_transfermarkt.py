"""Baixa do transfermarkt (competição TAD1), para data/coleta/tjk-1/transfermarkt/ (pendências de fonte de 30/12/2026):
o calendário com os placares ("gesamtspielplan", <saison>.html) e as súmulas ("spielbericht") das temporadas em que a
RSSSF não tem os autores dos gols e o transfermarkt tem os lances (2020, 2021, 2023 e 2024; as súmulas de 2017 a 2019 vêm
sem os gols), lidas na hora (fontes.sumula_tm) e guardadas só com os gols e os cartões em sumulas_<saison>.json. O
baixar continua de onde parou.

Uso: python coleta/tjk-1/baixar_transfermarkt.py
"""
from __future__ import annotations

import json
import sys
import time
import urllib.request
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import fontes as F  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "tjk-1" / "transfermarkt"
URL = "https://www.transfermarkt.com/vysshaya-liga/gesamtspielplan/wettbewerb/TAD1/saison_id/{}"
URL_SUMULA = "https://www.transfermarkt.com/x/index/spielbericht/{}"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120 Safari/537.36"}
# as temporadas com os lances nas súmulas
SUMULAS = {"2020", "2021", "2023", "2024"}


def pegar(url: str) -> bytes:
    for t in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=45) as r:
                return r.read()
        except Exception:   # noqa: BLE001 (429 ou rede: espera e tenta de novo)
            if t == 4:
                raise
            time.sleep(10 * (t + 1))
    return b""


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    for tp, s in F.TRANSFERMARKT.items():
        destino = PASTA / f"{s}.html"
        if not destino.exists():
            destino.write_bytes(pegar(URL.format(s)))
            time.sleep(2)
        print(tp, destino.name, destino.stat().st_size, flush=True)
        if tp not in SUMULAS:
            continue
        arq = PASTA / f"sumulas_{s}.json"
        feitas = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else {}
        for j in F.transfermarkt(tp):
            tm_id = j["fonte_id"].split(":")[1]
            if tm_id in feitas:
                continue
            feitas[tm_id] = F.sumula_tm(pegar(URL_SUMULA.format(tm_id)).decode("utf-8", errors="replace"))
            arq.write_text(json.dumps(feitas, ensure_ascii=False, indent=0), encoding="utf-8")
            time.sleep(1.5)
        print(tp, arq.name, len(feitas), "súmulas", flush=True)
