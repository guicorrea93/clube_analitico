"""Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês
(data/coleta/oma-1/wikipedia/temporadas/<temporada>.txt: "1987-88.txt", "1999-2000.txt"; a "1999/00" da RSSSF é o
artigo "1999-2000"), pelos módulos "{{#invoke:sports table" e "{{#invoke:sports results" e, sem eles, pela tabela comum
da seção "League table". Não há artigo de 1975/76 a 1982/83, de 1984/85, 1986/87, 1988/89 a 1990/91, 1992/93, 1993/94,
2023/24 e 2025/26.

- tabela(tp): [{"pos", "clube", "nome", "jogos", "v", "e", "d", "gp", "gc", "ajuste"}] na ordem do "team_order" ou dos
  "team1=", "team2="... do primeiro "sports table" do artigo; sem ele, a tabela comum ("League table");
- resultados(tp): {(mandante, visitante): (gm, gv)} da primeira matriz "sports results".

Uso: python coleta/oma-1/wiki.py <temporada>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_oma import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "oma-1" / "wikipedia" / "temporadas"
VARIAS: set = set()
ARTIGO = {"1999/00": "1999-2000"}   # a temporada da RSSSF -> o nome do artigo


def _texto(tp: str) -> str:
    arq = PASTA / f"{ARTIGO.get(tp, tp).replace('/', '-')}.txt"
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
        c = clube(nome, tp)
        if c is None and tp in VARIAS:
            return None
        if c is None:
            raise SystemExit(f"clube sem regra na Wikipédia: {nome!r} ({tp}; acrescente em clubes_oma.REGRAS)")
        saida[cod] = (c, nome)
    return saida


def tabela(tp: str) -> list[dict]:
    """A primeira tabela do artigo com os nomes de todos os clubes; sem "sports table", a tabela comum."""
    t, inicio = _texto(tp), 0
    while True:
        b = _bloco(t, "sports table", inicio)
        if not b:
            return tabela_comum(tp) if inicio == 0 else []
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


def tabela_comum(tp: str) -> list[dict]:
    """A tabela comum da seção "League table" (anos 90): "|1", "|[[Dhofar S.C.S.C.|Dhofar]]", "|22", ..."""
    t = _texto(tp)
    m = re.search(r"==\s*League table\s*==\s*\{\|", t)
    if not m:
        return []
    b = t[m.end():t.find("\n|}", m.end())]
    saida = []
    for linha in re.split(r"\n\|-[^\n]*", b)[1:]:
        cel = [c[1:] for c in linha.strip().split("\n") if c.startswith("|")]
        cel = [re.sub(r"^\s*style=\"[^\"]*\"\s*\|", "", c).strip() for c in cel]
        if len(cel) < 10 or not cel[0].strip().isdigit():
            continue
        nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", cel[1]).strip(" |")
        if not nome:   # a célula sem o nome : fica de fora, e a tabela não serve
            return []
        c = clube(nome, tp)
        if c is None:
            raise SystemExit(f"clube sem regra na Wikipédia: {nome!r} ({tp}; acrescente em clubes_oma.REGRAS)")
        n = [int(re.sub(r"[^\d]", "", x) or 0) for x in cel[2:8]]
        pts = int(re.sub(r"[^\d-]", "", cel[9]) or 0)
        saida.append({"pos": int(cel[0]), "clube": c, "nome": nome, "jogos": n[0], "v": n[1], "e": n[2], "d": n[3],
                      "gp": n[4], "gc": n[5], "ajuste": pts - (3 * n[1] + n[2]), "rebaixado": False})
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
