"""Lê as páginas da RSSSF da liga tailandesa (data/coleta/tha-1/rsssf/thaiNN.html e thaiNNNN.html, uma por temporada).
O nome do arquivo não segue um ano fixo (thai97 = 1996/97, thai01 = 2001/02, thai2020 = 2020/21, thai2022 = 2021/22):
a temporada de cada página está em ARQUIVO, tirada do título dela (rsssf/paginas.json). 1997 não tem página.

Cada página traz, em seções: a tabela final da liga, as rodadas com os jogos e depois as copas (Thai FA Cup, League
Cup, Queen's Cup, Kor Royal Cup), a 2ª divisão (Division 1, Thai League 2) e a repescagem, que vão para `fora`. A
leitura é por linha, como no Catar (coleta/qat-1/ler_rsssf.py):
- data: "[Oct 24]", "Round 1 [Mar 9]" ou no fim da linha do jogo; em 1996/97, linha "17- 8-96" (dia-mês-ano). O ano
  da data sem ano sai da janela de meses da temporada (JANELA), nunca da última data lida;
- jogo: "Mandante   2-1  Visitante"; autores na linha de baixo entre colchetes;
- tabela: " 1.Muang Thong United (Nonthaburi)      31  26  2  3  73-24  80       Champions".

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...]}; para ver:
python coleta/tha-1/ler_rsssf.py <temporada>   (ex.: 1996/97, 2016)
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
PASTA = AQUI.parent.parent / "data" / "coleta" / "tha-1" / "rsssf"
MESES = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
NOME = r"[A-Za-z'][\w'.,&()/ -]*?[\w.)']"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+(?:(\d+)\s*-\s*(\d+)\s+)?({NOME})(?:\s{{2,}}|\s*\[|\s*\(|\s*$)(.*)$")
AWD = re.compile(r"^\s*([A-Za-z'][\w'.,&()/ -]*?[\w.)'])\s+awd\s+([A-Za-z'][\w'.,&()/ -]*?[\w.)'])\s*(\[.*)$")
NOME_T = r"[A-Za-z'][A-Za-z0-9'.,&()/ -]*?[A-Za-z0-9.)']"   # nome na tabela: dígito só no meio ("Osotspa M-150")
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
WO = re.compile(r"^\s*([A-Za-z'][\w'.,&()/ -]*?[\w.)'])\s+w/o\s+([A-Za-z'][\w'.,&()/ -]*?[\w.)'])(?:\s{2,}|\s*$)(.*)$")
FORA_DA_LIGA = re.compile(r"(?i)\bcups?\b|division [12]\b|second division|thai league 2|provincial league|"
                          r"promotion/relegation|relegation playoff|promotion playoff|olympic|youth|reserve|friendl|"
                          r"queen's cup|kor royal|yamaha|division one|second level|professional league|king's trophy")
NAO_TITULO = re.compile(r"\s(bye|bt|lt|drw|w/o|ppd|-)(\s|$)")   # "Sadd bye", "BEC   ppd KTB" (adiado, 1999), "X bt Y" (sem placar)


# temporada -> arquivo da RSSSF (títulos das páginas em rsssf/paginas.json)
ARQUIVO: dict[str, str] = {"1996/97": "thai97.html", "1998": "thai98.html", "1999": "thai99.html", "2000": "thai00.html",
                           "2001/02": "thai01.html", "2002/03": "thai03.html", "2003/04": "thai04.html",
                           "2004/05": "thai05.html", "2006": "thai06.html", "2007": "thai07.html", "2008": "thai08.html",
                           "2009": "thai09.html", "2020/21": "thai2020.html", "2021/22": "thai2022.html",
                           "2022/23": "thai2023.html", "2023/24": "thai2024.html", "2024/25": "thai2025.html",
                           "2025/26": "thai2026.html"}
ARQUIVO.update({str(a): f"thai{a}.html" for a in range(2010, 2020)})   # thai2011 se diz "2011/12": é a de 2011

# temporadas de dois anos: o primeiro mês do primeiro ano (o mês >= ele é do primeiro ano; o menor, do segundo); 2020/21
# à parte (fevereiro e março de 2020, parada da covid, setembro de 2020 a abril de 2021)
JANELA = {"1996/97": 7, "2001/02": 6, "2002/03": 7, "2003/04": 9, "2004/05": 7, "2021/22": 7, "2022/23": 7,
          "2023/24": 7, "2024/25": 7, "2025/26": 7}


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


_SETEMBRO: list = [False]   # 2020/21: a página já passou por setembro (zerado em pagina())
DATA_NUMERICA = re.compile(r"\s*(\d{1,2})(?:/\d{1,2})?-\s*(\d{1,2})-(\d{2})\s*")   # "17- 8-96", "23/25- 1-97" (1996/97)


def ano_da_data(mes: int, tp: str) -> int:
    ini, fim = anos(tp)
    if ini == fim:
        return ini
    if tp == "2020/21":
        if mes >= 9:
            _SETEMBRO[0] = True
            return 2020
        return 2021 if mes == 1 or _SETEMBRO[0] else 2020
    return ini if mes >= JANELA[tp] else fim


def _data(s: str, tp: str) -> str | None:
    """Data entre colchetes ("[Oct 24]"; datas_rsssf.mes_dia) ou a linha "17- 8-96" de 1996/97."""
    m = DATA_NUMERICA.fullmatch(s)
    if m:
        a = int(m.group(3))
        return datetime.date(1900 + a if a > 50 else 2000 + a, int(m.group(2)), int(m.group(1))).isoformat()
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    return datetime.date(ano_escrito or ano_da_data(mes, tp), mes, dia).isoformat()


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
        tg = None if t or artilheiros else TABELA_SEM_GOLS.match(linha)
        if tg:
            tabelas.append({"secao": secao, "bloco": bloco, "etapa": etapa, "pos": int(tg.group(1)), "nome": tg.group(2).strip(),
                            "jogos": int(tg.group(3)), "v": int(tg.group(4)), "e": int(tg.group(5)), "d": int(tg.group(6)),
                            "gp": None, "gc": None, "pontos": int(tg.group(7)), "obs": (tg.group(8) or "").strip(), "fora": fora})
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
                # a nota segue à direita da linha de baixo, depois do último espaço largo ("Samut Prakan City   1-0 Rayong
                #                in 87' due to power outage]", 2020/21)
                txt += " " + re.sub(r"^.*\s{3,}", "", linhas[k].strip()) if re.search(r"\s{3,}\S", linhas[k]) else " " + linhas[k].strip()
                k += 1
            dado = re.search(r"awarded (\d+)-(\d+)", txt)
            campo = re.search(r"(?:originally|abandoned at) (\d+)-(\d+)", txt)
            if dado:
                jogos.append({"secao": secao, "bloco": bloco, "etapa": etapa, "fora": fora, "data": _data(txt, fim) or data, "mandante": a.group(1).strip(),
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
        j = JOGO.match(linha)
        if j and not re.match(r"^\s*\d+\.", linha):
            d = _data(j.group(7), fim) or data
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
            base = {"secao": secao, "bloco": bloco, "etapa": etapa, "fora": fora, "data": d, "mandante": j.group(1).strip(), "visitante": j.group(6).strip(),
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
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
                if FORA_DA_LIGA.search(cab) and viu_liga:   # "Promotion/Relegation Playoff [Apr 10]" (2009/10)
                    fora = True
            continue
        if re.match(r"(?i)^\[\s*date\s*(\?|unknown)", s):   # "[date?]" (2001/02): o jogo abaixo não tem data
            data = None
            continue
        if s.startswith("["):
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*-\s*\d+", s)   # título: na coluna 0
                and not NAO_TITULO.search(s)
                and not s.startswith(("NB", "(", "*", "-", "=")) and (s[:1].isupper() or s[:1].isdigit())):
            secao = s
            if re.match(r"(?i)^(round|week|matchday|third place|semi|quarter|final\b|first leg|second leg|playoff)", s):
                data = None   # seção nova sem data não herda a da anterior (KSA1-002)
            if re.match(r"(?i)^(region [a-d]|final (group )?stage|group stage|qualifying stage|regional stage)", s):
                etapa = s
            if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|group \d|group [ab]\b)", s):
                bloco = s
            if FORA_DA_LIGA.search(s) and viu_liga:   # nota antes da liga ("... Saudi First Division") não conta
                fora = True
            elif re.match(r"(?i)^(round|playoff|semi|final|championship|regular|group|league|table|thai premier|"
                          r"thai league 1|thai league t1)", s):
                fora = fora and not re.match(r"(?i)^(thai premier league|thai league 1|thai league t1|regular)", s)
    return {"tabelas": tabelas, "jogos": jogos}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["fora"], x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["gp"], x["gc"], x["pontos"])
    for x in p["jogos"]:
        print("J", x["fora"], x["secao"][:25], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["autores"][:60])
