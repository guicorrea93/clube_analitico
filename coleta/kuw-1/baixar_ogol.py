"""Baixa o calendário de cada edição da liga do Kuwait no ogol ("liga-do-kuwait", id 593; as edições com o nome
"kuwait-premier-league-AAAA-AA") para data/coleta/kuw-1/ogol/<id>.json e escreve o índice ogol/edicoes.json
([{id, rotulo, jogos, primeira, ultima}]).

As edições vêm do seletor de temporadas (data/coleta/kuw-1/ogol/temporadas_kuwait-premier-league.html, a página da
edição 2026/27, id 222202: "<option value="204397">2025/26"; índice em ogol/edicoes_seletor.json). O rótulo do seletor
é a temporada da RSSSF ("2010/11"). O seletor tem 66 edições, de 1961/62 a 2026/27, com a 1990/91 (31036), que não
houve (Guerra do Golfo): de 1961/62 a 2003/04 as edições existem vazias, os jogos vêm de 2004/05 em diante. A 2026/27,
em andamento, fica de fora. As páginas de calendário ficam em data/cache/ogol-kuw-1/calendario_<id>_p<n>.html (o
agente 1 tira os escudos delas).

Uso: python coleta/kuw-1/baixar_ogol.py [id ...]   (com ids, baixa de novo só essas)
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "kuw-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-kuw-1"


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo do seletor)], sem a 2026/27."""
    sel = json.loads((PASTA / "edicoes_seletor.json").read_text(encoding="utf-8"))
    return sorted(((e["id"], e["rotulo"]) for e in sel if e["rotulo"] != "2026/27"), key=lambda x: x[1])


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
