"""Leitor das páginas de temporada da RSSSF do Kosovo (tablesk/kosovo97.html ... kosovo2026.html).

Só o trecho da Superliga: da primeira tabela até a copa, a Liga e Parë ou a barragem com ela ("Promotion/Relegation
Playoff", "Relegation Playoff (Balotazh)"). Em 2004/05 e 2005/06, o "Championship Playoff" e o "Relegation Playoff" (os
grupos finais) fazem parte da liga.

- tabelas(t): as tabelas do trecho, na ordem, com a nota que vem depois dos pontos ("Champions", "Relegated", "[-3]");
- rodadas(t): os jogos, com a seção (o grupo final), a rodada, a data (a do dia, ou a da rodada quando é um dia só), o
  placar e o W.O. ("A awd B [awarded 3-0, originally 2-0]"), a nota entre colchetes (que pode continuar nas linhas de
  baixo, à direita do jogo seguinte) e os autores dos gols (a linha recuada de baixo, entre colchetes, que pode ocupar
  mais de uma linha).
As páginas vêm em windows-1252 (algumas em UTF-8); o travessão (0x96) e o apóstrofo curvo viram "-" e "'".
"""
from __future__ import annotations

import html
import re
from pathlib import Path

MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
INICIO = re.compile(r"^\s*(Reported Final Table|Final Table|Table)s?:\s*$")
# o fim da Superliga na página: a copa, a supercopa, a 2ª divisão e as barragens com ela
FIM = re.compile(r"^\s*(Cup\b|Kupa\b|Super ?Cup|Super Kupa|Second Level|Liga e Par|Promotion/Relegation|Promotion Playoff|"
                 r"Relegation Playoff \(|Relegation/Promotion|Play-?off for)", re.I)
SECOES = re.compile(r"^\s*(Championship Playoff|Relegation Playoff)\s*$", re.I)
LINHA_TAB = re.compile(r"^\s*(\d+|-)\.\s*(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\b\s*(.*)$")
# linha de jogo: "Prishtina  3-2 Besa", "Kosova (P) awd Prishtina", "Llapi abd Kosova (P)", "Vllaznia n/p Vjosa"
JOGO = re.compile(r"^(\S.*?)\s+(?:(\d+)\s*-\s*(\d+)|(awd|abd|n/p|ppd|canc))\s+(\S.*)$")


def texto(arq: Path) -> str:
    raw = arq.read_bytes()
    try:
        t = raw.decode("utf-8")
    except UnicodeDecodeError:
        t = raw.decode("cp1252", errors="replace")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    return t.replace("–", "-").replace("—", "-").replace("’", "'").replace("´", "'").replace("`", "'")


def trecho(txt: str) -> list[str]:
    """As linhas da Superliga: da 1ª tabela ("Final Table:", "Table:", "Reported Final Table:") até o fim (FIM)."""
    linhas = txt.split("\n")
    # (a 1ª tabela ou a 1ª rodada: em 1999/00 a 14ª rodada vem antes da tabela)
    i = min([k for k, l in enumerate(linhas) if INICIO.match(l) or re.match(r"^Round \d+", l.strip())][:1] or [len(linhas)])
    res = []
    for l in linhas[i:]:
        if FIM.match(l):
            break
        res.append(l)
    return res


def tabelas(linhas: list[str]) -> list[list[dict]]:
    res, cur = [], []
    for l in linhas:
        m = LINHA_TAB.match(l)
        if m:
            pos, nome, j, v, e, d, gp, gc, p, resto = m.groups()
            # (" -.Hysi": o clube que desistiu no meio da temporada, sem posição, no fim)
            cur.append({"posicao": int(pos) if pos != "-" else len(cur) + 1, "nome": nome.strip(" ."), "jogos": int(j), "vitorias": int(v),
                        "empates": int(e), "derrotas": int(d), "gols_pro": int(gp), "gols_contra": int(gc),
                        "pontos": int(p), "resto": resto.strip()})
        elif cur and l.strip() and not re.match(r"^[-_=\s]+$", l):
            res.append(cur)
            cur = []
    if cur:
        res.append(cur)
    return res


def _data(s: str, ano0: int) -> str | None:
    """"Aug 22" -> "1997-08-22" (de julho em diante, o ano de início); com mais de um dia ("Sep 13,14", "Oct 22-24", "Apr
    30, May 1") ou com "?", None."""
    m = re.match(r"^\s*([A-Z][a-z]{2})\s+(\d{1,2})\s*$", s or "")
    if not m or m.group(1) not in MESES:
        return None
    mes = MESES[m.group(1)]
    return f"{ano0 if mes >= 7 else ano0 + 1}-{mes:02d}-{int(m.group(2)):02d}"


def _lado(s: str) -> str:
    """O nome do clube: até dois espaços seguidos (à direita pode vir o resto de uma nota da linha de cima)."""
    return re.split(r"\s{2,}", s.strip())[0].strip()


def rodadas(linhas: list[str], ano0: int) -> list[dict]:
    res = []
    secao, rodada, data = "", None, None
    nota_aberta = None   # o jogo cuja nota "[...", sem fechar, continua nas linhas de baixo
    autor_aberto = None  # o jogo cujos autores "[...", sem fechar, continuam nas linhas de baixo
    for l in linhas:
        st = l.strip()
        if not st:
            continue
        if autor_aberto is not None:
            autor_aberto["autores"] += " " + st
            if "]" in st:
                autor_aberto["autores"] = autor_aberto["autores"].strip()
                autor_aberto = None
            continue
        m = SECOES.match(l)
        if m:
            secao = m.group(1)
            continue
        if LINHA_TAB.match(l) or re.match(r"^[-_=\s]+$", st):
            continue
        m = re.match(r"^Round (\d+)\s*(?:\[(.*?)\]?)?\s*$", st)
        if m:
            rodada, data = int(m.group(1)), _data(m.group(2) or "", ano0)
            nota_aberta = None
            continue
        m = re.match(r"^\[([A-Z][a-z]{2}\s*\d[^\]]*)\]\s*$", st)
        if m and l[:1] != " ":
            data = _data(m.group(1), ano0)   # "[Aug 7]": a data dos jogos de baixo (None com mais de um dia)
            continue
        if l[:1] == " " and st.startswith("[") and res:   # autores do jogo de cima
            j = res[-1]
            j["autores"] = st
            if "]" not in st:
                autor_aberto = j
            continue
        m = JOGO.match(st) if l[:1] != " " and not st.startswith("NB") else None   # (o jogo começa na coluna 0)
        if not m or rodada is None:
            if nota_aberta is not None and l[:1] == " ":
                nota_aberta["nota"] += " " + st.rstrip("]").strip()
                if "]" in st:
                    nota_aberta = None
            continue
        a, gm, gv, esp, resto = m.groups()
        # o resto: "Besa  [awarded 3-0, originally 0-0;" ou "Vëllaznimi         Prishtina fielded a suspended player]"
        nota = ""
        b = resto
        k = resto.find("[")
        if k >= 0:
            b, nota = resto[:k], resto[k + 1:]
        partes = re.split(r"\s{2,}", b.strip())
        b = partes[0].strip()
        resto_dir = " ".join(partes[1:]).strip()   # a continuação da nota do jogo de cima
        if nota_aberta is not None and resto_dir:
            nota_aberta["nota"] += " " + resto_dir.rstrip("]").strip()
            if "]" in resto_dir:
                nota_aberta = None
        elif nota_aberta is not None and "]" in resto_dir + nota:
            nota_aberta = None
        fechou = "]" in nota
        nota = nota.split("]")[0].strip()
        j = {"secao": secao, "rodada": rodada, "data": data, "a": _lado(a), "b": b, "gm": int(gm) if gm else None,
             "gv": int(gv) if gv else None, "especial": esp, "nota": nota or None, "autores": None, "campo": None}
        res.append(j)
        if nota and not fechou:
            nota_aberta = j
    for j in res:   # o placar dado e o de campo, pela nota do W.O.
        n = j["nota"] or ""
        aw = re.search(r"(?i)award(?:ed)?\s+(\d+)\s*[-:]\s*(\d+)", n)
        orig = re.search(r"(?i)(?:originally|abandoned at|abd at)\s+(\d+)\s*[-:]\s*(\d+)", n)
        if j["especial"] == "awd" and aw:
            j["gm"], j["gv"] = int(aw.group(1)), int(aw.group(2))
        if orig:
            j["campo"] = (int(orig.group(1)), int(orig.group(2)))
        if j["especial"] is None and aw:   # "2-0 [awarded 3-0?]": o placar dado fica de fora (a nota diz)
            j["dado"] = (int(aw.group(1)), int(aw.group(2)))
    return res


def jogo_data(s: str, ano0: int) -> str | None:
    return _data(s, ano0)
