"""Baixa o calendário de cada edição da liga do Bahrein no ogol ("liga-barenita", id 821; as edições com o nome
"bahrain-premier-league-AAAA-AA") para data/coleta/bhr-1/ogol/<id>.json e escreve o índice ogol/edicoes.json
([{id, rotulo, jogos, primeira, ultima}]).

As edições vêm do seletor de temporadas (data/coleta/bhr-1/ogol/temporadas_bahrain-premier-league.html, a página da
edição 2026/27: "<option value="204415">2025/26"), 70 edições de 1956/57 a 2025/26; o rótulo é a temporada (o ogol
chama de 2001/02 a liga de classificação de 2002, a "Bahrain 2002" da RSSSF). 2026/27, em andamento, fica de fora. Só
as edições recentes têm jogos. As páginas de calendário ficam em data/cache/ogol-bhr-1/calendario_<id>_p<n>.html (o
agente 1 tira os escudos delas).

Uso: python coleta/bhr-1/baixar_ogol.py [id ...]   (sem ids: todas as edições que ainda não foram baixadas)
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
PASTA = RAIZ / "data" / "coleta" / "bhr-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-bhr-1"
SELETOR = PASTA / "temporadas_bahrain-premier-league.html"


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo do seletor)], sem a 2026/27."""
    pegar("https://www.ogol.com.br/edicao/bahrain-premier-league-2026-27/222157", SELETOR)
    pegar("https://www.ogol.com.br/competicao/liga-barenita/821", PASTA / "competicao_liga-barenita.html")
    t = SELETOR.read_text(encoding="utf-8", errors="replace")
    rot = {int(i): r.strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>(\d{4}/\d{2})<', t)}
    return [(i, r) for i, r in sorted(rot.items(), key=lambda kv: kv[1]) if r != "2026/27"]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    so = {int(a) for a in sys.argv[1:]}
    indice = []
    for ed, rot in edicoes():
        arq = PASTA / f"{ed}.json"
        if not arq.exists() or ed in so:
            jogos = calendario(ed, CACHE, "calendario")
            arq.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        jogos = json.loads(arq.read_text(encoding="utf-8"))
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        indice.append({"id": ed, "rotulo": rot, "jogos": len(jogos), "primeira": datas[0] if datas else None,
                       "ultima": datas[-1] if datas else None})
        print(ed, rot, len(jogos), "jogos", indice[-1]["primeira"], indice[-1]["ultima"], flush=True)
    (PASTA / "edicoes.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
