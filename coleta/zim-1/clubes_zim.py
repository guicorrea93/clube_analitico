"""Identidade dos clubes do Zimbábue (e da Rodésia): cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de
exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Dynamos", "CAPS United", "Highlanders",
  "Hwange").
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (zimbchamp.html) e pelas notas das páginas
  ("renamed", "aka", "formerly known as", "later renamed"):
  Black Aces = Chibuku ("Black Aces (Harare) [includes Chibuku]"; decisão do Guilherme, 23/12: a RSSSF manda) = Blue
  Line Aces ("Blue Line Aces aka Black Aces", 1989); Arcadia United = Karls United ("Arcadia known as Karls United due
  to sponsorship", 1984); Mhangura = Mangula ("Mangula later renamed Mhangura", 1973); Ziscosteel = Risco ("ZISCO ...
  known as RISCO before independence", 1989); Hwange = Wankie ("Wankie were renamed Hwange", 2005); Buymore = CAPS FC
  ("Buymore were renamed CAPS FC", 2007); Shooting Stars = Davison Chemicals ("renamed Shooting Stars following a
  take-over", 2006; o Davison Chemicals não jogou a 1ª divisão); Eiffel Flats = Eiffel Wildcats ("a merger of Eiffel
  Flats and Athletico Wildcats", 2005, com a vaga do Eiffel Flats); Chiredzi FC = Hippo Valley ("formerly known as Hippo
  Valley", 2014); FC Platinum = Mimosa ("promoted side Mimosa FC were renamed FC Platinum", 2011); Gweru United = Gwelo
  United (a cidade de Gwelo passou a se chamar Gweru em 1982); Highlanders = Matebeleland Highlanders = Bulawayo
  Highlanders = Zimbabwe Highlanders; Darryn Textiles = Darryn T = DT Africa United ("DT Africa United (formerly as
  Darryn Textiles in top level)", 2005); Air Zimbabwe Jets = Jets; Railstars = United Railstars; Njube Sundowns =
  Sundowns; Shabanie Mine = Shabanie; Kiglon = Kiglon Bird; Herentals = Herentals College; Tsholotsho Pirates =
  Tsholotsho; Blue Rangers = Blue Ribbon ("promoted side Blue Ribbon were renamed Blue Rangers", 2011); Triangle
  United = Triangle; Ngezi Platinum Stars = Ngezi Platinum; Mutare City Rovers = Mutare City.
- Separados: o State House Tornados (campeão de 1967; "[defunct]" na lista) e o Tornadoes de 1988; as franquias
  vendidas ficam como clubes diferentes: Blackpool e Motor Action ("Motor Action took over the franchise of defunct
  Blackpool", 2000; "they went out of existence and Motor Action were formed as a new club"), Tanganda e Mutare United
  ("Tanganda sold their franchise to Mutare United for 1996"), Grain Tigers e Arcadia United ("Grain Tigers sold
  franchise to Arcadia United for 1996"), Eastern Lions e Bantu Rovers ("sold their franchise to newly formed Bantu
  Tshintsha Guluva Rovers", 2009); o Wankie United de 1976 e o Wankie (sem nota que os ligue); o Umtali de 1976 e os
  clubes de Mutare.
- O Black Rhinos (o clube do exército) jogou em Mutare nos anos 1980 e 1990 e em Harare depois: é um só.
- Nomes do ogol: "Caps Chitungwiza" (o Buymore), "Monomotapa Utd", "Blue Ribbon", "Dongo", "Hunters FC", "Scotland
  Mabvuku", "Wha Wha"; o ogol chama o Eastern Lions de 2008 de "Bantu Rovers" e o Highlanders de um jogo de 2019 de
  "Highfield Utd" (casado pelo código do clube).
- Nomes com a cidade (o mesmo nome em outro país, ou nome genérico): Highlanders de Bulawayo (a nga-1 tem o
  Highlanders), AmaZulu de Bulawayo (o da rsa-1), Blackpool de Harare (o da eng-1), Dynamos de Harare, Black Aces de
  Harare, Black Mambas de Harare (a ken-1 tem o Black Mamba), Eagles de Chitungwiza, Gunners de Harare, Buffaloes de
  Mutare, Highway de Mutare, Shooting Stars de Harare (a nga-1 tem o Shooting Stars de Ibadan), St Pauls de Musami; sem
  cidade nas fontes, o país: Bata (Zimbábue) (o da bol-1), Happy Valley (Zimbábue) (o da hkg-1), Rio Tinto (Zimbábue)
  (o da bra-pb-1), Tornadoes (Zimbábue).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

HRE = ("Harare", "Harare")
CHT = ("Chitungwiza", "Harare")
BYO = ("Bulawayo", "Bulawayo")
GWE = ("Gweru", "Midlands")
KWE = ("Kwekwe", "Midlands")
ZVI = ("Zvishavane", "Midlands")
RED = ("Redcliffe", "Midlands")
SHU = ("Shurugwi", "Midlands")
MUT = ("Mutare", "Manicaland")
RUS = ("Rusape", "Manicaland")
CHS = ("Chisumbanje", "Manicaland")
MAS = ("Masvingo", "Masvingo")
CHI = ("Chiredzi", "Masvingo")
BIK = ("Bikita", "Masvingo")
MAR = ("Marondera", "Mashonaland East")
MUS = ("Musami", "Mashonaland East")
KAD = ("Kadoma", "Mashonaland West")
CHE = ("Chegutu", "Mashonaland West")
KAR = ("Kariba", "Mashonaland West")
NOR = ("Norton", "Mashonaland West")
NGE = ("Ngezi", "Mashonaland West")
MHA = ("Mhangura", "Mashonaland West")
BIN = ("Bindura", "Mashonaland Central")
SHA = ("Shamva", "Mashonaland Central")
HWA = ("Hwange", "Matabeleland North")
TSH = ("Tsholotsho", "Matabeleland North")
GWA = ("Gwanda", "Matabeleland South")
BEI = ("Beitbridge", "Matabeleland South")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {}
# país dos clubes que não são do Zimbábue
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ---------------------------------------------------------------------------------------------------- Harare
    ("Dynamos de Harare", r"dynamos(?: fc)?(?: harare| salisbury)?$", HRE, 1900, 2100),
    ("CAPS United", r"caps(?: united| utd)?(?: fc)?(?: harare| salisbury)?$", HRE, 1900, 2006),
    ("CAPS United", r"caps(?: united| utd)(?: fc)?(?: harare| salisbury)?$|caps$", HRE, 2007, 2100),
    ("Buymore", r"buymore(?: chitungwiza)?$|caps(?: fc)? chitungwiza$|caps fc$", CHT, 1900, 2100),
    ("Black Aces de Harare", r"(?:black|blue line) aces(?: harare)?$|chibuku(?: shumba)?(?: salisbury)?$", HRE, 1900, 2100),
    ("Black Rhinos", r"black rhinos(?: harare| mutare)?$", HRE, 1900, 2100),
    ("Black Mambas de Harare", r"black mambas(?: harare)?$", HRE, 1900, 2100),
    ("Arcadia United", r"arcadia(?: united)?(?: harare| salisbury)?$|karls united$", HRE, 1900, 2100),
    ("Blackpool de Harare", r"blackpool(?: harare)?$", HRE, 1900, 2100),
    ("Motor Action", r"motor action(?: harare)?$", HRE, 1900, 2100),
    ("Monomotapa United", r"monom[ao]tapa(?: united| utd)?(?: harare)?$", HRE, 1900, 2100),
    ("Air Zimbabwe Jets", r"air zim(?:b|babwe)?(?: jets)?(?: harare)?$|jets$", HRE, 1900, 2100),
    ("Darryn Textiles", r"darryn t(?:extiles)?(?: africa)?(?: harare)?$|dt africa(?: united)?$", HRE, 1900, 2100),
    ("Rufaro Rovers", r"rufaro rovers$", NADA, 1900, 2100),
    ("Sporting Lions", r"sporting lions(?: harare)?$", HRE, 1900, 2100),
    ("Kambuzuma United", r"kambuzuma(?: united)?(?: harare)?$", HRE, 1900, 2100),
    ("Gunners de Harare", r"gunners(?: fc)?(?: harare)?$", HRE, 1900, 2100),
    ("Shooting Stars de Harare", r"shooting stars(?: harare)?$", HRE, 1900, 2100),
    ("Lengthens", r"(?:ctc )?leng(?:h)?th?ens(?: kuwadzana harare| harare)?$", HRE, 1900, 2100),
    ("Douglas Warriors", r"douglas warriors(?: harare)?$", HRE, 1900, 2100),
    ("Blue Rangers", r"blue rangers(?: harare)?$|blue ribbon$", HRE, 1900, 2100),
    ("Harare City", r"harare city(?: fc)?(?: harare)?$", HRE, 1900, 2100),
    ("Flame Lily", r"flame lily(?: harare)?$", HRE, 1900, 2100),
    ("Yadah Stars", r"yadah(?: stars)?(?: fc)?$", NADA, 1900, 2100),
    ("Herentals", r"herentals(?: college)?(?: fc)?(?: harare)?$", HRE, 1900, 2100),
    ("Cranborne Bullets", r"cranborne bullets$", NADA, 1900, 2100),
    ("Scottland FC", r"scott?land(?: fc)?(?: mabvuk[ou] harare| mabvuk[ou]| harare)?$", HRE, 1900, 2100),
    ("Circle United", r"circle(?: united)?$", HRE, 1900, 2100),
    ("Salisbury Callies", r"salisbury callies$", HRE, 1900, 2100),
    ("Salisbury City", r"salisbury city$", HRE, 1900, 2100),
    ("Salisbury Sables", r"(?:salisbury|harare) sables$", HRE, 1900, 2100),
    ("State House Tornados", r"state house tornad(?:o|oe)s(?: salisbury| harare)?$", HRE, 1900, 2100),
    ("Tornadoes (Zimbábue)", r"tornad(?:o|oe)s$", NADA, 1900, 2100),
    ("Metal Box", r"metal box$", NADA, 1900, 2100),
    ("Mashonaland United", r"mashonaland united$", NADA, 1900, 2100),
    ("Fire Batteries", r"fire batteries$", CHT, 1900, 2100),
    ("Kiglon", r"kiglon(?: bird)?(?: chitungwiza)?$", CHT, 1900, 2100),
    ("Eagles de Chitungwiza", r"eagles(?: chitungwiza)?$", CHT, 1900, 2100),
    # -------------------------------------------------------------------------------------------------- Bulawayo
    ("Highlanders de Bulawayo", r"(?:zimbabwe |bulawayo |matebeleland |matabeleland )?highlanders(?: bulawayo)?$", BYO, 1900, 2100),
    ("Zimbabwe Saints", r"zim(?:babwe)? saints(?: bulawayo)?$", BYO, 1900, 2100),
    ("AmaZulu de Bulawayo", r"amazulu(?: bulawayo)?$", BYO, 1900, 2100),
    ("Railstars", r"(?:united )?railstars(?: bulawayo| gwanda)?$", BYO, 1900, 2100),
    ("Njube Sundowns", r"(?:njube )?sundowns(?: bulawayo(?: gwanda)?)?$", BYO, 1900, 2100),
    ("Chicken Inn", r"chicken inn(?: bulawayo)?$", BYO, 1900, 2100),
    # (o ogol chama o Eastern Lions de 2008 de "Bantu Rovers", o clube que comprou a vaga dele em 2009)
    ("Eastern Lions", r"bantu rovers$", ("Mutare", "Manicaland"), 2008, 2008),
    ("Bantu Rovers", r"bantu(?: tshintsha guluva)? rovers(?: bulawayo)?$", BYO, 1900, 2100),
    ("How Mine", r"how mine(?: how mine)?$", ("How Mine", "Matabeleland South"), 1900, 2100),
    ("Bulawayo City", r"bulawayo city(?: bulawayo)?$", BYO, 1900, 2100),
    ("Bulawayo Chiefs", r"bulawayo chiefs$", BYO, 1900, 2100),
    ("Quelaton", r"quelaton(?: njube)?$", BYO, 1900, 2100),
    ("Arenel Movers", r"arenel movers$", NADA, 1900, 2100),
    ("Bulawayo Rovers", r"bulawayo rovers$", BYO, 1900, 2100),
    ("Bulawayo Sables", r"bulawayo sables$", BYO, 1900, 2100),
    ("Bulawayo Rangers", r"bulawayo rangers$", BYO, 1900, 2100),
    ("Black Chiefs", r"black chiefs$", BYO, 1900, 2100),
    # ---------------------------------------------------------------------------------------------------- Midlands
    ("Chapungu", r"chapungu(?: united)?(?: gweru| harare)?$", GWE, 1900, 2100),
    ("Gweru United", r"gw(?:elo|eru)(?: united)?(?: gweru)?$", GWE, 1900, 2100),
    ("Hardbody", r"hardbody(?: gweru)?$", GWE, 1900, 2100),
    ("TelOne", r"telone(?: fc)?$", GWE, 1900, 2100),
    ("Whawha", r"wha ?wha(?: gweru)?$", GWE, 1900, 2100),
    ("Sheasham", r"sheasham$", GWE, 1900, 2100),
    ("Lancashire Steel", r"lancashire(?: steel)?(?: kwekwe| redcliffe)?$", KWE, 1900, 2100),
    ("Kwekwe Cables", r"kwekwe cables(?: kwekwe)?$", KWE, 1900, 2100),
    ("Kwekwe United", r"kwekwe united(?: fc)?$", KWE, 1900, 2100),
    ("Hardrock FC", r"hardrock(?: fc)?(?: kwekwe)?$", KWE, 1900, 2100),
    ("Chrome Stars", r"chrome stars$", KWE, 1900, 2100),
    ("Ziscosteel", r"zisco ?steel(?: redcliffe)?$|risco$", RED, 1900, 2100),
    ("FC Platinum", r"(?:f ?c )?platinum(?: zvishavane)?$|mimosa(?: fc)?$", ZVI, 1900, 2100),
    ("Shabanie Mine", r"shabanie(?: mine)?(?: shabanie| zvishavane)?$", ZVI, 1900, 2100),
    ("Nichrut", r"nichrut(?: fc)?$", SHU, 1900, 2100),
    # ------------------------------------------------------------------------------------------------- Manicaland
    ("Buffaloes de Mutare", r"buffaloes(?: mutare)?$", MUT, 1900, 2100),
    ("Highway de Mutare", r"highway(?: mutare)?$", MUT, 1900, 2100),
    ("Eastern Lions", r"eastern lions(?: mutare)?$", MUT, 1900, 2100),
    ("Tanganda", r"tanganda$", MUT, 1900, 2100),
    ("Mutare United", r"mutare united$", MUT, 1900, 2100),
    ("Mutare City Rovers", r"mutare city(?: rovers)?(?: mutare)?$", MUT, 1900, 2100),
    ("Manica Diamonds", r"manica diamonds$", NADA, 1900, 2100),
    ("Tenax", r"tenax(?: fc)?$", MUT, 1900, 2100),
    ("Umtali", r"umtali$", MUT, 1900, 2100),
    ("Sakubva", r"sakubva$", NADA, 1900, 2100),
    ("Dongo Sawmills", r"dongo(?: sawmills)?(?: rusape)?$", RUS, 1900, 2100),
    ("Grain Tigers", r"grain tigers$", RUS, 1900, 2100),
    ("Green Fuel", r"green fuel$", CHS, 1900, 2100),
    # --------------------------------------------------------------------------------------------------- Masvingo
    ("Masvingo United", r"masvingo(?: united| utd)?(?: masvingo)?$", MAS, 1900, 2100),
    ("FC Victoria", r"fc victoria(?: masvingo)?$", MAS, 1900, 2100),
    ("Chiredzi FC", r"chiredzi(?: fc)?(?: chiredzi)?$|hippo valley$", CHI, 1900, 2100),
    ("Triangle United", r"triangle(?: united)?(?: fc)?(?: chiredzi)?$", CHI, 1900, 2100),
    ("Bikita Minerals", r"bikita minerals$", BIK, 1900, 2100),
    # ------------------------------------------------------------------------------------- províncias de Mashonaland
    ("Blue Swallows", r"blue swallows(?: marondera)?$", MAR, 1900, 2100),
    ("St Pauls de Musami", r"st\.? pauls?(?: s)?(?: musami| murehwa)?$", MUS, 1900, 2100),
    ("Eiffel Flats", r"eiffel(?: flats| wild ?cats)(?: kadoma)?$", KAD, 1900, 2100),
    ("Tongogara", r"tongogara(?: kadoma)?$", KAD, 1900, 2100),
    ("Rio Tinto (Zimbábue)", r"rio tinto$", NADA, 1900, 2100),
    ("Chegutu Pirates", r"chegutu pirates$", CHE, 1900, 2100),
    ("ZPC Kariba", r"zpc kariba(?: fc)?(?: kariba)?$", KAR, 1900, 2100),
    ("MWOS FC", r"mwos(?: fc)?$", NOR, 1900, 2100),
    ("Ngezi Platinum Stars", r"ngezi platinum(?: stars)?$", NGE, 1900, 2100),
    ("Mhangura", r"m(?:h)?angu(?:r|l)a(?: fc)?(?: mhangura)?$", MHA, 1900, 2100),
    ("Hackney", r"hackney$", MHA, 1900, 2100),
    ("Mwana Africa", r"mwana africa(?: bindura)?$", BIN, 1900, 2100),
    ("Simba Bhora", r"simba bhora(?: shamva)?$", SHA, 1900, 2100),
    ("Mushowani Stars", r"mushowani stars$", NADA, 1900, 2100),
    # ----------------------------------------------------------------------------------------- Matabeleland
    ("Hwange", r"(?:wankie|hwange)(?: fc)?(?: hwange)?$", HWA, 1900, 2100),
    ("Wankie United", r"wankie united$", HWA, 1900, 2100),
    ("Tsholotsho Pirates", r"tsholotsho(?: pirates)?$", TSH, 1900, 2100),
    ("Border Strikers", r"border strikers(?: beitbridge)?$", BEI, 1900, 2100),
    ("Underhill", r"underhill(?: beitbridge)?$", BEI, 1900, 2100),
    ("Triple B", r"triple b(?: beitbridge)?$", BEI, 1900, 2100),
    # ------------------------------------------------------------------------------- cidade não dita nas fontes
    ("Shushine", r"shu ?shine$", NADA, 1900, 2100),
    ("Bata (Zimbábue)", r"bata$", NADA, 1900, 2100),
    ("Happy Valley (Zimbábue)", r"happy valley$", NADA, 1900, 2100),
    ("Mutanga", r"mutanga$", NADA, 1900, 2100),
    ("E'Lands", r"e lands$", NADA, 1900, 2100),
    ("G'ma", r"g ma$", NADA, 1900, 2100),
    ("Agama FC", r"agama(?: fc)?$", NADA, 1900, 2100),
    ("FC Hunters", r"(?:fc )?hunters(?: fc)?$", NADA, 1900, 2100),
]

CLUBES: dict[str, tuple[str, str]] = {nome: lugar for nome, _, lugar, _, _ in _DADOS}
REGRAS: list[tuple[str, str, int, int]] = [(rx, nome, a0, a1) for nome, rx, _, a0, a1 in _DADOS]


def _regra(k: str, ano: int) -> str | None:
    for rx, nome, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.match(rf"^(?:{rx})", k):
            return nome
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido). O parêntese do fim
    ("Dynamos (Harare)", "Scottland FC (Mabvuko, Harare)") vale primeiro como parte do nome; sem regra assim, sai."""
    if not nome:
        return None
    if nome.strip() in EXATOS:
        return EXATOS[nome.strip()] or None
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"\s*\(\?!?\)", "", nome)
    nome = re.sub(r"[*.]+$", "", nome).strip()
    if cidade:
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    # (com o "FC" primeiro: "CAPS FC", o Buymore de 2007 e 2008, não é o CAPS United)
    if (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s+(FC|F\.C\.?|SC|C)$", "", nome)   # ("Lancashire Steel F.C.", do ogol: o ponto do fim já saiu)
    return _regra(chave(nome), ano)
