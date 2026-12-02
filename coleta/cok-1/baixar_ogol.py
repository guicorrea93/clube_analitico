"""Baixa os calendários do ogol da liga das Ilhas Cook ("Liga Ilhas Cook", competição 1691) para data/cache/ogol-cok-1/
e grava o resumo dos jogos em data/coleta/cok-1/ogol/<temporada>.json. Só as edições com jogos (2009 a 2026, sem 2016 e
2023; antes de 2009 o ogol só tem o campeão). Servem para os escudos (agente 1) e para a data dos jogos.

Arquivos do cache: calendario_<ano_inicio>_<id da edição>_p<página>.html.

Uso: python coleta/cok-1/baixar_ogol.py [temporada ...]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
import ogol  # noqa: E402

RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "ogol-cok-1"
DEST = RAIZ / "data" / "coleta" / "cok-1" / "ogol"
# temporada -> id da edição no ogol (lista em https://www.ogol.com.br/competicao/liga-ilhas-cook/1691/edicoes)
EDICOES = {"2009": 142320, "2010": 58317, "2011": 46965, "2012": 58321, "2013": 63338, "2014": 77887, "2015": 98226,
           "2017": 125419, "2018": 130098, "2019": 141580, "2020": 149300, "2021": 162398, "2022": 175514,
           "2024": 188860, "2025": 203646, "2026": 220892}


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    DEST.mkdir(parents=True, exist_ok=True)
    for t, ed in EDICOES.items():
        if sys.argv[1:] and t not in sys.argv[1:]:
            continue
        jogos = ogol.calendario(ed, CACHE, f"calendario_{t[:4]}")
        (DEST / f"{t.replace('/', '-')}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=1), encoding="utf-8")
        print(t, ed, len(jogos), flush=True)


if __name__ == "__main__":
    main()
