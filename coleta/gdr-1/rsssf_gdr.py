"""Leitor das páginas da RSSSF de cada temporada da Alemanha Oriental (tablesd/ddr50.html ... ddr91.html).

Só a primeira seção (a Oberliga): "ROUND N", linha de data ("28/ 8/1971") e linhas de jogo
("1. FC Lokomotive Leipzig   2:0 FC Vorwärts Frankfurt/Oder", com nota entre colchetes às vezes), até a "FINAL TABLE"
(" 1. 1. FC Magdeburg ....... 38   26   17 -  4 -  5   48: 23 +25"). Depois vêm a DDR-Liga e a copa, que ficam de fora.

Uso: ler(arq) -> {"jogos": [{rodada, data, nm, nv, gm, gv, nota}], "tabela": [{posicao, nome, pontos, jogos, vitorias,
empates, derrotas, gols_pro, gols_contra, resto}], "notas": [...]}.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

# placar "2:0"; jogo dado fora de campo: "X:0" ou "0-X" (vitória para o lado do X, gols 0:0)
JOGO = re.compile(r"^(\S.*?)\s{2,}(\d+|X)\s*[:-]\s*(\d+|X)\s*((?:1\.\s*)?[^\s\d:].*?)\s*(\[.*?\]?)?\s*$")
JOGO_1ESPACO = re.compile(r"^(\S.*?)\s(\d+|X)\s*[:-]\s*(\d+|X)\s*((?:1\.\s*)?[^\s\d:].*?)\s*(\[.*?\]?)?\s*$")
# data da rodada (GDR1-001): "28/ 8/1971", e as variações da RSSSF: espaço antes da barra ("28 /9/1952"), ponto
# ("29.11/1964", "18. 4/1971"), ano com 2 dígitos ("29/10/50"), texto depois ("5/ 3/1961 - Neutral Grounds",
# "2/11/1990,", "3/12/1950  14:30", "28/8/1949; Halle")
DATA = re.compile(r"^\s*(\d{1,2})\s*[/.]\s*(\d{1,2})\s*[/.]\s*(\d{2,5})(?:\s*$|\s*[-,;].*$|\s+\d{1,2}:\d{2}.*$|\s+[A-ZÄÖÜ].*$)")
# data com o ano truncado ou errado na página: (página, linha) -> data
DATA_CORRIGE = {
    ("ddr48", "20/6/948 - Cottbus"): "1948-06-20", ("ddr49", "8/5/1948 - Planitz"): "1949-05-08",
    ("ddr52", "23/12/195"): "1951-12-23", ("ddr52", "16/ 3/195"): "1952-03-16", ("ddr58", "16/11/19583"): "1958-11-16",
    ("ddr77", "12/ 3/19"): "1977-03-12",
}


def data_linha(pagina: str, s: str) -> str | None:
    """Data de uma linha de data (DATA casada); ano de 2 dígitos = 19xx; ano truncado só por DATA_CORRIGE."""
    if (pagina, s) in DATA_CORRIGE:
        return DATA_CORRIGE[(pagina, s)]
    m = DATA.match(s)
    ano = m.group(3)
    if len(ano) == 2 and ano != "19":
        ano = f"19{ano}"
    if len(ano) != 4:
        raise SystemExit(f"{pagina}: data com o ano truncado, sem correção em DATA_CORRIGE: {s!r}")
    return f"{ano}-{int(m.group(2)):02d}-{int(m.group(1)):02d}"
LINHA = re.compile(r"^\s*(\d+)?\.?\s+(\S.*?)\s*\.{2,}\s*(-?\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s*-\s*(\d+)\s+(\d+)\s*:\s*(\d+)(.*)$")


def texto(arq: Path) -> str:
    return html.unescape(re.sub(r"<[^>]+>", "", arq.read_bytes().decode("latin-1"))).replace("\r", "")


def ler(arq: Path) -> dict:
    jogos, tabela, notas = [], [], []
    rodada = data = None
    estado = "antes"
    for l in texto(arq).split("\n"):
        s = l.strip()
        if estado == "antes":
            if re.search(r"(?i)OBERLIGA", s):
                estado = "jogos"
            continue
        if estado == "jogos":
            # cabeçalhos fora do padrão (RC5-043): "20.ROUND" (ddr53, ddr74), "5ROUND 15" (ddr65), "EOUND 18" (ddr69) e o
            # "ROUND 19" repetido (ddr78): o bloco anterior, com o mesmo número, era o da rodada que falta (18)
            m = (re.match(r"(?i)^\d*[RE]OUND\s+(\d+)\s*$", s) or re.match(r"(?i)^(\d+)\.\s*ROUND\s*$", s)
                 or re.match(r"(?i)^ROUND\s+(\d+)", s))
            if m:
                n = int(m.group(1))
                if rodada is not None and n == rodada and n - 1 not in {j["rodada"] for j in jogos}:
                    for j in jogos:
                        if j["rodada"] == n:
                            j["rodada"] = n - 1
                rodada = n
                data = None   # rodada sem linha de data fica sem data, nunca com a da anterior (GDR1-001)
                continue
            if DATA.match(s) or (arq.stem, s) in DATA_CORRIGE:
                data = data_linha(arq.stem, s)
                continue
            if re.search(r"(?i)FINAL TABLE", s):
                estado = "tabela"
                continue
            m = JOGO.match(s) or JOGO_1ESPACO.match(s)
            if m and re.search(r"\s-\s|\[", m.group(1)):   # "A  -  B [abandoned ...]": jogo sem placar, vira nota
                m = None
            if m and rodada is not None:
                dado = "X" in (m.group(2), m.group(3))
                jogos.append({"rodada": rodada, "data": data, "nm": m.group(1).strip(), "nv": re.sub(r"\s*\[.*$", "", m.group(4)).strip(),
                              "gm": 0 if dado else int(m.group(2)), "gv": 0 if dado else int(m.group(3)),
                              "vencedor": ("m" if m.group(2) == "X" else "v") if dado else None,
                              "nota": (m.group(5) or "").strip("[] ")})
            elif s and rodada is not None and not re.match(r"^[-=*]+$", s):
                notas.append(s)
            continue
        if estado == "tabela":
            m = LINHA.match(l)
            if m:
                tabela.append({"posicao": int(m.group(1)) if m.group(1) else None, "nome": m.group(2).strip(),
                               "pontos": int(m.group(3)), "jogos": int(m.group(4)), "vitorias": int(m.group(5)),
                               "empates": int(m.group(6)), "derrotas": int(m.group(7)), "gols_pro": int(m.group(8)),
                               "gols_contra": int(m.group(9)), "resto": m.group(10).strip()})
                continue
            if tabela and (re.search(r"(?i)TOP-?SCORERS|DDR-LIGA|LIGA|POKAL|CUP", s) and not s.startswith("-")):
                break
            if s and tabela and not s.startswith("-"):
                notas.append(s)
    return {"jogos": jogos, "tabela": tabela, "notas": notas}
