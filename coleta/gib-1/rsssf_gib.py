"""Leitor das páginas de temporada da RSSSF de Gibraltar (tablesg/gib00.html ... gib2026.html), copiado do rsssf_kvx.py.

Só o trecho da 1ª divisão: da primeira tabela (ou da 1ª rodada) até as copas (Rock Cup, Premier Cup, Pepe Reyes Cup), a
2ª divisão ("Second Level", "Second Division", "Division 2") ou a barragem com ela ("Promotion/Relegation Playoff").
Desde 2019/20, as seções "Regular Stage", "Championship Group" e "Challenge Group" fazem parte da liga.

- tabelas(linhas): as tabelas do trecho, na ordem, com a nota que vem depois dos pontos ("Champions", "Relegated", "[C]");
- rodadas(linhas, ano0): os jogos, com a seção, a rodada (a da página e a ordem do cabeçalho "Round" na página), a data (a
  do dia, a da rodada quando é um dia só, ou a da nota do jogo, "[Mar 28]", em 1999/00), o placar, a marca ("awd", "w/o",
  "o/w", "abd", "n/p" para o "-" não jogado, "ppd") e a nota entre colchetes (que pode continuar nas linhas de baixo, à
  direita do jogo seguinte ou da data seguinte).
Os jogos vêm em dois formatos: "Glacis United v Gibraltar Utd   2-1" (1999/00) e "Manchester U.   0-3   Gibraltar U.".
As páginas vêm em ASCII ou em ISO-8859-1 (gib02, gib04, gib2019); o travessão e o apóstrofo curvo viram "-" e "'".
"""
from __future__ import annotations

import html
import re
from pathlib import Path

MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
INICIO = re.compile(r"^\s*(Reported Final Table|Final Table|Table at abandonment|Table)s?:?\s*$", re.I)
# o fim da 1ª divisão na página: as copas, a 2ª divisão e a barragem com ela
FIM = re.compile(r"^\s*(Cup Tournaments|Cups?\b|Rock Cup|Premier Cup|Pepe Reyes|Super Cup|Second Level|Second Division|"
                 r"Division 2|Division 1 Cup|Gibraltar \d{4}/\d{2,4} \(|Promotion/Relegation|Promotion Playoff|"
                 r"Relegation Playoff\s*$|Junior Division)", re.I)
SECOES = re.compile(r"^\s*(Regular Stage|Championship Group|Challenge Group)\s*$", re.I)
LINHA_TAB = re.compile(r"^\s*(\d+|-)\.\s*(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\b\s*(.*)$")
# a linha do clube empatado com o de cima, sem a posição ("   Saint Joseph's FC  21 12 2 7 36-18 38", 2014/15; "   Europa  6
# 4 1 1 17- 8  9  Playoff", 1950/51)
LINHA_SEM_POS = re.compile(r"^\s+([A-Z][^:\d]*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\b\s*(.*)$")
# jogo: "Manchester U.   0-3   Gibraltar U.", "Glacis U.  awd  Rock Wolves", "Lincoln FC  w/o College Cosmos", "St Joseph's
# -  Glacis U." (não jogado); e o de 1999/00: "Glacis United v Gibraltar Utd   2-1"
JOGO = re.compile(r"^(\S.*?)\s+(?:(\d+)\s*-\s*(\d+)|(awd|abd|w/o|o/w|n/p|ppd|canc|-))\s+(\S.*)$")
JOGO_V = re.compile(r"^(\S.*?)\s+v\s+(\S.*?)\s{2,}(\d+)\s*-\s*(\d+)\s*(.*)$")
DATA_LINHA = re.compile(r"^\[((?:[A-Z][a-z]{2}\b|date|tba)[^\]]*)\]\s*(.*)$")


def texto(arq: Path) -> str:
    raw = arq.read_bytes()
    try:
        t = raw.decode("utf-8")
    except UnicodeDecodeError:
        t = raw.decode("cp1252", errors="replace")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    return t.replace("–", "-").replace("—", "-").replace("’", "'").replace("´", "'").replace("`", "'")


def trecho(txt: str) -> list[str]:
    """As linhas da 1ª divisão: da 1ª tabela ("Final Table:", "Table:") ou da 1ª rodada até o fim (FIM)."""
    linhas = txt.split("\n")
    i = min([k for k, l in enumerate(linhas) if INICIO.match(l) or re.match(r"^Round \d+", l.strip())][:1] or [len(linhas)])
    # (desde 2019/20, a seção "Regular Stage" vem logo antes da 1ª tabela)
    if i > 0 and SECOES.match(linhas[i - 1]):
        i -= 1
    res = []
    for l in linhas[i:]:
        if FIM.match(l):
            break
        res.append(l)
    return res


def tabelas(linhas: list[str]) -> list[list[dict]]:
    res, cur = [], []
    secao = ""
    for l in linhas:
        m_s = SECOES.match(l)
        if m_s:
            secao = m_s.group(1)
        m = LINHA_TAB.match(l)
        m2 = LINHA_SEM_POS.match(l) if cur and not m else None
        if m2:   # (empatado com o de cima: a mesma posição)
            m = m2
            pos = str(cur[-1]["posicao"])
            nome, j, v, e, d, gp, gc, p, resto = m.groups()
        elif m:
            pos, nome, j, v, e, d, gp, gc, p, resto = m.groups()
        if m:
            cur.append({"posicao": int(pos) if pos != "-" else len(cur) + 1, "nome": nome.strip(" ."), "jogos": int(j),
                        "vitorias": int(v), "empates": int(e), "derrotas": int(d), "gols_pro": int(gp),
                        "gols_contra": int(gc), "pontos": int(p), "resto": resto.strip(), "secao": secao})
        elif cur and l.strip() and not re.match(r"^[-_=\s]+$", l):
            res.append(cur)
            cur = []
    if cur:
        res.append(cur)
    return res


def _data(s: str, ano0: int) -> str | None:
    """"Aug 22" -> "1997-08-22" (de julho em diante, o ano de início); "Aug 16, 2014" -> "2014-08-16"; com mais de um dia
    ("Oct 6-9", "Dec 3-17"), com "?" ou outro texto ("tba", "date?; inferred"), None."""
    m = re.match(r"^\s*([A-Z][a-z]{2})\s+(\d{1,2})(?:,\s*(\d{4}))?\s*$", s or "")
    if not m or m.group(1) not in MESES:
        return None
    mes = MESES[m.group(1)]
    ano = int(m.group(3)) if m.group(3) else (ano0 if mes >= 7 else ano0 + 1)
    return f"{ano}-{mes:02d}-{int(m.group(2)):02d}"


def dia_incerto(s: str, ano0: int) -> str | None:
    """D-246 (26/12/2026): "Apr 19?" -> "2001-04-19" (o dia fica, com "data incerta"); "May ?" e o resto, None."""
    m = re.match(r"^\s*([A-Z][a-z]{2})\s+(\d{1,2})\s*\?\s*$", s or "")
    return _data(f"{m.group(1)} {m.group(2)}", ano0) if m else None


def intervalo(s: str, ano0: int) -> tuple[str, str] | None:
    """D-228 (Guilherme, 25/12/2026): (1º dia, último dia) do intervalo de datas que a RSSSF dá no lugar da data ("Oct 6-9",
    "Dec 3-17", "Feb 21,22", "Nov 29-Dec 1"); None se não for intervalo."""
    m = re.match(r"^\s*([A-Z][a-z]{2})\s+(\d{1,2})((?:\s*[-,]\s*(?:[A-Z][a-z]{2}\s+)?\d{1,2})+)\s*$", s or "")
    if not m or m.group(1) not in MESES:
        return None
    m1 = m2 = MESES[m.group(1)]
    dias = re.findall(r"(?:([A-Z][a-z]{2})\s+)?(\d{1,2})", m.group(3))
    for palavra, _ in dias:
        if palavra:
            if palavra not in MESES:
                return None
            m2 = MESES[palavra]
    d1 = f"{ano0 if m1 >= 7 else ano0 + 1}-{m1:02d}-{int(m.group(2)):02d}"
    d2 = f"{ano0 if m2 >= 7 else ano0 + 1}-{m2:02d}-{int(dias[-1][1]):02d}"
    return (d1, d2) if d1 < d2 else None


def dias_intervalo(iv: tuple[str, str]) -> str:
    """"6 e 9/10"; se atravessa o mês, "30/11 e 01/12"."""
    a1, m1, d1 = iv[0].split("-")
    a2, m2, d2 = iv[1].split("-")
    if (a1, m1) == (a2, m2):
        return f"{int(d1)} e {int(d2)}/{m2}"
    return f"{d1}/{m1} e {d2}/{m2}"


def texto_intervalo(iv: tuple[str, str]) -> str:
    """Observação do jogo sem data (D-228): "data entre 6 e 9/10 (a página dá só o intervalo)"."""
    return f"data entre {dias_intervalo(iv)} (a página dá só o intervalo)"


def _lado(s: str) -> str:
    """O nome do clube: até dois espaços seguidos (à direita pode vir o resto de uma nota da linha de cima)."""
    return re.split(r"\s{2,}", s.strip())[0].strip()


def rodadas(linhas: list[str], ano0: int) -> list[dict]:
    res = []
    secao, rodada, data, ordem = "", None, None, 0
    iv = None   # (D-228: o intervalo de datas dos jogos de baixo, "Round 1 [Oct 6-9]", "[Nov 3-6]")
    nota_aberta = None   # o jogo cuja nota "[...", sem fechar, continua nas linhas de baixo

    def continua(txt: str) -> None:
        nonlocal nota_aberta
        if nota_aberta is None or not txt:
            return
        nota_aberta["nota"] = (nota_aberta["nota"] + " " + txt.split("]")[0].strip()).strip()
        if "]" in txt:
            nota_aberta = None
    inc = None   # (D-246: o dia com "?" da linha de data)
    for l in linhas:
        st = l.strip()
        if not st:
            continue
        m = SECOES.match(l)
        if m:
            secao, rodada = m.group(1), None
            continue
        if LINHA_TAB.match(l) or re.match(r"^[-_=\s]+$", st) or INICIO.match(l):
            continue
        m = re.match(r"^Round (\d+)\s*(?:\[(.*?)\]?)?\s*:?\s*$", st)
        if m:
            ordem += 1
            rodada, data = int(m.group(1)), _data(m.group(2) or "", ano0)
            iv = intervalo(m.group(2) or "", ano0)
            inc = dia_incerto(m.group(2) or "", ano0) if not data and not iv else None   # (D-246)
            data = data or inc
            nota_aberta = None
            continue
        m = DATA_LINHA.match(st)
        if m and l[:1] == "[":   # "[Aug 7]": a data dos jogos de baixo; à direita, o resto da nota do jogo de cima
            data, iv = _data(m.group(1), ano0), intervalo(m.group(1), ano0)
            inc = dia_incerto(m.group(1), ano0) if not data and not iv else None   # (D-246: "[Apr 19?]")
            data = data or inc
            continua(m.group(2).strip())
            continue
        if l[:1] == " ":   # linha recuada: o resto da nota do jogo de cima, ou uma nota a mais ("[att: 772]")
            if nota_aberta is not None:
                continua(st)
            elif st.startswith("[") and res:
                j = res[-1]
                j["nota"] = "; ".join(x for x in (j["nota"], st.strip("[] ")) if x)
            continue
        if rodada is None or re.match(r"^NB\b", st):
            continue
        a = b = gm = gv = esp = None
        resto = ""
        mv = JOGO_V.match(st)
        if mv:
            a, b, gm, gv, resto = mv.group(1), mv.group(2), int(mv.group(3)), int(mv.group(4)), mv.group(5)
        else:
            mj = JOGO.match(st)
            if not mj:
                if re.match(r"^\S.*?\s+bye\s*$", st):   # (o clube que folga na rodada)
                    continue
                continue
            a, gm_, gv_, esp, resto = mj.groups()
            gm, gv = (int(gm_), int(gv_)) if gm_ else (None, None)
            if esp == "-":
                esp = "n/p"
        # o resto: "Rock Wolves   [awarded 0-0 win to Glacis U.]" ou "St Joseph's FC   fielded ineligible player]" (a
        # continuação da nota do jogo de cima, à direita)
        nota = ""
        k = resto.find("[")
        if k >= 0:
            resto, nota = resto[:k], resto[k + 1:]
        partes = re.split(r"\s{2,}", resto.strip())
        if b is None:
            b = partes[0].strip()
            dir_ = " ".join(partes[1:]).strip()
        else:
            dir_ = resto.strip()
        if nota_aberta is not None and dir_:
            continua(dir_)
        elif nota_aberta is not None and not nota:
            nota_aberta = None
        fechou = "]" in nota
        nota = nota.split("]")[0].strip()
        d_jogo = _data(nota, ano0) if nota else None   # ("[Mar 28]" depois do placar: a data do jogo, 1999/00)
        j = {"secao": secao, "rodada": rodada, "ordem_rodada": ordem, "data": d_jogo or data,
             "intervalo": None if d_jogo or data else iv, "a": _lado(a), "b": b,
             "gm": gm, "gv": gv, "especial": esp, "nota": None if d_jogo else (nota or None), "campo": None,
             "autores": None, "data_incerta": bool(inc) and not d_jogo and data == inc}
        res.append(j)
        if nota and not fechou and not d_jogo:
            nota_aberta = j
    for j in res:   # o placar dado e o de campo, pela nota do W.O.
        n = j["nota"] or ""
        aw = re.search(r"(?i)award(?:ed)?\s+(\d+)\s*[-:]\s*(\d+)", n)
        orig = re.search(r"(?i)(?:originally|abandoned at|abd at)\s+(\d+)\s*[-:]\s*(\d+)", n)
        if j["especial"] in ("awd", "w/o", "o/w") and aw and aw.group(1) != aw.group(2):
            j["gm"], j["gv"] = int(aw.group(1)), int(aw.group(2))
        if orig:
            j["campo"] = (int(orig.group(1)), int(orig.group(2)))
    return res
