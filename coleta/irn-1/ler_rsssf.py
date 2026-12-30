"""Lê as páginas da RSSSF do Irã (data/coleta/irn-1/rsssf/iranNN.html e iranNNNN.html, uma por temporada; o nome
é o ano em que a temporada termina, menos nos anos 1990: iran91 = 1991/92, iran92 = 1992/93, iran93 = 1993/94 (a
"Azadegan League 1993") e iran94 = 1994/95; ver ARQUIVO).

Cada página traz, em seções: a tabela final (às vezes por grupo), as rodadas da liga com os jogos (1998/99 em diante;
a "Halfway Table" de 2015/16 em diante fica no meio deles) e as fases da Copa Hazfi, misturadas ("1/16 Finals",
"Quarterfinals", "Jaam Hazfi"), que vão para `fora`. A leitura é por linha:
- bloco: o título acima das rodadas e das pernas ("First Stage", "Championship Playoff", "Fifth Place Playoff");
- título de seção: linha sem placar que não é data nem autores ("Round 1", "Playoffs", "Kings Cup 1991/92"...); a seção
  vale para os jogos abaixo, e o que vem depois de uma copa ou de outra divisão não é da liga (ver `da_liga`);
- data: "[Oct 24]", "Round 1 [Oct 15,16]" (vale a primeira) ou no fim da linha do jogo ("... [Dec 18]", jogo remarcado);
- jogo: "Mandante   2-1  Visitante"; ida e volta numa linha só: "Ahly 0-2 0-0 Ittifaq";
- autores: a linha de baixo entre colchetes, "[Nasser Eid 55, 61; Idris Adam 85]" (mandante; visitante), com o minuto em
  vários jeitos ("34", "(54')", "45+1", "50pen", "7og", "(og)");
- tabela: "1.Al-Hilal  14 11 3 0 34- 8 25 ...".

Uso como biblioteca: pagina(fim) -> {"tabelas": [...], "jogos": [...]}; para ver: python coleta/irn-1/ler_rsssf.py <fim>
"""
from __future__ import annotations

import datetime
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-asia"))
from datas_rsssf import ano_na_temporada, mes_dia  # noqa: E402
from explicacoes import CONSERTA_TEXTO  # noqa: E402

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "irn-1" / "rsssf"
MESES = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
NOME = r"[A-Za-z'][\w'.,&()/ -]*?[\w.)']"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+(?:(\d+)\s*-\s*(\d+)\s+)?({NOME})(?:\s{{2,}}|\s*\[|\s*\(|\s*$)(.*)$")
AWD = re.compile(r"^\s*([A-Za-z'][\w'.,&()/ -]*?[\w.)'])\s+awd\s+([A-Za-z'][\w'.,&()/ -]*?[\w.)'])\s*(\[.*)$")
NOME_T = r"[A-Za-z'][A-Za-z'.,&()/ -]*?[A-Za-z.)']"   # nome na tabela: sem dígitos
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
FORA_DA_LIGA = re.compile(r"(?i)\bcup\b|division\s*[12]|first division|second division|super cup|champions cup|"
                          r"federation|olympic|youth|reserve|friendl|crown prince|kings? cup|golden cup")


ARQUIVO = {1971: "iran70.html", 1992: "iran91.html", 1993: "iran92.html", 1994: "iran93.html", 1995: "iran94.html"}


def texto(fim: int) -> str:
    if fim in (1989, 1991):   # 1988/89 (Qods das seleções) e 1990/91 (sem campeonato): o arquivo iran91 é 1991/92
        return ""
    for nome in ([ARQUIVO[fim]] if fim in ARQUIVO else [f"iran{fim % 100:02d}.html", f"iran{fim}.html"]):
        arq = PASTA / nome
        if arq.exists():
            b = arq.read_bytes()
            t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
            t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
            t = t.replace("\x96", "-")   # travessão do Windows ("Pas Tehran  4–2 Taj Abadan", iran70)
            # os outros bytes 0x80-0x9f são do cp1252, não do latin-1 (RC5-350: "Anis Me\x9aanovic" de iran06 = Mešanović);
            # nas páginas do Irã só há o 0x96 (acima) e o 0x9a (iran06, 2 vezes)
            t = re.sub("[\x80-\x9f]", lambda m: bytes([ord(m.group())]).decode("cp1252", "ignore") or m.group(), t)
            t = re.sub(r"(?m)^(\s*\[[^\]\n]*)\}\s*$", r"\1]", t)   # "[... att: 50}" (2000/01): fecha com "]"
            for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
                if ano == fim:
                    assert antes in t, (fim, antes)
                    t = t.replace(antes, depois)
            return t
    return ""


_VIROU: list = [False]   # a página já passou por uma data de janeiro a junho (zerado em pagina(); datas_rsssf.py)


def _data(s: str, fim: int) -> str | None:
    """Data entre colchetes ("[Oct 24]"); só com o nome do mês inteiro ou abreviado (datas_rsssf.py: "[Junior 6" é autor)."""
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    ano = ano_escrito or ano_na_temporada(mes, dia, fim, _VIROU[0])   # janela da temporada (datas_rsssf.py)
    d = datetime.date(ano, mes, dia)
    if mes <= 6 and ano == fim:
        _VIROU[0] = True
    return d.isoformat()


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Nasser Eid 55, 61; Idris Adam 85]" -> ([(nome, minuto, tipo)...] do mandante, [...] do visitante); None quando
    não dá para separar os lados. tipo: normal, penalti, contra."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    s = re.sub(r"\(([^()]*)\)", lambda m: "(" + m.group(1).replace(";", ",") + ")", s)   # "(20'; 40')": mesmo jogador
    s = re.sub(r"\s*\[pen\.?\]\s*(\d+)", r" \1pen", s)   # "Reza Sahebi [pen] 6" (iran00, RC5-326): pênalti aos 6'
    s = re.sub(r"\s*\(pen\.?\)\s*(\d+)", r" \1pen", s)   # "Reza Ostovari (pen) 71" (iran00): pênalti aos 71'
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


def pagina(fim: int) -> dict:
    _VIROU[0] = False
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
                txt += " " + re.sub(r"^.*?\s{3,}", "", linhas[k].strip()) if re.search(r"\s{3,}\S", linhas[k]) else " " + linhas[k].strip()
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
            continue
        if s.startswith("["):
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*-\s*\d+", s)   # título: na coluna 0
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
            elif re.match(r"(?i)^(round|playoff|semi|final|championship|regular|group|saudi league|professional league|"
                          r"premier league|league|table|final table)", s):
                fora = fora and not re.match(r"(?i)^(saudi league|professional league|premier league|regular)", s)
    return {"tabelas": tabelas, "jogos": jogos}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(int(sys.argv[1]))
    for x in p["tabelas"]:
        print("T", x["fora"], x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["gp"], x["gc"], x["pontos"])
    for x in p["jogos"]:
        print("J", x["fora"], x["secao"][:25], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["autores"][:60])
