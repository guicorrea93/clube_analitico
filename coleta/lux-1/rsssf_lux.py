"""Leitor da RSSSF para Luxemburgo (tablesl): a matriz e as tabelas de 1909/10 a 1998/99 (luxhist.html) e as páginas de
temporada (lux94.html = 1993/94 ... lux09.html = 2008/09, lux2010.html = 2009/10 ... lux2026.html = 2025/26: o ano do FIM).

O que cada fonte traz (só a 1ª divisão):
- luxhist.html: de cada temporada, a matriz de resultados (o mandante na linha, o visitante na coluna, pelas siglas do
  cabeçalho: "Spo  Dif  Hol"; "***" na diagonal), com "awd" (W.O., explicado nas notas "NB:"), "0a3" (o placar dado) e
  a célula vazia (jogo não disputado); a tabela ("   1 US Hollerich   10   7- 2- 1  16   35- 13"; desde 1983/84,
  "  1 Avenir Beggen   22  14-  5-  3   33  52- 23 rel"; meio ponto nas fases finais, "20,5"). Desde 1983/84 a página
  traz todas as divisões: fica a "Nationaldivision (1st class)", com a "Finalround of first 4/6", a "Relegation
  competition" (1987/88) e a "Playoff round Nationaldivision / Ehrenpromotion" (grupos A e B, de 1988/89 a 1993/94); em
  1914/15, as 5 séries ("1st Serie" a "5th Serie", com a tabela na mesma linha da matriz). A leitura para nas barragens
  com a 2ª divisão ("Promotion/Relegation Competition", 1934/35) e na final da copa ("Cup Final").
- as páginas de temporada: as tabelas ("Table:", "Final Table:"), as rodadas ("Round 3 [Sep 18]", "[Aug 17]",
  "Hobscheid     2-1 Mondercange"), as fases finais ("Championship Playoff", "Relegation Playoff, group A") e os autores
  dos gols na linha de baixo ("  [37' Theis, 59' Morocutti]", poucos anos).

Uso como biblioteca:
  texto(arq) -> texto sem HTML
  hist(arq) -> {temporada: {"matrizes": [...], "tabelas": [...], "linhas": [str]}}
  tabelas(texto) / jogos(texto, temporada): as tabelas e os jogos de uma página de temporada
  campeoes(arq) -> {temporada: nome}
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
            .replace("\t", "    ").replace("\xa0", " "))


def mes_de(palavra: str) -> int | None:
    p = palavra.lower().rstrip(".")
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
    """"[Aug 27]", "[May 8, Stade Josy Barthel]", "[Oct 26, moved forward to Oct 2]" (fica a 2ª), "[Nov 18]" -> a data;
    "[Sep 7,8,9]", "[Sep 5-7]", "[Apr 30, May 1]" (vários dias) -> None."""
    if not txt:
        return None
    s = txt.strip().strip("[]").strip()
    m = re.search(r"moved (?:forward|back)? ?to ([A-Za-z]+) (\d{1,2})\b", s)
    if m:
        s = f"{m.group(1)} {m.group(2)}"
    m = re.match(r"^([A-Za-z]+)\.?\s+(\d{1,2})\s*(?:,\s*(\d{4}))?\s*(?:,\s*([^\d\s][^\]]*))?$", s)
    if not m or not mes_de(m.group(1)) or (m.group(4) and mes_de(m.group(4).split()[0])):
        return None
    mes = mes_de(m.group(1))
    ano = int(m.group(3)) if m.group(3) else ano_do_mes(temporada, mes)
    return data_valida(ano, mes, int(m.group(2)))


def dia_incerto(txt: str | None, temporada: str) -> str | None:
    """D-246 (26/12/2026): "[Nov 29?]" -> o dia (fica, com "data incerta (a página: 29/11?)"); None se não for."""
    s = (txt or "").strip().strip("[]").strip()
    m = re.match(r"^([A-Za-z]+)\.?\s+(\d{1,2})\s*\?$", s)
    if not m or not mes_de(m.group(1)):
        return None
    mes = mes_de(m.group(1))
    return data_valida(ano_do_mes(temporada, mes), mes, int(m.group(2)))


def intervalo_colchete(txt: str | None, temporada: str) -> tuple[str, str] | None:
    """D-228 (Guilherme, 25/12/2026): (1º dia, último dia) do colchete de vários dias, que fica sem data: "[Oct 2,3]",
    "[Sep 18-20]", "[Apr 30, May 1]", "[Apr 18,19,20]". None no colchete de um dia só, no que não começa pelo mês ou com
    outro texto ("[May 8, Stade Josy Barthel]")."""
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
    """"2 e 3/10"; se atravessa o mês, "30/04 e 01/05"."""
    a1, m1, d1 = iv[0].split("-")
    a2, m2, d2 = iv[1].split("-")
    if (a1, m1) == (a2, m2):
        return f"{int(d1)} e {int(d2)}/{m2}"
    return f"{d1}/{m1} e {d2}/{m2}"


def texto_intervalo(iv: tuple[str, str]) -> str:
    """Observação do jogo sem data (D-228): "data entre 2 e 3/10 (a página dá só o intervalo)"."""
    return f"data entre {dias_intervalo(iv)} (a página dá só o intervalo)"


# ------------------------------------------------------------------ luxhist.html
CABECALHO = re.compile(r"^\s*(?:Luxembourg Championship|Premiere Division|Division d'Honneur|Division Nationale|Season)\s+"
                       r"(\d{4})-(\d{4})\s*$|^\s*Luxembo?urg\s+(\d{4})/(\d{2})\s*$")
# token de uma célula da matriz
CELULA = re.compile(r"\*\*\*|\d+a\d+|\d+-\d+|awd|abd|---|w/o")
SIGLA = re.compile(r"^[A-Za-zÀ-ÿ.'’]{2,6}$")
LINHA_TAB = re.compile(r"^\s*(\d+|-)?\s+(\S.*?[^\W\d_].*?)\s+(\d+)\s+(\d+)-\s*(\d+)-\s*(\d+)\s+(\d+(?:,5)?)"
                       r"(?:\s+(\d+)-\s*(\d+))?\s*(.*)$")
# linha de nota logo abaixo da matriz (fim da matriz)
NOTA_MATRIZ = re.compile(r"(?i)^\s*nb\b|forfait|award|abandon|annul|replay|protest|playoff|double")
TAB_NA_LINHA = re.compile(r"(\d+)\s+(\d+)-\s*(\d+)-\s*(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)\s*$")


def _temporadas(t: str) -> dict[str, list[str]]:
    res, atual = {}, None
    for l in t.split("\n"):
        m = CABECALHO.match(l)
        if m:
            a = int(m.group(1) or m.group(3))
            atual = f"{a}/{str(a + 1)[-2:]}"
            res[atual] = []
            continue
        if atual:
            res[atual].append(l)
    return res


def _primeira(linhas: list[str], t: str) -> list[str]:
    """As linhas da 1ª divisão (desde 1983/84 a página traz as divisões de baixo) e da fase de rebaixamento com a 2ª
    divisão de 1988/89 a 1993/94 ("Playoff round Nationaldivision / Ehrenpromotion")."""
    if int(t[:4]) < 1983:
        res = []
        for l in linhas:
            if re.match(r"(?i)^\s*(promotion/relegation competition|cup final)", l):
                break
            res.append(l)
        return res
    res, em = [], False
    for l in linhas:
        s = l.strip()
        if re.match(r"(?i)^nationaldivision \(1st class\)", s) or re.match(r"(?i)^playoff round nationaldivi", s):
            em = True
            res.append(l)
            continue
        if re.match(r"(?i)^(ehrenpromotion|\* ?promotion|promotion playoff|relegation round ehrenpromotion|i\. division|"
                    r"1\. ?division|ii\. division|\* ?playoff)", s):
            em = False
            continue
        if em:
            res.append(l)
    return res


def _secao(s: str, atual: str) -> str | None:
    """O título de seção na linha (None se a linha não é título)."""
    m = re.match(r"(?i)^(1st|2nd|3rd|4th|5th) serie\b(.*)$", s)
    if m:
        n = {"1st": 1, "2nd": 2, "3rd": 3, "4th": 4, "5th": 5}[m.group(1).lower()]
        return "Descartada" if "original" in m.group(2).lower() else f"Serie {n}"
    if re.match(r"(?i)^playoffs for the championship", s):
        return "Fim"
    if re.match(r"(?i)^nationaldivision \(1st class\)", s):
        return ""
    if re.match(r"(?i)^finalround of first", s):
        return "Finalround"
    if re.match(r"(?i)^relegation competition", s):
        return "Relegation"
    if re.match(r"(?i)^playoff round nationaldivi", s):
        return "Playoff round"
    m = re.match(r"(?i)^group ([ab])\s*:", s)
    if m:
        return ("Playoff round / " if atual.startswith("Playoff round") else "") + f"Group {m.group(1).upper()}"
    return None


def _matriz(cab: str, linhas: list[str]) -> dict:
    """A matriz de um cabeçalho de siglas e das linhas de baixo: [(nome da linha, {coluna: célula}, tabela na linha)]."""
    cols = [(m.start(), m.end(), m.group(0)) for m in re.finditer(r"\S+", cab) if m.group(0) != "Table"]
    fim_cols = cols[-1][1] + 3
    res = []
    for l in linhas:
        toks = [m for m in CELULA.finditer(l) if cols[0][0] - 3 <= m.start() and m.end() <= fim_cols]
        if not toks:
            continue
        nome = re.sub(r"^\d+\s+", "", l[:toks[0].start()].strip())
        cel = {}
        for m in toks:
            c = (m.start() + m.end()) / 2
            k = min(range(len(cols)), key=lambda i: abs((cols[i][0] + cols[i][1]) / 2 - c))
            cel[k] = m.group(0)
        resto = l[toks[-1].end():] if toks[-1].end() < len(l) else ""
        mt = TAB_NA_LINHA.search(resto.strip()) if resto.strip() else None
        tab = None
        if mt:
            jj, v, e, d, p, gp, gc = (int(x) for x in mt.groups())
            tab = {"nome": nome, "jogos": jj, "vitorias": v, "empates": e, "derrotas": d, "pontos": p, "gols_pro": gp,
                   "gols_contra": gc}
        res.append({"nome": nome, "celulas": cel, "tabela": tab, "linha": l})
    return {"siglas": [c[2] for c in cols], "linhas": res}


def hist(arq: Path) -> dict[str, dict]:
    """As temporadas da luxhist.html (só a 1ª divisão): as matrizes e as tabelas, com a seção ("" = a fase única ou a 1ª
    fase; "Finalround", "Relegation", "Playoff round / Group A", "Serie 1"...), e as linhas cruas da 1ª divisão."""
    res = {}
    for t, todas in _temporadas(texto(arq)).items():
        linhas = _primeira(todas, t)
        mats, tabs = [], []
        secao, i = "", 0
        while i < len(linhas):
            l = linhas[i]
            s = l.strip()
            ns = _secao(s, secao) if s else None
            if ns is not None:
                secao = ns
                i += 1
                continue
            if secao in ("Descartada", "Fim"):
                i += 1
                continue
            toks = s.split()
            prox = next((x for x in linhas[i + 1:i + 3] if x.strip()), "")
            if len(toks) >= 2 and all(SIGLA.match(x) for x in toks) and "***" in prox:
                corpo = []
                k = i + 1
                while k < len(linhas) and (not linhas[k].strip() or CELULA.search(linhas[k])):
                    if NOTA_MATRIZ.search(linhas[k]):
                        break
                    if linhas[k].strip():
                        corpo.append(linhas[k])
                    elif corpo:
                        break
                    k += 1
                mz = _matriz(l, corpo)
                mz["secao"] = secao
                mats.append(mz)
                tb = [x["tabela"] for x in mz["linhas"] if x["tabela"]]
                if tb:
                    for p, x in enumerate(tb, 1):
                        x.update(posicao=p, ajuste=None, resto="", meio=False)
                    tabs.append({"secao": secao, "linhas": tb})
                i = k
                continue
            m = LINHA_TAB.match(l)
            if m:
                pos, nome, jj, v, e, d, p, gp, gc, resto = m.groups()
                if not tabs or tabs[-1]["secao"] != secao or tabs[-1].get("_fechada"):
                    tabs.append({"secao": secao, "linhas": []})
                ant = tabs[-1]["linhas"]
                posicao = int(pos) if pos and pos.isdigit() else (ant[-1]["posicao"] if ant and not pos else None)
                ant.append({"posicao": posicao, "nome": re.sub(r"\s+", " ", nome.strip()), "jogos": int(jj),
                            "vitorias": int(v), "empates": int(e), "derrotas": int(d),
                            "pontos": float(p.replace(",", ".")) if "," in p else int(p), "meio": "," in p,
                            "gols_pro": int(gp) if gp else None, "gols_contra": int(gc) if gc else None, "ajuste": None,
                            "resto": resto.strip(), "excluido": pos == "-"})
                i += 1
                continue
            if tabs and tabs[-1]["linhas"] and not tabs[-1].get("_fechada") and tabs[-1]["secao"] == secao:
                tabs[-1]["_fechada"] = True   # (a linha que não é da tabela fecha a tabela: a 2ª de 1913/14 é outra)
            i += 1
        for tb in tabs:
            tb.pop("_fechada", None)
        res[t] = {"matrizes": mats, "tabelas": tabs, "linhas": linhas}
    return res


def campeoes(arq: Path) -> dict[str, str]:
    """luxchamp.html: "1909/10  Racing Club"; "not held" e "season abandoned" ficam de fora."""
    res = {}
    for m in re.finditer(r"^(\d{4})/(\d{2})\s+(\S.*?)\s*$", texto(arq), re.M):
        if re.search(r"not held|abandoned", m.group(3)):
            continue
        res[f"{m.group(1)}/{m.group(2)}"] = m.group(3).strip()
    return res


# ------------------------------------------------------------------ páginas de temporada (copiado de rsssf_mlt.py)
# fim da parte da 1ª divisão: a copa, a 2ª divisão, a artilharia, os links do fim
FIM = re.compile(r"(?i)^(luxembourg cup\b|cup final|cup \d{4}|cup$|second level|ehrenpromotion|promotion ?/ ?relegation|"
                 r"promotion playoff|topscorers?\b(?!\s*\(regular)|top ?scorers|goalscorers|list of (final tables|champions)|"
                 r"about this document|super ?cup|coupe de luxembourg|division of honour|ehrendivision|"
                 r"division [b-c2]\b|division 2|reserve teams|challenge stein|deuxi[eè]me division)")
NUM_G = r"(\d+)\s*-\s*(\d+)"
LINHA_TAB_P = re.compile(r"^\s*(\d+[. ]|\s{2,})\s*(\S.*?[^\W\d_].*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+" + NUM_G +
                         r"\s+(-?\d+)(.*)$")
LINHA_TAB_TRACO = re.compile(r"^\s*(\d+)\s+(\S.*?[^\W\d_].*?)\s+(\d+)\s+(\d+)-\s*(\d+)-\s*(\d+)\s+(\d+)\s+(\d+)-\s*(\d+)(.*)$")


def _inicio(linhas: list[str]) -> int:
    for i, l in enumerate(linhas):
        if re.match(r"(?i)^\s*(final tables?:?|table:|table at abandonment|regular stage\s*$|round\s+1\b)", l) or \
                LINHA_TAB_P.match(l):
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


SECOES_TAB = re.compile(r"(?i)^(regular stage|first stage|final stage|championship\b[^\d]*|champions competition|"
                        r"play ?-?offs? for the championship|title play ?-?off|relegation\b[^\d]*|"
                        r"play ?-?offs? for relegation|group [ab12])\.?\s*:?\s*$")


def nova_secao(s: str, titulos: list[str]) -> list[str] | None:
    """Os títulos de seção depois de uma linha de título ("Championship Playoff", "Relegation Playoffs" + "Group 1",
    "Relegation competition, group A", "Play off for relegation." + "Group A"); None se a linha não é título."""
    if not SECOES_TAB.match(s):
        return None
    s = s.rstrip(".: ")
    if re.match(r"(?i)^group [ab12]$", s):
        return [titulos[0], s] if titulos and re.search(r"(?i)relegation", titulos[0]) else [s]
    return [s]


def tabelas(t: str) -> list[dict]:
    """As tabelas da 1ª divisão, na ordem da página, com o título da seção ("Championship Playoff / Final Table",
    "Relegation Playoff, group A / Table"); a mesma tabela repetida (antes e depois das rodadas) fica uma vez só."""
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
        m = LINHA_TAB_P.match(l)
        if m and not re.match(r"(?i)^round\b", s):
            pos, nome, j, v, e, d, gp, gc, p, resto = m.groups()
            aj = re.search(r"\[\s*([+-])\s*(\d+)\s*\]", resto)
            pos = pos.strip(". ") or (str(linhas[-1]["posicao"]) if linhas else "")
            if not pos:
                continue
            linhas.append({"posicao": int(pos), "nome": re.sub(r"\s+", " ", nome.strip()), "jogos": int(j),
                           "vitorias": int(v), "empates": int(e), "derrotas": int(d), "gols_pro": int(gp),
                           "gols_contra": int(gc), "pontos": int(p),
                           "ajuste": int(aj.group(1) + aj.group(2)) if aj else None, "resto": resto.strip()})
            continue
        m = LINHA_TAB_TRACO.match(l)   # (1993/94 a 1995/96: "  1 Avenir Beggen   18  12-  3-  3   27  48-20")
        if m:
            pos, nome, j, v, e, d, p, gp, gc, resto = m.groups()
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
        ns = nova_secao(s, titulos)
        if ns is not None:
            titulos = ns
    fecha()
    return res


JOGO = re.compile(r"^(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+(\S.*?)\s*(\[.*\]?|\(.*\)|aet)?\s*$")
AWD = re.compile(r"^(\S.*?)\s+(awd|w/o|o/w)\s+(\S.*?)\s*(\[.*)?$")


def jogos(t: str, temporada: str) -> list[dict]:
    """Os jogos da página: as rodadas da liga e as fases finais, cada um com a seção ("", "Championship Playoff",
    "Relegation Playoff, group A")."""
    res, rodada, data = [], None, None
    iv = None   # (D-228: o intervalo de datas da rodada, "Round 5 [Oct 2,3]")
    inc = None   # (D-246: o dia com "?" da linha de data)
    titulos: list[str] = []
    for l in _corpo(t):
        s = l.strip()
        if not s:
            continue
        m = re.match(r"(?i)^(?:round|roudn)\s+(\d+)\b\s*(\[[^\]]*\])?", s)
        if m and not l[0].isspace():
            rodada = int(m.group(1))
            data = data_colchete(m.group(2), temporada)
            iv = None if data else intervalo_colchete(m.group(2), temporada)
            inc = dia_incerto(m.group(2), temporada) if not data and not iv else None   # (D-246: "Round 7 [Oct 26?]")
            data = data or inc
            continue
        sem_data = re.sub(r"\s*\[.*$", "", s).strip()
        ns = nova_secao(sem_data, titulos) if not l[0].isspace() and not re.search(r"\d\s*-\s*\d", sem_data) else None
        if ns is not None:
            titulos = ns
            rodada = None
            mb = re.search(r"\[.*?\]", s)
            data = data_colchete(mb.group(0), temporada) if mb else None
            iv = None if data or not mb else intervalo_colchete(mb.group(0), temporada)
            inc = dia_incerto(mb.group(0), temporada) if mb and not data and not iv else None   # (D-246)
            data = data or inc
            continue
        if re.match(r"(?i)^(final tables?|table|table at abandonment|halfway table)\s*:?\s*$", s):
            rodada = None
            continue
        if s.startswith("[") and not l[0].isspace() and re.match(r"^\[[A-Za-z]+\.?\s+\d", s):
            data = data_colchete(s, temporada)
            iv = None if data else intervalo_colchete(s, temporada)
            inc = dia_incerto(s, temporada) if not data and not iv else None   # (D-246: "[Nov 29?]")
            data = data or inc
            continue
        if s.startswith("[") and l[0].isspace() and res:
            res[-1]["gols_txt"] = ((res[-1]["gols_txt"] or "") + " " + s).strip()
            continue
        if l[0].isspace() and res and res[-1]["gols_txt"] and "]" not in res[-1]["gols_txt"]:
            res[-1]["gols_txt"] += " " + s   # (os autores que continuam na linha de baixo)
            continue
        if re.match(r"^\s*\d+[. ]", l) or re.match(r"(?i)^(nb|cross)", s):
            continue
        if rodada is None:
            continue
        if re.search(r"\s(abd|ppd|n/p)\s|xxx", s):   # (o jogo interrompido ou adiado, refeito depois)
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
            continue
        a, gm, gv, b, nota = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
        if re.search(r"\d+-\d+\s*$", a):
            continue
        b = re.split(r"\s{3,}", b)[0]   # (o fim de uma nota da linha de cima à direita: "Swift Hesperange   to thunderstorm]")
        notas = re.findall(r"\[([^\]]*)\]?", nota or "")
        d_jogo = next((data_colchete(n, temporada) for n in notas if data_colchete(n, temporada)), None)
        nota_txt = "; ".join(n.strip() for n in notas if not data_colchete(n, temporada)) or \
            ((nota or "").strip("() ") if nota and not notas else None)
        res.append({"rodada": rodada, "data": d_jogo or data, "intervalo": None if d_jogo or data else iv,
                    "m": a.strip(), "v": b.strip(), "gm": int(gm), "gv": int(gv),
                    "nota": awd or nota_txt, "secao": " / ".join(titulos), "gols_txt": None, "awd": bool(awd),
                    "mando": True, "data_incerta": bool(inc) and not d_jogo and data == inc})
    return res


def autores(txt: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Kevin Sammut 63; Patrick Giua 14og, Daniel Rheuma 43og]" -> (gols do mandante, gols do visitante), cada gol
    (jogador, minuto, acréscimo, tipo); antes do ";", os do mandante (o gol contra fica do lado de quem ganhou o gol). Sem
    ";", de quem marcou (o outro fez 0). None se a conta não fecha com o placar (copiado de coleta/mlt-1/rsssf_mlt.py)."""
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
