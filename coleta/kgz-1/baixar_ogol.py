"""Baixa o calendário de cada edição da liga do Quirguistão no ogol ("liga-quirguizistao", id 1528, achada pela página
do país, /pais/quirguistao, em 23/12/2026) para data/coleta/kgz-1/ogol/<id>.json e escreve o índice ogol/edicoes.json
([{id, rotulo, temporada, jogos, primeira, ultima}]).

As edições vêm do seletor de temporadas da edição 2026 (data/coleta/kgz-1/ogol/temporadas_kyrgyz-premier-ligasy.html:
"<option value="213668">2026"). O seletor tem 35 edições: de "1991/92" a "2014/15" com rótulo de duas temporadas e de
2016 em diante com o ano. A liga é de ano civil, e as 35 casam com 1992 a 2026 se "AAAA/BB" for o ano BB ("1991/92" =
1992, "2014/15" = 2015; a confirmar quando houver jogos).

Na pesquisa de escopo (23/12) só se baixam amostras: 2016 (118671, 63 jogos), 2017 (105136, 60) e 2019 (140559, 112)
vêm com jogos; "2014/15" (92147) e "1998/99" (41249) vêm vazias.

Uso: python coleta/kgz-1/baixar_ogol.py            (todas)
     python coleta/kgz-1/baixar_ogol.py 118671 ...   (só essas, baixadas de novo se o .json já existe)
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "kgz-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-kgz-1"


def temporada(rotulo: str) -> str:
    """"1991/92" -> "1992"; "2026" -> "2026"."""
    m = re.fullmatch(r"(\d{2})(\d{2})/(\d{2})", rotulo)
    return (m.group(1) if m.group(3) != "00" else str(int(m.group(1)) + 1)) + m.group(3) if m else rotulo


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo)]."""
    t = (PASTA / "temporadas_kyrgyz-premier-ligasy.html").read_text(encoding="utf-8", errors="replace")
    t = t[:t.find("Escolha uma jornada")] if "Escolha uma jornada" in t else t
    return [(int(i), r.strip()) for i, r in re.findall(r'<option value="(\d+)"[^>]*>(\d{4}(?:/\d{2})?)<', t) if i]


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
        indice.append({"id": ed, "rotulo": rot, "temporada": temporada(rot), "jogos": len(jogos),
                       "primeira": datas[0] if datas else None, "ultima": datas[-1] if datas else None})
        print(ed, rot, temporada(rot), len(jogos), "jogos", indice[-1]["primeira"], indice[-1]["ultima"], flush=True)
    if not so:
        (PASTA / "edicoes.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
