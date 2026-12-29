"""Leitor da copa da FTF (Coupe de Tahiti / Coupe de Polynésie / Coupe Tahiti Nui) nas páginas da RSSSF
(data/coleta/tah-copa/rsssf/) e no site da FTF (data/coleta/tah-copa/ftf/).

- Lista de campeões (tahiticuphist, seção "Coupe de Polynésie/Coupe de Tahiti Nui"): o campeão de cada ano e a final quando
  a lista a tem (com "bt" = só o vencedor; "abd 4-1" = a primeira final abandonada e a repetição).
- Páginas de temporada: o mata-mata da copa em trechos fixos (TRECHOS: linhas do texto de texto(), contadas a partir de 1);
  de 2001 a 2006 a outra copa da mesma página (a "Coupe de Tahiti" de outubro a dezembro) fica de fora.
- FTF: o calendário de cada temporada de 2016/17 a 2024/25 (data dia/mês, estádio, times, placar).

O ano das datas sem ano: a edição cruza o ano quando o mês volta para trás na ordem da página (novembro -> fevereiro); as
datas de antes da virada são do ano anterior ao da final.
"""
from __future__ import annotations

import html
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-oceania"))
import rsssf_oce  # noqa: E402

AQUI = Path(__file__).resolve().parent
DADOS = AQUI.parent.parent / "data" / "coleta" / "tah-copa"
RSSSF = DADOS / "rsssf"
MESES = {m: k for k, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}

# ano da lista -> (página, [(linha inicial, linha final)] inclusive)
TRECHOS: dict[int, tuple[str, list[tuple[int, int]]]] = {
    1969: ("tahiti69", [(183, 233)]), 1970: ("tahiti70", [(193, 239)]), 1999: ("tahiti99", [(29, 30)]),
    2000: ("tahiti00", [(98, 98), (100, 100), (102, 115)]), 2001: ("tahiti01", [(121, 137)]),
    2002: ("tahiti02", [(201, 220)]), 2003: ("tahiti03", [(390, 432)]), 2004: ("tahiti04", [(281, 302)]),
    2005: ("tahiti05", [(166, 196)]), 2006: ("tahiti06", [(390, 445)]), 2007: ("tahiti07", [(345, 427)]),
    2008: ("tahiti08", [(421, 496)]), 2009: ("tahiti09", [(676, 721)]), 2010: ("tahiti2010", [(1014, 1067)]),
    2011: ("tahiti2011", [(254, 261)]), 2012: ("tahiti2012", [(71, 96)]), 2013: ("tahiti2013", [(526, 564)]),
    2014: ("tahiti2014", [(398, 442)]), 2015: ("tahiti2015", [(818, 832)]), 2016: ("tahiti2016", [(571, 608)]),
    2017: ("tahiti2017", [(513, 545)]), 2018: ("tahiti2018", [(435, 468)]), 2019: ("tahiti2019", [(408, 434)]),
    2020: ("tahiti2020", [(294, 329)]), 2021: ("tahiti2021", [(873, 921)]), 2022: ("tahiti2022", [(888, 901), (905, 933)]),
    2023: ("tahiti2023", [(910, 960)]), 2024: ("tahiti2024", [(1062, 1108)]), 2025: ("tahiti2025", [(441, 490)]),
    2026: ("tahiti2026", [(696, 743)]),
}
ANO_FINAL = {1969: 1970}   # a edição de 1969 terminou em 08/02/1970
# (página, linha) -> texto certo (erros de digitação da RSSSF)
TROCA = {
    ("tahiti06", 392): "AS Tac             4-0 AS Papara", ("tahiti06", 393): "AS Tamarii Fa'aa   2-1 AS T.Punaruu",
    ("tahiti06", 440): "AS Temanava        3-0 AS Roniu", ("tahiti07", 365): "AS Pirae           3-0 AS Tiare Anani",
    ("tahiti01", 127): "Vénus                   2-1     Manu-Ura          [asdet]",
    ("tahiti2015", 821): "[date ?]", ("tahiti2010", 1029): "[date ?]", ("tahiti2010", 1034): "[date ?]",
    ("tahiti2011", 255): "AS Dragon            -  Central Sport", ("tahiti2011", 256): "AS Tefana            -  Vairao",
    ("tahiti2011", 257): "Excelsior            -  Temanava", ("tahiti2011", 258): "Manu Ura             -  TAC",
}

FP, FP1, FP2, R1, R2 = "Fase preliminar", "Primeira fase preliminar", "Segunda fase preliminar", "1ª fase", "2ª fase"
R32, R16, QF, SF, FI = "Dezesseis-avos de final", "Oitavas de final", "Quartas de final", "Semifinal", "Final"
TITULOS = [(r"^First Preliminary Round", FP1), (r"^Second Preliminary Round", FP2), (r"^Preliminary Round", FP),
           (r"^Round 1\b", R1), (r"^(Round 2|Second Round)\b", R2), (r"^1/16 Finals?", R32),
           (r"^(1/8 Finals?|Round 8)\b", R16), (r"^(Quarterfinals?|Quarterifnals|Quarterfinal Replay)", QF),
           (r"^(Cup )?Semifinals?", SF), (r"^(Cup )?Final\b(?! Phase)", FI)]
PREFIXO = {2014: (398, 427, "Fase preliminar - ")}   # 2014: a "Première Phase" (só clubes menores e o Tefana B)


def texto(arq: Path) -> list[str]:
    t = arq.read_bytes().decode("latin-1")
    t = re.sub(r"<[^>]+>", "", t)
    for a, b in (("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">"), ("&nbsp;", " "), ("&quot;", '"'), ("&eacute;", "é"),
                 ("&egrave;", "è"), ("&iuml;", "ï"), ("&ouml;", "ö"), ("&euml;", "ë"), ("&ccedil;", "ç")):
        t = t.replace(a, b)
    return [l.expandtabs(8).rstrip() for l in t.replace("\r", "").split("\n")]


@dataclass
class Jogo:
    ano: int
    pagina: str
    linha: int
    fase: str
    mes_dia: tuple[int, int] | None
    ano_data: int | None
    nome_m: str
    nome_v: str
    res: str
    nota: str = ""
    gols_texto: str = ""
    estadio: str = ""
    cidade: str = ""
    data: str | None = None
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


_DATA = re.compile(r"\[(" + "|".join(MESES) + r")[a-z]*\.? (\d{1,2})(?=\]|;|,(?!\d))(?:,\s*(\d{4}))?([^\]]*)\]?")
_JOGO = re.compile(r"^(?P<a>[A-ZÉÎÔ][^\[\]]*?\S)\s+(?P<r>\d{1,2}\s*-\s*\d{1,2}|bt|lt|drw|awd|abd|w/o|o/w|n/p|bye|-)"
                   r"(?:\s+(?P<b>[A-ZÉÎÔ'][^\[\]]*?))?(?:\s*(?P<n>\[.*))?\s*$")
_NIVEL = re.compile(r"\s*\((?:DH|D1|D2|Div 1|Entreprises)\)|\s*\[(?:Moorea|Mooréa)\]")


def _local(resto: str) -> tuple[str, str]:
    est, cid = "", ""
    for p in re.split(r";|,\s+", resto):
        p = re.sub(r"^(both )?at\s+", "", p.strip())
        if re.match(r"(stade|parc)\b", p, re.I):
            est = p[0].upper() + p[1:]
        elif est and p and not cid and not re.match(r"(replay|att)", p):
            cid = p
    if est and not cid and re.search(r"pater|fautaua", est, re.I):
        cid = "Papeete"
    return est, cid


def ler(ano: int) -> tuple[list[Jogo], list[str]]:
    pagina, trechos = TRECHOS[ano]
    ls = texto(RSSSF / f"{pagina}.html")
    jogos: list[Jogo] = []
    sem_res: list[str] = []
    fase, md, ano_exp, local = "", None, None, ("", "")
    nota_data = ""   # "data aproximada (RSSSF: de 9 a 11/04)": o cabeçalho com intervalo (TAHC-001, RC5-167)
    md_int = None    # o 1º dia do intervalo
    ult: Jogo | None = None
    pre = PREFIXO.get(ano)
    for ini, fim in trechos:
        k = ini
        while k <= fim:
            n = k
            l = TROCA.get((pagina, k), ls[k - 1])
            k += 1
            s = l.strip()
            if not s:
                continue
            nt = next((f for rx, f in TITULOS if re.match(rx, s)), None)
            if nt:
                if pre and pre[0] <= n <= pre[1]:
                    nt = pre[2] + nt.lower()
                fase, md, ano_exp, local, nota_data = nt, None, None, ("", ""), ""
            # o intervalo ("[Feb 15,16]", "Quarterfinals [Mar 20,21]", "[Apr 9-11]"): sem data, com a nota, no título e na
            # linha de data (D-228; revisão de 26/12/2026, RC5-226: antes só o "D-D" do título)
            if (nt or s.startswith("[") or re.match(r"^(First|Second) Legs?", s)) and (iv := rsssf_oce.intervalo_colchete(s)):
                md, ano_exp, nota_data = None, None, iv[1]
                continue
            m = _DATA.search(s) if (nt or s.startswith("[") or re.match(r"^(First|Second) Legs?", s)) else None
            if m:
                md, ano_exp = (MESES[m[1]], int(m[2])), (int(m[3]) if m[3] else None)
                local = _local(m[4])
                nota_data = ""
                continue
            if nt or re.match(r"^(First|Second) Legs?", s):
                continue
            if s.startswith("["):
                if re.match(r"^\[(dates?\b|tba\b|(" + "|".join(MESES) + r")\b)", s):   # data que não serve ("[Mar ?]", "[Feb 15,16]")
                    md, ano_exp = None, None
                    continue
                if ult is not None:
                    if re.search(r"half-time|goals Otesse", s):
                        continue
                    txt = s.strip("[ ")
                    while "]" not in s and k <= fim and ls[k - 1].strip() and not _JOGO.match(ls[k - 1].strip()):
                        s = ls[k - 1].strip()
                        txt += " " + s
                        k += 1
                    txt = "; ".join(", ".join(x.strip() for x in lado.split(",") if x.strip() not in ("?", ""))
                                   for lado in txt.rstrip("] ").split(";"))   # "?" = autor desconhecido (TAHC-007)
                    ult.gols_texto = (ult.gols_texto + " " + txt).strip()
                continue
            s2 = _NIVEL.sub("", s)
            cont = None
            if "[" not in s2 and s2.endswith("]") and (mc := re.match(r"^(.*?\S)\s{2,}([^\[\]]*\])$", s2)):
                s2, cont = mc[1], mc[2]   # fim da nota do jogo de cima na linha deste
            if cont and ult is not None:
                ult.nota += " " + cont
            mj = _JOGO.match(s2)
            if not mj or not fase:
                continue
            r = re.sub(r"\s", "", mj["r"])
            b = re.split(r"\s{2,}", (mj["b"] or "").strip())[0].strip()
            if r == "bye":
                continue
            if r in ("-", "n/p") or not b:
                sem_res.append(f"{ano}: {mj['a'].strip()} x {b or '?'} ({fase.lower()})")
                continue
            ult = Jogo(ano, pagina, n, fase, md, ano_exp, mj["a"].strip(), b, r, (mj["n"] or "").strip(),
                       estadio=local[0], cidade=local[1])
            if nota_data and (md is None or md == md_int):
                ult.nota_data = nota_data
            jogos.append(ult)
    _anos(jogos, ANO_FINAL.get(ano, ano))
    return jogos, sem_res


def _anos(jogos: list[Jogo], ano_final: int) -> None:
    """Ano de cada data: antes da virada (mês que volta para trás na ordem da página), o ano anterior ao da final."""
    com = [j for j in jogos if j.mes_dia]
    virada = next((i for i in range(1, len(com)) if com[i - 1].mes_dia[0] - com[i].mes_dia[0] >= 3), None)
    for i, j in enumerate(com):
        a = j.ano_data or (ano_final - 1 if virada is not None and i < virada else ano_final)
        j.data = f"{a:04d}-{j.mes_dia[0]:02d}-{j.mes_dia[1]:02d}"


def lista_campeoes() -> dict[int, dict]:
    """tahiticuphist, seção principal: ano -> {campeao, vice, finais: [(gm, gv)], especial, nota}."""
    out: dict[int, dict] = {}
    dentro = False
    for l in texto(RSSSF / "tahiticuphist.html"):
        s = l.rstrip()
        if s.strip().startswith("Coupe de Polyn"):
            dentro = True
            continue
        if dentro and s.strip().startswith("Number of Titles"):
            break
        m = re.match(r"^(\d{4})\s+(\S.*?)\s*$", s) if dentro else None
        if not m:
            continue
        ano, resto = int(m[1]), m[2]
        if re.match(r"(not held|abandoned)", resto):
            continue
        nota = ""
        if (mn := re.search(r"\s+\[(.*)\]\s*$", resto)):
            nota, resto = mn[1], resto[:mn.start()]
        mf = re.match(r"^(.*?\S)\s+((?:abd\s+)?\d+-\d+(?:\s+\d+-\d+)?|bt)\s+(\S.*)$", resto)
        if mf:
            out[ano] = {"campeao": mf[1], "vice": mf[3].strip(), "res": mf[2], "nota": nota}
        else:
            out[ano] = {"campeao": resto.strip(), "vice": "", "res": "", "nota": nota}
    return out


def ftf(temporada: str) -> list[dict]:
    """Calendário da FTF: [{rodada, dia, mes, estadio, m, v, gm, gv}] (temporada "2019-2020")."""
    arq = DADOS / "ftf" / f"{temporada}.html"
    if not arq.exists():
        return []
    t = arq.read_text(encoding="utf-8", errors="ignore")
    out, rodada = [], ""
    for bloco in re.split(r'(?=<div class="panel-heading"><b>)', t):
        if (mh := re.match(r'<div class="panel-heading"><b>(.*?)</b>', bloco)):
            rodada = mh[1].strip()
        for tr in re.findall(r"(?s)<tr>(.*?)</tr>", bloco):   # a célula do placar não fecha: lê por padrão
            m = re.search(r"(?s)<td>\s*(\d{2})/(\d{2})\s*</td>\s*<td>(.*?)</td>\s*<th>(.*?)</th>(.*?)<th>(.*?)</th>", tr)
            if not m:
                continue
            lim = lambda x: html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", x)).replace("&nbsp;", " ")).strip()
            mp = re.search(r"(\d+)\s*(?:&nbsp;)?\s*-\s*(?:&nbsp;)?\s*(\d+)", m[5].replace("&nbsp;", " "))
            out.append({"rodada": rodada, "dia": int(m[1]), "mes": int(m[2]), "estadio": lim(m[3]).title(), "m": lim(m[4]),
                        "v": lim(m[6]), "gm": int(mp[1]) if mp else None, "gv": int(mp[2]) if mp else None})
    return out
