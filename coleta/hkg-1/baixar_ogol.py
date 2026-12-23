"""Baixa o calendário de cada edição da liga de Hong Kong no ogol ("premier-league-hong-kong", id 535; o ogol junta a
antiga First Division e a Premier League numa competição só) para data/coleta/hkg-1/ogol/<id>.json e escreve o índice
ogol/edicoes.json ([{id, rotulo, jogos, primeira, ultima}]).

As edições vêm do seletor de temporadas (data/coleta/hkg-1/ogol/temporadas_premier-league-hong-kong.html, a página da
edição 2026/27: "<option value="217396">2025/26"), 118 edições de 1908/09 a 2025/26 (o seletor lista também os anos de
guerra, 1942/43 a 1944/45, sem campeonato). 2026/27, em andamento, fica de fora. As páginas de calendário ficam em
data/cache/ogol-hkg-1/calendario_<id>_p<n>.html.

Na pesquisa de escopo só se baixam amostras: python coleta/hkg-1/baixar_ogol.py 217396 29170
Uso: python coleta/hkg-1/baixar_ogol.py [--todas] [id ...]   (--todas: as edições que ainda não foram baixadas)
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
PASTA = RAIZ / "data" / "coleta" / "hkg-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-hkg-1"
SELETOR = PASTA / "temporadas_premier-league-hong-kong.html"


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo do seletor)], sem a 2026/27."""
    pegar("https://www.ogol.com.br/edicao/premier-league-hong-kong-2026-27/222118", SELETOR)
    pegar("https://www.ogol.com.br/competicao/premier-league-hong-kong/535", PASTA / "competicao_premier-league-hong-kong.html")
    t = SELETOR.read_text(encoding="utf-8", errors="replace")
    rot = {int(i): r.strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>(\d{4}/\d{2})<', t)}
    return [(i, r) for i, r in sorted(rot.items(), key=lambda kv: kv[1]) if r != "2026/27"]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    args = sys.argv[1:]
    todas = "--todas" in args
    so = {int(a) for a in args if a.isdigit()}
    indice = []
    for ed, rot in edicoes():
        arq = PASTA / f"{ed}.json"
        if ed in so or (todas and not arq.exists()):
            jogos = calendario(ed, CACHE, "calendario")
            arq.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        if not arq.exists():
            continue
        jogos = json.loads(arq.read_text(encoding="utf-8"))
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        indice.append({"id": ed, "rotulo": rot, "jogos": len(jogos), "primeira": datas[0] if datas else None,
                       "ultima": datas[-1] if datas else None})
        print(ed, rot, len(jogos), "jogos", indice[-1]["primeira"], indice[-1]["ultima"], flush=True)
    (PASTA / "edicoes.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
