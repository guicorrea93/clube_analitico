"""Cadastro dos clubes samarineses (smr-1).

Chave: o nome de exibição no painel, o título do artigo da Wikipédia (em inglês) sem a sigla (SC, SP, SS, AS, AC, FC) e sem o
"Calcio" (como no ita-1): "Faetano" (SC Faetano), "San Giovanni" (AS San Giovanni), "La Fiorita" (SP La Fiorita), "Fiorentino"
(FC Fiorentino), "Cailungo" (SP Cailungo), "Libertas" (AC Libertas), "Tre Penne" (SP Tre Penne), "Murata" (SS Murata),
"Folgore Falciano" (SS Folgore Falciano Calcio), "Pennarossa" (SS Pennarossa), "Domagnano" (FC Domagnano), "Cosmos" (S.S.
Cosmos), "Tre Fiori" (Tre Fiori FC), "Aurora" (S.P. Aurora), "Virtus" (AC Virtus), "Juvenes/Dogana" (AC Juvenes/Dogana).
País: SMR.

Identidade (Guilherme, 23/12/2026, identidade 1 com exceções): um clube por artigo da Wikipédia, seguindo os
redirecionamentos (consulta de 23/12/2026, data/coleta/smr-1/wikipedia/_redirecionamentos.json) e os links das tabelas das
temporadas:
- o SS Montevito (até 2004/05) é o FC Fiorentino: "S.S. Montevito" redireciona para "FC Fiorentino", e a RSSSF
  (sanmchamp.html) diz "SS Montevito (Fiorentino) [now called Fiorentino]". O Tre Fiori, também de Fiorentino, é outro clube
  (artigo "Tre Fiori FC");
- o S.S. Folgore/Falciano é o SS Folgore Falciano Calcio (redirecionamento); o S.S. San Giovanni é o AS San Giovanni; o S.S.
  Virtus é o AC Virtus;
- EXCEÇÃO à identidade 1 (Guilherme, 23/12/2026): o SS Juvenes (Serravalle) e o GS/SGS Dogana (Dogana) ficam separados até a
  fusão de 2000: os links das tabelas levam os dois ao artigo "AC Juvenes/Dogana", mas os dois jogaram a mesma temporada em
  1985/86, 1996/97, 1997/98, 1998/99 e 1999/2000 (RSSSF e Wikipédia). Depois da fusão (desde 2000/01), o AC Juvenes/Dogana
  é o clube do artigo ("Juvenes/Dogana");
- o San Marino Academy U-22 (desde 2023/24) tem chave própria: o link das tabelas ("San Marino Academy U22") é vermelho, e
  "San Marino Academy" redireciona para "San Marino Academy (women)", o time feminino;
- nomes que já existem noutro país (o carregador recusa nome repetido): "Aurora" (bol-1) e "Cosmos" (pan-1) ficam "Aurora
  (San Marino)" e "Cosmos (San Marino)" na exibição.

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado, sem a sigla e sem a cidade entre parênteses ->
chave, com a faixa de temporadas: "Juvenes" é o SS Juvenes até 1999/2000 e "Juvenes/Dogana" o clube da fusão; a RSSSF escreve
"Fiorita", "S Giovanni", "Folgore/F", "Juvenes/D", "S.M. Academy").
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "Faetano": ["Faetano", "SMR"], "San Giovanni": ["San Giovanni", "SMR"], "La Fiorita": ["Montegiardino", "SMR"],
    "Fiorentino": ["Fiorentino", "SMR"], "Cailungo": ["Borgo Maggiore", "SMR"], "Libertas": ["Borgo Maggiore", "SMR"],
    "Tre Penne": ["San Marino", "SMR"], "Murata": ["Murata", "SMR"], "Folgore Falciano": ["Falciano", "SMR"],
    "Pennarossa": ["Chiesanuova", "SMR"], "Domagnano": ["Domagnano", "SMR"], "Cosmos": ["Serravalle", "SMR"],
    "Tre Fiori": ["Fiorentino", "SMR"], "Aurora": ["San Marino", "SMR"], "Virtus": ["Acquaviva", "SMR"],
    "Juvenes": ["Serravalle", "SMR"], "Dogana": ["Dogana", "SMR"], "Juvenes/Dogana": ["Serravalle", "SMR"],
    "San Marino Academy U-22": [None, "SMR"],
}

# nome de exibição diferente da chave (o nome já existe noutro país)
EXIBICAO: dict[str, str] = {"Aurora": "Aurora (San Marino)", "Cosmos": "Cosmos (San Marino)"}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas) -> chave. O "AC Juvenes/Dogana" depende da
# temporada e do rótulo (link())
LINKS = {
    "SC Faetano": "Faetano", "S.C. Faetano": "Faetano", "AS San Giovanni": "San Giovanni", "A.S. San Giovanni": "San Giovanni",
    "S.S. San Giovanni": "San Giovanni", "SP La Fiorita": "La Fiorita", "S.P. La Fiorita": "La Fiorita",
    "FC Fiorentino": "Fiorentino", "F.C. Fiorentino": "Fiorentino", "S.S. Montevito": "Fiorentino",
    "SP Cailungo": "Cailungo", "S.P. Cailungo": "Cailungo", "AC Libertas": "Libertas", "A.C. Libertas": "Libertas",
    "SP Tre Penne": "Tre Penne", "S.P. Tre Penne": "Tre Penne", "SS Murata": "Murata", "S.S. Murata": "Murata",
    "SS Folgore Falciano Calcio": "Folgore Falciano", "S.S. Folgore Falciano Calcio": "Folgore Falciano",
    "S.S. Folgore/Falciano": "Folgore Falciano", "SS Pennarossa": "Pennarossa", "S.S. Pennarossa": "Pennarossa",
    "FC Domagnano": "Domagnano", "F.C. Domagnano": "Domagnano", "S.S. Cosmos": "Cosmos", "SS Cosmos": "Cosmos",
    "Tre Fiori FC": "Tre Fiori", "Tre Fiori F.C.": "Tre Fiori", "S.P. Tre Fiori": "Tre Fiori", "SP Tre Fiori": "Tre Fiori",
    "Società Polisportiva Tre Fiori": "Tre Fiori", "S.P. Aurora": "Aurora", "AC Virtus": "Virtus", "A.C. Virtus": "Virtus",
    "S.S. Virtus": "Virtus", "San Marino Academy U22": "San Marino Academy U-22",
    "San Marino Academy": "San Marino Academy U-22",
}
JUVENES_DOGANA = {"AC Juvenes/Dogana", "A.C. Juvenes/Dogana", "Juvenes/Dogana"}

# código do ogol -> chave (desde 2008/09)
OGOL: dict[str, str] = {
    "1096": "Domagnano", "2102": "Juvenes/Dogana", "2103": "Cailungo", "2104": "Pennarossa", "2105": "Libertas",
    "2106": "San Giovanni", "2107": "Tre Penne", "2108": "La Fiorita", "2109": "Folgore Falciano", "2110": "Tre Fiori",
    "2111": "Murata", "2112": "Virtus", "2113": "Faetano", "2114": "Cosmos", "23749": "Fiorentino",
    "249347": "San Marino Academy U-22",
}

# nome normalizado (sem a sigla e sem a cidade entre parênteses) -> chave, com a faixa de temporadas (ano de início)
PADROES: list[tuple] = [
    (r"^faetano$", 0, 9999, "Faetano"),
    (r"^s(an)? giovanni$", 0, 9999, "San Giovanni"),
    (r"^(la )?fiorita$", 0, 9999, "La Fiorita"),
    (r"^montevito( fiorentino)?$|^fiorentino$", 0, 9999, "Fiorentino"),
    (r"^cailungo( borgo ?maggiore)?$", 0, 9999, "Cailungo"),
    (r"^libertas( borgo ?maggiore)?$", 0, 9999, "Libertas"),
    (r"^tre penne( san marino)?$", 0, 9999, "Tre Penne"),
    (r"^murata$", 0, 9999, "Murata"),
    (r"^folgore( falciano| falcinao| f)?( calcio)?$", 0, 9999, "Folgore Falciano"),
    (r"^pennarossa( chiesanuova)?$", 0, 9999, "Pennarossa"),
    (r"^domagnano$", 0, 9999, "Domagnano"),
    (r"^cosmos( falciano)?$", 0, 9999, "Cosmos"),
    (r"^tre fiori( fiorentino)?$", 0, 9999, "Tre Fiori"),
    (r"^aurora$", 0, 9999, "Aurora"),
    (r"^virtus( acquaviva)?$", 0, 9999, "Virtus"),
    (r"^juvenes( serravalle)?$", 0, 1999, "Juvenes"),
    (r"^dogana$", 0, 1999, "Dogana"),
    (r"^j?juvenes ?(dogana|d)?$", 2000, 9999, "Juvenes/Dogana"),
    (r"^(san marino|s m) academy( u ?22)?$|^academy u ?22$", 0, 9999, "San Marino Academy U-22"),
]
# siglas e formas jurídicas no começo do nome (tiradas antes dos padrões)
SIGLA = re.compile(r"^(societa (polisportiva|sportiva|calcio) |s calcio |(sgs|sp|ss|sc|gs|ac|as|fc|s s|s p|s c|a c|a s|f c|g s) )+")

# (sem refundados que o ogol junte num código)
FAMILIAS: list[list[str]] = []


def _ano(t: str | None) -> int | None:
    return int(t[:4]) if t and t[:4].isdigit() else None


def _normal(s: str) -> str:
    s = re.sub(r"\s*\([^)]*\)", " ", s or "")
    s = re.sub(r"['’`ʼ´.·/-]", " ", s)
    s = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                     .decode().lower())).strip()
    return SIGLA.sub("", s + " ").strip()


_PADROES = [(re.compile(p), a, b, c) for p, a, b, c in PADROES]


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    ano = _ano(temporada)
    for pp, a, b, y in _PADROES:
        if (ano is None or a <= ano <= b) and pp.search(n):
            return y
    return None


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    """A chave do alvo de um link; o "AC Juvenes/Dogana" é o Juvenes ou o Dogana (pelo rótulo) até 1999/2000."""
    if not alvo:
        return None
    a = alvo.strip().replace("_", " ")
    if a in JUVENES_DOGANA:
        ano = _ano(temporada)
        if ano is not None and ano <= 1999:
            return esd(nome or "", temporada)
        return "Juvenes/Dogana"
    return LINKS.get(a, a if a in CLUBES else None)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return OGOL.get(str(codigo))


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return EXIBICAO.get(chave_clube, chave_clube)
