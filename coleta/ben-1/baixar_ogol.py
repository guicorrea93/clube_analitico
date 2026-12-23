"""Baixa o calendário de cada edição do campeonato do Benin no ogol ("Liga Benin") para data/coleta/ben-1/ogol/<id>.json.

As edições vêm do menu da página da edição 2026/27 (ogol.com.br/edicao/liga-benin-2026-2027/222057), guardada em
data/coleta/ben-1/ogol/competicao_lb.html (a competição é ogol.com.br/competicao/liga-benin/758). O menu vai de 1969 a
2026/27, com 57 opções e os rótulos deslocados em relação à RSSSF ("2010" é a 2009/10, "2015" a 2014/15, "2020/21" a
2021); não tem 2016. Só têm jogos (visto em 22/12/2026) a 2009/10, a 2014/15 (a tabela inteira, mas a liga parou na 10ª
rodada) e as de 2018/19 em diante: só elas são baixadas (edicoes.OGOL_ID). As páginas de calendário ficam em
data/cache/ogol-ben-1/calendario_<id>_p<n>.html (o agente 1 tira os caches do git). O ogol às vezes devolve a página
"Competições" ou o calendário de outra edição: o comum (ogol.calendario) confere o link da edição, apaga e tenta de novo.

Uso: python coleta/ben-1/baixar_ogol.py [temporada ...]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
sys.path.insert(0, str(AQUI))
from baixar import pegar  # noqa: E402
from edicoes import OGOL_ID  # noqa: E402
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "ben-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-ben-1"


def menu() -> dict[int, str]:
    """{id: rótulo no menu} de todas as edições do seletor."""
    arq = PASTA / "competicao_lb.html"
    if not arq.exists():
        pegar("https://www.ogol.com.br/edicao/liga-benin-2026-2027/222057", arq)
    t = arq.read_text(encoding="utf-8", errors="ignore")
    sel = next(s for s in re.findall(r"<select\b.*?</select>", t, flags=re.S) if "222057" in s)
    return {int(i): nome for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel)}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    m = menu()
    lista = [(i, m.get(i, "?"), t) for t, i in OGOL_ID.items()]
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "temporada": t} for i, n, t in lista],
                                                   ensure_ascii=False, indent=0), encoding="utf-8")
    alvo = set(sys.argv[1:])
    for i, nome, temp in lista:
        if alvo and temp not in alvo:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, "calendario")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{temp} {nome} ({i}): {len(js)} jogos", flush=True)
