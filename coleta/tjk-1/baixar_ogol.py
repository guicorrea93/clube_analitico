"""Baixa o calendário de cada edição da liga do Tajiquistão no ogol ("liga-tajiquistao") para
data/coleta/tjk-1/ogol/<id>.json e escreve o índice ogol/edicoes.json ([{id, rotulo, jogos, primeira, ultima}]).

As edições vêm do seletor de temporadas (data/coleta/tjk-1/ogol/temporadas_liga-tajiquistao.html: "<option
value="213377">2026"). O seletor tem 36 ids, de 1992 a 2026, com dois para 2014 (70908 e 92962; fica o que tiver jogos,
fontes.edicao_ogol). As de 1992 a 2010 vêm vazias ou quase; os jogos começam em 2011. As páginas de calendário ficam em
data/cache/ogol-tjk-1/calendario_<id>_p<n>.html (o agente 1 tira os escudos delas). O ogol às vezes devolve a página de
outra competição: a calendario() comum confere o id da edição e tenta de novo.

Uso: python coleta/tjk-1/baixar_ogol.py [id ...]   (os ids dados são baixados de novo)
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
PASTA = RAIZ / "data" / "coleta" / "tjk-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-tjk-1"
# rótulo do seletor -> temporada da lista de campeões da RSSSF (são iguais: a liga é de ano civil)
ROTULO: dict[str, str] = {}


def edicoes() -> list[tuple[int, str]]:
    """[(id, temporada)]."""
    t = (PASTA / "temporadas_liga-tajiquistao.html").read_text(encoding="utf-8", errors="replace")
    t = t[:t.find("Escolha uma jornada")] if "Escolha uma jornada" in t else t
    rot = [(int(i), r.strip()) for i, r in re.findall(r'<option value="(\d+)"[^>]*>(\d{4})', t)]
    return [(i, ROTULO.get(r, r)) for i, r in sorted(rot) if i]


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
