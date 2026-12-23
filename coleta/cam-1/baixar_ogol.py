"""Baixa o calendário de cada edição da liga cambojana no ogol ("liga-camboja", id 1814) para
data/coleta/cam-1/ogol/<id>.json e escreve o índice ogol/edicoes.json ([{id, nome, rotulo, jogos, primeira, ultima}]).

As edições vêm do seletor de temporadas da página da competição (data/coleta/cam-1/ogol/temporadas_liga-camboja.html:
"<option value="202460">2025/26"). O rótulo do ogol nem sempre é a temporada da RSSSF ("2025" é a 2024/25, com jogos
de agosto de 2024 a maio de 2025; "2023" é a 2023/24): a temporada de cada edição sai das datas dos jogos
(fontes.edicao_ogol). Só as de 2010 em diante têm jogos (2009 e 2008 vêm vazias); ficam de fora as de antes de 2005 e
a 2026/27, em andamento. As páginas de calendário ficam em data/cache/ogol-cam-1/calendario_<id>_p<n>.html (o agente 1
tira os escudos delas).

Uso: python coleta/cam-1/baixar_ogol.py [id ...]   (com ids, baixa de novo essas edições)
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
PASTA = RAIZ / "data" / "coleta" / "cam-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-cam-1"


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo do seletor)] das edições de 2005 a 2025/26."""
    t = (PASTA / "temporadas_liga-camboja.html").read_text(encoding="utf-8", errors="replace")
    pegar("https://www.ogol.com.br/competicao/liga-camboja", PASTA / "competicao_liga-camboja.html")
    rot = {int(i): r.strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>(\d{4}(?:/\d{2})?)<', t)}
    return [(i, r) for i, r in sorted(rot.items()) if r != "2026/27" and int(r[:4]) >= 2005]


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
        indice.append({"id": ed, "nome": "", "rotulo": rot, "jogos": len(jogos), "primeira": datas[0] if datas else None,
                       "ultima": datas[-1] if datas else None})
        print(ed, rot, len(jogos), "jogos", indice[-1]["primeira"], indice[-1]["ultima"], flush=True)
    (PASTA / "edicoes.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
