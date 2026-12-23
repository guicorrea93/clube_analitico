"""Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês
(data/coleta/lao-1/wikipedia/temporadas/<artigo>.txt), pelos módulos "{{#invoke:sports table" e "{{#invoke:sports
results" (com "S" maiúsculo em alguns artigos).

O nome do arquivo é o do rótulo da Wikipédia: "2006.txt" é a 2005/06, "2007.txt" a 2006/07 (ARTIGO), "2024-25.txt" a
2024/25. De 1990 a 2003 e de 2006 a 2011 os artigos são esboços, sem tabela (2010 e 2011 só com a lista dos clubes).
Há tabela em 2004, 2005, de 2012 a 2020 e de 2022 a 2025/26; matriz em 2004, 2019, 2020 e 2025/26 (a de 2019 é por
turno: são três).

- tabela(tp, clubes): a tabela com mais clubes em comum com `clubes` (os da tabela da RSSSF), e só se todos os clubes
  dela são da liga: [{"pos", "clube", "nome", "jogos", "v", "e", "d", "gp", "gc", "ajuste"}];
- resultados(tp): [(mandante, visitante, gm, gv)] de todas as matrizes "sports results" do artigo (as casas sem
  placar ficam de fora).

Uso: python coleta/lao-1/wiki.py <temporada>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_lao import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "lao-1" / "wikipedia" / "temporadas"
ARTIGO = {"2005/06": "2006", "2006/07": "2007"}


def arquivo(tp: str) -> Path:
    return PASTA / f"{ARTIGO.get(tp, tp.replace('/', '-'))}.txt"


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
        if v is not None:
            e, d = e or 0, d or 0
        saida.append({"pos": i, "clube": nomes[cod][0], "nome": nomes[cod][1],
                      "jogos": (v or 0) + (e or 0) + (d or 0) if v is not None else None, "v": v, "e": e, "d": d,
                      "gp": num("gf", cod), "gc": num("ga", cod), "ajuste": num("adjust_points", cod) or 0})
    return saida


def tabela(tp: str, clubes: set[str] | None = None) -> list[dict]:
    melhor, comum = [], -1
    for b in _blocos(_texto(tp), "sports table"):
        t = _tabela(b, tp)
        if not t or any(x["clube"] is None for x in t):
            continue
        n = len({x["clube"] for x in t} & (clubes or set())) if clubes else len(t)
        if n > comum or (n == comum and sum(x["jogos"] or 0 for x in t) > sum(x["jogos"] or 0 for x in melhor)):
            melhor, comum = t, n
    if clubes and melhor and {x["clube"] for x in melhor} != set(clubes):
        return []
    return melhor


def resultados(tp: str) -> list[tuple[str, str, int, int]]:
    saida = []
    for b in _blocos(_texto(tp), "sports results"):
        nomes = _nomes(b, tp)
        for a, c, gm, gv in re.findall(r"\|\s*match_([^\s_=|]+)_([^\s_=|]+)\s*=\s*\[?\[?(?:[^|\]\n]*\|)?(\d+)\s*[–-]\s*(\d+)", b):
            if a in nomes and c in nomes and nomes[a][0] and nomes[c][0]:
                saida.append((nomes[a][0], nomes[c][0], int(gm), int(gv)))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in tabela(sys.argv[1]):
        print(x)
    r = resultados(sys.argv[1])
    print(len(r), "resultados", r[:5])
