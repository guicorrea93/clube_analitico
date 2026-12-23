"""Cadastro dos clubes estonianos (est-1).

Chave: o nome de exibição no painel, o título do artigo da Wikipédia (em inglês) sem a sigla (FC, JK, SK, KS, JS, PK,
KSK) e sem o ano ("Narva Trans", artigo JK Narva Trans; "Viljandi", artigo FC Viljandi (2011)). O "Flora (Tallinn)" (artigo
FC Flora) leva a cidade, porque há o Flora do Suriname (sur-1), como no irl-1. Ficam com a sigla os clubes em que ela é o nome ("Tallinna JK", "FCI Tallinn", "Pärnu JK", "FK Maardu"): sem ela, sobraria
só a cidade. "Levadia Tallinn" é o artigo FCI Levadia Tallinn e "Levadia II" o FCI Levadia U21 Tallinn. País: EST. Cidade: a
de hoje (a do artigo).

Identidade (Guilherme, 23/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 23/12/2026, em data/coleta/est-1/wikipedia/_redirecionamentos.json): o TVMV (1992), o Nikol
(1992/93 e 1993/94), o Tevalte-Marlekor (1995/96) e o Marlekor (1996/97) com o FC TVMK; o Tevalte (1993/94) e o
Lantana-Marlekor (1994/95) com o FC Lantana Tallinn; o Levadia Maardu (1999 a 2003) com o FCI Levadia Tallinn; o Maag Tartu
(2006) com o Tartu JK Merkuur; o Maag Tammeka com o Tartu JK Tammeka; o Levadia Pärnu (2002) com o Pärnu Linnameeskond; o
Lootus e o Alutaguse Lootus com o Kohtla-Järve FC Lootus; o Infonet com o FCI Tallinn; o Lokomotiv Jõhvi com o Jõhvi FC
Phoenix. Mapa à mão (pedido do Guilherme no escopo aprovado): de 2001 a 2003 o "FC Levadia Tallinn" (o antigo FC Maardu, time
B do Levadia Maardu) é o FCI Levadia U21 Tallinn ("Levadia II"), como os links da Wikipédia já dão ("FC Levadia II
Tallinn"); o ogol junta os dois num código só (OGOL_TEMPORADA). O Lelle SK de 1996/97 é o Pärnu JK Tervis (RSSSF, est97.html:
"Lelle SK is the new name for Tervis Pärnu"; o link da Wikipédia vai ao Pärnu JK Tervis) e o Lelle SK de 1997/98 a 1999 é o
antigo FC Lelle (RSSSF, est98.html: "Vall Tallinn ... sold its Master League place to FC Lelle (2nd level), who were then
renamed Lelle SK"; a Wikipédia liga ao Pärnu JK Tervis): fica no FC Lelle ("Lelle"). O "Tartu FC Merkuur" que a Wikipédia
liga em 1992/93, 1993/94, 2004 e 2005 é um clube fundado em 2013 (o artigo: "founded in 2013"): o Merkuur dessas temporadas é
o Tartu JK Merkuur.

Entreguerras (1921-1939/40): os clubes são outros, mesmo com o nome igual ao de um clube de depois de 1945 (escopo aprovado):
os clubes foram dissolvidos em 1940 e 1944. O ESS Kalev (link para o JK Tallinna Kalev), o SS Tervis Pärnu (link para o
Pärnu JK Tervis), o SS Kalju Nõmme (link para o Nõmme Kalju FC) e o SS Kalev Pärnu de 1939/40 (link para o Pärnu JK Tervis)
ficam com o nome da época (por_temporada). Os outros têm artigo só do clube antigo (SK Tallinna Sport, Tallinna JK, KS
Võitleja Narva, JS Estonia Tallinn, Tartu PK Olümpia, FC Meteor Tallinn) ou são links vermelhos (o nome do link: "VVS
Puhkekodu Tallinn", "SÜ Esta Tallinn", "Narva THK", "ÜENÜTO"). Os jogos de 1921 a 1928 vêm da Wikipédia em estoniano: o
clube pelo artigo em inglês do interlink (wikiet/_interlinks.json) ou, sem ele, pelo nome (PADROES).

Links vermelhos depois de 1992: o nome do link ("Kohtla-Järve Keemik", "FK Maardu", "Vall Tallinn"). O "Tartu Kalev"
(1992), o "SS EsDAG"/"Spordiselts EsDAG" (1992/93 e 1993/94) e o "FC DAG" (1994/95) são links vermelhos de nomes diferentes
e sem artigo em inglês: ficam juntos pelo artigo da Wikipédia em estoniano "Tartu FC DAG" ("Tartu DAG"), que conta que o
clube saiu do Tartu SS Kalev, jogou a Meistriliiga de 1992 a 1995 e se chamou EsDAG em 1992/93 e 1993/94 ("Kasvas välja
Tartu SS Kalevi jalgpallimeeskonnast ... Hooaegadel 1992/93 ja 1993/94 kandis nime Spordiselts EsDAG").

Nas fontes sem link: OGOL (código do ogol -> chave, com a temporada quando o ogol usa o mesmo código para dois clubes) e
PADROES (nome normalizado -> chave; a RSSSF escreve "Sport (Tallinn)", "Levadia Maardu", "Tallinna Flora").
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    # entreguerras (1921-1939/40)
    "Tallinna Sport": ["Tallinn", "EST"], "ESS Kalev Tallinn": ["Tallinn", "EST"], "Tallinna JK": ["Tallinn", "EST"],
    "Võitleja Narva": ["Narva", "EST"], "ASK Tartu": ["Tartu", "EST"], "Kalevipoeg Tallinn": ["Tallinn", "EST"],
    "SS Tervis Pärnu": ["Pärnu", "EST"], "SS Kalju Nõmme": ["Tallinn", "EST"], "Meteor Tallinn": ["Tallinn", "EST"],
    "Siirius Tallinn": ["Tallinn", "EST"], "Võitleja Tallinn": ["Tallinn", "EST"], "Merkur Tallinn": ["Tallinn", "EST"],
    "Estika Tallinn": ["Tallinn", "EST"], "Tartu JK": ["Tartu", "EST"], "Puhkekodu Tallinn": ["Tallinn", "EST"],
    "Narva THK": ["Narva", "EST"], "Estonia Tallinn": ["Tallinn", "EST"], "Tartu Olümpia": ["Tartu", "EST"],
    "Esta Tallinn": ["Tallinn", "EST"], "ÜENÜTO Tallinn": ["Tallinn", "EST"], "SS Kalev Pärnu": ["Pärnu", "EST"],
    # desde 1992
    "Flora (Tallinn)": ["Tallinn", "EST"], "Norma Tallinn": ["Tallinn", "EST"], "TVMK": ["Tallinn", "EST"],
    "Lantana Tallinn": ["Tallinn", "EST"], "Narva Trans": ["Narva", "EST"], "Sillamäe Kalev": ["Sillamäe", "EST"],
    "Tallinna Kalev": ["Tallinn", "EST"], "Eesti Põlevkivi Jõhvi": ["Jõhvi", "EST"],
    "Kohtla-Järve Keemik": ["Kohtla-Järve", "EST"], "FK Maardu": ["Maardu", "EST"], "Vigri Tallinn": ["Tallinn", "EST"],
    "Pärnu JK": ["Pärnu", "EST"], "Tallinna Dünamo": ["Tallinn", "EST"], "Tartu Merkuur": ["Tartu", "EST"],
    "Viljandi Tulevik": ["Viljandi", "EST"], "Tartu DAG": ["Tartu", "EST"],
    "Tallinna Sadam": ["Tallinn", "EST"], "Pärnu Tervis": ["Pärnu", "EST"], "Lelle": ["Lelle", "EST"],
    "Vall Tallinn": ["Tallinn", "EST"], "Levadia Tallinn": ["Tallinn", "EST"], "Levadia II": ["Tallinn", "EST"],
    "Kuressaare": ["Kuressaare", "EST"], "Valga": ["Valga", "EST"], "Warrior Valga": ["Valga", "EST"],
    "Kohtla-Järve Lootus": ["Kohtla-Järve", "EST"], "Pärnu Linnameeskond": ["Pärnu", "EST"],
    "Tartu Tammeka": ["Tartu", "EST"], "Ajax Lasnamäe": ["Tallinn", "EST"], "Pärnu Vaprus": ["Pärnu", "EST"],
    "Nõmme Kalju": ["Tallinn", "EST"], "Paide Linnameeskond": ["Paide", "EST"], "Viljandi": ["Viljandi", "EST"],
    "Kiviõli Irbis": ["Kiviõli", "EST"], "FCI Tallinn": ["Tallinn", "EST"], "Rakvere Tarvas": ["Rakvere", "EST"],
    "Jõhvi Phoenix": ["Jõhvi", "EST"], "Maardu Linnameeskond": ["Maardu", "EST"], "Tallinna Legion": ["Tallinn", "EST"],
    "Elva": ["Elva", "EST"], "Harju Laagri": ["Laagri", "EST"], "Nõmme United": ["Tallinn", "EST"],
    "Viimsi": ["Viimsi", "EST"],
}

# alvo do link da Wikipédia (como está nas tabelas e nas matrizes das temporadas) -> chave
LINKS = {
    # artigos (o alvo do link e o artigo depois do redirecionamento)
    "SK Tallinna Sport": "Tallinna Sport", "VS Sport Tallinn": "Tallinna Sport", "SK Sport Tallinn": "Tallinna Sport",
    "JK Tallinna Kalev": "Tallinna Kalev", "ESS Kalev Tallinn": "Tallinna Kalev", "JK Kalev Tallinn": "Tallinna Kalev",
    "ESS Kalev Tallin": "Tallinna Kalev",
    "Tallinna JK": "Tallinna JK", "Tallinna Jalgpalli Klubi": "Tallinna JK", "Tallinna Jalgpalliklubi": "Tallinna JK",
    "KS Võitleja Narva": "Võitleja Narva", "Pärnu JK Tervis": "Pärnu Tervis", "JK Tervis Pärnu": "Pärnu Tervis",
    "Lelle SK": "Pärnu Tervis", "Nõmme Kalju FC": "Nõmme Kalju", "Nõmme JK Kalju": "Nõmme Kalju",
    "FC Meteor Tallinn": "Meteor Tallinn", "Meteor Tallinn": "Meteor Tallinn", "JS Estonia Tallinn": "Estonia Tallinn",
    "Tartu PK Olümpia": "Tartu Olümpia", "PK Olümpia Tartu": "Tartu Olümpia",
    "FC Flora": "Flora (Tallinn)", "FC Flora Tallinn": "Flora (Tallinn)", "Tallinna FC Flora": "Flora (Tallinn)",
    "FC Norma Tallinn": "Norma Tallinn",
    "FC TVMK": "TVMK", "FC TVMK Tallinn": "TVMK", "FC Nikol Tallinn": "TVMK", "FC Lantana Tallinn": "Lantana Tallinn",
    "FC Tevalte Tallinn": "Lantana Tallinn", "JK Narva Trans": "Narva Trans", "JK Sillamäe Kalev": "Sillamäe Kalev",
    "JK Eesti Põlevkivi Jõhvi": "Eesti Põlevkivi Jõhvi", "KSK Vigri Tallinn": "Vigri Tallinn", "Pärnu JK": "Pärnu JK",
    "Pärnu Jalgpalliklubi": "Pärnu JK", "Tallinna JK Dünamo": "Tallinna Dünamo", "FC Dünamo Tallinn": "Tallinna Dünamo",
    "JK Dünamo Tallinn": "Tallinna Dünamo", "Tartu JK Merkuur": "Tartu Merkuur", "FC Merkuur Tartu": "Tartu Merkuur",
    "JK Maag Tartu": "Tartu Merkuur", "Tartu FC Merkuur": "Tartu Merkuur",
    "Viljandi JK Tulevik": "Viljandi Tulevik", "JK Viljandi Tulevik": "Viljandi Tulevik",
    "JK Tallinna Sadam": "Tallinna Sadam", "FC Lelle": "Lelle", "FCI Levadia Tallinn": "Levadia Tallinn",
    "FC Levadia Maardu": "Levadia Tallinn", "FC Levadia Tallinn": "Levadia Tallinn", "Tallina FC Levadia": "Levadia Tallinn",
    "FCI Levadia U21 Tallinn": "Levadia II", "FC Levadia II Tallinn": "Levadia II", "FC Kuressaare": "Kuressaare",
    "FC Valga": "Valga", "FC Warrior Valga": "Warrior Valga", "FC Valga Warrior": "Warrior Valga",
    "Kohtla-Järve FC Lootus": "Kohtla-Järve Lootus", "FC Lootus Kohtla-Järve": "Kohtla-Järve Lootus",
    "Alutaguse Lootus": "Kohtla-Järve Lootus", "Pärnu Linnameeskond": "Pärnu Linnameeskond",
    "FC Levadia Pärnu": "Pärnu Linnameeskond", "Tartu JK Tammeka": "Tartu Tammeka", "JK Tammeka Tartu": "Tartu Tammeka",
    "JK Maag Tammeka Tartu": "Tartu Tammeka", "FC Ajax Lasnamäe": "Ajax Lasnamäe", "Lasnamäe FC Ajax": "Ajax Lasnamäe",
    "Pärnu JK Vaprus": "Pärnu Vaprus", "FC Pärnu Vaprus": "Pärnu Vaprus", "JK Vaprus Pärnu": "Pärnu Vaprus",
    "Paide Linnameeskond": "Paide Linnameeskond", "FC Viljandi (2011)": "Viljandi", "FC Kiviõli Irbis": "Kiviõli Irbis",
    "SK Kiviõli Tamme Auto": "Kiviõli Irbis", "FCI Tallinn": "FCI Tallinn", "FC Infonet": "FCI Tallinn",
    "Tallinna FC Infonet": "FCI Tallinn", "Rakvere JK Tarvas": "Rakvere Tarvas", "Jõhvi FC Phoenix": "Jõhvi Phoenix",
    "Jõhvi FC Lokomotiv": "Jõhvi Phoenix", "Maardu Linnameeskond": "Maardu Linnameeskond",
    "Tallinna JK Legion": "Tallinna Legion", "FC Elva": "Elva", "Harju JK Laagri": "Harju Laagri",
    "FC Nõmme United": "Nõmme United", "Viimsi JK": "Viimsi",
    # links vermelhos: o nome do link
    "ASK Tartu": "ASK Tartu", "Kalevipoeg Tallinn": "Kalevipoeg Tallinn", "Sirius Tallinn": "Siirius Tallinn",
    "Võitleja Tallinn": "Võitleja Tallinn", "Merkur Tallinn": "Merkur Tallinn", "VK Merkur Tallinn": "Merkur Tallinn",
    "SK Estika Tallinn": "Estika Tallinn", "Tartu Jalgpalliklubi": "Tartu JK", "VVS Puhkekodu Tallinn": "Puhkekodu Tallinn",
    "Narva THK": "Narva THK", "SÜ Esta Tallinn": "Esta Tallinn",
    "Üle Eestilise Noorte Ühenduse Tallinna Osakond": "ÜENÜTO Tallinn",
    "Tartu Kalev (football club)": "Tartu DAG", "JHK Kohtla-Järve Keemik": "Kohtla-Järve Keemik",
    "JK Kohtla-Järve Keemik": "Kohtla-Järve Keemik", "FK Maardu": "FK Maardu", "SS EsDAG": "Tartu DAG",
    "Spordiselts EsDAG": "Tartu DAG", "FC DAG": "Tartu DAG", "JK Vall Tallinn": "Vall Tallinn",
    # Wikipédia em estoniano (1921-1928): o artigo dela, quando não tem artigo em inglês pelo interlink
    "Tallinna VS Sport": "Tallinna Sport", "Tallinna ESS Kalev": "Tallinna Kalev", "Narva KS Võitleja": "Võitleja Narva",
    "Tartu ASK": "ASK Tartu", "Tallinna SK Kalevipoeg": "Kalevipoeg Tallinn", "Pärnu SS Tervis": "Pärnu Tervis",
    "Nõmme SS Kalju": "Nõmme Kalju", "Tallinna SK Meteor": "Meteor Tallinn", "Tallinna SK Siirius": "Siirius Tallinn",
    "Tallinna SR Võitleja": "Võitleja Tallinn", "Tallinna VK Merkur": "Merkur Tallinn",
}

# código do ogol -> chave (desde 1999); o ogol usa o mesmo código para dois clubes em alguns casos: OGOL_TEMPORADA. O
# Levadia principal (o Levadia Maardu até 2003) é o 1894 e o time B de 2001 a 2003 (o "FC Levadia Tallinn") o 59029
OGOL: dict[str, str] = {
    "fc-flora": "Flora (Tallinn)", "1892": "Narva Trans", "1893": "Viljandi Tulevik", "1894": "Levadia Tallinn",
    "1896": "Kuressaare", "1057": "TVMK", "9316": "Lantana Tallinn", "375122": "Lelle", "375123": "Eesti Põlevkivi Jõhvi",
    "33155": "Kohtla-Järve Lootus", "59029": "Levadia II", "375121": "Pärnu Linnameeskond", "100097": "Pärnu Linnameeskond",
    "41676": "Tartu Merkuur", "41675": "Tartu Tammeka", "35497": "Tallinna Dünamo", "30939": "Ajax Lasnamäe",
    "10430": "Pärnu Vaprus", "12442": "Nõmme Kalju", "12443": "Sillamäe Kalev", "12444": "Tallinna Kalev",
    "22742": "Paide Linnameeskond", "70028": "Viljandi", "67442": "FCI Tallinn", "52094": "Jõhvi Phoenix",
    "105171": "Rakvere Tarvas", "105725": "Maardu Linnameeskond", "231688": "Tallinna Legion", "227326": "Harju Laagri",
    "51993": "Nõmme United",
}
# código do ogol com dois clubes: código -> [(último ano, chave)], na ordem dos anos. O ogol junta o FC Valga (até 2005) e o
# FC Warrior Valga (2006), artigos diferentes na Wikipédia
OGOL_TEMPORADA: dict[str, list[tuple[int, str]]] = {
    "1895": [(2005, "Valga"), (9999, "Warrior Valga")],
}

# nome normalizado (o da RSSSF: "sport (tallinn)", "levadia maardu", "tallinna flora") -> chave, para a RSSSF e o ogol sem
# código
PADROES: list[tuple[str, str]] = [
    (r"^(tallinna )?(fc )?flora( tallinn)?$", "Flora (Tallinn)"),
    (r"^(fc )?norma( tallinn)?$", "Norma Tallinn"),
    (r"^(fc )?(tvmk|tvmv|yvmv|nikol)( tallinn)?$|^tallinna? vmk$|^vmk$|^(fc )?tevalte/marlekor$|^(fc )?marlekor( tallinn)?$"
     r"|^nikol/marlekor( tallinn)?$", "TVMK"),
    (r"^(fc )?lantana( tallinn)?$|^(fc )?lantana/marlekor( tallinn)?$|^(fc )?tevalte( tallinn)?$", "Lantana Tallinn"),
    (r"^((jk |narva jk )?trans( narva)?|narva trans)$", "Narva Trans"),
    (r"^(jk )?kalev sillamae$|^sillamae kalev$|^kalev s$", "Sillamäe Kalev"),
    (r"^(jk )?tallinna kalev$|^kalev tallinn$", "Tallinna Kalev"),
    (r"^kalev t$|^kalev tartu$|^tartu kalev$|^(es)?dag( tartu)?$|^tartu dag$", "Tartu DAG"),
    (r"^(eesti polevkivi|ep)( johvi)?$|^johvi( ep)?$", "Eesti Põlevkivi Jõhvi"),
    (r"^keemik( kohtla jarve)?$|^kohtla jarve keemik$", "Kohtla-Järve Keemik"),
    (r"^fk maardu$", "FK Maardu"),
    (r"^vigri( tallinn)?$", "Vigri Tallinn"),
    (r"^parnu jk$|^jk/kalev( parnu)?$", "Pärnu JK"),
    (r"^(jk |fc )?dunamo( tallinn)?$|^tallinna dunamo$", "Tallinna Dünamo"),
    (r"^(jk )?merkuur( tartu)?$|^(jk )?maag( tartu)?$|^tartu merkuur$", "Tartu Merkuur"),
    (r"^(jk )?(viljandi )?tulevik( viljandi)?$|^viljandi jk$", "Viljandi Tulevik"),
    (r"^(jk )?tallinna sadam$|^tallina sadam$|^sadam$", "Tallinna Sadam"),
    (r"^(jk )?tervis( parnu)?$|^parnu tervis$", "Pärnu Tervis"),
    (r"^(jk )?vall( tallinn)?$", "Vall Tallinn"),
    (r"^(fc )?levadia( maardu)?$|^maardu levadia$|^(tallinna )?(fci? )?levadia tallinn$|^tallinna (fci )?levadia$"
     r"|^fci levadia$", "Levadia Tallinn"),
    (r"^levadia ii( tallinn)?$", "Levadia II"),
    (r"^(fc )?kuressaare$", "Kuressaare"),
    (r"^(fc )?valga$", "Valga"),
    (r"^(fc )?(warrior valga|valga warrior|warrior)$", "Warrior Valga"),
    (r"^(fc )?lootus( kohtla jarve| k jarve| alutaguse)?$|^alutaguse lootus$|^lootus alutaguse$|^kohtla jarve lootus$",
     "Kohtla-Järve Lootus"),
    (r"^(fc )?levadia parnu$|^parnu linnameeskond$|^parnu$", "Pärnu Linnameeskond"),
    (r"^(jk )?(maag )?tammeka( tartu)?$|^tartu (jk )?tammeka$", "Tartu Tammeka"),
    (r"^(fc )?ajax( lasnamae)?$|^lasnamae ajax$", "Ajax Lasnamäe"),
    (r"^(jk )?vaprus( parnu)?$|^parnu vaprus$", "Pärnu Vaprus"),
    (r"^(jk )?kalju( nomme)?$|^nomme kalju( fc)?$", "Nõmme Kalju"),
    (r"^paide( linnameeskond| lm)?$|^lm paide$", "Paide Linnameeskond"),
    (r"^(fc )?viljandi$", "Viljandi"),
    (r"^(fc )?(kivioli )?(irbis|tamme auto)( kivioli)?$|^kivioli irbis$", "Kiviõli Irbis"),
    (r"^(tallinna )?(fc )?infonet( tallinn)?$|^fci tallinn$", "FCI Tallinn"),
    (r"^(rakvere )?tarvas( rakvere)?$|^rakvere tarvas$", "Rakvere Tarvas"),
    (r"^(johvi )?(lokomotiv|phoenix)( johvi)?$|^johvi phoenix$", "Jõhvi Phoenix"),
    (r"^maardu( linnameeskond| fc starbunker)?$", "Maardu Linnameeskond"),
    (r"^(tallinna )?(tjk )?legion$", "Tallinna Legion"),
    (r"^elva$", "Elva"),
    (r"^harju( jk)?( laagri)?$", "Harju Laagri"),
    (r"^nomme united$", "Nõmme United"),
    (r"^viimsi$", "Viimsi"),
    # entreguerras (RSSSF, esthist.html: "Sport (Tallinn)"; o nome antes do parêntese)
    (r"^(vs |sk )?sport( tallinn)?$|^tallinna sport$", "Tallinna Sport"),
    (r"^tjk( tallinn)?$|^tallinna jk$|^tallinn jk$", "Tallinna JK"),
    (r"^voitleja( narva)?$|^narva voitleja$|^voitlea narva$|^narva voitlea$", "Võitleja Narva"),
    (r"^ask( tartu)?$", "ASK Tartu"),
    (r"^kalevipoeg( tallinn)?$", "Kalevipoeg Tallinn"),
    (r"^kalju( kilingi nomme)?$", "SS Kalju Nõmme"),
    (r"^meteor( tallinn)?$", "Meteor Tallinn"),
    (r"^siriu?s( tallinn)?$|^siirius( tallinn)?$", "Siirius Tallinn"),
    (r"^voitleja tallinn$|^ts voitlea$", "Võitleja Tallinn"),
    (r"^merkur( tallinn)?$", "Merkur Tallinn"),
    (r"^estika( tallinn)?$", "Estika Tallinn"),
    (r"^tjk tartu$|^tartu jk$", "Tartu JK"),
    (r"^puhkekodu( tallinn)?$", "Puhkekodu Tallinn"),
    (r"^n[th]+k( narva)?$|^narva thk$", "Narva THK"),
    (r"^estonia( tallinn)?$", "Estonia Tallinn"),
    (r"^olumpia( tartu| tarti)?$|^tartu olumpia$", "Tartu Olümpia"),
    (r"^esta( tallinn)?$", "Esta Tallinn"),
    (r"^uenuto( tallinn)?$", "ÜENÜTO Tallinn"),
    (r"^(ss )?kalev parnu$", "SS Kalev Pärnu"),
]

FAMILIAS: list[list[str]] = []

# clube de depois de 1945 cujo link (ou nome) vale para outro clube no entreguerras (escopo aprovado: são clubes diferentes)
ENTREGUERRAS = {"Tallinna Kalev": "ESS Kalev Tallinn", "Pärnu Tervis": "SS Tervis Pärnu", "Nõmme Kalju": "SS Kalju Nõmme"}


def por_temporada(c: str | None, t: str | None) -> str | None:
    """O mesmo link (ou nome) em épocas diferentes: no entreguerras, o ESS Kalev, o SS Tervis e o SS Kalju (os clubes de
    hoje são outros); os Lelle SK (1996/97: o Tervis renomeado; 1997/98 a 1999: o antigo FC Lelle, pela RSSSF)."""
    if not c or not t:
        return c
    a = int(t[:4])
    if a < 1945:
        return ENTREGUERRAS.get(c, c)
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ.]", "", s or "")
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9/]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_INDICE.update({_normal(a): c for a, c in LINKS.items() if _normal(a) not in _INDICE})
_PADROES = [(re.compile(p), c) for p, c in PADROES]


def _lelle(c: str | None, nome: str | None, t: str | None) -> str | None:
    """O "Lelle SK" de 1997/98 a 1999 é o antigo FC Lelle (RSSSF, est98.html), não o Tervis renomeado de 1996/97."""
    if c == "Pärnu Tervis" and t and t[:4] in ("1997", "1998", "1999") and "lelle" in _normal(nome or ""):
        return "Lelle"
    return c


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip().split("#")[0].strip()
    c = LINKS.get(a, LINKS.get(a.replace("_", " "), a if a in CLUBES else None))
    if c == "Pärnu Tervis" and "lelle" in _normal(a):
        c = _lelle(c, a, temporada)
    if c == "Pärnu Tervis" and temporada and int(temporada[:4]) < 1945 and "kalev" in _normal(nome or ""):
        return "SS Kalev Pärnu"   # (1939/40: o Kalev Pärnu com o link do Tervis)
    return por_temporada(c, temporada)


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(re.sub(r"\s*\((.*?)\)\s*$", r" \1", nome or ""))
    c = None
    for x in (n, re.sub(r"^(?:fc|jk|sk|fk|ss|vs|ks|js|pk)\s+", "", n)):
        c = c or next((y for pp, y in _PADROES if pp.search(x)), None)
        c = c or _INDICE.get(x)
    c = _lelle(c, nome, temporada) if c else None
    if c == "Levadia Tallinn" and temporada and temporada[:4] in ("2001", "2002", "2003") and "maardu" not in n:
        c = "Levadia II"   # (de 2001 a 2003, o "Levadia Tallinn" é o time B; o principal é o "Levadia Maardu")
    if c is None and "lelle" in n and temporada:   # ("Lelle SK", "Lelle")
        c = "Pärnu Tervis" if temporada[:4] == "1996" else "Lelle"
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    cod = str(codigo)
    if cod in OGOL_TEMPORADA and temporada:
        return next(c for ate, c in OGOL_TEMPORADA[cod] if int(temporada[:4]) <= ate)
    return por_temporada(OGOL.get(cod), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
