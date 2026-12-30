"""Lê as páginas da RSSSF da liga da Síria (data/coleta/syr-1/rsssf/, pasta tabless/ da RSSSF; a temporada de cada
página é o título dela, em rsssf/paginas.json: "Syria 1966/67" -> "1966/67", "Syria 1999/2000" -> "1999/00", "Syria
First Division 2002/03" -> "2002/03"; "Syria 2013" e "Syria 2014" são temporadas de ano civil, "2013" e "2014"). As
páginas da liga de Damasco de 1942, dos anos sem liga (1970-72), da copa de 1978 e das datas de fundação ficam fora.

Cada página traz a liga e, depois, as outras competições do ano (Syrian Cup / FA Cup / Presidents' Cup, Super Cup, a 2ª
divisão, a repescagem "Promotion/Relegation Playoff", o playoff da Copa da AFC), que vão para `fora`. "First Division"
é o nome da 1ª divisão na RSSSF (não corta). As páginas de 2009/10 em diante começam por um índice ("First Division",
"Cup", "Second Division"), antes da liga. A liga vem nestes formatos:
- tabela final (" 1.Al-Jaish (Damascus)  22  13  7  2  39- 9  45  Champions"; de 1997/98 a 2009/10 a cidade entre
  colchetes no fim, "[Damascus]", e o apelido "[aka Army Club]"; "Halfway Table" no meio da temporada; a tabela
  repetida no fim da página);
- tabela de confrontos ("Cross-Table:", 1966/67, 1979/80, 1981/82 a 1983/84 e 1991/92), com a linha dos códigos e "xxx"
  na diagonal; a linha de um clube pode faltar (1966/67: o Al-Ommayya, que desistiu; 1991/92: o Al-Foutoua);
- rodadas com os jogos ("Round 1", "[Sep 24]", "Al-Jaish (Damascus)   3-0 Al-Horriya (Aleppo)"; a data do jogo fora da
  data da rodada no fim da linha). A rodada às vezes só tem o intervalo dos dias ("Round 3 [Oct 7,8]", "[Mar 20-22]"):
  o jogo fica sem a data e com o intervalo em "intervalo".
O ano da data sem ano sai da janela da temporada (datas_rsssf.ano_na_temporada: setembro a dezembro no ano de início,
janeiro a junho no de fim, julho e agosto conforme a página já tenha passado por janeiro a junho).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...], "cruzadas": [...]}; para ver:
python coleta/syr-1/ler_rsssf.py <temporada>   (ex.: 1999/00)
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
from datas_rsssf import ano_na_temporada, mes_dia  # noqa: E402
from explicacoes import CONSERTA_TEXTO  # noqa: E402

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "syr-1" / "rsssf"
L = r"[^\W\d_]"   # letra
NOME = rf"(?:{L}|')[\w'.,&()/ -]*?[\w.)']"
# o visitante leva a cidade entre parênteses ("Al-Shorta (Aleppo)", 1993/94): o nome só para nos dois espaços, no
# colchete ou no fim da linha
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*$)(.*)$")
# ida e volta na mesma linha (1991/92: "Minaa   0-1 0-0 Khutoot"; a volta com o mando invertido)
JOGO_2 = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o)\s+({NOME})\s*(\[.*)$")
NOME_T = rf"(?:{L}|')(?:{L}|['.,&()/ -]|(?<=[\w -])\d)*?(?:{L}|[.)']|(?<=[\w -])\d)"   # "Quan khu 3" (1980)
# "-." para o time excluído no meio da temporada (1990/91: os do Ministério da Defesa e o Arbil): sem posição
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
# o empatado na posição vem sem o número ("   Salahaddin   11  1  6  4   8-12   8", 1980/81): a posição do de cima
TABELA_SEM_POS = re.compile(rf"^\s{{2,}}({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
# a leitura da liga para nas outras competições do ano (títulos na coluna 0); "First Division" é a liga
FORA_DA_LIGA = re.compile(r"(?i)\bcups?\b|super ?cup|second (division|level|group)|division (two|2)|promotion|"
                          r"relegation/promotion|playoff against|tournament|friendl|topscorer|awards|\bafc\b|"
                          r"aleppo league|^cup\b|^preliminary round")
# "Haidar Sabah 27 pen", "Ali Jawad 4 pen, 32 pen, Hussam Kadhim 47; Mohammed Daiej 22", "Mubarak Matrud (o.g.) 65":
# a linha dos autores sem colchetes (2010/11)
AUTORES_SOLTOS = re.compile(r"^[A-Z][A-Za-z'. -]+(?:\s*\(o\.?g\.?\))?\s+\d{1,3}\b[\w\s,;.()'+-]*$")
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown)\s*\]", flags=re.I)
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|w/o|o/w|ppd|abd|awd|n/p|\?\?\?)(\s|$)")
# a coluna da tabela de confrontos sem a linha do clube: (temporada, código) -> nome (1991/92: a linha do Al-Foutoua
# falta na página; os jogos em casa dele ficam de fora)
COLUNA_SEM_LINHA = {("1991/92", "Fou"): "Foutoua"}
tp_atual = ""
CELULA = re.compile(r"^(xxx|---|n/p|\?-\?|-|\d+-\d+\*?|\d+-\d+\(?\w*\)?)$")

# temporada -> arquivo da RSSSF, pelo título da página ("Syria 1999/2000" -> "1999/00"; "Syria 2013" -> "2013")
ARQUIVO: dict[str, str] = {}
if (PASTA / "paginas.json").exists():
    for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
        _m = re.fullmatch(r"Syria\s+(?:First Division\s+)?(\d{4})(?:/(\d{2,4}))?", _t.strip())
        if not _m or _a in ("syr42.html", "syr72.html", "syr78.html"):
            continue
        ARQUIVO[f"{_m.group(1)}/{_m.group(2)[-2:]}" if _m.group(2) else _m.group(1)] = _a
# primeiro mês do primeiro ano, quando não é agosto
JANELA: dict[str, int] = {}
# placares sem o hífen em parte da página ("Da Nang        43 H.Thanh Hoa", 2007)
SEM_HIFEN: set = set()
# o título da liga depois de outra competição do começo da página: a leitura volta a valer
VOLTA_A_LIGA = re.compile(r"(?!x)x")   # nunca: na Síria a liga vem sempre antes das copas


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
        except UnicodeDecodeError:   # as páginas antigas: latin-1, com os acentos em entidades HTML
            t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    # a nota "[*]" entre o nome e os números da tabela (" 1.Clube   [*]  13   7 ...")
    t = re.sub(r"(?m)^(\s*\d+\.\S.*?\S)\s+\[\*\d*\](?=\s+\d+\s+\d+\s+\d+)", r"\1", t)
    if tp in SEM_HIFEN:   # "Da Nang        43 H.Thanh Hoa" é 4-3 (2007: o hífen falta em parte dos placares)
        t = re.sub(r"(?m)^([^\W\d_][\w'. -]*?\s{2,})(\d)(\d)(\s+[^\W\d_])", r"\1\2-\3\4", t)
    return t


def ano_da_data(mes: int, dia: int, tp: str, virou: bool) -> int:
    ini, fim = anos(tp)
    if ini == fim:
        return ini
    return ano_na_temporada(mes, dia, fim, virou)


def _data(s: str, tp: str, virou: bool = False) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    try:
        return datetime.date(ano_escrito or ano_da_data(mes, dia, tp, virou), mes, dia).isoformat()
    except ValueError:   # "[Feb 31-Mar 2]" (1998/99)
        return None


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Natiq Hashim 1, Resan Hamoud 43; Muhsin Mohammed 41]" -> ([(nome, minuto, tipo)...] do mandante, [...] do
    visitante); None quando não dá para separar os lados. Os lados vêm separados por ";" ou " - "."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    # o parêntese aberto antes do último minuto ("Mustapha Qadir (80]", "Zoheir Owain (69pen]", 1998/99 e 2002/03) e
    # os dois-pontos no lugar do ponto e vírgula ("Radwan Al-Abrash 65: Ahmed Turkmani 22", 2001/02)
    s = re.sub(r"\s*\((\d{1,3}(?:pen|og)?)\s*$", r" \1", s)
    s = re.sub(r"(\d)\s*:\s*(?=[A-Z])", r"\1; ", s)
    # 1999: os minutos entre parênteses ("Saher Hajjawi (13'; 48')", "(41' pen.)", "(90' o.g.)") -> "Saher Hajjawi 13, 48"
    s = re.sub(r"\((\s*\d+'[^()]*)\)",
               lambda m: " " + re.sub(r"o\.g\.?", "og", m.group(1).replace("pen.", "pen")).replace("'", "").replace(";", ","), s)
    s = re.sub(r"\bog\s+(\d+)", r"\1og", s)   # 2009: o gol contra antes do minuto ("Phan Van Giau og 29")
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
        soltas = l[pos[0]:].split()   # a linha cheia com uma casa mais larga ("0-11", 1986): pelos espaços
        if len(soltas) == len(pos) and soltas != cel:
            cel = soltas
        if not any(c == "xxx" for c in cel):
            break
        linhas_t.append((nome, cel))
        k += 1
    jogos = []
    # o clube de cada coluna é o da linha com o "xxx" nela; a coluna sem linha (o clube que desistiu, 1966/67, ou a
    # linha que falta na página, 1991/92) fica com o nome de COLUNA_SEM_LINHA ou é pulada
    col = {}
    for mand, cel in linhas_t:
        b = next(b for b, c in enumerate(cel) if c == "xxx")
        col[b] = mand
    codigos = cab.split()
    for b, cod in enumerate(codigos):
        if b not in col and (tp_atual, cod) in COLUNA_SEM_LINHA:
            col[b] = COLUNA_SEM_LINHA[(tp_atual, cod)]
    for mand, cel in linhas_t:
        for b, c in enumerate(cel):
            r = re.match(r"^(\d+)\s*([-a*])\s*(\d+)$", c)
            if c == "xxx" or not r or b not in col:
                continue
            jogos.append({"mandante": mand, "visitante": col[b], "gm": int(r.group(1)), "gv": int(r.group(3)),
                          "awd": r.group(2) == "a", "sub19": r.group(2) == "*", "marca": c})
    return jogos, k


def pagina(tp: str, trecho: list[str] | None = None, virou_antes: bool = False) -> dict:
    """Tabelas, jogos e tabelas de confrontos da página. Com trecho (as linhas de uma fase; parte2.py), lê só elas, sem
    o corte das outras competições."""
    global tp_atual
    tp_atual = tp
    linhas = texto(tp).split("\n") if trecho is None else trecho
    tabelas, jogos, cruzadas = [], [], []
    secao, data, fora, viu_liga, bloco = "", None, False, False, ""
    fora_por = ""   # o título que cortou a leitura
    intervalo = ""   # 1998/99: o intervalo dos dias da rodada, sem a data do jogo
    data2 = None   # a data da volta ("Round 4 [Oct 24, 25] and 23 [Mar 12, 13]")
    virou = virou_antes   # a página já passou por uma data de janeiro a junho (no trecho, as fases de antes)
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        # a tabela de confrontos da liga depois da repescagem (1988: "Relegation Playoff" vem antes dela)
        if re.match(r"(?i)^cross-table", s) and (not fora or re.search(r"(?i)relegation playoff", fora_por)):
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
                jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": _data(txt, tp, virou) or data,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "campo": None})
                viu_liga = viu_liga or not fora
            continue
        j2 = JOGO_2.match(linha)
        if j2 and not fora:
            aut = []
            k = i
            while k < len(linhas) and linhas[k].strip().startswith("[") and not _data(linhas[k], tp, virou):
                aut.append(linhas[k].strip())
                k += 1
            i = k
            base = {"secao": secao, "bloco": bloco, "fora": fora, "obs": j2.group(7).strip(), "linha": s, "awd": False,
                    "campo": None}
            jogos.append(dict(base, data=data, mandante=j2.group(1).strip(), visitante=j2.group(6).strip(),
                              gm=int(j2.group(2)), gv=int(j2.group(3)), autores=aut[0] if len(aut) == 2 else "", perna=1))
            jogos.append(dict(base, data=data2, mandante=j2.group(6).strip(), visitante=j2.group(1).strip(),
                              gm=int(j2.group(5)), gv=int(j2.group(4)), autores=aut[1] if len(aut) == 2 else "", perna=2))
            viu_liga = True
            continue
        j = JOGO.match(linha)
        if j and re.match(r"(?i)^\s*(rounds?|till)\b", linha):
            j = None
        # frase das notas ("matches from the first half of the season were awarded 0-3 losses ...") não é jogo: pelas
        # palavras do inglês
        if j and any(re.search(r"(?i)\b(were|was|of|from|to|and|in|on|matches|awarded|after|with|by)\b", n)
                     for n in (j.group(1), j.group(4))):
            j = None
        if j and not re.match(r"^\s*\d+\.", linha):
            proprio = _data(j.group(5), tp, virou)
            d = proprio or data
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            prox = linhas[k].strip() if k < len(linhas) else ""
            if prox.startswith("[") and not _data(prox, tp, virou) and not SEM_DATA.match(prox):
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
            jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": d, "mandante": j.group(1).strip(),
                          "visitante": j.group(4).strip(), "obs": obs, "linha": s, "autores": "" if awd else aut,
                          "gm": gm, "gv": gv, "awd": awd, "campo": campo, "intervalo": "" if proprio else intervalo})
            viu_liga = viu_liga or not fora
            continue
        d = _data(s, tp, virou)
        if d:
            data = d
            virou = virou or 1 <= int(d[5:7]) <= 6
            # 1998/99: a rodada só com o intervalo dos dias ("[Nov 26,27]", "[Dec 2-4]", "[Dec 31-Jan 4]"): sem a data
            faixa = re.search(r"\[([A-Za-z]{3,9}\.?\s+\d{1,2}\s*(?:,\s*(?:[A-Za-z]{3,9}\.?\s+)?\d{1,2}|-\s*(?:[A-Za-z]{3,9}\.?\s+)?\d{1,2})+)\]", s)
            intervalo = faixa.group(1) if faixa else ""
            if faixa:
                data = None
            dd = re.search(r"\]\s*and\s+\d+\s*(\[[^\]]*\])", s)
            data2 = _data(dd.group(1), tp, virou) if dd else None
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
                if FORA_DA_LIGA.search(cab) and viu_liga and cab[:1].isupper() and trecho is None:
                    fora, fora_por = True, cab
            continue
        if SEM_DATA.match(s):
            data, intervalo = None, ""
            continue
        if s.startswith("["):
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*[-:]\s*\d+", s)
                and not NAO_TITULO.search(s) and not re.search(r"[a-z]{3}[.;]$", s)
                and not (trecho is not None and AUTORES_SOLTOS.match(s) and not re.match(r"(?i)^(round|group|week)\b", s))
                and not s.startswith(("NB", "(", "*", "-", "=")) and (s[:1].isupper() or s[:1].isdigit())):
            secao = s
            if re.match(r"(?i)^(round|week|matchday|semi|quarter|final\b|first leg|second leg|playoff)", s):
                data, intervalo = None, ""
                # 1998/99: "Round 17 [Feb 31-Mar 2]", o intervalo com um dia que não existe (o _data não o lê): o jogo
                # fica sem a data e com o intervalo (D-228; fontes.entre_intervalo diz que a página escreve 31/02)
                faixa = re.search(r"\[([A-Za-z]{3,9}\.?\s+\d{1,2}\s*-\s*[A-Za-z]{3,9}\.?\s+\d{1,2})\]", s)
                if faixa and not _data(faixa.group(1), tp, virou):
                    intervalo = faixa.group(1)
            if not re.match(r"(?i)^(round|week|first legs?|second legs?|final table|tables?|halfway|table at)", s):
                bloco = s
            if VOLTA_A_LIGA.match(s):
                fora = False
            elif FORA_DA_LIGA.search(s) and viu_liga and trecho is None:
                fora, fora_por = True, s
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
