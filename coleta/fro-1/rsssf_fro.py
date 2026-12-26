"""Leitor da RSSSF para as Ilhas Faroé (tablesf): a lista de tabelas de 1942 a 1999 (farhist.html, com os jogos do torneio
de 1942 a 1946) e as páginas de temporada (far47.html ... far09.html, far2010.html ...). Copiado de coleta/isl-1/rsssf_isl.py
e adaptado.

farhist.html, uma seção por ano (a linha só com o ano): de 1942 a 1946, o torneio por fases ("Regional Stage" com os grupos
"Eystan", "Sunnan", "Vestan", "Miðjan", "Interregional Stage", "National Stage"), com as datas ("[Jun 21]"), os jogos
("KÍ (Klaksvík)            5-2 EB (Eiði)"), os W.O. ("Royn (Hvalba)  w/o SVB (Sandvík)"), as folgas ("TB (Tvøroyri) bye") e
as tabelas dos grupos sem os jogos; de 1947 a 1999, a tabela final (" 1.SÍ (Sórvagur)  6  4  1  1  9- 6  9") e as notas.

Páginas de temporada: a tabela final ("Final Table:") e os jogos rodada a rodada ("Round 1", "[May 18]", "MB  0-3 VB"),
com os autores dos gols na linha de baixo ("  [Kari Helmsdal 23, Pall Kurberg 37]"; "N.N." é o autor desconhecido) e os
W.O. ("B36  awd SÍF  [awarded 0-0 win to B36]"). Dois formatos à parte, com o hífen entre os clubes: 1991 ("All
results:", "KÍ Klaksvík  - B36 Tórshavn     3-0", sem rodada) e 1995 ("GI - Sumba/VB 3-0 (FF: 2-1)", por rodada). De 1992
a 1994 e em 2011 e 2012, a página só tem a tabela (e a matriz). Desde 2005 a página traz depois a copa e as divisões de
baixo: a leitura para na primeira seção que não é da 1ª divisão.

Uso como biblioteca:
  texto(arq) -> texto sem HTML
  hist(arq) -> {ano: {"tabelas": [[linha, ...], ...], "notas": [str], "texto": str}}
  torneio(texto_da_secao, ano) -> {"jogos": [...], "tabelas": {(fase, grupo): [linha, ...]}, "notas": [...]}
  jogos(texto, ano) -> [{"rodada", "data", "m", "v", "gm", "gv", "nota", "secao", "gols_txt", "awd", "venc_awd",
                         "intervalo"}] ("intervalo": (1º dia, último) da rodada de vários dias, D-228)
  tabelas(texto) -> [[linha, ...], ...] (as tabelas da 1ª divisão)
  autores(txt, gm, gv) -> (gols do mandante, gols do visitante) ou None
"""
from __future__ import annotations

import html
import re
from datetime import date
from pathlib import Path

NOMES_MES = ["january", "february", "march", "april", "may", "june", "july", "august", "september", "october", "november",
             "december"]
# erro de digitação da página da temporada: (página, trecho errado, trecho certo, motivo)
CORRIGE_TEXTO = [
    ("far2026", "B36           2- EB/Streymur", "B36           2-1 EB/Streymur",
     "far2026, rodada 1: \"B36 2- EB/Streymur\", sem o gol do visitante; os autores da própria linha (2 do B36 e 1 do "
     "EB/Streymur) e o ogol dão 2-1"),
    ("far67", "TB             3-1 \nB36            bye", "TB             3-1 VB\nB36            bye",
     "far67, rodada 8: \"TB 3-1\" sem o visitante; o B36 de folga e o KÍ x HB na mesma rodada deixam o VB, e a matriz da "
     "Wikipédia dá TB 3-1 VB"),
    ("far00", "Round 7 [May 289", "Round 7 [May 28]",
     "far00, rodada 7: \"[May 289\" (o colchete trocado por um 9); a rodada 6 é de 21/05 e a 8 de 04/06"),
]


def texto(arq: Path) -> str:
    b = arq.read_bytes()
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("cp1252", errors="replace")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\x96", "-").replace("–", "-")
    for pg, errado, certo, _ in CORRIGE_TEXTO:
        if arq.stem == pg:
            t = t.replace(errado, certo)
    return t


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


# ------------------------------------------------------------------ farhist.html
LINHA_HIST = re.compile(r"^\s*(\d+)\.\s*(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\b(.*)$")


def _linha_tab(m) -> dict:
    pos, nome, j, v, e, d, gp, gc, p, resto = m.groups()
    return {"posicao": int(pos), "nome": nome.strip(), "jogos": int(j), "vitorias": int(v), "empates": int(e),
            "derrotas": int(d), "gols_pro": int(gp), "gols_contra": int(gc), "pontos": int(p), "resto": resto.strip()}


def hist(arq: Path) -> dict[str, dict]:
    t = texto(arq)
    t = t.split("list of champions")[0]
    partes = re.split(r"(?m)^(\d{4})\s*$", t)
    res = {}
    for i in range(1, len(partes), 2):
        ano, sec = partes[i], partes[i + 1]
        tabs, linhas, notas = [], [], []
        for l in sec.split("\n"):
            s = l.strip()
            m = LINHA_HIST.match(l)
            if m:
                x = _linha_tab(m)
                if linhas and x["posicao"] <= linhas[-1]["posicao"]:
                    tabs.append(linhas)
                    linhas = []
                linhas.append(x)
                continue
            if s and not re.match(r"^[-=\s]+$", s) and s != "all results":
                notas.append(s)
        if linhas:
            tabs.append(linhas)
        res[ano] = {"tabelas": tabs, "notas": notas, "texto": sec}
    return res


# o jogo do torneio: "KÍ (Klaksvík)            5-2 EB (Eiði)", "Royn (Hvalba)  w/o SVB (Sandvík)", "TB (Tvøroyri)  bye"
JOGO_T = re.compile(r"^(\S.*?\))\s+(\d+)-(\d+)\s+(\S.*?\))\s*(\[.*\])?\s*$")
WO_T = re.compile(r"^(\S.*?\))\s+(w/o|o/w)\s+(\S.*?\))\s*$")
BYE_T = re.compile(r"^(\S.*?\))\s+bye\s*$")
FASES_T = {"regional stage": "Fase regional", "interregional stage": "Fase inter-regional",
           "national stage": "Fase nacional"}
GRUPOS_T = ("Eystan", "Sunnan", "Vestan", "Miðjan")


def torneio(sec: str, ano: int) -> dict:
    """O torneio de 1942 a 1946 na farhist: as fases, os grupos (com as subfases: "Semifinal", "Final", "Sunnan A",
    "First Legs", "Playoff"), as datas e os jogos. "w/o" e "o/w" ficam como estão (quem ganhou o W.O. sai da Wikipédia)."""
    jogos, tabelas, notas, byes = [], {}, [], []
    fase, grupo, sub, data = None, None, None, None
    for l in sec.split("\n"):
        s = l.strip()
        if not s:
            continue
        if s.lower() in FASES_T:
            fase, grupo, sub, data = FASES_T[s.lower()], None, None, None
            continue
        mg = re.match(r"^(Eystan|Sunnan|Vestan|Miðjan)\b\s*(.*)$", s)
        if mg and not JOGO_T.match(s):
            grupo = mg.group(1)
            sub = mg.group(2).strip() or None   # ("Sunnan A", "Sunnan Semifinal")
            data = None
            continue
        if s.startswith("NB:") or (notas and l.startswith("    ")):
            notas.append(s)
            continue
        m = LINHA_HIST.match(l)
        if m:
            tabelas.setdefault((fase, grupo, sub), []).append(_linha_tab(m))
            continue
        # cabeçalho de subfase com a data: "Semifinal [Jul 26]", "Final [Sep 19, Torshavn]", "Second Legs [Jul 19]",
        # "Final Replay [Sep 26, Torshavn]", "Playoff [Jul 25]"; a data sozinha: "[Jun 21]"
        mh = re.match(r"^([A-Z][A-Za-z ]+?)\s*(\[([A-Za-z]+)\.?\s+(\d{1,2})(?:,\s*([^\]]+))?\])?\s*$", s)
        md = re.match(r"^\[([A-Za-z]+)\.?\s+(\d{1,2})(?:,\s*([^\]]+))?\]\s*$", s)
        if md:
            data = data_valida(ano, mes_de(md.group(1)), int(md.group(2)))
            continue
        if mh and not JOGO_T.match(s) and not WO_T.match(s) and not BYE_T.match(s):
            sub = mh.group(1).strip()
            data = data_valida(ano, mes_de(mh.group(3)), int(mh.group(4))) if mh.group(2) else None
            continue
        m = JOGO_T.match(s)
        if m:
            jogos.append({"fase": fase, "grupo": grupo, "sub": sub, "data": data, "m": m.group(1).strip(),
                          "v": m.group(4).strip(), "gm": int(m.group(2)), "gv": int(m.group(3)), "wo": None,
                          "nota": (m.group(5) or "").strip("[] ") or None})
            continue
        m = WO_T.match(s)
        if m:
            jogos.append({"fase": fase, "grupo": grupo, "sub": sub, "data": data, "m": m.group(1).strip(),
                          "v": m.group(3).strip(), "gm": None, "gv": None, "wo": m.group(2), "nota": None})
            continue
        m = BYE_T.match(s)
        if m:
            byes.append((fase, grupo, sub, m.group(1).strip()))
            continue
        notas.append(s)
    return {"jogos": jogos, "tabelas": tabelas, "notas": notas, "byes": byes}


# ------------------------------------------------------------------ páginas de temporada
JOGO = re.compile(r"^(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+(\S.*?)\s*(\[.*\]?|\(.*\))?\s*$")
# o formato com o hífen entre os clubes (1991 e 1995): "KÍ Klaksvík  - B36 Tórshavn     3-0", "GI - Sumba/VB 3-0 (FF: 2-1)"
JOGO_HIFEN = re.compile(r"^(\S.*?)\s+-\s+(\S.*?)\s+(\d+)-(\d+)\s*(\(.*\))?\s*$")
AWD = re.compile(r"^(\S.*?)\s+awd\s+(\S.*?)\s*(\[.*)$")
FIM_LIGA = re.compile(r"(?i)^\s*(cup tournaments\s*$|cup \d{4}|cup\s*:?\s*$|cup final|super ?cup|league cup|"
                      r"[1-5]\. ?deild\s*$|2nd division|second division|second level|2nd level|third level|"
                      r"promotion.?relegation|relegation play-?off|faroe islands cup|list of champions)")
DATA = re.compile(r"^\[([A-Za-z]+)\.?\s+(\d{1,2})(?:\s*,\s*([^\]\d][^\]]*))?\]\s*$")   # ("[May 18,19]": dois dias, sem data)


def _data(txt: str, ano: int) -> tuple[str | None, str | None]:
    """"[Jun 12]" ou "[Aug 31, Tórshavn]" -> ("1957-08-31", "Tórshavn")."""
    m = DATA.match(txt.strip())
    if not m or not mes_de(m.group(1)):
        return None, None
    return data_valida(ano, mes_de(m.group(1)), int(m.group(2))), (m.group(3) or "").strip() or None


def intervalo_de(txt: str | None, ano: int) -> tuple[str, str] | None:
    """Intervalo de datas entre colchetes (D-228): "[Jun 28,29]", "[Apr 25-26]", "[Jun 28-Jul 5]" -> (1º dia, último dia).
    None se não for um intervalo."""
    m = re.match(r"^\[([A-Za-z]+)\.?\s*(\d{1,2})((?:\s*(?:[-,/]|and)\s*(?:[A-Za-z]+\.?\s*)?\d{1,2})+)\s*\]$", (txt or "").strip())
    if not m or not mes_de(m.group(1)):
        return None
    m1 = m2 = mes_de(m.group(1))
    dias = re.findall(r"(?:([A-Za-z]+)\.?\s*)?(\d{1,2})", m.group(3))
    for palavra, _ in dias:
        if palavra and palavra.lower() != "and":
            if not mes_de(palavra):
                return None
            m2 = mes_de(palavra)
    d1, d2 = data_valida(ano, m1, int(m.group(2))), data_valida(ano, m2, int(dias[-1][1]))
    return (d1, d2) if d1 and d2 and d1 < d2 else None


def jogos(t: str, ano: int) -> list[dict]:
    res, rodada, data, secao, iv = [], None, None, "liga", None
    em_rodadas = pausa = tabela = False
    for l in t.split("\n"):
        s = l.strip()
        if not s:
            continue
        # (o índice do começo da página, "Effodeildin / Cup / 1. deild", vem antes da tabela: a liga acaba na primeira
        # seção de fora depois dela)
        # (antes das rodadas, só o título de seção sem os dois-pontos: "Cup Final:" e "Promotion/Relegation Playoff:" de
        # 1995 e 1998 vêm entre a tabela e as rodadas)
        if (em_rodadas or tabela and not s.endswith(":")) and FIM_LIGA.match(s) and not l[0].isspace():
            break
        if re.match(r"(?i)^(final )?tables?\b", s) and not em_rodadas:
            tabela = True
        if em_rodadas and re.match(r"(?i)^(top ?scorers|(final )?table\b)", s):
            pausa = True   # (a tabela repetida no fim e os artilheiros: a liga acabou)
            continue
        if pausa:
            continue
        m = re.match(r"(?i)^round\s+(\d+)\b\s*(\[.*\])?", s)
        if m and not l[0].isspace():
            rodada, em_rodadas, secao = int(m.group(1)), True, "liga"
            data = _data(m.group(2), ano)[0] if m.group(2) else None
            iv = intervalo_de(m.group(2), ano) if m.group(2) else None   # (D-228: "Round 9 [Jun 28,29]")
            continue
        if re.match(r"(?i)^all results\s*:?\s*$", s):
            em_rodadas = True
            continue
        # a data sozinha na linha ("[Jun 12]"); a linha recuada só é data com o nome de um mês de verdade e um dia que
        # existe (os autores dos gols também vêm entre colchetes)
        d_, _ = _data(s, ano) if s.startswith("[") else (None, None)
        if d_ or (not l[0].isspace() and s.startswith("[") and (DATA.match(s) or re.match(r"^\[\s*\]$", s))):
            data, iv = d_, None
            em_rodadas = True
            continue
        if not l[0].isspace() and intervalo_de(s, ano):   # (o intervalo sozinho na linha, "[Jun 28,29]": D-228)
            data, iv, em_rodadas = None, intervalo_de(s, ano), True
            continue
        if not em_rodadas:
            continue
        if res and (l[0].isspace() or s.startswith("[")) and (s.startswith("[") or (res[-1].get("gols_txt") and
                                                                                    "]" not in res[-1]["gols_txt"])):
            if not JOGO.match(s):
                res[-1]["gols_txt"] = ((res[-1].get("gols_txt") or "") + " " + s).strip()   # autores do jogo de cima
                continue
        if re.match(r"^\s*\d+\.", l) or re.match(r"^[-=\s]+$", s):   # (linha de tabela, sublinhado)
            continue
        if re.search(r"\sabd\s", s):   # (abandonado: "TB  abd KÍ  [abandoned at 0-0 in 68', KÍ walked off]")
            continue
        awd, venc = None, None
        ma = AWD.match(s)
        if ma:
            pl = re.search(r"(?i)awarded (\d+)-(\d+)", ma.group(3))
            if not pl:
                continue
            awd = ma.group(3).strip("[] ")
            mv = re.search(r"(?i)win to (.+?)\s*$", awd)
            venc = mv.group(1).strip() if mv else None
            s = f"{ma.group(1)}  {pl.group(1)}-{pl.group(2)}  {ma.group(2)}"
        mh = JOGO_HIFEN.match(s)
        if mh and not l[0].isspace():
            res.append({"rodada": rodada, "data": data, "m": mh.group(1).strip(), "v": mh.group(2).strip(),
                        "gm": int(mh.group(3)), "gv": int(mh.group(4)),
                        "nota": (mh.group(5) or "").strip("() ") or None, "secao": secao, "gols_txt": None,
                        "awd": False, "venc_awd": None})
            continue
        m = JOGO.match(s)
        if not m or l[0].isspace() and not awd:
            continue
        nota = (m.group(5) or "").strip() or None
        res.append({"rodada": rodada, "data": data, "m": m.group(1).strip(), "v": m.group(4).strip(),
                    "gm": int(m.group(2)), "gv": int(m.group(3)), "nota": awd or (nota.strip("[]() ") if nota else None),
                    "secao": secao, "gols_txt": None, "awd": bool(awd), "venc_awd": venc,
                    "anulado": bool(nota and re.search(r"(?i)annul", nota)),   # (1953 e 1964: "[annulled]")
                    "intervalo": None if data or (nota and _data(nota, ano)[0]) else iv})
    return res


def matriz(t: str) -> list[dict]:
    """A matriz de 1993 ("CROSS TABLE    1   2 ...", " 1.GI   xxx 0-0 3-1 ...  18 11  6  1  32-14  28"): as colunas na
    ordem das linhas; cada célula é o jogo do clube da linha em casa. Sem rodada e sem data."""
    linhas = []
    dentro = False
    for l in t.split("\n"):
        if re.match(r"(?i)^\s*cross ?table\s+1\s+2\b", l):
            dentro = True
            continue
        if dentro:
            m = re.match(r"^\s*(\d+)\.(\S+(?: \S+)?)\s+((?:(?:\d+-\d+|xxx)\s+)+)", l)
            if not m:
                if linhas:
                    break
                continue
            linhas.append((m.group(2).strip(), m.group(3).split()))
    res = []
    for i, (a, cel) in enumerate(linhas):
        for k, c in enumerate(cel):
            mm = re.match(r"^(\d+)-(\d+)$", c)
            if mm and k < len(linhas) and k != i:
                res.append({"rodada": None, "data": None, "m": a, "v": linhas[k][0], "gm": int(mm.group(1)),
                            "gv": int(mm.group(2)), "nota": None, "secao": "liga", "gols_txt": None, "awd": False,
                            "venc_awd": None, "anulado": False})
    return res


def matriz_cruzada(t: str) -> list[dict]:
    """2011 e 2012 ("Cross-Table:"): dois quadros, o 1º com os dois turnos (um jogo em cada casa) e o 2º com os jogos a
    mais do 3º turno (a célula vazia é o jogo que não houve); as colunas na ordem das linhas, na posição do "---" da
    diagonal de cada linha. Sem rodada e sem data."""
    i = t.find("Cross-Table:")
    if i < 0:
        return []
    blocos, atual = [], []
    for l in t[i:].split("\n")[1:]:
        if "---" in l and re.match(r"^\S", l):
            atual.append(l.rstrip())
            continue
        if atual:
            blocos.append(atual)
            atual = []
        if len(blocos) == 2 or (l.strip() and "---" not in l):
            break
    res = []
    for bl in blocos:
        nomes = [re.match(r"^(\S.*?)\s{2,}", l).group(1) for l in bl]
        pos = [l.index("---") for l in bl]
        for i_, l in enumerate(bl):
            for k, p in enumerate(pos):
                mm = re.match(r"^(\d+)-(\d+)$", l[p:p + 5].strip())
                if mm and k != i_:
                    res.append({"rodada": None, "data": None, "m": nomes[i_], "v": nomes[k], "gm": int(mm.group(1)),
                                "gv": int(mm.group(2)), "nota": None, "secao": "liga", "gols_txt": None, "awd": False,
                                "venc_awd": None, "anulado": False})
    return res


LINHA_TAB = re.compile(r"^\s*(\d+)\.\s*(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)(.*)$")


def tabelas(t: str) -> list[list[dict]]:
    """As tabelas da 1ª divisão ("Final Table:"), até a primeira seção de fora (a copa, as divisões de baixo); a mesma
    tabela repetida (no começo e no fim da página) fica uma vez só."""
    corpo, comecou = [], False
    for l in t.split("\n"):
        if re.match(r"(?i)^\s*(round\s+\d+|(final\s+)?table\b)", l):
            comecou = True
        if comecou and FIM_LIGA.match(l) and not l[:1].isspace():
            break
        corpo.append(l)
    partes = re.split(r"(?im)^\s*(?:final\s+)?tables?\b[^\n]*:?\s*$", "\n".join(corpo))
    res = []
    for p in partes[1:]:
        linhas = []
        for l in p.split("\n"):
            m = LINHA_TAB.match(l)
            if not m:
                if linhas and l.strip() and not re.match(r"^\s*[-=\s]+$", l) and not l[:1].isspace():
                    break
                continue
            pos, nome, j, v, e, d, gp, gc, pts, resto = m.groups()
            if linhas and int(pos) < linhas[-1]["posicao"]:
                break
            linhas.append({"posicao": int(pos), "nome": nome.strip(), "jogos": int(j), "vitorias": int(v), "empates": int(e),
                           "derrotas": int(d), "gols_pro": int(gp), "gols_contra": int(gc), "pontos": int(pts),
                           "resto": resto.strip()})
        if linhas and not any([(x["nome"], x["pontos"]) for x in linhas] == [(y["nome"], y["pontos"]) for y in r]
                              for r in res):
            res.append(linhas)
    return res


def autores(txt: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Kari Helmsdal 23, Pall Kurberg 37; Eivin Dam 17, og 56]" -> (gols do mandante, gols do visitante), cada gol
    (jogador, minuto, acréscimo, tipo); antes do ";", os do mandante. Sem ";", de quem marcou (o outro fez 0). "Margo
    Petersen (2)": dois gols sem minuto; "Eydolvur Petersen (og)", "Oli Johannesen og": gol contra; "N.N.": autor
    desconhecido (o gol fica, sem o nome). None se a conta não fecha com o placar."""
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
            tok = re.sub(r"\s*\((og|pen)\)$", r" \1", tok)   # ("Eydolvur Petersen (og)" -> "Eydolvur Petersen og")
            if re.match(r"^N\.\s?N\.?$", tok):   # autor desconhecido
                gols.append((None, None, None, "normal"))
                continue
            mo = re.match(r"(?i)^(og|o\.g\.|own goal)\s*(\d+)?(?:\+(\d+))?'?$", tok)
            if mo:   # gol contra sem o nome ("og", "og 34")
                gols.append((None, int(mo.group(2)) if mo.group(2) else None, int(mo.group(3)) if mo.group(3) else None,
                             "contra"))
                continue
            mm = re.match(r"^([^\d()]+?)\s*\((\d)\)$", tok)
            if mm:   # "Margo Petersen (2)"
                gols += [(mm.group(1).strip(), None, None, "normal")] * int(mm.group(2))
                nome = mm.group(1).strip()
                continue
            m = re.match(r"^(.*?)\s*(\d+)(?:\+(\d*))?\s*'?\s*(pen|p|og|o\.g\.)?\.?$", tok, re.I)
            if not m:   # jogador sem minuto ("Ike", "Oli Johannesen og")
                mp = re.match(r"^([^\d\[\]()]+?)\s*(pen|og)?$", tok)
                if not mp:
                    return None
                tipo = {"pen": "penalti", "og": "contra"}.get(mp.group(2) or "", "normal")
                gols.append((mp.group(1).strip(), None, None, tipo))
                nome = mp.group(1).strip()
                continue
            if m.group(1):
                nome = m.group(1).strip()
            if not nome or re.search(r"\d", nome):
                return None
            tipo = {"pen": "penalti", "p": "penalti", "og": "contra", "o.g.": "contra"}.get((m.group(4) or "").lower(), "normal")
            gols.append((nome, int(m.group(2)) if int(m.group(2)) <= 130 else None,
                         int(m.group(3)) if m.group(3) else None, tipo))
        res.append(gols)
    if (len(res[0]), len(res[1])) != (gm, gv):
        return None
    return res[0], res[1]
