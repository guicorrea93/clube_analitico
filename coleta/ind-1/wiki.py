"""Tabelas e matriz de resultados dos artigos de temporada da Wikipédia em inglês
(data/coleta/ind-1/wikipedia/temporadas/<artigo>.txt: "nfl_1996-97.txt", "ileague_2010-11.txt", "isl_2014.txt",
"isl_2017-18.txt"; o arquivo de cada edição em edicoes.EDICOES, "wiki"), pelos módulos "{{#invoke:sports table" e
"{{#invoke:sports results". Cópia adaptada do coleta/idn-1/wiki.py.

- tabelas(tp): todas as tabelas do artigo com os nomes dos clubes conhecidos ([{"pos", "clube", "nome", "jogos", "v",
  "e", "d", "gp", "gc", "ajuste"}], na ordem do "team_order" ou dos "team1=", "team2="...): as dos grupos da NFL de
  1996/97 e 1998/99 e as das fases de 2020/21 e 2021/22 da I-League; na ISL, a da fase de liga;
- tabela(tp): a primeira delas (a da liga; a ISL de 2024/25 e de 2025/26 não tem a tabela no artigo);
- resultados(tp): {(mandante, visitante): (gm, gv)} da primeira matriz "sports results" (I-League de 2007/08 a
  2021/22, menos 2008/09 e 2011/12; ISL de 2014 a 2025/26, menos 2015).

Uso: python coleta/ind-1/wiki.py <temporada>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_ind import clube  # noqa: E402
from edicoes import POR_TP  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "ind-1" / "wikipedia" / "temporadas"
VARIAS: set = set()


def _texto(tp: str) -> str:
    arq = PASTA / f"{POR_TP[tp]['wiki']}.txt"
    return arq.read_text(encoding="utf-8") if arq.exists() else ""


def _bloco(t: str, modulo: str, inicio: int = 0) -> str:
    i = t.lower().find("{{#invoke:" + modulo, inicio)   # "Sports table" ou "sports table"
    if i < 0:
        return ""
    nivel, j = 0, i
    while j < len(t):
        if t.startswith("{{", j):
            nivel, j = nivel + 1, j + 2
        elif t.startswith("}}", j):
            nivel, j = nivel - 1, j + 2
            if nivel == 0:
                return t[i:j]
        else:
            j += 1
    return t[i:]


def _nomes(b: str, tp: str) -> dict[str, tuple[str, str, str]] | None:
    saida = {}
    for cod, v in re.findall(r"\|\s*name_([^\s=|]+)\s*=\s*((?:\[\[[^\]]*\]\]|\{\{[^}]*\}\}|[^|\n])*)", b):
        nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", v)
        nome = re.sub(r"\{\{(?:nowrap|nobr)\|([^}]*)\}\}", r"\1", nome, flags=re.I)
        nome = re.sub(r"<[^>]*>|\{\{[^}]*\}\}|'''?", "", nome).strip()
        art = re.search(r"\[\[([^|\]]*)", v)
        c = clube(nome, tp) or (clube(art.group(1), tp) if art else None)
        if c is None and tp in VARIAS:
            return None
        if c is None:
            raise SystemExit(f"clube sem regra na Wikipédia: {nome!r} ({tp}; acrescente em clubes_ind.REGRAS)")
        saida[cod] = (c, nome, art.group(1).strip() if art else "")
    return saida


def tabelas(tp: str) -> list[list[dict]]:
    """Todas as tabelas do artigo (as com clubes de fora, da 2ª divisão, ficam de fora, sem erro)."""
    t, inicio, saida = _texto(tp), 0, []
    VARIAS.add(tp)
    try:
        while True:
            b = _bloco(t, "sports table", inicio)
            if not b:
                return saida
            inicio = t.find(b, inicio) + len(b)
            x = _tabela(b, tp)
            if x:
                saida.append(x)
    finally:
        VARIAS.discard(tp)


def tabela(tp: str) -> list[dict]:
    ts = tabelas(tp)
    return ts[0] if ts else []


def _tabela(b: str, tp: str) -> list[dict]:
    nomes = _nomes(b, tp)
    if nomes is None:
        return []
    m = re.search(r"\|\s*team_order\s*=\s*([^\n|]*)", b)
    ordem = [x.strip() for x in m.group(1).split(",")] if m else \
        [c for _, c in sorted((int(n), c) for n, c in re.findall(r"\|\s*team(\d+)\s*=\s*([^\s|]+)", b))]

    def num(campo: str, cod: str) -> int:
        x = re.search(rf"\|\s*{campo}_{re.escape(cod)}\s*=\s*([+-]?\d+)", b)
        return int(x.group(1)) if x else 0

    if not ordem or any(cod not in nomes for cod in ordem):
        return []
    saida = []
    for i, cod in enumerate(ordem, 1):
        v, e, d = num("win", cod), num("draw", cod), num("loss", cod)
        saida.append({"pos": i, "clube": nomes[cod][0], "nome": nomes[cod][1], "artigo": nomes[cod][2],
                      "jogos": v + e + d, "v": v, "e": e, "d": d,
                      "gp": num("gf", cod), "gc": num("ga", cod), "ajuste": num("adjust_points", cod)})
    return saida


def resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    t, inicio = _texto(tp), 0
    VARIAS.add(tp)
    try:
        while True:
            b = _bloco(t, "sports results", inicio)
            if not b:
                return {}
            inicio = t.find(b, inicio) + len(b)
            nomes = _nomes(b, tp)
            if nomes is not None:
                break
    finally:
        VARIAS.discard(tp)
    saida = {}
    for a, c, gm, gv in re.findall(r"\|\s*match_([^\s_=|]+)_([^\s_=|]+)\s*=\s*(?:\[\[[^|\]]*\|)?(\d+)\s*[–—-]\s*(\d+)", b):
        if a in nomes and c in nomes:
            saida[(nomes[a][0], nomes[c][0])] = (int(gm), int(gv))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for ts in tabelas(sys.argv[1]):
        print("---")
        for x in ts:
            print(x["pos"], x["clube"], x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"], x["ajuste"])
    print(len(resultados(sys.argv[1])), "resultados")
