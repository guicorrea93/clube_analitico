"""Cadastro dos clubes croatas (cro-1).

Chave: o nome de exibição no painel ("Dinamo Zagreb", "Hajduk Split", "Rijeka", "Osijek"); "NK Zagreb" e "RNK Split" com a
sigla, para não confundir com a cidade.

Identidade (09/12/2026): pelo alvo do link da Wikipédia em cada temporada (LINKS), seguindo os redirecionamentos. Pelos
links, são o mesmo clube: HAŠK Građanski, Croatia Zagreb e Dinamo Zagreb; Varteks e Varaždin (o de 1931, extinto em
2015); Inker e Inter Zaprešić; Mladost 127 e Suhopolje; Zadarkomerc e Zadar; NK Pula, Pula 1856 e Istra 1961. Separados,
como na Wikipédia: Varaždin (1931-2015) e Varaždin (2012); Istra (o antigo) e Istra 1961; Vukovar '91 e Vukovar 1991;
Radnik Velika Gorica e Gorica (2009).

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave), para o ogol e a RSSSF.
FAMILIAS: clubes com o mesmo nome curto nas fontes sem link (Varaždin, Istra, Vukovar); o importador escolhe o membro que
está nas tabelas da temporada.
"""
from __future__ import annotations

import re
import unicodedata

CLUBES = {
    'Belišće': ['Belišće', 'CRO'],
    'Dubrovnik': ['Dubrovnik', 'CRO'],
    'Karlovac': ['Karlovac', 'CRO'],
    'Uskok': ['Klis', 'CRO'],
    'Slaven Belupo': ['Koprivnica', 'CRO'],
    'Pomorac': ['Kostrena', 'CRO'],
    'Zagorec Krapina': ['Krapina', 'CRO'],
    'Neretva': ['Metković', 'CRO'],
    'Olimpija Osijek': ['Osijek', 'CRO'],
    'Osijek': ['Osijek', 'CRO'],
    'Pazinka': ['Pazin', 'CRO'],
    'Ponikve': ['Ponikve', 'CRO'],
    'Slavonija Požega': ['Požega', 'CRO'],
    'Istra': ['Pula', 'CRO'],
    'Istra 1961': ['Pula', 'CRO'],
    'Orijent': ['Rijeka', 'CRO'],
    'Rijeka': ['Rijeka', 'CRO'],
    'Samobor': ['Samobor', 'CRO'],
    'Junak Sinj': ['Sinj', 'CRO'],
    'Segesta': ['Sisak', 'CRO'],
    'Marsonia': ['Slavonski Brod', 'CRO'],
    'Hajduk Split': ['Split', 'CRO'],
    'RNK Split': ['Split', 'CRO'],
    'Primorac Stobreč': ['Stobreč', 'CRO'],
    'Suhopolje': ['Suhopolje', 'CRO'],
    'TŠK Topolovac': ['Topolovac', 'CRO'],
    'Varaždin': ['Varaždin', 'CRO'],
    'Varaždin (2012)': ['Varaždin', 'CRO'],
    'Kamen Ingrad': ['Velika', 'CRO'],
    'Gorica': ['Velika Gorica', 'CRO'],
    'Radnik Velika Gorica': ['Velika Gorica', 'CRO'],
    'Napredak Velika Mlaka': ['Velika Mlaka', 'CRO'],
    'Cibalia': ['Vinkovci', 'CRO'],
    "Vukovar '91": ['Vukovar', 'CRO'],
    'Vukovar 1991': ['Vukovar', 'CRO'],
    'Zadar': ['Zadar', 'CRO'],
    'Croatia Sesvete': ['Zagreb', 'CRO'],
    'Dinamo Zagreb': ['Zagreb', 'CRO'],
    'Dubrava': ['Zagreb', 'CRO'],
    'Hrvatski Dragovoljac': ['Zagreb', 'CRO'],
    'Lokomotiva Zagreb': ['Zagreb', 'CRO'],
    'Lučko': ['Zagreb', 'CRO'],
    'NK Zagreb': ['Zagreb', 'CRO'],
    'Rudeš': ['Zagreb', 'CRO'],
    'Inter Zaprešić': ['Zaprešić', 'CRO'],
    'Međimurje': ['Čakovec', 'CRO'],
    'Čakovec': ['Čakovec', 'CRO'],
    'Šibenik': ['Šibenik', 'CRO'],
    'Mosor': ['Žrnovnica', 'CRO'],
    'Graničar Županja': ['Županja', 'CRO'],
}

LINKS = {
    'GNK Dinamo Zagreb': 'Dinamo Zagreb',
    'HNK Cibalia': 'Cibalia',
    'HNK Dubrovnik 1919': 'Dubrovnik',
    'HNK Gorica': 'Gorica',
    'HNK Hajduk Split': 'Hajduk Split',
    'HNK Rijeka': 'Rijeka',
    'HNK Segesta': 'Segesta',
    'HNK Suhopolje': 'Suhopolje',
    'HNK Vukovar 1991': 'Vukovar 1991',
    'HNK Vukovar 1991.': "Vukovar '91",
    'HNK Šibenik': 'Šibenik',
    'NK Belišće': 'Belišće',
    'NK Croatia Sesvete': 'Croatia Sesvete',
    'NK Dubrava': 'Dubrava',
    'NK Graničar Županja': 'Graničar Županja',
    'NK Hrvatski Dragovoljac': 'Hrvatski Dragovoljac',
    'NK Inter Zaprešić': 'Inter Zaprešić',
    'NK Istra': 'Istra',
    'NK Istra 1961': 'Istra 1961',
    'NK Junak Sinj': 'Junak Sinj',
    'NK Kamen Ingrad': 'Kamen Ingrad',
    'NK Karlovac': 'Karlovac',
    'NK Lokomotiva': 'Lokomotiva Zagreb',
    'NK Lokomotiva Zagreb': 'Lokomotiva Zagreb',
    'NK Lučko': 'Lučko',
    'NK Marsonia': 'Marsonia',
    'NK Međimurje': 'Međimurje',
    'NK Mosor': 'Mosor',
    'NK Napredak Velika Mlaka': 'Napredak Velika Mlaka',
    'NK Neretva': 'Neretva',
    'NK Olimpija Osijek': 'Olimpija Osijek',
    'NK Orijent': 'Orijent',
    'NK Osijek': 'Osijek',
    'NK Pazinka': 'Pazinka',
    'NK Pomorac Kostrena': 'Pomorac',
    'NK Ponikve': 'Ponikve',
    'NK Primorac 1929': 'Primorac Stobreč',
    'NK Pula': 'Istra 1961',
    'NK Radnik Velika Gorica': 'Radnik Velika Gorica',
    'NK Rudeš': 'Rudeš',
    'NK Samobor': 'Samobor',
    'NK Slaven Belupo': 'Slaven Belupo',
    'NK Slavonija Požega': 'Slavonija Požega',
    'NK TŠK Topolovac': 'TŠK Topolovac',
    'NK Uskok': 'Uskok',
    'NK Varaždin (1931–2015)': 'Varaždin',
    'NK Varaždin (2012)': 'Varaždin (2012)',
    'NK Zadar': 'Zadar',
    'NK Zagorec Krapina': 'Zagorec Krapina',
    'NK Zagreb': 'NK Zagreb',
    'NK Čakovec': 'Čakovec',
    'RNK Split': 'RNK Split',
}

# código do clube no ogol -> chave (quando o nome não basta)
# (o ogol junta num código só os clubes de uma família: 4266 = Istra e Istra 1961, 1045 = os dois Varaždin, 28792 = os
# dois Vukovar; o importador escolhe pelo que está nas tabelas da temporada)
OGOL: dict[str, str] = {"4266": "Istra 1961", "1045": "Varaždin (2012)", "28792": "Vukovar 1991", "1046": "Kamen Ingrad"}
# nome normalizado (sem acento, minúsculas) -> chave, para o ogol e a RSSSF (tabelas, campeões, artilheiros). Os mais
# específicos primeiro. Nomes de época: "HAŠK Građanski" e "Croatia" = Dinamo; "Varteks" = Varaždin; "Inker" = Inter
# Zaprešić; "Mladost 127" = Suhopolje; "Zadarkomerc" = Zadar; "Pula 1856" e "Pula Staro Češko" = Istra 1961; "Zagreb"
# sozinho = NK Zagreb
PADROES: list[tuple[str, str]] = [
    (r"^(gnk )?dinamo( zagreb)?$", "Dinamo Zagreb"), (r"^(nk )?croatia( zagreb)?$", "Dinamo Zagreb"),
    (r"^hask gra", "Dinamo Zagreb"), (r"croatia sesvete|^sesvete", "Croatia Sesvete"),
    (r"^(hnk )?hajduk", "Hajduk Split"), (r"^(hnk |nk )?rijeka$", "Rijeka"), (r"^(nk )?osijek$", "Osijek"),
    (r"^(nk )?zagreb$", "NK Zagreb"), (r"^rnk split|^split$|^radnicki split", "RNK Split"),
    (r"^(hnk )?cibalia", "Cibalia"), (r"^(hnk |nk )?dubrovnik", "Dubrovnik"), (r"^(hnk )?gorica$", "Gorica"),
    (r"^(hnk |nk )?orijent", "Orijent"), (r"^(hnk )?segesta", "Segesta"),
    (r"^(hnk )?suhopolje|^mladost 127", "Suhopolje"), (r"^(hnk )?vukovar 1991$", "Vukovar 1991"),
    (r"^(hnk )?vukovar", "Vukovar '91"), (r"^(hnk |nk )?sibenik", "Šibenik"), (r"^(nk )?belisce", "Belišće"),
    (r"^(nk )?dubrava", "Dubrava"), (r"^(nk )?granicar", "Graničar Županja"),
    (r"^(nk )?(hrv(atski)?|h) ?dragovoljac", "Hrvatski Dragovoljac"), (r"^(nk )?(inter|inker)", "Inter Zaprešić"),
    (r"^(nk )?istra 1961|^pula 1856|^pula staro|^(nk )?pula$", "Istra 1961"), (r"^(nk )?istra", "Istra"),
    (r"^(nk )?junak", "Junak Sinj"), (r"^(kamen )?ingrad", "Kamen Ingrad"), (r"^(nk )?karlovac", "Karlovac"),
    (r"^(nk )?lokomotiva", "Lokomotiva Zagreb"), (r"^(nk )?lucko", "Lučko"), (r"^(nk )?marsonia", "Marsonia"),
    (r"^(nk )?medjimurje|^(nk )?medimurje", "Međimurje"), (r"^(nk )?mosor", "Mosor"), (r"^(nk )?neretva", "Neretva"),
    (r"^(nk )?olimpija", "Olimpija Osijek"), (r"^(nk )?pazinka", "Pazinka"), (r"^(nk )?pomorac", "Pomorac"),
    (r"^(nk )?primorac", "Primorac Stobreč"), (r"^(nk )?radnik( velika gorica| vg)?$", "Radnik Velika Gorica"),
    (r"^(nk )?rudes", "Rudeš"), (r"^(nk )?samobor", "Samobor"), (r"^(nk )?(sl(aven)? ?belupo|slaven)", "Slaven Belupo"),
    (r"^(nk )?slavonija", "Slavonija Požega"), (r"^(nk )?uskok", "Uskok"), (r"^(nk )?varteks", "Varaždin"),
    (r"^(nk )?varazdin", "Varaždin"), (r"^(nk )?zadar(komerc)?", "Zadar"), (r"^(nk )?zagorec", "Zagorec Krapina"),
    (r"^(nk )?cakovec", "Čakovec"),
]
# mesmo nome curto nas fontes sem link: o importador escolhe o membro que está nas tabelas da temporada
FAMILIAS: list[list[str]] = [["Varaždin", "Varaždin (2012)"], ["Istra", "Istra 1961"], ["Vukovar '91", "Vukovar 1991"]]


def _normal(s: str) -> str:
    s = (s or "").replace("đ", "dj").replace("Đ", "Dj")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_PADROES = [(re.compile(p), c) for p, c in PADROES]
# cidade depois do nome ("Cibalia Vinkovci", "Slaven Belupo Koprivnica"): sai antes de procurar
_CIDADES = sorted({_normal(c) for c, _ in CLUBES.values()} | {"vg", "zg", "st", "os", "ri"}, key=len, reverse=True)


def link(alvo: str | None, nome: str | None = None) -> str | None:
    return LINKS.get((alvo or "").strip())


def esd(nome: str) -> str | None:
    n = _normal(nome)
    cands = [n]
    sem = " ".join(w for w in n.split() if w not in ("nk", "hnk", "gnk", "nkk"))
    if sem != n and sem:
        cands.append(sem)
    for c in _CIDADES:
        if n.endswith(" " + c) and n != c:
            cands.append(n[: -len(c) - 1].strip())
    for x in cands:
        if x in _INDICE:
            return _INDICE[x]
    for x in cands:
        for p, c in _PADROES:
            if p.search(x):
                return c
    return None


# código do ogol com outro clube numa temporada: o 12437 ("NK Pomorac Kostrena") é o Primorac Stobreč em 1993/94 e
# 1994/95 (tabela e matriz da RSSSF, kroa94 e kroa95, e da Wikipédia)
OGOL_TEMPORADA: dict[tuple[str, str], str] = {("12437", "1993/94"): "Primorac Stobreč", ("12437", "1994/95"): "Primorac Stobreč"}


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return OGOL_TEMPORADA.get((str(codigo), temporada or "")) or OGOL.get(str(codigo))


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
