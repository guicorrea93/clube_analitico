"""Identidade dos clubes da liga australiana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) aponta para um clube.

Nome de exibição: o nome atual do clube (ou o último, se foi desfeito), na grafia da Wikipédia em inglês. Os da Nova
Zelândia entram com o país dele (NZL) e o mesmo nome que o agente da Oceania usa (Wellington Phoenix, Auckland FC).
Homônimo de clube de outro país leva a cidade: "Western United de Melbourne" (há o Western United das Ilhas Salomão;
plano 2.2), "Carlton de Melbourne" e "Western Suburbs de Sydney" (há o Carlton e o Western Suburbs da Nova Zelândia). As grafias curtas da RSSSF ("Sydney", "Newcastle", "Adelaide") dependem da época (POR_ANO).

Identidade (regra D-29 a: na mesma cidade, a troca de nome é o mesmo clube; a compra da vaga e a refundação geram
outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos artigos dos clubes
na Wikipédia em inglês (data/coleta/aus-1/wikipedia/clubes/, consulta de 16/12/2026):
- troca de nome: Hakoah Sydney City East = Eastern Suburbs = Sydney City; South Melbourne = South Melbourne Hellas =
  South Melbourne Lakers; Melbourne Knights = Melbourne Croatia = Melbourne CSC; Sydney United = Sydney Croatia = Sydney
  CSC; Sydney Olympic = UTS Olympic = Olympic Sharks; Marconi Stallions = Marconi Fairfield; Adelaide City = Adelaide
  Juventus (1977, o nome Adelaide City) = Adelaide City Force; West Adelaide = West Adelaide Hellas = Adelaide Sharks;
  Heidelberg United = Fitzroy United Alexander (o "Fitzroy" de 1977 a 1979); Wollongong Wolves = Wollongong City;
  Preston Lions = Preston Makedonia; Eastern Pride = Morwell Falcons = Gippsland Falcons; Brunswick
  Zebras = Brunswick Juventus = Melbourne Zebras; Parramatta FC = Parramatta Melita Eagles ("Melita"); Canberra City =
  Canberra Arrows; Brisbane Strikers = Brisbane United ("founded 1991 as Brisbane United"); Brisbane Roar = Queensland
  Roar; Melbourne City = Melbourne Heart; Newcastle Jets = Newcastle United (NSL de 2000/01 a 2003/04; "founded 1
  August 1999");
- separados: Newcastle KB United (1977-1983) ≠ Newcastle Rosebud United (o Adamstown Rosebuds "took over" a vaga em
  1984) ≠ Newcastle Breakers (1991-2000) ≠ Newcastle Jets; Football Kingz (1999-2004) ≠ New Zealand Knights (2005-2007,
  "replaced" o Kingz) ≠ Wellington Phoenix ≠ Auckland FC; Canberra City ≠ Canberra Cosmos (1995-2001); Parramatta FC ≠
  Parramatta Power (1999-2004); Wollongong Wolves ≠ Wollongong United (o "Wollongong Macedonia"); North Queensland Fury
  (2009-2011) ≠ North Queensland Thunder;
- o "Newcastle United" de 1984 fica com o Rosebud United (que tomou a vaga do KB United em 1984; os jogos das 7 primeiras
  rodadas, que o ozfootball dá ao KB United, também ficam com ele, com a observação; AUS1-025).
Decisões do Guilherme de 16/12/2026 (revisão AUS1):
- D-125 (AUS1-D2) B: o Brisbane Lions (o Queensland Lions, 1957, ainda em atividade, com a história da NSL) fica separado
  do Brisbane Roar (franquia nova da A-League, 2004, que o Lions dirigiu três anos e largou; D-29 a 2);
- D-126 (AUS1-D3) a e b, A: Newcastle Breakers ≠ Newcastle Jets (licença cassada e clube novo de Con Constantine em 2000)
  e Football Kingz ≠ New Zealand Knights (o Kingz foi desfeito e trocado por uma licença nova);
- D-126 c, A: o clube de Morwell da NSL (Morwell Falcons 1992/93-1994/95, Gippsland Falcons, Eastern Pride 2000/01) tem o
  nome de exibição "Eastern Pride", o último dele; o "Falcons 2000" é o clube refundado em 2001, que nunca jogou a NSL
  (Wikipédia en Falcons 2000 SC: "dissolved = 2001 as Eastern Pride"; refundação = outro clube, D-29 a 2).
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, estado, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Adelaide City": ("Adelaide", "South Australia", "AUS"),
    "Adelaide United": ("Adelaide", "South Australia", "AUS"),
    "APIA Leichhardt": ("Sydney", "New South Wales", "AUS"),
    "Auckland FC": ("Auckland", "Auckland", "NZL"),
    "Blacktown City": ("Sydney", "New South Wales", "AUS"),
    "Brisbane City": ("Brisbane", "Queensland", "AUS"),
    "Brisbane Lions": ("Brisbane", "Queensland", "AUS"),
    "Brisbane Roar": ("Brisbane", "Queensland", "AUS"),
    "Brisbane Strikers": ("Brisbane", "Queensland", "AUS"),
    "Brunswick Zebras": ("Melbourne", "Victoria", "AUS"),
    "Canberra City": ("Canberra", "Australian Capital Territory", "AUS"),
    "Canberra Cosmos": ("Canberra", "Australian Capital Territory", "AUS"),
    "Canterbury-Marrickville": ("Sydney", "New South Wales", "AUS"),
    "Carlton de Melbourne": ("Melbourne", "Victoria", "AUS"),
    "Central Coast Mariners": ("Gosford", "New South Wales", "AUS"),
    "Collingwood Warriors": ("Melbourne", "Victoria", "AUS"),
    "Eastern Pride": ("Morwell", "Victoria", "AUS"),   # D-126 c (era "Falcons 2000")
    "Football Kingz": ("Auckland", "Auckland", "NZL"),
    "Footscray JUST": ("Melbourne", "Victoria", "AUS"),
    "Gold Coast United": ("Gold Coast", "Queensland", "AUS"),
    "Green Gully": ("Melbourne", "Victoria", "AUS"),
    "Hakoah Sydney City East": ("Sydney", "New South Wales", "AUS"),
    "Heidelberg United": ("Melbourne", "Victoria", "AUS"),
    "Inter Monaro": ("Queanbeyan", "New South Wales", "AUS"),
    "Macarthur FC": ("Sydney", "New South Wales", "AUS"),
    "Marconi Stallions": ("Sydney", "New South Wales", "AUS"),
    "Melbourne City": ("Melbourne", "Victoria", "AUS"),
    "Melbourne Knights": ("Melbourne", "Victoria", "AUS"),
    "Melbourne Victory": ("Melbourne", "Victoria", "AUS"),
    "Mooroolbark": ("Melbourne", "Victoria", "AUS"),
    "New Zealand Knights": ("Auckland", "Auckland", "NZL"),
    "Newcastle Breakers": ("Newcastle", "New South Wales", "AUS"),
    "Newcastle Jets": ("Newcastle", "New South Wales", "AUS"),
    "Newcastle KB United": ("Newcastle", "New South Wales", "AUS"),
    "Newcastle Rosebud United": ("Newcastle", "New South Wales", "AUS"),
    "North Queensland Fury": ("Townsville", "Queensland", "AUS"),
    "North Queensland Thunder": ("Townsville", "Queensland", "AUS"),
    "Northern Spirit": ("Sydney", "New South Wales", "AUS"),
    "Parramatta FC": ("Sydney", "New South Wales", "AUS"),
    "Parramatta Power": ("Sydney", "New South Wales", "AUS"),
    "Penrith City": ("Sydney", "New South Wales", "AUS"),
    "Perth Glory": ("Perth", "Western Australia", "AUS"),
    "Preston Lions": ("Melbourne", "Victoria", "AUS"),
    "South Melbourne": ("Melbourne", "Victoria", "AUS"),
    "St George": ("Sydney", "New South Wales", "AUS"),
    "Sunshine George Cross": ("Melbourne", "Victoria", "AUS"),
    "Sydney FC": ("Sydney", "New South Wales", "AUS"),
    "Sydney Olympic": ("Sydney", "New South Wales", "AUS"),
    "Sydney United": ("Sydney", "New South Wales", "AUS"),
    "Wellington Phoenix": ("Wellington", "Wellington", "NZL"),
    "West Adelaide": ("Adelaide", "South Australia", "AUS"),
    "Western Suburbs de Sydney": ("Sydney", "New South Wales", "AUS"),
    "Western Sydney Wanderers": ("Sydney", "New South Wales", "AUS"),
    "Western United de Melbourne": ("Melbourne", "Victoria", "AUS"),
    "Wollongong United": ("Wollongong", "New South Wales", "AUS"),
    "Wollongong Wolves": ("Wollongong", "New South Wales", "AUS"),
}

# grafias curtas: chave -> [(último ano em que a temporada começa, clube), ...] (a primeira que cabe)
POR_ANO: dict[str, list[tuple[int, str]]] = {
    "adelaide": [(2002, "Adelaide City"), (9999, "Adelaide United")],
    "brisbane": [(2004, "Brisbane Strikers"), (9999, "Brisbane Roar")],
    "canberra": [(1990, "Canberra City"), (9999, "Canberra Cosmos")],
    "newcastle": [(1983, "Newcastle KB United"), (1986, "Newcastle Rosebud United"), (1999, "Newcastle Breakers"),
                  (9999, "Newcastle Jets")],
    "newcastle united": [(1983, "Newcastle KB United"), (1986, "Newcastle Rosebud United"), (9999, "Newcastle Jets")],
    "sydney": [(2004, "Sydney Olympic"), (9999, "Sydney FC")],
    "melbourne": [(9999, "Melbourne Victory")],
    "auckland": [(2004, "Football Kingz"), (2007, "New Zealand Knights"), (9999, "Auckland FC")],
}

# (expressão sobre a chave da grafia, clube); a chave é sem acento, minúscula, sem pontuação e sem "fc" no fim
REGRAS: list[tuple[str, str]] = [
    (r"^adelaide (city( force| zebras)?|force)$", "Adelaide City"),
    (r"^adelaide united$", "Adelaide United"),
    (r"^apia leichhardt( tigers)?$", "APIA Leichhardt"),
    (r"^blacktown( city)?$", "Blacktown City"),
    (r"^brisbane city$", "Brisbane City"),
    (r"^brisbane lions$", "Brisbane Lions"),
    (r"^(brisbane|queensland) roar$|^queensland$", "Brisbane Roar"),
    (r"^brisbane (strikers|united)$", "Brisbane Strikers"),
    (r"^(brunswick( juventus| pumas)?|melbourne (zebras|sc))$", "Brunswick Zebras"),
    (r"^canberra (city|arrows|city olympians)$", "Canberra City"),   # "Canberra City Olympians" (ozfootball 1985, 1986)
    (r"^canberra cosmos$", "Canberra Cosmos"),
    (r"^canterbury (m|marrickville)$", "Canterbury-Marrickville"),
    (r"^carlton( blues| sc)?$", "Carlton de Melbourne"),
    (r"^(cc marin(e|er)s?|central coast( mariners)?)$", "Central Coast Mariners"),
    (r"^collingwood warriors$", "Collingwood Warriors"),
    (r"^((gippsland|morwell) falcons|gippsland|eastern pride|eastern)$", "Eastern Pride"),
    (r"^(football kingz( auckland)?|auckland kingz( nw zealand)?|kingz)$", "Football Kingz"),
    (r"^(footscray( just)?|melbourne (city )?just)$", "Footscray JUST"),   # "Melbourne City JUST" (ozfootball 1989)
    (r"^gold coast( united)?$", "Gold Coast United"),
    (r"^green gully$", "Green Gully"),
    (r"^(eastern suburbs( hakoah)?|sydney city|hakoah)$", "Hakoah Sydney City East"),
    (r"^(heidelberg (united|utd)|fitzroy( united)?)$", "Heidelberg United"),
    (r"^inter monaro$", "Inter Monaro"),
    (r"^macarthur$", "Macarthur FC"),
    (r"^marconi( fairfield)?( stallions)?$", "Marconi Stallions"),
    (r"^melbourne (city|heart|h)$", "Melbourne City"),
    (r"^melbourne (knights|croatia|csc|k)$", "Melbourne Knights"),
    (r"^melbourne (victory|v)$", "Melbourne Victory"),
    (r"^mooroolbark( sc| united)?$", "Mooroolbark"),
    (r"^(new zealand|nz) knights$", "New Zealand Knights"),
    (r"^newcastle (breakers)$", "Newcastle Breakers"),
    (r"^newcastle( united)? jets$", "Newcastle Jets"),
    (r"^newcastle kb united$", "Newcastle KB United"),
    (r"^newcastle rosebud united$", "Newcastle Rosebud United"),
    (r"^north queensland fury$|^north queensland$", "North Queensland Fury"),
    (r"^north queensland thunder$", "North Queensland Thunder"),
    (r"^northern( spirit)?$", "Northern Spirit"),
    (r"^((parramatta )?melita( eagles)?|parramatta eagles)$", "Parramatta FC"),
    (r"^parramatta( power)?$", "Parramatta Power"),
    (r"^penrith( city)?$", "Penrith City"),
    (r"^perth( glory)?$", "Perth Glory"),
    (r"^preston( lions| makedonia)?$", "Preston Lions"),
    (r"^(s|south) (melbourne|mebourne|melourne)( hellas| lakers)?$", "South Melbourne"),
    (r"^st ?george( budapest| city fa)?$|^budapest st george$", "St George"),
    (r"^sunshine (gc|george cr|george cross|gold coast)$", "Sunshine George Cross"),
    (r"^sydney$|^sydney fc$", None),   # resolvido por POR_ANO ("sydney") ou é o Sydney FC
    (r"^(sydney olympics?( sharks)?|sydney ol|uts olympic|olympic uts|olympic sharks)$", "Sydney Olympic"),
    (r"^sydney (united( pumas)?|utd|croatia|csc)$", "Sydney United"),
    (r"^wellington( phoenix)?$", "Wellington Phoenix"),
    (r"^west adelaide( hellas| sharks)?$|^adelaide (sharks|hellas)$", "West Adelaide"),   # "Adelaide Hellas" (ozfootball 1986)
    (r"^western suburbs$", "Western Suburbs de Sydney"),
    (r"^(western sydney wanderers|ws wanderers)$", "Western Sydney Wanderers"),
    (r"^western united$", "Western United de Melbourne"),
    (r"^wollongong (macedonia|makedonia\d*|united)$", "Wollongong United"),
    (r"^wollongong( city)?( wolves)?$", "Wollongong Wolves"),
    (r"^auckland fc$", "Auckland FC"),
]


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\s*\([^)]*\)$", "", s) if not re.search(r"\((auckland|nw zealand)\)$", s) else s
    s = re.sub(r"[-().'/,]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r" fc$", "", s) if not s.startswith(("auckland fc", "sydney fc")) else s
    return s.replace("adealide", "adelaide").replace("st george budapest", "st george budapest")


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp` ("1977", "2005/06"; sem `tp`: o de hoje)."""
    k = chave(nome)
    if k == "sydney fc":
        return "Sydney FC"
    if k in POR_ANO:
        ano = int(tp[:4]) if tp else 9999
        return next(c for ate, c in POR_ANO[k] if ano <= ate)
    for rx, c in REGRAS:
        if c and re.search(rx, k):
            return c
    return None
