"""Baixa a liga de Bangladesh do ogol ("liga-bangladexe"; as edições com o nome "liga-bangladexe-AAAA-AAAA") para
data/coleta/ban-1/ogol/.

As edições vêm do seletor de temporadas (ogol/temporadas_liga-bangladexe.html, a página da edição 2026/27, id 225246:
"<option value="id">2025/26"). Sem argumentos, só salva o seletor e a página da competição e escreve o índice
ogol/seletor.json ([{id, rotulo}]), sem calendários (fase de escopo). Com ids, baixa o calendário dessas edições para
ogol/<id>.json e as páginas para data/cache/ogol-ban-1/calendario_<id>_p<n>.html; "--todas" baixa todas (menos a
2026/27, em andamento) e escreve ogol/edicoes.json ([{id, rotulo, jogos, primeira, ultima}]).

Uso: python coleta/ban-1/baixar_ogol.py [id ...] [--todas]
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
PASTA = RAIZ / "data" / "coleta" / "ban-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-ban-1"
SELETOR = PASTA / "temporadas_liga-bangladexe.html"


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo do seletor)], em ordem de temporada (com a 2026/27)."""
    pegar("https://www.ogol.com.br/edicao/liga-bangladexe-2026-2027/225246", SELETOR)
    t = SELETOR.read_text(encoding="utf-8", errors="replace")
    m = re.search(r'href="(/competicao/[^"/]+/\d+)"', t)
    if m:
        pegar("https://www.ogol.com.br" + m.group(1), PASTA / "competicao_liga-bangladexe.html")
    rot = {int(i): r.strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>(\d{4}(?:/\d{2})?)<', t)}
    return sorted(rot.items(), key=lambda kv: kv[1])


def baixar(ed: int, rot: str) -> dict:
    arq = PASTA / f"{ed}.json"
    if not arq.exists():
        jogos = calendario(ed, CACHE, "calendario")
        arq.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
    jogos = json.loads(arq.read_text(encoding="utf-8"))
    datas = sorted(j["data"] for j in jogos if j.get("data"))
    item = {"id": ed, "rotulo": rot, "jogos": len(jogos), "primeira": datas[0] if datas else None,
            "ultima": datas[-1] if datas else None}
    print(ed, rot, len(jogos), "jogos", item["primeira"], item["ultima"], flush=True)
    return item


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    eds = edicoes()
    (PASTA / "seletor.json").write_text(json.dumps([{"id": i, "rotulo": r} for i, r in eds], ensure_ascii=False,
                                                   indent=0), encoding="utf-8")
    print(len(eds), "edições no seletor:", eds[0][1] if eds else "-", "a", eds[-1][1] if eds else "-", flush=True)
    so = {int(a) for a in sys.argv[1:] if a.isdigit()}
    if "--todas" in sys.argv[1:]:
        indice = [baixar(i, r) for i, r in eds if r not in ("2026/27", "2026/2027")]
        (PASTA / "edicoes.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
    else:
        for i, r in eds:
            if i in so:
                baixar(i, r)
