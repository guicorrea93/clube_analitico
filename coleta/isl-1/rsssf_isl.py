"""Leitor da RSSSF para a Islândia (tablesi): a lista de tabelas de 1912 a 1998 (ijshist.html) e as páginas de temporada
(ijs55.html ... ijs09.html, ijs2010.html ...).

ijshist.html, uma seção por ano ("ICELAND FIRST DIVISION 1912"): a tabela final (" 1. KR Reykjavík   2  1  1  0  4- 1
3"), os grupos de 1953, os desempates ("Playoff: KR Reykjavík-Fram Reykjavík 3-1", "Valur Reykjavík-Fram Reykjavík 0-0
and 1-0", "Finale: ..."), os jogos da eliminatória de 1929 ("Vikingur Reykjavík-Akureyri 3-0") e as notas.

Páginas de temporada: a tabela final ("Final Table:") e os jogos rodada a rodada ("Round 1", "[Jun 12]", "Valur
0-0 Fram"), com os autores dos gols na linha de baixo ("  [Bjorn Rafnsson 9, ...; Pall Olafsson 47, 58]", de 1982 a 2010
e desde 2019) e os desempates depois da tabela ("Relegation Playoff [Aug 31, Laugardalsvöllur]", "UEFA Cup Playoff",
"Championship Playoff" com "First Leg [Sep 25, ...]"). Desde 2010 a página traz depois as copas e as divisões de baixo:
a leitura para na primeira seção que não é da 1ª divisão. Desde 2022, "Regular Stage" e "Playoff Stage" (rodadas 23 a
27 nos grupos "Championship Playoff" e "Relegation Playoff"). Dois formatos à parte: 1996 ("    1. round" e "Fim. 23.maí.96
ÍA - Stjarnan  3-1", a data em islandês: jogos_1996) e 1997 ("IBV - Akranes  3:1 (0:0)" e os gols em ordem, "1:0 Tryggvi
Gudmundsson (57)": jogos_1997). De 1992 a 1994 a página só tem a tabela (e a matriz em 1993).

Uso como biblioteca:
  texto(arq) -> texto sem HTML
  hist(arq) -> {ano: {"tabelas": [[linha, ...], ...], "desempates": [(a, b, gm, gv)], "jogos": [(a, b, gm, gv)],
               "notas": [str], "texto": str}}
  jogos(texto, ano) -> [{"rodada", "data", "m", "v", "gm", "gv", "nota", "secao", "gols_txt", "awd"}]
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


def texto(arq: Path) -> str:
    b = arq.read_bytes()
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("latin-1")
    # (o travessão do Windows-1252, 0x96, é o separador do placar em 1983: "IBK 1\x962 Vikingur")
    return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\x96", "-").replace("–", "-")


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


# ------------------------------------------------------------------ ijshist.html
LINHA_HIST = re.compile(r"^\s*(\d+)\.\s*(\S.*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*$")
# "KR Reykjavík-Fram Reykjavík 3-1" ou "Valur Reykjavík-Fram Reykjavík 0-0 and 1-0"
JOGO_HIST = re.compile(r"^(?:(?:Playoff|Finale|Final)\s*:\s*)?([^\d:]+?)-([^\d:]+?)\s+(\d+)-(\d+)(?:\s+and\s+(\d+)-(\d+))?\s*$")


def hist(arq: Path) -> dict[str, dict]:
    t = texto(arq)
    partes = re.split(r"(?m)^ICELAND FIRST DIVISION (\d{4})\s*$", t)
    res = {}
    for i in range(1, len(partes), 2):
        ano, sec = partes[i], partes[i + 1]
        sec = sec.split("About this document")[0]
        tabs, linhas, desemp, jogos, notas = [], [], [], [], []
        modo = None
        for l in sec.split("\n"):
            s = l.strip()
            m = LINHA_HIST.match(l)
            if m:
                pos, nome, j, v, e, d, gp, gc, p = m.groups()
                if linhas and int(pos) <= linhas[-1]["posicao"]:
                    tabs.append(linhas)
                    linhas = []
                linhas.append({"posicao": int(pos), "nome": nome.strip(), "jogos": int(j), "vitorias": int(v),
                               "empates": int(e), "derrotas": int(d), "gols_pro": int(gp), "gols_contra": int(gc),
                               "pontos": int(p)})
                continue
            if re.match(r"^Group [AB]:", s):
                if linhas:
                    tabs.append(linhas)
                    linhas = []
                continue
            if not s or re.match(r"^[-=\s]+$", s):
                continue
            if s.startswith(("Champions:", "Promoted:", "Cup Final", "UEFA", "Fairs Cup", "Prom/Degr", "Valur Reykjavík-KR "
                             "Reykjavík 0-0 aet")) or "goals/match" in s or re.search(r"\(replay\)|aet|wns\)", s):
                modo = None if s.startswith(("Cup Final", "Prom/Degr")) else modo
                continue
            if s == "Final:":
                modo = "final"
                continue
            mj = JOGO_HIST.match(s)
            if mj:
                a, b = mj.group(1).strip(), mj.group(2).strip()
                pls = [(int(mj.group(3)), int(mj.group(4)))] + ([(int(mj.group(5)), int(mj.group(6)))] if mj.group(5) else [])
                if s.startswith(("Playoff", "Finale")) or modo == "final":
                    desemp += [(a, b, gm, gv, "Final" if modo == "final" else s.split(":")[0]) for gm, gv in pls]
                else:
                    jogos += [(a, b, gm, gv) for gm, gv in pls]
                continue
            notas.append(s)
        if linhas:
            tabs.append(linhas)
        res[ano] = {"tabelas": tabs, "desempates": desemp, "jogos": jogos, "notas": notas, "texto": sec}
    return res


# ------------------------------------------------------------------ páginas de temporada
JOGO = re.compile(r"^(\S.*?)\s+(\d+)\s*-\s*(\d+)\s+(\S.*?)\s*(\[.*\]?|\(.*\))?\s*$")
AWD = re.compile(r"^(\S.*?)\s+awd\s+(\S.*?)\s*(\[.*)$")
FIM_LIGA = re.compile(r"(?i)^\s*(cup tournaments\s*$|cup \d{4}|fa cup|cup\s*$|super ?cup|top level league cup|league cup|"
                      r"iceland cup|iceland second level|[1-5]\. ?deild|2nd division|second division|first division \(second|"
                      r"list of champions)")
DATA = re.compile(r"^\[([A-Za-z]+)\.?\s+(\d{1,2})(?:\s*,\s*([^\]\d][^\]]*))?\]\s*$")   # ("[May 18,19]": dois dias, sem data)


def _data(txt: str, ano: int) -> tuple[str | None, str | None]:
    """"[Jun 12]" ou "[Aug 31, Laugardalsvöllur]" -> ("1957-08-31", "Laugardalsvöllur"); "[First leg, Sep 28,
    Laugardalsvöllur]" (1979) -> ("1979-09-28", None)."""
    m = DATA.match(txt.strip())
    if not m or not mes_de(m.group(1)):
        m2 = re.match(r"^\[(?:first|second) leg,\s*([A-Za-z]+)\.?\s+(\d{1,2})\s*[,\]]", txt.strip(), re.I)
        if m2 and mes_de(m2.group(1)):
            return data_valida(ano, mes_de(m2.group(1)), int(m2.group(2))), None
        return None, None
    return data_valida(ano, mes_de(m.group(1)), int(m.group(2))), (m.group(3) or "").strip() or None


def intervalo_de(txt: str | None, ano: int) -> tuple[str, str] | None:
    """Intervalo de datas entre colchetes (D-228): "[Jul 6,7]", "[May 18-19]", "[Jun 30, Jul 1]" -> (1º dia, último dia).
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


MESES_IS = {"jan": 1, "feb": 2, "mar": 3, "apr": 4, "maí": 5, "jún": 6, "júl": 7, "ágú": 8, "ág": 8, "sep": 9, "okt": 10,
            "nóv": 11, "des": 12}


def jogos_1996(t: str, ano: int) -> list[dict]:
    """1996 (Gudmundur Bjarni Josepsson): "    1. round" e "Fim. 23.maí.96 ÍA - Stjarnan    3-1", com a data em
    islandês; para na copa ("Iceland Cup 96")."""
    res, rodada = [], None
    for l in t.split("\n"):
        s = l.strip()
        if re.match(r"(?i)^iceland cup", s):
            break
        m = re.match(r"^(\d+)\. round", s)
        if m:
            rodada = int(m.group(1))
            continue
        m = re.match(r"^\S+\.\s+(\d{1,2})\.(\w+)\.\d\d\s+(\S.*?)\s+-\s+(\S.*?)\s+(\d+)-(\d+)\s*(.*)$", s)
        if m and rodada:
            mes = MESES_IS.get(m.group(2).lower())
            res.append({"rodada": rodada, "data": data_valida(ano, mes, int(m.group(1))) if mes else None,
                        "m": m.group(3).strip(), "v": m.group(4).strip(), "gm": int(m.group(5)), "gv": int(m.group(6)),
                        "nota": m.group(7).strip() or None, "secao": "liga", "gols_txt": None, "awd": False})
    return res


def jogos_1997(t: str, ano: int) -> list[dict]:
    """1997: "Round 1 [May 19]", "IBV - Akranes    3:1 (0:0)" e os gols em ordem ("1:0 Tryggvi Gudmundsson (57)", "3:1
    Milan Jankovic (75 o.g.)"): o lado do gol é o do placar que sobe. Os autores vão prontos em "autores"."""
    res, rodada, data, iv = [], None, None, None
    for l in t.split("\n"):
        s = l.strip()
        if re.match(r"(?i)^(final table|iceland cup)", s) and res and len(res) >= 90:
            break
        m = re.match(r"(?i)^round\s+(\d+)\s*(\[.*\])?", s)
        if m:   # (o intervalo, "Round 9 [Jul 6,7]": D-228)
            rodada, data = int(m.group(1)), (_data(m.group(2), ano)[0] if m.group(2) else None)
            iv = intervalo_de(m.group(2), ano) if m.group(2) else None
            continue
        m = re.match(r"^(\S.*?)\s+-\s+(\S.*?)\s{2,}(\d+):(\d+)\s*(?:\(\d+:\d+\))?\s*(\[[^\]]*\])?\s*$", s)
        if m and rodada:   # (o jogo fora do dia da rodada: "IBV - Skallagrimur  3:1 (0:0)  [Jun 29]")
            d_jogo = _data(m.group(5), ano)[0] if m.group(5) else None
            res.append({"rodada": rodada, "data": d_jogo or data, "m": m.group(1).strip(), "v": m.group(2).strip(),
                        "gm": int(m.group(3)), "gv": int(m.group(4)), "nota": None, "secao": "liga", "gols_txt": None,
                        "awd": False, "_seq": [], "intervalo": None if d_jogo else iv})
            continue
        m = re.match(r"^(\d+):(\d+)\s+(.+?)\s*\((\d*)\s*(o\.?g\.?)?\)?\s*$", s)
        if m and res and rodada:
            res[-1]["_seq"].append((int(m.group(1)), int(m.group(2)), m.group(3).strip(), m.group(4), bool(m.group(5))))
    for j in res:
        seq, gm_, gv_, ok = j.pop("_seq"), 0, 0, True
        lados = ([], [])
        for a, b, nome, mi, og in seq:
            if (a, b) == (gm_ + 1, gv_):
                k = 0
            elif (a, b) == (gm_, gv_ + 1):
                k = 1
            else:
                ok = False
                break
            gm_, gv_ = a, b
            lados[k].append((nome, int(mi) if mi and int(mi) <= 130 else None, None, "contra" if og else "normal"))
        if ok and seq and (gm_, gv_) == (j["gm"], j["gv"]):
            j["autores"] = lados
    return res


def jogos(t: str, ano: int) -> list[dict]:
    if re.search(r"(?m)^\s+\d+\. round", t):
        return jogos_1996(t, ano)
    if re.search(r"(?m)^\S.*? - \S.*?\s{2,}\d+:\d+ \(\d+:\d+\)\s*$", t):
        return jogos_1997(t, ano)
    res, rodada, data, secao, iv = [], None, None, "liga", None
    mao, cab = None, None   # (desempate: "First Leg" = 1, "Second Leg" = 2; o colchete do título sem a data, "[Mar 1973]")
    em_rodadas = pausa = False
    for l in t.split("\n"):
        s = l.strip()
        if not s:
            continue
        if em_rodadas and FIM_LIGA.match(s) and not l[0].isspace():
            break
        # (os artilheiros: a liga acabou, menos a fase final de 2022 em diante ("Playoff Stage") e o desempate depois deles
        # (1979: "UEFA Cup Playoff"); a copa e as divisões de baixo ficam fora)
        if em_rodadas and re.match(r"(?i)^top ?scorers", s):
            pausa = True
            continue
        if pausa and not l[0].isspace() and re.search(r"(?i)play-?off", s) and not re.search(r"\d\s*-\s*\d", s):
            pausa = False
        if pausa:
            continue
        m = re.match(r"(?i)^round\s+(\d+)\b\s*(\[.*\])?", s)
        if m and not l[0].isspace():
            rodada, em_rodadas, secao = int(m.group(1)), True, "liga"
            data = _data(m.group(2), ano)[0] if m.group(2) else None
            iv = intervalo_de(m.group(2), ano) if m.group(2) else None   # (D-228: "Round 1 [May 18,19]")
            continue
        # desempate depois da tabela: "Relegation Playoff [Aug 31, Laugardalsvöllur]", "UEFA Cup Playoff",
        # "Championship Playoff" e "First Leg [Sep 25, Laugardalsvöllur]"
        if em_rodadas and not l[0].isspace() and re.search(r"(?i)play-?off|first leg|second leg|replay", s) \
                and not re.search(r"\d\s*-\s*\d", s) and len(s) < 80:
            if re.search(r"(?i)play-?off", s):
                secao = re.sub(r"\s*\[.*$", "", s).strip()
                mao = None
            mm_ = re.search(r"(?i)(first|second) leg", s)
            if mm_:
                mao = 1 if mm_.group(1).lower() == "first" else 2
            mb = re.search(r"\[.*\]", s)
            data = _data(mb.group(0), ano)[0] if mb else None
            cab = mb.group(0).strip("[] ") if mb and not data else None
            rodada, iv = None, None
            continue
        if not l[0].isspace() and intervalo_de(s, ano):   # (o intervalo sozinho na linha, "[May 18,19]": D-228)
            data, iv, em_rodadas = None, intervalo_de(s, ano), True
            continue
        # a data sozinha na linha ("[Jun 12]"; recuada em 1961: " [Aug 13]"); "[ ]" (1969) é o jogo sem data. A linha recuada
        # só é data com o nome de um mês de verdade e um dia que existe (os autores dos gols também vêm entre colchetes)
        d_, _ = _data(s, ano) if s.startswith("[") else (None, None)
        if (d_ and (not l[0].isspace() or DATA.match(s))) or (not l[0].isspace() and s.startswith("[") and (
                DATA.match(s) or re.match(r"(?i)^\[(first|second) leg", s) or re.match(r"^\[\s*\]$", s))):
            data, iv = d_, None
            continue
        if not em_rodadas:
            continue
        if res and (l[0].isspace() or s.startswith("[")) and (s.startswith("[") or (res[-1].get("gols_txt") and
                                                                                    "]" not in res[-1]["gols_txt"])):
            if not JOGO.match(s):
                res[-1]["gols_txt"] = ((res[-1].get("gols_txt") or "") + " " + s).strip()   # autores do jogo de cima
                continue
        if re.match(r"^\s*\d+\.", l):   # (linha de tabela)
            continue
        if re.search(r"\sabd\s", s):   # (abandonado: "ÍA  abd Fylkir  [abandoned at 1-1 in 24'...]"; o jogo refeito vem depois)
            continue
        awd = None
        ma = AWD.match(s)
        if ma:
            pl = re.search(r"(?i)awarded (\d+)-(\d+)", ma.group(3))
            if not pl:
                continue
            awd = ma.group(3).strip("[] ")
            s = f"{ma.group(1)}  {pl.group(1)}-{pl.group(2)}  {ma.group(2)}"
        m = JOGO.match(s)
        if not m or l[0].isspace() and not awd:
            continue
        nota = (m.group(5) or "").strip() or None
        res.append({"rodada": rodada, "data": data, "m": m.group(1).strip(), "v": m.group(4).strip(),
                    "gm": int(m.group(2)), "gv": int(m.group(3)), "nota": awd or (nota.strip("[]() ") if nota else None),
                    "secao": secao, "gols_txt": None, "awd": bool(awd), "mao": mao if secao != "liga" else None,
                    "cabecalho": cab if secao != "liga" else None,
                    "intervalo": None if data or (nota and _data(nota, ano)[0]) else iv})
    return res


LINHA_TAB = re.compile(r"^\s*(\d+)\.\s*([^\W\d].*?)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)(.*)$")


def tabelas(t: str) -> list[list[dict]]:
    """As tabelas da 1ª divisão ("Final Table:" e "Final Table (on points/match basis):"), até a primeira seção de fora
    (a copa, as divisões de baixo); a mesma tabela repetida (no começo e no fim da página) fica uma vez só."""
    corpo, comecou = [], False
    for l in t.split("\n"):
        if re.match(r"(?i)^\s*(round\s+\d+|final\s+table)", l):
            comecou = True
        if comecou and FIM_LIGA.match(l) and not l[:1].isspace():
            break
        corpo.append(l)
    partes = re.split(r"(?im)^\s*final\s+tables?\b[^\n]*:\s*$", "\n".join(corpo))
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
    """"[Bjorn Rafnsson 9, Josteinn Einarsson 17, Bjorn Rafnsson 78pen; Pall Olafsson 47, 58]" -> (gols do mandante, gols
    do visitante), cada gol (jogador, minuto, acréscimo, tipo); antes do ";", os do mandante. Sem ";", de quem marcou (o
    outro fez 0). "Sveinbjorn Hakonarson (2)": dois gols sem minuto. None se a conta não fecha com o placar."""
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
            mo = re.match(r"(?i)^(og|o\.g\.|own goal)\s*(\d+)?(?:\+(\d+))?'?$", tok)
            if mo:   # gol contra sem o nome ("og", "og 34")
                gols.append((None, int(mo.group(2)) if mo.group(2) else None, int(mo.group(3)) if mo.group(3) else None,
                             "contra"))
                continue
            mm = re.match(r"^([^\d()]+?)\s*\((\d)\)$", tok)
            if mm:   # "Hordur Johannesson (2)"
                gols += [(mm.group(1).strip(), None, None, "normal")] * int(mm.group(2))
                nome = mm.group(1).strip()
                continue
            m = re.match(r"^(.*?)\s*(\d+)(?:\+(\d*))?\s*'?\s*(pen|p|og|o\.g\.)?\.?$", tok, re.I)
            if not m:   # jogador sem minuto ("Elfar Arni Adalsteinsson", "Jonas Robertssonpen")
                mp = re.match(r"^([^\d\[\]()]+?)(pen|og)?$", tok)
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
            gols.append((nome, int(m.group(2)), int(m.group(3)) if m.group(3) else None, tipo))
        res.append(gols)
    if (len(res[0]), len(res[1])) != (gm, gv):
        return None
    return res[0], res[1]
