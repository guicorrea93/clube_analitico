"""Clubes da liga do Butão: o nome de exibição de cada grafia das fontes (RSSSF, ogol, Wikipédia) e a cidade.

Regra de identidade (D-29 a): troca de nome na mesma cidade = mesmo clube; compra ou transferência da vaga e refundação
= outro clube; fusão só continua um clube quando o novo fica com a história dele. As fontes de identidade são a nota da
lista de campeões da RSSSF (bhutanchamp.html), a lista de datas de fundação da RSSSF (bhutanfound.html, de 30/06/2022,
em data/coleta/bhu-1/rsssf/), os artigos dos clubes na Wikipédia em inglês (wikipedia/clubes/) e o código do clube no
ogol. As regras foram conferidas casando a tabela da RSSSF com os jogos e com a tabela da Wikipédia pelos números.

Os casos:
- Druk Pol = Royal Bhutan Police (1986) = Drukpol FC = DrukPol: "Druk Pol known as Royal Bhutan Police until 1996"
  (RSSSF, lista de campeões); o artigo da Wikipédia conta o 4º lugar de 1986 como do Drukpol. É o time da polícia.
- Tensung = Royal Bhutan Army (1986, 2003 a 2009) = RBA FC: "Royal Bhutan Army later renamed Tensung FC" (RSSSF, lista
  de campeões, 3/10/2026); a Wikipédia diz que o Tensung "is the football section of the Royal Bhutan Army". A lista de
  fundação da RSSSF de 2022 traz os dois em linhas separadas (1996 e 2003): fica a nota mais nova. Confirmado em
  24/12/2026 por outra página e outro autor da RSSSF (bhutan2017.html, Karel Stokkermans): "Promoted: Phuensum FC,
  Tensung FC (formerly Royal Bhutan Army)".
- Thimphu City = Zimdra FC (2011, 2012/13): "Zimdra FC were renamed Thimphu City FC" (RSSSF 2013); a lista de fundação
  diz "[founded as Zimdra FC]"; o código do ogol é o mesmo (75631).
- Drukpa = Namlha FC (2023): "Namlha FC were renamed Drukpa FC" (RSSSF 2026); o ogol dá o mesmo código (274147).
- Druk Stars = Drukstars = Druk Star = DrukStar (a Wikipédia usa "Druk Stars FC"; ogol 27835).
- Dzongree = Dzongric = Dzongrig; Rigzung = Rigzung Club = Rigzhung; Nangpa = Ngangpa; Choden = "Chooden" (2007).
- RIHS = Health School (1986): "Royal Institute of Health and Sciences FC [RIHS; aka Health School]", fundado em 1986
  (lista de fundação).
- Druk United: o de 2003 e o de 2014 em diante são o mesmo clube ("[revived 2009 after prolonged inactivity]", lista de
  fundação; o artigo da Wikipédia conta os dois períodos e dá "2002" e "2009 (revived)"). Confirmado em 24/12/2026: as
  duas fontes falam em inatividade e volta do mesmo clube, sem dissolução nem refundação (como o Hafia da D-116; o
  Kokand da D-135 ficou à parte porque "deixou de existir").
- Phuentsholing FC (2012/13, 2013) ≠ Phuentsholing City (2017): dois clubes. O Daily Bhutan de 19/08/2017 ("It was
  raining goals!") diz "Phuentsholing City entered the league for the first time and replaced Bhutan Clearing FC". Bate
  com a lista de fundação da RSSSF (2012 Phuentsholing FC; 2017 Phuentsholing City FC) e com o diretório da federação
  (BFF) de 2014 ("Phuentsholing Football Club ... Year of Estb: 2012"); as páginas da RSSSF de 2012 e 2013 dizem
  "Phuentsholing FC". O artigo da Wikipédia do Phuentsholing City conta o 5º lugar de 2012/13 como dele, e o ogol dá o
  mesmo código (78593): os dois juntam os clubes, sem fonte. Decisão do Guilherme de 24/12/2026 (antes, um clube só).
- Phuentsholing United (2018, 2019) é outro clube: fundado em 2018 (Wikipedia, com a Kuensel), embora o ogol use o mesmo
  código do Phuentsholing City. Phuentsholing Heroes (2024) também é outro.
- Samtse FC: o de 2012/13 e o de 2024 e 2025 são o mesmo (código 69743 no ogol; a Wikipédia diz "2023 (refounded)" no
  quadro, sem fonte: a confirmar). O Samtse da Super League de 2001 fica à parte, "Samtse FC (2001)": a lista de fundação
  da RSSSF e a federação (BFF) dão 2012 para o Samtse FC, e a Wikipédia diz "It is unclear whether this is the same team".
- Paro FC (2018 em diante) foi fundado em 2018 ("2-year-old Paro FC", BBS, 2019; lista de fundação): o Paro FC da
  Super League de 2001 é outro clube, "Paro FC (2001)".
- Thimphu FC: o de 2015 a 2018 foi fundado em 2015 e "[dissolved 2019]" (lista de fundação). O da Super League de 2001
  é outro, "Thimphu FC (2001)", e o promovido em 2026 também, "Thimphu FC (2026)" (o ogol dá outro código, 386382, contra
  o 105327 de 2015 a 2018). O ano entre parênteses é o da primeira temporada na liga (o de fundação não é conhecido).
- BFF Academy = BFF Academy "A" (2019; a Wikipédia chama de "BFF Academy U-19"): o time da academia da federação
  (código 247666 no ogol nos dois nomes).
- Paro Rinpung = Rinpung FC (2021); FC Takin = Takin; Thimphu Raven = Raven; FC Tertons = Tertons = FC Terton.
- 1986: os times de ministérios e escolas de Thimphu, com o nome da lista de fundação quando ele diferencia ("Finance
  Ministry", "Education Ministry"; "Finance" e "Education" na tabela).
Nomes de exibição sem o "FC" quando o nome não se confunde; com o "FC" em "Paro FC" (há o Paro United e o Paro
Rinpung), "Thimphu FC" (há o Thimphu City), "Samtse FC", "FC Tertons", "FC Takin", "FC Gelephu".

Uso: clube(nome, temporada) -> nome de exibição ou None; CLUBES[exibição] = (cidade, região (distrito), país).
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, tuple[str, str, str]] = {
    "BFF Academy": ("Thimphu", "Thimphu", "BHU"),
    "Bhutan Clearing": ("Phuentsholing", "Chukha", "BHU"),
    "Choden": ("Thimphu", "Thimphu", "BHU"),
    "Daga United": ("Daga", "Dagana", "BHU"),
    "Druk Athletic": ("Thimphu", "Thimphu", "BHU"),
    "Druk Lhayul": ("Thimphu", "Thimphu", "BHU"),
    "Druk Pol": ("Thimphu", "Thimphu", "BHU"),
    "Druk Stars": ("Thimphu", "Thimphu", "BHU"),
    "Druk United": ("Thimphu", "Thimphu", "BHU"),
    "Drukpa": ("Thimphu", "Thimphu", "BHU"),
    "Dzongree": ("Thimphu", "Thimphu", "BHU"),
    "Education Ministry": ("Thimphu", "Thimphu", "BHU"),
    "FC Gelephu": ("Gelephu", "Sarpang", "BHU"),
    "FC Takin": ("Thimphu", "Thimphu", "BHU"),
    "FC Tertons": ("Thimphu", "Thimphu", "BHU"),
    "Finance Ministry": ("Thimphu", "Thimphu", "BHU"),
    "Gomo": ("Punakha", "Punakha", "BHU"),
    "Gomtu": ("Gomtu", "Samtse", "BHU"),
    "High Quality United": ("Thimphu", "Thimphu", "BHU"),
    "Motithang College": ("Thimphu", "Thimphu", "BHU"),
    "Nangpa": ("Thimphu", "Thimphu", "BHU"),
    "Paro FC": ("Paro", "Paro", "BHU"),
    "Paro FC (2001)": ("Paro", "Paro", "BHU"),
    "Paro Rinpung": ("Paro", "Paro", "BHU"),
    "Paro United": ("Paro", "Paro", "BHU"),
    "Phuentsholing City": ("Phuentsholing", "Chukha", "BHU"),
    "Phuentsholing FC": ("Phuentsholing", "Chukha", "BHU"),
    "Phuentsholing Heroes": ("Phuentsholing", "Chukha", "BHU"),
    "Phuentsholing United": ("Phuentsholing", "Chukha", "BHU"),
    "Public Works Department": ("Thimphu", "Thimphu", "BHU"),
    "RIHS": ("Thimphu", "Thimphu", "BHU"),
    "Ranjung United": ("Thimphu", "Thimphu", "BHU"),
    "Rigzung": ("Thimphu", "Thimphu", "BHU"),
    "Royal Thimphu College": ("Thimphu", "Thimphu", "BHU"),
    "Samtse FC": ("Samtse", "Samtse", "BHU"),
    "Samtse FC (2001)": ("Samtse", "Samtse", "BHU"),
    "Social Service": ("Thimphu", "Thimphu", "BHU"),
    "Southern City": ("", "", "BHU"),
    "T.I. and Power": ("Thimphu", "Thimphu", "BHU"),
    "Tensung": ("Thimphu", "Thimphu", "BHU"),
    "Thimphu City": ("Thimphu", "Thimphu", "BHU"),
    "Thimphu FC": ("Thimphu", "Thimphu", "BHU"),
    "Thimphu FC (2001)": ("Thimphu", "Thimphu", "BHU"),
    "Thimphu FC (2026)": ("Thimphu", "Thimphu", "BHU"),
    "Thimphu Raven": ("Thimphu", "Thimphu", "BHU"),
    "Transport United": ("Thimphu", "Thimphu", "BHU"),
    "Tsirang": ("Damphu", "Tsirang", "BHU"),
    "Ugyen Academy": ("Punakha", "Punakha", "BHU"),
    "Yangchengphug College": ("Thimphu", "Thimphu", "BHU"),
    "Yeedzin": ("Thimphu", "Thimphu", "BHU"),
}

# chave (sem acento, sem "FC"/"Club", só letras e números) -> exibição; ou uma função da temporada
REGRAS: dict[str, object] = {
    "bffacademy": "BFF Academy", "bffacademya": "BFF Academy", "bffacademyu19": "BFF Academy",
    "bhutanclearing": "Bhutan Clearing", "bhutanclearance": "Bhutan Clearing",
    "choden": "Choden", "chooden": "Choden",
    "dagaunited": "Daga United", "dagauniteddaga": "Daga United",
    "drukathletic": "Druk Athletic",
    "druklhayul": "Druk Lhayul",
    "drukpol": "Druk Pol", "royalbhutanpolice": "Druk Pol",
    "drukstar": "Druk Stars", "drukstars": "Druk Stars",
    "drukunited": "Druk United",
    "drukpa": "Drukpa", "namlha": "Drukpa",
    "dzongree": "Dzongree", "dzongric": "Dzongree", "dzongrig": "Dzongree",
    "education": "Education Ministry", "educationministry": "Education Ministry",
    "gelephu": "FC Gelephu",
    "takin": "FC Takin",
    "tertons": "FC Tertons", "terton": "FC Tertons",
    "finance": "Finance Ministry", "financeministry": "Finance Ministry",
    "gomo": "Gomo", "punakhagomo": "Gomo",
    "gomtu": "Gomtu",
    "highqualityunited": "High Quality United",
    "motithangcollege": "Motithang College",
    "nangpa": "Nangpa", "ngangpa": "Nangpa",
    "parorinpung": "Paro Rinpung", "rinpung": "Paro Rinpung",
    "parounited": "Paro United",
    "phuentsholingcity": "Phuentsholing City",
    "phuentsholingheroes": "Phuentsholing Heroes", "phuntsholingheroes": "Phuentsholing Heroes",
    "phuentsholingunited": "Phuentsholing United", "phuentsholingutd": "Phuentsholing United",
    "unitedphuentsholing": "Phuentsholing United",
    "publicworksdepartment": "Public Works Department",
    "rihs": "RIHS", "healthschool": "RIHS",
    "ranjungunited": "Ranjung United",
    "rigzung": "Rigzung", "rigzhung": "Rigzung",
    "rtc": "Royal Thimphu College", "royalthimphucollege": "Royal Thimphu College",
    "socialservice": "Social Service",
    "southerncity": "Southern City",
    "tiandpower": "T.I. and Power",
    "tensung": "Tensung", "royalbhutanarmy": "Tensung", "rba": "Tensung",
    "thimphucity": "Thimphu City", "zimdra": "Thimphu City",
    "thimphuraven": "Thimphu Raven", "raven": "Thimphu Raven",
    "transportunited": "Transport United", "transportu": "Transport United",
    "tsirang": "Tsirang", "tsirangdamphu": "Tsirang",
    "ugyenacademy": "Ugyen Academy",
    "yangchengphugcollege": "Yangchengphug College",
    "yeedzin": "Yeedzin",
    # os nomes que dependem da temporada
    "paro": lambda tp: "Paro FC (2001)" if tp == "2001" else "Paro FC",
    "thimphu": lambda tp: "Thimphu FC (2001)" if tp < "2012" else "Thimphu FC (2026)" if tp == "2026" else "Thimphu FC",
    "thimpu": lambda tp: "Thimphu FC (2001)" if tp < "2012" else None,
    "samtse": lambda tp: "Samtse FC (2001)" if tp == "2001" else "Samtse FC",
    "samste": lambda tp: "Samtse FC",
    "phuentsholing": lambda tp: "Phuentsholing FC" if tp in ("2012/13", "2013") else None,
}


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    s = re.sub(r"\b(f\.?\s?c\.?|club|football club)\b", " ", s)
    return re.sub(r"[^a-z0-9]", "", s)


def clube(nome: str, tp: str) -> str | None:
    r = REGRAS.get(chave(nome))
    if callable(r):
        r = r(tp)
    return r


if __name__ == "__main__":
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    faltam = {c for r in REGRAS.values() if isinstance(r, str) for c in [r]} - set(CLUBES)
    print("sem CLUBES:", faltam)
