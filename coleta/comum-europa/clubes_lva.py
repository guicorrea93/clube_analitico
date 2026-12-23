"""Cadastro dos clubes letões (lva-1).

Chave: o nome de exibição no painel, o título do artigo da Wikipédia (em inglês) sem a sigla (FK, FC, SK, FB, JFK) e sem
o ano ("Skonto", artigo Skonto FC; "Liepājas Metalurgs", artigo FK Liepājas Metalurgs; "Valmiera", artigo Valmiera FC).
Ficam com a sigla os clubes em que ela é o nome ("RFK Riga", "FK Rīga", "Riga FC", "BFC Daugavpils", "FS Jelgava",
"Policijas FK"): sem ela, "Rīga" e "Riga" seriam dois clubes diferentes com quase o mesmo nome. Os três "Daugava" de
artigos diferentes levam a cidade: "Daugava Daugavpils" (artigo FC Daugava, o Ditton de 2001), "Daugava Rīga (2003)"
(artigo FK Daugava (2003), o FK Jūrmala de 2003 a 2011) e "Daugava Riga" (artigo FC Daugava Riga, o clube soviético de
1944, que jogou a liga de 1991). País: LVA. Cidade: a de hoje (a do artigo).

Identidade (Guilherme, 22/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 22/12/2026): o Celtnieks Daugavpils (1991), o BJSS (1992) e o Auseklis (1993 e 1994)
com o Dinaburg; o Vārpa-Dilar, o Dilar e o Ilūkstes NSS com o Augšdaugavas NSS; o Strautmala, o Vairogs, o FK Rēzekne e
o Blāzma com o SK Blāzma; o Kompar-Daugava com o Olimpija Rīga; o Forums Skonto com o Skonto; o DAG-Liepāja (1995) com o
Liepājas Metalurgs; o Gauja Valmiera com o FK Gauja; o FK Valmiera, o Valmieras FK e o Valmiera FC num só; o FC Ditton e
o FK Daugava Daugavpils com o FC Daugava; o FK Jūrmala e o FK Jūrmala-VV com o FK Daugava (2003); o JFK Olimps Rīga e o
Olimps/RFS com o JFK Olimps; o FK Rīgas Futbola Skola e o "Daugava Rīga" de 2009 (o link da Wikipédia vai ao FK RFS, cujo
artigo conta que o FK Daugava de 2008 e 2009 é o começo do RFS) com o RFS; o Riga Wanderer e o Rīgas Vilki (link vermelho
em 1938/39; em 1939/40 o mesmo clube tem o link do Riga Wanderer) com o Riga Vanderer; o Olimpija Liepāja de antes da
guerra com o Olimpia Liepaja. O Olimpija Liepāja de 1990 a 1993 é o Liepājas Metalurgs: os dois artigos dizem que o
Metalurgs usou o nome de 1990 a 1993 ("The name of Olimpija was briefly adopted by the club FK Liepājas Metalurgs from
1990 to 1993"), e o link de 1993 para o Olimpija Liepāja é corrigido no importador (LINK_TEMPORADA). O FK Liepāja (desde
2014) e o Liepājas Metalurgs (até 2013), artigos diferentes, ficam separados (o ogol junta os dois num código).
Links vermelhos: o nome do link ("JKS Riga", "Hakoah Riga", "LSB Rīga"); o "Riga US" (1935 e 1936) e o "Universitātes
Sports" (1937/38 a 1939/40), o mesmo US da RSSSF, ficam no nome por extenso. Os campeonatos de 1922 a 1926 vêm sem
links: os nomes da RSSSF e da Wikipédia ("RFK", "JKS", "Kaiserwald"), com a chave do clube que as temporadas seguintes
ligam ("RFK" é o RFK Riga, "ASK" de Riga é o FK ASK); o ASK de Daugavpils (torneio final de 1926) e o ASK de Liepāja (1934)
são outros clubes.

Nas fontes sem link: OGOL (código do ogol -> chave, com a temporada quando o ogol usa o mesmo código para dois clubes) e
PADROES (nome normalizado -> chave; a RSSSF escreve "Skonto Riga", "Metalurgs", "Dinaburg Daugavpils").
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    # antes da guerra (1922-1939/40)
    "16 JAPSK": ["Jelgava", "LVA"], "ASK": ["Riga", "LVA"], "ASK Daugavpils": ["Daugavpils", "LVA"],
    "Amatieris": ["Riga", "LVA"], "Cēsu Sporta biedrība": ["Cēsis", "LVA"], "Cēsu VB": ["Cēsis", "LVA"],
    "Hakoah Riga": ["Riga", "LVA"], "JKS Riga": ["Riga", "LVA"], "Jelgavas SB": ["Jelgava", "LVA"],
    "Kaiserwald": ["Riga", "LVA"], "LJS": ["Riga", "LVA"], "LNJS": ["Liepāja", "LVA"], "LSB Rīga": ["Riga", "LVA"],
    "Liepājas ASK": ["Liepāja", "LVA"], "Maccabi": ["Riga", "LVA"], "Olimpia Liepaja": ["Liepāja", "LVA"],
    "RFK Riga": ["Riga", "LVA"], "RKSB": ["Riga", "LVA"], "Riga Vanderer": ["Riga", "LVA"],
    "Union Riga": ["Riga", "LVA"], "Universitātes Sports": ["Riga", "LVA"], "V Kuze": ["Riga", "LVA"],
    "Valkas SB": ["Valka", "LVA"], "VEF Rīga": ["Riga", "LVA"],
    # desde 1991
    "Apgaismes tehnika": ["Riga", "LVA"], "Auda": ["Ķekava", "LVA"], "Augšdaugavas NSS": ["Ilūkste", "LVA"],
    "BFC Daugavpils": ["Daugavpils", "LVA"], "Babīte": ["Babīte", "LVA"], "Betons": ["Vangaži", "LVA"],
    "Blāzma": ["Rēzekne", "LVA"], "Celtnieks Rīga": ["Riga", "LVA"], "Daugava Daugavpils": ["Daugavpils", "LVA"],
    "Daugava Riga": ["Riga", "LVA"], "Daugava Rīga (2003)": ["Riga", "LVA"], "Dinaburg": ["Daugavpils", "LVA"],
    "Dižvanagi": ["Rēzekne", "LVA"], "Dīzelists": ["Riga", "LVA"], "FK Rīga": ["Riga", "LVA"],
    "FS Jelgava": ["Jelgava", "LVA"], "Faless": ["Jēkabpils", "LVA"], "Gauja": ["Valmiera", "LVA"],
    "Gemma": ["Riga", "LVA"], "Interskonto": ["Riga", "LVA"], "Skonto/Metāls": ["Riga", "LVA"],
    "Ķīmiķis": ["Daugavpils", "LVA"], "Grobiņa": ["Grobiņa", "LVA"], "Gulbene": ["Gulbene", "LVA"],
    "Jaunība Rīga": ["Riga", "LVA"], "Jelgava": ["Jelgava", "LVA"], "Jūrmala": ["Jūrmala", "LVA"],
    "Jūrnieks": ["Riga", "LVA"], "Kvadrāts": ["Riga", "LVA"], "Liepāja": ["Liepāja", "LVA"],
    "Liepājas Metalurgs": ["Liepāja", "LVA"], "Lokomotīve Daugavpils": ["Daugavpils", "LVA"],
    "Metta": ["Riga", "LVA"], "Noah Jurmala": ["Jūrmala", "LVA"], "Ogre United": ["Ogre", "LVA"],
    "Olimpija Rīga": ["Riga", "LVA"], "Olimps": ["Riga", "LVA"], "Pārdaugava": ["Riga", "LVA"],
    "Policijas FK": ["Riga", "LVA"], "RAF Jelgava": ["Jelgava", "LVA"], "RFS": ["Riga", "LVA"],
    "RKB-Arma": ["Ilūkste", "LVA"], "Ranto-Miks": ["Riga", "LVA"], "Riga FC": ["Riga", "LVA"],
    "Rīgas Audums": ["Riga", "LVA"], "Sarkanais Kvadrāts": ["Riga", "LVA"], "Skonto": ["Riga", "LVA"],
    "Spartaks Jūrmala": ["Jūrmala", "LVA"], "Starts": ["Brocēni", "LVA"], "Super Nova": ["Riga", "LVA"],
    "Torpedo Rīga": ["Riga", "LVA"], "Tranzit": ["Ventspils", "LVA"], "Tukums 2000": ["Tukums", "LVA"],
    "Valmiera": ["Valmiera", "LVA"], "Venta": ["Kuldīga", "LVA"], "Ventspils": ["Ventspils", "LVA"],
    "Vindava": ["Ventspils", "LVA"], "Zibens/Zemessardze": ["Daugavpils", "LVA"],
}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas) -> chave
LINKS = {
    # artigos (o alvo do link e o artigo depois do redirecionamento)
    "BFC Daugavpils": "BFC Daugavpils", "Celtnieks Daugavpils": "Dinaburg", "Celtnieks Rīga": "Celtnieks Rīga",
    "DAG-Liepāja": "Liepājas Metalurgs", "Daugavpils BJSS": "Dinaburg", "Dinaburg FC": "Dinaburg",
    "FB Gulbene": "Gulbene", "FC Daugava": "Daugava Daugavpils", "FC Daugava Riga": "Daugava Riga",
    "FC Ditton": "Daugava Daugavpils", "FC Jūrmala": "Jūrmala", "FC Noah Jurmala": "Noah Jurmala",
    "FHK Liepājas Metalurgs": "Liepājas Metalurgs", "FK ASK": "ASK", "FK Apgaismes tehnika": "Apgaismes tehnika",
    "FK Auda": "Auda", "FK Auseklis": "Dinaburg", "FK Daugava (2003)": "Daugava Rīga (2003)",
    "FK Daugava Daugavpils": "Daugava Daugavpils", "FK Dilar": "Augšdaugavas NSS", "FK Gauja": "Gauja",
    "FK Grobiņa": "Grobiņa", "FK Jaunība Rīga": "Jaunība Rīga", "FK Jelgava": "Jelgava",
    "FK Jūrmala": "Daugava Rīga (2003)", "FK Jūrmala-VV": "Daugava Rīga (2003)", "FK Jūrnieks": "Jūrnieks",
    "FK Liepāja": "Liepāja", "FK Liepājas Metalurgs": "Liepājas Metalurgs", "FK Metta": "Metta",
    "FK Pārdaugava": "Pārdaugava", "FK RFS": "RFS", "FK Rēzekne": "Blāzma", "FK Rīga": "FK Rīga",
    "FK Rīgas Futbola Skola": "RFS", "FK Spartaks Jūrmala": "Spartaks Jūrmala", "FK Starts": "Starts",
    "FK Tranzīts Ventspils": "Tranzit", "FC Tranzit": "Tranzit", "FK Tukums 2000": "Tukums 2000",
    "FK VEF Rīga": "VEF Rīga", "FK Vairogs": "Blāzma", "FK Valmiera": "Valmiera", "FK Venta": "Venta",
    "FK Ventspils": "Ventspils", "FK Vindava Ventspils": "Vindava", "FK Vindava": "Vindava",
    "FK Zibens/Zemessardze": "Zibens/Zemessardze", "FS Jelgava": "FS Jelgava",
    "FS METTA/Latvijas Universitāte": "Metta", "Forums Skonto": "Skonto", "Gauja Valmiera": "Gauja",
    "Grobiņas SC": "Grobiņa", "Ilūkstes NSS": "Augšdaugavas NSS", "Augšdaugavas NSS": "Augšdaugavas NSS",
    "JFC Olimps Rīga": "Olimps", "JFK Olimps Rīga": "Olimps", "JFK Olimps/RFS": "Olimps", "JFK Olimps": "Olimps",
    "Kompar-Daugava": "Olimpija Rīga", "Ogre United": "Ogre United", "Olimpia Liepaja": "Olimpia Liepaja",
    "Olimpia_Liepaja": "Olimpia Liepaja", "Olimpija Liepāja": "Olimpia Liepaja", "Olimpija Rīga": "Olimpija Rīga",
    "Policijas FK": "Policijas FK", "RAF Jelgava": "RAF Jelgava", "RFK Riga": "RFK Riga", "RFK_Riga": "RFK Riga",
    "RSK Dižvanagi": "Dižvanagi", "Riga FC": "Riga FC", "Riga Wanderer": "Riga Vanderer",
    "Riga Vanderer": "Riga Vanderer", "Rīgas FK": "RFK Riga", "SK Babīte": "Babīte", "SK Blāzma": "Blāzma",
    "SK Super Nova": "Super Nova", "Skonto FC": "Skonto", "Starts Broceni": "Starts",
    "Torpedo Rīga": "Torpedo Rīga", "Union Riga": "Union Riga", "Valmiera FC": "Valmiera",
    "Valmieras FK": "Valmiera", "Varpa-Dilar": "Augšdaugavas NSS", "Mežaparks": "Kaiserwald",
    # links vermelhos: o nome do link
    "16 JAPSK": "16 JAPSK", "Amatieris": "Amatieris", "Amatieris Rīga": "Amatieris", "Betons": "Betons",
    "Cēsu Sporta biedrība": "Cēsu Sporta biedrība", "Dīzelists": "Dīzelists", "FK Gemma": "Gemma",
    "FK Kvadrāts": "Kvadrāts", "FK Lokomotīve Daugavpils": "Lokomotīve Daugavpils", "Faless": "Faless",
    "Hakoah Riga": "Hakoah Riga", "JKS Riga": "JKS Riga", "LNJS": "LNJS", "LSB Rīga": "LSB Rīga",
    "Liepājas ASK": "Liepājas ASK", "RKB-Arma": "RKB-Arma", "RKSB": "RKSB", "Ranto-Miks": "Ranto-Miks",
    "Riga US": "Universitātes Sports", "Rigas Vilki": "Riga Vanderer", "Rīgas Vilki": "Riga Vanderer",
    "Rīgas Audums": "Rīgas Audums", "Sarkanais Kvadrāts": "Sarkanais Kvadrāts",
    "Universitātes Sports": "Universitātes Sports", "V Kuze": "V Kuze",
}

# código do ogol -> chave (desde 2005; o ogol usa o mesmo código para dois clubes em alguns casos: OGOL_TEMPORADA)
OGOL: dict[str, str] = {
    "1984": "Dinaburg", "8652": "Daugava Rīga (2003)", "9448": "Olimps", "1076": "Ventspils", "8663": "Venta",
    "184": "Skonto", "324430": "Daugava Daugavpils", "10360": "Daugava Daugavpils", "12448": "Vindava",
    "1985": "FK Rīga", "24921": "Tranzit", "24922": "Olimps", "37467": "Jelgava", "42192": "Jaunība Rīga",
    "56476": "Gulbene", "56807": "Jūrmala", "61801": "Spartaks Jūrmala", "61800": "Metta",
    "72204": "Augšdaugavas NSS", "92048": "BFC Daugavpils", "rigas-fs": "RFS", "108611": "Babīte",
    "1986": "Valmiera", "36908": "Tukums 2000", "259546": "Noah Jurmala", "231668": "Super Nova", "1987": "Auda",
    "61789": "Grobiņa", "244825": "FS Jelgava", "272227": "Ogre United",
}
# código do ogol com dois clubes: código -> [(último ano, chave)], na ordem dos anos. O ogol põe na mesma página o
# Liepājas Metalurgs (até 2013) e o FK Liepāja (desde 2014); o FK Rīga (2005-2007) e o Riga FC (desde 2016); o "FK
# Jurmala" de 2009 (o Daugava Rīga de 2009, que a Wikipédia liga ao FK RFS) e o Daugava Rīga (2003) de 2013 e 2014; o
# Dižvanagi (2006) e o Blāzma (2008-2010); o FK Jelgava (2010-2020) e o FS Jelgava (2023, 2024 e 2026)
OGOL_TEMPORADA: dict[str, list[tuple[int, str]]] = {
    "1075": [(2013, "Liepājas Metalurgs"), (9999, "Liepāja")],
    "riga-fc": [(2008, "FK Rīga"), (9999, "Riga FC")],
    "4018": [(2009, "RFS"), (9999, "Daugava Rīga (2003)")],
    "12447": [(2006, "Dižvanagi"), (9999, "Blāzma")],
    "37467": [(2020, "Jelgava"), (9999, "FS Jelgava")],
}

# nome normalizado (o da RSSSF: "skonto riga", "metalurgs", "dinaburg daugavpils") -> chave, para a RSSSF e o ogol sem
# código; os nomes de 1922 a 1926 (sem link na Wikipédia) também
PADROES: list[tuple[str, str]] = [
    (r"^(forums[ -])?skonto( riga| fc)?$", "Skonto"),
    (r"^rfk( riga)?$|^rigas fk$", "RFK Riga"),
    (r"^ask( riga)?$", "ASK"),
    (r"^kaiserwald$", "Kaiserwald"),
    (r"^jks( riga)?$", "JKS Riga"),
    (r"^lsb( riga)?$", "LSB Rīga"),
    (r"^union( riga)?$", "Union Riga"),
    (r"^maccabi$", "Maccabi"),
    (r"^lnjs( liepaja)?$", "LNJS"),
    (r"^amatieris( riga)?$", "Amatieris"),
    (r"^cesu vb$", "Cēsu VB"),
    (r"^cesu sb$|^cesu sporta biedriba$", "Cēsu Sporta biedrība"),
    (r"^valkas sb$", "Valkas SB"),
    (r"^(1 )?jelgavas( sb)?$", "Jelgavas SB"),
    (r"^riga wanderer$|^rigas vilki$|^riga vanderer$", "Riga Vanderer"),
    (r"^hakoah( riga)?$", "Hakoah Riga"),
    (r"^us( riga)?$|^riga us$|^universitates sports$", "Universitātes Sports"),
    (r"^v kuze$", "V Kuze"),
    (r"^16 japsk$", "16 JAPSK"),
    (r"^rksb$", "RKSB"),
    (r"^vef( riga| zenta riga| zenta)?$|^dag( riga)?$", "VEF Rīga"),
    (r"^(liepajas )?metalurgs( liepaja)?$|^baltika(/metalurgs)?( liepaja)?$|^dag[ -]liepaja$", "Liepājas Metalurgs"),
    (r"^olimpi[jy]?a liepaja$", "Liepājas Metalurgs"),
    (r"^olimpi[jy]?a( riga)?$|^kompar[ -]daugava$", "Olimpija Rīga"),
    (r"^dinaburga?( daugavpils)?$|^vilan[ -]d( daugavpils)?$|^auseklis( daugavpils)?$|^celtnieks daugavpils$",
     "Dinaburg"),
    (r"^raf( jelgava| yelgava)?$|^(fk )?universitate( riga)?$", "RAF Jelgava"),
    (r"^pardaugava( riga)?$", "Pārdaugava"),
    (r"^(fk )?ventspils$|^venta/ventspils$", "Ventspils"),
    (r"^(fk )?rezekne$|^vairogs( rezekne)?$|^strautmala( rezekne)?$|^blazma( rezekne)?$", "Blāzma"),
    (r"^(fk )?valmiera$|^valmieras fk$|^valmiera fc$|^valmiera glass via$", "Valmiera"),
    (r"^gauja( valmiera)?$", "Gauja"),
    (r"^starts?( broceni)?$", "Starts"),
    (r"^torpedo( riga)?$", "Torpedo Rīga"),
    (r"^jurnieks( riga)?$", "Jūrnieks"),
    (r"^(fk )?riga$", "FK Rīga"),
    (r"^policija(s fk)?( riga)?$|^pfk/daugava$|^policijas fk/daugava( riga)?$", "Policijas FK"),
    (r"^lokomotive( daugavpils)?$", "Lokomotīve Daugavpils"),
    (r"^ranto[ /-]miks$", "Ranto-Miks"),
    (r"^(lu[ /])?daugava( riga)?$", "Daugava Riga"),
    (r"^zibens/zemessardze( daugavpils)?$|^stalkers/z$", "Zibens/Zemessardze"),
    (r"^(varpa[ -])?dilar( ilukste)?$", "Augšdaugavas NSS"),
    (r"^(sarkanais )?kvadrats( riga)?$", "Sarkanais Kvadrāts"),
    (r"^gemma(/rfs)?( riga)?$", "Gemma"),
]

FAMILIAS: list[list[str]] = []


def por_temporada(c: str | None, t: str | None) -> str | None:
    """Nomes que mudam de clube com a época (só nas fontes sem link): "Olimpija" antes da guerra é o Olimpia Liepaja (o
    Olimpija Rīga é de 1992); o
    "Riga" (FK Rīga, 1999-2008) é o Riga FC desde 2015."""
    if not c or not t:
        return c
    a = int(t[:4])
    if c in ("Liepājas Metalurgs", "Olimpija Rīga") and a < 1945:
        return "Olimpia Liepaja"
    if c == "FK Rīga" and a >= 2015:
        return "Riga FC"
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ.]", "", s or "")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9/]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_INDICE.update({_normal(a): c for a, c in LINKS.items() if _normal(a) not in _INDICE})
_PADROES = [(re.compile(p), c) for p, c in PADROES]


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip().split("#")[0].strip()
    return LINKS.get(a, LINKS.get(a.replace("_", " "), a if a in CLUBES else None))


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    c = None
    for x in (n, re.sub(r"^(?:fk|fc|sk|jfk|fs)\s+", "", n)):
        c = c or next((y for pp, y in _PADROES if pp.search(x)), None)
        c = c or _INDICE.get(x)
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    cod = str(codigo)
    if cod in OGOL_TEMPORADA and temporada:
        return next(c for ate, c in OGOL_TEMPORADA[cod] if int(temporada[:4]) <= ate)
    return por_temporada(OGOL.get(cod), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
