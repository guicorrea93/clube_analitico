"""Baixa os calendários do ogol da liga de Samoa ("Liga Samoa", competição 2875) para data/cache/ogol-sam-1/ e grava o
resumo dos jogos em data/coleta/sam-1/ogol/<temporada>.json. Só as edições com jogos (2010/11 e 2018-2023); os rótulos
do ogol estão deslocados ("2018/19" = 2019, "2019/20" = 2020...), e o mapa abaixo usa a temporada certa. Servem para os
escudos (agente 1) e para a data dos jogos.

Arquivos do cache: calendario_<ano_inicio>_<id da edição>_p<página>.html.

Uso: python coleta/sam-1/baixar_ogol.py [temporada ...]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-oceania"))
import ogol  # noqa: E402

RAIZ = AQUI.parent.parent
CACHE = RAIZ / "data" / "cache" / "ogol-sam-1"
DEST = RAIZ / "data" / "coleta" / "sam-1" / "ogol"
# temporada -> id da edição no ogol (lista em https://www.ogol.com.br/competicao/liga-samoa/2875/edicoes)
EDICOES = {"2010/11": 78561, "2018": 131000, "2019": 142044, "2020": 160456, "2021": 162388, "2022": 175519,
           "2023": 183912}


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
