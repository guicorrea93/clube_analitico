"""Baixa o calendário de cada edição da liga do Turcomenistão no ogol ("liga-turcomenistao", id 1962) para
data/coleta/tkm-1/ogol/<id>.json e escreve o índice ogol/edicoes.json ([{id, rotulo, jogos, primeira, ultima}]).

As edições vêm do seletor de temporadas (data/coleta/tkm-1/ogol/temporadas_liga-turcomenistao.html: "<option
value="215490">2026"). O seletor tem 35 edições, de 1992 a 2026, sem 1997, com "1998" no lugar de 1997/98 e "1999" no de
1998/99, e com dois ids para 2015 (121012 e 93172: o 93172 é a liga, com os 180 jogos; o 121012 vem vazio). Só as de
2012 em diante têm jogos (as de 1992 a 2011 vêm vazias). As páginas de calendário ficam em
data/cache/ogol-tkm-1/calendario_<id>_p<n>.html (o agente 1 tira os escudos delas).

Uso: python coleta/tkm-1/baixar_ogol.py [id ...]   (os ids dados são baixados de novo)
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
PASTA = RAIZ / "data" / "coleta" / "tkm-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-tkm-1"
# rótulo do seletor -> temporada da lista de campeões da RSSSF
ROTULO = {"1998": "1997/98", "1999": "1998/99"}


def edicoes() -> list[tuple[int, str]]:
    """[(id, temporada)]."""
    t = (PASTA / "temporadas_liga-turcomenistao.html").read_text(encoding="utf-8", errors="replace")
    t = t[:t.find("Escolha uma jornada")] if "Escolha uma jornada" in t else t
    rot = [(int(i), r.strip()) for i, r in re.findall(r'<option value="(\d+)"[^>]*>(\d{4})', t)]
    return [(i, ROTULO.get(r, r)) for i, r in sorted(rot) if i]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    so ={int(a) for a in sys.argv[1:]}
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
