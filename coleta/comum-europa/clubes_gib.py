"""Cadastro dos clubes gibraltinos (gib-1).

Chave: o nome de exibição no painel, o nome do artigo da Wikipédia (em inglês) sem a sigla (FC, F.C., S.C.) ("Lincoln Red
Imps", artigo Lincoln Red Imps F.C.; "Manchester 62", Manchester 62 F.C.; "Britannia XI", F.C. Britannia XI; "Magpies",
F.C. Magpies; "Mons Calpe", Mons Calpe S.C.). País: GIB (Gibraltar), cidade Gibraltar (todos jogam no Victoria Stadium).

Identidade (Guilherme, 23/12/2026, identidade 1): um clube por artigo da Wikipédia, seguindo os redirecionamentos
(consulta de 23/12/2026, data/coleta/gib-1/wikipedia/_redirecionamentos.json):
- o Lincoln, o Lincoln ABG, o Newcastle FC (2002/03 a 2006/07, "a temporary name for Lincoln FC" na RSSSF) e o Lincoln Red
  Imps são o artigo Lincoln Red Imps F.C. (fundado em 1976);
- o Manchester United FC (o "Manchester United F.C. (Gibraltar)" redireciona para o Manchester 62 F.C.), o Manchester
  Eurobet e o Manchester 62 são um clube só;
- o Europa FC é um clube só (artigo único, "founded in 1925"): o Europa antigo (7 títulos até 1951/52), o College Cosmos
  (2009/10) e o College Europa (2013/14 e 2014/15; o artigo de 2013/14 liga "College Europa" ao Europa F.C.) e o Europa de
  novo desde 2015/16. O artigo do College 1975 F.C. conta outra história (o College Cosmos seria ele, que voltou à 2ª
  divisão em 2015); fica a do artigo do Europa, que as temporadas ligam, e o College 1975 (desde 2019/20) é outro clube;
- o Lions FC (1966; a 1ª divisão de 1999/00 a 2003/04) é o Lions Gibraltar F.C. ("founded as Lions Football Club in 1966"),
  que em 2011 se juntou ao Gibraltar United e jogou como Lions Gibraltar; o Gibraltar United (1943) é o artigo Gibraltar
  United F.C., que voltou a jogar sozinho em 2014 (a 1ª divisão de 2015/16 a 2018/19 é dele);
- o Britannia FC (13 títulos) é o F.C. Britannia XI ("previously known as Britannia FC");
- o Bruno's Magpies é o F.C. Magpies ("F.C. Bruno's Magpies" redireciona para ele);
- o Boca Juniors de 2020/21 é o F.C. Boca Gibraltar (o artigo da temporada liga a ele);
- o Pegasus FC de 2000/01 e 2001/02 é o Europa Pegasus F.C. ("Pegasus F.C. (Gibraltar)" redireciona para ele);
- o Chief Construction (1934/35) e o Chief Constructor (1935/36) da lista de campeões são um clube só: a mesma RSSSF dá
  "2 Chief Construction FC" na contagem de títulos;
- sem artigo em inglês (chave pelo nome da RSSSF): South United, Royal Sovereign, Commander of the Yard, Chief Construction,
  Fortress Royal Engineers (os militares dos primeiros anos), St Theresa's, Sheffield, Combined Services, Rock Wolves,
  Shamrock 101, PwC Laguna e SJ Athletic Corinthians.
Nome de exibição repetido noutro país: o Europa fica "Europa (Gibraltar)" (o CE Europa de Barcelona, do esp-1, tem o mesmo
nome), o Sheffield fica "Sheffield (Gibraltar)" (o nome do clube inglês) e o St Joseph's fica "St Joseph's (Gibraltar)"
(o St. Joseph's do hkg-1 só difere pelo ponto: decisão do Guilherme, 24/12/2026); o Gibraltar F.C. fica "Gibraltar FC"
(sem a sigla, seria o nome do próprio país).

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "Gib Utd",
"Gibraltar U.", "Man Eurobet", "Newcastle U.", "St.Joseph's FC", "St. Theresia", "Lincoln United").
"""
from __future__ import annotations

import re
import unicodedata

G = "GIB"
CLUBES: dict[str, list] = {c: ["Gibraltar", G] for c in (
    "Angels", "Boca Gibraltar", "Britannia XI", "Chief Construction", "College 1975", "Combined Services",
    "Commander of the Yard", "Europa", "Europa Pegasus", "Europa Point", "Fortress Royal Engineers", "Gibraltar",
    "Gibraltar Phoenix", "Gibraltar United", "Glacis United", "Hound Dogs", "Lincoln Red Imps", "Lions Gibraltar", "Lynx",
    "Magpies", "Manchester 62", "Mons Calpe", "Prince of Wales", "PwC Laguna", "Rock Wolves", "Royal Sovereign",
    "SJ Athletic Corinthians", "Shamrock 101", "Sheffield", "South United", "St Joseph's", "St Theresa's",
)}

# nome de exibição diferente da chave (o mesmo nome noutro país, ou o nome do país)
EXIBICAO = {"Europa": "Europa (Gibraltar)", "Sheffield": "Sheffield (Gibraltar)", "St Joseph's": "St Joseph's (Gibraltar)",
            "Gibraltar": "Gibraltar FC"}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas) -> chave
LINKS = {
    "Lincoln Red Imps F.C.": "Lincoln Red Imps", "St Joseph's F.C.": "St Joseph's", "Lions Gibraltar F.C.": "Lions Gibraltar",
    "Glacis United F.C.": "Glacis United", "Glacis United": "Glacis United", "Lynx F.C.": "Lynx",
    "Manchester 62 F.C.": "Manchester 62", "Manchester United F.C. (Gibraltar)": "Manchester 62",
    "Mons Calpe S.C.": "Mons Calpe", "Europa Point F.C.": "Europa Point", "Europa F.C.": "Europa", "Europa FC": "Europa",
    "College 1975 F.C.": "College 1975", "Gibraltar United F.C.": "Gibraltar United", "F.C. Bruno's Magpies": "Magpies",
    "F.C. Magpies": "Magpies", "FC Britannia XI": "Britannia XI", "F.C. Britannia XI": "Britannia XI",
    "F.C. Boca Gibraltar": "Boca Gibraltar", "Gibraltar Phoenix F.C.": "Gibraltar Phoenix", "Angels F.C.": "Angels",
    "F.C. Hound Dogs": "Hound Dogs", "Prince of Wales F.C.": "Prince of Wales", "Gibraltar F.C.": "Gibraltar",
    "South United F.C. (Gibraltar)": "South United", "Royal Sovereign F.C.": "Royal Sovereign",
    "Commander of the Yard F.C.": "Commander of the Yard", "Chief Construction F.C.": "Chief Construction",
    "Chief Constructor F.C.": "Chief Construction", "St Theresa's F.C.": "St Theresa's",
}

# código do ogol -> chave (preenchido pelos calendários; desde 2013/14)
OGOL: dict[str, str] = {
    "84208": "Lincoln Red Imps", "84207": "Glacis United", "84209": "Lynx", "90054": "St Joseph's", "88373": "Europa",
    "88374": "Gibraltar Phoenix", "88375": "Manchester 62", "88376": "Lions Gibraltar", "96237": "Britannia XI",
    "99535": "Angels", "60056": "Gibraltar United", "99537": "Europa Point", "99541": "Mons Calpe",
    "99539": "Boca Gibraltar", "93073": "Magpies", "109264": "College 1975", "99538": "Hound Dogs",
}

# nome normalizado (o da RSSSF e o do ogol, com ou sem a sigla) -> chave
PADROES: list[tuple[str, str]] = [
    (r"^(lincoln|newcastle)( (abg|fc|u|united|red imps))*$", "Lincoln Red Imps"),
    (r"^(man|manchester)( (u|utd|united|eurobet|62|fc))*$", "Manchester 62"),
    (r"^glacis( (u|utd|united|fc))*$", "Glacis United"),
    (r"^(gib|gibraltar) (u|utd|united)( (straits overseas|bencraft))?( fc)?$", "Gibraltar United"),
    (r"^(saint|st) ?josephs?( fc)?$", "St Joseph's"),
    (r"^(st|saint) ?theres(a|ia)s?( fc)?$", "St Theresa's"),
    (r"^lions( fc| gibraltar)*( fc)?$", "Lions Gibraltar"),
    (r"^(college (cosmos|europa)|europa)( fc)?$", "Europa"),
    (r"^(fc )?britannia( xi)?( fc)?$", "Britannia XI"),
    (r"^(fc )?(brunos |fcb )?magpies$", "Magpies"),
    (r"^(fc )?boca (juniors|gibraltar)$", "Boca Gibraltar"),
    (r"^(gib|gibraltar) phoenix( fc)?$", "Gibraltar Phoenix"),
    (r"^lynx( fc)?$", "Lynx"),
    (r"^mons calpe( sc)?$", "Mons Calpe"),
    (r"^europa point( fc)?$", "Europa Point"),
    (r"^college 1975( fc)?$", "College 1975"),
    (r"^angels( fc)?$", "Angels"),
    (r"^(fc )?hound dogs$", "Hound Dogs"),
    (r"^pwc laguna$", "PwC Laguna"),
    (r"^(europa )?pegasus( fc)?$", "Europa Pegasus"),
    (r"^rock wolves( fc)?$", "Rock Wolves"),
    (r"^shamrock 101$", "Shamrock 101"),
    (r"^sj athletic corinthians$", "SJ Athletic Corinthians"),
    (r"^sheffield( fc)?$", "Sheffield"),
    (r"^combined services( fc)?$", "Combined Services"),
    (r"^prince of wales( fc)?$", "Prince of Wales"),
    (r"^south united( fc)?$", "South United"),
    (r"^royal sovereign( fc)?$", "Royal Sovereign"),
    (r"^commander of the yard( fc)?$", "Commander of the Yard"),
    (r"^chief construct(ion|or)( fc)?$", "Chief Construction"),
    (r"^fortress royal engineers$", "Fortress Royal Engineers"),
    (r"^gibraltar( fc)?$", "Gibraltar"),
]

# (sem refundados que o ogol junte num código)
FAMILIAS: list[list[str]] = []


def por_temporada(c: str | None, t: str | None) -> str | None:
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ´.]", "", s or "")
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
    for x in (n, re.sub(r"^(?:fc|sc)\s+", "", n)):
        c = c or _INDICE.get(x)
        if c is None:
            c = next((y for pp, y in _PADROES if pp.search(x)), None)
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return por_temporada(OGOL.get(str(codigo)), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return EXIBICAO.get(chave_clube, chave_clube)
