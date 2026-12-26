"""Lê as páginas da RSSSF dos Emirados (data/coleta/uae-1/rsssf/uaeNN.html e uaeNNNN.html, uma por temporada; o nome
é o ano em que a temporada termina).

Cada página traz, em seções: a tabela final (às vezes por grupo), as rodadas da liga com os jogos, o playoff do título
(1990/91 a 2006/07, "Golden Box") e as copas do ano (Copa do Rei, Copa do Príncipe Herdeiro, Copa da Federação...). A
leitura é por linha:
- bloco: o título acima das rodadas e das pernas ("First Stage", "Championship Playoff", "Fifth Place Playoff");
- título de seção: linha sem placar que não é data nem autores ("Round 1", "Playoffs", "Kings Cup 1991/92"...); a seção
  vale para os jogos abaixo, e o que vem depois de uma copa ou de outra divisão não é da liga (ver `da_liga`);
- data: "[Oct 24]" ou no fim da linha do jogo ("... [Dec 18]", jogo remarcado); intervalo ("Round 1 [Oct 15,16]",
  "[Sep 11-15]"): a data é a do 1º dia e "entre" guarda os dois (D-228: o jogo fica sem data, fontes.rsssf_jogos);
- jogo: "Mandante   2-1  Visitante"; ida e volta numa linha só: "Ahly 0-2 0-0 Ittifaq";
- autores: a linha de baixo entre colchetes, "[Nasser Eid 55, 61; Idris Adam 85]" (mandante; visitante), com o minuto em
  vários jeitos ("34", "(54')", "45+1", "50pen", "7og", "(og)");
- tabela: "1.Al-Hilal  14 11 3 0 34- 8 25 ...".

Uso como biblioteca: pagina(fim) -> {"tabelas": [...], "jogos": [...]}; para ver: python coleta/uae-1/ler_rsssf.py <fim>
"""
from __future__ import annotations

import datetime
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-asia"))
from datas_rsssf import DATA, MES_RX, MESES, ano_na_temporada, mes_dia  # noqa: E402

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "uae-1" / "rsssf"
MESES = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
NOME = r"[A-Za-z'][\w'.,&()/ -]*?[\w.)']"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+(?:(\d+)\s*-\s*(\d+)\s+)?({NOME})(?:\s{{2,}}|\s*\[|\s*\(|\s*$)(.*)$")
AWD = re.compile(r"^\s*([A-Za-z'][\w'.,&()/ -]*?[\w.)'])\s+awd\s+([A-Za-z'][\w'.,&()/ -]*?[\w.)'])\s*(\[.*)$")
NOME_T = r"[A-Za-z'][A-Za-z'.,&()/ -]*?[A-Za-z.)']"   # nome na tabela: sem dígitos
TABELA = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(\d+)\s*(.*)$")
# tabelas incompletas dos anos 1977-1986: só jogos e pontos ("1.Al-Ahli  18   29  Champions") ou só a ordem
TABELA_CURTA = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})\s+(\d+)\s{{3,}}(\d+)\s*(\D.*)?$")
TABELA_ORDEM = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})\s*$")
# 1985/86: sem gols (" 1.Al Nasr             18  12  3  3    27")
TABELA_SEM_GOLS = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s{{2,}}(\d+)\s*(\D.*)?$")
# 1982/83: só os pontos (" 1.Al-Wasl                                  25 points")
TABELA_PONTOS = re.compile(rf"^\s*(\d+)\.\s*({NOME_T})\s+(\d+)\s+points?\b\s*(.*)$")
# 1989/90: linha sem a posição, empatada com a de cima ("   Al Shabab           26  17  6  3  48-25  40  ...")
TABELA_SEM_POS = re.compile(rf"^\s{{2,}}({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(\d+)\s*(.*)$")
FORA_DA_LIGA = re.compile(r"(?i)\bcup\b|division\s*[12]|first division|second division|super cup|champions cup|"
                          r"federation|olympic|youth|reserve|friendl|crown prince|kings? cup|golden cup")

# apóstrofo e aspas do cp1252 (bytes 0x91-0x94: ‘ ’ “ ”), que o latin-1 lê como caractere de controle,
# na forma que a liga já usa (' e "): "Simba N'Diaye", "Ahmed Dia'a" (RC5-334)
CP1252_ASPAS = str.maketrans({"\x91": "'", "\x92": "'", "\x93": '"', "\x94": '"'})


def texto(fim: int) -> str:
    for nome in (f"uae{fim % 100:02d}.html", f"uae{fim}.html"):
        arq = PASTA / nome
        if arq.exists():
            b = arq.read_bytes()
            t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
            t = t.translate(CP1252_ASPAS)   # RC5-334
            return html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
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


_SEGUNDO_DIA = re.compile(r"^\s*(?:,|-|&|/|and)\s*(?:" + MES_RX + r"\.?\s+)?(\d{1,2})\s*$", re.I)


def _intervalo(s: str, fim: int) -> tuple[str, str] | None:
    """Os dois dias de "[Sep 11-15]", "[Dec 5,6]" ou "[Jan 31 - Feb 1]" (D-228, 25/12/2026: o jogo fica sem data, com a
    nota "data entre ..."); None quando o colchete tem um dia só. Não mexe na virada do ano (_VIROU)."""
    m = DATA.search(s or "")
    if not m:
        return None
    seg = _SEGUNDO_DIA.match(m.group(3))
    if not seg:
        return None
    mes1, dia1 = MESES[m.group(1).lower()[:3]], int(m.group(2))
    mes2 = MESES[seg.group(1).lower()[:3]] if seg.group(1) else mes1
    dia2 = int(seg.group(2))
    try:
        d1 = datetime.date(ano_na_temporada(mes1, dia1, fim, _VIROU[0]), mes1, dia1)
        d2 = datetime.date(ano_na_temporada(mes2, dia2, fim, _VIROU[0] or mes2 <= 6), mes2, dia2)
    except ValueError:
        return None
    return (d1.isoformat(), d2.isoformat()) if d2 > d1 else None


def entre(d1: str, d2: str) -> str:
    """Texto da nota D-228: "data entre 5 e 6/12 (a página dá só o intervalo)"; "31/01 e 01/02" se o mês muda."""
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
    entre_ = None   # os dois dias quando a data da rodada é um intervalo (D-228)
    bloco = ""   # o título acima das rodadas e das pernas ("First Stage", "Championship Playoff", "Fifth Place Playoff")
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        artilheiros = re.search(r"(?i)scorer", secao)
        t = None if artilheiros else TABELA.match(linha)
        sp = None if t or artilheiros or not tabelas else TABELA_SEM_POS.match(linha)
        if sp and tabelas[-1]["secao"] == secao:   # empatado com a linha de cima: herda a posição (1989/90, UAE1-003)
            tabelas.append({"secao": secao, "bloco": bloco, "pos": tabelas[-1]["pos"], "sem_pos": True,
                            "nome": sp.group(1).strip(), "jogos": int(sp.group(2)), "v": int(sp.group(3)),
                            "e": int(sp.group(4)), "d": int(sp.group(5)), "gp": int(sp.group(6)), "gc": int(sp.group(7)),
                            "pontos": int(sp.group(8)), "obs": sp.group(9).strip(), "fora": fora})
            continue
        tg = None if t or artilheiros else TABELA_SEM_GOLS.match(linha) or TABELA_PONTOS.match(linha)
        if tg:   # 1985/86: J V E D Pts, sem gols (UAE1-001); 1982/83: "1.Al-Wasl  25 points" (UAE1-002)
            sem_gols = tg.re is TABELA_SEM_GOLS
            tabelas.append({"secao": secao, "bloco": bloco, "pos": int(tg.group(1)), "nome": tg.group(2).strip(),
                            "jogos": int(tg.group(3)) if sem_gols else None,
                            "v": int(tg.group(4)) if sem_gols else None, "e": int(tg.group(5)) if sem_gols else None,
                            "d": int(tg.group(6)) if sem_gols else None, "gp": None, "gc": None,
                            "pontos": int(tg.group(7)) if sem_gols else int(tg.group(3)),
                            "obs": ((tg.group(8) if sem_gols else tg.group(4)) or "").strip(), "fora": fora})
            viu_liga = viu_liga or not fora
            continue
        tc = None if t or artilheiros else TABELA_CURTA.match(linha) or TABELA_ORDEM.match(linha)
        if tc:
            curta = tc.re is TABELA_CURTA
            tabelas.append({"secao": secao, "bloco": bloco, "pos": int(tc.group(1)), "nome": tc.group(2).strip(),
                            "jogos": int(tc.group(3)) if curta else None, "v": None, "e": None, "d": None, "gp": None,
                            "gc": None, "pontos": int(tc.group(4)) if curta else None,
                            "obs": (tc.group(5) or "").strip() if curta else "", "fora": fora})
            viu_liga = viu_liga or not fora
            continue
        if t:
            tabelas.append({"secao": secao, "bloco": bloco, "pos": int(t.group(1)), "nome": t.group(2).strip(), "jogos": int(t.group(3)),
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
            campo = re.search(r"originally (\d+)-(\d+)", txt)
            if dado:
                jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": _data(txt, fim) or data,
                              "entre": _intervalo(txt, fim) if _data(txt, fim) else entre_, "mandante": a.group(1).strip(),
                              "visitante": a.group(2).strip(), "obs": txt.strip(" []"), "linha": s, "autores": "",
                              "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "campo": (int(campo.group(1)), int(campo.group(2))) if campo else None})
                viu_liga = viu_liga or not fora
            continue
        j = JOGO.match(linha)
        if j and not re.match(r"^\s*\d+\.", linha):
            d_linha = _data(j.group(7), fim)
            d = d_linha or data
            e_ = _intervalo(j.group(7), fim) if d_linha else entre_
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
            base = {"secao": secao, "bloco": bloco, "fora": fora, "data": d, "entre": e_, "mandante": j.group(1).strip(), "visitante": j.group(6).strip(),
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
            entre_ = _intervalo(s, fim)
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
            continue
        if s.startswith("["):
            continue
        if len(s) < 70 and not re.search(r"\d+\s*-\s*\d+", s) and not s.startswith(("NB", "(", "*", "-", "="))                 and (s[:1].isupper() or s[:1].isdigit()):   # fora sublinhado ("=====") e continuação de nota
            secao = s
            if re.match(r"(?i)^(round|week|matchday|third place|semi|quarter|final\b|first leg|second leg|playoff)", s):
                data = entre_ = None   # seção nova sem data não herda a da anterior (KSA1-002)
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
