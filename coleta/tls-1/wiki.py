"""Tabela, matriz de resultados e artilheiros da Primeira Divisão de Timor-Leste na Wikipédia em inglês
(data/coleta/tls-1/wikipedia/), pelos módulos "{{#invoke:sports table" e "{{#invoke:sports results".

O artigo de cada temporada (ARTIGO): o "2016 Liga Futebol Amadora" (temporadas/2016.txt), o "2021 Liga Futebol
Amadora", o "2025" e o "2026 Liga Futebol Timor-Leste" trazem a 1ª e a 2ª divisão: fica só o trecho da 1ª, até o
título da 2ª (FIM_1A). Os de 2017 e 2018 incluem a tabela de outro artigo ("{{:2017 LFA Primeira}}"): vale esse
artigo, baixado em temporadas/<ano>_tabela.txt, como o "2019 LFA Primeira". O de 2023 não existe (404).

- tabela(tp): [{"pos", "clube", "nome", "artigo", "jogos", "v", "e", "d", "gp", "gc", "ajuste"}] na ordem do
  "team_order" ou dos "team1=", "team2="... da primeira tabela do trecho;
- tabelas(tp): todas as tabelas do trecho;
- resultados(tp): {(mandante, visitante): [placares]} das matrizes "sports results" do trecho (a casa sem placar,
  "null" ou vazia, fica de fora);
- artilheiros(tp): o artilheiro da tabela "Top scorers" do artigo da Primeira Divisão (en_primeira_divisao.txt),
  [(jogador, clube, gols)]; em 2021 são três empatados, com um clube só na coluna (o do primeiro): o clube dos
  outros fica None (o importar.py tira dos autores da RSSSF).

Uso: python coleta/tls-1/wiki.py <temporada>
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_tls import clube  # noqa: E402

BASE = AQUI.parent.parent / "data" / "coleta" / "tls-1" / "wikipedia"
PASTA = BASE / "temporadas"
# a temporada -> o arquivo do artigo com a 1ª divisão
ARTIGO = {"2016": "2016", "2017": "2017_tabela", "2018": "2018_tabela", "2019": "2019_tabela", "2021": "2021",
          "2025": "2025", "2026": "2026"}
# o título da 2ª divisão, onde o trecho da 1ª acaba
FIM_1A = re.compile(r"\n==\s*Segunda Divis(?:ão|ao|aun)\s*==")
PLACAR = re.compile(r"\|\s*match_([^\s_=|]+)_([^\s_=|]+)\s*=\s*(?:\[\[[^|\]]*\|)?(\d+)\s*[–—-]\s*(\d+)")


def _texto(tp: str) -> str:
    arq = PASTA / f"{ARTIGO.get(tp, '-')}.txt"
    if not arq.exists():
        return ""
    t = arq.read_text(encoding="utf-8")
    m = FIM_1A.search(t)
    return t[:m.start()] if m else t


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
        nome = re.sub(r"<[^>]*>|\{\{[^}]*\}\}|'''?|<!--.*?-->", "", nome).strip()
        c = clube(nome, tp)
        if c is None:
            raise SystemExit(f"clube sem regra na Wikipédia: {nome!r} ({tp}; acrescente em clubes_tls.REGRAS)")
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
    return [x for x in (_tabela(b, tp) for b in _blocos(_texto(tp), "sports table")) if x]


def tabela(tp: str) -> list[dict]:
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


def artilheiros(tp: str) -> list[tuple[str, str | None, int]]:
    """O artilheiro (ou os empatados) da tabela "Top scorers" do artigo da Primeira Divisão: [(jogador, clube, gols)];
    quando a coluna do clube tem um nome só para vários jogadores (2021), os outros ficam com o clube None."""
    t = (BASE / "en_primeira_divisao.txt").read_text(encoding="utf-8")
    i = t.find("===Top scorers===")
    corpo = t[i:t.find("\n|}", i)]
    for linha in re.split(r"\n\|-", corpo)[1:]:
        cel = [c.strip() for c in linha.strip().split("\n|")]
        cel = [re.sub(r"^\|", "", c).strip() for c in cel]
        if len(cel) < 4 or not re.search(rf"\b{tp}\b", cel[0]):
            continue
        tira = lambda s: re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", re.sub(r"\{\{[^}]*\}\}", "", s)).strip()
        jogadores = [tira(x) for x in re.split(r"<br\s*/?>", cel[1]) if tira(x)]
        times = [tira(x) for x in re.split(r"<br\s*/?>", cel[2]) if tira(x)]
        gols = int(re.search(r"\d+", cel[3]).group(0))
        saida = []
        for k, jog in enumerate(jogadores):
            nome_time = times[k] if k < len(times) else None
            c = clube(nome_time, tp) if nome_time else None
            if nome_time and c is None:
                raise SystemExit(f"clube sem regra nos artilheiros da Wikipédia: {nome_time!r} ({tp})")
            saida.append((jog, c, gols))
        return saida
    return []


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    tp = sys.argv[1]
    for x in tabela(tp):
        print(x)
    print(len(tabelas(tp)), "tabelas no trecho;", sum(len(v) for v in resultados(tp).values()), "resultados")
    print(artilheiros(tp))
