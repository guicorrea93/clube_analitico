"""Liga omanita no ogol ("liga-oma", id 3360): guarda a página da competição (data/coleta/oma-1/ogol/
competicao_liga-oma.html) e a de uma edição, de onde sai o seletor de temporadas (temporadas_liga-oma.html: "<option
value="ID">2025/26"), e escreve o índice ogol/edicoes.json ([{id, nome, rotulo, jogos, primeira, ultima}], com
jogos = null para as edições ainda não baixadas).

Na pesquisa de escopo (22/12) só baixa o calendário das edições pedidas na linha de comando (amostras); depois do
escopo aprovado, "--todas" baixa todas (menos 2026/27, em andamento). As páginas de calendário ficam em
data/cache/ogol-oma-1/calendario_<id>_p<n>.html.

Uso: python coleta/oma-1/baixar_ogol.py [id ...] [--todas]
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
PASTA = RAIZ / "data" / "coleta" / "oma-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-oma-1"
COMPETICAO = "https://www.ogol.com.br/competicao/liga-oma/3360"


def edicoes() -> list[tuple[int, str, str]]:
    """[(id, nome da edição no link, rótulo do seletor)]."""
    c = pegar(COMPETICAO, PASTA / "competicao_liga-oma.html").decode("utf-8", "replace")
    nomes = {int(i): n for n, i in re.findall(r'/edicao/([a-z0-9-]+)/(\d+)', c)}
    # o seletor de temporadas vem na página de uma edição (a mais nova que a competição liga)
    ed = max(nomes)
    t = pegar(f"https://www.ogol.com.br/edicao/{nomes[ed]}/{ed}", PASTA / "temporadas_liga-oma.html")
    t = t.decode("utf-8", "replace")
    nomes.update({int(i): n for n, i in re.findall(r'/edicao/([a-z0-9-]+)/(\d+)', t)})
    rot = {int(i): r.strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>\s*(\d{4}(?:/\d{2})?)', t)}
    return [(i, nomes.get(i, ""), r) for i, r in sorted(rot.items()) if r != "2026/27"]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    todas = "--todas" in sys.argv[1:]
    so = {int(a) for a in sys.argv[1:] if a.isdigit()}
    indice = []
    for ed, nome, rot in edicoes():
        arq = PASTA / f"{ed}.json"
        if (todas or ed in so) and (not arq.exists() or ed in so):
            jogos = calendario(ed, CACHE, "calendario")
            arq.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        if arq.exists():
            jogos = json.loads(arq.read_text(encoding="utf-8"))
            datas = sorted(j["data"] for j in jogos if j.get("data"))
            indice.append({"id": ed, "nome": nome, "rotulo": rot, "jogos": len(jogos),
                           "primeira": datas[0] if datas else None, "ultima": datas[-1] if datas else None})
        else:
            indice.append({"id": ed, "nome": nome, "rotulo": rot, "jogos": None, "primeira": None, "ultima": None})
        print(ed, nome, rot, indice[-1]["jogos"], indice[-1]["primeira"], indice[-1]["ultima"], flush=True)
    (PASTA / "edicoes.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
