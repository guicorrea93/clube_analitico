"""Baixa do ogol o calendário das edições da Premia Divisen de Port Vila (competição "Liga Vanuatu", 1748) que a RSSSF tem só
com a tabela final, para data/cache/ogol-van-2/, e grava o resumo dos jogos em data/coleta/van-2/ogol/<temporada>.json
(revisão de 23/12/2026, VAN2-002: 2011/12, os 56 jogos, conferidos com a tabela da RSSSF; 2018/19, VAN2-004).
Uso: python coleta/van-2/baixar_ogol.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
import ogol  # noqa: E402

RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "ogol-van-2"
DEST = RAIZ / "data" / "coleta" / "van-2" / "ogol"
EDICOES = {"2011/12": 33111,    # https://www.ogol.com.br/edicao/tvl-premia-divisen-2011-2012/33111
           "2018/19": 133644}   # https://www.ogol.com.br/edicao/pvfa-lik-premia-divisen-2018-19/133644 (só o 0-1 da rodada 14,
                                # que a RSSSF dá sem placar: revisão de 24/12/2026, VAN2-004)


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    CACHE.mkdir(parents=True, exist_ok=True)
    DEST.mkdir(parents=True, exist_ok=True)
    for temp, ed in EDICOES.items():
        js = ogol.calendario(ed, CACHE, f"calendario_{temp.replace('/', '-')}")
        (DEST / f"{temp.replace('/', '-')}.json").write_text(json.dumps(js, ensure_ascii=False, indent=1), encoding="utf-8")
        print(temp, len(js), "jogos;", sum(1 for j in js if j["gols_mandante"] is not None), "com placar")


if __name__ == "__main__":
    main()
