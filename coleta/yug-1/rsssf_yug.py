"""Leitor das páginas de temporada da RSSSF da Iugoslávia (tabless/shs23.html, tablesj/joeg24.html ... joeg87.html), em
ISO-8859-2. Dois formatos:

1) O de Jakovljević, Terzić, Schöggl e Stokkermans (1923 a 1979/80, e 1945 e 1945/46), por fases:
       National Championship 1931                    (o começo do campeonato; antes, só o índice)
       Qualifying Round | Group Stage | Final Stage  (fases: "Qualifying Round", "Group Stage", "Group 1", "Final Stage",
                                                      "Quarterfinals", "Semifinals", "Final", "Third Place Match"...)
       Round 3 [Jun 7]   /   [May 31]   /   First Legs [Jun 7]     (rodada, data, perna)
       Hajduk (Split)       14-0 Ilirija (Ljubljana)
         [Kokotović (2); Živković]                    (os autores, na linha de baixo: os do mandante; os do visitante)
       Lovćen Cetinje      awd Makedonija Skopje     [in Niš; awarded 3-0, Makedonija forfeited]
       Ljubljana             w/o Konkordija (Zagreb)   [awarded 3-0]      ("o/w": a vitória do visitante)
       Hajduk (Osijek)       lt  SAND (Subotica)      (decidido no sorteio, sem jogo)
       Final Table:  1.BSK (Beograd)  10 10 0 0 32- 6 20 Champions
   Depois do campeonato vêm a copa, as ligas regionais, a 2ª divisão e as barragens: ficam de fora (seções FORA).
2) O de Bojan Bešir (1980/81 a 1986/87): "I SAVEZNA LIGA", a tabela ("1. C.Zvezda Beograd 34 15 14 5 62 31 44 (-6)"), e
   as rodadas: "1st round" / "Aug 17, 1980" / "Dinamo Z      - C. Zvezda    0:1", com a classificação da rodada depois.

ler(txt, t) -> {"jogos": [...], "tabelas": [...], "byes": [...], "sorteios": [...]}.
"""
from __future__ import annotations

import html
import re
from pathlib import Path

MESES = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
MESES.update({"June": 6, "July": 7, "Avg": 8, "Sept": 9})


def texto(arq: Path) -> str:
    raw = arq.read_bytes()
    try:
        txt = raw.decode("utf-8")
    except UnicodeDecodeError:
        txt = raw.decode("iso-8859-2")
    return html.unescape(re.sub(r"<[^>]+>", "", txt)).replace("\r", "").replace("\t", "    ")


# seções que não são o campeonato (a copa, as ligas regionais, as divisões de baixo, as barragens)
FORA = re.compile(r"(?i)^(kup\b|kupa\b|cup\b|savezni kup|kvalifikacije|liga kup|opozicioni|zimski|tre[ćc]a|ii liga|promotion|"
                  r"relegation|playoff against|liga prvaka|superkup|srpska republi|qualifying matches \d|cup final)")
# depois destas seções, nada mais é do campeonato (as ligas regionais, as das repúblicas, a 2ª divisão)
FIM = re.compile(r"(?i)^(list of|about this|regional leagues|slovenia \d|croatia \d|serbia \d|zonal leagues|druga savezna|"
                 r"ii savezna|\d{4}(/\d{2})?\.\s*$)")


def _ano(t: str, mes: int) -> int:
    """O ano da data, pela temporada: no ano civil (1923, 1936, 1950), o próprio; nas outras, de julho em diante o ano do
    início."""
    a = int(t[:4])
    if "/" not in t:
        return a
    return a if mes >= 7 else a + 1


def data_rs(s: str, t: str) -> str | None:
    """"Sep 7", "Oct 12, Zagreb", "Nov 29, Beograd; att: 50,000", "Aug 10th, 1986", "May 3rd", "June 15th" -> ISO."""
    m = re.match(r"^\s*([A-Z][a-z]{2,4})\.? (\d{1,2})(?:st|nd|rd|th)?\b(?:,\s*(\d{4}))?", s or "")
    if not m or m.group(1) not in MESES:
        return None
    mes = MESES[m.group(1)]
    ano = int(m.group(3)) if m.group(3) else _ano(t, mes)
    return f"{ano}-{mes:02d}-{int(m.group(2)):02d}"


def _autores(s: str) -> tuple[list, list] | None:
    """"Kokotović (2), Benčić; Živković" -> ([(nome, tipo), ...], [...]); "own goal" = gol contra (do adversário),
    "pen" = pênalti. None quando não dá para ler."""
    s = s.strip()
    if not (s.startswith("[") and s.endswith("]")):
        return None
    s = s[1:-1]
    lados = s.split(";")
    if len(lados) > 2:
        return None
    res = []
    for lado in lados + ([""] if len(lados) == 1 else []):
        lista = []
        for p in [x.strip() for x in re.split(r",(?![^()]*\))", lado) if x.strip()]:
            m = re.match(r"^(.*?)\s*(?:\((\d+)(?:,\s*(\d+) ?pen)?\))?\s*(?:\((?:pen|p)\))?$", p)
            nome, n = (m.group(1).strip(), int(m.group(2) or 1)) if m else (p, 1)
            tipo = "normal"
            if re.search(r"(?i)\bpen\b|\(p\)", p):
                tipo = "penalti"
            if re.match(r"(?i)^own goal", nome):
                lista += [("", "contra")] * n
                continue
            nome = re.sub(r"(?i)\s*\(pen\)|\s+pen$", "", nome).strip()
            if not nome or re.search(r"\d", nome):
                return None
            lista += [(nome, tipo)] * n
        res.append(lista)
    return res[0], res[1]


JOGO = re.compile(r"^(\S.*?\S)\s+(\d+)\s*-\s*(\d+)\s+(\S.*?)\s*(\[.*)?$")
ESPECIAL = re.compile(r"^(\S.*?\S)\s+(awd|w/o|o/w|lt|unk|bye|npd|abd)(?:\s+(\S.*?))?\s*(\[.*)?$")
TABELA = re.compile(r"^\s*(?:(\d+)?\s*[.\-]\s*)?(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")


def _tabela(linhas: list[str], i: int) -> tuple[list[dict], int]:
    res = []
    while i < len(linhas):
        l = linhas[i]
        if not l.strip():
            if res:
                break
            i += 1
            continue
        if re.match(r"^\s*[-_ ]+$", l):
            i += 1
            continue
        m = TABELA.match(l)
        if not m:
            break
        pos, nome, j, v, e, d, gp, gc, p, resto = m.groups()
        aj = re.search(r"\[(-?\+?\d+)\]", resto)
        res.append({"posicao": int(pos) if pos else len(res) + 1, "nome": nome.strip(" ."), "jogos": int(j), "vitorias": int(v),
                    "empates": int(e), "derrotas": int(d), "gols_pro": int(gp), "gols_contra": int(gc), "pontos": int(p),
                    "ajuste": int(aj.group(1)) if aj else 0, "resto": resto.strip()})
        i += 1
    return res, i


def _fase_de(cab: str) -> tuple[str, str | None] | None:
    """O título de seção -> (fase, grupo) do pacote; None quando não é fase."""
    c = cab.strip()
    cl = c.lower()
    if re.match(r"^(qualifying round|qualification matches|qualifying stage|qualifying playoff|qualifying matches)\b", cl):
        return ("Qualificação", None)
    if re.match(r"^additional qualif", cl):
        return ("Qualificação adicional", None)
    if re.match(r"^group stage|^first stage", cl):
        return ("Fase de grupos", None)
    if re.match(r"^second stage", cl):
        return ("Segunda fase", None)
    if re.match(r"^(final stage|national league|prva savezna liga|i savezna liga|serbian final group)", cl):
        return ("Fase final", None)
    if re.match(r"^1/8 finals?", cl):
        return ("Oitavas de final", None)
    if re.match(r"^quarterfinals?", cl):
        return ("Quartas de final", None)
    if re.match(r"^semifinals?", cl):
        return ("Semifinal", None)
    if re.match(r"^third place", cl):
        return ("Disputa do 3º lugar", None)
    if re.match(r"^final\b(?! stage| table)", cl):
        return ("Final", None)
    return None


def _grupo_de(cab: str) -> str | None:
    c = cab.strip()
    m = re.match(r"^(?:Group|Grupa)\s+(\S+)$", c)
    if m:
        return m.group(1)   # ("1", "A", "I": o painel escreve "Grupo 1")
    if re.match(r"^(Eastern|Western) Group$", c):
        return "Leste" if c.startswith("East") else "Oeste"
    if re.match(r"^Group (East|West)$", c):
        return "Leste" if c.endswith("East") else "Oeste"
    if c in ("Srpska Liga", "Hrvatsko-slovenačka Liga"):
        return c
    return None


def inicio(linhas: list[str], t: str) -> int:
    """A linha em que começa o campeonato da temporada (a última vez que o título aparece: a primeira é o índice)."""
    if t == "1945/46":
        padrao = r"^Serbian Final Group\s*$"
    elif t == "1945":
        padrao = r"^Championship 1945\s*$"
    elif int(t[:4]) < 1941:
        padrao = rf"^National Championship {re.escape(t)}\s*$"
    elif 1980 <= int(t[:4]) <= 1986:
        padrao = r"^I SAVEZNA LIGA\s*$"
    else:
        padrao = rf"^Prva savezna liga {re.escape(t)}\s*$"
    ks = [i for i, l in enumerate(linhas) if re.match(padrao, l)]
    if not ks:
        raise SystemExit(f"{t}: começo do campeonato não achado na página da RSSSF ({padrao})")
    return ks[-1]


def ler(txt: str, t: str) -> dict:
    linhas = txt.split("\n")
    i = inicio(linhas, t) + 1
    if 1980 <= int(t[:4]) <= 1986:
        return ler_besir(linhas, i, t)
    res = {"jogos": [], "tabelas": [], "byes": [], "sorteios": [], "fora": [], "sem_ler": [], "anulados": []}
    fase = None if t in ("1923", "1924", "1925", "1926", "1936", "1945") else "Fase final"
    if int(t[:4]) >= 1946:
        fase = "Liga"
    grupo, rodada, perna, data, replay = None, None, None, None, False
    ctx = None          # (fase, grupo) do grupo em que a qualificação está (a liga croata-eslovena de 1939/40)
    extra_prox = False  # "[Jun 18, playoff]": o jogo de baixo é o desempate
    fora = False
    ultimo = None
    tt = t   # o ano das datas: o da temporada, ou o da fase quando o título o traz ("Final Stage (1935)", 1934/35)
    while i < len(linhas):
        l = linhas[i].rstrip()
        s = l.strip()
        i += 1
        if not s or "xxx" in s:   # (as linhas da tabela cruzada)
            continue
        cab = not l[0].isspace() and not JOGO.match(l) and not ESPECIAL.match(l) and not s.startswith(("[", "NB", "(", "*"))
        if cab and FIM.match(s):
            break
        if cab and FORA.match(s):
            fora = True
            res["fora"].append(s)
            continue
        if cab and re.match(r"^(Final Tables?|Table|Halfway Table|Reported Final Table)(?:\s*\(.*\))?:", s):
            tb, i = _tabela(linhas, i)
            if fase in ("Qualificação", "Qualificação adicional") and ctx and ctx[1]:
                fase, grupo = ctx
            if not fora and tb and not s.startswith("Halfway"):
                res["tabelas"].append({"fase": fase, "grupo": grupo, "linhas": tb})
            continue
        if cab and re.match(r"^Cross-Tables?:|^(Group \S+|Group \w+ ?)\s+\S{3} \S{3}", s):
            continue
        if cab and fora:
            # (depois de uma seção de fora, só volta no começo de outra fase do campeonato: a liga croata-eslovena e a fase
            # final de 1939/40, depois das barragens da liga sérvia)
            if not re.match(r"^(Final Stage|Hrvatsko-slovenačka Liga)\s*$", s):
                continue
        if cab:
            fg, gr = _fase_de(s), _grupo_de(s)
            m = re.match(r"^Round (\d+)\s*(?:\[(.*?)\])?\s*$", s)
            pm = re.match(r"^(First|Second|Third) Legs?\s*(?:\[(.*?)\])?\s*$", s)
            if m:
                rodada, data, perna = int(m.group(1)), data_rs(m.group(2) or "", tt), None
                continue
            if pm:
                perna = {"First": 1, "Second": 2, "Third": 3}[pm.group(1)]
                data = data_rs(pm.group(2) or "", tt)
                continue
            if fg or gr:
                fora = False
                if fg:
                    fase, rodada, perna, data = fg[0], None, None, None
                    ym = re.search(r"\((\d{4})\)", s)
                    tt = ym.group(1) if ym else t
                    replay = bool(re.search(r"(?i)replay", s))
                    if fg[0].startswith("Qualificação"):
                        ctx = (ctx[0], grupo) if ctx and grupo else None
                    else:
                        grupo, ctx = None, None
                    dm = re.search(r"\[(.*?)\]", s)
                    data = data_rs(dm.group(1), tt) if dm else None
                if gr:
                    if fase in (None, "Qualificação", "Qualificação adicional"):
                        fase = "Fase de grupos"
                    grupo, rodada, perna, data = gr, None, None, None
                    ctx = (fase, grupo)
                    # a tabela logo abaixo do título do grupo ("Final Tables:" / "Group A" / as linhas, 1952)
                    k = i
                    while k < len(linhas) and not linhas[k].strip():
                        k += 1
                    if k < len(linhas) and TABELA.match(linhas[k]) and re.match(r"^\s*\d+\.", linhas[k]):
                        tb, i = _tabela(linhas, k)
                        res["tabelas"].append({"fase": fase, "grupo": grupo, "linhas": tb})
                continue
            if re.match(r"(?i)^(final|semifinal|quarterfinal)s? replay", s):
                replay = True
                dm = re.search(r"\[(.*?)\]", s)
                data = data_rs(dm.group(1), tt) if dm else data
                continue
            if re.match(r"(?i)^playoff\b", s):   # desempate de grupo
                dm = re.search(r"\[(.*?)\]", s)
                fase, rodada, data = "Desempate", None, data_rs(dm.group(1), tt) if dm else None
                continue
            continue
        if fora:
            continue
        dm = re.match(r"^\[(.*?)\]\s*$", s)
        if dm and not l[0].isspace():
            data = data_rs(dm.group(1), tt) or data
            extra_prox = bool(re.search(r"(?i)playoff|replay", dm.group(1)))
            continue
        if l[0].isspace() and s.startswith("[") and ultimo is not None and ultimo.get("autores") is None and ultimo["gm"] is not None:
            ultimo["autores_txt"] = s
            ultimo["autores"] = _autores(s) or False
            continue
        m = ESPECIAL.match(l)
        if m and not l[0].isspace():
            a, tipo, b, nota = m.group(1).strip(), m.group(2), (m.group(3) or "").strip(), (m.group(4) or "").strip().strip("[]")
            if tipo == "bye":
                res["byes"].append({"fase": fase, "grupo": grupo, "a": a, "b": b or None})
                continue
            if tipo in ("lt", "unk", "npd"):
                res["sorteios"].append({"fase": fase, "grupo": grupo, "a": a, "b": b, "tipo": tipo, "nota": nota})
                continue
            aw = re.search(r"(?:award\w*|abandoned at)\s+(\d+)\s*[-:]\s*(\d+)", nota)
            if aw:
                gm, gv = int(aw.group(1)), int(aw.group(2))
            else:
                gm, gv = (3, 0) if tipo in ("awd", "w/o") else (0, 3)
            ultimo = {"fase": fase, "grupo": grupo, "rodada": rodada, "perna": perna, "data": data, "a": a, "b": b, "gm": gm,
                      "gv": gv, "especial": "abd" if tipo == "abd" else "awd", "nota": nota or None, "replay": replay or extra_prox, "autores": None,
                      "linha": s}
            extra_prox = False
            res["jogos"].append(ultimo)
            continue
        m = JOGO.match(l)
        if m and not l[0].isspace():
            nota = (m.group(5) or "").strip().strip("[]") or None
            b_ = m.group(4).strip()
            mc = re.match(r"^(\S.*?)\s{3,}([^\[]*\])\s*$", b_)   # o fim da nota do jogo de cima, na mesma linha (1979/80)
            if mc:
                b_ = mc.group(1)
                if ultimo is not None and ultimo.get("nota"):
                    ultimo["nota"] = (ultimo["nota"] + " " + mc.group(2)).strip().rstrip("]")
            mn = re.match(r"^(.*?\S)\s*\(([a-z][^)]*)\]?\s*$", b_)   # "OFK Beograd (igrano u Banovićima]": a nota com "("
            if mn:
                b_, nota = mn.group(1), "; ".join(x for x in (mn.group(2), nota) if x)
            ultimo = {"fase": fase, "grupo": grupo, "rodada": rodada, "perna": perna, "data": data, "a": m.group(1).strip(),
                      "b": b_, "gm": int(m.group(2)), "gv": int(m.group(3)), "especial": None, "nota": nota,
                      "replay": replay or extra_prox, "autores": None, "linha": s}
            extra_prox = False
            dn = data_rs(nota or "", tt)
            if dn:
                ultimo["data"] = dn
            if nota and re.search(r"(?i)annul", nota):   # anulado e jogado de novo: fica de fora (o novo jogo vale)
                res["anulados"].append(ultimo)
                ultimo = dict(ultimo, autores=False)
                continue
            res["jogos"].append(ultimo)
            continue
        if re.search(r"\d\s*-\s*\d", s) and not l[0].isspace() and not s.startswith(("NB", "[", "(")):
            res["sem_ler"].append(s)
    return res


TAB_BESIR = re.compile(r"^\s*(\d+)\.\s*(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*[ :-]\s*(\d+)\s+(\d+)\s*(?:\((-?\d+)\))?\s*$")
JOGO_BESIR = re.compile(r"^\s*(\S.*?\S)\s+-\s+(\S.*?\S)\s+(\d+):(\d+)\s*(.*)$")


def ler_besir(linhas: list[str], i: int, t: str) -> dict:
    res = {"jogos": [], "tabelas": [], "byes": [], "sorteios": [], "fora": [], "sem_ler": [], "anulados": []}
    tb = []
    rodada, data = None, None
    while i < len(linhas):
        l = linhas[i].rstrip()
        s = l.strip()
        i += 1
        if not s:
            continue
        if re.match(r"^(KUPA|II SAVEZNA|Kup|list of|About this)", s):
            break
        m = TAB_BESIR.match(l)
        if m and rodada is None:
            pos, nome, j, v, e, d, gp, gc, p, aj = m.groups()
            tb.append({"posicao": int(pos), "nome": nome.strip(), "jogos": int(j), "vitorias": int(v), "empates": int(e),
                       "derrotas": int(d), "gols_pro": int(gp), "gols_contra": int(gc), "pontos": int(p),
                       "ajuste": int(aj) if aj else 0, "resto": ""})
            continue
        m = re.match(r"^(\d+)\s*(?:st|nd|rd|th)\.? round\b(.*)$", s, re.I)
        if m:
            rodada = int(m.group(1))
            data = data_rs(m.group(2).strip(" ,()"), t) or None
            continue
        if rodada is not None and data_rs(s, t) and not JOGO_BESIR.match(l):
            data = data_rs(s, t)
            continue
        if s.startswith("*") and res["jogos"]:   # a nota do jogo marcado com "*" na rodada
            alvo = next((j for j in reversed(res["jogos"]) if j["nota"] == "*" and j["rodada"] == rodada), None)
            if alvo:
                alvo["nota"] = s.lstrip("* ").strip()
                alvo["especial"] = "awd" if re.search(r"(?i)registr|award|abort", alvo["nota"]) else None
            continue
        m = JOGO_BESIR.match(l)
        if m and rodada is not None:
            nota = m.group(5).strip() or None
            res["jogos"].append({"fase": "Liga", "grupo": None, "rodada": rodada, "perna": None, "data": data,
                                 "a": m.group(1).strip(), "b": m.group(2).strip(), "gm": int(m.group(3)),
                                 "gv": int(m.group(4)), "especial": None, "nota": nota, "replay": False, "autores": None,
                                 "linha": s})
            continue
        if re.match(r"^\s*\d+\.\s*\S", l):   # a classificação da rodada
            continue
        if re.search(r"\d:\d", s):
            res["sem_ler"].append(s)
    if tb:
        res["tabelas"].append({"fase": "Liga", "grupo": None, "linhas": tb})
    return res
