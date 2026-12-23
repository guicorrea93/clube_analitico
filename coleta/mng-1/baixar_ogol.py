"""Baixa a liga da Mongólia no ogol ("liga-mongolia", id 2627; as edições com o nome "national-premier-league-AAAA-AA")
para data/coleta/mng-1/ogol/: a página da competição, o seletor de edições (a página da edição 2025/26,
temporadas_national-premier-league.html) e o índice das edições (edicoes.json: [{id, rotulo}]).

Depois baixa o calendário das edições pedidas na linha de comando (sem nenhuma, as de fontes.OGOL_ID, de 2011 a
2025/26) para data/coleta/mng-1/ogol/<id>.json ([{data, mandante, visitante, placar, ...}]); as páginas ficam em
data/cache/ogol-mng-1/calendario_<id>_p<n>.html. O ogol corta os pedidos rápidos: a edição que vier incompleta ("AVISO")
se baixa de novo (o cache guarda as páginas boas). Os rótulos do seletor não batem com a temporada ("Liga Mongólia
2015/16" é a de 2015, "2018/19" a de 2019, "2011/12" a de 2012); a "Liga Mongólia 2015" (92150) não tem jogos, e por isso
2016 fica sem o ogol.

Uso: python coleta/mng-1/baixar_ogol.py [id ...]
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
PASTA = RAIZ / "data" / "coleta" / "mng-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-mng-1"
SELETOR = PASTA / "temporadas_national-premier-league.html"


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo do seletor)], em ordem de id. Os rótulos variam ("Liga Mongólia 2015/16", "National Premier League
    18", "National Premier League 25/26") e não batem com a temporada da RSSSF: a "2015/16" do ogol é a liga de 2016."""
    pegar("https://www.ogol.com.br/competicao/liga-mongolia/2627", PASTA / "competicao_liga-mongolia.html")
    pegar("https://www.ogol.com.br/edicao/national-premier-league-2025-26/207125", SELETOR)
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
    if len(sys.argv) > 1:
        pedidas = [int(a) for a in sys.argv[1:]]
    else:
        sys.path.insert(0, str(AQUI))
        from fontes import OGOL_ID
        pedidas = list(OGOL_ID.values())
    for ed in pedidas:
        arq = PASTA / f"{ed}.json"
        jogos = calendario(ed, CACHE, "calendario")
        arq.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        print(ed, len(jogos), "jogos", datas[:1], datas[-1:], flush=True)
