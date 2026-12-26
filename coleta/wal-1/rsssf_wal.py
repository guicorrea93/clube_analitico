"""Leitor da RSSSF para o País de Gales (tablesw): a lista de campeões (walchamp.html) e as páginas de temporada (wal93.html
= 1992/93 ... wal09.html = 2008/09, wal2010.html = 2009/10 ... wal2026.html = 2025/26: o ano do FIM).

O que cada página traz (só a 1ª divisão: a leitura para na copa e nas divisões de baixo, e pula os play-offs de vaga
europeia):
- as tabelas: " 1. Bangor City   38 27  7  4  96- 26  88", " 1.Barry Town  32 23  7  2 82-23 76", " 1  Cwmbran Town  38  26
  9   3  69  22  87" (1992/93, os gols sem o traço), "Barry Town   (UEFA Cup)   40 30  7  3  92  23   97" (1995/96, sem a
  posição); o ajuste "[-1]" ou "-3pts"; na era do split, com o título da seção ("Regular Stage", "Championship Playoff",
  "Relegation Playoff"), as duas fases finais com os pontos acumulados;
- as rodadas desde 1998/99 ("Round 4 [Sep 12]", "[Aug 29]", "Bangor C   0-1 Rhayader T"), com os autores dos gols na
  linha de baixo ("  [Sharp 5, 24, 90pen, Jones 12; Hunt 13, 83]"), os adiados ("ppd"), as folgas ("bye"), os
  abandonados ("abd", jogados de novo: "[replay]") e os não disputados de 2019/20 ("[not played]");
- 1995/96: os jogos por data ("Saturday, 19th August, 1995." e "Aberystwyth   v. Flint Town   2-4 (330)", com o
  público);
- 1997/98: a matriz ("Cross-Table": o mandante é a linha, o visitante a coluna, na mesma ordem).

Uso como biblioteca:
  texto(arq) -> texto sem HTML
  campeoes(texto) -> {"1992/93": "Cwmbran Town", ...}
  tabelas(texto) -> [{"secao": str, "linhas": [{"posicao", "nome", "jogos", ..., "pontos", "ajuste", "resto"}]}]
  jogos(texto, temporada) -> [{"rodada", "data", "m", "v", "gm", "gv", "nota", "secao", "gols_txt", "publico",
                               "intervalo"}] ("intervalo": (1º dia, último, dúvida) da rodada de vários dias, D-228)
  cruzada(texto) -> os jogos da matriz de 1997/98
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
    """O ano de um mês da temporada: "1998/99" -> julho a dezembro em 1998, o resto em 1999."""
    return int(temporada[:4]) + (1 if mes < 7 else 0)


def data_colchete(txt: str | None, temporada: str) -> str | None:
    """"[Aug 27]", "[Apr 19, replay]" -> a data; "[Sep 18,19]", "[Sep 7-9]" (vários dias) e "[Mar 24?]" (dúvida) -> None."""
    if not txt:
        return None
    s = txt.strip().strip("[]").strip()
    m = re.match(r"^([A-Za-z]+)\.?\s+(\d{1,2})\s*(?:,\s*([^\d\s][^\]]*))?$", s)
    if not m or not mes_de(m.group(1)):
        return None
    mes = mes_de(m.group(1))
    return data_valida(ano_do_mes(temporada, mes), mes, int(m.group(2)))


def dia_incerto(txt: str | None, temporada: str) -> str | None:
    """D-246 (26/12/2026): "[Mar 24?]", "[Jan 22 ?]", "[16 Oct?]" -> o dia (fica, com "data incerta"); None se não for."""
    if not txt:
        return None
    s = txt.strip().strip("[]").strip()
    if not s.endswith("?"):
        return None
    s = s[:-1].strip()
    m = re.match(r"^([A-Za-z]+)\.?\s+(\d{1,2})$", s) or re.match(r"^(\d{1,2})\s+([A-Za-z]+)\.?$", s)
    if not m:
        return None
    mes_txt, dia = (m.group(1), m.group(2)) if m.group(1)[0].isalpha() else (m.group(2), m.group(1))
    mes = mes_de(mes_txt)
    return data_valida(ano_do_mes(temporada, mes), mes, int(dia)) if mes else None


def intervalo_colchete(txt: str | None, temporada: str) -> tuple[str, str, bool] | None:
    """Intervalo de datas (D-228): "[Sep 18,19]", "[Sep 7-9]", "[Mar 31-Apr 3?]", "[Nov 5/6]" -> (1º dia, último dia, dúvida:
    o "?" da RSSSF). None se não for um intervalo."""
    if not txt:
        return None
    s = txt.strip().strip("[]").strip()
    duvida = s.endswith("?")
    m = re.match(r"^([A-Za-z]+)\.?\s*(\d{1,2})((?:\s*(?:[-,/]|and)\s*(?:[A-Za-z]+\.?\s*)?\d{1,2})+)\s*\??$", s)
    if not m or not mes_de(m.group(1)):
        return None
    m1 = m2 = mes_de(m.group(1))
    dias = re.findall(r"(?:([A-Za-z]+)\.?\s*)?(\d{1,2})", m.group(3))
    for palavra, _ in dias:
        if palavra and palavra.lower() != "and":
            if not mes_de(palavra):
                return None
            m2 = mes_de(palavra)
    d1 = data_valida(ano_do_mes(temporada, m1), m1, int(m.group(2)))
    d2 = data_valida(ano_do_mes(temporada, m2), m2, int(dias[-1][1]))
    return (d1, d2, duvida) if d1 and d2 and d1 < d2 else None


def campeoes(t: str) -> dict[str, str]:
    """walchamp.html, parte "League of Wales": "1992/93  Cwmbran Town" (o campeão é a 1ª coluna)."""
    res = {}
    i = t.find("League of Wales")
    for m in re.finditer(r"^(\d{4})/(\d{2})\s+(\S.*?)(?:\s{2,}|\s*$)", t[i:], re.M):
        res.setdefault(f"{m.group(1)}/{m.group(2)}", m.group(3).strip())
    return res


# ------------------------------------------------------------------ a parte da 1ª divisão
# fim da parte da 1ª divisão: a copa, a 2ª divisão, a artilharia
FIM = re.compile(r"(?i)^(welsh cup|wales cup|fa of wales cup|faw (invitation|premier|trophy)|cup tournaments|league[- ]cup|"
                 r"wales league cup|second level|third level|wales second level|topscorers?|top ?scorers|goalscorers|"
                 r"division 1 champions|list of (final tables|champions)|about this document)")
# play-offs de vaga europeia (fora do escopo): pulados até a próxima seção da liga
PLAYOFF = re.compile(r"(?i)^(uefa |europa league|conference league|european|uefa cup)\s*(play-?offs?|qualification)?")
SECAO = re.compile(r"(?i)^(regular stage|championship playoff|relegation playoff)\s*$")
NUM = r"(\d+)\s*-?\s*(\d+)"
LINHA_TAB = re.compile(r"^\s*(?:(\d+)[.]?\s*)?(\S.*?[^\W\d_].*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-?\s*(\d+)\s+(-?\d+)"
                       r"(\s.*)?$")


def _inicio(linhas: list[str]) -> int:
    """A primeira linha da 1ª divisão (as páginas novas abrem com o menu: "League of Wales", "Cup Tournaments", ...)."""
    for i, l in enumerate(linhas):
        if re.match(r"(?i)^\s*(final tables?:?|final table|regular stage\s*$|round\s+1\b|first division\s*$|results:|"
                    r"(konica )?league of wales \d{4}-\d{2})", l) or LINHA_TAB.match(l):
            return i
    return 0


def _corpo(t: str) -> list[str]:
    linhas = t.split("\n")
    res, pulando = [], False
    for l in linhas[_inicio(linhas):]:
        s = l.strip()
        if FIM.match(s) and not l[:1].isspace():
            break
        if PLAYOFF.match(s) and not l[:1].isspace() and not re.search(r"\d\s*-\s*\d", s):
            pulando = True
            continue
        if pulando and SECAO.match(s):
            pulando = False
        if not pulando:
            res.append(l)
    return res


def _linha_tab(l: str) -> dict | None:
    m = LINHA_TAB.match(l)
    if not m:
        return None
    pos, nome, j, v, e, d, gp, gc, p, resto = m.groups()
    j, v, e, d = int(j), int(v), int(e), int(d)
    if re.match(r"(?i)^(round|p\s+w)", nome.strip()):   # (a soma V+E+D nem sempre fecha: erros de digitação da RSSSF)
        return None
    resto = resto or ""
    aj = re.search(r"\[\s*([+-])\s*(\d+)\s*\]|(-\d+)\s*pts", resto)
    nome = re.sub(r"\s*\((?:uefa|inter|ecwc|relegated|champions)[^)]*\)\s*", " ", nome, flags=re.I)
    return {"posicao": int(pos) if pos else None, "nome": re.sub(r"\s+", " ", nome.strip()), "jogos": j, "vitorias": v,
            "empates": e, "derrotas": d, "gols_pro": int(gp), "gols_contra": int(gc), "pontos": int(p),
            "ajuste": (int(aj.group(1) + aj.group(2)) if aj.group(1) else int(aj.group(3))) if aj else None,
            "resto": resto.strip()}


def tabelas(t: str) -> list[dict]:
    """As tabelas da 1ª divisão, na ordem da página, com a seção ("Regular Stage", "Championship Playoff", "Relegation
    Playoff" ou ""); a mesma tabela repetida (antes e depois das rodadas) fica uma vez só."""
    res, linhas, secao = [], [], ""

    def fecha():
        nonlocal linhas
        if len(linhas) > 1:
            for k, x in enumerate(linhas, 1):   # (1995/96: sem a posição)
                if x["posicao"] is None:
                    x["posicao"] = linhas[k - 2]["posicao"] + 1 if k > 1 and linhas[k - 2]["posicao"] else k
            chave = [(x["nome"], x["pontos"]) for x in linhas]
            if not any(chave == [(y["nome"], y["pontos"]) for y in r["linhas"]] and r["secao"] == secao for r in res):
                res.append({"secao": secao, "linhas": linhas})
        linhas = []
    for l in _corpo(t):
        s = l.strip()
        x = _linha_tab(l)
        if x:
            linhas.append(x)
            continue
        if not s or re.match(r"^[-=\s]+$", s) or re.match(r"(?i)^p\s+w\s+d", s):
            continue
        fecha()
        if SECAO.match(s) and not l[:1].isspace():
            secao = SECAO.match(s).group(1).title()
    fecha()
    return res


JOGO = re.compile(r"^(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+(\S.*?)\s*(\[.*\]?|\(.*\)|aet)?\s*$")


def jogos(t: str, temporada: str) -> list[dict]:
    """Os jogos das rodadas da página (desde 1998/99), cada um com a seção ("" antes do split; "Regular Stage",
    "Championship Playoff", "Relegation Playoff" depois)."""
    if re.search(r"(?m)^\s*Results:\s*$", t) and re.search(r"(?m)^\s*\S.*?\s+v\.\s+\S", t):
        return jogos_por_data(t, temporada)
    res, rodada, data, iv = [], None, None, None
    secao = ""
    inc = None   # (D-246: o dia com "?" da linha de data)
    pula_nota = False   # (a nota de um jogo abandonado que continua na linha de baixo)
    for l in _corpo(t):
        s = l.strip()
        if not s:
            continue
        if pula_nota:
            if "]" in s:
                pula_nota = False
            continue
        if SECAO.match(s) and not l[0].isspace():
            secao = SECAO.match(s).group(1).title()
            rodada, data, iv = None, None, None
            continue
        m = re.match(r"(?i)^(?:round|roudn)\s+(\d+)\b\s*(\[.*\])?", s)
        if m and not l[0].isspace():
            rodada = int(m.group(1))
            data, iv = data_colchete(m.group(2), temporada), intervalo_colchete(m.group(2), temporada)   # (D-228)
            inc = dia_incerto(m.group(2), temporada) if not data and not iv else None   # (D-246)
            data = data or inc
            continue
        m = re.match(r"(?i)^moved matches\s*(\[.*\])?", s)
        if m:
            rodada, data, iv = None, data_colchete(m.group(1), temporada), intervalo_colchete(m.group(1), temporada)
            continue
        if re.match(r"(?i)^(final tables?|table)\s*:?\s*$", s) or _linha_tab(l):
            rodada, data, iv = None, None, None
            continue
        if s.startswith("[") and not l[0].isspace():
            data = None if "not played" in s else data_colchete(s, temporada)
            iv = intervalo_colchete(s, temporada)
            inc = dia_incerto(s, temporada) if not data and not iv else None   # (D-246: "[Mar 24?]")
            data = data or inc
            if "not played" in s:
                data = "nao_jogado"
            continue
        if res and l[0].isspace() and s.startswith("[") and res[-1].get("_aberto") is None:
            res[-1]["gols_txt"] = s
            res[-1]["_aberto"] = "]" not in s
            continue
        if res and l[0].isspace() and res[-1].get("_aberto"):
            res[-1]["gols_txt"] = (res[-1]["gols_txt"] + " " + s).strip()
            if "]" in s:
                res[-1]["_aberto"] = False
            continue
        if re.match(r"^(\S.*?)\s+(abd|ppd)\s+\S", s):
            if "[" in s and "]" not in s:
                pula_nota = True
            continue
        if rodada is None and data is None:
            continue
        mn = re.match(r"^(\S.*?)\s{2,}-\s+(\S.*?)\s*$", s)   # (2019/20: "Newtown   -  Barry", não disputado)
        if mn and data == "nao_jogado":
            res.append({"rodada": rodada, "data": None, "m": mn.group(1).strip(), "v": mn.group(2).strip(), "gm": None,
                        "gv": None, "nota": "not played", "secao": secao, "gols_txt": None, "publico": None,
                        "_aberto": False})
            continue
        m = JOGO.match(s)
        if not m or l[0].isspace():
            continue
        a, gm, gv, b, nota = m.group(1), m.group(2), m.group(3), m.group(4), m.group(5)
        if re.search(r"\d+-\d+\s*$", a) or re.search(r"\bbye\b", s):
            continue
        notas = re.findall(r"\[([^\]]*)\]?", nota or "")
        d_jogo = next((data_colchete(n, temporada) for n in notas if data_colchete(n, temporada)), None)
        nota_txt = "; ".join(n.strip() for n in notas if not data_colchete(n, temporada)) or \
            ((nota or "").strip("() ") if nota and not notas else None)
        res.append({"rodada": rodada, "data": d_jogo or (data if data != "nao_jogado" else None), "m": a.strip(),
                    "v": b.strip(), "gm": int(gm), "gv": int(gv), "nota": nota_txt, "secao": secao, "gols_txt": None,
                    "publico": None, "_aberto": None, "intervalo": None if d_jogo else iv,
                    "data_incerta": bool(inc) and not d_jogo and data == inc})
        if nota and "[" in nota and "]" not in nota:
            pula_nota = True
    for j in res:
        j.pop("_aberto", None)
    return res


def jogos_por_data(t: str, temporada: str) -> list[dict]:
    """1995/96: "Saturday, 19th August, 1995." e "Aberystwyth   v. Flint Town      2-4 (330)" (o público entre
    parênteses)."""
    res, data = [], None
    em = False
    for l in _corpo(t):
        s = l.strip()
        if re.match(r"(?i)^results:\s*$", s):
            em = True
            continue
        if not em or not s:
            continue
        m = re.match(r"(?i)^[a-z]+day,?\s+(\d{1,2})(?:st|nd|rd|th)?\s+([a-z]+),?\s+(\d{4})", s)
        if m and mes_de(m.group(2)):
            data = data_valida(int(m.group(3)), mes_de(m.group(2)), int(m.group(1)))
            continue
        m = re.match(r"^(\S.*?)\s+v\.?\s+(\S.*?)\s+(\d+)\s*-\s*(\d+)\s*(?:\((\d[\d,.]*)\))?\s*(.*)$", s)
        if m:
            pub = int(re.sub(r"\D", "", m.group(5))) if m.group(5) else None
            res.append({"rodada": None, "data": data, "m": m.group(1).strip(), "v": m.group(2).strip(),
                        "gm": int(m.group(3)), "gv": int(m.group(4)), "nota": m.group(6).strip() or None, "secao": "",
                        "gols_txt": None, "publico": pub})
    return res


def cruzada(t: str) -> list[dict]:
    """A matriz de 1997/98 ("Cross-Table"): "Bangor C   1-0 *** 1-4 ..." (mandante = a linha, visitante = a coluna, na
    ordem das linhas)."""
    linhas, em = [], False
    for l in t.split("\n"):
        if re.match(r"(?i)^\s*cross-?table", l):
            em = True
            continue
        if not em:
            continue
        m = re.match(r"^(\S.*?)\s+((?:(?:\*\*\*|\d+-\d+)\s*){5,})$", l.rstrip())
        if m:
            linhas.append((m.group(1).strip(), m.group(2).split()))
        elif linhas and l.strip() and not re.match(r"^[-=\s]+$", l):
            break
    res = []
    for i, (nome, toks) in enumerate(linhas):
        for k, tok in enumerate(toks[:len(linhas)]):
            if k == i or tok == "***":
                continue
            a, b = tok.split("-")
            res.append({"rodada": None, "data": None, "m": nome, "v": linhas[k][0], "gm": int(a), "gv": int(b), "nota": None,
                        "secao": "", "gols_txt": None, "publico": None, "matriz": True})
    return res


def autores(txt: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Sharp 5, 24, 90pen, Jones 12; Hunt 13, 83]" -> (gols do mandante, gols do visitante), cada gol (jogador, minuto,
    acréscimo, tipo); antes do ";", os do mandante (o gol contra fica do lado de quem ganhou o gol). Sem ";", de quem
    marcou (o outro fez 0). None se a conta não fecha com o placar ou se há dúvida ("og?") (copiado de
    coleta/mlt-1/rsssf_mlt.py)."""
    corpo = re.sub(r"^\[|\]\s*$", "", (txt or "").strip()).strip()
    if not corpo or "]" in corpo or "[" in corpo or "?" in corpo:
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
