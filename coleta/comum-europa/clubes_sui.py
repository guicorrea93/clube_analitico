"""Cadastro dos clubes suíços (sui-1).

Chave: o nome de exibição no painel, o nome curto usado no Brasil e na Suíça ("Basel", "Young Boys", "Grasshopper",
"Servette", "Zürich"). Nomes únicos no mundo, conferidos no banco e nos outros pacotes; o Chiasso é o mesmo do ita-1
(jogou o Campeonato Italiano), com o mesmo nome, de propósito. O Vaduz é de Liechtenstein (LIE).

Identidade (27/11/2026): pelo alvo do link da Wikipédia em cada temporada (LINKS), seguindo os redirecionamentos. Pelos
links, são o mesmo clube: Cantonal Neuchâtel e Neuchâtel Xamax (o FC Neuchâtel de 1898-1905 à parte: D-64 d); Montriond e
Lausanne-Sport; FC Genf (FC Genève) e Urania Genève; Stella Fribourg e Fribourg; Concordia Yverdon e Yverdon-Sport; SC
Zug, FC Zug e Zug 94; Floria Biel e Biel-Bienne; Etoile La Chaux-de-Fonds e Étoile-Sporting. O "American Wanderers" de
1903/04 a Wikipédia liga ao Anglo-American Club (a RSSSF o chama de "AA Wanderers"): o mesmo clube nas duas temporadas.
Links sem artigo que são o mesmo clube: SC Veltheim e Sportclub Veltheim; FC Neumünster e Neumünster Zürich; FC Moutier e
o artigo francês.

Nas fontes sem link: OGOL (código do ogol -> chave), VISIVEIS (nome visível da tabela sem link) e PADROES (nome normalizado
-> chave), para a RSSSF, o football-data e a ESPN.
"""
from __future__ import annotations

import re
import unicodedata

CLUBES = {
    'Aarau': ['Aarau', 'SUI'], 'Baden': ['Baden', 'SUI'], 'Basel': ['Basileia', 'SUI'],
    'Black Stars Basel': ['Basileia', 'SUI'], 'Concordia Basel': ['Basileia', 'SUI'],
    'Excelsior Basel': ['Basileia', 'SUI'], 'Fortuna Basel': ['Basileia', 'SUI'],
    'Nordstern Basel': ['Basileia', 'SUI'], 'Old Boys Basel': ['Basileia', 'SUI'], 'Bellinzona': ['Bellinzona', 'SUI'],
    'Pro Daro': ['Bellinzona', 'SUI'], 'Bümpliz 78': ['Berna', 'SUI'], 'FC Bern': ['Berna', 'SUI'],
    'Weissenbühl Bern': ['Berna', 'SUI'], 'Young Boys': ['Berna', 'SUI'], 'Biel-Bienne': ['Biel/Bienne', 'SUI'],
    'Bodio': ['Bodio', 'SUI'], 'Bulle': ['Bulle', 'SUI'], 'Buochs': ['Buochs', 'SUI'],
    'Étoile Carouge': ['Carouge', 'SUI'], 'Chiasso': ['Chiasso', 'SUI'], 'Chur 97': ['Chur', 'SUI'],
    'Delémont': ['Delémont', 'SUI'], 'Emmenbrücke': ['Emmen', 'SUI'], 'Frauenfeld': ['Frauenfeld', 'SUI'],
    'Fribourg': ['Friburgo', 'SUI'], 'Geneva United': ('Genebra', 'SUI'), 'International Genève': ['Genebra', 'SUI'],
    'Servette': ['Genebra', 'SUI'], 'Urania Genève': ['Genebra', 'SUI'], 'Gossau': ['Gossau', 'SUI'],
    'Grenchen': ['Grenchen', 'SUI'], 'Kriens': ['Kriens', 'SUI'], 'La Chaux-de-Fonds': ['La Chaux-de-Fonds', 'SUI'],
    'Étoile-Sporting': ['La Chaux-de-Fonds', 'SUI'], 'Laufen': ['Laufen', 'SUI'], 'Lausanne FC': ('Lausana', 'SUI'),
    'Lausanne-Sport': ['Lausana', 'SUI'], 'Racing Lausanne': ('Lausana', 'SUI'),
    'Stade Lausanne-Ouchy': ['Lausana', 'SUI'], 'Lengnau': ['Lengnau', 'SUI'], 'Locarno': ['Locarno', 'SUI'],
    'Luzern': ['Lucerna', 'SUI'], 'Lugano': ['Lugano', 'SUI'], 'Rapid Lugano': ['Lugano', 'SUI'],
    'Martigny-Sports': ['Martigny', 'SUI'], 'Mendrisio': ['Mendrisio', 'SUI'], 'Meyrin': ['Meyrin', 'SUI'],
    'Monthey': ['Monthey', 'SUI'], 'Montreux Narcisse': ['Montreux', 'SUI'], 'Montreux-Sports': ['Montreux', 'SUI'],
    'Forward Morges': ['Morges', 'SUI'], 'Moutier': ['Moutier', 'SUI'], 'Naters': ['Naters', 'SUI'],
    'Neuchâtel Xamax': ['Neuchâtel', 'SUI'], 'FC Neuchâtel': ['Neuchâtel', 'SUI'], 'Stade Nyonnais': ['Nyon', 'SUI'], 'Malley': ['Prilly', 'SUI'],
    'SV Schaffhausen': ['Schaffhausen', 'SUI'], 'Schaffhausen': ['Schaffhausen', 'SUI'], 'Ibach': ['Schwyz', 'SUI'],
    'Sion': ['Sion', 'SUI'], 'Solothurn': ['Solothurn', 'SUI'], 'Blue Stars St. Gallen': ['St. Gallen', 'SUI'],
    'Brühl St. Gallen': ['St. Gallen', 'SUI'], 'St. Gallen': ['St. Gallen', 'SUI'], 'Thun': ['Thun', 'SUI'],
    'Chênois': ['Thônex', 'SUI'], 'Tuggen': ['Tuggen', 'SUI'], 'Vaduz': ['Vaduz', 'LIE'],
    'Vevey-Sports': ['Vevey', 'SUI'], 'Wangen bei Olten': ['Wangen bei Olten', 'SUI'],
    'Wettingen': ['Wettingen', 'SUI'], 'Wil': ['Wil', 'SUI'], 'Veltheim': ['Winterthur', 'SUI'],
    'Winterthur': ['Winterthur', 'SUI'], 'Wohlen': ['Wohlen', 'SUI'], 'FC Yverdon': ('Yverdon-les-Bains', 'SUI'),
    'Yverdon-Sport': ['Yverdon-les-Bains', 'SUI'], 'Zug 94': ['Zug', 'SUI'],
    'Anglo-American Zürich': ['Zurique', 'SUI'], 'Blue Stars Zürich': ['Zurique', 'SUI'],
    'Fire Flies Zürich': ['Zurique', 'SUI'], 'Grasshopper': ['Zurique', 'SUI'],
    'International Zürich': ['Zurique', 'SUI'], 'Kickers Zürich': ['Zurique', 'SUI'],
    'Neumünster Zürich': ['Zurique', 'SUI'], 'Red Star Zürich': ['Zurique', 'SUI'],
    'Young Fellows Juventus': ['Zurique', 'SUI'], 'Zürich': ['Zurique', 'SUI'], 'Échallens': ['Échallens', 'SUI'],
}
LINKS = {
    ':de:FC Lengnau': 'Lengnau', ':fr:CS International Genève': 'International Genève',
    ':fr:Football Club Moutier': 'Moutier', ':it:Football Club Bodio': 'Bodio',
    ':it:Football Club Forward Morges': 'Forward Morges', ':it:Football Club Rapid Lugano': 'Rapid Lugano',
    ':it:US Pro Daro Bellinzona': 'Pro Daro', 'AC Bellinzona': 'Bellinzona', 'AC Lugano': 'Lugano',
    'American Wanderers Zürich': 'Anglo-American Zürich', 'Anglo-American Club Zürich': 'Anglo-American Zürich',
    'BSC Old Boys': 'Old Boys Basel', 'BSC Old Boys Basel': 'Old Boys Basel', 'BSC Young Boys': 'Young Boys',
    'Blue Stars St. Gallen': 'Blue Stars St. Gallen', 'Blue Stars Zürich': 'Blue Stars Zürich',
    'Brühl St. Gallen': 'Brühl St. Gallen', 'CS Chênois': 'Chênois', 'Cantonal Neuchatel': 'Neuchâtel Xamax',
    'Cantonal Neuchâtel': 'Neuchâtel Xamax', 'Concordia Yverdon': 'Yverdon-Sport', 'ES FC Malley': 'Malley',
    'ES Malley': 'Malley', 'Etoile Carouge': 'Étoile Carouge', 'Etoile Carouge FC': 'Étoile Carouge',
    'Etoile Carouge Genf': 'Étoile Carouge', 'Etoile La Chaux-de-Fonds': 'Étoile-Sporting',
    'Etoile Sporting La Chaux-de-Fonds': 'Étoile-Sporting', 'Etoile-Carouge FC': 'Étoile Carouge',
    'Excelsior Basel': 'Excelsior Basel', 'FC Aarau': 'Aarau', 'FC Baden': 'Baden', 'FC Basel': 'Basel',
    'FC Bern': 'FC Bern', 'FC Biel': 'Biel-Bienne', 'FC Biel Bienne': 'Biel-Bienne', 'FC Biel-Bienne': 'Biel-Bienne',
    'FC Biel/Bienne': 'Biel-Bienne', 'FC Black Stars Basel': 'Black Stars Basel',
    'FC Blue Stars Zürich': 'Blue Stars Zürich', 'FC Bulle': 'Bulle', 'FC Cantonal Neuchâtel': 'Neuchâtel Xamax',
    'FC Chiasso': 'Chiasso', 'FC Chur': 'Chur 97', 'FC Chur 97': 'Chur 97', 'FC Concordia Basel': 'Concordia Basel',
    'FC Echallens': 'Échallens', 'FC Emmenbrücke': 'Emmenbrücke', 'FC Frauenfeld': 'Frauenfeld',
    'FC Fribourg': 'Fribourg', 'FC Genf': 'Urania Genève', 'FC Genève': 'Urania Genève', 'FC Gossau': 'Gossau',
    'FC Grenchen': 'Grenchen', 'FC Ibach': 'Ibach', 'FC La Chaux-de-Fonds': 'La Chaux-de-Fonds', 'FC Laufen': 'Laufen',
    'FC Lausanne-Sport': 'Lausanne-Sport', 'FC Lausanne-Sports': 'Lausanne-Sport', 'FC Locarno': 'Locarno',
    'FC Lucerne': 'Luzern', 'FC Lugano': 'Lugano', 'FC Luzern': 'Luzern', 'FC Martigny-Sports': 'Martigny-Sports',
    'FC Mendrisio': 'Mendrisio', 'FC Mendrisio-Stabio': 'Mendrisio', 'FC Meyrin': 'Meyrin', 'FC Monthey': 'Monthey',
    'FC Montreux-Sports': 'Montreux-Sports', 'FC Moutier': 'Moutier', 'FC Naters': 'Naters',
    'FC Neumünster Zürich': 'Neumünster Zürich', 'FC Nordstern Basel': 'Nordstern Basel',
    'FC Red Star Zürich': 'Red Star Zürich', 'FC Schaffhausen': 'Schaffhausen', 'FC Servette': 'Servette',
    'FC Servette Genf': 'Servette', 'FC Sion': 'Sion', 'FC Solothurn': 'Solothurn', 'FC St. Gallen': 'St. Gallen',
    'FC Stade Lausanne Ouchy': 'Stade Lausanne-Ouchy', 'FC Stade Lausanne-Ouchy': 'Stade Lausanne-Ouchy',
    'FC Stade Nyonnais': 'Stade Nyonnais', 'FC Thun': 'Thun', 'FC Tuggen': 'Tuggen', 'FC Urania Genf': 'Urania Genève',
    'FC Vaduz': 'Vaduz', 'FC Vevey United': 'Vevey-Sports', 'FC Vevey-Sports 05': 'Vevey-Sports',
    'FC Wangen bei Olten': 'Wangen bei Olten', 'FC Wettingen': 'Wettingen', 'FC Wil': 'Wil', 'FC Wil 1900': 'Wil',
    'FC Winterthur': 'Winterthur', 'FC Wohlen': 'Wohlen', 'FC Yverdon-Sport': 'Yverdon-Sport', 'FC Zug': 'Zug 94',
    'FC Zurich': 'Zürich', 'FC Zürich': 'Zürich', 'FC Étoile-Sporting': 'Étoile-Sporting',
    'Fire Flies Zürich': 'Fire Flies Zürich', 'Fortuna Basel': 'Fortuna Basel',
    'Grasshopper Club Zurich': 'Grasshopper', 'Grasshopper Club Zürich': 'Grasshopper',
    'International Zürich': 'International Zürich', 'Kickers Zürich': 'Kickers Zürich',
    'Lausanne Sports': 'Lausanne-Sport', 'Montreux Narcisse': 'Montreux Narcisse',
    'Montreux Sports': 'Montreux-Sports', 'Montriond Lausanne': 'Lausanne-Sport', 'Neuchatel Xamax': 'Neuchâtel Xamax',
    'Neuchâtel Xamax': 'Neuchâtel Xamax', 'Neuchâtel Xamax FCS': 'Neuchâtel Xamax',
    'Neumünster Zürich': 'Neumünster Zürich', 'Nordstern Basel': 'Nordstern Basel', 'Old Boys Basel': 'Old Boys Basel',
    'SC Brühl': 'Brühl St. Gallen', 'SC Buochs': 'Buochs', 'SC Bümpliz 78': 'Bümpliz 78', 'SC Kriens': 'Kriens',
    'SC Veltheim': 'Veltheim', 'SC Young Fellows Juventus': 'Young Fellows Juventus', 'SC Zug': 'Zug 94',
    'SR Delémont': 'Delémont', 'SV Schaffhausen': 'SV Schaffhausen', 'Servette FC': 'Servette',
    'Sportclub Veltheim': 'Veltheim', 'Stella Fribourg': 'Fribourg', 'Urania Geneve Sport': 'Urania Genève',
    'Urania Geneve Sports': 'Urania Genève', 'Urania Genève Sport': 'Urania Genève', 'Vevey Sports': 'Vevey-Sports',
    'Vevey-Sports': 'Vevey-Sports', 'Weissenbühl Bern': 'Weissenbühl Bern', 'Yverdon-Sport FC': 'Yverdon-Sport',
    'Zug 94': 'Zug 94', 'Étoile Carouge FC': 'Étoile Carouge',
}
VISIVEIS = {"Racing Club Lausanne": "Racing Lausanne", "Racing Lausanne": "Racing Lausanne"}
OGOL = {
    "6287": "Bellinzona", "23823": "Chênois", "8963": "La Chaux-de-Fonds", "10448": "Delémont", "4153": "Étoile Carouge",
    "2140": "Aarau", "11769": "Baden", "fc-basel": "Basel", "60801": "FC Bern", "11864": "Biel-Bienne", "11839": "Bulle",
    "70577": "Neuchâtel Xamax", "4783": "Chiasso", "23938": "Fribourg", "11872": "Grenchen", "6029": "Locarno",
    "3878": "Lugano", "11990": "Moutier", "11989": "Nordstern Basel", "4151": "Sion", "11852": "Solothurn",
    "2142": "St. Gallen", "2141": "Thun", "1141": "Vaduz", "8878": "Wettingen", "2143": "Wil", "fc-zurich": "Zürich",
    "161": "Grasshopper", "8434": "Lausanne-Sport", "7758": "Luzern", "1027": "Neuchâtel Xamax", "8616": "Kriens",
    "27764": "Zug 94", "4209": "Schaffhausen", "2139": "Servette", "42162": "Stade Lausanne-Ouchy", "13917": "Urania Genève",
    "57924": "Vevey-Sports", "8621": "Winterthur", "young-boys": "Young Boys", "69670": "Young Fellows Juventus",
    "5887": "Yverdon-Sport",
}
# nome normalizado (minúsculas, sem acento) -> chave; os mais específicos primeiro
PADROES = [
    (r"grasshopper", "Grasshopper"), (r"anglo|wanderers", "Anglo-American Zürich"), (r"young fellows", "Young Fellows Juventus"),
    (r"blue stars (st|sankt)", "Blue Stars St. Gallen"), (r"blue stars", "Blue Stars Zürich"), (r"bruhl", "Brühl St. Gallen"),
    (r"(st|sankt) ?gallen|stgallen", "St. Gallen"), (r"fire flies", "Fire Flies Zürich"), (r"fortuna", "Fortuna Basel"),
    (r"excelsior", "Excelsior Basel"), (r"black stars", "Black Stars Basel"), (r"concordia yverdon", "Yverdon-Sport"),
    (r"concordia", "Concordia Basel"), (r"nordstern", "Nordstern Basel"), (r"old boys", "Old Boys Basel"),
    (r"young boys|^yb$", "Young Boys"), (r"weissenbuhl", "Weissenbühl Bern"), (r"^(fc )?bern$", "FC Bern"),
    (r"kickers", "Kickers Zürich"), (r"international", "International Zürich"), (r"neumunster", "Neumünster Zürich"),
    (r"^(sportclub|fc|sc) veltheim", "Veltheim"), (r"winterthur", "Winterthur"), (r"red star", "Red Star Zürich"),
    (r"zurich|zuerich", "Zürich"), (r"etoile ?carouge|^carouge", "Étoile Carouge"), (r"etoile", "Étoile-Sporting"),
    (r"chaux|^lcf$", "La Chaux-de-Fonds"), (r"urania|^(fc )?geneve$|^fc genf$", "Urania Genève"),
    (r"geneva united", "Geneva United"), (r"servette", "Servette"), (r"^(fc )?neuchatel$", "FC Neuchâtel"), (r"xamax|cantonal", "Neuchâtel Xamax"),
    (r"lausanne fc et cc", "Lausanne FC"), (r"racing", "Racing Lausanne"), (r"stade.lausanne|ouchy", "Stade Lausanne-Ouchy"),
    (r"montriond|lausanne", "Lausanne-Sport"), (r"montreux.narcisse", "Montreux Narcisse"), (r"montreux", "Montreux-Sports"),
    (r"biel|bienne", "Biel-Bienne"), (r"fribourg", "Fribourg"), (r"^fc yverdon$", "FC Yverdon"), (r"yverdon", "Yverdon-Sport"),
    (r"aarau", "Aarau"), (r"baden", "Baden"), (r"luzern|lucerne", "Luzern"), (r"lugano", "Lugano"), (r"chiasso", "Chiasso"),
    (r"locarno", "Locarno"), (r"grenchen|granges", "Grenchen"), (r"solothurn", "Solothurn"), (r"monthey", "Monthey"),
    (r"wohlen", "Wohlen"), (r"bellinzona", "Bellinzona"), (r"basel|bale", "Basel"), (r"^(fc )?sion$|^sion", "Sion"),
    (r"thun", "Thun"), (r"vaduz", "Vaduz"), (r"wettingen", "Wettingen"), (r"^(fc )?wil", "Wil"), (r"kriens", "Kriens"),
    (r"zug", "Zug 94"), (r"schaffhausen", "Schaffhausen"), (r"chenois", "Chênois"), (r"delemont", "Delémont"),
    (r"bulle", "Bulle"), (r"moutier", "Moutier"), (r"vevey", "Vevey-Sports"),
]


def _normal(s: str) -> str:
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9/]", " ", s)).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_PADROES = [(re.compile(p), c) for p, c in PADROES]
_SIGLAS = {"fc", "sc", "bsc", "ac", "fcs", "ver", "vereinigte", "vereinigter", "club"}


def link(alvo: str | None, nome: str | None = None) -> str | None:
    """Pelo alvo do link; no artigo do Xamax, o nome visível "FC Neuchâtel"/"Neuchâtel" é o clube de 1898-1905, que a
    Wikipédia liga ao Xamax (D-64 d: clubes separados)."""
    alvo = (alvo or "").strip()
    if alvo == "Neuchâtel Xamax" and nome and re.match(r"^(fc )?neuchatel$", _normal(nome)):
        return "FC Neuchâtel"
    return LINKS.get(alvo)


def esd(nome: str) -> str | None:
    n = _normal(nome)
    sem = " ".join(w for w in n.split() if w not in _SIGLAS)
    for x in (n, sem):
        if x in _INDICE:
            return _INDICE[x]
    for p, c in _PADROES:
        if p.search(n) or p.search(sem):
            return c
    return None


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return OGOL.get(codigo)


def exibicao(chave_clube: str) -> str:
    return chave_clube
