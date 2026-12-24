"""Clubes da liga de Guam: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade (a vila).

Regra de identidade (D-29 a): troca de nome na mesma cidade = mesmo clube; compra ou transferência da vaga e refundação
= outro clube; fusão só continua um clube quando o novo fica com a história dele. Em Guam quase todo clube leva o nome do
patrocinador da temporada (Budweiser, Paintco, Bank of Guam, IT&E, Coors Light, NAPA...), e o nome muda com ele. As
fontes de identidade são a lista de campeões da RSSSF (guamchamp.html, de 09/11/2026, com a contagem de títulos), as
notas das páginas de temporada ("[*1] Andersen were renamed Wild Bill's II", 2008/09), os artigos dos clubes na
Wikipédia em inglês (wikipedia/clubes/) e os artilheiros (o mesmo jogador no mesmo clube com outro nome). As regras
foram conferidas casando a tabela da RSSSF com os jogos, e com a tabela da Wikipédia pelos números (importar.py).

Os casos (decisões do agente pela D-29 a):
- Guam Shipyard = Continental Micronesia G-Force (campeão de 1995 e 1996) = Coors Light Silver Bullets (1999 a 2001;
  "Silver Bullets", "Coors Light") = Staywell Zoom (Fall de 2001) = Shipyard Haya (2017/18). A RSSSF: "Coors Light Silver
  Bullets were renamed to Staywell Zoom for the 2001 fall season and then to Guam Shipyard for 2002" e conta os 9
  títulos juntos ("9 Guam Shipyard (includes Continental Micronesia G-Force, Coors Light Silver Bullets, Staywell
  Zoom)"); a Wikipédia (artigo "Guam Shipyard", hoje "Windward Wolverines") também. Em 2017/18 "Guam Shipyard and Haya
  United apparently merged into Shipyard Haya": o clube volta a se chamar Guam Shipyard em 2018/19 e fica com a história
  dele (a fusão continua o Shipyard); o Haya United (2016/17) fica à parte.
- Quality Distributors = Quality Distribution (2000, "formerly Wolverines I") = Quality Wolverines (2003) = "Quality
  Distributors/Wolverines" (2002); as grafias "Quality Distributers", "Quality Distrubuters", "Qual. Distributors",
  "Quality Distr." e "Distributors". O RII Wolverines ("formerly Wolverines II", 2000; "Wolverines" nos jogos) é outro
  clube: "Wolverines 3-0 Quality Distribution" (2000).
- University of Guam = University of Guam Tritons = UOG Tritons (U.O.G. Tritons, 2017/18 e 2019/20) = Tritons (2000 a
  2002): o time da universidade, campeão de 1990 a 1993 (lista da RSSSF). Em 2002 "University of Guam Tritons (who do
  not enter the Fall League) were renamed Harley Davidson" e em 2005 "E-Depot formerly University of Guam Tritons" (os
  dois na 2ª divisão, fora). O "Tumon FC University of Guam" de 2024 ("Tumon UOG") é o mesmo clube: a University of
  Guam ganhou a Amateur Soccer League de 2022/23, e "all clubs ... admitted to new G-League for 2024" (RSSSF 2022/23); a
  Wikipédia põe os "UOG Tritons", com os 4 títulos, entre os 15 clubes de 2024, e a RSSSF dá o "Tumon FC University of
  Guam" no lugar (em 2025 o time joga a Lagu Division como "Tumon FC"; a troca de nome não muda o clube). Confirmado
  em 24/12/2026: o site da universidade (uog.edu, notícias de 30/01/2025) chama o time dela de "UOG Tumon Tritons"
  ("The UOG Tumon Tritons defeated Crushers FC 7-2 in the Guam Football Association Futsal League"), e a lista de
  clubes da GFA tem o "Tumon FC UOG Tritons" com o contato do atletismo da UOG.
- Tumon Soccer Club = Tumon Taivon (campeão de 1994, "Tumon Taivon (Tamuning)") = CSX Tumon Club (2000; "CSX" é o
  patrocínio): a RSSSF conta os 2 títulos juntos ("2 Tumon Taivon (includes Tumon SC)"). Os Carpet Masters, de Tamuning,
  "possibly successors of former champions Tumon Taivon" (RSSSF 2003): sem prova, à parte.
- Rovers FC = NAPA Rovers (NAPA é o patrocínio) = Rovers: a Wikipédia ("Rovers FC (Guam)", fundado em 2009, na 1ª
  divisão desde 2013/14) e a RSSSF contam os 7 títulos juntos. O Bobcat Rovers de 2017/18 ("apparently reserve side of
  NAPA Rovers") é o time reserva, à parte.
- Strykers FC = Paintco Strykers (2006 a 2013/14; "PaintCo") = Benjamin Moore Strykers (2010/11; a Paintco vende as
  tintas Benjamin Moore) = Strykers (2014/15, 2015/16) = Bank of Guam Strykers (2016/17 em diante; "BOG Strykers"): o
  clube de Keith Dickson, fundado em 2005 (Wikipédia, "Bank of Guam Strykers FC"), que tinha o Christian Dickson no
  time desde 2005 ("Christian Dickson (Strykers)", 2ª divisão de 2005; "Christian Dickson (Paintco Strykers)", 2007/08).
  O Bank of Guam Strykers B (2017/18, "reserve side of Bank of Guam Strykers") fica à parte. O "Strykers FC Beercelona"
  de 2024 é o Beercelona de 2017/18 (o mesmo nome no fim; em 2025 na Lagu Division), à parte.
- Southern Cobras = Team No Ka Oi (2006 a 2007/08; "No Ka Oi") = NO KA OI Guam SC (2008/09 e 2009/10; "[*2] No Ka Oi
  were renamed NO KA OI Guam SC") = MDA Cobras (2010/11, 2ª divisão: "NO KA OI Guam SC were renamed MDA Cobras"): o
  Ashton Surber foi artilheiro pelo "Team No Ka Oi" (2007/08) e é o 3º artilheiro pelos Southern Cobras (2015/16). O
  "Dededo A" de 2003, que "another source lists as No Ka Oi" (na 2ª divisão de 2003), fica à parte, sem prova.
- Crushers FC = Orange Crushers (2002 a 2006) = Mobil Crushers (2004, "Orange Crushers were renamed Mobil Crushers";
  "Crushers I" na tabela) = IT&E Crushers (2007/08; "ITE Crushers") = Bank of Guam Crushers (2008/09, 2009/10) = Crushers
  (2017/18) = Crushers FC (2024): o mesmo clube com o patrocinador de cada época. O "Orange Crushers" da 2ª divisão de
  2007/08 ("the reserve side of IT&E Crushers"), o "Orange Crushers 2" e o "Crushers II" ficam fora (2ª divisão).
- Blue Dragons = Blue Dragons A (2003, 2004; "Blue Dragons A" e "Blue Dragons B" na Spring de 2003) = Coretech Blue
  Dragons (2005) = CoreTech (Fall de 2006; "Core Tech"); o Blue Dragons B (2003) é o segundo time, à parte. O "Dragons"
  da Spring de 2002 ("n/p Dragons [withdrew]") é o Blue Dragons.
- Toyota 4-Runners = Toyota-4 Runners = Toyota 4Runners = AK 4-Runners (2003; "AK 4 Runners", "AK-4 Runners": na mesma
  tabela da Fall de 2003/04 o "GKTV 4-1 Toyota 4-Runners" é o jogo do AK-4 Runners) = "Toyota 4-Runners/Guam Masters"
  (Fall de 2002) = "Masters" (Spring de 2002: "Toyota 4-Runners [new name Masters?]"; a tabela tem o Toyota 4-Runners e
  os jogos o Masters).
- Pumas (Guam) = IT&E Pumas (2001 a 2005; "IT&E", "IT&T Pumas", "I&TE Pumas", "Pumas"): o nome sem o patrocínio (a IT&E
  é a telefônica) leva o país, porque já há os Pumas do México no banco.
- Guam Insurance Adjusters = GIA (2001) = "Guam Insurance Injusters" (2002, grafia).
- Anderson Bombers = Anderson Soccer Club (campeão de 1998; "Andersen Soccer Club" na Spring) = Anderson Bombers (2000,
  2001, 2017/18) = Wild Bill's II (2008/09, "[*1] Andersen were renamed Wild Bill's II": o Andersen AFB, campeão da 2ª
  divisão de 2007/08) : o time da base aérea de Andersen (Yigo). A Wikipédia liga o "Anderson Soccer Club" ao artigo
  "Wild Bill's II" (que não existe); a RSSSF de 2007/08 chama o Big Navy, desclassificado da 2ª divisão, de "Wild Bill's
  II (Navy)" (fora do escopo; a nota de 2008/09 vale para a 1ª divisão).
- Navy (Guam) = Navy FC (campeão da Fall de 2000): o time da Marinha; o nome leva o país (há o Navy da Tailândia).
- Wings FC, Islanders FC (Guam), Tigers FC (Guam): os nomes já existem em outros países (Wings, de Vanuatu; Islanders FC,
  das Ilhas Virgens Britânicas; Tigers FC, das Ilhas Cayman); os dois últimos levam o país. Tigers FC (Guam) = Tigers
  (2002, 2003) = TakeCare Tigers (Fall de 2006; "Take Care Tigers", "Tigers [aka Take Care]") = Tigers FC (2024): o mesmo
  nome, sem prova de refundação (a confirmar: não aparece de 2007 a 2023).
- Sidekick SC = Sidekicks = Sidekicks FC = Sidekicks SC = Paradise Sidekicks (ogol).
- Espada FC = Fuji-Ichiban Espada FC (2010/11, 2011/12; "Fuji-Ichiban" é o patrocínio) = Espada (Table 35 Espada FC na
  Wikipédia).
- LOA Heat = LOA Heat SC = Lots of Art Heat (Wikipédia). O Southern Heat Omega (2024 em diante), sem prova de ligação, à
  parte.
- Dededo A e Dededo B (2003) à parte; o Dededo SC ("DSC", 2024) à parte.
- Big Blue = Big Blue Drydock of Guam (2005); "unclear whether Big Blue are new name for Guam Shipyard II" (RSSSF 2004):
  à parte.
- Guam Korea TV = GKTV (2003/04, 2004); KFA Guam = KFA ("Korean Football Association of Guam", 2000).
- As seleções de base (decisão do Guilherme de 23/12/2026): cada uma é um clube à parte, com o nome da época, como a
  sub-23 da Taipé Chinesa: Guam U-19 ("Under-19", "U19 National Team", "Guam U-19"), Guam U-18 ("Under-18", campeã de
  2004), Guam U-17 ("Under-17", "U17 National Team"), Guam U-16 ("Under-16", "Guam U-16"), Guam U-15 ("Under-15", "U15
  National Team"), Manhoben Lalåhi (2018/19 e 2019/20, "the Guam U-19 Training Squad") e U16 National Academy (2025).
- Os outros clubes de uma época só (Carpet One, Lai National Football, Frank Cable, Military United, FSM Recycling,
  Dodge Rams, Samurai Restaurant, Han Ma Um, Biohazard, Cars Plus FC, Guahan ICRC, Doosan FC, Haya United, EuroCar,
  Familia, Pago Bay Disasters, Isla de Ladrones, Tumon Typhoons, Southern Heat Omega) ficam com o nome da RSSSF.
Nome de exibição: o nome de agora sem o patrocínio quando a fonte o separa ("Strykers FC", "Crushers FC", "Rovers FC");
com o país quando o nome já existe em outro país do banco ou nos outros pacotes (conferido em 23/12/2026).

Uso: clube(nome, temporada) -> nome de exibição ou None; CLUBES[exibição] = (cidade, região, país).
"""
from __future__ import annotations

import re
import unicodedata

P = "GUM"
CLUBES: dict[str, tuple[str, str | None, str]] = {
    "Guam Shipyard": ("Tamuning", None, P),
    "Quality Distributors": ("", None, P),
    "RII Wolverines": ("", None, P),
    "University of Guam": ("Mangilao", None, P),
    "Tumon Soccer Club": ("Tamuning", None, P),
    "Rovers FC (Guam)": ("", None, P),
    "Bobcat Rovers": ("", None, P),
    "Strykers FC": ("", None, P),
    "Strykers B": ("", None, P),
    "Beercelona": ("", None, P),
    "Southern Cobras": ("", None, P),
    "Crushers FC": ("", None, P),
    "Blue Dragons": ("", None, P),
    "Blue Dragons B": ("", None, P),
    "Toyota 4-Runners": ("", None, P),
    "Pumas (Guam)": ("", None, P),
    "Guam Insurance Adjusters": ("", None, P),
    "Anderson Bombers": ("Yigo", None, P),
    "Navy (Guam)": ("Santa Rita", None, P),
    "Wings FC": ("", None, P),
    "Islanders FC (Guam)": ("", None, P),
    "Tigers FC (Guam)": ("", None, P),
    "Sidekick SC": ("", None, P),
    "Espada FC": ("", None, P),
    "LOA Heat": ("", None, P),
    "Southern Heat Omega": ("", None, P),
    "Dededo A": ("Dededo", None, P),
    "Dededo B": ("Dededo", None, P),
    "Dededo SC": ("Dededo", None, P),
    "Big Blue": ("", None, P),
    "Guam Korea TV": ("", None, P),
    "KFA Guam": ("", None, P),
    "Carpet Masters": ("Tamuning", None, P),
    "Carpet One": ("", None, P),
    "Lai National Football": ("", None, P),
    "Frank Cable": ("", None, P),
    "Military United": ("", None, P),
    "FSM Recycling": ("", None, P),
    "Dodge Rams": ("", None, P),
    "Samurai Restaurant": ("", None, P),
    "Han Ma Um": ("", None, P),
    "Biohazard": ("", None, P),
    "Cars Plus FC": ("", None, P),
    "Guahan ICRC": ("", None, P),
    "Doosan FC": ("", None, P),
    "Haya United": ("", None, P),
    "EuroCar": ("", None, P),
    "Familia": ("", None, P),
    "Pago Bay Disasters": ("", None, P),
    "Isla de Ladrones": ("", None, P),
    "Tumon Typhoons": ("Tamuning", None, P),
    "Island Cargo": ("", None, P),
    "Guam U-19": ("", None, P),
    "Guam U-18": ("", None, P),
    "Guam U-17": ("", None, P),
    "Guam U-16": ("", None, P),
    "Guam U-15": ("", None, P),
    "Manhoben Lalåhi": ("", None, P),
    "U16 National Academy": ("", None, P),
}

# chave da grafia (chave()) -> nome de exibição (ou função da temporada)
REGRAS: dict = {
    # Guam Shipyard
    "guamshipyard": "Guam Shipyard", "guamshipyards": "Guam Shipyard", "guamshipyardunbeaten": "Guam Shipyard",
    "continentalmicronesiagforce": "Guam Shipyard", "coorslight": "Guam Shipyard",
    "coorslightsilverbullets": "Guam Shipyard", "silverbullets": "Guam Shipyard", "staywellzoom": "Guam Shipyard",
    "staywellzoomcoorslightsilverbullets": "Guam Shipyard", "shipyardhaya": "Guam Shipyard",
    "windwardwolverines": "Guam Shipyard", "gforce": "Guam Shipyard",
    # Quality Distributors
    "qualitydistributors": "Quality Distributors", "qualitydistribution": "Quality Distributors",
    "qualitydistributers": "Quality Distributors", "qualitydistrubuters": "Quality Distributors",
    "qualitydistrubutors": "Quality Distributors", "qualdistributors": "Quality Distributors",
    "qualitydistr": "Quality Distributors", "distributors": "Quality Distributors",
    "qualitydistributorswolverines": "Quality Distributors", "qualitywolverines": "Quality Distributors",
    "rwolverines": "RII Wolverines", "riiwolverines": "RII Wolverines", "wolverines": "RII Wolverines",
    # University of Guam
    "universityofguam": "University of Guam", "universityofguamtritons": "University of Guam",
    "uogtritons": "University of Guam", "tritons": "University of Guam", "uog": "University of Guam",
    "tumonuniversityofguam": "University of Guam", "tumonuog": "University of Guam",
    # Tumon
    "tumontaivon": "Tumon Soccer Club", "tumontaivontamuning": "Tumon Soccer Club", "tumonsoccer": "Tumon Soccer Club",
    "tumon": "Tumon Soccer Club", "csxtumon": "Tumon Soccer Club",
    # Rovers
    "rovers": "Rovers FC (Guam)", "naparovers": "Rovers FC (Guam)", "roversguam": "Rovers FC (Guam)",
    "bobcatrovers": "Bobcat Rovers",
    # Strykers
    "paintcostrykers": "Strykers FC", "strykers": "Strykers FC", "benjaminmoorestrykers": "Strykers FC",
    "bankofguamstrykers": "Strykers FC", "bogstrykers": "Strykers FC", "amimportsstrykers": "Strykers FC",
    "bankofguamstrykersb": "Strykers B", "bogstrykersb": "Strykers B", "bogb": "Strykers B",
    "beercelona": "Beercelona", "strykersbeercelona": "Beercelona",
    # Southern Cobras
    "noka": "Southern Cobras", "nokaoi": "Southern Cobras", "teamnokaoi": "Southern Cobras",
    "nokaoiguamsc": "Southern Cobras", "nokaoiguam": "Southern Cobras", "mdacobras": "Southern Cobras",
    "southerncobras": "Southern Cobras", "southerncobrassc": "Southern Cobras",
    # Crushers
    "orangecrushers": "Crushers FC", "mobilcrushers": "Crushers FC", "crushersi": "Crushers FC",
    "itecrushers": "Crushers FC", "bankofguamcrushers": "Crushers FC", "crushers": "Crushers FC",
    "crusherscrushers": "Crushers FC",
    # Blue Dragons
    "bluedragons": "Blue Dragons", "bluedragonsa": "Blue Dragons", "coretechbluedragons": "Blue Dragons",
    "coretech": "Blue Dragons", "dragons": "Blue Dragons", "bluedragonsb": "Blue Dragons B",
    # Toyota 4-Runners
    "toyota4runners": "Toyota 4-Runners", "toyota4runnersguammasters": "Toyota 4-Runners", "ak4runners": "Toyota 4-Runners",
    "masters": "Toyota 4-Runners", "toyota": "Toyota 4-Runners",
    # Pumas
    "itepumas": "Pumas (Guam)", "ittpumas": "Pumas (Guam)", "itepumas2": "Pumas (Guam)", "pumas": "Pumas (Guam)",
    "ite": "Pumas (Guam)", "tepumas": "Pumas (Guam)",
    # Guam Insurance Adjusters
    "guaminsuranceadjusters": "Guam Insurance Adjusters", "gia": "Guam Insurance Adjusters",
    "guaminsuranceinjusters": "Guam Insurance Adjusters",
    # Anderson
    "anderson": "Anderson Bombers", "andersonbombers": "Anderson Bombers", "andersonsoccer": "Anderson Bombers",
    "andersensoccer": "Anderson Bombers", "wildbillsii": "Anderson Bombers", "wildbills": "Anderson Bombers",
    "andersenafb": "Anderson Bombers", "andersen": "Anderson Bombers",
    # Navy
    "navy": "Navy (Guam)", "navyguam": "Navy (Guam)",
    # outros
    "wings": "Wings FC", "islanders": "Islanders FC (Guam)", "islandersguam": "Islanders FC (Guam)",
    "tigers": "Tigers FC (Guam)", "takecaretigers": "Tigers FC (Guam)", "tigersguam": "Tigers FC (Guam)",
    "sidekick": "Sidekick SC", "sidekicks": "Sidekick SC", "sidekicksc": "Sidekick SC", "sidekickssc": "Sidekick SC",
    "paradisesidekicks": "Sidekick SC",
    "espada": "Espada FC", "fujiichibanespada": "Espada FC", "table35espada": "Espada FC",
    "loaheat": "LOA Heat", "loaheatsc": "LOA Heat", "lotsofartheat": "LOA Heat",
    "southernheat": "Southern Heat Omega", "southernheatomega": "Southern Heat Omega",
    "dededoa": "Dededo A", "dededob": "Dededo B", "dededosc": "Dededo SC", "dsc": "Dededo SC", "dededo": "Dededo SC",
    "bigblue": "Big Blue", "bigbluedrydockofguam": "Big Blue",
    "gktv": "Guam Korea TV", "guamkoreatv": "Guam Korea TV", "kfa": "KFA Guam",
    "carpetmasters": "Carpet Masters", "carpetmaters": "Carpet Masters", "carpetone": "Carpet One",
    "lainationalfootball": "Lai National Football", "frankcable": "Frank Cable", "militaryunited": "Military United",
    "fsmrecycling": "FSM Recycling", "dodgerams": "Dodge Rams", "samurairestaurant": "Samurai Restaurant",
    "hanmaum": "Han Ma Um", "biohazard": "Biohazard", "carsplus": "Cars Plus FC", "guahanicrc": "Guahan ICRC",
    "doosan": "Doosan FC", "hayaunited": "Haya United", "eurocar": "EuroCar", "familia": "Familia",
    "pagobaydisasters": "Pago Bay Disasters", "isladeladrones": "Isla de Ladrones", "tumontyphoons": "Tumon Typhoons",
    "islandcargo": "Island Cargo",
    # seleções de base
    "under19": "Guam U-19", "u19nationalteam": "Guam U-19",
    # a Wikipédia de 2018/19 chama a Manhoben Lalåhi (o grupo de treino da sub-19) de "Guam U-19"
    "guamu19": lambda tp: "Manhoben Lalåhi" if tp in ("2018/19", "2019/20") else "Guam U-19",
    "under18": "Guam U-18", "guamu18": "Guam U-18",
    "under17": "Guam U-17", "u17nationalteam": "Guam U-17",
    "under16": "Guam U-16", "guamu16": "Guam U-16",
    "under15": "Guam U-15", "u15nationalteam": "Guam U-15",
    "manhobenlalahi": "Manhoben Lalåhi", "u16nationalacademy": "U16 National Academy",
}


def chave(nome: str) -> str:
    """A chave da grafia: sem acento, sem "FC", "SC", "Club" e "Soccer Club", só letras e números ("IT&E Pumas" ->
    "itepumas"; "NO KA OI Guam SC" -> "nokaoiguam"... "Rovers FC (Guam)" -> "roversguam")."""
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\b(f\.?\s?c\.?|s\.?\s?c\.?|club|football club|soccer club)\b", " ", s)
    s = re.sub(r"[^a-z0-9]", "", s)
    return {"nokaoiguam": "nokaoiguamsc"}.get(s, s)


def clube(nome: str, tp: str) -> str | None:
    r = REGRAS.get(chave(nome))
    if callable(r):
        r = r(tp)
    return r


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    faltam = {r for r in REGRAS.values() if isinstance(r, str)} - set(CLUBES)
    print("sem CLUBES:", faltam)
    print("sem regra:", set(CLUBES) - {r for r in REGRAS.values() if isinstance(r, str)})
