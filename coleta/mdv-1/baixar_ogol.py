"""Baixa do ogol o calendário de cada edição da liga das Maldivas ("liga-das-maldivas", id 3340) para
data/coleta/mdv-1/ogol/<id>.json e escreve o índice ogol/edicoes.json ([{id, rotulo, temporada, jogos, primeira,
ultima}]).

As edições vêm do seletor da página da edição 2025/26 (data/coleta/mdv-1/ogol/edicao_208244.html: "<option
value="208244">2025/26"): 41 edições, de 1985 a 2023, a 2025/26 e a "2027" (a 2026/27, em andamento). Ficam só as do
escopo (2000 a 2025/26). O ogol só tem os jogos de 2017 em diante (as edições de antes vêm vazias). O rótulo do ogol nem
sempre é a temporada da lista de campeões (ROTULO; pelas datas dos jogos): o "2019" é a 2019/20 (de 14/06/2019 a
02/03/2020) e o "2021" é a 2020/21 (de 13/12/2020 a 2021); o "2020" mistura jogos de 2019 (outro torneio, a fase "C")
e fica de fora. As páginas de calendário ficam em data/cache/ogol-mdv-1/calendario_<id>_p<n>.html (o agente 1 tira os
escudos delas).

Também guarda a página do país (pais_maldivas.html), a da competição e o seletor (edicoes_seletor.json), da pesquisa
de escopo.

Uso: python coleta/mdv-1/baixar_ogol.py [id ...]   (os ids passados são baixados de novo)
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
PASTA = RAIZ / "data" / "coleta" / "mdv-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-mdv-1"
BASE = "https://www.ogol.com.br"
EDICAO = PASTA / "edicao_208244.html"
# rótulo do ogol -> temporada da lista de campeões (pelas datas); "fora": a edição que não entra
ROTULO = {"2019": "2019/20", "2020": "fora", "2021": "2020/21"}


def edicoes() -> list[dict]:
    """[{id, rotulo}] do seletor da página da edição 2025/26."""
    pegar(BASE + "/pais/maldivas/112", PASTA / "pais_maldivas.html", espera=2.5)
    pegar(BASE + "/edicao/liga-das-maldivas-2025-2026/208244", EDICAO, espera=2.5)
    t = EDICAO.read_text(encoding="utf-8", errors="replace")
    # só as edições (rótulo "1985" ou "2025/26"); o seletor de rodadas ("Rodada 1") fica de fora
    rot = {int(i): r.strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>\s*(\d{4}(?:/\d{2})?)\s*<', t)}
    return [{"id": i, "rotulo": r} for i, r in sorted(rot.items(), key=lambda kv: kv[1])]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    so = {int(a) for a in sys.argv[1:]}
    eds = edicoes()
    (PASTA / "edicoes_seletor.json").write_text(json.dumps(eds, ensure_ascii=False, indent=0), encoding="utf-8")
    indice = []
    for e in eds:
        ed, rot = e["id"], e["rotulo"]
        if rot < "2000" or rot == "2027":
            continue
        arq = PASTA / f"{ed}.json"
        if not arq.exists() or ed in so:
            jogos = calendario(ed, CACHE, "calendario")
            arq.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        jogos = json.loads(arq.read_text(encoding="utf-8"))
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        indice.append({"id": ed, "rotulo": rot, "temporada": ROTULO.get(rot, rot), "jogos": len(jogos),
                       "primeira": datas[0] if datas else None, "ultima": datas[-1] if datas else None})
        print(ed, rot, len(jogos), "jogos", indice[-1]["primeira"], indice[-1]["ultima"], flush=True)
    (PASTA / "edicoes.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
