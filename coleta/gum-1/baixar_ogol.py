"""Baixa a liga de Guam no ogol ("liga-guam", id 630; as edições com o nome "guam-soccer-league-AAAA") para
data/coleta/gum-1/ogol/: a página da competição, o seletor de edições (a página da edição 2025,
temporadas_guam-soccer-league.html) e o índice das edições (edicoes.json: [{id, rotulo}]).

Depois baixa o calendário das edições pedidas na linha de comando para data/coleta/gum-1/ogol/<id>.json
([{data, mandante, visitante, placar, ...}]); as páginas ficam em data/cache/ogol-gum-1/calendario_<id>_p<n>.html.
Na pesquisa de escopo, só amostras (sem id na linha de comando, nenhum calendário).

Uso: python coleta/gum-1/baixar_ogol.py [id ...]
"""
from __future__ import annotations

import html
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "gum-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-gum-1"
SELETOR = PASTA / "temporadas_guam-soccer-league.html"


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo do seletor)], em ordem de id."""
    pegar("https://www.ogol.com.br/competicao/liga-guam/630", PASTA / "competicao_liga-guam.html")
    pegar("https://www.ogol.com.br/edicao/guam-soccer-league-2025/196998", SELETOR)
    t = SELETOR.read_text(encoding="utf-8", errors="replace")
    rot = {int(i): html.unescape(r).strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>([^<]+)<', t)}
    # o seletor também tem as rodadas ("Rodada 1"): ficam só as edições (rótulo com o ano)
    return [(i, r) for i, r in sorted(rot.items()) if i and not r.startswith("Rodada") and re.search(r"\d\d$", r)]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    eds = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "rotulo": r} for i, r in eds], ensure_ascii=False, indent=0),
                                        encoding="utf-8")
    for ed, rot in eds:
        print(ed, rot, flush=True)
    for ed in [int(a) for a in sys.argv[1:]]:
        jogos = calendario(ed, CACHE, "calendario")
        (PASTA / f"{ed}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        print(ed, len(jogos), "jogos", datas[:1], datas[-1:], flush=True)
