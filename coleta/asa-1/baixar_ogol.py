"""Baixa os calendários do ogol da liga da Samoa Americana ("Liga Samoa Americana", competição 753) para
data/cache/ogol-asa-1/ e grava o resumo dos jogos em data/coleta/asa-1/ogol/<temporada>.json. Só as edições com jogos
(2009, 2013, 2014, 2018, 2021, 2022 e 2023); as outras edições do ogol estão vazias, e a "2015 Division 1" (81841) repete os
jogos e as datas de 2014, por isso fica de fora. Em 2023 o ogol põe as datas em 2022 (ano errado). Servem para a grafia dos
times (escudos, agente 1) e para a data dos jogos sem data na RSSSF (nenhum destas edições).

Arquivos do cache: calendario_<temporada>_<id da edição>_p<página>.html.

Uso: python coleta/asa-1/baixar_ogol.py [temporada ...]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
import ogol  # noqa: E402

RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "ogol-asa-1"
DEST = RAIZ / "data" / "coleta" / "asa-1" / "ogol"
# temporada -> id da edição no ogol (lista em https://www.ogol.com.br/competicao/-/753/edicoes)
EDICOES = {"2009": 11012, "2013": 65330, "2014": 77933, "2018": 130199, "2021": 166163, "2022": 175513, "2023": 183716}


def main() -> None:
    sys.stdout.reconfigure(encoding="utf-8")
    DEST.mkdir(parents=True, exist_ok=True)
    for t, ed in EDICOES.items():
        if sys.argv[1:] and t not in sys.argv[1:]:
            continue
        jogos = ogol.calendario(ed, CACHE, f"calendario_{t}")
        (DEST / f"{t}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=1), encoding="utf-8")
        print(t, ed, len(jogos), flush=True)


if __name__ == "__main__":
    main()
