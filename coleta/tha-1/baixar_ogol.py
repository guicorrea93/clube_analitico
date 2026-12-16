"""Baixa o calendário de cada edição da liga tailandesa no ogol ("liga-tailandesa") para
data/coleta/tha-1/ogol/<id>.json e escreve o índice ogol/edicoes.json ([{id, rotulo, jogos, primeira, ultima}]).

O rótulo do ogol nem sempre é a temporada (há "2012/13", "2013/14" e "2017/18" em anos de temporada de calendário): a
temporada de cada edição sai das datas dos jogos (importar.py). As edições vêm do seletor da página da competição
(guardada em data/coleta/tha-1/ogol/temporadas_liga-tailandesa.html); as páginas de calendário ficam em
data/cache/ogol-tha-1/calendario_<id>_p<n>.html (o agente 1 tira os escudos delas).

Uso: python coleta/tha-1/baixar_ogol.py [id ...]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "tha-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-tha-1"


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo)] do seletor: '<option value="202648" >2025/26</option>' (as opções sem rótulo são outro menu)."""
    t = (PASTA / "temporadas_liga-tailandesa.html").read_text(encoding="utf-8", errors="ignore")
    return [(int(i), r) for i, r in re.findall(r'<option value="(\d+)"\s*>\s*(\d{4}(?:/\d{2})?)\s*<', t)]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    so = {int(a) for a in sys.argv[1:]}
    indice = []
    for ed, rot in edicoes():
        arq = PASTA / f"{ed}.json"
        if not so or ed in so:
            jogos = calendario(ed, CACHE, f"calendario_{ed}")
            arq.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        jogos = json.loads(arq.read_text(encoding="utf-8"))
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        indice.append({"id": ed, "rotulo": rot, "jogos": len(jogos), "primeira": datas[0] if datas else None,
                       "ultima": datas[-1] if datas else None})
        print(ed, rot, len(jogos), "jogos", indice[-1]["primeira"], indice[-1]["ultima"], flush=True)
    (PASTA / "edicoes.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
