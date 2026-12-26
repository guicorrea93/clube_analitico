"""Caixas de jogo ("footballbox") e matriz de resultados ("fb r") dos artigos de temporada da Wikipédia em malaio
(data/coleta/mas-1/wikipedia/ms/<ano>.txt, baixados com action=raw: "Liga Super Malaysia <ano>"). Pendências de fonte,
25/12/2026.

- caixas(tp): [{"data", "hora", "m", "v", "gm", "gv", "gols": [[lado, jogador, minuto, acrescimo, tipo]], "estadio",
  "publico"}] das caixas do artigo (nomes do artigo; o importar liga aos do pacote com clubes_mas.clube). 2009 e 2012
  têm as caixas de todos os jogos, com os autores; 2016, 2017, 2024/25 e 2025/26, a maior parte. A data vem em malaio
  ("3 Januari 2009", "16 Ogos 2016"), em inglês sem o ano ("Tuesday 10 January", 2012) ou em {{Start date|2017|1|20}}
  (76 caixas de 2009 não têm data); a hora só no formato "16:45 [[UTC+08:00]]". O nome do jogador é o do artigo dele
  (alvo do link); mesmo assim a ms dá o mesmo jogador com dois nomes às vezes ("Francis Doe" e "Francis Doe Forkey").
  O gol contra ("{{goal|43|o.g.}}") está do lado do clube que ganhou o gol, como no resto do pacote;
- matriz(tp): {(mandante, visitante): (gm, gv)} da tabela "Carta Pusingan"/"Keputusan" com {{fb r |gf= |ga=}} (2011 e
  2012): a linha é o mandante e as colunas seguem a ordem das linhas (a diagonal é "r=null").

Uso: python coleta/mas-1/wiki_ms.py <ano>
"""
from __future__ import annotations

import datetime
import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from clubes_mas import clube  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "mas-1" / "wikipedia" / "ms"
MES = {"januari": 1, "january": 1, "februari": 2, "february": 2, "mac": 3, "march": 3, "april": 4, "mei": 5, "may": 5,
       "jun": 6, "june": 6, "julai": 7, "july": 7, "ogos": 8, "august": 8, "september": 9, "oktober": 10, "october": 10,
       "november": 11, "disember": 12, "december": 12}


def _texto(tp: str) -> str:
    arq = PASTA / f"{tp.replace('/', '-')}.txt"
    return arq.read_text(encoding="utf-8") if arq.exists() else ""


def _campos(corpo: str) -> dict[str, str]:
    """Os campos "| nome = valor" da caixa, sem cortar nos "|" de dentro de {{...}} e [[...]]."""
    partes, nivel, atual, i = [], 0, "", 0
    while i < len(corpo):
        dois = corpo[i:i + 2]
        if dois in ("{{", "[["):
            nivel, atual, i = nivel + 1, atual + dois, i + 2
            continue
        if dois in ("}}", "]]"):
            nivel, atual, i = max(nivel - 1, 0), atual + dois, i + 2
            continue
        if corpo[i] == "|" and nivel == 0:
            partes.append(atual)
            atual = ""
        else:
            atual += corpo[i]
        i += 1
    partes.append(atual)
    saida = {}
    for p in partes:
        k, _, v = p.partition("=")
        if _:
            saida[k.strip().lower()] = v.strip()
    return saida


def _caixas_brutas(t: str) -> list[str]:
    saida = []
    for m in re.finditer(r"(?i)\{\{\s*football ?box(?: collapsible)?\s*", t):
        nivel, j = 1, m.end()
        while j < len(t) and nivel:
            if t.startswith("{{", j):
                nivel, j = nivel + 1, j + 2
            elif t.startswith("}}", j):
                nivel, j = nivel - 1, j + 2
            else:
                j += 1
        saida.append(t[m.end():j - 2])
    return saida


def _limpo(s: str) -> str:
    s = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", s, flags=re.S)
    s = re.sub(r"\{\{\s*flagicon[^}]*\}\}", "", s, flags=re.I)
    s = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", s)
    s = re.sub(r"<[^>]+>|'''?", "", s)
    return re.sub(r"\s+", " ", html.unescape(s)).strip()


def _nome_clube(s: str) -> str:
    """O nome do clube no campo team1/team2: o texto do link, ou o alvo dele quando o texto não é um clube."""
    s = re.sub(r"\{\{\s*flagicon[^}]*\}\}", "", s, flags=re.I)
    s = re.sub(r"(?i)\{\{\s*team(?:-r)?\s*\|([^}|]*)[^}]*\}\}", r"\1", s)   # "{{team-r|Felda United FC}}" (2016)
    m = re.search(r"\[\[([^|\]]*)(?:\|([^\]]*))?\]\]", s)
    if m:
        for x in (m.group(2), m.group(1)):
            if x and clube(_limpo(x)):
                return _limpo(x)
        return _limpo(m.group(2) or m.group(1))
    return _limpo(s)


def _data(s: str, tp: str) -> str | None:
    m = re.search(r"(?i)\{\{\s*start date\s*\|\s*(\d{4})\s*\|\s*(\d{1,2})\s*\|\s*(\d{1,2})", s)   # 2017, 2024/25
    if m:
        return datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3))).isoformat()
    s = _limpo(s)
    m = re.search(r"(\d{1,2})\s+([A-Za-z]+),?\s*(\d{4})?", s)
    if not m or m.group(2).lower() not in MES:
        return None
    mes = MES[m.group(2).lower()]
    ano = int(m.group(3)) if m.group(3) else int(tp[:4]) if "/" not in tp or mes >= 7 else int(tp[:4]) + 1
    try:
        return datetime.date(ano, mes, int(m.group(1))).isoformat()
    except ValueError:
        return None


def _gols(s: str, lado: str) -> list[list] | None:
    """[[lado, jogador, minuto, acrescimo, tipo]] dos gols do campo goals1/goals2; None se algum gol não tem nome."""
    s = re.sub(r"<ref[^>]*/>|<ref[^>]*>.*?</ref>", "", s, flags=re.S)
    s = re.sub(r"(?i)\{\{\s*goal\s*\|\s*(\d+)\s*\}\}\s*\+(\d+)", r"{{goal|\1+\2}}", s)   # "{{goal|90}}+2 Fazrul Hazli" (2009)
    saida = []
    for seg in re.split(r"(?i)<br\s*/?>|\n", s):
        mins = re.findall(r"(?i)\{\{\s*goal\s*\|([^}]*)\}\}", seg)
        if not mins:
            continue
        # o nome é o do artigo do jogador (o alvo do link), e não o texto, que muda de jogo para jogo ("[[Jean-Emmanuel
        # Effa Owona|Effa Owona]]" e "[[Jean-Emmanuel Effa Owona]]", 2012); sem link, o texto
        link = re.search(r"\[\[([^|\]]+)(?:\|[^\]]*)?\]\]", seg)
        nome = _limpo(link.group(1)) if link else _limpo(re.sub(r"(?i)\{\{\s*goal\s*\|[^}]*\}\}", " ", seg))
        nome = re.sub(r"\s*\((?:pen|penalti|o\.?g\.?|g\.?s\.?)\.?\)\s*", " ", nome, flags=re.I).strip(" ,;-")
        nome = re.sub(r"\s*\([^)]*\)$", "", nome).strip()   # "Michael Baird (footballer)"
        if not nome:
            return None
        for x in mins:
            p = [q.strip() for q in x.split("|")]
            # "{{goal|4}}", "{{goal|45+2}}", "{{goal|79|pen.}}", "{{goal|43|o.g.}}", "{{goal|12|pen.|30}}" (dois gols)
            i = 0
            while i < len(p):
                mm = re.fullmatch(r"(\d+)(?:\s*\+\s*(\d+))?'?", p[i])
                if not mm:
                    i += 1
                    continue
                tipo = "normal"
                if i + 1 < len(p) and not re.fullmatch(r"\d+(?:\s*\+\s*\d+)?'?", p[i + 1]):
                    marca = p[i + 1].lower()
                    tipo = "penalti" if marca.startswith("pen") else "contra" if marca.startswith("o") else "normal"
                saida.append([lado, nome, int(mm.group(1)), int(mm.group(2)) if mm.group(2) else None, tipo])
                i += 1
    return saida


def caixas(tp: str) -> list[dict]:
    saida = []
    for corpo in _caixas_brutas(_texto(tp)):
        c = _campos(corpo)
        pl = re.match(r"\s*(\d+)\s*(?:&ndash;|–|-)\s*(\d+)", html.unescape(c.get("score", "")).replace("&ndash;", "–"))
        if not pl or not c.get("team1") or not c.get("team2"):
            continue
        hora = re.match(r"\s*(\d{1,2}):(\d{2})\s*\(?\[\[UTC\+0?8", c.get("time", ""))
        # o espaço entre os grupos de dígitos sai antes do corte no 1º espaço: "30, 000" (2009) dava 30 (RC5-323)
        pub = re.sub(r"\D", "", re.sub(r"(?<=[\d,.])\s+(?=\d)", "", _limpo(c.get("attendance", ""))).split(" ")[0]) \
            if c.get("attendance") else ""
        g1, g2 = _gols(c.get("goals1", ""), "m"), _gols(c.get("goals2", ""), "v")
        saida.append({"data": _data(c.get("date", ""), tp), "hora": f"{int(hora.group(1)):02d}:{hora.group(2)}" if hora else None,
                      "m": _nome_clube(c["team1"]), "v": _nome_clube(c["team2"]), "gm": int(pl.group(1)),
                      "gv": int(pl.group(2)), "gols": None if g1 is None or g2 is None else g1 + g2,
                      "estadio": _limpo(c.get("stadium", "")).split(",")[0].strip() or None,
                      "publico": int(pub) if pub else None, "obs_placar": _limpo(c.get("score", ""))[len(pl.group(0)):].strip()})
    return saida


def matriz(tp: str) -> dict[tuple[str, str], tuple[int, int]]:
    t = _texto(tp)
    linhas = re.findall(r'\|style="text-align:left;"\|\{\{flagicon\|[^}]*\}\}\s*(\[\[[^\]]*\]\])\s*\n((?:<!--[^>]*-->\s*\{\{fb r[^}]*\}\}\s*\n?)+)', t)
    nomes = [clube(_nome_clube(n), tp) for n, _ in linhas]
    saida = {}
    for i, (n, corpo) in enumerate(linhas):
        cels = re.findall(r"\{\{fb r\s*\|([^}]*)\}\}", corpo)
        if len(cels) != len(linhas) or "null" not in cels[i]:
            raise SystemExit(f"matriz ms {tp}: a linha {i + 1} ({n}) não tem a diagonal no lugar")
        for k, cel in enumerate(cels):
            m = re.search(r"gf\s*=\s*(\d+)\s*\|\s*ga\s*=\s*(\d+)", cel)
            if m and k != i:
                saida[(nomes[i], nomes[k])] = (int(m.group(1)), int(m.group(2)))
    return saida


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    cx = caixas(sys.argv[1])
    for x in cx[:5]:
        print(x)
    print(len(cx), "caixas;", sum(1 for x in cx if x["gols"] is not None and len(x["gols"]) == x["gm"] + x["gv"]), "com os gols "
          "somando o placar;", len(matriz(sys.argv[1])), "células na matriz")
