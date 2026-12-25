"""Lê as páginas da RSSSF da liga malaia (data/coleta/mas-1/rsssf/malayNN.html até 2009 e malayNNNN.html de 2010 em
diante, uma por temporada; a temporada de cada página está em ARQUIVO, tirada do título dela, rsssf/paginas.json).

Cada página traz, em seções: a tabela final da liga, as rodadas com os jogos e as copas (Malaysia Cup, FA Cup, Charity
Shield), a 2ª divisão (Premier League, Divisyen 2) e a repescagem, que vão para `fora`. A leitura é por linha, como na
Tailândia (coleta/tha-1/ler_rsssf.py):
- data: "[Oct 24]", "Round 1 [Mar 9]" ou no fim da linha do jogo. O ano da data sem ano sai da janela de meses da
  temporada (JANELA), nunca da última data lida;
- jogo: "Mandante   2-1  Visitante"; autores na linha de baixo entre colchetes;
- tabela: " 1.Johor Darul Ta'zim    26  ...".

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...]}; para ver:
python coleta/mas-1/ler_rsssf.py <temporada>   (ex.: 1982, 2005/06)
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
PASTA = AQUI.parent.parent / "data" / "coleta" / "mas-1" / "rsssf"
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
# 1995: com a posição, mas sem traço nos gols (" 1.PAHANG (Pah)        28   20  5   3   46  23  65"). Sem esta regra a
# linha caía na TABELA_CURTA e o número de vitórias virava os pontos (revisão de 16/12/2026, MAS1-001; a Wikipédia ms dá
# a mesma linha do campeão: 28 20 5 3 46 23 65)
TABELA_1995 = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*$")
TABELA_PONTOS = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})\s+(\d+)\s*(\D.*)?$")
# os pontos podem ser negativos ("12.PDRM  11 0 2 9 5-29 -1 [-3]", 2020; revisão de 16/12/2026, MAS1-005)
TABELA = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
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
# 1996: jogo sem traço ("Selangor      5             Brunei       1")
JOGO_SEM_TRACO = re.compile(rf"^\s*({NOME})\s+(\d+)\s{{2,}}({NOME})\s+(\d+)\s*$")
# 1999: data "[20.03]" ou "[23/24.03]" (dia.mês)
DATA_PONTO = re.compile(r"\[\s*(\d{1,2})(?:/\d{1,2})?\.(\d{1,2})\s*\]")
# 1996: "March 24, 1996" (linha só com a data) e "Round 3 (March 28)"
DATA_EXTENSO = re.compile(r"(January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{1,2}),?\s+\d{4}")
DATA_EXTENSO_PAR = re.compile(r"\((January|February|March|April|May|June|July|August|September|October|November|December)\s+(\d{1,2})\)")
WO = re.compile(r"^\s*([A-Za-z'][\w'.,&()/ -]*?[\w.)'])\s+w/o\s+([A-Za-z'][\w'.,&()/ -]*?[\w.)'])(?:\s{2,}|\s*$)(.*)$")
FORA_DA_LIGA = re.compile(r"(?i)\bcups?\b|piala|charity|shield|premier league|divisyen 2|second division|"
                          r"division 2|fam league|president|promotion/relegation|relegation playoff|promotion playoff|"
                          r"olympic|youth|reserve|friendl|qualifying tournament|premier two|second level|third level")
NAO_TITULO = re.compile(r"\s(bye|bt|lt|drw|w/o|ppd|-)(\s|$)")   # "X bye", "X   ppd Y" (adiado), "X bt Y" (sem placar)


# temporada -> arquivo da RSSSF (títulos das páginas em rsssf/paginas.json)
ARQUIVO: dict[str, str] = {str(a): f"malay{a % 100:02d}.html" for a in range(1982, 2006)}
ARQUIVO.update({"2005/06": "malay06.html", "2006/07": "malay07.html", "2007/08": "malay08.html", "2009": "malay09.html",
                "2024/25": "malay2025.html", "2025/26": "malay2026.html"})
ARQUIVO.update({str(a): f"malay{a}.html" for a in range(2010, 2024)})

# temporadas de dois anos: o primeiro mês do primeiro ano (o mês >= ele é do primeiro ano; o menor, do segundo), pelas
# datas dos artigos da Wikipédia: 2005/06 de dezembro a julho, 2006/07 de dezembro a agosto, 2007/08 de novembro a
# julho, 2024/25 de maio a abril, 2025/26 de agosto a maio
JANELA = {"2005/06": 10, "2006/07": 10, "2007/08": 10, "2024/25": 5, "2025/26": 7}


def anos(tp: str) -> tuple[int, int]:
    ini = int(tp[:4])
    return ini, (ini + 1 if "/" in tp else ini)


def texto(tp: str) -> str:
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


def ano_da_data(mes: int, tp: str) -> int:
    ini, fim = anos(tp)
    if ini == fim:
        return ini
    return ini if mes >= JANELA[tp] else fim


def _data(s: str, tp: str) -> str | None:
    """Data entre colchetes ("[Oct 24]"; datas_rsssf.mes_dia) ou a linha "17- 8-96"."""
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


# D-228 (25/12/2026): cabeçalho com vários dias ("[Apr 5,6]", "[Jul 24-26]", 1997 e 1998; "[23/24.03]", 1999). O
# _data acima dá o 1º dia (datas_rsssf.mes_dia e DATA_PONTO), que fica só por dentro (ordem dos jogos e casamento com
# outras fontes); o jogo vai ao pacote sem data, com a nota (importar.py)
VARIOS_DIAS = re.compile(r"\[\s*(?:[A-Za-z]{3,9}\.?\s+)?(\d{1,2})\s*(?:,|-|/|&|and)\s*(\d{1,2})(?:\.(\d{1,2}))?\s*\]")


def intervalo(s: str, tp: str) -> tuple[str, str] | None:
    """Os dois dias de "[Apr 5,6]", "[Jul 24-26]" ou "[23/24.03]" (o mês do 1º dia, pelo _data); None com um dia só."""
    m = VARIOS_DIAS.search(s or "")
    d1 = _data(s, tp) if m else None
    if not d1 or int(m.group(1)) != int(d1[8:]):
        return None
    try:
        d2 = datetime.date(int(d1[:4]), int(d1[5:7]), int(m.group(2))).isoformat()
    except ValueError:
        return None
    return (d1, d2) if d2 > d1 else None


def entre(d1: str, d2: str) -> str:
    """Texto da nota D-228: "data entre 5 e 6/04 (a página dá só o intervalo)"."""
    dias = f"{int(d1[8:])} e {int(d2[8:])}/{d2[5:7]}" if d1[5:7] == d2[5:7] else f"{d1[8:]}/{d1[5:7]} e {d2[8:]}/{d2[5:7]}"
    return f"data entre {dias} (a página dá só o intervalo)"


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
            # "Azmil Azali og 64": o "og" antes do minuto (2003 a 2005) é gol contra, e não parte do nome (revisão de
            # 16/12/2026, MAS1-012)
            og_antes = re.search(r"(?i)\s+(og|o\.g\.?)$", nome)
            if og_antes:
                nome = nome[:og_antes.start()].strip(" .'-")
            mins = re.findall(r"(\d+)(?:\+(\d+))?'?\s*(pen|PK|p|og|o\.g\.)?", parte.group(2))
            if not mins:   # "(og)" sem minuto
                gols.append((nome, None, "contra" if og_antes or "og" in parte.group(2) else "normal"))
            for mi, ac, tp in mins:
                tipo = "contra" if og_antes or (tp and tp.lower().startswith("o")) else "penalti" if tp else "normal"
                gols.append((nome, int(mi) + int(ac or 0), tipo))
        saida.append(gols)
    return saida[0], saida[1]


def pagina(fim: str) -> dict:
    _SETEMBRO[0] = False
    linhas = texto(fim).split("\n")
    tabelas, jogos = [], []
    secao, data, fora, viu_liga = "", None, False, False
    entre_ = None   # os dois dias quando a data da rodada é um intervalo (D-228)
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
        t95 = TABELA_1995.match(linha) if fim == "1995" else None
        if t95:
            g = [int(x) for x in t95.groups()[2:]]
            tabelas.append({"secao": secao, "bloco": bloco, "etapa": etapa, "pos": int(t95.group(1)), "nome": t95.group(2).strip(),
                            "jogos": g[0], "v": g[1], "e": g[2], "d": g[3], "gp": g[4], "gc": g[5], "pontos": g[6], "obs": "",
                            "fora": fora})
            viu_liga = viu_liga or not fora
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
                jogos.append({"secao": secao, "bloco": bloco, "etapa": etapa, "fora": fora, "data": _data(txt, fim) or data, "entre": intervalo(txt, fim) if _data(txt, fim) else entre_, "mandante": a.group(1).strip(),
                              "visitante": a.group(2).strip(), "obs": txt.strip(" []"), "linha": s, "autores": "",
                              "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "campo": (int(campo.group(1)), int(campo.group(2))) if campo else None})
                viu_liga = viu_liga or not fora
            continue
        w = WO.match(linha)
        if w:   # "Taj Abadan  w/o Perspolis Tehran  [Perspolis dns]": W.O., sem placar (vence o primeiro)
            jogos.append({"secao": secao, "bloco": bloco, "etapa": etapa, "fora": fora, "data": data, "entre": entre_, "mandante": w.group(1).strip(),
                          "visitante": w.group(2).strip(), "obs": w.group(3).strip(" []"), "linha": s, "autores": "",
                          "gm": None, "gv": None, "wo": True})
            continue
        js = JOGO_SEM_TRACO.match(linha) if fim == "1996" else None
        if js:
            jogos.append({"secao": secao, "bloco": bloco, "etapa": etapa, "fora": fora, "data": data, "entre": entre_, "mandante": js.group(1).strip(),
                          "visitante": js.group(3).strip(), "obs": "", "linha": s, "autores": "",
                          "gm": int(js.group(2)), "gv": int(js.group(4))})
            viu_liga = viu_liga or not fora
            continue
        j = JOGO.match(linha)
        if j and not re.match(r"^\s*\d+\.", linha):
            d = _data(j.group(7), fim) or data
            e_ = intervalo(j.group(7), fim) if _data(j.group(7), fim) else entre_
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            prox = linhas[k].strip() if k < len(linhas) else ""
            if prox.startswith("[") and not _data(prox, fim):
                aut = prox
                while "]" not in aut and k + 1 < len(linhas):
                    k += 1
                    aut += " " + linhas[k].strip()
                i = k + 1
            base = {"secao": secao, "bloco": bloco, "etapa": etapa, "fora": fora, "data": d, "entre": e_, "mandante": j.group(1).strip(), "visitante": j.group(6).strip(),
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
            data, entre_ = d, intervalo(s, fim)
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
                # "Promotion/Relegation Playoff [Apr 10]"; a nota da data ("(also Charity Shield match)", 2003; "for Piala
                # Sumbangsih]", 2024/25) não conta
                if FORA_DA_LIGA.search(cab) and viu_liga and cab[:1].isupper():
                    fora = True
            continue
        if re.match(r"(?i)^\[\s*date\s*(\?|unknown)", s):   # "[date?]" (2001/02): o jogo abaixo não tem data
            data, entre_ = None, None
            continue
        if s.startswith("["):
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*-\s*\d+", s)   # título: na coluna 0
                and not NAO_TITULO.search(s) and not re.search(r"[a-z]{3}\.$", s)   # frase ("... Penang qualified.")
                and not s.startswith(("NB", "(", "*", "-", "=")) and (s[:1].isupper() or s[:1].isdigit())):
            secao = s
            if re.match(r"(?i)^(round|week|matchday|third place|semi|quarter|final\b|first leg|second leg|playoff)", s):
                data, entre_ = None, None   # seção nova sem data não herda a da anterior (KSA1-002)
            if re.match(r"(?i)^(region [a-d]|final (group )?stage|group stage|qualifying stage|regional stage)", s):
                etapa = s
            if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|group \d|group [ab]\b)", s):
                bloco = s
            if FORA_DA_LIGA.search(s) and viu_liga:   # nota antes da liga ("... Saudi First Division") não conta
                fora = True
            elif re.match(r"(?i)^(round|playoff|semi|final|championship|regular|group|league|table|super league|"
                          r"liga|first division|divisyen 1|malaysian league|first level)", s):
                fora = fora and not re.match(r"(?i)^(super league|liga super|liga perdana 1?$|divisyen 1|first division|"
                                             r"malaysian league|first level)", s)
    return {"tabelas": tabelas, "jogos": jogos}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["fora"], x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["gp"], x["gc"], x["pontos"])
    for x in p["jogos"]:
        print("J", x["fora"], x["secao"][:25], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["autores"][:60])
