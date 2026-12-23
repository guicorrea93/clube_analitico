"""Lê as páginas da RSSSF da liga do Nepal (data/coleta/nep-1/rsssf/, pasta tablesn/ da RSSSF).

A 1ª divisão é a Martyr's Memorial A-Division League, a liga de Kathmandu (a "Kathmandu league championship"), que a
RSSSF, a Wikipédia e a federação (ANFA) contam como a 1ª divisão do país. A temporada de cada página vem do rótulo da
lista de campeões da RSSSF, não do título da página: a página "Nepal 2003/04" (nepal03.html) é a liga de 2003 ("2060
BS", de junho a agosto de 2003); "Nepal 1996/97" (nepal97.html) é a de 1997; "Nepal 1997/98" é a de 1998; "Nepal 1982"
tem a de 1981/82 ("Martyr's Memorial Cup 1981/82"). Ver ARQUIVO.

Cada página traz várias competições do ano (copas, a B e a C Division, a Nepal Super League). O trecho da A-Division é
cortado por TRECHO: (começo, fim), expressões sobre a linha sem os espaços das pontas; o começo é a primeira linha que
casa (excluída), o fim a primeira depois dela (excluída).

Formatos:
- tabela final (" 1.Nepal Police Club   22  14  8  0  35- 8  50  [*1]  Champions"; de 2018/19 em diante com a cidade
  entre parênteses no nome); "-." para o clube excluído (2018/19: os 4 dos distritos, "excluded"); a tabela só com a
  ordem (1985: " 1.SBSC Sankata");
- datas "[Jun 3]"; em 2000 a rodada traz o intervalo ("Round 1 [May 3-5]"): os jogos ficam sem a data, com o intervalo
  em "intervalo";
- jogos "Nepal Police Club    3-0 Boys Union Club"; "bye" fica de fora; "abd" (abandonado, jogado de novo) vai para
  `sem_placar`; "awd" (2023: "Jawalakhel Youth  awd Three Star  [awarded 3-0; originally 0-1]") entra com o placar dado
  e o de campo em "campo";
- autores na linha de baixo, recuada, entre colchetes, às vezes em duas ou três linhas: os lados separados por ";"
  (2003 em diante) ou por " - " (2000); ver autores().

Uso como biblioteca: pagina(temporada) -> {"tabelas": [[linha, ...], ...], "jogos": [...], "sem_placar": [...],
"sobras": [...]}; para ver: python coleta/nep-1/ler_rsssf.py <temporada>
"""
from __future__ import annotations

import datetime
import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "comum-asia"))
from datas_rsssf import mes_dia  # noqa: E402
from explicacoes import CONSERTA_TEXTO  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "nep-1" / "rsssf"
NOME = r"[A-Za-z'\"][\w'\".&()/? -]*?[\w.)'\"]"   # o "?" de "Boys Union (Kathmandu?)" (1997)
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}(.*)|\s*(\[.*))?\s*$")
SEM_PLACAR = re.compile(rf"^\s*({NOME})\s+(awd|abd|n/p|-)\s+({NOME})(?:\s{{2,}}(.*)|\s*(\[.*))?\s*$")
TABELA = re.compile(rf"^\s*(\d+|-)\.\s*({NOME})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s*-\s*(\d+)\s+(-?\d+)\b\s*(.*)$")
# só a ordem (1985: " 1.SBSC Sankata") ou o clube excluído sem os números (2018/19: " -.Morang FC (Morang)  excluded")
TABELA_ORDEM = re.compile(rf"^\s*(\d+|-)\.\s*({NOME})\s*(?:\s{{2,}}(\D.*))?$")
RODADA = re.compile(r"(?i)^round\s+(\d+)\b")

# temporada (rótulo da lista de campeões) -> arquivo da RSSSF
ARQUIVO: dict[str, str] = {
    "1981/82": "nepal82.html", "1984": "nepal84.html", "1985": "nepal85.html", "1997": "nepal97.html",
    "1998": "nepal98.html", "2000": "nepal00.html", "2003": "nepal03.html", "2004": "nepal04.html",
    "2005/06": "nepal05.html", "2006/07": "nepal06.html", "2010": "nepal2010.html", "2011": "nepal2011.html",
    "2012/13": "nepal2013.html", "2013/14": "nepal2014.html", "2018/19": "nepal2018.html", "2019/20": "nepal2020.html",
    "2021/22": "nepal2022.html", "2023": "nepal2023.html",
}
TRECHO: dict[str, tuple[str, str]] = {
    "1985": (r"^Kathmandu Martyr's Memorial League:$", r"^Nar Trophy"),
    "1997": (r"^Kathmandu Martyr's Memorial League:$", r"^1996 winners"),
    "2000": (r"^A-Division$", r"^B-Division$"),
    "2003": (r"^\(Kathmandu league\)$", r"^Cup Tournaments 2003$"),
    "2004": (r"^First Division$", r"^Cup Tournaments 2004$"),
    "2005/06": (r"^First Division$", r"^Cup Tournaments 2005/06$"),
    "2006/07": (r"^First Division$", r"^Eastern ANFA Championship"),
    "2010": (r"^Martyr's Memorial ANFA 'A' Division League '2066/67'$", r"^2007-09\.$"),
    "2011": (r"^Martyr's Memorial ANFA 'A' Division League '2067/68'$", r"^2010\.$"),
    "2012/13": (r"^Red Bull 'A' Division League '2069'$", r"^2011/12\.$"),
    "2013/14": (r"^Red Bull 'A' Division League '2070'$", r"^2012/13\.$"),
    "2018/19": (r"^A Division League '2075'$", r"^B Division League '2075'$"),
    "2019/20": (r"^A Division League '2076'$", r"^2018/19\.$"),
    "2021/22": (r"^A Division League '2078'$", r"^B Division League '2078'$"),
    "2023": (r"^A Division League '2079/80'$", r"^Nepal Super League 2023$"),
}


def anos(tp: str) -> tuple[int, int]:
    """(ano de início, ano de fim): "1954/55" -> (1954, 1955); "2023" -> (2023, 2023)."""
    ini = int(tp[:4])
    return (ini, ini + 1) if "/" in tp else (ini, ini)


def texto(tp: str) -> str:
    arq = PASTA / ARQUIVO.get(tp, "-")
    if not arq.exists():
        return ""
    b = arq.read_bytes()
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    return t


def trecho(tp: str) -> list[str]:
    """As linhas da A-Division na página da temporada."""
    linhas = texto(tp).split("\n")
    ini, fim = TRECHO[tp]
    a = next(i for i, l in enumerate(linhas) if re.search(ini, l.strip()))
    b = next(i for i in range(a + 1, len(linhas)) if re.search(fim, linhas[i].strip()))
    return linhas[a + 1:b]


def ano_da_data(mes: int, tp: str) -> int:
    """As temporadas de dois anos começam entre agosto e dezembro e acabam até julho."""
    ini, fim = anos(tp)
    return ini if ini == fim or mes >= 8 else fim


def _data(s: str, tp: str) -> str | None:
    if re.search(r"\[\s*\w+\.?\s+\d{1,2}\s*[-,]\s*\d", s):   # intervalo ("[May 3-5]"): sem data
        return None
    md = mes_dia(s)
    if not md:
        return None
    mes, dia, ano_escrito = md
    return datetime.date(ano_escrito or ano_da_data(mes, tp), mes, dia).isoformat()


def _intervalo(s: str) -> str | None:
    m = re.search(r"\[\s*(\w+\.?\s+\d{1,2}\s*-\s*\d{1,2})\s*\]", s)
    return m.group(1) if m else None


# "Name 12, 42", "Name 29og", "Name 62pen", "Name 45+3", "Name 90+", "Name (2)", "Name (og)", "Name 1-0" (o placar no
# lugar do minuto), "Name (2nd half)"; o item que é só minuto continua o nome anterior ("Basanta Thapa 36, 60, 64")
_MIN = r"(\d{1,3})(?:\+(\d*))?\s*(pen|og|p)?"
_PLACAR = r"\d{1,2}-\d{1,2}"


def _lado(s: str) -> list[tuple[str, int | None, str]] | None:
    """Os gols de um lado; None quando há autor desconhecido ou dúvida ("or", "?", "not known")."""
    s = s.strip().strip(";").strip()
    if not s:
        return []
    if re.search(r"(?i)\bnot known\b|\?|\bor\b|\bunknown\b", s):
        return None
    s = re.sub(r"\((?:1st|2nd|first|second) half\)", "", s)
    gols: list[tuple[str, int | None, str]] = []
    nome = None
    for item in (x.strip() for x in s.split(",")):
        if not item:
            continue
        m = re.fullmatch(rf"([A-Za-z][A-Za-z'.\- ]*?[A-Za-z.])?\s*(?:{_MIN}|({_PLACAR})|\((\d+)\)|\((og|pen)\))?", item)
        if not m or not (m.group(1) or nome):
            return None
        if m.group(1):
            nome = re.sub(r"\s+", " ", m.group(1)).strip()
            if nome.lower() in ("og", "pen", "half-time", "half time", "ht"):
                return None
        tipo = "normal"
        if m.group(4) or m.group(7):
            t = (m.group(4) or m.group(7)).lower()
            tipo = "contra" if t == "og" else "penalti"
        if m.group(2):
            mi = int(m.group(2)) + (int(m.group(3)) if m.group(3) else 0)
            gols.append((nome, mi, tipo))
        elif m.group(6):
            gols += [(nome, None, tipo)] * int(m.group(6))
        else:   # sem minuto, só o placar ("1-0"), ou "(og)"
            gols.append((nome, None, tipo))
    return gols


def autores(txt: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[Rajan Rayamajhi 12, 42, Basanta Thapa 36; Sunil Subedi 80]" -> (gols do mandante, gols do visitante), cada
    gol (nome, minuto, tipo); o gol contra fica do lado do clube que ganhou o gol, como a RSSSF lista. None quando o texto
    não fecha com o placar ou tem autor desconhecido."""
    s = txt.strip()
    s = s[1:] if s.startswith("[") else s
    s = s.rsplit("]", 1)[0]
    s = re.sub(r";?\s*half-time \d+-\d+\s*", "", s)
    s = re.sub(r";\s*result under investigation\s*$", "", s)   # 2005/06, RCT 8-9 Machhindra
    s = re.sub(r"\s+", " ", s)
    if gm and gv:
        lados = s.split(";")
        if len(lados) != 2:
            lados = re.split(r"\s+-\s+", s)
        if len(lados) != 2:
            return None
    elif gm:
        lados = [s, ""]
    elif gv:
        lados = ["", s]
    else:
        return None
    a, b = _lado(lados[0]), _lado(lados[1])
    if a is None or b is None or (len(a), len(b)) != (gm, gv):
        return None
    return a, b


def pagina(tp: str) -> dict:
    linhas = trecho(tp)
    tabelas, jogos, sem_placar, sobras = [], [], [], []
    secao, titulo_tab, data, rodada, intervalo = "", "", None, None, None
    ultima_tab = -9
    i = 0
    while i < len(linhas):
        linha = linhas[i]
        s = linha.strip()
        i += 1
        if not s or re.fullmatch(r"[-\s]+", s):
            continue
        if s.startswith("[") and "]" not in s and not _data(s, tp):   # nota em várias linhas (2023): até o "]"
            nota = s
            while i < len(linhas) and "]" not in nota:
                nota += " " + linhas[i].strip()
                i += 1
            sobras.append(nota)
            continue
        t = TABELA.match(linha) or TABELA_ORDEM.match(linha)
        if t and re.match(r"^\s*(\d+|-)\.\S", linha):
            g = t.groups()
            if t.re is TABELA:
                num = dict(jogos=int(g[2]), v=int(g[3]), e=int(g[4]), d=int(g[5]), gp=int(g[6]), gc=int(g[7]),
                           pontos=int(g[8]))
                obs = g[9]
            else:
                num = dict(jogos=None, v=None, e=None, d=None, gp=None, gc=None, pontos=None)
                obs = g[2] or ""
            if i - 1 - ultima_tab > 2 or not tabelas:
                tabelas.append([])
            ultima_tab = i - 1
            tabelas[-1].append(dict(num, pos=None if g[0] == "-" else int(g[0]), nome=g[1].strip(), obs=obs.strip(),
                                    titulo=titulo_tab, secao=secao))
            continue
        if re.match(rf"^\s*{NOME}\s+bye\s*$", linha):
            continue
        j = JOGO.match(linha)
        if j and not re.match(r"(?i)^\s*(round|table|final table)\b", linha):
            obs = (j.group(5) or j.group(6) or "").strip()
            aut, k = "", i
            while k < len(linhas) and not linhas[k].strip():
                k += 1
            if k < len(linhas) and linhas[k][:1].isspace() and linhas[k].strip().startswith("[") \
                    and not _data(linhas[k], tp):
                aut, i = linhas[k].strip(), k + 1
                while "]" not in aut and i < len(linhas):
                    aut += " " + linhas[i].strip()
                    i += 1
            jogos.append({"data": data, "rodada": rodada, "secao": secao, "mandante": j.group(1).strip(),
                          "visitante": j.group(4).strip(), "gm": int(j.group(2)), "gv": int(j.group(3)), "obs": obs,
                          "autores": aut, "awd": False, "campo": None, "intervalo": intervalo, "linha": s})
            continue
        sp = SEM_PLACAR.match(linha)
        if sp:
            obs = (sp.group(4) or sp.group(5) or "").strip()
            x = {"data": data, "rodada": rodada, "secao": secao, "mandante": sp.group(1).strip(),
                 "visitante": sp.group(3).strip(), "tipo": sp.group(2), "obs": obs, "linha": s}
            dado = re.search(r"(?i)awarded (\d+)-(\d+)", obs)
            if sp.group(2) == "awd" and dado:   # jogo dado: o placar dado e o de campo
                campo = re.search(r"(?i)originally (\d+)-(\d+)", obs)
                jogos.append({"data": data, "rodada": rodada, "secao": secao, "mandante": x["mandante"],
                              "visitante": x["visitante"], "gm": int(dado.group(1)), "gv": int(dado.group(2)),
                              "obs": obs, "autores": "", "awd": True,
                              "campo": (int(campo.group(1)), int(campo.group(2))) if campo else None,
                              "intervalo": intervalo, "linha": s})
            else:
                sem_placar.append(x)
            continue
        d = _data(s, tp)
        if s.startswith("[") and (d or _intervalo(s)):
            data, intervalo = d, (None if d else _intervalo(s))
            continue
        if re.match(r"(?i)^(final table|table at start|halfway table|final tables?|top final table)\b", s):
            titulo_tab = s.rstrip(": ")
            continue
        if not linha[:1].isspace() and len(s) < 60 and not s.startswith(("NB", "[", "(")):
            secao_nova = re.sub(r"\s*\[[^\]]*\]", "", s).strip()
            r = RODADA.match(s)
            if r:
                rodada = int(r.group(1))
                data, intervalo = d, _intervalo(s)
                continue
            if re.match(r"(?i)^(regular stage|super league|first stage)$", secao_nova):
                secao, rodada, data, intervalo = secao_nova, None, None, None
                continue
        sobras.append(s)
    return {"tabelas": tabelas, "jogos": jogos, "sem_placar": sem_placar, "sobras": sobras}


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    p = pagina(sys.argv[1])
    for k, tab in enumerate(p["tabelas"]):
        for x in tab:
            print("T", k, x["titulo"][:22], x["secao"][:12], x["pos"], x["nome"], x["jogos"], x["v"], x["e"], x["d"],
                  x["gp"], x["gc"], x["pontos"], "|", x["obs"][:40])
    for x in p["jogos"]:
        a = autores(x["autores"], x["gm"], x["gv"]) if x["autores"] else None
        print("J", x["secao"][:12], x["rodada"], x["data"] or x["intervalo"], x["mandante"], x["gm"], x["gv"],
              x["visitante"], "|", x["obs"][:40], "|", x["autores"][:70], "| OK" if a else ("| ??" if x["autores"] else ""))
    for x in p["sem_placar"]:
        print("S", x["secao"][:22], x["data"], x["mandante"], x["tipo"], x["visitante"], "|", x["obs"][:40])
    for s in p["sobras"]:
        print("?", s[:110])
