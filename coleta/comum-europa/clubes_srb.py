"""Cadastro dos clubes sérvios (srb-1).

Chave: o nome de exibição no painel, o nome do artigo da Wikipédia sem a sigla (FK, OFK) e sem o ano dos refundados
("Partizan", "Vojvodina", "Red Star Belgrade"; "Borac Čačak", artigo FK Borac 1926; "Smederevo", artigo FK Smederevo
1924, o Sartid de antes de 2005; "Radnički Kragujevac", artigo FK Radnički 1923; "Mladost Apatin", artigo OFK Mladost
APA). O OFK Beograd fica com a sigla (o nome do clube). País: o de hoje (SRB; MNE para os montenegrinos, que jogaram até
2005/06; BIH para o Borac Banja Luka de 1992/93; KVX para o Priština, hoje na liga do Kosovo).

Identidade (Guilherme, 22/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 22/12/2026): o Sartid com o Smederevo; o Spartak Zlatibor Voda com o Spartak Subotica; o
FK Zlatibor com o Zlatibor Čajetina; o Mladi Radnik com o Mladi Radnik 1926. O Železnik (fundido com o Voždovac em 2005)
e o Voždovac, artigos diferentes, ficam separados.

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "Crvena
zvezda", "C. zvezda", "Radnički N", "Hajduk K").
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "BSK Borča": ["Belgrado", "SRB"], "Banat Zrenjanin": ["Zrenjanin", "SRB"], "Bačka": ["Bačka Palanka", "SRB"],
    "Bečej": ["Bečej", "SRB"], "Bežanija": ["Belgrado", "SRB"], "Borac Banja Luka": ["Banja Luka", "BIH"],
    "Borac Čačak": ["Čačak", "SRB"], "Budućnost Banatski Dvor": ["Banatski Dvor", "SRB"],
    "Budućnost Podgorica": ["Podgorica", "MNE"], "Budućnost Valjevo": ["Valjevo", "SRB"],
    "Dinamo Vranje": ["Vranje", "SRB"], "Donji Srem": ["Pećinci", "SRB"], "Hajduk Beograd": ["Belgrado", "SRB"],
    "Hajduk Kula": ["Kula", "SRB"], "IMT": ["Belgrado", "SRB"], "Inđija": ["Inđija", "SRB"],
    "Jagodina": ["Jagodina", "SRB"], "Jastrebac Niš": ["Niš", "SRB"], "Javor Ivanjica": ["Ivanjica", "SRB"],
    "Jedinstvo Bijelo Polje": ["Bijelo Polje", "MNE"], "Jedinstvo Ub": ["Ub", "SRB"], "Kikinda": ["Kikinda", "SRB"],
    "Kolubara": ["Lazarevac", "SRB"], "Kom": ["Podgorica", "MNE"], "Loznica": ["Loznica", "SRB"],
    "Mačva Šabac": ["Šabac", "SRB"], "Metalac Gornji Milanovac": ["Gornji Milanovac", "SRB"],
    "Milicionar": ["Belgrado", "SRB"], "Mladi Radnik": ["Požarevac", "SRB"], "Mladost Apatin": ["Apatin", "SRB"],
    "Mladost Bački Jarak": ["Bački Jarak", "SRB"], "Mladost Lučani": ["Lučani", "SRB"],
    "Mladost Novi Sad": ["Novi Sad", "SRB"], "Mogren": ["Budva", "MNE"], "Napredak Kruševac": ["Kruševac", "SRB"],
    "Novi Pazar": ["Novi Pazar", "SRB"], "OFK Beograd": ["Belgrado", "SRB"], "Obilić": ["Belgrado", "SRB"],
    "Partizan": ["Belgrado", "SRB"], "Priština": ["Pristina", "KVX"], "Proleter Novi Sad": ["Novi Sad", "SRB"],
    "Proleter Zrenjanin": ["Zrenjanin", "SRB"], "Rad": ["Belgrado", "SRB"], "Radnik Surdulica": ["Surdulica", "SRB"],
    "Radnički Beograd": ["Belgrado", "SRB"], "Radnički Kragujevac": ["Kragujevac", "SRB"],
    "Radnički Niš": ["Niš", "SRB"], "Radnički Obrenovac": ["Obrenovac", "SRB"],
    "Red Star Belgrade": ["Belgrado", "SRB"], "Rudar Pljevlja": ["Pljevlja", "MNE"],
    "Sloboda Užice": ["Užice", "SRB"], "Smederevo": ["Smederevo", "SRB"], "Spartak Subotica": ["Subotica", "SRB"],
    "Sutjeska Nikšić": ["Nikšić", "MNE"], "TSC": ["Bačka Topola", "SRB"], "Tekstilac Odžaci": ["Odžaci", "SRB"],
    "Vojvodina": ["Novi Sad", "SRB"], "Voždovac": ["Belgrado", "SRB"], "Zemun": ["Belgrado", "SRB"],
    "Zeta": ["Golubovci", "MNE"], "Zlatibor Čajetina": ["Čajetina", "SRB"], "Zvezdara": ["Belgrado", "SRB"],
    "Čukarički": ["Belgrado", "SRB"], "Železnik": ["Belgrado", "SRB"], "Železničar Pančevo": ["Pančevo", "SRB"],
}

# alvo do link da Wikipédia (como está nas tabelas e nos confrontos das temporadas) -> chave
LINKS = {
    "FK Banat Zrenjanin": "Banat Zrenjanin", "FK Bečej": "Bečej", "FK Bežanija": "Bežanija",
    "FK Borac Banja Luka": "Borac Banja Luka", "FK Borac Čačak": "Borac Čačak",
    "FK Budućnost Banatski Dvor": "Budućnost Banatski Dvor", "FK Budućnost Podgorica": "Budućnost Podgorica",
    "FK Budućnost Valjevo": "Budućnost Valjevo", "FK Dinamo Vranje": "Dinamo Vranje", "FK Donji Srem": "Donji Srem",
    "FK Hajduk Beograd": "Hajduk Beograd", "FK Hajduk Kula": "Hajduk Kula", "FK IMT": "IMT", "FK Inđija": "Inđija",
    "FK Jagodina": "Jagodina", "FK Jastrebac Niš": "Jastrebac Niš", "FK Javor Ivanjica": "Javor Ivanjica",
    "FK Jedinstvo Bijelo Polje": "Jedinstvo Bijelo Polje", "FK Jedinstvo Ub": "Jedinstvo Ub",
    "FK Kolubara": "Kolubara", "FK Kom": "Kom", "FK Loznica": "Loznica", "FK Mačva Šabac": "Mačva Šabac",
    "FK Metalac Gornji Milanovac": "Metalac Gornji Milanovac", "FK Milicionar": "Milicionar",
    "FK Mladi Radnik": "Mladi Radnik", "FK Mladi radnik": "Mladi Radnik", "FK Mladost Apatin": "Mladost Apatin",
    "FK Mladost Bački Jarak": "Mladost Bački Jarak", "FK Mladost Lučani": "Mladost Lučani",
    "FK Mladost Novi Sad": "Mladost Novi Sad", "FK Mogren": "Mogren", "FK Napredak Kruševac": "Napredak Kruševac",
    "FK Novi Pazar": "Novi Pazar", "FK Obilić": "Obilić", "FK Partizan": "Partizan", "FK Priština": "Priština",
    "FK Proleter Novi Sad": "Proleter Novi Sad", "FK Proleter Zrenjanin": "Proleter Zrenjanin", "FK Rad": "Rad",
    "FK Radnik Surdulica": "Radnik Surdulica", "FK Radnički 1923": "Radnički Kragujevac",
    "FK Radnički Beograd": "Radnički Beograd", "FK Radnički Niš": "Radnički Niš",
    "FK Radnički Obrenovac": "Radnički Obrenovac", "FK Rudar Pljevlja": "Rudar Pljevlja",
    "FK Sloboda Užice": "Sloboda Užice", "FK Smederevo": "Smederevo", "FK Spartak Subotica": "Spartak Subotica",
    "FK Spartak Zlatibor Voda": "Spartak Subotica", "FK Sutjeska Nikšić": "Sutjeska Nikšić", "FK TSC": "TSC",
    "FK Tekstilac Odžaci": "Tekstilac Odžaci", "FK Vojvodina": "Vojvodina", "FK Voždovac": "Voždovac",
    "FK Zemun": "Zemun", "FK Zeta": "Zeta", "FK Zlatibor": "Zlatibor Čajetina",
    "FK Zlatibor Čajetina": "Zlatibor Čajetina", "FK Zvezdara": "Zvezdara", "FK Čukarički": "Čukarički",
    "FK Železnik": "Železnik", "FK Železničar Pančevo": "Železničar Pančevo", "OFK Bačka": "Bačka",
    "OFK Kikinda": "Kikinda",
}

# código do ogol -> chave (preenchido pelos calendários; desde 1999/00)
OGOL: dict[str, str] = {
    "13521": "BSK Borča", "58862": "Bačka", "2119": "Budućnost Banatski Dvor", "crvena-zvezda": "Red Star Belgrade",
    "cukaricki": "Čukarički", "42040": "Dinamo Vranje", "63396": "Donji Srem", "5925": "Banat Zrenjanin",
    "7886": "Bežanija", "2124": "Borac Čačak", "4825": "Budućnost Podgorica", "42181": "Inđija", "14317": "Jagodina",
    "5927": "Javor Ivanjica", "18708": "Kolubara", "13522": "Metalac Gornji Milanovac", "30203": "Milicionar",
    "292504": "Mladi Radnik", "8803": "Mogren", "2127": "Napredak Kruševac", "fk-novi-pazar": "Novi Pazar",
    "2118": "Obilić", "1022": "Smederevo", "2122": "Sutjeska Nikšić", "56890": "Tekstilac Odžaci",
    "2123": "Vojvodina", "2116": "Voždovac", "60273": "Železnik", "2121": "Zemun", "2120": "Zeta",
    "66427": "Zlatibor Čajetina", "1098": "Hajduk Beograd", "4826": "Hajduk Kula", "60497": "IMT",
    "5926": "Jedinstvo Bijelo Polje", "27595": "Jedinstvo Ub", "2126": "Kom", "24207": "Mačva Šabac",
    "7888": "Mladost Apatin", "9593": "Mladost Lučani", "263246": "Mladost Novi Sad", "2117": "OFK Beograd",
    "partizan": "Partizan", "30167": "Proleter Novi Sad", "30166": "Proleter Zrenjanin", "5577": "Rad",
    "4290": "Radnički Kragujevac", "8918": "Radnički Niš", "2125": "Radnički Obrenovac", "72962": "Radnik Surdulica",
    "4178": "Radnički Beograd", "43846": "Sloboda Užice", "31344": "Spartak Subotica", "45360": "TSC",
    "268740": "Železničar Pančevo",
}

# nome normalizado (o da RSSSF: "crvena zvezda", "radnicki n") -> chave, para a RSSSF e o ogol sem código
PADROES: list[tuple[str, str]] = [
    (r"^(fk )?crvena zvezda|^c zvezda|^red star", "Red Star Belgrade"),
    (r"^sartid", "Smederevo"),
    (r"^radnicki n(is)?$", "Radnički Niš"),
    (r"^radnicki (b|beograd|novi beograd)$", "Radnički Beograd"),
    (r"^radnicki (k|kragujevac|1923)$", "Radnički Kragujevac"),
    (r"^radnicki (o|obrenovac)$", "Radnički Obrenovac"),
    (r"^hajduk k(ula)?$", "Hajduk Kula"),
    (r"^hajduk (b|beograd)$", "Hajduk Beograd"),
    (r"^spartak( subotica| zlatibor voda| zk| zlatibor)?$", "Spartak Subotica"),
    (r"^borac( cacak)?$", "Borac Čačak"),
    (r"^buducnost( podgorica| p)?$", "Budućnost Podgorica"),
    (r"^buducnost (dvor|banatski dvor|bd)$", "Budućnost Banatski Dvor"),
    (r"^buducnost (valjevo|v)$", "Budućnost Valjevo"),
    (r"^proleter( zrenjanin| z)?$", "Proleter Zrenjanin"),
    (r"^proleter (novi sad|ns)$", "Proleter Novi Sad"),
    (r"^mladost( lucani| l)?$", "Mladost Lučani"),
    (r"^mladost (apatin|apa|a)$", "Mladost Apatin"),
    (r"^mladost (gat|novi sad)$", "Mladost Novi Sad"),
    (r"^mladost (backi jarak|bj)$", "Mladost Bački Jarak"),
    (r"^jedinstvo (bijelo polje|bp)$", "Jedinstvo Bijelo Polje"),
    (r"^ofk beograd|^ofk$", "OFK Beograd"),
    (r"^(ofk )?backa( backa palanka)?$", "Bačka"),
    (r"^(ofk )?kikinda$", "Kikinda"),
    (r"^javor( ivanjica| matis)?$", "Javor Ivanjica"),
    (r"^metalac( gornji milanovac| g ?m)?$", "Metalac Gornji Milanovac"),
    (r"^radnik( surdulica)?$", "Radnik Surdulica"),
    (r"^napredak( krusevac)?$", "Napredak Kruševac"),
    (r"^sloboda( uzice| point sevojno| sevojno)?$", "Sloboda Užice"),
    (r"^zeleznicar( pancevo)?$", "Železničar Pančevo"),
    (r"^zlatibor", "Zlatibor Čajetina"),
    (r"^sutjeska", "Sutjeska Nikšić"),
    (r"^rudar", "Rudar Pljevlja"),
    (r"^macva", "Mačva Šabac"),
    (r"^tsc|backa topola", "TSC"),
    (r"^imt", "IMT"),
]

# (sem refundados que o ogol junte num código)
FAMILIAS: list[list[str]] = []


def por_temporada(c: str | None, t: str | None) -> str | None:
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ.]", "", s or "")
    s = s.replace("đ", "dj").replace("Đ", "Dj")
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
    for x in (n, re.sub(r"^(?:fk|ofk|fc|sfk)\s+", "", n)):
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
