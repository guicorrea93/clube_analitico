"""Cadastro dos clubes do campeonato soviético (urs-1), 1936 a 1991.

Chave: o nome de exibição no painel, o título do artigo da Wikipédia (en) sem a sigla (FC, PFC, FK, SC, JK) e sem o ano.
Os clubes que já estão noutro cadastro ficam com a chave de lá: "CSKA Moscow", "Dynamo Moscow", "Spartak Moscow",
"Lokomotiv Moscow", "Torpedo Moscow", "Zenit Saint Petersburg", "Krylia Sovetov Samara", "Rotor Volgograd", "Ural
Yekaterinburg", "Shinnik Yaroslavl", "Fakel Voronezh", "Kuban Krasnodar", "Spartak Vladikavkaz"
(clubes_rus.py); "Dynamo Kyiv", "Shakhtar Donetsk", "Metalist Kharkiv", "Chornomorets Odesa", "Dnipro", "Zorya
Luhansk", "Karpaty Lviv", "Tavriya Simferopol", "Metalurh Zaporizhzhia", "SC Odesa" (clubes_ukr.py); "Dinamo Tbilisi",
"Torpedo Kutaisi", "Guria Lanchkhuti", "Locomotive Tbilisi" (clubes_geo.py); "Dinamo Minsk"
(clubes_blr.py); "Ararat Yerevan" (clubes_arm.py); "Neftçi Bakı", "Kəpəz" (clubes_aze.py); "Kairat" (clubes_kaz.py);
"Zimbru Chișinău" (clubes_mda.py); "Žalgiris" (clubes_ltu.py); "Daugava Riga" (o clube soviético, à parte do "Daugava
Rīga (2003)"; clubes_lva.py); "Tallinna Kalev" (clubes_est.py); "Pakhtakor" (coleta/uzb-1/clubes_uzb.py) e "Pamir
Dushanbe" (coleta/tjk-1/clubes_tjk.py, o Pamir de 1992 a 1995, que o cadastro do agente da Ásia separa do CSKA Pamir; o
link da Wikipédia do Pamir soviético leva ao artigo do CSKA Pamir). País: o de hoje (RUS, UKR, GEO, BLR, ARM, AZE,
KAZ, UZB, TJK, MDA, LTU, LVA, EST), como no yug-1; o Tavriya Simferopol fica com UKR, como no ukr-1. Cidade: a de hoje
(Leningrado = São Petersburgo, Stalingrado = Volgograd, Kuibyshev = Samara, Gorky = Nizhny Novgorod, Sverdlovsk =
Yekaterinburg, Stalino = Donetsk, Voroshilovgrad = Luhansk, Kishinev = Chișinău, Alma-Ata = Almaty, Kirovabad = Ganja).

Identidade (Guilherme, 23/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 23/12/2026, em data/coleta/urs-1/wikipedia/_redirecionamentos.json). Pelos
redirecionamentos e pelos links das tabelas, são o mesmo clube: CDKA, CDSA, CSK MO e CSKA (PFC CSKA Moscow); Stalinets
Leningrad e Zenit Leningrad (FC Zenit Saint Petersburg; a RSSSF de 1940: "Stalinets Leningrad merged with Group B side
Zenit Leningrad"; em 1938 os dois jogaram a mesma temporada: o Stalinets é o Zenit de hoje e o Zenit de 1938, que se
juntou a ele, fica à parte, "Zenit Leningrad", como os clubes da mesma época no mesmo artigo do lux-1); Krasnaya Zarya
e Elektrik Leningrad (FC Elektrosila Leningrad, à parte do Zenit); Metallurg Moskva (FC Serp i Molot Moscow); Traktor
e Torpedo Stalingrad (FC Rotor Volgograd); Krylya Sovetov e Zenit Kuibyshev (PFC Krylia Sovetov Samara; a RSSSF de
1953: "Krylya Sovetov Kuibyshev changed name to Zenit"); SKVO e SKA Rostov-na-Donu (FC SKA Rostov-on-Don); UralMash Sverdlovsk (FC Ural Yekaterinburg); Torpedo Gorkiy (FC Torpedo NN Nizhny Novgorod, exibição
"Torpedo Nizhny Novgorod", URS1-007); Trud Voronezh (FC Fakel Voronezh); Spartak Orjonikidze (FC Spartak Vladikavkaz);
Stakhanovets e Shakhtyor Stalino e Shakhtyor Donetsk (FC Shakhtar Donetsk); Avangard Kharkov e Metallist Kharkov (FC
Metalist Kharkiv); Zarya Lugansk e Zarya Voroshilovgrad (FC Zorya Luhansk); Dnepr Dnepropetrovsk (FC Dnipro); SKA Odessa
(SC Odesa); Dinamo, Spartak e Belarus Minsk (FC Dinamo Minsk); Dinamo e Spartak Yerevan e Ararat (FC Ararat Yerevan;
o "Dinamo Yerevan" do arm-1 é outro clube, dos anos 1990); Neftyanik e Neftchi Baku (Neftçi PFK); Dinamo Kirovabad
(Kəpəz); Temp Baku (Stroitel Baku); Burevestnik, Moldova e Nistru Kishinev (FC Zimbru Chișinău); Spartak e Žalgiris
Vilnius (FK Žalgiris); Lokomotiv Tbilisi (FC Locomotive Tbilisi); Kalev Tallinn (JK Tallinna Kalev). O Dinamo Leningrad
(FC Dynamo Saint Petersburg) é à parte do Zenit.

Refundação = outro clube (D-230, Guilherme, 26/12/2026: a D-29 a vale mesmo quando a Wikipédia en tem um artigo só): o
Volga de Gorky de 1964 (clube de 1963, dissolvido em 1984; o artigo en "FC Volga Nizhny Novgorod": "The team was disbanded
in 1984. In 1998, a new club called FC Elektronika Nizhny Novgorod was founded") é "Volga Gorky", à parte do "Volga Nizhny
Novgorod" do rus-1 (o clube de 1998); o Spartak Tbilisi de 1950 e 1951 (clube de 1946, dissolvido nos anos 1980; a
Wikipédia ru: "основан 1946, 2002"; "1948—1980-е (расформирован)") é "Spartak Tbilisi (1946)", à parte do "Spartaki
Tbilisi" do geo-1 (o clube refundado em 2002). O Dinamo Odessa de 1938 e 1939 fica à parte do Chornomorets (D-236 A: o
Dinamo foi dissolvido em 1940; o artigo en "FC Dynamo Odesa" é próprio).

Links vermelhos (sem artigo), com a chave pelo nome do link, como no est-1: "Admiralteyets Leningrad" (também
"Admiralteets" e "Admiralteet" nos links: um clube só), "Trudovyye Rezervy Leningrad", "Burevestnik Moscow", "Pishchevik
Moscow", "Stalinets Moscow", "Dynamo Rostov-on-Don", "ODO Sverdlovsk" e "VMS Moscow". O "Krylia Sovetov Moscow" de 1938 e
1940 ("FC Krylia Sovetov Moscow") e o de 1945 a 1948 ("SC Krylia Sovetov Moscow") são links vermelhos de grafias
diferentes para o mesmo time (a RSSSF chama de "Krylya Sovetov Moskva" de 1938 a 1948): um clube só. O MVO (o time do
distrito militar de Moscou, que jogou 1952 como "Kalinin", a seleção da cidade de Kalinin, e 1953 já em Moscou) não tem
link nem artigo: "MVO Moscow".

Nas fontes sem link: ALIAS (nome da RSSSF normalizado -> chave) e OGOL (código do ogol -> chave). Os nomes curtos das
rodadas da RSSSF ("Dinamo K", "SKA R/D", "Spartak Orj") o importador acha entre os clubes da temporada.
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    # Rússia
    "CSKA Moscow": ["Moscou", "RUS"], "Dynamo Moscow": ["Moscou", "RUS"], "Spartak Moscow": ["Moscou", "RUS"],
    "Lokomotiv Moscow": ["Moscou", "RUS"], "Torpedo Moscow": ["Moscou", "RUS"],
    "Zenit Saint Petersburg": ["São Petersburgo", "RUS"], "Zenit Leningrad": ["São Petersburgo", "RUS"],
    "Dynamo Saint Petersburg": ["São Petersburgo", "RUS"],
    "Elektrosila Leningrad": ["São Petersburgo", "RUS"], "Spartak Leningrad": ["São Petersburgo", "RUS"],
    "Admiralteyets Leningrad": ["São Petersburgo", "RUS"], "Trudovyye Rezervy Leningrad": ["São Petersburgo", "RUS"],
    "Krylia Sovetov Moscow": ["Moscou", "RUS"], "Krylia Sovetov Samara": ["Samara", "RUS"],
    "Rotor Volgograd": ["Volgograd", "RUS"], "Serp i Molot Moscow": ["Moscou", "RUS"],
    "Burevestnik Moscow": ["Moscou", "RUS"], "Pishchevik Moscow": ["Moscou", "RUS"], "Stalinets Moscow": ["Moscou", "RUS"],
    "Dynamo Rostov-on-Don": ["Rostov-on-Don", "RUS"], "SKA Rostov-on-Don": ["Rostov-on-Don", "RUS"],
    "VVS Moscow": ["Moscou", "RUS"], "VMS Moscow": ["Moscou", "RUS"], "MVO Moscow": ["Moscou", "RUS"],
    "ODO Sverdlovsk": ["Yekaterinburg", "RUS"], "Ural Yekaterinburg": ["Yekaterinburg", "RUS"],
    "Torpedo Nizhny Novgorod": ["Nizhny Novgorod", "RUS"], "Volga Gorky": ["Nizhny Novgorod", "RUS"],
    "Shinnik Yaroslavl": ["Yaroslavl", "RUS"], "Fakel Voronezh": ["Voronezh", "RUS"],
    "Kuban Krasnodar": ["Krasnodar", "RUS"], "Spartak Vladikavkaz": ["Vladikavkaz", "RUS"],
    # Ucrânia
    "Dynamo Kyiv": ["Kyiv", "UKR"], "Shakhtar Donetsk": ["Donetsk", "UKR"], "Metalist Kharkiv": ["Kharkiv", "UKR"],
    "Chornomorets Odesa": ["Odesa", "UKR"], "Dnipro": ["Dnipro", "UKR"], "Zorya Luhansk": ["Luhansk", "UKR"],
    "Karpaty Lviv": ["Lviv", "UKR"], "Tavriya Simferopol": ["Simferopol", "UKR"],
    "Metalurh Zaporizhzhia": ["Zaporizhzhia", "UKR"], "SC Odesa": ["Odesa", "UKR"], "Dynamo Odesa": ["Odesa", "UKR"],
    "Lokomotyv Kharkiv": ["Kharkiv", "UKR"], "Lokomotyv Kyiv": ["Kyiv", "UKR"], "Silmash Kharkiv": ["Kharkiv", "UKR"],
    "Spartak Kharkiv": ["Kharkiv", "UKR"],
    # Geórgia
    "Dinamo Tbilisi": ["Tbilisi", "GEO"], "Torpedo Kutaisi": ["Kutaisi", "GEO"], "Guria Lanchkhuti": ["Lanchkhuti", "GEO"],
    "Locomotive Tbilisi": ["Tbilisi", "GEO"], "Spartak Tbilisi (1946)": ["Tbilisi", "GEO"],
    # Belarus, Armênia, Azerbaijão, Cazaquistão, Uzbequistão, Tajiquistão, Moldávia, Lituânia, Letônia, Estônia
    "Dinamo Minsk": ["Minsk", "BLR"], "Ararat Yerevan": ["Yerevan", "ARM"], "Neftçi Bakı": ["Baku", "AZE"],
    "Kəpəz": ["Ganja", "AZE"], "Stroitel Baku": ["Baku", "AZE"], "Kairat": ["Almaty", "KAZ"],
    "Pakhtakor": ["Tashkent", "UZB"], "Pamir Dushanbe": ["Dushanbe", "TJK"], "Zimbru Chișinău": ["Chișinău", "MDA"],
    "Žalgiris": ["Vilnius", "LTU"], "Daugava Riga": ["Riga", "LVA"], "Tallinna Kalev": ["Tallinn", "EST"],
}

# destino do link da Wikipédia (depois do redirecionamento) -> chave
LINKS = {
    "PFC CSKA Moscow": "CSKA Moscow", "FC Dynamo Moscow": "Dynamo Moscow", "FC Spartak Moscow": "Spartak Moscow",
    "FC Lokomotiv Moscow": "Lokomotiv Moscow", "FC Torpedo Moscow": "Torpedo Moscow",
    "FC Zenit Saint Petersburg": "Zenit Saint Petersburg", "FC Dynamo Saint Petersburg": "Dynamo Saint Petersburg",
    "FC Elektrosila Leningrad": "Elektrosila Leningrad", "FC Spartak Leningrad": "Spartak Leningrad",
    "Admiralteyets Leningrad": "Admiralteyets Leningrad", "Admiralteets Leningrad": "Admiralteyets Leningrad",
    "Admiralteet Leningrad": "Admiralteyets Leningrad",
    "FC Trudovyye Rezervy Leningrad": "Trudovyye Rezervy Leningrad",
    "FC Krylia Sovetov Moscow": "Krylia Sovetov Moscow", "SC Krylia Sovetov Moscow": "Krylia Sovetov Moscow",
    "PFC Krylia Sovetov Samara": "Krylia Sovetov Samara", "FC Rotor Volgograd": "Rotor Volgograd",
    "FC Serp i Molot Moscow": "Serp i Molot Moscow", "FC Burevestnik Moscow": "Burevestnik Moscow",
    "FC Pishchevik Moscow": "Pishchevik Moscow", "FC Stalinets Moscow": "Stalinets Moscow",
    "FC Dynamo Rostov-on-Don": "Dynamo Rostov-on-Don", "FC SKA Rostov-on-Don": "SKA Rostov-on-Don",
    "VVS Moscow": "VVS Moscow", "VMS Moscow": "VMS Moscow", "ODO Sverdlovsk": "ODO Sverdlovsk",
    "FC Ural Yekaterinburg": "Ural Yekaterinburg", "FC Uralmash Sverdlovsk": "Ural Yekaterinburg",
    # (D-230: o link do Volga de 1964 e o do Spartak Tbilisi de 1950-1951 levam ao artigo do clube refundado; na urs-1, o
    # clube soviético, com chave própria)
    "FC Torpedo NN Nizhny Novgorod": "Torpedo Nizhny Novgorod", "FC Volga Nizhny Novgorod": "Volga Gorky",
    "FC Shinnik Yaroslavl": "Shinnik Yaroslavl", "FC Fakel Voronezh": "Fakel Voronezh",
    "FC Kuban Krasnodar": "Kuban Krasnodar", "FC Spartak Vladikavkaz": "Spartak Vladikavkaz",
    "FC Dynamo Kyiv": "Dynamo Kyiv", "FC Shakhtar Donetsk": "Shakhtar Donetsk", "FC Metalist Kharkiv": "Metalist Kharkiv",
    "FC Chornomorets Odesa": "Chornomorets Odesa", "FC Dnipro": "Dnipro", "FC Zorya Luhansk": "Zorya Luhansk",
    "FC Karpaty Lviv": "Karpaty Lviv", "SC Tavriya Simferopol": "Tavriya Simferopol",
    "FC Metalurh Zaporizhzhia": "Metalurh Zaporizhzhia", "SC Odesa": "SC Odesa", "FC Dynamo Odesa": "Dynamo Odesa",
    "FC Lokomotyv Kharkiv": "Lokomotyv Kharkiv", "FC Lokomotyv Kyiv": "Lokomotyv Kyiv",
    "FC Silmash Kharkiv": "Silmash Kharkiv", "FC Spartak Kharkiv": "Spartak Kharkiv",
    "FC Dinamo Tbilisi": "Dinamo Tbilisi", "FC Torpedo Kutaisi": "Torpedo Kutaisi", "FC Guria Lanchkhuti": "Guria Lanchkhuti",
    "FC Locomotive Tbilisi": "Locomotive Tbilisi", "FC Spartaki Tbilisi": "Spartak Tbilisi (1946)",
    "FC Dinamo Minsk": "Dinamo Minsk", "FC Ararat Yerevan": "Ararat Yerevan", "Neftçi PFK": "Neftçi Bakı",
    "Kapaz PFK": "Kəpəz", "Stroitel Baku": "Stroitel Baku", "FC Kairat": "Kairat", "Pakhtakor FC": "Pakhtakor",
    "CSKA Pamir Dushanbe": "Pamir Dushanbe", "FC Zimbru Chișinău": "Zimbru Chișinău", "FK Žalgiris": "Žalgiris",
    "FC Daugava Riga": "Daugava Riga", "JK Tallinna Kalev": "Tallinna Kalev",
}

# nome da tabela da RSSSF (normalizado) -> chave
ALIAS: dict[str, str] = {
    "cdka moskva": "CSKA Moscow", "cdsa moskva": "CSKA Moscow", "csk mo moskva": "CSKA Moscow", "cska moskva": "CSKA Moscow",
    "dinamo moskva": "Dynamo Moscow", "spartak moskva": "Spartak Moscow", "lokomotiv moskva": "Lokomotiv Moscow",
    "torpedo moskva": "Torpedo Moscow", "zenit leningrad": "Zenit Saint Petersburg",
    "stalinets leningrad": "Zenit Saint Petersburg", "dinamo leningrad": "Dynamo Saint Petersburg",
    "krasnaya zarya leningrad": "Elektrosila Leningrad", "elektrik leningrad": "Elektrosila Leningrad",
    "spartak leningrad": "Spartak Leningrad", "admiralteyets leningrad": "Admiralteyets Leningrad",
    "trudoviye rezervy leningrad": "Trudovyye Rezervy Leningrad", "krylya sovetov moskva": "Krylia Sovetov Moscow",
    "krylya sovetov kuibyshev": "Krylia Sovetov Samara", "zenit kuibyshev": "Krylia Sovetov Samara",
    "traktor stalingrad": "Rotor Volgograd", "torpedo stalingrad": "Rotor Volgograd", "rotor volgograd": "Rotor Volgograd",
    "metallurg moskva": "Serp i Molot Moscow", "burevestnik moskva": "Burevestnik Moscow",
    "pishchevik moskva": "Pishchevik Moscow", "stalinets moskva": "Stalinets Moscow",
    "dinamo rostov na donu": "Dynamo Rostov-on-Don", "skvo rostov na donu": "SKA Rostov-on-Don",
    "ska rostov na donu": "SKA Rostov-on-Don", "vvs moskva": "VVS Moscow", "vms moskva": "VMS Moscow",
    # ("Kalinin": a Wikipédia de 1952, sem link)
    "mvo kalinin": "MVO Moscow", "mvo moskva": "MVO Moscow", "kalinin": "MVO Moscow", "odo sverdlovsk": "ODO Sverdlovsk",
    "uralmash sverdlovsk": "Ural Yekaterinburg", "torpedo gorkiy": "Torpedo Nizhny Novgorod",
    "volga gorkiy": "Volga Gorky", "shinnik yaroslavl": "Shinnik Yaroslavl", "trud voronezh": "Fakel Voronezh",
    "fakel voronezh": "Fakel Voronezh", "kuban krasnodar": "Kuban Krasnodar", "spartak orjonikidze": "Spartak Vladikavkaz",
    "spartak vladikavkaz": "Spartak Vladikavkaz",
    "dinamo kiev": "Dynamo Kyiv", "dinamo kyiv": "Dynamo Kyiv", "stakhanovets stalino": "Shakhtar Donetsk",
    "shakhtyor stalino": "Shakhtar Donetsk", "shakhtyor donetsk": "Shakhtar Donetsk", "avangard kharkov": "Metalist Kharkiv",
    "metallist kharkov": "Metalist Kharkiv", "chernomorets odessa": "Chornomorets Odesa", "dnepr dnepropetrovsk": "Dnipro",
    "zarya lugansk": "Zorya Luhansk", "zarya voroshilovgrad": "Zorya Luhansk", "karpaty lvov": "Karpaty Lviv",
    "tavria simferopol": "Tavriya Simferopol", "metallurg zaporozhye": "Metalurh Zaporizhzhia", "ska odessa": "SC Odesa",
    "dinamo odessa": "Dynamo Odesa", "lokomotiv kharkov": "Lokomotyv Kharkiv", "lokomotiv kiev": "Lokomotyv Kyiv",
    "selmash kharkov": "Silmash Kharkiv", "spartak kharkov": "Spartak Kharkiv",
    "dinamo tbilisi": "Dinamo Tbilisi", "torpedo kutaisi": "Torpedo Kutaisi", "guria lanchkhuti": "Guria Lanchkhuti",
    "lokomotiv tbilisi": "Locomotive Tbilisi", "spartak tbilisi": "Spartak Tbilisi (1946)",
    "dinamo minsk": "Dinamo Minsk", "spartak minsk": "Dinamo Minsk", "belarus minsk": "Dinamo Minsk",
    "dinamo yerevan": "Ararat Yerevan", "spartak yerevan": "Ararat Yerevan", "ararat yerevan": "Ararat Yerevan",
    "neftyanik baku": "Neftçi Bakı", "neftchi baku": "Neftçi Bakı", "dinamo kirovabad": "Kəpəz", "temp baku": "Stroitel Baku",
    "kayrat alma ata": "Kairat", "pahtakor tashkent": "Pakhtakor", "pamir dushanbe": "Pamir Dushanbe",
    "burevestnik kishinev": "Zimbru Chișinău", "moldova kishinev": "Zimbru Chișinău", "nistru kishinev": "Zimbru Chișinău",
    "spartak vilnius": "Žalgiris", "zalgiris vilnius": "Žalgiris", "daugava riga": "Daugava Riga",
    "kalev tallinn": "Tallinna Kalev",
}

# código do ogol -> chave (os clubes de 1970 a 1991; conferidos pelo par, pela data e pelo placar com a RSSSF)
OGOL: dict[str, str] = {
    "cska-moskva": "CSKA Moscow", "dynamo-moskva": "Dynamo Moscow", "spartak-moskva": "Spartak Moscow",
    "142": "Lokomotiv Moscow", "1095": "Torpedo Moscow", "zenit": "Zenit Saint Petersburg", "2095": "Krylia Sovetov Samara",
    "2097": "Rotor Volgograd", "2098": "Spartak Vladikavkaz", "4215": "Kuban Krasnodar", "8597": "Fakel Voronezh",
    "10362": "SKA Rostov-on-Don", "141": "Dynamo Kyiv", "shakhtar-donetsk": "Shakhtar Donetsk", "4218": "Metalist Kharkiv",
    "2157": "Chornomorets Odesa", "1103": "Dnipro", "7872": "Zorya Luhansk", "2161": "Karpaty Lviv",
    "2167": "Tavriya Simferopol", "2162": "Metalurh Zaporizhzhia", "186": "Dinamo Tbilisi", "1061": "Torpedo Kutaisi",
    "45373": "Guria Lanchkhuti", "1035": "Dinamo Minsk", "5283": "Ararat Yerevan", "1761": "Neftçi Bakı", "1831": "Kairat",
    "8314": "Pakhtakor", "31562": "Pamir Dushanbe", "1085": "Zimbru Chișinău", "fk-zalgiris": "Žalgiris",
}

FAMILIAS: list[list[str]] = []

# 1938: o Stalinets e o Zenit de Leningrado jogaram a mesma temporada e os dois links levam ao artigo do Zenit; o Stalinets
# é a linhagem do Zenit de hoje (RSSSF, su40.html: "Stalinets Leningrad merged with Group B side Zenit Leningrad, and
# established a united club under the name Zenit"); o Zenit de 1938 fica à parte, pelo nome ("Zenit Leningrad")
POR_TEMPORADA: dict[tuple[str, str], str] = {("1938", "zenit leningrad"): "Zenit Leningrad",
                                              ("1938", "zenit"): "Zenit Leningrad"}


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ.]", "", s or "")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_ALIAS = {_normal(k): v for k, v in ALIAS.items()}
_ALIAS.update({_normal(k): k for k in CLUBES if _normal(k) not in _ALIAS})


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip()
    c = LINKS.get(a, a if a in CLUBES else None)
    if c == "Zenit Saint Petersburg" and (temporada, _normal(nome or "")) in POR_TEMPORADA:
        return POR_TEMPORADA[(temporada, _normal(nome or ""))]
    return c


def esd(nome: str, temporada: str | None = None) -> str | None:
    """Nome da tabela da RSSSF ("Dinamo Kiev", "Shakhtyor Stalino") -> chave; os nomes curtos ficam para o importador."""
    n = _normal(nome)
    return POR_TEMPORADA.get((temporada, n)) or _ALIAS.get(n)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return OGOL.get(str(codigo))


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube


def cidade(chave_clube: str) -> str | None:
    return (CLUBES.get(chave_clube) or [None])[0]
