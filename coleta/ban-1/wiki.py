"""Tabela final, matriz de resultados e fichas de jogo dos artigos de temporada da Wikipédia em inglês:
- a liga nacional em data/coleta/ban-1/wikipedia/temporadas/<artigo>.txt ("2007.txt", "2008-09.txt"; os artigos têm o
  nome da temporada da federação, com dois anos: "2011-12.txt" é a 2012, "2014-15.txt" a 2015, "2015-16.txt" a 2016,
  "2018-19.txt" a 2019 e assim até "2021-22.txt", a 2022; ARTIGO);
- a liga de Dhaka em data/coleta/ban-1/wikipedia/dhaka/<artigo>.txt ("1962.txt" a "1966.txt" e "1969.txt", com todos os
  jogos; "1987.txt", "1989-90.txt", "1993.txt" a "1996.txt", "1997-98.txt", "1999.txt" a "2002.txt", "2003-04.txt",
  "2005.txt", com a tabela e às vezes a matriz).

- tabela(tp): [{"pos", "clube", "nome", "artigo", "jogos", "v", "e", "d", "gp", "gc", "ajuste"}] na ordem do "team_order"
  ou dos "team1=", "team2="... do primeiro "sports table" do artigo com os nomes de todos os clubes;
- resultados(tp): {(mandante, visitante): (gm, gv)} da primeira matriz "sports results";
- jogos(tp): as fichas "{{football box collapsible" (1962 a 1966 e 1969, tiradas do Pakistan Observer; 2014-15): data,
  clubes, placar, autores ("Biren {{goal|37}}<br>Gada {{goal|58}}"; "{{goal|37||48}}" são dois gols; "{{goal}}" é o gol
  sem minuto; "pen." e "o.g"), estádio, público e árbitro. "Walkover" fica com o vencedor e sem placar; "(Abandoned)"
  fica marcado.

Uso: python coleta/ban-1/wiki.py <temporada>
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_ban import clube  # noqa: E402

BASE = AQUI.parent.parent / "data" / "coleta" / "ban-1" / "wikipedia"
VARIAS: set = set()
# a temporada -> o nome do arquivo do artigo (o padrão é "AAAA-AA"; a liga de Dhaka até 2005 fica em dhaka/)
ARTIGO = {"2012": "2011-12", "2015": "2014-15", "2016": "2015-16", "2019": "2018-19", "2020": "2019-20",
          "2021": "2020-21", "2022": "2021-22"}
# as fichas que ficam de fora (o adversário vazio ou a seleção do jogo beneficente): (tp, data, time1, time2, placar)
SEM_ADVERSARIO: list[tuple] = []
MESES = {m: i for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july", "august",
                                      "september", "october", "november", "december"], 1)}


def _arquivo(tp: str) -> Path:
    nome = ARTIGO.get(tp, tp.replace("/", "-"))
    return BASE / ("dhaka" if int(tp[:4]) <= 2005 else "temporadas") / f"{nome}.txt"


def _texto(tp: str) -> str:
    arq = _arquivo(tp)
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


def _limpo(v: str) -> str:
    nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", v)
    nome = re.sub(r"\{\{(?:nowrap|nobr)\|([^}]*)\}\}", r"\1", nome, flags=re.I)
    nome = re.sub(r"<[^>]*>|\{\{[^}]*\}\}|'''?", "", nome).strip()
    return re.sub(r"^\d+\.\s*", "", nome)


def _nomes(b: str, tp: str) -> dict[str, tuple[str, str, str]] | None:
    saida = {}
    for cod, v in re.findall(r"\|\s*name_([^\s=|]+)\s*=\s*((?:\[\[[^\]]*\]\]|\{\{[^}]*\}\}|[^|\n])*)", b):
        nome = _limpo(v)
        art = re.search(r"\[\[([^|\]]*)", v)
        c = clube(nome, tp, art.group(1).strip() if art else "")
        if c is None and tp in VARIAS:
            return None
        if c is None:
            raise SystemExit(f"clube sem regra na Wikipédia: {nome!r} ({tp}; acrescente em clubes_ban.REGRAS)")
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
    ordem = [x.strip() for x in m.group(1).split(",") if x.strip()] if m else \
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
    wp = re.search(r"\|\s*winpoints\s*=\s*(\d+)", b)   # "winpoints=2" até 1994 (o padrão do módulo é 3)
    wp = int(wp.group(1)) if wp else 3
    for i, cod in enumerate(ordem, 1):
        # "style=WL PK" (2000 a 2002: o empate decidido nos pênaltis): "PKwin_X" e "PKloss_X" são os empates
        pkw, pkl = num("PKwin", cod), num("PKloss", cod)
        v, e, d = num("win", cod), num("draw", cod) + pkw + pkl, num("loss", cod)
        saida.append({"pos": i, "clube": nomes[cod][0], "nome": nomes[cod][1], "artigo": nomes[cod][2],
                      "jogos": v + e + d, "v": v, "e": e, "d": d, "pkw": pkw, "pkl": pkl,
                      "pontos": wp * v + num("draw", cod) + 2 * pkw + pkl + num("adjust_points", cod),
                      "gp": num("gf", cod), "gc": num("ga", cod), "ajuste": num("adjust_points", cod),
                      "rebaixado": rebaixado(i, cod)})
    return saida


def tabelas(tp: str) -> list[tuple[str, list[dict]]]:
    """Todas as tabelas do artigo, com o título da seção ("section=" do módulo ou o último cabeçalho "==" antes)."""
    t, inicio, saida = _texto(tp), 0, []
    while True:
        b = _bloco(t, "sports table", inicio)
        if not b:
            return saida
        pos = t.find(b, inicio)
        inicio = pos + len(b)
        sec = re.search(r"\|\s*section\s*=\s*([^\n|]*)", b)
        cab = re.findall(r"^=+\s*([^=\n]+?)\s*=+\s*$", t[:pos], flags=re.M)
        x = _tabela(b, tp)
        if x:
            saida.append((sec.group(1).strip() if sec else (cab[-1] if cab else ""), x))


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
    for a, c, gm, gv in re.findall(r"\|\s*match_([^\s_=|]+)_([^\s_=|]+)\s*=\s*(?:\[[^\s\]]*\s+)?(\d+)\s*[–-]\s*(\d+)", b):
        if a in nomes and c in nomes:
            saida[(nomes[a][0], nomes[c][0])] = (int(gm), int(gv))
    return saida


def _campo(b: str, nome: str) -> str:
    m = re.search(rf"^\s*\|\s*{nome}\s*=(.*)$", b, flags=re.M)
    return m.group(1).strip() if m else ""


def _data(s: str) -> str | None:
    s = re.sub(r"\{\{[^}]*\}\}|<[^>]*>|\[\[|\]\]", " ", s)
    m = re.search(r"(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})", s)
    if m and m.group(2).lower() in MESES:
        return f"{m.group(3)}-{MESES[m.group(2).lower()]:02d}-{int(m.group(1)):02d}"
    m = re.search(r"([A-Za-z]+)\s+(\d{1,2}),?\s+(\d{4})", s)
    if m and m.group(1).lower() in MESES:
        return f"{m.group(3)}-{MESES[m.group(1).lower()]:02d}-{int(m.group(2)):02d}"
    return None


def _gols(s: str) -> list[tuple[str, int | None, str]] | None:
    """"Biren {{goal|37}}<br>Gada {{goal|58||70}}" -> [("Biren", 37, "normal"), ("Gada", 58, ...), ("Gada", 70, ...)];
    None quando há um gol sem nome ou o texto não se lê."""
    s = re.sub(r"<ref[^>]*/>|<ref.*?</ref>", "", s, flags=re.S)
    s = re.sub(r"\{\{efn[^}]*\}\}", "", s)
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"\{\{(?:sortname|nowrap)\|([^}|]*)\|([^}|]*)[^}]*\}\}", r"\1 \2", s, flags=re.I)
    saida = []
    for item in re.split(r"<br\s*/?>|\n", s):
        item = item.strip()
        if not item:
            continue
        m = re.fullmatch(r"(.*?)\s*((?:\{\{goal[^}]*\}\}\s*)+)", item, flags=re.I)
        if not m or not m.group(1).strip(" ,"):
            return None
        nome = re.sub(r"\s+", " ", m.group(1)).strip(" ,'")
        for g in re.findall(r"\{\{goal([^}]*)\}\}", m.group(2), flags=re.I):
            partes = g.split("|")[1:]
            if not partes or not any(p.strip() for p in partes):   # "{{goal}}": o gol sem o minuto
                saida.append((nome, None, "normal"))
                continue
            # "|37||48|pen.": cada minuto é um gol; o tipo logo depois do minuto vale para ele; o tipo sem minuto antes
            # ("{{goal|pen.}}") é um gol sem o minuto; "?" é o gol com o minuto desconhecido; o vazio só separa
            sem_tipo = False   # o último gol ainda pode receber o tipo
            for p in (x.strip().lower() for x in partes):
                if not p:
                    continue
                tipo = "penalti" if p.startswith("pen") else "contra" if p in ("o.g", "o.g.", "og") else None
                if tipo:
                    if sem_tipo and saida:
                        saida[-1] = (saida[-1][0], saida[-1][1], tipo)
                    else:
                        saida.append((nome, None, tipo))
                    sem_tipo = False
                    continue
                mm = re.fullmatch(r"~?(\d+)(?:\+(\d+))?", p)
                if not mm and p != "?":
                    return None
                saida.append((nome, int(mm.group(1)) + int(mm.group(2) or 0) if mm else None, "normal"))
                sem_tipo = True
    return saida


def jogos(tp: str) -> list[dict]:
    """As fichas de jogo do artigo, na ordem."""
    t = _texto(tp)
    saida = []
    for b in re.split(r"\{\{\s*football box collapsible", t, flags=re.I)[1:]:
        b = b.split("\n}}", 1)[0]
        n1, n2 = _limpo(_campo(b, "team1")), _limpo(_campo(b, "team2"))
        a1 = re.search(r"\[\[([^|\]]*)", _campo(b, "team1"))
        a2 = re.search(r"\[\[([^|\]]*)", _campo(b, "team2"))
        if not n1 or not n2 or re.search(r"(?i)\brest xi\b", n1 + " " + n2):
            # 1963: o jogo beneficente do campeão contra uma seleção ("Rest XI"), fora da liga; 1966: um jogo sem o
            # adversário (Azad Sporting 0-0 ?, em 20/06/1966)
            SEM_ADVERSARIO.append((tp, _data(_campo(b, "date")), n1, n2, _campo(b, "score")))
            continue
        m, v = clube(n1, tp, a1.group(1) if a1 else ""), clube(n2, tp, a2.group(1) if a2 else "")
        if m is None or v is None:
            raise SystemExit(f"clube sem regra na ficha da Wikipédia: {n1!r} x {n2!r} ({tp})")
        sc = _campo(b, "score")
        placar = re.search(r"(\d+)\s*[–-]\s*(\d+)", re.sub(r"\{\{efn.*", "", sc))
        wo = re.search(r"(?i)walkover", sc)
        efn = re.search(r"\{\{efn\|(.*?)\}\}", sc)
        g1, g2 = _gols(_campo(b, "goals1")), _gols(_campo(b, "goals2"))
        pub = re.sub(r"\D", "", _campo(b, "attendance"))
        saida.append({"data": _data(_campo(b, "date")), "mandante": m, "visitante": v, "nome_m": n1, "nome_v": n2,
                      "gm": int(placar.group(1)) if placar else None, "gv": int(placar.group(2)) if placar else None,
                      "walkover": bool(wo), "nota": efn.group(1) if efn else "",
                      "abandonado": bool(re.search(r"(?i)abandoned", sc)),
                      "gols": (g1, g2), "estadio": _limpo(_campo(b, "stadium")), "publico": int(pub) if pub else None,
                      "arbitro": _limpo(_campo(b, "referee")), "rodada": _limpo(_campo(b, "round"))})
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in tabela(sys.argv[1]):
        print(x)
    print(len(resultados(sys.argv[1])), "resultados")
    js = jogos(sys.argv[1])
    print(len(js), "jogos")
    for j in js[:5]:
        print(j)
