"""Leitor da Coupe de Calédonie nas páginas da RSSSF (data/coleta/ncl-copa/rsssf/).

- 1954-1998: só as finais, da lista newcalcuphist (com as finais repetidas, " rep").
- 1999-2026: a fase nacional (a partir de onde entram os clubes da 1ª divisão), em trechos fixos de cada página de
  temporada (TRECHOS: linhas do texto de texto(), contadas a partir de 1). As eliminatórias das províncias ficam de fora
  (escopo aprovado em 16/12/2026).

Jogos sem placar: "bt"/"lt" (só o vencedor) viram vitória sem placar ("vit_m"/"vit_v") e "w/o"/"o/w" W.O. sem gols; "awd" com "[awarded 3-0 ...]" vira o placar
dado; "abd" seguido do jogo repetido sai (a nota passa ao repetido); "-" (não jogado) e "bye" saem.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-oceania"))
import rsssf_oce  # noqa: E402

AQUI = Path(__file__).resolve().parent
RSSSF = AQUI.parent.parent / "data" / "coleta" / "ncl-copa" / "rsssf"

R32, R16, QF, SF, FI = "Dezesseis-avos de final", "Oitavas de final", "Quartas de final", "Semifinal", "Final"
FASES = [R32, R16, QF, SF, FI]
MESES = {m: k for k, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}

# ano da final -> (página, [(linha inicial, linha final)] inclusive) da fase nacional
TRECHOS: dict[int, tuple[str, list[tuple[int, int]]]] = {
    1999: ("newcal99", [(188, 210)]), 2000: ("newcal00", [(988, 1012)]), 2001: ("newcal01", [(693, 718)]),
    2002: ("newcal02", [(333, 378)]), 2003: ("newcal03", [(328, 372)]), 2004: ("newcal04", [(384, 401), (406, 446)]),
    2005: ("newcal05", [(345, 361), (369, 396)]), 2006: ("newcal06", [(376, 409)]), 2007: ("newcal07", [(349, 386)]),
    2008: ("newcal08", [(520, 549)]), 2009: ("newcal09", [(601, 649)]), 2010: ("newcal2010", [(352, 354)]),
    2011: ("newcal2011", [(264, 297)]), 2012: ("newcal2012", [(283, 310)]), 2013: ("newcal2013", [(348, 401)]),
    2014: ("newcal2014", [(301, 328)]), 2015: ("newcal2015", [(370, 402)]), 2016: ("newcal2016", [(433, 460)]),
    2017: ("newcal2017", [(304, 333)]), 2018: ("newcal2018", [(347, 383)]), 2019: ("newcal2019", [(220, 242)]),
    2020: ("newcal2020", [(182, 241)]), 2021: ("newcal2021", [(258, 276)]), 2022: ("newcal2022", [(369, 401)]),
    2023: ("newcal2023", [(299, 339)]), 2025: ("newcal2025", [(167, 195)]), 2026: ("newcal2026", [(231, 284)]),
}
TITULOS = [(r"^(1/16 Finals|Round 5 \(1/16|First Round)", R32), (r"^1/8 Finals?", R16), (r"^(Quarterfinals|1/4 Finals?)", QF),
           (r"^Semifinals?", SF), (r"^(Cup )?Final\b", FI)]
TITULOS_ANO = {2023: [(r"^Round 1\b", R32), (r"^Round 2\b", R16)]}


def texto(arq: Path) -> list[str]:
    t = arq.read_bytes().decode("latin-1")
    t = re.sub(r"<[^>]+>", "", t)
    for a, b in (("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">"), ("&nbsp;", " "), ("&quot;", '"'), ("&eacute;", "é"),
                 ("&egrave;", "è"), ("&iuml;", "ï"), ("&ouml;", "ö"), ("&euml;", "ë"), ("&ccedil;", "ç"), ("&ocirc;", "ô")):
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
    res: str                    # "2-1", "bt", "lt", "w/o", "o/w", "awd", "abd"
    nota: str = ""
    gols_texto: str = ""
    data_aprox: bool = False
    estadio: str = ""
    cidade: str = ""
    publico: int | None = None
    mandante: str = ""
    visitante: str = ""
    gm: int | None = None
    gv: int | None = None
    pen_m: int | None = None
    pen_v: int | None = None
    aet: bool = False
    especial: str = ""
    vencedor: str | None = None
    obs: list[str] = field(default_factory=list)


_DATA = re.compile(r"\[(" + "|".join(MESES) + r")[a-z]*\.? (\d{1,2})(\?)?(?=\]|;|,(?!\d))([^\]]*)\]?")
_JOGO = re.compile(r"^(?P<a>[A-ZÉÎÔ][^\[\]]*?\S)\s+(?P<r>\d{1,2}\s*-\s*\d{1,2}|bt|lt|drw|awd|abd|w/o|o/w|n/p|bye|-)"
                   r"(?:\s+(?P<b>[A-ZÉÎÔ][^\[\]]*?))?(?:\s*(?P<n>\[.*))?\s*$")
_NIVEL = re.compile(r"\s*\((?:DH|PH|PHN|PHS|D1|D2|D1N|D1S|D2N|D2S|NL)\)|\s*\[(?:Lifou|Ouvéa|Maré|Nord A|Nord B|Nord|Sud|Sud-Ouest)\]")


def _local(resto: str) -> tuple[str, str, int | None]:
    """Texto depois da data no colchete ("stade Numa Daly, Nouméa; att: 3500") -> (estádio, cidade, público)."""
    est, cid, pub = "", "", None
    for p in re.split(r";|,\s+", resto):   # "att: 6,000": a vírgula do milhar fica
        p = p.strip()
        p = re.sub(r"^both at\s+", "", p)
        if not p:
            continue
        if (m := re.match(r"att:\s*([\d,.]+)", p)):
            pub = int(re.sub(r"\D", "", m[1]))
        elif re.match(r"(ref|behind closed)", p, re.I):
            continue
        elif re.match(r"(stade|parc|terrain)\b", p, re.I):
            est = re.sub(r"Numa[ -]Daly", "Numa-Daly", p[0].upper() + p[1:])
        elif est and not cid:
            cid = p
    if est and not cid and re.search(r"numa.?daly|edouard pentecost|rivi[eè]re sal[ée]e", est, re.I):
        cid = "Nouméa"
    return est, cid, pub


def ler(ano: int) -> tuple[list[Jogo], list[str]]:
    """Jogos da fase nacional do ano e os não jogados/sem resultado ("A - B")."""
    pagina, trechos = TRECHOS[ano]
    ls = texto(RSSSF / f"{pagina}.html")
    titulos = TITULOS_ANO.get(ano, []) + TITULOS
    jogos: list[Jogo] = []
    sem_res: list[str] = []
    fase, data, aprox, local, nota_uma = "", None, False, ("", "", None), ""
    ult: Jogo | None = None
    for ini, fim in trechos:
        k = ini
        while k <= fim:
            n, l = k, ls[k - 1]
            k += 1
            s = l.strip()
            if not s:
                continue
            nt = next((f for rx, f in titulos if re.match(rx, s)), None)
            if nt:
                fase, data, aprox, local, nota_uma = nt, None, False, ("", "", None), ""
            # intervalo ("1/8 Final [Sep 4,5]", "[Sep 25,26]", "1/16 Finals [Apr 19-21?]"): sem data, com a nota (D-228;
            # revisão de 26/12/2026, RC5-226)
            if (nt or s.startswith("[")) and (iv := rsssf_oce.intervalo_colchete(s)):
                data, aprox, nota_uma = None, False, iv[1]
                continue
            md = _DATA.search(s) if (nt or s.startswith("[")) else None
            if md:
                data = f"{ano:04d}-{MESES[md[1]]:02d}-{int(md[2]):02d}"
                aprox = bool(md[3])
                local = _local(md[4])
                nota_uma = ""
                cont = s[md.end():].strip()
                if cont.endswith("]") and ult is not None and ult.nota.count("[") > ult.nota.count("]"):
                    ult.nota += " " + cont   # "[Mar 7]          due to rain]": fim da nota do jogo de cima
                continue
            if nt:
                continue
            if s.startswith("[") and ult is not None:
                if re.match(r"^\[(tba|postponed)", s, re.I):
                    data, nota_uma = None, "adiado; data desconhecida (RSSSF)"
                    continue
                if re.match(r"^\[[A-Z][A-Za-z .-]+:", s):   # escalação até fechar o colchete
                    while "]" not in s and k <= fim:
                        s = ls[k - 1].strip()
                        k += 1
                    continue
                txt = s.strip("[ ")
                while "]" not in s and k <= fim and ls[k - 1].strip() and not _JOGO.match(ls[k - 1].strip()):
                    s = ls[k - 1].strip()
                    txt += " " + s
                    k += 1
                ult.gols_texto = (ult.gols_texto + " " + txt.rstrip("] ")).strip()
                continue
            if s.startswith("[") and re.match(r"^\[(tba|postponed)", s, re.I):
                data, nota_uma = None, "adiado; data desconhecida (RSSSF)"
                continue
            mj = _JOGO.match(_NIVEL.sub("", s))
            if not mj or not fase:
                continue
            r = re.sub(r"\s", "", mj["r"])
            b = (mj["b"] or "").strip()
            if r == "bye" or not b:
                continue
            nota = (mj["n"] or "").strip()
            a = re.sub(r"\s*\(forfeited\)$", "", mj["a"].strip())
            b = re.split(r"\s{2,}", b)[0].strip()
            if r in ("-", "n/p"):
                sem_res.append(f"{ano}: {a} x {b} ({fase.lower()})")
                continue
            ult = Jogo(ano, pagina, n, fase, data, a, b, r, nota, data_aprox=aprox, estadio=local[0], cidade=local[1],
                       publico=local[2] if fase in (SF, FI) or local[2] else None)
            if nota_uma:
                ult.obs.append(nota_uma)
            jogos.append(ult)
    return jogos, sem_res


def lista_finais() -> dict[int, list[dict]]:
    """newcalcuphist: ano -> [final, (repetição)] como a lista escreve: {m, v, gm, gv, nota}."""
    out: dict[int, list[dict]] = {}
    ano = None
    for l in texto(RSSSF / "newcalcuphist.html"):
        if l.strip().startswith("Number of Wins"):
            break
        m = re.match(r"^(\d{4}| rep)\s+(\S.*?)\s+(\d+)-(\d+)\s+(\S.*?)(?:\s{2,}\[(.*)\])?\s*$", l)
        if not m or l.startswith("[?]"):
            continue
        if m[1] != " rep":
            ano = int(m[1])
            if ano in out:   # a 2ª linha de 1964 é a da nota "[?]"
                continue
            out[ano] = []
        out[ano].append({"m": m[2].strip(), "v": m[5].strip(), "gm": int(m[3]), "gv": int(m[4]), "nota": m[6] or ""})
    return out
