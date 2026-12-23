"""Tabelas dos artigos de temporada da Wikipédia em inglês (data/coleta/bru-1/wikipedia/temporadas/): de 2002 a 2011
"AAAA_premier.txt" ou "AAAA-AA_premier.txt" (a "Brunei Premier League", então a 1ª divisão) e, de 2012/13 em diante,
"AAAA.txt" ou "AAAA-AA.txt" (a "Brunei Super League"). Pelo módulo "{{#invoke:sports table" (estilo WDL).

2002 e 2003 têm três tabelas (os dois grupos da 1ª fase e a 2ª fase): todas(tp) devolve todas; tabela(tp, clubes)
devolve a que tem mais clubes em comum com `clubes` (os da tabela da RSSSF), e só se todos os clubes dela são da
liga. Não há artigo de 1984 a 1993.

A matriz de resultados ("{{#invoke:sports results") só existe em 2025/26 (matriz(tp)).

Uso: tabela(tp, clubes) -> [{"pos", "clube", "nome", "jogos", "v", "e", "d", "gp", "gc", "ajuste"}]; todas(tp) -> [tabela,
...]; matriz(tp) -> {(mandante, visitante): (gm, gv)}; python coleta/bru-1/wiki.py <temporada>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_bru import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "bru-1" / "wikipedia" / "temporadas"


def arquivo(tp: str) -> Path:
    nome = tp.replace("/", "-")
    return PASTA / (f"{nome}_premier.txt" if tp < "2012" else f"{nome}.txt")


def _texto(tp: str) -> str:
    arq = arquivo(tp)
    return arq.read_text(encoding="utf-8") if arq.exists() else ""


def _blocos(t: str, modulo: str) -> list[str]:
    saida, inicio = [], 0
    while True:
        i = t.lower().find("{{#invoke:" + modulo, inicio)
        if i < 0:
            return saida
        nivel, j = 0, i
        while j < len(t):
            if t.startswith("{{", j):
                nivel, j = nivel + 1, j + 2
            elif t.startswith("}}", j):
                nivel, j = nivel - 1, j + 2
                if nivel == 0:
                    break
            else:
                j += 1
        saida.append(t[i:j])
        inicio = j


def _nomes(b: str, tp: str) -> dict[str, tuple[str | None, str]]:
    saida = {}
    for cod, v in re.findall(r"\|\s*name_([^\s=|]+)\s*=\s*((?:\[\[[^\]]*\]\]|\{\{[^}]*\}\}|[^|\n])*)", b):
        nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", v)
        nome = re.sub(r"<[^>]*>|\{\{[^}]*\}\}|'''?", "", nome).strip()
        saida[cod] = (clube(nome, tp), nome)
    return saida


def _tabela(b: str, tp: str) -> list[dict]:
    nomes = _nomes(b, tp)
    m = re.search(r"\|\s*team_order\s*=\s*([^\n|]*)", b)
    ordem = [x.strip() for x in m.group(1).split(",")] if m else []
    if not ordem:
        ordem = [c for _, c in sorted((int(n), c) for n, c in re.findall(r"\|\s*team(\d+)\s*=\s*([^\s|<]+)", b))]
    if not ordem or any(cod not in nomes for cod in ordem):
        return []

    def num(campo: str, cod: str) -> int | None:
        x = re.search(rf"\|\s*{campo}_{re.escape(cod)}\s*=\s*([+-]?\d+)", b)
        return int(x.group(1)) if x else None

    saida = []
    for i, cod in enumerate(ordem, 1):
        v, e, d = num("win", cod), num("draw", cod), num("loss", cod)
        if v is not None:   # "loss_PAR=" vazio (2022): zero
            e, d = e or 0, d or 0
        saida.append({"pos": i, "clube": nomes[cod][0], "nome": nomes[cod][1],
                      "jogos": (v or 0) + (e or 0) + (d or 0) if v is not None else None, "v": v, "e": e, "d": d,
                      "gp": num("gf", cod), "gc": num("ga", cod), "ajuste": num("adjust_points", cod) or 0})
    return saida


def matriz(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    """A matriz de resultados ("{{#invoke:sports results", só em 2025/26): {(mandante, visitante): (gm, gv)}."""
    saida = {}
    for b in _blocos(_texto(tp), "sports results"):
        nomes = _nomes(b, tp)
        for m, v, gm, gv in re.findall(r"\|\s*match_([^\s=_|]+)_([^\s=_|]+)\s*=\s*(\d+)\s*[–-]\s*(\d+)", b):
            if m in nomes and v in nomes and nomes[m][0] and nomes[v][0]:
                saida[(nomes[m][0], nomes[v][0])] = (int(gm), int(gv))
    return saida


def todas(tp: str) -> list[list[dict]]:
    return [t for t in (_tabela(b, tp) for b in _blocos(_texto(tp), "sports table")) if t]


def tabela(tp: str, clubes: set[str] | None = None) -> list[dict]:
    melhor, comum = [], -1
    for b in _blocos(_texto(tp), "sports table"):
        t = _tabela(b, tp)
        if not t or any(x["clube"] is None for x in t):
            continue
        n = len({x["clube"] for x in t} & (clubes or set())) if clubes else len(t)
        # a de mais clubes em comum; no empate, a de mais jogos (a final, não a do meio do turno)
        if n > comum or (n == comum and sum(x["jogos"] or 0 for x in t) > sum(x["jogos"] or 0 for x in melhor)):
            melhor, comum = t, n
    if clubes and melhor and {x["clube"] for x in melhor} != set(clubes):
        return []
    return melhor


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in tabela(sys.argv[1]):
        print(x)
