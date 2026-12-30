"""Lê as páginas da RSSSF do Paquistão (data/coleta/pak-1/rsssf/, pasta tablesp/ da RSSSF). Cópia adaptada do
coleta/mng-1/ler_rsssf.py.

Cada página traz o campeonato do ano e, depois, as outras competições (National Football Challenge Cup, PFF Cup, a 2ª
divisão "PFF League", os National Games, as ligas de cidade...). Por isso a liga é lida só no trecho dela: TRECHO dá, para
cada temporada (o rótulo da lista de campeões da RSSSF, "2008", "2012/13", "1997-2"), o arquivo, o título que abre o
trecho e o título que o fecha. O título da página engana: paki08.html diz "2008/09" e é a liga de 2008; paki98.html diz
"1998" e é a 45ª edição do campeonato nacional, a "1997-2" da lista (Faisalabad, 4 a 21/12/1997).

Formatos:
- tabela final (" 1.Water and Power Development Authority   30 23  5  2  98- 12 74  [WAPDA] (Lahore)"; de 1999 a 2003
  com a sigla entre colchetes antes dos números, "1.Allied Bank Limited [ABL]   2  2  0  0  8-1  6", que sai na leitura);
- rodadas com os jogos ("[May 28]" numa linha, ou "ABL   6-1   Police   [Jul 26]" com a data no fim da linha, de 1999 a
  2003); os autores na linha de baixo entre colchetes;
- "awd" (dado fora de campo, "[awarded 3-0, SSGC dns]"), "bt"/"lt" (vitória sem placar), "n/p" (não jogado), "abd"
  (abandonado) e "[annulled]" (anulado, 2018/19, os jogos do Ashraf Sugar).
O ano da data sem ano: nas temporadas de um ano, o próprio ano; nas de dois, a janela da temporada
(datas_rsssf.ano_na_temporada).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...]}; para ver:
python coleta/pak-1/ler_rsssf.py <temporada>   (ex.: 2008)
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
PASTA = AQUI.parent.parent / "data" / "coleta" / "pak-1" / "rsssf"
L = r"[^\W\d_]"   # letra
NOME = rf"(?:{L}|')[\w'.,&()/\" -]*?[\w.)'\"]"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*\(|\s*:|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o)\s+({NOME})\s*(\[.*)$")
# resultado sem placar: "Afghan Club   bt  Panther Club" (2005: vitória do mandante, sem os gols)
SEM_PLACAR = re.compile(rf"^\s*({NOME})\s+(lt|bt)\s+({NOME})\s*(\[.*)?$")
NOME_T = rf"(?:{L}|')(?:{L}|['.,&()/\" -]|(?<=[\w -])\d)*?(?:{L}|[.)'\"]|(?<=[\w -])\d)"
# "-." para o time que saiu no meio da temporada: sem posição
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
TABELA_SEM_POS = re.compile(rf"^\s{{2,}}({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
# a linha que diz que a data não é conhecida: "[?]", "[tba]", "[matches played until Jul 22; dates unknown]" (2004),
# "[inferred result between Sep 24 and Oct 13]" (2004)
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown|tba)\s*\]|^\[[^\]]*(\bdates? unknown|\binferred result)",
                      flags=re.I)
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|w/o|o/w|ppd|abd|awd|n/p|unk|\?\?\?)(\s|$)")

# temporada -> (arquivo, título que abre o trecho, título que fecha). O trecho abre na última linha com o título antes da
# primeira tabela ou do primeiro jogo (as páginas de 2009 em diante repetem o título no índice do começo).
TRECHO: dict[str, tuple[str, str, str]] = {
    "1975-2": ("paki75.html", "24th National Championship", "All Pakistan Prof."),
    "1984": ("paki84.html", "32nd National Soccer", "Interprovincial Championship"),
    "1985": ("paki85.html", "33rd National Soccer", "Interprovincial Championship"),
    "1992/93": ("paki92.html", "40th National Championship", "National Games 1992"),
    "1993/94": ("paki93.html", "41st National Soccer", "1992/93"),
    "1994": ("paki94.html", "42nd National Soccer", "1993/94"),
    "1997-1": ("paki97.html", "44th National Soccer", "Salma Begum"),
    "1997-2": ("paki98.html", "45th National Championship", "Lahore League 1998"),
    "1999": ("paki99.html", "46th National Championship", "Pakistan Cup Tournaments 1999"),
    "2000": ("paki00.html", "47th National Championship", "Other Tournaments 2000"),
    "2001": ("paki01.html", "48th National Championship", "Various other Tournaments 2001"),
    "2003": ("paki03.html", "49th National Championship", "Topscorers:"),
    "2004": ("paki04.html", "National A Division Football League 2004", "National Games 2004"),
    "2005": ("paki05.html", "Pakistan Premier League 2005", "National Football Challenge Cup 2005"),
    "2006/07": ("paki06.html", "Pakistan Premier League 2006/07", "National Football Challenge Cup 2005/06"),
    "2007/08": ("paki07.html", "Pakistan Premier League 2007/08", "GEO Super Football League 2007"),
    "2008": ("paki08.html", "Pakistan Premier League 2008", "Pakistan National Football Challenge Cup 2009"),
    "2009": ("paki09.html", "Pakistan Premier League 2009", "National Football Challenge Cup 2010"),
    "2010": ("paki2010.html", "Pakistan Premier League 2010", "National Football Challenge Cup 2011"),
    "2011": ("paki2011.html", "Pakistan Premier League 2011", "National Football Challenge Cup 2012"),
    "2012/13": ("paki2012.html", "Pakistan Premier League 2012/13", "PFF Cup 2013"),
    "2013/14": ("paki2013.html", "Pakistan Premier League 2013/14", "PFF Cup 2014"),
    "2014/15": ("paki2014.html", "Pakistan Premier League 2014/15", "PFF Cup 2015"),
    "2018/19": ("paki2018.html", "Pakistan Premier League 2018/19", "PFF Cup 2018"),
    "2021/22": ("paki2022.html", "Pakistan Premier League 2021/22", "2020/21"),
}
ARQUIVO: dict[str, str] = {tp: x[0] for tp, x in TRECHO.items()}
ARQUIVO["1948"] = "paki48.html"
# o dia marcado como incerto ("[Jul 12?]", 2004): D-246, o dia fica, com a nota "data incerta" (datas_rsssf.mes_dia
# lê o dia sem avisar)
INCERTO = re.compile(r"\[[A-Za-z]{3,9}\.?\s+\d{1,2}\s*\?")
# o intervalo dos dias da rodada no lugar da data ("[Jul 30-Aug 1]")
FAIXA = re.compile(r"\[([A-Za-z]{3,9}\.?\s+\d{1,2}\s*(?:,\s*\d{1,2}|-\s*(?:[A-Za-z]{3,9}\.?\s+)?\d{1,2})+)\]")


def anos(tp: str) -> tuple[int, int]:
    """"2012/13" -> (2012, 2013); "1975-1" -> (1975, 1975)."""
    ini = int(tp[:4])
    return ini, (ini + 1 if "/" in tp else ini)


def pagina_inteira(arquivo: str) -> str:
    arq = PASTA / arquivo
    if not arq.exists():
        return ""
    b = arq.read_bytes()
    if b[:2] in (b"\xff\xfe", b"\xfe\xff"):
        t = b.decode("utf-16")
    else:
        try:
            t = b.decode("utf-8")
        except UnicodeDecodeError:   # as páginas em cp1252 (2003, 2006/07, 2012/13)
            try:
                t = b.decode("cp1252")
            except UnicodeDecodeError:
                t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    return t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'").replace("\xa0", " ")


def texto(tp: str) -> str:
    """O trecho da temporada (TRECHO), com as correções (explicacoes.CONSERTA_TEXTO) e sem a sigla entre colchetes antes
    dos números da tabela ("1.Allied Bank Limited [ABL]   2  2 ...")."""
    if tp not in TRECHO:
        return ""
    arq, ini, fim = TRECHO[tp]
    linhas = pagina_inteira(arq).split("\n")
    com_dado = next((k for k, l in enumerate(linhas) if TABELA.match(l) or JOGO.match(l) and not l[:1].isspace()
                     and k > 5), len(linhas))
    abre = [k for k, l in enumerate(linhas) if l.strip().startswith(ini)]
    i = max([k for k in abre if k <= com_dado] or abre[:1])
    j = next((k for k in range(i + 1, len(linhas)) if linhas[k].strip().startswith(fim)), len(linhas))
    t = "\n".join(linhas[i:j])
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    t = re.sub(r"(?m)^(\s*(?:\d+|-)\.[^\[\n]*?)\s*\[[A-Z][\w. ]{0,14}\](?=\s+\d)", r"\1", t)
    return t


def _data(s: str, tp: str, virou: bool) -> str | None:
    """A data entre colchetes ("[May 28]", "[Jul 26]"); também depois do local ("Final [Quetta, Sep 5]", 1975-2)."""
    md = mes_dia(s) or mes_dia(re.sub(r"\[[A-Z][^\],\d]*,\s*(?=[A-Z][a-z]{2,8}\.?\s+\d)", "[", s))
    if not md:
        return None
    mes, dia, ano_escrito = md
    ini, fim = anos(tp)
    ano = ano_escrito or (ini if ini == fim else ano_na_temporada(mes, dia, fim, virou))
    return datetime.date(ano, mes, dia).isoformat()


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Khuda Bukhsh 35, 70]", "[Akhtar 61pen, Lal Bukhsh 72; Muhammad Ayub 23]" -> ([(nome, minuto, tipo)...] do
    mandante, [...] do visitante); None quando não dá para separar os lados ou contar os gols, ou quando falta um autor
    ("?"). Os lados vêm separados por ";". O gol sem minuto aparece de três jeitos: o nome solto ("Khuda Bukhsh"), o
    número de gols entre parênteses ("Khuda Bukhsh (2)") e o placar parcial no lugar do minuto ("Zakir Hussain 1-1")."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    s = re.split(r";?\s*half-time\b|\.\s*(?:Att|MPK|Missed|Ref|Sent|Red)\b|\bAtt\s*:|;\s*just before", s)[0]
    s = re.sub(r"\(\s*or\s+\d+\s*\?\s*\)", "", s)   # "58 (or 85?)"
    s = re.sub(r"\((?:1st|2nd|first|second) half\)", "", s)
    s = re.sub(r"\(pen\)", "pen", s)
    s = re.sub(r"\s*\(o\.?g\.?\)", " og", s)   # "Farooq Qaiser (og)"
    s = re.sub(r"~(\d)", r"\1", s)   # "~55": o minuto aproximado
    s = re.sub(r"([A-Za-z.])\s+\?", r"\1", s)   # "Tanvirul Hassan ?": o minuto desconhecido
    s = re.sub(r"\bog\s+(\d+)", r"\1og", s)
    s = re.sub(r"\b\d+-\d+\b", "", s)   # o placar parcial no lugar do minuto: o gol sem o minuto
    s = re.sub(r"\(\s*\)", "", s)
    if not s.strip():
        return None
    if gm and gv:
        lados = s.split(";")
        if len(lados) != 2:
            return None
    else:
        lados = [s, ""] if gm else ["", s]
    saida = []
    for lado in lados:
        gols = []
        for item in (x.strip() for x in re.split(r",(?!\s*\d)", lado)):
            if not item:
                continue
            m = re.fullmatch(r"(.*?)\s*\((\d)\)", item)   # "Khuda Bukhsh (2)": dois gols sem minuto
            if m:
                gols += [(m.group(1).strip(), None, "normal")] * int(m.group(2))
                continue
            m = re.fullmatch(r"([^\d]*?)\s*((?:\d+(?:\+\d+)?\s*(?:pen|p|og|o\.g\.)?\s*,?\s*)+)", item)
            if m and m.group(1).strip():
                nome = m.group(1).strip(" .'-")
                if not nome or nome == "?":
                    return None
                for mi, ac, tpg in re.findall(r"(\d+)(?:\+(\d+))?\s*(pen|p|og|o\.g\.)?", m.group(2)):
                    tipo = "contra" if tpg and tpg.lower().startswith("o") else "penalti" if tpg else "normal"
                    gols.append((nome, int(mi) + int(ac or 0), tipo))
                continue
            if re.fullmatch(r"[^\d]+", item):   # só o nome: um gol sem o minuto
                pen = bool(re.search(r"\bpen\b", item))
                og = bool(re.search(r"\bog\b", item))
                nome = re.sub(r"\s*\b(pen|og)\b", "", item).strip(" .'-")
                if not nome or nome == "?":   # o autor desconhecido: os gols do jogo ficam no texto
                    return None
                gols.append((nome, None, "contra" if og else "penalti" if pen else "normal"))
                continue
            return None
        saida.append(gols)
    return saida[0], saida[1]


def pagina(tp: str, trecho: list[str] | None = None) -> dict:
    """Tabelas e jogos do trecho da temporada (ou das linhas dadas, uma fase: parte2.py)."""
    linhas = texto(tp).split("\n") if trecho is None else trecho
    tabelas, jogos = [], []
    secao, data, bloco = "", None, ""
    intervalo = ""
    incerto = False   # o dia do cabeçalho marcado com "?" ("[Jul 12?]", D-246)
    virou = False   # a página já passou por uma data de janeiro a junho
    i = 0

    def ler_data(s: str) -> str | None:
        nonlocal virou
        d = _data(s, tp, virou)
        if d and 1 <= int(d[5:7]) <= 6:
            virou = True
        return d

    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        logo = tabelas and (tabelas[-1].get("_linha") == i - 1 or
                            tabelas[-1].get("_linha") == i - 2 and re.fullmatch(r"[\s-]*", linhas[i - 2]))
        tsp = TABELA_SEM_POS.match(linha) if logo else None
        if tsp:
            g = [int(x) for x in tsp.groups()[1:8]]
            tabelas.append({"secao": secao, "bloco": bloco, "pos": tabelas[-1]["pos"], "nome": tsp.group(1).strip(),
                            "jogos": g[0], "v": g[1], "e": g[2], "d": g[3], "gp": g[4], "gc": g[5], "pontos": g[6],
                            "obs": tsp.group(9).strip(), "_linha": i, "empatado": True})
            continue
        t = TABELA.match(linha)
        if t:
            tabelas.append({"secao": secao, "bloco": bloco, "pos": None if t.group(1) == "-" else int(t.group(1)),
                            "nome": t.group(2).strip(),
                            "jogos": int(t.group(3)), "v": int(t.group(4)), "e": int(t.group(5)), "d": int(t.group(6)),
                            "gp": int(t.group(7)), "gc": int(t.group(8)), "pontos": int(t.group(9)),
                            "obs": t.group(10).strip(), "_linha": i})
            continue
        a = AWD.match(linha)
        if a:
            txt = a.group(3)
            k = i   # o motivo continua na linha de baixo, na coluna da direita ("[awarded 0-3; originally 2-2,")
            while "]" not in txt and k < len(linhas) and len(linhas[k]) > 40 and not linhas[k][:30].strip():
                txt += " " + linhas[k].strip()
                k += 1
            dado = re.search(r"awarded (\d+)\s*[-:]\s*(\d+)", txt)
            dado_a = re.search(r"awarded to ([A-Za-z][\w .]*?)\s*\]", txt)   # "awarded to HBL" (2000), sem placar
            if dado and not re.search(r"(?i)annulled", txt):
                campo = re.search(r"originally (\d+)-(\d+)", txt)
                jogos.append({"secao": secao, "bloco": bloco, "data": ler_data(txt) or data,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "campo": (int(campo.group(1)), int(campo.group(2))) if campo else None})
            elif dado_a:
                jogos.append({"secao": secao, "bloco": bloco, "data": ler_data(txt) or data,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": None, "gv": None, "awd": True, "campo": None,
                              "sem_placar": "visitante" if dado_a.group(1).strip() == a.group(2).strip() else "mandante"})
            continue
        sp = SEM_PLACAR.match(linha)
        if sp:
            perdeu = sp.group(2) == "lt"
            jogos.append({"secao": secao, "bloco": bloco, "data": data, "mandante": sp.group(1).strip(),
                          "visitante": sp.group(3).strip(), "obs": (sp.group(4) or "").strip(), "linha": s,
                          "autores": "", "gm": None, "gv": None, "awd": False, "campo": None,
                          "sem_placar": "visitante" if perdeu else "mandante"})
            continue
        j = JOGO.match(linha)
        if j and re.match(r"(?i)^\s*(rounds?|till)\b", linha):
            j = None
        # frase das notas não é jogo: nome em minúscula ou com palavras do inglês
        if j and any(re.search(r"(?i)\b(were|was|of|from|to|and|in|on|matches|awarded|after|with|by|the|for|enter)\b", n)
                     and not re.match(r"(?i)^(water and power|bank of|government)", n)
                     or n[:1].islower() for n in (j.group(1), j.group(4))):
            j = None
        if j and not re.match(r"^\s*\d+\.", linha):
            proprio = ler_data(j.group(5))
            d = proprio or data
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            prox = linhas[k].strip() if k < len(linhas) else ""
            if prox.startswith("[") and not _data(prox, tp, virou) and not SEM_DATA.match(prox) \
                    and not re.match(r"(?i)^\[(red cards|yellow|annulled|awarded|[A-Z]{2,5}:)", prox):
                aut = prox
                while "]" not in aut and k + 1 < len(linhas):
                    k += 1
                    aut += " " + linhas[k].strip()
                i = k + 1
            obs = j.group(5).strip()
            awd = bool(re.search(r"(?i)\bawarded\b", aut + " " + obs))
            gm, gv = int(j.group(2)), int(j.group(3))
            campo = None
            dado = re.search(r"(?i)awarded (\d+)\s*-\s*(\d+)", aut + " " + obs)
            if dado and (int(dado.group(1)), int(dado.group(2))) != (gm, gv):
                campo, gm, gv = (gm, gv), int(dado.group(1)), int(dado.group(2))
            jogos.append({"secao": secao, "bloco": bloco, "data": d, "mandante": j.group(1).strip(),
                          "visitante": j.group(4).strip(), "obs": obs, "linha": s, "autores": "" if awd else aut,
                          "gm": gm, "gv": gv, "awd": awd, "campo": campo, "intervalo": "" if proprio else intervalo,
                          "incerto": bool(INCERTO.search(j.group(5))) if proprio else incerto})
            continue
        if SEM_DATA.match(s):
            data, intervalo, incerto = None, "", False
            continue
        if s.startswith("NB"):   # a nota fecha a data de cima ("NB: ZTBL withdrew and had all 13 remaining matches
            data, intervalo, incerto = None, "", False   # awarded 0-3 against them:", 2013/14: os jogos dados não têm data)
            continue
        d = ler_data(s)
        if d:
            incerto = bool(INCERTO.search(s))
        if d and s.startswith("["):
            data = d
            faixa = FAIXA.search(s)
            intervalo = faixa.group(1) if faixa else ""
            if faixa:
                data = None
            continue
        if d:   # o título com a data ("Final [Aug 19]", "Semifinals [Oct 3]")
            data = d
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab:
                secao = bloco = cab
            continue
        if SEM_DATA.match(s):
            data, intervalo = None, ""
            continue
        if s.startswith("["):
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*[-:]\s*\d+", s)
                and not NAO_TITULO.search(s) and not re.search(r"[a-z]{3}[.;]$", s) and "|" not in s
                and not s.startswith(("NB", "(", "*", "-", "=", "Promoted", "Relegated", "Qualified", "Champions:"))
                and (s[:1].isupper() or s[:1].isdigit())):
            secao = s
            if re.match(r"(?i)^(round|week|matchday|semi|quarter|final\b|first leg|second leg|playoff|1/8|"
                        r"third place|fourth place|fifth place|championship|group|pool)", s):
                data, intervalo, incerto = None, "", False
            if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|halfway|table at|table:)", s):
                bloco = s
    return {"tabelas": tabelas, "jogos": jogos}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["gp"], x["gc"], x["pontos"], "|", x["obs"][:30])
    for x in p["jogos"]:
        print("J", x["secao"][:20], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["obs"][:30], "|",
              x["autores"][:60])
    print(len(p["tabelas"]), "linhas de tabela,", len(p["jogos"]), "jogos")
