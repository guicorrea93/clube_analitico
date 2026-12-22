"""Baixa o calendário de cada edição da liga iraquiana no ogol ("liga-iraquiana", id 2569) para
data/coleta/irq-1/ogol/<id>.json e escreve o índice ogol/edicoes.json ([{id, rotulo, jogos, primeira, ultima}]).

A temporada de cada edição sai das datas dos jogos (importar.py). As edições vêm do seletor da página de uma edição
(a de 2023/24, guardada em data/coleta/irq-1/ogol/temporadas_liga-iraquiana.html); as páginas de calendário ficam
em data/cache/ogol-irq-1/calendario_<id>_p<n>.html (o agente 1 tira os escudos delas).

Uso: python coleta/irq-1/baixar_ogol.py [id ...]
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
PASTA = RAIZ / "data" / "coleta" / "irq-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-irq-1"


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo)] do seletor de uma página de edição ('<option value="179565" >2023/24</option>' e a edição aberta com
    "selected"); só de 2018/19 a 2025/26 (antes o ogol tem as edições sem jogos; 2026/27 em andamento)."""
    t = (PASTA / "temporadas_liga-iraquiana.html").read_text(encoding="utf-8", errors="ignore")
    eds = re.findall(r'<option value="(\d+)"\s*(?:selected)?\s*>\s*(\d{4}/\d{2})\s*<', t)
    return list(dict.fromkeys((int(i), r) for i, r in eds if "2018/19" <= r <= "2025/26"))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    so = {int(a) for a in sys.argv[1:]}
    indice = []
    for ed, rot in edicoes():
        arq = PASTA / f"{ed}.json"
        if not so or ed in so:
            jogos = calendario(ed, CACHE, f"calendario_{ed}")
            arq.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        jogos = json.loads(arq.read_text(encoding="utf-8"))
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        indice.append({"id": ed, "rotulo": rot, "jogos": len(jogos), "primeira": datas[0] if datas else None,
                       "ultima": datas[-1] if datas else None})
        print(ed, rot, len(jogos), "jogos", indice[-1]["primeira"], indice[-1]["ultima"], flush=True)
    (PASTA / "edicoes.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
