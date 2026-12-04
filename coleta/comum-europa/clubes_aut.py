"""Cadastro dos clubes austríacos (aut-1).

Chave: o nome de exibição no painel ("Rapid Viena", "Austria Viena", "Sturm Graz", "Red Bull Salzburg", "LASK"). Nomes
únicos no mundo, conferidos no banco e nos outros pacotes: Rapid Viena, First Vienna e Admira Wacker são os mesmos do
ger-1 (os campeões da Gauliga Ostmark jogaram o Campeonato Alemão), com o mesmo nome e a mesma cidade, de propósito; o
"Salzburg" do banco é de Honduras, daí "Red Bull Salzburg".

Identidade (02/12/2026): pelo alvo do link da Wikipédia em cada temporada (LINKS), seguindo os redirecionamentos. Pelos
links, são o mesmo clube: SK Admira e Admira Wacker; Austria Salzburg (até 2005) e Red Bull Salzburg; SV Amateure e
Austria Viena; VÖEST Linz e FC Linz; Donawitz e DSV Leoben; SC Bregenz e Schwarz-Weiß Bregenz.
Decisão do Guilherme (D-29 h, 04/12/2026): Wacker Innsbruck, Swarovski Tirol (1986-1992) e Tirol Innsbruck (1993-2002)
num clube só, "Wacker Innsbruck" (a mesma vaga, trocando de nome e de sociedade); o Wacker Innsbruck de 2002 à parte.
Ficam separados: FC Kärnten, Austria Kärnten e Austria Klagenfurt; o 1. Wiener Neustädter SC (1908) e o SC Wiener
Neustadt (2008), cujo link do primeiro redireciona para o segundo. Exceções à regra do link: "SV Austria Salzburg" é o
artigo do clube refundado em 2005 (que nunca jogou a 1ª divisão), mas a Wikipédia o usa nas temporadas antigas para o
Austria Salzburg de antes de 2005: fica o Red Bull Salzburg; o artigo do Admira Wacker cobre também o SC Wacker Wien (até a fusão de 1971) e o VfB Mödling (até a de 1997), que
jogaram contra o Admira; nele vale o nome visível (link e ARTIGO_COMUM). Correções à mão: o
link "Villacher SV" leva a um time de hóquei (chave própria); Post SV e Post SV Wien, e os três Rudolfshügel, são o mesmo
clube.

Nas fontes sem link: OGOL (código do ogol -> chave), PADROES (nome normalizado -> chave), para o ogol, a RSSSF, o
football-data e a ESPN. FAMILIAS: clubes que o ogol junta num código e a Wikipédia separa; o importador escolhe o membro
que está nas tabelas da temporada.
"""
from __future__ import annotations

import re
import unicodedata

CLUBES = {
    'Rheindorf Altach': ['Altach', 'AUT'], 'Bischofshofen': ['Bischofshofen', 'AUT'],
    'Braunau': ['Braunau am Inn', 'AUT'], 'Schwarz-Weiß Bregenz': ['Bregenz', 'AUT'],
    'Bruck/Leitha': ['Bruck an der Leitha', 'AUT'], 'Dornbirn': ['Dornbirn', 'AUT'],
    'SC Eisenstadt': ['Eisenstadt', 'AUT'], 'Gloggnitz': ['Gloggnitz', 'AUT'], 'Gmünd': ['Gmünd', 'AUT'],
    'Austria Graz': ['Graz', 'AUT'], 'Grazer AK': ['Graz', 'AUT'], 'Grazer SC': ['Graz', 'AUT'],
    'LUV Graz': ['Graz', 'AUT'], 'Sturm Graz': ['Graz', 'AUT'], 'Grödig': ['Grödig', 'AUT'], 'Hard': ['Hard', 'AUT'],
    'Hartberg': ['Hartberg', 'AUT'], 'Himberg': ['Himberg', 'AUT'], 'Hochstädt': ['Hochstädt', 'AUT'],
    'SV Horn': ['Horn', 'AUT'], 'Wacker Innsbruck': ['Innsbruck', 'AUT'],
    'Wacker Innsbruck (2002)': ['Innsbruck', 'AUT'], 'Kapfenberger SV': ['Kapfenberg', 'AUT'],
    'Austria Klagenfurt': ['Klagenfurt', 'AUT'], 'Austria Kärnten': ['Klagenfurt', 'AUT'],
    'FC Kärnten': ['Klagenfurt', 'AUT'], 'SAK Klagenfurt': ['Klagenfurt', 'AUT'],
    'Klingenbach': ['Klingenbach', 'AUT'], 'Kremser SC': ['Krems an der Donau', 'AUT'],
    'Kufstein': ['Kufstein', 'AUT'], 'Kundl': ['Kundl', 'AUT'], 'DSV Leoben': ['Leoben', 'AUT'],
    'Blau-Weiß Linz': ['Linz', 'AUT'], 'Donau Linz': ['Linz', 'AUT'], 'LASK': ['Linz', 'AUT'],
    'SVS Linz': ['Linz', 'AUT'], 'VÖEST Linz': ['Linz', 'AUT'], 'Austria Lustenau': ['Lustenau', 'AUT'],
    'Marchtrenk': ['Marchtrenk', 'AUT'], 'Markersdorf': ['Markersdorf an der Pielach', 'AUT'],
    'Mattersburg': ['Mattersburg', 'AUT'], 'VfB Mödling': ['Mödling', 'AUT'],
    'Neusiedl am See': ['Neusiedl am See', 'AUT'], 'Oberwart': ['Oberwart', 'AUT'], 'Pasching': ['Pasching', 'AUT'],
    'Puch': ['Puch bei Hallein', 'AUT'], 'Radenthein': ['Radenthein', 'AUT'],
    'Radenthein/Villacher SV': ['Radenthein', 'AUT'], 'Rankweil': ['Rankweil', 'AUT'],
    'SV Ried': ['Ried im Innkreis', 'AUT'], 'Red Bull Salzburg': ['Salzburgo', 'AUT'],
    'Salzburger AK': ['Salzburgo', 'AUT'], 'St. Veit': ['Sankt Veit an der Glan', 'AUT'],
    'SV Schwechat': ['Schwechat', 'AUT'], 'Sigleß': ['Sigleß', 'AUT'], 'Spittal/Drau': ['Spittal an der Drau', 'AUT'],
    'St. Pölten': ['St. Pölten', 'AUT'], 'Amateure Steyr': ['Steyr', 'AUT'], 'Vorwärts Steyr': ['Steyr', 'AUT'],
    'Stockerau': ['Stockerau', 'AUT'], 'Traun': ['Traun', 'AUT'], 'Admira Wacker': ['Viena', 'AUT'],
    'Amateure Fiat': ['Viena', 'AUT'], 'Austria Viena': ['Viena', 'AUT'], 'Brigittenauer AC': ['Viena', 'AUT'],
    'Donaufeld': ['Viena', 'AUT'], 'Elektra Viena': ['Viena', 'AUT'], 'FC Ostmark': ['Viena', 'AUT'],
    'FC Wien': ['Viena', 'AUT'], 'Favoritner AC': ['Viena', 'AUT'], 'Favoritner SK Blau Weiß': ['Viena', 'AUT'],
    'First Vienna': ['Viena', 'AUT'], 'Floridsdorfer AC': ['Viena', 'AUT'], 'Hakoah Viena': ['Viena', 'AUT'],
    'Helfort': ['Viena', 'AUT'], 'Hertha Viena': ['Viena', 'AUT'], 'Libertas Viena': ['Viena', 'AUT'],
    'Nicholson Viena': ['Viena', 'AUT'], 'Olympia 33': ['Viena', 'AUT'], 'Ostbahn XI': ['Viena', 'AUT'],
    'Post SV Viena': ['Viena', 'AUT'], 'Rapid Oberlaa': ['Viena', 'AUT'], 'Rapid Viena': ['Viena', 'AUT'],
    'Reichsbahn Viena': ['Viena', 'AUT'], 'Rudolfshügel': ['Viena', 'AUT'], 'SV Donau': ['Viena', 'AUT'],
    'Simmeringer SC': ['Viena', 'AUT'], 'Slovan HAC': ['Viena', 'AUT'], 'Stadlau': ['Viena', 'AUT'],
    'Vienna Cricket': ['Viena', 'AUT'], 'Wacker Viena': ['Viena', 'AUT'], 'Wiener AC': ['Viena', 'AUT'],
    'Wiener AF': ['Viena', 'AUT'], 'Wiener Sport-Club': ['Viena', 'AUT'],
    'Wiener Sport-Club/Gerasdorf': ['Viena', 'AUT'], 'Villacher SV': ['Villach', 'AUT'],
    'Voitsberg': ['Voitsberg', 'AUT'], 'Flavia Solva': ['Wagna', 'AUT'],
    'Waidhofen/Ybbs': ['Waidhofen an der Ybbs', 'AUT'], 'Wals-Grünau': ['Wals-Siezenheim', 'AUT'],
    'WSG Tirol': ['Wattens', 'AUT'], 'Hertha Wels': ['Wels', 'AUT'], 'Union Wels': ['Wels', 'AUT'],
    '1. Wiener Neustädter SC': ['Wiener Neustadt', 'AUT'], 'Admira Wiener Neustadt': ['Wiener Neustadt', 'AUT'],
    'SC Wiener Neustadt': ['Wiener Neustadt', 'AUT'], 'Wacker Wiener Neustadt': ['Wiener Neustadt', 'AUT'],
    'Wolfsberger AC': ['Wolfsberg', 'AUT'], 'Wörgl': ['Wörgl', 'AUT'], 'Zwettl': ['Zwettl', 'AUT'],
}
LINKS = {
    '1. Schwechater SC': 'SV Schwechat', '1. Simmeringer SC': 'Simmeringer SC',
    '1. Wiener Neustädter SC': '1. Wiener Neustädter SC', '1. Wiener Neustädter SC (1908)': '1. Wiener Neustädter SC',
    ':de:SpC Rudolfshügel': 'Rudolfshügel', 'ASK Bruck/Leitha': 'Bruck/Leitha', 'ASK Voitsberg': 'Voitsberg',
    'ASKÖ Donau Linz': 'Donau Linz', 'ASKÖ Klingenbach': 'Klingenbach', 'ASKÖ Pasching': 'Pasching',
    'ASV Hertha': 'Hertha Viena', 'Admira Wacker': 'Admira Wacker', 'Brigittenauer AC': 'Brigittenauer AC',
    'DFC LUV Graz': 'LUV Graz', 'DSV Leoben': 'DSV Leoben', 'Donawitzer SV Alpine': 'DSV Leoben',
    'EC VSV': 'Villacher SV', 'EPSV Gmünd': 'Gmünd', 'ESV Austria Graz': 'Austria Graz',
    'FC Admira Wacker Mödling': 'Admira Wacker', 'FC Admira Wacker Mödling#SK Admira Vienna': 'Admira Wacker',
    'FC Blau-Weiß Linz': 'Blau-Weiß Linz', 'FC Braunau': 'Braunau', 'FC Dornbirn': 'Dornbirn',
    'FC Dornbirn 1913': 'Dornbirn', 'FC Hard': 'Hard', 'FC Hertha Wels': 'Hertha Wels', 'FC Kufstein': 'Kufstein',
    'FC Kärnten': 'FC Kärnten', 'FC Linz': 'VÖEST Linz', 'FC Ostmark': 'FC Ostmark', 'FC Puch': 'Puch',
    'FC Red Bull Salzburg': 'Red Bull Salzburg', 'FC Rot-Weiß Rankweil': 'Rankweil', 'FC Rudolfshügel': 'Rudolfshügel',
    'FC St. Veit': 'St. Veit', 'FC Stadlau': 'Stadlau', 'FC Stahl Linz (2013)': 'VÖEST Linz',
    'FC Swarovski Tirol': 'Wacker Innsbruck', 'FC Tirol Innsbruck': 'Wacker Innsbruck', 'FC Union Wels': 'Hertha Wels',
    'FC Vorarlberg': 'Schwarz-Weiß Bregenz', 'FC Wacker Innsbruck': 'Wacker Innsbruck',
    'FC Wacker Innsbruck (2002)': 'Wacker Innsbruck (2002)', 'FC Waidhofen/Ybbs': 'Waidhofen/Ybbs',
    'FC Wien': 'FC Wien', 'FK Austria Wien': 'Austria Viena', 'FS Elektra': 'Elektra Viena',
    'Favoritner AC': 'Favoritner AC', 'Favoritner SK Blau Weiß': 'Favoritner SK Blau Weiß',
    'First Vienna FC': 'First Vienna', 'Floridsdorfer AC': 'Floridsdorfer AC', 'Grazer AK': 'Grazer AK',
    'Grazer SC': 'Grazer SC', 'Hakoah Vienna': 'Hakoah Viena', 'Kapfenberger SV': 'Kapfenberger SV',
    'Kremser SC': 'Kremser SC', 'LASK': 'LASK', 'LASK Linz': 'LASK', 'LSV Markersdorf an der Pielach': 'Markersdorf',
    'LUV Graz': 'LUV Graz', 'Linzer ASK': 'LASK', 'Post SV': 'Post SV Viena', 'Post SV Wien': 'Post SV Viena',
    'Radenthein/Villacher SV': 'Radenthein/Villacher SV', 'Reichsbahn SG Wien': 'Reichsbahn Viena',
    'Reichsbahn Wacker Wiener Neustadt': 'Wacker Wiener Neustadt', 'SAK Klagenfurt': 'SAK Klagenfurt',
    'SC Austria Lustenau': 'Austria Lustenau', 'SC Bregenz': 'Schwarz-Weiß Bregenz', 'SC Eisenstadt': 'SC Eisenstadt',
    'SC Helfort': 'Helfort', 'SC Himberg': 'Himberg', 'SC Kundl': 'Kundl', 'SC Libertas': 'Libertas Viena',
    'SC Marchtrenk': 'Marchtrenk', 'SC Neusiedl': 'Neusiedl am See', 'SC Neusiedl am See 1919': 'Neusiedl am See',
    'SC Nicholson': 'Nicholson Viena', 'SC Olympia 33': 'Olympia 33', 'SC Ostbahn XI': 'Ostbahn XI',
    'SC Rapid Oberlaa': 'Rapid Oberlaa', 'SC Rheindorf Altach': 'Rheindorf Altach', 'SC Rudolfshügel': 'Rudolfshügel',
    'SC Wacker': 'Wacker Viena', 'SC Wacker Wien': 'Wacker Viena', 'SC Wiener Neustadt': 'SC Wiener Neustadt',
    'SC Zwettl': 'Zwettl', 'SCR Hochstädt': 'Hochstädt', 'SK Admira Wien': 'Admira Wacker',
    'SK Amateure Steyr': 'Amateure Steyr', 'SK Austria Klagenfurt (2007)': 'Austria Klagenfurt',
    'SK Austria Kärnten': 'Austria Kärnten', 'SK Bischofshofen': 'Bischofshofen', 'SK Rapid Wien': 'Rapid Viena',
    'SK Slovan HAC': 'Slovan HAC', 'SK Sturm Graz': 'Sturm Graz', 'SK VOEST Linz': 'VÖEST Linz',
    'SK Vorwärts Steyr': 'Vorwärts Steyr', 'SKN St. Pölten': 'St. Pölten', 'SR Donaufeld': 'Donaufeld',
    'SV Admira Wiener Neustadt': 'Admira Wiener Neustadt', 'SV Amateure': 'Austria Viena',
    'SV Amateure Fiat': 'Amateure Fiat', 'SV Austria Salzburg': 'Red Bull Salzburg', 'SV Braunau': 'Braunau',
    'SV Donau': 'SV Donau', 'SV Flavia Solva Wagna': 'Flavia Solva', 'SV Gloggnitz': 'Gloggnitz',
    'SV Grödig': 'Grödig', 'SV Horn': 'SV Horn', 'SV Mattersburg': 'Mattersburg', 'SV Oberwart': 'Oberwart',
    'SV Ried': 'SV Ried', 'SV Sankt Veit': 'St. Veit', 'SV Schwechat': 'SV Schwechat', 'SV Sigleß': 'Sigleß',
    'SV Spittal an der Drau': 'Spittal/Drau', 'SV Spittal/Drau': 'Spittal/Drau', 'SV Stockerau': 'Stockerau',
    'SV Traun': 'Traun', 'SV Wals-Grünau': 'Wals-Grünau', 'SV Wörgl': 'Wörgl', 'SVS Linz': 'SVS Linz',
    'Salzburger AK': 'Salzburger AK', 'Salzburger AK 1914': 'Salzburger AK',
    'Schwarz-Weiß Bregenz': 'Schwarz-Weiß Bregenz', 'SpG Wiener Sport-Club/Gerasdorf': 'Wiener Sport-Club/Gerasdorf',
    'TSV Hartberg': 'Hartberg', 'Union Wels': 'Union Wels', 'VSE Sankt Pölten': 'St. Pölten',
    'VfB Admira Wacker Mödling': 'Admira Wacker', 'VfB Mödling': 'VfB Mödling',
    'Vienna Cricket and Football-Club': 'Vienna Cricket', 'Villacher SV': 'Villacher SV', 'VÖEST Linz': 'VÖEST Linz',
    'WSG Radenthein': 'Radenthein', 'WSG Swarovski Tirol': 'WSG Tirol', 'WSG Swarovski Wattens': 'WSG Tirol',
    'WSG Tirol': 'WSG Tirol', 'WSG Wattens': 'WSG Tirol', 'WSV Donawitz': 'DSV Leoben', 'Wiener AC': 'Wiener AC',
    'Wiener AC#Football': 'Wiener AC', 'Wiener AF': 'Wiener AF', 'Wiener Sport-Club': 'Wiener Sport-Club',
    'Wiener Sportclub': 'Wiener Sport-Club', 'Wolfsberger AC': 'Wolfsberger AC',
}
VISIVEIS: dict[str, str] = {}
# código do ogol -> chave, quando o nome do ogol não basta (conferido com a tabela da Wikipédia da mesma temporada)
OGOL = {
    "159": "Austria Viena", "242204": "Favoritner SK Blau Weiß", "299916": "Wacker Wiener Neustadt",
    "296552": "Amateure Fiat", "299947": "Favoritner AC", "299893": "Markersdorf", "299788": "Hochstädt",
    "39613": "Schwarz-Weiß Bregenz", "39609": "St. Veit", "39612": "Radenthein", "63684": "Wacker Viena",
    "39006": "VfB Mödling",
}
ARTIGO_COMUM = {"FC Admira Wacker Mödling", "VfB Admira Wacker Mödling", "Admira Wacker",
                "FC Admira Wacker Mödling#SK Admira Vienna"}
FAMILIAS = [
    ["Radenthein", "Radenthein/Villacher SV"], ["FC Wien", "Nicholson Viena"],
    ["Wacker Innsbruck", "Wacker Innsbruck (2002)"],
    ["FC Kärnten", "Austria Kärnten", "Austria Klagenfurt", "SAK Klagenfurt"],
    ["VÖEST Linz", "SVS Linz", "Blau-Weiß Linz"], ["Ostbahn XI", "Reichsbahn Viena"],
    ["WSG Tirol", "Wacker Innsbruck"],
]
# nome normalizado (minúsculas, sem acento) -> chave; os mais específicos primeiro
PADROES = [
    (r"rapid oberlaa", "Rapid Oberlaa"), (r"rapid", "Rapid Viena"), (r"admira wiener neustadt", "Admira Wiener Neustadt"),
    (r"wacker wiener neustadt", "Wacker Wiener Neustadt"), (r"admira", "Admira Wacker"),
    (r"wacker wien|^wacker$", "Wacker Viena"), (r"modling", "VfB Mödling"),
    (r"amateure steyr", "Amateure Steyr"), (r"amateure fiat", "Amateure Fiat"), (r"austria graz", "Austria Graz"),
    (r"austria lustenau|lustenau", "Austria Lustenau"),
    (r"austria karnten", "Austria Kärnten"), (r"austria klagenfurt|klagenfurt", "Austria Klagenfurt"),
    (r"red bull|salzburg|austria salzburg|^rb ", "Red Bull Salzburg"), (r"austria|amateure", "Austria Viena"),
    (r"vienna cricket|cricketer", "Vienna Cricket"), (r"first vienna|^vienna$|^fc vienna|^vienna ", "First Vienna"),
    (r"wiener sport|wiener sc|^wsc|sportklub", "Wiener Sport-Club"), (r"^wiener ac$|^wac$|wiener athletik", "Wiener AC"),
    (r"wiener af|^waf$", "Wiener AF"), (r"floridsdorf|^fac", "Floridsdorfer AC"), (r"hakoah", "Hakoah Viena"),
    (r"simmering", "Simmeringer SC"), (r"wolfsberg", "Wolfsberger AC"), (r"sturm", "Sturm Graz"),
    (r"grazer ak|^gak", "Grazer AK"), (r"grazer sc", "Grazer SC"), (r"blau.?wei.+linz|bw linz", "Blau-Weiß Linz"),
    (r"voest|stahl linz|^fc linz", "VÖEST Linz"), (r"lask|linzer ask", "LASK"), (r"swarovski tirol|tirol innsbruck|^fc tirol|wacker innsbruck|innsbruck", "Wacker Innsbruck"),
    (r"wsg|wattens|^tirol$", "WSG Tirol"), (r"karnten", "FC Kärnten"), (r"altach", "Rheindorf Altach"), (r"ried", "SV Ried"),
    (r"mattersburg", "Mattersburg"), (r"kapfenberg", "Kapfenberger SV"), (r"hartberg", "Hartberg"),
    (r"st\.? ?polten|sankt polten", "St. Pölten"), (r"grodig", "Grödig"), (r"pasching", "Pasching"),
    (r"wiener neustadter|wr\.? neustadter", "1. Wiener Neustädter SC"), (r"wiener neustadt|wr\.? neustadt|^neustadt$", "SC Wiener Neustadt"), (r"leoben|donawitz", "DSV Leoben"), (r"vorwarts steyr|steyr", "Vorwärts Steyr"),
    (r"bregenz", "Schwarz-Weiß Bregenz"), (r"dornbirn", "Dornbirn"), (r"eisenstadt", "SC Eisenstadt"), (r"krems", "Kremser SC"),
    (r"schwechat", "SV Schwechat"), (r"hertha wels|wels", "Hertha Wels"), (r"slovan|hac", "Slovan HAC"),
    (r"brigittenau", "Brigittenauer AC"), (r"favoritner ac|favac", "Favoritner AC"), (r"rudolfshugel", "Rudolfshügel"),
    (r"hertha", "Hertha Viena"), (r"spittal", "Spittal/Drau"), (r"villach", "Villacher SV"), (r"radenthein", "Radenthein"),
    (r"neusiedl", "Neusiedl am See"), (r"st\.? ?veit", "St. Veit"), (r"stadlau", "Stadlau"), (r"post", "Post SV Viena"),
    (r"^fc wien$", "FC Wien"), (r"ostmark", "FC Ostmark"), (r"olympia", "Olympia 33"), (r"helfort", "Helfort"),
    (r"libertas", "Libertas Viena"), (r"nicholson", "Nicholson Viena"), (r"elektra", "Elektra Viena"),
    (r"ostbahn", "Ostbahn XI"), (r"svs linz", "SVS Linz"), (r"salzburger ak", "Salzburger AK"),
]


def _normal(s: str) -> str:
    s = unicodedata.normalize("NFKD", s.replace("ß", "ss")).encode("ascii", "ignore").decode().lower()
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9/.]", " ", s)).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_PADROES = [(re.compile(p), c) for p, c in PADROES]
_SIGLAS = {"fc", "sc", "sk", "sv", "ac", "fk", "asv", "sk.", "1."}


def link(alvo: str | None, nome: str | None = None) -> str | None:
    """Pelo alvo do link; nos artigos que cobrem mais de um clube (ARTIGO_COMUM), pelo nome visível."""
    alvo = (alvo or "").strip()
    if alvo in ARTIGO_COMUM and nome:
        n = _normal(nome)
        if re.search(r"wacker wien|^(sc )?wacker$", n):
            return "Wacker Viena"
        if "modling" in n and "admira" not in n:
            return "VfB Mödling"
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


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
