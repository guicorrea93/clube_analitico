"""Identidade dos clubes da Chatham Cup (nzl-copa): cada grafia das fontes (Wikipédia, RSSSF, Ultimate NZ Soccer) vira um
clube, com cidade e região (a província da federação).

Critério (o mesmo da nzl-1, coleta/nzl-1/clubes_nzl.py): o mesmo clube com outro nome é um clube só; fusão ou clube novo é
outro clube; na dúvida, clubes separados. Os clubes que estão na nzl-1 ficam com o nome de lá. O artigo para onde a
Wikipédia liga o nome NÃO decide a identidade: muitas vezes é o clube que nasceu de uma fusão anos depois ("Tramways" ->
Manurewa AFC, "Ponsonby" -> Mount Albert-Ponsonby, "Swifts" -> Waterside Karori, "Hospital" -> Western Suburbs FC); fica
só como pista, em nomes_fonte.

Decisões (1923-1964):
- trocas de nome (um clube): King Edward TCOB = Dunedin Technical; Christchurch Technical Old Boys = Technical Old Boys
  (de Christchurch) = Christchurch Technical; Remuera Thistle (1930, 1934, 1936) = Auckland Thistle; Institute Old Boys =
  Wellington Institute; Metro College = Metro FC; Petone Settlers = Petone; Rotowaro Tigers = Rotowaro; Wanganui New
  Settlers = Wanganui Settlers; Wanganui Athletic = Whanganui Athletic; Brigadiers = Invercargill Boys Brigade Old Boys
  = Invercargill Brigadiers; Navy = Royal Navy (Auckland); Pukemiro Junction Athletic = Pukemiro Junction;
- separados: Tramways, Manurewa e Tramurewa (a fusão dos dois, 1931-1932); Ponsonby e Mt Albert-Ponsonby (fusão de
  1970); Hospital e Western Suburbs; Swifts e Waterside Karori; Diamond e Wellington United; Brooklyn e Institute Old Boys;
  Pukemiro e Pukemiro Junction; Millerton All Blacks e Millerton Thistle; Oamaru e Oamaru Rangers; Cobden e
  Cobden-Greymouth; Belmont e North Shore United; Waterside (Wellington) e Waterside Canterbury; Huntly e Huntly Thistle
  (jogam um contra o outro em 1928; o finalista da ilha Norte de 1923 é o Huntly pela Wikipédia, que cita os jornais, e
  o Huntly Thistle pelo Ultimate NZ Soccer);
- o Christchurch City dos anos 1950-1960 é "Christchurch City AFC" (o "Christchurch City" da nzl-1 é a fusão de 2000);
- nomes genéricos com a cidade: "Northern" é o Northern AFC de Dunedin ("Northern (Wellington)" é outro); "Technical Old
  Boys" é o de Christchurch, salvo o de Hamilton (campeão de 1962: "Hamilton Technical Old Boys") e os de Wellington e
  Wanganui; "Rovers" (1961) é o de Invercargill; "Rangers (Auckland)", "Celtic (Auckland)", "Corinthians (Auckland)";
- homônimos de clubes de outros países ganham a cidade: "Scottish Wanderers (Wellington)" e "Tramways (Auckland)"
  (há os do Brasil), "Shamrock (Christchurch)" (há o de Trinidad e Tobago);
- times B e reservas são clubes separados (Wellington YMCA B, Nomads B, Hamilton AFC B, Christchurch Technical B).

Uso: clube(nome, ano, alvo=None) -> nome de exibição (ou None). alvo = artigo do link da Wikipédia (desfaz "Northern").
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-oceania"))
from rsssf_oce import chave  # noqa: E402

AK, WN, CH, OT, WK, MW, WR, NL, BU, WE, SL, HB, TA, NO, BP, PB, SC, NE = (
    "Auckland", "Wellington", "Canterbury", "Otago", "Waikato", "Manawatu", "Wairarapa", "Nelson", "Buller", "Westland",
    "Southland", "Hawke's Bay", "Taranaki", "Northland", "Bay of Plenty", "Poverty Bay", "South Canterbury", "Nelson")

# nome de exibição -> (cidade, região)
CLUBES: dict[str, tuple[str, str]] = {
    "Abel's": ("Auckland", AK), "Auckland Harbour Board": ("Auckland", AK), "Auckland Thistle": ("Auckland", AK), "Auckland YMCA": ("Auckland", AK),
    "Belmont": ("Auckland", AK), "Blockhouse Bay": ("Auckland", AK), "Bon Accord": ("Auckland", AK),
    "Invercargill Brigadiers": ("Invercargill", SL), "Brooklyn (Wellington)": ("Wellington", WN),
    "University of Canterbury": ("Christchurch", CH), "Cashmere Wanderers": ("Christchurch", CH), "Caversham": ("Dunedin", OT),
    "Celtic (Auckland)": ("Auckland", AK), "Chelsea (Auckland)": ("Auckland", AK), "Christchurch City AFC": ("Christchurch", CH),
    "Christchurch High School Old Boys": ("Christchurch", CH), "Christchurch Rangers": ("Christchurch", CH),
    "Christchurch Technical": ("Christchurch", CH), "Christchurch Technical B": ("Christchurch", CH),
    "Christchurch Thistle": ("Christchurch", CH), "Claudelands Rovers": ("Hamilton", WK), "Cobden": ("Cobden", WE),
    "Cobden-Greymouth": ("Greymouth", WE), "Comrades": ("Auckland", AK), "Corinthians (Auckland)": ("Auckland", AK),
    "Dawbers": ("Foxton", MW), "Denniston Celtic": ("Denniston", BU), "Diamond": ("Wellington", WN), "Dobson": ("Dobson", WE),
    "Dunedin High School Old Boys": ("Dunedin", OT), "Eastern Suburbs": ("Auckland", AK), "Eastern Union": ("Gisborne", PB),
    "Eastown Workshops": ("Wanganui", "Wanganui"), "Eden": ("Auckland", AK), "Foxton": ("Foxton", MW),
    "Frankton Railways": ("Hamilton", WK), "Gisborne Thistle": ("Gisborne", PB), "Glen Massey": ("Glen Massey", WK),
    "Green Island": ("Dunedin", OT), "Grey Lynn": ("Auckland", AK), "Grey Lynn/Comrades": ("Auckland", AK),
    "Greymouth": ("Greymouth", WE), "Greymouth Marist": ("Greymouth", WE), "Hamilton AFC": ("Hamilton", WK),
    "Hamilton AFC B": ("Hamilton", WK), "Hamilton Technical Old Boys": ("Hamilton", WK), "Hamilton United": ("Hamilton", WK),
    "Hamilton Wanderers": ("Hamilton", WK), "Hastings City": ("Hastings", HB), "Hastings United": ("Hastings", HB),
    "Hellabys": ("Auckland", AK), "Hikurangi": ("Hikurangi", NO), "Hospital": ("Wellington", WN), "Huntly": ("Huntly", WK), "Huntly Thistle": ("Huntly", WK),
    "Lower Hutt": ("Lower Hutt", WN), "Institute Old Boys": ("Wellington", WN), "Invercargill Thistle": ("Invercargill", SL),
    "Invercargill United": ("Invercargill", SL), "Johnsonville": ("Wellington", WN), "Kahukura": ("Rotorua", BP),
    "Kawerau": ("Kawerau", BP), "Kempthorne Prosser": ("Wellington", WN), "Dunedin Technical": ("Dunedin", OT),
    "Kiwi United": ("Palmerston North", MW), "Linwood": ("Christchurch", CH), "Lyttelton": ("Lyttelton", CH),
    "Mangakino": ("Mangakino", WK), "Manurewa": ("Auckland", AK), "Maori Hill": ("Dunedin", OT), "Wellington Marist": ("Wellington", WN),
    "Masterton": ("Masterton", WR), "Masterton Athletic": ("Masterton", WR), "Matamata Swifts": ("Matamata", WK),
    "Metro FC": ("Auckland", AK), "Millerton All Blacks": ("Millerton", BU), "Millerton Thistle": ("Millerton", BU),
    "Miramar Rangers": ("Wellington", WN), "Mosgiel": ("Mosgiel", OT), "Motueka": ("Motueka", NE), "Moturoa": ("New Plymouth", TA),
    "Mount Albert": ("Auckland", AK), "Mount Roskill": ("Auckland", AK), "Mount Wellington": ("Auckland", AK),
    "Mount Albert Grammar Old Boys": ("Auckland", AK), "N.A.D.A.": ("Wellington", WN), "Napier Rovers": ("Napier", HB),
    "Royal Navy (Auckland)": ("Auckland", AK), "Nelson Athletic": ("Nelson", NE), "Nelson Rangers": ("Nelson", NE),
    "Nelson Thistle": ("Nelson", NE), "Nelson Wanderers": ("Nelson", NE), "New Brighton": ("Christchurch", CH),
    "New Plymouth Old Boys": ("New Plymouth", TA), "Ngakawau": ("Ngakawau", BU), "Nomads United": ("Christchurch", CH),
    "Nomads United B": ("Christchurch", CH), "North Shore United": ("Auckland", AK), "Northcote": ("Auckland", AK),
    "Northern AFC": ("Dunedin", OT), "Northern (Wellington)": ("Wellington", WN), "Northern Hearts": ("Dunedin", OT),
    "Oamaru": ("Oamaru", OT), "Oamaru Rangers": ("Oamaru", OT), "Ohakea": ("Ohakea", MW), "Invercargill Old Boys": ("Invercargill", SL),
    "Onehunga": ("Auckland", AK), "Otangarei United": ("Whangarei", NO), "Otematata": ("Otematata", OT),
    "Otorohanga": ("Otorohanga", WK), "Palmerston North Athletic": ("Palmerston North", MW),
    "Palmerston North Rangers": ("Palmerston North", MW), "Palmerston North RSA": ("Palmerston North", MW),
    "Palmerston North Thistle": ("Palmerston North", MW), "Papatoetoe": ("Auckland", AK), "Petone": ("Lower Hutt", WN),
    "Ponsonby": ("Auckland", AK), "Port Chalmers": ("Port Chalmers", OT), "Post and Telegraph (Masterton)": ("Masterton", WR),
    "Point Chevalier": ("Auckland", AK), "Pukemiro": ("Pukemiro", WK), "Pukemiro Junction": ("Pukemiro", WK),
    "Queens Park (Invercargill)": ("Invercargill", SL), "Rangers (Auckland)": ("Auckland", AK), "Redwood Valley": ("Nelson", NE),
    "Renown": ("Hamilton", WK), "Riccarton": ("Christchurch", CH), "Riverina (Wairoa)": ("Wairoa", HB),
    "Roslyn-Wakari": ("Dunedin", OT), "Rotowaro": ("Rotowaro", WK), "Rovers (Invercargill)": ("Invercargill", SL),
    "Runanga": ("Runanga", WE), "St Kilda": ("Dunedin", OT), "St Andrews (Palmerston North)": ("Palmerston North", MW),
    "Scottish Wanderers (Wellington)": ("Wellington", WN), "Seacliff": ("Seacliff", OT), "Seatoun": ("Wellington", WN),
    "Shamrock (Christchurch)": ("Christchurch", CH), "South Wellington": ("Wellington", WN), "St Albans": ("Christchurch", CH),
    "Starr-Town": ("Huntly", WK), "Stockton": ("Stockton", BU), "Stop Out": ("Lower Hutt", WN), "Sunnyside": ("Christchurch", CH),
    "Swifts (Wellington)": ("Wellington", WN), "Taylorville": ("Taylorville", WE), "Timaru Thistle": ("Timaru", SC),
    "Tokoroa": ("Tokoroa", WK), "Tramurewa": ("Auckland", AK), "Tramways (Auckland)": ("Auckland", AK),
    "Victoria University": ("Wellington", WN), "Waihopai": ("Invercargill", SL), "Waingawa": ("Masterton", WR),
    "Whanganui Athletic": ("Wanganui", "Wanganui"), "Wanganui Settlers": ("Wanganui", "Wanganui"),
    "Wanganui Technical Old Boys": ("Wanganui", "Wanganui"), "Wanganui United": ("Wanganui", "Wanganui"),
    "Wanganui Woollen Mills": ("Wanganui", "Wanganui"), "Waro Corinthians": ("Hikurangi", NO), "Waro Wanderers": ("Hikurangi", NO),
    "Waterside": ("Wellington", WN), "Waterside Canterbury": ("Christchurch", CH), "Welgasco": ("Wellington", WN),
    "Wellington Technical Old Boys": ("Wellington", WN), "Wellington Thistle": ("Wellington", WN), "Wellington YMCA": ("Wellington", WN),
    "Wellington YMCA B": ("Wellington", WN), "Western AFC": ("Christchurch", CH), "Western Suburbs": ("Porirua", WN),
    "Whakatane Town": ("Whakatane", BP), "Whakatu": ("Hastings", HB), "Whangarei High School Old Boys": ("Whangarei", NO),
    "Whangarei YMCA": ("Whangarei", NO), "Wigram": ("Christchurch", CH), "YMCA (Masterton)": ("Masterton", WR),
}

# grafia (chave) -> nome de exibição; a primeira regex que casa vale
REGRAS: list[tuple[str, str]] = [
    (r"^(auckland )?(harbour|habour) board$", "Auckland Harbour Board"),
    (r"^(auckland|remuera) thistle$|^thistle auckland$", "Auckland Thistle"),
    (r"^(auckland y ?m ?c ?a|ymca auckland)$", "Auckland YMCA"),
    (r"^(invercargill )?(boys brigade old boys|brigadiers)$|^invercargill boys brigade old boys$", "Invercargill Brigadiers"),
    (r"^brooklyn$", "Brooklyn (Wellington)"),
    (r"^(canterbury|university of canterbury)( university)?$", "University of Canterbury"),
    (r"^chelsea 2nds$", "Chelsea (Auckland)"),
    (r"^christchurch city$", "Christchurch City AFC"),
    (r"^christchurch h ?s ?o ?b$|^christchurch high school old boys$", "Christchurch High School Old Boys"),
    (r"^(christchurch )?rangers$", "Christchurch Rangers"),
    (r"^christchurch technical( old boys)?( reserves)$", "Christchurch Technical B"),
    (r"^tech(nical)?( old boys| ob) (hamilton|waikato)$", "Hamilton Technical Old Boys"),   # RSSSF: "Tech Old Boys (Hamilton)"
    (r"^tech(nical)?( old boys| ob) dunedin$", "Dunedin Technical"),                       # RSSSF: "Tech Old Boys (Dunedin)"
    (r"^(christchurch )?tech(nical)?( old boys| ob)?$|^christchurch technical( old boys| ob)?$|^tech old boys$", "Christchurch Technical"),
    (r"^thistle (christchurch|canterbury)$", "Christchurch Thistle"),
    (r"^corinthians$", "Corinthians (Auckland)"),
    (r"^celtic$", "Celtic (Auckland)"),
    (r"^diamonds?$", "Diamond"),
    (r"^dunedin h ?s ?o ?b$", "Dunedin High School Old Boys"),
    (r"^eden$", "Eden"),
    (r"^gisborne thistle( afc)?$", "Gisborne Thistle"),
    (r"^green island( fc)?$", "Green Island"),
    (r"^grey lynn comrades$", "Grey Lynn/Comrades"),
    (r"^hamilton b$", "Hamilton AFC B"),
    (r"^hamilton$", "Hamilton AFC"),
    (r"^(hamilton )?tech(nical)?( old boys| ob)? waikato$|^hamilton technical old boys$|^technical old boys waikato$", "Hamilton Technical Old Boys"),
    (r"^(wellington )?hospital$", "Hospital"),
    (r"^huntly thistle$", "Huntly Thistle"),
    (r"^(lower )?hutt$", "Lower Hutt"),
    (r"^(institute old boys|wellington institute)( wellington)?$", "Institute Old Boys"),
    (r"^king edward t ?c ?o ?b$|^dunedin technical$", "Dunedin Technical"),
    (r"^(wellington )?marist( old boys)?( wellington)?$|^marist wellington$", "Wellington Marist"),
    (r"^metro( college)?$", "Metro FC"),
    (r"^mosgiel( afc)?$", "Mosgiel"),
    (r"^moturoa( afc)?$", "Moturoa"),
    (r"^(mt|mount) roskill$", "Mount Roskill"),
    (r"^(mt|mount) wellington$", "Mount Wellington"),
    (r"^(mt|mount) albert grammar old boys$", "Mount Albert Grammar Old Boys"),
    (r"^(royal )?navy$", "Royal Navy (Auckland)"),
    (r"^new plymouth (ob|old boys)$", "New Plymouth Old Boys"),
    (r"^nomads b$", "Nomads United B"),
    (r"^nomads( a| united)?$", "Nomads United"),
    (r"^north shore( united)?$", "North Shore United"),
    (r"^(norther)?northern(n)?( afc)?$|^northern dunedin$", "Northern AFC"),
    (r"^northern wellington$", "Northern (Wellington)"),
    (r"^old boys invercargill$", "Invercargill Old Boys"),
    (r"^onehunga( athletic club)?$", "Onehunga"),
    (r"^palmerston north returned services association$|^palmerston north rsa$|^rsa$", "Palmerston North RSA"),
    (r"^petone( fc| settlers)?$", "Petone"),
    (r"^post and telegraph$", "Post and Telegraph (Masterton)"),
    (r"^pt chevalier$|^point chevalier$", "Point Chevalier"),
    (r"^pukemiro junction( athletic)?$", "Pukemiro Junction"),
    (r"^queens park( invercargill)?$", "Queens Park (Invercargill)"),
    (r"^rangers auckland$", "Rangers (Auckland)"),
    (r"^riverina( wairoa)?$", "Riverina (Wairoa)"),
    (r"^roslyn wakari( afc)?$", "Roslyn-Wakari"),
    (r"^rotowaro( tigers)?$", "Rotowaro"),
    (r"^rovers( invercargill)?$", "Rovers (Invercargill)"),
    (r"^(saint|st) kilda$", "St Kilda"),
    (r"^(saint|st) andrew ?s( palmerston north| manawatu)?$", "St Andrews (Palmerston North)"),
    (r"^seatoun( afc)?$", "Seatoun"),
    (r"^shamrock( christchurch)?$", "Shamrock (Christchurch)"),
    (r"^scottish wanderers$", "Scottish Wanderers (Wellington)"),
    (r"^tramways$", "Tramways (Auckland)"),
    (r"^(saint|st) albans$", "St Albans"),
    (r"^stop out( sports club)?$", "Stop Out"),
    (r"^swifts$", "Swifts (Wellington)"),
    (r"^wanganui (new )?settlers$", "Wanganui Settlers"),
    (r"^wanganui athletic$|^whanganui athletic$", "Whanganui Athletic"),
    (r"^waterside( wellington)?$", "Waterside"),
    (r"^waterside canterbury( christchurch)?$", "Waterside Canterbury"),
    (r"^wellington ymca b$", "Wellington YMCA B"),
    (r"^(wellington )?ymca( a)?( wellington)?$|^ymca wellington$", "Wellington YMCA"),
    (r"^ymca masterton$", "YMCA (Masterton)"),
    (r"^western( a ?f ?c| christchurch)?$", "Western AFC"),
    (r"^whangarei h ?s ?o ?b$", "Whangarei High School Old Boys"),
    (r"^kahukura( rotorua)?$", "Kahukura"),
    (r"^eastern suburbs( auckland)?$", "Eastern Suburbs"),
    (r"^eastern union( gisborne)?$", "Eastern Union"),
    (r"^maori hill( dunedin)?$", "Maori Hill"),
    (r"^waihopai( invercargill)?$", "Waihopai"),
]
# o artigo da Wikipédia desfaz a grafia ambígua (o nome sozinho não diz qual é)
POR_ALVO: dict[tuple[str, str], str] = {
    ("northern", "Brooklyn Northern United"): "Northern (Wellington)",
    ("northern", "Brooklyn Northern United AFC"): "Northern (Wellington)",
}
_NOMES_CHAVE = {chave(n): n for n in CLUBES}


def clube(nome: str, ano: int, alvo: str | None = None) -> str | None:
    k = chave(nome)
    if (k, alvo or "") in POR_ALVO:
        return POR_ALVO[(k, alvo)]
    sem_cidade = chave(re.sub(r"\s*\([^)]*\)\s*$", "", nome))   # "Eden (Auckland)", "King Edward TCOB (Dunedin)"
    for kk in dict.fromkeys((k, re.sub(r" (a ?f ?c|f ?c|football club|soccer club|sc)$", "", k), sem_cidade)):
        for rx, nome_ex in REGRAS:
            if re.match(rx, kk):
                return nome_ex
        if kk in _NOMES_CHAVE:
            return _NOMES_CHAVE[kk]
    return None
