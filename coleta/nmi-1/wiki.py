"""Tabelas e matrizes de resultados dos artigos de temporada da Wikipédia em inglês (data/coleta/nmi-1/wikipedia/
temporadas/), quase tudo copiado da RSSSF. Pelo módulo "{{#invoke:sports table" (estilo WDL) e pelos "match_A_B" de
"{{#invoke:sports results" ou do "show_matches" da tabela.

Os artigos e o bloco de cada edição estão em WIKI: (arquivo, nº da tabela, nº do bloco com a matriz). Há artigo de
2006/07 a 2010, 2012 (só o Spring vale: a seção "Fall League" é cópia da de 2008), 2013 e 2013/14 (vazios), 2019, 2024 e
2025 (só o Spring). De 2021 em diante a Wikipédia dá o placar de campo, sem a "skunk rule" da RSSSF (2024 e 2025: os
gols da tabela são maiores).

Uso: tabela(tp) -> [{"pos", "clube", "nome", "jogos", "v", "e", "d", "gp", "gc"}]; matriz(tp) -> {(mandante,
visitante): (gm, gv)}; python coleta/nmi-1/wiki.py <temporada>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_nmi import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "nmi-1" / "wikipedia" / "temporadas"
# temporada -> (arquivo, nº da tabela, nº do bloco com a matriz ou None)
WIKI = {
    "2006/07": ("2006_07_Northern_Mariana_Championship.txt", 0, 0),
    "2007": ("2007_Northern_Mariana_Championship.txt", 0, 0),
    "2008 Spring": ("2008_Northern_Mariana_Championship.txt", 0, 0),   # a final (top 3); a matriz: a tabela da 8ª rodada
    "2008 Fall": ("2008_Northern_Mariana_Championship.txt", 2, None),
    "2009": ("2009_Northern_Mariana_Championship.txt", 0, 0),
    "2010": ("2010_Northern_Mariana_Championship.txt", 0, 0),
    "2012 Spring": ("2012_M-League_Division_1.txt", 0, 0),
    "2019 Spring": ("2019_M-League_Division_1.txt", 0, None),
    "2019 Fall": ("2019_M-League_Division_1.txt", 1, None),
    "2024 Spring": ("2024_Marianas_Soccer_League_1.txt", 0, None),
    "2024 Fall": ("2024_Marianas_Soccer_League_1.txt", 1, None),
    "2025 Spring": ("2025_Marianas_Soccer_League_1.txt", 0, 0),
}
# a tabela de 2008 Spring da 8ª rodada (a última completa), para conferir a tabela da RSSSF de mesmo título
TABELA_EXTRA = {"2008 Spring": 1}


def _texto(tp: str) -> str:
    if tp not in WIKI:
        return ""
    arq = PASTA / WIKI[tp][0]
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


def _nomes(b: str) -> dict[str, tuple[str | None, str]]:
    saida = {}
    for cod, v in re.findall(r"\|\s*name_([^\s=|]+)\s*=\s*((?:\[\[[^\]]*\]\]|\{\{[^}]*\}\}|[^|\n])*)", b):
        nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", v)
        nome = re.sub(r"\{\{(?:nobr|nowrap)\|([^}]*)\}\}", r"\1", nome)
        nome = re.sub(r"<[^>]*>|\{\{[^}]*\}\}|'''?", "", nome).strip()
        saida[cod] = (clube(nome), nome)
    return saida


def _num(b: str, campo: str, cod: str) -> int | None:
    x = re.search(rf"\|\s*{campo}_{re.escape(cod)}\s*=\s*(\d+)", b)
    return int(x.group(1)) if x else None


def _tabela(b: str, nomes: dict) -> list[dict]:
    m = re.search(r"\|\s*team_order\s*=\s*([^\n|]*)", b)   # "|team_order = KAN, MAT, MPU" (2024, 2025)
    if m:
        ordem = [x.strip() for x in m.group(1).split(",")]
    else:
        ordem = [c for _, c in sorted((int(n), c) for n, c in re.findall(r"\|\s*team(\d+)\s*=\s*([^\s|<]+)", b))]
    saida = []
    for i, cod in enumerate(ordem, 1):
        if cod not in nomes:
            continue
        v, e, d = _num(b, "win", cod), _num(b, "draw", cod), _num(b, "loss", cod)
        saida.append({"pos": i, "clube": nomes[cod][0], "nome": nomes[cod][1],
                      "jogos": v + e + d if None not in (v, e, d) else None, "v": v, "e": e, "d": d,
                      "gp": _num(b, "gf", cod), "gc": _num(b, "ga", cod)})
    return saida


def tabela(tp: str, n: int | None = None) -> list[dict]:
    t = _texto(tp)
    if not t:
        return []
    blocos = _blocos(t, "sports table")
    k = WIKI[tp][1] if n is None else n
    if k >= len(blocos):
        return []
    nomes = {}
    for b in blocos:   # os nomes podem estar num bloco e os números noutro (2008)
        nomes.update({c: v for c, v in _nomes(b).items() if c not in nomes})
    nomes.update(_nomes(blocos[k]))
    return _tabela(blocos[k], nomes)


def matriz(tp: str) -> dict[tuple[str, str], list[tuple[int, int]]]:
    """{(mandante, visitante): [placares]}: "match_A_B" ou, com "legs=2" (2012), "match1_A_B" e "match2_A_B"."""
    t = _texto(tp)
    if not t or WIKI[tp][2] is None:
        return {}
    blocos = [b for b in _blocos(t, "sports table") + _blocos(t, "sports results")
              if re.search(r"match\d*_\S+_\S+\s*=\s*\d", b)]
    if WIKI[tp][2] >= len(blocos):
        return {}
    b = blocos[WIKI[tp][2]]
    nomes = {}
    for x in _blocos(t, "sports table") + _blocos(t, "sports results"):
        nomes.update({c: v for c, v in _nomes(x).items() if c not in nomes})
    saida = {}   # os nomes da tabela valem sobre os da matriz (2025: a matriz chama os dois times de "Development Team 1")
    for m, v, gm, gv in re.findall(r"\|\s*match\d*_([^\s=_|]+)_([^\s=_|]+)\s*=\s*(\d+)\s*[–-]\s*(\d+)", b):
        if m in nomes and v in nomes and nomes[m][0] and nomes[v][0]:
            saida.setdefault((nomes[m][0], nomes[v][0]), []).append((int(gm), int(gv)))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in tabela(sys.argv[1]):
        print(x)
    for k, v in matriz(sys.argv[1]).items():
        print(k, v)
