"""Lê as páginas da RSSSF da liga do Turcomenistão (data/coleta/tkm-1/rsssf/, pasta tablest/ da RSSSF; a temporada de
cada página é o título dela, em rsssf/paginas.json: "Turkmenistan 2003" -> "2003", "Turkmenistan 1997/98" -> "1997/98").
Cópia adaptada do coleta/vie-1/ler_rsssf.py.

Cada página traz a liga e, depois, outras competições do ano (a copa, a supercopa, a copa da federação, a 2ª divisão,
os artilheiros), que vão para `fora`. As páginas de 2009 em diante começam por um índice ("Türkmenistan 1. Toparlar
(Ýokary Liga)", "Turkmenistan Cup"), antes da liga. A liga vem nestes formatos:
- tabela final (" 1.Kopetdag Ashabad   28  27  0  1 151- 8  54"; "Table before winter break" no meio da temporada; "-."
  para o excluído no meio da temporada, 2024);
- tabela de confrontos ("Crosstable", 1992 a 1994): a linha dos códigos ("KOP  NEB  AKH ...") e uma linha por clube
  (" 1. Kopetdag Ashabad   XXX  0-1  1-0 ..."), mandante na linha; "+:-" e "-:+" são jogos dados (W.O.) sem placar;
- rodadas com os jogos ("Round 1 [Apr 6]", "Garagum  3-0 Nebitchi"; a data também numa linha própria, "[Apr 10]"), os
  autores entre colchetes na mesma linha ou nas de baixo ("[Airapetyan 2, Valkov(N) 75 og - Dayanch Urazov 11, ...]"),
  às vezes partidos em várias linhas;
- de 1996 a 1998/99, também a lista com o traço entre os clubes e o placar no fim ("Bezmeyin  - Nissa     0:2",
  "Nebitchi - Dagdan 3-2 [D.Meredov 49 pen, ...]"), com os autores entre parênteses e o minuto com apóstrofo em 1997/98
  ("(Mingazov'12, Teplyakov'57own - Agabayev'70)", que ficam só no texto dos gols);
- jogo dado: "Lebap   awd Talyp Sporty [awarded 3-0; abandoned at 2-2 in 88']" (com o placar dado) ou "Balkan   awd
  Ahal   [awarded 0-0 win to Balkan]" (a vitória sem gols: a tabela da RSSSF conta a vitória e não conta gols).
O ano da data é o da temporada (a liga é de ano civil desde 2000; 1997/98 e 1998/99 não têm datas).
D-228 (25/12/2026): a rodada com intervalo de datas ("Round 4 [May 17,18]", "[Sep 12,13?]"; 2008, 2009 e 2010) dá
o 1º dia na "data" (só para a ordem e os ids) e o intervalo em "entre" (intervalo(); a nota é entre()).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...], "cruzadas": [...]}; para ver:
python coleta/tkm-1/ler_rsssf.py <temporada>   (ex.: 2002)
"""
from __future__ import annotations

import datetime
import html
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-asia"))
from datas_rsssf import mes_dia  # noqa: E402
from explicacoes import CONSERTA_TEXTO  # noqa: E402

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "tkm-1" / "rsssf"
L = r"[^\W\d_]"   # letra (com os diacríticos do turcomeno: "Ş", "ý", "ä")
NOME = rf"(?:{L}|')[\w'.,&()/+ -]*?[\w.)'+]"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?=\s{{2,}}|\s*\[|\s*\(|\s*$)(.*)$")
# 1996 a 1998/99: "Bezmeyin  - Nissa     0:2", "Nebitchi - Dagdan 3-2 [D.Meredov 49 pen, ...]"
JOGO_TRACO = re.compile(rf"^\s*({NOME})\s+-\s+({NOME})\s+(\d+)\s*[:-]\s*(\d+)(?=\s|$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o)\s+({NOME})\s*(\[.*)$")
# resultado sem placar (código comum a, 02/01/2027): "X bt Y"/"X won Y" (vitória do mandante), "X lt Y"/"X lst Y" (do
# visitante), "X drw Y" (empate); 1998/99 (5 jogos) e 2006 (17)
SEM_PLACAR = re.compile(rf"^\s*({NOME})\s+(bt|lt|won|lst|drw)\s+({NOME})\s*(\[.*)?$")
NOME_T = rf"(?:{L}|')(?:{L}|['.,&()/+ -]|(?<=[\w -])\d)*?(?:{L}|[.)'+]|(?<=[\w -])\d)"
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
TABELA_SEM_POS = re.compile(rf"^\s{{2,}}({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
# a leitura da liga para nas outras competições do ano (títulos na coluna 0)
FORA_DA_LIGA = re.compile(r"(?i)\bcup\b|super ?cup|kubogy|second division|first league|birinji|division one|"
                          r"best player|promotion|federation|friendl|awards|serhetchi|"
                          r"turkmenistan football association")
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown)\s*\]", flags=re.I)
# D-246 (26/12/2026): o dia com "?" no colchete ("Round 22 [Nov 15?]", "[Dec 9?]", "Round 21 [Dec 2?; played as final
# round]"): o dia fica, com a nota (importar.d246); o intervalo com "?" ("[Sep 12,13?]") é da D-228
# (e "Round 13 [Jun 27 - played later?]", 2007: o dia marcado, com a dúvida se o jogo foi depois; revisão de 30/12/2026,
# TKM1-006)
INCERTO = re.compile(r"\[\s*(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s+\d{1,2}\s*"
                     r"(?:\?|-\s*played later\s*\?)", re.I)
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|won|lst|w/o|o/w|ppd|rep|abd|awd|n/p|\?\?\?)(\s|$)")
# a nota entre colchetes que não é de autores: jogo dado, abandonado, campo neutro, adiado
NOTA = re.compile(r"(?i)^\[?\s*(awarded|abandoned|annulled|in [A-Z]|played|at [A-Z]|ppd|postponed|aet|\d+-\d+\s*pen|"
                  r"att\s*:|originally|replay|technical result|also reported|this was|result stood)")

# temporada -> arquivo da RSSSF, pelo título da página ("Turkmenistan 1997/98" -> "1997/98")
ARQUIVO: dict[str, str] = {}
if (PASTA / "paginas.json").exists():
    for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
        _m = re.fullmatch(r"Turkmenistan (\d{4})(?:/(\d{2,4}))?", _t.strip())
        if _m:
            ARQUIVO[_m.group(1) + (f"/{_m.group(2)[-2:]}" if _m.group(2) else "")] = _a


def anos(tp: str) -> tuple[int, int]:
    ini = int(tp[:4])
    return ini, (ini + 1 if "/" in tp else ini)


def texto(tp: str) -> str:
    arq = PASTA / ARQUIVO.get(tp, "-")
    if not arq.exists():
        return ""
    b = arq.read_bytes()
    if b[:2] in (b"\xff\xfe", b"\xfe\xff"):
        t = b.decode("utf-16")
    else:
        try:
            t = b.decode("utf-8")
        except UnicodeDecodeError:   # latin-1, com as letras turcomenas em entidades HTML
            t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'").replace("\xa0", " ")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    return t


def _data(s: str, tp: str) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    ini, fim = anos(tp)
    return datetime.date(ano_escrito or (ini if ini == fim or mes >= 8 else fim), mes, dia).isoformat()


# D-228 (25/12/2026): a rodada com intervalo de datas ("Round 4 [May 17,18]", "[Sep 12,13?]", "[Nov 6,7]"; 2008 a 2010)
INTERVALO = re.compile(r"\[\s*(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s*(\d{1,2})\s*[,/-]\s*"
                       r"(?:(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?\s*)?(\d{1,2})\s*\??\s*\]")
_MES = {m: k for k, m in enumerate(("Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"), 1)}


def intervalo(s: str, tp: str) -> tuple[str, str] | None:
    """O 1º e o último dia de "[May 17,18]" ou "[Sep 30, Oct 1]" (D-228: o jogo fica sem data, com a nota "data entre
    ..."); None quando o colchete tem um dia só ou os dias ficam a mais de 4 dias (as duas pernas de uma copa, "[Aug 3,
    10]"). O 1º dia continua na data por dentro do código (ordem dos jogos e ids); o pacote grava a data vazia."""
    m = INTERVALO.search(s or "")
    if not m:
        return None
    ini, fim = anos(tp)
    mes1, dia1 = _MES[m.group(1)], int(m.group(2))
    mes2, dia2 = _MES[m.group(3)] if m.group(3) else mes1, int(m.group(4))
    try:
        d1 = datetime.date(ini if ini == fim or mes1 >= 8 else fim, mes1, dia1)
        d2 = datetime.date(ini if ini == fim or mes2 >= 8 else fim, mes2, dia2)
    except ValueError:
        return None
    return (d1.isoformat(), d2.isoformat()) if 0 < (d2 - d1).days <= 4 else None


def entre(d1: str, d2: str) -> str:
    """Texto da nota D-228: "data entre 17 e 18/05 (a página dá só o intervalo)"; "30/09 e 01/10" se o mês muda."""
    dias = f"{int(d1[8:])} e {int(d2[8:])}/{d2[5:7]}" if d1[5:7] == d2[5:7] else f"{d1[8:]}/{d1[5:7]} e {d2[8:]}/{d2[5:7]}"
    return f"data entre {dias} (a página dá só o intervalo)"


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Airapetyan 2, Valkov(N) 75 og - Dayanch Urazov 11, Seyidov 26]" -> ([(nome, minuto, tipo)...] do mandante,
    [...] do visitante); None quando não dá para separar os lados ou ler os nomes. Os lados vêm separados por " - " (e,
    de 2025 em diante, os autores de cada lado por ";") ou, nas páginas antigas, por ";". Sem o minuto, "A.Meredov-2" são
    dois gols e "V.Alekperov", um (2003); "Shikhiyev-pen" é um pênalti."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    # o resto depois dos autores: público, pênalti perdido ou defendido, árbitro, expulsão e, de 2025 em diante, o
    # estádio ("... Welmyrat Ballakow 67. Aşgabat, ..."): a frase nova depois do último minuto
    s = re.split(r"\.\s*(?:Att|MPK|Missed|Saved|Ref|Sent|Red)\b|\bAtt\s*:|\b(?:Missed|Saved) PK\b|(?<=\d)\.\s+(?=[^\W\d_])",
                 s)[0]
    s = re.sub(r"\s*\((?:[^\W\d_][^\W\d_'.]{0,5})\)", "", s)   # o clube do gol contra ("Valkov(N) 75 og", "(Asg)")
    s = s.strip(" .;,")
    if not s:
        return None
    if gm and gv:
        lados = re.split(r"\s+-\s+", s)
        if len(lados) != 2:
            lados = s.split(";")
        if len(lados) != 2:
            return None
    else:
        lados = [s, ""] if gm else ["", s]
    saida = []
    for lado in lados:
        gols, ultimo = [], None
        for item in (x.strip() for x in re.split(r"[,;]", lado)):
            if not item:
                continue
            m = re.fullmatch(rf"((?:{L}|')[^\d]*?)\s+((?:\d+(?:\+\d+)?\s*(?:pen|p|og|o\.g\.)?\s*)+)", item)
            if m:
                ultimo = m.group(1).strip(" .'-")
                for mi, ac, tpg in re.findall(r"(\d+)(?:\+(\d+))?\s*(pen|p|og|o\.g\.)?", m.group(2)):
                    tipo = "contra" if tpg and tpg.lower().startswith("o") else "penalti" if tpg else "normal"
                    gols.append((ultimo, int(mi) + int(ac or 0), tipo))
                continue
            m = re.fullmatch(r"(\d+)(?:\+(\d+))?\s*(pen|p|og|o\.g\.)?", item)
            if m and ultimo:   # "Bagdasaryan 83, 90+2": outro gol do de antes
                tipo = "contra" if m.group(3) and m.group(3).lower().startswith("o") else "penalti" if m.group(3) else "normal"
                gols.append((ultimo, int(m.group(1)) + int(m.group(2) or 0), tipo))
                continue
            m = re.fullmatch(rf"((?:{L}|')[^\d?]*?)-(\d+|pen)", item)
            if m:   # "A.Meredov-2", "Shikhiyev-pen" (sem o minuto)
                ultimo = m.group(1).strip(" .'-")
                n = 1 if m.group(2) == "pen" else int(m.group(2))
                gols += [(ultimo, None, "penalti" if m.group(2) == "pen" else "normal")] * n
                continue
            m = re.fullmatch(rf"((?:{L}|')[^\d?]*?)(\s+(?:pen|og))?", item)
            if m and len(m.group(1).strip()) >= 3:   # "V.Alekperov" (um gol, sem o minuto)
                ultimo = m.group(1).strip(" .'-")
                tipo = "penalti" if m.group(2) and "pen" in m.group(2) else "contra" if m.group(2) else "normal"
                gols.append((ultimo, None, tipo))
                continue
            return None   # "?", "???" ou outra coisa: sem autores
        saida.append(gols)
    return saida[0], saida[1]


def _cruzada(linhas: list[str], i: int) -> tuple[list[dict], int]:
    """A tabela de confrontos cuja linha dos códigos ("KOP  NEB  AKH ...") é linhas[i]: os jogos e a linha onde ela
    termina. Cada linha de clube: " 1. Kopetdag Ashabad   XXX  0-1  1-0 ..." (o número, o nome, as casas); "XXX" na
    diagonal; "+:-" é o jogo dado ao mandante e "-:+" ao visitante, sem placar (W.O.)."""
    cods = linhas[i].split()
    if len(cods) < 4 or not all(re.fullmatch(r"[A-ZÜÖÇŞÄÝ]{2,4}", c) for c in cods):
        return [], i + 1
    linhas_t = []
    k = i + 1
    while k < len(linhas) and linhas[k].strip():
        m = re.match(r"^\s*\d+\.\s*(\S.*?)\s{2,}(XXX\s.*|\S+\s.*)$", linhas[k].rstrip())
        if not m:
            break
        cel = m.group(2).split()
        nome = m.group(1).strip()
        # o nome pode terminar com uma casa colada ("Kolhozchi Turkmen-Kala  1-14 0-2"): as casas são as últimas
        if len(cel) != len(cods):
            tudo = linhas[k].split()
            cel = tudo[-len(cods):]
        linhas_t.append((nome, cel))
        k += 1
    jogos = []
    if len(linhas_t) == len(cods):
        for a, (mand, cel) in enumerate(linhas_t):
            for b, c in enumerate(cel):
                if a == b:
                    continue
                r = re.fullmatch(r"(\d+)-(\d+)", c)
                if r:
                    jogos.append({"mandante": mand, "visitante": linhas_t[b][0], "gm": int(r.group(1)),
                                  "gv": int(r.group(2)), "awd": False, "vencedor": None, "marca": c})
                elif c in ("+:-", "-:+"):
                    jogos.append({"mandante": mand, "visitante": linhas_t[b][0], "gm": None, "gv": None, "awd": True,
                                  "vencedor": "m" if c == "+:-" else "v", "marca": c})
    return jogos, k


def _nota_awd(txt: str, m: str, v: str) -> dict | None:
    """"[awarded 0-0 win to Balkan]": a vitória sem gols; "[awarded 3-0; ...]", "[awarded 0-3, ...]": o placar dado."""
    dado = re.search(r"(?i)awarded (\d+)\s*[-:]\s*(\d+)(?!\s*(?:win|loss))", txt)
    win = re.search(r"(?i)awarded 0-0 win to ([^;,\]]+)", txt)
    if win:
        quem = win.group(1).strip()
        k = lambda s: re.sub(r"[^a-z]", "", s.lower())[:5]
        lado = "m" if k(quem) == k(m) else "v" if k(quem) == k(v) else None
        return {"gm": None, "gv": None, "vencedor": lado}
    if dado:
        return {"gm": int(dado.group(1)), "gv": int(dado.group(2)), "vencedor": None}
    return None


def pagina(tp: str, trecho: list[str] | None = None) -> dict:
    """Tabelas, jogos e tabelas de confrontos da página. Com trecho (as linhas de uma fase; parte2.py), lê só elas, sem
    o corte das outras competições."""
    linhas = texto(tp).split("\n") if trecho is None else trecho
    tabelas, jogos, cruzadas, sem_placar = [], [], [], []
    secao, data, fora, viu_liga, bloco = "", None, False, False, ""
    faixa = None   # o intervalo da data em vigor (D-228), ou None
    incerto = None   # o dia do cabeçalho marcado com "?" (D-246), ou None
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        if re.match(r"(?i)^cross-?table", s) and not fora:
            k = i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            jj, fim = _cruzada(linhas, k)
            if jj:
                cruzadas.append([dict(j, titulo=secao or s) for j in jj])
                viu_liga = True
            i = fim
            continue
        logo = tabelas and tabelas[-1].get("_linha") == i - 1
        tsp = TABELA_SEM_POS.match(linha) if logo else None
        if tsp:
            g = [int(x) for x in tsp.groups()[1:8]]
            tabelas.append({"secao": secao, "bloco": bloco, "pos": tabelas[-1]["pos"], "nome": tsp.group(1).strip(),
                            "jogos": g[0], "v": g[1], "e": g[2], "d": g[3], "gp": g[4], "gc": g[5], "pontos": g[6],
                            "obs": tsp.group(9).strip(), "fora": fora, "_linha": i, "empatado": True})
            continue
        t = TABELA.match(linha)
        if t:
            tabelas.append({"secao": secao, "bloco": bloco, "pos": None if t.group(1) == "-" else int(t.group(1)),
                            "nome": t.group(2).strip(),
                            "jogos": int(t.group(3)), "v": int(t.group(4)), "e": int(t.group(5)), "d": int(t.group(6)),
                            "gp": int(t.group(7)), "gc": int(t.group(8)), "pontos": int(t.group(9)),
                            "obs": t.group(10).strip(), "fora": fora, "_linha": i})
            viu_liga = viu_liga or not fora
            continue
        sp = SEM_PLACAR.match(linha)
        # frase das notas não é jogo ("Cup apparently won by Kopet-Dag", "Melik FC Ashgabat has won"): palavra minúscula
        if sp and any(re.search(r"(?:^|\s)[a-z]", n) for n in (sp.group(1), sp.group(3))):
            sp = None
        if sp:   # resultado sem placar (código comum a): fica à parte, em "sem_placar"
            sem_placar.append({"secao": secao, "bloco": bloco, "fora": fora, "data": data, "entre": faixa,
                               "incerto": incerto, "mandante": sp.group(1).strip(), "visitante": sp.group(3).strip(),
                               "res": sp.group(2), "obs": (sp.group(4) or "").strip(" []"), "linha": s})
            continue
        a = AWD.match(linha)
        if a:
            txt = a.group(3)
            k = i
            while "]" not in txt and k < len(linhas):   # a nota partida em duas linhas (2015)
                txt += " " + linhas[k].strip()
                k += 1
            i = k
            d = _nota_awd(txt, a.group(1), a.group(2))
            if d and not fora:
                jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": _data(txt, tp) or data,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": d["gm"], "gv": d["gv"], "awd": True, "campo": None,
                              "vencedor": d["vencedor"],
                              "entre": intervalo(txt, tp) if _data(txt, tp) else faixa,
                              "incerto": None if _data(txt, tp) else incerto})
                viu_liga = True
            continue
        jt = JOGO_TRACO.match(linha) if not fora else None
        j = JOGO.match(linha) if not jt else None
        if j and re.match(r"(?i)^\s*(rounds?|till)\b", linha):
            j = None
        # frase das notas não é jogo (pelas palavras do inglês)
        if (j or jt) and any(re.search(r"(?i)\b(were|was|of|from|to|and|in|on|matches|awarded|after|with|by|the)\b", n)
                             for n in ((j or jt).group(1), (j or jt).group(2 if jt else 4))):
            j = jt = None
        if (j or jt) and not re.match(r"^\s*\d+\.", linha):
            if jt:
                mand, vis, gm, gv, resto = jt.group(1), jt.group(2), int(jt.group(3)), int(jt.group(4)), jt.group(5)
            else:
                mand, vis, gm, gv, resto = j.group(1), j.group(4), int(j.group(2)), int(j.group(3)), j.group(5)
            d = _data(resto, tp) or data
            aut, obs = "", resto.strip()
            r0 = resto.strip()
            if r0.startswith("[") and not _data(r0, tp) and not NOTA.match(r0):
                # os autores na mesma linha, às vezes continuados nas de baixo
                aut, k = r0, i
                while "]" not in aut and k < len(linhas):
                    aut += " " + linhas[k].strip()
                    k += 1
                i, obs = k, ""
            elif r0.startswith("("):   # 1997/98: os autores entre parênteses, com o minuto e apóstrofo
                aut, obs = "", r0
            else:
                k = i
                while k < len(linhas) and not linhas[k].strip():
                    k += 1
                prox = linhas[k].strip() if k < len(linhas) else ""
                if prox.startswith("[") and not _data(prox, tp) and not SEM_DATA.match(prox):
                    aut = prox
                    while "]" not in aut and k + 1 < len(linhas):
                        k += 1
                        aut += " " + linhas[k].strip()
                    i = k + 1
            if NOTA.match(aut):   # "[Awarded; Ahal left the field at '70]" na linha de baixo: nota, não autores
                obs, aut = (obs + " " + aut).strip(), ""
            awd = bool(re.search(r"(?i)\bawarded\b|^\[?technical result", obs))   # "[Technical result]" (2025)
            campo = None
            dado = re.search(r"(?i)awarded (\d+)\s*-\s*(\d+)", obs)
            if dado and (int(dado.group(1)), int(dado.group(2))) != (gm, gv):
                campo, gm, gv = (gm, gv), int(dado.group(1)), int(dado.group(2))
            jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": d, "mandante": mand.strip(),
                          "visitante": vis.strip(), "obs": obs, "linha": s, "autores": aut,
                          "gm": gm, "gv": gv, "awd": awd, "campo": campo, "vencedor": None,
                          "entre": intervalo(resto, tp) if _data(resto, tp) else faixa,
                          "incerto": None if _data(resto, tp) else incerto})
            viu_liga = viu_liga or not fora
            continue
        d = _data(s, tp)
        if d:
            data = d
            faixa = intervalo(s, tp)
            incerto = d if INCERTO.search(s) else None
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
                if FORA_DA_LIGA.search(cab) and viu_liga and not linha[:1].isspace() and trecho is None:
                    fora = True
            continue
        if SEM_DATA.match(s):
            data = faixa = incerto = None
            continue
        # "Rounds 20-22 missing." (1998/99, RC5-653): o jogo de baixo não é da rodada lida antes; a seção vira o intervalo
        # (fontes.rsssf_sem_placar deixa a rodada vazia, com a nota "rodada entre 20 e 22")
        if re.match(r"(?i)^rounds\s+\d+\s*-\s*\d+\s+missing\.?$", s):
            secao, data, faixa, incerto = s.rstrip("."), None, None, None
            continue
        if s.startswith("["):
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*[-:]\s*\d+", s)
                and not NAO_TITULO.search(s) and not re.search(r"[a-z]{3}[.;]$", s)
                and not s.startswith(("NB", "(", "*", "-", "=")) and (s[:1].isupper() or s[:1].isdigit())):
            secao = s
            if re.match(r"(?i)^(round|week|matchday|semi|quarter|final\b|first leg|second leg|playoff|postponed|"
                        r"moved|rescheduled)", s):
                data = faixa = incerto = None
            if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|halfway|table at|"
                            r"postponed|moved|rescheduled|known scores)", s):
                bloco = s
            if FORA_DA_LIGA.search(s) and viu_liga and trecho is None:
                fora = True
    return {"tabelas": tabelas, "jogos": jogos, "cruzadas": cruzadas, "sem_placar": sem_placar}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["fora"], x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["gp"], x["gc"], x["pontos"], "|", x["obs"][:20])
    for x in p["jogos"]:
        print("J", x["fora"], x["secao"][:20], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|",
              x["autores"][:60], "|", x["obs"][:40])
    for c in p["cruzadas"]:
        print("C", c[0]["titulo"], len(c))
