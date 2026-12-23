"""Baixa do ogol o calendário de cada edição da liga de Singapura ("liga-singapura", id 516; a edição 2026/27 é a
219749, achada pela página do país, /pais/singapura) para data/coleta/sgp-1/ogol/<id>.json e escreve o índice
ogol/edicoes.json ([{id, rotulo, jogos, primeira, ultima}]).

As edições vêm do seletor de temporadas da página de uma edição (data/coleta/sgp-1/ogol/temporadas_liga-singapura.html:
"<option value="57198">1996"): 30 edições, de 1996 a 2025/26 (a 2026/27, em andamento, fica de fora). O rótulo do ogol é
a temporada da lista de campeões ("2011", "2024/25"). O ogol só tem os jogos de 2008 em diante (2003 e as anteriores
vêm vazias). As páginas de calendário ficam em data/cache/ogol-sgp-1/calendario_<id>_p<n>.html (o agente 1 tira os
escudos delas).

Uso: python coleta/sgp-1/baixar_ogol.py [id ...]   (os ids passados são baixados de novo)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "sgp-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-sgp-1"
BASE = "https://www.ogol.com.br"
EDICAO = "/edicao/liga-singapura-2026-2027/219749"


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo)] pelo seletor de temporadas da página da edição."""
    t = pegar(BASE + EDICAO, PASTA / "temporadas_liga-singapura.html").decode("utf-8", "replace")
    comp = re.search(r'href="(/competicao/liga-singapura[^"]*)"', t)
    if comp:
        pegar(BASE + comp.group(1), PASTA / "competicao_liga-singapura.html")
    rot = {int(i): r.strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>\s*(\d{4}(?:/\d{2})?)', t)}
    return [(i, r) for i, r in sorted(rot.items(), key=lambda x: x[1]) if r != "2026/27"]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    so = {int(a) for a in sys.argv[1:]}
    indice = []
    for ed, rot in edicoes():
        arq = PASTA / f"{ed}.json"
        if not arq.exists() or ed in so:
            jogos = calendario(ed, CACHE, "calendario")
            arq.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        jogos = json.loads(arq.read_text(encoding="utf-8"))
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        indice.append({"id": ed, "rotulo": rot, "jogos": len(jogos), "primeira": datas[0] if datas else None,
                       "ultima": datas[-1] if datas else None})
        print(ed, rot, len(jogos), "jogos", indice[-1]["primeira"], indice[-1]["ultima"], flush=True)
    (PASTA / "edicoes.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
