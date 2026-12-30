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
- separados: Tramways e Manurewa (o Tramurewa, a fusão dos dois, 1931-1932, é o Manurewa: D-164 B, 23/12/2026); Ponsonby e
  Mt Albert-Ponsonby (fusão de 1970); Swifts (= Karori Swifts) e Waterside Karori (a fusão de 1988); Courier Rangers (Auckland, Northern League) e
  Christchurch Rangers (Southern League: jogam a mesma copa nos mesmos anos; pela regra da nzl-1, corrigida em 22/12/2026); Brooklyn e Institute Old Boys;
  Pukemiro e Pukemiro Junction; Millerton All Blacks e Millerton Thistle; Oamaru e Oamaru Rangers; Cobden e
  Cobden-Greymouth; Belmont e North Shore United; Waterside (Wellington) e o Waterside de Christchurch (que é o Woolston: "FORMED 1944 as Waterside ... Name changed to
  Woolston Working Men's Club in 1969", Ultimate NZ Soccer, DBSouthern/id77, com os jogos de 1965-1968; juntado em
  23/12/2026, por ordem do Guilherme); Huntly e Huntly Thistle
  (jogam um contra o outro em 1928; o finalista da ilha Norte de 1923 é o Huntly pela Wikipédia, que cita os jornais, e
  o Huntly Thistle pelo Ultimate NZ Soccer);
- o Christchurch City dos anos 1950-1960 é "Christchurch City AFC" (o "Christchurch City" da nzl-1 é a fusão de 2000);
- nomes genéricos com a cidade: "Northern" é o Northern AFC de Dunedin ("Northern (Wellington)" é outro); "Technical Old
  Boys" é o de Christchurch, salvo o de Hamilton (campeão de 1962: "Hamilton Technical Old Boys") e os de Wellington e
  Wanganui; "Rovers" (1961) é o de Invercargill; "Rangers (Auckland)", "Celtic (Auckland)", "Corinthians (Auckland)";
- homônimos de clubes de outros países ganham a cidade: "Scottish Wanderers (Wellington)" e "Tramways (Auckland)"
  (há os do Brasil), "Shamrock (Christchurch)" (há o de Trinidad e Tobago);
- partes 2 e 3 (1965 em diante): a base é o Ultimate NZ Soccer; o nome que nenhuma regra resolve vira um clube automático
  (limpo: sem a nota grudada, sem o erro de digitação, abreviações por extenso, "Mt." -> "Mount"; clubes_copa.AUTO), sem
  cidade nem região; os da nzl-1 com o nome de lá (_nzl.clube); o link da Wikipédia só junta o nome curto com o artigo
  ("[[Central United|Central]]"); "Johnsonville" da RSSSF = North Wellington; "Old Boys" = Invercargill Old Boys;
  "Celtic" dos anos 1960 = Celtic (Christchurch); homônimos de outros países com a região ("Malvern (Canterbury)",
  "Northern United (Northland)", "Western United (Auckland)");
- correções de 23/12/2026 (ordem do Guilherme): FC Nelson (fusão de 2011) e Nelson Suburbs são dois clubes (jogam entre
  si; o jogo de 2014 com o FC Nelson está como "Nelson Suburbs" na Wikipédia, erro dela); Christchurch City de 2000-2001
  = o da nzl-1 (fusão), não o Christchurch City AFC; Queenstown = Queenstown Rovers; o Red Sox de 1998-2004 = Red Sox
  Riverside (fusão de 1998; o Red Sox Manawatu é de 2005); Woolston WMC (2002-2006) = Woolston, pela regra da nzl-1;
- times B e reservas são clubes separados (Wellington YMCA B, Nomads B, Hamilton AFC B, Christchurch Technical B);
- decisões do Guilherme de 23/12/2026 (parecer da revisão, pela recomendação):
  - D-161: o Diamond (1893; Diamond até 1967, Wellington Diamond United em 1968) é o Wellington United da nzl-1, também nos
    anos 1920; o Wellington United de 1964-1967 (ex-Zealandia), que jogava ao mesmo tempo, fica à parte, como
    "Wellington United (1964-1967)";
  - D-163: o Hospital (Mental Hospital AFC, campeão de 1935) é o Western Suburbs (troca de nome em 1956);
  - D-164 B: o Tramurewa é o Manurewa (troca de nome em 1959); o Tramways fica à parte;
  - D-160: o New Plymouth Old Boys (1940) é o New Plymouth Rangers (o nome desde a fusão com o New Plymouth United no fim
    de 1992), com o nome da nzl-1; o AFC Waikato (1986-1987) é o Waikato United (revisão de 23/12, NZL2-007);
  - D-165: o FC Nelson (fusão de 2011) continua o Nelson United, com o nome da nzl-1 ("Nelson United"), como o Woolston e o
    Wellington United;
- homônimos de outra região, com a região no nome (revisão de 23/12, NZLC-002): "Western Suburbs (Wanganui)" (1966-1968, o
  Ultimate NZ Soccer escreve o de Wellington com "(Well.)"), "Shamrock (Hawke's Bay)" (1965 e 1969), "Eastern Suburbs
  (Whangarei)" ("(Wi)", 1999), "Western (Taranaki)" (2008-2009) e "Central SC (Blenheim)" (o "Central SC" da RSSSF e o
  "Central (Blenheim)" do Ultimate NZ Soccer: o mesmo clube, que recebe o Nelson Suburbs no A&P Showgrounds de Blenheim em
  2023).

Uso: clube(nome, ano, alvo=None) -> nome de exibição (ou None). alvo = artigo do link da Wikipédia (desfaz "Northern").
"""
from __future__ import annotations

import importlib.util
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
    "Celtic (Auckland)": ("Auckland", AK), "Celtic (Christchurch)": ("Christchurch", CH), "Malvern (Canterbury)": ("", CH), "Northern United (Northland)": ("", NO), "Western United (Auckland)": ("Auckland", AK), "Independiente (Waikato)": ("", WK), "Uni-Mount Bohemian": ("Auckland", AK), "Shamrock (Hawke's Bay)": ("", HB), "Chelsea (Auckland)": ("Auckland", AK), "Christchurch City AFC": ("Christchurch", CH), "FC Nelson": ("Nelson", NE),
    "Christchurch High School Old Boys": ("Christchurch", CH), "Christchurch Rangers": ("Christchurch", CH),
    "Christchurch Technical": ("Christchurch", CH), "Christchurch Technical B": ("Christchurch", CH),
    "Christchurch Thistle": ("Christchurch", CH), "Claudelands Rovers": ("Hamilton", WK), "Cobden": ("Cobden", WE),
    "Cobden-Greymouth": ("Greymouth", WE), "Comrades": ("Auckland", AK), "Corinthians (Auckland)": ("Auckland", AK),
    "Dawbers": ("Foxton", MW), "Denniston Celtic": ("Denniston", BU), "Dobson": ("Dobson", WE),
    "Wellington United (1964-1967)": ("Wellington", WN), "Western Suburbs (Wanganui)": ("Wanganui", "Wanganui"),
    "Eastern Suburbs (Whangarei)": ("Whangarei", NO), "Rangers (New Plymouth)": ("New Plymouth", TA), "Porirua City": ("Porirua", WN), "Western (Taranaki)": ("", TA), "Central SC (Blenheim)": ("Blenheim", NE),
    "Dunedin High School Old Boys": ("Dunedin", OT), "Eastern Suburbs": ("Auckland", AK), "Eastern Union": ("Gisborne", PB),
    "Eastown Workshops": ("Wanganui", "Wanganui"), "Eden": ("Auckland", AK), "Foxton": ("Foxton", MW),
    "Frankton Railways": ("Hamilton", WK), "Gisborne Thistle": ("Gisborne", PB), "Glen Massey": ("Glen Massey", WK),
    "Green Island": ("Dunedin", OT), "Grey Lynn": ("Auckland", AK), "Grey Lynn/Comrades": ("Auckland", AK),
    "Greymouth": ("Greymouth", WE), "Greymouth Marist": ("Greymouth", WE), "Hamilton AFC": ("Hamilton", WK),
    "Hamilton AFC B": ("Hamilton", WK), "Hamilton Technical Old Boys": ("Hamilton", WK), "Hamilton United": ("Hamilton", WK),
    "Hamilton Wanderers": ("Hamilton", WK), "Hastings City": ("Hastings", HB), "Hastings United": ("Hastings", HB),
    "Hellabys": ("Auckland", AK), "Hikurangi": ("Hikurangi", NO), "Huntly": ("Huntly", WK), "Huntly Thistle": ("Huntly", WK),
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
    "Ngakawau": ("Ngakawau", BU), "Nomads United": ("Christchurch", CH),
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
    "Karori Swifts": ("Wellington", WN), "Taylorville": ("Taylorville", WE), "Timaru Thistle": ("Timaru", SC),
    "Tokoroa": ("Tokoroa", WK), "Tramways (Auckland)": ("Auckland", AK),
    "Victoria University": ("Wellington", WN), "Waihopai": ("Invercargill", SL), "Waingawa": ("Masterton", WR),
    "Whanganui Athletic": ("Wanganui", "Wanganui"), "Wanganui Settlers": ("Wanganui", "Wanganui"),
    "Wanganui Technical Old Boys": ("Wanganui", "Wanganui"), "Wanganui United": ("Wanganui", "Wanganui"),
    "Wanganui Woollen Mills": ("Wanganui", "Wanganui"), "Waro Corinthians": ("Hikurangi", NO), "Waro Wanderers": ("Hikurangi", NO),
    "Waterside": ("Wellington", WN), "Welgasco": ("Wellington", WN),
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
    (r"^diamonds?$", "Wellington United"),   # D-161: a linha do Diamond é o Wellington United (também nos anos 1920)
    (r"^dunedin h ?s ?o ?b$", "Dunedin High School Old Boys"),
    (r"^eden$", "Eden"),
    (r"^gisborne thistle( afc)?$", "Gisborne Thistle"),
    (r"^green island( fc)?$", "Green Island"),
    (r"^grey lynn comrades$", "Grey Lynn/Comrades"),
    (r"^hamilton b$", "Hamilton AFC B"),
    (r"^hamilton$", "Hamilton AFC"),
    (r"^(hamilton )?tech(nical)?( old boys| ob)? waikato$|^hamilton technical old boys$|^technical old boys waikato$", "Hamilton Technical Old Boys"),
    (r"^(wellington )?hospital$", "Western Suburbs"),   # D-163: Mental Hospital AFC, Western Suburbs desde 1956
    (r"^tramurewa$", "Manurewa"),   # D-164 B: o Tramurewa voltou ao nome Manurewa em 1959
    (r"^huntly thistle$", "Huntly Thistle"),
    (r"^(lower )?hutt$", "Lower Hutt"),
    (r"^(institute old boys|wellington institute)( wellington)?$", "Institute Old Boys"),
    (r"^king edward t ?c ?o ?b$|^dunedin technical$|^king edward tech(nical)?( old boys| ob)$", "Dunedin Technical"),
    (r"^(wellington )?marist( old boys)?( wellington)?$|^marist wellington$", "Wellington Marist"),
    (r"^metro( college)?$", "Metro FC"),
    (r"^mosgiel( afc)?$", "Mosgiel"),
    (r"^mot[ou]roa( afc)?$", "Moturoa"),   # "Motoroa" (RSSSF nz00; revisão de 30/12/2026, RC5-471)
    # grafias da RSSSF nz00 que o casamento não pegava (RC5-471)
    (r"^olympic wellington$", "Wellington Olympic"),
    (r"^(palm|palmerston) (nth|north) marist$|^pn marist$", "Marist Palmerston North"),
    (r"^(mt|mount) roskill$", "Mount Roskill"),
    (r"^(mt|mount) wellington$", "Mount Wellington"),
    (r"^(mt|mount) albert grammar old boys$", "Mount Albert Grammar Old Boys"),
    (r"^(royal )?navy$", "Royal Navy (Auckland)"),
    (r"^new plymouth (ob|old boys)$", "New Plymouth Rangers"),   # D-160: o Rangers (1993) continua o Old Boys (1940)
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
    (r"^(karori )?swifts$", "Karori Swifts"),
    (r"^wanganui (new )?settlers$", "Wanganui Settlers"),
    (r"^wanganui athletic$|^whanganui athletic$", "Whanganui Athletic"),
    (r"^waterside( wellington)?$", "Waterside"),
    (r"^waterside canterbury( christchurch)?$", "Woolston"),   # o Waterside de Christchurch virou Woolston WMC em 1969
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

# 1965 em diante (partes 2 e 3): grafias do Ultimate NZ Soccer e da Wikipédia
REGRAS_ANO: list[tuple[str, str, int, int]] = [   # (regex sobre a chave, nome, ano inicial, ano final); antes das de cima
    (r"^northern (well|wellington)$", "Northern (Wellington)", 1923, 2100),
    # um clube só, com o nome de hoje (D-03; NZL2-009, 30/12/2026): ultimatenzsoccer.com/DBSouthern/id70.htm "Papanui-Redwood
    # FORMED 1974 as Papanui Suburbs Working Men's Club. Changed name to Papanui Suburbs in 1983. Changed name to
    # Papanui-Redwood in 1985" (e a história do clube, sporty.co.nz/papanuiredwoodafc); id71.htm "Parklands United FORMED
    # 1967 as North Beach United. Changed name to North Beach Parklands in 1984. Changed name to Parklands United in 1996"
    (r"^papanui( suburbs)?( working mens club)?$|^papanui redwood$", "Papanui Redwood", 1974, 2100),
    (r"^north beach( united| parklands)?$|^parklands( united)?$|^parlands united$", "Parklands United", 1967, 2100),
    (r"^shamrock (hb|hawke ?s bay)$", "Shamrock (Hawke's Bay)", 1923, 2100),
    (r"^shamrock (chch|christchurch)$", "Shamrock (Christchurch)", 1923, 2100),
    (r"^christchurch city$", "Christchurch City AFC", 1923, 1999),
    (r"^christchurch city$", "Christchurch City", 2000, 2001),   # a fusão de 2000 (nzl-1), não o clube antigo
    (r"^queenstown$", "Queenstown Rovers", 1983, 2100),   # Queenstown AFC/Rovers: um clube só (Wikipédia "Queenstown AFC")
    (r"^red sox$", "Red Sox Riverside", 1998, 2004),   # o "Red Sox" de 1998 em diante é a fusão Red Sox Riverside (RSSSF nz97)
    (r"^central$", "Central United", 1962, 2100),   # o Central United (Auckland) nasceu como "Central" em 1962
    (r"^old boys$", "Invercargill Old Boys", 1965, 2100),   # Ultimate NZ Soccer: sempre contra clubes de Southland
    (r"^johnsonville$", "North Wellington", 1972, 2100),   # RSSSF "Johnsonville" = Ultimate NZ Soccer "North Wellington"
    # D-161: o "Wellington United" de 1964-1967 é o ex-Zealandia, que jogava ao mesmo tempo que o Diamond ("Wellington
    # Diamond" na RSSSF); o Wellington United da nzl-1 é a linha do Diamond (fusão de 1968)
    (r"^wellington united$", "Wellington United (1964-1967)", 1964, 1967),
    # D-165: o FC Nelson (2011) continua o Nelson United (Wikipédia "FC Nelson"), com o nome da nzl-1
    (r"^fc nelson$", "Nelson United", 2011, 2100),
    # homônimos de outra região, pela região que o Ultimate NZ Soccer escreve (revisão de 23/12, NZLC-002)
    (r"^eastern suburbs (wi|whangarei)$", "Eastern Suburbs (Whangarei)", 1965, 2100),
    (r"^waterside karori$", "Waterside", 1923, 1987),
    # o "New Plymouth Rangers" de antes da fusão do fim de 1992 é outro clube: em 1989 ele cai na 1ª fase e o Old Boys vai às
    # quartas (D-160: o Rangers de 1993 em diante continua o Old Boys)
    (r"^new plymouth rangers$", "Rangers (New Plymouth)", 1965, 1992),
    (r"^(afc |fc )?waikato$", "Waikato United", 1986, 1987),   # AFC Waikato (1986) = Waikato United desde 1988 (NZL2-007)   # o Waterside Karori é a fusão de 1988 (RC5-141: 1971)
    (r"^western taranaki$", "Western (Taranaki)", 1965, 2100),
    (r"^central (sc|blenheim)$|^central sc blenheim$", "Central SC (Blenheim)", 1965, 2100),
    # University-Mount Wellington (fusão de 2000) entra como Mount Wellington, como na nzl-1 (que só vai até 2002)
    (r"^(uni|university) (mt|mount) wellington$", "Mount Wellington", 1998, 2015),
    # de 2016 em diante o Ultimate NZ Soccer tem o "Uni-Mount Bohemian" (o Bohemian Celtic segue à parte) e a Wikipédia
    # chama o mesmo clube de "Uni-Mt Wellington": um clube só, com o nome do Ultimate NZ Soccer
    (r"^(uni|university) (mt|mount) (wellington|bohemian( celtic)?)$", "Uni-Mount Bohemian", 2016, 2100),
    # homônimos de clubes de outros países: com a região (pelos adversários no Ultimate NZ Soccer)
    (r"^malvern$", "Malvern (Canterbury)", 1965, 2100),
    (r"^northern united$", "Northern United (Northland)", 1965, 2100),
    (r"^western united$", "Western United (Auckland)", 1965, 2100),
    (r"^independiente$", "Independiente (Waikato)", 1965, 2100),   # 2019, contra o Otorohanga; há o da Argentina
    (r"^celtic$", "Celtic (Christchurch)", 1965, 2100),     # 1967: contra Northern Hearts, Canterbury University, Western
]
ERROS = {   # erros de digitação das fontes -> a grafia certa
    "invercargill untied": "Invercargill United", "linton amry": "Linton Army", "miarmar rangers": "Miramar Rangers",
    "ngaruwahia united": "Ngaruawahia United", "grants braes": "Grant Braes", "albany wairau utd": "Albany Wairau United",
    "otahuhu u": "Otahuhu United", "havelock north w": "Havelock North Wanderers", "wanganui east ath": "Wanganui East Athletic",
    # RSSSF
    "cyfc": "Christian Youth", "kaipoi": "Kaiapoi Town", "kawaerau": "Kawerau Town", "island bay": "Island Bay United",
    "queen s park": "Queens Park", "queens park": "Queens Park", "palmerston north marist": "Marist Palmerston North",
    "columbus waterside": "Waterside", "col waterside": "Waterside",   # o Waterside (Wellington) com o patrocinador
    "wellington waterside": "Waterside", "wainui": "Wainuiomata", "wainouiomata": "Wainuiomata", "manakau city": "Manukau City",
    "havelock north wand": "Havelock North Wanderers", "south canterbury": "South Canterbury United",
    "south canterbury utd": "South Canterbury United", "south auckland ranger": "South Auckland Rangers",
    "st albans shirley": "St Albans Shirley", "shirley st albans": "St Albans Shirley", "invercargill marist": "Marist Invercargill",
    "te atatau": "Te Atatu", "ta atatu": "Te Atatu", "roturua suburbs": "Rotorua Suburbs", "rororua suburbs": "Rotorua Suburbs",
    "onehungara mangere": "Onehunga-Mangere United", "onehunga mangere": "Onehunga-Mangere United", "nongotaha": "Ngongotaha",
    "ngongataha": "Ngongotaha", "mirama rangers": "Miramar Rangers", "waihopi": "Waihopai", "st kilda mornington": "St Kilda-Mornington",
    "new plymouth utd": "New Plymouth United", "napier tech": "Napier Technical", "n p city": "New Plymouth City",
    "techinical": "Technical", "wellington diamond": "Wellington Diamond United", "claudlands rovers": "Claudelands Rovers",
    "hertz whangarei": "Whangarei City", "hertz whangarei city": "Whangarei City",   # o Whangarei City com o patrocinador
    "bnu": "Brooklyn Northern United", "i cargill thistle": "Invercargill Thistle", "for hill milford": "Forrest Hill-Milford United",
    "burndale utd": "Burndale United", "canterbury uni": "University of Canterbury", "queens s park": "Queens Park",
    "southland s hsob": "Southland High School Old Boys", "napier tech": "Napier Technical", "cyfa": "Christian Youth",
    # parte 3
    "nz celtic supporters nsu": "NZ Celtic Supporters",   # 2008: o mesmo clube nas 3ª e 4ª fases
    "fc twenty11": "FC Twenty 11", "canterbury universities": "University of Canterbury", "paekakariri": "Paekakariki",
    # revisão de 23/12 (NZLC-006): o mesmo clube com erro de digitação ou com a nota da fonte grudada no nome
    "western subrubs": "Western Suburbs", "marist palm north": "Marist Palmerston North", "northern heart": "Northern Hearts",
    "madhatters": "Mad Hatters", "petone wests": "Petone",   # 2005: "Wests won 3-0 but fielded an ineligible player"
    "island bay united marist": "Island Bay United",   # 2022: "Marist won 4-3 but fielded ineligible player"
    # revisão de 24/12/2026 (NZLC-006, os "prováveis"): o mesmo clube; os dois nomes não coexistem como clubes diferentes e
    # jogam com os mesmos vizinhos. Maycenvale e Maycenvale United (1998: um vence a 1ª fase, o outro joga a 2ª); South End
    # United e Southend United (Invercargill, só com clubes de Southland); Selwyn (2010-2012) e Selwyn United (desde 2013);
    # Fury (2008) e AFC Fury (2013), os dois contra o East Coast Bays. O Kawerau fica à parte do Kawerau Town: o de 2015 é o
    # "Kawerau SC" / "Kawerau Sports Club" (RSSSF e Ultimate NZ Soccer), outro nome; o de 1964 é só da Wikipédia
    "maycenvale": "Maycenvale United", "south end united": "Southend United", "selwyn": "Selwyn United", "fury": "AFC Fury",
    "malthouse greenhithe city": "Greenhithe City",   # 2000, RSSSF "Drury wbd Malthouse Greenhithe City" (NZLC-003)
}
_ABREV = [(r"\bHSOB\b", "High School Old Boys"), (r"\bBHS\b", "Boys High School"), (r"\bCOB\b", "College Old Boys"),
          (r"\bOB\b", "Old Boys"), (r"\bHS\b", "High School"), (r"\bTech\.", "Technical"), (r"\bMt\.?\s", "Mount "),
          (r"\bSt\.\s", "St "), (r"\bUtd\b", "United"), (r"\(Well\.?\)", "(Wellington)"), (r"\(Chch\)", "(Christchurch)"),
          (r"\(HB\)", "(Hawke's Bay)"), (r"^Chch\b", "Christchurch"), (r"^Sth\.?\s", "South "), (r"\bSaint\s", "St "), (r"^N\.? Plymouth\b", "New Plymouth"),
          (r"^S\.? Auckland\b", "South Auckland"), (r"^Wellington D\.? (United|Utd)$", "Wellington Diamond United")]


def limpa(nome: str) -> str:
    """O nome sem a nota grudada ("AFC Waikato * fielded ineligible player", "Christchurch United drew first leg 2-2"),
    sem o erro de digitação e com as abreviações por extenso ("Napier Boys HSOB" -> "Napier Boys High School Old Boys")."""
    n = re.sub(r"\s*\*.*$|\s+drew (first|second) leg.*$", "", nome).strip()
    n = ERROS.get(chave(n), n)
    for rx, por in _ABREV:
        n = re.sub(rx, por, n)
    n = re.sub(r"\s+", " ", n).strip()
    return ERROS.get(chave(n), n)   # de novo depois das abreviações ("Sth Canterbury" -> "South Canterbury" -> ...)


_esp = importlib.util.spec_from_file_location("clubes_nzl_liga", Path(__file__).resolve().parent.parent / "nzl-1" / "clubes_nzl.py")
_nzl = importlib.util.module_from_spec(_esp)   # os nomes da nzl-1 (1970 em diante)
_esp.loader.exec_module(_nzl)
AUTO: dict[str, str] = {}   # chave -> nome de exibição dos clubes que não estão nas regras (o 1º nome visto, limpo)


def _por_alvo(nome: str, alvo: str | None) -> str | None:
    """O link da Wikipédia só decide quando o nome é o começo do título do artigo ("[[Central United|Central]]"): é o
    mesmo clube com o nome curto, não uma fusão."""
    if not alvo:
        return None
    t = re.sub(r"\s*\((soccer|.*football.*)\)\s*$|\s+(a\.?f\.?c\.?|f\.?c\.?|afc)$", "", alvo, flags=re.I).strip()
    if chave(t).startswith(chave(nome)) and chave(t) != chave(nome):
        return _NOMES_CHAVE.get(chave(t)) or (_nzl.CLUBES and next((n for n in _nzl.CLUBES if chave(n) == chave(t)), None))
    return None


def clube(nome: str, ano: int, alvo: str | None = None, auto: bool = False) -> str | None:
    """Nome de exibição. auto=True cria o nome (limpo) quando nenhuma regra resolve (partes 2 e 3)."""
    k = chave(nome)
    if (k, alvo or "") in POR_ALVO:
        return POR_ALVO[(k, alvo)]
    nome_l = limpa(nome) if ano >= 1965 else nome
    k = chave(nome_l)
    sem_cidade = chave(re.sub(r"\s*\([^)]*\)\s*$", "", nome_l))   # "Eden (Auckland)", "King Edward TCOB (Dunedin)"
    candidatas = list(dict.fromkeys((k, re.sub(r" (a ?f ?c|f ?c|football club|soccer club|sc)$", "", k), sem_cidade)))
    for kk in candidatas:
        for rx, nome_ex, a0, a1 in REGRAS_ANO:
            if a0 <= ano <= a1 and re.match(rx, kk):
                return nome_ex
    for kk in candidatas[:2]:
        for rx, nome_ex in REGRAS:
            if re.match(rx, kk):
                return nome_ex
        if kk in _NOMES_CHAVE:
            return _NOMES_CHAVE[kk]
    if ano >= 1965 and (n := _nzl.clube(nome_l, max(ano, 1970)) or _nzl.clube(nome, max(ano, 1970))):
        return n
    if (n := _por_alvo(nome_l, alvo)):
        return n
    for rx, nome_ex in REGRAS:   # sem a cidade entre parênteses só depois da nzl-1 ("Western Suburbs (Well.)")
        if re.match(rx, sem_cidade):
            return nome_ex
    if sem_cidade in _NOMES_CHAVE:
        return _NOMES_CHAVE[sem_cidade]
    if auto:
        return AUTO.setdefault(k, nome_l)
    return None
