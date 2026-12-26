"""Tabela final e matriz de resultados dos artigos de temporada da Wikipédia em inglês
(data/coleta/idn-1/wikipedia/temporadas/<artigo>.txt: "1979-80_galatama.txt", "2004_premier-division.txt",
"2010-11_isl.txt", "2016_tsc.txt", "2025-26_super-league.txt"; o arquivo de cada temporada em ARTIGO), pelos módulos
"{{#invoke:sports table" e "{{#invoke:sports results". Cópia adaptada do coleta/vie-1/wiki.py.

- tabela(tp): [{"pos", "clube", "nome", "artigo", "jogos", "v", "e", "d", "gp", "gc", "ajuste"}] na ordem do "team_order"
  ou dos "team1=", "team2="... do primeiro "sports table" do artigo com todos os clubes (2024/25 e 2025/26 não têm a
  tabela no artigo);
- resultados(tp): {(mandante, visitante): (gm, gv)} da primeira matriz "sports results" (1979/80, 2004, 2008/09 a 2014,
  2016 e de 2017 em diante; parcial em 2015 e 2020);
- resultados_id(tp): a matriz do artigo em indonésio (ARTIGO_ID, id_<temporada>_isl.txt; só 2010/11, completa).

Uso: python coleta/idn-1/wiki.py <temporada>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_idn import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "idn-1" / "wikipedia" / "temporadas"
VARIAS: set = set()
# a temporada da RSSSF -> o nome do arquivo do artigo (o link do artigo da liga; os de ano civil, o próprio ano)
ARTIGO = {"1979/80": "1979-80_galatama", "1980/82": "1980-82_galatama", "1982/83": "1982-83_galatama",
          "1994/95": "1994-95_premier-division", "1995/96": "1995-96_premier-division",
          "1996/97": "1996-97_premier-division", "1997/98": "1997-98_premier-division",
          "1998/99": "1998-99_premier-division", "1999/00": "1999-2000_premier-division",
          "2001": "2001_premier-division", "2002": "2002_premier-division", "2003": "2003_premier-division",
          "2004": "2004_premier-division", "2005": "2005_premier-division", "2006": "2006_premier-division",
          "2007": "2007-08_premier-division", "2008/09": "2008-09_isl", "2009/10": "2009-10_isl", "2010/11": "2010-11_isl",
          "2011/12": "2011-12_isl", "2013": "2013_isl", "2014": "2014_isl", "2015": "2015_isl", "2016": "2016_tsc",
          "2017": "2017_liga-1", "2018": "2018_liga-1", "2019": "2019_liga-1", "2020": "2020_liga-1",
          "2021/22": "2021-22_liga-1", "2022/23": "2022-23_liga-1", "2023/24": "2023-24_liga-1",
          "2024/25": "2024-25_liga-1", "2025/26": "2025-26_super-league"}


def _texto(tp: str) -> str:
    arq = PASTA / f"{ARTIGO.get(tp, '-')}.txt"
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
            raise SystemExit(f"clube sem regra na Wikipédia: {nome!r} ({tp}; acrescente em clubes_idn.REGRAS)")
        art = re.search(r"\[\[([^|\]]*)", v)
        saida[cod] = (c, nome, art.group(1).strip() if art else "")
    return saida


def tabelas(tp: str) -> list[list[dict]]:
    """Todas as tabelas do artigo (as dos grupos das temporadas em fases; parte2.py confere com elas)."""
    t, inicio, saida = _texto(tp), 0, []
    VARIAS.add(tp)   # as tabelas com clubes de fora (a 2ª divisão, as repescagens) ficam de fora, sem erro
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


# a matriz de resultados do artigo em indonésio (o modelo antigo "{{fb r header ...}}", "{{fb r team |t=...}}" e uma
# célula "{{fb r |gf=..|ga=..}}" por adversário, na ordem do cabeçalho; "r=null" na diagonal): 2010/11, que confere os
# 15 jogos que faltam na matriz do artigo em inglês (pendências de fonte, 26/12/2026)
ARTIGO_ID = {"2010/11": "id_2010-11_isl"}


def resultados_id(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    arq = PASTA / f"{ARTIGO_ID.get(tp, '-')}.txt"
    if not arq.exists():
        return {}
    t = arq.read_text(encoding="utf-8")
    i = t.find("{{fb r header")
    cab = re.search(r"\{\{fb r header\s*\|nt=\d+\s*\|([^}]*)\}\}", t[i:]) if i >= 0 else None
    if not cab:
        return {}
    times = [x.strip() for x in cab.group(1).split("|")]
    saida = {}
    for bloco in re.split(r"\{\{fb r team\s*\|t=", t[i:])[1:]:
        mand = bloco.split("|")[0].split("}")[0].strip()
        cel = re.findall(r"\{\{fb r\s*\|([^}]*)\}\}", bloco)[:len(times)]
        assert "null" in cel[times.index(mand)], (tp, mand)   # a diagonal no lugar do clube: a ordem é a do cabeçalho
        for k, c in enumerate(cel):
            g = re.search(r"gf=\s*(\d+)\s*\|\s*ga=\s*(\d+)", c)
            if g:
                saida[(clube(mand, tp), clube(times[k], tp))] = (int(g.group(1)), int(g.group(2)))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in tabela(sys.argv[1]):
        print(x)
    print(len(resultados(sys.argv[1])), "resultados")
