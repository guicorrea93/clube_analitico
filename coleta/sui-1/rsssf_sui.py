"""Leitor das páginas de temporada da RSSSF para a Suíça até 1932/33 (zwit1899.html ... zwit33.html).

Cada página tem a 1ª divisão no começo (Serie A, 1st League, Nationalliga) e depois a 2ª (Serie B, Promotion, 2.League),
que fica de fora. Dentro da 1ª divisão:
- títulos de seção ("Group East", "Final group West", "1/2 final", "Final", "1st round :", "(2) Final Round",
  "Poule des \"seconds\"");
- matriz ("Cross-Table :"), com "xxx" na diagonal;
- tabela ("1. FC Zürich   8  8 0 0  64- 9  16");
- jogos com a data na linha de cima: "[Oct 27]" e "FC Zürich\t\t13-0 Blue Stars St-Gallen", às vezes com nota entre
  colchetes ("[Forfait; awd 3-0]", "[abd due to bad weather; Replayed]", "[annuled; awd 0-3](*)"); "FF" e "w/o" = W.O.,
  "n/p" = não disputado.

Uso como biblioteca:
  texto(arq) -> texto sem HTML
  primeira_divisao(texto) -> trecho da 1ª divisão
  jogos(trecho, ano_inicio) -> [{"secao", "data", "m", "v", "gm", "gv", "tipo", "nota", "linha"}]
"""
from __future__ import annotations

import html
import re
from pathlib import Path

MESES = {"jan": 1, "janv": 1, "feb": 2, "fev": 2, "febr": 2, "march": 3, "mar": 3, "april": 4, "apr": 4, "avr": 4,
         "may": 5, "mai": 5, "june": 6, "jun": 6, "juin": 6, "july": 7, "jul": 7, "aug": 8, "sep": 9, "sept": 9,
         "oct": 10, "nov": 11, "dec": 12}
JOGO = re.compile(r"^(?P<m>[A-ZÀ-Þ][^\t]*?[^\s\d])(?:\t+\s*|\s{2,}|\s(?=\d+-\d+\s))"
                  r"(?P<p>\d+-\d+|FF(?:\s+FF)?|w/o|n/p|wo)\s+(?P<v>[^\t]+?)\s*(?:\t.*)?$")
DATA = re.compile(r"^\s*(?:\(\*\)\s*)?\[(?P<d>[^\]]*)\]\.?\s*$")
INICIO = re.compile(r"(?m)^\s*(?:Championship - Nationalliga|Serie A|1st League|Nationalliga)\b.*$")
FIM = re.compile(r"(?m)^\s*(?:\(\d+\)\s*)?(?:Serie B|Serie Promotion|Promotion|Relegation/Promotion|Serie C|1st League"
                 r"|\d\.\s*League)\b")


def texto(arq: Path) -> str:
    b = arq.read_bytes()
    if b[:2] in (b"\xff\xfe", b"\xfe\xff"):   # 1899/00 em UTF-16
        b = b.decode("utf-16").encode("utf-8")
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\xa0", " ")


def primeira_divisao(t: str) -> str:
    """Da 1ª divisão até a próxima divisão. Em 1932/33 começa em "Championship - Nationalliga" (o "Challenge National"
    antes dela é um torneio intermediário, fora do campeonato)."""
    ms = list(INICIO.finditer(t))
    m = next((x for x in ms if "Championship" in x.group(0)), ms[0])
    f = FIM.search(t, m.end())
    return t[m.end():f.start() if f else len(t)]


def data(d: str, ano_ini: int) -> str | None:
    """'[Nov 27 in Zürich]' -> '1898-11-27' (de agosto a dezembro no ano de início, depois no seguinte). Julho é do ano
    seguinte: as temporadas até 1932/33 começam depois de agosto, e os jogos de julho são desempates do fim da temporada
    (SUI1-002: 1918/19, 1925/26, 1931/32, 1932/33)."""
    m = re.match(r"(?:Replay\s+)?([A-Za-zé]+)\.?\s+(\d{1,2})(?:st|nd|rd|th)?\b", d.strip())
    if not m:
        return None
    mes = MESES.get(m.group(1).lower().rstrip("."))
    if not mes:
        return None
    ano = ano_ini if mes >= 8 else ano_ini + 1
    return f"{ano}-{mes:02d}-{int(m.group(2)):02d}"


def limpa_titulo(s: str) -> str:
    """Sem a marca da nota ("(2) Final Round") e sem o complemento entre colchetes ("Final round [winners of ...]")."""
    return re.sub(r"^\(\d+\)\s*", "", re.sub(r"\s*\[[^\]]*\]\s*$", "", s.strip())).rstrip(" :").strip()


def eh_titulo(s: str) -> bool:
    s = limpa_titulo(s)
    if len(s) > 45 or re.search(r"\d+-\d+|\bxxx\b|^\(|^NB|^Att|^Referee|^\[|:\s*\S|is \d{4}|champion\b|bye\b", s, re.I):
        return False
    return bool(re.match(r"^(?:Group|Final|Finals|1/2|Semi|Play|Replay|1st|2nd|First|Second|East|West|Central|North|South"
                         r"|Ost|Zentral|Championship|Round|Decider|Test|New final|Poule|Relegation)", s, re.I))


def jogos(trecho: str, ano_ini: int) -> list[dict]:
    res, secao, dt = [], "", None
    for l in trecho.split("\n"):
        s = l.strip().rstrip(":").strip()
        if not s or set(s) <= set("-= "):
            continue
        m = DATA.match(l)
        if m:
            novo = data(m.group("d"), ano_ini)
            # "[X]": jogos sem data (SUI1-002: os W.O. do Centro em 1918/19); os outros colchetes são autores dos gols
            dt = novo or (None if m.group("d").strip() in ("X", "?") else dt)
            continue
        if re.match(r"^\d+\.\s*\S", s) or re.search(r"\bxxx\b", l):
            continue
        notas = re.findall(r"\[([^\]]*)\]", l)
        nucleo = re.sub(r"\[[^\]]*\]|\(\*\)|\(\d\)", "", l).rstrip()
        m = JOGO.match(nucleo)
        if m and not re.search(r"\d+-\d+|\bxxx\b|\s\d+\s+\d+|^\d", m.group("v")) and "(" not in m.group("m"):
            p = m.group("p").split()[0]
            gm = gv = None
            if re.match(r"\d+-\d+", p):
                gm, gv = map(int, p.split("-"))
            tipo = "jogo" if gm is not None else {"FF": "ff", "w/o": "wo", "wo": "wo", "n/p": "np"}[p]
            res.append({"secao": secao, "data": dt, "m": m.group("m").strip(), "v": m.group("v").strip(),
                        "gm": gm, "gv": gv, "tipo": tipo, "nota": "; ".join(notas), "linha": l})
            continue
        if eh_titulo(s):
            secao = limpa_titulo(s)
            # data no título ("Replay [April 14]", "2nd Replay [April 21]": SUI1-002, 1906/07)
            md = re.search(r"\[([A-Za-zé]+\.?\s+\d{1,2})(?:st|nd|rd|th)?\b", s)
            if md and data(md.group(1), ano_ini):
                dt = data(md.group(1), ano_ini)
    return res
