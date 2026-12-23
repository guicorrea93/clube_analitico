"""Cadastro dos clubes bielorrussos (blr-1).

Chave: o nome de exibição no painel, o nome do artigo da Wikipédia sem a sigla (FC) e sem o ano dos refundados ("Dinamo
Minsk", "BATE Borisov", "Shakhtyor Soligorsk"; "Rechitsa", artigo FC Rechitsa-2014, o Vedrich de 1992 a 2001;
"Lokomotiv Vitebsk", artigo FC Lokomotiv Vitebsk (1986), o SKB-Lokomotiv; "Luch Minsk", artigo FC Luch Minsk (2012);
"Mikashevichi", artigo FC Mikashevichi, o Granit; "SKA-1938 Minsk", artigo FC SKA-1938 Minsk, o Zvezda-BGU e o
Energetik-BGU; "Football Center Brest", artigo Football Center Brest, o Rukh Brest de 2020 e 2021). País: BLR.

Identidade (Guilherme, 23/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 23/12/2026): o FC Dinamo Brest (1992 a 2018) com o FC Dynamo Brest (o FK Brest de 2012
também); o FC SKB-Lokomotiv Vitebsk e o FC Lokomotiv Vitebsk (defunct) com o FC Lokomotiv Vitebsk (1986); o FC
Energetik-BGU Minsk com o FC SKA-1938 Minsk; o FC Rukh Brest com o Football Center Brest; o FC Granit Mikashevichi com o FC
Mikashevichi; o FC SKVICH Minsk (o Lokomotiv Minsk de 2003 a 2008) com o FC SKVICh Minsk. Separados, por serem artigos
diferentes: o FC Dnepr Mogilev e o FC Dnyapro Mogilev (só em 2019, depois da fusão com o Luch Minsk); o FC Vitebsk (KIM,
Dvina, Lokomotiv-96, Lokomotiv) e o FC Lokomotiv Vitebsk (1986); o FC Vitebsk e o FC Maxline Vitebsk (o ML Vitebsk,
campeão de 2025 e 2026); o FC Bobruisk (Traktor, Fandok) e o FC Belshina Bobruisk (Shinnik); o FC Dinamo-93 Minsk (o
Belarus Minsk de 1992/93) e o FC Dinamo Minsk; o FC Torpedo Minsk e o FC Torpedo Mogilev. O MTZ-RIPA e o Partizan são o
mesmo artigo (FC Partizan Minsk), como o MPKC e o Slavia Mozyr.

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve em russo
transliterado até 1999, "Dinamo Mi", "Lok 96", "Torpedo Mo", e depois em bielorrusso: "Dynama Mensk", "Tarpeda Zhodzina",
"Lakamatyu-96", "Nyoman Hrodna" e, desde 2018, no alfabeto latino bielorrusso, "Šachcior", "BielŠyna", "Pramień" (o
Luch), "Islač", "Viciebsk"). "Lokomotiv Vitebsk", "Lakamatyu", "Dniapro" e "Tarpeda" mudam de clube com a temporada
(esd).
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "Arsenal Dzerzhinsk": ["Dzerzhinsk", "BLR"], "Ataka Minsk": ["Minsk", "BLR"], "BATE Borisov": ["Borisov", "BLR"],
    "Baranovichi": ["Baranovichi", "BLR"], "Belshina Bobruisk": ["Bobruisk", "BLR"], "Bobruisk": ["Bobruisk", "BLR"],
    "Darida Minsk Raion": ["Minsk Raion", "BLR"], "Dinamo Minsk": ["Minsk", "BLR"], "Dinamo-93 Minsk": ["Minsk", "BLR"],
    "Dnepr Mogilev": ["Mogilev", "BLR"], "Dnyapro Mogilev": ["Mogilev", "BLR"], "Dynamo Brest": ["Brest", "BLR"],
    "Football Center Brest": ["Brest", "BLR"], "Gomel": ["Gomel", "BLR"], "Gorodeya": ["Gorodeya", "BLR"],
    "Isloch Minsk Raion": ["Minsk Raion", "BLR"], "Kommunalnik Slonim": ["Slonim", "BLR"],
    "Krumkachy Minsk": ["Minsk", "BLR"], "Lida": ["Lida", "BLR"], "Lokomotiv Vitebsk": ["Vitebsk", "BLR"],
    "Luch Minsk": ["Minsk", "BLR"], "Maxline Vitebsk": ["Vitebsk", "BLR"], "Mikashevichi": ["Mikashevichi", "BLR"],
    "Minsk": ["Minsk", "BLR"], "Molodechno": ["Molodechno", "BLR"], "Naftan Novopolotsk": ["Novopolotsk", "BLR"],
    "Neman Grodno": ["Grodno", "BLR"], "Osipovichi": ["Osipovichi", "BLR"], "Partizan Minsk": ["Minsk", "BLR"],
    "Rechitsa": ["Rechitsa", "BLR"], "SKA-1938 Minsk": ["Minsk", "BLR"], "SKVICh Minsk": ["Minsk", "BLR"],
    "Savit Mogilev": ["Mogilev", "BLR"], "Shakhtyor Soligorsk": ["Soligorsk", "BLR"], "Slavia Mozyr": ["Mozyr", "BLR"],
    "Slutsk": ["Slutsk", "BLR"], "Smolevichi": ["Smolevichi", "BLR"], "Smorgon": ["Smorgon", "BLR"],
    "Sputnik Rechitsa": ["Rechitsa", "BLR"], "Starye Dorogi": ["Starye Dorogi", "BLR"], "Torpedo Minsk": ["Minsk", "BLR"],
    "Torpedo Mogilev": ["Mogilev", "BLR"], "Torpedo-BelAZ Zhodino": ["Zhodino", "BLR"],
    "Transmash Mogilev": ["Mogilev", "BLR"], "Vitebsk": ["Vitebsk", "BLR"],
}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas) -> chave
LINKS = {
    "FC Arsenal Dzerzhinsk": "Arsenal Dzerzhinsk", "FC Ataka Minsk": "Ataka Minsk", "FC BATE Borisov": "BATE Borisov",
    "FC Baranovichi": "Baranovichi", "FC Belshina Bobruisk": "Belshina Bobruisk", "FC Bobruisk": "Bobruisk",
    "FC Darida Minsk Raion": "Darida Minsk Raion", "FC Dinamo Brest": "Dynamo Brest", "FC Dynamo Brest": "Dynamo Brest",
    "FC Dinamo Minsk": "Dinamo Minsk", "FC Dinamo-93 Minsk": "Dinamo-93 Minsk", "FC Dnepr Mogilev": "Dnepr Mogilev",
    "FC Dnyapro Mogilev": "Dnyapro Mogilev", "FC Energetik-BGU Minsk": "SKA-1938 Minsk", "FC SKA-1938 Minsk": "SKA-1938 Minsk",
    "FC Gomel": "Gomel", "FC Gorodeya": "Gorodeya", "FC Granit Mikashevichi": "Mikashevichi", "FC Mikashevichi": "Mikashevichi",
    "FC Isloch Minsk Raion": "Isloch Minsk Raion", "FC Kommunalnik Slonim": "Kommunalnik Slonim",
    "FC Krumkachy Minsk": "Krumkachy Minsk", "FC Lida": "Lida", "FC Lokomotiv Vitebsk (1986)": "Lokomotiv Vitebsk",
    "FC Lokomotiv Vitebsk (defunct)": "Lokomotiv Vitebsk", "FC SKB-Lokomotiv Vitebsk": "Lokomotiv Vitebsk",
    "FC Luch Minsk (2012)": "Luch Minsk", "FC Maxline Vitebsk": "Maxline Vitebsk", "FC Minsk": "Minsk",
    "FC Molodechno": "Molodechno", "FC Naftan Novopolotsk": "Naftan Novopolotsk", "FC Neman Grodno": "Neman Grodno",
    "FC Osipovichi": "Osipovichi", "FC Partizan Minsk": "Partizan Minsk", "FC Rechitsa-2014": "Rechitsa",
    "FC Rukh Brest": "Football Center Brest", "Football Center Brest": "Football Center Brest",
    "FC SKVICH Minsk": "SKVICh Minsk", "FC SKVICh Minsk": "SKVICh Minsk", "FC Savit Mogilev": "Savit Mogilev",
    "FC Shakhtyor Soligorsk": "Shakhtyor Soligorsk", "FC Slavia Mozyr": "Slavia Mozyr", "FC Slutsk": "Slutsk",
    "FC Smolevichi": "Smolevichi", "FC Smorgon": "Smorgon", "FC Sputnik Rechitsa": "Sputnik Rechitsa",
    "FC Starye Dorogi": "Starye Dorogi", "FC Torpedo Minsk": "Torpedo Minsk", "FC Torpedo Mogilev": "Torpedo Mogilev",
    "FC Torpedo-BelAZ Zhodino": "Torpedo-BelAZ Zhodino", "FC Transmash Mogilev": "Transmash Mogilev", "FC Vitebsk": "Vitebsk",
}

# código do ogol -> chave (preenchido pelos calendários; desde 1999)
OGOL: dict[str, str] = {
    "180": "BATE Borisov", "1035": "Dinamo Minsk", "1036": "Neman Grodno", "1789": "Gomel",
    "1790": "Torpedo-BelAZ Zhodino", "1791": "Shakhtyor Soligorsk", "1793": "Naftan Novopolotsk",
    "1794": "Dnepr Mogilev", "1795": "Belshina Bobruisk", "1796": "Dynamo Brest", "1798": "Darida Minsk Raion",
    "1799": "Slavia Mozyr", "1800": "SKVICh Minsk", "1801": "Molodechno", "5780": "Partizan Minsk", "7737": "Vitebsk",
    "8906": "Smorgon", "8907": "Minsk", "12524": "Mikashevichi", "12525": "Savit Mogilev", "28028": "Vitebsk",
    "29789": "Lida", "52023": "Baranovichi", "60275": "Gorodeya", "64474": "Slutsk", "83110": "Smolevichi",
    "102184": "Isloch Minsk Raion", "105254": "Krumkachy Minsk", "111890": "Osipovichi", "111894": "Torpedo Minsk",
    "111895": "Torpedo Mogilev", "111900": "Luch Minsk", "231779": "SKA-1938 Minsk", "238635": "Sputnik Rechitsa",
    "239291": "Dnepr Mogilev", "239682": "Football Center Brest", "252864": "Maxline Vitebsk",
    "253897": "Arsenal Dzerzhinsk", "253899": "Kommunalnik Slonim", "374940": "Rechitsa",
}

# nome normalizado (o da RSSSF e o do ogol sem código) -> chave; os que dependem da temporada em esd()
PADROES: list[tuple[str, str]] = [
    (r"^(dinamo|dynamo|dynama) (m|mi|mn|men|mensk|min|minsk)( minsk)?$", "Dinamo Minsk"),
    (r"^(dinamo|dynamo|dynama) ?(b|br|ber|brest)( brest)?$|^fk brest$", "Dynamo Brest"),
    (r"^(dinamo|dynamo|dynama) ?93( minsk)?$|^belarus minsk$", "Dinamo-93 Minsk"),
    (r"^(dnepr|dnjepr)( transmash| transm| t| tr)?( mogilev| mogilyov| mahilyou)?$|^dnyapro tr( mahilyou)?$", "Dnepr Mogilev"),
    (r"^(dnyapro|dniapro)( mahilyou| mahiliou| mogilev)?$", "Dnepr Mogilev"),
    (r"^(torpedo|tarpeda|tarpieda)( mi| minsk| maz| ska)( minsk)?$", "Torpedo Minsk"),
    (r"^(torpedo|tarpeda|tarpieda)( mo| mogilev| mogilyov| kadino| kadz| kadzina)( mogilev| mogilyov| mahilyou)?$",
     "Torpedo Mogilev"),
    (r"^(belaz|torpedo|tarpeda|tarpieda)( zh| zhodz| zhodzina| zhodino| zodzina| belaz| bielaz| bie| baz)?"
     r"( zhodino| zhodzina| zodzina)?$", "Torpedo-BelAZ Zhodino"),
    (r"^bate( borisov| barysau)?$", "BATE Borisov"),
    (r"^(belshina|belshyna|belsyna|bielsyna|shinnik)( bobruisk| bobruysk| babruisk| babruysk| babrujsk)?$", "Belshina Bobruisk"),
    (r"^(fc |fk )?(bobruysk|bobruisk)$|^(fandok|traktor) (bobruisk|bobruysk)$", "Bobruisk"),
    (r"^(daryda|darida)( kuntsaushchyna| minski rayon| minsk raion)?$", "Darida Minsk Raion"),
    (r"^(fc |fk )?(gomel|homel|homiel|hhomel)$|^(gomselmash|gomsel mash) gomel$", "Gomel"),
    (r"^(fc |fk )?(haradzeya|haradzieja|gorodeya)$", "Gorodeya"),
    (r"^(hranit|granit)( mikashevichy| mikashevichi)?$", "Mikashevichi"),
    (r"^(fk |fc )?(isloch|islac)( minsk district| minsk raion)?$", "Isloch Minsk Raion"),
    (r"^(kommunalnik|kamunalnik)( slonim)?$|^(fc )?slonim( 2017)?$", "Kommunalnik Slonim"),
    (r"^krumkachy( minsk)?$", "Krumkachy Minsk"),
    (r"^(fc |fk )?lida$|^(obuvshchik|obuvschik|obuvschchik|obuvshik)( lida)?$", "Lida"),
    (r"^skb lokomotiv vitebsk$", "Lokomotiv Vitebsk"),
    (r"^(pramien|luch)( minsk)?$", "Luch Minsk"),
    (r"^ml( vitsebsk| viciebsk| vitebsk)?$|^maxline vitebsk$", "Maxline Vitebsk"),
    (r"^(fc |fk )?minsk$", "Minsk"),
    (r"^(fc |fk )?(molodechno|maladzechna|maladziecna)( 2000| 2018)?$|^metallurg molodechno$", "Molodechno"),
    (r"^naftan( devon)?( novopolotsk| navapolatsk| navapolack)?$", "Naftan Novopolotsk"),
    (r"^(neman|nyoman|nioman)( b| belc| belcard)?( grodno| hrodna)?$|^khimik grodno$", "Neman Grodno"),
    (r"^(svisloch krovlya|svislach kroulya)( osipovichi| asipovichy)?$|^osipovichy?$", "Osipovichi"),
    (r"^(mtz ripa|mtz ripo|partizan)( minsk)?$", "Partizan Minsk"),
    (r"^(vedrich|vedrych)( 97)?( rechitsa| rechitza| rechtisa| rechytsa)?$|^rechitsa 2014( 2019)?$", "Rechitsa"),
    (r"^(ruch|rukh)( brest)?$", "Football Center Brest"),
    (r"^(zvyazda|zvezda)( va)? (bdu|bgu)( minsk)?$|^(enerhetyk|enierhietyk|energetik)( bdu| bgu)?( minsk)?$",
     "SKA-1938 Minsk"),
    (r"^(lakamatyu|lyakamatyu|lokomotiv) m(insk)?$", "SKVICh Minsk"),
    (r"^savit( mahilyou| mogilev)?$", "Savit Mogilev"),
    (r"^(shakhtyor|shahtyor|shakhtjor|shakhter|shakter|shakhtar|shakhtsyor|shakthsyor|shaktsyor|sachcior)"
     r"( soligorsk| salihorsk| solihorsk)?$", "Shakhtyor Soligorsk"),
    (r"^(mpkc|slavia|slavija|slaviya)( m| mozyr| mazyr)?$", "Slavia Mozyr"),
    (r"^(fc |fk )?(slutsk|sluck)( 2024)?$", "Slutsk"),
    (r"^(fc )?(smaliavicy|smolevichi)( sti)?$", "Smolevichi"),
    (r"^(fc |fk )?(smorhon|smarhon|smorgon)$", "Smorgon"),
    (r"^spadaroznik( recyca)?$", "Sputnik Rechitsa"),
    (r"^stroitel( st ?dorogi| starye dorogi)?$", "Starye Dorogi"),
    (r"^transmash( mogilyov| mogilev)?$", "Transmash Mogilev"),
    (r"^(kim|dvina)( vitebsk)?$|^(lok|lokomotiv|lakamatyu|lakamatyv|lakamatyw) ?96( vitebsk| vitsebsk)?$|"
     r"^(fc |fk )?(vitsebsk|viciebsk|vitebsk)$|^(lakamatyu|lyakamatyu) v(itsebsk)?$", "Vitebsk"),
    (r"^ataka( aura)?( minsk)?$", "Ataka Minsk"),
    (r"^(arsienal|arsenal)( dziarzynsk| dzyarzhynsk| dzerzhinsk)?$", "Arsenal Dzerzhinsk"),
    (r"^(fc )?baranavicy$", "Baranovichi"),
]

# (sem refundados que o ogol junte num código)
FAMILIAS: list[list[str]] = []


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
    """O nome das fontes sem link. Os que mudam de clube com a temporada: "Lokomotiv Vitebsk" é o Lokomotiv (1986) até
    1994/95 e o FC Vitebsk depois; "Lakamatyu" sozinho é o FC Vitebsk (Lokomotiv-96) em 1999 a 2002 e 2004 e o SKVICh
    (Lokomotiv Minsk) em 2003, 2005, 2006 e 2008; "Dniapro"/"Dnyapro" é o FC Dnyapro Mogilev em 2019 e o FC Dnepr Mogilev
    nos outros anos."""
    n = _normal(nome)
    a = int(temporada[:4]) if temporada else None
    c = None
    for x in (n, re.sub(r"^(?:fk|fc)\s+", "", n)):
        c = c or _INDICE.get(x)
        if c is None:
            c = next((y for pp, y in _PADROES if pp.search(x)), None)
    if re.fullmatch(r"lokomotiv vitebsk", n):
        c = "Lokomotiv Vitebsk" if a and a < 1996 else "Vitebsk"
    if re.fullmatch(r"(lakamatyu|lyakamatyu)", n) and a:
        c = "Vitebsk" if a in (1999, 2000, 2001, 2002, 2004) else "SKVICh Minsk"
    if c == "Dnepr Mogilev" and a == 2019:
        c = "Dnyapro Mogilev"
    return c if c in CLUBES else None


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    c = OGOL.get(str(codigo))
    if c == "Dnepr Mogilev" and temporada and temporada[:4] == "2019":
        return "Dnyapro Mogilev"
    return c


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
