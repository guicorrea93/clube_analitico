"""Cadastro dos clubes armênios (arm-1).

Chave: o nome de exibição no painel, o nome do artigo da Wikipédia sem a sigla (FC, SC) ("Pyunik", "Shirak", "Ararat
Yerevan", "Urartu", artigo FC Urartu, o Banants de antes de 2019; "Kasakh", artigo Kasakh FC). O FC Yerevan fica com a
sigla (o nome do clube é o da cidade). País: ARM para todos; os de Nagorno-Karabakh também, com a observação
(OBSERVACAO), como o escopo aprovado em 22/12/2026.

Identidade (Guilherme, 22/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 22/12/2026): o Banants com o Urartu ("FC Banants" e "FC Banants Yerevan" vão para FC
Urartu); o Tsement e o Araks ("Araks Ararat FC"); o Artsakh de 2018/19 com o Noah ("Artsakh FC" vai para FC Noah); o
Zvartnots Echmiadzin de 1992 e 1993 com o BMA-Arai ("FC Zvartnots Echmiadzin" vai para BMA-Arai Echmiadzin); o Lori
Vanadzor com o Lori ("Lori Vanadzor" vai para Lori FC); o Gandzasar ("Gandzasar FC" e "Gandzasar Kapan FC" vão para FC
Gandzasar Kapan); o Shirak ("FC Shirak" vai para Shirak SC). O Karabakh Stepanakert de 1999 e o Karabakh Yerevan ligam a
"Lernayin Artsakh FC": um clube. "FC Zangezour" (1994) é link vermelho: fica com o Zangezour FC, que as outras temporadas
ligam. O FC Van (Charentsavan, desde 2019) e o Van Yerevan (1992 a 1997) são artigos diferentes.

Revisão de 26/12/2026 (decisões do Guilherme D-234 e D-235; ARM1-001 a ARM1-003):
- D-235 (ARM1-001): o Pyunik é um clube só. As temporadas de 1992 a 1998 ligam o Homenetmen e o Pyunik [I] a "FC Pyunik",
  como as desde 2001 (o Pyunik [II], montado com o time do Armenicum): o de 2001 assumiu a história, como a federação e a
  Wikipédia en contam os 16 títulos. A "decisão do Guilherme de 22/12/2026" que esta docstring citava, sem registro, agora
  é a D-235 (docs/revisao/decisoes-guilherme.md). Nota no Pyunik e no Kilikia (OBSERVACAO): a RSSSF ("Pyunik become
  Kilikia") e a Wikipédia ru dizem que o Pyunik de 1995-1998 virou o Kilikia de 1999.
- D-234 (ARM1-002, ARM1-003; D-230/D-29 a: refundação = outro clube, mesmo com um artigo só na Wikipédia en): os clubes
  dissolvidos e "revividos" anos depois ficam à parte, por temporada (por_temporada), com a nota "o clube atual se diz o
  mesmo": a chave que já existia fica com o clube de antes e o refundado ganha chave nova com o ano da refundação, como
  "Merani Tbilisi (2015)" e "Daugava Rīga (2003)": Lori (1992-2002) e "Lori (2017)" (desde 2018/19); Impuls (1992-1993) e
  "Impuls (2009)" (2010-2012/13); BKMA Yerevan (o CSKA de 1996/97, falido) e "BKMA Yerevan (2019)" (desde 2021/22); Araks
  Ararat (o Tsement/Araks de 1993 a 2000) e "Araks Ararat (2002)" (2003). O Kilikia de 1992 (fundado em 1992, fundido com
  o Malatia no começo de 1993 e dissolvido em 1994) é "Kilikia (1992)", como a revisão sugeriu: o Kilikia de 1999 a 2010
  ("revived in 1997"; pela RSSSF, o Pyunik [I] com outro nome) não é a continuação dele e fica com a chave "Kilikia".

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
    # refundados à parte (D-234, 26/12/2026): a chave nova tem o ano da refundação
    "Kilikia (1992)": ["Yerevan", "ARM"], "Lori (2017)": ["Vanadzor", "ARM"], "Impuls (2009)": ["Dilijan", "ARM"],
    "BKMA Yerevan (2019)": ["Yerevan", "ARM"], "Araks Ararat (2002)": ["Ararat", "ARM"],
    # (só em 2026/27, fora do escopo: para saber quem caiu em 2025/26; não vão para o pacote)
    "Sardarapat": [None, "ARM"], "Syunik": ["Kapan", "ARM"],
}

# observação do cadastro (coluna observacao do clubes.csv): os clubes de Nagorno-Karabakh (país ARM, com a observação: escopo
# aprovado em 22/12/2026) e as decisões de identidade de 26/12/2026 (D-234, D-235)
_D234 = "os dissolvidos e revividos ficam à parte (D-234, Guilherme, 26/12/2026; D-29 a: refundação = outro clube)"
OBSERVACAO: dict[str, str] = {
    "Lernayin Artsakh": ("clube ligado a Nagorno-Karabakh: como Karabakh Stepanakert, jogou a liga de 1999 (excluído, "
                         "com os resultados anulados); o Karabakh Yerevan, depois Lernayin Artsakh, é o mesmo artigo da "
                         "Wikipédia; país ARM, como o escopo aprovado"),
    "Yerazank": ("clube de Stepanakert (Nagorno-Karabakh), mudado para Yerevan em 1993 por causa da guerra (Wikipédia, "
                 "artigo Yerazank FC); país ARM, como o escopo aprovado"),
    "Pyunik": ("o Homenetmen/AOSS e o Pyunik [I] (1992 a 1998) e o Pyunik [II] (desde 2001, montado com o time do Armenicum) "
               "num clube só, como a federação e a Wikipédia en, que contam 16 títulos: o de 2001 assumiu a história (D-235, "
               "Guilherme, 26/12/2026). Não jogou a liga em 1999 e 2000. A RSSSF (arme98.html: \"Pyunik become Kilikia\") e a "
               "Wikipédia ru (Пюник: \"в 1999-м расформирован. В 2001 году был воссоздан на базе ... «Арменикум»\") dizem que "
               "o de 1992-1998 virou o Kilikia em 1999 e que o de 2001 foi recriado com o Armenicum"),
    "Kilikia": ("o Kilikia de 1999 a 2010 (Wikipédia en, Kilikia FC: \"revived in 1997\"; \"In 1999, Kilikia F.C. had replaced "
                "the financially struggling club Pyunik Yerevan in the Premier League\"); pela RSSSF (arme98.html: \"Pyunik "
                "become Kilikia\") e pela Wikipédia ru, é o Pyunik de 1995-1998 com outro nome, mas a história de 1992-1998 "
                "fica com o Pyunik (D-235); o Kilikia de 1992 é outro clube, Kilikia (1992) (D-234)"),
    "Kilikia (1992)": ("o Kilikia de 1992, fundado em 1992, fundido com o Malatia no começo de 1993 e dissolvido em 1994 "
                       "(Wikipédia en, Kilikia FC: \"In early 1994, the two clubs were separated and disbanded\"); à parte do "
                       "Kilikia de 1999 a 2010, que o mesmo artigo dá como \"revived in 1997\": " + _D234),
    "Lori": ("o Lori Vanadzor de 1992 a 2002 (Wikipédia en, Lori FC: \"In 2002 they played their last season in the Premier "
             "League before being disbanded\"); o clube refundado em 2017 é Lori (2017): " + _D234),
    "Lori (2017)": ("refundado em 2017 (Wikipédia en, Lori FC: \"After retiring from professional football in 2002, the club "
                    "was revived in 2017\"); à parte do Lori Vanadzor de 1992 a 2002; o clube atual se diz o mesmo: " + _D234),
    "Impuls": ("o Impuls de 1992 e 1993, dissolvido em 1994 (Wikipédia en, Impuls FC: \"In 1994, the club was dissolved due "
               "to financial difficulties\"); o refundado em 2009 é Impuls (2009): " + _D234),
    "Impuls (2009)": ("refundado em 2009 (Wikipédia en, Impuls FC: \"In 2009, Impuls FC was revived\") e dissolvido em 2013; "
                      "à parte do Impuls de 1992 e 1993; o clube se dizia o mesmo: " + _D234),
    "BKMA Yerevan": ("o CSKA (BKMA) de 1996/97, que faliu e desistiu depois do outono; o refundado em 2019 é BKMA Yerevan "
                     "(2019): " + _D234),
    "BKMA Yerevan (2019)": ("refundado em 2019 (Wikipédia en, FC BKMA Yerevan: \"In 2019, BKMA was revived\"); à parte do "
                            "CSKA (BKMA) de 1996/97, falido; o clube atual se diz o mesmo: " + _D234),
    "Araks Ararat": ("o Tsement/Araks de 1993 a 2000, dissolvido em 2001 (o Spartak Yerevan ficou com a vaga); o de 2003 é "
                     "Araks Ararat (2002): " + _D234),
    "Araks Ararat (2002)": ("o Araks de 2003, ressuscitado para a temporada de 2002 (Wikipédia en, Araks Ararat FC: \"The club "
                            "was resurrected a year later for the 2002 season\"); à parte do Tsement/Araks de 1993 a 2000; o "
                            "clube se diz o mesmo: " + _D234),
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


# refundados à parte (D-234): chave -> (ano da 1ª temporada do clube refundado, chave dele). O Kilikia de 1992 é o
# contrário (a chave nova é a do clube de antes, só a temporada de 1992): por_temporada
REFUNDADOS: dict[str, tuple[int, str]] = {
    "Lori": (2017, "Lori (2017)"), "Impuls": (2009, "Impuls (2009)"), "BKMA Yerevan": (2019, "BKMA Yerevan (2019)"),
    "Araks Ararat": (2002, "Araks Ararat (2002)"),
}


def por_temporada(c: str | None, t: str | None) -> str | None:
    """O "Van" das fontes sem link: o Van Yerevan até 1997, o FC Van desde 2019. Os refundados à parte (D-234): o Lori, o
    Impuls, o BKMA e o Araks pelo ano da temporada; o Kilikia de 1992."""
    if not (c and t):
        return c
    if c in ("Van", "Van Yerevan"):
        return "Van Yerevan" if int(t[:4]) < 2000 else "Van"
    if c == "Kilikia" and t == "1992":
        return "Kilikia (1992)"
    if c in REFUNDADOS and int(t[:4]) >= REFUNDADOS[c][0]:
        return REFUNDADOS[c][1]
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
    return por_temporada(LINKS.get(a, a if a in CLUBES else None), temporada)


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
