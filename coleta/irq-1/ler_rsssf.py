"""Lê as páginas da RSSSF da liga iraquiana (data/coleta/irq-1/rsssf/iraqNN.html até 2009 e iraqNNNN.html de 2010 em
diante, uma por temporada; a temporada de cada página está em ARQUIVO).

Cada página traz a liga e, depois, outras competições do ano (copa, supercopa, Umm Al-Maarik, torneios, a 2ª divisão,
as ligas do Curdistão, a repescagem), que vão para `fora`. A liga vem em um ou mais destes formatos:
- tabela final (" 1.Salahaddin    22  12 10  0  24- 6  34  Champions"; "Table at abandonment" nas abandonadas);
- rodadas com os jogos ("Round 1 [Sep 18]", "Karkh   3-2 Sina'a"; autores na linha de baixo entre colchetes);
- tabela de confrontos ("Cross-Table:", a matriz de resultados: o mandante na linha, o visitante na coluna, na mesma
  ordem das linhas; "xxx" na diagonal; "---", "n/p" e "?-?" sem jogo), lida em `cruzadas`;
- 1979/80 e 1989/90: os dois jogos do par numa linha, com as duas datas na frente ("[Sep 21, Dec 21] Zawraa  1-1 1-2
  Shurta", DUPLA: o primeiro em casa no 1º jogo; o 2º placar na ordem dos nomes; lidas desde 25/12/2026).
D-228 (25/12/2026): no cabeçalho de vários dias ("Round 1 [Oct 3, 4]", "[Jan 12-13]"), o jogo leva em "varios" os dias
("3 e 4/10"; intervalo()) e a data do 1º dia, que só serve para a ordem (o pacote grava a data vazia).
O ano da data sem ano sai da janela da temporada (agosto a dezembro no primeiro ano; JANELA para as exceções; desde
30/12/2026 também 2012/13 e 2016/17, com a data de antes em ORDEM só para a ordem e os ids).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...], "cruzadas": [[{mandante, visitante,
gm, gv}...]...]}; para ver: python coleta/irq-1/ler_rsssf.py <temporada>   (ex.: 1982/83)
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
PASTA = AQUI.parent.parent / "data" / "coleta" / "irq-1" / "rsssf"
NOME = r"[A-Za-z'][\w'.,&()/ -]*?[\w.)']"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*\(|\s*$)(.*)$")
# ida e volta na mesma linha (1991/92: "Minaa   0-1 0-0 Khutoot"; a volta com o mando invertido)
JOGO_2 = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o)\s+({NOME})\s*(\[.*)$")
NOME_T = r"[A-Za-z'](?:[A-Za-z'.,&()/ -]|(?<=[A-Za-z0-9 -])\d)*?(?:[A-Za-z.)']|(?<=[A-Za-z0-9-])\d)"
# "-." para o time excluído no meio da temporada (1990/91: os do Ministério da Defesa e o Arbil): sem posição
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
# o empatado na posição vem sem o número ("   Salahaddin   11  1  6  4   8-12   8", 1980/81): a posição do de cima
TABELA_SEM_POS = re.compile(rf"^\s{{2,}}({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
# a leitura da liga para nas outras competições do ano (títulos na coluna 0)
FORA_DA_LIGA = re.compile(r"(?i)\bcups?\b|super ?cup|muthabara|umm al-?ma.?arik|perseverance|al-rasheed tournament|"
                          r"armed forces league|first division|premier division|second division|kurdistan|"
                          r"promotion|relegation playoff|club competitions|awards|tournament 19|friendl")
# "Haidar Sabah 27 pen", "Ali Jawad 4 pen, 32 pen, Hussam Kadhim 47; Mohammed Daiej 22", "Mubarak Matrud (o.g.) 65":
# a linha dos autores sem colchetes (2010/11)
AUTORES_SOLTOS = re.compile(r"^[A-Z][A-Za-z'. -]+(?:\s*\(o\.?g\.?\))?\s+\d{1,3}\b[\w\s,;.()'+-]*$")
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown)\s*\]", flags=re.I)
# 1979/80 e 1989/90: as duas datas e os dois placares do par na mesma linha ("[Sep 21, Dec 21] Zawraa  1-1 1-2 Shurta";
# NB da página: o primeiro em casa no 1º jogo, o segundo no 2º; o 2º placar na ordem dos nomes; "[date ?, Dec 28]")
DUPLA = re.compile(rf"^\[([^\]]*)\]\s+({NOME})\s+(\d+)-(\d+)\s+(\d+)-(\d+)\s+({NOME})(?:\s{{2,}}(.*))?$")
# D-228 (25/12/2026): cabeçalho com vários dias ("[Jan 12-13]", "[Oct 3, 4]", "[Oct 31, Nov 1]", "[Feb 24,25?]")
MES = r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?"
INTERVALO = re.compile(rf"\[\s*{MES}\s+(\d{{1,2}})\s*(?:,|-|and|&|/)\s*(?:{MES}\s+)?(\d{{1,2}})(?!\d)\??\s*(?:[;\]])", re.I)
MESES = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|w/o|o/w|ppd|abd|awd|n/p|\?\?\?)(\s|$)")
CELULA = re.compile(r"^(xxx|---|n/p|\?-\?|-|\d+-\d+\*?|\d+-\d+\(?\w*\)?)$")

# temporada -> arquivo da RSSSF (o título da página: "Iraq 1974/75")
ARQUIVO: dict[str, str] = {f"{a - 1}/{a % 100:02d}": f"iraq{a % 100:02d}.html" for a in range(1975, 2010)}
ARQUIVO.update({f"{a - 1}/{a % 100:02d}": f"iraq{a}.html" for a in range(2010, 2027)})
ARQUIVO["2020"] = "iraq2020.html"   # a temporada curta de 2020 (janeiro a junho), na página de 2019/20
# primeiro mês do primeiro ano, quando não é agosto (as temporadas que acabam em agosto ou setembro)
JANELA: dict[str, int] = {"2007/08": 9, "2009/10": 10, "2010/11": 9, "2012/13": 10, "2016/17": 9}
# a janela de antes da revisão de 30/12/2026 (IRQ1-007: 2012/13 começa em 19/10/2012 e vai até setembro de 2013; 2016/17
# começa em 15/09/2016 e vai até agosto de 2017): a data de antes fica só para a ordem dos jogos (os ids não mudam)
JANELA_ANTES: dict[str, int] = {"2012/13": 8, "2016/17": 8}
# (temporada, data nova) -> a data de antes (para a ordem e os ids), preenchido por _data
ORDEM: dict[tuple[str, str], str] = {}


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
    t = t.replace("\x96", "-").replace("\x92", "'")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    return t


def ano_da_data(mes: int, tp: str) -> int:
    ini, fim = anos(tp)
    return ini if ini == fim or mes >= JANELA.get(tp, 8) else fim


def _data(s: str, tp: str) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    ano = ano_escrito or ano_da_data(mes, tp)
    d = datetime.date(ano, mes, dia).isoformat()
    if not ano_escrito and tp in JANELA_ANTES:
        ini, fim = anos(tp)
        antes = ini if mes >= JANELA_ANTES[tp] else fim
        if antes != ano:
            ORDEM[(tp, d)] = datetime.date(antes, mes, dia).isoformat()
    return d


def intervalo(s: str) -> str | None:
    """D-228: o 1º colchete de data com vários dias -> "12 e 13/01" (o mesmo mês) ou "31/10 e 01/11" (o mês muda); None
    quando é um dia só. O leitor comum (datas_rsssf.mes_dia) dá o 1º dia desses cabeçalhos: ele fica por dentro, para
    ordenar os jogos (os ids não mudam), e o pacote grava a data vazia com a nota "data entre ..."."""
    m = INTERVALO.search(s or "")
    if not m or (mes_dia(s) or (None, None))[:2] != (MESES[m.group(1).lower()[:3]], int(m.group(2))):
        return None
    m1, d1, d2 = MESES[m.group(1).lower()[:3]], int(m.group(2)), int(m.group(4))
    m2 = MESES[m.group(3).lower()[:3]] if m.group(3) else m1
    if m2 == m1:
        return f"{d1} e {d2}/{m1:02d}" if d2 > d1 else None
    return f"{d1:02d}/{m1:02d} e {d2:02d}/{m2:02d}"


def _dupla(m: re.Match, tp: str, secao: str, bloco: str) -> list[dict]:
    """Os dois jogos de uma linha DUPLA, com as datas, as rodadas ("Round 1 and 12") e o local ("[both at Shaab]", "[1st
    at Kashafa; 2nd at Jaish]") na observação."""
    datas = []
    for parte in m.group(1).split(","):
        datas.append(_data("[" + parte.strip() + "]", tp))
    datas = (datas + [None, None])[:2]
    rod = re.match(r"(?i)round\s+(\d+)\s+and\s+(\d+)", secao)
    nota = (m.group(8) or "").strip(" []")
    locais = [None, None]
    for k, rx in ((0, r"1st at ([^;,\]]+)"), (1, r"2nd at ([^;,\]]+)")):
        x = re.search(rx, nota)
        if x:
            locais[k] = x.group(1).strip()
    x = re.search(r"both at ([^;,\]]+)", nota)
    if x:
        locais = [x.group(1).strip()] * 2
    a, b = m.group(2).strip(), m.group(7).strip()
    g = [int(m.group(k)) for k in (3, 4, 5, 6)]
    saida = []
    for k, (mand, vis, gm, gv) in enumerate(((a, b, g[0], g[1]), (b, a, g[3], g[2]))):
        saida.append({"secao": secao, "bloco": bloco, "fora": False, "data": datas[k], "mandante": mand, "visitante": vis,
                      "obs": "", "linha": m.group(0), "autores": "", "gm": gm, "gv": gv, "awd": False, "campo": None,
                      "mando_nb": True, "perna": k + 1, "rodada": int(rod.group(k + 1)) if rod else None,
                      "notas": [f"local na RSSSF: \"{locais[k]}\""] if locais[k] else []})
    return saida


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Natiq Hashim 1, Resan Hamoud 43; Muhsin Mohammed 41]" -> ([(nome, minuto, tipo)...] do mandante, [...] do
    visitante); None quando não dá para separar os lados. Os lados vêm separados por ";" ou " - "."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    s = re.split(r"\.\s*(?:Att|MPK|Missed|Ref|Sent|Red)\b|\bAtt\s*:", s)[0]
    s = re.sub(r"\s*\((?:[A-Za-z'][A-Za-z'.]{0,5})\)", "", s)   # o clube do gol contra
    s = re.sub(r"([A-Za-z'.])\s*,\s*(\d)", r"\1 \2", s)
    if not s.strip():
        return None
    if gm and gv:
        lados = s.split(";")
        if len(lados) != 2:
            lados = re.split(r"\s+[-–]\s+", s)
        if len(lados) != 2:
            return None
    else:
        lados = [s, ""] if gm else ["", s]
    saida = []
    for lado in lados:
        gols = []
        for parte in re.finditer(r"([A-Za-z'][^\d;,()]*?)\s+((?:\d+(?:\+\d+)?\s*(?:pen|p|og|o\.g\.)?\s*,?\s*)+)", lado):
            nome = parte.group(1).strip(" .'-;")
            if not nome or nome.lower() in ("og", "pen"):
                continue
            for mi, ac, tpg in re.findall(r"(\d+)(?:\+(\d+))?\s*(pen|p|og|o\.g\.)?", parte.group(2)):
                tipo = "contra" if tpg and tpg.lower().startswith("o") else "penalti" if tpg else "normal"
                gols.append((nome, int(mi) + int(ac or 0), tipo))
        saida.append(gols)
    return saida[0], saida[1]


def _cruzada(linhas: list[str], i: int) -> tuple[list[dict], int]:
    """A tabela de confrontos cuja linha dos códigos ("Sal Tal Tay ...") é linhas[i]: os jogos e a linha onde ela
    termina. As colunas têm largura fixa (a posição de cada código); casa em branco é jogo sem resultado conhecido e,
    nos anos de turno único, só a metade de cima vem preenchida. Marcas: "3a0" (jogo dado, 1999/00) e "2*1" (jogo da
    seleção sub-19 do Iraque, que ocupava a vaga antes do Babil, 1993/94)."""
    cab = re.split(r"\s{2,}(?=[a-z])", linhas[i].rstrip())[0]   # 1988/89: a coluna "penalty shoot-outs" no fim
    pos = [m.start() for m in re.finditer(r"\S+", cab)]
    if len(pos) < 4:
        return [], i + 1
    linhas_t = []
    k = i + 1
    while k < len(linhas) and linhas[k].strip():
        l = linhas[k].rstrip()
        nome = l[:pos[0]].strip()
        if not nome or not re.match(r"[A-Za-z']", nome):
            break
        cel = [l[a:b].strip() if a < len(l) else "" for a, b in zip(pos, pos[1:] + [pos[-1] + 4])]
        # a célula de 4 caracteres ("11-0") começa uma coluna antes do código: o 1º dígito cai no fim da célula de
        # antes ("0-1 1"), e a fatia corta o resto ("1-0"); volta para a célula dela (1994/95, Al-Ramadi 11-0 Kirkuk;
        # revisão de 30/12/2026, IRQ1-006)
        for q in range(len(cel) - 1):
            m4 = re.match(r"^(\S+)\s+(\d+)$", cel[q])
            if m4 and re.match(r"^\d", cel[q + 1]):
                cel[q], cel[q + 1] = m4.group(1), m4.group(2) + cel[q + 1]
        if not any(c == "xxx" for c in cel):
            break
        linhas_t.append((nome, cel))
        k += 1
    jogos = []
    if len(linhas_t) == len(pos):
        for a, (mand, cel) in enumerate(linhas_t):
            for b, c in enumerate(cel):
                r = re.match(r"^(\d+)\s*([-a*])\s*(\d+)$", c)
                if a == b or not r:
                    continue
                jogos.append({"mandante": mand, "visitante": linhas_t[b][0], "gm": int(r.group(1)), "gv": int(r.group(3)),
                              "awd": r.group(2) == "a", "sub19": r.group(2) == "*", "marca": c})
    return jogos, k


def pagina(tp: str, trecho: list[str] | None = None) -> dict:
    """Tabelas, jogos e tabelas de confrontos da página. Com trecho (as linhas de uma fase; parte2.py), lê só elas, sem
    o corte das outras competições."""
    linhas = texto(tp).split("\n") if trecho is None else trecho
    tabelas, jogos, cruzadas = [], [], []
    secao, data, fora, viu_liga, bloco = "", None, False, False, ""
    # a página de 2019/20 tem duas ligas: "Iraqi Premier League 2019/20" e "Iraqi Premier League 2020"
    so = {"2019/20": r"Iraqi Premier League 2019/20", "2020": r"Iraqi Premier League 2020\s*$"}.get(tp) if trecho is None else None
    if so:
        ini = [k for k, l in enumerate(linhas) if re.match(so, l.strip())][-1]
        linhas = linhas[ini:]
    if tp == "2000/01" and trecho is None:   # a liga é a "Final Stage" (16 clubes); a "Qualifying Stage" fica fora
        linhas = linhas[[k for k, l in enumerate(linhas) if l.strip() == "Final Stage"][-1]:]
    if tp == "1974/75" and trecho is None:   # o começo da página é a história das mudanças de 1974; a liga vai até o "Armed Forces League"
        ini = [k for k, l in enumerate(linhas) if l.strip() == "League 1974/75"][-1]
        fim = [k for k, l in enumerate(linhas) if l.strip() == "Armed Forces League 1974/75"][-1]
        linhas = linhas[ini:fim]
    data2 = None   # 1991/92: a data da volta ("Round 4 [Oct 24, 25] and 23 [Mar 12, 13]")
    varios = varios2 = None   # D-228: os dias do cabeçalho de vários dias ("3 e 4/10"), para a nota
    ult_dupla: list[dict] = []
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        if so and i > 2 and re.match(r"^Iraqi (Premier League|FA Cup)", s) and not re.match(so, s):
            break
        if re.match(r"(?i)^cross-table", s) and not fora:
            # a linha dos códigos vem logo depois ("Sal Tal Tay ...")
            k = i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            jj, fim = _cruzada(linhas, k)
            if jj:
                cruzadas.append([dict(j, titulo=s) for j in jj])
                viu_liga = True
            i = fim
            continue
        # o empatado sem número logo abaixo (no trecho da parte 2, também depois da linha de separação "- - -", 2007/08)
        logo = tabelas and (tabelas[-1].get("_linha") == i - 1 or trecho is not None and
                            tabelas[-1].get("_linha") == i - 2 and re.fullmatch(r"[\s-]*", linhas[i - 2]))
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
        a = AWD.match(linha)
        if a:
            txt = a.group(3)
            dado = re.search(r"awarded (\d+)\s*[-:]\s*(\d+)", txt)
            if dado:
                jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": _data(txt, tp) or data,
                              "varios": None if _data(txt, tp) else varios,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "campo": None})
                viu_liga = viu_liga or not fora
            continue
        j2 = JOGO_2.match(linha)
        if j2 and not fora:
            aut = []
            k = i
            while k < len(linhas) and linhas[k].strip().startswith("[") and not _data(linhas[k], tp):
                aut.append(linhas[k].strip())
                k += 1
            i = k
            base = {"secao": secao, "bloco": bloco, "fora": fora, "obs": j2.group(7).strip(), "linha": s, "awd": False,
                    "campo": None}
            jogos.append(dict(base, data=data, varios=varios, mandante=j2.group(1).strip(), visitante=j2.group(6).strip(),
                              gm=int(j2.group(2)), gv=int(j2.group(3)), autores=aut[0] if len(aut) == 2 else "", perna=1))
            jogos.append(dict(base, data=data2, varios=varios2, mandante=j2.group(6).strip(), visitante=j2.group(1).strip(),
                              gm=int(j2.group(5)), gv=int(j2.group(4)), autores=aut[1] if len(aut) == 2 else "", perna=2))
            viu_liga = True
            continue
        j = JOGO.match(linha)
        if j and re.match(r"(?i)^\s*(rounds?|till)\b", linha):
            j = None
        # frase das notas ("matches from the first half of the season were awarded 0-3 losses ...") não é jogo
        if j and any(sum(1 for w in n.split() if w[:1].islower()) >= 2 for n in (j.group(1), j.group(4))):
            j = None
        if j and not re.match(r"^\s*\d+\.", linha):
            d = _data(j.group(5), tp) or data
            vd = None if _data(j.group(5), tp) else varios
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            prox = linhas[k].strip() if k < len(linhas) else ""
            if prox.startswith("[") and not _data(prox, tp) and not SEM_DATA.match(prox):
                aut = prox
                while "]" not in aut and k + 1 < len(linhas):
                    k += 1
                    aut += " " + linhas[k].strip()
                i = k + 1
            elif trecho is not None and AUTORES_SOLTOS.match(prox) and not JOGO.match(linhas[k]) \
                    and not re.match(r"(?i)^(round|group|week|final|semi|third)\b", prox):
                # 2010/11: os autores na linha de baixo, sem colchetes ("Nome (o.g.) 65" é gol contra)
                aut, i = "[" + re.sub(r"\s*\(o\.?g\.?\)\s*(\d+)", r" \1og", prox) + "]", k + 1
            obs = j.group(5).strip()
            awd = bool(re.search(r"(?i)\bawarded\b", aut + " " + obs))
            gm, gv = int(j.group(2)), int(j.group(3))
            campo = None
            dado = re.search(r"(?i)awarded (\d+)\s*-\s*(\d+)", aut + " " + obs)
            if dado and (int(dado.group(1)), int(dado.group(2))) != (gm, gv):
                campo, gm, gv = (gm, gv), int(dado.group(1)), int(dado.group(2))
            jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": d, "varios": vd, "mandante": j.group(1).strip(),
                          "visitante": j.group(4).strip(), "obs": obs, "linha": s, "autores": "" if awd else aut,
                          "gm": gm, "gv": gv, "awd": awd, "campo": campo})
            viu_liga = viu_liga or not fora
            continue
        du = DUPLA.match(s)
        if du and not fora:   # 1979/80 e 1989/90: os dois jogos do par numa linha
            ult_dupla = _dupla(du, tp, secao, bloco)
            jogos += ult_dupla
            viu_liga = True
            continue
        d = _data(s, tp)
        if d:
            data = d
            varios = intervalo(s)
            dd = re.search(r"\]\s*and\s+\d+\s*(\[[^\]]*\])", s)
            data2 = _data(dd.group(1), tp) if dd else None
            varios2 = intervalo(dd.group(1)) if dd else None
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
                if FORA_DA_LIGA.search(cab) and viu_liga and cab[:1].isupper() and trecho is None:
                    fora = True
            continue
        if SEM_DATA.match(s):
            data = varios = None
            continue
        if s.startswith("["):
            nr = re.match(r"(?i)\[round (\d+) match", s)
            if nr and ult_dupla:   # 1989/90: a nota do jogo de volta repetido, na linha de baixo
                txt, k = s, i
                while "]" not in txt and k < len(linhas):
                    txt += " " + linhas[k].strip()
                    k += 1
                i = k
                for x in ult_dupla:
                    if x["rodada"] == int(nr.group(1)):
                        x["notas"].append("nota da RSSSF: " + re.sub(r"\s+", " ", txt.strip("[] ")))
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*[-:]\s*\d+", s)
                and not NAO_TITULO.search(s) and not re.search(r"[a-z]{3}[.;]$", s)
                and not (trecho is not None and AUTORES_SOLTOS.match(s) and not re.match(r"(?i)^(round|group|week)\b", s))
                and not s.startswith(("NB", "(", "*", "-", "=")) and (s[:1].isupper() or s[:1].isdigit())):
            secao = s
            if re.match(r"(?i)^(round|week|matchday|semi|quarter|final\b|first leg|second leg|playoff)", s):
                data = varios = None
            if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|halfway|table at)", s):
                bloco = s
            if FORA_DA_LIGA.search(s) and viu_liga and trecho is None:
                fora = True
    return {"tabelas": tabelas, "jogos": jogos, "cruzadas": cruzadas}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["fora"], x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["gp"], x["gc"], x["pontos"], "|", x["obs"][:20])
    for x in p["jogos"]:
        print("J", x["fora"], x["secao"][:20], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["autores"][:50])
    for c in p["cruzadas"]:
        print("C", c[0]["titulo"], len(c))
