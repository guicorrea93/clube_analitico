"""Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês
(data/coleta/irq-1/wikipedia/temporadas/<temporada>.txt), pelos módulos "{{#invoke:sports table" e
"{{#invoke:sports results".

- tabela(tp): [{"pos", "clube", "nome", "jogos", "v", "e", "d", "gp", "gc", "ajuste"}] na ordem do "team_order" ou dos
  "team1=", "team2="... do primeiro "sports table" do artigo (o da liga; os de baixo são de outras fases ou copas);
- resultados(tp): {(mandante, visitante): (gm, gv)} da primeira matriz "sports results" (as temporadas de turno único
  não têm o par invertido; as de três turnos não cabem numa matriz e não a têm).

Uso: python coleta/irq-1/wiki.py <temporada>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_irq import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "irq-1" / "wikipedia" / "temporadas"
# artigos com tabelas de outras fases antes da liga (2000/01: a fase de classificação, com clubes de fora da liga):
# a tabela e a matriz são as primeiras só com clubes conhecidos
VARIAS = {"2000/01"}


def _texto(tp: str) -> str:
    arq = PASTA / f"{tp.replace('/', '-')}.txt"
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


def _nomes(b: str, tp: str) -> dict[str, tuple[str, str]] | None:
    saida = {}
    for cod, v in re.findall(r"\|\s*name_([^\s=|]+)\s*=\s*((?:\[\[[^\]]*\]\]|\{\{[^}]*\}\}|[^|\n])*)", b):
        nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", v)
        nome = re.sub(r"\{\{(?:nowrap|nobr)\|([^}]*)\}\}", r"\1", nome, flags=re.I)
        nome = re.sub(r"<[^>]*>|\{\{[^}]*\}\}|'''?", "", nome).strip()
        nome = re.sub(r"^\d+\.\s*", "", nome)   # "1. Thai Port" (2009)
        c = clube(nome, tp)
        if c is None and tp in VARIAS:
            return None
        if c is None:
            raise SystemExit(f"clube sem regra na Wikipédia: {nome!r} ({tp}; acrescente em clubes_irq.REGRAS)")
        saida[cod] = (c, nome)
    return saida


def tabela(tp: str) -> list[dict]:
    """A primeira tabela do artigo com os nomes de todos os clubes (2010: a primeira "sports table" é outra)."""
    t, inicio = _texto(tp), 0
    while True:
        b = _bloco(t, "sports table", inicio)
        if not b:
            return []
        inicio = t.find(b, inicio) + len(b)
        x = _tabela(b, tp)
        if x:
            return x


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

    def rebaixado(pos: int, cod: str) -> bool:   # "status_QDH=R" ou "result15=REL"
        st = re.search(rf"\|\s*status_{re.escape(cod)}\s*=\s*([A-Z]+)", b)
        rs = re.search(rf"\|\s*result{pos}\s*=\s*([A-Za-z0-9]+)", b)
        return bool(st and "R" in st.group(1)) or bool(rs and rs.group(1).upper().startswith("REL"))

    saida = []
    for i, cod in enumerate(ordem, 1):
        v, e, d = num("win", cod), num("draw", cod), num("loss", cod)
        saida.append({"pos": i, "clube": nomes[cod][0], "nome": nomes[cod][1], "jogos": v + e + d, "v": v, "e": e, "d": d,
                      "gp": num("gf", cod), "gc": num("ga", cod), "ajuste": num("adjust_points", cod),
                      "rebaixado": rebaixado(i, cod)})
    return saida


def resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    t, inicio = _texto(tp), 0
    while True:
        b = _bloco(t, "sports results", inicio)
        if not b:
            return {}
        inicio = t.find(b, inicio) + len(b)
        nomes = _nomes(b, tp)
        if nomes is not None:
            break
    saida = {}
    for a, c, gm, gv in re.findall(r"\|\s*match_([^\s_=|]+)_([^\s_=|]+)\s*=\s*(\d+)\s*[–-]\s*(\d+)", b):
        if a in nomes and c in nomes:
            saida[(nomes[a][0], nomes[c][0])] = (int(gm), int(gv))
    return saida


def todas(tp: str) -> list[dict[tuple[str, str], tuple[int, int]]]:
    """Todas as matrizes do artigo, uma por bloco ("sports results" e as "sports table" com "match_"): na parte 2, uma
    por grupo. O placar pode vir num link ("[[Baghdad derbies|3–2]]"); clube sem regra fica de fora."""
    t, saida = _texto(tp), []
    for modulo in ("sports results", "sports table"):
        inicio = 0
        while True:
            b = _bloco(t, modulo, inicio)
            if not b:
                break
            inicio = t.find(b, inicio) + len(b)
            nomes = {}
            for cod, v in re.findall(r"\|\s*name_([^\s=|]+)\s*=\s*((?:\[\[[^\]]*\]\]|\{\{[^}]*\}\}|[^|\n])*)", b):
                nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", v)
                nome = re.sub(r"<[^>]*>|\{\{[^}]*\}\}|'''?", "", nome).strip()
                if clube(nome, tp):
                    nomes[cod] = clube(nome, tp)
            m = {}
            for a, c, val in re.findall(r"\|\s*match_([^\s_=|]+)_([^\s_=|]+)\s*=\s*([^\n]*)", b):
                val = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", val)
                x = re.match(r"\s*(\d+)\s*[–-]\s*(\d+)", val)
                if x and a in nomes and c in nomes:
                    m[(nomes[a], nomes[c])] = (int(x.group(1)), int(x.group(2)))
            if m:
                saida.append(m)
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in tabela(sys.argv[1]):
        print(x)
    print(len(resultados(sys.argv[1])), "resultados")
