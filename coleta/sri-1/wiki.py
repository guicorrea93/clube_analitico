"""Tabelas, matrizes de resultados e caixas de jogo dos artigos de temporada da Wikipédia em inglês
(data/coleta/sri-1/wikipedia/temporadas/, ARQUIVO).

- tabela(tp, clubes) / tabelas(tp): as tabelas do módulo "{{#invoke:sports table" (estilo WDL): 2010/11, 2011/12 e 2013
  (os dois grupos). Os artigos de 2008, 2009, 2014/15 e 2015 só têm a lista dos clubes; os de 2017/18 e 2018/19, nada.
- resultados(tp): a matriz "{{#invoke:sports results" (o mandante na linha): 2016/17 (os dois grupos e o Super 8) e 2021.
- caixas(tp): as caixas "footballbox" (data, mandante, placar, visitante): 2021 (os 45 jogos).
Os artigos "2016" e "2016–17" são o mesmo (2016-17_premier.txt).

Uso: tabela(tp, clubes) -> [{"pos", "clube", "nome", "jogos", "v", "e", "d", "gp", "gc", "ajuste"}];
python coleta/sri-1/wiki.py <temporada>
"""
from __future__ import annotations

import datetime
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_sri import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "sri-1" / "wikipedia" / "temporadas"
ARQUIVO = {"2008": "2008_premier.txt", "2009": "2009_premier.txt", "2010/11": "2010-11_premier.txt",
           "2011/12": "2011-12_premier.txt", "2013": "2013_premier.txt", "2014/15": "2014-15_premier.txt",
           "2015": "2015_premier.txt", "2016/17": "2016-17_premier.txt", "2017/18": "2017-18_champions.txt",
           "2018/19": "2018-19_champions.txt", "2021": "2021_super.txt"}
MESES = {m: i + 1 for i, m in enumerate("january february march april may june july august september october november "
                                         "december".split())}


def _texto(tp: str) -> str:
    arq = PASTA / ARQUIVO.get(tp, "-")
    return arq.read_text(encoding="utf-8") if arq.exists() else ""


def _blocos(t: str, modulo: str) -> list[str]:
    saida, inicio = [], 0
    while True:
        i = t.lower().find("{{" + modulo, inicio)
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


def _limpa(v: str) -> str:
    nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", v)
    return re.sub(r"<[^>]*>|\{\{[^}]*\}\}|'''?", "", nome).strip()


def _nomes(b: str, tp: str) -> dict[str, tuple[str | None, str]]:
    saida = {}
    for cod, v in re.findall(r"\|\s*name_([^\s=|]+)\s*=\s*((?:\[\[[^\]]*\]\]|\{\{[^}]*\}\}|[^|\n])*)", b):
        nome = _limpa(v)
        saida[cod] = (clube(nome, tp), nome)
    return saida


def _tabela(b: str, tp: str) -> list[dict]:
    nomes = _nomes(b, tp)
    m = re.search(r"\|\s*team_order\s*=\s*([^\n|]*)", b)
    ordem = [x.strip() for x in m.group(1).split(",")] if m else []
    if not ordem:
        ordem = [c for _, c in sorted((int(n), c) for n, c in re.findall(r"\|\s*team(\d+)\s*=\s*([^\s|<}]+)", b))]
    if not ordem or any(cod not in nomes for cod in ordem):
        return []

    def num(campo: str, cod: str) -> int | None:
        x = re.search(rf"\|\s*{campo}_{re.escape(cod)}\s*=\s*([+-]?\d+)", b)
        return int(x.group(1)) if x else None

    saida = []
    for i, cod in enumerate(ordem, 1):
        v, e, d = num("win", cod), num("draw", cod), num("loss", cod)
        if v is not None:
            e, d = e or 0, d or 0
        saida.append({"pos": i, "clube": nomes[cod][0], "nome": nomes[cod][1],
                      "jogos": (v or 0) + (e or 0) + (d or 0) if v is not None else None, "v": v, "e": e, "d": d,
                      "gp": num("gf", cod), "gc": num("ga", cod), "ajuste": num("adjust_points", cod) or 0})
    return saida


def tabelas(tp: str) -> list[list[dict]]:
    return [t for t in (_tabela(b, tp) for b in _blocos(_texto(tp), "#invoke:sports table")) if t and all(x["clube"] for x in t)]


def tabela(tp: str, clubes: set[str] | None = None) -> list[dict]:
    """A tabela do artigo com os mesmos clubes, ou com eles e mais o excluído (2018/19: a Wikipédia mantém o Super Sun,
    excluído; sem `clubes`, a de mais clubes)."""
    ts = tabelas(tp)
    if clubes:
        ts = [t for t in ts if set(clubes) <= {x["clube"] for x in t} and len(t) <= len(clubes) + 1]
    return max(ts, key=len) if ts else []


def resultados(tp: str) -> list[tuple[str, str, int, int]]:
    """Os jogos da matriz ("match_A_B=2–1": A em casa): [(mandante, visitante, gols do mandante, gols do visitante)]."""
    saida = []
    for b in _blocos(_texto(tp), "#invoke:sports results"):
        nomes = _nomes(b, tp)
        for a, c, x, y in re.findall(r"\|\s*match_([^_\s=]+)_([^_\s=]+)\s*=\s*\[?[^\d|\n]*?(\d+)\s*[-–]\s*(\d+)", b):
            if nomes.get(a, (None,))[0] and nomes.get(c, (None,))[0]:
                saida.append((nomes[a][0], nomes[c][0], int(x), int(y)))
    return saida


def caixas(tp: str) -> list[dict]:
    """As caixas de jogo: [{"data", "mandante", "visitante", "gm", "gv"}]."""
    saida = []
    for b in _blocos(_texto(tp), "footballbox"):
        campo = lambda k: (re.search(rf"\|\s*{k}\s*=\s*([^\n]*)", b) or [None, ""])[1].strip()
        s = re.search(r"(\d+)\s*[-–]\s*(\d+)", _limpa(campo("score")))
        d = re.match(r"(\d{1,2}) (\w+) (\d{4})", _limpa(campo("date")))
        m, v = clube(_limpa(campo("team1")), tp), clube(_limpa(campo("team2")), tp)
        if not s or not m or not v:
            continue
        saida.append({"data": datetime.date(int(d.group(3)), MESES[d.group(2).lower()], int(d.group(1))).isoformat()
                      if d else None, "mandante": m, "visitante": v, "gm": int(s.group(1)), "gv": int(s.group(2)),
                      "gols": (_gols(campo("goals1")), _gols(campo("goals2")))})
    return saida


def _gols(txt: str) -> list[tuple[str, int | None, int | None, str]] | None:
    """Os gols de um lado da caixa ("Dilshan {{goal|15||85}}<br/>[[Zohar Mohamed Zarwan|Zarwan]] {{goal|57|pen.}}"):
    [(nome, minuto, acréscimo, tipo)]; None quando um gol não tem o autor."""
    saida = []
    for item in re.split(r"<br\s*/?>", txt or ""):
        item = item.strip()
        if not item:
            continue
        m = re.match(r"^(.*?)\s*\{\{goal\|([^}]*)\}\}", item)
        if not m:
            return None
        nome = _limpa(m.group(1))
        if not nome:
            return None
        partes = m.group(2).split("|")
        for k in range(0, len(partes), 2):
            mi = partes[k].strip()
            nota = partes[k + 1].strip().lower() if k + 1 < len(partes) else ""
            x = re.fullmatch(r"(\d+)(?:\+(\d+))?", mi)
            if not x:
                continue
            tipo = "contra" if "o.g" in nota or nota == "og" else "penalti" if "pen" in nota else "normal"
            saida.append((nome, int(x.group(1)), int(x.group(2)) if x.group(2) else None, tipo))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for t in tabelas(sys.argv[1]):
        for x in t:
            print(x)
    print(len(resultados(sys.argv[1])), "jogos na matriz;", len(caixas(sys.argv[1])), "caixas")
