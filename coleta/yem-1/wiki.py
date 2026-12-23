"""Tabela final dos artigos de temporada da Wikipédia em inglês (data/coleta/yem-1/wikipedia/temporadas/<artigo>.txt:
"1990-91.txt" a "2025-26.txt"), pelo módulo "{{#invoke:sports table". O Iêmen não tem matriz de resultados nem caixas
de jogo nos artigos (só a 2025-26, fora do escopo). Os artigos de 2020 e de 2021-22 não existem. Os rótulos são os da
Wikipédia: o artigo "2004-05" é a liga "2005" da RSSSF, o "2005-06" a "2006", o "2006-07" a "2007", o "1999-2000" a
"1999/00" (ARTIGO).

- tabela(tp): [{"pos", "clube", "nome", "artigo", "jogos", "v", "e", "d", "gp", "gc", "ajuste"}] na ordem do "team_order"
  ou dos "team1=", "team2="... do primeiro "sports table" do artigo com os nomes de todos os clubes; o clube sai do nome
  mostrado e, sem ele, do artigo ligado: a Wikipédia liga o "Al-Ahli Hudayda" ao artigo do Al-Hilal Al-Sahili (1983-84,
  1994-95, 1997-98, 1999-2000), um erro (os dois clubes estão na mesma tabela de 2000/01);
- tabelas(tp): todas as tabelas do artigo (1999-2000: os dois grupos);
- resultados(tp): {} (sem matriz).

Uso: python coleta/yem-1/wiki.py <temporada>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_yem import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "yem-1" / "wikipedia" / "temporadas"
VARIAS: set = set()
# a temporada -> o nome do arquivo do artigo (o padrão é "AAAA-AA")
ARTIGO = {"1999/00": "1999-2000", "2005": "2004-05", "2006": "2005-06", "2007": "2006-07"}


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
        alvo = re.search(r"\[\[([^|\]]*)", v)
        c = clube(nome, tp) or (clube(alvo.group(1), tp) if alvo else None)
        if c is None and tp in VARIAS:
            return None
        if c is None:
            raise SystemExit(f"clube sem regra na Wikipédia: {nome!r} ({tp}; acrescente em clubes_yem.REGRAS)")
        art = re.search(r"\[\[([^|\]]*)", v)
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


def tabelas(tp: str) -> list[list[dict]]:
    """Todas as tabelas do artigo com os nomes de todos os clubes (1999-2000: os dois grupos)."""
    t, inicio, saida = _texto(tp), 0, []
    while True:
        b = _bloco(t, "sports table", inicio)
        if not b:
            return saida
        inicio = t.find(b, inicio) + len(b)
        x = _tabela(b, tp)
        if x:
            saida.append(x)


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
