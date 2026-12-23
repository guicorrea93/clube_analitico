"""Cadastro dos clubes armênios (arm-1).

Chave: o nome de exibição no painel, o nome do artigo da Wikipédia sem a sigla (FC, SC) ("Pyunik", "Shirak", "Ararat
Yerevan", "Urartu", artigo FC Urartu, o Banants de antes de 2019; "Kasakh", artigo Kasakh FC). O FC Yerevan fica com a
sigla (o nome do clube é o da cidade). País: ARM para todos; os de Nagorno-Karabakh também, com a observação
(OBSERVACAO), como o escopo aprovado em 22/12/2026.

Identidade (Guilherme, 22/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 22/12/2026): o Banants com o Urartu ("FC Banants" e "FC Banants Yerevan" vão para FC
Urartu); o Tsement e o Araks ("Araks Ararat FC"; "FC Araks", de 2003, vai para ele); o Artsakh de 2018/19 com o Noah
("Artsakh FC" vai para FC Noah); o Zvartnots Echmiadzin de 1992 e 1993 com o BMA-Arai ("FC Zvartnots Echmiadzin" vai para
BMA-Arai Echmiadzin); o Lori Vanadzor com o Lori ("Lori Vanadzor" vai para Lori FC); o Impuls de 1992 a 1994 e o de 2009 a
2013 ("F.C. Impulse" e "Impuls FC Dilijan" vão para Impuls FC); o Gandzasar ("Gandzasar FC" e "Gandzasar Kapan FC" vão
para FC Gandzasar Kapan); o Shirak ("FC Shirak" vai para Shirak SC). O Pyunik: as temporadas de 1992 a 1998 ligam o
Homenetmen e o Pyunik [I] a "FC Pyunik", como as desde 2001 (o Pyunik [II], ex-Armenikum): um clube só, como a federação
(decisão do Guilherme, 22/12/2026); o Kilikia, que é o Pyunik [I] com outro nome desde 1999, fica à parte ("Kilikia FC";
as temporadas de 1992, de 1999 a 2001 e de 2003 a 2010 ligam a ele, e "Kilikia F.C." vai para ele: o Kilikia de 1992 fica
no mesmo clube, pelo link). O Karabakh Stepanakert de 1999 e o Karabakh Yerevan ligam a "Lernayin Artsakh FC": um clube.
"FC Zangezour" (1994) é link vermelho: fica com o Zangezour FC, que as outras temporadas ligam. O FC Van (Charentsavan,
desde 2019) e o Van Yerevan (1992 a 1997) são artigos diferentes.

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "Tsement",
"Gyumri", "Kotaik", "FIMA", "Gharabagh").
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "Akhtamar": ["Sevan", "ARM"], "Alashkert": ["Yerevan", "ARM"], "Aragats Gyumri": ["Gyumri", "ARM"],
    "Arabkir": ["Yerevan", "ARM"], "Araks Ararat": ["Ararat", "ARM"], "Ararat Yerevan": ["Yerevan", "ARM"],
    "Ararat-Armenia": ["Yerevan", "ARM"], "Armavir": ["Armavir", "ARM"], "Aznavour": ["Noyemberyan", "ARM"],
    "BKMA Yerevan": ["Yerevan", "ARM"], "BMA-Arai Echmiadzin": ["Vagharshapat", "ARM"], "Debed": ["Alaverdi", "ARM"],
    "Dinamo Yerevan": ["Yerevan", "ARM"], "Dvin Artashat": ["Artashat", "ARM"],
    "Erebuni-Homenmen": ["Yerevan", "ARM"], "FC Yerevan": ["Yerevan", "ARM"], "Gandzasar Kapan": ["Kapan", "ARM"],
    "Impuls": ["Dilijan", "ARM"], "Kasakh": ["Ashtarak", "ARM"], "Kilikia": ["Yerevan", "ARM"],
    "Kotayk": ["Abovyan", "ARM"], "Lernagorts Kapan": ["Kapan", "ARM"], "Lernayin Artsakh": ["Yerevan", "ARM"],
    "Lori": ["Vanadzor", "ARM"], "Malatia": ["Yerevan", "ARM"], "Mika": ["Yerevan", "ARM"],
    "Nairi": ["Yerevan", "ARM"], "Nig Aparan": ["Aparan", "ARM"], "Noah": ["Yerevan", "ARM"],
    "Noravank": ["Vayk", "ARM"], "Pyunik": ["Yerevan", "ARM"], "Sevan": ["Sevan", "ARM"],
    "Shengavit": ["Yerevan", "ARM"], "Shirak": ["Gyumri", "ARM"], "Spartak Yerevan": ["Yerevan", "ARM"],
    "Ulisses": ["Yerevan", "ARM"], "Urartu": ["Yerevan", "ARM"], "Van": ["Charentsavan", "ARM"],
    "Van Yerevan": ["Yerevan", "ARM"], "West Armenia": ["Yerevan", "ARM"], "Yeghvard": ["Yeghvard", "ARM"],
    "Yerazank": ["Yerevan", "ARM"], "Zangezour": ["Goris", "ARM"], "Zvartnots-AAL": ["Yerevan", "ARM"],
    # (só em 2026/27, fora do escopo: para saber quem caiu em 2025/26; não vão para o pacote)
    "Sardarapat": [None, "ARM"], "Syunik": ["Kapan", "ARM"],
}

# clubes de Nagorno-Karabakh (país ARM, com a observação: escopo aprovado em 22/12/2026)
OBSERVACAO: dict[str, str] = {
    "Lernayin Artsakh": ("clube ligado a Nagorno-Karabakh: como Karabakh Stepanakert, jogou a liga de 1999 (excluído, "
                         "com os resultados anulados); o Karabakh Yerevan, depois Lernayin Artsakh, é o mesmo artigo da "
                         "Wikipédia; país ARM, como o escopo aprovado"),
    "Yerazank": ("clube de Stepanakert (Nagorno-Karabakh), mudado para Yerevan em 1993 por causa da guerra (Wikipédia, "
                 "artigo Yerazank FC); país ARM, como o escopo aprovado"),
}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas) -> chave
LINKS = {
    "Alashkert FC": "Alashkert", "FC Alashkert": "Alashkert", "Aragats FC": "Aragats Gyumri",
    "Aragats Gyumri FC": "Aragats Gyumri", "Araks Ararat FC": "Araks Ararat", "FC Araks": "Araks Ararat",
    "Artsakh FC": "Noah", "FC Noah": "Noah", "Aznavour FC": "Aznavour", "BKMA Yerevan": "BKMA Yerevan",
    "FC BKMA Yerevan": "BKMA Yerevan", "BMA-Arai Echmiadzin": "BMA-Arai Echmiadzin",
    "FC Zvartnots Echmiadzin": "BMA-Arai Echmiadzin", "Debed FC": "Debed", "Erebuni-Homenmen FC": "Erebuni-Homenmen",
    "F.C. Impulse": "Impuls", "Impuls FC": "Impuls", "Impuls FC Dilijan": "Impuls", "FC Akhtamar": "Akhtamar",
    "FC Arabkir": "Arabkir", "Arabkir FC": "Arabkir", "FC Ararat Yerevan": "Ararat Yerevan",
    "FC Ararat-Armenia": "Ararat-Armenia", "FC Armavir (Armenia)": "Armavir", "FC Banants": "Urartu",
    "FC Banants Yerevan": "Urartu", "FC Urartu": "Urartu", "FC Dinamo Yerevan": "Dinamo Yerevan",
    "FC Dvin Artashat": "Dvin Artashat", "FC Gandzasar Kapan": "Gandzasar Kapan", "Gandzasar FC": "Gandzasar Kapan",
    "Gandzasar Kapan FC": "Gandzasar Kapan", "FC Kasagh": "Kasakh", "Kasakh FC": "Kasakh", "FC Kotayk": "Kotayk",
    "FC Lernagorts Kapan": "Lernagorts Kapan", "FC Malatia": "Malatia", "FC Mika": "Mika", "FC Nig Aparan": "Nig Aparan",
    "FC Pyunik": "Pyunik", "FC Shirak": "Shirak", "Shirak SC": "Shirak", "FC Spartak Yerevan": "Spartak Yerevan",
    "Spartak Yerevan FC": "Spartak Yerevan", "FC Van": "Van", "FC Van Yerevan": "Van Yerevan",
    "FC West Armenia": "West Armenia", "FC Yeghvard": "Yeghvard", "FC Yegvard": "Yeghvard", "Yeghvard FC": "Yeghvard",
    "FC Yerevan": "FC Yerevan", "FC Zangezour": "Zangezour", "Zangezour FC": "Zangezour",
    "Kilikia F.C.": "Kilikia", "Kilikia FC": "Kilikia", "Lernayin Artsakh FC": "Lernayin Artsakh", "Lori FC": "Lori",
    "Lori Vanadzor": "Lori", "Nairi SC": "Nairi", "Noravank SC": "Noravank", "Sevan FC": "Sevan",
    "Shengavit FC": "Shengavit", "Ulisses FC": "Ulisses", "Yerazank FC": "Yerazank", "Zvartnots-AAL FC": "Zvartnots-AAL",
}

# código do ogol -> chave (preenchido pelos calendários; desde 2007)
OGOL: dict[str, str] = {
    "1031": "Urartu", "1032": "Shirak", "1753": "Gandzasar Kapan", "214142": "Ararat-Armenia", "217808": "Noah",
    "231783": "Sevan", "245025": "West Armenia", "245027": "Van", "255382": "BKMA Yerevan", "255383": "Noravank",
    "5283": "Ararat Yerevan", "6370": "Lernayin Artsakh", "71487": "Lori", "76889": "FC Yerevan", "77085": "Alashkert",
    "pyunik": "Pyunik", "359055": "Sardarapat", "274709": "Syunik",
}

# nome normalizado (o da RSSSF e o do ogol sem código) -> chave
PADROES: list[tuple[str, str]] = [
    (r"^(hmm|homenetmen|aoss|pyunik)( yerevan)?$", "Pyunik"),
    (r"^(banants|urartu)( kota[iy]?k| kotayq| yerevan| abovyan)?$", "Urartu"),
    (r"^(tsement|cement|araks)( ararat)?$", "Araks Ararat"),
    (r"^(fk |fc )?yerevan$", "FC Yerevan"),
    (r"^(fk |fc )?gyumri$|^shirak[ -]2$|^aragats", "Aragats Gyumri"),
    (r"^shirak( gyumri| giumri| kumajri)?$", "Shirak"),
    (r"^(karabakh|karabagh|gharabagh|lernayin artsakh|l ?artsakh)( yerevan| stepanakert| goris)?$", "Lernayin Artsakh"),
    (r"^(erebuni|homenmen|fima|hom fima|homenmen fima)( homenmen)?( skif)?( yerevan| y)?$", "Erebuni-Homenmen"),
    (r"^(esteghlal )?kota[iy]?k( abovyan| abovian| yerevan)?$", "Kotayk"),
    (r"^mika( ashtarak| astarak| yerevan)?$", "Mika"),
    (r"^(ulisses|ulysses|dinamo 2000|dinamo zenit)( yerevan)?$", "Ulisses"),
    (r"^(gandzasar)( kapan)?$", "Gandzasar Kapan"),
    (r"^(lernagorts|syunik|sjunik|synik|kapan)( ararat)?( kapan)?$|^ararat kapan$", "Lernagorts Kapan"),
    (r"^(zvartnots aal|zvartnots)( yerevan)?$", "Zvartnots-AAL"),
    (r"^(zvartnots|bma arai)( echmiadzin| ejmiatsin)$", "BMA-Arai Echmiadzin"),
    (r"^(kanaz|kanaz yerevan|arabkir)( yerevan)?$", "Arabkir"),
    (r"^(kasakh|kasagh)( ashtarak)?$", "Kasakh"),
    (r"^(zoravan|yeghvard|yegvard)( yegvard| yeghvard)?$", "Yeghvard"),
    (r"^(nairi|nairit)( yerevan)?$", "Nairi"),
    (r"^(nig)( aparan| ararat)?$", "Nig Aparan"),
    (r"^lori( vanadzor)?$", "Lori"),
    (r"^(ararat armenia|avan academy)( yerevan)?$", "Ararat-Armenia"),
    (r"^ararat( yerevan)?$", "Ararat Yerevan"),
    (r"^(alashkert)( martuni| yerevan| fc)?$", "Alashkert"),
    (r"^(artsakh|noah)( yerevan)?$", "Noah"),
    (r"^(araks )?armavir$", "Armavir"),
    (r"^van( yerevan)?$", "Van Yerevan"),
    (r"^(fc )?van( charentsavan)?$", "Van"),
    (r"^(junior )?sevan$", "Sevan"),
    (r"^(bkma|cska)( yerevan)?$", "BKMA Yerevan"),
    (r"^(impuls|impulse)( dilijan| dulijan)?$", "Impuls"),
    (r"^kilikia( yerevan)?$", "Kilikia"),
    (r"^malatia( yerevan)?$", "Malatia"),
    (r"^dvin( artashat)?$", "Dvin Artashat"),
    (r"^(spartak)( yerevan)?$", "Spartak Yerevan"),
    (r"^(dinamo)( yerevan)?$", "Dinamo Yerevan"),
    (r"^(shengavit)( yerevan)?$", "Shengavit"),
    (r"^(zangezour|zangezur|zankezour)( goris)?$", "Zangezour"),
    (r"^(akhtamar)( sevan)?$", "Akhtamar"),
    (r"^(aznavour)( noyemberyan| novemberyan)?$", "Aznavour"),
    (r"^(debed)( alaverdi)?$", "Debed"),
    (r"^(yerazank)( yerevan)?$", "Yerazank"),
    (r"^(west armenia)$", "West Armenia"),
    (r"^(noravank)( vayk)?$", "Noravank"),
]

# (sem refundados que o ogol junte num código)
FAMILIAS: list[list[str]] = []


def por_temporada(c: str | None, t: str | None) -> str | None:
    """O "Van" das fontes sem link: o Van Yerevan até 1997, o FC Van desde 2019."""
    if c in ("Van", "Van Yerevan") and t:
        return "Van Yerevan" if int(t[:4]) < 2000 else "Van"
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ.]", "", s or "")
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
    for x in (n, re.sub(r"^(?:fk|fc|sc)\s+|\s+(?:fk|fc|sc)$", "", n)):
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
