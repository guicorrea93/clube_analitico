"""Cadastro dos clubes islandeses (isl-1).

Chave: o nome de exibição no painel, o nome curto do clube no artigo da Wikipédia (em inglês), sem o "(men's football)"
dos artigos do futebol masculino ("Valur", "FH", "ÍBV", "Breiðablik", "Stjarnan", "Grindavík", "Vestri", "Þór
Akureyri", "ÍR") e, nos artigos de nome por extenso, o nome curto com que o próprio artigo chama o clube ("KR" para
Knattspyrnufélag Reykjavíkur, "Fram" para Knattspyrnufélagið Fram, "ÍA" para Íþróttabandalag Akraness, "KA" para
Knattspyrnufélag Akureyrar, "Keflavík" para Knattspyrnudeild Keflavík, "Þróttur Reykjavík" para Knattspyrnufélagið
Þróttur, "HK" para Handknattleiksfélag Kópavogs, "Víkingur Ólafsvík" para Ungmennafélagið Víkingur, "KF" para
Knattspyrnufélag Fjallabyggðar). País: ISL.

Identidade (Guilherme, 22/12/2026, identidade 1): um clube por artigo da Wikipédia, seguindo os redirecionamentos
(consulta de 22/12/2026), com os links ao clube poliesportivo e ao futebol masculino do mesmo clube juntos num só
(decisão do escopo): Breiðablik UBK (-> "Breiðablik (sports club)") e "Breiðablik (men's football)"; Íþróttabandalag
Vestmannaeyja e "ÍBV (men's football)"; Keflavík ÍF e Knattspyrnudeild Keflavík (o ÍBK das fontes antigas); Ungmennafélag
Grindavíkur e "Grindavík (men's football)" (Knattspyrnudeild UMFG); "Valur (club)" e "Valur (men's football)";
Fimleikafélag Hafnarfjarðar e "FH (men's football)"; Stjarnan e "Stjarnan (men's football)"; Þór Akureyri e "Þór
Akureyri (men's football)"; Knattspyrnudeild Fjölnir e Ungmennafélagið Fjölnir. O Leiftur Ólafsfjörður redireciona para
o Knattspyrnufélag Fjallabyggðar (a fusão do Leiftur com o KS, de 2010): fica "KF", com o nome da época "Leiftur".
As equipes combinadas de cidade ficam à parte, cada uma com o seu artigo: ÍB Akureyri (ÍBA, 1943 a 1974, separado do KA
e do Þór), Íþróttabandalag Hafnarfjarðar (ÍBH, 1957 a 1961, link vermelho: a seleção do FH e do Haukar) e Íþróttabandalag
Ísafjarðar (ÍBÍ, 1962 a 1983, artigo próprio, separado do Vestri).
Os links ao KA com o nome "ÍBA" (1965 a 1968 e 1970) são o ÍB Akureyri (o KA jogou dentro do ÍBA de 1943 a 1974).

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "ÍBK", "UBK",
"Thor A.", "Trottur Reykjavík", "ÍB Hafnarfjördur").
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "Afturelding": ["Mosfellsbær", "ISL"], "Breiðablik": ["Kópavogur", "ISL"], "FH": ["Hafnarfjörður", "ISL"],
    "Fjölnir": ["Reykjavík", "ISL"], "Fram": ["Reykjavík", "ISL"], "Fylkir": ["Reykjavík", "ISL"],
    "Grindavík": ["Grindavík", "ISL"], "Grótta": ["Seltjarnarnes", "ISL"], "HK": ["Kópavogur", "ISL"],
    "Haukar": ["Hafnarfjörður", "ISL"], "KA": ["Akureyri", "ISL"], "KF": ["Ólafsfjörður", "ISL"],
    "KR": ["Reykjavík", "ISL"], "Keflavík": ["Keflavík", "ISL"], "Leiknir Reykjavík": ["Reykjavík", "ISL"],
    "Selfoss": ["Selfoss", "ISL"], "Skallagrímur": ["Borgarnes", "ISL"], "Stjarnan": ["Garðabær", "ISL"],
    "Valur": ["Reykjavík", "ISL"], "Vestri": ["Ísafjörður", "ISL"], "Víkingur Reykjavík": ["Reykjavík", "ISL"],
    "Víkingur Ólafsvík": ["Ólafsvík", "ISL"], "Víðir": ["Garður", "ISL"], "Völsungur": ["Húsavík", "ISL"],
    "ÍA": ["Akranes", "ISL"], "ÍB Akureyri": ["Akureyri", "ISL"], "ÍBH": ["Hafnarfjörður", "ISL"],
    "ÍBV": ["Vestmannaeyjar", "ISL"], "ÍBÍ": ["Ísafjörður", "ISL"], "ÍR": ["Reykjavík", "ISL"],
    "Þróttur Reykjavík": ["Reykjavík", "ISL"], "Þór Akureyri": ["Akureyri", "ISL"],
}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas) -> chave
LINKS = {
    "Breiðablik (men's football)": "Breiðablik", "Breiðablik UBK": "Breiðablik", "Breiðablik men's football": "Breiðablik",
    "Breiðablik (sports club)": "Breiðablik",
    "FH (men's football)": "FH", "FH men's football": "FH", "Fimleikafélag Hafnarfjarðar": "FH",
    "Fylkir": "Fylkir", "Grindavík men's football": "Grindavík", "Grindavík (men's football)": "Grindavík",
    "Knattspyrnudeild UMFG": "Grindavík", "Ungmennafélag Grindavíkur": "Grindavík",
    "Handknattleiksfélag Kópavogs": "HK", "Haukar": "Haukar",
    "Keflavik ÍF": "Keflavík", "Keflavík ÍF": "Keflavík", "Keflavík Football Club": "Keflavík",
    "Knattspyrnudeild Keflavík": "Keflavík",
    "Knattspyrnudeild Fjölnir": "Fjölnir", "Ungmennafélagið Fjölnir": "Fjölnir",
    "Knattspyrnufélag Akureyrar": "KA", "Knattspyrnufélag Reykjavíkur": "KR", "Knattspyrnufélagið Fram": "Fram",
    "Knattspyrnufélagið Víkingur": "Víkingur Reykjavík", "Víkingur Reykjavík": "Víkingur Reykjavík",
    "Knattspyrnufélagið Þróttur": "Þróttur Reykjavík",
    "Leiftur Ólafsfjörður": "KF", "Knattspyrnufélag Fjallabyggðar": "KF",
    "Leiknir Reykjavík": "Leiknir Reykjavík", "Stjarnan": "Stjarnan", "Stjarnan (men's football)": "Stjarnan",
    "Stjarnan men's football": "Stjarnan", "UMF Selfoss": "Selfoss",
    "UMF Skallagrímur Borganes": "Skallagrímur", "Ungmennafélagið Skallagrímur": "Skallagrímur",
    "Ungmennafélagið Afturelding": "Afturelding", "Ungmennafélagið Víkingur": "Víkingur Ólafsvík",
    "Valur (club)": "Valur", "Valur (men's football)": "Valur", "Valur men's football": "Valur",
    "Vestri (men's football)": "Vestri", "Vestri men's football": "Vestri",
    "Víðir": "Víðir", "Knattspyrnufélagið Víðir": "Víðir",
    "ÍA Akranes": "ÍA", "Íþróttabandalag Akraness": "ÍA", "ÍB Akureyri": "ÍB Akureyri",
    "ÍBV (men's football)": "ÍBV", "ÍBV men's football": "ÍBV", "Íþróttabandalag Vestmannaeyja": "ÍBV",
    "ÍR men's football": "ÍR", "ÍR (men's football)": "ÍR",
    "Íþróttabandalag Hafnarfjarðar": "ÍBH", "Íþróttabandalag Ísafjarðar": "ÍBÍ",
    "Íþróttafélagið Grótta": "Grótta", "Íþróttafélagið Völsungur": "Völsungur",
    "Þór Akureyri": "Þór Akureyri", "Þór Akureyri (men's football)": "Þór Akureyri",
}

# código do ogol -> chave (preenchido pelos calendários; 1955, 1956 e desde 1970)
OGOL: dict[str, str] = {
    "177": "KR", "1968": "FH", "1969": "ÍA", "1970": "ÍBV", "1971": "Fram", "1972": "KA",
    "1973": "Þróttur Reykjavík", "1974": "Valur", "1071": "Grindavík", "1072": "Fylkir", "5095": "Víkingur Reykjavík",
    "5793": "Keflavík", "7693": "Breiðablik", "8756": "HK", "8757": "Leiknir Reykjavík", "8758": "Víkingur Ólafsvík",
    "8761": "Stjarnan", "8763": "Þór Akureyri", "8764": "Fjölnir", "10820": "KF", "12415": "Selfoss",
    "12416": "Haukar", "33007": "ÍR", "53964": "Grótta", "57170": "Afturelding", "57318": "Skallagrímur",
    "57457": "Víðir", "57458": "Völsungur", "59473": "Vestri", "60727": "ÍBÍ", "9522": "ÍB Akureyri",
}

# nome normalizado (o da RSSSF e o do ogol: "ibk", "ub kopavogur", "thor a", "trottur reykjavik") -> chave
PADROES: list[tuple[str, str]] = [
    (r"^kr( reykjavik)?( ii)?$", "KR"),
    (r"^fram( reykjavik)?$", "Fram"),
    (r"^valur( reykjavik)?$", "Valur"),
    (r"^vikingur( r| reykjavik)?$", "Víkingur Reykjavík"),
    (r"^vikingur (o|olafsvik)$", "Víkingur Ólafsvík"),
    (r"^(t|th)rottur( r| reykjavik)?$", "Þróttur Reykjavík"),
    (r"^(ib )?vestmann(ae|a)?e?yjar$|^ibv( vestmannaeyjar)?$|^ib vestmannaeyjar$", "ÍBV"),
    (r"^ia( akranes)?$|^akranes$", "ÍA"),
    (r"^iba$|^ib akureyri$", "ÍB Akureyri"),
    (r"^ibk$|^ib keflavik$|^keflavik( if)?$", "Keflavík"),
    (r"^ibh$|^ib hafnarfjordur$", "ÍBH"),
    (r"^ibi$|^ib isafjordur$", "ÍBÍ"),
    (r"^ubk( kopavogur)?$|^ub kopavogur$|^breidablik( kopavogur)?$", "Breiðablik"),
    (r"^fh( hafnarfjordur)?$", "FH"),
    (r"^haukar( hafnarfjordur)?$", "Haukar"),
    (r"^(thor|tor)( a| akureyri)?$", "Þór Akureyri"),
    (r"^ka( akureyri)?$", "KA"),
    # ("Akureyri" sozinho na ijshist é o KA: 1929, 1932 e 1941, os anos em que a Wikipédia dá o KA; o ÍBA é "ÍB Akureyri")
    (r"^akureyri$", "KA"),
    (r"^vidir( gardur)?$", "Víðir"),
    (r"^volsungur( husavik)?$", "Völsungur"),
    (r"^leiftur( olafsfjordur)?$", "KF"),
    (r"^fylkir( reykjavik)?$", "Fylkir"),
    (r"^stjarnan( gardabaer)?$", "Stjarnan"),
    (r"^(umfg )?grindavik$|^umfg$", "Grindavík"),
    (r"^skallagrimur( borganes| borgarnes)?$", "Skallagrímur"),
    (r"^ir( reykjavik)?$", "ÍR"),
    (r"^selfoss$", "Selfoss"),
    (r"^hk( kopavogur)?$", "HK"),
    (r"^fjolnir( reykjavik)?$", "Fjölnir"),
    (r"^leiknir( r| reykjavik)?$", "Leiknir Reykjavík"),
    (r"^grotta( seltjarnarnes)?$", "Grótta"),
    (r"^afturelding( mosfellsbaer)?$", "Afturelding"),
    (r"^vestri( isafjordur)?$", "Vestri"),
]

# (sem refundados que o ogol junte num código)
FAMILIAS: list[list[str]] = []


def por_temporada(c: str | None, t: str | None) -> str | None:
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ.]", "", s or "")
    for a, b in (("Þ", "Th"), ("þ", "th"), ("Ð", "D"), ("ð", "d"), ("Æ", "Ae"), ("æ", "ae"), ("Ø", "O"), ("ø", "o")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_INDICE.update({_normal(a): c for a, c in LINKS.items() if _normal(a) not in _INDICE})
_PADROES = [(re.compile(p), c) for p, c in PADROES]


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip().replace("_", " ")
    c = LINKS.get(a, a if a in CLUBES else None)
    # o link ao KA com o nome "ÍBA" (1965 a 1968 e 1970) é o ÍB Akureyri, a equipe da cidade de 1943 a 1974
    if c == "KA" and (nome or "").strip() == "ÍBA" and temporada and 1943 <= int(temporada[:4]) <= 1974:
        return "ÍB Akureyri"
    return c


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    c = _INDICE.get(n)
    if c is None:
        c = next((y for pp, y in _PADROES if pp.search(n)), None)
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return por_temporada(OGOL.get(str(codigo)), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
