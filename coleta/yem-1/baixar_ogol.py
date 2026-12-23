"""Liga do Iêmen no ogol ("campeonato-do-iemen", id 3339): guarda a página da competição (data/coleta/yem-1/ogol/
competicao_campeonato-do-iemen.html), que já traz o seletor de temporadas ("<option value="ID">2025/26"), e escreve o
índice ogol/edicoes.json ([{id, rotulo, jogos, primeira, ultima}], com jogos = null para as edições ainda não baixadas).

Na pesquisa de escopo (23/12) baixou as amostras (91869 = 1990/91, 91859 = 2003/04, 91850 = 2013/14, 218934 =
2025/26); depois do escopo aprovado, "--todas" baixou todas (23/12): só há jogos na final de 1999/2000 (91779), na
final de 2019/20 (159090), em 2021 (161884, rótulo "2020/21"), em 2023/24 (179392) e em 2025/26 (fora do escopo). As páginas de
calendário ficam em data/cache/ogol-yem-1/calendario_<id>_p<n>.html.

Uso: python coleta/yem-1/baixar_ogol.py [id ...] [--todas]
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
PASTA = RAIZ / "data" / "coleta" / "yem-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-yem-1"
COMPETICAO = "https://www.ogol.com.br/competicao/campeonato-do-iemen"


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo do seletor)], da mais antiga à mais nova."""
    c = pegar(COMPETICAO, PASTA / "competicao_campeonato-do-iemen.html").decode("utf-8", "replace")
    rot = {int(i): r.strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>\s*(\d{4}(?:/\d{2})?)', c)}
    return sorted(rot.items(), key=lambda x: x[1])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    todas = "--todas" in sys.argv[1:]
    so = {int(a) for a in sys.argv[1:] if a.isdigit()}
    indice = []
    for ed, rot in edicoes():
        arq = PASTA / f"{ed}.json"
        if (todas or ed in so) and (not arq.exists() or ed in so):
            jogos = calendario(ed, CACHE, "calendario")
            arq.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        if arq.exists():
            jogos = json.loads(arq.read_text(encoding="utf-8"))
            datas = sorted(j["data"] for j in jogos if j.get("data"))
            indice.append({"id": ed, "rotulo": rot, "jogos": len(jogos),
                           "primeira": datas[0] if datas else None, "ultima": datas[-1] if datas else None})
        else:
            indice.append({"id": ed, "rotulo": rot, "jogos": None, "primeira": None, "ultima": None})
        print(ed, rot, indice[-1]["jogos"], indice[-1]["primeira"], indice[-1]["ultima"], flush=True)
    (PASTA / "edicoes.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
