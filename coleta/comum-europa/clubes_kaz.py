"""Cadastro dos clubes cazaques (kaz-1).

Chave: o nome de exibição no painel, o nome do artigo da Wikipédia sem a sigla (FC) e sem o ano dos refundados ("Kairat",
"Aktobe", "Irtysh Pavlodar", "Shakhter Karagandy"; "Zhenis", artigo FC Zhenis, o Tselinnik/Astana de 1964; "Astana",
artigo FC Astana, o Lokomotiv Astana de 2009; "Yelimay", artigo FC Yelimay, o Spartak Semey; "Shakhter-Bulat", artigo FC
Shakhter-Bulat, o Bulat/Bolat de Temirtau; "Turkestan", artigo FC Turkestan, o Yassy). País: KAZ.

Identidade (Guilherme, 23/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 23/12/2026): o FC Astana-1964 e o FC Astana-64 com o FC Zhenis (e o Zhenis/Jenis de 2024
a 2026); o FC Spartak Semey com o FC Yelimay (o FC Elimai, à parte desde 26/12/2026: D-233); o FC Bolat com o FC Shakhter-Bulat; o FC Esil Bogatyr com o
FC Kyzylzhar; o FC Energetik-2 com o FC Ekibastuz (o Ekibastuzets é outro artigo); o FC Almaty com o FC Alma-Ata; o FC
Yassi com o FC Turkestan; o FC Dynamo Alma-Ata com o FC Dinamo Alma-Ata. Os dois "FK Astana" ficam separados: o de 1964
(campeão em 2000, 2001 e 2006) é o Zhenis; o de 2009 é o Astana. O "CSKA Kairat" de 1998 a 2000 liga ao FC CSKA Almaty
(artigo próprio): fica separado do Kairat, que jogou ao lado dele em 1999 e 2000.

Exceção aprovada (Guilherme, 23/12/2026): quando um artigo cobre dois clubes que jogaram a mesma edição, o que não é o
titular dele ganha chave própria, com nota. O artigo FC Ordabasy cobre o Zhiger (o clube de 1949, "Dinamo", "Meliorator")
e a linha SKIF-Arsenal/SKIF-Ordabasy/Tomiris/Sintez, que se fundiram em 2000 no Dostyk, o Ordabasy de hoje; os dois
jogaram juntos de 1992 a 2000. O Ordabasy fica com a linha que virou o Dostyk (o nome, o SKIF-Ordabasy, é dele) e o Zhiger
ganha a chave "Zhiger (Shymkent)" (sem artigo próprio na Wikipédia: "FC Zhiger" é link vermelho).
Links vermelhos ou que não levam a um clube: "FC Dostyk" de 1993 (vai para a lista de finais da Copa do Cazaquistão) é o
Dostyk de Almaty ("Dostyk (Almaty)"; o Dostyk de 2000 a 2002, de Shymkent, é o Ordabasy); "FC Nasha Kampaniya" (1998).

Refundações e times que o artigo da Wikipédia en junta (Guilherme, 26/12/2026; D-230, regra da Europa: refundação = outro
clube, D-29 a, mesmo com um artigo só na Wikipédia en):
- D-239 (KAZ1-005): o time de Shortandy/Stepnogorsk (Avtomobilist 1997, Khimik 1998, Akmola 1999) é "Akmola (Stepnogorsk)",
  à parte do Okzhetpes de Kokshetau: em 1999 eram dois times, um em cada divisão (Wikipédia ru 2000: "«Акмола» (Степногорск)
  — 16-е место" saiu e "«Акмола» (Кокшетау) — 3-е место" subiu da 1ª liga; a ru liga o de Stepnogorsk ao artigo "Аксу
  (футбольный клуб, Степногорск)"). A Wikipédia en liga os dois ao FC Okzhetpes: por_temporada() troca de 1997 a 1999.
- D-233 (KAZ1-021): o Elimai de 2024-2026 é "Elimai", à parte do Yelimay/Spartak Semey de 1992 a 2014 (a ru separa os
  artigos: "Елимай (футбольный клуб, 2022)" e "Спартак (футбольный клуб, Семей)"); por_temporada() troca desde 2022.
Nome de exibição (D-35, KAZ1-015): o "Altai" de Oskemen fica "Altai (Oskemen)" no painel (o banco já tem o "Al-Tai" da
Arábia Saudita, da ksa-1, que sem acento, caixa e pontuação também vira "altai"); a chave não muda (EXIBICAO).

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "Qayrat",
"Tobil", "Yertis", "Oqjetpes", "Shahter", "Escibastusez" e, desde 2022, no alfabeto latino novo: "Qızıljar", "Şaxtyor").
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "Aksu": ["Aksu", "KAZ"], "Aktobe": ["Aktobe", "KAZ"], "Akzhayik": ["Oral", "KAZ"], "Alma-Ata": ["Almaty", "KAZ"],
    "Altai": ["Oskemen", "KAZ"], "Arman": ["Kentau", "KAZ"], "Astana": ["Astana", "KAZ"], "Atyrau": ["Atyrau", "KAZ"],
    "Azhar": ["Kokshetau", "KAZ"], "BGS": ["Aksay", "KAZ"], "CSKA Almaty": ["Almaty", "KAZ"], "Caspiy": ["Aktau", "KAZ"],
    "Dinamo Alma-Ata": ["Almaty", "KAZ"], "Dostyk (Almaty)": ["Almaty", "KAZ"], "Ekibastuz": ["Ekibastuz", "KAZ"],
    "Ekibastuzets": ["Ekibastuz", "KAZ"], "Gornyak": ["Khromtau", "KAZ"], "Irtysh Pavlodar": ["Pavlodar", "KAZ"],
    "Kairat": ["Almaty", "KAZ"], "Kaisar": ["Kyzylorda", "KAZ"], "Kazakhmys": ["Satpayev", "KAZ"],
    "Kyzylzhar": ["Petropavl", "KAZ"], "Maktaaral": ["Atakent", "KAZ"], "Megasport": ["Almaty", "KAZ"],
    "Namys Almaty": ["Almaty", "KAZ"], "Nasha Kampaniya": ["Astana", "KAZ"], "Okzhetpes": ["Kokshetau", "KAZ"],
    "Ordabasy": ["Shymkent", "KAZ"], "Shakhter Karagandy": ["Karaganda", "KAZ"], "Shakhter-Bulat": ["Temirtau", "KAZ"],
    "Sunkar": ["Kaskelen", "KAZ"], "Taraz": ["Taraz", "KAZ"], "Tobol": ["Kostanay", "KAZ"], "Turan": ["Turkistan", "KAZ"],
    "Turkestan": ["Turkistan", "KAZ"], "Ulytau": ["Zhezkazgan", "KAZ"], "Vostok": ["Oskemen", "KAZ"],
    "Yelimay": ["Semey", "KAZ"], "Zhenis": ["Astana", "KAZ"], "Zhetysu": ["Taldykorgan", "KAZ"],
    "Zhiger (Shymkent)": ["Shymkent", "KAZ"],
    "Akmola (Stepnogorsk)": ["Stepnogorsk", "KAZ"],   # D-239 (26/12/2026): o time de Shortandy/Stepnogorsk, 1997-1999
    "Elimai": ["Semey", "KAZ"],                       # D-233 (26/12/2026): o Elimai de 2022 (2024-2026)
}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas, sem a âncora "#...") -> chave
LINKS = {
    "FC Aksu": "Aksu", "FC Aktobe": "Aktobe", "FC Akzhayik": "Akzhayik", "FC Alma-Ata": "Alma-Ata", "FC Almaty": "Alma-Ata",
    "FC Altai": "Altai", "FC Arman": "Arman", "FC Astana": "Astana", "FC Astana-1964": "Zhenis", "FC Astana-64": "Zhenis",
    "FC Atyrau": "Atyrau", "FC Azhar": "Azhar", "FC BGS": "BGS", "FC Bolat": "Shakhter-Bulat",
    "FC Shakhter-Bulat": "Shakhter-Bulat", "FC CSKA Almaty": "CSKA Almaty", "FC Caspiy": "Caspiy",
    "FC Dinamo Alma-Ata": "Dinamo Alma-Ata", "FC Dynamo Alma-Ata": "Dinamo Alma-Ata", "FC Dostyk": "Dostyk (Almaty)",
    "FC Ekibastuz": "Ekibastuz", "FC Energetik-2": "Ekibastuz", "FC Ekibastuzets": "Ekibastuzets", "FC Elimai": "Yelimay",
    "FC Yelimay": "Yelimay", "FC Spartak Semey": "Yelimay", "FC Esil Bogatyr": "Kyzylzhar", "FC Kyzylzhar": "Kyzylzhar",
    "FC Gornyak": "Gornyak", "FC Irtysh Pavlodar": "Irtysh Pavlodar", "FC Jenis": "Zhenis", "FC Zhenis": "Zhenis",
    "FC Kairat": "Kairat", "FC Kaisar": "Kaisar", "FC Kazakhmys": "Kazakhmys", "FC Maktaaral": "Maktaaral",
    "FC Megasport": "Megasport", "FC Namys Almaty": "Namys Almaty", "FC Nasha Kampaniya": "Nasha Kampaniya",
    "FC Okzhetpes": "Okzhetpes", "FC Ordabasy": "Ordabasy", "FC Shakhter Karagandy": "Shakhter Karagandy",
    "FC Sunkar": "Sunkar", "FC Taraz": "Taraz", "FC Tobol": "Tobol", "FC Turan": "Turan", "FC Ulytau": "Ulytau",
    "FC Vostok": "Vostok", "FC Yassi": "Turkestan", "FC Turkestan": "Turkestan", "FC Zhetysu": "Zhetysu",
}

# código do ogol -> chave (preenchido pelos calendários; desde 2007). O 1042 é o "FC Astana" de 2007 e 2008 e o "FK
# Zhenys" desde 2024 (o FC Zhenis da Wikipédia); o 27641 é o Lokomotiv Astana de 2009 e 2010, o Astana de hoje
OGOL: dict[str, str] = {
    "1041": "Atyrau", "1042": "Zhenis", "12833": "Megasport", "12834": "Okzhetpes", "12835": "Ekibastuz",
    "12836": "Alma-Ata", "1828": "Tobol", "1829": "Aktobe", "1830": "Ordabasy", "1831": "Kairat", "1832": "Zhetysu",
    "1833": "Yelimay", "1834": "Shakhter Karagandy", "1835": "Kyzylzhar", "1836": "Taraz", "1837": "Kaisar",
    "1838": "Vostok", "1839": "Ekibastuzets", "1840": "Akzhayik", "185": "Irtysh Pavlodar", "20881": "Caspiy",
    "238264": "Altai", "239236": "Aksu", "253866": "Turan", "27641": "Astana", "28030": "Kazakhmys", "296796": "Ulytau",
    "30315": "Yelimay", "59003": "Sunkar",
}

# nome normalizado (o da RSSSF e o do ogol sem código) -> chave; os que dependem da temporada em por_temporada
PADROES: list[tuple[str, str]] = [
    (r"^(sopfk )?(kairat|kayrat|qayrat|qairat)( qtj)?( alma ata| almaty| almati)?$", "Kairat"),
    (r"^(cska( kayrat| kairat)?|kayrat cska|kairat cska)( alma ata| almaty)?$", "CSKA Almaty"),
    (r"^(aktobe|aqtobe|aktobemunay|aktobemunai|aktobey|aktyubinets|aktiubinez|aktobe lento|aqtobe lento)( lento)?"
     r"( aktyubinsk| aktiubinsk)?$", "Aktobe"),
    (r"^(akzhayik|akzhaiyk|aqjayiq|aqjaik|aq jayiq|batys|uralets|uralez|uralets arma|naryn)( oral| uralsk| ural sk)?$", "Akzhayik"),
    (r"^(aksu|aqsu|aqsw)$", "Aksu"),
    (r"^(alma ata|almaty|almati|tsesna almaty|cesna almaty)$", "Alma-Ata"),
    (r"^(altai|altay)( oskemen)?$", "Altai"),
    (r"^arman( kentau)?$", "Arman"),
    (r"^(astana|lokomotiv)( astana| nur sultan| akmola)?$", "Astana"),
    (r"^(atyrau|atirau|atiraw|atyraw)$", "Atyrau"),
    (r"^(azhar|zenit)( kokchetav| kokshetau)?$", "Azhar"),
    (r"^(karachaganak|karagachanak|bgs)( aksai| aksay)?$", "BGS"),
    (r"^(caspiy|kaspiy|kaspi|kaspii|munaishi|munaishy|munayshi|mangystau|aktau)( aktau| aqtau| aqtaw)?$", "Caspiy"),
    (r"^(dinamo|dynamo)( alma ata| almaty)?$", "Dinamo Alma-Ata"),
    (r"^dostyk alma ata$", "Dostyk (Almaty)"),
    (r"^(energetik|energetic|energetik 2)( pavlodar| yekibastuz| ekibastuz)?$", "Ekibastuz"),
    (r"^(ekibastuzets|yekibastuzets|escibastusez|eskibastusez|batyr)( nk)?( ekibastuz| yekibastuz)?$", "Ekibastuzets"),
    (r"^(gornyak|gorniak)( khromtau| hromtau)?$", "Gornyak"),
    (r"^(irtysh|yertis|ertis|ansat|traktor)( bastau)?( pavlodar)?$", "Irtysh Pavlodar"),
    (r"^(kaisar|kaysar|qaysar|qaisar)( hurricane| hurr| munai)?( kzyl orda| kyzylorda| qyzylorda| qizilorda)?$", "Kaisar"),
    (r"^(kazakhmys|qazaqmis)( satbayev| satpayev| satpaev)?$", "Kazakhmys"),
    (r"^(kyzylzhar|qyzyljar|qiziljar|kyzyl zhar|access yesil|access esil|access gg|access goldengrain|access golden grain|"
     r"yesil bogatyr|yesil bog|esil bogatyr)( sk)?( petropavlovsk| petropavl)?$", "Kyzylzhar"),
    (r"^(maktaaral|maqtaaral|makhtaaral)( atakent)?$", "Maktaaral"),
    (r"^megasport( almaty| almati)?$", "Megasport"),
    (r"^namys( alma ata| almaty)?$", "Namys Almaty"),
    (r"^(nasha kompaniya|nasha kampaniya|our company|our comapny)( akmola)?$", "Nasha Kampaniya"),
    (r"^(okzhetpes|oqjetpes|kokshetau|koksheatau|kokshe|avtomobilist|akmola|yesil kokshetau|yesil kok|yesil kokshet|esil)"
     r"( kokchetav| kokshetau| shortandy| stepnogorsk| kokshetaw| koksetaw| koksetau)?$", "Okzhetpes"),
    (r"^(ordabasy|ordabasi|arsenal skif|skif ordabasy|skif|sintez( fk)?( shnos)?|tomiris|dostyk)"
     r"( chymkent| chimkent| shimkent| shymkent| simkent| symkent| skif)?$", "Ordabasy"),
    (r"^(shakhter|shakhtyor|shahter|shaxtyor|shaxter|saxtyor|saxter|sahtor|shakhtor)( ispat karmet| ik)?"
     r"( karaganda| karagandy| qaraghandy| qaraghandi| qaragandy| qaragandi| karagamda)?$", "Shakhter Karagandy"),
    (r"^(bulat|bolat)( mst| msk| amt)?( temirtau)?$", "Shakhter-Bulat"),
    (r"^sunkar( qaskeleng| kaskelen)?$", "Sunkar"),
    (r"^(taraz|fosfor)( dzhambul| jambul| zhambyl)?$", "Taraz"),
    (r"^(tobol|tobil|tobyl|khimik|himik)( kustanai| kustanay| kostanay| kostanai| qostanay| qostanai)?$", "Tobol"),
    (r"^turan( turkistan| turkestan)?$", "Turan"),
    (r"^(yassy|yassi|montazhnik)( sairam| sayram| rahat)?( sayram| sairam| turkestan)?$", "Turkestan"),
    (r"^(ulytau|ulitaw|ulytaw|yenbek)( jezkazgan| dzheskazgan| zhezkazgan| jezqazgan)?$", "Ulytau"),
    (r"^vostok( adil| altyn)?( ust kamenogorsk| ust kanenogorsk| oskemen)?$", "Vostok"),
    (r"^(aes )?(yelimay|yelimai|elimai|elimay|spartak|semey)( semipalatinsk| semei| semey)?$", "Yelimay"),
    (r"^(zhenis|zhenys|jenis|tselinnik|selinnik|tsesna)( astana| akmola| tselinograd| selinograd| aktmolinsk| aktyubinsk)?$", "Zhenis"),
    (r"^(zhetysu|jetisu|jetisw|jetisuw|kainar|kaynar|taldykorgan)( taldy kurgan| taldykorgan| taldyqorghan| taldiqorghan|"
     r" taldyqorgan| taldiqorgan)?$", "Zhetysu"),
    (r"^zhiger( chymkent| chimkent| shimkent| shymkent)?$", "Zhiger (Shymkent)"),
]

# (sem refundados que o ogol junte num código)
FAMILIAS: list[list[str]] = []

OBSERVACAO: dict[str, str] = {
    "Zhiger (Shymkent)": ("o artigo FC Ordabasy da Wikipédia cobre o Zhiger e o SKIF-Ordabasy/Tomiris, que jogaram juntos "
                          "de 1992 a 2000 e se fundiram no Dostyk em 2000; o Zhiger fica à parte (Guilherme, 23/12/2026)"),
    "Dostyk (Almaty)": ("o Dostyk de Almaty (1993); \"FC Dostyk\" na Wikipédia vai para a lista de finais da Copa do "
                        "Cazaquistão; o Dostyk de Shymkent (2000 a 2002) é o Ordabasy"),
    "Akmola (Stepnogorsk)": ("o time de Shortandy e Stepnogorsk (Avtomobilist em 1997, Khimik em 1998, Akmola em 1999), à "
                             "parte do Okzhetpes de Kokshetau: em 1999 eram dois times, um em cada divisão (Wikipédia ru "
                             "2000); a Wikipédia en liga os dois ao FC Okzhetpes (Guilherme, 26/12/2026, D-239)"),
    "Elimai": ("o Elimai de 2024 a 2026, clube fundado em 2022 (Wikipédia ru: \"Елимай (футбольный клуб, 2022)\"), à parte "
               "do Yelimay/Spartak Semey de 1992 a 2014; a Wikipédia en redireciona o FC Elimai ao FC Yelimay (Guilherme, "
               "26/12/2026, D-233)"),
}

# nome de exibição que não é a chave (D-35: nome único no banco; KAZ1-015)
EXIBICAO: dict[str, str] = {"Altai": "Altai (Oskemen)"}


def por_temporada(c: str | None, t: str | None) -> str | None:
    """O "Astana" das fontes sem link: o Zhenis (o FK Astana de 1964) até 2008, o Astana (o de 2009) desde 2009. (Os outros
    nomes que mudam de clube com a temporada ficam em esd(): "Khimik" é o Tobol até 1994 e o Okzhetpes em 1998;
    "Metallist" é o Kyzylzhar em 1992 e o Ulytau depois; "Dostyk" é o Dostyk de Almaty em 1993 e o Ordabasy de 2000 a
    2002. D-239: o "Okzhetpes" de 1997 a 1999 é o Akmola de Stepnogorsk; D-233: o "Yelimay" desde 2022 é o Elimai.)"""
    if not t or c is None:
        return c
    a = int(t[:4])
    if c == "Astana" and a < 2009:
        return "Zhenis"
    if c == "Okzhetpes" and 1997 <= a <= 1999:   # D-239: o time de Shortandy/Stepnogorsk
        return "Akmola (Stepnogorsk)"
    if c == "Yelimay" and a >= 2022:              # D-233: o Elimai de 2022
        return "Elimai"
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
    """O alvo do link; a âncora ("FC Ordabasy#Zhiger", "FC Irtysh Pavlodar#Ansat") sai, menos a do Zhiger, que é a chave
    à parte. O link "FC Ordabasy" com o nome "Zhiger" (1992 e 1993) também é o Zhiger."""
    if not alvo:
        return None
    a, _, ancora = alvo.strip().partition("#")
    if a == "FC Ordabasy" and (ancora == "Zhiger" or _normal(nome or "").startswith("zhiger")):
        return "Zhiger (Shymkent)"
    return por_temporada(LINKS.get(a, a if a in CLUBES else None), temporada)


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    c = None
    for x in (n, re.sub(r"^(?:fk|fc|sk)\s+|\s+(?:fk|fc|sk)$", "", n)):
        c = c or _INDICE.get(x)
        if c is None:
            c = next((y for pp, y in _PADROES if pp.search(x)), None)
    a = int(temporada[:4]) if temporada else None
    if a == 1993 and n.startswith("dostyk"):
        c = "Dostyk (Almaty)"
    if a and re.match(r"^metallist( petropavlovsk| zhezkazgan| dzheskazgan)?$", n):
        c = "Kyzylzhar" if a == 1992 else "Ulytau"
    if a == 1998 and re.match(r"^(khimik|himik)( stepnogorsk)?$", n):
        c = "Okzhetpes"
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return por_temporada(OGOL.get(str(codigo)), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return EXIBICAO.get(chave_clube, chave_clube)


def cidade(chave_clube: str) -> str | None:
    return CLUBES.get(chave_clube, [None])[0]
