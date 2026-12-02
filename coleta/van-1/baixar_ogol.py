"""Baixa os calendários do ogol do campeonato nacional de Vanuatu ("National Super League do Vanuatu", competição 2638)
para data/cache/ogol-van-1/ e grava o resumo dos jogos em data/coleta/van-1/ogol/<temporada>.json. Só as edições com
jogos no ogol (2013, 2014 só os grupos, 2018, 2020-2023); as outras vêm vazias. Servem para os escudos (agente 1) e
para a data dos jogos.

Arquivos do cache: calendario_<ano_inicio>_<id da edição>_p<página>.html.

Uso: python coleta/van-1/baixar_ogol.py [temporada ...]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
import ogol  # noqa: E402

RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "ogol-van-1"
DEST = RAIZ / "data" / "coleta" / "van-1" / "ogol"
# temporada -> id da edição no ogol (lista em https://www.ogol.com.br/competicao/national-super-league-do-vanuatu/2638/edicoes)
EDICOES = {"2013": 66503, "2014": 69858, "2018": 124021, "2020": 160458, "2021": 162389, "2022/23": 183970,
           "2023/24": 183973}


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
