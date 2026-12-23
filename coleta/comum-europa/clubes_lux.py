"""Cadastro dos clubes luxemburgueses (lux-1).

Chave: o nome de exibição no painel, o título do artigo da Wikipédia sem a sigla (FC, CS, CA, FA, US, SC, UN) e sem o
ano dos refundados, como no clubes_srb.py ("Jeunesse Esch"; "Fola Esch", artigo CS Fola Esch; "Spora Luxembourg", CA
Spora Luxembourg; "Red Boys Differdange", FA Red Boys Differdange; "Progrès Niederkorn", FC Progrès Niederkorn;
"Grevenmacher", CS Grevenmacher; "Käerjéng 97", UN Käerjéng 97; "Luxembourg City", F.C. Luxembourg City). A sigla fica
quando ela é o nome do clube ao lado de outros da mesma cidade: "US Dudelange", "US Esch", "US Hollerich Bonnevoie" e
"Sporting Club Luxembourg" (artigo SC Luxembourg). O "Racing FC Union Luxembourg" fica com o título inteiro (a sigla no
meio do nome). País: LUX (todos).

Identidade (Guilherme, 23/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 23/12/2026, data/coleta/lux-1/wikipedia/_redirecionamentos.json), com as junções que a
Wikipédia faz nos links das tabelas: AS Differdange = Differdange 03; SC Differdange e Sport-Club Differdange (anos 1910)
= Red Boys Differdange; The National Schifflange = Schifflange 95; SC Tétange = Union 05 Kayl-Tétange; Olympique Eischen =
Alliance Äischdall; Jeunesse Hautcharage = Käerjéng 97; RM Hamm Benfica = Luxembourg City; CS Alliance 01 e Racing FC =
Racing FC Union Luxembourg; Sporting Bettembourg = Bettembourg. EXCEÇÃO aprovada (dois clubes da mesma temporada no mesmo
artigo): Alliance Dudelange e US Dudelange (os links de algumas temporadas vão para "F91 Dudelange"; os dois têm artigo
próprio hoje) ficam separados pelo nome, e o F91 Dudelange (desde 1991) é outro; Chiers Rodange e Racing Rodange (os dois
levam a "FC Rodange 91") ficam separados pelo nome, e o Rodange 91 (desde 1991) é outro. O Sporting Mertzig (o link vai
para "List of football clubs in Luxembourg") fica com chave própria. Os antecessores com artigo próprio ficam separados
dos sucessores: Racing Club Luxembourg e Sporting Club Luxembourg (do Spora), US Hollerich Bonnevoie (do Union), Stade
Dudelange (do F91), Red Boys Differdange (do Differdange 03), CS Pétange (do Union Titus Pétange), Spora Luxembourg e
Union Luxembourg (do Racing FC Union, de 2005). Os links que não são de clube: "CA Fola Esch" (o artigo do clube de
atletismo, em 1959/60 e 1968/69) = Fola Esch, pelo nome da tabela. Os clubes sem artigo (links vermelhos) ficam com o
nome da tabela: The National Esch, Jeunesse Echternach e SC Echternach (dois nomes, dois clubes), Mansfeldia Clausen,
Daring Club Eich, Tricolore Muhlenweg, Eclair Bettembourg, Progrès Grund, Red Black Pfaffenthal, Red Star Merl-Belair,
The Belval Belvaux, Jeunesse Wasserbillig, Rapid Neudorf, CS Hollerich, CS Sanem, Gallia Dudelange e S.Vg. Esch.

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "Sport. Cl.
Luxembourg", "Racing Cl. Luxembourg", "Union Sp. Luxembourg", "The National Schiffl.", "Jeunesse d'Esch/Alz.", "F'91
Dudelange"). NOMES_EPOCA: os nomes antigos e curtos, para os nomes das rodadas da RSSSF (nome_rs_curto no importador).
"""
from __future__ import annotations

import re
import unicodedata

L = "Luxemburgo"
CLUBES: dict[str, list] = {
    "Alliance Dudelange": ["Dudelange", "LUX"], "Alliance Äischdall": ["Hobscheid", "LUX"],
    "Aris Bonnevoie": [L, "LUX"], "Atert Bissen": ["Bissen", "LUX"], "Avenir Beggen": [L, "LUX"],
    "Bettembourg": ["Bettembourg", "LUX"], "Blue Boys Muhlenbach": [L, "LUX"], "CS Hollerich": [L, "LUX"],
    "CS Sanem": ["Sanem", "LUX"], "Chiers Rodange": ["Rodange", "LUX"], "Daring Club Eich": [L, "LUX"],
    "Differdange 03": ["Differdange", "LUX"], "Erpeldange 72": ["Erpeldange", "LUX"], "Eclair Bettembourg": ["Bettembourg", "LUX"],
    "Etzella Ettelbruck": ["Ettelbruck", "LUX"], "F91 Dudelange": ["Dudelange", "LUX"], "Fola Esch": ["Esch-sur-Alzette", "LUX"],
    "Gallia Dudelange": ["Dudelange", "LUX"], "Grevenmacher": ["Grevenmacher", "LUX"], "Hobscheid": ["Hobscheid", "LUX"],
    "Hostert": ["Hostert", "LUX"], "Jeunesse Canach": ["Canach", "LUX"], "Jeunesse Echternach": ["Echternach", "LUX"],
    "Jeunesse Esch": ["Esch-sur-Alzette", "LUX"], "Jeunesse Junglinster": ["Junglinster", "LUX"], "Jeunesse Wasserbillig": ["Wasserbillig", "LUX"],
    "Koeppchen Wormeldange": ["Wormeldange", "LUX"], "Käerjéng 97": ["Bascharage", "LUX"], "Luxembourg City": [L, "LUX"],
    "Mamer 32": ["Mamer", "LUX"], "Mansfeldia Clausen": [L, "LUX"], "Marisca Mersch": ["Mersch", "LUX"],
    "Mondercange": ["Mondercange", "LUX"], "Mondorf-les-Bains": ["Mondorf-les-Bains", "LUX"],
    "Oberkorn": ["Oberkorn", "LUX"], "Progrès Grund": [L, "LUX"], "Progrès Niederkorn": ["Niederkorn", "LUX"],
    "Pétange": ["Pétange", "LUX"], "Racing Club Luxembourg": [L, "LUX"], "Racing FC Union Luxembourg": [L, "LUX"],
    "Racing Rodange": ["Rodange", "LUX"], "Rapid Neudorf": [L, "LUX"], "Red Black Pfaffenthal": [L, "LUX"],
    "Red Boys Differdange": ["Differdange", "LUX"], "Red Star Merl-Belair": [L, "LUX"], "Rodange 91": ["Rodange", "LUX"],
    "Rumelange": ["Rumelange", "LUX"], "Résidence Walferdange": ["Walferdange", "LUX"], "S.Vg. Esch": ["Esch-sur-Alzette", "LUX"],
    "SC Echternach": ["Echternach", "LUX"], "Schifflange 95": ["Schifflange", "LUX"],
    "Sporting Club Luxembourg": [L, "LUX"], "Sporting Mertzig": ["Mertzig", "LUX"], "Spora Luxembourg": [L, "LUX"],
    "Stade Dudelange": ["Dudelange", "LUX"], "Steinfort": ["Steinfort", "LUX"], "Swift Hesperange": ["Hesperange", "LUX"],
    "The Belval Belvaux": ["Belvaux", "LUX"], "The National Esch": ["Esch-sur-Alzette", "LUX"],
    "Tricolore Muhlenweg": [L, "LUX"], "UNA Strassen": ["Strassen", "LUX"], "US Dudelange": ["Dudelange", "LUX"],
    "US Esch": ["Esch-sur-Alzette", "LUX"], "US Hollerich Bonnevoie": [L, "LUX"],
    "Union 05 Kayl-Tétange": ["Kayl", "LUX"], "Union Luxembourg": [L, "LUX"], "Union Titus Pétange": ["Pétange", "LUX"],
    "Victoria Rosport": ["Rosport", "LUX"], "Wiltz 71": ["Wiltz", "LUX"], "Young Boys Diekirch": ["Diekirch", "LUX"],
}

# destino do link (o artigo, depois do redirecionamento) -> chave
_ARTIGO = {
    "Alliance Dudelange": "Alliance Dudelange", "CA Spora Luxembourg": "Spora Luxembourg", "CS Fola Esch": "Fola Esch",
    "CS Grevenmacher": "Grevenmacher", "CS Hobscheid": "Hobscheid", "CS Oberkorn": "Oberkorn", "CS Pétange": "Pétange",
    "F.C. Luxembourg City": "Luxembourg City", "F91 Dudelange": "F91 Dudelange",
    "FA Red Boys Differdange": "Red Boys Differdange", "FC Alliance Äischdall": "Alliance Äischdall",
    "FC Aris Bonnevoie": "Aris Bonnevoie", "FC Atert Bissen": "Atert Bissen", "FC Avenir Beggen": "Avenir Beggen",
    "FC Differdange 03": "Differdange 03", "FC Erpeldange 72": "Erpeldange 72", "FC Etzella Ettelbruck": "Etzella Ettelbruck",
    "FC Jeunesse Canach": "Jeunesse Canach", "FC Koeppchen Wormeldange": "Koeppchen Wormeldange", "FC Mamer 32": "Mamer 32",
    "FC Mondercange": "Mondercange", "FC Progrès Niederkorn": "Progrès Niederkorn", "FC Rodange 91": "Rodange 91",
    "FC Résidence Walferdange": "Résidence Walferdange", "FC Schifflange 95": "Schifflange 95",
    "FC Swift Hesperange": "Swift Hesperange", "FC UNA Strassen": "UNA Strassen", "FC Victoria Rosport": "Victoria Rosport",
    "FC Wiltz 71": "Wiltz 71", "FCM Young Boys Diekirch": "Young Boys Diekirch", "Jeunesse Esch": "Jeunesse Esch",
    "Jeunesse Junglinster": "Jeunesse Junglinster", "Marisca Mersch": "Marisca Mersch",
    "Racing Club Luxembourg": "Racing Club Luxembourg", "Racing FC Union Luxembourg": "Racing FC Union Luxembourg",
    "SC Bettembourg": "Bettembourg", "SC Luxembourg": "Sporting Club Luxembourg", "SC Steinfort": "Steinfort",
    "Stade Dudelange": "Stade Dudelange", "UN Käerjéng 97": "Käerjéng 97", "US Dudelange": "US Dudelange", "US Esch": "US Esch",
    "US Hollerich Bonnevoie": "US Hollerich Bonnevoie", "US Hostert": "Hostert", "US Mondorf-les-Bains": "Mondorf-les-Bains",
    "US Rumelange": "Rumelange", "Union 05 Kayl-Tétange": "Union 05 Kayl-Tétange", "Union Luxembourg": "Union Luxembourg",
    "Union Titus Pétange": "Union Titus Pétange",
    # o artigo do clube de atletismo (links de 1959/60 e 1968/69): o Fola Esch, pelo nome da tabela
    "CA Fola Esch": "Fola Esch",
    # o link da lista de clubes do país: o Sporting Mertzig, com chave própria
    "List of football clubs in Luxembourg": "Sporting Mertzig",
}
# alvo do link da Wikipédia (como está nas tabelas e nas matrizes) -> destino, pelos redirecionamentos de 23/12/2026
REDIR = {
    "AS Differdange": "FC Differdange 03", "CS Alliance 01": "Racing FC Union Luxembourg", "FC Progrès Niedercorn":
    "FC Progrès Niederkorn", "FC RM Hamm Benfica": "F.C. Luxembourg City", "FC Sporting Mertzig":
    "List of football clubs in Luxembourg", "FC_Rodange_91": "FC Rodange 91", "Fola Esch": "CS Fola Esch",
    "Jeunesse Hautcharage": "UN Käerjéng 97", "Red Boys Differdange": "FA Red Boys Differdange", "SC_Bettembourg":
    "SC Bettembourg", "Sporting Club Bettembourg": "SC Bettembourg", "Sporting Club Luxembourg": "SC Luxembourg",
    "UN Käerjeng 97": "UN Käerjéng 97", "UN_Käerjéng_97": "UN Käerjéng 97", "US Mondorf": "US Mondorf-les-Bains",
    "US_Hostert": "US Hostert",
}
# links vermelhos (sem artigo em 23/12/2026) -> chave, pelo nome da tabela
VERMELHOS = {
    "CS Hollerich": "CS Hollerich", "CS Sanem": "CS Sanem", "Daring Club Eich": "Daring Club Eich",
    "Eclair Bettembourg": "Eclair Bettembourg", "FA Red Black Pfaffenthal": "Red Black Pfaffenthal",
    "FC Fola Esch": "Fola Esch", "FC Red Black Pfaffenthal": "Red Black Pfaffenthal",
    "FC Red Star Merl-Belair": "Red Star Merl-Belair", "FC The Belval Belvaux": "The Belval Belvaux",
    "Gallia Dudelange": "Gallia Dudelange", "Jeunesse Wasserbillig": "Jeunesse Wasserbillig",
    "Mansfeldia Clausen": "Mansfeldia Clausen", "Progres Grund": "Progrès Grund", "Rapid Neudorf": "Rapid Neudorf",
    "The National Esch": "The National Esch", "Tricolore Muhlenweg": "Tricolore Muhlenweg",
}
LINKS = dict(_ARTIGO)
LINKS.update({k: _ARTIGO[v] for k, v in REDIR.items() if v in _ARTIGO})
LINKS.update(VERMELHOS)
# links que levam ao artigo de outro clube: separados pelo nome da tabela (a exceção aprovada; o "SC Echternach" vermelho
# também é o do Jeunesse Echternach de 1909/10): (destino do link, nome normalizado) -> chave
PELO_NOME = {
    ("F91 Dudelange", "us dudelange"): "US Dudelange", ("F91 Dudelange", "alliance dudelange"): "Alliance Dudelange",
    # (o link errado de 1953/54: o Red Boys com o artigo do F91 Dudelange)
    ("F91 Dudelange", "red boys differdange"): "Red Boys Differdange",
    ("Rodange 91", "chiers rodange"): "Chiers Rodange", ("Rodange 91", "racing rodange"): "Racing Rodange",
    ("SC Echternach", "jeunesse echternach"): "Jeunesse Echternach",
}
VERMELHOS["SC Echternach"] = "SC Echternach"
LINKS["SC Echternach"] = "SC Echternach"

# nomes antigos e curtos (Wikipédia, RSSSF e ogol), para os nomes das rodadas e das tabelas da RSSSF
NOMES_EPOCA: dict[str, list[str]] = {
    "Jeunesse Esch": ["Jeunesse Esch/Alzette", "Jeunesse d'Esch", "Jeunesse d'Esch/Alzette", "Jeunesse",
                      "Jeunesse de la Frontière"],
    "Fola Esch": ["Fola Esch/Alzette", "CS Fola Esch/Alzette", "Fola", "Fols Esch/Alzette"],
    "Spora Luxembourg": ["CA Spora Luxembourg", "Spora"],
    "Union Luxembourg": ["Union Sp. Luxembourg", "Union Sportive Luxembourg", "US Luxembourg", "Union"],
    "Sporting Club Luxembourg": ["Sport Cl. Luxembourg", "Sport. Cl. Luxembourg", "Sporting CL", "SC Luxembourg",
                                 "Sporting Club"],
    "Racing Club Luxembourg": ["Racing Cl. Luxembourg", "Racing CL Luxembourg", "Racing CL", "Racing Club"],
    "US Hollerich Bonnevoie": ["US Hollerich", "Union Sportive Luxembourg-Hollerich", "US Hollerich/Bonnevoie", "Hollerich"],
    "Red Boys Differdange": ["Red Boys", "SC Differdange", "Sport-Club Differdange", "RBD"],
    "Differdange 03": ["AS Differdange", "Differdange", "FC Differdange 03"],
    "Progrès Niederkorn": ["Progres Niedercorn", "Progrès Niedercorn", "Progres", "Niederkorn", "Niedercorn"],
    "Schifflange 95": ["The National Schiffl.", "The National Schifflange", "National Schifflange", "Schifflange",
                       "FC Schifflange '95"],
    "Union 05 Kayl-Tétange": ["SC Tétange", "Tétange", "Union 05", "Union Kayl Tétange 05", "Kayl"],
    "Alliance Äischdall": ["Olympique Eischen", "Eischen"],
    "Käerjéng 97": ["Jeunesse Hautcharage", "Kaerjeng 97", "UN Kaerjeng 97", "Käerjeng", "Kaerjeng"],
    "Luxembourg City": ["RM Hamm Benfica", "Hamm Benfica", "Hamm RM Benfica", "FC Hamm RM Benfica", "Hamm"],
    "Racing FC Union Luxembourg": ["Racing FC", "Racing Union", "CS Alliance 01", "Alliance 01", "Alliance 01 Lux",
                                   "RFCUL", "RFCU Luxembourg", "RFCU", "Alliance Luxem", "Alliance Luxembourg",
                                   "R.U. Luxembourg", "Racing Union Luxembourg", "Racing"],
    "F91 Dudelange": ["F'91 Dudelange", "F 91 Dudelange", "Dudelange"],
    "Rodange 91": ["FC Rodange 91", "Rodange"],
    "Aris Bonnevoie": ["Aris", "Aris Bonnev"], "Avenir Beggen": ["Avenir", "Beggen"],
    "Grevenmacher": ["CS Grevenmacher"], "Pétange": ["CS Pétange", "CS Petange", "Petange"],
    "Union Titus Pétange": ["Titus Pétange", "Titus Petange", "Union Titus"],
    "Rumelange": ["US Rumelange", "Ruemelange", "Rumelanga"], "Wiltz 71": ["FC Wiltz 71", "Wiltz", "FC Wiltz '91"],
    "Hobscheid": ["CS Hobscheid"], "Mondercange": ["FC Mondercange"], "Sporting Mertzig": ["Mertzig"],
    "Swift Hesperange": ["Hesperange", "Swift"], "Etzella Ettelbruck": ["Etzella", "Ettelbruck"],
    "Victoria Rosport": ["Rosport", "Victoria"], "Koeppchen Wormeldange": ["Wormeldange", "Koeppchen"],
    "Young Boys Diekirch": ["Diekirch", "Young Boys"], "Oberkorn": ["CS Obercorn", "CS Oberkorn", "Obercorn"],
    "Bettembourg": ["Sporting Bettembourg", "SC Bettembourg"], "Steinfort": ["SC Steinfort", "Sporting Steinfort"],
    "Hostert": ["US Hostert"], "Mondorf-les-Bains": ["US Mondorf", "Mondorf", "US Mondorf les Bains"],
    "UNA Strassen": ["Strassen", "UNA"], "Jeunesse Canach": ["Canach"], "Mamer 32": ["Mamer", "FC Mamer 32"],
    "Atert Bissen": ["Bissen", "Atert"], "Marisca Mersch": ["Mersch", "Marisca"],
    "Résidence Walferdange": ["Walferdange", "Résidence"], "Blue Boys Muhlenbach": ["Muhlenbach"],
    "US Esch": ["US Esch/Alzette", "US Esch-sur-Alzette"], "Red Black Pfaffenthal": ["Red Black Pfaff."],
    "Red Star Merl-Belair": ["Red Star Merl"], "Progrès Grund": ["Progres Grund"],
    "S.Vg. Esch": ["S.Vg. Esch/Alzette", "SVg. Esch"], "The Belval Belvaux": ["Belval Belvaux"],
    "Jeunesse Echternach": ["CS Jeunesse Echternach"],
}

# código do ogol -> chave (pelos calendários de 2006/07 a 2026/27; o 52009 só aparece em 2019/20, fora do escopo)
OGOL: dict[str, str] = {
    "1079": "Etzella Ettelbruck", "1080": "F91 Dudelange", "10366": "Fola Esch", "111273": "Union Titus Pétange",
    "12129": "Racing FC Union Luxembourg", "13717": "Steinfort", "18705": "Jeunesse Canach", "182": "Grevenmacher",
    "1994": "Jeunesse Esch", "1997": "Swift Hesperange", "1998": "Victoria Rosport", "1999": "Avenir Beggen",
    "2000": "Wiltz 71", "2001": "Rumelange", "2002": "Mondercange", "26590": "Schifflange 95", "28917": "Rodange 91",
    "39386": "Mondorf-les-Bains", "39389": "Hostert", "39417": "US Esch", "41293": "Union 05 Kayl-Tétange",
    "41295": "Atert Bissen", "45362": "Mamer 32", "52009": "Blue Boys Muhlenbach", "52114": "UNA Strassen",
    "54272": "Marisca Mersch", "5861": "Pétange", "74171": "Bettembourg", "87193": "Résidence Walferdange",
    "9092": "Differdange 03", "9151": "Luxembourg City", "9356": "Progrès Niederkorn", "9457": "Käerjéng 97",
}

# nome normalizado (o da RSSSF) -> chave, com a temporada quando o mesmo nome é de clubes diferentes
PADROES: list[tuple[str, str]] = [
    (r"^racing( cl| club)?( luxembourg)?$", "Racing Club Luxembourg"),   # (até 1922/23; depois, por_temporada)
    (r"^racing rodange$", "Racing Rodange"),
    (r"^chiers( rodange)?$", "Chiers Rodange"),
    (r"^sport(ing)?( cl| club)?( luxembourg)?$", "Sporting Club Luxembourg"),
    (r"^sport(ing)? club differdange$|^sc differdange$", "Red Boys Differdange"),
    (r"^(f ?91|f 91) dudelange$", "F91 Dudelange"),
    (r"^us dudelange$|^union sport dudelange$", "US Dudelange"),
    (r"^union sp(ortive)? luxembourg$|^union luxembourg$", "Union Luxembourg"),
    (r"^jeunesse d ?esch( alz| alzette)?$|^jeunesse esch( alzette| alz)?$", "Jeunesse Esch"),
    (r"^(cs )?fol[as] esch( alzette| alz)?$", "Fola Esch"),
    (r"^(the )?national schiffl(ange)?$", "Schifflange 95"),
    (r"^(the )?national esch$", "The National Esch"),
    (r"^us hollerich( bonnevoie)?$", "US Hollerich Bonnevoie"),
    (r"^progr[eè]s niede[rc]korn$|^progres niedercorn$", "Progrès Niederkorn"),
    (r"^red boys( differdange| diff)?$", "Red Boys Differdange"),
    (r"^s ?vg esch( alzette)?$", "S.Vg. Esch"),
]

# (sem refundados que o ogol junte num código)
FAMILIAS: list[list[str]] = []


def por_temporada(c: str | None, t: str | None) -> str | None:
    """O "Racing" (RSSSF e ogol): o Racing Club até 1922/23 e o Racing FC Union desde 2005/06; o "Union": o Union
    Luxembourg até 2004/05; o "Dudelange": o F91 desde 1991/92."""
    if c is None or not t:
        return c
    a = int(t[:4])
    if c == "Racing Club Luxembourg" and a >= 2005:
        return "Racing FC Union Luxembourg"
    if c == "Racing FC Union Luxembourg" and a < 2004:
        return "Racing Club Luxembourg" if a <= 1922 else None
    if c == "F91 Dudelange" and a < 1991:
        return None
    if c == "Union Luxembourg" and a >= 2005:
        return None
    return c


def _normal(s: str) -> str:
    s = (s or "").replace("`", "")
    s = re.sub(r"['’ʼ\"]", " ", s).replace(".", " ").replace("/", " ")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
for _c, _ns in NOMES_EPOCA.items():
    for _n in _ns:
        _INDICE.setdefault(_normal(_n), _c)
_PADROES = [(re.compile(p), c) for p, c in PADROES]


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    """A chave do link da Wikipédia (o alvo como está no wikitexto), com a exceção das colisões pelo nome da tabela."""
    if not alvo:
        return None
    a = alvo.strip().replace("_", " ")
    c = LINKS.get(a) or LINKS.get(alvo.strip()) or (a if a in CLUBES else None)
    if c and nome:
        c = PELO_NOME.get((c, _normal(re.sub(r"\(.*?\)", "", nome))), c)
    return c


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    c = None
    for x in (n, re.sub(r"^(?:fc|cs|ca|fa|sc|us|un|fcm)\s+|\s+(?:fc|sc)$", "", n)):
        c = c or next((y for pp, y in _PADROES if pp.search(x)), None)
        c = c or _INDICE.get(x)
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return OGOL.get(str(codigo))


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
