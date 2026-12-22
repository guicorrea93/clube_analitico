"""Baixa o calendário de cada edição do campeonato de Moçambique no ogol ("Liga Moçambicana") para
data/coleta/moz-1/ogol/<id>.json.

As edições vêm do menu da página da edição 2026 (ogol.com.br/edicao/mocambola-2026/217690), guardada em
data/coleta/moz-1/ogol/competicao_lm.html (o ogol responde pela página da competição, ogol.com.br/competicao/liga-
mocambicana). O menu vai de 1976 a 2026, pelo ano civil (as três temporadas de duas metades pelo ano do fim: "1999" é a
1998/99, "2000" a 1999/00, "2001" a 2000/01); o ogol só tem os jogos de 2000 (a 1999/00) em diante (visto em
22/12/2026). As páginas de calendário ficam em data/cache/ogol-moz-1/calendario_<ano>_<id>_p<n>.html (o agente 1 tira
os caches do git).

Uso: python coleta/moz-1/baixar_ogol.py [ano ...]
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
PASTA = RAIZ / "data" / "coleta" / "moz-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-moz-1"
ULTIMO = 2026   # a última temporada terminada (2026)
PRIMEIRO = 2000   # 1999/00, a primeira com os jogos
FORA = {2020}   # cancelada antes da 1ª rodada (decisão do Guilherme, 22/12/2026)


def edicoes() -> list[tuple[int, str, int]]:
    """[(id, nome no menu, ano)] até a última temporada terminada."""
    arq = PASTA / "competicao_lm.html"
    if not arq.exists():
        pegar("https://www.ogol.com.br/edicao/mocambola-2026/217690", arq)
    t = arq.read_text(encoding="utf-8", errors="ignore")
    sel = re.findall(r"<select\b.*?</select>", t, flags=re.S)[0]
    saida = []
    for i, nome in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel):
        ano = int(nome)
        if PRIMEIRO <= ano <= ULTIMO and ano not in FORA:
            saida.append((int(i), nome, ano))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "ano_inicio": a} for i, n, a in lista],
                                                   ensure_ascii=False, indent=0), encoding="utf-8")
    anos = {int(a) for a in sys.argv[1:]}
    for i, nome, ano in lista:
        if anos and ano not in anos:
            continue
        if (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, f"calendario_{ano}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{ano} {nome} ({i}): {len(js)} jogos", flush=True)
