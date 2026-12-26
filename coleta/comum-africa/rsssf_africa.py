"""Leitor genérico das páginas de temporada da RSSSF (rsssf.org/tablesX/...), comum às coletas da África.

As páginas são texto pré-formatado: tabelas ("1. River Plate  34 20 8 6 60-30 48"), cabeçalhos de rodada
("Round 1 [Apr 2]:"), datas ("[Apr 5, Sun]") e jogos ("Atlanta   3-3  San Lorenzo  [at Boca Juniors]"), às vezes
com os autores dos gols na linha seguinte ("[Stagnaro, Soria; Gaslini]"). Cada país e cada época escreve de um jeito;
o leitor aceita as variações vistas e devolve, para um trecho da página:

- jogos: [Jogo] na ordem da página, com rodada, data, local, nota, autores e o título de seção em vigor;
- tabelas: [Tabela] com as linhas publicadas e o título de seção em vigor.

Uso como biblioteca:
    texto = rsssf_africa.texto(caminho)                 # página -> texto puro (linhas)
    jogos, tabelas = rsssf_africa.ler(linhas, ano_ini, ano_fim, fases=[(regex, nome), ...])
"""
from __future__ import annotations

import html
from collections import Counter
from datetime import date, timedelta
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
        # (algumas páginas vêm em UTF-16 com BOM: a de Moçambique 2026, vista em 22/12/2026)
        t = b.decode("utf-16") if b[:2] in (b"\xff\xfe", b"\xfe\xff") else b.decode("utf-8")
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
    ano_fixo: bool = False     # a página escreve o ano ("[Oct 18, 2020]"): o acerta_anos não mexe
    gc_perdedor: int | None = None   # gols que a tabela conta contra o perdedor quando diferem do placar dado ao vencedor
    # (civ-1: "awarded 2-0 to the winners and 0-5 against the losers")
    intervalo: tuple[int, int] | str | None = None   # (mês, dia) do último dia do intervalo da página (D-228), ou
    # "aprox" ("[ca. Feb 14?]", RC5-237) ou "depois" ("[played later]" debaixo de um dia, RC5-239); o 1º dia fica
    # em data (para acertar o ano e casar com o ogol); o acerta_anos põe "data entre ..." na nota e o 1º dia em data_iv
    data_iv: str | None = None   # o 1º dia do intervalo (D-228): o importar.py grava o jogo sem data se data ainda é ele
    data_iv_fim: str | None = None   # o último dia do intervalo (D-228; a data do ogol fora dele não entra)
    iv_txt: str = ""             # o "data entre ..." da nota (D-228)

    def __setattr__(self, nome, valor):
        # D-228, depois do acerta_anos: a data posta à mão (explicacoes.CORRIGE) desfaz o intervalo (sai o "data entre ...");
        # a nota posta à mão guarda o "data entre ..." no fim
        iv = self.__dict__.get("iv_txt")
        if iv and nome == "data" and valor != self.__dict__.get("data_iv"):
            nota = self.__dict__.get("nota") or ""
            object.__setattr__(self, "nota", re.sub(r"(?:;\s*)?" + re.escape(iv), "", nota).strip("; "))
            for k, v in (("data_iv", None), ("data_iv_fim", None), ("iv_txt", "")):
                object.__setattr__(self, k, v)
        elif iv and nome == "nota" and iv not in (valor or ""):
            valor = junta_nota(valor, iv)
        object.__setattr__(self, nome, valor)

    def aceita_data(self, dia: str | None) -> bool:
        """A data de outra fonte (ogol, Soccerway) pode ir para o jogo: ele não é de um intervalo da página, ou ela cai
        dentro dele (D-228; fora dele, o jogo fica sem data)."""
        if self.data_iv and self.iv_txt.startswith("depois de"):   # "[played later]": só depois do dia do cabeçalho
            return bool(dia and dia[:10] > self.data_iv)
        return not self.data_iv or bool(dia and self.data_iv <= dia[:10] <= (self.data_iv_fim or ""))


@dataclass
class Tabela:
    linha: int
    secao: str
    fase: str
    linhas: list[dict] = field(default_factory=list)
    grupo: str = ""   # {pos, nome, cidade, j, v, e, d, gp, gc, pts, obs}


# ------------------------------------------------------------------------------------------------ padrões

_PLACAR = r"(?P<gm>\d{1,2})\s*[-:]\s*(?P<gv>\d{1,2})"
_ESPECIAL = r"(?P<esp>(?-i:drw|tie|draw)(?=\s)|wp\s*[-:]\s*[l1]p|[l1]p\s*[-:]\s*wp|lw\s*[-:]\s*wp|wp\s*[-:]\s*lw|void|frib|w\s*[-:]\s*l|l\s*[-:]\s*w|\+\s*[-:]\s*-|-\s*[-:]\s*\+|w/o|awd\.?|n/p|abd\.?|susp\.?|ann\.?|canc\.?|p\s*[-:]\s*p|\?\s*[-:]\s*\?)"
# "Atlanta   3-3  San Lorenzo  [at Boca]"; "Racing Club 1:1 Belgrano"; "Estudiantes  wp-lp  Reformer"
_JOGO = re.compile(rf"^(?P<a>\S.*?)(?:\s+|(?<=\)))(?:(?P<wl1>(?-i:wp|lp))\s+(?=\d))?(?:\[(?P<pk_m>\d{{1,2}})\]\s*)?(?:{_PLACAR}|{_ESPECIAL})(?:\s*\[(?P<pk_v>\d{{1,2}})\])?(?:\s+(?P<wl2>(?-i:wp|lp))\b)?(?P<x>\s*\(?(?:aet|a\.e\.t\.|et|pror\.?)\)?(?:\s*,?\s*(?:PK|pen\.?)\s*\d{{1,2}}\s*[-:]\s*\d{{1,2}})?)?(?:\s+awd\.?\s+(?P<awd_m>\d{{1,2}})\s*[-:]\s*(?P<awd_v>\d{{1,2}}))?(?:\s+(?P<b>\S.*?))?\s*$", re.I)
_JOGO_FIM = re.compile(r"^(?P<a>[^\d\s\[(].*?)\s{2,}(?:v\s+)?(?P<b>[^\d\s\[(].*?)\s+"
                       r"(?P<p>\d{1,2}\s*[-:]\s*\d{1,2}(?:\s*\(?(?:aet|a\.e\.t\.)\)?)?|(?:w/o|awd\.?|n/p|abd\.?|susp\.?|canc\.?))"
                       r"(?P<resto>\s+[\[(].*)?\s*$", re.I)
# nome que começa por número só com data ("9 de Octubre", "3 de Febrero", "12 de Octubre")
# (a posição sem o ponto, " 3 Ajax de Ouenzé  22 9 10 3 26-19 37", CGO1-002; o número de jogos colado no fim do nome,
# "ASC Mauritel Mobile FC (Nouakchott)19  7 10  2 21-13 31", MTN1-001)
_LINHA_TAB = re.compile(r"^\s*(?:(?P<pos>\d{1,3})(?:\s*[\.\)]|\s+(?=[A-Z]))\s*|(?P<sp>\s*))"
                        r"(?P<nome>(?:\d{1,2} de [A-Z]|[^\d\s\[\(\-=])[^\[]*?)(?:\s+|(?<=\)))"
                        r"(?P<nums>\d{1,3}(?:\s*[-:]?\s*\d{1,3}){5,16})(?P<resto>\s*(?:\D.*)?)$")


def linha_tabela(l: str, frouxa: bool = False) -> dict | None:
    """Linha de tabela -> {pos, nome, j, v, e, d, gp, gc, pts, obs}. Aceita 7 números (J V E D GP GC P),
    8 (com saldo antes dos pontos) e 13 (com campanha em casa e fora). Confere V+E+D = J; com frouxa=True aceita a
    linha que não soma (tabela da página com erro de conta: nam-1 1988 e 1991), com a marca "soma" em obs."""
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
    soma_errada = v + e + d != j
    if soma_errada and not frouxa:
        return None
    nome = re.sub(r"\s+", " ", m.group("nome")).strip(" .")
    sigla = re.fullmatch(r"(?:[A-Z]\.){3,}[A-Z]?", nome + ".")   # "C.U.R.C.C."
    # cabeçalho ("No.", "Pos", "Team"); um clube que começa por "Team" ("Team Rhino", gam-1) é linha de tabela
    if (not re.search(r"[A-Za-zÀ-ÿ]{2}", nome) and not sigla) or re.match(r"^(no|pos)\b", nome, re.I) or \
            re.fullmatch(r"teams?", nome, re.I):
        return None
    resto = (m.group("resto") or "").strip()
    if soma_errada:
        resto = f"{resto} [soma]".strip()
    cidade = mc.group(1) if (mc := re.search(r"\(([^)]+)\)", resto)) else None
    return {"pos": int(m.group("pos")) if m.group("pos") else None, "nome": nome, "cidade": cidade, "j": j, "v": v, "e": e, "d": d,
            "gp": gp, "gc": gc, "pts": pts, "obs": resto}


_RODADA = re.compile(r"^\s*(?:(?:Round|Fecha|Matchday|Jornada|Rodada|Date|Week)\s*(?P<n1>\d{1,2})\b|(?P<n2>\d{1,2})\s*(?:st|nd|rd|th|º|°|ª)?\.?\s*(?:Round|Fecha|Jornada)\b)(?P<resto>.*)$", re.I)
_DATA = re.compile(r"(?P<d1>\d{1,2})\s*(?:de\s+)?(?P<m1>[A-Za-z]{3,5})\.?(?:\s+(?P<a1>\d{4}))?|(?P<m2>[A-Za-z]{3,5})\.?\s*(?P<d2>\d{1,2})\??(?:\s*,\s*(?P<a2>\d{4}))?|(?P<d3>\d{1,2})[/.](?P<m3>\d{1,2})(?:[/.](?P<a3>\d{2,4}))?")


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


def _linha_de_data(l: str) -> bool:
    """Linha que é só data: "[Apr 5, Sun]", "Apr 5", "(5/4)", "Sunday, April 5"."""
    s = l.strip().strip("[]():").strip()
    if not s or len(s) > 40:
        return False
    if not achar_data(s):
        return False
    if re.search(r"\d\s*-\s*\d{1,2}\s+\S", s) and _jogo(l):
        return False   # jogo entre clubes com nome de data: "3 de Febrero  2-0  12 de Octubre"
    resto = re.sub(r"\b(mon|tue|wed|thu|fri|sat|sun)[a-z]*\.?|\b\d{1,4}\b|[,\./\-]|\b(de|of)\b", " ", s, flags=re.I)
    resto = re.sub(r"\b(" + "|".join(MESES) + r")[a-z]*\.?", " ", resto, flags=re.I)
    return not resto.strip()


# só nome de mês, inteiro ou abreviado ("12 Smith", "Mayuka 12" e "Marcus 12" não são data)
_MES_RX = (r"(?:january|february|march|april|june|july|august|september|october|november|december|enero|sept|"
           r"jan|feb|fev|mar|apr|abr|may|mai|jun|jul|aug|ago|sep|set|oct|out|nov|dec|dez|dic|ene)\.?(?![a-z])")
_DATA_NO_COMECO = re.compile(rf"^\s*(?:(?:mon|tue|wed|thu|fri|sat|sun)[a-z]*\.?,?\s*)?(?:\d{{1,2}}\s*(?:de\s+)?{_MES_RX}(?![a-z])|"
                             rf"{_MES_RX}\s*\d{{1,2}}\b)", re.I)
_SEM_DATA = re.compile(r"^\[\s*(?:\?|date\s*\?|date unknown|unknown|no date|n/a)\s*\]$", re.I)
_ROTULO_DATA = re.compile(r"^(?P<rot>[^\[\]]{1,70}?)\s*\[(?P<dentro>[^\]]*)\]\s*[!*]{0,3}\s*$")   # ("[Jun 18] !!", RC5-236)


def data_com_texto(l: str) -> tuple[int, int, int | None] | None:
    """Cabeçalho de data com texto depois da data ("[Mar 26, Lukala]", "[Jun 30 (postponed ...)]", "[May 14, replay]",
    "[May 9; inferred]"): a data do começo; None se a linha não é isso."""
    s = l.strip()
    # (o cabeçalho pode continuar na linha de baixo: "[Jun 30 (postponed from Jun 29 due to bad", sem o "]")
    if not s.startswith("[") or s.count("[") != 1 or ("]" in s and not s.endswith("]")):
        return None
    dentro = s[1:].rstrip("]")
    if not _DATA_NO_COMECO.match(dentro):
        return None
    return achar_data(dentro)


# cabeçalho sem dia (RC5-083, TAN1-001): "[later]", "[played later?]", "[dates unknown]", "[date?; postponed due to ...]",
# "[replay]", "[later9" (sem o "]"); rótulo "Postponed Matches", "Moved Matches [inferred, home/away unknown]", "Inferred
# Results [home/away unclear; Apr/May]", "Second Replay [May ?]"
_SEM_DIA_KW = re.compile(r"\b(later|dates?|unknown|replay(ed)?|inferred|postponed|moved|re-?scheduled|unplayed)(?![a-z])", re.I)
_ROTULO_SEM_DIA = re.compile(r"^(postponed|moved|re-?scheduled|inferred|unplayed|other|later|replayed)\s+(matche?s?|results?|games?|"
                             r"fixtures?)\b", re.I)
_DIA = re.compile(rf"{_MES_RX}\s*\d{{1,2}}\b|\b\d{{1,2}}\s*(?:de\s+)?{_MES_RX}|\b\d{{1,2}}/\d{{1,2}}\b", re.I)


# título de mata-mata sem data ("Semifinals" depois de "Quarterfinal Replay [Apr 21]"): a data de cima é a de outra fase
_MATA_SEM_DATA = re.compile(r"^(?:(?:championship|title)\s+)?(semi-?finals?|quarter-?finals?|finals?|third place( match| "
                            r"play-?off)?|play-?offs?|replays?|second replay)\s*:?$", re.I)   # ("Championship Final", LBY1-017)


def cabecalho_sem_dia(l: str) -> bool:
    """Linha de cabeçalho que diz que a data não é conhecida ou não é a de cima (os jogos de baixo ficam sem data, não
    herdam a anterior); a linha de autores ("[Gulla Joshua 2, 28]") e a nota de jogo não são isso."""
    s = l.strip()
    # "[played before Jul 14]", "[Jul 24 - moved forward to a date before Jul 22]": a data escrita não é a do jogo (RC5-078)
    if s.startswith("[") and s.count("[") == 1 and len(s) <= 80 and \
            re.search(r"\b(played|moved|brought)\b[^\]]*\b(before|after)\b|\bmoved forward\b", s, re.I):
        return True
    # dois dias ou dia incerto entre dois: "[Apr 20,30?]", "[Nov 21 or 22]", "[May 27-Jun 9]" (sle-1): a data de cada
    # jogo não é conhecida; o texto vai na nota (resto_sem_dia)
    if s.startswith("[") and s.count("[") == 1 and len(s) <= 80 and not re.search(r"\d\s*-\s*\d{1,2}\s+\S.*\S\s", s) and \
            re.search(rf"{_MES_RX}\s*\d{{1,2}}\s*(?:,\s*\d{{1,2}}\s*\?|\s+or\s+\d{{1,2}}\b|\s*-\s*{_MES_RX}\s*\d{{1,2}}\b)", s, re.I):
        return True
    # intervalo longo no mesmo mês ("[May 16-29; ...]": mais de 2 dias; "[Aug 16-17]" é a rodada de fim de semana e fica
    # com o 1º dia), "[between Feb 26 and Mar 9]", "[inferred, before Jun 28]" e "[ppd]" sozinho (BOT1-006, RC5-083)
    if s.startswith("[") and s.count("[") == 1 and len(s) <= 80 and not re.search(r"\d\s*-\s*\d{1,2}\s+\S.*\S\s", s):
        dentro = s[1:].rstrip("]")
        mi = re.search(rf"{_MES_RX}\s*(\d{{1,2}})\s*-\s*(\d{{1,2}})\b", dentro, re.I)
        if (mi and int(mi.group(2)) - int(mi.group(1)) > 2) or \
                re.search(rf"\bbetween\s+{_MES_RX}\s*\d{{1,2}}\s+and\b", dentro, re.I) or \
                re.search(rf"\b(?:before|after)\s+{_MES_RX}\s*\d{{1,2}}\b", dentro, re.I) or \
                re.fullmatch(r"\s*(?:ppd|p-p|postp)\.?\s*", dentro, re.I):
            return True
    if _DIA.search(s):
        return False
    if s.startswith("[") and s.count("[") == 1 and (s.endswith("]") or "]" not in s) and len(s) <= 80:
        if re.fullmatch(rf"\s*{_MES_RX}\s*\?\s*", s[1:].rstrip("]"), re.I):
            return True   # "[May ?]": o mês sem o dia
        return bool(_SEM_DIA_KW.search(s[1:].rstrip("]"))) and not re.search(r"\d\s*-\s*\d|\d'", s)
    m = _ROTULO_DATA.match(s)
    rot = m.group("rot").strip() if m else s
    if len(rot) > 40 or re.search(r"\d\s*-\s*\d|\s(bt|lt|drw|awd|ppd|n/p|w/o)\s", f" {rot} ", re.I):
        return False
    if _ROTULO_SEM_DIA.match(rot):
        return True
    return bool(m and re.search(r"\b(replay|semi-?finals?|finals?|play-?offs?|leg|match)\b", rot, re.I)
                and re.search(r"\?", m.group("dentro")))


def so_vencedor(nota: str | None) -> bool:
    """A nota começa pela marca do leitor "bt"/"lt" ("A bt B": a página diz só quem venceu; "bt; by 1 goal?")."""
    return bool(re.match(r"^(bt|lt)(;|$)", nota or ""))


def sem_marca(nota: str | None) -> str:
    """A nota sem a marca "bt"/"lt" do começo (o texto que vai para a observação)."""
    return re.sub(r"^(bt|lt)(;\s*|$)", "", nota or "")


def resto_sem_dia(l: str) -> str:
    """O que o cabeçalho sem dia diz além de "a data não é conhecida": "[date?; postponed due to ...]" -> "postponed due to
    ...", "[later, inferred]" -> "inferred", "Inferred Results [home/away unclear; Apr/May]" -> "home/away unclear; Apr/May";
    "" se não sobra nada ("[later]", "[dates unknown]")."""
    s = l.strip()
    m = _ROTULO_DATA.match(s)
    dentro = m.group("dentro") if m else s[1:].rstrip("]") if s.startswith("[") else ""
    dentro = _ROTULO_SEM_DIA.sub(" ", dentro)   # "[Moved Matches]" é só o rótulo
    dentro = re.sub(r"\b(?:played\s+)?later(?![a-z])9?\s*\??|\bno date available\b|\bdates?\s*(?:unknown\b|\?)|\b(?:date|day)\s+"
                    r"unknown\b|\bunknown dates?\b", " ", dentro, flags=re.I)   # ("[later9": erro de digitação da página)
    dentro = re.sub(r"\s+", " ", dentro).strip(" ,;:.-")   # (o "9" do fim fica: "[dates?; May 27-Jun 9]", sle-1)
    return "" if re.fullmatch(rf"{_MES_RX}\s*\??", dentro, re.I) else dentro   # "Second Replay [May ?]": só o mês


# intervalo de datas (D-228): "Aug 16-17", "Nov 21 or 22", "Apr 20,30?", "Jan 31, Feb 1", "May 27-Jun 9", "16-17 Aug",
# "between Feb 26 and Mar 9" (o dia depois da vírgula não pode ser hora nem ano: "Apr 5, 15:00", "Oct 18, 2020")
_IV_ENTRE = re.compile(rf"\bbetween\s+(?P<m1>{_MES_RX})\s*(?P<d1>\d{{1,2}})\s+and\s+(?:(?P<m2>{_MES_RX})\s*)?(?P<d2>\d{{1,2}})\b",
                       re.I)
_IV_MES_DIA = re.compile(rf"(?P<m1>{_MES_RX})\s*(?P<d1>\d{{1,2}})\s*\??\s*(?:-|–|/|,|&|\band\b|\bor\b|\bto\b)\s*"
                         rf"(?:(?P<m2>{_MES_RX})\s*)?(?P<d2>\d{{1,2}})(?![\d:.h])\s*\??", re.I)
_IV_DIA_MES = re.compile(rf"(?<![\d/])(?P<d1>\d{{1,2}})\s*(?:(?P<m1>{_MES_RX})\s*)?(?:-|–|&|\band\b|\bor\b|\bto\b)\s*"
                         rf"(?P<d2>\d{{1,2}})\s*(?P<m2>{_MES_RX})", re.I)


def intervalo_datas(s: str) -> tuple[tuple[int, int, None], tuple[int, int], str] | None:
    """O primeiro intervalo de datas em s (D-228): ((mês, dia, None) do 1º dia, (mês, dia) do último, trecho); None se
    não há (um dia só, "Apr 5, 15:00")."""
    for rx in (_IV_ENTRE, _IV_MES_DIA, _IV_DIA_MES):
        for m in rx.finditer(s):
            m1, m2 = _mes(m.group("m1") or m.group("m2") or ""), _mes(m.group("m2") or m.group("m1") or "")
            d1, d2 = int(m.group("d1")), int(m.group("d2"))
            if not m1 or not m2 or not (1 <= d1 <= 31 and 1 <= d2 <= 31) or (m1 == m2 and d2 <= d1):
                continue
            return (m1, d1, None), (m2, d2), m.group(0)
    return None


def junta_nota(*partes: str) -> str:
    """As partes da nota, com "; ", sem as vazias ("campo neutro; " + "data entre ..." não deixa "; ;", RC5-229)."""
    return "; ".join(x.strip(" ;") for x in partes if x and x.strip(" ;"))


def dia_incerto(s: str) -> bool:
    """O dia vem marcado "?" na página: "Apr 2?", "Oct 14(?)", "Sep 23 ?" (D-246: fica o dia, com "data incerta")."""
    return bool(re.search(rf"{_MES_RX}\s*\d{{1,2}}(?!\d)\s*(?:\?|\(\?\))|(?<![\d/])\d{{1,2}}\s*(?:\?|\(\?\))\s*{_MES_RX}",
                          s, re.I))


# cabeçalho de data aproximada: "[ca. Feb 14?]", "[c. Mar 3]", "[around Apr 9]" (RC5-237: sem data, "data aproximada")
_DATA_APROX = re.compile(rf"^\[\s*(?:ca\.?|c\.|circa|approx(?:imately)?\.?|around|about)\s*({_MES_RX}\s*\d{{1,2}})(?!\d)"
                         r"\s*(?:\?|\(\?\))?\s*\]$", re.I)


def fim_intervalo(ini: str, fim: tuple[int, int]) -> date | None:
    """O último dia do intervalo (mês, dia) que começa em ini (AAAA-MM-DD, já com o ano), no mesmo ano ou no seguinte;
    None se não é uma data válida depois do 1º dia."""
    a = date.fromisoformat(ini)
    try:
        b = date(a.year + (1 if fim[0] < a.month else 0), fim[0], fim[1])
    except ValueError:
        return None
    return b if b > a else None


def texto_intervalo(ini: str, fim: tuple[int, int]) -> str:
    """D-228: "data entre 16/08/2025 e 17/08/2025 (a página dá só o intervalo)" (como a CONCACAF); "" sem intervalo."""
    b = fim_intervalo(ini, fim)
    return f"data entre {date.fromisoformat(ini):%d/%m/%Y} e {b:%d/%m/%Y} (a página dá só o intervalo)" if b else ""


def rotulo_com_data(l: str) -> tuple[str, tuple[int, int, int | None]] | None:
    """Rótulo com a data entre colchetes ("First leg [Mar 2]", "Final [Mar 23, Estádio ...]", "Intermediate Half-Round 2
    [Apr 4]", "Third Place Match [Sep 3, ...]"): (rótulo, data); None se não é isso (jogo, nota)."""
    m = _ROTULO_DATA.match(l.strip())
    if not m or re.match(r"(NB|Note|N\.B\.)\b", m.group("rot")) or re.search(r"\d\s*-\s*\d|\b(awd|w/o|n/p|bt|lt)\b", m.group("rot")) \
            or re.search(r"\S\s{2,}-\s+\S|\S\s+-\s{2,}\S", m.group("rot")) \
            or not (_DATA_NO_COMECO.match(m.group("dentro")) or   # (jogo sem placar, "Jasper United   -  Rangers  [May 24]")
                    _DATA_NO_COMECO.match(re.sub(r"^[A-Z][\w'. -]{2,30},\s*", "", m.group("dentro")))):
        return None   # (o local antes da data: "Second Leg (Replay?) [Lubumbashi, Oct 30]", RC5-078)
    md = achar_data(re.sub(r"^[A-Z][\w'. -]{2,30},\s*(?=\S)", "", m.group("dentro")) if not _DATA_NO_COMECO.match(m.group("dentro")) else m.group("dentro"))
    return (m.group("rot").strip(), md) if md else None


_GRUPO = re.compile(r"^\s*(?:\d\.\d\.\s*)?(?:Table\s*[-–]?\s*)?(?:(?P<inter>Inter\s*-?\s*(?:group|zonal|zone)s?\b.*|Group [A-Z] vs\.? Group [A-Z].*|Interzonal.*)"
                    r"|(?:zone de d[ée]veloppement|Regional group)\s+(?P<z>[\w-]+)"   # "zone de développement Centre-Sud"
                    # (cod-1, COD1-001); "Regional group Kinshasa" (o "Kinshasa Group" de 2010, trocado no ler_rsssf da cod-1)
                    # (a letra do grupo em maiúscula: "Zone de N'Djaména" não é o grupo "DE", cha-1; "Group A-B", ssd-1)
                    r"|(?:Group|Grupo|Zona|Zone|Serie)\s+(?P<g>(?-i:[A-Z0-9]{1,2}(?:[-/][A-Z0-9]{1,2})?)|Even|Odd|Par|Impar|"
                    r"Norte|Sur|North|South)\b"
                    # "Group B (stade de la Kenya, Lubumbashi)" (cod-1); a linha de índice "Group A | Group B" não é título
                    r"(?P<loc>(?:\s*\([^)]{0,60}\))+)?[^:\[|]{0,25}?)"
                    r"(?:\s*(?P<gdata>\[[^\]]*\]))?\s*:?\s*$", re.I)   # "Group B [Sep 18]": a data vale para os jogos de baixo (tun-1)
_SEM_PLACAR = re.compile(r"^\s*[A-ZÀ-Ý][^\[\]\d]{1,60}?\s+-\s+[A-ZÀ-Ý][^\[\]\d]{1,60}?\s*(?:\[.*)?$")   # "A  -  B"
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
    # "U.T.C.", "A.D.T"; letra e número ("Q5", dji-1)
    sigla = lambda x: re.fullmatch(r"(?:[A-Z]\.){2,}[A-Z]?\.?|[A-Z]\d{1,2}", x.strip())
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
        if esp in ("drw", "tie", "draw"):   # empate sem placar conhecido (RC5-084)
            especial, gm, gv = "emp", None, None
        elif esp == "void":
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
    if _anula_jogo(nota):
        especial = especial or "anulado"
    return {"a": a, "b": b, "gm": gm, "gv": gv, "especial": especial, "nota": nota, "local": local, "data": data,
            "prorrogacao": bool(m.group("x")) or bool(re.search(r"\baet\b|a\.e\.t|extra time", nota, re.I)), "pen_m": pm, "pen_v": pv}


_DECISAO_ANULADA = re.compile(r"\b(?:award|decision)\w*\s+(?:was\s+|were\s+)?(?:later\s+)?(?:annul|overturn|revok|cancel|"
                              r"rescind|reversed)|\b(?:annul|overturn|revok|cancel|rescind)\w*\s+(?:the\s+|a\s+)?(?:change\s+of\s+)?"
                              r"(?:award|decision)", re.I)
# decisão incerta ("possibly later awarded to X", "awarded to X?", "apparently"): não vira W.O. (gam-1, nig-1)
_DECISAO_INCERTA = re.compile(r"\b(?:possibly|perhaps|maybe|probably)\b[^;\]]{0,25}\baward|\bawarded\s+to\s+[^;\]]*?\?", re.I)


def _anula_jogo(nota: str) -> bool:
    """A nota diz que o jogo foi anulado ("annulled", "result annulled"); a decisão anulada ("award annulled", "the award
    was overturned": vale o placar de campo, ssd-1) não anula o jogo."""
    return bool(re.search(r"\bannul", nota, re.I)) and not _DECISAO_ANULADA.search(nota)


def _autores(l: str) -> str | None:
    """Linha de autores logo abaixo do jogo: "  [Stagnaro, Soria; Gaslini]" ou "  Stagnaro 10, Soria 30; Gaslini 50"."""
    s = l.strip()
    # (linha que começa com data, "[May 30] to pitch invasion ...", "[Oct 25] ineligible player", é nota, não autor)
    if s.startswith("[") and re.search(r"[A-Za-zÀ-ÿ]{2}", s) and not _linha_de_data(s) and \
            not _DATA_NO_COMECO.match(s[1:]):
        if _texto_corrido(s):
            return None
        return s.strip("[] ")
    return None


def _texto_corrido(s: str) -> bool:
    """Nota em texto corrido, sem minuto nenhum ("[the match was stopped by the referee because ...", dji-1): vai para a
    nota do jogo de cima, não para os autores."""
    return not re.search(r"\d", s) and len(re.findall(r"\b(?:the|was|were|by|after|because|due|to|of|not|has|had|and|"
                                                       r"match|game|referee|played|team)\b", s)) >= 3


def ler(linhas: list[str], ano_ini: int, ano_fim: int | None = None, fases: list[tuple[str, str]] | None = None,
        ignorar: list[str] | None = None, frouxa: bool = False) -> tuple[list[Jogo], list[Tabela]]:
    """Jogos e tabelas de um trecho de página. fases: [(regex do título, nome da fase)]: um título que casa muda a
    fase dos jogos seguintes. ignorar: regex de linhas que não são jogo (ex.: amistosos citados no texto). frouxa: a
    linha de tabela que não soma entra (linha_tabela)."""
    ano_fim = ano_fim or ano_ini
    jogos: list[Jogo] = []
    tabelas: list[Tabela] = []
    secao, fase, grupo = "", "", ""
    rodada: int | None = None
    data: str | None = None
    ano = ano_ini
    ultimo_mes: int | None = None
    tab: Tabela | None = None
    ult_jogo: Jogo | None = None
    ult_l = -10
    nota_cab = ""   # resto do cabeçalho sem dia ("postponed due to ..."): nota dos jogos de baixo, até a próxima data
    iv_fim: tuple[int, int] | str | None = None   # último dia do intervalo do cabeçalho em vigor ("[Aug 16-17]", D-228);
    # "aprox" no cabeçalho aproximado ("[ca. Feb 14?]", RC5-237)
    incerta_cab = False   # o dia do cabeçalho em vigor é marcado "?" na página (D-246)
    aberta: Jogo | None = None   # jogo com a nota em aberto ("[" sem "]"): o resto vem à direita das linhas de baixo
    anulado_pela_nota: list[Jogo] = []   # jogos marcados "anulado" pelo resto da nota que veio de baixo

    def _aberta(j: Jogo | None) -> bool:
        return j is not None and j.texto.count("[") > j.texto.count("]")

    def fixa_data(md: tuple[int, int, int | None]) -> str | None:
        nonlocal ano, ultimo_mes
        mes, dia, a = md
        if a:
            ano = a
        elif ultimo_mes is not None and ultimo_mes >= 10 and mes <= 3 and ano < ano_fim + 1:
            ano += 1   # virada de ano (dezembro -> janeiro)
        elif ultimo_mes is None and ano_fim > ano_ini and mes <= 6 and not a:
            ano = ano_fim   # temporada que cruza o ano e começa a página já no ano seguinte
        ultimo_mes = mes
        try:   # "!" no fim: o ano está escrito na página (vira Jogo.ano_fixo)
            return f"{ano:04d}-{mes:02d}-{dia:02d}{'!' if a else ''}" if 1 <= dia <= 31 else None
        except ValueError:
            return None

    def data_cab(md: tuple[int, int, int | None], txt: str) -> str | None:
        """Data de cabeçalho (md, achada em txt); se txt é um intervalo que começa nela ("[Aug 16-17]"), o fim vai para
        iv_fim (D-228: o jogo fica sem data depois do acerta_anos, com "data entre ..." na nota)."""
        nonlocal iv_fim, nota_cab, incerta_cab
        iv = intervalo_datas(txt)
        iv_fim = iv[1] if iv and iv[0][:2] == md[:2] else None
        if iv_fim:
            nota_cab = ""   # (a nota de um cabeçalho sem dia de cima não passa para os jogos do intervalo)
        incerta_cab = not iv_fim and dia_incerto(txt)   # "[Apr 2?]", "[Oct 14(?)]": o dia fica, "data incerta" (D-246)
        return fixa_data(md)

    for i, l in enumerate(linhas):
        s = l.strip()
        if not s:
            tab = None
            continue
        if ignorar and any(re.search(p, s, re.I) for p in ignorar):
            continue
        r = linha_tabela(l, frouxa)
        if r:
            if tab is None or (tabelas and tabelas[-1] is not tab):
                tab = Tabela(i, secao, fase, grupo=grupo)
                tabelas.append(tab)
            tab.linhas.append(r)
            continue
        if tab is not None and re.match(r"^[-=_\s]+$", s):
            continue   # traço dentro da tabela
        tab = None
        # nota do jogo de cima em aberto e, nesta linha (que não é jogo nem começa com "["), o resto dela à direita:
        # "   Rodrigue Tahi 88]                  crowd trouble; awarded 0-5 against", "Poule B      for Stade stood]", ou
        # sozinho, bem recuado: "                                       to Africa]" (civ-1)
        # (até 4 linhas; da 5ª à 8ª, só o pedaço que fecha a nota: a nota de 6 linhas de cmr-1 2024/25 termina ao lado
        # do "Round 21"; sem isso, um jogo sem placar ou um "bye" mais abaixo virava fim de nota)
        fecha = lambda x: i - aberta.linha <= 4 or x.rstrip().endswith("]")
        if _aberta(aberta) and i - aberta.linha <= 8 and not s.startswith("[") and not _jogo(l) and not data_com_texto(s):
            if (mc := re.match(r"^\s{20,}([^\[\]]+\]?)\s*$", l)) and fecha(mc.group(1)):
                aberta.nota = f"{aberta.nota} {mc.group(1).rstrip(']').strip()}".strip()
                aberta.texto = f"{aberta.texto} {mc.group(1)}"
                continue
            if (mc := re.match(r"^(\s*\S.*\S)\s{8,}(\S[^\[\]]*?\]?)\s*$", l)) and fecha(mc.group(2)):   # (depois da lacuna)
                aberta.nota = f"{aberta.nota} {mc.group(2).rstrip(']').strip()}".strip()
                aberta.texto = f"{aberta.texto} {mc.group(2)}"
                esq = mc.group(1).strip()
                if esq.endswith("]") and "[" not in esq and ult_jogo is not None and ult_jogo.gols_texto:
                    ult_jogo.gols_texto = f"{ult_jogo.gols_texto} {esq.rstrip(']').strip()}"   # autores que continuam
                    ult_l = i
                    continue
                l, s = mc.group(1), esq
        # cabeçalho sem dia ("[later]", "Postponed Matches", "[replay]"), com jogo logo abaixo: os jogos de baixo ficam sem
        # data (antes herdavam a de cima; RC5-083, TAN1-001). O rótulo sem colchete segue (pode ser título de seção).
        # ("Moved Matches [inferred, ...]" e, embaixo, "Group A" antes dos jogos: o título do grupo não conta)
        # (o jogo de baixo pode vir sem placar, "Air Force  -  Tikur Abay": eth-1)
        if (ma := _DATA_APROX.match(s)) and (md := achar_data(ma.group(1))):   # "[ca. Feb 14?]" (RC5-237)
            data = data_cab(md, ma.group(1))
            iv_fim, incerta_cab, nota_cab = "aprox", False, ""
            continue
        if (cabecalho_sem_dia(s) or _MATA_SEM_DATA.match(s)) and not _jogo(l) and \
                (prox := next((x for x in linhas[i + 1:i + 5] if x.strip() and not _GRUPO.match(x.strip())), None)) \
                and (_jogo(prox) or _SEM_PLACAR.match(prox)):
            data, iv_fim = None, None
            nota_cab = resto_sem_dia(s)
            if (iv := intervalo_datas(s)):   # "[May 16-29]", "[Nov 21 or 22]": o 1º dia provisório, que o acerta_anos
                data = data_cab(iv[0], s)    # troca por "data entre ..." (D-228); o resto do cabeçalho segue na nota
                nota_cab = resto_sem_dia(s.replace(iv[2], " ", 1))
            if s.startswith("["):
                continue
        # (cabeçalho de data logo abaixo dos autores, "[Oct 28, replay of match Sep 16]", é data do jogo de baixo, não nota)
        if ult_jogo is not None and s.startswith("[") and (i - ult_l) <= 2 and not data_com_texto(s):
            if _aberta(aberta) and (mc := re.match(r"^(\s*\[.*?\S)\s{6,}(\S.*?)\s*$", l)) and "[" not in mc.group(2):
                aberta.nota = f"{aberta.nota} {mc.group(2).rstrip(']').strip()}".strip()
                aberta.texto = f"{aberta.texto} {mc.group(2)}"
                fecha = "" if mc.group(1).endswith("]") else "]"
                l, s = mc.group(1) + fecha, mc.group(1).strip() + fecha
            if _NOTA_KW.search(s) or _texto_corrido(s):
                ult_jogo.nota = (ult_jogo.nota + " " + s.strip("[] ")).strip()
                ult_l = i
                continue
            if (a := _autores(l)):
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
        mg = _GRUPO.match(s)
        if mg:
            # ("Zone A/B" na tabela e "Zone A-B" nos jogos: o mesmo grupo, ben-1)
            grupo = "Interzonal" if mg.group("inter") else mg.group("z") or mg.group("g").upper().replace("/", "-")
            if mg.group("gdata") and (md := achar_data(mg.group("gdata"))):
                data = data_cab(md, mg.group("gdata"))
            if (fase in _MATA_MATA or fase == "Fase final") and not mg.group("loc"):
                fase = ""   # "Group A" depois do resumo do mata-mata no topo da página: volta à fase de grupos
                # (com o local entre parênteses, "Group A (Stade des Martyrs, Kinshasa)", é grupo da fase em vigor)
            continue
        if re.match(r"^(?:Round|Matchday|Jornada|Fecha|Week)\s*\?", s, re.I):   # "Round ?": rodada desconhecida (dji-1)
            rodada = None
            nota_cab = ""
            md = achar_data(s)
            data, iv_fim = (data_cab(md, s), iv_fim) if md else (None, None)
            continue
        mr = _RODADA.match(s)
        if mr:
            nota_cab = ""
            rodada = int(mr.group("n1") or mr.group("n2"))
            resto = mr.group("resto") or ""
            # "Round 3. 1: Championship playoff - 1st. leg." muda a fase; rodada nova depois de um desempate volta à fase de liga
            nova = next((nf for rx, nf in (fases or []) if re.search(rx, re.sub(r"^[\s.\d:]+", "", resto), re.I)), None)
            if nova:
                fase = nova
            elif fase.startswith("Desempate"):
                fase = ""
            md = achar_data(resto)
            data, iv_fim = (data_cab(md, resto), iv_fim) if md else (None, None)   # ("Round 5 [Aug 16-17]": D-228)
            # "Round 1: 16 Aug  Atlanta 3-3 Boca" (jogo na mesma linha) não acontece; segue
            continue
        if _linha_de_data(s):
            md = achar_data(s)
            data = data_cab(md, s) if md else data   # ("[Aug 16-17]": D-228)
            continue
        if _SEM_DATA.match(s):   # "[?]", "[date?]": os jogos de baixo ficam sem data (não herdam a anterior)
            data, iv_fim = None, None
            continue
        if (md := data_com_texto(s)):   # "[Mar 26, Lukala]", "[May 14, replay]"
            data = data_cab(md, s[:s.index("]")] if "]" in s else s)
            # página em duas colunas: "[Jun 16]        Police players, awarded 2-0 to Bandari?]" é a data dos jogos de baixo
            # e, à direita, o fim da nota do jogo de cima, que ficou com o "[" aberto (RC5-087)
            resto = s[s.index("]") + 1:].strip() if "]" in s else ""
            alvo = aberta if _aberta(aberta) else ult_jogo
            if resto.endswith("]") and _aberta(alvo):
                alvo.nota = f"{alvo.nota} {resto.rstrip(']').strip()}".strip()
                alvo.texto = f"{alvo.texto} {resto}"
            continue
        if (rd := rotulo_com_data(s)) and not _jogo(l):   # "First leg [Mar 2]": a data vale para os jogos de baixo
            data = data_cab(rd[1], s)
            if len(s) < 100:
                secao = rd[0]
            continue
        j = _jogo(l)
        if j:
            d = fixa_data(j["data"]) if j["data"] else data
            ivj = None if j["data"] else iv_fim   # intervalo (ou "aprox") do cabeçalho em vigor (D-228, RC5-237)
            incerta = bool(d and not j["data"] and incerta_cab)   # dia "?" do cabeçalho (D-246)
            dia = lambda md: f"{md[2] or ano:04d}-{md[0]:02d}-{md[1]:02d}{'!' if md[2] else ''}"
            # página em duas colunas: "Sabé  0-0 Séwé   awarded 0-5 against Stade but for Bingerville" é o meio da nota
            # do jogo de cima ("Stade awd Bingerville [abandoned at 0-2 ...; match"), não nota deste jogo (civ-1): as
            # regras de data da nota não valem para este ("Amazulu 4-2 Santos   replayed Nov 4]", RC5-235)
            de_cima = bool(j["nota"] and "[" not in s and _aberta(aberta) and i - aberta.linha <= 3)
            marca = j["nota"][:2] if so_vencedor(j["nota"]) else ""
            nt = "" if de_cima or j["data"] else sem_marca(j["nota"]).strip()
            com_marca = lambda resto: f"{marca}; {resto}" if marca and resto else (marca or resto)
            ivn = intervalo_datas(nt) if nt else None
            # nota que é um intervalo ("[Apr 12-13]"): o intervalo (D-228)
            if ivn and nt.startswith(ivn[2]) and not re.sub(r"[\s,;.?()]", "", nt[len(ivn[2]):]):
                d, ivj, incerta, j["nota"] = dia(ivn[0]), ivn[1], False, marca
            # nota que é só uma data ("[Apr 12]" depois do placar: o jogo refeito, o adiado) é a data do jogo; o ano sai do
            # acerta_anos, com a edição inteira (TUN1-003); "[Oct 14(?)]": o dia, com "data incerta" (D-246); "(Fri,
            # 13/12/96)": a data com o ano (rsa-1 1996/97)
            elif nt and not ivn and ((_linha_de_data(nt) and _DATA_NO_COMECO.match(nt)) or
                                     re.fullmatch(rf"{_MES_RX}\s*\d{{1,2}}\s*(?:\?|\(\?\))", nt, re.I) or
                                     re.fullmatch(r"\(?\s*(?:(?:mon|tue|wed|thu|fri|sat|sun)[a-z]*\.?,?\s*)?\d{1,2}/\d{1,2}/"
                                                  r"\d{2,4}\s*\)?", nt, re.I)) and (md := achar_data(nt)):
                d, ivj, incerta, j["nota"] = dia(md), None, dia_incerto(nt), marca
            # nota que começa pela data: "[May 25; by 1 goal]" (RC5-238): a data do jogo, o resto fica na nota
            elif nt and not ivn and (mc := re.match(rf"({_MES_RX}\s*\d{{1,2}}(?!\d)\s*(?:\?|\(\?\))?)\s*[;,]\s*(\S.*)$", nt,
                                                    re.I)) and (md := achar_data(mc.group(1))):
                d, ivj, incerta, j["nota"] = dia(md), None, dia_incerto(mc.group(1)), com_marca(mc.group(2))
            # "[played Mar 18]" / "[replayed on Apr 10]" / "[replay June 14]": a data do jogo é a da nota (a nota fica)
            # (CIV1-012, RC5-238)
            # ("[replay Feb 9]" com o dia antes do cabeçalho é o rejogo do jogo daquele dia, não a data: fica a de cima)
            elif nt and (mp := re.match(rf"^(?:re)?play(?:ed)?\s+(?:on\s+)?({_MES_RX}\s*\d{{1,2}}(?!\d)(?:\s*,\s*\d{{4}})?"
                                        r"\s*(?:\?|\(\?\))?)", nt, re.I)) and (md := achar_data(mp.group(1))) and \
                    not (re.match(r"(?i)replay\b", nt) and d and dia(md).rstrip("!") < d.rstrip("!")):
                d, ivj, incerta = dia(md), None, dia_incerto(mp.group(1))
            # "[played later]" / "[later]": não é a data de cima; com o dia ("played later (Sep 23?)"), o dia (D-246); sem
            # ele, sem data, e o dia de outra fonte só depois do cabeçalho (RC5-239). ("later annulled" não é isso)
            elif nt and re.match(r"(?:played\s+)?later\b(?!\s+annul)", nt, re.I):
                if (ml := re.search(rf"\(\s*({_MES_RX}\s*\d{{1,2}}(?!\d)\s*(?:\?|\(\?\))?)\s*\)", nt, re.I)) and \
                        (md := achar_data(ml.group(1))):
                    d, ivj, incerta = dia(md), None, dia_incerto(ml.group(1))
                else:
                    ivj, incerta = ("depois" if d else None), False
            fixo = bool(d and d.endswith("!"))
            d = d.rstrip("!") if d else d
            if de_cima:
                aberta.nota = f"{aberta.nota} {j['nota'].rstrip(']').strip()}".strip()
                aberta.texto = f"{aberta.texto} {j['nota']}"
                # "replayed Nov 4]" que fecha a nota do jogo de cima: a data do replay é a dele (RC5-235), se o placar da
                # linha é o do replay (o jogo não ficou abandonado nem anulado: aí o replay tem a linha dele)
                if (mp := re.search(rf"\breplay(?:ed)?\s+(?:on\s+)?({_MES_RX}\s*\d{{1,2}})(?!\d)", j["nota"], re.I)) and \
                        (md := achar_data(mp.group(1))) and aberta.especial not in ("abd", "anulado") and \
                        not re.search(r"annul|abd\b|n/p|not played", aberta.nota + " " + aberta.texto, re.I) and \
                        not (aberta.data and dia(md).rstrip("!") < aberta.data):
                    aberta.data, aberta.intervalo = dia(md).rstrip("!"), None
                # o "anulado" vem com a nota: é do jogo de cima, não deste (ssd-1, zsoed2026:224)
                # ("Red Berets 1-0 Thika United   Kangemi walked off; annulled]": anulado é o de cima, ken-1 e tan-1)
                if j["especial"] == "anulado" and _anula_jogo(j["nota"]):
                    j["especial"] = ""
                    if not aberta.especial:   # (conferido de novo no fim, com a nota inteira: "annulled a change
                        aberta.especial = "anulado"   # of decision" não anula o jogo, nga-1)
                        anulado_pela_nota.append(aberta)
                j["nota"] = ""
            if d and incerta and "data incerta" not in j["nota"]:   # (D-246)
                j["nota"] = f"{j['nota']}; data incerta" if j["nota"] else "data incerta"
            if d and not ivj:
                nota_cab = ""
            elif nota_cab:   # (depois da marca "bt"/"lt", que fica no começo)
                marca, resto = (j["nota"][:2], sem_marca(j["nota"])) if so_vencedor(j["nota"]) else ("", j["nota"])
                nova = f"{nota_cab}; {resto}" if resto else nota_cab
                j["nota"] = f"{marca}; {nova}" if marca else nova
            ult_jogo = Jogo(i, j["a"], j["b"], j["gm"], j["gv"], rodada, d, secao, fase, grupo, j["especial"], j["nota"], j["local"],
                            pen_m=j["pen_m"], pen_v=j["pen_v"], prorrogacao=j["prorrogacao"], texto=s, ano_fixo=fixo,
                            intervalo=ivj if d else None)
            jogos.append(ult_jogo)
            ult_l = i
            if _aberta(ult_jogo):
                aberta = ult_jogo
            continue
        # outra linha: título de seção (curto) ou texto
        if len(s) < 100 and not s.startswith("."):
            secao = s
            if re.search(r"(round|fecha|jornada)\b", s, re.I) is None:
                rodada = rodada if re.match(r"^\[", s) else rodada
        ult_jogo = None
    for j in anulado_pela_nota:
        if j.especial == "anulado" and not _anula_jogo(j.nota):
            j.especial = ""
    for j in jogos:
        oficial(j)
    _continuados(jogos)
    _solta_rodada_parada(jogos)
    return [j for j in jogos if j.especial != "duplicado"], tabelas


def _solta_rodada_parada(jogos: list[Jogo]) -> None:
    """Página que para de numerar as rodadas ("Round 13" e depois só datas, com os jogos atrasados: África do Sul 2003/04,
    Argélia 2008/09): a rodada ficava parada para o resto da temporada. Numa rodada o clube joga uma vez; quando um clube
    aparece 3 vezes ou mais, a rodada vai até o primeiro clube repetido (na ordem da página) e os jogos de depois ficam
    sem rodada (o ogol preenche quando tem). Com 2 vezes pode ser o jogo refeito: fica. RSA1-007."""
    por: dict[tuple[str, str, int], list[Jogo]] = {}
    for j in jogos:
        if j.rodada is not None:
            por.setdefault((j.fase, j.grupo, j.rodada), []).append(j)
    for js in por.values():
        vezes: dict[str, int] = {}
        for j in js:
            for c in (j.mandante, j.visitante):
                vezes[c] = vezes.get(c, 0) + 1
        if max(vezes.values()) < 3:
            continue
        vistos: set[str] = set()
        for k, j in enumerate(js):
            if j.mandante in vistos or j.visitante in vistos:
                for x in js[k:]:
                    x.rodada = None
                break
            vistos |= {j.mandante, j.visitante}


def _dia_do_ano(mes: int, dia: int) -> int:
    return date(2001, mes, min(dia, 28 if mes == 2 else 31 if mes in (1, 3, 5, 7, 8, 10, 12) else 30)).timetuple().tm_yday


def inicio_da_temporada(jogos: list[Jogo]) -> tuple[int, int] | None:
    """(mês, dia) do começo da temporada: a data mais cedo da primeira rodada da primeira fase, no mês em que a rodada se
    concentra (ou no anterior: rodada que começa no fim de agosto e termina em setembro). Jogo adiado da 1ª rodada, jogado
    meses depois, não conta. Sem rodada: a primeira data da página."""
    datados = [x for x in jogos if x.data]
    if not datados:
        return None
    fase0 = datados[0].fase
    rods = [x.rodada for x in datados if x.rodada and x.fase == fase0]
    cand = [x for x in datados if x.fase == fase0 and x.rodada == min(rods)] if rods else datados[:1]
    meses = Counter(int(x.data[5:7]) for x in cand)
    m = meses.most_common(1)[0][0]
    perto = [x for x in cand if (m - int(x.data[5:7])) % 12 <= 1]
    x0 = min(perto, key=lambda x: ((int(x.data[5:7]) - m + 1) % 12, int(x.data[8:10])))
    return int(x0.data[5:7]), int(x0.data[8:10])


def acerta_anos(jogos: list[Jogo], ano_inicio: int, ano_fim: int, inicio: tuple[int, int] | None = None,
                folga: int = 20, semestre: bool = True) -> None:
    """Ano de cada data pela janela da temporada (as páginas só dão dia e mês, e o ler() passava o ano de novo quando um
    jogo adiado aparece fora de ordem). Temporada de um ano só: esse ano. Temporada que cruza o ano: do começo da
    temporada (inicio_da_temporada, menos `folga` dias) até 31/12 é o ano de início; antes disso, o ano de fim; nunca além
    de ano_fim. Toda a edição de uma vez (a fase final não define o começo). semestre=False desliga a regra do começo
    entre janeiro e junho (temporada de abril a fevereiro: Malawi 2009/10 a 2013/14) e usa a janela também aí."""
    datados = [x for x in jogos if x.data]
    if not datados:
        return
    escritas = {id(x): x.data for x in datados if x.ano_fixo}
    try:
        _acerta_anos(datados, ano_inicio, ano_fim, inicio, folga, semestre)
        if ano_inicio != ano_fim:
            _rodadas_em_ordem(datados, ano_inicio, ano_fim)
            _sem_rodada_entre_vizinhos(datados, ano_inicio, ano_fim)
    finally:
        for x in datados:   # o ano escrito na página fica
            if id(x) in escritas:
                x.data = escritas[id(x)]
        _sem_data_impossivel(datados)
        # D-228: o jogo de um intervalo da página ("[Aug 16-17]") vai para o pacote sem data, com "data entre ..." no fim
        # da nota (na marca "bt"/"lt", depois dela); o 1º dia fica em data (casa com o ogol, que dá o dia quando tem, e
        # ordena os jogos) e em data_iv, e o importar.py não o grava (uma correção à mão da data, depois, vale)
        # (o mesmo com o cabeçalho aproximado, "[ca. Feb 14?]": "data aproximada: ca. 14/02/2001 (a página)", RC5-237; e
        # com o "[played later]" debaixo de um cabeçalho com dia: "depois de 04/06/2000", e o dia de outra fonte só
        # depois dele, RC5-239)
        for x in jogos:
            if x.intervalo and x.data and not x.iv_txt:
                dd = f"{x.data[8:10]}/{x.data[5:7]}/{x.data[:4]}"
                if x.intervalo == "aprox":
                    txt, fim = f"data aproximada: ca. {dd} (a página)", x.data
                elif x.intervalo == "depois":
                    txt, fim = f"depois de {dd}", "9999-12-31"
                else:
                    b = fim_intervalo(x.data, x.intervalo)
                    txt, fim = texto_intervalo(x.data, x.intervalo), (b.isoformat() if b else None)
                if txt:
                    x.data_iv, x.data_iv_fim = x.data, fim
                    x.nota = junta_nota(x.nota, txt)   # ("bt" -> "bt; data entre ...")
                    x.iv_txt = txt
            x.intervalo = None


def _rodadas_em_ordem(datados: list[Jogo], ano_inicio: int, ano_fim: int) -> None:
    """Temporada de 12 meses ou mais (retomada depois da Covid ou de uma parada: Egito, Marrocos e Sudão 2019/20): as
    rodadas da retomada caem nos mesmos meses do começo e a janela dava o ano de início. As rodadas andam para frente:
    rodada cuja data do meio fica mais de 120 dias antes da maior data do meio das rodadas de antes vai para o ano de fim
    (se lá ela fica em ordem); jogo do ano de início mais de 60 dias antes da data do meio da própria rodada (o adiado da
    retomada) também. Por fase, só com 4 rodadas ou mais; nunca além do ano de fim. RC5-072 a 075, RC5-085."""
    fim = date(ano_fim, 12, 31)

    def dia(x: Jogo) -> date:
        return date.fromisoformat(_dia_valido(x.data))

    def um_ano(x: Jogo) -> date:
        return date.fromisoformat(_dia_valido(f"{ano_fim:04d}{x.data[4:]}"))

    por_fase: dict[str, list[Jogo]] = {}
    for x in datados:
        if x.rodada is not None and not x.ano_fixo:
            por_fase.setdefault(x.fase, []).append(x)
    for js in por_fase.values():
        rods = sorted({x.rodada for x in js})
        if len(rods) < 4:
            continue

        def meio(r: int) -> date:
            ds = sorted(dia(x) for x in js if x.rodada == r)
            return ds[(len(ds) - 1) // 2]   # mediana de baixo: os adiados vêm depois e não puxam a data da rodada

        maximo: date | None = None
        for r in rods:
            m = meio(r)
            if maximo and m < maximo - timedelta(days=120):
                mover = [x for x in js if x.rodada == r and x.data[:4] == f"{ano_inicio:04d}"]
                novo = sorted(um_ano(x) for x in mover)[(len(mover) - 1) // 2] if mover else None
                if mover and all(um_ano(x) <= fim for x in mover) and \
                        maximo - timedelta(days=60) <= novo <= maximo + timedelta(days=330):   # (a parada da Covid passou de 6 meses)
                    for x in mover:
                        x.data = f"{ano_fim:04d}{x.data[4:]}"
                    m = meio(r)
            maximo = max(maximo, m) if maximo else m
        fim_fase = min(fim, max(meio(r) for r in rods) + timedelta(days=60))   # o antecipado não vai para depois do fim
        for r in rods:
            m = meio(r)
            for x in js:
                if x.rodada == r and x.data[:4] == f"{ano_inicio:04d}" and dia(x) < m - timedelta(days=60) and \
                        m - timedelta(days=30) <= um_ano(x) <= fim_fase:
                    x.data = f"{ano_fim:04d}{x.data[4:]}"


def _sem_rodada_entre_vizinhos(datados: list[Jogo], ano_inicio: int, ano_fim: int) -> None:
    """Jogo sem rodada ("Round ?") entre jogos que o _rodadas_em_ordem passou para o ano de fim: vai junto, se fica em
    ordem com os vizinhos da página (cta-1 2015/16: "Round ?" [Jul 12] entre a rodada 11 de Jul 11 e a 12 de Jul 31)."""
    for k, x in enumerate(datados):
        if x.rodada is not None or x.ano_fixo or x.data[:4] != f"{ano_inicio:04d}" or k == 0 or k == len(datados) - 1:
            continue
        a, b = datados[k - 1], datados[k + 1]
        if a.data[:4] == b.data[:4] == f"{ano_fim:04d}" and a.fase == x.fase == b.fase:
            novo = f"{ano_fim:04d}{x.data[4:]}"
            if _dia_valido(a.data) <= _dia_valido(novo) <= _dia_valido(b.data):
                x.data = novo


def _sem_data_impossivel(jogos: list[Jogo]) -> None:
    """Data que não existe na página ("[Nov 31]", 29/02 fora de ano bissexto) fica sem data, com o motivo na nota: o dia
    certo não dá para saber (o ogol preenche quando tem o jogo). ALG1-005, revisão de 03/12."""
    for x in jogos:
        try:
            date.fromisoformat(x.data)
        except ValueError:
            aviso = f"a página da RSSSF dá a data {x.data[8:10]}/{x.data[5:7]}/{x.data[:4]}, que não existe"
            x.nota = f"{x.nota}; {aviso}" if x.nota else aviso   # (a marca "bt"/"lt" fica no começo)
            x.data = None


def _acerta_anos(datados: list[Jogo], ano_inicio: int, ano_fim: int, inicio: tuple[int, int] | None, folga: int,
                 semestre: bool = True) -> None:
    if ano_inicio == ano_fim:
        for x in datados:
            x.data = f"{ano_inicio:04d}{x.data[4:]}"
        return
    ini = inicio or _melhor_inicio(datados, inicio_da_temporada(datados), folga)
    if ini[0] <= 6 and semestre:   # começo entre janeiro e junho: o grosso da temporada é do ano de fim (Egito 2012/13); jogo de julho
        fase0 = datados[0].fase   # a dezembro da 1ª fase é de antes da 1ª rodada datada, no ano de início (Marrocos
        for x in datados:         # 1943/44); nas fases seguintes, julho em diante é o fim da temporada (RD Congo 2006/07)
            antes = x.fase == fase0 and int(x.data[5:7]) >= 7
            x.data = f"{(ano_inicio if antes else ano_fim):04d}{x.data[4:]}"
        return
    corte = max(1, _dia_do_ano(*ini) - folga)
    for x in datados:
        d = _dia_do_ano(int(x.data[5:7]), int(x.data[8:10]))
        x.data = f"{(ano_inicio if d >= corte else ano_fim):04d}{x.data[4:]}"
    # fase de depois da temporada (desempate, fase final, jogos de classificação) com data bem antes do fim da 1ª fase: é do
    # ano de fim, no mesmo mês do começo da temporada seguinte ("16th Place Playoff [Oct 8]" de 2021/22, depois de maio)
    fase0 = datados[0].fase
    fim0 = max((x.data for x in datados if x.fase == fase0), default="")
    for x in datados:
        if x.fase != fase0 and x.fase.startswith(_DEPOIS) and x.data[:4] == f"{ano_inicio:04d}" and fim0 and \
                date.fromisoformat(_dia_valido(x.data)) < date.fromisoformat(_dia_valido(fim0)) - timedelta(days=60):
            x.data = f"{ano_fim:04d}{x.data[4:]}"


_DEPOIS = ("Desempate", "Jogos de classificação", "Fase final", "Final", "Semifinal", "Grupo do rebaixamento",
           "Disputa do 3º lugar")


def _dia_valido(d: str) -> str:
    """Data ISO com o dia que existe (a página às vezes dá 31/11 ou 29/02 fora de ano bissexto): só para comparar."""
    a, m, dia = int(d[:4]), int(d[5:7]), int(d[8:10])
    while dia > 28:
        try:
            return date(a, m, dia).isoformat()
        except ValueError:
            dia -= 1
    return date(a, m, dia).isoformat()


def _melhor_inicio(datados: list[Jogo], estimado: tuple[int, int], folga: int) -> tuple[int, int]:
    """Começo da temporada que deixa as rodadas em ordem no tempo: para cada corte possível (o estimado pela 1ª rodada e
    o dia 1 de cada mês), conta as rodadas cuja data mediana fica antes da rodada anterior; fica o corte com menos
    inversões (no empate, o estimado). Resolve página em que a 1ª rodada não tem data."""
    fase0 = datados[0].fase
    datados = [x for x in datados if x.fase == fase0]   # a numeração das rodadas recomeça em cada fase
    rods = sorted({x.rodada for x in datados if x.rodada})
    if len(rods) < 3 or rods[0] <= 1:   # a 1ª rodada tem data: o estimado vale
        return estimado

    def custo(c: tuple[int, int]) -> int:
        corte = max(1, _dia_do_ano(*c) - folga)
        med = {}
        for r in rods:
            ks = sorted((0 if (d := _dia_do_ano(int(x.data[5:7]), int(x.data[8:10]))) >= corte else 1, d)
                        for x in datados if x.rodada == r)
            med[r] = ks[len(ks) // 2]
        return sum(1 for a, b in zip(rods, rods[1:]) if med[b] < med[a])

    cands = [estimado] + [(m, 1) for m in range(1, 13)]
    return min(cands, key=lambda c: (custo(c), c != estimado))


def _continuados(jogos: list[Jogo]) -> None:
    """Jogo suspenso e continuado depois aparece duas vezes na página: fica a linha da continuação (placar final),
    com a nota da suspensão; a primeira vira "duplicado" e sai."""
    for i, j in enumerate(jogos):
        if not re.search(r"suspend|interrupt|abandon", j.nota, re.I) or j.gm_of is not None or \
                j.especial in ("awd", "wo_m", "wo_v"):
            continue   # (decidido fora de campo, com placar ou W.O.: não foi jogado de novo)
        continuado = re.search(r"continu|resum|complet|finished on|played on", j.nota, re.I) and \
            not re.search(r"(refus\w*|declined|unable|failed|not|n't) (to )?continu", j.nota, re.I)   # "refused to continue"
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
_NOTA_KW = re.compile(r"suspend|abandon|award|won the points|annul|not played|replay|forfeit|walk ?over|deducted|lost the points|"
                      r"interrupt|continued|postponed|finished at|played (at|on)|was given", re.I)


def oficial(j: Jogo) -> None:
    """Placar oficial a partir da nota: "Awarded 2-0", "won the points (0-1)", "awarded 1-0 to X". Na ordem mandante-visitante.
    Sem placar: "awarded wp-lp" e "X lost the points" viram W.O. (vitória sem gols, como a tabela conta);
    "Suspended ...; not continued" sem decisão: vale o placar do momento (é o que as tabelas dos anos 1990 contam)."""
    m = re.search(r"awarded\s*\(?(wp\s*[-:]\s*lp|lp\s*[-:]\s*wp)", j.nota, re.I)
    if m:
        j.especial = "wo_m" if m.group(1).lower().startswith("wp") else "wo_v"
        return
    # decisão anulada ("awarded 2-0 to X; award annulled"): com placar de campo, vale ele (ssd-1); sem placar de campo e
    # com o jogo a refazer ("award revoked, to be replayed"), o jogo não foi jogado; sem isso, segue como antes
    # (vale a última decisão: "... that decision was revoked and a replay ordered that never was fixtured and at the end
    # of the season, the match was awarded 0-3 to Colombe", cmr-1 2024/25)
    revogada = list(_DECISAO_ANULADA.finditer(j.nota))
    if revogada and not re.search(r"\bawarded\b", j.nota[revogada[-1].end():], re.I):
        if j.gm is not None:
            return
        if re.search(r"\breplay", j.nota, re.I):
            j.especial, j.gm_of, j.gv_of = "n/p", None, None
            return
    # "awarded to X" sem placar dado (o placar que vem é o de campo: "awarded to X; originally 1-1", gam-1 e som-1): os
    # pontos vão para X, sem gols (W.O.), e não derrota para os dois
    m = re.search(r"\bawarded\s+to\s+([A-Z][\w'.-]+(?: [A-Z][\w'.-]+)?)", j.nota)
    placar_dado = re.search(r"awarded\s*\(?\d{1,2}\s*[-:]\s*\d|\d{1,2}\s*[-:]\s*\d{1,2}\s+(?:win\s+)?(?:\([^)]*\)\s+)?to\s+[A-Z]|"
                            r"awarded\s+to\s+(?:(?!orig)[^;\]]){1,40}?\(?\d{1,2}\s*[-:]\s*\d{1,2}", j.nota, re.I)
    if m and not placar_dado and not _DECISAO_INCERTA.search(j.nota):
        q = chave(m.group(1)).split()
        casa = bool(q) and q[0] in chave(j.mandante).split()
        fora = bool(q) and q[0] in chave(j.visitante).split()
        if casa != fora:
            if j.gm is not None and j.especial in ("", "awd"):
                j.nota = f"placar em campo {j.gm}-{j.gv}; {j.nota}"
                j.gm = j.gv = None
            j.especial, j.gm_of, j.gv_of = ("wo_m" if casa else "wo_v"), None, None
            return
    # derrota para os dois ("awarded a 0-0 loss against them", "awarded 0-3 against both clubs"): sem placar; a tabela
    # conta um jogo e uma derrota para cada (cmr-1 2014)
    if re.search(r"\bagainst (both|them)\b", j.nota, re.I) and re.search(r"award|loss", j.nota, re.I):
        j.especial, j.gm_of, j.gv_of = "awd", None, None
        if j.gm is not None:
            j.nota = f"placar em campo {j.gm}-{j.gv}; {j.nota}"
            j.gm = j.gv = None
        return
    for rx in (r"(\d{1,2})\s*-\s*(\d{1,2})\s+(?:win\s+)?(?:\([^)]*\)\s+)?to\s+([A-Z][\w'.-]+(?: [A-Z][\w'.-]+)?)",
               r"for\s+([A-Z][\w'.-]+(?: [A-Z][\w'.-]+)?)\s+as\s+an?\s+(\d{1,2})\s*-\s*(\d{1,2})\s+win"):
        m = re.search(rx, j.nota)
        if not m or not re.search(r"award|won|given", j.nota, re.I):
            continue
        g = m.groups()
        quem, a, b = (g[2], int(g[0]), int(g[1])) if g[0].isdigit() else (g[0], int(g[1]), int(g[2]))
        q = chave(quem).split()
        casa = bool(q) and q[0] in chave(j.mandante).split()
        fora = bool(q) and q[0] in chave(j.visitante).split()
        if casa != fora and a != b:
            j.gm_of, j.gv_of = (max(a, b), min(a, b)) if casa else (min(a, b), max(a, b))
            if not j.especial:
                j.especial = "awd"
            return
    m = re.search(r"(?:awarded|won the points|points? (?:were )?given|result(?:ed)? (?:as|in)|declared)\D{0,30}?\(?(\d{1,2})\s*[-:]\s*(\d{1,2})\)?",
                  j.nota, re.I)
    if m:
        j.gm_of, j.gv_of = int(m.group(1)), int(m.group(2))
        if not j.especial:
            j.especial = "awd"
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


def ordena_eliminados(resto: list[tuple]) -> list[tuple]:
    """Ordem dos clubes que vêm de outras tabelas (D-02, CIV1-019): pela fase alcançada e, na mesma fase, pelos pontos,
    saldo e gols pró; dentro de uma mesma tabela fica a ordem da página (o desempate dela: confronto direto, sorteio), e
    as tabelas se intercalam. Com tabelas de tamanhos diferentes na mesma fase (o número de jogos de cada uma), pontos,
    saldo e gols pró por jogo (D-247, RC5-240). resto: (nível da fase, posição na tabela, pontos, saldo, gols pró, linha,
    tabela)."""
    saida: list[tuple] = []
    for nivel in sorted({x[0] for x in resto}, reverse=True):
        filas: dict[int, list[tuple]] = {}
        for x in resto:
            if x[0] == nivel:
                filas.setdefault(id(x[6]), []).append(x)
        filas_l = [sorted(v, key=lambda x: x[1]) for v in filas.values()]
        jogos = {max((x[5].get("j") or 0 for x in f), default=0) for f in filas_l}
        por_jogo = len(jogos) > 1 and 0 not in jogos

        def chave(f, por_jogo=por_jogo):
            x = f[0]
            n = (x[5].get("j") or 0) if por_jogo else 0
            num = (x[2] / n, x[3] / n, x[4] / n) if n else (x[2], x[3], x[4])
            return (-num[0], -num[1], -num[2], x[1], x[5]["clube"])
        while any(filas_l):
            f = min((f for f in filas_l if f), key=chave)
            saida.append(f.pop(0))
    return saida


def reposiciona_pelos_pontos(linhas: list[dict], publicados: list[int]) -> list[dict]:
    """Linhas de uma tabela publicada, na ordem da página, e os pontos de cada uma na página. A linha que ficou com outros
    pontos (trocada pelos números dos jogos, erro de digitação da tabela) vai para a posição dos pontos, depois das
    empatadas; as outras ficam na ordem da página (ALG1-004, revisão de 03/12)."""
    fica = [r for r, p in zip(linhas, publicados) if r["pts"] == p]
    for r in [r for r, p in zip(linhas, publicados) if r["pts"] != p]:
        fica.insert(next((i for i, x in enumerate(fica) if x["pts"] < r["pts"]), len(fica)), r)
    return fica
