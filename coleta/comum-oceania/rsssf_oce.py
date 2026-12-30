"""Leitor genérico das páginas de temporada da RSSSF (rsssf.org/tablesX/...), copiado de coleta/comum-sulamerica/rsssf_sul.py (23/11/2026; de novo em 26/11/2026, com a data no título da fase e os autores em duas linhas) para as coletas da Oceania.

As páginas são texto pré-formatado: tabelas ("1. River Plate  34 20 8 6 60-30 48"), cabeçalhos de rodada
("Round 1 [Apr 2]:"), datas ("[Apr 5, Sun]") e jogos ("Atlanta   3-3  San Lorenzo  [at Boca Juniors]"), às vezes
com os autores dos gols na linha seguinte ("[Stagnaro, Soria; Gaslini]"). Cada país e cada época escreve de um jeito;
o leitor aceita as variações vistas e devolve, para um trecho da página:

- jogos: [Jogo] na ordem da página, com rodada, data, local, nota, autores e o título de seção em vigor;
- tabelas: [Tabela] com as linhas publicadas e o título de seção em vigor.

Uso como biblioteca:
    texto = rsssf_oce.texto(caminho)                 # página -> texto puro (linhas)
    jogos, tabelas = rsssf_oce.ler(linhas, ano_ini, ano_fim, fases=[(regex, nome), ...])
"""
from __future__ import annotations

import html
import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

MESES = {"jan": 1, "feb": 2, "fev": 2, "mar": 3, "apr": 4, "abr": 4, "may": 5, "mai": 5, "jun": 6, "jul": 7, "aug": 8, "ago": 8,
         "sep": 9, "set": 9, "sept": 9, "oct": 10, "out": 10, "nov": 11, "dec": 12, "dic": 12, "dez": 12, "ene": 1, "enero": 1}


def texto(caminho: Path) -> list[str]:
    """Página da RSSSF -> linhas de texto puro (tabulações viram espaços, com paradas de 8)."""
    b = caminho.read_bytes()
    try:
        t = b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("cp1252", "ignore")
    t = re.sub(r"<br\s*/?>", "\n", t, flags=re.I)
    t = re.sub(r"</?(p|h\d|tr|div)\b[^>]*>", "\n", t, flags=re.I)
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\xa0", " ").replace("\r", "")
    return [l.expandtabs(8).rstrip() for l in t.split("\n")]


def chave(nome: str) -> str:
    """Nome sem acento, minúsculo, só letras e números separados por um espaço."""
    s = unicodedata.normalize("NFKD", nome or "").encode("ascii", "ignore").decode().lower()
    s = s.replace("'", "").replace("’", "").replace("´", "")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


# jogos sem placar com vencedor: W.O. ("wo_m"/"wo_v") e vitória sem placar conhecido ("vit_m"/"vit_v"; no pacote fica o próprio
# código, e o W.O. vira "wo"); o último caractere diz quem venceu ("m" = mandante)
COM_VENCEDOR = ("wo_m", "wo_v", "vit_m", "vit_v")
VITORIA = ("vit_m", "vit_v")


def formato_incompleto(formato: str) -> str:
    """"grupos e mata-mata (jogos incompletos: só a final)" -> "jogos incompletos (só a final): grupos e mata-mata". O painel só
    marca a edição como incompleta com o formato que COMEÇA por "jogos incompletos" (plano de coleta, "Fonte fraca"; revisão de
    23/12, TUV1-001 e KIR1-005)."""
    m = re.fullmatch(r"(.*?)\s*\(jogos incompletos(?::\s*(.*))?\)", formato or "")
    if not m:
        return formato
    return "jogos incompletos" + (f" ({m.group(2)})" if m.group(2) else "") + (f": {m.group(1)}" if m.group(1) else "")


@dataclass
class Jogo:
    linha: int                 # índice da linha na página (ordem)
    mandante: str
    visitante: str
    gm: int | None
    gv: int | None
    rodada: int | None = None
    data: str | None = None    # AAAA-MM-DD
    secao: str = ""            # título de seção em vigor (texto)
    fase: str = ""             # fase reconhecida pelos padrões passados a ler()
    grupo: str = ""            # "A", "B", "1"... pelos títulos "Group A", "Zona 1"; "Interzonal" nos jogos entre grupos
    especial: str = ""         # wo_m/wo_v (W.O.), vit_m/vit_v (vitória sem placar), awd (tribunal), n/p, abd, anulado
    nota: str = ""             # texto entre colchetes ou depois do placar
    local: str | None = None   # "at Boca Juniors"
    gols_texto: str = ""       # autores como a página escreve
    pen_m: int | None = None
    pen_v: int | None = None
    prorrogacao: bool = False
    texto: str = ""            # a linha original
    gm_of: int | None = None   # placar oficial quando difere do jogado (tribunal: "Awarded 2-0", "won the points (0-1)")
    gv_of: int | None = None
    nota_aberta: bool = False  # "[awarded 0-3; originally 3-1, Auckland fielded" sem o "]": a nota continua nas linhas de baixo


@dataclass
class Tabela:
    linha: int
    secao: str
    fase: str
    linhas: list[dict] = field(default_factory=list)
    grupo: str = ""   # {pos, nome, cidade, j, v, e, d, gp, gc, pts, obs}


# ------------------------------------------------------------------------------------------------ padrões

_PLACAR = r"(?P<gm>\d{1,2})\s*[-:]\s*(?P<gv>\d{1,2})"
_ESPECIAL = r"(?P<esp>wp\s*[-:]\s*[l1]p|[l1]p\s*[-:]\s*wp|lw\s*[-:]\s*wp|wp\s*[-:]\s*lw|void|frib|w\s*[-:]\s*l|l\s*[-:]\s*w|\+\s*[-:]\s*-|-\s*[-:]\s*\+|w/o|wbd|lbd|awd\.?|n/p|abd\.?|susp\.?|ann\.?|canc\.?|p\s*[-:]\s*p|\?\s*[-:]\s*\?)"
# "Atlanta   3-3  San Lorenzo  [at Boca]"; "Racing Club 1:1 Belgrano"; "Estudiantes  wp-lp  Reformer"
_JOGO = re.compile(rf"^(?P<a>\S.*?)(?:\s+|(?<=\)))(?:(?P<wl1>(?-i:wp|lp))\s+(?=\d))?(?:\[(?P<pk_m>\d{{1,2}})\]\s*)?(?:{_PLACAR}|{_ESPECIAL})(?:\s*\[(?P<pk_v>\d{{1,2}})\])?(?:\s+(?P<wl2>(?-i:wp|lp))\b)?(?P<x>\s*\(?(?:aet|a\.e\.t\.|et|pror\.?)\)?(?:\s*,?\s*(?:PK|pen\.?)\s*\d{{1,2}}\s*[-:]\s*\d{{1,2}})?)?(?:\s+awd\.?\s+(?P<awd_m>\d{{1,2}})\s*[-:]\s*(?P<awd_v>\d{{1,2}}))?(?:\s+(?P<b>\S.*?))?\s*$", re.I)
_JOGO_FIM = re.compile(r"^(?P<a>[^\d\s\[(].*?)\s{2,}(?:v\s+)?(?P<b>[^\d\s\[(].*?)\s+"
                       r"(?P<p>\d{1,2}\s*[-:]\s*\d{1,2}(?:\s*\(?(?:aet|a\.e\.t\.)\)?)?|(?:w/o|awd\.?|n/p|abd\.?|susp\.?|canc\.?))"
                       r"(?P<resto>\s+[\[(].*)?\s*$", re.I)
# nome que começa por número só com data ("9 de Octubre", "3 de Febrero", "12 de Octubre")
_LINHA_TAB = re.compile(r"^\s*(?:(?P<pos>\d{1,3})\s*[\.\)]\s*|(?P<sp>\s*))(?P<nome>(?:\d{1,2} de [A-Z]|[^\d\s\[\(\-=])[^\[]*?)\s+"
                        r"(?P<nums>\d{1,3}(?:\s*[-:]?\s*\d{1,3}){5,16})(?P<resto>\s*(?:\D.*)?)$")


def linha_tabela(l: str) -> dict | None:
    """Linha de tabela -> {pos, nome, j, v, e, d, gp, gc, pts, obs}. Aceita 7 números (J V E D GP GC P),
    8 (com saldo antes dos pontos) e 13 (com campanha em casa e fora). Confere V+E+D = J."""
    m = _LINHA_TAB.match(l)
    if not m:
        return None
    n = [int(x) for x in re.findall(r"\d+", m.group("nums"))]
    if len(n) == 7:
        j, v, e, d, gp, gc, pts = n
    elif len(n) == 8 and n[6] == n[4] - n[5]:
        j, v, e, d, gp, gc, _, pts = n
    elif len(n) == 8 and n[1] + n[2] + n[3] == n[0]:
        j, v, e, d, gp, gc, pts = n[:7]   # coluna extra depois dos pontos (média, pontos de promédio)
    elif len(n) == 13 and n[4] + n[7] == n[1]:
        j, v, e, d, gp, gc, pts = n[0], n[1], n[2], n[3], n[10], n[11], n[12]
    else:
        return None
    if v + e + d != j:
        return None
    nome = re.sub(r"\s+", " ", m.group("nome")).strip(" .")
    sigla = re.fullmatch(r"(?:[A-Z]\.){3,}[A-Z]?", nome + ".")   # "C.U.R.C.C."
    # cabeçalho ("No Team", "Team  P W D L", "Pos"); "Team Wellington" e "Team Otago" (NZ) são clubes
    if (not re.search(r"[A-Za-zÀ-ÿ]{2}", nome) and not sigla) or re.match(r"^(no|pos)\b|^team$|^team\s+(name|p|pld)\b", nome, re.I):
        return None
    resto = (m.group("resto") or "").strip()
    cidade = mc.group(1) if (mc := re.search(r"\(([^)]+)\)", resto)) else None
    return {"pos": int(m.group("pos")) if m.group("pos") else None, "nome": nome, "cidade": cidade, "j": j, "v": v, "e": e, "d": d,
            "gp": gp, "gc": gc, "pts": pts, "obs": resto}


_RODADA = re.compile(r"^\s*(?:(?:Round|Fecha|Matchday|Jornada|Rodada|Date)\s*(?P<n1>\d{1,2})\b|(?P<n2>\d{1,2})\s*(?:st|nd|rd|th|º|°|ª)?\.?\s*(?:Round|Fecha|Jornada)\b)(?P<resto>.*)$", re.I)
_DATA = re.compile(r"(?P<d1>\d{1,2})\s*(?:de\s+)?(?P<m1>[A-Za-z]{3,5})\.?(?:\s+(?P<a1>\d{4}))?|(?P<m2>[A-Za-z]{3,5})\.?\s*(?P<d2>\d{1,2})(?:\s*,\s*(?P<a2>\d{4}))?|(?P<d3>\d{1,2})[/.](?P<m3>\d{1,2})(?:[/.](?P<a3>\d{2,4}))?")


def _mes(s: str) -> int | None:
    s = s.lower().rstrip(".")
    return MESES.get(s) or MESES.get(s[:3]) if s[:3] in MESES or s in MESES else None


def achar_data(s: str) -> tuple[int, int, int | None] | None:
    """(mês, dia, ano ou None) do primeiro trecho de data em s: "Apr 5", "5 Apr", "[May 3. Sun]", "5/4"."""
    for m in _DATA.finditer(s):
        if m.group("m1") and _mes(m.group("m1")):
            return _mes(m.group("m1")), int(m.group("d1")), int(m.group("a1")) if m.group("a1") else None
        if m.group("m2") and _mes(m.group("m2")):
            return _mes(m.group("m2")), int(m.group("d2")), int(m.group("a2")) if m.group("a2") else None
        if m.group("m3") and 1 <= int(m.group("m3")) <= 12 and 1 <= int(m.group("d3")) <= 31:
            a = m.group("a3")
            return int(m.group("m3")), int(m.group("d3")), (int(a) + (1900 if int(a) > 30 else 2000) if a and len(a) == 2 else int(a) if a else None)
    return None


# "[Dec 23]", "[Dec 23, 1997]", "[23 Dec]", "[Jul 29, Estadio Centenario]" num título (só mês e dia no começo do colchete)
_DATA_TITULO = re.compile(r"\[\s*((?:[A-Za-z]{3,9}\.?\s+\d{1,2}|\d{1,2}\s+[A-Za-z]{3,9}\.?)(?:,?\s*\d{4})?)\s*(?:[,;][^\]]*)?\]")


def _linha_de_data(l: str) -> bool:
    """Linha que é só data: "[Apr 5, Sun]", "Apr 5", "(5/4)", "Sunday, April 5"; também a data aproximada "[May 18?]"
    (revisão de 03/12, FIJ1-002: antes o "?" sobrava e o jogo de baixo herdava a data do anterior)."""
    s = l.strip().strip("[]():").strip().rstrip("?").strip()
    if not s or len(s) > 40:
        return False
    if re.search(r"[A-Za-z]\.?\s+\d{1,2}\s*[-–/&,]\s*\d{1,2}\b", s) or intervalo(s):
        # intervalo ("[May 13-17]", "[May 7/8]", "[Apr 25,26]", "[Jun 30/Jul 1]"): vai para _data_com_texto, sem data (D-228;
        # RC5-167, RC5-210; o que atravessa o mês desde 26/12/2026)
        return False
    if not achar_data(s):
        return False
    if re.search(r"\d\s*-\s*\d{1,2}\s+\S", s) and _jogo(l):
        return False   # jogo entre clubes com nome de data: "3 de Febrero  2-0  12 de Octubre"
    resto = re.sub(r"\b(mon|tue|wed|thu|fri|sat|sun)[a-z]*\.?|\b\d{1,4}\b|[,\./\-]|\b(de|of)\b", " ", s, flags=re.I)
    resto = re.sub(r"\b(" + "|".join(MESES) + r")[a-z]*\.?", " ", resto, flags=re.I)
    return not resto.strip()


_MES_DIA = r"(?:[A-Za-z]{3,9}\.?\s+\d{1,2}|\d{1,2}\s+[A-Za-z]{3,9}\.?)"


def _intervalo(s: str) -> tuple[tuple[int, int, None], str] | None:
    """"Nov 1-2", "May 13-17", "Sep 8-10?", "May 7/8", "Apr 25,26" -> ((mês, 1º dia, None), "data entre 13 e 17/05 (a
    página dá só o intervalo)"). O jogo fica sem data (D-228 do Guilherme, 25/12/2026: a regra de todas as coletas); o 1º dia
    só serve para acompanhar o ano da página (revisão de 24/12/2026, RC5-167; de 25/12, RC5-210).

    Revisão de 26/12/2026 (RC5-209, RC5-210, RC5-225): também mais de dois dias ("Jul 6/7/8": do 1º ao último) e o intervalo
    que atravessa o mês ("Jun 28-Jul 5", "Jan 31- Feb 1", "Sep 30, Oct 1", "Jun 30/Jul 1" -> "data entre 28/06 e 05/07").

    Revisão de 29/12/2026 (RC5-385, RC5-386): também "or" e "to" e o texto por extenso ("Apr 15 or 16", "Played May 17 to
    May 19", "between Sep 18 and Oct 4"); antes o "or" virava a nota "data: 15 ou 16/04 (RSSSF)", fora da D-228."""
    s = re.sub(r"^(?:played\s+)?(?:between\s+)?", "", s.strip(), flags=re.I)
    sep = r"\s*(?:[-–/&,]|\band\b|\bor\b|\bto\b)\s*"
    mi = re.fullmatch(r"([A-Za-z]{3,9})\.?\s+(\d{1,2})((?:" + sep + r"\d{1,2})+)\s*\??", s)
    if mi and _mes(mi.group(1)):
        dias = [int(mi.group(2))] + [int(x) for x in re.findall(r"\d{1,2}", mi.group(3))]
        if all(a < b for a, b in zip(dias, dias[1:])) and dias[-1] <= 31:
            mes = _mes(mi.group(1))
            return (mes, dias[0], None), f"data entre {dias[0]} e {dias[-1]}/{mes:02d} (a página dá só o intervalo)"
        return None
    mi = re.fullmatch(r"([A-Za-z]{3,9})\.?\s+(\d{1,2})" + sep + r"([A-Za-z]{3,9})\.?\s+(\d{1,2})\s*\??", s)
    if mi and (m1 := _mes(mi.group(1))) and m1 == _mes(mi.group(3)) and int(mi.group(2)) < int(mi.group(4)) <= 31:
        d1, d2 = int(mi.group(2)), int(mi.group(4))   # o mês repetido: "May 17 to May 19"
        return (m1, d1, None), f"data entre {d1} e {d2}/{m1:02d} (a página dá só o intervalo)"
    if mi and (m1 := _mes(mi.group(1))) and (m2 := _mes(mi.group(3))) and m2 == m1 % 12 + 1 and \
            int(mi.group(2)) <= 31 and int(mi.group(4)) <= 31:
        d1, d2 = int(mi.group(2)), int(mi.group(4))
        return (m1, d1, None), f"data entre {d1:02d}/{m1:02d} e {d2:02d}/{m2:02d} (a página dá só o intervalo)"
    return None


# o dia marcado como incerto na página ("[May 18?]"): fica o dia, com a nota da D-246 (revisão de 30/12/2026: antes
# "data aproximada (RSSSF)"); NOTA_INCERTA acha as duas formas (a do dia e a do intervalo, com o texto da página)
NOTA_INCERTA = r"data incerta \(a página: (?:\d{2}/\d{2}\?|\"[^\"]*\")\)"


def nota_incerta(data: str | None) -> str:
    return f"data incerta (a página: {data[8:10]}/{data[5:7]}?)" if data else "data incerta"


def intervalo(s: str) -> tuple[tuple[int, int, None], str] | None:
    """_intervalo(); com o "?" da página ("Mar 2,3?", "between Jan 24 and Feb 21?"), também a nota da D-246: "data entre 2 e
    3/03 (a página dá só o intervalo); data incerta (a página: "Mar 2,3?")" (revisão de 29/12/2026, RC5-425)."""
    iv = _intervalo(s)
    if iv and s.strip().endswith("?"):
        return iv[0], iv[1] + f'; data incerta (a página: "{s.strip()}")'
    return iv


_INTERV_INICIO = re.compile(r"^(?:played\s+)?(?:between\s+)?[A-Za-z]{3,9}\.?\s+\d{1,2}"
                            r"(?:\s*(?:[-–/&,]|\band\b|\bor\b|\bto\b)\s*(?:[A-Za-z]{3,9}\.?\s+)?\d{1,2}\b)+\s*\??", re.I)


def intervalo_colchete(s: str) -> tuple[tuple[int, int, None], str] | None:
    """O intervalo no começo de um colchete da linha ("1/8 Final [Sep 4,5]", "[Apr 19-21?]", "[May 24-28, Govind Park]")
    -> o mesmo que intervalo(); para os leitores próprios das copas (revisão de 26/12/2026, RC5-226)."""
    for dentro in re.findall(r"\[([^\[\]]+)\]", s):
        if (m := _INTERV_INICIO.match(dentro.strip())) and (iv := intervalo(m.group(0))):
            return iv
    return None


def data_ogol(j, d_ogol: str | None) -> None:
    """A data do ogol no jogo da RSSSF sem data (mesmo mando e placar; quem chama já casou). Se a RSSSF dá só o intervalo
    (a nota "data entre ... (a página dá só o intervalo)", D-228), vale a do ogol só dentro do intervalo, com a nota da
    D-245, "data entre ... (a página dá só o intervalo; dia do ogol)"; fora dele, o jogo fica sem data e a do ogol vai para a nota (revisão de
    26/12/2026, RC5-210: sol-1 2019/20 "[Nov 2,3]" e o ogol 16/10)."""
    if j.data or not d_ogol or d_ogol[:4] == "0000":
        return
    nota = j.nota or ""
    mi = re.search(r"data entre (\d{1,2})(?:/(\d{2}))? e (\d{1,2})/(\d{2}) \(a página dá só o intervalo\)", nota)
    if not mi:
        j.data = d_ogol
        return
    a = int(d_ogol[:4])
    m2, d2 = int(mi.group(4)), int(mi.group(3))
    m1, d1 = (int(mi.group(2)), int(mi.group(1))) if mi.group(2) else (m2, int(mi.group(1)))
    ini = f"{a - (1 if m1 > m2 and int(d_ogol[5:7]) == m2 else 0)}-{m1:02d}-{d1:02d}"
    fim = f"{a + (1 if m1 > m2 and int(d_ogol[5:7]) == m1 else 0)}-{m2:02d}-{d2:02d}"
    if ini <= d_ogol <= fim:
        j.data = d_ogol
        # o texto da D-245: "data entre ... (a página dá só o intervalo; dia do ogol)" (revisão de 29/12/2026)
        j.nota = nota.replace(mi.group(0), mi.group(0).replace("(a página dá só o intervalo)", "(a página dá só o intervalo; dia do ogol)"))
    else:
        j.nota = nota.replace(mi.group(0), mi.group(0) + f"; o ogol dá {d_ogol[8:10]}/{d_ogol[5:7]}/{d_ogol[:4]}, fora do intervalo")


def _data_com_texto(s: str) -> tuple[str, tuple[int, int, int | None] | None, str, str] | None:
    """Linha de data entre colchetes que _linha_de_data não aceita (revisão de 03/12, RC5-047 e RC5-048) ->
    (tipo, data, nota, continuação):
    - "data": "[Jun 8, replay]", "[Feb 15 - postponed from Feb 1]", "[Sep 22? (postponed from Sep 11)]": vale a data
      ("?" logo depois do dia = aproximada, tipo "aprox"); o texto vai para a nota do jogo de baixo;
    - "zera": "[May ?]", "[Oct/Nov ?]", "[date unknown, ...]", "[tba]", "[postponed from Jun 7]": o jogo
      de baixo fica sem data, com a nota;
    - "intervalo": "[Apr 9-11]", "[Nov 15 or 16]" (D-228): sem data, com o intervalo na nota;
    - "[Feb 26]          unplayable pitch]": a data, e o resto é a continuação da nota do jogo de cima."""
    s = s.strip()
    if not s.startswith("["):
        return None
    m = re.match(r"^\[([^\]]+)\]\s{2,}(\S.*?)\]?\s*$", s)   # o "]" do fim pode faltar: a nota de cima segue na linha de baixo
    if m and "[" not in m.group(2) and _linha_de_data("[" + m.group(1) + "]") and (md := achar_data(m.group(1))):
        return ("aprox" if m.group(1).strip().endswith("?") else "data"), md, "", m.group(2).strip() + ("]" if s.endswith("]") else "")
    if not s.endswith("]") or s.count("[") != 1:
        return None
    dentro = s[1:-1].strip()
    # sem data: "[date?]", "[dates?]", "[date ?]", "[dates unknown]", só o mês ("[Jan]", "[Apr]"): o jogo de baixo fica sem
    # data, com a nota (revisão de 23/12, RC5-138: antes herdava a data de cima e o texto ia para os autores do jogo de cima)
    if re.fullmatch(r"dates?\s*\??|dates?\s+unknown|\?", dentro, re.I) or (re.fullmatch(r"[A-Za-z]{3,9}\.?", dentro) and _mes(dentro)):
        return "zera", None, f"data desconhecida (RSSSF: \"{dentro}\")", ""
    # "[early May]", "[mid Jun]", "[late Oct]", "[end of Aug]": sem data, com a nota (revisão de 24/12/2026, RC5-167)
    if (mp := re.fullmatch(r"(?:early|mid|late|end of|beginning of|start of)[\s-]+([A-Za-z]{3,9})\.?", dentro, re.I)) and \
            _mes(mp.group(1)):
        return "zera", None, f"data desconhecida (RSSSF: \"{dentro}\")", ""
    # intervalo: "[Apr 9-11]", "[Nov 1-2]", "[May 7/8]": sem data, com o intervalo na nota (D-228; RC5-167, RC5-210, TAHC-001)
    if (mi := intervalo(dentro)):
        return "intervalo", mi[0], mi[1], ""
    # "[date unknown, between Sep 18 and Oct 4]": o intervalo por extenso (revisão de 29/12/2026, RC5-386)
    if (mb := re.search(r"\bbetween\s+\S.*$", dentro, re.I)) and (mi := intervalo(mb.group(0))):
        return "intervalo", mi[0], mi[1], ""
    if (re.fullmatch(r"[A-Za-z]{3,9}(?:/[A-Za-z]{3,9})?\s*\?", dentro) and _mes(dentro.split("/")[0].rstrip(" ?"))) or \
            re.match(r"(date unknown|tba\b|postponed from)", dentro, re.I):
        return "zera", None, f"data desconhecida (RSSSF: \"{dentro}\")", ""
    m = re.fullmatch(r"(" + _MES_DIA + r"(?:,?\s*\d{4})?)(\?)?\s*(?:[,;]|\s[-–]|\()\s*(.+?)\)?", dentro)
    palavras = re.sub(r"\b(" + "|".join(MESES) + r"|mon|tue|wed|thu|fri|sat|sun)[a-z]*\.?|[\d\W_]", " ", m.group(3) if m else "",
                      flags=re.I)
    if m and (md := achar_data(m.group(1))) and re.search(r"[A-Za-z]{3}", palavras):   # texto de verdade, não outra data
        return ("aprox" if m.group(2) else "data"), md, m.group(3).strip(), ""
    return None


_GRUPO = re.compile(r"^\s*(?:\d\.\d\.\s*)?(?:Table\s*[-–]?\s*)?(?:(?P<inter>Inter\s*-?\s*(?:group|zonal|zone)s?\b.*|Group [A-Z] vs\.? Group [A-Z].*|Interzonal.*)"
                    r"|(?:Group|Grupo|Zona|Zone|Serie)\s+(?P<g>[A-Z0-9]{1,2}|Even|Odd|Par|Impar|Norte|Sur|North|South)\b[^:\[]{0,25}?)\s*:?\s*$", re.I)
_NOTA_FIM = re.compile(r"\s*(\[[^\]]*\]?|\((?!\s*\d+\s*-\s*\d+\s*pen)[^)]*\)\s*$)\s*$")


def _limpa_nome(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip(" .;,*#")).strip()


def _separa_b(b: str) -> tuple[str, str, str | None]:
    """Lado direito do jogo -> (visitante, nota, local). Corta notas entre colchetes, "at X" e colunas extras."""
    nota, local = "", None
    m = re.search(r"\[(.*?)\]?\s*$", b)
    if m and "[" in b:
        nota = m.group(1)
        b = b[:b.index("[")]
    partes = re.split(r"\s{2,}", b.strip())
    b = partes[0]
    extra = " ".join(partes[1:]).strip()
    m = re.search(r"\s+(?:at|en|played at)\s+(.+)$", b)
    if m:
        local, b = m.group(1).strip(), b[:m.start()]
    if extra:
        if re.match(r"^(at|en|played at)\s+", extra, re.I):
            local = re.sub(r"^(at|en|played at)\s+", "", extra, flags=re.I)
        else:
            nota = (nota + " " + extra).strip()
    if nota and (lm := re.match(r"^\s*(?:played )?at\s+(.+?)\s*$", nota, re.I)):
        local = local or lm.group(1)
    return _limpa_nome(b), nota.strip(), local


def _penaltis(txt: str) -> tuple[int | None, int | None]:
    m = re.search(r"(\d{1,2})\s*[-:]\s*(\d{1,2})\s*(?:on\s+)?(?:pen|pk|p\.|penalties|penales)", txt, re.I) or \
        re.search(r"(?:pen|penalties|penales|pk)\.?\s*:?\s*(\d{1,2})\s*[-:]\s*(\d{1,2})", txt, re.I)
    return (int(m.group(1)), int(m.group(2))) if m else (None, None)


def _jogo(l: str) -> dict | None:
    s = l.strip()
    if not s or s[0] in ".([" or re.match(r"^(nb|note|notes|obs|n\.b\.)\b", s, re.I):
        return None
    if linha_tabela(l):
        return None
    r = _jogo_base(s)
    if r is None and (mf := _JOGO_FIM.match(s)):
        # placar no fim ("Basanez   Rampla Juniors   2-5", "Penarol   v Liverpool   2-0"): volta ao formato de sempre
        r = _jogo_base(f"{mf.group('a')}  {mf.group('p')}  {mf.group('b')}{mf.group('resto') or ''}")
    return r


def _jogo_base(s: str) -> dict | None:
    m = _JOGO.match(s)
    if not m or not m.group("b"):
        return None
    a = m.group("a")
    # data no começo da linha: "Apr 2  Atlanta 3-3 ..." ou "02.04  Atlanta"
    data = None
    md = re.match(r"^\[?((?:[A-Za-z]{3}\s+\d{1,2}|\d{1,2}\s+[A-Za-z]{3}|\d{1,2}[/.]\d{1,2})(?:,?\s+\d{4})?)\]?\s{1,}(.+)$", a)
    if md and achar_data(md.group(1)) and len(md.group(2)) > 2:
        data, a = achar_data(md.group(1)), md.group(2)
    a = _limpa_nome(re.split(r"\s{2,}", a.strip())[-1] if re.search(r"\s{2,}", a.strip()) else a)
    b, nota, local = _separa_b(m.group("b"))
    if a.endswith(":") or "'" in a[-4:]:
        return None   # "Goal: 0-1 58' Kempes."
    if "," in a or re.match(r"^(then|and|but|the match|match)\b", a, re.I) or a[:1].islower():
        return None
    sigla = lambda x: re.fullmatch(r"(?:[A-Z]\.){2,}[A-Z]?\.?", x.strip())   # "U.T.C.", "A.D.T"
    if not a or not b or len(a) > 60 or len(b) > 90 or not (re.search(r"[A-Za-zÀ-ÿ]{2}", a) or sigla(a)) or \
            not (re.search(r"[A-Za-zÀ-ÿ]{2}", b) or sigla(b)):
        return None
    if re.match(r"^(round|fecha|matchday|jornada|group|zona|zone|grupo|first|second|final|semi|quarter)\b", a, re.I) and not m.group("gm"):
        return None
    esp = (m.group("esp") or "").lower().replace(" ", "")
    gm = int(m.group("gm")) if m.group("gm") else None
    gv = int(m.group("gv")) if m.group("gv") else None
    especial = ""
    if esp:
        esp = esp.replace("1p", "lp")   # "wp-1p": erro de digitação da página
        if esp.startswith("fri"):
            return None   # amistoso citado na página
        if esp == "void":
            especial = "anulado"
        elif esp in ("w-l", "w:l", "l-w", "l:w"):
            # vitória sem placar conhecido ("w-l"; os importadores trocam "A bt B" por "A w-l B"): jogo disputado, não W.O.
            # (revisão de 23/12, TAHC-004, NCL2-003 e outros: um código próprio, "vit_m"/"vit_v", com o vencedor no código)
            especial, gm, gv = ("vit_m" if esp[0] == "w" else "vit_v"), None, None
        elif esp in ("wp-lp", "wp:lp", "+-", "+:-", "wp-lw", "wp:lw", "w/o", "wbd"):
            # pontos dados ao mandante; "A w/o B" e "A wbd B" (won by default) = W.O. a favor do A, o da esquerda (revisão de
            # 23/12, KIR1-001 e NZLC-003: antes o "w/o" virava "awd" sem vencedor, e a classificação dava derrota aos dois)
            especial, gm, gv = "wo_m", None, None
        elif esp in ("lp-wp", "lp:wp", "-+", "-:+", "lw-wp", "lw:wp", "lbd"):   # "A lbd B": A perdeu por W.O.
            especial, gm, gv = "wo_v", None, None
        elif esp.startswith(("abd", "susp")):
            especial = "abd"
        elif esp.startswith(("ann", "canc", "n/p", "p-p", "p:p", "?")):
            especial = "n/p"
        else:
            especial = "awd"
    if m.group("awd_m"):   # "San Lorenzo (MdP)   1-2 awd 1-0   Boca Juniors": placar do tribunal ao lado
        nota = (nota + f" awarded {m.group('awd_m')}-{m.group('awd_v')}").strip()
    if m.group("wl1") or m.group("wl2"):   # "Newell's lp 1:1 wp Huracán": placar em campo, pontos dados pelo tribunal
        especial = "wo_m" if (m.group("wl1") or "").lower() == "wp" or (m.group("wl2") or "").lower() == "lp" else "wo_v"
    resto = (m.group("x") or "") + " " + nota
    pm, pv = _penaltis(resto)
    if m.group("pk_m") and m.group("pk_v"):   # "Boca [4] 0- 0 [2] Lanús ... pso": pênaltis entre colchetes
        pm, pv = int(m.group("pk_m")), int(m.group("pk_v"))
        nota = re.sub(r"^pso,?\s*", "", nota)
    if re.search(r"\bannul", nota, re.I):
        especial = "anulado" if not especial or esp == "w/o" else especial
    rb = m.group("b")
    aberta = "[" in rb and "]" not in rb[rb.rindex("["):]
    return {"a": a, "b": b, "gm": gm, "gv": gv, "especial": especial, "nota": nota, "local": local, "data": data, "aberta": aberta,
            "prorrogacao": bool(m.group("x")) or bool(re.search(r"\baet\b|a\.e\.t|extra time", nota, re.I)), "pen_m": pm, "pen_v": pv}


def _autores(l: str) -> str | None:
    """Linha de autores logo abaixo do jogo: "  [Stagnaro, Soria; Gaslini]" ou "  Stagnaro 10, Soria 30; Gaslini 50"."""
    s = l.strip()
    if s.startswith("[") and re.search(r"[A-Za-zÀ-ÿ]{2}", s) and not _linha_de_data(s):
        return s.strip("[] ")
    return None


def _continuacao(linhas: list[str], i: int) -> list[str]:
    """Linhas de baixo que continuam os autores abertos na linha i ("[A 9, B 68;" e "   C 87]"), até a que fecha o colchete
    (no máximo 3). Para em linha vazia, de jogo ou que abre outro colchete; sem o "]", não junta nada (podia ser escalação)."""
    extra = []
    for k in range(i + 1, min(i + 4, len(linhas))):
        t = linhas[k].strip()
        if not t or t.startswith("[") or _jogo(linhas[k]):
            return []
        extra.append(t)
        if "]" in t:
            return extra
    return []


def _duas_colunas(linhas: list[str]) -> list[str]:
    """Nota aberta na linha do jogo que continua à direita dos autores, nas linhas de baixo (revisão de 24/12/2026, RC5-139):
        "Nasinu        awd Labasa                [awarded 2-0; originally 1-2,"
        "  [Aldrine Kilua 1-0;                    Labasa fielded improperly"
        "   Salesi Ravusua 1-2]                   Rajnesh Kumar Junior]"
    O pedaço da direita (na coluna da nota) volta para a linha do jogo, que fica com a nota inteira; a da esquerda fica só com
    os autores. Só quando a nota fecha nessas linhas e ao menos uma delas tem autores à esquerda."""
    for i, l in enumerate(linhas):
        if "[" not in l or "]" in l[l.rindex("["):] or not _jogo(l):
            continue
        col = l.rindex("[")
        direita, mudar, fechou = [], {}, False
        for k in range(i + 1, min(i + 5, len(linhas))):
            t = linhas[k]
            if not t.strip() or _jogo(t):
                break
            m = re.match(r"^(.*\S)\s{3,}(\S[^\[]*)$", t)   # o último bloco de espaços separa as colunas
            if not m or m.start(2) < col - 6:
                break
            direita.append(m.group(2).strip())
            mudar[k] = m.group(1).rstrip()
            if "]" in m.group(2):
                fechou = True
                break
        if fechou:
            linhas[i] = l.rstrip() + " " + " ".join(direita)
            for k, t in mudar.items():
                linhas[k] = t
    return linhas


def ler(linhas: list[str], ano_ini: int, ano_fim: int | None = None, fases: list[tuple[str, str]] | None = None,
        ignorar: list[str] | None = None) -> tuple[list[Jogo], list[Tabela]]:
    """Jogos e tabelas de um trecho de página. fases: [(regex do título, nome da fase)]: um título que casa muda a
    fase dos jogos seguintes. ignorar: regex de linhas que não são jogo (ex.: amistosos citados no texto)."""
    ano_fim = ano_fim or ano_ini
    jogos: list[Jogo] = []
    tabelas: list[Tabela] = []
    secao, fase, grupo = "", "", ""
    rodada: int | None = None
    data: str | None = None
    data_obs = ""   # nota dos jogos sem data própria: "data incerta (a página: 18/05?)" ("[May 18?]") ou a data desconhecida
    nota_uma = ""   # texto da linha de data ("[Jun 8, replay]"): só para o primeiro jogo de baixo
    ano = ano_ini
    ultimo_mes: int | None = None
    tab: Tabela | None = None
    ult_jogo: Jogo | None = None
    ult_l = -10
    aberta: Jogo | None = None   # jogo com a nota aberta ("[..." sem "]"): o texto da direita das linhas de baixo continua a nota

    def continua(txt: str) -> None:
        """Junta txt à nota aberta (até o "]"); revisão de 23/12, RC5-139 (antes virava a nota do jogo de baixo ou os autores)."""
        nonlocal aberta
        fecha = "]" in txt
        aberta.nota = (aberta.nota + " " + txt.split("]")[0].strip()).strip()
        aberta.nota_aberta = not fecha
        if fecha:
            if id(aberta) in pend:   # a nota da data, depois do fim da nota do jogo
                aberta.nota = (aberta.nota + "; " + pend.pop(id(aberta))).strip("; ")
            aberta = None

    def fixa_data(md: tuple[int, int, int | None]) -> str | None:
        nonlocal ano, ultimo_mes
        mes, dia, a = md
        if a:
            ano = a
        elif ultimo_mes is not None and ultimo_mes >= 10 and mes <= 3 and ano < ano_fim:
            ano += 1   # virada de ano (dezembro -> janeiro), nunca além de ano_fim (revisão de 03/12, aviso do JAM1-006)
        elif ultimo_mes is None and ano_fim > ano_ini and mes <= 6 and not a:
            ano = ano_fim   # temporada que cruza o ano e começa a página já no ano seguinte
        ultimo_mes = mes
        try:
            return f"{ano:04d}-{mes:02d}-{dia:02d}" if 1 <= dia <= 31 else None
        except ValueError:
            return None

    linhas = _duas_colunas(list(linhas))
    pend: dict[int, str] = {}   # nota da data de um jogo com a nota aberta: entra depois do fim da nota (RC5-139)
    pular: set[int] = set()   # linhas de continuação dos autores, já juntadas à linha de cima
    for i, l in enumerate(linhas):
        if aberta is not None and i - aberta.linha > 4:
            aberta = None   # a nota não fechou: não procura mais longe
        if i in pular:
            continue
        s = l.strip()
        if not s:
            tab = None
            continue
        if ignorar and any(re.search(p, s, re.I) for p in ignorar):
            continue
        if (mk := re.match(r"^(\[\*+\])\s+(\S.*)$", s)) and (alvo := next((j for j in reversed(jogos) if mk.group(1) in j.texto), None)):
            # "[*] Game replayed as the ref was unaware...": a nota de rodapé vai para o jogo marcado com "[*]", com as linhas de
            # baixo até a linha vazia (revisão de 24/12/2026, RC5-139: antes ia para o jogo de cima)
            txt = mk.group(2)
            for k in range(i + 1, min(i + 4, len(linhas))):
                t = linhas[k].strip()
                if not t or t.startswith("[") or _jogo(linhas[k]):
                    break
                txt += " " + t
                pular.add(k)
            alvo.nota = "; ".join(x for x in (re.sub(r"^\*+\]?\s*\[?|^\[\*+\]\s*", "", alvo.nota).strip(), txt) if x)
            continue
        if re.match(r"^\[\?\]\s+\d{1,2}\s*-\s*\d{1,2}\s+\S", s):
            continue   # "[?]   4-2 Manu Ura": jogo sem o nome de um dos times (não é autor do jogo de cima; RC5-139)
        if aberta is not None and not s.startswith("[") and re.search(r"\S\s{3,}\S", s) and not _jogo(l) and not linha_tabela(l):
            # "Tupapa Maraerenga   bye        originally 0-4]", "Final Table:      Wantoks to finish second": o pedaço da direita
            # continua a nota aberta; o da esquerda segue como linha comum
            partes = re.split(r"\s{3,}", s)
            continua(partes[-1])
            s = l = "   ".join(partes[:-1])
        r = linha_tabela(l)
        if r:
            if tab is None or (tabelas and tabelas[-1] is not tab):
                tab = Tabela(i, secao, fase, grupo=grupo)
                tabelas.append(tab)
            tab.linhas.append(r)
            continue
        if tab is not None and re.match(r"^[-=_\s]+$", s):
            continue   # traço dentro da tabela
        tab = None
        if s.startswith("[") and not _linha_de_data(s) and (dt := _data_com_texto(s)):
            tipo, md, txt, cont = dt
            if cont and aberta is not None:   # o fim da nota do jogo de cima, na mesma linha da data
                continua(cont)
            elif cont and ult_jogo is not None:
                ult_jogo.nota = (ult_jogo.nota + " " + cont.rstrip("]")).strip()
            data = fixa_data(md) if md else None
            if tipo == "intervalo":
                data = None   # D-228: o intervalo fica sem data (o fixa_data só acompanha o ano)
            data_obs = nota_incerta(data) if tipo == "aprox" else txt if tipo in ("zera", "intervalo") else ""
            nota_uma = txt if tipo not in ("zera", "intervalo") else ""
            continue
        if ult_jogo is not None and s.startswith("[") and (i - ult_l) <= 2:
            if aberta is not None and (mc := re.match(r"^\[([^\[\]]*)\]\s{2,}(\S.*)$", s)):
                # "[Grant Young 87']          originally 0-1; Auckland": autores e, à direita, o resto da nota aberta
                s, l = "[" + mc.group(1) + "]", "[" + mc.group(1) + "]"
                continua(mc.group(2))
            if _NOTA_KW.search(s):
                if "]" not in s and (extra := _continuacao(linhas, i)):   # a nota segue nas linhas de baixo, até o "]" (RC5-139)
                    s = s + " " + " ".join(extra)
                    pular.update(range(i + 1, i + 1 + len(extra)))
                ult_jogo.nota = "; ".join(x for x in (ult_jogo.nota, s.strip("[] ").split("]")[0].strip()) if x)
                ult_l = i
                continue
            if (a := _autores(l)):
                if "]" not in s:   # o colchete continua nas linhas de baixo ("[A 9, B 68;" + "   C 87]")
                    extra = _continuacao(linhas, i)
                    if extra:
                        a = (a + " " + " ".join(extra)).split("]")[0].strip()
                        pular.update(range(i + 1, i + 1 + len(extra)))
                ult_jogo.gols_texto = (ult_jogo.gols_texto + " " + a).strip()
                ult_l = i
                continue
        if fases:
            for rx, nome_fase in fases:
                if re.search(rx, s, re.I):
                    if nome_fase == "Desempate do título" and fase.startswith("Desempate") and re.match(r"^(First|Second|Third)? ?(leg|playoff)|^Playoff", s, re.I):
                        break   # "Playoff [Dec 10]" dentro dos desempates do 2º lugar: segue a mesma fase
                    if nome_fase != fase:
                        grupo = ""
                    fase = nome_fase
                    break
        # data entre colchetes no título da fase ou do jogo de ida e volta ("Final [Dec 23]:", "First Leg [Jul 29]",
        # "Semifinals [Jun 28]"): vale para os jogos de baixo (antes eles herdavam a data do último jogo da liga; AR-023,
        # UY-014, CH-012, CO-008, PY-009, PE-009, EC-009, 23/11/2026)
        if len(s) < 70 and not s.startswith(("[", "NB", "(")) and not _jogo(l) and not _RODADA.match(s) and \
                (mt := re.search(r"[\[(]\s*([^\[\]()]+?)\s*[\])]", s)) and (mi := intervalo(re.split(r"[;\]]", mt.group(1))[0])):
            # título com intervalo ("Round Two [May 16-23]", "Quarter-finals [Jul 18/19]"): os jogos de baixo ficam sem data, com a
            # nota (D-228; revisão de 25/12/2026, RC5-209: antes herdavam a data da rodada de cima)
            fixa_data(mi[0])
            data, data_obs, nota_uma = None, mi[1], ""
        elif len(s) < 70 and not s.startswith(("[", "NB", "(")) and not _jogo(l) and \
                (mt := _DATA_TITULO.search(s)) and (md := achar_data(mt.group(1))):
            data = fixa_data(md)
            data_obs, nota_uma = "", ""
        mg = _GRUPO.match(s)
        if mg:
            grupo = "Interzonal" if mg.group("inter") else mg.group("g").upper()
            if fase in _MATA_MATA or fase == "Fase final":
                fase = ""   # "Group A" depois do resumo do mata-mata no topo da página: volta à fase de grupos
            continue
        mr = _RODADA.match(s)
        if mr:
            rodada = int(mr.group("n1") or mr.group("n2"))
            resto = mr.group("resto") or ""
            # "Round 3. 1: Championship playoff - 1st. leg." muda a fase; rodada nova depois de um desempate volta à fase de liga
            nova = next((nf for rx, nf in (fases or []) if re.search(rx, re.sub(r"^[\s.\d:]+", "", resto), re.I)), None)
            if nova:
                fase = nova
            elif fase.startswith("Desempate"):
                fase = ""
            md = achar_data(resto)
            # só o intervalo que abre o colchete ou o parêntese ("Round 1 (Nov 1-2)"): "[Jun 25; postponed from Mar 25-26]" é 25/06
            # "Round 7? [Mar 25, 26]": o "?" do número da rodada sai antes (revisão de 26/12/2026, RC5-210)
            if md and (mi := intervalo(re.split(r"[;\])]", re.sub(r"^[\s.:\-?]*[\[(]*", "", resto))[0])):
                # "Round 3 [Sep 10-12]": sem data, como na linha de data (D-228; RC5-167)
                fixa_data(mi[0])
                data, data_obs, nota_uma = None, mi[1], ""
                continue
            data = fixa_data(md) if md else None
            # "Round 5 [Jun 24?]": data aproximada (revisão de 23/12, FIJ2-010: antes saía como certa)
            data_obs, nota_uma = (nota_incerta(data) if md and re.search(r"\d\s*\?", resto) else ""), ""
            # "Round 1: 16 Aug  Atlanta 3-3 Boca" (jogo na mesma linha) não acontece; segue
            continue
        if re.match(r"^played\s", s, re.I) and not _jogo(l) and (mi := intervalo(s.rstrip(". "))):
            # "Played May 17 to May 19." embaixo da rodada (nz02): sem data, com a nota (D-228; revisão de 29/12/2026, RC5-386)
            fixa_data(mi[0])
            data, data_obs, nota_uma = None, mi[1], ""
            continue
        if _linha_de_data(s):
            md = achar_data(s)
            data = fixa_data(md) if md else data
            data_obs = nota_incerta(data) if md and s.rstrip("]): ").endswith("?") else ""
            nota_uma = ""
            continue
        j = _jogo(l)
        if j and aberta is not None and j["nota"] and "[" not in l[l.index(j["b"]) if j["b"] in l else 0:] \
                and not j["aberta"]:
            continua(j["nota"])   # "Hawke's Bay United  2-3  Auckland City      Southern fielded ineligible player]"
            j["nota"] = ""
        elif j and aberta is not None and not j["aberta"] and "]" not in s:
            pass   # a nota aberta continua mais abaixo
        elif j:
            aberta = None
        if j:
            d = fixa_data(j["data"]) if j["data"] else data
            nota = j["nota"]
            depois = ""   # com a nota aberta, a nota da data só entra depois do fim dela (RC5-139: "...but Lautoka used; data
            if not j["data"]:   # desconhecida (RSSSF: "Jun") an ineligible player")
                for x in (nota_uma, data_obs if d or not data_obs.startswith("data incerta") else ""):
                    if x and j["aberta"]:
                        depois = (depois + "; " if depois else "") + x
                    elif x:
                        nota = (nota + "; " if nota else "") + x
                nota_uma = ""
            ult_jogo = Jogo(i, j["a"], j["b"], j["gm"], j["gv"], rodada, d, secao, fase, grupo, j["especial"], nota, j["local"],
                            pen_m=j["pen_m"], pen_v=j["pen_v"], prorrogacao=j["prorrogacao"], texto=s, nota_aberta=j["aberta"])
            jogos.append(ult_jogo)
            if j["aberta"]:
                aberta = ult_jogo
                if depois:
                    pend[id(ult_jogo)] = depois
            ult_l = i
            continue
        if aberta is not None and "[" not in s and (i - ult_l) <= 3:
            continua(s)   # linha só com o resto da nota aberta
            ult_l = i
            continue
        # outra linha: título de seção (curto) ou texto
        if len(s) < 100 and not s.startswith("."):
            secao = s
            if re.search(r"(round|fecha|jornada)\b", s, re.I) is None:
                rodada = rodada if re.match(r"^\[", s) else rodada
        ult_jogo = None
    for j in jogos:
        if id(j) in pend:   # nota aberta que não fechou: a nota da data entra no fim
            j.nota = (j.nota + "; " + pend.pop(id(j))).strip("; ")
        oficial(j)
    _continuados(jogos)
    return [j for j in jogos if j.especial != "duplicado"], tabelas


def _nota_completado(j: Jogo, k: Jogo) -> str:
    """ "suspenso em 16/11/2007 (aos 71', com 4-1) e completado em 28/11/2007" (D-259), pela nota da página da 1ª parte
    ("abandoned at 4-1 in 71'", "at 1-5 with 20 minutes left", "at 0-0 at half-time")."""
    d = lambda x: f"{x[8:10]}/{x[5:7]}/{x[:4]}" if x else "data desconhecida"
    q = []
    if (m := re.search(r"\b(?:in|on|at) (\d{1,3})'", j.nota)):
        q.append(f"aos {m.group(1)}'")
    elif re.search(r"half.?time", j.nota, re.I):
        q.append("no intervalo")
    elif (m := re.search(r"(\d{1,2}) minutes left", j.nota, re.I)):
        q.append(f"faltando {m.group(1)} minutos")
    if (m := re.search(r"abandoned at (\d{1,2})\s*-\s*(\d{1,2})", j.nota, re.I)):
        q.append(f"com {m.group(1)}-{m.group(2)}")
    return f"suspenso em {d(j.data)}{' (' + ', '.join(q) + ')' if q else ''} e completado em {d(k.data)}"


def _continuados(jogos: list[Jogo]) -> None:
    """Jogo suspenso e continuado depois aparece duas vezes na página: fica a linha da continuação (placar final),
    com a nota da suspensão; a primeira vira "duplicado" e sai."""
    for i, j in enumerate(jogos):
        if not re.search(r"suspend|interrupt|abandon", j.nota, re.I) or j.gm_of is not None:
            continue
        continuado = re.search(r"continu|resum|complet|finished on|played on", j.nota, re.I)
        for k in jogos[i + 1:i + 400]:
            if k.mandante == j.mandante and k.visitante == j.visitante and k.especial != "duplicado":
                # a 1ª linha é o jogo abandonado ("Manu Ura abd TAC") e a 2ª tem placar (revisão de 30/12/2026, RC5-452:
                # antes um "abandoned in second half" com placar se juntaria a um jogo anterior do mesmo mando)
                if re.search(r"\bremaining \d+'|\bsecond half\b", k.nota, re.I) and j.especial == "abd" and j.gm is None \
                        and k.gm is not None and k.especial in ("", "abd") and j.data:
                    # completado do minuto em que parou ("[Nov 28] Manu Ura 7-1 TAC [remaining 19']"; "second half"): um
                    # jogo só, com o placar final, a data do início e a nota (D-259; D-261 do Guilherme, 29/12/2026)
                    resto = re.sub(r"(?i)\b(remaining \d+'|second half)|data desconhecida \(RSSSF: [^)]*\)", "", k.nota)
                    partes = [_nota_completado(j, k)] + [x.strip() for x in (j.nota + ";" + resto).split(";")]
                    k.nota = "; ".join(dict.fromkeys(x for x in partes if x))   # sem repetir ("Shield Match" nas duas)
                    k.data = j.data
                    k.gols_texto = k.gols_texto or j.gols_texto
                    j.especial = "duplicado"
                elif continuado:   # a segunda linha traz o placar final do mesmo jogo
                    k.nota = (j.nota + "; " + k.nota).strip("; ")
                    k.gols_texto = k.gols_texto or j.gols_texto
                    j.especial = "duplicado"
                else:            # suspenso e jogado de novo: o primeiro fica como abandonado, sem valer
                    j.especial = "abd"
                    k.nota = (k.nota + "; jogo repetido (o primeiro foi suspenso)").strip("; ")
                break


_MATA_MATA = {"Oitavas de final", "Quartas de final", "Semifinal", "Final", "Desempate do título", "Desempate do 2º lugar",
              "Desempate do rebaixamento"}
_NOTA_KW = re.compile(r"suspend|abandon|award|won the points|annul|not played|replay|forfeit|walk ?over|deducted|lost the points|"
                      r"interrupt|continued|postponed|finished at|played (at|on)|was given|protest|ineligible|fielded|fielding|inferred|footage", re.I)


def oficial(j: Jogo) -> None:
    """Placar oficial a partir da nota: "Awarded 2-0", "won the points (0-1)", "awarded 1-0 to X". Na ordem mandante-visitante.
    Sem placar: "awarded wp-lp" e "X lost the points" viram W.O. (vitória sem gols, como a tabela conta);
    "Suspended ...; not continued" sem decisão: vale o placar do momento (é o que as tabelas dos anos 1990 contam)."""
    m = re.search(r"awarded\s*\(?(wp\s*[-:]\s*lp|lp\s*[-:]\s*wp)", j.nota, re.I)
    if m:
        j.especial = "wo_m" if m.group(1).lower().startswith("wp") else "wo_v"
        return
    m = re.search(r"(?:awarded|won the points|points? (?:were )?given|result(?:ed)? (?:as|in)|declared)\D{0,30}?\(?(\d{1,2})\s*[-:]\s*(\d{1,2})\)?",
                  j.nota, re.I)
    if m:
        j.gm_of, j.gv_of = int(m.group(1)), int(m.group(2))
        if not j.especial or (j.especial in ("wo_m", "wo_v") and re.search(r"\s(w/o|wbd|lbd)\s", j.texto)):
            j.especial = "awd"   # "A w/o B [awarded 3-0]": vale o placar dado, como antes de 23/12
        return
    for rx, perdeu in ((r"([A-Z][\w'.() -]{2,40}?)\s+lost the points", True), (r"([A-Z][\w'.() -]{2,40}?)\s+won (?:the )?points", False)):
        m = re.search(rx, j.nota)
        if m:
            quem = chave(m.group(1)).split()[-1] if not perdeu else chave(m.group(1)).split()[0]
            casa, fora = quem and quem in chave(j.mandante).split(), quem and quem in chave(j.visitante).split()
            if casa != fora:
                j.especial = ("wo_v" if casa else "wo_m") if perdeu else ("wo_m" if casa else "wo_v")
                return
    # abandonado, mas o placar do momento foi mantido: "[abandoned at 2-3 in 81'] [score allowed to stand]"
    m = re.search(r"abandoned at (\d{1,2})\s*[-:]\s*(\d{1,2})", j.nota, re.I)
    if m and re.search(r"(score|result)\s+(was\s+)?(allowed to stand|stood|stands|confirmed|maintained|validated|kept)", j.nota, re.I):
        if j.gm is None:
            j.gm, j.gv = int(m.group(1)), int(m.group(2))
        j.gm_of, j.gv_of = int(m.group(1)), int(m.group(2))


def classificacao_minima(pacote: Path) -> int:
    """Copas: completa o classificacao_final.csv das edições sem linha nenhuma, com uma regra só para todas (revisão de 23/12,
    COKC-008, SAMC-002 e o item 6 do parecer):
    - edição só com o campeão (sem jogos): uma linha, o campeão (D-31: edição só com o campeão = uma linha);
    - edição só com a final (um ou mais jogos da fase "Final"): o campeão e o vice, com os números da final.
    Edição sem campeão fica sem classificação (D-31). Devolve o número de linhas acrescentadas."""
    import csv
    from collections import defaultdict

    with open(pacote / "edicoes.csv", encoding="utf-8") as f:
        eds = list(csv.DictReader(f))
    with open(pacote / "partidas.csv", encoding="utf-8") as f:
        jogos = list(csv.DictReader(f))
    with open(pacote / "classificacao_final.csv", encoding="utf-8") as f:
        linhas = list(csv.reader(f))
    cab, linhas = linhas[0], linhas[1:]
    com = {r[0] for r in linhas}
    por_ed = defaultdict(list)
    for j in jogos:
        por_ed[j["temporada"]].append(j)
    novas = defaultdict(list)
    for e in eds:
        t, camp = e["temporada"], e["campeao"]
        if t in com or not camp:
            continue
        js = [j for j in por_ed[t] if j["resultado_especial"] not in ("abd", "n/p")]
        if not js:
            novas[t].append([t, 1, camp] + [""] * 7 + ["", "campeao", "só o campeão (lista de campeões)", ""])
            continue
        if any(j["fase"] != "Final" for j in js):
            continue
        s = defaultdict(lambda: [0, 0, 0, 0, 0, 0, 0])   # j v e d gp gc, jogos com placar
        for j in js:
            gm, gv = (int(j["gols_mandante"]) if j["gols_mandante"] else None), (int(j["gols_visitante"]) if j["gols_visitante"] else None)
            esp = j["resultado_especial"]
            for c, a, b, lado in ((j["mandante"], gm, gv, "m"), (j["visitante"], gv, gm, "v")):
                x = s[c]
                x[0] += 1
                if a is not None and b is not None and esp != "emp":
                    x[1 if a > b else 2 if a == b else 3] += 1
                    x[4] += a
                    x[5] += b
                    x[6] += 1
                elif esp == "emp":
                    x[2] += 1
                else:   # vitória sem placar / W.O.: o vencedor no código ou na edição
                    vence = esp[-1] if esp in COM_VENCEDOR else ("m" if j["mandante"] == camp else "v")
                    x[1 if vence == lado else 3] += 1
        vice = e["vice"] or next((c for c in s if c != camp), "")
        for pos, c in enumerate([camp] + ([vice] if vice else []), 1):
            x = s.get(c, [0] * 7)
            novas[t].append([t, pos, c, x[0], x[1], x[2], x[3], x[4] if x[6] else "", x[5] if x[6] else "", 3 * x[1] + x[2], "",
                             "campeao" if pos == 1 else "vice", "calculada (só a final)", "alcançou: final"])
    if not novas:
        return 0
    ordem = {e["temporada"]: k for k, e in enumerate(eds)}
    todas = sorted(linhas + [r for rs in novas.values() for r in rs], key=lambda r: ordem.get(r[0], 10 ** 6))
    with open(pacote / "classificacao_final.csv", "w", encoding="utf-8", newline="") as f:
        w = csv.writer(f)
        w.writerow(cab)
        w.writerows(todas)
    return sum(len(v) for v in novas.values())


def secao_chatham(ls: list[str]) -> tuple[int, int] | None:
    """(início, fim) da seção da Chatham Cup numa página de temporada da Nova Zelândia (nzYY.html): do último título "Chatham
    Cup" até o título da próxima competição ou o rodapé. A nzl-copa lê só ela; a nzl-2 (datas_rsssf.py) a deixa de fora
    (revisão de 29/12/2026: os jogos da copa, sem data e com a nota do intervalo, casavam com os da liga)."""
    ini = [k for k, l in enumerate(ls) if re.match(r"^\s*(New Zealand\s+)?Chatham Cup", l)]   # 2000, 2004: "New Zealand Chatham Cup"
    if not ini:
        return None
    trecho = ls[ini[-1]:]
    # a seção acaba no título da próxima competição ("Air New Zealand Tournament", "Northern League") ou no rodapé
    fim = next((k for k, l in enumerate(trecho) if k and (re.search(r"About this document|^\s*\d{4}\.\s*$|list of champions", l)
                or re.match(r"^(?!Chatham)[A-Z][\w' &/().-]*(Tournament|League|Trophy|Shield|Cup|Championship|Trophies|LEAGUES|"
                            r"Level|Division|Zone|Leagues)(\s+\d{4})?\s*$", l)
                or re.match(r"^New Zealand\s", l)
                or re.match(r"^(Final Tables?:|(Division|Premier Division|Premier League) (One|Two|Three|\d)\b)", l)
                or re.match(r"^\d{4}\s+(?!Chatham)[A-Z].*(Championship|Trophy|League|Tournament)", l))),
               len(trecho))
    return ini[-1], ini[-1] + fim
