"""Cadastro dos clubes russos (rus-1).

Chave: o nome de exibição no painel, o nome do artigo da Wikipédia sem a sigla (FC, PFC) ("Spartak Moscow", "Zenit Saint
Petersburg", "Krylia Sovetov Samara", "Rostov"). O FC Moscow fica com a sigla (o nome do clube: "Moscow" sozinho é a
cidade). País: RUS.

Identidade (Guilherme, 22/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 22/12/2026): o "FC Alania Vladikavkaz" das tabelas leva ao artigo FC Spartak Vladikavkaz (o
Spartak Vladikavkaz, Spartak-Alania e Alania de 1992 a 2012/13); o Terek com o Akhmat Grozny; o Uralmash com o Ural; o
Rostselmash com o Rostov; o Torpedo-Luzhniki com o Torpedo Moscow; o Asmaral com o Presnya Moscow; o Uralan com o Elista;
o Dynamo-Gazovik com o Tyumen; o Luch-Energiya com o Luch Vladivostok; o KAMAZ-Chally com o KAMAZ; o Energiya-Tekstilshchik
com o Tekstilshchik Kamyshin; o Pari NN com o Nizhny Novgorod. Ficam separados (artigos diferentes): o Zhemchuzhina-Sochi
(1991 a 2012) e o PFC Sochi (de 2018); o Volga Nizhny Novgorod e o Nizhny Novgorod (de 2015); o Kuban Krasnodar e o
Krasnodar; o Torpedo Moscow e o FC Moscow.

Revisão de 26/12/2026 (decisões do Guilherme):
- D-237 (RUS1-008): o Torpedo-ZIL (2001 e 2002), o Torpedo-Metallurg (2003) e o FC Moscow (2004 a 2009) são um clube só
  (troca de nome na mesma cidade, D-29 a 3), na chave "FC Moscow", com os nomes de época (EPOCAS do importador). Prova: a
  Wikipédia ru tem um artigo só (Москва (футбольный клуб), 1997-2010), o artigo en do Torpedo-ZIL diz "dissolved 2004
  (became FC Moscow)" e a RSSSF (rus04.html) "The name change became official on May 28".
- D-231 (RUS1-007), pela D-230 (refundação = outro clube, D-29 a): o Rotor de 2020/21 é o "Rotor-Volgograd" criado em maio
  de 2016, depois da liquidação do Rotor em 2015 (Wikipédia ru, Ротор (футбольный клуб)): chave própria, "Rotor Volgograd
  (2016)". A chave "Rotor Volgograd" fica com o clube histórico (o Traktor/Torpedo Stalingrado da urs-1 e o Rotor de 1992
  a 2004): POR_TEMPORADA abaixo.

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "Spartak
Moskva", "Zenit Sankt-Peterburg", "Lokomotiv NN", "Krylya Sovetov Samara" e, desde 2024/25, "Zenít (Sankt-Peterbúrg)",
"Krýľja Sovétov (Samára)", "Parí NN (Nižn.Nóvgorod)").
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "Akhmat Grozny": ["Grozny", "RUS"], "Akron Tolyatti": ["Tolyatti", "RUS"], "Amkar Perm": ["Perm", "RUS"],
    "Anzhi Makhachkala": ["Makhachkala", "RUS"], "Arsenal Tula": ["Tula", "RUS"],
    "Baltika Kaliningrad": ["Kaliningrad", "RUS"], "CSKA Moscow": ["Moscou", "RUS"],
    "Chernomorets Novorossiysk": ["Novorossiysk", "RUS"], "Dynamo Makhachkala": ["Makhachkala", "RUS"],
    "Dynamo Moscow": ["Moscou", "RUS"], "Dynamo Stavropol": ["Stavropol", "RUS"], "Elista": ["Elista", "RUS"],
    "FC Moscow": ["Moscou", "RUS"], "Fakel Voronezh": ["Voronezh", "RUS"],
    "KAMAZ Naberezhnye Chelny": ["Naberezhnye Chelny", "RUS"], "Khimki": ["Khimki", "RUS"],
    "Krasnodar": ["Krasnodar", "RUS"], "Krylia Sovetov Samara": ["Samara", "RUS"], "Kuban Krasnodar": ["Krasnodar", "RUS"],
    "Lada-Tolyatti": ["Tolyatti", "RUS"], "Lokomotiv Moscow": ["Moscou", "RUS"],
    "Lokomotiv Nizhny Novgorod": ["Nizhny Novgorod", "RUS"], "Luch Vladivostok": ["Vladivostok", "RUS"],
    "Mordovia Saransk": ["Saransk", "RUS"], "Nizhny Novgorod": ["Nizhny Novgorod", "RUS"],
    "Okean Nakhodka": ["Nakhodka", "RUS"], "Orenburg": ["Orenburg", "RUS"], "Presnya Moscow": ["Moscou", "RUS"],
    "Rostov": ["Rostov-on-Don", "RUS"], "Rotor Volgograd": ["Volgograd", "RUS"], "Rubin Kazan": ["Kazan", "RUS"],
    "SKA-Khabarovsk": ["Khabarovsk", "RUS"], "Saturn Ramenskoye": ["Ramenskoye", "RUS"],
    "Shinnik Yaroslavl": ["Yaroslavl", "RUS"], "Sibir Novosibirsk": ["Novosibirsk", "RUS"], "Sochi": ["Sochi", "RUS"],
    "Sokol Saratov": ["Saratov", "RUS"], "Spartak Moscow": ["Moscou", "RUS"], "Spartak Nalchik": ["Nalchik", "RUS"],
    "Spartak Vladikavkaz": ["Vladikavkaz", "RUS"], "Tambov": ["Tambov", "RUS"],
    "Tekstilshchik Kamyshin": ["Kamyshin", "RUS"], "Tom Tomsk": ["Tomsk", "RUS"], "Torpedo Moscow": ["Moscou", "RUS"],
    "Rotor Volgograd (2016)": ["Volgograd", "RUS"], "Tosno": ["Tosno", "RUS"], "Tyumen": ["Tyumen", "RUS"], "Ufa": ["Ufa", "RUS"],
    "Ural Yekaterinburg": ["Yekaterinburg", "RUS"], "Volga Nizhny Novgorod": ["Nizhny Novgorod", "RUS"],
    "Yenisey Krasnoyarsk": ["Krasnoyarsk", "RUS"], "Zenit Saint Petersburg": ["São Petersburgo", "RUS"],
    "Zhemchuzhina-Sochi": ["Sochi", "RUS"],
    # (só em 2026/27, a temporada seguinte: para saber quem caiu)
    "Rodina Moscow": ["Moscou", "RUS"],
}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas) -> chave
LINKS = {
    "FC Akhmat Grozny": "Akhmat Grozny", "FC Terek Grozny": "Akhmat Grozny", "FC Akron Tolyatti": "Akron Tolyatti",
    "FC Amkar Perm": "Amkar Perm", "FC Anzhi Makhachkala": "Anzhi Makhachkala", "FC Arsenal Tula": "Arsenal Tula",
    "FC Baltika Kaliningrad": "Baltika Kaliningrad", "FC Chernomorets Novorossiysk": "Chernomorets Novorossiysk",
    "FC Dynamo Makhachkala": "Dynamo Makhachkala", "FC Dynamo Moscow": "Dynamo Moscow", "FC Elista": "Elista",
    "FC Uralan Elista": "Elista", "FC Fakel Voronezh": "Fakel Voronezh",
    "FC KAMAZ Naberezhnye Chelny": "KAMAZ Naberezhnye Chelny", "FC KAMAZ-Chally Naberezhnye Chelny": "KAMAZ Naberezhnye Chelny",
    "FC Khimki": "Khimki", "FC Krasnodar": "Krasnodar", "FC Kuban Krasnodar": "Kuban Krasnodar",
    "FC Lada-Togliatti": "Lada-Tolyatti", "FC Lada-Tolyatti": "Lada-Tolyatti", "FC Lokomotiv Moscow": "Lokomotiv Moscow",
    "FC Lokomotiv Nizhny Novgorod": "Lokomotiv Nizhny Novgorod", "FC Luch Vladivostok": "Luch Vladivostok",
    "FC Luch-Energia Vladivostok": "Luch Vladivostok", "FC Luch-Energiya Vladivostok": "Luch Vladivostok",
    "FC Mordovia Saransk": "Mordovia Saransk", "FC Moscow": "FC Moscow", "FC Nizhny Novgorod": "Nizhny Novgorod",
    "FC Pari Nizhny Novgorod": "Nizhny Novgorod", "FC Okean Nakhodka": "Okean Nakhodka", "FC Orenburg": "Orenburg",
    "FC Asmaral Moscow": "Presnya Moscow", "FC Presnya Moscow": "Presnya Moscow", "FC Rostov": "Rostov",
    "FC Rotor Volgograd": "Rotor Volgograd", "FC Rubin Kazan": "Rubin Kazan", "FC SKA-Khabarovsk": "SKA-Khabarovsk",
    "FC Saturn Moscow Oblast (1946-2011)": "Saturn Ramenskoye", "FC Saturn Moscow Oblast (1946–2011)": "Saturn Ramenskoye",
    "FC Saturn Ramenskoye": "Saturn Ramenskoye", "FC Shinnik Yaroslavl": "Shinnik Yaroslavl",
    "FC Sibir Novosibirsk": "Sibir Novosibirsk", "FC Sokol Saratov": "Sokol Saratov", "FC Spartak Moscow": "Spartak Moscow",
    "FC Alania Vladikavkaz": "Spartak Vladikavkaz", "FC Spartak Vladikavkaz": "Spartak Vladikavkaz", "FC Tambov": "Tambov",
    "FC Energiya-Tekstilshchik Kamyshin": "Tekstilshchik Kamyshin", "FC Tekstilshchik Kamyshin": "Tekstilshchik Kamyshin",
    "FC Tom Tomsk": "Tom Tomsk", "FC Torpedo Moscow": "Torpedo Moscow", "FC Torpedo-Luzhniki Moscow": "Torpedo Moscow",
    "FC Torpedo-ZIL Moscow": "FC Moscow", "FC Tosno": "Tosno", "FC Tyumen": "Tyumen", "FC Ufa": "Ufa",
    "FC Ural Sverdlovsk Oblast": "Ural Yekaterinburg", "FC Ural Yekaterinburg": "Ural Yekaterinburg",
    "FC Uralmash Yekaterinburg": "Ural Yekaterinburg", "FC Volga Nizhny Novgorod": "Volga Nizhny Novgorod",
    "FC Yenisey Krasnoyarsk": "Yenisey Krasnoyarsk", "FC Zenit Saint Petersburg": "Zenit Saint Petersburg",
    "FC Zhemchuzhina Sochi": "Zhemchuzhina-Sochi", "FC Zhemchuzhina-Sochi": "Zhemchuzhina-Sochi",
    "PFC CSKA Moscow": "CSKA Moscow", "FC Dynamo Stavropol": "Dynamo Stavropol", "PFC Dynamo Stavropol": "Dynamo Stavropol",
    "FC Krylia Sovetov Samara": "Krylia Sovetov Samara", "FC Krylya Sovetov Samara": "Krylia Sovetov Samara",
    "PFC Krylia Sovetov Samara": "Krylia Sovetov Samara", "PFC Sochi": "Sochi", "PFC Spartak Nalchik": "Spartak Nalchik",
    "FC Rodina Moscow": "Rodina Moscow",
}

# código do ogol -> chave (preenchido pelos calendários)
OGOL: dict[str, str] = {
    "cska-moskva": "CSKA Moscow", "4216": "FC Moscow", "2095": "Krylia Sovetov Samara", "2094": "Saturn Ramenskoye",
    "4215": "Kuban Krasnodar", "4217": "Amkar Perm", "2096": "Rostov", "1095": "Torpedo Moscow",
    "spartak-moskva": "Spartak Moscow", "dynamo-moskva": "Dynamo Moscow", "2098": "Spartak Vladikavkaz",
    "2091": "Rubin Kazan", "zenit": "Zenit Saint Petersburg", "2097": "Rotor Volgograd", "142": "Lokomotiv Moscow",
    "2092": "Shinnik Yaroslavl", "5273": "Tom Tomsk", "4253": "Akhmat Grozny", "7418": "Spartak Nalchik",
    "3960": "Luch Vladivostok", "8661": "Khimki", "10766": "Anzhi Makhachkala", "12082": "Sibir Novosibirsk",
    "25480": "Krasnodar", "27629": "Volga Nizhny Novgorod", "13744": "Mordovia Saransk", "12089": "Ural Yekaterinburg",
    "31561": "Arsenal Tula", "58946": "Ufa", "31959": "Orenburg", "84955": "Tosno", "12093": "SKA-Khabarovsk",
    "13356": "Yenisey Krasnoyarsk", "242373": "Sochi", "89364": "Tambov", "242838": "Nizhny Novgorod",
    "8597": "Fakel Voronezh", "11441": "Baltika Kaliningrad", "242343": "Akron Tolyatti", "13671": "Dynamo Makhachkala",
    "242704": "Rodina Moscow", "10776": "Tekstilshchik Kamyshin", "38360": "Tyumen", "3793": "Dynamo Stavropol",
    "31553": "Lokomotiv Nizhny Novgorod", "36014": "Okean Nakhodka", "27766": "Presnya Moscow",
    "31586": "Zhemchuzhina-Sochi", "12091": "KAMAZ Naberezhnye Chelny", "13740": "Lada-Tolyatti",
    "2101": "Chernomorets Novorossiysk", "2100": "Elista", "13385": "Sokol Saratov", "2099": "FC Moscow",
}

# nome normalizado (o da RSSSF: "spartak moskva", "zenit sankt peterburg", "lokomotiv nn"; o da ESPN) -> chave, para a RSSSF
# e o ogol sem código. A RSSSF de 2024/25 em diante vem com diacríticos e a cidade entre parênteses (sem acento no
# normalizado: "zenit sankt peterburg", "krylja sovetov samara", "pari nn nizhn novgorod", "ahmat groznyj")
PADROES: list[tuple[str, str]] = [
    (r"^(pfc )?cska( moskva| moscow| moskow)?$", "CSKA Moscow"),
    (r"^spartak( moskva| moscow| m)?$", "Spartak Moscow"),
    (r"^din[ae]mo( moskva| moscow| m| ms)?$|^dynamo( moskva| moscow| m)?$", "Dynamo Moscow"),
    (r"^lokomotiv( moskva| moscow| m)?$", "Lokomotiv Moscow"),
    (r"^lokomotiv (nn|nizhniy novgorod|nizhny novgorod|n ?n)$", "Lokomotiv Nizhny Novgorod"),
    (r"^torpedo( moskva| moscow| luzhniki( moskva)?| l)?$", "Torpedo Moscow"),
    (r"^torpedo (zil|metall?(urg)?)( moskva)?$|^torpedo m(et|etallurg)?$", "FC Moscow"),   # (D-237)
    (r"^(fk |fc )?moskva$|^fc moscow$", "FC Moscow"),
    (r"^zenit( sankt peterburg| st petersburg| saint petersburg| sankt peterbu?rg| spb)?$", "Zenit Saint Petersburg"),
    (r"^(spartak |sp )?alani[jy]?a( vladikavkaz)?$|^spartak (alani[jy]?a|vladikavkaz|vl)( vladikavkaz)?$", "Spartak Vladikavkaz"),
    (r"^rotor( volgograd)?$", "Rotor Volgograd"),
    (r"^rost ?sel ?mash( rostov( na donu)?)?$|^(fk |fc )?rostov( na donu)?$", "Rostov"),
    (r"^kr[iy]l[iy]?j?a s(o|ov|ovetov)?( samara)?$|^ks samara$|^kr[iy]l[iy]?j?a sovetov( samara)?$", "Krylia Sovetov Samara"),
    (r"^asmaral( moskva)?$|^presnya( moskva)?$", "Presnya Moscow"),
    (r"^okean( nakhodka)?$", "Okean Nakhodka"),
    (r"^fakel( voronezh| voronez)?$", "Fakel Voronezh"),
    (r"^dinamo stavropol$|^dynamo stavropol$|^dinamo st$", "Dynamo Stavropol"),
    (r"^(dinamo gaz(ovik)?|geolog|fk tyumen|fc tyumen|tyumen)( tyumen)?$|^dinamo gaz$", "Tyumen"),
    (r"^(energiya |energy |energi[jy]a )?(te[xk]s?til|textil)(shchik|schik|shik|scik)( kamyshin)?$", "Tekstilshchik Kamyshin"),
    (r"^ural ?mash( yekaterinburg)?$|^(fk |fc )?ural( yekaterinburg| sverdlovsk oblast| jekaterinburg)?$", "Ural Yekaterinburg"),
    (r"^kuban( krasnodar)?$", "Kuban Krasnodar"),
    (r"^(fk |fc )?krasnodar$", "Krasnodar"),
    (r"^shinnik( yaroslavl| jaroslavl)?$", "Shinnik Yaroslavl"),
    (r"^kamaz( chally)?( naberezhnyye chelny| naberezhnye chelny| nab ?chelny| chelny)?$", "KAMAZ Naberezhnye Chelny"),
    (r"^zhemchuzhina( sochi)?$", "Zhemchuzhina-Sochi"),
    (r"^luch( ener\w*)?( vladivostok)?$", "Luch Vladivostok"),
    (r"^lada( togliatti| tolyatti)?$", "Lada-Tolyatti"),
    (r"^chernomorets( novorossiysk| novorossijsk)?$", "Chernomorets Novorossiysk"),
    (r"^saturn( ren tv)?( ramenskoye| moskovskaya oblast| ramenskoe| mo)?$", "Saturn Ramenskoye"),
    (r"^anzhi( makhachkala| mahackala)?$|^anji$|^fk anzhi$", "Anzhi Makhachkala"),
    (r"^(uralan|elista)( elista)?$", "Elista"),
    (r"^sokol( saratov)?$", "Sokol Saratov"),
    (r"^amkar( perm)?$|^amcar$", "Amkar Perm"),
    (r"^rubin( kazan| kazan')?$", "Rubin Kazan"),
    (r"^(terek|akhmat|ahmat)( grozny| groznyj| groznyy)?$", "Akhmat Grozny"),
    (r"^tom( tomsk)?$", "Tom Tomsk"),
    (r"^(fk |fc )?khimki$|^(fc )?himki$", "Khimki"),
    (r"^spartak (nalchik|n)$", "Spartak Nalchik"),
    (r"^sibir( novosibirsk)?$", "Sibir Novosibirsk"),
    (r"^volga( nizhniy novgorod| nizhny novgorod| nn)?$", "Volga Nizhny Novgorod"),
    (r"^mordovi[ay]( saransk)?$", "Mordovia Saransk"),
    (r"^arsenal( tula)?$", "Arsenal Tula"),
    (r"^(fk |fc )?ufa$", "Ufa"),
    (r"^(fk |fc )?orenburg$|^gazovik( orenburg)?$", "Orenburg"),
    (r"^(fk |fc )?tosno$", "Tosno"),
    (r"^ska (khab|khabarovsk|energi[ay])$|^ska khabarovsk$", "SKA-Khabarovsk"),
    (r"^(fk |fc )?yenisey( krasnoyarsk)?$|^enisey( krasnoyarsk)?$", "Yenisey Krasnoyarsk"),
    (r"^(fk |fc |pfc )?so[cč]h?i$", "Sochi"),
    (r"^(fk |fc )?tambov$", "Tambov"),
    (r"^(pari )?nn( nizhn(iy)? ?novgorod)?$|^nnovgorod$|^pari (nn|nizhny novgorod)( nizhn novgorod)?$|^(fk |fc )?nizhny novgorod$",
     "Nizhny Novgorod"),
    (r"^baltika( kaliningrad)?$", "Baltika Kaliningrad"),
    (r"^akron( togliatti| tolyatti)?$", "Akron Tolyatti"),
    (r"^din[ae]mo (mh|makhachkala|mahackala)$|^dynamo makhachkala$", "Dynamo Makhachkala"),
    (r"^rodina( moskva| moscow)?$", "Rodina Moscow"),
]

# (sem refundados que o ogol junte num código)
FAMILIAS: list[list[str]] = []

# o clube refundado que as fontes dão com o nome (e o link, e o código do ogol) do antigo: (chave antiga, 1ª temporada do
# novo) -> chave do novo. D-231: o Rotor-Volgograd de 2016 (na liga em 2020/21)
POR_TEMPORADA: dict[str, tuple[str, str]] = {"Rotor Volgograd": ("2016", "Rotor Volgograd (2016)")}


def por_temporada(c: str | None, t: str | None) -> str | None:
    if c in POR_TEMPORADA and t and t[:4] >= POR_TEMPORADA[c][0]:
        return POR_TEMPORADA[c][1]
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ.]", "", s or "")
    s = s.replace("ľ", "l").replace("ĺ", "l").replace("ŕ", "r").replace("ń", "n")
    s = re.sub(r"\(([^)]*)\)", r" \1 ", s)   # "Zenít (Sankt-Peterbúrg)" -> "Zenit Sankt-Peterburg"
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
    for x in (n, re.sub(r"^(?:fk|fc|pfc)\s+", "", n)):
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
