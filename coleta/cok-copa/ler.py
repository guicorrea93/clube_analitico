"""Leitor da Cook Islands Cup (o Knock-Out Tournament de Rarotonga) nas páginas da RSSSF (data/coleta/cok-copa/rsssf/).

- Lista de campeões (cookcuphist): o campeão de cada ano e a final quando a lista a tem ("bt" = só o vencedor; "abd 6-2" =
  a primeira final abandonada e a repetição).
- Páginas de temporada: o mata-mata em trechos fixos (TRECHOS: linhas do texto de texto(), contadas a partir de 1).
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RSSSF = AQUI.parent.parent / "data" / "coleta" / "cok-copa" / "rsssf"
MESES = {m: k for k, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}

# ano da lista -> (página, [(linha inicial, linha final)] inclusive)
TRECHOS: dict[int, tuple[str, list[tuple[int, int]]]] = {
    1984: ("cook84", [(33, 34)]), 1998: ("cook99", [(51, 56)]), 1999: ("cook00", [(20, 21)]), 2002: ("cook03", [(69, 70)]),
    2003: ("cook04", [(28, 29)]), 2006: ("cook06a", [(82, 90)]), 2007: ("cook07", [(58, 59)]), 2009: ("cook09", [(89, 90)]),
    2010: ("cook2010", [(154, 166)]), 2011: ("cook2011", [(148, 160)]), 2012: ("cook2012", [(155, 160)]),
    2013: ("cook2013", [(162, 173)]), 2014: ("cook2014", [(166, 171)]), 2015: ("cook2015", [(163, 174)]),
    2016: ("cook2016", [(164, 178)]), 2017: ("cook2017", [(162, 173)]), 2018: ("cook2018", [(194, 210)]),
    2019: ("cook2019", [(144, 159)]), 2020: ("cook2020", [(138, 151)]), 2021: ("cook2021", [(147, 161)]),
    2022: ("cook2022", [(108, 121)]), 2023: ("cook2023", [(147, 157)]), 2024: ("cook2024", [(145, 156)]),
    2025: ("cook2025", [(143, 154)]), 2026: ("cook2026", [(150, 161)]),
}
ANO_DATA = {1999: 2000}   # a edição de 1999 ("officially 1999 edition") teve a final em 29/01/2000
TROCA = {("cook84", 33): "Final", ("cook07", 58): "Final"}   # títulos "Cup Final 1984", "Cup Final"

R1, QF, SF, FI = "1ª fase", "Quartas de final", "Semifinal", "Final"
TITULOS = [(r"^Round 1\b", R1), (r"^Quarterfinals?", QF), (r"^Semifinals?", SF), (r"^(Cup )?Final\b", FI)]


def texto(arq: Path) -> list[str]:
    t = arq.read_bytes().decode("latin-1")
    t = re.sub(r"<[^>]+>", "", t)
    for a, b in (("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">"), ("&nbsp;", " "), ("&quot;", '"')):
        t = t.replace(a, b)
    return [l.expandtabs(8).rstrip() for l in t.replace("\r", "").split("\n")]


@dataclass
class Jogo:
    ano: int
    pagina: str
    linha: int
    fase: str
    data: str | None
    nome_m: str
    nome_v: str
    res: str
    nota: str = ""
    gols_texto: str = ""
    estadio: str = ""
    cidade: str = ""
    mandante: str = ""
    visitante: str = ""
    gm: int | None = None
    gv: int | None = None
    pen_m: int | None = None
    pen_v: int | None = None
    especial: str = ""
    vencedor: str | None = None
    obs: list[str] = field(default_factory=list)


_DATA = re.compile(r"\[(" + "|".join(MESES) + r")[a-z]*\.? (\d{1,2})(?=\]|;|,(?!\d))(?:,\s*(\d{4}))?([^\]]*)\]?")
_JOGO = re.compile(r"^(?P<a>[A-Z][^\[\]]*?\S)\s+(?P<r>\d{1,2}\s*-\s*\d{1,2}|bt|lt|drw|abd|bye)"
                   r"(?:\s+(?P<b>[A-Z][^\[\]]*?))?(?:\s*(?P<n>\[.*))?\s*$")


def _local(resto: str) -> tuple[str, str]:
    est, cid = "", ""
    for p in re.split(r";|,\s+", resto):
        p = p.strip()
        if re.match(r"cifa\b", p, re.I):
            est = "CIFA Complex"
        elif re.match(r"matavera$", p, re.I) and not cid:
            cid = "Matavera"
    if est and not cid:
        cid = "Matavera"
    if not est and re.search(r"matavera", resto, re.I):
        cid = "Matavera"
    return est, cid


def ler(ano: int) -> list[Jogo]:
    pagina, trechos = TRECHOS[ano]
    ls = texto(RSSSF / f"{pagina}.html")
    jogos: list[Jogo] = []
    fase, data, local = "", None, ("", "")
    ult: Jogo | None = None
    for ini, fim in trechos:
        k = ini
        while k <= fim:
            n = k
            s = TROCA.get((pagina, k), ls[k - 1]).strip()
            k += 1
            if not s:
                continue
            nt = next((f for rx, f in TITULOS if re.match(rx, s)), None)
            if nt:
                fase, data, local = nt, None, ("", "")
            m = _DATA.search(s) if (nt or s.startswith("[")) else None
            if m:
                a = int(m[3]) if m[3] else ANO_DATA.get(ano, ano)
                data = f"{a:04d}-{MESES[m[1]]:02d}-{int(m[2]):02d}"
                local = _local(m[4])
                continue
            if nt:
                continue
            if s.startswith("[") and ult is not None:
                txt = s.strip("[ ")
                while "]" not in s and k <= fim and ls[k - 1].strip():
                    s = ls[k - 1].strip()
                    txt += " " + s
                    k += 1
                ult.gols_texto = (ult.gols_texto + " " + txt.rstrip("] ")).strip()
                continue
            if ult is not None and ult.nota.count("[") > ult.nota.count("]") and s.endswith("]") and not _JOGO.match(s):
                ult.nota += " " + s   # "[abandoned at 1-0 in first half" + "due to bad weather]"
                continue
            mj = _JOGO.match(s)
            if not mj or not fase:
                continue
            r = re.sub(r"\s", "", mj["r"])
            b = re.split(r"\s{2,}", (mj["b"] or "").strip())[0].strip()
            if r == "bye" or not b or re.match(r"bye\b", b):
                continue
            ult = Jogo(ano, pagina, n, fase, data, mj["a"].strip(), b, r, (mj["n"] or "").strip(), estadio=local[0],
                       cidade=local[1])
            jogos.append(ult)
    return jogos


def lista_campeoes() -> dict[int, dict]:
    """cookcuphist: ano -> {campeao, vice, res, nota} (os anos "not known" ficam de fora)."""
    out: dict[int, dict] = {}
    for l in texto(RSSSF / "cookcuphist.html"):
        s = l.rstrip()
        if s.strip().startswith("Number of"):
            break
        m = re.match(r"^(\d{4})\s+(\S.*?)\s*$", s)
        if not m or "not known" in m[2]:
            continue
        ano, resto = int(m[1]), m[2]
        nota = ""
        if (mn := re.search(r"\s+\[(.*)\]\s*$", resto)):
            nota, resto = mn[1], resto[:mn.start()]
        mf = re.match(r"^(.*?\S)\s+((?:abd\s+)?\d+-\d+|bt)\s+(\S.*)$", resto)
        out[ano] = {"campeao": mf[1], "vice": mf[3].strip(), "res": mf[2], "nota": nota} if mf else \
            {"campeao": resto.strip(), "vice": "", "res": "", "nota": nota}
    return out
