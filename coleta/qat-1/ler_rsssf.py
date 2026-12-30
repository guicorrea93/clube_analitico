"""Lê as páginas da RSSSF do Catar (data/coleta/qat-1/rsssf/qatNN.html e qatNNNN.html, uma por temporada; o nome é o
ano em que a temporada termina: qat80 = 1979/80, qat2014 = 2013/14). Há página de 1979/80, 1983/84, 1984/85, 1991/92,
1993/94 e de 1995/96 em diante.

Cada página traz, em seções: a tabela final da liga (repetida embaixo das rodadas de 2002/03 em diante), as rodadas com
os jogos (1996/97 em parte, 1998/99 a 2009/10 e 2012/13 em diante; a "Halfway Table" fica no meio delas) e depois as
copas (Emir/Amir Cup, Crown Prince Cup, Sheikh Jassem/Qassim Cup, Golden Four, o "Combined Tournament" de 2002/03 e
2003/04, a 2ª divisão, a repescagem), que vão para `fora`. A leitura é por linha, como no Irã (coleta/irn-1/ler_rsssf.py):
- título de seção: linha sem placar na coluna 0 ("Round 1", "Final Table:", "Prince Cup 2010"); "Arabi bye" e os
  resultados sem placar da 2ª divisão ("Maitheer   bt  Mseimeer") não são título;
- data: "[Oct 24]" ou no fim da linha do jogo ("... [Mar 1]"); "[later]" (1999/00): o jogo de baixo fica com a data de
  cima só por dentro (ordem dos jogos) e "later" = essa data (QAT1-007: sem data no pacote); intervalo ("Round 1 [Dec 31, Jan 1]", "[Dec 2,3]"): a
  data é a do 1º dia (ordem dos jogos) e "entre" guarda o 1º e o último (D-228, 25/12/2026: o jogo fica sem data no
  pacote, com a nota "data entre ...");
- jogo: "Mandante   2-1  Visitante"; ida e volta numa linha só: "Al Wakra  3-2 1-1 Al Sadd";
- autores: a linha de baixo entre colchetes, "[Ali Daei 10, 17; Mustafa Adam 23]" (mandante; visitante);
- tabela: " 1.Lekhwiya      26  16  5  5  55-30  53  Champions" (a cidade entre colchetes fica na observação).

Uso como biblioteca: pagina(fim) -> {"tabelas": [...], "jogos": [...]}; para ver: python coleta/qat-1/ler_rsssf.py <fim>
"""
from __future__ import annotations

import datetime
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-asia"))
from datas_rsssf import DATA, MES_RX, ano_na_temporada, mes_dia  # noqa: E402
from explicacoes import CONSERTA_TEXTO  # noqa: E402

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "qat-1" / "rsssf"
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
FORA_DA_LIGA = re.compile(r"(?i)\bcups?\b|second division|second level|qatar gas league|golden four|combined tournament|"
                          r"promotion/relegation|relegation playoff|promotion playoff|olympic|youth|reserve|friendl|"
                          r"crown prince|fa shield")
NAO_TITULO = re.compile(r"\s(bye|bt|lt|drw|w/o|-)(\s|$)")   # "Arabi bye", "Maitheer   bt  Mseimeer" (2ª divisão)


ARQUIVO: dict[int, str] = {}


def texto(fim: int) -> str:
    for nome in ([ARQUIVO[fim]] if fim in ARQUIVO else [f"qat{fim % 100:02d}.html", f"qat{fim}.html"]):
        arq = PASTA / nome
        if arq.exists():
            b = arq.read_bytes()
            t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("latin-1")
            t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
            t = t.replace("\x96", "-")   # travessão do Windows
            # aspas e apóstrofo do cp1252 (QAT1-006): o apelido entre aspas simples ("\x91Calo\x92 Carlos ...") fica entre
            # aspas duplas, como o "\x93Kalou\x94"; o apóstrofo ("Ala\x92a Hubail") vira "'"
            t = re.sub(r"\x91([^\x91\x92\n]{1,30})\x92", r'"\1"', t)
            t = t.replace("\x92", "'").replace("\x91", "'").replace("\x93", '"').replace("\x94", '"')
            # RC5-342: o apelido entre aspas simples retas ("Carlos Pedro 'Calo' 41pen", "Aboubacer 'Titi' Camara") também
            # fica entre aspas duplas (senão o leitor dos autores come a aspa do fim: "Carlos Pedro 'Calo"); o apóstrofo
            # dentro do nome ("Ala'a", "N'Diaye") tem letra antes e não entra
            t = re.sub(r"(?<![A-Za-z'])'([A-Z][a-z]{1,20})'(?![A-Za-z])", r'"\1"', t)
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


_OUTRO_DIA = re.compile(r"\s*(?:,|-|&|/)\s*(?:" + MES_RX + r"\.?\s+)?(\d{1,2})(?!\d)", re.I)


def _intervalo(s: str, fim: int) -> tuple[str, str] | None:
    """O 1º e o último dia de "[Nov 25,26]" ou "[Dec 31, Jan 1]" (D-228, 25/12/2026: o jogo fica sem data, com a nota
    "data entre ..."); None quando o colchete tem um dia só ou dá as duas pernas ("[May 8 and 11]"). Não mexe na virada
    do ano (_VIROU)."""
    m = DATA.search(s or "")
    if not m:
        return None
    resto, pos, outros = m.group(3), 0, []
    while (o := _OUTRO_DIA.match(resto, pos)) and o.end() > pos:
        outros.append(o)
        pos = o.end()
    if not outros or resto[pos:].strip():
        return None
    mes1, dia1 = MESES[m.group(1).lower()[:3]], int(m.group(2))
    mes2 = next((MESES[o.group(1).lower()[:3]] for o in reversed(outros) if o.group(1)), mes1)
    dia2 = int(outros[-1].group(2))
    try:
        d1 = datetime.date(ano_na_temporada(mes1, dia1, fim, _VIROU[0]), mes1, dia1)
        d2 = datetime.date(ano_na_temporada(mes2, dia2, fim, _VIROU[0] or mes2 <= 6), mes2, dia2)
    except ValueError:
        return None
    return (d1.isoformat(), d2.isoformat()) if d2 > d1 else None


def entre(d1: str, d2: str) -> str:
    """Texto da nota D-228: "data entre 25 e 26/11 (a página dá só o intervalo)"; "31/12 e 01/01" se o mês muda."""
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
    tabelas, jogos, notas = [], [], []
    secao, data, fora, viu_liga = "", None, False, False
    later = None   # "[later]": o jogo vem depois da data de cima, dia desconhecido (QAT1-007)
    entre_ = None   # o 1º e o último dia quando a data da rodada é um intervalo (D-228)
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
                jk = JOGO.match(linhas[k])
                if jk:   # a continuação divide a linha do jogo de baixo ("Arabi  1-3 Siliya   used suspended player]", QAT1-014)
                    txt += " " + jk.group(7).strip()
                else:
                    txt += " " + re.sub(r"^.*?\s{3,}", "", linhas[k].strip()) if re.search(r"\s{3,}\S", linhas[k]) else " " + linhas[k].strip()
                k += 1
            dado = re.search(r"awarded (\d+)-(\d+)", txt)
            campo = re.search(r"(?:originally|abandoned at) (\d+)-(\d+)", txt)
            if dado:
                jogos.append({"secao": secao, "bloco": bloco, "etapa": etapa, "fora": fora, "data": _data(txt, fim) or data,
                              "entre": _intervalo(txt, fim) if _data(txt, fim) else entre_, "mandante": a.group(1).strip(),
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
            base = {"secao": secao, "bloco": bloco, "etapa": etapa, "fora": fora, "data": d, "entre": e_, "mandante": j.group(1).strip(), "visitante": j.group(6).strip(),
                    "obs": j.group(7).strip(), "linha": s, "later": None if d_linha else later}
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
            data, later = d, None
            entre_ = _intervalo(s, fim)
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
                if FORA_DA_LIGA.search(cab) and viu_liga:   # "Promotion/Relegation Playoff [Apr 10]" (2009/10)
                    fora = True
            continue
        if re.match(r"(?i)^\[\s*date\s*(\?|unknown)", s):   # "[date?]" (2001/02): o jogo abaixo não tem data
            data = entre_ = later = None
            continue
        if re.match(r"(?i)^\[\s*later\s*\]$", s):   # "[later]" (1999/00): depois da data de cima, dia desconhecido
            later = data
            continue
        if s.startswith("NB"):   # "NB: Shahaniya promoted, Markheya relegated" (repescagem; fontes.rsssf_playoff)
            notas.append({"secao": secao, "fora": fora, "texto": s})
            continue
        if s.startswith("["):
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*-\s*\d+", s)   # título: na coluna 0
                and not NAO_TITULO.search(s)
                and not s.startswith(("NB", "(", "*", "-", "=")) and (s[:1].isupper() or s[:1].isdigit())):
            secao = s
            if re.match(r"(?i)^(round|week|matchday|third place|semi|quarter|final\b|first leg|second leg|playoff)", s):
                data = entre_ = later = None   # seção nova sem data não herda a da anterior (KSA1-002)
            if re.match(r"(?i)^(region [a-d]|final (group )?stage|group stage|qualifying stage|regional stage)", s):
                etapa = s
            if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|group \d|group [ab]\b)", s):
                bloco = s
            if FORA_DA_LIGA.search(s) and viu_liga:   # nota antes da liga ("... Saudi First Division") não conta
                fora = True
            elif re.match(r"(?i)^(round|playoff|semi|final|championship|regular|group|qatar stars league|league|table)", s):
                fora = fora and not re.match(r"(?i)^(qatar stars league|regular)", s)
    return {"tabelas": tabelas, "jogos": jogos, "notas": notas}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(int(sys.argv[1]))
    for x in p["tabelas"]:
        print("T", x["fora"], x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["gp"], x["gc"], x["pontos"])
    for x in p["jogos"]:
        print("J", x["fora"], x["secao"][:25], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["autores"][:60])
