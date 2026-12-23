"""Baixa do ogol a liga indonésia ("liga-indonesia", id 629) para data/coleta/idn-1/ogol/: a página da competição
(competicao_liga-indonesia.html), a página de uma edição com o seletor de temporadas (temporadas_liga-indonesia.html:
"<option value="202869">2025/26") e o índice ogol/edicoes.json ([{id, nome, rotulo, jogos, primeira, ultima}]).

Só se baixam os calendários pedidos na linha de comando; sem id nenhum, só o índice (na coleta de 23/12/2026 foram
todos os do seletor: só 2008/09, 2009/10 e de 2017 em diante têm jogos; o rótulo "2019/20" é a Liga 1 de 2020). O
calendário de cada edição fica em ogol/<id>.json e as páginas dele em data/cache/ogol-idn-1/calendario_<id>_p<n>.html.
2026/27, em andamento, fica de fora.

Uso: python coleta/idn-1/baixar_ogol.py [id ...]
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
PASTA = RAIZ / "data" / "coleta" / "idn-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-idn-1"
COMPETICAO = "https://www.ogol.com.br/competicao/liga-indonesia/629"


def edicoes() -> list[tuple[int, str, str]]:
    """[(id, nome da edição no link, rótulo do seletor)]."""
    c = pegar(COMPETICAO, PASTA / "competicao_liga-indonesia.html").decode("utf-8", "replace")
    # a página de uma edição qualquer traz o seletor com todas as temporadas
    ed = re.search(r'href="(/edicao/[^"]+/\d+)"', c)
    t = pegar("https://www.ogol.com.br" + ed.group(1), PASTA / "temporadas_liga-indonesia.html").decode("utf-8", "replace")
    nomes = {}
    for pagina in (c, t):
        nomes.update({int(i): n for n, i in re.findall(r'/edicao/([a-z0-9-]+)/(\d+)', pagina) if n != "-"})
    rot = {int(i): r.strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>\s*(\d{4}(?:/\d{2})?)', t)}
    return [(i, nomes.get(i, ""), r) for i, r in sorted(rot.items(), key=lambda x: x[1]) if r != "2026/27"]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    so = {int(a) for a in sys.argv[1:]}
    indice = []
    for ed, nome, rot in edicoes():
        arq = PASTA / f"{ed}.json"
        if ed in so and not arq.exists():
            jogos = calendario(ed, CACHE, "calendario")
            arq.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        jogos = json.loads(arq.read_text(encoding="utf-8")) if arq.exists() else None
        datas = sorted(j["data"] for j in jogos or [] if j.get("data"))
        indice.append({"id": ed, "nome": nome, "rotulo": rot, "jogos": None if jogos is None else len(jogos),
                       "primeira": datas[0] if datas else None, "ultima": datas[-1] if datas else None})
        print(ed, nome, rot, indice[-1]["jogos"], indice[-1]["primeira"], indice[-1]["ultima"], flush=True)
    (PASTA / "edicoes.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
