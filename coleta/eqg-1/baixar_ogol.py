"""Baixa o calendário das edições do campeonato da Guiné Equatorial no ogol ("Liga Guiné Equatorial") para
data/coleta/eqg-1/ogol/<id>.json.

As edições vêm dos links da página da competição (ogol.com.br/competicao/liga-guine-equatorial/1577), guardada em
data/coleta/eqg-1/ogol/competicao.html (o canonical é conferido: o ogol às vezes devolve a página de outra competição).
Os links vão de 1979 a 2023, pelo ano civil e as temporadas de duas metades pelo ano do fim ("2016" é a 2015/16, "2019"
a "liguilla-nacional-2019", a 2018/19; "2022" a 2021/22), sem 1993 a 1995, 2020 e 2021 e nada depois de 2023 (visto em
23/12/2026). Só as edições de 2019, 2022 e 2023 têm jogos no calendário (as 15 partidas de cada liguilla nacional); as
outras que a pesquisa testou (1979, 2000, 2007 a 2018) têm 0 jogos, e por isso só se baixam as de BAIXAR. As páginas de
calendário ficam em data/cache/ogol-eqg-1/calendario_<ano>_<id>_p<n>.html (o agente 1 tira os caches do git).

Uso: python coleta/eqg-1/baixar_ogol.py [ano ...]
"""
from __future__ import annotations

import json
import re
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent / "comum-africa"))
from baixar import pegar  # noqa: E402
from ogol import calendario  # noqa: E402

RAIZ = AQUI.parent.parent
PASTA = RAIZ / "data" / "coleta" / "eqg-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-eqg-1"
URL = "https://www.ogol.com.br/competicao/liga-guine-equatorial/1577"
CANONICAL = 'href="https://www.ogol.com.br/competicao/liga-guine-equatorial/1577"'
BAIXAR = {2019, 2022, 2023}   # as edições com jogos no calendário (as liguillas)


def competicao() -> str:
    """Página da competição, conferida pelo canonical (com até 4 tentativas e pausa)."""
    arq = PASTA / "competicao.html"
    for tentativa in range(4):
        t = (pegar(URL, arq) or b"").decode("utf-8", "ignore")
        if CANONICAL in t:
            return t
        arq.unlink(missing_ok=True)
        time.sleep(15 * (tentativa + 1))
    raise SystemExit("o ogol não devolveu a página da competição (canonical diferente)")


def edicoes() -> list[tuple[int, str, int]]:
    """[(id, ano no rótulo, ano)] dos links de edição da página da competição."""
    t = competicao()
    saida = {}
    for slug, i in re.findall(r'href="/edicao/([a-z0-9-]+)/(\d+)"', t):
        m = re.search(r"-(\d{4})$", slug)
        if m and ("guine-equatorial" in slug or "segesa" in slug or "liguilla-nacional" in slug):
            saida[int(i)] = (int(i), m.group(1), int(m.group(1)))
    return sorted(saida.values(), key=lambda x: x[2])


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    lista = edicoes()
    PASTA.mkdir(parents=True, exist_ok=True)
    (PASTA / "edicoes.json").write_text(json.dumps([{"id": i, "nome": n, "ano_inicio": a} for i, n, a in lista],
                                                   ensure_ascii=False, indent=0), encoding="utf-8")
    anos = {int(a) for a in sys.argv[1:]} or BAIXAR
    for i, nome, ano in lista:
        if ano not in anos or (PASTA / f"{i}.json").exists():
            continue
        js = calendario(i, CACHE, f"calendario_{ano}")
        (PASTA / f"{i}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{ano} {nome} ({i}): {len(js)} jogos", flush=True)
