"""Baixa as fontes do campeonato da Alemanha Oriental (gdr-1), 1948 a 1990/91.

Fontes (cada uma numa pasta de data/coleta/gdr-1/):
  rsssf  RSSSF: página de cada temporada (tablesd/ddr50.html ...), com rodada, data e placar de cada jogo; tabelas finais
         (ddrhist.html), lista de campeões (ddrchamp.html) e de artilheiros (ddrtops.html).
  wiki   Wikipédia em inglês: artigo de cada temporada (tabela final e matriz de resultados).
  ogol   ogol: calendário de cada temporada (CL4-036: os nomes do ogol vão para o clubes.csv; o agente 1 tira os escudos
         dos calendários guardados em data/cache/ogol-gdr-1/).

Uso: python coleta/gdr-1/baixar.py rsssf wiki ogol
"""
from __future__ import annotations

import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-europa"))
sys.path.insert(1, str(AQUI))
from baixar import pegar  # noqa: E402

from edicoes import CACHE, DADOS, TEMPORADAS, rsssf_pagina, wiki_titulo  # noqa: E402


def rsssf() -> None:
    for nome in [rsssf_pagina(a) for a in TEMPORADAS] + ["ddrhist.html", "ddrchamp.html", "ddrtops.html"]:
        d = pegar(f"https://www.rsssf.org/tablesd/{nome}", DADOS / "rsssf" / nome, espera=2.0)
        print(f"rsssf {nome}: {len(d or b'')} bytes", flush=True)


def wiki() -> None:
    from wikipedia import wikitexto
    pasta = DADOS / "wikipedia"
    pasta.mkdir(parents=True, exist_ok=True)
    for t in [wiki_titulo(a) for a in TEMPORADAS] + ["List of East German football champions"]:
        arq = pasta / f"{t}.wiki"
        if arq.exists():
            continue
        txt = wikitexto("en", t, espera=1.5)
        if txt:
            arq.write_text(txt, encoding="utf-8")
        print(f"wiki {t}: {len(txt or '')}", flush=True)


# ogol (CL4-036): a liga está como "Liga da Rep. Democrática Alemã" (/competicao/liga-da-rep-democratica-alema/1662,
# achada pelo link da página do Dynamo Dresden), com uma edição por temporada, rotulada pelo ano inicial ("1955-56" é a
# rodada de transição de 1955, "1956-57" o ano civil de 1956...). 1989-90 tem duas edições na lista: fica a que traz os
# 182 jogos da Oberliga (EDICAO_OGOL).
OGOL_COMPETICAO = "liga-da-rep-democratica-alema/1662"
EDICAO_OGOL: dict[int, str] = {1989: "225867"}   # a outra (225865) vem vazia


def ogol_edicoes(cache: Path) -> dict[int, list[str]]:
    """Ano inicial -> ids das edições da página da competição no ogol (links "/edicao/liga-...-1971-72/30114")."""
    import re
    t = (pegar(f"https://www.ogol.com.br/competicao/{OGOL_COMPETICAO}", cache / "competicao_liga-da-rep-democratica-alema.html",
               espera=3.0) or b"").decode("utf-8", "ignore")
    eds: dict[int, list[str]] = {}
    for a, ed in re.findall(r'href="/edicao/liga-da-rep-democratica-alema-(\d{4})-\d{2}/(\d+)"', t):
        if ed not in eds.setdefault(int(a), []):
            eds[int(a)].append(ed)
    return eds


def ogol() -> None:
    """Calendários do ogol de cada temporada (data/cache/ogol-gdr-1/, de onde o baixar_escudos.py do agente 1 tira os
    escudos) e os jogos em data/coleta/gdr-1/ogol/gdr1_<ano>.json, para casar os nomes do ogol com os clubes."""
    import json
    from ogol import calendario
    cache = CACHE / "ogol-gdr-1"
    pasta = DADOS / "ogol"
    pasta.mkdir(parents=True, exist_ok=True)
    eds = ogol_edicoes(cache)
    escolha = {a: EDICAO_OGOL.get(a, ids[0]) for a, ids in eds.items()}
    (pasta / "edicoes.json").write_text(json.dumps({str(a): eds[a] for a in sorted(eds)}, indent=0), encoding="utf-8")
    for a in TEMPORADAS:
        for ed in eds.get(a, []):
            arq = pasta / (f"gdr1_{a}.json" if ed == escolha[a] else f"gdr1_{a}_{ed}.json")
            if arq.exists():
                continue
            js = calendario(ed, a, cache)
            arq.write_text(json.dumps(js, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
            print(f"ogol {a} ({ed}): {len(js)} jogos, {sum(1 for j in js if j['rodada'])} com rodada", flush=True)


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for nome in sys.argv[1:]:
        globals()[nome]()
