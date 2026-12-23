"""Tabela e matrizes de resultados dos artigos de temporada da PFL na Wikipédia em inglês
(data/coleta/phi-1/wikipedia/temporadas/<artigo>.txt: "2017.txt", "2024-25.txt"; a tabela de 2017, 2018, 2022/23,
2024 e 2024/25 vem num modelo à parte, "<artigo>_tabela.txt", baixado pelo baixar_wikipedia.py), pelos módulos
"{{#invoke:sports table" e "{{#invoke:sports results".

- tabela(tp): [{"pos", "clube", "nome", "artigo", "jogos", "v", "e", "d", "gp", "gc", "ajuste"}] na ordem do
  "team_order" ou dos "team1=", "team2="... da tabela do modelo (ou, sem modelo, da primeira tabela do artigo; em 2017 a
  do artigo é a "Season team rankings", com o playoff, e fica a do modelo); tabelas(tp): todas as do artigo (2025/26: a
  fase regular, a Final Series e o grupo de classificação);
- resultados(tp): {(mandante, visitante): [placares]} de todas as matrizes "sports results" do artigo (as temporadas de
  quatro ou cinco turnos têm duas ou três matrizes, e 2025/26 uma por fase); a casa sem placar ("—") fica de fora.

Uso: python coleta/phi-1/wiki.py <temporada>
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_phi import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "phi-1" / "wikipedia" / "temporadas"
# a temporada da RSSSF -> o nome do arquivo do artigo (o artigo "2022 Philippines Football League" redireciona para o
# "2022-23"; o modelo da tabela de 2022/23 se chama "2022 Philippines Football League table")
ARTIGO = {"2022/23": "2022-23", "2024/25": "2024-25", "2025/26": "2025-26"}
PLACAR = re.compile(r"\|\s*match_([^\s_=|]+)_([^\s_=|]+)\s*=\s*(?:\[\[[^|\]]*\|)?(\d+)\s*[–—-]\s*(\d+)")


def _texto(tp: str, modelo: bool = False) -> str:
    arq = PASTA / f"{ARTIGO.get(tp, tp)}{'_tabela' if modelo else ''}.txt"
    return arq.read_text(encoding="utf-8") if arq.exists() else ""


def _blocos(t: str, modulo: str) -> list[str]:
    saida, inicio = [], 0
    while True:
        i = t.lower().find("{{#invoke:" + modulo, inicio)   # "Sports table" ou "sports table"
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


def _nomes(b: str, tp: str) -> dict[str, tuple[str, str, str]]:
    saida = {}
    for cod, v in re.findall(r"\|\s*name_([^\s=|]+)\s*=\s*((?:\[\[[^\]]*\]\]|\{\{[^}]*\}\}|[^|\n])*)", b):
        nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", v)
        nome = re.sub(r"\{\{(?:nowrap|nobr)\|([^}]*)\}\}", r"\1", nome, flags=re.I)   # "{{nowrap|[[Stallion ...]]}}"
        nome = re.sub(r"<[^>]*>|\{\{[^}]*\}\}|'''?", "", nome).strip()
        c = clube(nome, tp)
        if c is None:
            raise SystemExit(f"clube sem regra na Wikipédia: {nome!r} ({tp}; acrescente em clubes_phi.REGRAS)")
        art = re.search(r"\[\[([^|\]]*)", v)
        saida[cod] = (c, nome, art.group(1).strip() if art else "")
    return saida


def _tabela(b: str, tp: str) -> list[dict]:
    nomes = _nomes(b, tp)
    m = re.search(r"\|\s*team_order\s*=\s*([^\n|]*)", b)
    ordem = [x.strip() for x in m.group(1).split(",") if x.strip()] if m else \
        [c for _, c in sorted((int(n), c) for n, c in re.findall(r"\|\s*team(\d+)\s*=\s*([^\s|]+)", b))]
    if not ordem or any(cod not in nomes for cod in ordem):
        return []

    def num(campo: str, cod: str) -> int:
        x = re.search(rf"\|\s*{campo}_{re.escape(cod)}\s*=\s*([+-]?\d+)", b)
        return int(x.group(1)) if x else 0

    saida = []
    for i, cod in enumerate(ordem, 1):
        v, e, d = num("win", cod), num("draw", cod), num("loss", cod)
        saida.append({"pos": i, "clube": nomes[cod][0], "nome": nomes[cod][1], "artigo": nomes[cod][2],
                      "jogos": v + e + d, "v": v, "e": e, "d": d, "gp": num("gf", cod), "gc": num("ga", cod),
                      "ajuste": num("adjust_points", cod)})
    return saida


def tabelas(tp: str) -> list[list[dict]]:
    """As tabelas do artigo (sem o modelo), na ordem."""
    return [x for x in (_tabela(b, tp) for b in _blocos(_texto(tp), "sports table")) if x]


def tabela(tp: str) -> list[dict]:
    """A tabela do modelo, ou a primeira do artigo."""
    for b in _blocos(_texto(tp, modelo=True), "sports table"):
        x = _tabela(b, tp)
        if x:
            return x
    t = tabelas(tp)
    return t[0] if t else []


def resultados(tp: str) -> dict[tuple[str, str], list[tuple[int, int]]]:
    saida: dict = defaultdict(list)
    for b in _blocos(_texto(tp), "sports results"):
        nomes = _nomes(b, tp)
        for a, c, gm, gv in PLACAR.findall(b):
            if a in nomes and c in nomes:
                saida[(nomes[a][0], nomes[c][0])].append((int(gm), int(gv)))
    return dict(saida)


def artilheiros(tp: str) -> tuple[list[tuple[str, str, int]], str]:
    """O 1º (ou os empatados em 1º) da tabela "Top goalscorers" do artigo: ([(jogador, clube, gols)], a data do
    "{{updated|...}}"). O empate vem com "rowspan" na posição e nos gols."""
    t = _texto(tp)
    m = re.search(r"=+\s*Top (?:goal)?scorers\s*=+", t, re.I)
    if not m:
        return [], ""
    corpo = t[m.end():]
    upd = re.search(r"\{\{updated\|([^}]*)\}\}", corpo[:300])
    i = corpo.find("{|")
    j = corpo.find("\n|}", i)
    linhas = re.split(r"\n\|-", corpo[i:j])[1:]
    linhas = [l for l in linhas if "[[" in l or "flagicon" in l]
    if not linhas:
        return [], ""
    span = re.search(r'rowspan="?(\d+)', linhas[0].split("flagicon")[0])
    n = int(span.group(1)) if span else 1
    gols = None
    saida = []
    for l in linhas[:n]:
        jog = re.search(r"\}\}\s*\[\[(?:[^|\]]*\|)?([^\]]+)\]\]", l)
        time_ = re.search(r"\]\]\s*\|\|\s*([^\n|]+)", l)
        g = re.findall(r"\|\s*'*(\d+)'*\s*$", l, re.M)
        if gols is None and g:
            gols = int(g[-1])
        if jog and time_:
            nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", time_.group(1)).strip()
            c = clube(nome, tp)
            if c is None:
                raise SystemExit(f"clube sem regra nos artilheiros da Wikipédia: {nome!r} ({tp})")
            saida.append((jog.group(1).strip(), c, gols))
    return [(a, b, gols) for a, b, _ in saida], (upd.group(1).strip() if upd else "")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for x in tabela(sys.argv[1]):
        print(x)
    print(len(tabelas(sys.argv[1])), "tabelas no artigo;", sum(len(v) for v in resultados(sys.argv[1]).values()), "resultados")
