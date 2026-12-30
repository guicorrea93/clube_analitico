"""Lê as páginas da RSSSF da liga do Sri Lanka (data/coleta/sri-1/rsssf/, pasta tabless/ da RSSSF).

A 1ª divisão mudou de nome várias vezes: Colombo Football League (1985 a 1988), Bristol League / Super League (1989 a
1998/99), Premier League (1999/00 a 2008/09), Champions League (2009/10 a 2018/19) e Super League (2021/22). Cada página
junta a liga, as copas, as divisões de baixo e as ligas regionais. A temporada de cada página vem do rótulo da lista de
campeões (campeoes.ROTULO), não do título da página: a página "Sri Lanka 1988/89" (srilanka89.html) é a liga de 1989;
"2003/04" (srilanka04.html) é a de 2003; "2012/13" (srilanka2013.html) é a de 2013; "2015/16" (srilanka2016.html) é a
de 2015. Ver ARQUIVO.

O trecho de cada fase da liga é cortado por FASES (no parte2.py) ou TRECHO (aqui): (começo, fim), expressões sobre a
linha sem os espaços das pontas; o começo pode levar o número da ocorrência ((expressão, 2): a segunda; as páginas de
2009/10 em diante começam com um índice das competições que repete os títulos). As linhas do índice com "|" não contam.

Formatos (ler(tp, linhas)):
- tabela final (" 1.Saunders SC (Colombo)  19 16  2  1  71-10  50  Qualified"); sem os gols (1985 e 1997/98: " 1.Saunders
  SC  16 13  2  1  28  Champions", jogos, vitórias, empates, derrotas e pontos); "-." para o clube excluído (com a linha
  "record at exclusion" embaixo, que fica de fora); a nota entre colchetes depois dos números ("[24-17?]", "[*]",
  "[C]", "[P]", "[3]" de bônus em 2015, "[8-0]" do jogo anulado em 2018/19) vai em "obs";
- o título do grupo na coluna 0 ("Group A", "Pool B", "Segment A One", "Segment A-II") muda o "grupo";
- datas "[Jun 4]", "[Mar 4, 1989]", "[Nov 14, City Football League Ground, ...]"; as datas incertas ("[Jul 14?]",
  "[Aug 16,17]", "[Aug 8-11]", "[Nov]", "[dates unknown]", "[Nov 29-Dec 27]") deixam o jogo sem a data, com o texto em
  "data_txt" (o importar.regras_comuns aplica as D-246 e D-228); a rodada traz a data às vezes ("Round 5 [Aug 25]");
- jogos "Ratnam SC   2-0 Saunders SC  [nota]"; os autores na linha de baixo, recuada, entre colchetes, às vezes em
  duas linhas; a nota que não fecha o colchete continua na coluna da direita das linhas seguintes (2003 e 2004/05:
  "[abandoned due to pitch" ... "invasion; result stood]"): fica toda no jogo que a abriu;
- sem placar (sem_placar): "-" (não jogado ou desconhecido), "bt"/"lt" (venceu/perdeu sem o placar), "drw" (empate
  sem o placar), "ppd", "abd", "n/p", "w/o", "bye" com adversário; "awd" com "[awarded 0-3; ...]" ou "[awarded 2-1 to
  Ratnam]" entra como jogo, com o placar dado e o de campo ("originally 3-2") em "campo"; "awd" sem o placar dado
  (2003, "awarded to Saunders") entra sem placar, com o vencedor em "vencedor".

O ano da data sem ano vem de ANO_INICIO: (ano, mês): os meses a partir desse ficam no ano; os de antes, no seguinte.

Uso como biblioteca: pagina(tp) -> {"tabelas", "jogos", "sem_placar", "sobras"} do TRECHO; ler(tp, linhas) para um
trecho qualquer; para ver: python coleta/sri-1/ler_rsssf.py <temporada>
"""
from __future__ import annotations

import datetime
import html
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from explicacoes import CONSERTA_TEXTO  # noqa: E402

PASTA = AQUI.parent.parent / "data" / "coleta" / "sri-1" / "rsssf"
NOME = r"[A-Za-z'\"][\w'\".&()/? -]*?[\w.)'\"]"
JOGO = re.compile(rf"^\s*({NOME})\s+(\d+)\s*-\s*(\d+)\s+({NOME})(?:\s{{2,}}(.*?)|\s*(\[.*?))?\s*$")
SEM_PLACAR = re.compile(rf"^\s*({NOME})\s+(awd|abd|n/p|-|bt|lt|drw|ppd|w/o|bye)\s+({NOME})(?:\s{{2,}}(.*?)|\s*(\[.*?))?\s*$")
# a tabela: posição, nome, jogos, vitórias, empates, derrotas, gols (opcional) e pontos; o resto vai em "obs"
TABELA = re.compile(rf"^\s*(\d+|-)\s*\.\s*({NOME})\s+(\d+)\s+(\d+)\s+(\d+)\s+(\d+)\s+(?:(\d+)\s*-\s*(\d+)\s+)?(\d+)\b\s*(.*)$")
RODADA = re.compile(r"(?i)^(?:round\s+(\d+)\b|second round, stage \d+ \(= round (\d+)\?\))")
GRUPO = re.compile(r"^(?:Group|Pool)\s+([A-H])$|^Segment A[ -](One|Two|I|II)$")
MESES = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
MES = r"(jan|feb|mar|apr|may|jun|jul|aug|sep|oct|nov|dec)[a-z]*\.?"

# temporada (rótulo da lista de campeões) -> arquivo da RSSSF
ARQUIVO: dict[str, str] = {
    "1985": "srilanka85.html", "1988": "srilanka88.html", "1989": "srilanka89.html", "1991": "srilanka91.html",
    "1996": "srilanka96.html", "1997/98": "srilanka98.html", "1998/99": "srilanka99.html", "1999/00": "srilanka00.html",
    "2000/01": "srilanka01.html", "2001/02": "srilanka02.html", "2002": "srilanka03.html", "2003": "srilanka04.html",
    "2004/05": "srilanka05.html", "2005/06": "srilanka06.html", "2006/07": "srilanka07.html", "2007": "srilanka08.html",
    "2008": "srilanka08a.html", "2009": "srilanka2010.html", "2010/11": "srilanka2011.html",
    "2011/12": "srilanka2012.html", "2013": "srilanka2013.html", "2014/15": "srilanka2014.html",
    "2015": "srilanka2016.html", "2016/17": "srilanka2017.html", "2017/18": "srilanka2018.html",
    "2018/19": "srilanka2019.html", "2021": "srilanka2022.html",
}
# o trecho da liga nas temporadas de uma fase só (as em fases estão em parte2.FASES)
TRECHO: dict[str, tuple] = {
    "1985": (r"^Colombo Football League$", r"^FA Cup"),
    "1996": (r"^Division 1$", r"^Division 2$"),
    "2000/01": (r'^"Premier League"$', r"^Sharp FA Cup 2001"),
    "2001/02": (r'^"Premier League"$', r"^Promotion/Relegation Playoff$"),
    "2002": (r"^Participants:$", r"^Colombo Football League Championship 'A' Division$"),
    "2003": (r'^"Dialog Premier League" 2003$', r"^Cup Tournaments 2003/04$"),
    "2004/05": (r'^"Kit Premier League" 2004/05$', r"^Champion of Champions Trophy"),
    "2005/06": (r"^Segment A$", r"^Segment B$"),
    "2006/07": (r"^Segment A$", r"^Segment B$"),
    "2010/11": ((r"^Dialog Champions League 2010/11$", 2), r"^Holcim FA Cup 2011$"),
    "2011/12": ((r"^Dialog Champions League 2011/12$", 2), r"^Dialog Champions of Champions 2012$"),
    "2014/15": ((r"^Dialog Champions League 2014/15$", 2), r"^FA Cup 2014/15$"),
    "2017/18": ((r"^Dialog Champions League 2017/18$", 2), r"^2016/17$"),
    "2018/19": ((r"^Dialog Champions League 2018/19$", 2), r"^FA Cup 2018$"),
    "2021": ((r"^Super League 2021/22$", 2), r"^Champions League 2022$"),
}
# (ano, mês): a data sem ano fica no ano dado a partir desse mês e no ano seguinte antes dele
ANO_INICIO: dict[str, tuple[int, int]] = {
    "1988": (1988, 1), "1989": (1989, 1), "1996": (1996, 1), "1997/98": (1997, 9), "1998/99": (1999, 1),
    "2000/01": (2000, 7), "2001/02": (2001, 7), "2002": (2002, 7), "2003": (2003, 1), "2004/05": (2004, 6),
    "2005/06": (2005, 7), "2006/07": (2006, 7), "2007": (2007, 1), "2008": (2008, 1), "2009": (2009, 1),
    "2010/11": (2010, 7), "2011/12": (2011, 7), "2013": (2013, 1), "2014/15": (2014, 7), "2015": (2015, 1),
    "2016/17": (2016, 6), "2017/18": (2017, 7), "2018/19": (2018, 7), "2021": (2021, 3),
}


def anos(tp: str) -> tuple[int, int]:
    """(ano de início, ano de fim): "1997/98" -> (1997, 1998); "2002" -> (2002, 2003) (a liga de 2002 acabou em março de
    2003); "1988" -> (1988, 1989) (a final em 04/03/1989); "2021" -> (2021, 2022) (as duas últimas rodadas em janeiro de
    2022); "2013" -> (2013, 2013)."""
    ini = int(tp[:4])
    if "/" in tp:
        return ini, ini + 1
    return (ini, ini + 1) if tp in ("1988", "2002", "2021") else (ini, ini)


def texto(tp: str, arquivo: str | None = None) -> str:
    arq = PASTA / (arquivo or ARQUIVO.get(tp, "-"))
    if not arq.exists():
        return ""
    b = arq.read_bytes()
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("latin-1")
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\r", "").replace("\t", "    ")
    t = t.replace("\x96", "-").replace("\x92", "'").replace("–", "-").replace("´", "'").replace("\xa0", " ")
    for (ano, _), (antes, depois, _motivo) in CONSERTA_TEXTO.items():
        if ano == tp:
            assert antes in t, (tp, antes)
            t = t.replace(antes, depois)
    return t


def _acha(linhas: list[str], rx, de: int) -> int:
    rx, n = rx if isinstance(rx, tuple) else (rx, 1)
    for k in range(de, len(linhas)):
        if "|" not in linhas[k] and re.search(rx, linhas[k].strip()):
            n -= 1
            if n == 0:
                return k
    raise ValueError(f"não achei {rx!r}")


def corte(tp: str, ini, fim, de: int = 0, incl: bool = False) -> tuple[list[str], int]:
    """As linhas entre o começo (excluído; com incl, incluído: o título da fase com a data, "Final [Nov 7, ...]") e o
    fim (excluído), e o índice do começo."""
    linhas = texto(tp).split("\n")
    a = _acha(linhas, ini, de)
    b = _acha(linhas, fim, a + 1)
    return linhas[a if incl else a + 1:b], a


def trecho(tp: str) -> list[str]:
    return corte(tp, *TRECHO[tp])[0]


def _ano(tp: str, mes: int) -> int:
    ano, m0 = ANO_INICIO.get(tp, (anos(tp)[0], 1))
    return ano if mes >= m0 else ano + 1


def data(s: str, tp: str) -> tuple[bool, str | None, str]:
    """(é data?, data ISO ou None, texto): o "[...]" do começo de s quando é uma data. A data incerta (com "?", dois
    dias, intervalo, só o mês, "dates unknown", "later") dá None, com o texto."""
    m = re.match(r"^\s*\[([^\]]*)\]?", s)
    if not m:
        return False, None, ""
    d = m.group(1).strip()
    dl = d.lower()
    x = re.match(rf"^{MES}\s+(\d{{1,2}})(?!\d)\s*(.*)$", dl)
    if x:
        resto = x.group(3)
        mes, dia = MESES[x.group(1)[:3]], int(x.group(2))
        ano = re.match(r"^,\s*(19\d\d|20\d\d)\b", resto)
        incerta = bool(re.match(r"^(\?|,\s*\d|-\s*\d|-\s*[a-z]|\s*\(|or\b)", resto)) and not ano
        if incerta:
            return True, None, d
        try:
            return True, datetime.date(int(ano.group(1)) if ano else _ano(tp, mes), mes, dia).isoformat(), d
        except ValueError:
            return True, None, d
    if re.match(rf"^({MES}\s*\??|{MES}\s*\?|(late|early|end|mid)\b.*|week of .*|date.*|dates? unknown.*|later.*|"
                rf"played later.*|{MES}\s*\(.*|{MES}\s*/.*|inferred.*|{MES}\s*\?.*|before .*|prior to .*)$", dl):
        return True, None, d
    return False, None, ""


def _nota_aberta(s: str) -> bool:
    return s.count("[") > s.count("]")


def ler(tp: str, linhas: list[str]) -> dict:
    tabelas, jogos, sem_placar, sobras = [], [], [], []
    grupo, data_iso, data_txt, rodada, titulo = "", None, "", None, ""
    aberto = None   # o jogo (ou a linha sem placar) com a nota ainda aberta
    ultima_tab = -9
    i = 0
    while i < len(linhas):
        linha = linhas[i].rstrip()
        s = linha.strip()
        k = i
        i += 1
        if not s or re.fullmatch(r"[-\s.]+", s):
            continue
        tg = re.match(r"(?i)^(?:final table|top of final table)\s+group\s+([A-H])\s*$", s)
        if tg:   # 1997/98: "Final Table Group A", "Top of final table Group B"
            grupo, titulo = f"Grupo {tg.group(1).upper()}", "Final Table"
            continue
        g = GRUPO.match(s) if not linha[:1].isspace() else None
        if g:
            grupo = f"Grupo {g.group(1)}" if g.group(1) else {"One": "Grupo 1", "I": "Grupo 1"}.get(g.group(2), "Grupo 2")
            continue
        t = TABELA.match(linha)
        if t and re.match(r"^\s*(\d+|-)\s*\.\s*\S", linha):
            x = t.groups()
            if k - ultima_tab > 2 or not tabelas or tabelas[-1][-1]["grupo"] != grupo:
                tabelas.append([])
            ultima_tab = k
            tabelas[-1].append(dict(pos=None if x[0] == "-" else int(x[0]), nome=x[1].strip(), jogos=int(x[2]),
                                    v=int(x[3]), e=int(x[4]), d=int(x[5]), gp=int(x[6]) if x[6] else None,
                                    gc=int(x[7]) if x[7] else None, pontos=int(x[8]), obs=x[9].strip(), grupo=grupo,
                                    titulo=titulo, linha=k))
            continue
        if re.match(r"^\s*(\d+|-)\s*\.\s*\S", linha):   # linha de tabela sem os números (o excluído, a parcial)
            ultima_tab = k
            sobras.append(s)
            continue
        if re.match(r"(?i)^record at exclusion", s):
            continue
        j = JOGO.match(linha)
        sp = None if j else SEM_PLACAR.match(linha)
        if (j or sp) and not RODADA.match(s):
            obs = ((j or sp).group(5 if j else 4) or (j or sp).group(6 if j else 5) or "").strip()
            if aberto is not None and not obs.startswith("["):   # o resto da nota do jogo de cima, na coluna da direita
                aberto["obs"] += " " + obs
                if not _nota_aberta(aberto["obs"]):
                    aberto = None
                obs = ""
            aut = ""
            n = i
            while n < len(linhas) and not linhas[n].strip():
                n += 1
            if n < len(linhas) and linhas[n][:1].isspace() and linhas[n].strip().startswith("[") \
                    and not data(linhas[n], tp)[0] and not TABELA.match(linhas[n]):
                aut, i = linhas[n].strip(), n + 1
                while aut.count("[") > aut.count("]") and i < len(linhas):
                    aut += " " + linhas[i].strip()
                    i += 1
            if re.match(r"(?i)^\[\s*(ref\b|protest|penalty shootout)", aut):   # nota na linha de baixo, não os autores
                obs = (obs + " " if obs else "") + aut.replace("[ref:", "[árbitro:")
                aut = ""
            base = {"data": data_iso, "data_txt": data_txt, "rodada": rodada, "grupo": grupo, "obs": obs,
                    "autores": aut, "linha": s, "n": k}
            if j:
                x = dict(base, mandante=j.group(1).strip(), visitante=j.group(4).strip(), gm=int(j.group(2)),
                         gv=int(j.group(3)), awd=False, campo=None, vencedor=None)
                jogos.append(x)
            else:
                x = dict(base, mandante=sp.group(1).strip(), visitante=sp.group(3).strip(), tipo=sp.group(2))
                sem_placar.append(x)
            if _nota_aberta(x["obs"]):
                aberto = x
            continue
        e, d_iso, d_txt = data(s, tp)
        if e and s.startswith("["):
            data_iso, data_txt = d_iso, d_txt
            resto = s[s.find("]") + 1:].strip() if "]" in s else ""
            if aberto is not None and resto:   # "[Sep 30]        ineligible player (...) Jupiter]"
                aberto["obs"] += " " + resto
                if not _nota_aberta(aberto["obs"]):
                    aberto = None
            continue
        if aberto is not None and linha[:1].isspace() and len(linha) - len(linha.lstrip()) > 20:
            aberto["obs"] += " " + s   # a nota que continua sozinha na linha de baixo
            if not _nota_aberta(aberto["obs"]):
                aberto = None
            continue
        r = RODADA.match(s)
        if r:
            rodada = int(r.group(1) or r.group(2))
            e, d_iso, d_txt = data(s[s.find("["):] if "[" in s else "", tp)
            data_iso, data_txt = (d_iso, d_txt) if e else (None, "")
            if "?" in s.split("[")[0] or "inferred" in s:
                data_txt = (data_txt + "; " if data_txt else "") + s
            continue
        if re.match(r"(?i)^(final tables?|table|top of (final )?table|reported table)\b", s):
            titulo = s.rstrip(": ")
            continue
        if not linha[:1].isspace() and "[" in s and re.match(r"(?i)^(semifinals?|final|final replay|quarterfinals|"
                                                              r"third place match|semifinal replay)\b", s):
            e, d_iso, d_txt = data(s[s.find("["):], tp)
            data_iso, data_txt = (d_iso, d_txt) if e else (None, "")
            rodada = None
            continue
        if not linha[:1].isspace() and re.match(r"(?i)^(semifinals?|final|final replay|quarterfinals)$", s):
            data_iso, data_txt, rodada = None, "", None
            continue
        if re.match(r"(?i)^moved match", s):
            rodada = None
            e, d_iso, d_txt = data(s[s.find("["):] if "[" in s else "", tp)
            data_iso, data_txt = (d_iso, d_txt) if e else (None, "")
            continue
        sobras.append(s)
    # o jogo dado ("awd") entra com o placar dado ("awarded 0-3"; "awarded 2-1 to Ratnam": do ponto de vista do
    # vencedor) e o de campo ("originally 3-2", "abandoned at 1-3"); sem o placar dado, com o vencedor ("awarded to X")
    for x in [y for y in sem_placar if y["tipo"] == "awd"]:
        o = x["obs"]
        dado = re.search(r"(?i)awarded (\d+)-(\d+)(?: draw)?(?: to ([A-Za-z ]+?))?(?=[;\],]|$)", o)
        campo = re.search(r"(?i)(?:originally|abandoned at) (\d+)-(\d+)", o)
        venc = re.search(r"(?i)awarded to ([A-Za-z ]+?)(?= due| as|[;\],]|$)", o)
        if not dado and not venc:
            continue
        sem_placar.remove(x)
        gm = gv = None
        if dado:
            a, b = int(dado.group(1)), int(dado.group(2))
            gm, gv = (b, a) if dado.group(3) and x["visitante"].startswith(dado.group(3).strip()) else (a, b)
        jogos.append(dict({k: v for k, v in x.items() if k != "tipo"}, gm=gm, gv=gv, awd=True,
                          campo=(int(campo.group(1)), int(campo.group(2))) if campo else None,
                          vencedor=venc.group(1).strip() if venc and not dado else None))
    jogos.sort(key=lambda x: x["n"])
    return {"tabelas": tabelas, "jogos": jogos, "sem_placar": sem_placar, "sobras": sobras}


def pagina(tp: str) -> dict:
    return ler(tp, trecho(tp))


def pen(obs: str) -> tuple[int, int] | None:
    m = re.search(r"(\d+)-(\d+)\s*pen", obs or "")
    return (int(m.group(1)), int(m.group(2))) if m else None


# "Name 12, 42", "Name 29og", "Name 62pen", "Name 45+3", "Name 90+", "Name (2)", "Name (3)", "Name" (sem minuto)
_MIN = r"(\d{1,3})(?:\+(\d*))?\s*(pen|og|p)?"


def _lado(s: str) -> list[tuple[str, int | None, str]] | None:
    """Os gols de um lado; None quando há autor desconhecido ou dúvida ("?", "or", "unknown")."""
    s = s.strip().strip(";").strip()
    if not s:
        return []
    if re.search(r"(?i)\bnot known\b|\?|\bor\b|\bunknown\b", s):
        return None
    gols: list[tuple[str, int | None, str]] = []
    nome = None
    for item in (x.strip() for x in s.split(",")):
        if not item:
            continue
        item = item.replace("~", "")   # "~70": o minuto aproximado fica sem o minuto
        aprox = "~" in s and re.fullmatch(r"\d{1,3}", item)
        m = re.fullmatch(rf"([A-Za-z][A-Za-z'.\- ]*?[A-Za-z.])?\s*(?:{_MIN}|\((\d+)\)|\((og|pen)\))?", item)
        if not m or not (m.group(1) or nome):
            return None
        if m.group(1):
            nome = re.sub(r"\s+", " ", m.group(1)).strip()
            if nome.lower() in ("og", "pen", "half-time", "ht"):
                return None
        tipo = "normal"
        if m.group(4) or m.group(6):
            tp_ = (m.group(4) or m.group(6)).lower()
            tipo = "contra" if tp_ == "og" else "penalti"
        if m.group(2) and not aprox:
            gols.append((nome, int(m.group(2)) + (int(m.group(3)) if m.group(3) else 0), tipo))
        elif m.group(5):
            gols += [(nome, None, tipo)] * int(m.group(5))
        else:
            gols.append((nome, None, tipo))
    return gols


def autores(txt: str, gm: int, gv: int) -> tuple[list, list] | None:
    """"[E.B. Channa 40, 90+, Kasun Jayasuriya 63pen; Chathura Gunarathne 41pen]" -> (gols do mandante, gols do
    visitante), cada gol (nome, minuto, tipo); o gol contra fica do lado do clube que ganhou o gol, como a RSSSF lista.
    None quando o texto não fecha com o placar ou tem autor desconhecido."""
    s = txt.strip()
    s = s[1:] if s.startswith("[") else s
    s = s.split("]", 1)[0]
    s = re.sub(r"\s+", " ", s)
    if gm and gv:
        lados = s.split(";")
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


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    tp = sys.argv[1]
    if tp in TRECHO:
        partes = [("Liga", pagina(tp))]
    else:
        import parte2
        partes = [(f["fase"], ler(tp, ls)) for f, ls in parte2.trechos(tp)]
    for nome, p in partes:
        print("==", nome)
        for k, tab in enumerate(p["tabelas"]):
            for x in tab:
                print("T", k, x["grupo"], x["titulo"][:14], x["pos"], x["nome"], x["jogos"], x["v"], x["e"], x["d"],
                      x["gp"], x["gc"], x["pontos"], "|", x["obs"][:40])
        for x in p["jogos"]:
            a = autores(x["autores"], x["gm"], x["gv"]) if x["autores"] else None
            print("J", x["grupo"], x["rodada"], x["data"] or f"({x['data_txt']})", x["mandante"], x["gm"], x["gv"],
                  x["visitante"], "|", x["obs"][:60], "|", x["autores"][:60], "| OK" if a else ("| ??" if x["autores"] else ""))
        for x in p["sem_placar"]:
            print("S", x["grupo"], x["data"] or f"({x['data_txt']})", x["mandante"], x["tipo"], x["visitante"], "|", x["obs"][:60])
        for s in p["sobras"]:
            print("?", s[:110])
