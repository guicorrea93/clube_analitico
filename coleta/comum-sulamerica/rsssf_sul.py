"""Leitor genérico das páginas de temporada da RSSSF (rsssf.org/tablesX/...), comum às coletas da América do Sul.

As páginas são texto pré-formatado: tabelas ("1. River Plate  34 20 8 6 60-30 48"), cabeçalhos de rodada
("Round 1 [Apr 2]:"), datas ("[Apr 5, Sun]") e jogos ("Atlanta   3-3  San Lorenzo  [at Boca Juniors]"), às vezes
com os autores dos gols na linha seguinte ("[Stagnaro, Soria; Gaslini]"). Cada país e cada época escreve de um jeito;
o leitor aceita as variações vistas e devolve, para um trecho da página:

- jogos: [Jogo] na ordem da página, com rodada, data, local, nota, autores e o título de seção em vigor;
- tabelas: [Tabela] com as linhas publicadas e o título de seção em vigor.

Uso como biblioteca:
    texto = rsssf_sul.texto(caminho)                 # página -> texto puro (linhas)
    jogos, tabelas = rsssf_sul.ler(linhas, ano_ini, ano_fim, fases=[(regex, nome), ...])
"""
from __future__ import annotations

import html
import re
import sys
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
    gm_of: int | None = None   # placar oficial quando difere do jogado (tribunal: "Awarded 2-0", "won the points (0-1)")
    gv_of: int | None = None
    data_volta: str | None = None   # ida e volta na mesma linha com o intervalo num colchete acima ("[May 20-27]"): a volta
    data_intervalo: bool = False    # a página dá só um intervalo de datas ("[May 20-27]", "Round 1 [Aug 15-16]"): pela
    # D-228 (25/12/2026) o jogo fica sem data (data_entre); a exceção é a ida e volta numa linha com o colchete acima (a
    # copa_rsssf põe a ida no 1º dia e a volta no último, com data_intervalo ainda marcada: a Wikipédia pode trocar)
    dia_semana: int | None = None   # dia da semana escrito na data da página ("[Jun 10, Sun]" -> 6), 0 = segunda (RC5-150)
    ambos_perdem: bool = False      # "both awarded 0-3": derrota dada aos dois, sem vencedor (PER2-012, PER3-003, 24/12/2026)
    placar_90: tuple | None = None  # placar do tempo normal quando a página dá os gols da prorrogação à parte ("4-4 [0-3 et]")
    data_entre: tuple | None = None  # D-228: (1º dia, último dia) do intervalo, em ISO, do jogo que ficou sem data; o
    # importador põe nota_intervalo(data_entre) na observação quando nenhuma outra fonte dá a data
    data_aprox: str | None = None    # a data que o jogo tinha antes da D-228 (o 1º dia do intervalo de até 6 dias; nada no
    # intervalo longo): só para casar com outra fonte e ordenar os jogos, como antes (copa_rsssf); nunca vai para o pacote
    data_inicio: str | None = None   # D-259 (29/12/2026): jogo suspenso em duas linhas (a da suspensão e a da continuação,
    # juntadas por _continuados): a data da linha da suspensão, no jogo que fica; o importador grava a data do início
    # (data_suspenso / suspenso). Era o ler_com_inicio das arg-1, arg-2 e arg-3 (QU-005)


@dataclass
class Tabela:
    linha: int
    secao: str
    fase: str
    linhas: list[dict] = field(default_factory=list)
    grupo: str = ""   # {pos, nome, cidade, j, v, e, d, gp, gc, pts, obs}


# ------------------------------------------------------------------------------------------------ padrões

_PLACAR = r"(?P<gm>\d{1,2})\s*[-:]\s*(?P<gv>\d{1,2})"
_ESPECIAL = r"(?P<esp>wp\s*[-:]\s*[l1]p|[l1]p\s*[-:]\s*wp|lw\s*[-:]\s*wp|wp\s*[-:]\s*lw|void|frib|w\s*[-:]\s*l|l\s*[-:]\s*w|\+\s*[-:]\s*-|-\s*[-:]\s*\+|w/o|awd\.?|nsj|(?-i:bt|lt)|n/p|abd\.?|susp\.?|ann\.?|canc\.?|p\s*[-:]\s*p|\?\s*[-:]\s*\?)"
# "Atlanta   3-3  San Lorenzo  [at Boca]"; "Racing Club 1:1 Belgrano"; "Estudiantes  wp-lp  Reformer"
_JOGO = re.compile(rf"^(?P<a>\S.*?)(?:\s+|(?<=\)))(?:(?P<wl1>(?-i:wp|lp))\s+(?=\d))?(?:\[(?P<pk_m>\d{{1,2}})\]\s*)?(?:{_PLACAR}|{_ESPECIAL})(?:\s*\[(?P<pk_v>\d{{1,2}})\])?(?:\s+(?P<wl2>(?-i:wp|lp))\b)?(?P<x>\s*\(?(?:aet|a\.e\.t\.|et|pror\.?)\)?(?:\s*,?\s*(?:PK|pen\.?)\s*\d{{1,2}}\s*[-:]\s*\d{{1,2}})?)?(?:,?\s+awd\.?\s+(?P<awd_m>\d{{1,2}})\s*[-:]\s*(?P<awd_v>\d{{1,2}}))?(?:\s+(?P<b>\S.*?))?\s*$", re.I)
_JOGO_FIM = re.compile(r"^(?P<a>[^\d\s\[(].*?)(?:\s{2,}(?:v\s+|-\s+)?|\s+-\s+)(?P<b>[^\d\s\[(-].*?)\s+"
                       r"(?P<p>\d{1,2}\s*[-:]\s*\d{1,2}(?:\s*\(?(?:aet|a\.e\.t\.)\)?)?|(?:w/o|awd\.?|n/p|abd\.?|susp\.?|canc\.?))"
                       r"(?P<resto>\s+[\[(].*)?\s*$", re.I)
# nome que começa por número só com data ("9 de Octubre", "3 de Febrero", "12 de Octubre")
_LINHA_TAB = re.compile(r"^\s*(?:(?P<pos>\d{1,3})\s*[\.\)]\s*|(?P<sp>\s*))(?P<nome>(?:\d{1,2}°? de [A-Z]|[^\d\s\[\(\-=])[^\[]*?)\s+"
                        r"(?P<nums>\d{1,3}(?:\s*[-:]?\s*\d{1,3}){5,16})(?P<resto>\s*(?:\D.*)?)$")


def linha_tabela(l: str, cabecalho: str | None = None) -> dict | None:
    """Linha de tabela -> {pos, nome, j, v, e, d, gp, gc, pts, obs}. Aceita 7 números (J V E D GP GC P),
    8 (com saldo antes dos pontos) e 13 (com campanha em casa e fora). Confere V+E+D = J. Sem casar nesses formatos, tenta
    os outros que a revisão de 23/12 achou (_linha_tabela_extra). cabecalho "bonus": a tabela tem o cabeçalho "Pld W D L
    Pts Bonus Total", sem gols (peru33, PER2-002): os 5 primeiros números são J V E D P, o resto vai para a observação."""
    if cabecalho == "bonus":
        return _linha_tabela_extra(l, sem_gols=True)
    r = _linha_tabela_base(l)
    return r if r is not None else _linha_tabela_extra(l)


_CAB_BONUS = re.compile(r"\bPld\s+W\s+D\s+L\s+Pts\s+Bonus\s+Total\b", re.I)


# um número da linha de tabela: gols "50- 20" / "7-2" / "12 - 8", número com decimal ("10.50", bônus) ou negativo ("-3",
# saldo nas colunas de desempate)
_TOKEN_TAB = re.compile(r"(?P<g1>\d{1,3})(?:[-:]\s*|\s+[-:]\s+)(?P<g2>\d{1,3})(?![\d.])|(?P<dec>\d{1,3}[.,]\d{1,2})(?!\d)|(?P<int>[-+]?\d{1,4})(?![\d.,-])")
_LINHA_TAB_EXTRA = re.compile(r"^\s*(?:(?P<pos>\d{1,3})\s*[\.\)]\s*|(?P<pos2>\d{1,3})\s+(?=[^\d\s.(\[-]|\d{1,2}°? de [A-Z])|(?P<sp>\s*))"
                              r"(?P<nome>(?:\d{1,2}°? de [A-Z]|[^\d\s\[\(\-=])[^\[]*?)"
                              r"(?P<nums>(?:\s+(?:\d{1,3}(?:[-:]\s*|\s+[-:]\s+)\d{1,3}|\d{1,3}[.,]\d{1,2}|[-+]?\d{1,4})(?![\d.,]|-\d)){5,20})"
                              r"(?P<resto>\s*(?:[^\d\s-].*)?)$")


def _linha_tabela_extra(l: str, sem_gols: bool = False) -> dict | None:
    """Os formatos de tabela que o leitor não lia (revisão de 23/12/2026, item 3 do parecer):
    - posição sem ponto (" 1 Consejo Provincial   5  4  1  0   7- 2  13", ECU3-013) e com a letra O ("1O.Meteor", PER2-004);
    - sem os gols ("19  17  2  0    36", PER2-003): gols vazios;
    - pontos com bônus decimal ("17  14  3  0    48  10.50  58.50", PER2-002): os pontos são a coluna depois do D; o bônus
      e o total vão para a observação;
    - sem os pontos ("22   4   8  10   27-34", PER2-001): pontos vazios;
    - colunas de desempate depois dos pontos ("26    8  19  925  991", ARGCL-003) e números de 4 algarismos: vão para a
      observação."""
    s = re.sub(r"^(\s*\d)[O](?=\s*\.)", r"\g<1>0", l)
    s = re.sub(r"^(\s*\d{1,3}),(?=\S)", r"\1.", s)   # "10,Ferro Carril Oeste" (arg64)
    s = re.sub(r"^(\s*\d{1,3})\.-\s*", r"\1. ", s)   # "2.- Tolima" (col96)
    s = re.sub(r"(\))(?=\d)", r"\1 ", s)
    s = re.sub(r"\[\*+\d?\]", " ", s)   # "Meteor Sport Club[*]" (peru89): a marca de nota colada ao nome   # "Gimnasia y Esgrima (Buenos Aires)18  11 ..." (arghist): nome colado no número
    aprox = "~" in s   # "~21:~ 8" (arg1894): gols aproximados
    s = s.replace("~", " ") if aprox else s
    if s != l and not sem_gols and (r := _linha_tabela_base(s)) is not None:
        if aprox:
            r["obs"] = ("números aproximados na fonte (~); " + r["obs"]).strip("; ")
        r["formato_extra"] = True
        return r
    m = _LINHA_TAB_EXTRA.match(s)
    if not m:
        return None
    toks = list(_TOKEN_TAB.finditer(m.group("nums")))
    ints: list[int] = []
    gols = None
    nome_num = ""
    resto_toks: list[str] = []
    for k, t in enumerate(toks):
        if gols is None and t.group("g1") is not None and len(ints) == 5 and ints[2] + ints[3] + ints[4] == ints[1] \
                and k == 5 and not sem_gols:   # "Telefunken 20": o 1º número é do nome
            nome_num = str(ints.pop(0))
        if gols is None and t.group("g1") is not None and len(ints) == 4:
            gols = (int(t.group("g1")), int(t.group("g2")))
            resto_toks = [x.group(0) for x in toks[k + 1:]]
            break
        if t.group("int") is None or t.group("int").startswith(("-", "+")) or sem_gols and len(ints) == 5:
            resto_toks = [x.group(0) for x in toks[k:]]
            break
        ints.append(int(t.group("int")))
    if len(ints) < 4:
        return None
    j, v, e, d = ints[:4]
    if gols is not None:
        if len(ints) != 4:
            return None
        if len(resto_toks) >= 2 and re.fullmatch(r"[-+]\d{1,3}|0", resto_toks[0]) and \
                int(resto_toks[0]) == gols[0] - gols[1]:
            resto_toks = resto_toks[1:]   # o saldo ("+49", "-4", "0") antes dos pontos
        pts = int(resto_toks[0]) if resto_toks and re.fullmatch(r"\d{1,3}", resto_toks[0]) else None
        extra = resto_toks[1:] if pts is not None else resto_toks
        gp, gc = gols
    elif len(ints) == 6 and len(resto_toks) >= 2 and re.fullmatch(r"[-+]?\d{1,3}", resto_toks[0]) and \
            int(resto_toks[0]) == ints[4] - ints[5] and re.fullmatch(r"\d{1,3}", resto_toks[1]) and not sem_gols:
        gp, gc, pts = ints[4], ints[5], int(resto_toks[1])   # J V E D GP GC saldo P (o saldo negativo para a leitura de base)
        extra = resto_toks[2:]
    else:
        if len(ints) != 5 or any(x.group("g1") for x in toks) and not sem_gols:   # sem gols: J V E D P (+ bônus decimal)
            return None
        pts, gp, gc = ints[4], None, None
        extra = resto_toks
        if pts > 3 * j + 20:
            return None
    if v + e + d != j or j == 0 and pts:
        return None
    nome = (re.sub(r"\s+", " ", m.group("nome")).strip(" .") + " " + nome_num).strip()
    sigla = re.fullmatch(r"(?:[A-Z]\.){3,}[A-Z]?", nome + ".")
    if (not re.search(r"[A-Za-zÀ-ÿ]{2}", nome) and not sigla) or re.match(r"^(no|team|pos|round|fecha|group|grupo|zona)\b", nome, re.I):
        return None
    resto = (m.group("resto") or "").strip()
    if extra:
        mais = f"bônus {extra[0]}; total {extra[1]}" if sem_gols and len(extra) == 2 else "colunas a mais: " + " ".join(extra)
        resto = (mais + ("; " + resto if resto else "")).strip()
    cidade = mc.group(1) if (mc := re.search(r"\(([^)]+)\)", m.group("resto") or "")) else None
    if cidade and re.search(r"final|round|qualif|promot|releg|champion|play-?off|liguilla|stage|phase|position|group", cidade, re.I):
        cidade = None
    if cidade is None and (mc := re.search(r"\s\(([^()]+)\)$", nome)):   # "CSD Paladín "S" (Durán)": a cidade no nome
        cidade = mc.group(1)
    pos = m.group("pos") or m.group("pos2")
    if aprox:
        resto = ("números aproximados na fonte (~); " + resto).strip("; ")
    return {"pos": int(pos) if pos else None, "nome": nome, "cidade": cidade, "j": j, "v": v, "e": e, "d": d,
            "gp": gp, "gc": gc, "pts": pts, "obs": resto, "formato_extra": True}


def _linha_tabela_base(l: str) -> dict | None:
    m = _LINHA_TAB.match(l)
    if not m:
        return None
    n = [int(x) for x in re.findall(r"\d+", m.group("nums"))]
    if len(n) == 7:
        j, v, e, d, gp, gc, pts = n
    elif len(n) == 8 and (n[6] == n[4] - n[5] or n[6] == n[5] - n[4] and re.search(r"\s-\s?\d", m.group("nums"))):
        j, v, e, d, gp, gc, _, pts = n   # (saldo negativo "-1": antes caía na regra de baixo e o saldo virava os pontos)
    elif len(n) == 8 and n[1] + n[2] + n[3] == n[0]:
        j, v, e, d, gp, gc, pts = n[:7]   # coluna extra depois dos pontos (média, pontos de promédio)
    elif len(n) == 13 and n[4] + n[7] == n[1]:
        j, v, e, d, gp, gc, pts = n[0], n[1], n[2], n[3], n[10], n[11], n[12]
    else:
        return None
    if v + e + d != j:
        return None
    # pontos negativos ("8   0  0  8   7-42  -2  [-3]", bol2023:1322): o "-" separado do número de antes é o sinal (antes
    # o findall dos números tirava o sinal e os pontos ficavam 2)
    # (só com J V E D separados por espaço: no formato "9 -  7 -  2 -  0 - 26 - 11 - 25" de peru37 o "-" é separador)
    if len(n) == 7 and re.fullmatch(r"\d{1,3}(?:\s+\d{1,3}){3}\s+\d{1,3}\s*[-:]\s*\d{1,3}\s+-\s?\d{1,3}", m.group("nums").strip()):
        pts = -pts
    nome = re.sub(r"\s+", " ", m.group("nome")).strip(" .")
    sigla = re.fullmatch(r"(?:[A-Z]\.){3,}[A-Z]?", nome + ".")   # "C.U.R.C.C."
    if (not re.search(r"[A-Za-zÀ-ÿ]{2}", nome) and not sigla) or re.match(r"^(no|team|pos)\b", nome, re.I):
        return None
    resto = (m.group("resto") or "").strip()
    cidade = mc.group(1) if (mc := re.search(r"\(([^)]+)\)", resto)) else None
    return {"pos": int(m.group("pos")) if m.group("pos") else None, "nome": nome, "cidade": cidade, "j": j, "v": v, "e": e, "d": d,
            "gp": gp, "gc": gc, "pts": pts, "obs": resto}


_RODADA = re.compile(r"^\s*(?:(?:Round|Fecha|Matchday|Jornada|Rodada|Date)\s*(?P<n1>\d{1,2})\b|(?P<n2>\d{1,2})\s*(?:st|nd|rd|th|º|°|ª)?\.?\s*(?:Round|Fecha|Jornada)\b)(?P<resto>.*)$", re.I)
# mês com 3 a 10 letras e palavra inteira ("Aug", "Sept.", "August", "septiembre"), conferido com _mes (BOL1-007, 04/12/2026)
_DATA = re.compile(r"(?P<d1>\d{1,2})\s*(?:de\s+)?(?P<m1>[A-Za-z]{3,10})(?![A-Za-z])\.?(?:\s+(?:de\s+)?(?P<a1>\d{4}))?|(?P<m2>[A-Za-z]{3,10})(?![A-Za-z])\.?\s*(?P<d2>\d{1,2})(?:\s*,\s*(?P<a2>\d{4}))?|(?P<d3>\d{1,2})[/.](?P<m3>\d{1,2})(?:[/.](?P<a3>\d{2,4}))?")


_NOMES_MES = {n: i % 12 + 1 for i, n in enumerate(
    "january february march april may june july august september october november december "
    "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre "
    "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split())}
_NOMES_MES["setiembre"] = 9


def _mes(s: str) -> int | None:
    """Mês de uma abreviatura ou nome por extenso: "Aug", "Sept", "August", "setiembre". Só o começo de um nome de mês
    vale ("Junior" e "Margin" não são mês)."""
    s = s.lower().rstrip(".")
    if s in MESES:
        return MESES[s]
    if len(s) < 3:
        return None
    return next((n for nome, n in _NOMES_MES.items() if nome.startswith(s)), None)


def achar_data(s: str) -> tuple[int, int, int | None] | None:
    """(mês, dia, ano ou None) do primeiro trecho de data em s: "Apr 5", "5 Apr", "[May 3. Sun]", "5/4"."""
    for m in _DATA.finditer(s):
        if m.group("m1") and _mes(m.group("m1")) and 1 <= int(m.group("d1")) <= 31:
            return _mes(m.group("m1")), int(m.group("d1")), int(m.group("a1")) if m.group("a1") else None
        if m.group("m2") and _mes(m.group("m2")) and 1 <= int(m.group("d2")) <= 31:
            return _mes(m.group("m2")), int(m.group("d2")), int(m.group("a2")) if m.group("a2") else None
        if m.group("m3") and 1 <= int(m.group("m3")) <= 12 and 1 <= int(m.group("d3")) <= 31:
            a = m.group("a3")
            return int(m.group("m3")), int(m.group("d3")), (int(a) + (1900 if int(a) > 30 else 2000) if a and len(a) == 2 else int(a) if a else None)
    return None


# "[Dec 23]", "[Dec 23, 1997]", "[23 Dec]", "[Jul 29, Estadio Centenario]" num título (só mês e dia no começo do colchete);
# o colchete pode fechar na linha de baixo ("First Leg [May 6, Estadio ...;" + "   ref: ...]"; VEN1-003, 04/12/2026)
_DATA_TITULO = re.compile(r"\[\s*((?:[A-Za-z]{3,10}\.?\s+\d{1,2}|\d{1,2}\s+[A-Za-z]{3,10}\.?)(?:,?\s*\d{4})?)\s*(?:(?:[,;][^\]]*)?\]|[,;][^\]]*$"
                          r"|\s+(?:(?:in|at|en)\s+)?[A-ZÀ-Ý][a-zà-ÿ][^\]]*(?:\]|$)"   # "[Jul 9 Francisco Sánchez Rumoroso, ...", "[Nov 28 in Calama]" (CH-012)
                          r"|[-–]\s*(?![A-Za-z]{3,10}\.?\s*\d)[A-Za-zÀ-ÿ][^\]]*\])")   # "[Oct 16 - with professional teams]"
# (CHI2-024, 25/12/2026; não o intervalo "[May 31-Jun 7]", que é do intervalo())

# intervalo de datas: "[May 27-30]", "[Aug 31-Sep 21]", "Round 1 [Oct 31-Nov 1]" (RC5-033, VENCOPA-001, 11/12/2026)
_INTERVALO = re.compile(r"\[\s*(?P<m1>[A-Za-z]{3,10})\.?\s+(?P<d1>\d{1,2})\s*[-–]\s*(?:(?P<m2>[A-Za-z]{3,10})\.?\s+)?(?P<d2>\d{1,2})\b"
                        r"|\[\s*(?P<e1>\d{1,2})\s*[-–]\s*(?P<e2>\d{1,2})\s+(?P<n>[A-Za-z]{3,10})\b")
_DIAS_INTERVALO = 6   # até 6 dias (uma rodada de fim de semana ou de meio de semana) vale o 1º dia


def _fim_intervalo(s: str) -> tuple[int, int, None] | None:
    """Último dia de um intervalo: "[May 20-27]" -> (5, 27, None); "[May 31-Jun 7]" -> (6, 7, None)."""
    m = _INTERVALO.search(s)
    if not m:
        return None
    mes = _mes(m.group("m2") or m.group("m1")) if m.group("m1") else _mes(m.group("n"))
    dia = int(m.group("d2") if m.group("m1") else m.group("e2"))
    return (mes, dia, None) if mes and 1 <= dia <= 31 else None


def intervalo(s: str) -> tuple[bool, tuple[int, int, None] | None]:
    """(achou, data) de um intervalo de datas na linha. Intervalo de uma rodada (até 6 dias: "[May 27-30]") dá o 1º dia,
    como a rodada "Round 1 [Aug 15-16]"; intervalo maior ("Round 1 [Aug 31-Sep 21]": ida e volta da fase) não dá data
    nenhuma: os jogos ficam sem data, e não com o 1º dia (VENCOPA-001) nem com a data da fase anterior (RC5-033)."""
    m = _INTERVALO.search(s)
    if not m:
        return False, None
    if m.group("m1"):
        m1, d1, d2 = _mes(m.group("m1")), int(m.group("d1")), int(m.group("d2"))
        m2 = _mes(m.group("m2")) if m.group("m2") else m1
    else:
        m1 = m2 = _mes(m.group("n"))
        d1, d2 = int(m.group("e1")), int(m.group("e2"))
    if not m1 or not m2 or not (1 <= d1 <= 31 and 1 <= d2 <= 31):
        return False, None
    import datetime
    try:   # ano qualquer não bissexto; dezembro -> janeiro passa para o ano seguinte
        dias = (datetime.date(2001 + (m2 < m1), m2, d2) - datetime.date(2001, m1, d1)).days
    except ValueError:
        return False, None
    return True, ((m1, d1, None) if 0 <= dias <= _DIAS_INTERVALO else None)


def _inicio_intervalo(s: str) -> tuple[int, int, None] | None:
    """1º dia de um intervalo, qualquer que seja a distância: "[Aug 31-Sep 21]" -> (8, 31, None)."""
    m = _INTERVALO.search(s)
    if not m:
        return None
    mes = _mes(m.group("m1") or m.group("n"))
    dia = int(m.group("d1") if m.group("m1") else m.group("e1"))
    return (mes, dia, None) if mes and 1 <= dia <= 31 else None


def nota_intervalo(entre: tuple) -> str:
    """D-228 (Guilherme, 25/12/2026; a regra da CONCACAF de 23/12 para todas as coletas): a observação do jogo que ficou sem
    data porque a página dá só o intervalo. entre = (1º dia, último dia) em ISO."""
    br = lambda d: f"{d[8:10]}/{d[5:7]}/{d[:4]}"
    return f"data entre {br(entre[0])} e {br(entre[1])} (a página dá só o intervalo)"


# título de perna ou de jogo extra sem data ("Second Leg", "Playoff", "Replay"): os jogos de baixo não herdam a data de
# cima (BOL1-001, 11/12/2026: a final do Apertura de 1994 e o jogo extra ficavam com a data da semifinal)
_DATA_ORDINAL = re.compile(r"^(\d{1,2})(?:st|nd|rd|th)\s+([A-Za-z]{3,10})\.?,?\s*(\d{4})?(?:\s+(?:at|in)\s+.+)?$")
_SEM_DATA = re.compile(r"^\[\s*(?:dates?\s*\?|dates? unknown|unknown dates?|no dates?)\s*\]$", re.I)
_PERNA = re.compile(r"^(?:(?:First|Second|Third|1st|2nd|3rd)\.?\s+(?:Legs?|Matche?s?|Games?)|Play-?offs?|Replays?|Extra (?:Match|Game))\b", re.I)


# local antes da data ("First Leg [Ciudad del Este, Jun 16]", "[Cusco, Apr 11]"; PY-009, 08/12/2026): o grupo 1 é a data
_DATA_LOCAL = re.compile(r"\[\s*[A-ZÀ-Ý][A-Za-zÀ-ÿ .'-]+,\s*((?:[A-Za-z]{3,10}\.?\s+\d{1,2}|\d{1,2}\s+[A-Za-z]{3,10}\.?)"
                         r"(?:,?\s*\d{4})?)\s*\]")


def _colchete_de_data(s: str) -> bool:
    """Linha que é só a data entre colchetes, com o estádio ou outra nota: "[Apr 24, Estadio Centenario]" (URU2-003).
    Não é data a linha de autores que começa por um nome de mês ("[Julio 60; Marzán 40]"): fora a data, o ano e o dia
    da semana, não pode sobrar número de minuto."""
    if (ml := _DATA_LOCAL.fullmatch(s.strip())) and not _jogo(s):   # "[Cusco, Apr 11]"
        return bool(achar_data(ml.group(1)))
    m = _DATA_TITULO.match(s.strip())
    if not m or not achar_data(s) or _jogo(s):
        return False
    resto = s.strip()[len(re.match(r"\[\s*[A-Za-z]+\.?\s+\d{1,2}|\[\s*\d{1,2}\s+[A-Za-z]+\.?", s.strip()).group(0)):]
    return not re.search(r"(?<![\d.])\d{1,3}(?![\d.])", resto)


def _linha_de_data(l: str) -> bool:
    """Linha que é só data: "[Apr 5, Sun]", "Apr 5", "(5/4)", "Sunday, April 5"."""
    s = l.strip().strip("[]():").strip()
    s = re.sub(r"\s*\([^()]{1,20}\)?$", "", s)   # "Oct 10 (A vs B)" (RC5-028; o ")" final já saiu no strip)
    if not s or len(s) > 40:
        return False
    if not achar_data(s):
        return False
    if re.search(r"\d\s*-\s*\d{1,2}\s+\S", s) and _jogo(l):
        return False   # jogo entre clubes com nome de data: "3 de Febrero  2-0  12 de Octubre"
    resto = re.sub(r"\b(mon|tue|wed|thu|fri|sat|sun)[a-z]*\.?|\b\d{1,4}\b|[,\./\-]|\b(de|of)\b", " ", s, flags=re.I)
    resto = re.sub(r"\b(" + "|".join(MESES) + r")[a-z]*\.?", " ", resto, flags=re.I)
    return not resto.strip()


_GRUPO = re.compile(r"^\s*(?:\d\.\d\.\s*)?(?:Table\s*[-–]?\s*)?(?:(?P<inter>Inter\s*-?\s*(?:group|zonal|zone)s?\b.*|Group [A-Z] vs\.? Group [A-Z].*|Interzonal.*)"
                    r"|(?:Group|Grupo|Zona|Zone|Serie)\s+(?P<g>[A-Z0-9]{1,2}|Even|Odd|Par|Impar|Norte|Sur|North|South)\b[^:\[]{0,25}?)\s*:?\s*$", re.I)
_NOTA_FIM = re.compile(r"\s*(\[[^\]]*\]?|\((?!\s*\d+\s*-\s*\d+\s*pen)[^)]*\)\s*$)\s*$")


def _limpa_nome(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip(" .;,*#")).strip()


def _separa_b(b: str) -> tuple[str, str, str | None]:
    """Lado direito do jogo -> (visitante, nota, local). Corta notas entre colchetes, "at X" e colunas extras."""
    nota, local = "", None
    # RC5-499 (30/12/2026): a nota aberta com "{" no lugar do "[" ("Arg Juniors   0-0 Vélez   {at Ferro Carril Oeste]", arg98;
    # "{Marcelo A. Bielsa]", arg2015): erro de digitação da página
    if "[" not in b:
        b = re.sub(r"\{(?=[^\[\]{}]*\]\s*$)", "[", b)
    m = re.search(r"\[(.*?)\]?\s*$", b)
    if m and "[" in b:
        nota = m.group(1)
        # o "]" a mais no fim ("[at Boca Juniors, remaining 74']]", arg09; RC5-499)
        if nota.endswith("]") and nota.count("]") > nota.count("["):
            nota = nota[:-1].rstrip()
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
        # (RC5-499: com a nota inteira, "at General San Martín, abandoned at 0-2 in 74'" (arg74): o local para antes do resto)
        local = local or re.split(r",\s*(?=(?:abandon|suspend|award|remain|original|postpon|replay|stopp|interrupt)\w*)",
                                  lm.group(1), maxsplit=1, flags=re.I)[0].strip()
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
    # placar com a letra O no lugar do zero ("Deportivo Cevallos   1-O Deportivo Patate", ECU3-010, 24/12/2026)
    s = re.sub(r"(?<=\s\d)-O(?=\s)|(?<=\s\d\d)-O(?=\s)", "-0", s)
    s = re.sub(r"(?<=\s)O-(?=\d{1,2}(?:\s|$))", "0-", s)
    s = re.sub(r"\s[´`](?=\s)", " ", s)   # "San Luis       ´    1-1 Naval" (chile09): acento solto entre o clube e o placar
    s = re.sub(r"(\d{1,2}\s*-\s*\d{1,2})\s*\((\d{1,2})\s*-\s*(\d{1,2})\s*p?\)\s*p?(\s+\S.*?)\s*$", r"\1\4  [\2-\3 pen]", s)
    r = _jogo_base(s)
    # (dois placares, "U.T.C.  -  Dep. Municipal   2-2, 1-1 (Pen: 5-3)" (peru84): não é um jogo só; fica para a lista de
    # linhas não lidas)
    if r is None and (mf := _JOGO_FIM.match(s)) and not re.search(r"\d\s*[-:]\s*\d", mf.group("b")):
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
    if a.endswith(":") or re.search(r"\d\s*'", a[-5:]):
        return None   # "Goal: 0-1 58' Kempes." (mas "Saint Andrew's" é clube: arg1894, 24/12/2026)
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
        elif esp in ("wp-lp", "wp:lp", "w-l", "w:l", "+-", "+:-", "wp-lw", "wp:lw", "bt"):
            especial, gm, gv = "wo_m", None, None
        elif esp in ("lp-wp", "lp:wp", "l-w", "l:w", "-+", "-:+", "lw-wp", "lw:wp", "lt"):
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
    # "Hijos de Acosvinchos awd Deportivo Coopsol [0-3]": o placar dado só entre colchetes (PER2-006, 24/12/2026)
    if especial == "awd" and gm is None and (mo := re.fullmatch(r"\s*(\d{1,2})\s*-\s*(\d{1,2})\s*", nota)):
        nota = f"awarded {mo.group(1)}-{mo.group(2)}"
    # "Minasoro FC 4-4 Loteria del Táchira [0-3 et]": os gols da prorrogação à parte; o placar final os soma (VEN3-004)
    p90 = None
    if gm is not None and (me := re.fullmatch(r"\s*(\d{1,2})\s*-\s*(\d{1,2})\s*(?:a\.?e\.?t\.?|et)\s*", nota, re.I)):
        p90 = (gm, gv)
        gm, gv = gm + int(me.group(1)), gv + int(me.group(2))
        nota = f"com prorrogação ({p90[0]}-{p90[1]} no tempo normal)"
    return {"a": a, "b": b, "gm": gm, "gv": gv, "especial": especial, "nota": nota, "local": local, "data": data,
            "prorrogacao": bool(m.group("x")) or p90 is not None or bool(re.search(r"\baet\b|a\.e\.t|(?<!no )(?<!without )extra time", nota, re.I)),   # ("no extra time played": não, parte 3a)
            "pen_m": pm, "pen_v": pv, "placar_90": p90}


def _autores(l: str) -> str | None:
    """Linha de autores logo abaixo do jogo: "  [Stagnaro, Soria; Gaslini]" ou "  Stagnaro 10, Soria 30; Gaslini 50"."""
    s = l.strip()
    # RC5-499 (30/12/2026): a data sem o dia ("[May ?]", chile2024) também não é autor
    # (só com o "?" no lugar do dia: "[Marini]", "[Martelotti]" são autores)
    sem_dia = re.fullmatch(r"\[\s*(?:" + "|".join(MESES) + r")[a-z]*\.?\s*\?+\s*\]", s, re.I)
    if s.startswith("[") and re.search(r"[A-Za-zÀ-ÿ]{2}", s) and not _linha_de_data(s) and not _colchete_de_data(s) and \
            not sem_dia:
        return s.strip("[] ")
    return None


def _data_na_nota(nota: str) -> tuple[tuple[int, int, int | None] | None, str]:
    """RC5-413 (29/12/2026): a data própria do jogo no colchete do fim da linha ("LDU  4-1 Emelec  [Apr 16]", "[2-4 pen,
    May 13]", "[0-3 pen] [May 6]", "[Caldas on pen; Aug 27]"; jogo adiado, ecua97, ecua98, col97, col98): (dia e mês, a nota
    sem a data). Só a parte da nota que é uma data inteira (separada por vírgula, ";" ou "] ["); sem ela, (None, nota)."""
    if not nota or not re.search(r"\d", nota):
        return None, nota
    partes = re.split(r"(\s*(?:\]\s*\[|;|,)\s*)", nota)
    for k in range(len(partes) - 1, -1, -2):   # as partes estão nos índices pares; a última data vale
        p = partes[k].strip()
        # só o formato da RSSSF, o mês e o dia ("Apr 16", "May 13, 1998"); "15 de Abril" e "25 de Mayo" são estádios
        if p and re.fullmatch(r"[A-Z][a-z]{2,8}\.?\s+\d{1,2}(?:,?\s+\d{4})?", p) and _mes(p.split()[0]) and \
                (md := achar_data(p)):
            resto = partes[:max(k - 1, 0)] + partes[k + 1:] if k else partes[k + 2:]
            resto = "".join(resto).strip(" ,;[]")
            if re.fullmatch(r"(?i)(mon|tue|wed|thu|fri|sat|sun)[a-z]*\.?", resto):   # "[Apr 16, Sun]": o dia da semana
                resto = ""
            return md, resto
    return None, nota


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


# RC5-499 (30/12/2026): também "abd" ("Banfield   abd Argentinos Juniors   [abandoned at 0-0" / "Boca Juniors   3-1 Lanús
# in 7' due to rain]", arg2010; "Sport Victoria   abd ADT de Tarma   [abandoned at 0-0," / "...   ADT qualified]", peru2010)
_ABRE_NOTA = re.compile(r"\s(?:\d{1,2}\s*[-x]\s*\d{1,2}|awd|abd|w/o|o/w|n/p)\s", re.I)


def _colchete_aberto(l: str) -> int | None:
    """Coluna (com as tabulações expandidas) do "[" que fica aberto no fim da linha, ou None."""
    e = l.expandtabs(8)
    prof, col = 0, None
    for n, ch in enumerate(e):
        if ch == "[":
            if prof == 0:
                col = n
            prof += 1
        elif ch == "]" and prof:
            prof -= 1
    return col if prof else None


def nota_em_coluna(linhas: list[str]) -> list[str]:
    """RC5-465 (30/12/2026): a nota que a página quebra em várias linhas na coluna da direita, ao lado dos jogos (ou dos
    autores) de baixo ("Rangers 0-1 A. Italiano [abandoned at 0-0 in 50'; finished" / "Dep. Concepcion 1-0 Dep. Temuco
    Aug 20 at neutral venue behind" / "Coquimbo 2-1 Palestino   closed doors]", chile98; o mesmo no chile01, chile03,
    bol07, peru08, peru2017) volta inteira para o jogo que abriu o "[", e as linhas de baixo ficam só com o jogo ou os
    autores. O pedaço da direita é o texto que começa perto da coluna do "[" (até 3 antes), depois de 2 espaços ou mais, e
    não abre outro colchete; sem ele, ou com linha vazia, a nota fica como está. Antes, cada pedaço ia como nota do jogo
    da sua linha (cerca de 20 jogos) e o suspenso ficava sem a nota da D-259. Cada linha continua no seu lugar (os números
    de linha não mudam). Como o nota_em_coluna do leitor comum do Brasil (coleta/comum/rsssf.py)."""
    saida = list(linhas)
    aberta, col, n_cont = None, 0, 0   # linha de jogo com a nota aberta, coluna do "[", linhas juntadas
    for i, l in enumerate(saida):
        if aberta is not None:
            e = l.expandtabs(8).rstrip()
            m = None
            for mm in re.finditer(r"(?:^|\s{2,})(?=\S)", e):
                ini = mm.end()
                if ini >= max(col - 3, 1):
                    m = ini
                    break
            dir_ = e[m:] if m is not None else ""
            # (RC5-499: o pedaço que fecha o colchete pode trazer um placar: "[awarded 0-4; abandoned at" / "1-4 in 76']",
            # arg2-09; "[awarded 0-1, abandoned at" / "1-1 in 30']", chile09)
            if e.strip() and dir_ and not dir_.startswith("[") and \
                    (not _ABRE_NOTA.search(" " + dir_ + " ") or ("]" in dir_ and "[" not in dir_)) and n_cont < 4:
                saida[aberta] = saida[aberta].rstrip() + " " + dir_
                saida[i] = e[:m].rstrip()
                n_cont += 1
                if _colchete_aberto(saida[aberta]) is None:
                    aberta = None
                continue
            aberta = None
        if _ABRE_NOTA.search(l) and l.strip() and not l.strip().startswith("[") and (c := _colchete_aberto(l)) is not None:
            aberta, col, n_cont = i, c, 0
    return saida


def ler(linhas: list[str], ano_ini: int, ano_fim: int | None = None, fases: list[tuple[str, str]] | None = None,
        ignorar: list[str] | None = None, por_mes: bool = True, data_por_fase: bool = False,
        sem_data_intervalo: bool = False) -> tuple[list[Jogo], list[Tabela]]:
    """Jogos e tabelas de um trecho de página. fases: [(regex do título, nome da fase)]: um título que casa muda a
    fase dos jogos seguintes. ignorar: regex de linhas que não são jogo (ex.: amistosos citados no texto). por_mes: na
    temporada de dois anos, o ano sai do mês (liga de agosto a junho); as copas (copa_rsssf) usam False: a edição
    "2017/18" da Copa Argentina foi toda em 2018, e o ano segue a ordem da página. data_por_fase (copas): a fase nova sem
    data no título não herda a data da fase anterior (CHICOPA-002, VENCOPA-001, 04/12/2026; desde 11/12/2026 vale para as
    ligas também, RC5-033: o parâmetro ficou só por compatibilidade).
    D-228 (25/12/2026): o jogo com o intervalo da página tem data_intervalo, data_entre (1º e último dia) e data_aprox (a
    data de antes: o 1º dia do intervalo de até 6 dias). sem_data_intervalo (copas, copa_rsssf): o jogo já sai sem data.
    Nas ligas a data de antes fica em data (o casamento com a ESPN e o ogol, no outras_fontes de cada liga, segue igual),
    e o importador tira a data na saída quando nenhuma outra fonte deu uma (ver o importar.py de cada liga)."""
    so_tabelas = ano_fim is None and fases is None or _chamada_so_tabelas()
    ano_fim = ano_fim or ano_ini
    linhas = nota_em_coluna(linhas)   # RC5-465: a nota da coluna da direita volta para o jogo que a abriu
    jogos: list[Jogo] = []
    tabelas: list[Tabela] = []
    linhas_tab: set[int] = set()            # linhas lidas como linha de tabela
    tab_nao_lidas: list[tuple[int, str]] = []   # linhas com cara de tabela que não casaram
    secao, fase, grupo = "", "", ""
    # rodadas depois do título de uma liguilla de promoção (CHI2-004, CHI2-005, 24/12/2026): "Promotion/Relegation
    # Liguilla" e "Promotion/Relegation Playoff" (chi-2 1976-1991, triangulares e quadrangulares de 3 rodadas): as
    # rodadas ("Round 1", "Round 2"...) são da liguilla e não voltam à fase de liga. Os outros desempates seguem
    # como antes (o título de desempate do resumo no topo da página, seguido da "Round 1" da liga: arg-1 1950)
    liguilla_promocao = False
    rodadas_desempate: bool | None = None   # None: ainda sem rodada depois do título
    rodada: int | None = None
    data: str | None = None
    ano = ano_ini
    ultimo_mes: int | None = None
    tab: Tabela | None = None
    ult_jogo: Jogo | None = None
    ult_l = -10
    volta: tuple[str, str] | None = None   # (data da ida, data da volta) do último colchete "[May 20-27]" sozinho na linha
    data_int: str | None = None            # a última data lida de um intervalo (os jogos com ela ficam com data_intervalo)
    viradas = 0                            # copa de dois anos: quantas vezes o ano virou para a frente (dez -> jan)
    ult_data: str | None = None            # a última data calculada (para o dia da semana errado na página)
    dows: dict[str, int] = {}              # data -> dia da semana escrito na página
    cab: str | None = None                 # cabeçalho especial da tabela em vigor ("bonus": peru33)
    rodape: list[tuple[str, str, Jogo | None]] = []   # notas "[3] Second leg awarded 0-3, ..." (marca, texto, jogo de cima)

    def fixa_data(md: tuple[int, int, int | None], txt: str = "") -> str | None:
        """Ano de uma data sem ano (ARG2-004, 04/12/2026):
        - ano escrito: vale para os jogos seguintes só se estiver na temporada (de ano_ini a ano_fim + 1); fora dela
          (erro da página, "[Jan 8, 1932]" em 1927) vale só para a própria linha;
        - temporada de dois anos (aaaa/bb): julho a dezembro em ano_ini, janeiro a junho em ano_fim; o mês que continua
          o anterior (até 2 meses depois: "Jun" -> "Jul") fica no mesmo ano. Assim um jogo adiado fora de ordem ou uma
          zona nova que recomeça em agosto não leva o ano dos jogos seguintes;
        - copa de dois anos (por_mes=False): a 1ª data de janeiro a junho já é de ano_fim; depois o ano só vira para a
          frente (outubro a dezembro seguido de janeiro a março), até ano_fim + 1;
        - temporada de um ano: vira para o ano seguinte quando outubro a dezembro é seguido de janeiro a março com até
          3 meses de distância (fim da temporada no verão; "[Nov 1]" -> "[Mar 12]" é a 2ª zona que começa, não vira); um mês de abril em diante que não continua o anterior volta a ano_ini (a página
          recomeçou outra zona); na copa, o grupo ou a fase que recomeça em outubro a dezembro logo depois de janeiro a março
          volta o ano que tinha virado (ARGCL-001: a Copa Maradona lista os grupos um depois do outro, cada um de dezembro a
          janeiro);
        - dia da semana escrito ("[Jun 10, Sun]"): quando não bate com o ano calculado e bate com outro ano da temporada
          (de ano_ini a ano_fim + 1), vale esse ano, para a linha e para as de baixo (RC5-150, 24/12/2026: 148 jogos de 1928
          e 1930 da arg-1 iam para o ano seguinte). Cada troca fica em DIAS_TROCADOS."""
        nonlocal ano, ultimo_mes, viradas, ult_data
        mes, dia, a = md
        if a and not ano_ini <= a <= ano_fim + 1:
            ano_linha = a
        else:
            if a:
                ano = a
            elif ano_fim > ano_ini and not por_mes:
                if ultimo_mes is None and mes <= 6:
                    ano = ano_fim
                elif ultimo_mes is not None and ultimo_mes >= 10 and mes <= 3 and ano < ano_fim + 1:
                    ano += 1
                    viradas += 1
                elif ultimo_mes is not None and ultimo_mes <= 3 and mes >= 10 and viradas > 0:
                    ano -= 1   # ARGCL-001: o grupo de baixo recomeça em dezembro
                    viradas -= 1
            elif ano_fim > ano_ini:
                continua = ultimo_mes is not None and 0 <= mes - ultimo_mes <= 2
                if not (continua and ano in (ano_ini, ano_fim)):
                    ano = ano_ini if mes >= 7 else ano_fim
            elif ultimo_mes is not None and ultimo_mes >= 10 and mes <= 3 and mes + 12 - ultimo_mes <= 3:
                ano = ano_ini + 1   # virada de ano (dezembro -> janeiro)
            elif ano > ano_ini and mes >= 4 and not (ultimo_mes is not None and 0 <= mes - ultimo_mes <= 2):
                ano = ano_ini
            ultimo_mes = mes
            ano_linha = ano
        import datetime as _dt
        dow = _dia_semana(txt) if txt else None
        if dow is not None and not a:
            try:
                certo = _dt.date(ano_linha, mes, dia).weekday() == dow
            except (ValueError, TypeError):
                certo = False
            if not certo:
                cands = []
                for y in range(ano_ini, ano_fim + 2):
                    try:
                        if _dt.date(y, mes, dia).weekday() == dow:
                            cands.append(y)
                    except ValueError:
                        pass
                if cands:
                    y = min(cands, key=lambda y: (abs(y - ano_linha), y))
                    # dia da semana errado na página ("[Nov 7, Mon]" e logo depois "[Nov 7, Tue]", arg2017): só troca o ano
                    # quando a data calculada não cola na data de cima
                    perto = True
                    if ult_data:
                        try:
                            u = _dt.date.fromisoformat(ult_data)
                            # (o dia da semana só é tido por errado quando a data calculada cola na de cima, até 3
                            # dias, e a do dia da semana não; "[Mar 17, 1929 Sun]" no meio da rodada leva o ano
                            # adiante e o "[May 5, Sat]" de baixo volta a 1928: aí vale o dia da semana)
                            perto = not (abs((_dt.date(ano_linha, mes, dia) - u).days) <= 3 < abs((_dt.date(y, mes, dia) - u).days))
                        except ValueError:
                            perto = True
                    if perto:
                        DIAS_TROCADOS.append((txt.strip(), ano_linha, y))
                        ano_linha = ano = y
        # data que não existe na página (bol98 "February 29" de 1998): fica sem data, como no leitor do Brasil (RC5-046)
        try:
            iso = _dt.date(ano_linha, mes, dia).isoformat()
        except (ValueError, TypeError):
            return None
        if dow is not None and _dt.date(ano_linha, mes, dia).weekday() == dow:
            dows[iso] = dow   # só o dia da semana que bate (o errado da página não vai para o acerta_ano das ligas)
        ult_data = iso
        return iso

    def data_solta(md: tuple[int, int, int | None] | None) -> str | None:
        """A data de md pelo ano em vigor, sem mexer no estado do ano (D-228: o 1º dia do intervalo longo e o último dia de
        qualquer intervalo, só para a nota; o ano dos jogos de baixo continua como antes)."""
        nonlocal ano, ultimo_mes, viradas, ult_data
        if not md:
            return None
        guarda = (ano, ultimo_mes, viradas, ult_data, len(DIAS_TROCADOS))
        try:
            return fixa_data(md)
        finally:
            ano, ultimo_mes, viradas, ult_data, n_ = guarda
            del DIAS_TROCADOS[n_:]

    def entre(ini: str | None, s: str) -> tuple | None:
        """(1º dia, último dia) do intervalo da linha s, com o 1º dia já calculado (ini)."""
        if not ini:
            return None
        fim = data_solta(_fim_intervalo(s))
        return (ini, fim if fim and fim >= ini else ini)

    int_entre: tuple | None = None   # (1º dia, último dia) do último intervalo lido (D-228)
    int_curto = False                # o último intervalo lido dava data antes da D-228 (até 6 dias, ou o colchete sozinho)
    pular: set[int] = set()   # linhas de continuação dos autores, já juntadas à linha de cima
    for i, l in enumerate(linhas):
        if i in pular:
            continue
        s = l.strip()
        if not s:
            if tab is not None:
                cab = None
            tab = None
            continue
        if ignorar and any(re.search(p, s, re.I) for p in ignorar):
            continue
        if _CAB_BONUS.search(s):   # "Pos Team  Pld  W  D  L  Pts  Bonus  Total" (peru33, PER2-002)
            cab = "bonus"
        r = linha_tabela(l, cab)
        if r:
            if tab is None or (tabelas and tabelas[-1] is not tab):
                tab = Tabela(i, secao, fase, grupo=grupo)
                tabelas.append(tab)
            tab.linhas.append(r)
            linhas_tab.add(i)
            continue
        if tab is not None and re.match(r"^[-=_\s]+$", s):
            linhas_tab.add(i)
            continue   # traço dentro da tabela
        tab = None
        if _SEM_DATA.match(s):   # "[dates?]" (venez45): os jogos de baixo ficam sem data, não com a de cima
            data = None
            continue
        # nota de rodapé "[3] Second leg awarded 0-3, ...": vai para o jogo marcado "[3]", não para o jogo de cima (PER3-002,
        # 24/12/2026); sem jogo com a marca na nota, fica com o de cima só se a linha dele tem a marca "[3]" (antes ia para o
        # de cima sempre: no peru2019 o "awarded 0-3" do Carlos Stein caía no ADT x Agomarca)
        if (mr_ := _RODAPE.match(s)):
            perto = ult_jogo if ult_jogo is not None and (i - ult_l) <= 2 and _NOTA_KW.search(s) and \
                f"[{mr_.group(1)}]" in (ult_jogo.texto or "") else None
            rodape.append((mr_.group(1), s, perto))
            if perto is not None:
                ult_l = i
            continue
        if ult_jogo is not None and s.startswith("[") and (i - ult_l) <= 2 and not _colchete_de_data(s):
            if _NOTA_KW.search(s):
                ult_jogo.nota = (ult_jogo.nota + " " + s.strip("[] ")).strip()
                # (RC5-413: o "[Oct 3 - postponed from Aug 18-20 ...]" da linha de baixo, ecua06, NÃO muda a data aqui: com
                # a data nova o jogo perdia a ligação com a ESPN, que o dá em 20/08, e com ela hora, estádio e os gols com
                # minuto; fica para a correção da liga)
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
                    rodadas_desempate = None
                    liguilla_promocao = bool(re.search(r"^Promotion/Relegation (Liguilla|Play-?off)\b|^Liguilla (de )?Promoci", s, re.I))
                    if nome_fase != fase:
                        grupo = ""
                        rodada = None   # o mata-mata não herda a rodada da liga (PE-009, 08/12/2026)
                        data = None     # nem a data da fase anterior (antes só nas copas; RC5-033, 11/12/2026)
                    fase = nome_fase
                    break
        # data entre colchetes no título da fase ou do jogo de ida e volta ("Final [Dec 23]:", "First Leg [Jul 29]",
        # "Semifinals [Jun 28]"): vale para os jogos de baixo (antes eles herdavam a data do último jogo da liga; AR-023,
        # UY-014, CH-012, CO-008, PY-009, PE-009, EC-009, 23/11/2026)
        if len(s) < 100 and not s.startswith(("NB", "(")) and not _jogo(l) and not _RODADA.match(s):
            achou, md = intervalo(s)
            if achou:   # "First Leg [May 27-30]", "[Jul 17-18]": 1º dia ou sem data (intervalo longo)
                if s.startswith("["):
                    # colchete sozinho antes de um confronto (Copa Chile 2009: "[May 20-27]" + "A  3-0  0-3  B"): a ida no 1º
                    # dia e a volta no último, qualquer que seja a distância
                    data = data_int = fixa_data(achar_data(s), s)
                    fim = _fim_intervalo(s)
                    dv = fixa_data(fim) if fim and data else None
                    volta = (data, dv) if dv and dv != data else None
                    int_entre = (data, dv if dv and dv >= data else data) if data else None   # D-228
                    int_curto = True
                    continue
                # D-228 (25/12/2026): o jogo de baixo fica sem data, com o intervalo na nota; o 1º dia do intervalo longo
                # sai sem mexer no ano dos jogos de baixo (antes ele não era lido)
                data = data_int = fixa_data(md, s) if md else data_solta(_inicio_intervalo(s))
                int_entre, int_curto = entre(data, s), bool(md)
            elif _PERNA.match(s) and "[" not in s:
                md = achar_data(s)   # "First Leg (May 23)" (arg2-06); "Second Leg" / "Playoff" sem data: sem data
                data = fixa_data(md, s) if md else None
            elif (mt := _DATA_ORDINAL.match(s)) and (mes := _mes(mt.group(2))):   # "9th Feb, 1930 at River Plate" (arg29)
                data = fixa_data((mes, int(mt.group(1)), int(mt.group(3)) if mt.group(3) else None), s)
                continue
        if _colchete_de_data(s):   # "[Apr 24, Estadio Centenario]": data dos jogos de baixo (URU2-003)
            ml = _DATA_LOCAL.fullmatch(s.strip())   # "[Cusco, Apr 11]": só a data, sem o local
            data = fixa_data(achar_data(ml.group(1) if ml else s), s)   # o ano pode vir depois ("[Jan 16, 1927 Sun]")
            continue
        if len(s) < 100 and not s.startswith(("[", "NB", "(")) and not _jogo(l) and                 (ml := _DATA_LOCAL.search(s)) and (md := achar_data(ml.group(1))):   # "First Leg [Ciudad del Este, Jun 16]"
            data = fixa_data(md, ml.group(0))
        if len(s) < 100 and not s.startswith(("[", "NB", "(")) and not _jogo(l) and \
                (mt := _DATA_TITULO.search(s)) and (md := achar_data(mt.group(0))):
            data = fixa_data(md, mt.group(0))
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
                if rodadas_desempate is None:
                    rodadas_desempate = liguilla_promocao   # ("First Round [Jan 17]" + "Round 2": chile90)
                if not rodadas_desempate:
                    fase = ""
            achou, md = intervalo(resto)   # "Round 1 [Aug 31-Sep 21]": sem data (VENCOPA-001)
            md = md if achou else achar_data(resto)
            data = fixa_data(md, resto) if md else None
            if achou:   # D-228: os jogos da rodada ficam sem data, com o intervalo na nota
                int_curto = bool(data)
                data = data_int = data if data else data_solta(_inicio_intervalo(resto))
                int_entre = entre(data, resto)
            # "Round 1: 16 Aug  Atlanta 3-3 Boca" (jogo na mesma linha) não acontece; segue
            continue
        if _linha_de_data(s):
            md = achar_data(s)
            data = fixa_data(md, s) if md else data
            continue
        j = _jogo(l)
        if j:
            # RC5-413: a data própria no colchete do fim da linha (jogo adiado) vale só para o jogo, antes da data da rodada
            md_nota, nota_sem = _data_na_nota(j["nota"]) if not j["data"] else (None, j["nota"])
            if md_nota and (dn := data_solta(md_nota)):
                j["data"], j["nota"] = md_nota, nota_sem
                d = dn
            else:
                d = fixa_data(j["data"]) if j["data"] else data
            # D-228 (25/12/2026): data herdada de um intervalo (o mesmo objeto da data do intervalo: uma data exata de mesmo
            # valor lida depois não conta) -> sem data, com o intervalo em data_entre
            no_int = bool(d) and d is data_int and not j["data"]
            ult_jogo = Jogo(i, j["a"], j["b"], j["gm"], j["gv"], rodada,
                            None if no_int and (sem_data_intervalo or not int_curto) else d, secao, fase, grupo, j["especial"],
                            j["nota"], j["local"],
                            pen_m=j["pen_m"], pen_v=j["pen_v"], prorrogacao=j["prorrogacao"], texto=s,
                            data_volta=volta[1] if volta and d and volta[0] == d and not j["data"] else None,
                            data_intervalo=no_int,
                            dia_semana=dows.get(d) if d and not j["data"] and not no_int else None, placar_90=j["placar_90"],
                            data_entre=int_entre if no_int else None, data_aprox=d if no_int and int_curto else None)
            jogos.append(ult_jogo)
            ult_l = i
            continue
        # outra linha: título de seção (curto) ou texto
        motivo = _nao_lida(s)
        if motivo == "linha de tabela não lida":
            tab_nao_lidas.append((i, s))
        elif motivo and not so_tabelas:   # linha com placar que o leitor não leu: o importador trata ou lista com o motivo
            NAO_LIDAS.append((s, motivo))
        if len(s) < 100 and not s.startswith("."):
            secao = s
            if re.search(r"(round|fecha|jornada)\b", s, re.I) is None:
                rodada = rodada if re.match(r"^\[", s) else rodada
            # título de playoff fora das fases da liga ("Zonal Playoff", ecu-3 2004-2006): o mata-mata de baixo não herda a
            # rodada nem a data da fase de grupos (parte 3a do parecer de 23/12/2026)
            if re.fullmatch(r"(?:[A-Za-z]+\s+)?Play-?offs?\s*:?", s, re.I):
                rodada = data = None
        ult_jogo = None
    # linha com cara de tabela que não casou, no meio ou na beira de uma tabela lida (a que "para" a tabela: "1O.Meteor",
    # V+E+D diferente de J); as de um bloco sem nenhuma linha lida (promédio, fair play, tabela de outro formato) não avisam
    for i, s in tab_nao_lidas:
        perto = [k for k in range(i - 2, i + 3) if k != i and k in linhas_tab]
        if perto:
            NAO_LIDAS.append((s, "linha de tabela não lida"))
    for marca, txt, perto in rodape:
        marcados = [j for j in jogos if re.fullmatch(r"\s*\[?" + marca + r"\]?\s*", j.nota or "")]
        for j in marcados:
            j.nota = _RODAPE.match(txt).group(2).strip()
        if not marcados and perto is not None:   # como antes: a nota vai para o jogo de cima
            perto.nota = (perto.nota + " " + txt.strip("[] ")).strip()
    for j in jogos:
        oficial(j)
        j.nota = _repetido(j)
    _continuados(jogos)
    return [j for j in jogos if j.especial != "duplicado"], tabelas


_MOTIVO_EN = {"rain": "chuva", "fog": "neblina", "bad light": "falta de luz"}


def _repetido(j: Jogo) -> str:
    """RC5-499 (30/12/2026): "originally abandoned (due to rain)" na nota do jogo jogado de novo (o primeiro, suspenso, não
    está na página: "Magallanes 0-0 Dep. Melipilla [May 21; originally abandoned due to rain]", chile98) vira a nota em
    português do _continuados: "jogo repetido (o primeiro foi suspenso por chuva)". Só o jogo com placar e sem decisão."""
    m = re.fullmatch(r"\s*originally abandoned(?: due to (rain|fog|bad light))?\s*", j.nota or "", re.I)
    if not m or j.especial or j.gm is None:
        return j.nota
    motivo = _MOTIVO_EN.get((m.group(1) or "").lower())
    return f"jogo repetido (o primeiro foi suspenso{' por ' + motivo if motivo else ''})"


def _continuados(jogos: list[Jogo]) -> None:
    """Jogo suspenso e continuado depois aparece duas vezes na página: fica a linha da continuação (placar final),
    com a nota da suspensão; a primeira vira "duplicado" e sai."""
    for i, j in enumerate(jogos):
        if not re.search(r"suspend|interrupt|abandon", j.nota, re.I) or j.gm_of is not None:
            continue
        continuado = re.search(r"continu|resum|complet|finished on|played on", j.nota, re.I)
        for k in jogos[i + 1:i + 400]:
            if k.mandante == j.mandante and k.visitante == j.visitante and k.especial != "duplicado":
                if continuado:   # a segunda linha traz o placar final do mesmo jogo
                    k.nota = (j.nota + "; " + k.nota).strip("; ")
                    k.gols_texto = k.gols_texto or j.gols_texto
                    j.especial = "duplicado"
                    # D-259: a data da linha da suspensão fica no jogo (num jogo suspenso duas vezes, vale a 1ª)
                    if j.data_inicio or j.data:
                        k.data_inicio = j.data_inicio or j.data
                else:            # suspenso e jogado de novo: o primeiro fica como abandonado, sem valer
                    j.especial = "abd"
                    # (RC5-499: o de baixo dado fora de campo, "Central Norte 0-3 Boca Juniors [awarded]" (arg74), não foi
                    # jogado de novo: sem a nota de jogo repetido)
                    if not (re.search(r"\baward", k.nota or "", re.I) or k.especial in ("awd", "wo_m", "wo_v")):
                        k.nota = (k.nota + "; jogo repetido (o primeiro foi suspenso)").strip("; ")
                break


# ------------------------------------------------------------------------------------------------ jogo suspenso (D-259)

# D-259 (Guilherme, 29/12/2026; o critério do QU-005, que era só das arg-1, arg-2 e arg-3, vira regra comum): jogo suspenso
# e completado em outro dia fica com a data em que COMEÇOU e a nota "suspenso em DD/MM/AAAA e completado em DD/MM/AAAA", no
# lugar do texto em inglês da página sobre a suspensão (RC5-421). Formas na página da RSSSF:
# - duas linhas (a da suspensão e a da continuação), que o leitor junta (_continuados, Jogo.data_inicio);
# - uma linha na data do início, com "continued (on) Mar 14", "remaining 12 on Sep 21", "remaining time on 17 Apr",
#   "completed Nov 23" na nota;
# - uma linha na data do fim, com "abd 2-0 53m Mar 6, rem 37m Mar 7" na nota;
# - as duas datas na nota ("stopped Apr 19 due to bad light, finished Apr 20", col98).
# Só jogo com placar e sem decisão fora de campo; "not continued" e o resto que não foi jogado ("but ... not showed up",
# "withdrew") ficam como estão.
_MES_EN = {m: i + 1 for i, m in enumerate("jan feb mar apr may jun jul aug sep oct nov dec".split())}
_DIA_MES = r"(?:(?P<mo>[A-Z][a-z]{2})[a-z]*\.?\s+(?P<di>\d{1,2})\b|(?P<di2>\d{1,2})\s+(?P<mo2>[A-Z][a-z]{2})[a-z]*\b)"
_CONT = re.compile(r"(?:continued|completed|resumed|finished|remaining\s+(?:\d+\s*'?\s*m?(?:in|inutes)?|time))\s+(?:on\s+|in\s+)?"
                   + _DIA_MES + r"(?:,\s*(?P<ano>\d{4}))?", re.I)
_ABD_REM = re.compile(r"\babd\b[^\]]*?\b([A-Z][a-z]{2})[a-z]*\.?\s+(\d{1,2})\b[^\]]*?\brem\w*\s+\d+\s*'?m?\s+(?:on\s+)?"
                      r"([A-Z][a-z]{2})[a-z]*\.?\s+(\d{1,2})\b", re.I)
# a data do início escrita na nota, antes da continuação ("stopped Apr 19 due to bad light, finished Apr 20")
_INI_NOTA = re.compile(r"\b(?:suspended|stopped|abandoned|interrupted)\s+(?:on\s+)?" + _DIA_MES, re.I)
_SUSPENSO = re.compile(r"suspend|interrupt|abandon|\babd\b|\bstopped\b", re.I)
_NAO_SUSPENSO = re.compile(r"not continued|not showed|not show up|didn.t show|withdrew|annul", re.I)


def _mes_dia(m) -> tuple[int, int] | None:
    mo = (m.group("mo") or m.group("mo2") or "").lower()[:3]
    di = m.group("di") or m.group("di2")
    return (_MES_EN[mo], int(di)) if mo in _MES_EN and di else None


def _dia_antes(mo: int, di: int, ref):
    """A data de dia/mês dados que vem antes de ref (ou é ref), no máximo um ano antes."""
    import datetime as _dt
    try:
        return _dt.date(ref.year if (mo, di) <= (ref.month, ref.day) else ref.year - 1, mo, di)
    except ValueError:
        return None


def _dia_depois(mo: int, di: int, ref, ano: int | None = None):
    import datetime as _dt
    try:
        return _dt.date(ano, mo, di) if ano else _dt.date(ref.year if (mo, di) >= (ref.month, ref.day) else ref.year + 1, mo, di)
    except ValueError:
        return None


def data_suspenso(x, data: str | None, gm, esp: str) -> tuple[str | None, str]:
    """(data do jogo, nota) pela D-259; nota vazia quando o jogo não é suspenso e completado depois. x é o Jogo da página
    (ou qualquer objeto com nota, data e data_inicio); data, a data que o importador ia gravar (a da página ou a de outra
    fonte, como a ESPN); gm e esp, o placar e o resultado especial que vão para o pacote. Era o data_suspenso das arg-1,
    arg-2 e arg-3 (QU-005, 29/12/2026, parte 4), aqui com "remaining time on", o dia antes do mês ("17 Apr"), "finished" e
    as duas datas na nota."""
    import datetime as _dt
    if not x or not data or gm is None or esp:
        return data, ""
    nota = getattr(x, "nota", "") or ""
    fim = _dt.date.fromisoformat(data)
    x_data = getattr(x, "data", None)
    if getattr(x, "data_inicio", None):   # duas linhas: a da suspensão e a da continuação (a data do jogo)
        ini_pag = _dt.date.fromisoformat(x.data_inicio)
        if ini_pag > fim:   # a linha da continuação ficou com o ano errado (1925 Colegiales x Nueva Chicago: "continued
            # on Jun 29, 1926" gravado em 1925): vale o início da página e o fim é o 1º dia/mês depois dele
            fim2 = _dia_depois(fim.month, fim.day, ini_pag)
            if fim2 and fim2 > ini_pag:
                return ini_pag.isoformat(), f"suspenso em {ini_pag:%d/%m/%Y} e completado em {fim2:%d/%m/%Y}"
            return data, ""
        ini = _dia_antes(ini_pag.month, ini_pag.day, fim)
        if ini and ini < fim:
            return ini.isoformat(), f"suspenso em {ini:%d/%m/%Y} e completado em {fim:%d/%m/%Y}"
        return data, ""
    if not _SUSPENSO.search(nota) or _NAO_SUSPENSO.search(nota):
        return data, ""
    if (m := _ABD_REM.search(nota)) and m.group(1).lower() in _MES_EN and m.group(3).lower() in _MES_EN:
        ini = _dia_antes(_MES_EN[m.group(1).lower()], int(m.group(2)), fim)
        fim_ = _dia_antes(_MES_EN[m.group(3).lower()], int(m.group(4)), fim)
        if ini and fim_ == fim and ini < fim:   # a linha está na data do fim
            return ini.isoformat(), f"suspenso em {ini:%d/%m/%Y} e completado em {fim:%d/%m/%Y}"
        return data, ""
    if (m := _CONT.search(nota)) and (md := _mes_dia(m)):
        mi = _INI_NOTA.search(nota[:m.start()])
        if mi and (mdi := _mes_dia(mi)):   # as duas datas na nota: valem elas, qualquer que seja a data da linha
            cands = []
            for a in (fim.year - 1, fim.year, fim.year + 1):
                try:
                    cands.append(_dt.date(a, *mdi))
                except ValueError:
                    pass
            ini = min(cands, key=lambda d: abs((d - fim).days), default=None)   # o dia/mês mais perto da data da linha
            cont = _dia_depois(*md, ini) if ini else None
            if ini and cont and cont > ini and (cont - ini).days < 366:
                return ini.isoformat(), f"suspenso em {ini:%d/%m/%Y} e completado em {cont:%d/%m/%Y}"
            return data, ""
        cont = _dia_depois(*md, fim, int(m.group("ano")) if m.group("ano") else None)
        if cont and cont > fim:   # a linha está na data do início
            return data, f"suspenso em {fim:%d/%m/%Y} e completado em {cont:%d/%m/%Y}"
        # a data do jogo é a do fim, que veio de outra fonte (a ESPN: "jogo adiado"); a da página (a da rodada) é o início
        if cont and cont == fim and x_data and x_data < data:
            ini = _dt.date.fromisoformat(x_data)
            if (fim - ini).days < 366:
                return x_data, f"suspenso em {ini:%d/%m/%Y} e completado em {fim:%d/%m/%Y}"
    return data, ""


# o trecho da nota da página que fala da suspensão (sai da observação quando a nota em português entra: RC5-421)
_FALA_SUSPENSAO = re.compile(r"suspend|interrupt|abandon|\babd\b|\bstopped\b|continu|complet|resum|remaining|\brem\b|finished",
                             re.I)
_MINUTO = re.compile(r"\b(?:at|in)\s+(\d{1,3}(?:\+\d{1,2})?)(?![\d:+-]|\s*[-:]\s*\d|\s*sec)", re.I)


def _minuto_suspensao(nota: str) -> str | None:
    """O minuto da suspensão na nota da página ("Suspended in 42'", "abandoned at 1:2 in 76m", "abandoned in 90+1"), só no
    trecho entre a suspensão e a continuação."""
    ms = re.search(r"suspend|interrupt|abandon|\babd\b|\bstopped\b", nota or "", re.I)
    if not ms:
        return None
    resto = nota[ms.end():]
    mc = re.search(r"continu|complet|resum|remaining|\brem\b|finished|;|\]", resto, re.I)
    m = _MINUTO.search(resto[:mc.start()] if mc else resto)
    return m.group(1) if m else None


def sem_suspensao(nota: str) -> str:
    """A nota da página sem o trecho da suspensão (RC5-421): cada parte (separada por ";" ou "][") que fala da suspensão ou
    da continuação sai, a partir da palavra (fica o que vem antes: "at Atlanta Suspended in 43'" -> "at Atlanta")."""
    partes = []
    for p in re.split(r"\s*(?:;|\]\s*\[)\s*", nota or ""):
        # (a punição escrita junto, "..., remaining 5m on Aug 3 at Juan Pasquale, Riestra 20 points deducted in next
        # season", arg-3 2016/17; RC5-421, 30/12/2026): fica, em português
        if (md := re.search(r",\s*([A-Z][\w .'-]+?)\s+(\d+)\s+points?\s+deducted\s+in\s+(?:the\s+)?next\s+season", p)):
            partes.append(f"{md.group(1)} com {md.group(2)} pontos a menos na temporada seguinte")
            p = p[:md.start()]
        if (m := _FALA_SUSPENSAO.search(p)):
            p = p[:m.start()]
        p = p.strip(" ,.;:()[]")
        if p:
            partes.append(p)
    return "; ".join(partes)


def suspenso(x, data: str | None, gm, esp: str, obs: list[str], cru: str | None = None) -> tuple[str | None, list[str]]:
    """D-259 no importador (ligas e copas): (data, observações) do jogo, com a data em que ele começou e a nota "suspenso
    em ... e completado em ..." (com o minuto da suspensão, quando a página dá: "suspenso em 30/05/1936 (aos 42') e
    completado em 29/06/1936") no lugar do texto da página sobre a suspensão (RC5-421). cru: o texto da nota da página
    como entrou em obs (a copa_rsssf tira antes o local e os pênaltis); por padrão, x.nota. Sem suspensão, nada muda."""
    nova, nota = data_suspenso(x, data, gm, esp)
    if not nota:
        return data, obs
    obs = list(obs)
    if nova == getattr(x, "data", None):   # não foi adiado: começou na data da página e terminou na da ESPN
        obs = [o for o in obs if not o.startswith("jogo adiado: data da ESPN")]
    pag = getattr(x, "nota", "") or ""
    cru = pag if cru is None else cru
    if cru:
        limpo = sem_suspensao(cru)
        obs = [limpo if o == cru else o for o in obs]
    if (mi := _minuto_suspensao(pag)):
        nota = nota.replace(" e completado", f" (aos {mi}') e completado", 1)
    obs.append(nota)
    return nova, obs


_MATA_MATA = {"Oitavas de final", "Quartas de final", "Semifinal", "Final", "Desempate do título", "Desempate do 2º lugar",
              "Desempate do rebaixamento"}
_NOTA_KW = re.compile(r"suspend|abandon|award|won the points|annul|not played|replay|forfeit|walk ?over|deducted|lost the points|"
                      r"interrupt|continued|postponed|finished at|played (at|on)|was given", re.I)


_RODAPE = re.compile(r"^\[(\d{1,2})\]\s*([A-Za-z].*)$")
_DIAS = ["monday", "tuesday", "wednesday", "thursday", "friday", "saturday", "sunday"]
DIAS_TROCADOS: list[tuple[str, int, int]] = []   # (texto da data, ano calculado, ano pelo dia da semana)


def _dia_semana(txt: str) -> int | None:
    """Dia da semana escrito junto da data ("[Jun 10, Sun]", "[Mar 18 We]", "Sunday, April 5"): 0 = segunda. Só no
    colchete da data, quando há colchete; a palavra tem de ser o começo do nome do dia (2 letras ou mais) e não um mês."""
    m = re.search(r"\[([^\]]*)\]?", txt)
    seg = m.group(1) if m else txt
    for w in re.findall(r"[A-Za-z]+", seg):
        wl = w.lower()
        if len(wl) < 2 or wl in MESES or (len(wl) >= 3 and _mes(wl)):
            continue
        achou = [k for k, n in enumerate(_DIAS) if n.startswith(wl)]
        if len(achou) == 1:
            return achou[0]
    return None


NAO_LIDAS: list[tuple[str, str]] = []   # (linha, motivo): linhas com placar ou de tabela que ler() não leu


_PARECE_PLACAR = re.compile(r"(?<![\d./:'-])(\d{1,2}\s*[-:]\s*(?:\d{1,2}|O(?![A-Za-z]))|O\s*-\s*\d{1,2})(?![\d./:'-])|\s(?:awd|w/o|n/p|abd|bt|lt|drw)\.?\s", re.I)
_PROSA = re.compile(r"\b(won|beat|beaten|lost|drew|against|after|were|was|is|are|the|and|with|on aggregate|aggregate|"
                    r"replay(ed)?|scored|leading|led|qualified|promoted|relegated|champions?|winners?|because|due|title|"
                    r"points?|goals?|minutes?|by|from|for|between|of|to|in|at|played|match(es)?|games?)\b", re.I)
_TABELA_LIKE = re.compile(r"^\s*\d{1,3}\s*[.)]?\s*[A-Za-zÀ-ÿ\"'].*?(?:\s+\d{1,3}(?:[-:]\s*\d{1,3})?){4,}")


def _chamada_so_tabelas() -> bool:
    """A chamada de ler() só usa as tabelas ("tabelas += rsssf_sul.ler(...)[1]" nos ler_rsssf das ligas): as linhas de
    jogo não lidas desse trecho não avisam (o trecho dos jogos é outro)."""
    import linecache
    try:
        f = sys._getframe(2)
    except ValueError:
        return False
    return bool(re.search(r"rsssf_sul\.ler\(.*\)\[1\]", linecache.getline(f.f_code.co_filename, f.f_lineno)))


def _nao_lida(s: str) -> str:
    """Motivo, quando a linha que sobrou (não é jogo, tabela, data, rodada nem nota lida) tem cara de jogo ou de linha de
    tabela: "linha com placar não lida" / "linha de tabela não lida". Vazio para título e texto."""
    if not s or s.startswith(("[", "(", "NB", "N.B", "Note", "*", "-", "=", "_", "+", ".")) or len(s) > 160:
        return ""
    if _TABELA_LIKE.match(s):
        return "linha de tabela não lida"
    m = _PARECE_PLACAR.search(s)
    if not m:
        return ""
    antes, depois = s[:m.start()], s[m.end():]
    if not re.search(r"[A-Za-zÀ-ÿ]{2}", antes):
        return ""
    # texto corrido ("Then, Flores Athletic 0:1 ..."), lista de gols com minuto ("Juan Bescos  83m 1-3 (pen)") ou
    # escalação ("Menseguez 76m)), 10-Manuel Lanzini")
    if "," in antes or re.search(r"\d\s?m\b|\d'", antes) or re.match(r"^(then|and|but|so|later|also)\b", s, re.I):
        return ""
    # sequência de pênaltis ou de gols ("Pablo Lima (saved)  1-1, Julio Mozzo  1-2;", "Colo Colo:  Fernández 1-0, ..."),
    # escalação ("Liverpool: 23-Oscar Ustari; ...") e frase que começa em minúscula ("awarded 0-2 against them.")
    if re.search(r"\d\s*-\s*\d+\)?[,;]\s|\(\d{1,2}-\d{1,2}\);?\s*$|\((?:saved|missed|held|wide|post|bar)\)|\btaken\b", s, re.I) or ":" in antes or \
            s[:1].islower() and (_PROSA.search(s) or "  " not in s):
        return ""
    if not re.search(r"[A-Za-zÀ-ÿ]{2}", depois) and not re.search(r"\S\s{2,}\S|[A-Za-zÀ-ÿ.)]\s+[-–]\s+\S", antes.strip()):
        return ""
    if _PROSA.search(antes) or len(antes.split()) > 8:
        return ""
    return "linha com placar não lida"


def conferir_nao_lidas(aceitas: dict[str, str] | None = None, limpar: bool = True) -> list[str]:
    """Para o importador, no fim (revisão de 23/12/2026, item 7: "o importador deve parar em toda linha com placar que não
    lê"): as linhas de NAO_LIDAS que não estão em `aceitas` (texto da linha -> motivo, na explicacoes.py da competição).
    Sobrou alguma: imprime e sai com erro. Devolve as aceitas que não apareceram (lista velha). Com a variável de ambiente
    RSSSF_NAO_LIDAS=avisar (só para medir, na conferência dos consertos), imprime e segue."""
    import os
    aceitas = aceitas or {}
    vistas = dict.fromkeys(NAO_LIDAS)
    falta = [(s, m) for s, m in vistas if s not in aceitas]
    sobra = [s for s in aceitas if s not in {x for x, _ in vistas}]
    if os.environ.get("RSSSF_NAO_LIDAS") == "avisar":
        if falta:
            print(f"LINHAS NÃO LIDAS ({len(falta)}), só aviso (RSSSF_NAO_LIDAS=avisar)")
        return sobra
    if limpar:
        NAO_LIDAS.clear()
    if falta:
        print(f"LINHAS NÃO LIDAS ({len(falta)}): leia direito ou liste com o motivo (LINHAS_NAO_LIDAS em explicacoes.py)")
        for s, m in falta:
            print(f"  {m}: {s!r}")
        raise SystemExit(f"{len(falta)} linhas com placar ou de tabela não lidas")
    return sobra


def oficial(j: Jogo) -> None:
    """Placar oficial a partir da nota: "Awarded 2-0", "won the points (0-1)", "awarded 1-0 to X". Na ordem mandante-visitante.
    Sem placar: "awarded wp-lp" e "X lost the points" viram W.O. (vitória sem gols, como a tabela conta);
    "Suspended ...; not continued" sem decisão: vale o placar do momento (é o que as tabelas dos anos 1990 contam)."""
    m = re.search(r"awarded\s*\(?(wp\s*[-:]\s*lp|lp\s*[-:]\s*wp)", j.nota, re.I)
    if m:
        j.especial = "wo_m" if m.group(1).lower().startswith("wp") else "wo_v"
        return
    # derrota dada aos dois ("both awarded 0-3", "awarded 0-3 loss to both", "were both awarded a 0-3 loss"): sem vencedor,
    # sem placar oficial (PER2-012, PER3-003, 24/12/2026)
    if re.search(r"\bboth\b", j.nota, re.I) and re.search(r"award|\blos[st]\b|\bloss\b", j.nota, re.I):
        if j.gm is not None:   # o placar de campo vai para a nota: sem placar, a campanha não o conta como jogo jogado
            j.nota = f"placar em campo {j.gm}-{j.gv}; {j.nota}"
        j.especial, j.ambos_perdem, j.gm_of, j.gv_of, j.gm, j.gv = "awd", True, None, None, None, None
        return
    # "JVC FC awd Paladín 'S' [awarded to Paladín 'S']", "[awarded to Pasto, originally 1-1]": vitória dada sem placar
    # (ECU3-011, 24/12/2026); o "originally 1-1" é o placar de campo, não o dado (antes virava o placar oficial)
    # (RC5-465, 30/12/2026: com a nota inteira, o motivo vem junto, "awarded to Santa Cruz because Franklin Añez ...": o
    # nome para antes de "because", "as", "since"...)
    m = re.search(r"awarded to\s+([^,;\]\d][^,;\]]*?)\s*(?:[,;(]|\s(?:because|as|since|due|after|for|when|but|who)\b|$)",
                  j.nota, re.I)
    # (não vale "a penalty awarded to X", "penalty kick was awarded to", "titles were awarded to", "remaining matches were
    # awarded to", "second leg was awarded to": não é o resultado deste jogo)
    if m and re.search(r"(penalt|kick|title|remaining|subsequent|leg)\w*\s+(?:\w+\s+){0,2}$", j.nota[:m.start()], re.I):
        m = None
    if m and j.gm_of is None and "?" not in m.group(1):   # "awarded to Aviación?" (peru00): a dúvida da página fica
        quem = set(chave(m.group(1)).split())
        casa = bool(quem) and quem <= set(chave(j.mandante).split())
        fora = bool(quem) and quem <= set(chave(j.visitante).split())
        if casa != fora:
            j.especial = "wo_m" if casa else "wo_v"
            return
    # "Nacional Táchira  3-0  Carabobo FC  [awarded; originally 1-1]": a linha traz o placar dado e a nota o de campo (antes o
    # "originally 1-1" virava o placar oficial); fica oficial = o da linha, de campo = o "originally"
    mo = re.search(r"\boriginally\s+(\d{1,2})\s*[-:]\s*(\d{1,2})", j.nota, re.I)
    if mo and j.gm is not None and re.search(r"award", j.nota, re.I) and \
            not re.search(r"award(?:ed)?\s*\(?\d{1,2}\s*[-:]\s*\d{1,2}", j.nota, re.I):
        j.gm_of, j.gv_of = j.gm, j.gv
        j.gm, j.gv = int(mo.group(1)), int(mo.group(2))
        j.especial = j.especial or "awd"
        return
    m = re.search(r"(?:awarded|won the points|points? (?:were )?given|result(?:ed)? (?:as|in)|declared)"
                  r"(?:(?!originally)\D){0,30}?\(?(\d{1,2})\s*[-:]\s*(\d{1,2})\)?", j.nota, re.I)
    if m:
        j.gm_of, j.gv_of = int(m.group(1)), int(m.group(2))
        if not j.especial:
            j.especial = "awd"
        return
    # "River Plate 0-1 Atlético Tucumán [not played, awarded on 2021 Oct 6]": o placar da linha é o dado, não houve jogo
    # (ARGCL-002, 24/12/2026)
    if j.gm is not None and re.search(r"not played", j.nota, re.I) and re.search(r"award", j.nota, re.I):
        j.gm_of, j.gv_of = j.gm, j.gv
        j.especial = j.especial or "awd"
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
