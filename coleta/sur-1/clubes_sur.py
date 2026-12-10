"""Identidade dos clubes da 1ª divisão do Suriname: cada grafia -> nome de exibição único no mundo.

Regras (docs/coleta/plano-de-coleta.md, seção 2.2), decididas em 02/12/2026:
- nome pelo qual o clube é conhecido (Robinhood, Transvaal, Voorwaarts, Leo Victor, Inter Moengotapoe, S.N.L.), com as grafias
  e siglas das páginas ("Robin Hood", "SNL", "WBC", "Kamel Dewaker", "Cotonie Boys", "Inter Moengot");
- o mesmo clube: P.V.V. / PVV; Remo / Remo Nickerie; Walking Bout Company / Walking Boyz Company / WBC; FCS Nacional / FSC
  Nacional / Nacional; Jai Hind / Jai Hind '92 / Jai Hind Nickerie; De Roode Duivels / D.R.D.; Notch / SV Notch; Kamal /
  Kamel Dewaker; Ricanaumoffo / Ricanaumofo; Royal'95 / Royal 95;
- clubes diferentes: Inter Moengotapoe, SV Moengotapoe (1999-2001) e Real Moengotapoe (1986); Corona Boys (anos 1990) e Coronie
  Boys (1958-1977); Excelsior de Paramaribo (até 1929) e Excelsior de Meerzorg (2008 em diante); Blauw-Wit (até 1929) e
  Blauw-Wit-Excelsior (fusão de 1929); Ajax e Jong Ajax; Arsenal de Paramaribo (campeão de 1939/40) e Arsenal de Coronie (2002);
- nome que já existe no banco ou em outro pacote (conferido em 02/12): a cidade (Transvaal, M.V.V., Velocitas, Xerxes, Atlas,
  Ajax, Arsenal, Go Ahead, Stormvogels, Hollandia, Hercules, Barcelona, Cruzeiro e Cosmos "de Paramaribo"; Remo e Santos
  "de Nickerie"); as linhas que a página deixa em dúvida ("S.N.L. or Santos", 1985) e a seleção ("S.V.B. XI") ficam fora.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

PB = ("Paramaribo", "Paramaribo")
_N = {  # nome de exibição -> (cidade, distrito)
    "Robinhood": PB, "Transvaal de Paramaribo": PB, "Voorwaarts": PB, "Leo Victor": PB, "Inter Moengotapoe": ("Moengo", "Marowijne"),
    "S.N.L.": PB, "Walking Bout Company": PB, "FCS Nacional": PB, "M.V.V. de Paramaribo": PB, "P.V.V.": PB, "Cicerone": PB,
    "Ajax de Paramaribo": PB, "Jong Ajax": PB, "Olympia": PB, "Blauw-Wit": PB, "Excelsior de Paramaribo": PB,
    "Blauw-Wit-Excelsior": PB, "Arsenal de Paramaribo": PB, "Arsenal de Coronie": ("Totness", "Coronie"),
    "Go Ahead de Paramaribo": PB, "U.D.I.": PB, "Zwaluw": PB, "Imperator": PB, "Velocitas de Paramaribo": PB, "Paramount": PB,
    "Vios": PB, "A.D.O.": PB, "De Roode Duivels": PB, "El Deportivo": PB, "Stormvogels de Paramaribo": PB,
    "Swift": PB, "Xerxes de Paramaribo": PB, "Remo de Nickerie": ("Nieuw Nickerie", "Nickerie"), "N.A.K.S.": PB, "Hollandia de Paramaribo": PB,
    "Spes Patriae": PB, "Atlas de Paramaribo": PB, "H.V.V.": PB, "Hindelaya": PB, "K.L.M.": PB, "Mata Hari": PB, "Orkaan": PB,
    "Paranam": ("Paranam", "Para"), "W.I.K.": PB, "Mariniers": PB, "Sonny Boys": PB, "Billiton": ("Moengo", "Marowijne"),
    "Bintang Merah": PB, "Coronie Boys": ("Totness", "Coronie"), "Rio Boys": PB, "De Ster": PB, "Uruguay": PB,
    "Nautico de Paramaribo": PB, "Hercules de Paramaribo": PB, "Barcelona de Paramaribo": PB, "Funmakers": PB, "Tuna": PB,
    "Jai Hind": ("Nieuw Nickerie", "Nickerie"), "Amarjoti": PB, "Indramaju": PB, "Shanti Del": PB,
    "Santos de Nickerie": ("Nieuw Nickerie", "Nickerie"), "Paloeloe": PB, "Fortuna": PB, "Takdier Boys": PB,
    "Boxel": PB, "Paraguay": PB, "Producers": PB, "Real Moengotapoe": ("Moengo", "Marowijne"), "Kamal Dewaker": ("Livorno", "Paramaribo"),
    "Road": PB, "De Rest": PB, "Corona Boys": PB, "Prekash": PB, "DEGO": PB, "HOB": PB, "Klaas Tiger": PB,
    "Ricanaumoffo": ("Moengo", "Marowijne"), "Royal'95": PB, "SV Moengotapoe": ("Moengo", "Marowijne"),
    "Super Red Eagles": PB, "Adjoema": PB, "Lavoco": PB, "Inter Kaja": PB, "Cruzeiro de Paramaribo": PB,
    "Young Rhythm": PB, "Amar Deep": PB, "Ferano": PB, "Peto": PB, "Cosmos de Paramaribo": PB, "Boskamp": ("Boskamp", "Saramacca"),
    "Randjiet Boys": ("Leidingen", "Wanica"), "Boma Star": PB, "Jai Hanuman": PB, "The Brothers": ("Totness", "Coronie"),
    "Excelsior de Meerzorg": ("Meerzorg", "Commewijne"), "Notch": ("Moengo", "Marowijne"), "Botopasi": ("Botopasi", "Sipaliwini"),
    "Nishan 42": ("Meerzorg", "Commewijne"), "Jong Rambaan": PB, "Papatam": ("Albina", "Marowijne"), "West United": PB,
    "Broki": PB, "ACoconut": PB, "Bintang Lahir": ("Meerzorg", "Commewijne"), "Inter Wanica": ("Lelydorp", "Wanica"),
    "Flora": PB, "Slee Junior": PB,
}
CLUBES: dict[str, tuple[str, str, str]] = {k: (c, d, "SUR") for k, (c, d) in _N.items()}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"(sv )?robin ?hood", "Robinhood", 1940, 2100), (r"(sv )?transvaal", "Transvaal de Paramaribo", 1920, 2100),
    (r"(sv )?voorwaarts", "Voorwaarts", 1920, 2100), (r"(sv )?leo victor", "Leo Victor", 1950, 2100),
    (r"inter moengo(e)?t(apoe)?", "Inter Moengotapoe", 1990, 2100), (r"s ?n ?l", "S.N.L.", 1980, 2100),
    (r"walking bo(ut|yz) company|wbc", "Walking Bout Company", 2000, 2100),
    (r"(fcs|fsc)( |-)?nacional|nacional", "FCS Nacional", 2000, 2100), (r"m ?v ?v", "M.V.V. de Paramaribo", 1920, 2100),
    (r"p ?v ?v", "P.V.V.", 1930, 2100), (r"cicerone", "Cicerone", 1925, 1945), (r"jong ajax", "Jong Ajax", 1930, 1945),
    (r"ajax", "Ajax de Paramaribo", 1920, 1945), (r"olympia", "Olympia", 1920, 1930), (r"blauw ?-?wit ?-?excelsior|bw ?-?excelsior", "Blauw-Wit-Excelsior", 1929, 1935),
    (r"blauw ?-?wit", "Blauw-Wit", 1920, 1930), (r"excelsior", "Excelsior de Paramaribo", 1920, 1930),
    (r"excelsior", "Excelsior de Meerzorg", 2000, 2100), (r"arsenal", "Arsenal de Paramaribo", 1930, 1960),
    (r"arsenal", "Arsenal de Coronie", 1990, 2100), (r"go ?-?ahead", "Go Ahead de Paramaribo", 1920, 1945),
    (r"u ?d ?i", "U.D.I.", 1920, 1945), (r"zwaluw", "Zwaluw", 1920, 1930), (r"imperator", "Imperator", 1920, 1930),
    (r"velocitas", "Velocitas de Paramaribo", 1925, 1940), (r"paramount", "Paramount", 1930, 1985), (r"vios", "Vios", 1930, 1945),
    (r"a ?d ?o", "A.D.O.", 1930, 1940), (r"d ?r ?d|de roode duivels", "De Roode Duivels", 1930, 1940),
    (r"el deportivo", "El Deportivo", 1930, 1940), (r"stormvogels", "Stormvogels de Paramaribo", 1930, 1940),
    (r"swift", "Swift", 1930, 1940), (r"xerxes", "Xerxes de Paramaribo", 1930, 1960), (r"remo( nickerie)?", "Remo de Nickerie", 1930, 2000),
    (r"n ?a ?k ?s", "N.A.K.S.", 1945, 1975), (r"hollandia", "Hollandia de Paramaribo", 1945, 1955), (r"spes patriae", "Spes Patriae", 1945, 1960),
    (r"atlas", "Atlas de Paramaribo", 1945, 1950), (r"h ?v ?v", "H.V.V.", 1945, 1950), (r"hindelaya", "Hindelaya", 1945, 1950),
    (r"k ?l ?m", "K.L.M.", 1945, 1950), (r"mata hari", "Mata Hari", 1945, 1950), (r"orkaan( j ?c)?", "Orkaan", 1945, 1975),
    (r"paranam", "Paranam", 1945, 1950), (r"w ?i ?k", "W.I.K.", 1945, 1950), (r"mariniers", "Mariniers", 1950, 1955),
    (r"sonny boys", "Sonny Boys", 1950, 1975), (r"billiton( s ?c)?", "Billiton", 1950, 1960), (r"bintang merah", "Bintang Merah", 1950, 1960),
    (r"co(r|t)onie ?-?boys", "Coronie Boys", 1955, 1980), (r"rio boys", "Rio Boys", 1955, 1960), (r"de ster", "De Ster", 1960, 1965),
    (r"uruguay", "Uruguay", 1960, 1965), (r"nautico", "Nautico de Paramaribo", 1960, 1970),   # homônimo do Náutico do Recife: CL4-006
    (r"hercules", "Hercules de Paramaribo", 1960, 1970),
    (r"barcelona", "Barcelona de Paramaribo", 1960, 1970), (r"funmakers", "Funmakers", 1965, 1980), (r"tuna", "Tuna", 1965, 1995),
    (r"jai hind( ?92| ninety ?two| nickerie)?", "Jai Hind", 1965, 2005), (r"amarjoti", "Amarjoti", 1970, 1980), (r"indramaju", "Indramaju", 1970, 1985),
    (r"shanti del", "Shanti Del", 1970, 1980), (r"santos", "Santos de Nickerie", 1970, 2100), (r"paloeloe", "Paloeloe", 1970, 1995),
    (r"fortuna", "Fortuna", 1970, 1985), (r"takdier boys", "Takdier Boys", 1975, 2020), (r"boxel", "Boxel", 1980, 2000),
    (r"paraguay", "Paraguay", 1980, 1990), (r"producers", "Producers", 1980, 1990), (r"real moengotapoe", "Real Moengotapoe", 1985, 1990),
    (r"kam(a|e)l dewaker", "Kamal Dewaker", 1985, 2015), (r"road", "Road", 1985, 2005), (r"de rest", "De Rest", 1985, 2005),
    (r"corona boys", "Corona Boys", 1990, 2000), (r"prekash", "Prekash", 1990, 2000), (r"dego", "DEGO", 1995, 2005),
    (r"hob|house of billiards", "HOB", 1995, 2005), (r"klaas tiger", "Klaas Tiger", 1995, 2005), (r"ricanaumof+o", "Ricanaumoffo", 1995, 2010),
    (r"royal ?(95|ninety ?five)", "Royal'95", 1995, 2010), (r"sv moengotapoe", "SV Moengotapoe", 1995, 2005), (r"super red eagles", "Super Red Eagles", 1995, 2010),
    (r"adjoema", "Adjoema", 1995, 2005), (r"lavoco", "Lavoco", 1995, 2005), (r"inter kaja", "Inter Kaja", 1995, 2005),
    (r"cruzeiro", "Cruzeiro de Paramaribo", 1995, 2005), (r"young rhy(thm|htm)", "Young Rhythm", 1995, 2010), (r"amar deep", "Amar Deep", 1995, 2010),
    (r"ferano", "Ferano", 1995, 2010), (r"peto", "Peto", 1995, 2010), (r"cosmos", "Cosmos de Paramaribo", 2000, 2010),
    (r"boskamp", "Boskamp", 2000, 2020), (r"randjiet boys", "Randjiet Boys", 2000, 2020), (r"boma star", "Boma Star", 2000, 2020),
    (r"jai hanuman", "Jai Hanuman", 2000, 2015), (r"the brothers", "The Brothers", 2005, 2015), (r"(sv )?notch", "Notch", 2005, 2100),
    (r"botopasi", "Botopasi", 2010, 2025), (r"nishan ?(42|forty ?two)", "Nishan 42", 2010, 2025), (r"jong rambaan", "Jong Rambaan", 2010, 2025),
    (r"papatam", "Papatam", 2010, 2025), (r"west united", "West United", 2015, 2025), (r"broki", "Broki", 2015, 2100),
    (r"acoconut", "ACoconut", 2015, 2100), (r"bintang lahir", "Bintang Lahir", 2015, 2100), (r"inter wanica", "Inter Wanica", 2015, 2100),
    (r"flora", "Flora", 2015, 2100), (r"slee junior", "Slee Junior", 2020, 2100),
]
_LIXO = re.compile(r"\[\[|\]\]")


def _regra(k: str, ano: int) -> str | None:
    for kk in (k, re.sub(r" (s ?c|f ?c)$", "", k)):
        for rx, exib, a0, a1 in REGRAS:
            if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", kk):
                return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    n = _LIXO.sub("", nome.strip())
    return _regra(chave(re.sub(r"\s*\([^)]*\)", "", n)), ano) or _regra(chave(re.sub(r"[()]", "", n)), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
