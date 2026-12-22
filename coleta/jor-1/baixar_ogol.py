"""Baixa o calendário de cada edição da liga jordaniana no ogol ("liga-jordania", id 592; as edições de 2017/18 em
diante com o nome "jordan-professional-league") para data/coleta/jor-1/ogol/<id>.json e escreve o índice
ogol/edicoes.json ([{id, rotulo, jogos, primeira, ultima}]).

As edições vêm da página da competição (guardada em data/coleta/jor-1/ogol/competicao_liga-jordania.html); o rótulo sai
do nome da edição ("liga-jordania-2008-2009" -> "2008/09", "jordan-professional-league-2021" -> "2021"). Só algumas
têm jogos (2008/09, de 2017/18 em diante...); 2026/27, em andamento, fica de fora. As páginas de calendário ficam em
data/cache/ogol-jor-1/calendario_<id>_p<n>.html (o agente 1 tira os escudos delas).

Uso: python coleta/jor-1/baixar_ogol.py [id ...]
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
PASTA = RAIZ / "data" / "coleta" / "jor-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-jor-1"


def rotulo(nome: str) -> str:
    m = re.search(r"(\d{4})(?:-(\d{2,4}))?$", nome)
    a, b = m.group(1), m.group(2)
    return a if not b else f"{a}/{b[-2:]}"


def edicoes() -> list[tuple[int, str]]:
    t = pegar("https://www.ogol.com.br/competicao/liga-jordania/592", PASTA / "competicao_liga-jordania.html").decode(
        "utf-8", "replace")
    eds = sorted(set(re.findall(r'/edicao/((?:liga-jordania|jordan-professional-league)-[0-9-]+)/(\d+)', t)))
    return [(int(i), rotulo(n)) for n, i in eds if rotulo(n) != "2026/27"]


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
