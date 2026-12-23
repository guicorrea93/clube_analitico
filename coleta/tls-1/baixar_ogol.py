"""Baixa do ogol a liga de Timor-Leste ("liga-timor-leste", id 2734) para data/coleta/tls-1/ogol/.

Sempre salva a página da competição (ogol/competicao_liga-timor-leste.html) e a página da edição 2026 (id 219676), com
o seletor de temporadas (ogol/temporadas_liga-timor-leste.html: "<option value="id">2026</option>"). Com ids, baixa o
calendário dessas edições para ogol/<id>.json e atualiza o índice ogol/edicoes.json ([{id, rotulo, jogos, primeira,
ultima}]). As páginas de calendário ficam em data/cache/ogol-tls-1/calendario_<id>_p<n>.html.

As edições da Primeira Divisão: 142319 (2016), 125420 (2017), 122476 (2018), 140558 (2019), 162484 (2021), 175691
(2023), 200404 (2025) e 219676 (2026). Os rótulos 2006 (71305: só a final da Piala Kemerdekaan), 2010 (75855) e 2011
(75854: a Taça Digicel) e 2020 (145268: vazia) não são a liga. O ogol limita o ritmo: quando uma página falha, rode de
novo só aquele id (a página que falhou não fica no cache).

Uso: python coleta/tls-1/baixar_ogol.py [id ...]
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
PASTA = RAIZ / "data" / "coleta" / "tls-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-tls-1"
SELETOR = PASTA / "temporadas_liga-timor-leste.html"
COMPETICAO = PASTA / "competicao_liga-timor-leste.html"
LIGA = [142319, 125420, 122476, 140558, 162484, 175691, 200404, 219676]


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo do seletor)], em ordem de rótulo."""
    pegar("https://www.ogol.com.br/competicao/liga-timor-leste/2734", COMPETICAO, espera=2.5)
    pegar("https://www.ogol.com.br/edicao/liga-futebol-amador-timor-leste-2026/219676", SELETOR, espera=2.5)
    t = SELETOR.read_text(encoding="utf-8", errors="replace")
    rot = {int(i): r.strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>\s*(\d{4}(?:/\d{2})?)\s*<', t)}
    return sorted(rot.items(), key=lambda x: x[1])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    so = {int(a) for a in sys.argv[1:]}
    indice_arq = PASTA / "edicoes.json"
    indice = {e["id"]: e for e in json.loads(indice_arq.read_text(encoding="utf-8"))} if indice_arq.exists() else {}
    for ed, rot in edicoes():
        indice.setdefault(ed, {"id": ed, "rotulo": rot, "jogos": None, "primeira": None, "ultima": None})
        if ed not in so:
            continue
        jogos = calendario(ed, CACHE, "calendario")
        (PASTA / f"{ed}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        indice[ed] = {"id": ed, "rotulo": rot, "jogos": len(jogos), "primeira": datas[0] if datas else None,
                      "ultima": datas[-1] if datas else None}
        print(ed, rot, len(jogos), "jogos", indice[ed]["primeira"], indice[ed]["ultima"], flush=True)
    indice_arq.write_text(json.dumps(sorted(indice.values(), key=lambda e: e["rotulo"]), ensure_ascii=False, indent=0),
                          encoding="utf-8")
