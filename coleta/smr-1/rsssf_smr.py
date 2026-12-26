"""Leitor das páginas de temporada da RSSSF do campeonato samarinês (tabless/sanm86.html ... sanm2026.html).

Da página: as tabelas (de cada grupo e fase: "Girone A", "Gruppo B", "Q1"...) e os jogos, na ordem da página, com a fase da
RSSSF ("liga" para a fase de liga ou de grupos; "playoff" para o play-off do título), a 1ª ou 2ª fase de liga (2018/19 e
2019/20), o título da rodada ("Round 8 [intergirone]", "Third Round", "Final"), o grupo, a data (a do colchete da rodada ou
da linha de data, quando é um dia só), o placar, os pênaltis, a prorrogação, o W.O. ("awd"), o jogo abandonado ("abd") e
os autores dos gols (o colchete das linhas seguintes). A leitura para na Coppa Titano (a copa, depois da liga).

Formatos: até 1994/95, a tabela e o play-off ("SS Juvenes   4-2 SS Montevito   [aet]"); 1995/96, as "giornate"
("1.giornata:  Tre Fiori - Folgore  0-3 awd (orig. 1-0)"); desde 1996/97, as rodadas ("Round 1", "[Sep 14]",
"Virtus       1-0 Faetano"). Os nomes vêm separados do resto da linha por dois espaços ou mais.

Uso: ler(texto, ano_inicio) -> {"tabelas": [...], "jogos": [...]}
"""
from __future__ import annotations

import re

MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
# fim da liga: a copa e a supercopa (as primeiras linhas das páginas desde 2010/11 são o índice e não contam)
FIM = re.compile(r"(?i)^\s*(coppa\b|san marino cup|cup final|trofeo federale|supercoppa|goalscorers)")
PLAYOFF = re.compile(r"(?i)^\s*(championship\s+play-?offs?:?|play-?offs?:?|play-?off stage|third phase|final stage)\s*$")
FASE1 = re.compile(r"(?i)^\s*(first phase|regular season|regular stage)\s*$")
FASE2 = re.compile(r"(?i)^\s*(second phase)\s*$")
GRUPO = re.compile(r"(?i)^\s*(?:girone|gruppo|group)\s+([AB12])\b\s*:?\s*(?:\(.*\))?\s*$|^\s*(Q[12])\s*$")
INTER = re.compile(r"(?i)^\s*intergirone\s*$")
TAB_TITULO = re.compile(r"(?i)^\s*(reported\s+)?(final\s+)?tables?(\s+at abandonment)?:?\s*$|^\s*halfway table:?\s*$|"
                        r"^\s*serie a-?[12]:?\s*$|^\s*(?:girone|gruppo|group)\s+([AB])\s+table:?\s*$")
# linha de tabela: " 1.SC Faetano (Faetano)   16  10  6  0  48-15  26  Champions"; 1995/96: "1.      Societa ...  18 10 3 5 29-20 33*"
LINHA_TAB = re.compile(r"^\s*(\d+)\.\s*(\S.*?\S)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\*?(.*)$")
# título de rodada (o resto da linha pode ter a data e notas entre colchetes ou parênteses)
RODADA = re.compile(r"(?i)^\s*((?:round|roudn)\s+\d+(?:\s+(?:losers|winners))?|\d+\.\s*giornata|first round|second round|"
                    r"third round|fourth round|fifth round|sixth round|seventh round|quarter-?finals?|semi-?finals?(?:\s+5-8)?|"
                    r"preliminary final|final|seventh place match|fifth place match|third place match|first legs?|"
                    r"second legs?)\b:?(\s*(?:[\[(:-].*)?)$")
DATA = re.compile(r"^\s*\[([A-Z][a-z]{2})\s+(\d{1,2})((?:\s*[,-]\s*\d{1,2})*)(?:[;,][^\]]*)?\]\s*(\[.*\])?\s*$")
NOME = r"[A-Z][\w'./]*(?: [\w'./()]+)*"
# jogo: "Virtus       1-0 Faetano  [nota]" (os nomes separados do resto por dois espaços ou mais, ou pelo colchete)
JOGO = re.compile(rf"^(?:\s*\d+\.giornata:)?\s*({NOME}?)\s+(\d+)\s*[-–]\s*(\d+)(\s+awd)?\s+({NOME})(?:\s{{2,}}|\s*$|\s+(?=\[))(.*)$")
JOGO_ESP = re.compile(rf"^\s*({NOME})\s+(awd|abd|n/p)\s+({NOME})(?:\s{{2,}}|\s*$|\s+(?=\[))(.*)$")
# 1995/96 e o play-off de 1994/95: "Tre Fiori - Folgore   0-3 awd (orig. 1-0)", "Cosmos       2-3 Fiorita"
JOGO_TRACO = re.compile(rf"^(?:\s*\d+\.giornata:)?\s*({NOME})\s+-\s+({NOME})\s+(\d+)\s*-\s*(\d+)(\s+awd)?(.*)$")
BYE = re.compile(r"(?i)^\s*\S.*?\s+bye\s*$")


def _data(mes: str, dia: str, ano_inicio: int) -> str | None:
    m = MESES.get(mes)
    if not m:
        return None
    return f"{ano_inicio if m >= 7 else ano_inicio + 1}-{m:02d}-{int(dia):02d}"


def _data_colchete(txt: str, ano_inicio: int) -> tuple[bool, str | None]:
    """A data de um colchete "[Sep 14]" (um dia só); "[Mar 1,2]" é de dois dias (sem data). (achou, data)"""
    for m in re.finditer(r"\[([^\]]*)\]", txt or ""):
        # (só o colchete que começa pelo mês: "[postponed from Feb 26,27]" e "[losers Apr 23 vs winners May 1]" não são a
        # data do jogo)
        d = re.match(r"^\s*([A-Z][a-z]{2})\s+(\d{1,2})((?:\s*[,-]\s*\d{1,2})*)\b", m.group(1))
        if d and d.group(1) in MESES:
            return True, (None if d.group(3).strip() else _data(d.group(1), d.group(2), ano_inicio))
    return False, None


def intervalo_colchete(txt: str, ano_inicio: int) -> tuple[str, str] | None:
    """D-228 (Guilherme, 25/12/2026): (1º dia, último dia) do colchete de dois dias ou mais ("[Mar 1,2]", "[Dec 8, 9]",
    "[May 24,26]"), que fica sem data; None no colchete de um dia só ou sem data."""
    for m in re.finditer(r"\[([^\]]*)\]", txt or ""):
        d = re.match(r"^\s*([A-Z][a-z]{2})\s+(\d{1,2})((?:\s*[,-]\s*\d{1,2})*)\b", m.group(1))
        if d and d.group(1) in MESES:
            if not d.group(3).strip():
                return None
            d1 = _data(d.group(1), d.group(2), ano_inicio)
            d2 = _data(d.group(1), re.findall(r"\d{1,2}", d.group(3))[-1], ano_inicio)
            return (d1, d2) if d1 < d2 else None
    return None


def dias_intervalo(iv: tuple[str, str]) -> str:
    """"1 e 2/03"; se atravessa o mês, "30/11 e 01/12"."""
    a1, m1, d1 = iv[0].split("-")
    a2, m2, d2 = iv[1].split("-")
    if (a1, m1) == (a2, m2):
        return f"{int(d1)} e {int(d2)}/{m2}"
    return f"{d1}/{m1} e {d2}/{m2}"


def texto_intervalo(iv: tuple[str, str]) -> str:
    """Observação do jogo sem data (D-228): "data entre 1 e 2/03 (a página dá só o intervalo)"."""
    return f"data entre {dias_intervalo(iv)} (a página dá só o intervalo)"


def _nota(resto: str) -> tuple[str, bool, tuple | None]:
    """O colchete depois do placar: (texto, prorrogação, pênaltis (gols do mandante, do visitante) ou None)."""
    txt = " ".join(re.findall(r"\[([^\]]*)\]?", resto or "")) or (resto or "").strip()
    aet = bool(re.search(r"(?i)\baet\b|a\.e\.t", txt))
    pen = None
    m = re.search(r"(?i)(?:\b([A-Z][\w ]*?)\s+)?(\d+)\s*-\s*(\d+)\s*(?:on\s+)?pen", txt)
    if m:
        pen = (int(m.group(2)), int(m.group(3)), (m.group(1) or "").strip() or None)
    return txt.strip(), aet, pen


def ler(texto: str, ano_inicio: int) -> dict:
    linhas = texto.replace("\r", "").split("\n")
    # o índice do topo das páginas desde 2010/11 ("Campionato Dilettanti 2012/13 / Coppa Titano 2012/13"): começa depois dele
    inicio = 0
    cd = [i for i, l in enumerate(linhas) if re.match(r"(?i)^\s*campionato dilettanti", l)]
    if len(cd) >= 2:
        inicio = cd[1] + 1
    tabelas, jogos = [], []
    modo, fase, grupo, rodada, data, perna = "liga", 1, None, None, None, None
    intervalo = None   # (D-228: o intervalo de datas que vale para os jogos de baixo, no lugar da data)
    tab = None
    ultimo = None
    seq = 0
    bloco = None   # o bloco de tabelas aberto por "Final Tables:" (vale até a 1ª rodada ou o 1º jogo)
    aberto = None   # o jogo com a nota entre colchetes ainda aberta
    for n, l in enumerate(linhas[inicio:], inicio + 1):
        s = l.rstrip()
        # a nota do jogo de cima que continua no fim desta linha, depois de dois espaços ou mais ("Murata  3-2 Tre Penne
        # fielded Gabriele Capicchioni]", "[Sep 30]   nationality; required are two]")
        # (2018/19: a nota continua em duas linhas, a de outro jogo e a da data)
        if aberto is not None and aberto["ate"] >= n - 1:
            partes = re.split(r"\s{2,}", s.strip())
            if len(partes) > 1 and "[" not in partes[-1] and "]" not in partes[-1][:-1] and \
                    not re.fullmatch(r"\d+\s*-\s*\d+.*|bye", partes[-1]) and re.search(r"[a-z]{3}", partes[-1]):
                aberto["nota"] = (aberto["nota"] + " " + partes[-1].rstrip("] ").strip()).strip()
                aberto["ate"] = n
                if partes[-1].endswith("]"):
                    aberto = None
                s = s[:s.rindex(partes[-1])].rstrip()
            else:
                aberto = None
        if not s.strip():
            tab = None if tab is not None and tab["linhas"] else tab
            continue
        if FIM.match(s):
            break
        if "|" in s and not s.strip().startswith("["):   # o índice das fases ("First Phase | Second Phase")
            continue
        if PLAYOFF.match(s):
            modo, grupo, rodada, data, perna, tab, bloco = "playoff", None, None, None, None, None, None
            continue
        if FASE2.match(s):
            modo, fase, grupo, rodada, data, tab, bloco = "liga", 2, None, None, None, None, None
            continue
        if FASE1.match(s):
            modo, fase, grupo, rodada, data, tab, bloco = "liga", 1, None, None, None, None, None
            continue
        mt = TAB_TITULO.match(s)
        if mt:
            tipo = "a2" if "serie a-2" in s.lower() or "serie a2" in s.lower() else (
                "meio" if "halfway" in s.lower() else ("abandono" if "abandonment" in s.lower() else "final"))
            if mt.group(4):
                grupo = mt.group(4).upper()
            bloco = tipo
            tab = {"tipo": tipo, "fase": fase, "grupo": None if tipo == "a2" else (grupo if mt.group(4) or fase == 2 else None),
                   "linhas": [], "linha": n, "modo": modo}
            tabelas.append(tab)
            continue
        mg = GRUPO.match(s)
        if mg:
            grupo = (mg.group(1) or mg.group(2)).upper()
            grupo = {"1": "Q1", "2": "Q2"}.get(grupo, grupo) if fase == 2 else grupo
            if tab is not None and not tab["linhas"]:
                tab["grupo"] = grupo
            elif bloco is not None and bloco != "a2":   # outra tabela do bloco (o grupo B depois do A)
                tab = {"tipo": bloco, "fase": fase, "grupo": grupo, "linhas": [], "linha": n, "modo": modo}
                tabelas.append(tab)
            elif fase == 2 and modo == "liga":   # 2018/19: "Q1" e depois "Final Table:"
                pass
            continue
        if INTER.match(s):
            grupo = None
            continue
        ml = LINHA_TAB.match(s)
        if ml and (tab is not None or bloco is not None):
            if tab is None:
                tab = {"tipo": bloco, "fase": fase, "grupo": grupo, "linhas": [], "linha": n, "modo": modo}
                tabelas.append(tab)
            resto = ml.group(10)
            aj = re.search(r"\[\s*([+-]\d+)\s*\]", resto)
            tab["linhas"].append({"pos": int(ml.group(1)), "nome": ml.group(2).strip(), "j": int(ml.group(3)),
                                  "v": int(ml.group(4)), "e": int(ml.group(5)), "d": int(ml.group(6)),
                                  "gp": int(ml.group(7)), "gc": int(ml.group(8)), "pts": int(ml.group(9)),
                                  "ajuste": int(aj.group(1)) if aj else 0, "resto": resto.strip()})
            continue
        if re.match(r"^\s*-[ -]+$", s):
            continue
        mgi = re.match(r"^\s*(\d+)\.\s*giornata:", s)   # 1995/96: a rodada e o 1º jogo dela na mesma linha
        if mgi:
            rodada, data, tab, bloco = f"{mgi.group(1)}.giornata", None, None, None
        mr = RODADA.match(s)
        if mr and not JOGO.match(s) and not JOGO_TRACO.match(s):
            nome = re.sub(r"\s+", " ", mr.group(1)).strip()
            resto = mr.group(2)
            if re.match(r"(?i)(first|second) legs?", nome):
                perna = 1 if nome.lower().startswith("first") else 2
            else:
                rodada, perna = nome, None
                grupo = None if modo == "playoff" or re.search(r"(?i)inter", resto or "") else grupo
                if re.search(r"(?i)inter", resto or ""):
                    grupo = None
            achou, d = _data_colchete(resto, ano_inicio)
            perna_ = re.match(r"(?i)(first|second) legs?", nome)
            data = d if achou else (None if not perna_ else data)
            intervalo = intervalo_colchete(resto, ano_inicio) if achou else (None if not perna_ else intervalo)
            tab = bloco = None
            continue
        md = DATA.match(s)
        if md:
            data = None if md.group(3).strip() else _data(md.group(1), md.group(2), ano_inicio)
            intervalo = intervalo_colchete(s, ano_inicio)
            continue
        if re.match(r"^\s*(\[[^\]]*\]\s*)+$", s) and _data_colchete(s, ano_inicio)[0]:
            data = _data_colchete(s, ano_inicio)[1]   # "[round 2 winners] [Apr 23]" (1998/99)
            intervalo = intervalo_colchete(s, ano_inicio)
            continue
        mj = JOGO.match(s)
        mtr = None if mj else JOGO_TRACO.match(s)
        me = None if (mj or mtr) else JOGO_ESP.match(s)
        if mj or mtr or me:
            seq += 1
            tab = bloco = None
            if mj:
                m_, gm, gv, awd, v_, resto = mj.group(1), int(mj.group(2)), int(mj.group(3)), bool(mj.group(4)), mj.group(5), mj.group(6)
            elif mtr:
                m_, v_, gm, gv, awd, resto = mtr.group(1), mtr.group(2), int(mtr.group(3)), int(mtr.group(4)), bool(mtr.group(5)), mtr.group(6)
            else:
                m_, esp, v_, resto = me.group(1), me.group(2), me.group(3), me.group(4)
                gm = gv = None
                awd = esp == "awd"
            nota, aet, pen = _nota(resto)
            j = {"seq": seq, "linha": n, "modo": modo, "fase": fase, "grupo": grupo if modo == "liga" else None,
                 "rodada_rs": rodada, "perna": perna, "data": data, "intervalo": None if data else intervalo, "m": m_.strip(), "v": v_.strip(), "gm": gm, "gv": gv,
                 "awd": awd, "esp": me.group(2) if me else None, "nota": nota, "aet": aet, "pen": pen, "gols_txt": None,
                 "nota_aberta": (resto or "").count("[") > (resto or "").count("]")}
            if awd and gm is None:   # "Virtus awd Murata [awarded 3-0, ...]": o placar dado
                ma = re.search(r"(?i)awarded\s+(\d+)\s*-\s*(\d+)", nota)
                if ma:
                    j["gm"], j["gv"] = int(ma.group(1)), int(ma.group(2))
            if mtr and not awd and re.search(r"(?i)\bawd\b", resto):
                j["awd"] = True
            jogos.append(j)
            ultimo = j
            if j["nota_aberta"]:
                aberto = j
                j["ate"] = n
            continue
        if BYE.match(s):
            continue
        st = s.strip()
        if st.startswith("[") and re.match(r"(?i)^\[\s*(losers|winners|nb|bye|postponed|played|moved|\w+ eliminated)", st):
            continue   # (nota da rodada entre colchetes, não os autores: "[losers eliminated]")
        if st.startswith("[") and ultimo is not None and ultimo["linha"] >= n - 4:
            # o colchete dos autores (pode seguir na linha de baixo)
            ultimo["gols_txt"] = st if ultimo["gols_txt"] is None else ultimo["gols_txt"] + " " + st
            ultimo["fim_gols"] = n
            continue
        if ultimo is not None and ultimo.get("gols_txt") and not ultimo["gols_txt"].rstrip().endswith("]") \
                and ultimo.get("fim_gols") == n - 1:
            ultimo["gols_txt"] += " " + st
            ultimo["fim_gols"] = n
            continue
    return {"tabelas": [t for t in tabelas if t["linhas"]], "jogos": jogos}
