"""Baixa do ogol a liga de Taipé Chinesa ("liga-taipe", id 745; as edições com o nome "taiwan-league-AAAA-AA") para
data/coleta/tpe-1/ogol/: a página da competição, o seletor de temporadas (a página da edição 2026/27, id 224136:
'<option value="203817" >2026'; a página da 2025/26 responde "Competições") e, para as edições pedidas, o calendário (<id>.json) e o índice ogol/edicoes.json
([{id, rotulo, jogos, primeira, ultima}]).

Baixado com --todas em 23/12/2026 (as edições que vieram incompletas, com a página "Competições" do limite de ritmo,
baixadas de novo pelo id: 120124, 129038, 186590). Há jogos em 2009 (o rótulo "2010"), de 2011 a 2014 e de 2017 em
diante; as edições de 1983 a 2008 e a "2016" (2015/16) estão vazias. O rótulo erra nas antigas: a temporada de cada edição
sai das datas dos jogos (fontes.edicao_ogol). 2026/27, em andamento, fica de fora. As páginas de calendário ficam em
data/cache/ogol-tpe-1/calendario_<id>_p<n>.html.

Copiado de coleta/bhr-1/baixar_ogol.py (23/12/2026); trocados a competição, o seletor e as pastas.

Uso: python coleta/tpe-1/baixar_ogol.py            (só o seletor e a lista das edições)
     python coleta/tpe-1/baixar_ogol.py id [id ...] (o calendário dessas edições)
     python coleta/tpe-1/baixar_ogol.py --todas     (o calendário de todas as edições ainda não baixadas)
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
PASTA = RAIZ / "data" / "coleta" / "tpe-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-tpe-1"
SELETOR = PASTA / "temporadas_taiwan-league.html"


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo do seletor)], sem a 2026/27 (id 224136). O rótulo é o ano final: "2026" é a 2025/26, "2017" é a
    2016/17, "2001" é a 2000/01."""
    pegar("https://www.ogol.com.br/competicao/liga-taipe/745", PASTA / "competicao_liga-taipe.html")
    pegar("https://www.ogol.com.br/edicao/taiwan-league-2026-27/224136", SELETOR)
    t = SELETOR.read_text(encoding="utf-8", errors="replace")
    rot = {int(i): r.strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>(\d{4})<', t)}
    return [(i, r) for i, r in sorted(rot.items(), key=lambda kv: kv[1]) if i != 224136]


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
        if (todas and not arq.exists()) or ed in so:
            jogos = calendario(ed, CACHE, "calendario")
            arq.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        if not arq.exists():
            indice.append({"id": ed, "rotulo": rot, "jogos": None, "primeira": None, "ultima": None})
            print(ed, rot, "(calendário não baixado)", flush=True)
            continue
        jogos = json.loads(arq.read_text(encoding="utf-8"))
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        indice.append({"id": ed, "rotulo": rot, "jogos": len(jogos), "primeira": datas[0] if datas else None,
                       "ultima": datas[-1] if datas else None})
        print(ed, rot, len(jogos), "jogos", indice[-1]["primeira"], indice[-1]["ultima"], flush=True)
    (PASTA / "edicoes.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
