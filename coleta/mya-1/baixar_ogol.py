"""Baixa o calendário de cada edição da liga de Mianmar no ogol ("liga-myanmar"; o ogol junta a MNL numa competição só,
de 2008 a 2026/27) para data/coleta/mya-1/ogol/<id>.json e escreve o índice ogol/edicoes.json ([{id, rotulo,
temporada, jogos, primeira, ultima}]).

As edições vêm do seletor de temporadas (data/coleta/mya-1/ogol/temporadas_liga-myanmar.html, uma cópia da página da
competição: "<option value="54587">2013"). Os rótulos do ogol nem sempre são a temporada (ROTULO, conferido pelas datas
dos jogos): "2009" é a 2009/10 (set/2009 a jan/2010), "2024" é a 2023 e "2025" é a 2024/25 (começa em 06/07/2024). Ficam
de fora: 2008 (0 jogos; a MNL começou em 2009), 2021 (não disputada, o golpe militar) e 2027 (a 2026/27, em andamento).
As páginas de calendário ficam em data/cache/ogol-mya-1/calendario_<id>_p<n>.html.

Uso: python coleta/mya-1/baixar_ogol.py [--todas] [id ...]   (--todas: as edições que ainda não foram baixadas)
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
PASTA = RAIZ / "data" / "coleta" / "mya-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-mya-1"
SELETOR = PASTA / "temporadas_liga-myanmar.html"
# rótulo do seletor -> temporada da lista de campeões (pelas datas dos jogos)
ROTULO = {"2009": "2009/10", "2024": "2023", "2025": "2024/25"}
FORA = {"2008", "2021", "2027"}


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo do seletor)], sem 2008, 2021 e 2027."""
    t = SELETOR.read_text(encoding="utf-8", errors="replace")
    rot = {int(i): r.strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>(\d{4}(?:/\d{2})?)<', t)}
    return [(i, r) for i, r in sorted(rot.items(), key=lambda kv: kv[1]) if r not in FORA]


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
        indice.append({"id": ed, "rotulo": rot, "temporada": ROTULO.get(rot, rot), "jogos": len(jogos),
                       "primeira": datas[0] if datas else None, "ultima": datas[-1] if datas else None})
        print(ed, rot, len(jogos), "jogos", indice[-1]["primeira"], indice[-1]["ultima"], flush=True)
    (PASTA / "edicoes.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
