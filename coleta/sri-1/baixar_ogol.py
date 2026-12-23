"""Pesquisa de escopo no ogol da liga do Sri Lanka ("liga-sri-lanka"): guarda em data/coleta/sri-1/ogol/ a página da
competição (competicao_liga-sri-lanka.html), a da edição atual (edicao_<id>.html, com o seletor de edições) e o
índice do seletor (edicoes_seletor.json: [{id, rotulo}]).

Com ids na linha de comando, baixa também o calendário dessas edições para ogol/<id>.json; as páginas de calendário
ficam em data/cache/ogol-sri-1/calendario_<id>_p<n>.html. Em 23/12/2026 foram baixadas todas as 37 edições do seletor:
só têm jogos a "2011" (34866, a 2010/11), a "2012" (34868, a 2011/12), a "2018" (125177, a 2017/18), a "2019" (132348,
a 2018/19), a "2021" (159864) e a "2026/27" (221143, a Super League de 2026, fora do escopo); as outras vêm vazias
(fontes.OGOL_EDICAO).

Uso: python coleta/sri-1/baixar_ogol.py [id ...]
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
PASTA = RAIZ / "data" / "coleta" / "sri-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-sri-1"
BASE = "https://www.ogol.com.br"


def edicoes() -> list[dict]:
    """[{id, rotulo}] do seletor da página da edição atual."""
    comp = pegar(BASE + "/competicao/liga-sri-lanka", PASTA / "competicao_liga-sri-lanka.html", espera=2.5)
    m = re.search(rb'href="/edicao/([^"/]+)/(\d+)"', comp)
    ed = int(m.group(2))
    t = pegar(f"{BASE}/edicao/{m.group(1).decode()}/{ed}", PASTA / f"edicao_{ed}.html", espera=2.5)
    t = t.decode("utf-8", "replace")
    # só as edições (rótulo "2019" ou "2018/19"); o seletor de rodadas ("Rodada 1") fica de fora
    rot = {int(i): r.strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>\s*(\d{4}(?:/\d{2})?)\s*<', t)}
    return [{"id": i, "rotulo": r} for i, r in sorted(rot.items(), key=lambda kv: kv[1])]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    eds = edicoes()
    (PASTA / "edicoes_seletor.json").write_text(json.dumps(eds, ensure_ascii=False, indent=0), encoding="utf-8")
    for e in eds:
        print(e["id"], e["rotulo"], flush=True)
    for a in sys.argv[1:]:
        CACHE.mkdir(parents=True, exist_ok=True)
        jogos = calendario(int(a), CACHE, "calendario")
        (PASTA / f"{a}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        print(a, len(jogos), "jogos", datas[0] if datas else None, datas[-1] if datas else None, flush=True)
