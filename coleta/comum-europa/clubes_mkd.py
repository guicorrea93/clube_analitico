"""Cadastro dos clubes macedônios (mkd-1).

Chave: o nome de exibição no painel, o nome do artigo da Wikipédia sem a sigla (FK, FC, KF, GFK) e sem o ano dos
refundados ("Sileks", "Shkëndija", "Makedonija G.P.", artigo FK Makedonija G.P., o Makedonija Gjorče Petrov; "Tikvesh",
artigo GFK Tikvesh; "Kozhuf", artigo FK Kozhuf; "AP Brera Strumica", artigo FC AP Brera Strumica, a antiga Akademija
Pandev; "Bregalnica Delčevo", artigo FK Bregalnica Delčevo (1926–2012)). Os clubes que já estão no cadastro da Iugoslávia (clubes_yug.py) ficam com a chave de
lá: Vardar, Pelister, Rabotnički e Teteks. Dois artigos com o mesmo nome: o clube antigo leva o ano da fundação entre
parênteses, como o "Olimpija Ljubljana (1945)" do svn-1 ("Pobeda (1941)", artigo FK Pobeda (1941–2010), o campeão de
2003/04 e 2006/07; "Pobeda", artigo FK Pobeda (2010); "Bashkimi (1947)", artigo KF Bashkimi (1947–2008); "Bashkimi",
artigo KF Bashkimi 1947). País: MKD.

Identidade (Guilherme, 23/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 23/12/2026): a Akademija Pandev com o AP Brera; o FCU 55 com o Cementarnica 55; o
Rabotnički Kometal com o Rabotnički (o artigo FK Rabotnički vai para FK Rabotnicki); o Teteks 1953 com o Teteks; o
Tikveš 1930 com o Tikvesh; o Makedonija GP 1932 com o Makedonija G.P.; a Euromilk com o Gorno Lisiče; o FK Kožuf com o
FK Kozhuf; o FK Milano Kumanovo com o KF Milano Kumanovë; o FK Renova com o KF Renova. Ficam separados: o Pobeda (1941–2010) e o Pobeda (2010); o
Bashkimi (1947–2008) e o Bashkimi 1947; o Bregalnica Štip e o Bregalnica Delčevo; o Sloga Jugomagnat e o Shkupi (a
RSSSF também: o Shkupi-1927 "does not include Sloga Jugomagnat"); o Milano (Kumanovë) e o Kumanovo. O "SK Pobeda Skopje"
do yug (o de 1929) não é o Pobeda de Prilep.

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "Rabotnicki
Kometal", "Makedonija G.Petrov", "Shkupi-1927", "Bregalnica 2008", "Tikves 1930").
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "11 Oktomvri": ["Prilep", "MKD"], "AP Brera Strumica": ["Strumica", "MKD"], "Arsimi": ["Čegrane", "MKD"],
    "Balkan Skopje": ["Skopje", "MKD"], "Bashkimi": ["Kumanovo", "MKD"], "Bashkimi (1947)": ["Kumanovo", "MKD"],
    "Belasica": ["Strumica", "MKD"], "Besa Dobërdoll": ["Dobri Dol", "MKD"], "Borec": ["Veles", "MKD"],
    "Bregalnica Delčevo": ["Delčevo", "MKD"], "Bregalnica Štip": ["Štip", "MKD"],
    "Cementarnica 55": ["Skopje", "MKD"], "Drita Bogovinë": ["Bogovinje", "MKD"], "Gorno Lisiče": ["Skopje", "MKD"],
    "Gostivari": ["Gostivar", "MKD"], "Horizont Turnovo": ["Turnovo", "MKD"], "Karaorman": ["Struga", "MKD"],
    "Kozhuf": ["Gevgelija", "MKD"], "Kumanovo": ["Kumanovo", "MKD"], "Ljuboten": ["Tetovo", "MKD"],
    "Madžari Solidarnost": ["Skopje", "MKD"], "Makedonija G.P.": ["Skopje", "MKD"],
    "Metalurg Skopje": ["Skopje", "MKD"], "Milano Kumanovë": ["Kumanovo", "MKD"],
    "Mladost Carev Dvor": ["Carev Dvor", "MKD"], "Napredok": ["Kičevo", "MKD"], "Ohrid": ["Ohrid", "MKD"],
    "Osogovo": ["Kočani", "MKD"], "Pelister": ["Bitola", "MKD"], "Pobeda": ["Prilep", "MKD"],
    "Pobeda (1941)": ["Prilep", "MKD"], "Rabotnički": ["Skopje", "MKD"], "Renova": ["Džepčište", "MKD"],
    "Rudar Probištip": ["Probištip", "MKD"], "Sasa": ["Makedonska Kamenica", "MKD"], "Shkupi": ["Skopje", "MKD"],
    "Shkëndija": ["Tetovo", "MKD"], "Sileks": ["Kratovo", "MKD"], "Skopje": ["Skopje", "MKD"],
    "Sloga Jugomagnat": ["Skopje", "MKD"], "Struga": ["Struga", "MKD"], "Teteks": ["Tetovo", "MKD"],
    "Tikvesh": ["Kavadarci", "MKD"], "Vardar": ["Skopje", "MKD"], "Vardarski": ["Bogdanci", "MKD"],
    "Voska Sport": ["Ohrid", "MKD"], "Vëllazërimi 77": ["Kičevo", "MKD"],
}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas) -> chave
LINKS = {
    "FC AP Brera": "AP Brera Strumica", "FC AP Brera Strumica": "AP Brera Strumica", "FC Struga": "Struga",
    "FK 11 Oktomvri": "11 Oktomvri", "FK Balkan Skopje": "Balkan Skopje", "FK Belasica": "Belasica", "FK Borec": "Borec",
    "FK Bregalnica Delčevo (1926–2012)": "Bregalnica Delčevo", "FK Bregalnica Štip": "Bregalnica Štip",
    "FK Cementarnica 55": "Cementarnica 55", "FK Gorno Lisiče": "Gorno Lisiče", "FK Horizont Turnovo": "Horizont Turnovo",
    "FK Karaorman": "Karaorman", "FK Kožuf": "Kozhuf", "FK Kozhuf": "Kozhuf", "FK Kumanovo": "Kumanovo", "FK Ljuboten": "Ljuboten",
    "FK Madžari Solidarnost": "Madžari Solidarnost", "FK Makedonija G.P.": "Makedonija G.P.",
    "FK Metalurg Skopje": "Metalurg Skopje",
    "FK Milano Kumanovo": "Milano Kumanovë", "KF Milano Kumanovë": "Milano Kumanovë",
    "FK Mladost Carev Dvor": "Mladost Carev Dvor", "FK Napredok": "Napredok", "FK Ohrid": "Ohrid",
    "FK Osogovo": "Osogovo", "FK Pelister": "Pelister", "FK Pobeda (1941–2010)": "Pobeda (1941)",
    "FK Pobeda (2010)": "Pobeda", "FK Rabotnichki": "Rabotnički", "FK Rabotnički": "Rabotnički",
    "FK Rabotnicki": "Rabotnički", "FK Renova": "Renova", "KF Renova": "Renova", "FK Rudar Probištip": "Rudar Probištip",
    "FK Sasa": "Sasa", "FK Sileks": "Sileks", "FK Skopje": "Skopje", "FK Sloga Jugomagnat": "Sloga Jugomagnat",
    "FK Teteks": "Teteks", "FK Vardar": "Vardar", "FK Vardarski": "Vardarski", "FK Voska Sport": "Voska Sport",
    "GFK Tikvesh": "Tikvesh", "KF Arsimi": "Arsimi", "KF Bashkimi (1947–2008)": "Bashkimi (1947)",
    "KF Bashkimi 1947": "Bashkimi", "KF Besa Dobërdoll": "Besa Dobërdoll", "KF Drita Bogovinë": "Drita Bogovinë",
    "KF Gostivari": "Gostivari", "KF Shkupi": "Shkupi", "KF Shkëndija": "Shkëndija",
    "KF Vëllazërimi 77": "Vëllazërimi 77",
}

# código do ogol -> chave (preenchido pelos calendários; desde 2005/06)
OGOL: dict[str, str] = {
    "208320": "AP Brera Strumica", "13298": "Bregalnica Štip", "16459": "Pelister", "59968": "Skopje", "231171": "Struga",
    "64407": "Tikvesh", "285740": "Arsimi", "297348": "Bashkimi", "kf-shkendija-79": "Shkëndija",
    "7833": "Makedonija G.P.", "2006": "Rabotnički", "102110": "Shkupi", "2005": "Sileks", "156": "Vardar",
    "264863": "Besa Dobërdoll", "1081": "Cementarnica 55", "16486": "Drita Bogovinë", "16483": "Metalurg Skopje",
    "2007": "Napredok", "2003": "Pobeda", "2004": "Sloga Jugomagnat", "16488": "Teteks", "16484": "Horizont Turnovo",
    "101785": "Vëllazërimi 77", "84972": "Gorno Lisiče", "101786": "Gostivari", "9799": "Renova", "64406": "Gostivari",
    "264868": "Voska Sport",
    # ("FK Kumanovo" no ogol de 2007/08 a 2009/10 é o Milano: o importador corrige pela temporada, OGOL_CLUBE_ERRADO)
    "9797": "Kumanovo",
    # (só em 2026/27, fora do escopo: o nome serve só para saber quem caiu em 2025/26)
    "328056": "Shkëndija Haračinë (2026/27)",
}

# nome normalizado (o da RSSSF e o do ogol) -> chave, para as fontes sem link
PADROES: list[tuple[str, str]] = [
    (r"^(akademija pandev|ap brera|brera)", "AP Brera Strumica"),
    (r"^struga( trim( | )?(& )?lum)?$|^struga trim lum", "Struga"),
    (r"^rabotnicki( kometal| k)?( skopje)?$|^rabotnichki", "Rabotnički"),
    (r"^makedonij?a( g ?p| gjorce petrov| gorce petrov| g petrov| gp 1932| skopje)?( skopje)?$", "Makedonija G.P."),
    (r"^(fcu|cementarnica)( 55)?( skopje)?$", "Cementarnica 55"),
    (r"^pobeda( prilep)?$", "Pobeda"),
    (r"^(bashkimi|baa?skimi)( 1947)?( kumanovo)?$", "Bashkimi"),
    (r"^shkupi( 1927)?( skopje)?$", "Shkupi"),
    (r"^(shkendija|skendija)( 79| hb| tetovo)?( tetovo)?$", "Shkëndija"),   # ("Skendija HB": 2000/01)
    (r"^teteks( 1953| tetovo)?$", "Teteks"),
    (r"^tikve(s|sh)( 1930| kavadarci| kvadarci)?$", "Tikvesh"),   # ("Kvadarci": RSSSF 1995/96)
    (r"^bregalnica( 2008| kraun| stip| shtip| s)?$", "Bregalnica Štip"),
    (r"^bregalnica (d|delcevo)$", "Bregalnica Delčevo"),
    (r"^borec( 1919| mhk| veles| titov veles)?$", "Borec"),
    (r"^(euromilk|gorno lisice)", "Gorno Lisiče"),
    (r"^(horizont )?turnovo$", "Horizont Turnovo"),
    (r"^milano( kumanovo| kumanove)?$", "Milano Kumanovë"),
    (r"^(madzari|madjari)( solidarnost)?", "Madžari Solidarnost"),
    (r"^metalurg( skopje)?$", "Metalurg Skopje"),
    (r"^balkan( bisi| skopje)*$", "Balkan Skopje"),
    (r"^sloga( jugomagnat| jugom)?( skopje)?$", "Sloga Jugomagnat"),
    (r"^(sk )?skopje$", "Skopje"),
    (r"^vardar( skopje)?$", "Vardar"),
    (r"^pel?ister( bitola)?$", "Pelister"),   # ("Peister": RSSSF 1998/99)
    (r"^sileks( kratovo)?$", "Sileks"),
    (r"^belasica( gc| geras cunev)?( strumica)?$", "Belasica"),
    (r"^sasa( makedonska kamenica| mak kamenica)?$", "Sasa"),
    (r"^osogovo( kocani)?$", "Osogovo"),
    (r"^napredok( kicevo)?$", "Napredok"),
    (r"^renova( cepciste| dzepciste)?$", "Renova"),
    (r"^gostivar(i)?$|^rinia( gostivar)?$", "Gostivari"),
    (r"^rudar( probistip)?$", "Rudar Probištip"),
    (r"^kozuf( gevgelija)?$", "Kozhuf"),
    (r"^ohrid( 2004| lihnidos| lote)?$", "Ohrid"),
    (r"^besa( 1976| doberdoll)?$", "Besa Dobërdoll"),
    (r"^drita( bogovinje| bogovine)?$", "Drita Bogovinë"),
    (r"^(vellazerimi|vlazrimi)( 77)?( kicevo)?$", "Vëllazërimi 77"),
    (r"^voska( sport)?$", "Voska Sport"),
    (r"^11 oktomvri", "11 Oktomvri"),
    (r"^arsimi", "Arsimi"),
    (r"^mladost( carev dvor| cd)?$", "Mladost Carev Dvor"),
    (r"^karaorman", "Karaorman"),
    (r"^ljuboten", "Ljuboten"),
    (r"^vardarski", "Vardarski"),
    (r"^kumanovo$", "Kumanovo"),
]

# (os refundados que o ogol junta num código; preenchido pelos calendários)
FAMILIAS: list[list[str]] = []


def por_temporada(c: str | None, t: str | None) -> str | None:
    """Nome que é de dois clubes conforme a temporada: o Pobeda até 2009/10 é o de 1941, depois o de 2010; o Bashkimi
    até 2007/08 é o de 1947, depois o Bashkimi 1947."""
    if c in ("Pobeda", "Pobeda (1941)") and t:
        return "Pobeda (1941)" if t <= "2009/10" else "Pobeda"
    if c in ("Bashkimi", "Bashkimi (1947)") and t:
        return "Bashkimi (1947)" if t <= "2007/08" else "Bashkimi"
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ.]", "", s or "")
    s = s.replace("đ", "dj").replace("Đ", "Dj").replace("ǵ", "g").replace("Ǵ", "G").replace("&", " ")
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
    n = _normal(nome)
    c = None
    for x in (n, re.sub(r"^(?:fk|kf|fc|gfk|sk)\s+", "", n)):
        c = c or _INDICE.get(x)
        if c is None:
            c = next((y for pp, y in _PADROES if pp.search(x)), None)
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return por_temporada(OGOL.get(str(codigo)), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
