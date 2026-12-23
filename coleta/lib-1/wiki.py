"""Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês
(data/coleta/lib-1/wikipedia/temporadas/<artigo>.txt: "1974-75.txt", "1999-2000.txt", "2023-24.txt"), pelos módulos
"{{#invoke:sports table" e "{{#invoke:sports results". Há artigo de 1974/75 e de 1987/88 em diante; os de 1933/34 a
1972/73 redirecionam para o artigo da liga (não guardados).

- tabela(tp): [{"pos", "clube", "nome", "artigo", "jogos", "v", "e", "d", "gp", "gc", "ajuste"}] na ordem do "team_order"
  ou dos "team1=", "team2="... do primeiro "sports table" do artigo com os nomes de todos os clubes (nas temporadas em
  fases, a primeira é a da fase regular);
- resultados(tp): {(mandante, visitante): (gm, gv)} da primeira matriz "sports results" (2009/10, 2010/11, 2011/12 e
  2020/21).

Uso: python coleta/lib-1/wiki.py <temporada>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_lib import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "lib-1" / "wikipedia" / "temporadas"
VARIAS: set = set()
# a temporada -> o nome do arquivo do artigo (o padrão é "AAAA-AA")
ARTIGO = {"1999/00": "1999-2000"}


def _texto(tp: str) -> str:
    arq = PASTA / f"{ARTIGO.get(tp, tp.replace('/', '-'))}.txt"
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
        art = re.search(r"\[\[([^|\]]*)", v)
        c = clube(nome, tp) or (clube(art.group(1).strip(), tp) if art else None)   # "[[Tadamon Sour|Tyre]]" (2006/07)
        if c is None and tp in VARIAS:
            return None
        if c is None:
            raise SystemExit(f"clube sem regra na Wikipédia: {nome!r} ({tp}; acrescente em clubes_lib.REGRAS)")
        saida[cod] = (c, nome, art.group(1).strip() if art else "")
    return saida


def tabela(tp: str) -> list[dict]:
    """A primeira tabela do artigo com os nomes de todos os clubes."""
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
        saida.append({"pos": i, "clube": nomes[cod][0], "nome": nomes[cod][1], "artigo": nomes[cod][2],
                      "jogos": v + e + d, "v": v, "e": e, "d": d,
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


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in tabela(sys.argv[1]):
        print(x)
    print(len(resultados(sys.argv[1])), "resultados")
