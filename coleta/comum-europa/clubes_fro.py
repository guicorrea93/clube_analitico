"""Cadastro dos clubes das Ilhas Faroé (fro-1).

Chave: o nome de exibição no painel. Nos artigos da Wikipédia (em inglês) com o nome do clube por extenso ("Havnar
Bóltfelag", "Klaksvíkar Ítróttarfelag", "Vágs Bóltfelag"), a sigla com a cidade, o nome com que os próprios artigos das
temporadas mostram o clube ("[[Havnar Bóltfelag|HB Tórshavn]]", "[[Vágs Bóltfelag|VB Vágur]]"): "HB Tórshavn", "KÍ
Klaksvík", "TB Tvøroyri", "VB Vágur", "GÍ Gøta", "ÍF Fuglafjørður", "SÍ Sørvágur", "MB Miðvágur", "EB Eiði", "AB Argir".
Nos outros, o título do artigo sem a sigla (FC, ÍF): "B36 Tórshavn", "B68 Toftir", "B71 Sandoy", "NSÍ Runavík",
"EB/Streymur", "07 Vestur", "LÍF Leirvík", "SÍF Sandavágur", "Royn Hvalba", "SÍ Sumba", "Víkingur Gøta", "Skála" (Skála
ÍF), "Suðuroy" (FC Suðuroy), "Hoyvík" (FC Hoyvík), "TB/FC Suðuroy/Royn". Nos links vermelhos (os clubes do torneio de
1942 e 1943 e o B36 II), a sigla com a cidade, como a Wikipédia e a RSSSF os escrevem: "SVB Sandvík", "TGB
Trongisvágur", "BF Sandur" (o "Sand" da Wikipédia, "BF (Sandur)" na RSSSF), "FB Fámjin" e "ØB Øravík". País: FRO.

Identidade (Guilherme, 23/12/2026, identidade 1): um clube por artigo da Wikipédia, seguindo os redirecionamentos
(consulta de 23/12/2026). Nas fusões, cada clube antigo fica separado do novo, e os títulos não passam ao sucessor: o GÍ
Gøta (Gøtu Ítróttarfelag) e o LÍF Leirvík separados do Víkingur Gøta (a fusão de 2008); o VB Vágur separado do
VB/Sumba e do FC Suðuroy ("VB/Sumba" redireciona para "FC Suðuroy": o mesmo clube, "Suðuroy", com o nome da época
"VB/Sumba"); o "Sumba/VB" de 1995 redireciona para o "Vágs Bóltfelag" (fica no VB Vágur, com o nome da época); o SÍF
Sandavágur e o MB Miðvágur separados do FS Vágar, que redireciona para o "07 Vestur" (o mesmo clube, com o nome da época
"FS Vágar"); o EB Eiði separado do EB/Streymur; o TB Tvøroyri separado do TB/FC Suðuroy/Royn (artigo próprio). O "Fram
Tórshavn" (IF Fram, 1977) redireciona para o "FC Hoyvík" (fica no Hoyvík, com o nome da época). O Sumba de 1991 e de 1998 a
2000 (link vermelho: "Sumbiar ítróttarfelag", "Sumba ÍF") é o SÍ Sumba, o artigo para onde a temporada de 1943 liga o
"Sumba". Os reservas de 1948 e 1949 ficam à parte (escopo, como na arg-2): "HB (reservas)" (o artigo "Havnar Bóltfelag
II") e "B36 (reservas)" (link vermelho "B36 Tórshavn II").

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "KÍ
(Klaksvík)", "GI (Gøtu)", "B 36", "Sumba/VB", "TB/FCS/Royn"; o ogol, "GÍ/LÍF Víkingur", "IF Fuglafjorour").
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "07 Vestur": ["Sørvágur", "FRO"], "AB Argir": ["Argir", "FRO"], "B36 (reservas)": ["Tórshavn", "FRO"],
    "B36 Tórshavn": ["Tórshavn", "FRO"], "B68 Toftir": ["Toftir", "FRO"], "B71 Sandoy": ["Sandur", "FRO"],
    "BF Sandur": ["Sandur", "FRO"], "EB Eiði": ["Eiði", "FRO"], "EB/Streymur": ["Eiði", "FRO"],
    "FB Fámjin": ["Fámjin", "FRO"], "GÍ Gøta": ["Gøta", "FRO"], "HB (reservas)": ["Tórshavn", "FRO"],
    "HB Tórshavn": ["Tórshavn", "FRO"], "Hoyvík": ["Hoyvík", "FRO"], "KÍ Klaksvík": ["Klaksvík", "FRO"],
    "LÍF Leirvík": ["Leirvík", "FRO"], "MB Miðvágur": ["Miðvágur", "FRO"], "NSÍ Runavík": ["Runavík", "FRO"],
    "Royn Hvalba": ["Hvalba", "FRO"], "SVB Sandvík": ["Sandvík", "FRO"], "SÍ Sumba": ["Sumba", "FRO"],
    "SÍ Sørvágur": ["Sørvágur", "FRO"], "SÍF Sandavágur": ["Sandavágur", "FRO"], "Skála": ["Skáli", "FRO"],
    "Suðuroy": ["Vágur", "FRO"], "TB Tvøroyri": ["Tvøroyri", "FRO"], "TB/FC Suðuroy/Royn": ["Tvøroyri", "FRO"],
    "TGB Trongisvágur": ["Trongisvágur", "FRO"], "VB Vágur": ["Vágur", "FRO"], "Víkingur Gøta": ["Norðragøta", "FRO"],
    "ØB Øravík": ["Øravík", "FRO"], "ÍF Fuglafjørður": ["Fuglafjørður", "FRO"],
}

# alvo do link da Wikipédia (como está nas tabelas, nas matrizes e nos confrontos das temporadas) -> chave
LINKS = {
    "07 Vestur": "07 Vestur", "FS Vágar": "07 Vestur", "Argja Bóltfelag": "AB Argir", "AB Argir": "AB Argir",
    "B36 Tórshavn": "B36 Tórshavn", "B36 Tórshavn II": "B36 (reservas)", "B68 Toftir": "B68 Toftir",
    "B71 Sandoy": "B71 Sandoy", "B71 Sandur": "B71 Sandoy", "Bóltfelagið Sand": "BF Sandur",
    "Eiðis Bóltfelag": "EB Eiði", "EB/Streymur": "EB/Streymur", "Fámjins Bóltfelag": "FB Fámjin",
    "Gøtu Ítróttarfelag": "GÍ Gøta", "GÍ Gøta": "GÍ Gøta", "Havnar Bóltfelag": "HB Tórshavn",
    "HB Tórshavn": "HB Tórshavn", "Havnar Bóltfelag II": "HB (reservas)", "FC Hoyvík": "Hoyvík",
    "Fram Tórshavn": "Hoyvík", "Klaksvíkar Ítróttarfelag": "KÍ Klaksvík", "KÍ Klaksvík": "KÍ Klaksvík",
    "LÍF Leirvík": "LÍF Leirvík", "Leirvík ÍF": "LÍF Leirvík", "Miðvágs Bóltfelag": "MB Miðvágur",
    "MB Miðvágur": "MB Miðvágur", "NSÍ Runavík": "NSÍ Runavík", "Royn Hvalba": "Royn Hvalba",
    "Sandvíkar Bóltfelag": "SVB Sandvík", "SÍ Sumba": "SÍ Sumba", "Sumbiar ítróttarfelag": "SÍ Sumba",
    "Sumbiar Ítróttarfelag": "SÍ Sumba", "Sumba ÍF": "SÍ Sumba", "Sørvágs Ítróttarfelag": "SÍ Sørvágur",
    "SÍ Sørvágur": "SÍ Sørvágur", "SÍF Sandavágur": "SÍF Sandavágur", "Skála ÍF": "Skála", "Skála IF": "Skála",
    "FC Suðuroy": "Suðuroy",
    "VB/Sumba": "Suðuroy", "Tvøroyrar Bóltfelag": "TB Tvøroyri", "TB Tvøroyri": "TB Tvøroyri",
    "TB/FC Suðuroy/Royn": "TB/FC Suðuroy/Royn", "TB/FCS/Royn": "TB/FC Suðuroy/Royn",
    "Treingisvágs Bóltfelag": "TGB Trongisvágur", "Vágs Bóltfelag": "VB Vágur", "VB Vágur": "VB Vágur",
    "VB Vagur": "VB Vágur", "Sumba/VB": "VB Vágur", "Víkingur Gøta": "Víkingur Gøta",
    "Øravíkar Bóltfelag": "ØB Øravík", "Ítróttarfelag Fuglafjarðar": "ÍF Fuglafjørður",
    "ÍF Fuglafjørður": "ÍF Fuglafjørður",
}

# código do ogol -> chave (preenchido pelos calendários de 2005 a 2026)
OGOL: dict[str, str] = {
    "24897": "07 Vestur", "24896": "AB Argir", "1948": "B36 Tórshavn", "1949": "B68 Toftir", "1950": "EB/Streymur",
    "1952": "Suðuroy", "22201": "Víkingur Gøta", "179": "HB Tórshavn", "14891": "ÍF Fuglafjørður",
    "ki-klaksvik": "KÍ Klaksvík", "1066": "NSÍ Runavík", "1953": "Skála", "31211": "TB Tvøroyri", "9449": "B71 Sandoy",
    "1951": "GÍ Gøta", "225836": "TB/FC Suðuroy/Royn",
}

# nome normalizado (o da RSSSF e o do ogol, sem acentos: "ki klaksvik", "gi gotu", "b 36", "sumba vb") -> chave
PADROES: list[tuple[str, str]] = [
    (r"^hb 2( torshavn)?$|^hb( torshavn)? ii$", "HB (reservas)"),
    (r"^b ?36 2( torshavn)?$|^b ?36( torshavn)? ii$", "B36 (reservas)"),
    (r"^hb( torshavn)?$", "HB Tórshavn"),
    (r"^ki( klaksvik)?$", "KÍ Klaksvík"),
    (r"^b ?36( torshavn)?$", "B36 Tórshavn"),
    (r"^tb( tvoroyri)?$", "TB Tvøroyri"),
    (r"^tb fcs royn$|^tb fc suduroy royn$|^tb suduroy royn$", "TB/FC Suðuroy/Royn"),
    (r"^vb( vagur)?$", "VB Vágur"),
    (r"^sumba vb( vagur)?$", "VB Vágur"),
    (r"^vb sumba( vagur)?$|^(fc )?suduroy( vagur)?$|^fcs$", "Suðuroy"),
    (r"^gi( gotu| gota)?$", "GÍ Gøta"),
    (r"^b ?68( toftir)?$", "B68 Toftir"),
    (r"^b ?71( sandur| sandoy)?$", "B71 Sandoy"),
    (r"^nsi( runavik)?$", "NSÍ Runavík"),
    (r"^if( fuglafjordur| fuglafjorour)?$", "ÍF Fuglafjørður"),
    (r"^(if )?fram( torshavn)?$", "Hoyvík"),
    (r"^si( sorvagur| sorvag)?$", "SÍ Sørvágur"),
    (r"^sif( sandavagur)?$", "SÍF Sandavágur"),
    (r"^mb( midvagur)?$", "MB Miðvágur"),
    (r"^eb( eidi)?$", "EB Eiði"),
    (r"^eb ?streymur( eidi)?$", "EB/Streymur"),
    (r"^lif( leirvik| lorvik)?$", "LÍF Leirvík"),
    (r"^fs( vagar)?( midvagur)?$|^07 vestur$", "07 Vestur"),
    (r"^sumba( sumba)?$|^sb( sumba)?$|^si sumba$", "SÍ Sumba"),
    (r"^vikingur( gota)?$|^gi lif vikingur$", "Víkingur Gøta"),
    (r"^ab( argir)?$", "AB Argir"),
    (r"^skala( if)?$", "Skála"),
    (r"^royn( hvalba)?$", "Royn Hvalba"),
    (r"^svb( sandvik)?$", "SVB Sandvík"),
    (r"^tgb( trongisvagur)?$", "TGB Trongisvágur"),
    (r"^bf( sandur)?$|^sand$", "BF Sandur"),
    (r"^fb( famjin)?$", "FB Fámjin"),
    (r"^ob( oravik)?$", "ØB Øravík"),
    (r"^(fc )?hoyvik$", "Hoyvík"),
]

# o mesmo nome nas fontes sem link para clubes diferentes, nunca na mesma temporada (só para ler os nomes: cada um segue
# com a sua chave): o "VB" da RSSSF em 2005 é o VB/Sumba; o código 1952 do ogol é o VB/Sumba e o FC Suðuroy
FAMILIAS: list[list[str]] = [["VB Vágur", "Suðuroy"]]


def por_temporada(c: str | None, t: str | None) -> str | None:
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ.]", "", s or "")
    for a, b in (("Þ", "Th"), ("þ", "th"), ("Ð", "D"), ("ð", "d"), ("Æ", "Ae"), ("æ", "ae"), ("Ø", "O"), ("ø", "o")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}

_PADROES = [(re.compile(p), c) for p, c in PADROES]


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip().replace("_", " ")
    c = LINKS.get(a, a if a in CLUBES else None)
    # os reservas com o link do time principal ("[[HB Tórshavn|HB Tórshavn II]]", 1948 e 1949)
    if c in ("HB Tórshavn", "B36 Tórshavn") and re.search(r"\bII$", (nome or "").strip()):
        return "HB (reservas)" if c == "HB Tórshavn" else "B36 (reservas)"
    return c


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    c = _INDICE.get(n)
    if c is None:
        c = next((y for pp, y in _PADROES if pp.search(n)), None)
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return por_temporada(OGOL.get(str(codigo)), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
