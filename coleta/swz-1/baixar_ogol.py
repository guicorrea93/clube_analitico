"""Baixa o calendário de cada edição do campeonato de Essuatíni no ogol ("Campeonato de Essuatini", Premier League) para
data/coleta/swz-1/ogol/<id>.json.

As edições vêm do menu da página da edição 2026/27 (ogol.com.br/edicao/premier-league-eswatini-2026-27/224836), guardada
em data/coleta/swz-1/ogol/competicao.html (o canonical dela é a competição, ogol.com.br/competicao/campeonato-de-
essuatini). O menu vai de 1973/74 a 2026/27, sempre em duas metades; até 1996/97 o rótulo está deslocado um ano em
relação ao da RSSSF ("1973/74" é o 1974, "1996/97" o 1997; "1975/76" igual) e de 1998/99 em diante é o mesmo. Só se
baixam as edições de 1998/99 a 2025/26 (as anteriores não têm jogos no ogol; a 2026/27 está em andamento). Visto em
22/12/2026: jogos em 2014/15 e de 2017/18 em diante (2002/03 com um jogo só). As páginas de calendário ficam em
data/cache/ogol-swz-1/calendario_<rótulo>_<id>_p<n>.html (o agente 1 tira os caches do git).

Uso: python coleta/swz-1/baixar_ogol.py [rótulo ...]   (ex.: 2014/15)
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
PASTA = RAIZ / "data" / "coleta" / "swz-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-swz-1"
PRIMEIRO = 1998   # 1998/99
ULTIMO = 2025     # 2025/26, a última temporada terminada


def edicoes() -> list[tuple[int, str, int]]:
    """[(id, rótulo no menu, ano de início)] de 1998/99 até a última temporada terminada."""
    arq = PASTA / "competicao.html"
    if not arq.exists():
        pegar("https://www.ogol.com.br/edicao/premier-league-eswatini-2026-27/224836", arq)
    t = arq.read_text(encoding="utf-8", errors="ignore")
    sel = re.findall(r"<select\b.*?</select>", t, flags=re.S)[0]
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        ano = int(nome[:4])
        if PRIMEIRO <= ano <= ULTIMO:
            saida.append((int(i), nome, ano))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "ano_inicio": a} for i, n, a in lista],
                                                   ensure_ascii=False, indent=0), encoding="utf-8")
    pedidos = set(sys.argv[1:])
    for i, nome, ano in lista:
        if pedidos and nome not in pedidos:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, f"calendario_{nome.replace('/', '-')}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{nome} ({i}): {len(js)} jogos", flush=True)
