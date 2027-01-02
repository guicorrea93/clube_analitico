"""Clubes da liga de Laos: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade.

Regra de identidade (D-29 a): troca de nome na mesma cidade = mesmo clube; compra ou transferência da vaga e refundação
= outro clube; fusão só continua um clube quando o novo fica com a história dele. As fontes de identidade são as notas
das páginas da RSSSF ("[*] Laolangxang were renamed Lanexang Intra FC", "NB: MPWT aka Yotha aka MCTPC"), a nota da
lista de campeões (laoschamp.html: "The 2001 and 2010 champions Bank(s) are identical"), os artigos dos clubes na
Wikipédia em inglês (wikipedia/clubes/) e o código do clube no ogol. As regras foram conferidas casando a tabela da
RSSSF com os jogos e com a tabela da Wikipédia pelos números. Decisões do Guilherme de 23/12/2026 (4): "Army" de 2008 =
Lao Army; Telecom and Transportation = MCTPC = MPWT = Yotha; Banks 2001 = Bank of Laos; Lao Toyota = FC Chanthabouly;
National Public Security = MPS = Lao Police.

Os casos:
- Lao Army = Army = Army FC = Lao People's Army Club (2001) = Laos Army FC (ogol): o time do Ministério da Defesa, campeão
  de 1990 a 1997 e de 2008 ("Army" na lista de campeões; decisão (4)).
- Bank of Laos = Bank = Banks = Bank FC = National Bank (2001): "The 2001 and 2010 champions Bank(s) are identical"
  (RSSSF); o artigo da Wikipédia ("Bank FC") conta os títulos de 2001 e 2010.
- Yotha = MCTPC (Ministry of Communication, Transportation, Post and Construction; "MCFPC" em 2002 é erro de digitação) =
  Telecom and Transportation (2002 a 2004 na lista) = MPWT (Ministry of Public Works and Transport, 2008 a 2011) = YOTHA
  (2012 a 2014): "MPWT aka Yotha aka MCTPC" (RSSSF 2010), "MPWT were renamed YOTHA" (RSSSF 2012); o artigo da Wikipédia
  ("Yotha F.C.") conta a mesma história. Fica com 4 títulos (2002, 2003, 2004 e 2011).
- Lao Police = National Public Security (2003 a 2005) = Security Ministry (2003) = Ministry of Public Security (MPS,
  2005/06 a 2010) = Police = Lao Police Club: "Ministry of Public Security (MPS) [formerly National Public Security]"
  (RSSSF 2005/06), "MPS aka Police" (RSSSF 2010).
- Vientiane FC = Vientiane Capital (2010, 2011; "aka Nakhon Luang"): a RSSSF chama o mesmo clube de "Vientiane FC" nos
  jogos de 2011 e de "Vientiane Capital" na tabela final; o clube de 2010 ("Vientiane Capital") é o de 2011 e o de
  2012 ("Vientiane FC"); o artigo da Wikipédia "Vientiane F.C." é o do "Vientiane Capital Football Club", com os títulos
  de 2005 e 2006, e o do Mazda GB diz "the historical Vientiane F.C. (also known as Vientiane Capital)". Confirmado em
  24/12/2026: o artigo "Vientiane F.C." é o do "Vientiane Capital Football Club" (fundado em 1990, da federação de
  futebol de Vientiane) e conta os títulos de 2005 e 2006, ganhos como "Vientiane FC"; o blog Lao Football Fanclub
  (calendário de 2010) chama o clube de "Vientiane Capital" (data/cache/ident-lao-1/).
- Vientiane Municipality (2000 a 2003) fica à parte, como o escopo aprovado: era também a seleção da capital nos Jogos
  Nacionais de 2000. Pela lista de clubes, ele é o único de 2003 que falta em 2004, quando entra o Vientiane FC (a
  RSSSF não diz que é o mesmo; sem fonte em 24/12/2026: a RSSSF, a Wikipédia e o blog Lao Football Fanclub não ligam
  os dois. O Vientiane Capital FC diz "founded 1990", o que deixa a dúvida aberta).
- Ministry of Information and Culture (MIC, 2008) = Lao Journalists' Association (LJA, 2005 a 2006/07) = National Radio
  (2002, 2003): "Lao Journalists' Association FC are a new name for National Radio FC" (RSSSF 2005), "MIC new name for
  Lao Journalists' Association (LJA)" (RSSSF 2008).
- Lanexang United = Lao Lane Xang (2011) = Lao Lanexang (2012) = Laolangxang (2013) = Lanexang Intra (2014) = Lane Xang
  Intra (ogol): "Laolangxang were renamed Lanexang Intra FC" (RSSSF 2014), "Lanexang Intra FC were renamed Lanexang
  United FC" (RSSSF 2015); a Wikipédia liga "Lao Lane Xang FC" ao artigo do Lanexang United nas tabelas de 2012 a 2014
  (o artigo diz "founded 2014"). Confirmado em 24/12/2026 pela lista de fundação da RSSSF (laosfound.html, de
  18/03/2025): "2005 Lanexang United FC (Vientiane) [founded as Lao Lanexang FC]"; o 2014 é o ano do nome Lanexang Intra.
- FC Chanthabouly = Lao Toyota (2014 a 2020): "Lao Toyota FC were renamed FC Chanthabouly" (RSSSF 2021); decisão (4).
  Nome sem o patrocinador (Toyota).
- National University of Laos = National University (2002 a 2005/06) = NUoL (2008) = NUOL (2016, 2017): o time da
  universidade, "NUOL denotes National University of Laos" (RSSSF 2016).
- Pheuanphatthana = Friends Development (2011, 2012) = Friend Development (2013): "Pheuanphatthana FC aka Friends
  Development" (RSSSF 2012).
- Savan United = Savannakhet FC (2014) = Savan FC (2015): "Savannakhet FC were renamed Savan FC" (RSSSF 2015), "Savan FC
  were renamed Savan United FC" (RSSSF 2016). O ogol dá ao Savannakhet de 2014 e 2015 o mesmo código (83422) do TIP Savan
  de 2017 e do Savannakhet FC de 2025/26, e outro (224615) ao Savan United de 2017 e 2018: fica a RSSSF.
- Savannakhet FC (2025/26) é outro clube: novo na liga ("[N]", RSSSF), do grupo Zelos. A Wikipédia liga o "Savan FC"
  de 2014 ao artigo dele. Confirmado em 24/12/2026 pela lista de fundação da RSSSF (laosfound.html), que tem duas
  entradas: "1993 Savannakhet FC (Savannakhet)" e "2010 Savan United FC (Savannakhet) [founded as Savannakhet FC]"; o
  artigo do Savannakhet Zelos dá "founded 1993", e não 2010. TIP Savan (2017, "[N]"; "2014 Tip Savan FC" na mesma lista)
  também é outro.
- SHB Vientiane = SHB Champasak (2013, 2014): "SHB Champasak were relocated to Vientiane" (RSSSF 2015). O CSC Champa de
  2016 é outro clube: a RSSSF diz que o SHB "apparently returned to Champasak and were renamed CSC Champa FC", mas o
  artigo da Wikipédia diz que o SHB Vientiane se desfez em 2016 ("withdrew from the 2016 Lao Premier League and
  dissolved") e o do CSC Champa diz "founded 2016". Confirmado em 24/12/2026 pelo ZNews de 20/03/2016 (fonte do
  artigo): "CLB SHB Vientiane (tiền thân là SHB Champasak) đã không còn duy trì hoạt động sau khi mùa bóng 2015 kết thúc"
  (o SHB parou depois de 2015). Nome com o do dono (o banco SHB), como nas fontes.
- Champasak Avenir = IDSEA Champasak United (2015 a 2017; "Idsea Champasak" e "Champasak United" no ogol) = Champasak FC
  (2022 a 2024/25): o artigo da Wikipédia conta a história desde 2015 ("established in 2015 ... rebranded to Champasak
  Avenir in 2025"); "Champasak FC were renamed Champasak Avenir FC" (RSSSF 2025/26).
- Viengchanh = Mazda Laos GB (2025/26): "Viengchanh FC were renamed Mazda Laos GB FC" (RSSSF 2025/26); nome sem o
  patrocinador (Mazda). O artigo da Wikipédia diz que é "a separate entity from the historical Vientiane F.C.".
- Master 7 = BIS Master (2025/26): "Master 7 FC were renamed BIS Master FC" (RSSSF 2025/26); fica o nome das 6 temporadas
  de 2018 a 2024/25 (o "BIS" entrou com o novo dono). O transfermarkt dá um id novo em 2025/26 ("BIS Master FC" 133178;
  o Master 7 é o 66242) e a Wikipédia en ("BIS Football Club") diz "formerly known as Master", mas "founded = 2025" no
  quadro: fica a junção (a RSSSF e o "formerly known as Master" contam uma história só; o Soccerway chama o Master 7 de
  "BIS" também em 2019 e 2022), com a nota na edição de 2025/26 (LAO1-005, 02/01/2027); se aparecer prova de compra da
  vaga, D-29 a (outro clube).
- Luang Prabang FC (Luangprabang FC, 2022 em diante) ≠ Luang Prabang United (2018): o artigo da Wikipédia diz que o
  Luang Prabang FC foi fundado em 2022 pela província; o ogol usa o nome e o código do Luang Prabang United (231238) nas
  duas fases. Confirmado em 24/12/2026: o site do clube (luangprabangfc.com) diz "Founded in 2022", e a lista de
  fundação da RSSSF dá "2018 Luang Prabang United FC".
- Vientiane United (2017) e Vientiane FT (2020) são clubes à parte ("[N]" na RSSSF); o ogol chama os dois de "Vientiane"
  (código 46313).
- Eastern Star (Laos) = Eastern Star Bilingual (School) FC: "(Laos)" porque o nome já existe no banco.
- Ezra = Ezra Training Centre (2011); Young Elephant = Young Elephants (ogol, Wikipédia); EDL = Electricité du Laos;
  DK FC = Dragon King; Lao-American College = LAC = LAC Tigers; Kavin College = Kevin College (2006/07); No. 8 Road
  Construction = Road Construction No 8.
- As seleções de província dos anos 90 e dos Jogos Nacionais (Savannakhet Province em 1993, Pakse em 1995, Sayaboury
  Province em 1997, Khammouan Province em 1998, Champasak Province em 2000 e 2001) não são os clubes de hoje com o nome
  da província (Savannakhet FC, Champasak Avenir).
- Education Team (1995, o campeão do torneio de Vientiane) fica à parte do Education Ministry de 2003 (a RSSSF conta
  à parte; sem ligação clara).

Uso: clube(nome, temporada) -> nome de exibição ou None; CLUBES[exibição] = (cidade, região (província), país).
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, tuple[str, str, str]] = {
    "Bank of Laos": ("Vientiane", "Vientiane (capital)", "LAO"),
    "CSC Champa": ("Pakse", "Champasak", "LAO"),
    "Champasak Avenir": ("Pakse", "Champasak", "LAO"),
    "Champasak Province": ("Pakse", "Champasak", "LAO"),
    "City Copy Centre": ("Vientiane", "Vientiane (capital)", "LAO"),
    "DK FC": ("Vientiane", "Vientiane (capital)", "LAO"),
    "EDL": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Eastern Star (Laos)": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Education Ministry (Laos)": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Education Team": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Evo United": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Ezra": ("Vientiane", "Vientiane (capital)", "LAO"),
    "FC Chanthabouly": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Hoang Anh Attapeu": ("Attapeu", "Attapeu", "LAO"),
    "Kanlagna": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Kavin College": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Khammouan Province": ("Thakhek", "Khammouane", "LAO"),
    "Lanexang United": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Lao Airlines": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Lao Army": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Lao Police": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Lao-American College": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Luang Prabang FC": ("Luang Prabang", "Luang Prabang", "LAO"),
    "Luang Prabang United": ("Luang Prabang", "Luang Prabang", "LAO"),
    "Master 7": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Ministry of Information and Culture": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Ministry of the Interior": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Moon the Night": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Na Video": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Namtha United": ("Luang Namtha", "Luang Namtha", "LAO"),
    "National University of Laos": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Net-Tech": ("Vientiane", "Vientiane (capital)", "LAO"),
    "No. 8 Road Construction": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Pakse": ("Pakse", "Champasak", "LAO"),
    "Pheuanphatthana": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Prime Minister's Office": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Public Health Ministry": ("Vientiane", "Vientiane (capital)", "LAO"),
    "SHB Vientiane": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Salavan United": ("Salavan", "Salavan", "LAO"),
    "Savan United": ("Savannakhet", "Savannakhet", "LAO"),
    "Savannakhet FC": ("Savannakhet", "Savannakhet", "LAO"),
    "Savannakhet Province": ("Savannakhet", "Savannakhet", "LAO"),
    "Sayaboury Province": ("Sayaboury", "Sainyabuli", "LAO"),
    "Saythany City": ("Vientiane", "Vientiane (capital)", "LAO"),
    "TIP Savan": ("Savannakhet", "Savannakhet", "LAO"),
    "Thongkahnkham South": ("Vientiane", "Vientiane (capital)", "LAO"),
    "VSV United": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Viengchanh": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Vientiane FC": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Vientiane FT": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Vientiane Municipality": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Vientiane Province": ("", "Vientiane (província)", "LAO"),
    "Vientiane United": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Vilakone": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Yotha": ("Vientiane", "Vientiane (capital)", "LAO"),
    "Young Elephant": ("Vientiane", "Vientiane (capital)", "LAO"),
}

# chave (sem acento, sem "FC"/"Club", só letras e números) -> exibição; ou uma função da temporada
REGRAS: dict[str, object] = {
    "army": "Lao Army", "laoarmy": "Lao Army", "laosarmy": "Lao Army", "laopeoplesarmy": "Lao Army",
    "bank": "Bank of Laos", "banks": "Bank of Laos", "bankoflaos": "Bank of Laos", "nationalbank": "Bank of Laos",
    "mctpc": "Yotha", "mcfpc": "Yotha", "telecomandtransportation": "Yotha", "telecomandtransporation": "Yotha",
    "mpwt": "Yotha", "ministryofpublicworksandtransport": "Yotha", "yotha": "Yotha",
    "ministryofcommunicationtransportationpostandconstruction": "Yotha",
    "nationalpublicsecurity": "Lao Police", "securityministry": "Lao Police", "mps": "Lao Police",
    "ministryofpublicsecurity": "Lao Police", "ministryofpublicsecuritympsformerlynationalpublicsecurity": "Lao Police",
    "police": "Lao Police", "laopolice": "Lao Police",
    "vientiane": "Vientiane FC", "vientianecapital": "Vientiane FC",
    "vientianemunicipality": "Vientiane Municipality", "vientiancemunicipality": "Vientiane Municipality",
    "lac": "Lao-American College", "laoamericancollege": "Lao-American College", "laoamerican": "Lao-American College",
    "laoamericanc": "Lao-American College", "laoamericancoll": "Lao-American College",
    "nationalradio": "Ministry of Information and Culture", "laojournalistsassociation": "Ministry of Information and Culture",
    "laojournalistsass": "Ministry of Information and Culture", "laojournalistsassoc": "Ministry of Information and Culture",
    "laojournalistsassociationlja": "Ministry of Information and Culture", "lja": "Ministry of Information and Culture",
    "mic": "Ministry of Information and Culture", "ministryofinformationandculture": "Ministry of Information and Culture",
    "nationaluniversity": "National University of Laos", "natuniversity": "National University of Laos",
    "nationaluniversityoflaos": "National University of Laos", "nuol": "National University of Laos",
    "nationaluniversitylaos": "National University of Laos",
    "ezra": "Ezra", "ezratrainingcentre": "Ezra",
    "pheuanphatthana": "Pheuanphatthana", "friendsdevelopment": "Pheuanphatthana", "frienddevelopment": "Pheuanphatthana",
    "easternstar": "Eastern Star (Laos)", "easternstarbilingualschool": "Eastern Star (Laos)",
    "easternstarbilingual": "Eastern Star (Laos)",
    "laolanexang": "Lanexang United", "laolangxang": "Lanexang United", "lanexangintra": "Lanexang United",
    "lanexangunited": "Lanexang United",
    "laotoyota": "FC Chanthabouly", "chanthabouly": "FC Chanthabouly", "pinkeo2010chanthaboulypakse": "FC Chanthabouly",
    "hoanganhattapeu": "Hoang Anh Attapeu",
    "shbchampasak": "SHB Vientiane", "shbvientiane": "SHB Vientiane",
    "cscchampa": "CSC Champa",
    "idseachampasakunited": "Champasak Avenir", "idseachampasak": "Champasak Avenir", "champasakunited": "Champasak Avenir",
    "champasakavenir": "Champasak Avenir", "champasakhaglavenir": "Champasak Avenir",
    "champassakprovince": "Champasak Province", "champasakprovince": "Champasak Province",
    "savan": "Savan United", "savanunited": "Savan United",
    "tipsavan": "TIP Savan",
    "savannakhetzelos": "Savannakhet FC",
    "youngelephant": "Young Elephant", "youngelephants": "Young Elephant",
    "edl": "EDL", "electricitedulaos": "EDL",
    "vsvunited": "VSV United", "saythanycity": "Saythany City",
    "dk": "DK FC", "dragonking": "DK FC",
    "vientianeunited": "Vientiane United", "vientianeft": "Vientiane FT",
    "master7": "Master 7", "master": "Master 7", "bismaster": "Master 7", "bis": "Master 7",
    "evounited": "Evo United",
    "viengchanh": "Viengchanh", "mazdalaosgb": "Viengchanh", "mazda": "Viengchanh", "mazdagb": "Viengchanh",
    "namthaunited": "Namtha United", "salavanunited": "Salavan United",
    "luangprabang": "Luang Prabang FC",
    "laoairlines": "Lao Airlines", "citycopycentre": "City Copy Centre", "citycopycenter": "City Copy Centre",
    "kanlagna": "Kanlagna", "kanlanga": "Kanlagna", "thongkahnkhamsouth": "Thongkahnkham South",
    "nettech": "Net-Tech", "publichealthministry": "Public Health Ministry",
    "primeministersoffice": "Prime Minister's Office", "primeministersofficepmo": "Prime Minister's Office",
    "pmo": "Prime Minister's Office", "navideo": "Na Video",
    "no8roadconstruction": "No. 8 Road Construction", "roadconstructionno8": "No. 8 Road Construction",
    "roadno8construction": "No. 8 Road Construction",
    "vilakone": "Vilakone", "kavin": "Kavin College", "kavincollege": "Kavin College", "kevincollege": "Kavin College",
    "vientianeprovince": "Vientiane Province", "vientianeprov": "Vientiane Province",
    "moonthenight": "Moon the Night",
    "ministryoftheinterior": "Ministry of the Interior", "interiorministry": "Ministry of the Interior",
    "educationministry": "Education Ministry (Laos)",
    # os campeões da lista que não jogam nas páginas (seleções de província e o Education Team)
    "educationteam": "Education Team", "pakse": "Pakse", "sayaboury": "Sayaboury Province",
    "sayabouryprovince": "Sayaboury Province", "khammouanprovinceteam": "Khammouan Province",
    "khammouanprovince": "Khammouan Province", "savannakhetprovince": "Savannakhet Province",
    # os nomes que dependem da temporada
    "savannakhet": lambda tp: ("Savannakhet Province" if tp < "2004" else "Savan United" if tp < "2016"
                               else "TIP Savan" if tp == "2017" else "Savannakhet FC" if tp == "2025/26" else None),
    "vientiane": lambda tp: "Vientiane United" if tp == "2017" else "Vientiane FT" if tp == "2020" else "Vientiane FC",
    "luangprabangunited": lambda tp: "Luang Prabang United" if tp == "2018" else "Luang Prabang FC",
    "champasak": lambda tp: "Champasak Avenir" if tp >= "2015" else None,
}


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\b(f\.?\s?c\.?|club|football club)(?=\W|$)", " ", s)
    return re.sub(r"[^a-z0-9]", "", s)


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
