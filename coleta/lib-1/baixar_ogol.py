"""Baixa o calendário de cada edição da liga do Líbano no ogol ("liga-libano", id 826; as edições com o nome
"liga-libano-AAAA-AA") para data/coleta/lib-1/ogol/<id>.json e escreve o índice ogol/edicoes.json
([{id, rotulo, jogos, primeira, ultima}]).

As edições vêm do seletor de temporadas (data/coleta/lib-1/ogol/temporadas_liga-libano.html, a página da edição
2026/27: "<option value="204399">2025/26"): 93 edições de 1933/34 a 2025/26, inclusive os anos em que não houve
campeonato. Baixa só as 66 do escopo (campeoes.lista()); 2026/27, em andamento, fica de fora. O rótulo é a temporada.
Na pesquisa de escopo (23/12) a 2025/26 tinha 117 jogos, só da fase regular (as fases "Championship Round" e
"Relegation Round" sem jogos).

As páginas de calendário ficam em data/cache/ogol-lib-1/calendario_<id>_p<n>.html (o agente 1 tira os escudos delas).

Uso: python coleta/lib-1/baixar_ogol.py [id ...]   (sem ids: todas as edições do escopo que ainda não foram baixadas)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "lib-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-lib-1"
SELETOR = PASTA / "temporadas_liga-libano.html"


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo do seletor)] das temporadas do escopo."""
    from campeoes import lista
    escopo = {x["temporada"] for x in lista()}
    pegar("https://www.ogol.com.br/edicao/liga-libano-2026-2027/226418", SELETOR)
    pegar("https://www.ogol.com.br/competicao/liga-libano/826", PASTA / "competicao_liga-libano.html")
    t = SELETOR.read_text(encoding="utf-8", errors="replace")
    rot = {int(i): r.strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>(\d{4}/\d{2})<', t)}
    return [(i, r) for i, r in sorted(rot.items(), key=lambda kv: kv[1]) if r in escopo]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    so = {int(a) for a in sys.argv[1:]}
    indice = []
    for ed, rot in edicoes():
        if so and ed not in so:
            continue
        arq = PASTA / f"{ed}.json"
        if not arq.exists() or ed in so:
            jogos = calendario(ed, CACHE, "calendario")
            arq.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        jogos = json.loads(arq.read_text(encoding="utf-8"))
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        indice.append({"id": ed, "rotulo": rot, "jogos": len(jogos), "primeira": datas[0] if datas else None,
                       "ultima": datas[-1] if datas else None})
        print(ed, rot, len(jogos), "jogos", indice[-1]["primeira"], indice[-1]["ultima"], flush=True)
    if not so:
        (PASTA / "edicoes.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
