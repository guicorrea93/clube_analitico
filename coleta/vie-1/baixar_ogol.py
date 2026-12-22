"""Baixa o calendário de cada edição da liga vietnamita no ogol ("liga-vietnamita", id 534; as edições com o nome
"liga-vietname-AAAA" ou "v-league-AAAA") para data/coleta/vie-1/ogol/<id>.json e escreve o índice ogol/edicoes.json
([{id, nome, rotulo, jogos, primeira, ultima}]).

As edições vêm do seletor de temporadas (data/coleta/vie-1/ogol/temporadas_liga-vietname.html: "<option
value="202863">2025/26"); o rótulo do ogol nem sempre é a temporada da RSSSF ("2004/05" é a de 2005, "2002" a de
2001/02): a temporada de cada edição sai das datas dos jogos (fontes.edicao_ogol). Só uma parte tem jogos; 2026/27, em
andamento, fica de fora. As páginas de calendário ficam em data/cache/ogol-vie-1/calendario_<id>_p<n>.html (o agente 1
tira os escudos delas).

Uso: python coleta/vie-1/baixar_ogol.py [id ...]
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
PASTA = RAIZ / "data" / "coleta" / "vie-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-vie-1"


def edicoes() -> list[tuple[int, str, str]]:
    """[(id, nome da edição no link, rótulo do seletor)]."""
    t = (PASTA / "temporadas_liga-vietname.html").read_text(encoding="utf-8", errors="replace")
    nomes = {int(i): n for n, i in re.findall(r'/edicao/((?:liga-vietname|v-league)-[0-9-]+)/(\d+)', t)}
    c = pegar("https://www.ogol.com.br/competicao/liga-vietnamita/534", PASTA / "competicao_liga-vietnamita.html")
    nomes.update({int(i): n for n, i in re.findall(r'/edicao/((?:liga-vietname|v-league)-[0-9-]+)/(\d+)',
                                                      c.decode("utf-8", "replace"))})
    rot = {int(i): r.strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>(\d{4}(?:/\d{2})?)', t)}
    return [(i, nomes.get(i, ""), r) for i, r in sorted(rot.items()) if r != "2026/27"]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    so = {int(a) for a in sys.argv[1:]}
    indice = []
    for ed, nome, rot in edicoes():
        arq = PASTA / f"{ed}.json"
        if not arq.exists() or ed in so:
            jogos = calendario(ed, CACHE, "calendario")
            arq.write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        jogos = json.loads(arq.read_text(encoding="utf-8"))
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        indice.append({"id": ed, "nome": nome, "rotulo": rot, "jogos": len(jogos), "primeira": datas[0] if datas else None,
                       "ultima": datas[-1] if datas else None})
        print(ed, nome, rot, len(jogos), "jogos", indice[-1]["primeira"], indice[-1]["ultima"], flush=True)
    (PASTA / "edicoes.json").write_text(json.dumps(indice, ensure_ascii=False, indent=0), encoding="utf-8")
