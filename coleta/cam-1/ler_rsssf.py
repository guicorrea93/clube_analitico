"""Lê as páginas da RSSSF da liga cambojana (data/coleta/cam-1/rsssf/, pasta tablesc/ da RSSSF; a temporada de cada
página é o título dela, em rsssf/paginas.json: "Cambodia 2003" -> "2003", "Cambodia 2023/24" -> "2023/24"; a
cambod2024.html é a de 2023/24, e assim por diante).

Cada página traz a liga e, depois, outras competições do ano (a Hun Sen Cup, a League Cup, a Super Cup, a Charity Cup, a
Second League / League 2 e a Division A1/A2), que vão para `fora`. As páginas de 2009 em diante começam por um índice
("Metfone C-League", "Hun Sen Cup", "Cambodia League 2"), antes da liga. A liga vem nestes formatos:
- tabela final (" 1.Phnom Penh Crown   18  14  3  1  54-17  45  Champions"; "Halfway Table" no meio da temporada; de
  2020 em diante, a "Table at start" de cada grupo da segunda fase e a tabela de confrontos diretos entre colchetes,
  "[2 1 1 0 5-3 4]", que fica na observação);
- jogos sob a data ("[May 3]", "Round 1 [Oct 24]"), com os autores na linha de baixo entre colchetes (2005, 2007 a
  2010).
As páginas são em UTF-8 ou em latin-1 ("Electricité"). Cabeçalho de vários dias ("Round 6 [Jul 16,17]", "[Jul 25-Aug 1]";
D-228, 25/12/2026): o jogo leva "entre" = (1º dia, último dia); o "data" fica com o 1º dia (só por dentro, para a ordem
dos jogos e para casar com o ogol; o importar.py grava a data vazia) ou vazio na faixa com hífen, como antes. O ano da data sem ano sai da janela da temporada (agosto a
dezembro no primeiro ano, nas de 2023/24 em diante; as de ano civil ficam no ano).

Uso como biblioteca: pagina(temporada) -> {"tabelas": [...], "jogos": [...], "cruzadas": []}; para ver:
python coleta/cam-1/ler_rsssf.py <temporada>   (ex.: 2009)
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
from clubes_cam import clube  # noqa: E402
from explicacoes import CONSERTA_TEXTO  # noqa: E402

AQUI = Path(__file__).resolve().parent
PASTA = AQUI.parent.parent / "data" / "coleta" / "cam-1" / "rsssf"
L = r"[^\W\d_]"   # letra (com acento: "Electricité")
NOME = rf"(?:{L}|')[\w'.,&()/ -]*?[\w.)']"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}|\s*\[|\s*\(|\s*$)(.*)$")
AWD = re.compile(rf"^\s*({NOME})\s+(?:awd|w/o)\s+({NOME})\s*(\[.*)$")
# resultado sem placar (código comum a, 02/01/2027): "X bt Y [by 2 goals]" (vitória do mandante), "X lt Y" (do
# visitante), "X drw Y" (empate); 2008: 11 jogos da liga
SEM_PLACAR = re.compile(rf"^\s*({NOME})\s+(bt|lt|drw)\s+({NOME})\s*(\[.*)?$")
NOME_T = rf"(?:{L}|')(?:{L}|['.,&()/ -]|(?<=[\w -])\d)*?(?:{L}|[.)']|(?<=[\w -])\d)"   # "Bati Academy U-18"
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME_T})#?\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
TABELA_SEM_POS = re.compile(rf"^\s{{2,}}({NOME_T})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\s*(.*)$")
# a leitura da liga para nas outras competições do ano (títulos na coluna 0)
FORA_DA_LIGA = re.compile(r"(?i)\bcups?\b|super ?cup|second league|league 2|division a|third level|promotion/relegation|"
                          r"relegation playoff|charity|awards|friendl|topscorer|^promoted\b")
AUTORES_SOLTOS = re.compile(r"^[A-Z][A-Za-z'. -]+(?:\s*\(o\.?g\.?\))?\s+\d{1,3}\b[\w\s,;.()'+-]*$")
SEM_DATA = re.compile(r"^\[\s*(\?|date\s*\?|date unknown|\w+ \?)\s*\]", flags=re.I)
# a data em faixa ou com dúvida ("[Jul 9-12]", "[Jul 25-Aug 1]", "[Jul 16?]", 2008): o jogo fica sem a data
FAIXA = re.compile(r"\[\s*[A-Za-z]{3,9}\.?\s+\d{1,2}\s*(?:-\s*(?:\d|[A-Z])|\?)")
NAO_TITULO = re.compile(r"\s(bye|bt\.?|lt\.?|drw|w/o|o/w|ppd|abd|awd|n/p|\?\?\?)(\s|$)")

# temporada -> arquivo da RSSSF, pelo título da página ("Cambodia 2023/24" -> "2023/24")
ARQUIVO: dict[str, str] = {}
if (PASTA / "paginas.json").exists():
    for _a, _t in json.loads((PASTA / "paginas.json").read_text(encoding="utf-8")).items():
        _m = re.fullmatch(r"Cambodia (\d{4})(?:/(\d{2,4}))?", _t.strip())
        if _m:
            ARQUIVO[_m.group(1) + (f"/{_m.group(2)[-2:]}" if _m.group(2) else "")] = _a
# primeiro mês do primeiro ano, quando não é agosto
JANELA: dict[str, int] = {}
# placares sem o hífen em parte da página ("Kirivong Sok Sen Chey   12 Moha Garuda" é 1-2; 2008)
SEM_HIFEN = {"2008"}
# o título da liga depois de outra competição do começo da página (o índice): a leitura volta a valer
VOLTA_A_LIGA = re.compile(r"(?i)^(metfone c-league \d|cambodian? premier league \d|cell card premier league)")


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
        except UnicodeDecodeError:   # as páginas em latin-1 ("Electricit\xe9")
            t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'").replace("\xa0", " ")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    # a nota "[*]", "[C]", "[P]", "[*3]" entre o nome e os números da tabela não aparece aqui (vem depois dos pontos)
    if tp in SEM_HIFEN:   # "Kirivong Sok Sen Chey   12 Moha Garuda" é 1-2 (2008: o hífen falta em parte dos placares)
        t = re.sub(r"(?m)^([^\W\d_][\w'. -]*?\s{2,})(\d)(\d)(\s+[^\W\d_])", r"\1\2-\3\4", t)
    return t


# a nota do desistente com os jogos que faltam dados (2008, RC5-652: "Moha Garuda withdrew; their remaining 4 matches
# (against Preah Khan Reach, Naga Corp, Defense Ministry and Khemara Keila) were awarded 0-3 losses against them"): a
# página não lista esses jogos
DESISTENTE = re.compile(r"(?i)([^\W\d_][\w'. -]*?) withdrew; their remaining (\d+) matches \(against ([^)]*)\) were awarded "
                        r"(\d+)-(\d+) losses against them")


def desistentes(tp: str) -> list[dict]:
    """As notas "X withdrew; their remaining N matches (against A, B and C) were awarded 0-3 losses against them":
    {"clube", "n", "contra" (os nomes da página), "pro", "contra_gols" (o placar dado, do lado do desistente), "nota"}."""
    t = re.sub(r"\s+", " ", texto(tp))
    saida = []
    for m in DESISTENTE.finditer(t):
        contra = [x.strip() for x in re.split(r",|\band\b", m.group(3)) if x.strip()]
        saida.append({"clube": m.group(1).strip(), "n": int(m.group(2)), "contra": contra, "pro": int(m.group(4)),
                      "contra_gols": int(m.group(5)), "nota": m.group(0)})
    return saida


def ano_da_data(mes: int, tp: str) -> int:
    ini, fim = anos(tp)
    return ini if ini == fim or mes >= JANELA.get(tp, 7) else fim


_MES = {m: i for i, m in enumerate(("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"), 1)}
_M = r"(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.?"
_INTERVALO = re.compile(rf"\[\s*{_M}\s+(\d{{1,2}})\s*(?:,|-|&|and)\s*(?:{_M}\s+)?(\d{{1,2}})(?!\d)", flags=re.I)


def intervalo(s: str, tp: str) -> tuple[str, str] | None:
    """O 1º e o último dia do cabeçalho de vários dias ("Round 6 [Jul 16,17]", "[Mar 18,19?; home/away unclear]",
    "[Jul 25-Aug 1]") em ISO; None com um dia só ("[Dec 2, 2000]": o 2º número é o ano). D-228 (25/12/2026): o jogo
    fica sem data, com a nota "data entre ..."; o mes_dia do comum devolve o 1º dia sem aviso."""
    m = _INTERVALO.search(s or "")
    if not m:
        return None
    mes1, dia1 = _MES[m.group(1).lower()[:3]], int(m.group(2))
    mes2, dia2 = (_MES[m.group(3).lower()[:3]] if m.group(3) else mes1), int(m.group(4))
    try:
        d1 = datetime.date(ano_da_data(mes1, tp), mes1, dia1)
        d2 = datetime.date(ano_da_data(mes2, tp), mes2, dia2)
    except ValueError:
        return None
    return (d1.isoformat(), d2.isoformat()) if d2 > d1 else None


def entre(d1: str, d2: str) -> str:
    """A nota da D-228: "data entre 16 e 17/07 (a página dá só o intervalo)"; "25/07 e 01/08" quando o mês muda."""
    dias = f"{int(d1[8:])} e {int(d2[8:])}/{d2[5:7]}" if d1[5:7] == d2[5:7] else f"{d1[8:]}/{d1[5:7]} e {d2[8:]}/{d2[5:7]}"
    return f"data entre {dias} (a página dá só o intervalo)"


def _data(s: str, tp: str) -> str | None:
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    return datetime.date(ano_escrito or ano_da_data(mes, tp), mes, dia).isoformat()


def autores(texto_: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Khim Borey 12, 82, 87; Yem Vanak 63]" -> ([(nome, minuto, acréscimo, tipo)...] do mandante, [...] do
    visitante); None quando não dá para separar os lados (separados por ";"). O minuto da prorrogação fica como está
    ("Okonkwo Sunday Patrick 102"); "90+2" é o minuto 90 com 2 de acréscimo."""
    s = texto_.strip()
    if s.startswith("["):
        s = s[1:]
    s = s.rsplit("]", 1)[0]
    s = re.sub(r"\bog\s+(\d+)", r"\1og", s)   # o gol contra antes do minuto
    s = re.sub(r"\(og\)", "og", s)
    s = re.split(r"\.\s*(?:Att|MPK|Missed|Ref|Sent|Red)\b|\bAtt\s*:", s)[0]
    s = re.sub(r"\s*\((?:[A-Za-z'][A-Za-z'.]{0,5})\)", "", s)   # o clube do gol contra
    s = re.sub(r"([A-Za-z'.])\s*,\s*(\d)", r"\1 \2", s)
    if not s.strip() or "?" in s:
        return None
    if re.search(r"\(\d\)|\d-\d", s) or not re.search(r"\d", s):   # "Khim Borey (2)", "Chan Rithy 1-1", só os nomes
        return _sem_minuto(s, gm, gv)
    if gm and gv:
        lados = s.split(";")
        if len(lados) != 2:
            return None
    else:
        lados = [s, ""] if gm else ["", s]
    saida = []
    for lado in lados:
        gols = []
        resto = lado
        for parte in re.finditer(r"([A-Za-z'][^\d;,()]*?)\s+((?:\d+(?:\+\d*)?\s*(?:pen|p|og|o\.g\.)?\s*,?\s*)+)", lado):
            nome = parte.group(1).strip(" .'-;")
            resto = resto.replace(parte.group(0), "", 1)
            if not nome or nome.lower() in ("og", "pen"):
                continue
            for mi, ac, tpg in re.findall(r"(\d+)(?:\+(\d*))?\s*(pen|p|og|o\.g\.)?", parte.group(2)):
                tipo = "contra" if tpg and tpg.lower().startswith("o") else "penalti" if tpg else "normal"
                gols.append((nome, int(mi), int(ac) if ac else None, tipo))
        if re.search(r"[A-Za-z]{3}", resto):   # nome sem minuto ("Lappe Lappe", "nr.11"): não dá para ligar
            return None
        saida.append(gols)
    return saida[0], saida[1]


def _sem_minuto(s: str, gm: int, gv: int) -> tuple[list, list] | None:
    """Os autores sem o minuto (2008 e 2009): "Khim Borey (2)" (dois gols), "Chan Rithy 1-1, Chan Chhaya 2-1" (o placar
    depois do gol), "Saidu Sani Zila, Tum Saray; Justine Uch Prince" (um gol cada), "Sot Sotheavy og" (contra). Só quando
    o número de gols de cada lado bate com o placar; o minuto fica vazio."""
    lados = s.split(";") if gm and gv else ([s, ""] if gm else ["", s])
    if len(lados) != 2:
        return None
    saida = []
    for lado in lados:
        gols = []
        for item in (x.strip() for x in lado.split(",")):
            if not item:
                continue
            m = re.fullmatch(r"([A-Za-z'][A-Za-z'. -]*?)\s*(?:\((\d)\)|(\d+-\d+)|(og))?", item)
            if not m or not re.search(r"[A-Za-z]{3}", m.group(1)):
                return None
            tipo = "contra" if m.group(4) else "normal"
            gols += [(m.group(1).strip(" .'-"), None, None, tipo)] * int(m.group(2) or 1)
        saida.append(gols)
    if (len(saida[0]), len(saida[1])) != (gm, gv) and not any(t == "contra" for lado in saida for *_, t in lado):
        return None
    return saida[0], saida[1]


def pagina(tp: str, trecho: list[str] | None = None) -> dict:
    """Tabelas e jogos da página. Com trecho (as linhas de uma fase; parte2.py), lê só elas, sem o corte das outras
    competições."""
    linhas = texto(tp).split("\n") if trecho is None else trecho
    tabelas, jogos, sem_placar = [], [], []
    secao, data, fora, viu_liga, bloco = "", None, False, False, ""
    entre_ = None   # (1º dia, último dia) do cabeçalho de vários dias (D-228)
    incerto_ = None   # o dia do cabeçalho com "?" ("[Jul 16?]"), só para os jogos sem placar (D-246)
    mando_incerto = False   # "Round 2 [Mar 11,12; home/away unclear]" (2006)
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s:
            continue
        # o empatado sem número logo abaixo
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
        sp = SEM_PLACAR.match(linha)
        if sp:   # resultado sem placar (código comum a): fica à parte, em "sem_placar"
            sem_placar.append({"secao": secao, "bloco": bloco, "fora": fora, "data": data, "entre": entre_, "incerto": incerto_,
                               "mandante": sp.group(1).strip(), "visitante": sp.group(3).strip(), "res": sp.group(2),
                               "obs": (sp.group(4) or "").strip(" []"), "linha": s})
            continue
        a = AWD.match(linha)
        if a:
            txt = a.group(3)
            dado = re.search(r"awarded (\d+)\s*[-:]\s*(\d+)", txt)
            if dado:
                jogos.append({"secao": secao, "bloco": bloco, "fora": fora, "data": _data(txt, tp) or data,
                              "entre": None if _data(txt, tp) else entre_,
                              "mandante": a.group(1).strip(), "visitante": a.group(2).strip(), "obs": txt.strip(" []"),
                              "linha": s, "autores": "", "gm": int(dado.group(1)), "gv": int(dado.group(2)), "awd": True,
                              "campo": None})
                viu_liga = viu_liga or not fora
            continue
        j = JOGO.match(linha)
        if j and re.match(r"(?i)^\s*(rounds?|till|first legs?|second legs?)\b", linha):
            j = None
        # frase das notas não é jogo (pelas palavras do inglês; menos nos nomes de clube: "Ministry of Interior")
        if j and any(re.search(r"(?i)\b(were|was|of|from|to|and|in|on|matches|awarded|after|with|by)\b", n) and not clube(n, tp)
                     for n in (j.group(1), j.group(4))):
            j = None
        if j and not re.match(r"^\s*\d+\.", linha):
            d = _data(j.group(5), tp) or data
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
            obs = j.group(5).strip()
            awd = bool(re.search(r"(?i)\bawarded\b", aut + " " + obs))
            gm, gv = int(j.group(2)), int(j.group(3))
            campo = None
            dado = re.search(r"(?i)awarded (\d+)\s*-\s*(\d+)", aut + " " + obs)
            if dado and (int(dado.group(1)), int(dado.group(2))) != (gm, gv):
                campo, gm, gv = (gm, gv), int(dado.group(1)), int(dado.group(2))
            jogos.append({"mando_incerto": mando_incerto, "entre": None if _data(j.group(5), tp) else entre_,
                          "secao": secao, "bloco": bloco, "fora": fora, "data": d, "mandante": j.group(1).strip(),
                          "visitante": j.group(4).strip(), "obs": obs, "linha": s, "autores": "" if awd else aut,
                          "gm": gm, "gv": gv, "awd": awd, "campo": campo})
            viu_liga = viu_liga or not fora
            continue
        if FAIXA.search(s) and not JOGO.match(linha):   # o título com a data em faixa: os jogos ficam sem a data
            data = None
            entre_ = intervalo(s, tp)
            incerto_ = None if entre_ else _data(s.replace("?", ""), tp)
            mando_incerto = "home/away unclear" in s
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab:
                secao = cab
            continue
        d = _data(s, tp)
        if d:
            mando_incerto = "home/away unclear" in s
            data = d
            entre_ = intervalo(s, tp)
            incerto_ = None
            cab = re.sub(r"\[[^\]]*\]", "", s).strip()
            if cab and not cab.startswith("["):
                secao = cab
                if not re.match(r"(?i)^(round|week|first legs?|second legs?)", cab):
                    bloco = cab
                if FORA_DA_LIGA.search(cab) and viu_liga and cab[:1].isupper() and trecho is None:
                    fora = True
            continue
        if SEM_DATA.match(s) or re.match(r"^\[\w+ \?\]", s):
            data = entre_ = incerto_ = None
            continue
        if s.startswith("["):
            continue
        if (len(s) < 70 and not linha[:1].isspace() and not re.search(r"\d+\s*[-:]\s*\d+", s)
                and not NAO_TITULO.search(s) and not re.search(r"[a-z]{3}[.;]$", s)
                and not s.startswith(("NB", "(", "*", "-", "=")) and (s[:1].isupper() or s[:1].isdigit())):
            secao = s
            if re.match(r"(?i)^(round|roud|week|matchday|semi|quarter|final\b|first leg|second leg|third place|playoff)", s):
                data = entre_ = None
            if not re.match(r"(?i)^(round|roud|week|first legs?|second legs?|final table|tables?|halfway|table at|top of)", s):
                bloco = s
            if VOLTA_A_LIGA.match(s):
                fora = False
            elif FORA_DA_LIGA.search(s) and viu_liga and trecho is None:
                fora = True
    return {"tabelas": tabelas, "jogos": jogos, "cruzadas": [], "sem_placar": sem_placar}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for x in p["tabelas"]:
        print("T", x["fora"], x["secao"][:20], x["pos"], x["nome"], x["jogos"], x["gp"], x["gc"], x["pontos"], "|", x["obs"][:20])
    for x in p["jogos"]:
        print("J", x["fora"], x["secao"][:20], x["data"], x["mandante"], x["gm"], x["gv"], x["visitante"], "|", x["autores"][:50])
