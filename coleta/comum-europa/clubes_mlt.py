"""Cadastro dos clubes malteses (mlt-1).

Chave: o nome de exibição no painel, o nome do artigo da Wikipédia sem a sigla (F.C., S.C.) e sem a desambiguação
("Valletta", artigo Valletta F.C.; "Hamrun Spartans", Hamrun Spartans F.C., o título do artigo sem o "Ħ"; "St. Andrews",
St. Andrews F.C. (Malta); "Xgħajra Tornados", Xgħajra Tornados F.C.). País: MLT (todos).

Identidade (Guilherme, 23/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 23/12/2026, data/coleta/mlt-1/wikipedia/_redirecionamentos.json), com as junções que a
Wikipédia faz nos links das tabelas: Valletta United, Valletta City e Valletta St. Paul's = Valletta; Ħamrun United (1918/19)
= Hamrun Spartans; Sliema Athletics (1944/45), Sliema Amateurs (1918/19) = Sliema Wanderers; Vittoriosa Melita e
Vittoriosa Rovers = Vittoriosa Stars; Msida Rangers e Msida Rovers = Msida Saint-Joseph; Paola Rovers (1917/18) =
Hibernians; Senglea Shamrocks = Senglea Athletic; Marsa United = Marsa; St. Patrick = Żabbar St. Patrick; Balzan Youths =
Balzan; Birkirkara Luxol = Birkirkara; o "Tigers" de 1939/40 = Xewkija Tigers (o link da Wikipédia). Os links que não são
de clube ficam com chave própria, pelo nome da tabela: "King's Own Malta Regiment" (o regimento, 1918/19), "Malta
University" (a universidade, 1909/10), "Cottonera" (o artigo da região das Três Cidades, 1914/15 a 1929/30) e "Malta
Police" (o artigo da polícia, 1921/22). Os times sem artigo (militares e de bairro: Boys Empire League, St. Joseph's
United, Army Service Corps, Cospicua Rangers, Floriana Liberty, Paola United, Qormi United, Dockyard Police, Sliema Rangers,
Old Lions, Valletta Rovers, Sliema Hotspurs) ficam com o nome da tabela.

Nas fontes sem link: OGOL (código do ogol -> chave; os nomes de patrocínio do ogol vão pelo código) e PADROES (nome
normalizado -> chave; a RSSSF escreve "Sliema W.", "Pietà H.", "Hamrun S.", "Msida SJ", "KOMRM", "Curmi United").
NOMES_EPOCA: os nomes antigos, para os nomes curtos das rodadas da RSSSF (nome_rs_curto no importador).
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "Army Service Corps": [None, "MLT"], "Balzan": ["Balzan", "MLT"], "Birkirkara": ["Birkirkara", "MLT"],
    "Boys Empire League": [None, "MLT"], "Cospicua Rangers": ["Cospicua", "MLT"], "Cottonera": ["Cottonera", "MLT"],
    "Dingli Swallows": ["Dingli", "MLT"], "Dockyard Police": [None, "MLT"], "Floriana": ["Floriana", "MLT"],
    "Floriana Liberty": ["Floriana", "MLT"], "Gozo": ["Gozo", "MLT"], "Gudja United": ["Gudja", "MLT"],
    "Għaxaq": ["Għaxaq", "MLT"], "Gżira United": ["Gżira", "MLT"], "Hamrun Spartans": ["Ħamrun", "MLT"],
    "Hibernians": ["Paola", "MLT"], "King's Own Malta Regiment": [None, "MLT"], "Lija Athletic": ["Lija", "MLT"],
    "Malta Police": [None, "MLT"], "Malta University": ["Msida", "MLT"], "Marsa": ["Marsa", "MLT"],
    "Marsaxlokk": ["Marsaxlokk", "MLT"], "Melita": ["San Ġiljan", "MLT"], "Mellieħa": ["Mellieħa", "MLT"],
    "Mosta": ["Mosta", "MLT"], "Mqabba": ["Mqabba", "MLT"], "Msida Saint-Joseph": ["Msida", "MLT"],
    "Naxxar Lions": ["Naxxar", "MLT"], "Old Lions": [None, "MLT"], "Paola United": ["Paola", "MLT"],
    "Pembroke Athleta": ["Pembroke", "MLT"], "Pietà Hotspurs": ["Pietà", "MLT"], "Qormi": ["Qormi", "MLT"],
    "Qormi United": ["Qormi", "MLT"], "Rabat Ajax": ["Rabat", "MLT"], "Senglea Athletic": ["Senglea", "MLT"],
    "Sirens": ["San Pawl il-Baħar", "MLT"], "Sliema Hotspurs": ["Sliema", "MLT"], "Sliema Rangers": ["Sliema", "MLT"],
    "Sliema Wanderers": ["Sliema", "MLT"], "St. Andrews": ["Pembroke", "MLT"], "St. George's": ["Cospicua", "MLT"],
    "St. Joseph's United": [None, "MLT"], "St. Lucia": ["Santa Luċija", "MLT"], "Tarxien Rainbows": ["Tarxien", "MLT"],
    "Valletta": ["Valletta", "MLT"], "Valletta Rovers": ["Valletta", "MLT"], "Vittoriosa Stars": ["Birgu", "MLT"],
    "Xewkija Tigers": ["Xewkija", "MLT"], "Xgħajra Tornados": ["Xgħajra", "MLT"],
    "Żabbar St. Patrick": ["Żabbar", "MLT"], "Żebbuġ Rangers": ["Żebbuġ", "MLT"],
    "Żejtun Corinthians": ["Żejtun", "MLT"], "Żurrieq": ["Żurrieq", "MLT"],
}

# destino do link (o artigo, depois do redirecionamento) -> chave
_ARTIGO = {
    "Balzan F.C.": "Balzan", "Birkirkara F.C.": "Birkirkara", "Dingli Swallows F.C.": "Dingli Swallows",
    "Floriana F.C.": "Floriana", "Gozo F.C.": "Gozo", "Gudja United F.C.": "Gudja United", "Għaxaq F.C.": "Għaxaq",
    "Gżira United F.C.": "Gżira United", "Hamrun Spartans F.C.": "Hamrun Spartans", "Hibernians F.C.": "Hibernians",
    "Lija Athletic F.C.": "Lija Athletic", "Marsa F.C.": "Marsa", "Marsaxlokk F.C.": "Marsaxlokk", "Melita F.C.": "Melita",
    "Mellieħa S.C.": "Mellieħa", "Mosta F.C.": "Mosta", "Mqabba F.C.": "Mqabba",
    "Msida Saint-Joseph F.C.": "Msida Saint-Joseph", "Naxxar Lions F.C.": "Naxxar Lions",
    "Pembroke Athleta F.C.": "Pembroke Athleta", "Pietà Hotspurs F.C.": "Pietà Hotspurs", "Qormi F.C.": "Qormi",
    "Rabat Ajax F.C.": "Rabat Ajax", "Senglea Athletic F.C.": "Senglea Athletic", "Sirens F.C.": "Sirens",
    "Sliema Wanderers F.C.": "Sliema Wanderers", "St. Andrews F.C. (Malta)": "St. Andrews",
    "St. George's F.C.": "St. George's", "St. Lucia F.C.": "St. Lucia", "Tarxien Rainbows F.C.": "Tarxien Rainbows",
    "Valletta F.C.": "Valletta", "Vittoriosa Stars F.C.": "Vittoriosa Stars", "Xewkija Tigers F.C.": "Xewkija Tigers",
    "Xgħajra Tornados F.C.": "Xgħajra Tornados", "Żabbar St. Patrick F.C.": "Żabbar St. Patrick",
    "Żebbuġ Rangers F.C.": "Żebbuġ Rangers", "Żejtun Corinthians F.C.": "Żejtun Corinthians", "Żurrieq F.C.": "Żurrieq",
    # artigos que não são de clube: chave própria, pelo nome da tabela
    "The King's Own Malta Regiment": "King's Own Malta Regiment", "University of Malta": "Malta University",
    "Three Cities (Malta)": "Cottonera", "Malta Police Force": "Malta Police",
}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes) -> chave; o destino de cada um pelos redirecionamentos
# de 23/12/2026
LINKS = {
    "Balzan Youths F.C.": "Balzan", "Birkirkara FC": "Birkirkara", "Floriana FC": "Floriana", "Ghaxaq F.C.": "Għaxaq",
    "Gzira United": "Gżira United", "Gzira United F.C.": "Gżira United", "Gżira United": "Gżira United",
    "Hibernians FC": "Hibernians", "Hibernians_F.C.": "Hibernians", "King's Own Malta Regiment": "King's Own Malta Regiment",
    "Mellieha S.C.": "Mellieħa", "Mosta FC": "Mosta", "Naxxar Lions": "Naxxar Lions", "Naxxar Lions FC": "Naxxar Lions",
    "Senglea Athletics F.C.": "Senglea Athletic", "Senglea Athletics Football Club": "Senglea Athletic",
    "Sliema Wanderers": "Sliema Wanderers", "Sliema Wanderers FC": "Sliema Wanderers",
    "St. Patrick F.C.": "Żabbar St. Patrick", "Valletta FC": "Valletta", "Xghajra Tornadoes": "Xgħajra Tornados",
    "Xgħajra Tornadoes F.C.": "Xgħajra Tornados", "Zebbug Rangers": "Żebbuġ Rangers",
    "Zebbug Rangers F.C.": "Żebbuġ Rangers", "Zejtun Corinthians F.C.": "Żejtun Corinthians", "Zurrieq F.C.": "Żurrieq",
    "Ħamrun Spartans": "Hamrun Spartans", "Ħamrun Spartans F.C.": "Hamrun Spartans",
    # link vermelho (23/12/2026)
    "Floriana Liberty": "Floriana Liberty",
}
LINKS.update(_ARTIGO)

# nomes antigos (Wikipédia e RSSSF), para os nomes curtos das rodadas e das tabelas da RSSSF
NOMES_EPOCA: dict[str, list[str]] = {
    "Valletta": ["Valletta United", "Valletta City", "Valletta St. Paul's", "FC La Valletta"],
    "Hamrun Spartans": ["Hamrun United", "Hamrun"],
    "Sliema Wanderers": ["Sliema Athletics", "Sliema Amateurs"],
    "Vittoriosa Stars": ["Vittoriosa Melita", "Melita Vittoriosa", "Vittoriosa Rovers", "Vittoriosa"],
    "Msida Saint-Joseph": ["Msida Rangers", "Msida Rovers", "Msida St. Joseph", "Msida SJ", "St. Joseph's"],
    "Hibernians": ["Paola Rovers", "Hibernians Pawla"],
    "Senglea Athletic": ["Senglea Shamrocks", "Senglea Athletics"],
    "Żabbar St. Patrick": ["St. Patrick", "Saint Patrick"],
    "Balzan": ["Balzan Youths"],
    "Birkirkara": ["Birkirkara Luxol"],
    "St. Andrews": ["St. Andrew's", "Luxol St Andrews", "Luxol St. Andrews", "St. Andrew's (Luxol)", "St. Andrew's (Luqa)",
                    "Luxol"],
    "St. George's": ["Old St. George's", "Qormi St. George's", "St George's"],
    "King's Own Malta Regiment": ["KOMRM", "KOMR"],
    "Qormi United": ["Curmi United"],
    "Cottonera": ["Cottonera United", "Cottonera FC"],
    "Xewkija Tigers": ["Tigers"],
    "Mqabba": ["Mqabba Hajduks"],
    "Xgħajra Tornados": ["Xghajra Tornadoes"],
    "Lija Athletic": ["Lija Athletics"],
    "Gozo": ["Gozo FC"],
}

# código do ogol -> chave (preenchido pelos calendários; desde 2008/09; os nomes de patrocínio vão pelo código)
OGOL: dict[str, str] = {
    "10367": "Gżira United", "1083": "Birkirkara", "1084": "Valletta", "13279": "Mqabba", "14764": "Qormi",
    "175": "Sliema Wanderers", "2012": "Hibernians", "2013": "Marsaxlokk", "2014": "Pietà Hotspurs", "2015": "Floriana",
    "2016": "Balzan", "2017": "Msida Saint-Joseph", "2018": "Hamrun Spartans", "21244": "Tarxien Rainbows",
    "28275": "Mosta", "28568": "Naxxar Lions", "32140": "Dingli Swallows", "32141": "Vittoriosa Stars",
    "32429": "Gudja United", "32435": "Lija Athletic", "32493": "Melita", "32502": "Pembroke Athleta",
    "32505": "St. Lucia", "32507": "Senglea Athletic", "32510": "St. Andrews", "32513": "Żejtun Corinthians",
    "32517": "Żebbuġ Rangers", "32529": "Żabbar St. Patrick", "5771": "Rabat Ajax", "89152": "Sirens",
}

# nome normalizado (o da RSSSF e o do ogol sem código) -> chave
PADROES: list[tuple[str, str]] = [
    (r"^komr", "King's Own Malta Regiment"),
    (r"^(fc )?la valletta$|^valletta( fc| united| city| st pauls)?$", "Valletta"),
    (r"^hamrun( s| spartans| united)?( fc)?$", "Hamrun Spartans"),
    (r"^sliema( w| wanderers| athletics?| amateurs)?( fc)?$", "Sliema Wanderers"),   # ("Sliema": o Wanderers)
    (r"^sliema r(angers)?$", "Sliema Rangers"),
    (r"^sliema h(otspurs)?$", "Sliema Hotspurs"),
    (r"^(melita )?vittoriosa( melita| rovers| stars| s)?$", "Vittoriosa Stars"),
    (r"^msida( rangers| rovers| st joseph s?| sj| saint joseph| st josephs)?( fc)?$", "Msida Saint-Joseph"),
    (r"^hibernians( pawla| fc)?$|^paola rovers$|^hibs$", "Hibernians"),
    (r"^senglea( shamrocks| athletics?| a)?$", "Senglea Athletic"),
    (r"^(zabbar )?(st|saint) patrick( fc)?$|^zabbar( sp| s p)?$", "Żabbar St. Patrick"),
    (r"^balzan( youths| y)?( fc)?$", "Balzan"),
    (r"^birki?kara( luxol| fc)?$|^fc birkirkara$", "Birkirkara"),   # ("Birkikara": a grafia da RSSSF em 2001/02)
    (r"^(luxol )?st andrews?( luxol| luqa)?$|^st andrews?$", "St. Andrews"),
    (r"^(old |qormi )?st ?georges?( fc)?$|^st george s$", "St. George's"),
    (r"^(curmi|qormi) united$", "Qormi United"),
    (r"^qormi( fc)?$", "Qormi"),
    (r"^cottonera( fc| united)?$", "Cottonera"),
    (r"^(xewkija )?tigers$", "Xewkija Tigers"),
    (r"^mqabba( hajduks)?$", "Mqabba"),
    (r"^xghajra( tornadoes| tornados| t)?$", "Xgħajra Tornados"),
    (r"^lija( athletics?| a)?$", "Lija Athletic"),
    (r"^gozo( fc)?$", "Gozo"),
    (r"^pieta( hotspurs| h)?( fc)?$", "Pietà Hotspurs"),
    (r"^naxxar( lions| l)?( fc)?$", "Naxxar Lions"),
    (r"^rabat( ajax| a)?( fc)?$", "Rabat Ajax"),
    (r"^zurrieq( fc)?$|^fc zurrieq$", "Żurrieq"),
    (r"^zebbug( rangers| r)?( fc)?$", "Żebbuġ Rangers"),
    (r"^zejtun( corinthians)?$", "Żejtun Corinthians"),
    (r"^tarxien( rainbows| r)?( fc)?$", "Tarxien Rainbows"),
    (r"^gzira( united| u)?( fc)?$", "Gżira United"),
    (r"^ghaxaq( fc)?$", "Għaxaq"),
    (r"^mellieha( fc| sc)?$", "Mellieħa"),
    (r"^marsa( united| fc)?$", "Marsa"),
    (r"^marsaxlokk( fc)?$", "Marsaxlokk"),
    (r"^floriana( fc)?$|^fc floriana$", "Floriana"),
    (r"^floriana liberty$", "Floriana Liberty"),
    (r"^mosta( fc)?$", "Mosta"),
    (r"^melita( fc)?$", "Melita"),
    (r"^(santa|sta|st) lucia( fc)?$", "St. Lucia"),
    (r"^sirens( fc)?$", "Sirens"),
    (r"^gudja( united| u)?( fc)?$", "Gudja United"),
    (r"^pembroke( athleta)?( fc)?$", "Pembroke Athleta"),
    (r"^dingli( swallows| s)?( fc)?$", "Dingli Swallows"),
    (r"^(malta )?police$", "Malta Police"),
    (r"^malta university$|^university$", "Malta University"),
    (r"^paola united$", "Paola United"),
    (r"^valletta rovers$", "Valletta Rovers"),
]

# (sem refundados que o ogol junte num código)
FAMILIAS: list[list[str]] = []


def por_temporada(c: str | None, t: str | None) -> str | None:
    return c


def _normal(s: str) -> str:
    s = (s or "").replace("ħ", "h").replace("Ħ", "H").replace("`", "")
    s = re.sub(r"['’ʼ\"]", "", s).replace(".", " ")   # ("St.George's" = "St George s")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_INDICE.update({_normal(a): c for a, c in LINKS.items() if _normal(a) not in _INDICE})
for _c, _ns in NOMES_EPOCA.items():
    for _n in _ns:
        _INDICE.setdefault(_normal(_n), _c)
_PADROES = [(re.compile(p), c) for p, c in PADROES]


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip()
    return LINKS.get(a, a if a in CLUBES else None)


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    c = None
    for x in (n, re.sub(r"^(?:fc|sc)\s+|\s+(?:fc|sc)$", "", n)):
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
