"""Leitor das páginas de temporada da RSSSF para a Tchéquia (tablest/tsjeYY.html e tsjeYYYY.html).

A página traz a tabela final ("Final Table:"; desde 2022/23 uma por fase: "Regular Stage", "Skupina o Titul",
"Skupina o Záchranu") e os jogos rodada a rodada:

    Round 1
    [Aug 14]
    Sparta       5-1 Brno
    Plzen        0-2 Slavia

com os nomes curtos dos clubes. Nas páginas mais recentes vêm também a Copa e as divisões de baixo, depois da liga; a
leitura para na primeira seção que não é da 1ª divisão.

Uso como biblioteca:
  texto(arq) -> texto sem HTML
  jogos(texto, ano) -> [{"rodada", "data" (AAAA-MM-DD ou None), "m", "v", "gm", "gv", "resto"}]
  jogos(texto, ano, dois_dias=True) -> idem, com "intervalo" ((1º dia, último dia) ou None) e "bloco" (D-228)
  intervalo_de(texto, ano) -> (1º dia, último dia) do intervalo "[Nov 20,21]", "[Jul 31, Aug 1]"... ou None
  tabelas(texto) -> [[linha da tabela, ...], ...] (uma lista por "Final Table")
"""
from __future__ import annotations

import html
import re
import sys
from datetime import date
from pathlib import Path

sys.path.append(str(Path(__file__).resolve().parent.parent / "gre-1"))   # leitor de tabela do grego, sem passar na frente dos módulos daqui
from rsssf_gre import tabela  # noqa: E402

MESES = {m: i for i, m in enumerate(["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"], 1)}
JOGO = re.compile(r"^(\S.*?)\s+(\d+)-(\d+)\s+(\S.*?)\s*(\[.*\]|\(.*\))?\s*$")
# o formato de algumas temporadas (1995/96): "OLOMOUC - SLAVIA            2:1 (1:0)"
JOGO2 = re.compile(r"^(\S.*?)\s+-\s+(\S.*?)\s{2,}(\d+):(\d+)\s*(\(.*\))?\s*$")
FIM_LIGA = re.compile(r"(?i)^\s*(cup|pohár|národní liga|2\. liga|druhá liga|čfl|msfl|second level|topscorers?|top scorers)\b")


def texto(arq: Path) -> str:
    b = arq.read_bytes()
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("latin-1")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "")


NOMES_MES = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november",
             "december"]


def mes_de(palavra: str) -> int | None:
    """Número do mês pela palavra inteira: a abreviação de 3 letras, "Sept" ou o nome completo (inglês)."""
    p = palavra.lower()
    for i, n in enumerate(NOMES_MES, 1):
        if p in (n, n[:3]) or (i == 9 and p == "sept"):
            return i
    return None


def data_valida(a: int, m: int, d: int) -> str | None:
    try:
        return date(a, m, d).isoformat()
    except ValueError:
        return None


# intervalo de datas entre colchetes (D-228): "[Nov 20,21]", "[Mar 11-12]", "[Mar 25,26,28]", "[Jul 31, Aug 1]",
# "[Nov 29-Dec 1]", "[Aug 30,31, Sep 1]"
INTERVALO = re.compile(r"\[([A-Za-z]+)\.?\s*(\d{1,2})((?:\s*(?:[-,]|and)\s*(?:[A-Za-z]+\.?\s*)?\d{1,2})+)\s*\]")


def intervalo_de(s: str, ano: int) -> tuple[str, str] | None:
    """(1º dia, último dia) do primeiro intervalo entre colchetes em `s` (D-228). O ano é o da temporada (`ano`) de julho
    em diante e o seguinte antes de julho, como nas datas simples. None se não houver intervalo, se uma palavra não for mês
    ou se um dia não existir."""
    m = INTERVALO.search(s)
    if not m or not mes_de(m.group(1)):
        return None
    m1 = m2 = mes_de(m.group(1))
    dias = re.findall(r"(?:([A-Za-z]+)\.?\s*)?(\d{1,2})", m.group(3))
    for palavra, _ in dias:
        if palavra and palavra.lower() != "and":
            if not mes_de(palavra):
                return None
            m2 = mes_de(palavra)
    d1 = data_valida(ano + (1 if m1 < 7 else 0), m1, int(m.group(2)))
    d2 = data_valida(ano + (1 if m2 < 7 else 0), m2, int(dias[-1][1]))
    return (d1, d2) if d1 and d2 and d1 < d2 else None


def dias_intervalo(iv: tuple[str, str]) -> str:
    """"20 e 21/11"; se atravessa o mês, "30/11 e 01/12"."""
    d1, d2 = date.fromisoformat(iv[0]), date.fromisoformat(iv[1])
    if (d1.year, d1.month) == (d2.year, d2.month):
        return f"{d1.day} e {d2.day}/{d2.month:02d}"
    return f"{d1.day:02d}/{d1.month:02d} e {d2.day:02d}/{d2.month:02d}"


def texto_intervalo(iv: tuple[str, str]) -> str:
    """Observação do jogo sem data (D-228): "data entre 20 e 21/11 (a página dá só o intervalo)"; se atravessa o mês,
    "data entre 30/11 e 01/12 (a página dá só o intervalo)"."""
    return f"data entre {dias_intervalo(iv)} (a página dá só o intervalo)"


def jogos(t: str, ano: int, dois_dias: bool = False) -> list[dict]:
    """Com `dois_dias` (RC5-129; D-228), o cabeçalho de intervalo de datas é lido, em qualquer das formas de
    `intervalo_de`, solto ("[Nov 20,21]") ou na linha da rodada ("Round 3 [Oct 2-4]"): os jogos dele ficam sem data e com o
    "intervalo" (1º dia, último dia); cada jogo leva também o "bloco" (o número do cabeçalho, para juntar os jogos do mesmo
    intervalo). O intervalo solto tem de começar na margem (a linha de autores dos gols vem recuada: "[Jun 19, 42]" é o Jun
    que marcou). Sem `dois_dias` (o padrão, que os importadores de aut, cro, cyp, hun, sui, swe e tch usam), o cabeçalho é
    ignorado como antes e a data do bloco anterior continua valendo."""
    res, rodada, data = [], None, None
    intervalo = None
    bloco = 0
    em_rodadas = False
    for l in t.split("\n"):
        s = l.strip()
        if not s:
            continue
        m = re.match(r"(?i)^round\s+(\d+)\b", s)
        if m:
            rodada, data, em_rodadas, intervalo = int(m.group(1)), None, True, None
            bloco += 1
            if dois_dias:
                intervalo = intervalo_de(s[m.end():], ano)
            continue
        if em_rodadas and FIM_LIGA.match(s):
            break
        if dois_dias and em_rodadas and not l[:1].isspace() and INTERVALO.fullmatch(s):
            iv = intervalo_de(s, ano)
            if iv:
                data, intervalo = None, iv
                bloco += 1
                continue
        # "[Sep 26]", "[Sept. 26]", "[September 26]"; a palavra tem de ser o nome do mês (RC5-041: "[Janda 82]" é o autor
        # de um gol, não "Jan 82") e a data tem de existir
        m = re.match(r"^\[([A-Za-z]+)\.?\s+(\d{1,2})\]$", s)
        if m and em_rodadas and mes_de(m.group(1)):
            mes = mes_de(m.group(1))
            data = data_valida(ano + (1 if mes < 7 else 0), mes, int(m.group(2)))
            intervalo = None
            bloco += 1
            continue
        if not em_rodadas or rodada is None:
            continue
        if res and l.startswith(" ") and (s.startswith("[") or (res[-1].get("gols_txt") and not res[-1]["gols_txt"].endswith("]"))):
            res[-1]["gols_txt"] = (res[-1].get("gols_txt", "") + " " + s).strip()   # autores dos gols do jogo de cima
            continue
        m = JOGO.match(l)
        if m and not re.match(r"^\s*\d+\.", l):
            res.append({"rodada": rodada, "data": data, "m": m.group(1).strip(), "v": m.group(4).strip(),
                        "gm": int(m.group(2)), "gv": int(m.group(3)), "resto": (m.group(5) or "").strip()})
            if dois_dias:
                res[-1]["intervalo"], res[-1]["bloco"] = intervalo, bloco
            continue
        m = JOGO2.match(l)
        if m and not re.match(r"^\s*\d+\.", l):
            res.append({"rodada": rodada, "data": data, "m": m.group(1).strip(), "v": m.group(2).strip(),
                        "gm": int(m.group(3)), "gv": int(m.group(4)), "resto": (m.group(5) or "").strip()})
            if dois_dias:
                res[-1]["intervalo"], res[-1]["bloco"] = intervalo, bloco
    return res


def autores(txt: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[P.Horvath 45pen, T.Janotka 80og; P.Sultes 64, T.Janotka 79]" -> (gols do mandante, gols do visitante), cada gol
    (jogador, minuto, acréscimo, tipo); o que vem antes do ";" é do mandante. Sem ";", é de quem marcou (o outro lado fez 0).
    None se a conta não fecha com o placar."""
    corpo = re.sub(r"^\[|\]$", "", txt.strip()).strip()
    lados = [x.strip() for x in corpo.split(";")]
    if len(lados) == 1:
        if gm and gv:
            return None
        lados = [lados[0], ""] if gm else ["", lados[0]]
    if len(lados) != 2:
        return None
    res = []
    for lado in lados:
        gols, nome = [], None
        for tok in [x.strip() for x in lado.split(",") if x.strip()]:
            m = re.match(r"^(.*?)\s*(\d+)(?:\+(\d*))?\s*(pen|p|og|o\.g\.)?\.?$", tok, re.I)
            if not m:   # jogador sem minuto ("J. Svach")
                if not re.match(r"^[^\d\[\]]+$", tok):
                    return None
                gols.append((tok.strip(), None, None, "normal"))
                continue
            if m.group(1):
                nome = m.group(1).strip()
            if not nome:
                return None
            tipo = {"pen": "penalti", "p": "penalti", "og": "contra", "o.g.": "contra"}.get((m.group(4) or "").lower(), "normal")
            gols.append((nome, int(m.group(2)), int(m.group(3)) if m.group(3) else None, tipo))
        res.append(gols)
    if (len(res[0]), len(res[1])) != (gm, gv):
        return None
    return res[0], res[1]


LINHA_TAB = re.compile(r"^\s*(\d+)\.\s*((?:\d\.\s*)?[^\W\d].*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)(.*)$")


def tabelas(t: str) -> list[list[dict]]:
    """Uma lista por tabela ("Final Table:" ou só "Table:"). Linha "J V E D GP-GC Pts"; o nome pode começar com número
    ("13.1. FK Příbram")."""
    partes = re.split(r"(?im)^\s*(?:final\s+)?table\s*:?\s*$", t)
    res = []
    for p in partes[1:]:
        linhas = []
        for l in p.split("\n"):
            m = LINHA_TAB.match(l)
            if not m:
                if linhas and l.strip() and not re.match(r"^\s*[-=\s]+$", l) and not l.startswith(" "):
                    break   # acabou a tabela
                continue
            pos, nome, j, v, e, d, gp, gc, pts, resto = m.groups()
            if linhas and int(pos) < linhas[-1]["posicao"]:
                break
            linhas.append({"posicao": int(pos), "nome": nome.strip(), "jogos": int(j), "vitorias": int(v), "empates": int(e),
                           "derrotas": int(d), "gols_pro": int(gp), "gols_contra": int(gc), "pontos": int(pts),
                           "resto": resto.strip()})
        if linhas:
            res.append(linhas)
    return res
