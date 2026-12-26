"""Cadastro dos clubes georgianos (geo-1).

Chave: o nome de exibição no painel, o título do artigo da Wikipédia (en) sem a sigla (FC) e sem o ano dos refundados
("Dinamo Tbilisi", "Torpedo Kutaisi", "Dinamo Batumi", "Kolkheti-1913 Poti", "Metalurgi Rustavi"; "Tbilisi", artigo FC
Tbilisi; "Rustavi", artigo FC Rustavi; "Mtskheta", artigo FC Mtskheta (2001–2004)). O "FC Merani Tbilisi (2015)" fica com
o ano na chave, "Merani Tbilisi (2015)", porque "Merani Tbilisi" já é o FC Merani Tbilisi (o clube dissolvido em 2009, um
artigo à parte). País: GEO.

Identidade (Guilherme, 23/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 23/12/2026). O Iberia Tbilisi de 1990 e 1991 e o Iberia-Dinamo de 1991/92 são o Dinamo
Tbilisi (o link das tabelas); o FC Kutaisi de 1990 a 1992 é o Torpedo Kutaisi; o FC Batumi é o Dinamo Batumi; o Gorda
Rustavi, o Metalurgi Rustavi e o Olimpi Rustavi estão no artigo FC Metalurgi Rustavi (o link "FC Olimpi Rustavi" leva a
ele); o FC Rustavi (2018, 2019 e 2026) é outro artigo, sem ligação legal com eles ("Rustavi have no legal connections with
any of the football clubs previously existing in the city"); o FC Saburtalo Tbilisi leva ao FC Iberia 1999 (campeão em
2018 como Saburtalo); o FC Zugdidi (Odishi, Dinamo Odishi, Mglebi, Baia, Zugdidi) leva ao Dinamo Zugdidi; o FC Margveti
Zestafoni leva ao FC Margveti Zestaponi; o FC ASMC Sokhumi leva ao FC Dinamo Sokhumi; o FC Mertskhali Ozurgeti leva ao FC
Mertskhali; o FC Samgurali Tsqaltubo leva ao FC Samgurali Tskaltubo; o Sanavardo, o Lokomotivi e o Iberia Samtredia são o
FC Samtredia; o Liakhvi, o Spartaki e o FC Tskhinvali são o mesmo artigo (FC Tskhinvali). O "FC Tbilisi" de 1999/2000 liga
ao FC Norchi Dinamoeli; o FC Tbilisi de 2003/04 a 2005/06 é o artigo FC Tbilisi. O Spartaki-Lazika Zugdidi de 2003/04
liga ao FC Spartaki Tbilisi. O Merani-91 e o Merani-Olimpi (o mesmo clube, com outro nome na 2ª fase de 2002/03), que a
Wikipédia (en) liga ao FC Merani Tbilisi, são o FC Tbilisi (D-241, Guilherme, 26/12/2026: troca de nome, D-29 a 3; RSSSF,
geor04.html: "Merani-Olimpi Tbilisi changed name to FC Tbilisi"; a Wikipédia ru liga o "Мерани-Олимпи" de 2002/03 ao artigo
"Тбилиси (футбольный клуб)"): a chave "Tbilisi", com os nomes de época; o "Merani Tbilisi" é só o Merani de 2006/07 e
2007/08, outro clube (a ru: "Мерани (футбольный клуб, Тбилиси)"); o Merani Martvili e o Merani Tbilisi (2015) são outros
artigos. O Margveti Zestaponi, o FC Zestaponi e o
Metalurgi Zestafoni são três artigos (a RSSSF avisa que são clubes distintos). O Tskhumi Sokhumi é diferente do Dinamo
Sokhumi. Link vermelho: "TSU Tbilisi" (1996/97 a 2000/01, o Shevardeni 1906 renomeado na pausa de inverno de 1996/97
segundo a RSSSF, mas a Wikipédia en fala em fusão com o Universiteti e a ru tem dois artigos; fica a chave do nome, "TSU
Tbilisi", à parte do Shevardeni-1906: D-240, Guilherme, 26/12/2026).

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "Kolheti Hobi",
"Merzhali Osurgeti", "Liahvi", "Samgurali Tskhaltubo", "Dinamo Tb", "Dinamo Bt", "Lok", "Georgia" (o WIT Georgia) e, de
1998/99 a 2003/04, "Iberia" para o Iberia Samtredia, que em 1990 e 1991 é o Iberia Tbilisi: por_temporada).
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "Alazani Gurjaani": ["Gurjaani", "GEO"], "Ameri Tbilisi": ["Tbilisi", "GEO"],
    "Amirani Ochamchire": ["Ochamchire", "GEO"], "Arsenali Tbilisi": ["Tbilisi", "GEO"], "Borjomi": ["Borjomi", "GEO"],
    "Chiatura": ["Chiatura", "GEO"], "Chikhura Sachkhere": ["Sachkhere", "GEO"], "Dila Gori": ["Gori", "GEO"],
    "Dinamo Batumi": ["Batumi", "GEO"], "Dinamo Sokhumi": ["Sokhumi", "GEO"], "Dinamo Tbilisi": ["Tbilisi", "GEO"],
    "Dinamo Zugdidi": ["Zugdidi", "GEO"], "Duruji Kvareli": ["Kvareli", "GEO"], "Egrisi Senaki": ["Senaki", "GEO"],
    "Gagra": ["Gagra", "GEO"], "Gareji Sagarejo": ["Sagarejo", "GEO"], "Guria Lanchkhuti": ["Lanchkhuti", "GEO"],
    "Iberia 1999": ["Tbilisi", "GEO"], "Iveria Khashuri": ["Khashuri", "GEO"], "Kakheti Telavi": ["Telavi", "GEO"],
    "Kolkheti Khobi": ["Khobi", "GEO"], "Kolkheti-1913 Poti": ["Poti", "GEO"], "Locomotive Tbilisi": ["Tbilisi", "GEO"],
    "Margveti Zestaponi": ["Zestaponi", "GEO"], "Merani Martvili": ["Martvili", "GEO"],
    "Merani Tbilisi": ["Tbilisi", "GEO"], "Merani Tbilisi (2015)": ["Tbilisi", "GEO"], "Mertskhali": ["Ozurgeti", "GEO"],
    "Meshakhte Tkibuli": ["Tkibuli", "GEO"], "Meskheti Akhaltsikhe": ["Akhaltsikhe", "GEO"],
    "Metalurgi Rustavi": ["Rustavi", "GEO"], "Metalurgi Zestafoni": ["Zestaponi", "GEO"], "Milani Tsnori": ["Tsnori", "GEO"],
    "Mretebi Tbilisi": ["Tbilisi", "GEO"], "Mtskheta": ["Mtskheta", "GEO"], "Mziuri Gali": ["Gali", "GEO"],
    "Norchi Dinamoeli": ["Tbilisi", "GEO"], "Rustavi": ["Rustavi", "GEO"], "Samgurali Tskaltubo": ["Tskaltubo", "GEO"],
    "Samtredia": ["Samtredia", "GEO"], "Sapovnela Terjola": ["Terjola", "GEO"],
    "Shevardeni-1906 Tbilisi": ["Tbilisi", "GEO"], "Shukura Kobuleti": ["Kobuleti", "GEO"],
    "Sioni Bolnisi": ["Bolnisi", "GEO"], "Spaeri": ["Tbilisi", "GEO"], "Spartaki Tbilisi": ["Tbilisi", "GEO"],
    "Sulori Vani": ["Vani", "GEO"], "TSU Tbilisi": ["Tbilisi", "GEO"], "Tbilisi": ["Tbilisi", "GEO"], "Telavi": ["Telavi", "GEO"],
    "Torpedo Kutaisi": ["Kutaisi", "GEO"], "Tskhinvali": ["Tskhinvali", "GEO"], "Tskhumi Sokhumi": ["Sokhumi", "GEO"],
    "WIT Georgia": ["Tbilisi", "GEO"], "Zestaponi": ["Zestaponi", "GEO"],
}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas) -> chave
LINKS = {
    "FC ASMC Sokhumi": "Dinamo Sokhumi", "FC Dinamo Sokhumi": "Dinamo Sokhumi", "FC Alazani Gurjaani": "Alazani Gurjaani",
    "FC Ameri Tbilisi": "Ameri Tbilisi", "FC Amirani Ochamchire": "Amirani Ochamchire",
    "FC Arsenali Tbilisi": "Arsenali Tbilisi", "FC Borjomi": "Borjomi", "FC Chiatura": "Chiatura",
    "FC Chikhura Sachkhere": "Chikhura Sachkhere", "FC Dila Gori": "Dila Gori", "FC Dinamo Batumi": "Dinamo Batumi",
    "FC Dinamo Tbilisi": "Dinamo Tbilisi", "FC Duruji Kvareli": "Duruji Kvareli", "FC Egrisi Senaki": "Egrisi Senaki",
    "FC Gagra": "Gagra", "FC Gareji Sagarejo": "Gareji Sagarejo", "FC Guria Lanchkhuti": "Guria Lanchkhuti",
    "FC Iberia 1999": "Iberia 1999", "FC Saburtalo Tbilisi": "Iberia 1999", "FC Iveria Khashuri": "Iveria Khashuri",
    "FC Kakheti Telavi": "Kakheti Telavi", "FC Kolkheti Khobi": "Kolkheti Khobi",
    "FC Kolkheti-1913 Poti": "Kolkheti-1913 Poti", "FC Locomotive Tbilisi": "Locomotive Tbilisi",
    "FC Margveti Zestafoni": "Margveti Zestaponi", "FC Margveti Zestaponi": "Margveti Zestaponi",
    "FC Merani Martvili": "Merani Martvili", "FC Merani Tbilisi": "Merani Tbilisi",
    "FC Merani Tbilisi (2015)": "Merani Tbilisi (2015)", "FC Mertskhali Ozurgeti": "Mertskhali",
    "FC Mertskhali": "Mertskhali", "FC Meshakhte Tkibuli": "Meshakhte Tkibuli",
    "FC Meskheti Akhaltsikhe": "Meskheti Akhaltsikhe", "FC Metalurgi Rustavi": "Metalurgi Rustavi",
    "FC Olimpi Rustavi": "Metalurgi Rustavi", "FC Metalurgi Zestafoni": "Metalurgi Zestafoni",
    "FC Milani Tsnori": "Milani Tsnori", "FC Mretebi Tbilisi": "Mretebi Tbilisi", "FC Mtskheta (2001–2004)": "Mtskheta",
    "FC Mziuri Gali": "Mziuri Gali", "FC Norchi Dinamo Tbilisi": "Norchi Dinamoeli", "FC Norchi Dinamoeli": "Norchi Dinamoeli",
    "FC Rustavi": "Rustavi", "Fc Rustavi": "Rustavi", "FC Samgurali Tskaltubo": "Samgurali Tskaltubo",
    "FC Samgurali Tsqaltubo": "Samgurali Tskaltubo", "FC Samtredia": "Samtredia", "FC Sapovnela Terjola": "Sapovnela Terjola",
    "FC Shevardeni-1906 Tbilisi": "Shevardeni-1906 Tbilisi", "FC Shukura Kobuleti": "Shukura Kobuleti",
    "FC Sioni Bolnisi": "Sioni Bolnisi", "FC Spaeri": "Spaeri", "FC Spartaki Tbilisi": "Spartaki Tbilisi",
    "FC Sulori Vani": "Sulori Vani", "FC Tbilisi": "Tbilisi", "FC Telavi": "Telavi", "FC Torpedo Kutaisi": "Torpedo Kutaisi",
    "FC Tskhinvali": "Tskhinvali", "FC Tskhumi Sokhumi": "Tskhumi Sokhumi", "FC WIT Georgia": "WIT Georgia",
    "FC Zestaponi": "Zestaponi", "FC Zugdidi": "Dinamo Zugdidi", "Dinamo Zugdidi": "Dinamo Zugdidi",
    "TSU Tbilisi": "TSU Tbilisi",
}

# código do ogol -> chave (preenchido pelos calendários; desde 2005/06). O 1909 ("Merani Tbilisi") é o Merani Tbilisi até 2008
# e o Merani Tbilisi (2015) em 2020 (por_temporada); em 2012/13 e 2013/14 o ogol dá com ele o Merani Martvili (no
# importador: OGOL_CLUBE_ERRADO). O 9454 ("FC Metalurgi Rustavi") é o FC Rustavi em 2018, 2019 e 2026 (idem). O 6318 e o
# 25695 são o Tskhinvali (o ogol usa os dois códigos em 2013/14 e 2014/15)
OGOL: dict[str, str] = {
    "10062": "Dinamo Zugdidi", "98401": "Dinamo Zugdidi", "7890": "Chikhura Sachkhere", "din-batumi": "Dinamo Batumi",
    "186": "Dinamo Tbilisi", "1910": "Dila Gori", "18388": "Gagra", "85328": "Iberia 1999", "9454": "Metalurgi Rustavi",
    "81918": "Shukura Kobuleti", "240250": "Telavi", "99423": "Sapovnela Terjola", "32310": "Gareji Sagarejo",
    "45373": "Guria Lanchkhuti", "1913": "Kolkheti-1913 Poti", "1911": "Locomotive Tbilisi", "66062": "Merani Martvili",
    "1909": "Merani Tbilisi", "238830": "Meshakhte Tkibuli", "32309": "Samgurali Tskaltubo", "10822": "Samtredia",
    "1062": "Sioni Bolnisi", "242116": "Spaeri", "25695": "Tskhinvali", "6318": "Tskhinvali", "1061": "Torpedo Kutaisi",
    "1908": "WIT Georgia", "6316": "Zestaponi", "6317": "Ameri Tbilisi", "6315": "Borjomi", "6320": "Dinamo Sokhumi",
    "4102": "Tbilisi", "6319": "Kakheti Telavi", "10061": "Meskheti Akhaltsikhe", "1915": "Spartaki Tbilisi",
}

# nome normalizado (o da RSSSF e o do ogol sem código) -> chave; os que dependem da temporada em por_temporada e esd()
PADROES: list[tuple[str, str]] = [
    (r"^(fc )?(dinamo|dynamo|din|d)( tb| tbilisi| tbilissi)$|^(iberia|iveria)( dinamo)?( tbilisi)$|^iberia dinamo$",
     "Dinamo Tbilisi"),
    (r"^(fc )?(dinamo|dynamo|din|d)( bt| batumi)$|^(fc )?batumi$", "Dinamo Batumi"),
    (r"^(fc )?(torpedo|torp)( kutaisi| k)?$|^fc kutaisi$|^kutaisi$", "Torpedo Kutaisi"),
    (r"^(kolkheti|kolheti|kolkhety)( 1913| p| poti| 1913 poti)+$", "Kolkheti-1913 Poti"),
    (r"^(kolkheti|kolheti|kolkhety)( kh| khobi| hobi)$", "Kolkheti Khobi"),
    (r"^(gorda|metalurgi|metallurgi|metallurg|olimpi|olimp)( 2000)?( rustavi)?$", "Metalurgi Rustavi"),
    (r"^(fc )?rustavi$", "Rustavi"),
    (r"^guria( lanchkhuti| lanchuti| lantchkhuti| lanckhhuti)?$", "Guria Lanchkhuti"),
    (r"^(odishi|dinamo odishi|mglebi|baia|dinamo|dynamo|d|fc)( zugdidi| z)$|^(odishi|baia|mglebi|zugdidi)( zugdidi)?$",
     "Dinamo Zugdidi"),
    (r"^(mertskhali|merzhali|merskhali|mertzkhali)( ozurgeti| osurgeti)?$", "Mertskhali"),
    (r"^dila( gori)?$", "Dila Gori"),
    (r"^(sanavardo|sanavaro|iberia|samtredia|fc samtredia)( samtredia)?$|^(lokomotivi|lokomotiv) samtredia$", "Samtredia"),
    (r"^mziuri( gali)?$", "Mziuri Gali"),
    (r"^(samgurali|samgulari)( tskhaltubo| tskaltubo| tsqaltubo| tskhaltubo)?$", "Samgurali Tskaltubo"),
    (r"^(iveria|iberia)( khashuri| klashuri)$|^iveria$", "Iveria Khashuri"),
    (r"^shevardeni( 1906)?( tbilisi)?$", "Shevardeni-1906 Tbilisi"),
    (r"^amirani( ochamchira| ochamchire)?$", "Amirani Ochamchire"),
    (r"^(liakhvi|liahvi|spartaki|spartak|tskhinvali|fc tskhinvali)( tskhinvali)?$", "Tskhinvali"),
    (r"^tskhumi( sukhumi| sokhumi)?$", "Tskhumi Sokhumi"),
    (r"^(dinamo|asmc)( sukhumi| sokhumi)$", "Dinamo Sokhumi"),
    (r"^(margveti)( zestafoni| zestaponi)?$", "Margveti Zestaponi"),
    (r"^(fc )?(zestafoni|zestaponi)$", "Zestaponi"),
    (r"^metalurgi zestafoni$|^metalurgi zestaponi$", "Metalurgi Zestafoni"),
    (r"^(alazani)( gurjaani| gurdgaani| gurdzhaani)?$", "Alazani Gurjaani"),
    (r"^(kakheti)( telavi)?$", "Kakheti Telavi"),
    (r"^(sulori|sudori)( vani)?$", "Sulori Vani"),
    (r"^(magharoeli|magroeli|magaroeli|chiatura)( chiatura)?$", "Chiatura"),
    (r"^(sioni)( bolnisi| bolnisa)?$", "Sioni Bolnisi"),
    (r"^(egrisi|egresi)( senaki)?$", "Egrisi Senaki"),
    (r"^(duruji|durudgi)( kvareli)?$", "Duruji Kvareli"),
    (r"^(merani)( 91)?( tbilisi)?$|^merani olimpi( tbilisi)?$", "Merani Tbilisi"),
    (r"^merani( martvili| mv)$", "Merani Martvili"),
    (r"^(tsu|tgu|shevardeni 1906 tsu|tsu armazi)( tbilisi)?$", "TSU Tbilisi"),
    (r"^(locomotive|lokomotive|lokomotivi|lokomotiv|lok|loko)( tbilisi| tb)?$", "Locomotive Tbilisi"),
    (r"^(wit|wit georgia|georgia|morkinali)( tbilisi)?$", "WIT Georgia"),
    (r"^(arsenali|arsenal)( tbilisi)?$", "Arsenali Tbilisi"),
    (r"^(sapovnela)( terjola| tergola| terdzhola)?$", "Sapovnela Terjola"),
    (r"^(mretebi)( tbilisi)?$", "Mretebi Tbilisi"),
    (r"^(milani)( tsnori)?$", "Milani Tsnori"),
    (r"^(mtskheta|mtskheta urioni|urioni)( mtskheta)?$", "Mtskheta"),
    (r"^(ameri)( tbilisi)?$", "Ameri Tbilisi"),
    (r"^(borjomi)$", "Borjomi"),
    (r"^(chikhura|chihura)( sachkhere| sachere)?$", "Chikhura Sachkhere"),
    (r"^(gagra)( gu)?$", "Gagra"),
    (r"^(spartaki lazika|lazika)( zugdidi)?$|^spartaki tbilisi$", "Spartaki Tbilisi"),
    (r"^(norchi dinamoeli|norchi dinamo)( tbilisi)?$", "Norchi Dinamoeli"),
    (r"^(fc )?tbilisi$", "Tbilisi"),
    (r"^(shukura)( kobuleti)?$", "Shukura Kobuleti"),
    (r"^(telavi)$", "Telavi"),
    (r"^(merani)( tbilisi)?( 2015)?$", "Merani Tbilisi"),
    (r"^(saburtalo|iberia 1999)( tbilisi)?$", "Iberia 1999"),
    (r"^(gareji)( sagarejo)?$", "Gareji Sagarejo"),
    (r"^(meshakhte)( tkibuli)?$", "Meshakhte Tkibuli"),
    (r"^(spaeri)( tbilisi)?$", "Spaeri"),
    (r"^(meskheti)( akhaltsikhe)?$", "Meskheti Akhaltsikhe"),
]

# (sem refundados que o ogol junte num código)
FAMILIAS: list[list[str]] = []

OBSERVACAO: dict[str, str] = {
    "TSU Tbilisi": ("link vermelho na Wikipédia (\"TSU Tbilisi\"); a RSSSF (geor97.html) diz que o Shevardeni 1906 foi "
                    "renomeado TSU Tbilisi na pausa de inverno de 1996/97, mas a Wikipédia en fala em fusão com o Universiteti "
                    "Tbilisi (1995/96: \"Shevardeni were merged with Universiteti Tbilisi\") e a ru tem dois artigos "
                    "(\"Шевардени-1906\" e \"ТГУ\"): clube à parte do Shevardeni-1906 (D-240, Guilherme, 26/12/2026)"),
    "Tbilisi": ("o Merani-91 / Merani-Olimpi Tbilisi (1996/97 a 2002/03) e o FC Tbilisi (2003/04 a 2005/06) são o mesmo clube, "
                "com troca de nome (D-241, Guilherme, 26/12/2026; RSSSF, geor04.html: \"Merani-Olimpi Tbilisi changed name to FC "
                "Tbilisi\"; a Wikipédia ru liga o Merani-Olimpi de 2002/03 ao artigo do FC Tbilisi); o Merani Tbilisi de "
                "2006/07 e 2007/08 é outro clube"),
    "Merani Tbilisi": ("o Merani Tbilisi de 2006/07 e 2007/08 (dissolvido em 2009), outro clube que o Merani-91 / Merani-Olimpi, "
                       "que virou o FC Tbilisi (D-241, Guilherme, 26/12/2026; a Wikipédia ru: \"Мерани (футбольный клуб, "
                       "Тбилиси)\", à parte do \"Тбилиси (футбольный клуб)\")"),
    "Merani Tbilisi (2015)": ("o FC Merani Tbilisi fundado em 2015 (como Norchi Dinamo), um artigo à parte do FC Merani "
                              "Tbilisi dissolvido em 2009 (a Wikipédia: \"it should not be confused with the club dissolved "
                              "in 2009\")"),
}


def por_temporada(c: str | None, t: str | None, n: str = "") -> str | None:
    """Os nomes das fontes sem link que mudam de clube com a temporada: "Iberia" é o Dinamo Tbilisi em 1990, 1991 e
    1991/92 (Iberia Tbilisi, Iberia-Dinamo) e o Samtredia (Iberia Samtredia) depois; "Merani" é o Merani Tbilisi até 2008
    e o Merani Tbilisi (2015) em 2020, e o Merani-91 / Merani-Olimpi (até 2002/03) é o FC Tbilisi (D-241); "Tbilisi" é o Norchi Dinamoeli em 1999/2000 e o FC Tbilisi de 2003/04 a
    2005/06; "Spartaki" é o Tskhinvali, menos o Spartaki Tbilisi de 2005/06 (o Spartaki-Lazika de 2003/04 fica no padrão
    próprio)."""
    if not t or c is None:
        return c
    a = int(t[:4])
    if c == "Merani Tbilisi" and a <= 2002:   # (o Merani-91 / Merani-Olimpi é o FC Tbilisi: D-241)
        return "Tbilisi"
    if c == "Samtredia" and re.match(r"^iberia$", n) and a <= 1991:
        return "Dinamo Tbilisi"
    if c == "Merani Tbilisi" and a >= 2015:
        return "Merani Tbilisi (2015)"
    if c == "Tbilisi" and a == 1999:
        return "Norchi Dinamoeli"
    if c == "Tskhinvali" and a == 2005 and n.startswith("spartaki") and "tskhinvali" not in n:
        return "Spartaki Tbilisi"
    return c


def _normal(s: str) -> str:
    s = (s or "").replace("ı", "i").replace("İ", "I")
    s = re.sub(r"['’`ʼ.]", "", s)
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_INDICE.update({_normal(a): c for a, c in LINKS.items() if _normal(a) not in _INDICE})
_PADROES = [(re.compile(p), c) for p, c in PADROES]


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    """O alvo do link (sem a âncora "#...")."""
    if not alvo:
        return None
    a = alvo.strip().partition("#")[0]
    c = LINKS.get(a, a if a in CLUBES else None)
    if c == "Merani Tbilisi" and temporada and int(temporada[:4]) <= 2002:
        return "Tbilisi"   # (o "FC Merani Tbilisi" das tabelas de 1996/97 a 2002/03 é o Merani-91, o FC Tbilisi: D-241)
    return c


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    c = None
    for x in (n, re.sub(r"^(?:fk|fc|sk)\s+|\s+(?:fk|fc|sk)$", "", n)):
        c = c or _INDICE.get(x)
        if c is None:
            c = next((y for pp, y in _PADROES if pp.search(x)), None)
    return por_temporada(c if c in CLUBES else None, temporada, n)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return por_temporada(OGOL.get(str(codigo)), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
