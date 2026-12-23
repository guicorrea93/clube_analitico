"""Cadastro dos clubes montenegrinos (mne-1).

Chave: o nome de exibição no painel, o nome do artigo da Wikipédia sem a sigla (FK, OFK) ("Lovćen", "Petrovac", artigo
OFK Petrovac; "Grbalj", artigo OFK Grbalj; "Bar", artigo OFK Bar; "Podgorica", artigo FK Podgorica; "Mladost Donja Gorica",
artigo OFK Mladost Donja Gorica). O OFK Titograd fica com a sigla, como o OFK Beograd do srb-1: "Titograd" sozinho é o nome
antigo da cidade (e o do Budućnost na Iugoslávia, "Budućnost Titograd"). O "Arsenal" das tabelas fica "Arsenal Tivat", o
título do artigo (FK Arsenal Tivat): "Arsenal" é o clube inglês. Os clubes que já estão nos cadastros da Sérvia
(clubes_srb.py) e da Iugoslávia (clubes_yug.py) ficam com a chave de lá: Budućnost Podgorica, Sutjeska Nikšić, Zeta,
Mogren, Kom, Rudar Pljevlja e Jedinstvo Bijelo Polje. País: MNE.

Identidade (Guilherme, 23/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 23/12/2026): o FK Grbalj com o OFK Grbalj; o FK Mladost Podgorica com o OFK Titograd (o
campeão de 2015/16, com o nome novo desde 2018; "Mladost CKB" em 2007/08); o FK Otrant com o FK Otrant-Olympic. Os três
"Mladost" de Podgorica são artigos diferentes e ficam separados, pelo código do ogol: o Mladost Podgorica / OFK Titograd
(8804); a antiga OFK Mladost 1970, de Lješkopolje, que é o FK Podgorica desde 2019 (105528); e o OFK Mladost Donja Gorica,
fundado em 2019 ("Mladost DG", 246190).

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "Budućnost
(Podgorica)", "FK Mladost CKB (Podgorica)", "Mladost (Donja Gorica)" e, nas rodadas, só "Mladost").
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "Arsenal Tivat": ["Tivat", "MNE"], "Bar": ["Bar", "MNE"], "Berane": ["Berane", "MNE"], "Bokelj": ["Kotor", "MNE"],
    "Budućnost Podgorica": ["Podgorica", "MNE"], "Dečić": ["Tuzi", "MNE"], "Grbalj": ["Radanovići", "MNE"],
    "Iskra Danilovgrad": ["Danilovgrad", "MNE"], "Jedinstvo Bijelo Polje": ["Bijelo Polje", "MNE"],
    "Jezero": ["Plav", "MNE"], "Kom": ["Podgorica", "MNE"], "Lovćen": ["Cetinje", "MNE"],
    "Mladost Donja Gorica": ["Podgorica", "MNE"], "Mogren": ["Budva", "MNE"], "Mornar": ["Bar", "MNE"],
    "OFK Titograd": ["Podgorica", "MNE"], "Otrant-Olympic": ["Ulcinj", "MNE"], "Petrovac": ["Petrovac", "MNE"],
    "Podgorica": ["Podgorica", "MNE"], "Rudar Pljevlja": ["Pljevlja", "MNE"], "Sutjeska Nikšić": ["Nikšić", "MNE"],
    "Zeta": ["Golubovci", "MNE"], "Čelik Nikšić": ["Nikšić", "MNE"],
}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas) -> chave
LINKS = {
    "FK Arsenal Tivat": "Arsenal Tivat", "OFK Bar": "Bar", "FK Berane": "Berane", "FK Bokelj": "Bokelj",
    "FK Budućnost Podgorica": "Budućnost Podgorica", "FK Budućnost": "Budućnost Podgorica", "FK Dečić": "Dečić",
    "OFK Grbalj": "Grbalj", "FK Grbalj": "Grbalj", "FK Iskra Danilovgrad": "Iskra Danilovgrad",
    "FK Jedinstvo Bijelo Polje": "Jedinstvo Bijelo Polje", "FK Jezero": "Jezero", "FK Kom": "Kom", "FK Lovćen": "Lovćen",
    "OFK Mladost Donja Gorica": "Mladost Donja Gorica", "FK Mogren": "Mogren", "FK Mornar": "Mornar",
    "OFK Titograd": "OFK Titograd", "FK Mladost Podgorica": "OFK Titograd", "FK Otrant-Olympic": "Otrant-Olympic",
    "FK Otrant": "Otrant-Olympic", "OFK Petrovac": "Petrovac", "FK Podgorica": "Podgorica",
    "FK Rudar Pljevlja": "Rudar Pljevlja", "FK Sutjeska Nikšić": "Sutjeska Nikšić", "FK Zeta": "Zeta",
    "FK Čelik Nikšić": "Čelik Nikšić",
}

# código do ogol -> chave (preenchido pelos calendários de 2006/07 a 2026/27; os mesmos códigos do clubes_srb.py)
OGOL: dict[str, str] = {
    "22902": "Arsenal Tivat", "45202": "Bar", "8802": "Berane", "9698": "Bokelj", "4825": "Budućnost Podgorica",
    "8805": "Dečić", "8801": "Grbalj", "48382": "Iskra Danilovgrad", "5926": "Jedinstvo Bijelo Polje", "23032": "Jezero",
    "2126": "Kom", "9699": "Lovćen", "246190": "Mladost Donja Gorica", "8803": "Mogren", "22903": "Mornar",
    "8804": "OFK Titograd", "31281": "Otrant-Olympic", "8799": "Petrovac", "105528": "Podgorica",
    "8800": "Rudar Pljevlja", "2122": "Sutjeska Nikšić", "2120": "Zeta", "13434": "Čelik Nikšić",
}

# nome normalizado (o da RSSSF, com a cidade entre parênteses ou sem ela) -> chave
PADROES: list[tuple[str, str]] = [
    (r"^buducnost", "Budućnost Podgorica"),
    (r"^sutjeska", "Sutjeska Nikšić"),
    (r"^rudar", "Rudar Pljevlja"),
    (r"^jedinstvo", "Jedinstvo Bijelo Polje"),
    (r"^mladost (dg|donja gorica)", "Mladost Donja Gorica"),
    (r"^mladost( ckb)?( podgorica)?$|^ofk titograd|^titograd", "OFK Titograd"),
    (r"^celik", "Čelik Nikšić"),
    (r"^iskra", "Iskra Danilovgrad"),
    (r"^arsenal", "Arsenal Tivat"),
    (r"^otrant", "Otrant-Olympic"),
    (r"^lovcen", "Lovćen"),
    (r"^grbalj", "Grbalj"),
    (r"^petrovac", "Petrovac"),
    (r"^mornar", "Mornar"),
    (r"^(ofk )?bar$", "Bar"),
    (r"^jezero", "Jezero"),
    (r"^kom( podgorica)?$", "Kom"),
    (r"^podgorica( podgorica)?$", "Podgorica"),
]

# (sem refundados que o ogol junte num código)
FAMILIAS: list[list[str]] = []


def por_temporada(c: str | None, t: str | None) -> str | None:
    """"Mladost" sozinho, nas rodadas da RSSSF: o Mladost Podgorica (OFK Titograd) até 2017/18, o Mladost Donja Gorica
    desde 2023/24 (os dois nunca estiveram juntos na liga)."""
    if c == "OFK Titograd" and t and t >= "2023/24":
        return "Mladost Donja Gorica"
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ.]", "", s or "")
    s = s.replace("đ", "dj").replace("Đ", "Dj")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_INDICE.update({_normal(a): c for a, c in LINKS.items() if _normal(a) not in _INDICE})
_PADROES = [(re.compile(p), c) for p, c in PADROES]


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip()
    return LINKS.get(a, a if a in CLUBES else None)


def esd(nome: str, temporada: str | None = None) -> str | None:
    """O nome inteiro e, sem achar, sem a cidade entre parênteses da RSSSF ("FK Zeta (Golubovci)" -> "Zeta")."""
    n = _normal(nome)
    s = _normal(re.sub(r"\s*\([^)]*\)\s*$", "", nome or ""))
    c = None
    for x in (n, re.sub(r"^(?:fk|ofk|fc)\s+", "", n), s, re.sub(r"^(?:fk|ofk|fc)\s+", "", s)):
        c = c or _INDICE.get(x)
        if c is None:
            c = next((y for pp, y in _PADROES if pp.search(x)), None)
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return OGOL.get(str(codigo))


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
