"""Leitor genérico das páginas de temporada da RSSSF (rsssf.org/tablesX/...), comum às coletas da CONCACAF (copiado de coleta/comum-sulamerica/rsssf_sul.py em 23/11/2026).

As páginas são texto pré-formatado: tabelas ("1. River Plate  34 20 8 6 60-30 48"), cabeçalhos de rodada
("Round 1 [Apr 2]:"), datas ("[Apr 5, Sun]") e jogos ("Atlanta   3-3  San Lorenzo  [at Boca Juniors]"), às vezes
com os autores dos gols na linha seguinte ("[Stagnaro, Soria; Gaslini]"). Cada país e cada época escreve de um jeito;
o leitor aceita as variações vistas e devolve, para um trecho da página:

- jogos: [Jogo] na ordem da página, com rodada, data, local, nota, autores e o título de seção em vigor;
- tabelas: [Tabela] com as linhas publicadas e o título de seção em vigor.

Uso como biblioteca:
    texto = rsssf_concacaf.texto(caminho)                 # página -> texto puro (linhas)
    jogos, tabelas = rsssf_concacaf.ler(linhas, ano_ini, ano_fim, fases=[(regex, nome), ...])
"""
from __future__ import annotations

import datetime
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
        if b[:2] in (b"\xff\xfe", b"\xfe\xff"):   # página em UTF-16 (marca no início; parte das páginas do México)
            t = b.decode("utf-16")
        else:
            t = b.decode("utf-8")
    except UnicodeDecodeError:
        t = b.decode("cp1252", "ignore")
    t = re.sub(r"<br\s*/?>", "\n", t, flags=re.I)
    t = re.sub(r"</?(p|h\d|tr|div)\b[^>]*>", "\n", t, flags=re.I)
    # "\r" sozinho (páginas antigas, padrão do Mac) também é fim de linha
    t = html.unescape(re.sub(r"<[^>]+>", "", t)).replace("\xa0", " ").replace("\r\n", "\n").replace("\r", "\n")
    return [l.expandtabs(8).rstrip() for l in t.split("\n")]


def chave(nome: str) -> str:
    """Nome sem acento, minúsculo, só letras e números separados por um espaço."""
    s = unicodedata.normalize("NFKD", nome or "").encode("ascii", "ignore").decode().lower()
    s = s.replace("'", "").replace("’", "").replace("´", "")
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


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
    especial: str = ""         # wo (W.O.), awd (tribunal), n/p, abd, anulado
    nota: str = ""             # texto entre colchetes ou depois do placar
    local: str | None = None   # "at Boca Juniors"
    gols_texto: str = ""       # autores como a página escreve
    pen_m: int | None = None
    pen_v: int | None = None
    prorrogacao: bool = False
    texto: str = ""            # a linha original
    intervalo: str = ""        # "data entre ... (a página dá só o intervalo)" do jogo sem data (também nos "bt"/"lt": RC5-156)
    gm_of: int | None = None   # placar oficial quando difere do jogado (tribunal: "Awarded 2-0", "won the points (0-1)")
    gv_of: int | None = None
    nota_bt: str = ""          # nota da página num "A bt B [0-1?]" ("[0-1?]", "(4-1?)"): a nota fica "bt" (RC5-227, RC5-231)


def linha_so_vencedor(a: str, marca: str, b: str, nota: str) -> str:
    """"A bt B [0-1?]", "A lt B (0-4?)": a linha que o leitor comum lê como vitória sem placar ("w-l"/"l-w" com a nota "[bt]"/
    "[lt]"). A nota da página (o placar provável, "[by 2 goals]") vai depois de "bt; a página: " e o leitor comum a guarda
    em Jogo.nota_bt, que o importar.py cita na observação (RC5-227, RC5-231). Nota que continua na linha de baixo ("[reported
    3-1 in Oct 2011 but" + "apparently not valid for league]") fica aberta, para o leitor comum juntar."""
    wl = "w-l" if marca == "bt" else "l-w"
    pag = (nota or "").strip()
    if (mp := re.search(r"\s+(\(\s*\d[^()]*\))\s*$", b)):   # "Acros (4-1?)": o placar provável entre parênteses (RC5-231)
        b, pag = b[:mp.start()], " ".join(v for v in (mp.group(1), pag) if v)
    if not pag:
        return f"{a}  {wl}  {b}  [{marca}]"
    return f"{a}  {wl}  {b}  [{marca}; a página: {pag}{']' if pag.count('[') <= pag.count(']') else ''}"


_LIMITE_OBS = re.compile(r"data entre (?P<a>\d\d/\d\d/\d{4}) e (?P<b>\d\d/\d\d/\d{4}) \(a página dá só o intervalo|"
                         r"jogado (?P<q>até|antes de) (?P<c>\d\d/\d\d/\d{4}) \(a página|"
                         r"(?P<mes>[a-zç]+) de (?P<ano>\d{4}) \(a página dá só o mês|"
                         r"teria 2 jogos no dia")


def dia_de_fonte(data: str | None, dia: str | None, fonte: str, obs: list[str]) -> str | None:
    """Data do jogo quando a página não dá o dia e outra fonte (ogol, ESPN) dá: com o intervalo da página na observação
    ("data entre ...", "jogado até ...", "<mês> de <ano> ..."), o dia da fonte fica só se cair dentro dele, e a nota ganha
    "; dia do <fonte>" (D-245, 26/12); fora do intervalo, sem data. Sem intervalo na observação, fica o dia da fonte."""
    if data or not dia:
        return data
    f = lambda s: f"{s[6:10]}-{s[3:5]}-{s[:2]}"
    for k, o in enumerate(obs):
        if not o or not (m := _LIMITE_OBS.search(o)):
            continue
        if m.group(0) == "teria 2 jogos no dia":
            return None
        if m.group("a"):
            dentro = f(m.group("a")) <= dia <= f(m.group("b"))
        elif m.group("c"):
            dentro = dia < f(m.group("c")) if m.group("q") == "antes de" else dia <= f(m.group("c"))
        else:
            dentro = m.group("mes") in _NOME_MES and dia[:7] == f"{m.group('ano')}-{_NOME_MES.index(m.group('mes')) + 1:02d}"
        if not dentro:
            return None
        fim = o.find(")", m.end())
        obs[k] = o[:fim] + f"; dia do {fonte}" + o[fim:] if fim >= 0 else o + f" (dia do {fonte})"
        return dia
    return dia


def so_vencedor_obs(venc: str, x: "Jogo") -> str:
    """A observação do "A bt B": sem placar, com a nota da página quando ela traz uma (RC5-227, RC5-231)."""
    if x.nota_bt:
        return f"vitória do {venc} sem placar conhecido (a página diz só quem venceu, com a nota \"{x.nota_bt}\")"
    return f"vitória do {venc} sem placar conhecido (a página diz só quem venceu)"


@dataclass
class Tabela:
    linha: int
    secao: str
    fase: str
    linhas: list[dict] = field(default_factory=list)
    grupo: str = ""   # {pos, nome, cidade, j, v, e, d, gp, gc, pts, obs}


# ------------------------------------------------------------------------------------------------ padrões

_PLACAR = r"(?P<gm>\d{1,2})\s*[-:]\s*(?P<gv>\d{1,2})"
_ESPECIAL = r"(?P<esp>wp\s*[-:]\s*[l1]p|[l1]p\s*[-:]\s*wp|lw\s*[-:]\s*wp|wp\s*[-:]\s*lw|void|frib|w\s*[-:]\s*l|l\s*[-:]\s*w|\+\s*[-:]\s*-|-\s*[-:]\s*\+|w/o|awd\.?|n/p|abd\.?|susp\.?|ann\.?|canc\.?|p\s*[-:]\s*p|\?\s*[-:]\s*\?)"
# "Atlanta   3-3  San Lorenzo  [at Boca]"; "Racing Club 1:1 Belgrano"; "Estudiantes  wp-lp  Reformer"
_JOGO = re.compile(rf"^(?P<a>\S.*?)(?:\s+|(?<=\)))(?:(?P<wl1>(?-i:wp|lp))\s+(?=\d))?(?:\[(?P<pk_m>\d{{1,2}})\]\s*)?(?:{_PLACAR}|{_ESPECIAL})(?:\s*\[(?P<pk_v>\d{{1,2}})\])?(?:\s+(?P<wl2>(?-i:wp|lp))\b)?(?P<x>\s*\(?(?:aet|a\.e\.t\.|et|pror\.?)\)?(?:\s*,?\s*(?:PK|pen\.?)\s*\d{{1,2}}\s*[-:]\s*\d{{1,2}})?)?(?:\s+awd\.?\s+(?P<awd_m>\d{{1,2}})\s*[-:]\s*(?P<awd_v>\d{{1,2}}))?(?:\s+(?P<b>\S.*?))?\s*$", re.I)
_DRW = re.compile(r"^(?P<a>[A-Za-zÀ-ÿ][^\[]*?\S)\s+drw\s+(?P<b>\S[^\[]*?\S)\s*(?P<resto>\[.*)?$")
_JOGO_FIM = re.compile(r"^(?P<a>[^\d\s\[(].*?)\s{2,}(?:v\s+)?(?P<b>[^\d\s\[(].*?)\s+"
                       r"(?P<p>\d{1,2}\s*[-:]\s*\d{1,2}(?:\s*\(?(?:aet|a\.e\.t\.)\)?)?|(?:w/o|awd\.?|n/p|abd\.?|susp\.?|canc\.?))"
                       r"(?P<resto>\s+[\[(].*)?\s*$", re.I)
# nome que começa por número só com data ("9 de Octubre", "3 de Febrero", "12 de Octubre") ou com ano ("1976 FC Phoenix");
# posição sem ponto (" 9 Guadalupe FC  18 ...", CRC1-006)
_LINHA_TAB = re.compile(r"^\s*(?:(?P<pos>\d{1,3})\s*[\.\)]\s*|(?P<pos2>\d{1,2})\s+(?=[A-Za-z])(?!de\s)|(?P<sp>\s*))"
                        r"(?P<nome>(?:\d{1,2} de [A-Z]|\d{4}\s+[A-Za-z]|[^\d\s\[\(\-=])[^\[]*?)\s+"
                        r"(?P<nums>\d{1,3}(?:\s*[-:]?\s*\d{1,3}){5,16})(?P<resto>\s*(?:\D.*)?)$")


def _numeros(n: list[int]) -> tuple[int, ...] | None:
    """(J, V, E, D, GP, GC, P) de 7 números (J V E D GP GC P), 8 (com saldo antes dos pontos ou coluna depois deles)
    ou 13 (com campanha em casa e fora)."""
    if len(n) == 7:
        return tuple(n)
    if len(n) == 8 and n[6] == n[4] - n[5]:
        return n[0], n[1], n[2], n[3], n[4], n[5], n[7]
    if len(n) == 8 and n[1] + n[2] + n[3] == n[0]:
        return tuple(n[:7])   # coluna extra depois dos pontos (média, pontos de promédio)
    if len(n) == 13 and n[4] + n[7] == n[1]:
        return n[0], n[1], n[2], n[3], n[10], n[11], n[12]
    return None


def linha_tabela(l: str) -> dict | None:
    """Linha de tabela -> {pos, nome, j, v, e, d, gp, gc, pts, obs}. Aceita 7 números (J V E D GP GC P),
    8 (com saldo antes dos pontos) e 13 (com campanha em casa e fora). Confere V+E+D = J.
    Nome com número antes dos números da tabela ("Indep. Nacional 1906", "Sporting 89"): o número vai para o nome
    (SLV1-003, PAN1-001). Soma errada da própria página (V+E+D diferente de J) só com posição e gols "GP-GC": a linha
    fica como publicada, com aviso em "soma" (SUR1-002)."""
    m = _LINHA_TAB.match(l)
    if not m:
        return None
    txt = m.group("nums")
    pos_n = [(x.start(), int(x.group())) for x in re.finditer(r"\d+", txt)]
    n = [x for _, x in pos_n]
    extra = ""
    r = _numeros(n)
    if (r is None or r[1] + r[2] + r[3] != r[0]) and len(n) in (8, 9) and re.match(r"^\d{1,4}\s", txt):
        r2 = _numeros(n[1:])
        if r2 and r2[1] + r2[2] + r2[3] == r2[0] and len(n) - 1 in (7, 8):
            r, extra = r2, txt[:pos_n[1][0]].strip()
    if r is None:
        return None
    j, v, e, d, gp, gc, pts = r
    soma = ""
    if v + e + d != j:
        if not (m.group("pos") or m.group("pos2")) or not re.search(r"\d\s*[-:]\s*\d", txt):
            return None
        soma = f"V+E+D = {v + e + d}, J = {j} na página"
    nome = re.sub(r"\s+", " ", m.group("nome") + (" " + extra if extra else "")).strip(" .")
    # cidade com dúvida ou com bairro: "(Kingston?)" -> "(Kingston)", "(Kintjan, Willemstad)" -> "(Kintjan)" (JAM1-001, CUW1-001)
    nome = re.sub(r"\(([^),?]+)(?:\?|,[^)]*)\)", r"(\1)", nome)
    sigla = re.fullmatch(r"(?:[A-Z]\.){3,}[A-Z]?", nome + ".")   # "C.U.R.C.C."
    if (not re.search(r"[A-Za-zÀ-ÿ]{2}", nome) and not sigla) or re.match(r"^(no|team|pos)\b", nome, re.I):
        return None
    resto = (m.group("resto") or "").strip()
    cidade = mc.group(1) if (mc := re.search(r"\(([^)]+)\)", resto)) else None
    pos = m.group("pos") or m.group("pos2")
    r = {"pos": int(pos) if pos else None, "nome": nome, "cidade": cidade, "j": j, "v": v, "e": e, "d": d,
         "gp": gp, "gc": gc, "pts": pts, "obs": resto}
    if soma:
        r["soma"] = soma
    return r


class _NomeNumeros:
    """Resultado de nome_e_numeros(), usado como o re.Match de antes: group(1) nome, group(2) números, group(3) resto."""

    def __init__(self, nome: str, nums: str, resto: str, soma_aceita: bool):
        self._g = (None, nome, nums, resto)
        self.soma_aceita = soma_aceita

    def group(self, i: int) -> str:
        return self._g[i]


# o nome não termina no meio de um número ("FC Phoenix 1" + "976 ..."): depois de algarismo, só com espaço
_NOME_NUMEROS = re.compile(r"^([A-Za-zÀ-ÿ&'’./()\-?,\d ]*?[A-Za-zÀ-ÿ.)?\d])(?:(?<=\d)\s+|(?<!\d)\s*)((?:\d{1,3}\b\s*){4,12})(.*)$")


def nome_e_numeros(corpo: str, cols: list[str], linha: str = "") -> _NomeNumeros | None:
    """Linha de tabela já sem a posição com ponto e com "57-35" virado "57 35" -> nome, números e resto, para os leitores
    de tabela das ligas (tabelas_texto). Revisão de 03/12 (item 3 de "Antes da próxima coleta"):
    - posição sem ponto (" 9 Guadalupe FC  18 ...", CRC1-006);
    - nome com número ("Vancouver 86ers", "York 9 FC", "Sporting 89", "1976 FC Phoenix", "Indep. Nacional 1906",
      "Vibe CT 105 W Connection"): o número que sobra antes da tabela vai para o nome quando só assim V+E+D = J;
    - cidade com dúvida ou com bairro: "(Kingston?)" -> "(Kingston)", "(Kintjan, Willemstad)" -> "(Kintjan)";
    - soma errada da própria página (V+E+D diferente de J, SUR1-002): soma_aceita = True quando a linha tem posição e gols,
      e o aviso vai no resto ("{soma: ...}"); o leitor da liga decide."""
    pos = bool(re.match(r"^\s*\d{1,2}\s*[.)]", linha)) or bool(re.match(r"^\s*\d{1,2}\s+(?=[A-Za-z])(?!de\s)", linha))
    c = re.sub(r"^\d{1,2}\s+(?=[A-Za-z])(?!de\s)", "", corpo)
    m = _NOME_NUMEROS.match(c)
    if not m or not re.search(r"[A-Za-zÀ-ÿ]{2}|[A-Za-z]\.[A-Za-z]", m.group(1)):   # nome ou sigla ("M.V.V.")
        return None
    nome, toks, resto = m.group(1), m.group(2).split(), m.group(3)

    def diferenca(ns: list[str]) -> int | None:
        """J - (V+E+D) da linha (None se os números não cabem nas colunas)."""
        cs = cols
        if len(ns) == len(cs) - 2 and "gp" in cs and "gc" in cs:
            cs = [x for x in cs if x not in ("gp", "gc")]
        elif len(ns) > len(cs):
            ns = ns[:len(cs)]
        if len(ns) != len(cs):
            return None
        r = dict(zip(cs, map(int, ns)))
        if not {"j", "v", "d"} <= set(r):
            return 0
        return r["j"] - (r["v"] + r.get("e", 0) + r.get("ws", 0) + r.get("ls", 0) + r["d"])

    def soma(ns: list[str]) -> bool | None:
        d = diferenca(ns)
        return None if d is None else d == 0

    if soma(toks) is not True:
        for k in (1, 2):   # só número de 2 a 4 algarismos vai para o nome ("89", "105", "1906"), nunca "2" solto
            if len(toks) - k >= 4 and all(re.fullmatch(r"\d{2,4}", t) for t in toks[:k]) and soma(toks[k:]) is True:
                nome, toks = nome + " " + " ".join(toks[:k]), toks[k:]
                break
    nome = re.sub(r"\(([^),?]+)(?:\?|,[^)]*)\)", r"(\1)", nome)
    soma_aceita = False
    # com posição, ou sem ela (ASL: "Harrison Soccer Club  24 8 7 8 45 44 23", USA1-002) se a diferença é pequena
    if soma(toks) is False and (pos or abs(diferenca(toks)) <= 2) and "gp" in cols and "gc" in cols:
        soma_aceita = True
        resto = (resto + "  {soma da página: V+E+D diferente de J}").strip()
    return _NomeNumeros(nome, " ".join(toks), resto, soma_aceita)


_RODADA = re.compile(r"^\s*(?:(?:Round|Fecha|Matchday|Jornada|Rodada|Date)\s*(?P<n1>\d{1,2})\b|(?P<n2>\d{1,2})\s*(?:st|nd|rd|th|º|°|ª)?\.?\s*(?:Round|Fecha|Jornada)\b)(?P<resto>.*)$", re.I)
_DATA = re.compile(r"(?P<d1>\d{1,2})\s*(?:de\s+)?(?P<m1>[A-Za-z]{3,5})\.?(?:\s+(?P<a1>\d{4}))?|(?P<m2>[A-Za-z]{3,5})\.?\s*(?P<d2>\d{1,2})(?:\s*,\s*(?P<a2>\d{4}))?|(?P<d3>\d{1,2})[/.](?P<m3>\d{1,2})(?:[/.](?P<a3>\d{2,4}))?")


# o que vem depois do dia num intervalo de datas: "-30", ",28", " & 9", " and 9", ", Mar 1", "-Mar 2" (não um horário, "Apr 5,
# 15:00"; o mês do outro lado conferido em _eh_intervalo; RC5-159)
_INTERVALO0 = re.compile(r"^\s*(?:[-–]|,|&|and\b)\s*(?:(?P<mes>[A-Za-z]{3,9})\.?\s*)?\d{1,2}(?![\d.]|:\d)", re.I)


class _Intervalo:
    """_INTERVALO.match(s): o começo de s continua um intervalo de datas (com o mês do 2º dia, se vier, de verdade)."""

    @staticmethod
    def match(s: str):
        m = _INTERVALO0.match(s)
        return m if m and (not m.group("mes") or _mes(m.group("mes"))) else None


_INTERVALO = _Intervalo()


def _mes(s: str) -> int | None:
    s = s.lower().rstrip(".")
    return MESES.get(s) or MESES.get(s[:3]) if s[:3] in MESES or s in MESES else None


def achar_data(s: str) -> tuple[int, int, int | None] | None:
    """(mês, dia, ano ou None) do primeiro trecho de data em s: "Apr 5", "5 Apr", "[May 3. Sun]", "5/4". Data com
    interrogação ("[Apr 2?]", a página não tem certeza) não vale: o jogo fica sem data (RC5-059)."""
    for m in _DATA.finditer(s):
        if s[m.end():].lstrip().startswith("?"):
            return None
        if _INTERVALO.match(s[m.end():]) and ((m.group("m1") and _mes(m.group("m1"))) or (m.group("m2") and _mes(m.group("m2")))):
            return None   # intervalo ("[Nov 26-30]", "[Nov 27,28]", "[Jan 8 & 9]"): o dia de cada jogo não se sabe (ATG1-013)
        if m.group("m1") and _mes(m.group("m1")):
            return _mes(m.group("m1")), int(m.group("d1")), int(m.group("a1")) if m.group("a1") else None
        if m.group("m2") and _mes(m.group("m2")):
            return _mes(m.group("m2")), int(m.group("d2")), int(m.group("a2")) if m.group("a2") else None
        if m.group("m3") and 1 <= int(m.group("m3")) <= 12 and 1 <= int(m.group("d3")) <= 31:
            a = m.group("a3")
            return int(m.group("m3")), int(m.group("d3")), (int(a) + (1900 if int(a) > 30 else 2000) if a and len(a) == 2 else int(a) if a else None)
    return None


def _linha_de_data(l: str) -> bool:
    """Linha que é só data: "[Apr 5, Sun]", "Apr 5", "(5/4)", "Sunday, April 5"."""
    s = l.strip().strip("[]():").strip()
    if not s or len(s) > 40:
        return False
    if not achar_data(s):
        return False
    if re.search(r"\d\s*-\s*\d{1,2}\s+\S", s) and _jogo(l):
        return False   # jogo entre clubes com nome de data: "3 de Febrero  2-0  12 de Octubre"
    # dia da semana e mês só como palavra inteira ("Monterrey" e "Marathon" não são "Mon" nem "Mar")
    resto = re.sub(r"\b(mon|tue|tues|wed|thu|thur|thurs|fri|sat|sun)(day|sday|nesday|rsday|urday)?\b\.?|\b\d{1,4}\b|[,\./\-]|\b(de|of)\b",
                   " ", s, flags=re.I)
    resto = re.sub(r"\b(" + "|".join(MESES) + r"|january|february|march|april|june|july|august|september|october|november|"
                   r"december|enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|octubre|noviembre|"
                   r"diciembre)\b\.?", " ", resto, flags=re.I)
    return not resto.strip()


def _com_mes(m) -> bool:
    """O começo de data achado por _DATA_INICIO tem um mês de verdade ("Nov 26", não "awarded 0" de "awarded 0-3")."""
    return bool(m) and any(_mes(w) for w in re.findall(r"[A-Za-z]{3,9}", m.group(1)))


_DATA_INICIO = re.compile(r"^\s*((?:[A-Za-z]{3,9}\.?\s+\d{1,2}|\d{1,2}\s+[A-Za-z]{3,9}\.?)(?:\s*,?\s*\d{4}\b)?)")


def data_do_titulo(s: str) -> tuple[int, int, int | None] | None:
    """Data de linha que não é jogo nem só data: o primeiro colchete que começa por data ("First Leg [Dec 14]",
    "Final [Nov 21, BMO Field]", "Moved Matches [Jun 16]", "[Oct 25, Stadion Ergilio Hato, Willemstad]")."""
    for c in re.findall(r"\[([^\]]*)\]?", s):
        m = _DATA_INICIO.match(c)
        if m and (c[m.end():].lstrip().startswith("?") or (_INTERVALO.match(c[m.end():]) and _com_mes(m))):
            return None   # "[Apr 2?]": data incerta (RC5-059); "[Nov 26-30]": intervalo (ATG1-013)
        if m and _linha_de_data(m.group(1)):
            return achar_data(m.group(1))
        # data depois do lugar ("[Estadio Cuscatlán (San Salvador), Jun 22]", "[San Salvador, May 8]", "[one match, Jul 20]";
        # SLV1-005)
        fim = c.rsplit(",", 1)[-1].strip() if "," in c else ""
        if fim and _DATA_INICIO.fullmatch(fim) and _linha_de_data(fim):
            return achar_data(fim)
    return None


def intervalo(s: str) -> tuple[int, int, int, int] | None:
    """(mês, dia, mês, dia) do primeiro intervalo de datas em s ou nos colchetes dele: "[Nov 26-30]", "Round 11 [Nov 26-30]",
    "[Nov 27,28]", "[Jan 31, Feb 1]" não (só o mesmo mês ou o dia seguinte que vira o mês, "[Jan 31-2]") (ATG1-013)."""
    for m in _DATA_INTERVALO.finditer(s):
        if not _com_mes(m) or (m.group(2) and not _mes(m.group(2))):
            continue
        md = achar_data(m.group(1))
        if not md:
            continue
        d2 = int(m.group(3))
        # o último dia da lista ("[Aug 31, Sep 1,5]": de 31/08 a 05/09; HON1, RC5-159)
        if (mais := re.match(r"(?:\s*(?:[-–]|,|&|and\b)\s*\d{1,2}(?![\d.]|:\d))+", s[m.end():], re.I)):
            d2 = int(re.findall(r"\d{1,2}", mais.group(0))[-1])
        if m.group(2):   # o mês do 2º dia escrito ("[Feb 28, Mar 1]", "[Feb 28-Mar 2]"; RC5-159, BER1-015)
            mes2 = _mes(m.group(2))
        else:
            mes2 = md[0] if d2 >= md[1] else md[0] % 12 + 1
        return md[0], md[1], mes2, d2
    return None


# "Nov 26-30", "Aug 16-19" (também "[?, Aug 16-19]"), "Oct 2,3", "Jan 8 & 9", "Feb 28, Mar 1", "Feb 28-Mar 2"
_DATA_INTERVALO = re.compile(r"(?<![A-Za-z])((?:[A-Za-z]{3,9}\.?\s+\d{1,2}|\d{1,2}\s+[A-Za-z]{3,9}\.?))\s*(?:[-–]|,|&|and\b)\s*"
                             r"(?:([A-Za-z]{3,9})\.?\s*)?(\d{1,2})(?![\d.]|:\d)", re.I)
# linha que é só um intervalo de datas, entre colchetes ou parênteses: "(Oct 2,3)", "[Nov 27,28]", "[Jan 31, Feb 1]"
_SO_INTERVALO = re.compile(r"^[\[(]?\s*[A-Za-z]{3,9}\.?\s+\d{1,2}(?:\s*(?:[-–]|,|&|and\b)\s*(?:[A-Za-z]{3,9}\.?\s*)?\d{1,2})+\s*[\])]?\s*:?\s*$", re.I)
# linha que é só o mês ("[Oct]", "[Feb]", "Oct ?"): a página não dá o dia; os jogos de baixo ficam sem data (BER1-030)
_SO_MES = re.compile(r"^(?:\[\s*(?P<m1>[A-Za-z]{3,9})\.?\s*\??\s*\]|(?P<m2>[A-Za-z]{3,9})\.?\s*\?)\s*:?\s*$")
_NOME_MES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro", "novembro", "dezembro"]


def data_incerta(s: str) -> bool:
    """Colchete com data com interrogação ("Round 18 [Apr 2?]") ou sem data conhecida ("[dates?; inferred]", "[date unknown]"):
    a data da linha não vale (RC5-059, RC5-069)."""
    return any(((m := _DATA_INICIO.match(c)) and (c[m.end():].lstrip().startswith("?") or (_INTERVALO.match(c[m.end():]) and _com_mes(m)))) or
               re.match(r"^\s*dates?\s*(\?|unknown)", c, re.I) for c in re.findall(r"\[([^\]]*)\]?", s))


def data_interrogada(s: str) -> tuple[int, int, int | None] | None:
    """(mês, dia, ano ou None) do dia com interrogação no começo de s ou de um colchete dele ("[Apr 2?]", "Round 18 [Oct 28?]",
    "Oct 28?"): a página não tem certeza, mas é a melhor informação que existe; o jogo fica com o dia e a nota "data incerta"
    (D-246, 26/12). Intervalo ("[Nov 26-30?]") e só o mês ("[June ?]") não."""
    for c in [s.strip()] + re.findall(r"\[([^\]]*)\]?", s):
        m = _DATA_INICIO.match(c)
        if m and _com_mes(m) and c[m.end():].lstrip().startswith("?") and (md := achar_data(m.group(1))):
            return md
    return None


def _data_com_local(s: str) -> bool:
    """Colchete só com data e lugar: "[Oct 25, Stadion Ergilio Hato, Willemstad]" (não é linha de autores)."""
    m = re.match(r"^\[\s*([^\],;]*)[,;]\s*([^\]]*)\]?\s*$", s.strip())
    return bool(m and _linha_de_data(m.group(1)) and re.search(r"[A-Za-zÀ-ÿ]{3}", m.group(2)))


_DIAS_ANTES = [0, 31, 59, 90, 120, 151, 181, 212, 243, 273, 304, 334]


def _dia_do_ano(mes: int, dia: int) -> int:
    return _DIAS_ANTES[mes - 1] + min(dia, 31)


def _datas_do_trecho(linhas: list[str]) -> list[int]:
    """Datas sem ano do trecho, na ordem da página, como dia do ano (colchetes que começam por data, linhas só de
    data, data no começo do jogo)."""
    r = []
    for l in linhas:
        s = l.strip()
        if not s or linha_tabela(l):
            continue
        achados = [m.group(1) for c in re.findall(r"\[([^\]]*)\]?", s) if (m := _DATA_INICIO.match(c))]
        if not achados and _linha_de_data(s):
            achados = [s.strip("[]():")]
        if not achados and (m := re.match(r"^(?:[A-Za-z]{3}\s+\d{1,2}|\d{1,2}\s+[A-Za-z]{3})\s{2,}\S", s)):
            achados = [m.group(0)]
        for a in achados:
            md = achar_data(a)
            if md and not md[2] and 1 <= md[1] <= 31:
                r.append(_dia_do_ano(md[0], md[1]))
    return r


def inicio_da_temporada(datas: list[int]) -> int | None:
    """Dia do ano em que a temporada começa: o que deixa as datas da página em ordem com menos voltas para trás
    (jogo adiado listado na rodada original conta uma volta só); no empate, o que vem depois da maior folga sem jogos."""
    if not datas:
        return None
    dias = sorted(set(datas))
    melhor, inicio = None, None
    for k, s in enumerate(dias):
        chaves = [(d - s) % 365 for d in datas]
        voltas = sum(1 for a, b in zip(chaves, chaves[1:]) if b < a)
        folga = (s - dias[k - 1]) % 365 if len(dias) > 1 else 365
        if melhor is None or (voltas, -folga) < melhor:
            melhor, inicio = (voltas, -folga), s
    return inicio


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
    # "Parham  drw  Liberta  [inferred]": empate sem placar conhecido; vira "emp", sem gols (revisão de 24/12: BER1-011, SKN1-018,
    # DMA1-002, GRN1-004; era só na atg-1 e na vin-1, ATG1-006)
    if (md := _DRW.match(s)) and not re.match(r"^(nb|note)\b", md.group("a"), re.I):
        b, nota, local = _separa_b(md.group("b") + (" " + md.group("resto") if md.group("resto") else ""))
        a = _limpa_nome(md.group("a"))
        if a and b and re.search(r"[A-Za-zÀ-ÿ]{2}", a) and re.search(r"[A-Za-zÀ-ÿ]{2}", b):
            return {"a": a, "b": b, "gm": None, "gv": None, "especial": "emp", "nota": nota, "local": local, "data": None,
                    "prorrogacao": False, "pen_m": None, "pen_v": None}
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
    if a.endswith(":") or re.search(r"\d'", a[-4:]):
        return None   # "Goal: 0-1 58' Kempes." (o "'s" de "Saint David's" é nome: BER1-005)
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
        elif esp in ("wp-lp", "wp:lp", "w-l", "w:l", "+-", "+:-", "wp-lw", "wp:lw"):
            especial, gm, gv = "wo_m", None, None
        elif esp in ("lp-wp", "lp:wp", "l-w", "l:w", "-+", "-:+", "lw-wp", "lw:wp"):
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
        especial = especial or "anulado"
    return {"a": a, "b": b, "gm": gm, "gv": gv, "especial": especial, "nota": nota, "local": local, "data": data,
            "prorrogacao": bool(m.group("x")) or bool(re.search(r"\baet\b|a\.e\.t|extra time", nota, re.I)), "pen_m": pm, "pen_v": pv}


def _autores(l: str) -> str | None:
    """Linha de autores logo abaixo do jogo: "  [Stagnaro, Soria; Gaslini]" ou "  Stagnaro 10, Soria 30; Gaslini 50"."""
    s = l.strip()
    # o texto da coluna da direita na mesma linha ("[Jermaine Taylor 61]          unidentified source]", a nota do jogo
    # de cima que continua): fica fora (RC5-070)
    s = re.sub(r"\]\s{5,}\S.*$", "]", s)
    # notas que não são autores (RC5-070): data com o resto de uma nota ao lado ("[Mar 16]     fighting; result stood]"),
    # data incerta ("[date?]", "[Nov 16?]", "[dates unknown]"), "[NB: ...]", "[red card: ...]"
    if (((m := _DATA_INICIO.match(s.strip("[ "))) and achar_data(m.group(1))) or data_incerta(s) or
            ((mm := _SO_MES.match(s)) and _mes(mm.group("m1") or mm.group("m2") or "")) or   # "[Oct]": só o mês (BER1-030)
            re.match(r"^\[\s*(NB\b|red cards?\b|sent off\b|dates?\b)", s, re.I)):
        return None
    # cartão vermelho anotado junto com os autores ("[Greg Taylor 76; Ian McAnuff 77; red card: McDonald (I)]"): sai
    s = re.sub(r"\s*[;,]?\s*\b(red cards?|sent off)\b:?[^\]]*", "", s, flags=re.I)
    if s.startswith("[") and re.search(r"[A-Za-zÀ-ÿ]{2}", s) and not _linha_de_data(s) and not _data_com_local(s):
        return s.strip("[] ")
    return None


def _continuacao(linhas: list[str], i: int) -> list[str]:
    """Linhas de baixo que continuam os autores abertos na linha i ("[A 9, B 68;" e "   C 87]"), até a que fecha o colchete
    (no máximo 3). Para em linha vazia, de jogo ou que abre outro colchete; sem o "]", não junta nada (podia ser escalação).
    (Correção trazida do rsssf_sul.py, a0222fa9.)"""
    extra = []
    for k in range(i + 1, min(i + 4, len(linhas))):
        t = linhas[k].strip()
        if not t or t.startswith("[") or _jogo(linhas[k]):
            return []
        extra.append(t)
        if "]" in t:
            return extra
    return []


def ler(linhas: list[str], ano_ini: int, ano_fim: int | None = None, fases: list[tuple[str, str]] | None = None,
        ignorar: list[str] | None = None) -> tuple[list[Jogo], list[Tabela]]:
    """Jogos e tabelas de um trecho de página. fases: [(regex do título, nome da fase)]: um título que casa muda a
    fase dos jogos seguintes. ignorar: regex de linhas que não são jogo (ex.: amistosos citados no texto)."""
    ano_fim = ano_fim or ano_ini
    linhas = list(linhas)   # (a nota da coluna da direita sai da linha de baixo: cópia, a página das ligas fica em cache)
    jogos: list[Jogo] = []
    tabelas: list[Tabela] = []
    secao, fase, grupo = "", "", ""
    rodada: int | None = None
    data: str | None = None
    tab: Tabela | None = None
    ult_jogo: Jogo | None = None
    ult_l = -10
    # Ano da data (revisão de 03/12, JAM1-006): pela posição no ano em relação ao início da temporada, não pela sequência
    # das linhas (jogo adiado de janeiro listado no meio de dezembro fazia a virada duas vezes).
    # Temporada que cruza o ano: do início em diante ano_ini, antes dele ano_fim; sem virada nenhuma (só parte da
    # temporada na página), tudo em ano_ini se começa no 2º semestre, senão em ano_fim.
    # Temporada de um ano: ano_ini; só passa ao ano seguinte o pedaço depois da virada, se for de janeiro a março e pequeno
    # ou a temporada começa no 2º semestre e a virada fica no 1º (Apertura 1997 de Honduras, agosto a abril), nunca o grosso
    # da página.
    datas = _datas_do_trecho(linhas)
    ini_dia = inicio_da_temporada(datas)
    corte: int | None = None   # dia do ano: antes dele, o ano seguinte
    if ini_dia is not None:
        antes = [d for d in datas if d < ini_dia]
        if ano_fim > ano_ini:
            corte = ini_dia if antes else (0 if ini_dia >= 182 else 366)
        elif antes and ((max(antes) <= 90 and len(antes) <= len(datas) / 4) or (ini_dia >= 182 and max(antes) < 182 and len(antes) <= len(datas) / 2)):
            corte = ini_dia

    def fixa_data(md: tuple[int, int, int | None]) -> str | None:
        mes, dia, a = md
        if a:
            ano = a
        elif corte is None:
            ano = ano_ini if ano_fim == ano_ini else (ano_fim if mes <= 6 else ano_ini)
        else:
            ano = ano_ini if _dia_do_ano(mes, dia) >= corte else (ano_fim if ano_fim > ano_ini else ano_ini + 1)
        try:
            return datetime.date(ano, mes, dia).isoformat()
        except ValueError:
            return None   # dia que não existe ("Apr 31")

    pular: set[int] = set()   # linhas de continuação dos autores, já juntadas à linha de cima
    iv_txt = ""   # intervalo de datas do título em vigor ("Round 11 [Nov 26-30]"): vai para a nota dos jogos sem data
    inc = None    # (data, nota) do título com dia incerto em vigor ("Round 18 [Oct 28?]"): os jogos de baixo ficam com o dia (D-246)

    def texto_incerta(dia: str | None) -> str:
        return f"data incerta (a página: {dia[8:10]}/{dia[5:7]}?)" if dia else ""

    def texto_intervalo(iv) -> str:
        a, b = fixa_data((iv[0], iv[1], None)), fixa_data((iv[2], iv[3], None))
        if not a or not b:
            return ""
        if b < a:   # dezembro-janeiro numa temporada de um ano só
            return ""
        f = lambda x: f"{x[8:10]}/{x[5:7]}/{x[:4]}"
        return f"data entre {f(a)} e {f(b)} (a página dá só o intervalo)"
    for i, l in enumerate(linhas):
        if i in pular:
            continue
        s = l.strip()
        if not s:
            tab = None
            continue
        if ignorar and any(re.search(p, s, re.I) for p in ignorar):
            continue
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
        # (colchete sozinho em cima de jogos sem placar é cabeçalho deles, não nota nem autores do jogo de cima: "PHC Zebras 3-1
        # North Village Rams" + "[not played]" + "Saint George's Colts  -  Somerset Eagles"; RC5-195, e aia-1 2021, lca-1 2020)
        prox = next((linhas[k] for k in range(i + 1, min(i + 3, len(linhas))) if linhas[k].strip()), "") if s.startswith("[") else ""
        # (só colchete de nota, sem número: "[not played]", "[tba]"; o de autores fica com o jogo de cima, mex-1 1923/24)
        cabecalho = bool(prox) and s.endswith("]") and s.count("[") == 1 and not re.search(r"\d", s) and \
            (bool(_NOTA_KW.search(s)) or bool(re.fullmatch(r"\[\s*tba\s*\]", s, re.I))) and \
            bool(re.match(r"^\S.*?\s+-\s+\S", prox.strip())) and not re.search(r"\d\s*-\s*\d", prox)
        if ult_jogo is not None and s.startswith("[") and (i - ult_l) <= 2 and not cabecalho:
            # (colchete que começa por data é cabeçalho de data, com o motivo: "[Mar 15 (postponed on Mar 6 due to clash with
            # cricket matches)]" não é nota do jogo de cima; BRB1-008)
            com_data = bool((md0 := _DATA_INICIO.match(s.strip("[ "))) and achar_data(md0.group(1)))
            if _NOTA_KW.search(s) and not com_data:
                ult_jogo.nota = (ult_jogo.nota + " " + s.strip("[] ")).strip()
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
                        if nome_fase in _MATA_MATA and not _jogo(l):
                            # mata-mata: não herda a rodada nem a data da fase de liga (HON1-001); a data vem do título
                            # ("First Leg [Dec 14]") ou das linhas de baixo
                            rodada, data, iv_txt = None, None, ""
                    fase = nome_fase
                    break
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
            # rodada adiada: vale a data de depois ("Round 5 [Nov 4, ppd to Nov 13,14 due to hurricane Michelle]", RC5-160); data
            # de um dia em que não houve jogo não vale ("Round 18 [not played on Mar 22]", BER1-014)
            if (mp := re.search(r"\b(?:ppd|postponed|moved|rescheduled|switched)\s+(?:to|until|till|for)\s+", resto, re.I)):
                resto = "[" + resto[mp.end():]
            elif (mc := re.search(r"\bnot\s+played\b|\bcancell?ed\b|\babandoned\b", resto, re.I)):
                # a data marcada antes da palavra fica ("Round 27 [Sep 12 - cancelled after terrorist attacks Sep 11]": os n/p
                # ficam com 12/09, como a rodada 28; RC5-204); a de depois não ("[not played on Mar 22]", BER1-014)
                resto = resto[:mc.start()]
            md = achar_data(resto)
            data = fixa_data(md) if md else None
            iv_txt = texto_intervalo(iv) if not md and (iv := intervalo(resto)) else ""
            inc = None
            if not md and not iv_txt and (mq := data_interrogada(resto)):   # "Round 18 [Oct 28?]" (D-246)
                data = fixa_data(mq)
                inc = (data, texto_incerta(data)) if data else None
            # "Round 1: 16 Aug  Atlanta 3-3 Boca" (jogo na mesma linha) não acontece; segue
            continue
        if (mm := _SO_MES.match(s)) and (mes0 := _mes(mm.group("m1") or mm.group("m2"))):
            # só o mês ("[Oct]"): sem data, com o mês na observação (BER1-030)
            data = None
            ano0 = (fixa_data((mes0, 15, None)) or "")[:4]
            iv_txt = f"{_NOME_MES[mes0 - 1]} de {ano0} (a página dá só o mês)" if ano0 else ""
            continue
        if _SO_INTERVALO.match(s) and (iv := intervalo(s)):
            data, iv_txt = None, texto_intervalo(iv)
            continue
        if (mu := re.match(r"^\[\s*(?:dates?\s+unknown\s*[;,]\s*)?(until|till|by|before)\s+([^\]]+?)\s*\]\s*:?\s*$", s, re.I)) and \
                (md := achar_data(mu.group(2))):
            # "[until Feb 9]": a página dá só o limite; os jogos de baixo ficam sem data, com o limite na observação (RC5-185)
            ate = fixa_data(md)
            # ("before Apr 18" é antes de 18/04, não até: RC5-228)
            quando = "antes de" if mu.group(1).lower() == "before" else "até"
            data, iv_txt = None, (f"jogado {quando} {ate[8:10]}/{ate[5:7]}/{ate[:4]} (a página: \"[{mu.group(1)} {mu.group(2)}]\")"
                                  if ate else "")
            continue
        if _linha_de_data(s):
            md = achar_data(s)
            data = fixa_data(md) if md else data
            iv_txt = "" if md else iv_txt
            inc = None if md else inc
            continue
        j = _jogo(l)
        if j:
            d = fixa_data(j["data"]) if j["data"] else data
            txt_inc = ""
            if not j["data"] and j["nota"] and (mq := data_interrogada(j["nota"])) and (dq := fixa_data(mq)):
                # "Joe Public  2-1 Petrotrin  [Apr 10?]": data incerta, o jogo fica com o dia e a nota (D-246; era sem data, RC5-059)
                d, txt_inc = dq, texto_incerta(dq)
                j["nota"] = re.sub(r"^\s*" + re.escape(_DATA_INICIO.match(j["nota"]).group(1)) + r"\s*\?\s*[,;]?\s*", "", j["nota"]) \
                    if _DATA_INICIO.match(j["nota"]) else j["nota"]
            elif not j["data"] and j["nota"] and data_incerta(f"[{j['nota']}]"):
                d = None   # "[date?]", intervalo: o jogo fica sem data (RC5-059)
            elif not j["data"] and j["nota"] and _DATA_INICIO.match(j["nota"]) and (md := data_do_titulo(f"[{j['nota']}]")):
                # data do jogo no fim da linha ("Olimpia  2-2 Independiente  [Aug 27]": adiado): vale só para ele
                d = fixa_data(md)
                j["nota"] = re.sub(r"^\s*" + re.escape(_DATA_INICIO.match(j["nota"]).group(1)) + r"\s*[,;]?\s*", "", j["nota"])
            elif not j["data"] and inc and d == inc[0]:
                txt_inc = inc[1]   # o dia herdado do título com "?" ("[Aug 18?]"; D-246)
            txt_iv = ""
            if d is None and not j["data"]:
                # sem data, com intervalo: o do próprio jogo ("[Nov 26-30]" ao lado) ou o do título em vigor (ATG1-013)
                ivj = intervalo(f"[{j['nota']}]") if j["nota"] else None
                txt_iv = texto_intervalo(ivj) if ivj else iv_txt
            elif txt_inc and d:
                txt_iv = txt_inc   # dia incerto (D-246): a nota vai pelo mesmo caminho da do intervalo
            ult_jogo = Jogo(i, j["a"], j["b"], j["gm"], j["gv"], rodada, d, secao, fase, grupo, j["especial"], j["nota"], j["local"],
                            pen_m=j["pen_m"], pen_v=j["pen_v"], prorrogacao=j["prorrogacao"], texto=s, intervalo=txt_iv)
            if s.rfind("[") > s.rfind("]"):
                # nota que continua nas linhas de baixo sem abrir outro colchete ("Uitvlugt awd Pele [abandoned at 0-2 ..." +
                # "players refusing to play with a new ball;" + "awarded to Pele]"): junta até a linha que fecha o colchete,
                # no máximo 4 (GUY1-003, GUY1-004). A continuação pode estar na coluna da direita de uma linha de jogo ou de
                # data ("Challengers United 3-0 Parsons [not played;" + "[May 16]   apparently awarded]"; SKN1-007, BER1-031,
                # GRN1-020): o pedaço da direita vai para a nota e o da esquerda fica para ser lido (revisão de 24/12)
                col = l.rfind("[")
                extra, inteiras, cortes = [], [], {}
                for k in range(i + 1, min(i + 5, len(linhas))):
                    L = linhas[k]
                    t = L.strip()
                    # (o vão de 3 ou mais espaços que acaba na coluna da nota de cima: o texto à direita dele continua a nota)
                    vao = next((g for g in re.finditer(r"(?<=\S)\s{3,}(?=[^\s\[])", L) if g.end() >= col - 3), None) if col >= 20 else None
                    if vao:
                        extra.append(L[vao.end():].strip())
                        cortes[k] = L[:vao.start()]
                        if "]" in L[vao.end():]:
                            break
                        continue
                    # (só linha recuada, como a nota de cima; texto no começo da linha é outra coluna ou outro jogo)
                    if not t or t.startswith("[") or _jogo(L) or linha_tabela(L) or len(L) - len(L.lstrip()) < 8:
                        extra = []
                        break
                    extra.append(t)
                    inteiras.append(k)
                    if "]" in t:
                        break
                if extra and "]" in extra[-1]:
                    ult_jogo.nota = (ult_jogo.nota + " " + " ".join(extra).split("]")[0]).strip()
                    pular.update(inteiras)
                    for k, esq in cortes.items():
                        linhas[k] = esq
            if (mb := re.match(r"^(bt|lt);\s*a página:\s*(\S.*)$", ult_jogo.nota or "", re.S)):
                # "[bt; a página: [0-1?]]" de linha_so_vencedor: a nota fica "bt" e a da página vai à parte (RC5-227, RC5-231)
                pag = mb.group(2).strip()
                ult_jogo.nota, ult_jogo.nota_bt = mb.group(1), pag + "]" * max(0, pag.count("[") - pag.count("]"))
            # a nota do intervalo vai depois da nota da página já juntada (RC5-153); na marca "bt"/"lt" do leitor da liga ela
            # fica só no campo intervalo, que o importar.py junta à observação (os importar.py testam x.nota in ("bt", "lt"))
            if txt_iv and ult_jogo.nota.strip() not in ("bt", "lt"):
                ult_jogo.nota = (ult_jogo.nota + "; " + txt_iv if ult_jogo.nota else txt_iv).strip("; ")
            jogos.append(ult_jogo)
            ult_l = i
            continue
        # outra linha: título de seção (curto) ou texto. Título com data ("First Leg [Dec 14]", "Moved Matches [Jun 16]",
        # "[Oct 25, Stadion Ergilio Hato]") muda a data dos jogos de baixo (HON1-001, USA1-006, CUW1-004)
        if len(s) < 100 and (md := data_do_titulo(s)):
            data = fixa_data(md)
            iv_txt = ""
            inc = None
        elif len(s) < 100 and not intervalo(s) and (mq := data_interrogada(s)):
            # "[Oct 28?]", "Second Leg [Mar 3?]": os jogos de baixo ficam com o dia e a nota "data incerta" (D-246)
            data = fixa_data(mq)
            iv_txt = ""
            inc = (data, texto_incerta(data)) if data else None
        elif len(s) < 100 and (data_incerta(s) or intervalo(s)):
            data = None
            iv_txt = texto_intervalo(iv) if (iv := intervalo(s)) else ""
            inc = None
        elif fase in _MATA_MATA and re.match(r"^((First|Second|Third|1st|2nd|3rd)\.?\s+legs?|(Second |Third )?replay)\b", s, re.I):
            # "Second Leg" sem data no mata-mata: o jogo não herda a data da ida (GUA1-005)
            data = None
            iv_txt = ""
        if len(s) < 100 and not s.startswith("."):
            secao = s
            if re.search(r"(round|fecha|jornada)\b", s, re.I) is None:
                rodada = rodada if re.match(r"^\[", s) else rodada
        ult_jogo = None
    for j in jogos:
        oficial(j)
    _continuados(jogos)
    jogos = [j for j in jogos if j.especial != "duplicado"]
    _incerta_dois_no_dia(jogos)
    return jogos, tabelas


_INCERTA = re.compile(r"data incerta \(a página: (\d\d)/(\d\d)\?\)")


def _incerta_dois_no_dia(jogos: list[Jogo]) -> None:
    """Dia incerto (D-246) que põe um clube em 2 jogos no mesmo dia: o jogo fica sem data, com o dia na nota."""
    dias: dict[tuple[str, str], int] = {}
    for j in jogos:
        if j.data:
            for c in (j.mandante, j.visitante):
                dias[(chave(c), j.data)] = dias.get((chave(c), j.data), 0) + 1
    for j in jogos:
        campo = "intervalo" if j.nota.strip() in ("bt", "lt") else "nota"
        txt = getattr(j, campo)
        if not j.data or not (m := _INCERTA.search(txt)):
            continue
        dois = next((c for c in (j.mandante, j.visitante) if dias.get((chave(c), j.data), 0) > 1), None)
        if dois:
            novo = f"data provável {m.group(1)}/{m.group(2)}/{j.data[:4]} (a página põe \"?\"; sem data: o {dois} teria 2 jogos no dia)"
            setattr(j, campo, txt.replace(m.group(0), novo))
            j.data = None


def _continuados(jogos: list[Jogo]) -> None:
    """Jogo suspenso e continuado depois aparece duas vezes na página: fica a linha da continuação (placar final),
    com a nota da suspensão; a primeira vira "duplicado" e sai."""
    for i, j in enumerate(jogos):
        if not re.search(r"suspend(?!ed\s+(?:player|[A-Z]))|interrupt|abandon", j.nota, re.I) or j.gm_of is not None or \
                j.especial in ("wo_m", "wo_v", "anulado", "n/p"):
            continue   # (abandonado e dado a um lado, "awarded to Pele": não é jogo repetido, GUY1-003; nem o anulado por jogador
            # suspenso, "fielded suspended Germain Permit", nedant06)
        continuado = re.search(r"continu|resum|complet|finished on|played on", j.nota, re.I)
        for k in jogos[i + 1:i + 400]:
            if k.mandante == j.mandante and k.visitante == j.visitante and k.especial != "duplicado":
                if continuado:   # a segunda linha traz o placar final do mesmo jogo
                    k.nota = (j.nota + "; " + k.nota).strip("; ")
                    k.gols_texto = k.gols_texto or j.gols_texto
                    j.especial = "duplicado"
                else:            # suspenso e jogado de novo: o primeiro fica como abandonado, sem valer
                    j.especial = "abd"
                    k.nota = (k.nota + "; jogo repetido (o primeiro foi suspenso)").strip("; ")
                break


_MATA_MATA = {"Oitavas de final", "Quartas de final", "Semifinal", "Final", "Desempate do título", "Desempate do 2º lugar",
              "Desempate do rebaixamento"}
_NOTA_KW = re.compile(r"suspend|abandon|\babd\b|award|won the points|annul|not played|replay|forfeit|walk ?over|deducted|lost the points|"
                      r"interrupt|continued|postponed|finished at|played (at|on)|was given", re.I)


_DESFEITA = re.compile(r"\baward(?:ed)?\b[^;\]]{0,60}?\b(?:but|later|afterwards)\b[^;\]]{0,20}?\b(?:annull?ed|revoked|overturned|"
                       r"cancell?ed)\b|\b(?:had been|earlier|initially|initailly)\s+awarded\b|"
                       r"\bawarded\b[^;\]]{0,60};\s*(?:later\s+|afterwards\s+)?annull?ed\b", re.I)   # ("awarded 0-4, X forfeited; annulled")


def oficial(j: Jogo) -> None:
    """Placar oficial a partir da nota: "Awarded 2-0", "won the points (0-1)", "awarded 1-0 to X". Na ordem mandante-visitante.
    Sem placar: "awarded wp-lp" e "X lost the points" viram W.O. (vitória sem gols, como a tabela conta);
    "Suspended ...; not continued" sem decisão: vale o placar do momento (é o que as tabelas dos anos 1990 contam)."""
    if re.search(r"loss\s+(?:to|for|against)\s+both|both\s+(?:clubs|teams|sides)\s+(?:lost|forfeit|were\s+given\s+a\s+loss)", j.nota, re.I) and \
            not re.search(r"revok|overturn|annul|cancel", j.nota, re.I):   # ("award of 0-0 loss against both revoked", glp 2016/17)
        j.especial, j.gm_of, j.gv_of = "awd", None, None
        if not re.search(r"originally", j.nota, re.I):
            j.gm = j.gv = None
        return
    m = re.search(r"awarded\s*\(?(wp\s*[-:]\s*lp|lp\s*[-:]\s*wp)", j.nota, re.I)
    if m:
        j.especial = "wo_m" if m.group(1).lower().startswith("wp") else "wo_v"
        return
    m = re.search(r"(?:awarded|won the points|points? (?:were )?given|result(?:ed)? (?:as|in)|declared)\D{0,30}?\(?(\d{1,2})\s*[-:]\s*(\d{1,2})\)?",
                  j.nota, re.I)
    if m:
        # decisão desfeita depois ("awarded 3-0 but annulled after round 2", "award later annulled", "had been awarded 0-3",
        # jogo anulado): não é decidido fora de campo (RC5-161, RC5-208). Não desfaz a decisão que troca outra ("awarded 0-4
        # after earlier 4-0 award was revoked", cay-1 1970/71) nem o gol anulado ("Glaría 27 (annulled)", mex-1 2001)
        if j.especial == "anulado" or _DESFEITA.search(j.nota):
            if j.especial == "awd" and j.gm is None and (mo := re.search(r"originally\s+(\d{1,2})\s*[-:]\s*(\d{1,2})", j.nota, re.I)):
                j.especial, j.gm, j.gv = "", int(mo.group(1)), int(mo.group(2))   # volta a valer o placar de campo
            return
        j.gm_of, j.gv_of = int(m.group(1)), int(m.group(2))
        if not j.especial:
            j.especial = "awd"
        return
    # "Paradise awd Spooners Hill [Spooners Hill dns]", sem placar dado na nota: W.O. para quem compareceu (BRB1-015)
    if j.especial == "awd" and j.gm is None and not re.search(r"\b\d{1,2}\s*[-:]\s*\d{1,2}\b", j.nota) and \
            (m := re.search(r"([A-Z][\w'.() -]{1,40}?)\s+(?:dns|did not (?:show|turn up|appear)|no-?show)\b", j.nota)):
        quem = chave(m.group(1)).split()
        casa = bool(quem) and all(w in chave(j.mandante).split() for w in quem)
        fora = bool(quem) and all(w in chave(j.visitante).split() for w in quem)
        if casa != fora:
            j.especial = "wo_v" if casa else "wo_m"
            return
    # "awarded to Pele" sem placar (a decisão na última linha da nota, GUY1-003): W.O. para o clube citado; "awarded loss to
    # both" não é W.O. de ninguém
    # (só em jogo sem placar, "Uitvlugt awd Pele": com placar em campo, "Pumas 3-3 León [match awarded to León]", fica
    # para a liga; e sem negação: "awarded to Franciscain revoked", "no points awarded", "temporarily", "originally")
    m = re.search(r"\bawarded\s+(?:the\s+(?:match|game|points)\s+)?to\s+([A-Z][\w'.() -]{1,40}?)\s*(?:[;,.\]]|due\b|because\b|$)", j.nota)
    if m and j.gm is None and not re.search(r"\bboth\b", m.group(1), re.I) and \
            not re.search(r"revok|overturn|annul|cancel|replay|appeal|\bno\s+points|\bnot\b|temporar|original|initial|\bfirst\b", j.nota, re.I):
        quem = chave(m.group(1)).split()
        casa = bool(quem) and any(w in chave(j.mandante).split() for w in quem)
        fora = bool(quem) and any(w in chave(j.visitante).split() for w in quem)
        if casa != fora:
            j.especial = "wo_m" if casa else "wo_v"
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
