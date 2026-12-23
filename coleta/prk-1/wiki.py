"""Tabelas, matriz de resultados e caixas de jogo dos artigos de temporada da Wikipédia em inglês
(data/coleta/prk-1/wikipedia/temporadas/<artigo>.txt: "1995.txt", "2013.txt", "2017-18.txt"), pelos módulos
"{{#invoke:sports table" e "{{#invoke:sports results" e pelas predefinições "{{Footballbox}}", "{{Football box}}" e
"{{Football box collapsible}}". De 1985 a 2006 (menos 1995) os artigos são esboços que só dão o campeão.

- tabela(tp, secao=None): [{"pos", "clube", "nome", "artigo", "jogos", "v", "e", "d", "gp", "gc", "ajuste"}] do primeiro
  "sports table" do artigo (ou do que tem "section=<secao>", em 2012 "Group A" e "Group B"), na ordem do "team_order" ou
  dos "team1=", "team2="...; gols "–" (desconhecidos, 2014) ficam None;
- resultados(tp): {(mandante, visitante): (gm, gv)} da matriz "sports results" (só 2017/18);
- caixas(tp): os jogos das caixas, na ordem do artigo: {"secao" (o título "===...===" mais perto), "data" (ISO, ou None
  quando o dia não é conhecido: "? October 2012", "Unknown"), "mandante", "visitante", "gm", "gv" (None no "?–?"),
  "vencedor" (o "(won)" de 2013), "gols1", "gols2" (o texto dos autores), "rodada" (o "round=")}.

Uso: python coleta/prk-1/wiki.py <temporada>
"""
from __future__ import annotations

import re
import sys
from datetime import date
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_prk import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "prk-1" / "wikipedia" / "temporadas"
MESES = {m: i for i, m in enumerate(["january", "february", "march", "april", "may", "june", "july", "august",
                                      "september", "october", "november", "december"], 1)}


def _texto(tp: str) -> str:
    arq = PASTA / f"{tp.replace('/', '-')}.txt"
    return arq.read_text(encoding="utf-8") if arq.exists() else ""


def _bloco(t: str, inicio_rx: str, inicio: int = 0) -> tuple[str, int]:
    """O bloco "{{...}}" que começa no primeiro casamento de inicio_rx depois de `inicio`: (bloco, posição)."""
    m = re.compile(inicio_rx, re.I).search(t, inicio)
    if not m:
        return "", -1
    i = m.start()
    nivel, j = 0, i
    while j < len(t):
        if t.startswith("{{", j):
            nivel, j = nivel + 1, j + 2
        elif t.startswith("}}", j):
            nivel, j = nivel - 1, j + 2
            if nivel == 0:
                return t[i:j], i
        else:
            j += 1
    return t[i:], i


def _limpa(v: str) -> str:
    nome = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", v)
    nome = re.sub(r"\{\{(?:nowrap|nobr)\|([^}]*)\}\}", r"\1", nome, flags=re.I)
    return re.sub(r"<[^>]*>|\{\{[^}]*\}\}|'''?", "", nome).strip()


def _clube(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra na Wikipédia: {nome!r} ({tp}; acrescente em clubes_prk.REGRAS)")
    return c


def _nomes(b: str, tp: str) -> dict[str, tuple[str, str, str]]:
    saida = {}
    for cod, v in re.findall(r"\|\s*name_([^\s=|]+)\s*=\s*((?:\[\[[^\]]*\]\]|\{\{[^}]*\}\}|[^|\n])*)", b):
        nome = _limpa(v)
        art = re.search(r"\[\[([^|\]]*)", v)
        saida[cod] = (_clube(nome, tp), nome, art.group(1).strip() if art else "")
    return saida


def tabela(tp: str, secao: str | None = None) -> list[dict]:
    t, inicio = _texto(tp), 0
    while True:
        b, pos = _bloco(t, r"\{\{#invoke:sports table", inicio)
        if not b:
            return []
        inicio = pos + len(b)
        sec = re.search(r"\|\s*section\s*=\s*([^\n|]*)", b)
        if secao is None or (sec and sec.group(1).strip() == secao):
            return _tabela(b, tp)


def _tabela(b: str, tp: str) -> list[dict]:
    nomes = _nomes(b, tp)
    m = re.search(r"\|\s*team_order\s*=\s*([^\n|]*)", b)
    ordem = [x.strip() for x in m.group(1).split(",")] if m else \
        [c for _, c in sorted((int(n), c) for n, c in re.findall(r"\|\s*team(\d+)\s*=\s*([^\s|]+)", b))]

    def num(campo: str, cod: str) -> int | None:
        x = re.search(rf"\|\s*{campo}_{re.escape(cod)}\s*=\s*([+-]?\d+)", b)
        return int(x.group(1)) if x else None

    saida = []
    for i, cod in enumerate(ordem, 1):
        if cod not in nomes:
            continue
        v, e, d = (num(c, cod) or 0 for c in ("win", "draw", "loss"))
        saida.append({"pos": i, "clube": nomes[cod][0], "nome": nomes[cod][1], "artigo": nomes[cod][2],
                      "jogos": v + e + d, "v": v, "e": e, "d": d, "gp": num("gf", cod), "gc": num("ga", cod),
                      "ajuste": num("adjust_points", cod) or 0})
    return saida


def resultados(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    t = _texto(tp)
    b, _ = _bloco(t, r"\{\{#invoke:sports results")
    if not b:
        return {}
    nomes = {}
    for cod, v in re.findall(r"\|\s*name_([^\s=|]+)\s*=\s*((?:\[\[[^\]]*\]\]|[^|\n])*)", b):
        nomes[cod] = _clube(_limpa(v), tp)
    saida = {}
    for a, c, gm, gv in re.findall(r"\|\s*match_([^\s_=|]+)_([^\s_=|]+)\s*=\s*(\d+)\s*[–-]\s*(\d+)", b):
        if a in nomes and c in nomes:
            saida[(nomes[a], nomes[c])] = (int(gm), int(gv))
    return saida


def _data(s: str, tp: str) -> str | None:
    s = _limpa(s)
    m = re.fullmatch(r"(\d{1,2})\s+([A-Za-z]+)\s+(\d{4})", s)
    if m and m.group(2).lower() in MESES:
        return date(int(m.group(3)), MESES[m.group(2).lower()], int(m.group(1))).isoformat()
    return None


def caixas(tp: str) -> list[dict]:
    t, saida, inicio = _texto(tp), [], 0
    secoes = [(m.start(), m.group(2).strip()) for m in re.finditer(r"^(={2,5})\s*([^=\n]+?)\s*\1\s*$", t, re.M)]
    while True:
        b, pos = _bloco(t, r"\{\{\s*(?:Football box collapsible|Footballbox|Football box)\s*(?=[\n|])", inicio)
        if not b:
            return saida
        inicio = pos + len(b)

        def campo(k: str) -> str:
            x = re.search(r"\|\s*" + k + r"\s*=\s*(.*?)(?=\n\s*\||\|\s*[a-z_0-9]+\s*=|\n?\}\}$)", b, re.S)
            return x.group(1).strip() if x else ""

        n1, n2 = _limpa(campo("team1")), _limpa(campo("team2"))
        ganhou = None
        for n in (n1, n2):
            if re.search(r"\(won\)", n):
                ganhou = n
        n1, n2 = (re.sub(r"\s*\(won\)\s*", "", n).strip() for n in (n1, n2))
        if ganhou:
            ganhou = _clube(re.sub(r"\s*\(won\)\s*", "", ganhou), tp)
        placar = re.match(r"\s*(\d+)\s*[–-]\s*(\d+)", _limpa(campo("score")))
        secao = ""
        for p, s in secoes:
            if p < pos:
                secao = s
        saida.append({"secao": secao, "data": _data(campo("date"), tp), "data_texto": _limpa(campo("date")),
                      "mandante": _clube(n1, tp), "visitante": _clube(n2, tp),
                      "gm": int(placar.group(1)) if placar else None, "gv": int(placar.group(2)) if placar else None,
                      "vencedor": ganhou, "gols1": campo("goals1"), "gols2": campo("goals2"),
                      "rodada": _limpa(campo("round"))})


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    tp = sys.argv[1]
    for x in tabela(tp, sys.argv[2] if len(sys.argv) > 2 else None):
        print(x)
    print(len(resultados(tp)), "resultados")
    for c in caixas(tp):
        print(c["secao"], "|", c["data"], c["data_texto"], "|", c["mandante"], c["gm"], c["gv"], c["visitante"], c["vencedor"],
              "|", c["gols1"][:60].replace("\n", " "), "//", c["gols2"][:60].replace("\n", " "))
