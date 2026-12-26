"""Lê as páginas da RSSSF da liga australiana (data/coleta/aus-1/rsssf/ausNN.html e ausNNNN.html, uma por temporada; a
temporada de cada página está em ARQUIVO, tirada do título dela, rsssf/paginas.json; 1986, 1989/90 e 1990/91 sem
página: a tabela vem de aushist.html, as tabelas finais de 1977 a 2002/03).

Cada página traz, em seções: a tabela da fase regular, as rodadas, a fase final ("Finals", "Grand Final") e as copas
(NSL Cup, FFA Cup, Australia Cup), as ligas estaduais e a W-League, que vão para `fora`. A leitura é por linha, como na
Malásia (coleta/mas-1/ler_rsssf.py):
- data: "[Oct 24]", "Round 1 [Mar 9]" ou no fim da linha do jogo. O ano da data sem ano sai da janela de meses da
  temporada (JANELA), nunca da última data lida;
- jogo: "Mandante   2-1  Visitante"; autores na linha de baixo entre colchetes;
- tabela: " 1.Sydney FC   26 ...".

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...]}; para ver:
python coleta/aus-1/ler_rsssf.py <temporada>   (ex.: 1977, 2005/06)
"""
from __future__ import annotations

import datetime
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-asia"))
from datas_rsssf import mes_dia  # noqa: E402
from explicacoes import CONSERTA_TEXTO  # noqa: E402

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "aus-1" / "rsssf"
MESES = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
NOME = r"[A-Za-z'][\w'.,&()/ -]*?[\w.)']"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+(?:(\d+)\s*-\s*(\d+)\s+)?({NOME})(?:\s{{2,}}|\s*\[|\s*\(|\s*$)(.*)$")
AWD = re.compile(r"^\s*([A-Za-z'][\w'.,&()/ -]*?[\w.)'])\s+awd\s+([A-Za-z'][\w'.,&()/ -]*?[\w.)'])\s*(\[.*)$")
# nome na tabela: dígito só logo depois de letra ou hífen ("Osotspa M-150"), para não engolir a coluna de pontos
NOME_T = r"[A-Za-z'](?:[A-Za-z'.,&()/ -]|(?<=[A-Za-z0-9-])\d)*?(?:[A-Za-z.)']|(?<=[A-Za-z0-9-])\d)"
# 1986: só jogos e pontos (" 1. Federal Territory          15-38"); 1987 e 1990: só os pontos (" 1.Pahang      38")
TABELA_JP = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})\s+(\d+)-(\d+)\s*$")
# 1994: sem posição e sem traço nos gols ("Kedah      28 17  6  5 48 27  57"); a posição é a ordem das linhas
TABELA_1994 = re.compile(rf"^({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*$")
TABELA_PONTOS = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})\s+(\d+)\s*(\D.*)?$")
TABELA = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(\d+)\s*(.*)$")
# tabelas incompletas dos anos 1977-1986: só jogos e pontos ("1.Al-Ahli  18   29  Champions") ou só a ordem
TABELA_CURTA = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})\s+(\d+)\s{{3,}}(\d+)\s*(\D.*)?$")
TABELA_ORDEM = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})\s*$")
# 1995/96: " 1 Perspolis (Tehran)     30   15  12    3  33-18  +15    57" (posição sem ponto, coluna de saldo)
TABELA_SALDO = re.compile(rf"^\s*(\d+)\s+({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+[+-]?\d+\s+(\d+)\s*(.*)$")
# 1978/79: sem gols (" 1.Shahbaz               12   8  2  2         18")
TABELA_SEM_GOLS = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s{{5,}}(\d+)\s*(\D.*)?$")
# 1994/95: linha sem vitórias, empates e derrotas (" 8.Zob Ahan            22            31-34  24  Relegated")
TABELA_SEM_VED = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})\s+(\d+)\s{{5,}}(\d+)\s*-\s*(\d+)\s+(\d+)\s*(.*)$")
# 1999: empate decidido nos pênaltis por um ponto a mais (" 1.Pahang   18   9  2/ 3  4  28-19  34": 2 empates com
# vitória e 3 com derrota nos pênaltis)
TABELA_PEN = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s*/\s*(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(\d+)\s*(.*)$")
# 1994/95 (aus95): " 1. Melbourne Knights   24  16  2  2  4  56-25  70" = jogos, vitórias, empates vencidos nos pênaltis,
# empates perdidos nos pênaltis, derrotas, gols, pontos (4 por vitória, 2 e 1 nos pênaltis: aushist "NB: wins give 4
# points, draws won on shootouts 2, draws lost on shootouts 1"; Wikipédia en OTwin/OTloss com os mesmos números). Antes a
# linha não era lida e a tabela vinha da Wikipédia sem as duas colunas dos pênaltis (AUS1-002)
TABELA_8 = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(\d+)\s*(.*)$")
# 1996: jogo sem traço ("Selangor      5             Brunei       1")
JOGO_SEM_TRACO = re.compile(rf"^\s*({NOME})\s+(\d+)\s{{2,}}({NOME})\s+(\d+)\s*$")
# 1999: data "[20.03]" ou "[23/24.03]" (dia.mês)
DATA_PONTO = re.compile(r"\[\s*(\d{1,2})(?:/\d{1,2})?\.(\d{1,2})\s*\]")
# 1996: "March 24, 1996" (linha só com a data) e "Round 3 (March 28)"
DATA_EXTENSO = re.compile(r"(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{1,2}),?\s+\d{4}")
DATA_EXTENSO_PAR = re.compile(r"\((January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{1,2})\)")
WO = re.compile(r"^\s*([A-Za-z'][\w'.,&()/ -]*?[\w.)'])\s+w/o\s+([A-Za-z'][\w'.,&()/ -]*?[\w.)'])(?:\s{2,}|\s*$)(.*)$")
FORA_DA_LIGA = re.compile(r"(?i)\bcups?\b|state league|w-league|women|youth|reserve|friendl|national premier leagues|"
                          r"promotion/relegation|relegation playoff|promotion playoff|olympic|nsl cup|night series|"
                          r"pre-season|charity|a-league women|npl|australian championship")
NAO_TITULO = re.compile(r"\s(bye|bt|lt|drw|w/o|ppd|abd|n/p|-)(\s|$)")   # "X bye", "X   ppd Y" (adiado), "X bt Y" (sem placar)


# temporada -> arquivo da RSSSF (títulos das páginas em rsssf/paginas.json; 1986, 1989/90 e 1990/91 sem página)
ARQUIVO: dict[str, str] = {
    "1977": "aus1977.html",
    "1978": "aus1978.html",
    "1979": "aus1979.html",
    "1980": "aus1980.html",
    "1981": "aus1981.html",
    "1982": "aus1982.html",
    "1983": "aus1983.html",
    "1984": "aus1984.html",
    "1985": "aus1985.html",
    "1987": "aus87.html",
    "1988": "aus88.html",
    "1989": "aus89.html",
    "1991/92": "aus92.html",
    "1992/93": "aus93.html",
    "1993/94": "aus94.html",
    "1994/95": "aus95.html",
    "1995/96": "aus96.html",
    "1996/97": "aus97.html",
    "1997/98": "aus98.html",
    "1998/99": "aus99.html",
    "1999/00": "aus00.html",
    "2000/01": "aus01.html",
    "2001/02": "aus02.html",
    "2002/03": "aus03.html",
    "2003/04": "aus04.html",
    "2004/05": "aus05.html",
    "2005/06": "aus06.html",
    "2006/07": "aus07.html",
    "2007/08": "aus08.html",
    "2008/09": "aus09.html",
    "2009/10": "aus2010.html",
    "2010/11": "aus2011.html",
    "2011/12": "aus2012.html",
    "2012/13": "aus2013.html",
    "2013/14": "aus2014.html",
    "2014/15": "aus2015.html",
    "2015/16": "aus2016.html",
    "2016/17": "aus2017.html",
    "2017/18": "aus2018.html",
    "2018/19": "aus2019.html",
    "2019/20": "aus2020.html",
    "2020/21": "aus2021.html",
    "2021/22": "aus2022.html",
    "2022/23": "aus2023.html",
    "2023/24": "aus2024.html",
    "2024/25": "aus2025.html",
    "2025/26": "aus2026.html",
}

# temporadas de dois anos: o primeiro mês do primeiro ano (o mês >= ele é do primeiro ano; o menor, do segundo): a NSL
# de outubro a maio, a A-League de agosto (até 2010/11) ou outubro a maio; 2019/20 parada pela covid e terminada em
# agosto de 2020
JANELA = {tp: (9 if tp == "2019/20" else 7) for tp in ARQUIVO if "/" in tp}
JANELA.update({"1989/90": 7, "1990/91": 7})


def anos(tp: str) -> tuple[int, int]:
    ini = int(tp[:4])
    return ini, (ini + 1 if "/" in tp else ini)


# temporadas sem página própria: a tabela vem das tabelas finais de 1977 a 2002/03 (aushist.html)
HIST = {"1986", "1989/90", "1990/91"}


def _bloco_hist(tp: str) -> str:
    t = html.unescape(re.sub(r"<[^>]+>", "", (PASTA / "aushist.html").read_bytes().decode("latin-1"))).replace("\r", "")
    m = re.search(r"(?m)^\s*" + re.escape(tp) + r"\s*$", t)
    if not m:
        return ""
    fim = re.search(r"(?m)^\s*\d{4}(?:/\d{2})?\s*$", t[m.end():])
    return "National Soccer League " + tp + "\n" + t[m.end():m.end() + (fim.start() if fim else len(t))]


def texto(tp: str) -> str:
    if tp in HIST:
        t = _bloco_hist(tp).replace("\t", "    ")
    else:
        arq = PASTA / ARQUIVO.get(tp, "-")
        if not arq.exists():
            return ""
        b = arq.read_bytes()
        t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
        t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    t = t.replace("\x96", "-")   # travessão do Windows
    t = re.sub(r"\s*\[aka [^\]\n]*\]", "", t)   # "6.Rajnavi [aka Navy]   22 ..." (2000)
    t = re.sub(r"(?m)^(\s*\[[^\]\n]*)\}\s*$", r"\1]", t)   # "[... att: 50}": fecha com "]"
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    return t


_SETEMBRO: list = [False]   # sem uso na Malásia (na Tailândia, 2020/21)
DATA_NUMERICA = re.compile(r"\s*(\d{1,2})(?:/\d{1,2})?-\s*(\d{1,2})-(\d{2})\s*")   # "17- 8-96" (dia-mês-ano)
# "[11 Oct 96]" (dia, mês, ano de 2 dígitos; aus97 e aus98). Antes não era lida: 364 jogos ficavam sem data e a linha da
# data seguinte, logo abaixo do jogo, ia para os autores (AUS1-004)
SO_MES = re.compile(r"\[\s*(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s*\]", re.I)   # "[Apr]"
DATA_DMA = re.compile(r"\[\s*(\d{1,2})\s+(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{2})\s*\]", re.I)


def ano_da_data(mes: int, tp: str) -> int:
    ini, fim = anos(tp)
    if ini == fim:
        return ini
    return ini if mes >= JANELA[tp] else fim


def _data(s: str, tp: str) -> str | None:
    """Data entre colchetes ("[Oct 24]"; datas_rsssf.mes_dia) ou a linha "17- 8-96"."""
    m = DATA_DMA.search(s)
    if m:   # "[11 Oct 96]" (1996/97 e 1997/98; AUS1-004)
        a = int(m.group(3))
        return datetime.date(1900 + a if a > 50 else 2000 + a, MESES[m.group(2).lower()], int(m.group(1))).isoformat()
    m = DATA_NUMERICA.fullmatch(s)
    if m:
        a = int(m.group(3))
        return datetime.date(1900 + a if a > 50 else 2000 + a, int(m.group(2)), int(m.group(1))).isoformat()
    m = DATA_EXTENSO.fullmatch(s.strip()) or DATA_EXTENSO_PAR.search(s)
    if m:   # "March 24, 1996", "Round 3 (March 28)" (1996)
        mes = MESES[m.group(1)[:3].lower()]
        return datetime.date(ano_da_data(mes, tp), mes, int(m.group(2))).isoformat()
    m = DATA_PONTO.search(s)
    if m:
        mes, dia = int(m.group(2)), int(m.group(1))
        return datetime.date(ano_da_data(mes, tp), mes, dia).isoformat()
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    return datetime.date(ano_escrito or ano_da_data(mes, tp), mes, dia).isoformat()


DIAS = re.compile(r"\[\s*(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})\s*([,-])\s*(\d{1,2})\s*\]", re.I)


DIAS_MESES = re.compile(r"\[\s*(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})\s*([,-])\s*"
                        r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?\s+(\d{1,2})\s*\]", re.I)


def _dias(s: str, tp: str) -> list[str]:
    """Os dias de um cabeçalho de vários dias: "[Oct 14,15]" -> [14/10, 15/10]; "[Dec 22-24]" -> [22, 23, 24/12];
    "[Mar 30-Apr 1]" -> [30/03, 31/03, 01/04] (atravessa o mês; parecer da revisão de 26/12, AUS1-032). A RSSSF não diz
    em qual deles foi cada jogo; o leitor punha todos no 1º dia (AUS1-032, herdado de RC5-129)."""
    m2 = DIAS_MESES.search(s)
    if m2:
        a = datetime.date(ano_da_data(MESES[m2.group(1).lower()[:3]], tp), MESES[m2.group(1).lower()[:3]], int(m2.group(2)))
        b = datetime.date(ano_da_data(MESES[m2.group(4).lower()[:3]], tp), MESES[m2.group(4).lower()[:3]], int(m2.group(5)))
        if not 0 < (b - a).days <= 3:
            return []
        todos = [(a + datetime.timedelta(n)).isoformat() for n in range((b - a).days + 1)]
        return todos if m2.group(3) == "-" else [todos[0], todos[-1]]
    m = DIAS.search(s)
    if not m:
        return []
    mes, d1, d2 = MESES[m.group(1).lower()[:3]], int(m.group(2)), int(m.group(4))
    if d2 <= d1 or d2 - d1 > 3:
        return []
    a = ano_da_data(mes, tp)
    return [datetime.date(a, mes, d).isoformat() for d in range(d1, d2 + 1) if m.group(3) == "-" or d in (d1, d2)]


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Nasser Eid 55, 61; Idris Adam 85]" -> ([(nome, minuto, tipo)...] do mandante, [...] do visitante); None quando
    não dá para separar os lados. tipo: normal, penalti, contra."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    s = re.sub(r"\(([^()]*)\)", lambda m: "(" + m.group(1).replace(";", ",") + ")", s)   # "(20'; 40')": mesmo jogador
    if not s.strip():
        return None
    if ";" in s:
        lados = s.split(";")
    elif " - " in s and gm and gv:   # "Roberto Anderson (54') - Abdullah Al-Waked (52'), ..."
        lados = s.split(" - ", 1)
    elif gm and gv:
        return None
    else:
        lados = [s, ""] if gm else ["", s]
    if len(lados) != 2:
        return None
    saida = []
    for lado in lados:
        gols = []
        for parte in re.finditer(r"([A-Za-z'][^\d;,()]*?)\s*((?:\(?\s*\d+(?:\+\d+)?'?\s*(?:pen|PK|p|og|o\.g\.)?\s*\)?\s*[,;]?\s*)+|\((?:og|pen)\))",
                                 lado):
            nome = parte.group(1).strip(" .'-")
            if not nome or nome.lower() in ("og", "pen"):
                continue
            mins = re.findall(r"(\d+)(?:\+(\d+))?'?\s*(pen|PK|p|og|o\.g\.)?", parte.group(2))
            if not mins:   # "(og)" sem minuto
                gols.append((nome, None, "contra" if "og" in parte.group(2) else "normal"))
            for mi, ac, tp in mins:
                tipo = "contra" if tp and tp.lower().startswith("o") else "penalti" if tp else "normal"
                gols.append((nome, int(mi) + int(ac or 0), tipo))
        saida.append(gols)
    return saida[0], saida[1]


def pagina(fim: str) -> dict:
    _SETEMBRO[0] = False
    linhas = texto(fim).split("\n")
    tabelas, jogos = [], []
    secao, data, fora, viu_liga = "", None, False, False
    dias: list = []   # os dias do cabeçalho de vários dias ("Round 1 [Oct 14,15]", "[Dec 22-24]"; AUS1-032)
    etapa = ""   # a etapa dos anos de mata-mata ("Region A (Kerman)", "Final Group Stage", "Group Stage")
    bloco = ""   # o título acima das rodadas e das pernas ("First Stage", "Championship Playoff", "Fifth Place Playoff")
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        artilheiros = re.search(r"(?i)scorer", secao)
        t8 = None if artilheiros else TABELA_8.match(linha)
        if t8:   # 1994/95: vitórias, empates com vitória e com derrota nos pênaltis, derrotas (AUS1-002)
            g = [int(x) for x in t8.groups()[2:10]]
            tabelas.append({"secao": secao, "bloco": bloco, "etapa": etapa, "pos": int(t8.group(1)), "nome": t8.group(2).strip(),
                            "jogos": g[0], "v": g[1], "e": g[2] + g[3], "d": g[4], "gp": g[5], "gc": g[6], "pontos": g[7],
                            "empates_pen": (g[2], g[3]), "obs": t8.group(11).strip(), "fora": fora})
            viu_liga = viu_liga or not fora
            continue
        t = None if artilheiros else TABELA.match(linha) or TABELA_SALDO.match(linha)
        ts = None if t or artilheiros else TABELA_SEM_VED.match(linha)
        if ts:
            tabelas.append({"secao": secao, "bloco": bloco, "etapa": etapa, "pos": int(ts.group(1)), "nome": ts.group(2).strip(),
                            "jogos": int(ts.group(3)), "v": None, "e": None, "d": None, "gp": int(ts.group(4)),
                            "gc": int(ts.group(5)), "pontos": int(ts.group(6)), "obs": ts.group(7).strip(), "fora": fora})
            viu_liga = viu_liga or not fora
            continue
        tpen = None if t or artilheiros else TABELA_PEN.match(linha)
        if tpen:
            g = [int(x) for x in tpen.groups()[2:10]]
            tabelas.append({"secao": secao, "bloco": bloco, "etapa": etapa, "pos": int(tpen.group(1)), "nome": tpen.group(2).strip(),
                            "jogos": g[0], "v": g[1], "e": g[2] + g[3], "d": g[4], "gp": g[5], "gc": g[6], "pontos": g[7],
                            "empates_pen": (g[2], g[3]), "obs": tpen.group(11).strip(), "fora": fora})
            viu_liga = viu_liga or not fora
            continue
        tg = None if t or artilheiros else TABELA_SEM_GOLS.match(linha)
        if tg:
            tabelas.append({"secao": secao, "bloco": bloco, "etapa": etapa, "pos": int(tg.group(1)), "nome": tg.group(2).strip(),
                            "jogos": int(tg.group(3)), "v": int(tg.group(4)), "e": int(tg.group(5)), "d": int(tg.group(6)),
                            "gp": None, "gc": None, "pontos": int(tg.group(7)), "obs": (tg.group(8) or "").strip(), "fora": fora})
            viu_liga = viu_liga or not fora
            continue
        t94 = TABELA_1994.match(linha) if fim == "1994" else None
        if t94:
            g = [int(x) for x in t94.groups()[1:]]
            tabelas.append({"secao": secao, "bloco": bloco, "etapa": etapa, "pos": sum(1 for x in tabelas if x["secao"] == secao) + 1,
                            "nome": t94.group(1).strip(), "jogos": g[0], "v": g[1], "e": g[2], "d": g[3], "gp": g[4], "gc": g[5],
                            "pontos": g[6], "obs": "", "fora": fora})
            continue
        tj = None if t or artilheiros else TABELA_JP.match(linha) or TABELA_PONTOS.match(linha)
        if tj and not TABELA_CURTA.match(linha):
            jp = tj.re is TABELA_JP
            tabelas.append({"secao": secao, "bloco": bloco, "etapa": etapa, "pos": int(tj.group(1)), "nome": tj.group(2).strip(),
                            "jogos": int(tj.group(3)) if jp else None, "v": None, "e": None, "d": None, "gp": None, "gc": None,
                            "pontos": int(tj.group(4)) if jp else int(tj.group(3)),
                            "obs": "" if jp else (tj.group(4) or "").strip(), "fora": fora})
            viu_liga = viu_liga or not fora
            continue
        tc = None if t or artilheiros else TABELA_CURTA.match(linha) or TABELA_ORDEM.match(linha)
        if tc:
            curta = tc.re is TABELA_CURTA
            tabelas.append({"secao": secao, "bloco": bloco, "etapa": etapa, "pos": int(tc.group(1)), "nome": tc.group(2).strip(),
                            "jogos": int(tc.group(3)) if curta else None, "v": None, "e": None, "d": None, "gp": None,
                            "gc": None, "pontos": int(tc.group(4)) if curta else None,
                            "obs": (tc.group(5) or "").strip() if curta else "", "fora": fora})
            viu_liga = viu_liga or not fora
            continue
        if t:
            tabelas.append({"secao": secao, "bloco": bloco, "etapa": etapa, "pos": int(t.group(1)), "nome": t.group(2).strip(), "jogos": int(t.group(3)),
                            "v": int(t.group(4)), "e": int(t.group(5)), "d": int(t.group(6)), "gp": int(t.group(7)),
                            "gc": int(t.group(8)), "pontos": int(t.group(9)), "obs": t.group(10).strip(), "fora": fora})
            viu_liga = viu_liga or not fora
            continue
        a = AWD.match(linha)
        if a:   # "Urooba  awd Nasr  [awarded 0-3, originally 2-1; Urooba fielded ineligible player]" (pode seguir na linha de baixo)
            txt = a.group(3)
            k = i
            while "]" not in txt and k < len(linhas) and k < i + 3:
                # a nota segue à direita da linha de baixo, depois do último espaço largo (Tailândia 2020/21)
                txt += " " + re.sub(r"^.*\s{3,}", "", linhas[k].strip()) if re.search(r"\s{3,}\S", linhas[k]) else " " + linhas[k].strip()
                k += 1
            dado = re.search(r"awarded (\d+)-(\d+)", txt)
            campo = re.search(r"(?:originally|abandoned at) (\d+)-(\d+)", txt)
            if dado:
                # o jogo dado no cabeçalho de vários dias leva os dias, como os outros (2000/01, o Carlton; AUS1-032)
                jogos.append({"secao": secao, "bloco": bloco, "etapa": etapa, "fora": fora, "data": _data(txt, fim) or data,
                              "dias": dias if not _data(txt, fim) else [], "mandante": a.group(1).strip(),
                              "visitante": a.group(2).strip(), "obs": txt.strip(" []"), "linha": s, "autores": "",
                              "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "campo": (int(campo.group(1)), int(campo.group(2))) if campo else None})
                viu_liga = viu_liga or not fora
            continue
        w = WO.match(linha)
        if w:   # "Taj Abadan  w/o Perspolis Tehran  [Perspolis dns]": W.O., sem placar (vence o primeiro)
            jogos.append({"secao": secao, "bloco": bloco, "etapa": etapa, "fora": fora, "data": data, "mandante": w.group(1).strip(),
                          "visitante": w.group(2).strip(), "obs": w.group(3).strip(" []"), "linha": s, "autores": "",
                          "gm": None, "gv": None, "wo": True})
            continue
        js = JOGO_SEM_TRACO.match(linha) if fim == "1996" else None
        if js:
            jogos.append({"secao": secao, "bloco": bloco, "etapa": etapa, "fora": fora, "data": data, "mandante": js.group(1).strip(),
                          "visitante": js.group(3).strip(), "obs": "", "linha": s, "autores": "",
                          "gm": int(js.group(2)), "gv": int(js.group(4))})
            viu_liga = viu_liga or not fora
            continue
        j = JOGO.match(linha)
        if j and not re.match(r"^\s*\d+\.", linha):
            d = _data(j.group(7), fim) or data
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            prox = linhas[k].strip() if k < len(linhas) else ""
            if prox.startswith("[") and not _data(prox, fim) and not SO_MES.fullmatch(prox):
                aut = prox
                while "]" not in aut and k + 1 < len(linhas):
                    k += 1
                    aut += " " + linhas[k].strip()
                i = k + 1
            base = {"secao": secao, "bloco": bloco, "etapa": etapa, "fora": fora, "data": d,
                    "dias": dias if d == data else [], "mandante": j.group(1).strip(), "visitante": j.group(6).strip(),
                    "obs": j.group(7).strip(), "linha": s}
            if j.group(4) is not None:   # ida e volta na mesma linha
                jogos.append(dict(base, gm=int(j.group(2)), gv=int(j.group(3)), autores="", perna=1))
                jogos.append(dict(base, mandante=base["visitante"], visitante=base["mandante"], gm=int(j.group(5)),
                                  gv=int(j.group(4)), autores="", perna=2))
            else:
                jogos.append(dict(base, gm=int(j.group(2)), gv=int(j.group(3)), autores=aut))
            viu_liga = viu_liga or not fora
            continue
        d = _data(s, fim)
        if d:
            data = d
            dias = _dias(s, fim)
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
                # "Promotion/Relegation Playoff [Apr 10]"; a nota da data ("(also Charity Shield match)", 2003; "for Piala
                # Sumbangsih]", 2024/25) não conta
                if FORA_DA_LIGA.search(cab) and viu_liga and cab[:1].isupper():
                    fora = True
            continue
        if re.match(r"(?i)^\[\s*date\s*(\?|unknown)", s) or SO_MES.fullmatch(s):   # "[date?]" (2001/02) e "[Apr]" (1999/00,
            # só o mês: ia para os autores do jogo de cima e o de baixo ficava com a data da rodada): o jogo abaixo fica sem data
            data, dias = None, []
            continue
        if s.startswith("["):
            continue
        # linha da lista de artilheiros ("14 Norman Tome   (UTS Olympic)"): não é título. Antes, o "Olympic" dela ligava o
        # `fora` e a fase final de 1997/98, 1998/99 e 2000/01, que vem depois da lista, ficava fora (AUS1-003)
        if artilheiros and re.match(r"^\d+\s+[A-Za-z]", s):
            continue
        # nota de quem passa ("Melbourne K and Sydney Olympic to minor semifinal", 2000/01): não é título (o "Olympic"
        # ligava o `fora` e tirava 5 jogos da fase final, AUS1-003)
        if re.search(r"(?i)\bto (minor |major |preliminary |grand )?(semi)?-?final\b", re.sub(r"\[[^\]]*\]|\([^)]*\)", "", s)) \
                and not re.match(r"(?i)^(finals?|major|minor|preliminary|grand|elimination|qualifying|semi|first|second|"
                                 r"championship)\b", s):
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*-\s*\d+", s)   # título: na coluna 0
                and not NAO_TITULO.search(s) and not re.search(r"[a-z]{3}\.$", s)   # frase ("... Penang qualified.")
                and not s.startswith(("NB", "(", "*", "-", "=")) and (s[:1].isupper() or s[:1].isdigit())):
            secao = s
            if re.match(r"(?i)^(round|week|matchday|third place|semi|quarter|final\b|first leg|second leg|playoff)", s):
                data, dias = None, []   # seção nova sem data não herda a da anterior (KSA1-002)
            if re.match(r"(?i)^(region [a-d]|final (group )?stage|group stage|qualifying stage|regional stage)", s):
                etapa = s
            if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|group \d|group [ab]\b)", s):
                bloco = s
            if FORA_DA_LIGA.search(s) and viu_liga:   # nota antes da liga ("... Saudi First Division") não conta
                fora = True
            elif re.match(r"(?i)^(national soccer league|(hyundai |isuzu ute )?a-league( men)?)\b", s):
                fora = False   # só o título nacional volta para a liga (a parte estadual tem "Super League", "Grand Final"...)
    return {"tabelas": tabelas, "jogos": jogos}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["fora"], x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["gp"], x["gc"], x["pontos"])
    for x in p["jogos"]:
        print("J", x["fora"], x["secao"][:25], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["autores"][:60])
