"""Baixa o calendário das edições do campeonato da Somália no ogol ("Liga Somália", ogol.com.br/competicao/liga-somalia/
2871) para data/coleta/som-1/ogol/<id>.json.

As edições vêm do menu da página da edição 2023/24 (ogol.com.br/edicao/-/187295), guardada em
data/coleta/som-1/ogol/competicao_som.html (o link canonical tem de ser o da 187295: o ogol às vezes devolve a página de
outra competição). O menu tem 51 entradas, de "Heerka Koowaad 1967/68" a "Somali Premier League 25/26", com os rótulos
deslocados em relação aos da RSSSF nos anos antigos (o "1967/68" é a 1968 da RSSSF; o "2010/11" a 2011; o "2011/12" a
2012). Só as edições de 2013/14, 2018, 2019, 2019/20, 2021, 2022, 2023/24, 2024/25 e 2025/26 têm jogos (visto em
24/12/2026); as de 2011, 2012, 2014/15, 2015/16 e 2016/17 são baixadas para registro (0 jogos). A "Somalia Premier League
2020" (154181), pendurada na competição de Comores, é uma cópia da 2019/20 com outros ids de jogo e fica de fora. A
ligação edição do pacote -> id do ogol está em edicoes.OGOL_ID. As páginas de calendário ficam em
data/cache/ogol-som-1/calendario_<temporada>_<id>_p<n>.html (o agente 1 tira os caches do git).

Uso: python coleta/som-1/baixar_ogol.py [temporada ...]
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
PASTA = RAIZ / "data" / "coleta" / "som-1" / "ogol"
CACHE = RAIZ / "data" / "cache" / "ogol-som-1"


def menu() -> dict[int, str]:
    """{id: nome no menu} da página da edição 2023/24 (conferido o canonical)."""
    arq = PASTA / "competicao_som.html"
    for _ in range(4):
        t = (pegar("https://www.ogol.com.br/edicao/-/187295", arq, espera=2.5) or b"").decode("utf-8", "ignore")
        if re.search(r'rel="canonical" href="[^"]*/187295"', t):
            break
        arq.unlink(missing_ok=True)
    else:
        raise SystemExit("o ogol não devolveu a página da edição 187295")
    sel = next(s for s in re.findall(r"<select\b.*?</select>", t, flags=re.S) if "Heerka" in s)
    return {int(i): n for i, n in re.findall(r'<option value="(\d+)"[^>]*>\s*([^<]+?)\s*</option>', sel)}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    PASTA.mkdir(parents=True, exist_ok=True)
    nomes = menu()
    lista = [{"id": i, "nome": nomes.get(i, ""), "temporada": t} for t, i in OGOL_ID.items()]
    faltam = [x for x in lista if not x["nome"]]
    assert not faltam, f"edições fora do menu do ogol: {faltam}"
    (PASTA / "edicoes.json").write_text(json.dumps(lista, ensure_ascii=False, indent=0), encoding="utf-8")
    alvo = set(sys.argv[1:])
    for x in lista:
        if alvo and x["temporada"] not in alvo:
            continue
        if (PASTA / f"{x['id']}.json").exists():
            continue
        js = calendario(x["id"], CACHE, f"calendario_{x['temporada'].replace('/', '-')}")
        (PASTA / f"{x['id']}.json").write_text(json.dumps(js, ensure_ascii=False, indent=0), encoding="utf-8")
        print(f"{x['temporada']} {x['nome']} ({x['id']}): {len(js)} jogos", flush=True)
