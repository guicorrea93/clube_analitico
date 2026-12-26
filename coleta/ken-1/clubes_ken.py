"""Identidade dos clubes do Quênia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome de hoje ou o mais usado pela RSSSF recente ("Gor Mahia", "AFC Leopards", "Tusker FC");
- as páginas abreviam os nomes nas rodadas ("Mathare U", "Kisima B", "Sher A", "Nzoia S", "Adm. Police"): cada grafia
  na regra do clube; os nomes curtos que mudam de clube com o tempo vão por ano ("Police": Nakuru Police até 2001, Kenya
  Police de 2002 em diante; "Eldoret": o Eldoret de 1965, o Eldoret KCC nos anos 1990; "Kisumu": o de 1964, o Kisumu
  Telkom nos anos 1990);
- o mesmo clube com outro nome é um só (decisão D-29 a), pela lista de títulos e pelas notas das páginas da RSSSF:
  AFC Leopards = Abaluhya FC ("Abaluhya FC were renamed AFC Leopards SC on November 16, 1980"); Tusker FC = Kenya
  Breweries ("Kenya Breweries changed name to Tusker FC before the season", 1999); Imara FC = Maragoli United; Re-Union =
  Luo United; Nakuru Wanderers = Abeingo; Lake Warriors = Ramogi FC (a página de 1980: "Renamed ... the following
  season"); Benham = Gema ("Gema FC became Benham FC"); Mwenge = Liverpool de Mombasa ("Liverpool were later renamed
  Mwenge"); Kisumu Telkom = Kisumu Posta ("Kisumu Telekomms [formerly Posta]"); Eldoret FC = Rivatex ("Rivatex changed
  name to Eldoret FC", 1999); Kisima Bombers = Meru Bombers (1999 e 2002/03); Mombasa Heroes = P&O Nedlloyd = Cook'N Lite;
  AC Nakuru (2002/03) = Oserian Fastac ("renamed and relocated as AC Nakuru"); Nairobi City Stars = World Hope =
  Kawangware ("World Hope FC are a new name for Kawangware FC", "World Hope were renamed Nairobi City Stars"); Karuturi
  Sports = Sher Karuturi = Sher Agencies; Ushuru FC = KRA; Mount Kenya United = Nakumatt; Kisumu All Stars = Kisumu
  Hotstars ("Kisumu Hotstars aka Kisumu All Stars"); Administration Police = Utawala ("aka Admin. Police"); Thika United =
  Medisca Thika United; Wazito FC = Muhoroni Youth de 2023/24 ("Wazito were relocated to Muhoroni and renamed Muhoroni
  Youth": outro clube que o Muhoroni Youth de 2012 a 2022); Mathare Youth = MYSA Youth;
- ficaram separados (sem fonte que os junte): Luo Union (que "merged into current club Re-Union": fusão = clube novo) e
  Re-Union; Gor Mahia e Luo Sports Club / Luo United de 1967 (fusão); Kahawa Cannons e Kahawa United (os dois em 1984);
  Nakuru All Stars (anos 1960) e Top Fry AllStars (2014, renomeado Nakuru AllStars); Mathare United e Mathare Youth;
  Kenya Police e Nakuru Police; Eldoret KCC e Eldoret FC (em 1999 e 2000 o "Eldoret FC" com o "FC" é o Rivatex: COM_FC);
  Muhoroni Youth e Wazito FC; Mafuko Bombers e Meru Bombers;
- confirmados pela Wikipédia en (pesquisa de 25/12/2026): Tusker FC = Kenya Breweries; AFC Leopards = Abaluhya; Ushuru
  = KRA; Karuturi Sports = Sher Agencies = Vegpro; Wazito FC = Muhoroni Youth de 2023/24; Mount Kenya United =
  Nakumatt; Nairobi City Stars = World Hope = Kawangware; Re-Union = Luo United (a Wikipédia junta também o Luo Union;
  decisão do Guilherme, 26/12: o Re-Union é só o Luo United, e o Luo Union fica separado, com os títulos de 1964 e
  1975). Kisumu Telkom = Kisumu Posta segue sem confirmação (a pesquisa achou pouco);
- nomes que já existiam no banco levam a cidade, ou o ano sem a cidade: "Bandari de Mombasa" (o da Tanzânia está na
  tan-1), "Caledonians de Nairobi" (arg-1), "Black Stars (1964)" e "Brazil (1965)" (jam-1).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

NBO = ("Nairobi", "Nairobi")
MSA = ("Mombasa", "Coast")
KSM = ("Kisumu", "Nyanza")
NKR = ("Nakuru", "Rift Valley")
ELD = ("Eldoret", "Rift Valley")
THK = ("Thika", "Central")
KAK = ("Kakamega", "Western")
KIS = ("Kisii", "Nyanza")
BUN = ("Bungoma", "Western")
MUM = ("Mumias", "Western")
AWE = ("Awendo", "Nyanza")
NAI = ("Naivasha", "Rift Valley")
NYA = ("Nyando", "Nyanza")
KER = ("Kericho", "Rift Valley")
WEB = ("Webuye", "Western")
MER = ("Meru", "Eastern")
MAL = ("Malindi", "Coast")
MUH = ("Muhoroni", "Nyanza")
MBA = ("Mbale", "Western")
LIM = ("Limuru", "Central")
NADA = ("", "")

_C = (r"(?: (?:nairobi|mombasa|kisumu|nakuru|eldoret|thika|kakamega|kisii|bungoma|mumias|awendo|naivasha|nyando|kericho|"
      r"webuye|meru|malindi|muhoroni|mbale|limuru|ruaraka|narok|bomet|muranga|athi r))?")
# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {n: "" for n in ("against them", "record at disqualification:", "record at exclusion:",
                                          "record at withdrawal", "record of matches played:", "Red Berets awarded",
                                          "Kisumu Telkom or Re-Union", "Re-Union or Kisumu Telkom", "Gor Mahia (?)")}
# país dos clubes que não são do Quênia
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    ("Gor Mahia", r"gor(?: mahia)?" + _C + r"$", NBO, 1900, 2100),
    ("AFC Leopards", r"(?:afc |abaluhya )?leopards" + _C + r"$|abaluhya(?: fc| united)?" + _C + r"$", NBO, 1900, 2100),
    ("Tusker FC", r"tusker(?: fc)?" + _C + r"$|(?:kenya )?br(?:ewer(?:y|ies))?(?: hv)?" + _C + r"$|kenya brew$|"
                  r"tusker kenya breweries$", NBO, 1900, 2100),
    ("Luo Union", r"luo union" + _C + r"$", NBO, 1900, 2100),
    ("Re-Union", r"re ?union" + _C + r"$|luo united$", NBO, 1900, 2100),
    ("Luo Sports Club", r"luo sports club$", NBO, 1900, 2100),
    ("Luo Stars", r"luo stars$", NBO, 1900, 2100),
    ("Ulinzi Stars", r"ulinzi(?: stars)?" + _C + r"$", NKR, 1900, 2100),
    ("Utalii FC", r"utalii(?: college)?" + _C + r"$", NBO, 1900, 2100),
    ("Sony Sugar", r"sony(?: ?sugar| s| fc)?" + _C + r"$", AWE, 1900, 2100),
    ("Kenya Police", r"kenya police(?: fc)?" + _C + r"$|police nairobi$", NBO, 1900, 2100),
    ("Nakuru Police", r"nakuru p(?:olice)?$", NKR, 1900, 2100),
    ("Nakuru Police", r"police$", NKR, 1985, 2001),
    ("Kenya Police", r"police$", NBO, 2002, 2100),
    ("Administration Police", r"adm(?:inistration|in)? police" + _C + r"$|utawala" + _C + r"$|ap$", NBO, 1900, 2100),
    ("KCB", r"kcb" + _C + r"$|kenya commercial bank" + _C + r"$", NBO, 1900, 2100),
    ("Nzoia Sugar", r"nzoia(?: sugar| s| united)?" + _C + r"$", BUN, 1900, 2100),
    ("Mumias Sugar", r"mumias(?: sugar| s)?" + _C + r"$", MUM, 1900, 2100),
    ("Chemelil Sugar", r"chemelil(?: sugar)?" + _C + r"$", NYA, 1900, 2100),
    ("Shabana", r"shabana(?: fc| kisii)?" + _C + r"$", KIS, 1900, 2100),
    ("Oserian", r"oserian(?: fast[ae]c| fc)?" + _C + r"$", NAI, 1900, 2100),
    ("Oserian", r"(?:ac )?nakuru(?: ac)?$", NAI, 1900, 2007),
    ("Mathare Youth", r"mathare youth" + _C + r"$|mysa youth$", NBO, 1900, 2100),
    ("Mathare United", r"mathare(?: u(?:nited|td)?)?" + _C + r"$", NBO, 1900, 2100),
    ("Kisumu Telkom", r"kisumu (?:posta|telkom|telcom|telecoms?|telekomms?)" + _C + r"$|telkom" + _C + r"$|telecoms?$|"
                      r"telekoms?$|post office(?: kisumu)?$", KSM, 1900, 2100),
    ("Kisumu Telkom", r"kisumu$", KSM, 1990, 2100),
    ("Kisumu (1964)", r"kisumu$", KSM, 1900, 1989),
    ("Kisumu All Stars", r"kisumu (?:all ?st(?:ars)?|as|hot ?stars)" + _C + r"(?: fc)?$|all stars$", KSM, 1900, 2100),
    ("Kisumu Black Mamba", r"kisumu black mamba$", KSM, 1900, 2100),
    # ("Eldoret FC" sozinho vai pelo COM_FC: sem o "FC" é o Eldoret KCC; "Eldoret/Rivatex": a tabela reportada de 1999)
    ("Eldoret FC", r"eldoret fc$|(?:eldoret )?rivatex" + _C + r"$", ELD, 1900, 2100),
    ("Eldoret KCC", r"(?:eldoret |eldorect )?kcc(?: eldoret)?$", ELD, 1900, 2100),
    # 1987: a tabela de agosto tem o "Eldorado" no lugar do KCC Eldoret da tabela final (os outros 18 são os mesmos)
    ("Eldoret KCC", r"eldorado$", ELD, 1987, 1987),
    ("Eldoret KCC", r"eldoret$", ELD, 1990, 2100),
    ("Eldoret (1965)", r"eldoret$", ELD, 1900, 1989),
    ("Posta Eldoret", r"posta eldoret$", ELD, 1900, 2100),
    ("Posta Rangers", r"posta rangers" + _C + r"$", NBO, 1900, 2100),
    ("Coast Stars", r"coast stars(?: fc)?" + _C + r"$", MSA, 1900, 2100),
    ("Bandari de Mombasa", r"bandari(?: fc)?" + _C + r"$", MSA, 1900, 2100),
    ("Red Berets", r"red berets" + _C + r"$", NBO, 1900, 2100),
    ("Green Berets", r"green berets" + _C + r"$", THK, 1900, 2100),
    ("Securicor", r"securicor$", NBO, 1900, 2100),
    ("Nairobi City Stars", r"nairobi city stars" + _C + r"$|world hope(?: fc)?" + _C + r"$|kawangware" + _C + r"$",
     NBO, 1900, 2100),
    # (o ogol chama de "Vegpro FC" o Karuturi Sports de 2009 a 2013)
    ("Karuturi Sports", r"karuturi sports" + _C + r"$|vegpro(?: fc)?$|sher(?: agencies| agenci| a| fc| karut[au]ri)?" + _C + r"$",
     NAI, 1900, 2100),
    ("Thika United", r"(?:medisca )?thika(?: united| u| utd)?" + _C + r"$|medisca(?: thika)?$", THK, 1900, 2100),
    ("Kenya Pipeline", r"(?:kenya )?pipel(?:i)?ne" + _C + r"$", NBO, 1900, 2100),
    ("Kangemi United", r"kangemi(?: united| u)?$", NBO, 1900, 2100),
    ("Agro-Chemical", r"agro ?chem(?:ical)?s?" + _C + r"$|agro$", NYA, 1900, 2100),
    ("Homegrown", r"home ?grown" + _C + r"$", NAI, 1900, 2100),
    ("Mahakama", r"ma(?:hakama|kahama)(?: fc)?" + _C + r"$", NBO, 1900, 2100),
    ("Dubai Bank", r"dubai bank(?: limited club)?" + _C + r"$", MSA, 1900, 2100),
    ("National Bank of Kenya", r"(?:nbk|national bank(?: of kenya)?)" + _C + r"$", NBO, 1900, 2100),
    ("Mombasa Heroes", r"(?:mombasa )?heroes$|cook ?n ?lite$|p o nedlloyd$", MSA, 1900, 2100),
    ("Kisima Bombers", r"kisima(?: b(?:ombers)?)?" + _C + r"$|meru(?: b(?:ombers)?)?$", MER, 1900, 2100),
    ("Mafuko Bombers", r"mafuko(?: b(?:ombers)?)?" + _C + r"$", MER, 1900, 2100),
    ("Meru 4 Stars", r"meru 4 stars$", MER, 1900, 2100),
    ("Pan Paper", r"pan ?paper(?: webuye)?" + _C + r"$", WEB, 1900, 2100),
    ("Brooke Bond", r"(?:kericho )?brooke b(?:ond)?(?: fc)?(?: kericho)?" + _C + r"$", KER, 1900, 2100),
    ("Kimbo FC", r"kimbo(?: fc)?" + _C + r"$", NBO, 1900, 2100),
    ("Reli FC", r"reli(?: fc)?" + _C + r"$", NBO, 1900, 2100),
    ("Sofapaka", r"sofapaka" + _C + r"$", NBO, 1900, 2100),
    ("Western Stima", r"western stima" + _C + r"$", KAK, 1900, 2100),
    ("Kakamega Homeboyz", r"(?:kakamega )?homeboyz" + _C + r"$", KAK, 1900, 2100),
    ("Muhoroni Youth", r"muhoroni youth" + _C + r"$", MUH, 1900, 2022),
    ("Wazito FC", r"wazito(?: fc)?" + _C + r"$", NBO, 1900, 2100),
    ("Wazito FC", r"muhoroni youth" + _C + r"$", NBO, 2023, 2100),
    ("Muhoroni", r"muh?uroni$", MUH, 1900, 2100),
    ("Karuturi Sports", r"karuturi sports$", NAI, 1900, 2100),
    ("Congo United", r"congo united(?: fc)?" + _C + r"$", MSA, 1900, 2100),
    ("Top Fry AllStars", r"top fry all ?stars" + _C + r"$|nakuru all ?stars$", NKR, 1991, 2100),
    ("Ushuru FC", r"ushuru(?: fc)?" + _C + r"$|kra$|kenya revenue authority" + _C + r"$", NBO, 1900, 2100),
    ("Mount Kenya United", r"mount kenya u(?:nited|td)" + _C + r"$|nakumatt" + _C + r"$", NBO, 1900, 2100),
    ("Zoo FC", r"(?:kericho )?zoo(?: fc| kericho)?" + _C + r"$", KER, 1900, 2100),
    ("Kariobangi Sharks", r"kariobangi sharks" + _C + r"$", NBO, 1900, 2100),
    ("Vihiga United", r"vihiga united" + _C + r"$", MBA, 1900, 2100),
    ("Vihiga Bullets", r"vihiga bullets" + _C + r"$", MBA, 1900, 2100),
    ("FC Talanta", r"(?:fc )?talanta" + _C + r"$", NBO, 1900, 2100),
    ("Bidco United", r"bidco united" + _C + r"$", THK, 1900, 2100),
    ("Mara Sugar", r"mara sugar(?: fc)?" + _C + r"$", ("Narok", "Rift Valley"), 1900, 2100),
    ("Murang'a SEA", r"muranga (?:seal?|sports excellence academy)$", ("Murang'a", "Central"), 1900, 2100),
    ("Nairobi United", r"nairobi united$", NBO, 1900, 2100),
    ("APS Bomet", r"aps bomet(?: fc)?$", ("Bomet", "Rift Valley"), 1900, 2100),
    # anos 1960 a 1990
    ("Nakuru All Stars", r"nakuru all ?stars" + _C + r"$", NKR, 1900, 1990),
    ("Feisal FC", r"feisal(?: fc| sc)?" + _C + r"$", MSA, 1900, 2100),
    ("Mwenge", r"mwenge(?: fc)?" + _C + r"$|liverpool(?: fc)?" + _C + r"$", MSA, 1900, 2100),
    ("Imara FC", r"imara(?: fc)?" + _C + r"$|maragoli(?: united| union)?(?: fc)?" + _C + r"$", NBO, 1900, 2100),
    ("Nakuru Wanderers", r"nakuru wander(?:er|e)?s$|abeingo" + _C + r"$", NKR, 1900, 2100),
    ("Lake Warriors", r"lake warriors$|ramogi(?: fc)?$", MSA, 1900, 2100),
    ("Benham", r"benham" + _C + r"$|gema" + _C + r"$", NKR, 1900, 2100),
    ("Kenya Prisons", r"(?:kenya )?prisons$|magareza(?: prisons)?$", NBO, 1900, 2100),
    ("Kenya Farmers Association", r"kenya farmers association$|kfa$", NKR, 1900, 2100),
    ("Kenya Grain Growers", r"kenya (?:grain growers|gg)" + _C + r"$", NKR, 1900, 2100),
    ("Hakati Sportif", r"hakati(?: sport(?:if)?| nairobi)?$", NBO, 1900, 2100),
    ("Bata Bullets", r"bata bullets(?: limuru)?" + _C + r"$", LIM, 1900, 2100),
    ("Black Mamba", r"black mamba(?: sc)?" + _C + r"$", NBO, 1900, 2100),
    ("Kenya Textile Mills", r"(?:ktm|kenya textile mills)(?: thika)?" + _C + r"$", THK, 1900, 2100),
    ("Motcom", r"motcom(?: kakamega)?" + _C + r"$", KAK, 1900, 2100),
    ("MoW Kakamega", r"mow(?: kakamega)?$|kakamega mow$", KAK, 1900, 2100),
    ("Scarlet", r"(?:lanet )?scarlet(?: nakuru)?" + _C + r"$", NKR, 1900, 2100),
    ("Transcom", r"transcom(?: nakuru)?" + _C + r"$", NKR, 1900, 2100),
    ("Kahawa Cannons", r"kahawa cannons$|canons$", NBO, 1900, 2100),
    ("Kahawa United", r"kahawa(?: united| utd| nairobi)?" + _C + r"$", NBO, 1900, 2100),
    ("Kenatco", r"kenatco(?: mombasa)?$", MSA, 1900, 2100),
    ("Cargo", r"cargo(?: mombasa)?$", MSA, 1900, 2100),
    ("Blue Triangle", r"blue triangle(?: athi r)?" + _C + r"$", THK, 1900, 2100),
    ("Busia United", r"busia united$", ("Busia", "Western"), 1900, 2100),
    ("Busia Simba", r"busia simba$", ("Busia", "Western"), 1900, 2100),
    ("Lenana Warriors", r"lenana war(?:riors)?$", NBO, 1900, 2100),
    ("Volcano", r"volcano$", NADA, 1900, 2100),
    ("Maziwa", r"maziwa(?: nairobi)?$", NBO, 1900, 2100),
    ("Baruti", r"baruti$", NADA, 1900, 2100),
    ("FC Kitale", r"(?:fc )?kitale$", ("Kitale", "Rift Valley"), 1900, 2100),
    ("Mombasa Wanderers", r"(?:mombasa )?wanderers(?: mombasa)?$|warriors mombasa$", MSA, 1900, 2100),
    ("Stony Athi", r"stony athi$", NADA, 1900, 2100),
    ("Mwangaza", r"mwangaza$", NADA, 1900, 2100),
    ("Alaskan FC", r"alaskan(?: fc)?" + _C + r"$", MAL, 1900, 2100),
    ("Barclays", r"barclays" + _C + r"$|barclays kitale$", NADA, 1900, 2100),
    ("AFC Kamili", r"afc kamili$", NADA, 1900, 2100),
    ("Waterworks", r"waterworks$", NBO, 1900, 2100),
    ("Kenya Navy", r"kenya navy$", MSA, 1900, 2100),
    ("Viatu Sportif", r"viatu sportif$", NADA, 1900, 2100),
    ("Coca Cola FC", r"coca cola(?: fc)?$", NADA, 1900, 2100),
    ("Kenya Air Force", r"kenya air force$", NBO, 1900, 2100),
    ("Western Stars", r"western stars(?: fc| mombasa)?$", MSA, 1900, 2100),
    ("Champion FC", r"champion fc(?: mombasa)?$", MSA, 1900, 2100),
    ("Digo United", r"digo united$", MSA, 1900, 2100),
    ("LASCO", r"lasco(?: mombasa)?$", MSA, 1900, 2100),
    ("Mombasa United", r"mombasa united$", MSA, 1900, 2100),
    ("Harambee Maseno", r"(?:harambee )?maseno(?: harambee)?(?: kisumu)?$", KSM, 1900, 2100),
    ("Black Stars (1964)", r"black ?stars$", NADA, 1900, 2100),
    ("Nairobi Heroes", r"nairobi heroes" + _C + r"$", NBO, 1900, 2100),
    ("Nairobi Wanderers", r"nairobi wanderers$", NBO, 1900, 2100),
    ("Kakamega FC", r"kakamega(?: fc)?" + _C + r"$", KAK, 1900, 2100),
    ("Samia Union", r"samia union" + _C + r"$", NBO, 1900, 2100),
    ("Marama", r"marama" + _C + r"$", NBO, 1900, 2100),
    ("Bunyore", r"bunyore" + _C + r"$", NBO, 1900, 2100),
    ("Juventus FC", r"juventus(?: fc)?$", NBO, 1900, 2100),
    ("Caledonians de Nairobi", r"caledonians$", NBO, 1900, 2100),
    ("Brazil (1965)", r"brazil$", NADA, 1900, 2100),
    ("Homa Bay Silver Stars", r"homa bay silver stars$", ("Homa Bay", "Nyanza"), 1900, 2100),
]

CLUBES: dict[str, tuple[str, str]] = {nome: lugar for nome, _, lugar, _, _ in _DADOS}
REGRAS: list[tuple[str, str, int, int]] = [(rx, nome, a0, a1) for nome, rx, _, a0, a1 in _DADOS]
# nomes em que o "FC" separa um clube de outro (sem o "FC" a grafia é a de outro clube): a regra vale sobre a chave com o
# "FC", antes de ele sair. (regex, nome de exibição, primeiro ano, último ano)
COM_FC: list[tuple[str, str, int, int]] = [
    # 1999 e 2000: "Eldoret FC" é o Rivatex renomeado ("Rivatex changed name to Eldoret FC during the season", kenya99;
    # Daily Nation de 17/05 e 19/07/1999); "Eldoret" sozinho é o Eldoret KCC (pesquisa de 25/12, B1)
    (r"eldoret fc$", "Eldoret FC", 1999, 2000),
]


def _regra(k: str, ano: int) -> str | None:
    for rx, nome, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.match(rf"^(?:{rx})", k):
            return nome
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido). O parêntese do fim
    ("Gor Mahia (Nairobi)") vale primeiro como parte do nome; sem regra assim, sai."""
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
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    for rx, nome_fc, a0, a1 in COM_FC:   # ("Eldoret FC" de 1999 e 2000: o "FC" faz parte do nome)
        if a0 <= ano <= a1 and re.match(rf"^(?:{rx})", chave(nome)):
            return nome_fc
    nome = re.sub(r"\s+(FC|SC|C)$", "", nome)
    return _regra(chave(nome), ano)
