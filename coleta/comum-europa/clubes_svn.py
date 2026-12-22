"""Cadastro dos clubes eslovenos (svn-1).

Chave: o nome de exibição no painel, o nome do artigo da Wikipédia sem a sigla (NK, ND, FC) quando ela não serve para
separar clubes refundados ("Maribor", "Celje", "Koper"); os refundados mantêm o que os separa: "Olimpija Ljubljana (1945)"
(dissolvido em 2005) e "Olimpija Ljubljana" (o antigo Bežigrad, desde 2005); "NK Mura", "ND Mura 05" e "NŠ Mura"; "NK
Primorje" (até 2011) e "ND Primorje"; "Nafta Lendava" e "Nafta 1903".

Identidade (Guilherme, 22/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 22/12/2026). O Maribor e o "Branik" dos anos 1990 e 2000 são um clube só (o mesmo
artigo; RSSSF: "temporarily known as Branik (Maribor)").

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "Olimpija
(old)" e "Olimpija (new)", "HIT Gorica", "Publikum Celje").
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "Koper": ["Koper", "SVN"], "ND Gorica": ["Nova Gorica", "SVN"], "ND Mura 05": ["Murska Sobota", "SVN"],
    "ND Primorje": ["Ajdovščina", "SVN"], "Slovan": ["Ljubljana", "SVN"], "Aluminij": ["Kidričevo", "SVN"],
    "Ankaran": ["Ankaran", "SVN"], "Bela Krajina": ["Črnomelj", "SVN"], "Beltinci": ["Beltinci", "SVN"],
    "Bravo": ["Ljubljana", "SVN"], "Celje": ["Celje", "SVN"], "Dekani": ["Dekani", "SVN"], "Domžale": ["Domžale", "SVN"],
    "Drava Ptuj": ["Ptuj", "SVN"], "Dravograd": ["Dravograd", "SVN"], "IB 1975 Ljubljana": ["Ljubljana", "SVN"],
    "Ivančna Gorica": ["Ivančna Gorica", "SVN"], "Izola": ["Izola", "SVN"], "Jezero Medvode": ["Medvode", "SVN"],
    "Korotan Prevalje": ["Prevalje", "SVN"], "Kočevje": ["Kočevje", "SVN"], "Krka": ["Novo Mesto", "SVN"],
    "Krško": ["Krško", "SVN"], "Ljubljana": ["Ljubljana", "SVN"], "Maribor": ["Maribor", "SVN"],
    "NK Mura": ["Murska Sobota", "SVN"], "Nafta 1903": ["Lendava", "SVN"], "Nafta Lendava": ["Lendava", "SVN"],
    "Naklo": ["Naklo", "SVN"], "Olimpija Ljubljana": ["Ljubljana", "SVN"], "Olimpija Ljubljana (1945)": ["Ljubljana", "SVN"],
    "Pohorje": ["Ruše", "SVN"], "NK Primorje": ["Ajdovščina", "SVN"], "Radomlje": ["Radomlje", "SVN"],
    "Rogaška": ["Rogaška Slatina", "SVN"], "Rudar Trbovlje": ["Trbovlje", "SVN"], "Rudar Velenje": ["Velenje", "SVN"],
    "Slavija Vevče": ["Ljubljana", "SVN"], "Steklar": ["Rogaška Slatina", "SVN"], "Svoboda Ljubljana": ["Ljubljana", "SVN"],
    "Tabor Sežana": ["Sežana", "SVN"], "Triglav Kranj": ["Kranj", "SVN"], "Zagorje": ["Zagorje ob Savi", "SVN"],
    "Zavrč": ["Zavrč", "SVN"], "Šmartno ob Paki": ["Šmartno ob Paki", "SVN"],
    "Železničar Maribor": ["Maribor", "SVN"], "NŠ Mura": ["Murska Sobota", "SVN"],
    "Brinje Grosuplje": ["Grosuplje", "SVN"],
}

# alvo do link da Wikipédia (como está nas tabelas das temporadas) -> chave
LINKS = {
    "FC Koper": "Koper", "NK Koper": "Koper", "ND Gorica": "ND Gorica", "ND Mura 05": "ND Mura 05", "ND Primorje": "ND Primorje",
    "ND Slovan": "Slovan", "NK Dekani": "Dekani", "NK Drava Ptuj (1933)": "Drava Ptuj", "NK IB 1975 Ljubljana": "IB 1975 Ljubljana",
    "NK Korotan Prevalje": "Korotan Prevalje", "NK Korotan Prevalje (1933)": "Korotan Prevalje", "NK Krško": "Krško",
    "NK Krško Posavje": "Krško", "NK Mura": "NK Mura", "NK Olimpija Ljubljana (2005)": "Olimpija Ljubljana",
    "NK Olimpija Ljubljana": "Olimpija Ljubljana", "NK Olimpija Ljubljana (1945–2005)": "Olimpija Ljubljana (1945)",
    "NK Olimpija Ljubljana (1945)": "Olimpija Ljubljana (1945)", "NK Primorje": "NK Primorje", "NŠ Mura": "NŠ Mura",
}
for _c in CLUBES:   # o artigo de cada clube: "NK Celje", "NK Rudar Velenje"...
    LINKS.setdefault(f"NK {_c}", _c)

# código do ogol -> chave (preenchido pelos calendários)
OGOL: dict[str, str] = {
    "100103": "Ankaran", "4822": "Bela Krajina", "10801": "Izola", "58670": "Izola", "111981": "Brinje Grosuplje",
    "1888": "Domžale", "1889": "Dravograd", "1884": "Koper", "9676": "Ivančna Gorica", "73470": "Dekani",
    "100174": "Jezero Medvode", "100181": "Kočevje", "31282": "Korotan Prevalje", "77390": "Krka", "170": "Maribor",
    "1883": "ND Gorica", "30706": "ND Mura 05", "238848": "ND Primorje", "59069": "Slovan", "30705": "Aluminij",
    "336777": "Beltinci", "71667": "Bravo", "1055": "Celje", "1891": "Drava Ptuj", "7878": "IB 1975 Ljubljana",
    "25610": "Krško", "25920": "Ljubljana", "1886": "NK Mura", "5923": "Nafta Lendava", "1054": "Olimpija Ljubljana (1945)",
    "214169": "Pohorje", "1885": "NK Primorje", "61597": "Radomlje", "336942": "Slavija Vevče", "336969": "Steklar",
    "40674": "Svoboda Ljubljana", "57950": "Tabor Sežana", "77315": "Zavrč",
    # o ogol junta os Mura num código e os Olimpija noutro: a regra da temporada separa (por_temporada)
    "ns-mura": "NŠ Mura", "1890": "Olimpija Ljubljana",
    "228769": "Nafta 1903", "86227": "Naklo", "105474": "Rogaška", "5924": "Rudar Velenje", "84202": "Rudar Trbovlje",
    "30313": "Triglav Kranj", "4823": "Zagorje", "336970": "Železničar Maribor", "1887": "Šmartno ob Paki",
}

# nome normalizado -> chave, para a RSSSF e o ogol sem código
PADROES: list[tuple[str, str]] = [
    (r"^olimpija( ljubljana)? \(?old\)?|^olimpija \(1945", "Olimpija Ljubljana (1945)"),
    (r"^olimpija( ljubljana)? \(?new\)?|^olimpija bezigrad|^bezigrad", "Olimpija Ljubljana"),
    (r"^(branik )?maribor|^branik", "Maribor"),
    (r"^(hit |nd )?gorica|^nova gorica", "ND Gorica"),
    (r"^(publikum |cm )?celje", "Celje"),
    (r"^(luka )?koper", "Koper"),
    (r"^ns mura|^mura 05", "NŠ Mura"),
    (r"^(slovan( mavrica)?)( ljubljana)?$", "Slovan"),
    (r"^(rudar )?velenje|^rudar$", "Rudar Velenje"),
    (r"^(interblock|ib)( 1975)?( ljubljana)?$", "IB 1975 Ljubljana"),
    (r"^(livar|ivancna gorica)", "Ivančna Gorica"),
    (r"^(jadran )?dekani", "Dekani"),
    (r"^(set |slavija )?vevce", "Slavija Vevče"),
    (r"^(zeleznicar )?ljubljana$|^zeleznicar ljubljana", "Ljubljana"),
    (r"^(drava )?ptuj", "Drava Ptuj"),
    (r"^(krsko|posavje)", "Krško"),
    (r"^(smartno|smartno ob paki)", "Šmartno ob Paki"),
    (r"^(tabor )?sezana", "Tabor Sežana"),
    (r"^(triglav )?kranj|^triglav", "Triglav Kranj"),
    (r"^korotan", "Korotan Prevalje"),
    (r"^(aluminij|kidricevo)", "Aluminij"),
    (r"^radomlje", "Radomlje"),
    (r"^bravo", "Bravo"),
]

FAMILIAS: list[list[str]] = []


def por_temporada(c: str | None, t: str | None) -> str | None:
    """Os nomes sem o "velho"/"novo" (Olimpija, Mura, Primorje, Nafta) pela temporada."""
    if c is None or t is None:
        return c
    a = int(str(t)[:4])
    if c in ("Olimpija Ljubljana", "Olimpija Ljubljana (1945)"):
        return "Olimpija Ljubljana (1945)" if a <= 2004 else "Olimpija Ljubljana"
    if c in ("NK Mura", "ND Mura 05", "NŠ Mura"):
        return "NK Mura" if a <= 2004 else "ND Mura 05" if a <= 2012 else "NŠ Mura"
    if c in ("NK Primorje", "ND Primorje"):
        return "NK Primorje" if a <= 2010 else "ND Primorje"
    if c in ("Nafta Lendava", "Nafta 1903"):
        return "Nafta Lendava" if a <= 2011 else "Nafta 1903"
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ]", "", s or "")
    s = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9()]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                   .decode().lower())).strip()
    return s


_INDICE = {_normal(k): k for k in CLUBES}
_PADROES = [(re.compile(p), c) for p, c in PADROES]


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip()
    c = LINKS.get(a, a if a in CLUBES else None)
    # os artigos atuais (Olimpija, Mura, Primorje) não mudam com a temporada: só os nomes sem link
    return c


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    c = None
    for x in (n, re.sub(r"^(?:nk|nd|fc|ns|sd)\s+", "", n)):
        c = c or _INDICE.get(x) or next((y for p, y in _PADROES if p.search(x)), None)
        if c is None and re.match(r"^(mura|primorje|nafta|olimpija)\b", x):
            c = {"mura": "NK Mura", "primorje": "NK Primorje", "nafta": "Nafta Lendava",
                 "olimpija": "Olimpija Ljubljana"}[x.split()[0]]
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    """O código 7878 ("IB 1975 Ljubljana", o Interblock) é o NK Ljubljana em 2004/05 (o ogol troca os dois)."""
    if str(codigo) == "7878" and temporada == "2004/05":
        return "Ljubljana"
    return por_temporada(OGOL.get(str(codigo)), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
