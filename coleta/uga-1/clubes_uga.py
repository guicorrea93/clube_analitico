"""Identidade dos clubes de Uganda: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("KCCA FC", "SC Villa", "Vipers SC").
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (oegchamp.html: "includes ...") e pelas notas das
  páginas ("renamed", "aka", "formerly"):
  SC Villa = Nakivubo Boys = Nakivubo Villa ("Nakivubo Boys were renamed Nakivubo Villa", 1980; "Nakivubo Villa were
  renamed SC Villa", 1981); KCCA FC = Kampala City Council ("KCC was rebranded KCCA", 2011/12); Vipers SC = Bunamwaya
  ("Bunamwaya were renamed Vipers SC", 2012/13); Express FC = Express Red Eagles; Simba FC = Army ("Army renamed Simba
  FC", 1975; a lista: "includes Army"); Maroons FC = Prisons ("Prisons renamed Maroons FC", 1977); URA FC = Lyantonde/URA
  ("Lyantonde FC merged with URA", 2001); Uganda Electricity Board = UCI = UEB = Umeme ("UCI apparently renamed UEB",
  1993; "aka Umeme SC"); Mbale Heroes = Mbale Dairy-Heroes = Dairy Heroes (fusão com a Dairy Corporation depois de
  1995); AT Millers = UT Mills = Millers = Uganda Grain Milling (notas de 1979, 1982 e 1984); Maji FC = Water ("aka
  Water"); SCOUL = Lugazi United ("Lugazi are the new name for SCOUL", 2002/03); Gulu United = Black Rangers ("Black
  Rangers changed name to Gulu United", 2005); KB Lions = Kajjansi Boys; Arua Municipal Council = Arua Central ("Arua
  Central FC (formerly Arua Municipal Council)", 2008/09); Proline FC = Nalubaale ("Nalubaale were renamed Proline",
  2010/11); Entebbe FC = Entebbe Young; BUL FC = BIDCO; SC Victoria University = SCVU; UPDF FC = The Saints ("The Saints
  FC were renamed UPDF FC", 2017/18); Tooro United = Soana ("Soana FC were renamed Tooro United FC", 2018/19); Busoga
  United = Kirinya-Jinja SS (2019/20); Blacks Power = Bukedea Town Council; Entebbe UPPC = Gaddafi Modern FC
  (2025/26; o ogol o chama de "Entebbe Young"); Mbale Heroes = Kiboga Young ("Kiboga Young aka Mbale Heroes", 2019/20;
  o ogol, 2024/25; confirmado pelo Daily Monitor de outubro de 2020, "Mbale Heroes look to better times after Kiboga
  takeover", cópia do Internet Archive: https://web.archive.org/web/20201002164428/https://www.monitor.co.ug/uganda/
  sports/soccer/mbale-heroes-look-to-better-times-after-kiboga-takeover-2452980); Kiira Young = "Kira Young" (2013/14
  e 2014/15; a Wikipédia: Kiira Young; de Kampala, região Central, pelo artigo do clube na Wikipédia en; confiança
  média: até 25/12/2026 o cadastro o punha em Jinja, Eastern); Uganda Police FC =
  Police FC = Police (Jinja) (os nomes não se cruzam em nenhuma edição); Victors FC = Victor FC; Coffee SC = Coffee
  United (Kakira) = Coffee-Kakira SC (até 1996).
- Erros de nome do ogol: em 2022/23 o Blacks Power é "Black Angels"; em 2023/24 o Busoga United é "Police Jinja" (a
  RSSSF e a Wikipédia dão o Busoga United; o Police estava na 2ª divisão).
- Nomes que já existiam no banco: "Pamba de Lira" (o Pamba da Tanzânia está na tan-1) e "Uganda Police FC"
  (o Police FC de Trinidad, tri-1).
- Separados: o UPDF de Bombo de 2000 (o exército; joga a mesma edição que o Simba) e o UPDF de 2017/18 em diante (o The
  Saints); o Masaka de 1968/69 a 1987 e o Masaka Local Council de 2001 em diante; o Mbale de 1968/69 e o Mbale Heroes;
  o Mbarara de 1968/69 a 1983, o Old Timers of Mbarara (1997), o Mbarara United (1999 a 2009) e o Mbarara City (2017/18
  em diante); o Gulu United de 1999 e o de 2005 (ex-Black Rangers); o Buikwe de 1985 a 1987 e o Buikwe Red Stars
  (2002/03, "first ever promotion"); o Nile Breweries e o Nile FC/Military Police de 2002 (fusão do Nile FC promovido com
  o Military Police rebaixado); o Arua Garage de 2002 (fusão do Arua United com o Garage FC de Mbale); o SCOUL (Lugazi
  United) e o Lugazi FC de 2024/25; o Kakira Sugar Works (2000 em diante) e o Coffee SC; o Villa International e o SC
  Villa; o Black Rhino de 1978 e o de Lira (2001).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

KLA = ("Kampala", "Central")
JIN = ("Jinja", "Eastern")
ENT = ("Entebbe", "Central")
MBL = ("Mbale", "Eastern")
LUG = ("Lugazi", "Central")
KAK = ("Kakira", "Eastern")
MSK = ("Masaka", "Central")
MBR = ("Mbarara", "Western")
GUL = ("Gulu", "Northern")
LIR = ("Lira", "Northern")
ARU = ("Arua", "Northern")
IGA = ("Iganga", "Eastern")
TOR = ("Tororo", "Eastern")
BUS = ("Busia", "Eastern")
SOR = ("Soroti", "Eastern")
WAK = ("Wakiso", "Central")
BOM = ("Bombo", "Central")
MSD = ("Masindi", "Western")
BUK = ("Buikwe", "Central")
MUK = ("Mukono", "Central")
HOI = ("Hoima", "Western")
KAS = ("Kasese", "Western")
FTP = ("Fort Portal", "Western")
BUG = ("Bugembe", "Eastern")
LYA = ("Lyantonde", "Central")
MIT = ("Mityana", "Central")
KAB = ("Kabale", "Western")
BGR = ("Bugiri", "Eastern")
MOY = ("Moyo", "Northern")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {n: "" for n in ("[lost 2 goals from", "[reported as", "but KCC won or not played]",
                                          "last known record:", "Villa to a", "vs Moyo]",
                                          "win) induced the bus driver and some players not")}
# país dos clubes que não são de Uganda
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    ("Express FC", r"express(?: red eagles| fc| sc)?$", KLA, 1900, 2100),
    ("KCCA FC", r"kcca?$|kampala (?:city council|capital city authority|cc)(?: sc| fc)?$", KLA, 1900, 2100),
    ("Villa International", r"villa int(?:ernational)?$", KLA, 1900, 2100),
    ("SC Villa", r"(?:sc )?villa(?: sc)?$|nakivubo (?:villa|boys)(?: sc)?$", KLA, 1900, 2100),
    ("Vipers SC", r"vipers(?: sc)?$|bunamwaya(?: sc| fc)?$", ("Kitende", "Central"), 1900, 2100),
    ("URA FC", r"ura(?: fc| sc)?$|lyantonde ura$|uganda revenue authority(?: sc)?$", KLA, 1900, 2100),
    ("Simba FC", r"(?:sc )?simba(?: sc| fc)?$|army$", LUG, 1900, 2100),
    ("UPDF Bombo", r"updf$", BOM, 1900, 2005),
    ("UPDF FC", r"updf$|the saints$", KLA, 2006, 2100),
    # (o ogol troca nomes em dois anos: em 2023/24 põe "Police Jinja" no lugar do Busoga United, que a RSSSF e a Wikipédia
    # dão, com o Police na 2ª divisão; em 2022/23 chama o Blacks Power de "Black Angels")
    ("Busoga United", r"police jinja$", JIN, 2023, 2023),
    ("Blacks Power", r"black angels$", LIR, 2020, 2100),
    ("Uganda Police FC", r"(?:uganda )?police(?: jinja)?$", KLA, 1900, 2100),
    ("Maroons FC", r"maroons$|(?:central )?prisons$", KLA, 1900, 2100),
    ("Coffee SC", r"coffee(?: united| kakira)?(?: sc| sports club)?$", KAK, 1900, 1999),
    ("Kakira Sugar Works", r"kakira(?: sugar(?: works)?)?$", KAK, 1900, 2100),
    ("Jinja FC", r"jinja$", JIN, 1900, 1980),
    ("Masaka", r"masaka$", MSK, 1900, 1995),
    ("Masaka Local Council", r"masaka(?: lc| local council)?$", MSK, 1996, 2100),
    ("Mbarara City", r"mbarara city$", MBR, 1900, 2100),
    ("Mbarara FC", r"mbarara$", MBR, 1900, 1990),
    ("Old Timers of Mbarara", r"(?:old timers of )?mbarara$", MBR, 1991, 1998),
    ("Mbarara United", r"mbarara(?: u| united| lc)?$|mbarare$", MBR, 1999, 2016),
    ("Mbale FC", r"mbale$", MBL, 1900, 1975),
    ("Mbale Heroes", r"(?:mbale )?(?:dairy )?heroes$|mbale$|kiboga young$", MBL, 1976, 2100),
    ("Dairy Corporation", r"dairy corp(?:oration)?$", KLA, 1900, 2100),
    ("Kilembe Mines", r"kilembe(?: mines)?$", ("Kilembe", "Western"), 1900, 2100),
    ("Soroti FC", r"soroti$", SOR, 1900, 2100),
    ("Kinyara Sugar Works", r"kinyara(?: sugar works)?$", MSD, 1900, 2100),
    ("Masindi (1969)", r"masindi$", MSD, 1900, 1990),
    ("Masindi Town Council", r"masindi(?: town council| tc)?$", MSD, 1991, 2100),
    ("Lira FC", r"lira$", LIR, 1900, 2100),
    ("Tororo FC", r"tororo$", TOR, 1900, 2100),
    ("Lint Marketing Board", r"lint(?: marketing board)?$", KLA, 1900, 2100),
    ("Gangama", r"gangama$", NADA, 1900, 2100),
    ("Nsambya Old Timers", r"nsambya(?: old timers)?$", KLA, 1900, 2100),
    ("Uganda Commercial Bank", r"uganda commercial bank$|ucb$", KLA, 1900, 2100),
    ("NIC", r"nic$", KLA, 1900, 2100),
    ("Nytil FC", r"nytil$", JIN, 1900, 2100),
    ("Nile FC/Military Police", r"nile(?: fc)? mil(?:itary)?(?: p(?:olice)?)?$", JIN, 2002, 2002),
    ("Nile Breweries", r"nile(?: breweries| omuliro)?$", JIN, 1900, 2001),
    ("Military Police", r"(?:military|miltary|milit|mil)(?: pol(?:ice)?)?$", KLA, 1900, 2100),
    ("AT Millers", r"(?:at |ut )?mill(?:ers|s)$|uganda grain milling$", NADA, 1900, 2100),
    ("Black Rhino (1978)", r"black rhino$", NADA, 1900, 1990),
    ("Black Rhino", r"black rhino$", LIR, 1991, 2100),
    ("Tobacco", r"tobacco(?: bugembe| jinja)?$", BUG, 1900, 2100),
    ("COOPS", r"coops$", NADA, 1900, 2100),
    ("Bank of Uganda", r"bank of uganda$", KLA, 1900, 2100),
    ("Hodari", r"hodari$", NADA, 1900, 2100),
    ("Uganda Airlines", r"(?:uganda )?airlines$", KLA, 1900, 2100),
    ("Bell FC", r"bell$", KLA, 1900, 2100),
    ("Lufula", r"lufula$", NADA, 1900, 2100),
    ("Spinners", r"spinners$", NADA, 1900, 2100),
    ("Wandegeya FC", r"wande(?:geya|gaya)$", KLA, 1900, 2100),
    ("Buikwe", r"buikwe$", BUK, 1900, 1995),
    ("Buikwe Red Stars", r"buikwe(?: red stars)?$", BUK, 1996, 2100),
    ("Blue Bats", r"blue bats$", NADA, 1900, 2100),
    ("BN United", r"bn united$", NADA, 1900, 2100),
    ("Resistance", r"resistance$", NADA, 1900, 2100),
    ("Spear Motors", r"spear motors$", KLA, 1900, 2100),
    ("Uganda Electricity Board", r"uganda electricity board$|ueb(?: usd)?$|uci$|umeme$", JIN, 1900, 2100),
    ("Entebbe Works", r"(?:entebbe )?works$", ENT, 1900, 2100),
    ("Busia", r"busia(?: united)?$", BUS, 1900, 2100),
    ("Green Valley", r"green valley$", NADA, 1900, 2100),
    ("Arua Garage", r"arua garage$|arua$", MBL, 2002, 2002),
    ("Arua Municipal Council", r"arua(?: municipal council| mc| central)?$", ARU, 1900, 2100),
    ("Arua Hill SC", r"arua hill$", ARU, 1900, 2100),
    ("Miracle FC", r"miracle$", KLA, 1900, 2100),
    ("State House", r"state h(?:ouse)?$", KLA, 1900, 2100),
    ("Posta", r"posta$", KLA, 1900, 2100),
    ("SCOUL", r"scoul$|lugazi(?: u| united)?$", LUG, 1900, 2010),
    ("Lugazi FC", r"lugazi(?: municipal)?$", LUG, 2011, 2100),
    ("Iganga Town Council", r"iganga(?: town council| tc)?$", IGA, 1900, 2100),
    ("Telestars", r"telestars$", MBL, 1900, 2100),
    ("Natete", r"natete$", KLA, 1900, 2100),
    ("Maji FC", r"maji$|water$", KLA, 1900, 2100),
    ("Bushenyi United", r"bushenyi(?: united)?$", ("Bushenyi", "Western"), 1900, 2100),
    ("Health FC", r"health$", ENT, 1900, 2100),
    ("Pamba de Lira", r"pamba$", LIR, 1900, 2100),
    ("Rwampara FC", r"rwampara$", ("Rwampara", "Western"), 1900, 2100),
    ("Roraima FC", r"roraima$", BUS, 1900, 2100),
    ("Gulu United (1999)", r"gulu united$", GUL, 1900, 2000),
    ("Gulu United", r"gulu(?: u| united)?$|black rangers$", GUL, 2001, 2100),
    ("Rock Stars", r"rock ?stars?$", TOR, 1900, 2100),
    ("UNNATO FC", r"unn?at?to$", LYA, 1900, 2100),
    ("Mityana UTODA", r"mityana(?: utoda)?$", MIT, 1900, 2100),
    ("Mityana UTODA", r"utoda$", MIT, 2003, 2006),   # (2004: "UTODA" num jogo é o Mityana UTODA)
    ("UTODA", r"utoda$", KLA, 1900, 2100),
    ("Horizon FC", r"horizon$", KAB, 1900, 2100),
    ("Chicago FC", r"chicago$", KLA, 1900, 2100),
    ("Akol FC", r"akol$", LIR, 1900, 2100),
    ("Game Boys", r"game boys$", TOR, 1900, 2100),
    ("Kasese Town Council", r"kasese(?: town council)?$", KAS, 1900, 2100),
    ("TOP TV", r"top tv$|tower of praise tv$", KLA, 1900, 2100),
    ("Old Timers FC", r"old timers$", BGR, 1900, 2100),
    ("Ruhinda FC", r"ruhinda$", ("Ruhinda", "Western"), 1900, 2100),
    ("Moyo Town Council", r"moyo(?: town council)?$", MOY, 1900, 2100),
    ("Ggaba United", r"ggaba(?: united)?$", KLA, 1900, 2100),
    ("Kampala United", r"kampala u(?:nited)?$", KLA, 1900, 2100),
    ("Victors FC", r"victors?$", KLA, 1900, 2100),
    ("City Lads", r"city lads$", KLA, 1900, 2100),
    ("KB Lions", r"kb lions$|kajjansi boys$", WAK, 1900, 2100),
    ("Super Cubs", r"super cubs$", KLA, 1900, 2100),
    ("Kanoni Mukono United", r"(?:kanoni )?mukono(?: united)?$", MUK, 1900, 2100),
    ("Boroboro Tigers", r"boroboro(?: tigers| holy hill)?$", LIR, 1900, 2100),
    ("Biharwe FC", r"biharwe$", MBR, 1900, 2100),
    ("Ediofe Hills", r"ediofe(?: hills)?$", ARU, 1900, 2100),
    ("Bugerere FC", r"bugerere$|bweyogerere$", WAK, 1900, 2100),
    ("Sharing FC", r"sharing$", KLA, 1900, 2100),
    ("Youfra FC", r"youfra$", LIR, 1900, 2100),
    ("CRO FC", r"cro$|children restoration outreach$", MBL, 1900, 2100),
    ("Proline FC", r"proline$|nalubaale$", KLA, 1900, 2100),
    ("Hoima FC", r"hoima$", HOI, 1900, 2100),
    ("Fire Masters", r"fire masters$", KLA, 1900, 2100),
    ("Aurum Roses", r"aurum roses$", KLA, 1900, 2100),
    ("Kiira Young", r"kii?ra young$", KLA, 1900, 2100),   # (Kampala, pela Wikipédia en; antes Jinja)
    ("SC Victoria University", r"(?:sc )?victoria university$|scvu$", KLA, 1900, 2100),
    ("Entebbe UPPC", r"entebbe young$", ENT, 2020, 2100),   # (o ogol chama o Entebbe UPPC de 2025/26 de "Entebbe Young")
    ("Entebbe FC", r"entebbe(?: young)?$", ENT, 1900, 2100),
    ("BUL FC", r"bul$|bidco$", JIN, 1900, 2100),
    ("Tooro United", r"tooro united$|soana$", FTP, 1900, 2100),
    ("Bright Stars", r"bright stars$", KLA, 1900, 2100),
    ("Lweza FC", r"lweza$", WAK, 1900, 2100),
    ("Sadolin Paints", r"sadolin paints$", BUG, 1900, 2100),
    ("KJT Rwenshama", r"(?:kjt )?rwenshama$", ("Rukungiri", "Western"), 1900, 2100),
    ("JMC Hippos", r"jmc(?: hippos)?$|jinja municipal council$", JIN, 1900, 2100),
    ("Onduparaka FC", r"onduparaka$", ARU, 1900, 2100),
    ("Masavu FC", r"masavu$", KLA, 1900, 2100),
    ("Busoga United", r"busoga united$|kirinya(?: jinja ss)?$", JIN, 1900, 2100),
    ("Ndejje University", r"ndejje university$", ("Luwero", "Central"), 1900, 2100),
    ("Nyamityobora FC", r"nyamityobora$", MBR, 1900, 2100),
    ("Paidha Black Angels", r"(?:paidha )?black angels$", ("Paidha", "Northern"), 1900, 2100),
    ("Wakiso Giants", r"wakiso giants$", WAK, 1900, 2100),
    ("Kyetume FC", r"kyetume$", MUK, 1900, 2100),
    ("MYDA FC", r"myda$", TOR, 1900, 2100),
    ("Entebbe UPPC", r"entebbe uppc$|gad(?:d)?af(?:f)?i(?: modern)?$", ENT, 1900, 2100),
    ("Blacks Power", r"blacks power$|bukedea town council$", LIR, 1900, 2100),
    ("Kitara FC", r"kitara$", HOI, 1900, 2100),
    ("NEC FC", r"nec$", KLA, 1900, 2100),
    ("Buhimba United Saints", r"buhimba(?: united saints)?$", HOI, 1900, 2100),
    ("Calvary FC", r"calvary$", ("Yumbe", "Northern"), 1900, 2100),
    ("Hoima-Busia", r"hoima busia$", NADA, 1900, 2100),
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
    ("Express Red Eagles (Kampala)", "Bunamwaya SC (Wakiso) (30-24)") vale primeiro como parte do nome; sem regra assim,
    sai."""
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
    nome = re.sub(r"\s+(FC|SC|C)$", "", nome)
    return _regra(chave(nome), ano)
