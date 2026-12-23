"""Baixa do ogol a liga de Laos para data/coleta/lao-1/ogol/:
- a página do país (pais_laos.html), de onde saem o link da edição atual ("/edicao/liga-do-laos-2025-2026/203370") e o
  da competição;
- a página da competição (competicao_<nome>.html) e a da edição atual, que tem o seletor de edições
  (temporadas_liga-do-laos.html: "<option value="id">2025/26</option>");
- o índice das edições (edicoes.json: [{id, rotulo}]);
- o calendário das edições pedidas na linha de comando (<id>.json). As páginas ficam em
  data/cache/ogol-lao-1/calendario_<id>_p<n>.html. Foram baixadas as 29 edições do seletor até 2025/26: só têm jogos
  2013, 2014, 2015, 2017 a 2020, 2023, 2024/25 e 2025/26 (fontes.OGOL_EDICAO); as de 1990 a 2012, 2016 e 2022 vêm
  vazias.
O ogol corta pedidos rápidos e às vezes devolve outra página: o comum (ogol.calendario) confere e tenta de novo.

Uso: python coleta/lao-1/baixar_ogol.py [id ...]
"""
from __future__ import annotations

import html
import json
import re
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from baixar import pegar  # noqa: E402
from ogol import calendario  # noqa: E402

BASE = "https://www.ogol.com.br"
RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "lao-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-lao-1"
SELETOR = PASTA / "temporadas_liga-do-laos.html"


def pagina_certa(url: str, destino: Path, marca: str) -> str:
    """Baixa a página e confere o título (o ogol às vezes devolve outra página); tenta de novo, com espera."""
    for tentativa in range(5):
        t = pegar(url, destino, espera=2.5).decode("utf-8", "ignore")
        tit = re.search(r"<title>([^<]*)", t)
        if tit and marca.lower() in tit.group(1).lower():
            return t
        print("página errada:", tit.group(1) if tit else "?", "; de novo", flush=True)
        destino.unlink(missing_ok=True)
        time.sleep(20 * (tentativa + 1))
    sys.exit(f"o ogol não devolveu {url}")


def edicoes() -> list[tuple[int, str]]:
    """[(id, rótulo do seletor)], em ordem de id."""
    pais = pagina_certa(BASE + "/pais/laos/0/1", PASTA / "pais_laos.html", "Laos")
    ed = re.search(r'href="(/edicao/liga-do-laos[^"]*/\d+)"', pais)
    if not ed:
        sys.exit("não achei a edição da liga na página do país")
    t = pagina_certa(BASE + ed.group(1), SELETOR, "Laos")
    comp = re.search(r'href="(/competicao/([^"/]*lao[^"/]*)/(\d+))"', t)
    if comp:
        pegar(BASE + comp.group(1), PASTA / f"competicao_{comp.group(2)}.html", espera=2.5)
        print("competição:", comp.group(1), flush=True)
    rot = {int(i): html.unescape(r).strip() for i, r in re.findall(r'<option value="(\d+)"[^>]*>([^<]+)<', t)}
    # o seletor também tem as rodadas ("Rodada 1"): ficam só as edições (rótulo com o ano)
    return [(i, r) for i, r in sorted(rot.items()) if i and not r.startswith("Rodada") and re.search(r"\d\d$", r)]


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    CACHE.mkdir(parents=True, exist_ok=True)
    eds = edicoes()
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "rotulo": r} for i, r in eds], ensure_ascii=False, indent=0),
                                        encoding="utf-8")
    for ed, rot in eds:
        print(ed, rot, flush=True)
    for ed in [int(a) for a in sys.argv[1:]]:
        jogos = calendario(ed, CACHE, "calendario")
        (PASTA / f"{ed}.json").write_text(json.dumps(jogos, ensure_ascii=False, indent=0), encoding="utf-8")
        datas = sorted(j["data"] for j in jogos if j.get("data"))
        print(ed, len(jogos), "jogos", datas[:1], datas[-1:], flush=True)
