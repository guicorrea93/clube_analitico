"""Baixa o calendário de cada edição do campeonato de Burkina Faso no ogol ("Liga da Burkina Faso") para
data/coleta/bfa-1/ogol/<id>.json.

As edições vêm do menu da página da edição 2026/27 (ogol.com.br/edicao/championnat-national-division-2026-27/225249),
guardada em data/coleta/bfa-1/ogol/competicao_lbf.html (a página do país não liga a competição; o canonical da edição é
ogol.com.br/competicao/liga-da-burkina-faso). O menu vai de 1960/61 a 2026/27, tudo em duas metades (o "1999/00" é o
2000 da RSSSF, o "2000/01" o 2001, o "2001/02" o 2002, o "2006/07" o 2007 e o "2012/13" o 2013), com a 2014/15 duas
vezes (ids 183738, sem jogos, e 93155, com os jogos); o ogol só tem os jogos de 2014/15 em diante, menos a 2019/20 (visto
em 22/12/2026). As páginas de calendário ficam em data/cache/ogol-bfa-1/calendario_<temporada>_<id>_p<n>.html (o agente 1
tira os caches do git). O ogol às vezes devolve o calendário de outra competição: o comum (ogol.calendario) confere o id
da edição no link da página e repete com pausa.

Uso: python coleta/bfa-1/baixar_ogol.py [temporada ...]   (temporada como no menu: "2014/15")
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
PASTA = RAIZ / "data" / "coleta" / "bfa-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-bfa-1"
PRIMEIRO, ULTIMO = 2014, 2025   # do "2014/15" (a primeira com os jogos) ao "2025/26" (a última terminada)
FORA = {183738}   # a 2014/15 repetida, sem jogos (a com jogos é a 93155)


def edicoes() -> list[tuple[int, str, int]]:
    """[(id, nome no menu, ano de início)] de PRIMEIRO a ULTIMO."""
    arq = PASTA / "competicao_lbf.html"
    if not arq.exists():
        pegar("https://www.ogol.com.br/edicao/championnat-national-division-2026-27/225249", arq)
    t = arq.read_text(encoding="utf-8", errors="ignore")
    sel = re.findall(r"<select\b.*?</select>", t, flags=re.S)[0]
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        ano = int(nome[:4])
        if PRIMEIRO <= ano <= ULTIMO and int(i) not in FORA:
            saida.append((int(i), nome, ano))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "ano_inicio": a} for i, n, a in lista],
                                                   ensure_ascii=False, indent=0), encoding="utf-8")
    pedidas = set(sys.argv[1:])
    for i, nome, ano in lista:
        if pedidas and nome not in pedidas:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, f"calendario_{nome.replace('/', '-')}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{nome} ({i}): {len(js)} jogos", flush=True)
