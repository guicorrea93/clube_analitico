"""Tabela final dos artigos de temporada da Wikipédia em inglês (data/coleta/gum-1/wikipedia/temporadas/), pelo módulo
"{{#invoke:sports table" (estilo WDL; "Sports table" com maiúscula também). Os arquivos têm o nome da temporada com
hífen ("2007-08.txt", "2006.txt"); o artigo "2011" é a temporada 2010/11 ("2011.txt"). Há artigo com tabela de 2006 (a
Spring e a Fall), 2007 e de 2007/08 a 2019/20; o de 1994 só dá o campeão; de 1990 a 2005 redirecionam para o da liga.
As tabelas são quase todas copiadas da RSSSF (a fonte citada); a de 2016/17 vem do Soccerway.

Um artigo pode ter várias tabelas (a Spring e a Fall em 2006): tabela(tp, clubes) devolve a que tem mais clubes em comum
com `clubes` (os da tabela da RSSSF), e só se todos os clubes dela são da liga.

Uso: tabela(tp, clubes) -> [{"pos", "clube", "nome", "jogos", "v", "e", "d", "gp", "gc", "ajuste"}];
tabelas(tp) -> todas as tabelas do artigo; python coleta/gum-1/wiki.py <temporada>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_gum import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "gum-1" / "wikipedia" / "temporadas"


ARQUIVO = {"2010/11": "2011.txt"}


def arquivo(tp: str) -> Path:
    return PASTA / ARQUIVO.get(tp, f"{tp.replace('/', '-')}.txt")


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
        ordem = [c for _, c in sorted((int(n), c) for n, c in re.findall(r"\|\s*team(\d+)\s*=\s*([^\s|<}]+)", b))]   # 2005/06: "team14=MAH}}"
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


def tabelas(tp: str) -> list[list[dict]]:
    return [t for t in (_tabela(b, tp) for b in _blocos(_texto(tp), "sports table")) if t and all(x["clube"] for x in t)]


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


def resultados(tp: str) -> list[tuple[str, str, int, int]]:
    """Os jogos da matriz de resultados ("{{#invoke:sports results", 2016/17): [(mandante, visitante, gols do mandante,
    gols do visitante)]; a casa match1_A_B (e match2_A_B, o 2º jogo do par no mesmo mando) é o jogo do A em casa contra
    o B."""
    saida = []
    for b in _blocos(_texto(tp), "sports results"):
        nomes = _nomes(b, tp)
        for a, c, x, y in re.findall(r"\|\s*match\d*_([^_\s=]+)_([^_\s=]+)\s*=\s*(\d+)\s*[-–]\s*(\d+)", b):
            if nomes.get(a, (None,))[0] and nomes.get(c, (None,))[0]:
                saida.append((nomes[a][0], nomes[c][0], int(x), int(y)))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in tabela(sys.argv[1]):
        print(x)
