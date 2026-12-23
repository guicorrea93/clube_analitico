"""Cadastro dos clubes norte-irlandeses (nir-1).

Chave: o nome de exibição no painel, o título do artigo da Wikipédia (en) sem a sigla (F.C., A.F.C.) ("Linfield",
"Lisburn Distillery", "Belfast Celtic", "Queen's Island"). Os clubes de Dublin e o Derry City, que também estão no irl-1,
usam as chaves do clubes_irl.py ("Bohemian", "Shelbourne", "Derry City"). Com o nome de um clube de outro país já no
banco, a cidade entre parênteses: "YMCA (Belfast)" (há o YMCA de Dublin no irl-1), "Royal Scots (Belfast)" e "King's Own
Scottish Borderers (Belfast)" (o hkg-1 tem os times desses regimentos em Hong Kong). Com dois artigos do mesmo nome, o mais
novo fica sem o ano e o antigo com o ano de fundação entre parênteses (como o "Cork City (1938)" do irl-1): "Newry City
(1923)" (artigo Newry City F.C., o antigo Newry Town, de 1923 a 2012) e "Newry City" (artigo Newry City A.F.C., de 2013).
País: NIR; IRL para os clubes de Dublin da Irish League de antes de 1921 (Bohemian, Shelbourne, Tritonville). Os times dos
regimentos do exército britânico (Lancashire Fusiliers, North Staffordshire Regiment, Royal Scots e King's Own Scottish
Borderers, de 1891/92 a 1903/04) ficam com o país NIR e a cidade Belfast, onde estavam aquartelados (decisão do Guilherme,
23/12/2026), com uma nota (NOTAS).

Identidade (Guilherme, 23/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 23/12/2026, data/coleta/nir-1/wikipedia/redirecionamentos.json): o "Bohemian Dublin" da
tabela de 1905/06 com o Bohemian F.C.; o "Queens Island F.C." com o Queen's Island F.C. O Distillery (até 1999) e o
Lisburn Distillery são o mesmo artigo; o Newry Town e o Newry City de 1923 também. Separados: o Ballymena F.C. (1928/29 a
1933/34) e o Ballymena United (desde 1934/35), artigos diferentes; o Newry City F.C. e o Newry City A.F.C.; o Belfast
Celtic (o "Celtic FC" da RSSSF) e o Celtic da Escócia; o Derry Celtic e o Donegal Celtic.

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "Linfield
Belfast", "Derry Celtic Londonderry", "KOSB Regiment Belfast", "Belfast YMCA", "FC Coleraine", "Ligoneil"). "Ballymena"
e "Newry" mudam de clube com a temporada (POR_TEMPORADA).
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "Ards": ["Newtownards", "NIR"], "Armagh City": ["Armagh", "NIR"], "Ballinamallard United": ["Ballinamallard", "NIR"],
    "Ballyclare Comrades": ["Ballyclare", "NIR"], "Ballymena": ["Ballymena", "NIR"],
    "Ballymena United": ["Ballymena", "NIR"], "Bangor": ["Bangor", "NIR"], "Barn": ["Carrickfergus", "NIR"],
    "Belfast Celtic": ["Belfast", "NIR"], "Bohemian": ["Dublin", "IRL"], "Carrick Rangers": ["Carrickfergus", "NIR"],
    "Clarence": ["Belfast", "NIR"], "Cliftonville": ["Belfast", "NIR"], "Coleraine": ["Coleraine", "NIR"],
    "Crusaders": ["Belfast", "NIR"], "Derry Celtic": ["Derry", "NIR"], "Derry City": ["Derry", "NIR"],
    "Derry Olympic": ["Derry", "NIR"], "Donegal Celtic": ["Belfast", "NIR"], "Dungannon Swifts": ["Dungannon", "NIR"],
    "Glenavon": ["Lurgan", "NIR"], "Glentoran": ["Belfast", "NIR"], "Institute": ["Derry", "NIR"],
    "King's Own Scottish Borderers (Belfast)": ["Belfast", "NIR"], "Lancashire Fusiliers": ["Belfast", "NIR"],
    "Larne": ["Larne", "NIR"], "Ligoniel": ["Belfast", "NIR"], "Limavady United": ["Limavady", "NIR"],
    "Linfield": ["Belfast", "NIR"], "Lisburn Distillery": ["Lisburn", "NIR"], "Loughgall": ["Loughgall", "NIR"],
    "Milford": ["Milford", "NIR"], "Milltown": ["Belfast", "NIR"], "Newry City": ["Newry", "NIR"],
    "Newry City (1923)": ["Newry", "NIR"], "North Staffordshire Regiment": ["Belfast", "NIR"],
    "Oldpark": ["Belfast", "NIR"], "Omagh Town": ["Omagh", "NIR"], "Portadown": ["Portadown", "NIR"],
    "Queen's Island": ["Belfast", "NIR"], "Royal Scots (Belfast)": ["Belfast", "NIR"], "Shelbourne": ["Dublin", "IRL"],
    "St Columb's Court": ["Derry", "NIR"], "Tritonville": ["Dublin", "IRL"], "Ulster": ["Belfast", "NIR"],
    "Warrenpoint Town": ["Warrenpoint", "NIR"], "YMCA (Belfast)": ["Belfast", "NIR"],
}

# nota do clube, para a observação das linhas da classificação (os times dos regimentos britânicos)
_REGIMENTO = ("time do regimento do exército britânico aquartelado em Belfast (sem sede própria): país NIR e cidade "
              "Belfast por decisão do Guilherme (23/12/2026)")
NOTAS: dict[str, str] = {
    "Lancashire Fusiliers": _REGIMENTO, "North Staffordshire Regiment": _REGIMENTO, "Royal Scots (Belfast)": _REGIMENTO,
    "King's Own Scottish Borderers (Belfast)": _REGIMENTO,
}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas) -> chave; os redirecionamentos de
# 23/12/2026 já resolvidos (o resto é o título do artigo sem a sigla)
LINKS = {
    "Ards F.C.": "Ards", "Armagh City F.C.": "Armagh City", "Ballinamallard United F.C.": "Ballinamallard United",
    "Ballyclare Comrades F.C.": "Ballyclare Comrades", "Ballymena F.C.": "Ballymena",
    "Ballymena United F.C.": "Ballymena United", "Bangor F.C.": "Bangor", "Barn F.C.": "Barn",
    "Belfast Celtic F.C.": "Belfast Celtic", "Bohemian Dublin": "Bohemian", "Bohemian F.C.": "Bohemian",
    "Carrick Rangers F.C.": "Carrick Rangers", "Clarence F.C.": "Clarence", "Cliftonville F.C.": "Cliftonville",
    "Coleraine F.C.": "Coleraine", "Crusaders F.C.": "Crusaders", "Derry Celtic F.C.": "Derry Celtic",
    "Derry City F.C.": "Derry City", "Derry Olympic F.C.": "Derry Olympic", "Donegal Celtic F.C.": "Donegal Celtic",
    "Dungannon Swifts F.C.": "Dungannon Swifts", "Glenavon F.C.": "Glenavon", "Glentoran F.C.": "Glentoran",
    "Institute F.C.": "Institute", "King's Own Scottish Borderers F.C.": "King's Own Scottish Borderers (Belfast)",
    "Lancashire Fusiliers F.C.": "Lancashire Fusiliers", "Larne F.C.": "Larne", "Ligoniel F.C.": "Ligoniel",
    "Limavady United F.C.": "Limavady United", "Linfield F.C.": "Linfield", "Lisburn Distillery F.C.": "Lisburn Distillery",
    "Loughgall F.C.": "Loughgall", "Milford F.C.": "Milford", "Milltown F.C.": "Milltown",
    "Newry City A.F.C.": "Newry City", "Newry City F.C.": "Newry City (1923)",
    "North Staffordshire Regiment F.C.": "North Staffordshire Regiment", "Oldpark F.C.": "Oldpark",
    "Omagh Town F.C.": "Omagh Town", "Portadown F.C.": "Portadown", "Queens Island F.C.": "Queen's Island",
    "Queen's Island F.C.": "Queen's Island", "Royal Scots F.C.": "Royal Scots (Belfast)", "Shelbourne F.C.": "Shelbourne",
    "St Columb's Court F.C.": "St Columb's Court", "Tritonville F.C.": "Tritonville", "Ulster F.C.": "Ulster",
    "Warrenpoint Town F.C.": "Warrenpoint Town", "YMCA F.C. (Belfast)": "YMCA (Belfast)",
}

# código do ogol -> chave (desde 2003/04)
OGOL: dict[str, str] = {
    "1069": "Coleraine", "1070": "Portadown", "10842": "Carrick Rangers", "183": "Glentoran", "1956": "Lisburn Distillery",
    "1957": "Ballymena United", "1958": "Ards", "1959": "Larne", "1960": "Limavady United", "1961": "Omagh Town",
    "1963": "Institute", "1964": "Newry City (1923)", "1965": "Dungannon Swifts", "1966": "Cliftonville",
    "1967": "Glenavon", "40449": "Donegal Celtic", "55493": "Loughgall", "61731": "Warrenpoint Town",
    "7723": "Armagh City", "7724": "Ballinamallard United", "7729": "Bangor", "99991": "Newry City",
    "crusaders": "Crusaders", "linfield": "Linfield",
}

# nome normalizado (o da RSSSF, do ogol e da ESPN; sem a cidade do fim e sem "FC") -> chave
PADROES: list[tuple[str, str]] = [
    (r"^ards( fc)?$", "Ards"),
    (r"^armagh( city)?$", "Armagh City"),
    (r"^ballinamallard( united| utd| u)?$", "Ballinamallard United"),
    (r"^ballyclare( comrades| c)?$", "Ballyclare Comrades"),
    (r"^ballymena (united|utd|u)$", "Ballymena United"),
    (r"^barn( united| utd)?$", "Barn"),
    (r"^(belfast )?celtic$", "Belfast Celtic"),
    (r"^bohemians?$", "Bohemian"),
    (r"^carrick( rangers| r)?$", "Carrick Rangers"),
    (r"^derry city$", "Derry City"),
    (r"^dungannon( swifts| s)?$", "Dungannon Swifts"),
    (r"^ins[ti]{1,2}tute$", "Institute"),
    (r"^(kosb|kings own scottish borderers)( regiment)?$", "King's Own Scottish Borderers (Belfast)"),
    (r"^lancashire fusiliers$", "Lancashire Fusiliers"),
    (r"^ligon[ie]{2}l$", "Ligoniel"),
    (r"^limavady( united| utd| u)?$", "Limavady United"),
    (r"^(lisburn )?distillery$", "Lisburn Distillery"),
    (r"^lough?gall$", "Loughgall"),
    (r"^newry city afc$", "Newry City"),
    (r"^north staffordshire( regiment)?$", "North Staffordshire Regiment"),
    (r"^omagh( town)?$", "Omagh Town"),
    (r"^queens? island$", "Queen's Island"),
    (r"^royal scots( regiment)?$", "Royal Scots (Belfast)"),
    (r"^shelbourne$", "Shelbourne"),
    (r"^st ?columbs court$", "St Columb's Court"),
    (r"^tritonville$", "Tritonville"),
    (r"^warrenpoint( town)?$", "Warrenpoint Town"),
    (r"^(belfast )?ymca$", "YMCA (Belfast)"),
]

# nome que muda de clube com a temporada (o ano de início): padrão -> [(de, até, chave)]
POR_TEMPORADA: dict[str, list[tuple[int, int, str]]] = {
    # "Ballymena": o Ballymena F.C. (1928/29 a 1933/34) e, desde 1934/35, o Ballymena United (nome curto da RSSSF)
    r"^ballymena$": [(1900, 1933, "Ballymena"), (1934, 2100, "Ballymena United")],
    # "Newry", "Newry Town", "Newry City": o Newry City F.C. (1923 a 2012) e, depois, o Newry City A.F.C. (2013)
    r"^newry( city| town| t)?$": [(1900, 2011, "Newry City (1923)"), (2012, 2100, "Newry City")],
}

FAMILIAS: list[list[str]] = []
# cidades que a RSSSF põe depois do nome ("Linfield Belfast", "Derry Celtic Londonderry", "Glenavon Lurgan")
_CIDADE_FIM = re.compile(r"\s+(belfast|londonderry|dublin|lurgan|newto?w?nards|lisburn|carrickfergus)$")


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ.]", "", s or "")
    s = s.replace("&", " and ")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_INDICE.update({_normal(a): c for a, c in LINKS.items() if _normal(a) not in _INDICE})
_PADROES = [(re.compile(p), c) for p, c in PADROES]
_POR_T = [(re.compile(p), v) for p, v in POR_TEMPORADA.items()]


def _ano(t: str | None) -> int | None:
    return int(t[:4]) if t and t[:4].isdigit() else None


def por_temporada(c: str | None, t: str | None) -> str | None:
    return c


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip()
    return LINKS.get(a, a if a in CLUBES else None)


def esd(nome: str, temporada: str | None = None) -> str | None:
    """Nome de uma fonte sem link -> chave. Tira a punição da RSSSF ("Distillery Belfast(-2)"), o "FC" do começo ou do fim
    ("FC Coleraine", "Ards FC") e a cidade do fim ("Linfield Belfast")."""
    n = _normal(re.sub(r"\(\s*[+-]?\d+\s*\)", "", nome or ""))
    n2 = re.sub(r"\s+(fc|afc)$", "", re.sub(r"^(fc|afc)\s+", "", n)) if n != "newry city afc" else n
    n3 = _CIDADE_FIM.sub("", n2) if _CIDADE_FIM.sub("", n2) else n2
    a = _ano(temporada)
    for x in (n, n2, n3):
        for pp, faixas in _POR_T:
            if pp.search(x):
                if a is None:
                    return None
                return next((c for de, ate, c in faixas if de <= a <= ate), None)
    c = None
    for x in (n, n2, n3):
        c = c or _INDICE.get(x)
        if c is None:
            c = next((y for pp, y in _PADROES if pp.search(x)), None)
    return c if c in CLUBES else None


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return OGOL.get(str(codigo))


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
