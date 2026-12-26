"""Leitor da RSSSF para Malta (tablesm): as tabelas finais de 1909/10 a 1998/99 (malthist.html) e as páginas de temporada
(malt93.html = 1992/93 ... malt09.html = 2008/09, malt2010.html = 2009/10 ... malt2026.html = 2025/26: o ano do FIM).

O que cada fonte traz (só a 1ª divisão: a leitura da página para na copa e nas divisões de baixo):
- malthist.html: a tabela de cada temporada (" 1. Floriana   4  4  0  0  6   0  8", gols sem o traço), os grupos e as
  pools de 1978/79 e 1983/84 ("Group A", "Championship Pool"), o ajuste entre colchetes ("[-2]", "[ 1]") e os
  desempates na linha de baixo ("Decider: St. George's vs Sliema W. 4-0", "Relegation Decider: St. George's - Naxxar
  4-1", "Replay: Msida vs Zebbug 2-2 (5-4 on penalties)");
- as páginas de temporada: as tabelas ("Final Table:", "Table:", "Table at abandonment:"; gols "80-22"; o ajuste entre
  colchetes, "[-19]"), com o título da seção ("Championship Pool", "Regular Stage", "Opening Round / Top-6 Playoff"); as
  rodadas ("Round 3 [Sep 7,8,9]", "[Aug 24]", "Birkirkara     3-2 Sliema    [Nov 18]") desde 1995/96, com os autores dos
  gols na linha de baixo em 2004/05 ("  [Kevin Sammut 63; Patrick Giua 14og]"); os W.O. ("Floriana  awd Hibernians
  [awarded 0-3; originally 1-0]"); as decisões depois da tabela ("Sixth Place Playoff [Feb 26]", "Championship Playoff
  [May 11]", "Relegation Playoff [May 8, Hibernians Ground]", "Final Four / Semifinals", "Playoff against 11th Place");
- malt93.html (1992/93): os jogos por data, sem o mando ("(no home /away)"): "26 aug 1992 :" e "   Mellieha FC  -
  Hamrun Spartans   2-1"; malt94.html (1993/94): a matriz ("Malta cross table", "1.Hibernians  xxx 3-1 ...").

Uso como biblioteca:
  texto(arq) -> texto sem HTML
  hist(arq) -> {temporada: {"tabelas": [{"secao", "linhas"}], "decisoes": [...], "notas": [str]}}
  tabelas(texto) -> [{"secao": str, "linhas": [{"posicao", "nome", "jogos", ..., "pontos", "ajuste", "resto"}]}]
  jogos(texto, temporada) -> [{"rodada", "data", "m", "v", "gm", "gv", "nota", "secao", "gols_txt", "awd", "mando"}]
  autores(txt, gm, gv) -> (gols do mandante, gols do visitante) ou None
"""
from __future__ import annotations

import html
import re
from datetime import date
from pathlib import Path

NOMES_MES = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november",
             "december"]


def texto(arq: Path) -> str:
    b = arq.read_bytes()
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("cp1252", errors="replace")
    return (html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\x96", "-").replace("–", "-")
            .replace("\t", "    "))


def mes_de(palavra: str) -> int | None:
    p = palavra.lower().rstrip(".")
    if p == "okt":   # (1992/93, em holandês)
        p = "oct"
    if p == "mei":
        p = "may"
    for i, n in enumerate(NOMES_MES, 1):
        if p in (n, n[:3]) or (i == 9 and p == "sept"):
            return i
    return None


def data_valida(a: int, m: int, d: int) -> str | None:
    try:
        return date(a, m, d).isoformat()
    except ValueError:
        return None


def ano_do_mes(temporada: str, mes: int) -> int:
    """O ano de um mês da temporada: "1996/97" -> julho a dezembro em 1996, o resto em 1997."""
    return int(temporada[:4]) + (1 if mes < 7 else 0)


def data_colchete(txt: str | None, temporada: str) -> str | None:
    """"[Aug 27]", "[May 8, Hibernians Ground]", "[Oct 26, moved forward to Oct 2]" (fica a 2ª), "[Nov 18]" -> a data;
    "[Sep 7,8,9]", "[Sep 5-7]" (vários dias) -> None."""
    if not txt:
        return None
    s = txt.strip().strip("[]").strip()
    m = re.search(r"moved (?:forward|back)? ?to ([A-Za-z]+) (\d{1,2})\b", s)
    if m:
        s = f"{m.group(1)} {m.group(2)}"
    m = re.match(r"^([A-Za-z]+)\.?\s+(\d{1,2})\s*(?:,\s*(\d{4}))?\s*(?:,\s*([^\d\s][^\]]*))?$", s)
    if not m or not mes_de(m.group(1)):
        return None
    mes = mes_de(m.group(1))
    ano = int(m.group(3)) if m.group(3) else ano_do_mes(temporada, mes)
    return data_valida(ano, mes, int(m.group(2)))


def intervalo_colchete(txt: str | None, temporada: str) -> tuple[str, str] | None:
    """D-228 (Guilherme, 25/12/2026): (1º dia, último dia) do colchete de vários dias, que fica sem data: "[Sep 7,8,9]",
    "[Sep 5-7]", "[Nov 30, Dec 1]", "[Oct 15, Nov 8, Dec 3]", "[Jan 28, 31 Feb 1]", "[Mar 7-8, 14-15]". None no colchete
    de um dia só, no que não começa pelo mês ou com outro texto ("[Oct 26, moved forward to Oct 2]")."""
    if not txt:
        return None
    s = txt.strip().strip("[]").strip()
    if not re.fullmatch(r"[A-Za-z]+\.?\s*\d{1,2}(?:\s*(?:[-,]\s*)?(?:[A-Za-z]+\.?\s*)?\d{1,2})+", s):
        return None
    mes, dias = None, []
    for palavra, dia in re.findall(r"(?:([A-Za-z]+)\.?\s*)?(\d{1,2})", s):
        if palavra:
            mes = mes_de(palavra)
            if not mes:
                return None
        d = data_valida(ano_do_mes(temporada, mes), mes, int(dia))
        if not d:
            return None
        dias.append(d)
    return (dias[0], dias[-1]) if len(dias) > 1 and dias[0] < dias[-1] else None


def dias_intervalo(iv: tuple[str, str]) -> str:
    """"24 e 26/08"; se atravessa o mês, "30/11 e 01/12"."""
    a1, m1, d1 = iv[0].split("-")
    a2, m2, d2 = iv[1].split("-")
    if (a1, m1) == (a2, m2):
        return f"{int(d1)} e {int(d2)}/{m2}"
    return f"{d1}/{m1} e {d2}/{m2}"


def texto_intervalo(iv: tuple[str, str]) -> str:
    """Observação do jogo sem data (D-228): "data entre 24 e 26/08 (a página dá só o intervalo)"."""
    return f"data entre {dias_intervalo(iv)} (a página dá só o intervalo)"


# ------------------------------------------------------------------ malthist.html
LINHA_HIST = re.compile(r"^\s*(\d+)\.\s*(\S.*?[^\W\d_].*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*(.*)$")
DECISAO_HIST = re.compile(r"(?i)^\s+((?:league|relegation|second place|third place)\s+)?(decider|replay)\s*:\s*(.+?)\s+"
                          r"(?:vs\.?|-)\s+(.+?)\s+(\d+)-(\d+)\s*(?:\((\d+)-(\d+) on penalties\))?\s*$")


def hist(arq: Path) -> dict[str, dict]:
    """As temporadas da malthist.html: as tabelas (com a seção: "Group A", "Championship Pool"), os desempates e as notas
    (as linhas recuadas que não são desempate)."""
    res: dict[str, dict] = {}
    t = None
    secao = ""
    for l in texto(arq).split("\n"):
        m = re.match(r"^(\d{4})/(\d{2}|\d{4})\s*$", l.strip()) if not l[:1].isspace() else None
        if m:
            t = f"{m.group(1)}/{m.group(2)[-2:]}"
            res[t] = {"tabelas": [], "decisoes": [], "notas": []}
            secao = ""
            continue
        if t is None or not l.strip() or re.match(r"^[-\s]+$", l):
            continue
        mh = LINHA_HIST.match(l)
        if mh:
            pos, nome, j, v, e, d, gp, gc, p, resto = mh.groups()
            tbs = res[t]["tabelas"]
            if not tbs or tbs[-1]["secao"] != secao or (tbs[-1]["linhas"] and int(pos) <= tbs[-1]["linhas"][-1]["posicao"]
                                                      and secao == ""):
                tbs.append({"secao": secao, "linhas": []})
            aj = re.search(r"\[\s*([+-]?\s*\d+)\s*\]", resto)
            tbs[-1]["linhas"].append({"posicao": int(pos), "nome": re.sub(r"\s+", " ", nome.strip()), "jogos": int(j),
                                      "vitorias": int(v), "empates": int(e), "derrotas": int(d), "gols_pro": int(gp),
                                      "gols_contra": int(gc), "pontos": int(p),
                                      "ajuste": int(aj.group(1).replace(" ", "")) if aj else None, "resto": resto.strip()})
            continue
        md = DECISAO_HIST.match(l)
        if md:
            tipo = (md.group(1) or "").strip().lower()
            res[t]["decisoes"].append({"tipo": tipo or ("replay" if md.group(2).lower() == "replay" else "título"),
                                       "replay": md.group(2).lower() == "replay", "a": md.group(3).strip(),
                                       "b": md.group(4).strip(), "gm": int(md.group(5)), "gv": int(md.group(6)),
                                       "pen": (int(md.group(7)), int(md.group(8))) if md.group(7) else None,
                                       "linha": l.strip()})
            continue
        if l[:1].isspace() and not re.match(r"^\s+(group|championship|relegation|first)", l, re.I):
            res[t]["notas"].append(l.strip())
            continue
        if re.match(r"(?i)^\s*(group [ab]|championship pool|relegation pool|first phase|relegation mini-league)\s*$", l):
            secao = l.strip()
            continue
        if not l[:1].isspace():   # (texto corrido: "A decider was due to be played ...", "The league was suspended")
            res[t]["notas"].append(l.strip())
    return res


# ------------------------------------------------------------------ páginas de temporada
# fim da parte da 1ª divisão: a copa, a 2ª divisão, a supercopa, a artilharia, os links do fim
FIM = re.compile(r"(?i)^(malta cups?\b|cups? \d|cup tournaments|rothmans trophy|fa trophy\b|second level|first division\b|"
                 r"challenge league|super ?(5 )?cup|bov super cup|euro challenge|gozo-malta|topscorers?|top ?scorers|"
                 r"goalscorers|promoted:|relegated:|cup final|malta \d{4}/\d{2} first division|\d{4}/\d{2}\.$|"
                 r"list of (final tables|champions)|about this document)")
NUM_G = r"(\d+)\s*-\s*(\d+)"
LINHA_TAB = re.compile(r"^\s*(\d+[. ]|\s{2,})\s*(\S.*?[^\W\d_].*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+" + NUM_G + r"\s+(-?\d+)(.*)$")
LINHA_TAB_SEM = re.compile(r"^\s*(\d+)\.\s*(\S.*?[^\W\d_].*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)(.*)$")


def _inicio(linhas: list[str]) -> int:
    """A primeira linha da 1ª divisão (as páginas novas abrem com o menu: "Premier League", "FA Trophy", ...)."""
    for i, l in enumerate(linhas):
        if re.match(r"(?i)^\s*(final tables?:?|table:|table at abandonment|regular stage\s*$|opening round\s*$|"
                    r"round\s+1\b|malta cross table|premier division)", l) or LINHA_TAB.match(l):
            return i
    return 0


def _corpo(t: str) -> list[str]:
    linhas = t.split("\n")
    res = []
    for l in linhas[_inicio(linhas):]:
        if FIM.match(l.strip()) and not l[:1].isspace():
            break
        res.append(l)
    return res


def tabelas(t: str) -> list[dict]:
    """As tabelas da 1ª divisão, na ordem da página, com o título da seção ("Regular Stage / Final Table", "Championship
    Pool / Final Table", "Opening Round / Top-6 Playoff / Final Table"); a mesma tabela repetida (antes e depois das
    rodadas) fica uma vez só."""
    res, linhas, titulos = [], [], []

    def fecha():
        nonlocal linhas
        if linhas:
            chave = [(x["nome"], x["pontos"]) for x in linhas]
            if not any(chave == [(y["nome"], y["pontos"]) for y in r["linhas"]] for r in res):
                res.append({"secao": " / ".join(titulos), "linhas": linhas})
            linhas = []
    for l in _corpo(t):
        s = l.strip()
        m = LINHA_TAB.match(l)
        if m and not re.match(r"(?i)^round\b", s):
            pos, nome, j, v, e, d, gp, gc, p, resto = m.groups()
            aj = re.search(r"\[\s*([+-])\s*(\d+)\s*\]", resto)
            # (a linha sem número é a do empatado com o de cima: 2018/19, Valletta e Hibernians)
            pos = pos.strip(". ") or (str(linhas[-1]["posicao"]) if linhas else "")
            if not pos:
                continue
            linhas.append({"posicao": int(pos),"nome": re.sub(r"\s+", " ", nome.strip()), "jogos": int(j),
                           "vitorias": int(v), "empates": int(e), "derrotas": int(d), "gols_pro": int(gp),
                           "gols_contra": int(gc), "pontos": int(p),
                           "ajuste": int(aj.group(1) + aj.group(2)) if aj else None, "resto": resto.strip()})
            continue
        m = LINHA_TAB_SEM.match(l)   # (1992/93: os gols sem o traço, como na malthist)
        if m and not re.search(r"\d+-\d+", l):
            pos, nome, j, v, e, d, gp, gc, p, resto = m.groups()
            linhas.append({"posicao": int(pos), "nome": re.sub(r"\s+", " ", nome.strip()), "jogos": int(j),
                           "vitorias": int(v), "empates": int(e), "derrotas": int(d), "gols_pro": int(gp),
                           "gols_contra": int(gc), "pontos": int(p), "ajuste": None, "resto": resto.strip()})
            continue
        if not s or re.match(r"^[-=\s]+$", s):
            continue
        if linhas:
            fecha()
        if re.match(r"(?i)^(nb|\[\*\]|\()", s) or l[:1].isspace() or "|" in s:
            continue
        if re.match(r"(?i)^(round|roudn)\s+\d", s) or re.match(r"^\[", s) or re.search(r"\d\s*-\s*\d", s):
            continue
        if re.match(r"(?i)^(final table|table|table at abandonment|halfway table)\s*:?\s*$", s):
            titulos = [x for x in titulos if not re.match(r"(?i)^(final table|table|halfway)", x)] + [s.rstrip(":")]
            continue
        if re.match(r"(?i)^(regular stage|final stage|championship (pool|group|playoff)|relegation (pool|group|playoff)|"
                    r"opening round|closing round|playoff stage|top-6 playoff|bottom-6 playoff|first phase)\s*$", s):
            if re.match(r"(?i)^(opening|closing) round", s):
                titulos = [s]
            elif re.match(r"(?i)^(top-6|bottom-6|playoff stage)", s) and titulos and re.match(r"(?i)^(opening|closing)",
                                                                                            titulos[0]):
                titulos = [titulos[0], s]
            elif titulos and re.match(r"(?i)^(opening|closing)", titulos[0]):
                titulos = [titulos[0], s]
            else:
                titulos = [s]
    fecha()
    return res


SECAO_JOGOS = re.compile(r"(?i)^(regular stage|final stage|championship (pool|group|playoff)|relegation (pool|group|playoff)|"
                         r"opening round|closing round|playoff stage|top-6 playoff|bottom-6 playoff|final four|semifinals?|"
                         r"third place match|final(?=\s*(?:\[|$))|(sixth|second|third) place playoff|"
                         r"playoff against 11th place|promotion/relegation playoff)\b")
JOGO = re.compile(r"^(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+(\S.*?)\s*(\[.*\]?|\(.*\)|aet)?\s*$")
AWD = re.compile(r"^(\S.*?)\s+(awd|w/o|o/w)\s+(\S.*?)\s*(\[.*)?$")


def jogos(t: str, temporada: str) -> list[dict]:
    """Os jogos da página: as rodadas da liga e as decisões depois dela, cada um com a seção ("Regular Stage",
    "Championship Pool", "Opening Round / Top-6 Playoff", "Final Four / Semifinals", "Sixth Place Playoff"...)."""
    res, rodada, data = [], None, None
    iv = None   # (D-228: o intervalo de datas da rodada, "Round 3 [Sep 7,8,9]")
    titulos: list[str] = []
    sem_mando = "(no home /away)" in t
    aberta = None   # (a nota entre colchetes que continua à direita das linhas de baixo: "Zurrieq  0-2 Hibernians  an
    # ineligible player]")
    for l in _corpo(t):
        if aberta is not None:
            mc = re.search(r"\s{2,}([a-z(][^\[\]]*?\]?|[A-Z][^\[\]\d]*\])\s*$", l) if l.strip() else None
            if mc:
                aberta["nota"] = ((aberta["nota"] or "") + " " + mc.group(1).rstrip("]")).strip()
                if aberta.get("gols_txt") is None and "]" in mc.group(1):
                    aberta = None
                l = l[:mc.start()]
            else:
                aberta = None
        s = l.strip()
        if not s:
            continue
        # 1992/93: "26 aug 1992 :" e "   Mellieha FC      - Hamrun Spartans   2-1"
        m = re.match(r"^(\d{1,2}) ([a-z]{3}) (\d{4})\s*:", s, re.I)
        if m and mes_de(m.group(2)):
            data = data_valida(int(m.group(3)), mes_de(m.group(2)), int(m.group(1)))
            continue
        m = re.match(r"^(\S.*?)\s+-\s+(\S.*?)\s+(\d+)-(\d+)\s*$", s) if sem_mando else None
        if m:
            res.append({"rodada": None, "data": data, "m": m.group(1), "v": m.group(2), "gm": int(m.group(3)),
                        "gv": int(m.group(4)), "nota": None, "secao": "", "gols_txt": None, "awd": False, "mando": False})
            continue
        m = re.match(r"(?i)^(?:round|roudn)\s+(\d+)\b\s*(\[.*\])?", s)
        if m and not l[0].isspace():
            rodada = int(m.group(1))
            data = data_colchete(m.group(2), temporada)
            iv = None if data else intervalo_colchete(m.group(2), temporada)
            if titulos and not re.match(r"(?i)^(regular|final stage|championship|relegation|opening|closing|top-6|bottom-6|"
                                        r"playoff stage)", titulos[-1]):
                titulos = titulos[:-1]   # (as rodadas depois de um desempate voltam à fase de antes)
            continue
        ms = SECAO_JOGOS.match(s)
        if ms and not l[0].isspace() and not re.search(r"\d\s*-\s*\d", re.sub(r"\[.*?\]", "", s)):
            titulo = re.sub(r"\s*\[.*$", "", s).strip().rstrip(":")
            if re.match(r"(?i)^(opening|closing) round", titulo):
                titulos = [titulo]
            elif re.match(r"(?i)^(semifinals?|third place match|final)$", titulo) and titulos and \
                    re.match(r"(?i)^final four", titulos[-1] if len(titulos) == 1 else titulos[0]):
                titulos = [titulos[0], titulo]
            elif titulos and re.match(r"(?i)^(opening|closing)", titulos[0]) and \
                    re.match(r"(?i)^(regular stage|playoff stage|top-6|bottom-6|playoff against)", titulo):
                titulos = [titulos[0], titulo]
            else:
                titulos = [titulo]
            rodada = None
            mb = re.search(r"\[.*?\]", s)
            data = data_colchete(mb.group(0), temporada) if mb else None
            iv = None if data or not mb else intervalo_colchete(mb.group(0), temporada)
            continue
        if re.match(r"(?i)^(final tables?|table|table at abandonment|halfway table)\s*:?\s*$", s):
            rodada = None
            continue
        if s.startswith("[") and not l[0].isspace() and re.match(r"^\[[A-Za-z]+\.?\s+\d", s):
            data = data_colchete(s, temporada)
            iv = None if data else intervalo_colchete(s, temporada)
            continue
        if res and (l[0].isspace() or s.startswith("[")) and res[-1].get("_aberto"):
            res[-1]["gols_txt"] = ((res[-1].get("gols_txt") or "") + " " + s).strip()
            if "]" in s:
                res[-1]["_aberto"] = False
            continue
        if re.match(r"^\s*\d+[. ]", l) or re.match(r"(?i)^(nb|cross)", s):
            continue
        if rodada is None and not (titulos and re.match(r"(?i)^(final four|semifinal|third|final|sixth|second place|"
                                                          r"third place|playoff against|championship playoff|"
                                                          r"relegation playoff)", titulos[-1])):
            continue
        if re.match(r"^(\S.*?)\s+abd\s+\S", s):   # (jogo abandonado e jogado de novo: "Żebbuġ R.  abd Ħamrun S.  [abandoned")
            if "[" in s and "]" not in s:
                aberta = {"nota": ""}
            continue
        awd = None
        ma = AWD.match(s)
        if ma:
            pl = re.search(r"(?i)award\w*\s+(\d+)-(\d+)", ma.group(4) or "")
            if not pl:
                continue
            awd = (ma.group(4) or "").strip("[] ")
            s = f"{ma.group(1)}  {pl.group(1)}-{pl.group(2)}  {ma.group(3)}"
        m = JOGO.match(s)
        if not m or (l[0].isspace() and not awd):
            if s.startswith("[") and res and l[0].isspace():
                res[-1]["gols_txt"] = s
                res[-1]["_aberto"] = "]" not in s
            continue
        a, gm, gv, b, nota = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
        if re.search(r"\d+-\d+\s*$", a):
            continue
        notas = re.findall(r"\[([^\]]*)\]?", nota or "")
        d_jogo = next((data_colchete(n, temporada) for n in notas if data_colchete(n, temporada)), None)
        nota_txt = "; ".join(n.strip() for n in notas if not data_colchete(n, temporada)) or \
            ((nota or "").strip("() ") if nota and not notas else None)
        res.append({"rodada": rodada, "data": d_jogo or data, "intervalo": None if d_jogo or data else iv,
                    "m": a.strip(), "v": b.strip(), "gm": int(gm), "gv": int(gv),
                    "nota": awd or nota_txt, "secao": " / ".join(titulos), "gols_txt": None, "awd": bool(awd),
                    "mando": True, "_aberto": False})
        cru = (ma.group(4) if awd else nota) or ""
        if "[" in cru and "]" not in cru:
            aberta = res[-1]
    for j in res:
        j.pop("_aberto", None)
    return res


def cruzada(t: str) -> list[dict]:
    """A matriz de 1993/94 ("Malta cross table"): "1.Hibernians  xxx 3-1 1-0 ...  14  3  1  48-15 31" (mandante = a
    linha, visitante = a coluna)."""
    linhas = []
    em = False
    for l in t.split("\n"):
        if re.match(r"(?i)^\s*malta cross table", l):
            em = True
            continue
        if not em:
            continue
        m = re.match(r"^\s*(\d+)\.(\S.*?)\s+((?:(?:xxx|\d+-\d+)\s+)+)", l)
        if m:
            linhas.append((m.group(2).strip(), m.group(3).split()))
        elif linhas and l.strip():
            break
    n = len(linhas)
    res = []
    for i, (nome, toks) in enumerate(linhas):
        for k, tok in enumerate(toks[:n]):
            if k == i or tok == "xxx":
                continue
            a, b = tok.split("-")
            res.append({"rodada": None, "data": None, "m": nome, "v": linhas[k][0], "gm": int(a), "gv": int(b), "nota": None,
                        "secao": "", "gols_txt": None, "awd": False, "mando": True, "matriz": True})
    return res


def autores(txt: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Kevin Sammut 63; Patrick Giua 14og, Daniel Rheuma 43og]" -> (gols do mandante, gols do visitante), cada gol
    (jogador, minuto, acréscimo, tipo); antes do ";", os do mandante (o gol contra fica do lado de quem ganhou o gol). Sem
    ";", de quem marcou (o outro fez 0). None se a conta não fecha com o placar (copiado de coleta/alb-1/rsssf_alb.py)."""
    corpo = re.sub(r"^\[|\]\s*$", "", (txt or "").strip()).strip()
    if not corpo or "]" in corpo or "[" in corpo:
        return None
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
            m = re.match(r"^(.*?)\s*(\d+)(?:\+(\d*))?\s*'?\s*(pen|p|og|o\.g\.)?\.?$", tok, re.I)
            if not m:
                return None
            if m.group(1):
                nome = m.group(1).strip()
            if not nome or re.search(r"\d", nome):
                return None
            tipo = {"pen": "penalti", "p": "penalti", "og": "contra", "o.g.": "contra"}.get((m.group(4) or "").lower(), "normal")
            mi = int(m.group(2))
            gols.append((nome, mi if mi <= 130 else None, int(m.group(3)) if m.group(3) else None, tipo))
        res.append(gols)
    if (len(res[0]), len(res[1])) != (gm, gv):
        return None
    return res[0], res[1]
