"""Baixa o calendário de cada edição da liga do Malawi no ogol ("Liga do Maláui") para data/coleta/mwi-1/ogol/<id>.json.

As edições vêm do menu da página da competição (ogol.com.br/competicao/liga-do-malaui, guardada em
data/coleta/mwi-1/ogol/competicao_lm.html). O menu vai de "1985/86" a 2026, com rótulos deslocados em relação à RSSSF
(o "2016/17" é a temporada de 2017, o "2017/18" a de 2018, o "2018/19" a de 2019, o "2021/22" a de 2022; ver
edicoes._OGOL_ROTULO). Só há jogos de 2017 em diante (visto em 23/12/2026): de "1985/86" a "2015/16", a "2019/20" (que não
corresponde a nenhuma temporada da RSSSF) e a "2021/22" (2022) vêm sem jogos. Baixa as edições de "2015/16" em diante
(menos a 2026, em andamento); as páginas de calendário ficam em data/cache/ogol-mwi-1/calendario_<rótulo>_<id>_p<n>.html
(o agente 1 tira os caches do git). O comum (ogol.calendario) confere o link da edição na página (o ogol às vezes
devolve outra) e tenta de novo com pausa.

Uso: python coleta/mwi-1/baixar_ogol.py [id ...]
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "mwi-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-mwi-1"
PRIMEIRO = 2015     # "2015/16" (as edições anteriores não têm nenhum jogo)
FORA = {215923}     # 2026: em andamento


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo no menu)] das edições de "2015/16" em diante, sem a 2026."""
    arq = PASTA / "competicao_lm.html"
    if not arq.exists():
        pegar("https://www.ogol.com.br/competicao/liga-do-malaui", arq)
    t = arq.read_text(encoding="utf-8", errors="ignore")
    sel = re.findall(r"<select\b.*?</select>", t, flags=re.S)[0]
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        if int(nome[:4]) >= PRIMEIRO and int(i) not in FORA:
            saida.append((int(i), nome))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "ano_inicio": int(n[:4])} for i, n in lista],
                                                   ensure_ascii=False, indent=0), encoding="utf-8")
    ids = {int(a) for a in sys.argv[1:]}
    for i, nome in lista:
        if ids and i not in ids:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, f"calendario_{nome.replace('/', '-')}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{nome} ({i}): {len(js)} jogos", flush=True)
