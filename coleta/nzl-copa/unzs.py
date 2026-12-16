"""Leitor das páginas do Ultimate New Zealand Soccer (data/coleta/nzl-copa/unzs/, baixadas por baixar_unzs.py).

- finais(): {ano: [final, (replays...)]}, cada uma {vencedor, autores_v, prov_v, placar, gm, gv, vice, autores_vice,
  prov_vice, cidade, replay}; o vencedor vem antes ("Seacliff W. Hooper (2), R. Baxter": o clube e os autores na mesma
  célula, separados pela primeira inicial);
- finais_ilhas(): {ano: {"N": {...}, "S": {...}}}, as finais das ilhas Norte e Sul (as semifinais, 1923-1969), com a nota
  ("Result of replay following 1-1 draw", "won by default", "Won 4-2 on corners");
- ano(a): os jogos da página do ano (1965 em diante), [{fase, mandante, visitante, gm, gv, nota}].

A página é iso-8859-1, em tabelas HTML.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

PASTA = Path(__file__).resolve().parent.parent.parent / "data" / "coleta" / "nzl-copa" / "unzs"


def _linhas(arq: str) -> list[list[str]]:
    t = (PASTA / arq).read_text(encoding="latin-1")
    out = []
    for r in re.findall(r"<tr[^>]*>(.*?)</tr>", t, re.S | re.I):
        out.append([re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", c))).strip()
                    for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", r, re.S | re.I)])
    return out


def _clube_autores(cel: str) -> tuple[str, list[str]]:
    """"Seacliff W. Hooper (2), R. Baxter" -> ("Seacliff", ["W. Hooper", "W. Hooper", "R. Baxter"]); '"oggie"' = gol contra."""
    m = re.search(r"\s(?=[A-Z]\.\s?[A-Z][a-z'A-Z]|\"oggie\")", cel)
    if not m:
        return cel.strip(), []
    autores = []
    for a in re.split(r",\s*", cel[m.end():]):
        a = a.strip()
        if not a:
            continue
        n = re.search(r"\((\d+)\)", a)
        nome = re.sub(r"\s*\(\d+\)", "", a).strip()
        autores += [nome] * (int(n.group(1)) if n else 1)
    return cel[:m.start()].strip(), autores


def finais() -> dict[int, list[dict]]:
    out: dict[int, list[dict]] = {}
    ls = _linhas("finais.htm")
    k = next(i for i, c in enumerate(ls) if c[:2] == ["Prog.", "Year"])
    ano = None
    for c in ls[k + 1:]:
        if len(c) < 8 or not re.fullmatch(r"\d{4}|replay|2nd leg|1st leg", c[1], re.I):
            continue
        replay = not c[1].isdigit()
        ano = int(c[1]) if c[1].isdigit() else ano
        v, av = _clube_autores(c[3])
        vi, avi = _clube_autores(c[6])
        m = re.match(r"(\d+)-(\d+)", c[5])
        out.setdefault(ano, []).append({"vencedor": v, "autores_v": av, "prov_v": c[4], "placar": c[5],
                                        "gm": int(m.group(1)) if m else None, "gv": int(m.group(2)) if m else None,
                                        "vice": vi, "autores_vice": avi, "prov_vice": c[7], "cidade": c[2],
                                        "replay": replay, "rotulo": c[1]})
    return out


def finais_ilhas() -> dict[int, dict[str, dict]]:
    out: dict[int, dict[str, dict]] = {}
    for c in _linhas("finais_ilhas.htm"):
        if len(c) < 8 or not re.fullmatch(r"\d{4}", c[0]):
            continue
        for ilha, (a, p, b) in (("N", c[1:4]), ("S", c[5:8])):
            if a.startswith("No competition"):
                continue
            nota = ""
            mn = re.search(r"\s*(\*?\s*(?:Result of replay.*|won by default|Won .* on corners.*))$", a, re.I)
            if mn:
                nota, a = mn.group(1).strip(" *"), a[:mn.start()].strip()
            m = re.match(r"(\d+)-(\d+)", p)
            out.setdefault(int(c[0]), {})[ilha] = {"vencedor": a, "placar": p, "gm": int(m.group(1)) if m else None,
                                                   "gv": int(m.group(2)) if m else None, "perdedor": b, "nota": nota}
    return out
