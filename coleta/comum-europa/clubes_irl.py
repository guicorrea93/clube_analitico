"""Cadastro dos clubes irlandeses (irl-1).

Chave: o nome de exibição no painel, o título do artigo da Wikipédia (en) sem a sigla (F.C., A.F.C.) e sem o
desambiguador ("Bohemian", artigo Bohemian F.C.; "Limerick", artigo Limerick F.C. (1937–2020); "Cork United", artigo
Cork United F.C. (1940–1948); "University College Dublin", artigo University College Dublin A.F.C.; "Brooklyn", artigo
Brooklyn F.C. (Ireland)). Com o nome de um clube de outro país já no banco, a cidade entre parênteses: "Dolphin
(Dublin)" (há o Dolphin da Nigéria), "Olympia (Dublin)" (o do Suriname) e "St Patrick's Athletic (Dublin)" (o da Nova
Zelândia). Com dois artigos do mesmo nome, o mais novo fica sem o ano e o antigo com o ano de fundação
entre parênteses: "Cork City (1938)" (artigo Cork City F.C. (1938–1940)) e "Cork City" (o de 1984). País: IRL; NIR para o
Derry City (de Derry, na Irlanda do Norte, na liga da República desde 1985/86).

Identidade (Guilherme, 22/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 22/12/2026): o Fordsons com o Cork F.C.; o Cork United de 1979 a 1982 (Cork United F.C.
(1979–1982)) e o Cork Alberts com o Albert Rovers; o Evergreen United com o Cork Celtic (o mesmo artigo); o Waterford
United com o Waterford F.C.; o Home Farm Drumcondra e o Home Farm Everton com o Home Farm (o Drumcondra fica à parte);
o Limerick City e o Limerick United com o Limerick F.C. (1937–2020); o Galway Rovers com o Galway United; o Wexford
Youths com o Wexford F.C.; o UCD com o University College Dublin. Separados: o Cork United de 1940 a 1948 e o Cork
Athletic (artigos diferentes, embora a RSSSF some os títulos dos dois), o Cork City de 1938 a 1940 e o de 1984, o Bray
Unknowns e o Bray Wanderers, o Shelbourne e o Shelbourne United.

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "St.James
Gate", "Fordsons", "Evergreen United", "Limerick City", "Cork Hibs"). "Cork United", "Cork City" e "Bray" mudam de
clube com a temporada (por_temporada).
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "Albert Rovers": ["Cork", "IRL"], "Athlone Town": ["Athlone", "IRL"], "Bohemian": ["Dublin", "IRL"],
    "Bray Unknowns": ["Bray", "IRL"], "Bray Wanderers": ["Bray", "IRL"], "Brideville": ["Dublin", "IRL"],
    "Brooklyn": ["Dublin", "IRL"], "Cobh Ramblers": ["Cobh", "IRL"], "Cork": ["Cork", "IRL"],
    "Cork Athletic": ["Cork", "IRL"], "Cork Bohemians": ["Cork", "IRL"], "Cork Celtic": ["Cork", "IRL"],
    "Cork City": ["Cork", "IRL"], "Cork City (1938)": ["Cork", "IRL"], "Cork Hibernians": ["Cork", "IRL"],
    "Cork United": ["Cork", "IRL"], "Derry City": ["Derry", "NIR"], "Dolphin (Dublin)": ["Dublin", "IRL"],
    "Drogheda United": ["Drogheda", "IRL"], "Drumcondra": ["Dublin", "IRL"], "Dublin City": ["Dublin", "IRL"],
    "Dublin United": ["Dublin", "IRL"], "Dundalk": ["Dundalk", "IRL"], "Finn Harps": ["Ballybofey", "IRL"],
    "Frankfort": ["Dublin", "IRL"], "Galway United": ["Galway", "IRL"], "Home Farm": ["Dublin", "IRL"],
    "Jacobs": ["Dublin", "IRL"], "Kilkenny City": ["Kilkenny", "IRL"], "Limerick": ["Limerick", "IRL"],
    "Longford Town": ["Longford", "IRL"], "Midland Athletic": ["Dublin", "IRL"],
    "Monaghan United": ["Monaghan", "IRL"], "Olympia (Dublin)": ["Dublin", "IRL"], "Pioneers": ["Dublin", "IRL"],
    "Rathmines Athletic": ["Dublin", "IRL"], "Reds United": ["Dublin", "IRL"], "Shamrock Rovers": ["Dublin", "IRL"],
    "Shelbourne": ["Dublin", "IRL"], "Shelbourne United": ["Dublin", "IRL"], "Sligo Rovers": ["Sligo", "IRL"],
    "Sporting Fingal": ["Dublin", "IRL"], "St James's Gate": ["Dublin", "IRL"],
    "St Patrick's Athletic (Dublin)": ["Dublin", "IRL"], "Thurles Town": ["Thurles", "IRL"], "Transport": ["Dublin", "IRL"],
    "University College Dublin": ["Dublin", "IRL"], "Waterford": ["Waterford", "IRL"], "Wexford": ["Wexford", "IRL"],
    "YMCA": ["Dublin", "IRL"],
}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas) -> chave; os redirecionamentos de
# 22/12/2026 já resolvidos
LINKS = {
    "Albert Rovers F.C.": "Albert Rovers", "Cork Albert F.C.": "Albert Rovers", "Cork Alberts F.C.": "Albert Rovers",
    "Cork United F.C. (1979–1982)": "Albert Rovers",
    "Athlone Town A.F.C.": "Athlone Town", "Athlone Town F.C.": "Athlone Town",
    "Bohemian F.C.": "Bohemian", "Bohemians F.C.": "Bohemian", "Bray Unknowns F.C.": "Bray Unknowns",
    "Bray Wanderers A.F.C.": "Bray Wanderers", "Bray Wanderers F.C.": "Bray Wanderers",
    "Brideville F.C.": "Brideville", "Brideville FC": "Brideville", "Brooklyn F.C. (Dublin)": "Brooklyn",
    "Brooklyn F.C. (Ireland)": "Brooklyn", "Cobh Ramblers F.C.": "Cobh Ramblers", "Cork Athletic F.C.": "Cork Athletic",
    "Cork Bohemians F.C.": "Cork Bohemians", "Cork Celtic F.C.": "Cork Celtic", "Cork City F.C.": "Cork City",
    "Cork City F.C. (1938–1940)": "Cork City (1938)", "Cork F.C.": "Cork", "Fordsons F.C.": "Cork",
    "Cork Hibernians F.C.": "Cork Hibernians", "Cork United F.C. (1940–1948)": "Cork United",
    "Cork United F.C. (1940)": "Cork United", "Cork United F.C. (1940-1948)": "Cork United",
    "Derry City F.C.": "Derry City", "Dolphin F.C. (Dublin)": "Dolphin (Dublin)", "Dolphin F.C. (Ireland)": "Dolphin (Dublin)",
    "Drogheda United F.C.": "Drogheda United", "Drumcondra F.C.": "Drumcondra", "Dublin City F.C.": "Dublin City",
    "Dublin United F.C.": "Dublin United", "Dundalk F.C.": "Dundalk", "Finn Harps F.C.": "Finn Harps",
    "Frankfort F.C.": "Frankfort", "Galway United F.C.": "Galway United", "Home Farm F.C.": "Home Farm",
    "Home Farm Drumcondra F.C.": "Home Farm", "Home Farm Everton F.C.": "Home Farm", "Jacobs F.C.": "Jacobs",
    "Kilkenny City A.F.C.": "Kilkenny City", "Limerick F.C. (1937–2020)": "Limerick", "Longford Town F.C.": "Longford Town",
    "Midland Athletic F.C.": "Midland Athletic", "Monaghan United F.C.": "Monaghan United",
    "Olympia F.C. (Dublin)": "Olympia (Dublin)", "Pioneers F.C. (Dublin)": "Pioneers", "Rathmines Athletic F.C.": "Rathmines Athletic",
    "Reds United F.C.": "Reds United", "Shamrock Rovers F.C.": "Shamrock Rovers", "Shelbourne F.C.": "Shelbourne",
    "Shelbourne United F.C.": "Shelbourne United", "Sligo Rovers F.C.": "Sligo Rovers",
    "Sporting Fingal F.C.": "Sporting Fingal", "St. James's Gate F.C.": "St James's Gate",
    "St James's Gate F.C.": "St James's Gate", "St Patrick's Athletic F.C.": "St Patrick's Athletic (Dublin)",
    "Thurles Town F.C.": "Thurles Town", "Transport F.C.": "Transport",
    "University College Dublin A.F.C.": "University College Dublin", "UCD A.F.C.": "University College Dublin",
    "Waterford United F.C.": "Waterford", "Waterford F.C.": "Waterford", "Wexford Youths F.C.": "Wexford",
    "Wexford F.C.": "Wexford", "YMCA F.C. (Dublin)": "YMCA",
}

# código do ogol -> chave (desde 1996/97)
OGOL: dict[str, str] = {
    "7703": "Athlone Town", "169": "Bohemian", "5778": "Bray Wanderers", "7706": "Cobh Ramblers", "2070": "Cork City",
    "1067": "Derry City", "2075": "Drogheda United", "7690": "Dublin City", "3877": "Dundalk", "5779": "Finn Harps",
    "105991": "Galway United", "7714": "Kilkenny City", "7715": "Limerick", "2071": "Longford Town",
    "7718": "Monaghan United", "shamrock-rovers": "Shamrock Rovers", "1068": "Shelbourne", "7689": "Sligo Rovers",
    "12140": "Sporting Fingal", "2072": "St Patrick's Athletic (Dublin)", "2076": "University College Dublin",
    "2073": "Waterford", "12139": "Wexford",
}

# nome normalizado (o da RSSSF, do ogol, da ESPN e do football-data) -> chave
PADROES: list[tuple[str, str]] = [
    (r"^st ?james'?s? gate|^st jamess? gate|^st james gate", "St James's Gate"),
    (r"^st ?pat(rick)?s?( ath(letic)?)?$|^st patricks", "St Patrick's Athletic (Dublin)"),
    (r"^bohemians?$", "Bohemian"),
    (r"^shamrock( rovers)?$|^shamrock r", "Shamrock Rovers"),
    (r"^shelbourne$|^shels?$", "Shelbourne"),
    (r"^shelbourne utd|^shelbourne united", "Shelbourne United"),
    (r"^fordsons?$", "Cork"),
    (r"^cork hibs?|^cork hibernians", "Cork Hibernians"),
    (r"^evergreen( utd| united)?$|^cork celtic", "Cork Celtic"),
    (r"^cork ath(letic)?$", "Cork Athletic"),
    (r"^cork boh(emians)?$", "Cork Bohemians"),
    (r"^cork alb(ert|erts)?$|^albert rovers", "Albert Rovers"),
    (r"^limerick( city| utd| united| fc)?$", "Limerick"),
    (r"^galway( rovers| united| utd)?$", "Galway United"),
    (r"^waterford( united| utd| fc)?$", "Waterford"),
    (r"^home farm", "Home Farm"),
    (r"^drogheda( united| utd)?$", "Drogheda United"),
    (r"^athlone( town)?$", "Athlone Town"),
    (r"^ucd$|^uc dublin|^university college", "University College Dublin"),
    (r"^sligo( rovers)?$", "Sligo Rovers"),
    (r"^dundalk$", "Dundalk"),
    (r"^derry( city)?$", "Derry City"),
    (r"^longford( town)?$", "Longford Town"),
    (r"^monaghan( united| utd)?$", "Monaghan United"),
    (r"^kilkenny( city)?$|^emfa$", "Kilkenny City"),
    (r"^cobh( ramblers)?$", "Cobh Ramblers"),
    (r"^finn harps$", "Finn Harps"),
    (r"^bray wanderers$|^bray w$", "Bray Wanderers"),
    (r"^bray unknowns$|^bray u$", "Bray Unknowns"),
    (r"^(sp|sporting) fingal$", "Sporting Fingal"),
    (r"^wexford( youths| fc)?$", "Wexford"),
    (r"^dublin city$", "Dublin City"),
    (r"^dublin united$|^dublin utd$", "Dublin United"),
    (r"^ymca( dublin)?$", "YMCA"),
    (r"^thurles( town)?$", "Thurles Town"),
    (r"^rathmines( athletic)?$", "Rathmines Athletic"),
    (r"^midland ath(letic)?$", "Midland Athletic"),
    (r"^dolphin$", "Dolphin (Dublin)"),
    (r"^olympia$", "Olympia (Dublin)"),
]

# nome que muda de clube com a temporada (o ano de início): padrão -> [(de, até, chave)]
POR_TEMPORADA: dict[str, list[tuple[int, int, str]]] = {
    # "Cork United": o de 1940 a 1948 e o de 1979 a 1982 (este, no artigo do Albert Rovers)
    r"^cork united$|^cork utd$": [(1900, 1960, "Cork United"), (1961, 2100, "Albert Rovers")],
    # "Cork City": o de 1938 a 1940 e o de 1984
    r"^cork city$": [(1900, 1960, "Cork City (1938)"), (1961, 2100, "Cork City")],
    # "Bray": o Unknowns até 1943/44 e o Wanderers desde 1985/86
    r"^bray$": [(1900, 1960, "Bray Unknowns"), (1961, 2100, "Bray Wanderers")],
    # "Cork": o Cork F.C. (1930/31 a 1937/38; o ex-Fordsons)
    r"^cork$": [(1900, 1960, "Cork")],
}

FAMILIAS: list[list[str]] = []


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ.]", "", s or "")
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
    n = _normal(nome)
    n2 = re.sub(r"\s+(fc|afc)$", "", re.sub(r"^(fc|afc)\s+", "", n))
    a = _ano(temporada)
    for x in (n, n2):
        for pp, faixas in _POR_T:
            if pp.search(x):
                if a is None:
                    return None
                return next((c for de, ate, c in faixas if de <= a <= ate), None)
    c = None
    for x in (n, n2):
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
