"""Cadastro dos clubes eslovacos (svk-1).

Chave: o nome de exibição no painel, o nome do artigo da Wikipédia sem a sigla (FC, FK, MFK, MŠK, ŠK, AS) quando ela
não serve para separar clubes ("Slovan Bratislava", "Žilina", "Spartak Trnava"); os dois Košice ficam "VSS Košice" (o
antigo 1. FC Košice, campeão em 1996/97 e 1997/98) e "FC Košice" (o de 2018).

Identidade (Guilherme, 22/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 22/12/2026): Petržalka = Artmedia; Trenčín = Ozeta Dukla Trenčín; Dubnica = ZTS Dubnica;
Podbrezová com o "FO ŽP Šport Podbrezová"; Humenné = Chemlon; Bardejov = BSC JAS.

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave).
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "Tatran Prešov": ["Prešov", "SVK"], "AS Trenčín": ["Trenčín", "SVK"], "Baník Prievidza": ["Prievidza", "SVK"],
    "DAC Dunajská Streda": ["Dunajská Streda", "SVK"], "FC Košice": ["Košice", "SVK"],
    "Lokomotíva Košice": ["Košice", "SVK"], "Nitra": ["Nitra", "SVK"], "Petržalka": ["Bratislava", "SVK"],
    "Senec": ["Senec", "SVK"], "Spartak Trnava": ["Trnava", "SVK"], "VSS Košice": ["Košice", "SVK"],
    "ViOn Zlaté Moravce": ["Zlaté Moravce", "SVK"], "Inter Bratislava": ["Bratislava", "SVK"], "Pohronie": ["Žiar nad Hronom", "SVK"],
    "Senica": ["Senica", "SVK"], "Slovan Duslo Šaľa": ["Šaľa", "SVK"], "Spartak Dubnica": ["Dubnica nad Váhom", "SVK"],
    "Železiarne Podbrezová": ["Podbrezová", "SVK"], "KFC Komárno": ["Komárno", "SVK"],
    "Dukla Banská Bystrica": ["Banská Bystrica", "SVK"], "Ružomberok": ["Ružomberok", "SVK"], "Skalica": ["Skalica", "SVK"],
    "Tatran Liptovský Mikuláš": ["Liptovský Mikuláš", "SVK"], "Zemplín Michalovce": ["Michalovce", "SVK"],
    "Púchov": ["Púchov", "SVK"], "Rimavská Sobota": ["Rimavská Sobota", "SVK"], "Žilina": ["Žilina", "SVK"],
    "Partizán Bardejov": ["Bardejov", "SVK"], "Spartak Myjava": ["Myjava", "SVK"], "Eldus Močenok": ["Močenok", "SVK"],
    "Futura Humenné": ["Humenné", "SVK"], "Slovan Bratislava": ["Bratislava", "SVK"], "Sereď": ["Sereď", "SVK"],
}

# alvo do link da Wikipédia (como está nas tabelas das temporadas) -> chave
LINKS = {
    "1. FC Tatran Prešov": "Tatran Prešov", "AS Trenčín": "AS Trenčín", "FK AS Trenčín": "AS Trenčín",
    "FC Baník Prievidza": "Baník Prievidza", "FC DAC 1904 Dunajská Streda": "DAC Dunajská Streda",
    "FC Košice (2018)": "FC Košice", "FC Košice": "FC Košice", "FC Lokomotíva Košice": "Lokomotíva Košice", "FC Nitra": "Nitra",
    "FC Petržalka": "Petržalka", "MFK Petržalka": "Petržalka", "FC Senec": "Senec", "FC Spartak Trnava": "Spartak Trnava",
    "FC VSS Košice": "VSS Košice", "MFK Košice": "VSS Košice", "FC ViOn Zlaté Moravce": "ViOn Zlaté Moravce",
    "FK Inter Bratislava": "Inter Bratislava", "FK Pohronie": "Pohronie", "FK Senica": "Senica",
    "FK Slovan Duslo Šaľa": "Slovan Duslo Šaľa", "FK Dubnica": "Spartak Dubnica", "MFK Dubnica": "Spartak Dubnica",
    "FK Spartak Dubnica nad Váhom": "Spartak Dubnica", "FK Železiarne Podbrezová": "Železiarne Podbrezová",
    "FO ŽP Šport Podbrezová": "Železiarne Podbrezová", "KFC Komárno": "KFC Komárno",
    "FK Dukla Banská Bystrica": "Dukla Banská Bystrica", "MFK Dukla Banská Bystrica": "Dukla Banská Bystrica",
    "MFK Ružomberok": "Ružomberok", "MFK Skalica": "Skalica", "MFK Tatran Liptovský Mikuláš": "Tatran Liptovský Mikuláš",
    "MFK Zemplín Michalovce": "Zemplín Michalovce", "MŠK Púchov": "Púchov", "MŠK Rimavská Sobota": "Rimavská Sobota",
    "MŠK Žilina": "Žilina", "Partizán Bardejov": "Partizán Bardejov", "Spartak Myjava": "Spartak Myjava",
    "ŠK Eldus Močenok": "Eldus Močenok", "ŠK Futura Humenné": "Futura Humenné", "ŠK Slovan Bratislava": "Slovan Bratislava",
    "ŠKF Sereď": "Sereď",
}

# código do ogol -> chave (preenchido pelos calendários; desde 2002/03)
OGOL: dict[str, str] = {
    "1879": "AS Trenčín", "1876": "Dukla Banská Bystrica", "10803": "DAC Dunajská Streda", "5883": "Nitra", "3876": "Senec",
    "7839": "VSS Košice", "1881": "Spartak Dubnica", "230267": "FC Košice", "1053": "Púchov", "83604": "Pohronie",
    "8868": "Slovan Duslo Šaľa", "30751": "Senica", "1880": "Inter Bratislava", "77361": "KFC Komárno", "1052": "Petržalka",
    "89806": "Skalica", "77314": "Tatran Liptovský Mikuláš", "153": "Žilina", "8870": "Eldus Močenok",
    "21053": "Železiarne Podbrezová", "4292": "Rimavská Sobota", "1877": "Ružomberok", "89791": "Sereď",
    "slovan-bratislava": "Slovan Bratislava", "72773": "Spartak Myjava", "spartak-trnava": "Spartak Trnava",
    "9450": "Tatran Prešov", "39625": "Zemplín Michalovce", "8869": "ViOn Zlaté Moravce",
}

# nome normalizado -> chave, para a RSSSF e o ogol sem código
PADROES: list[tuple[str, str]] = [
    (r"^(1 ?)?(fc )?(vss |1 ?fc )?kosice$|^1 ?fc kosice|^vss kosice|^mfk kosice", "VSS Košice"),
    (r"^(artmedia|petrzalka|artmedia petrzalka|artmedia bratislava)", "Petržalka"),
    (r"^(ozeta )?(dukla )?trencin|^as trencin", "AS Trenčín"),
    (r"^(zts )?(kerametal )?dubnica", "Spartak Dubnica"),
    (r"^(zp |fo zp )?(sport )?podbrezova|^zeleziarne", "Železiarne Podbrezová"),
    (r"^(chemlon |futura )?humenne", "Futura Humenné"),
    (r"^(bsc )?(jas )?bardejov|^partizan bardejov", "Partizán Bardejov"),
    (r"^(petrimex |banik )?prievidza", "Baník Prievidza"),
    (r"^(koba )?senec", "Senec"),
    (r"^(vion )?zlate moravce|^vion", "ViOn Zlaté Moravce"),
    (r"^(matador )?puchov", "Púchov"),
    (r"^(msk |mfk )?zilina", "Žilina"),
    (r"^(sk )?slovan bratislava|^slovan$", "Slovan Bratislava"),
    (r"^(fc )?(dac )?dunajska streda|^dac", "DAC Dunajská Streda"),
    (r"^(1 fc )?(tatran )?presov", "Tatran Prešov"),
    (r"^(mfk )?(dukla )?banska bystrica", "Dukla Banská Bystrica"),
    (r"^(fc )?spartak trnava|^trnava", "Spartak Trnava"),
    (r"^(mfk )?ruzomberok", "Ružomberok"),
    (r"^(zemplin )?michalovce", "Zemplín Michalovce"),
    (r"^(spartak )?myjava", "Spartak Myjava"),
    (r"^(ask )?inter( bratislava)?$", "Inter Bratislava"),
    (r"^(lokomotiva )kosice", "Lokomotíva Košice"),
    (r"^(fc )?nitra", "Nitra"),
]

FAMILIAS: list[list[str]] = []


def por_temporada(c: str | None, t: str | None) -> str | None:
    """O nome "Košice" sem mais nada: o VSS Košice até 2014/15, o FC Košice (o de 2018) depois."""
    if c in ("VSS Košice", "FC Košice") and t:
        return "VSS Košice" if int(str(t)[:4]) <= 2015 else "FC Košice"
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ.]", "", s or "")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_PADROES = [(re.compile(p), c) for p, c in PADROES]


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip()
    return LINKS.get(a, a if a in CLUBES else None)


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    c = None
    for x in (n, re.sub(r"^(?:fc|fk|mfk|msk|sk|skf|as|kfc|ask)\s+", "", n)):
        c = c or _INDICE.get(x) or next((y for p, y in _PADROES if p.search(x)), None)
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return por_temporada(OGOL.get(str(codigo)), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
