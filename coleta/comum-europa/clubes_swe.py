"""Cadastro dos clubes suecos (swe-1).

Chave: o nome de exibição no painel ("AIK", "Djurgårdens IF", "IFK Göteborg", "Malmö FF"), o nome sueco de hoje, sem o
"Fotboll" dos artigos da Wikipédia. Grafias da época (Hälsingborgs IF até 1970) ficam em nomes_fonte.

Identidade (16/12/2026): pelo alvo do link da Wikipédia (em inglês nas tabelas da Allsvenskan, em sueco na copa de
1896-1925), seguindo os mesmos artigos nas duas: "AIK Fotboll" = AIK, "Hammarby IF Fotboll" / "Hammarby Fotboll" =
Hammarby IF, "Eskilstuna City FK" = IK City, "Kalmar IS" (1919-1923, link ao artigo do Kalmar FF) e "IF Gothia" (1917; o
nome do Kalmar FF de 1912 a 1918, D-95 a) = Kalmar FF. Na copa, as grafias do mesmo clube em anos diferentes ficam juntas
(Köping IS / Köpings IS, Verdandi VoIF / VOIF, Johanneshof IF / Johanneshofs IF / IK, IF Drott). O segundo time do
Örgryte, que jogou as finais de 1897 e 1901, é "Örgryte IS 2". Clubes de nome parecido e artigo diferente ficam separados
(Söderhamns IF, IK e SK; IK, IF e IS Göta; Enighet e GAK Enighet; Krokslätts IF e IK; IF Swithiod, de Estocolmo, e IF
Svithiod, de Helsingborg; IK Sleipner, de Norrköping, e IF Sleipner, de Estocolmo: 24/12/2026, SWE1-009).

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave), para o ogol, a RSSSF, a ESPN e
o football-data.
"""
from __future__ import annotations

import re
import unicodedata

E, G = "Estocolmo", "Gotemburgo"
CLUBES: dict[str, list] = {
    # Allsvenskan
    "AFC Eskilstuna": ["Eskilstuna", "SWE"], "AIK": [E, "SWE"], "Assyriska FF": ["Södertälje", "SWE"],
    "BK Derby": ["Linköping", "SWE"], "BK Häcken": [G, "SWE"], "Billingsfors IK": ["Billingsfors", "SWE"],
    "Brynäs IF": ["Gävle", "SWE"], "Dalkurd FF": ["Borlänge", "SWE"], "Degerfors IF": ["Degerfors", "SWE"],
    "Djurgårdens IF": [E, "SWE"], "Enköpings SK": ["Enköping", "SWE"], "Falkenbergs FF": ["Falkenberg", "SWE"],
    "GAIS": [G, "SWE"], "GIF Sundsvall": ["Sundsvall", "SWE"], "Gefle IF": ["Gävle", "SWE"], "Gårda BK": [G, "SWE"],
    "Hallstahammars SK": ["Hallstahammar", "SWE"], "Halmstads BK": ["Halmstad", "SWE"], "Hammarby IF": [E, "SWE"],
    "Helsingborgs IF": ["Helsingborg", "SWE"], "Högadals IS": ["Karlshamn", "SWE"], "IF Brommapojkarna": [E, "SWE"],
    "IF Elfsborg": ["Borås", "SWE"], "IF Saab": ["Linköping", "SWE"], "IFK Eskilstuna": ["Eskilstuna", "SWE"],
    "IFK Göteborg": [G, "SWE"], "IFK Holmsund": ["Holmsund", "SWE"], "IFK Luleå": ["Luleå", "SWE"],
    "IFK Malmö": ["Malmö", "SWE"], "IFK Norrköping": ["Norrköping", "SWE"], "IFK Sundsvall": ["Sundsvall", "SWE"],
    "IFK Uddevalla": ["Uddevalla", "SWE"], "IFK Värnamo": ["Värnamo", "SWE"], "IK Brage": ["Borlänge", "SWE"],
    "IK City": ["Eskilstuna", "SWE"], "IK Oddevold": ["Uddevalla", "SWE"], "IK Sirius": ["Uppsala", "SWE"],
    "IK Sleipner": ["Norrköping", "SWE"], "IS Halmia": ["Halmstad", "SWE"], "Jönköpings Södra IF": ["Jönköping", "SWE"],
    "Kalmar FF": ["Kalmar", "SWE"], "Kiruna FF": ["Kiruna", "SWE"], "Landskrona BoIS": ["Landskrona", "SWE"],
    "Ljungskile SK": ["Ljungskile", "SWE"], "Ludvika FfI": ["Ludvika", "SWE"], "Malmö FF": ["Malmö", "SWE"],
    "Mjällby AIF": ["Sölvesborg", "SWE"], "Motala AIF": ["Motala", "SWE"], "Norrby IF": ["Borås", "SWE"],
    "Redbergslids IK": [G, "SWE"], "Reymersholms IK": [E, "SWE"], "Råå IF": ["Helsingborg", "SWE"],
    "Sandvikens AIK": ["Sandviken", "SWE"], "Sandvikens IF": ["Sandviken", "SWE"], "Stattena IF": ["Helsingborg", "SWE"],
    "Syrianska FC": ["Södertälje", "SWE"], "Trelleborgs FF": ["Trelleborg", "SWE"], "Umeå FC": ["Umeå", "SWE"],
    "Varbergs BoIS": ["Varberg", "SWE"], "Västerås IK": ["Västerås", "SWE"], "Västerås SK": ["Västerås", "SWE"],
    "Västra Frölunda IF": [G, "SWE"], "Westermalms IF": [E, "SWE"], "Åtvidabergs FF": ["Åtvidaberg", "SWE"],
    "Örebro SK": ["Örebro", "SWE"], "Örgryte IS": [G, "SWE"], "Östers IF": ["Växjö", "SWE"],
    "Östersunds FK": ["Östersund", "SWE"],
    # só a copa (1896-1925); a cidade pelos jogos em casa, quando a página traz
    "Arvika IS": ["Arvika", "SWE"], "Avesta IF": ["Avesta", "SWE"], "B 1909 Gävle": ["Gävle", "SWE"],
    "Boxholms IF": ["Boxholm", "SWE"], "Domnarvets IF": ["Borlänge", "SWE"], "Enighet": [G, "SWE"],
    "Eriksdals IF": [E, "SWE"], "Fässbergs IF": ["Mölndal", "SWE"], "GAK Enighet": [G, "SWE"], "GF Idrott": ["Landskrona", "SWE"],
    "GUIF": ["Eskilstuna", "SWE"], "Gefle IK": ["Gävle", "SWE"], "Gävle SGF": ["Gävle", "SWE"], "Göteborgs FF": [G, "SWE"],
    "Göteborgs IF": [G, "SWE"], "Hudiksvalls IF": ["Hudiksvall", "SWE"], "Husqvarna IF": ["Huskvarna", "SWE"],
    "IF Drott": [E, "SWE"], "IF Ellnar": [None, "SWE"], "IF Göta": ["Karlstad", "SWE"],
    "IF Heimdal": ["Uppsala", "SWE"], "IF Heimer": ["Lidköping", "SWE"], "IF Linnéa": [E, "SWE"], "IF Nord": [None, "SWE"],
    "IF Norden": ["Sala", "SWE"], "IF Olympia": [E, "SWE"], "IF Svea": ["Eskilstuna", "SWE"], "IF Swithiod": [E, "SWE"],
    "IF Verdandi": ["Eskilstuna", "SWE"], "IF Vesta": ["Uppsala", "SWE"], "IF Vikingen": [None, "SWE"],
    "IFK Arboga": ["Arboga", "SWE"], "IFK Boden": ["Boden", "SWE"], "IFK Falun": ["Falun", "SWE"], "IFK Gävle": ["Gävle", "SWE"],
    "IFK Halmstad": ["Halmstad", "SWE"], "IFK Helsingborg": ["Helsingborg", "SWE"], "IFK Hudiksvall": ["Hudiksvall", "SWE"],
    "IFK Hässleholm": ["Hässleholm", "SWE"], "IFK Kalmar": ["Kalmar", "SWE"], "IFK Karlstad": ["Karlstad", "SWE"],
    "IFK Kristianstad": ["Kristianstad", "SWE"], "IFK Köping": ["Köping", "SWE"], "IFK Sala": ["Sala", "SWE"],
    "IFK Stockholm": [E, "SWE"], "IFK Uppsala": ["Uppsala", "SWE"], "IFK Vänersborg": ["Vänersborg", "SWE"],
    "IFK Västerås": ["Västerås", "SWE"], "IFK Åmål": ["Åmål", "SWE"], "IFK Örebro": ["Örebro", "SWE"],
    "IK Amatören": [None, "SWE"], "IK Göta": [E, "SWE"], "IK Vikingen": [G, "SWE"], "IK Virgo": [G, "SWE"], "IK Wega": [G, "SWE"],
    "IS Göta": ["Helsingborg", "SWE"], "Idrottens Vänner": [G, "SWE"], "Jannelunds SK": [None, "SWE"], "Johanneshofs IF": [E, "SWE"],
    "Jonsereds IF": ["Partille", "SWE"], "Järva IS": [E, "SWE"], "Jönköpings AIF": ["Jönköping", "SWE"],
    "Jönköpings IS": ["Jönköping", "SWE"], "Karlskrona AIF": ["Karlskrona", "SWE"], "Karlstads BK": ["Karlstad", "SWE"],
    "Katrineholms AIK": ["Katrineholm", "SWE"], "Klara SK": [E, "SWE"], "Krokslätts IF": ["Mölndal", "SWE"],
    "Krokslätts IK": ["Mölndal", "SWE"], "Köpings IS": ["Köping", "SWE"], "Lidingö IF": ["Lidingö", "SWE"],
    "Majornas IK": [G, "SWE"], "Malmö BK": ["Malmö", "SWE"], "Malmö BOIS": ["Malmö", "SWE"],
    "Malmö Läroverks IF": ["Malmö", "SWE"], "Mariebergs IK": [E, "SWE"], "Norrköpings GK": ["Norrköping", "SWE"],
    "Norrmalms SK": [E, "SWE"], "Rantens IF": [None, "SWE"], "Råsunda IS": ["Solna", "SWE"], "Skara IF": ["Skara", "SWE"],
    "Skutskärs IF": ["Skutskär", "SWE"], "Stockholms BK": [E, "SWE"], "Stockholms IK": [E, "SWE"], "Strands IF": ["Hudiksvall", "SWE"],
    "Sundbybergs IK": ["Sundbyberg", "SWE"], "Söderhamns IF": ["Söderhamn", "SWE"], "Söderhamns IK": ["Söderhamn", "SWE"],
    "Söderhamns SK": ["Söderhamn", "SWE"], "Södermalms IK": [E, "SWE"], "Tranebergs IF": [E, "SWE"],
    "Tunafors SK": ["Eskilstuna", "SWE"], "Uddevalla IS": ["Uddevalla", "SWE"], "Uppsala Studenters IF": ["Uppsala", "SWE"],
    "Upsala IF": ["Uppsala", "SWE"], "Verdandi VoIF": ["Eskilstuna", "SWE"], "Vikingarnas FK": [E, "SWE"],
    "Vänersborgs IF": ["Vänersborg", "SWE"], "Värtans IK": [E, "SWE"], "Väsby FK": ["Skånes Väsby", "SWE"],
    "Örgryte IS 2": [G, "SWE"], "Östermalms IF": [E, "SWE"],
    # 24/12/2026: o IF Svithiod de Helsingborg (Väsby FK 10-2, 04/06/1905) não é o IF Swithiod de Estocolmo: a página de
    # 1905 dá "[[IF Svithiod]] ([[Helsingborg]])" e os dois jogam a mesma rodada (D-95 b, SWE1-009); o IF Sleipner de
    # Estocolmo (Norrmalms SK 3-0, 28/07/1904, em Estocolmo; artigo sv "IF Sleipner": clube de Estocolmo, de 1897, "förväxlas
    # med IK Sleipner") não é o IK Sleipner de Norrköping
    "IF Svithiod": ["Helsingborg", "SWE"], "IF Sleipner": [E, "SWE"],
}

# alvo do link da Wikipédia (en ou sv) -> chave, quando o alvo não é a própria chave
LINKS = {
    "AIK Fotboll": "AIK", "Brynäs IF FK": "Brynäs IF", "Brynäs IF Fotboll": "Brynäs IF", "B 1909 (Gävle)": "B 1909 Gävle",
    "Djurgårdens IF Fotboll": "Djurgårdens IF", "Eskilstuna City FK": "IK City", "Gefle IF Fotboll": "Gefle IF",
    "Hammarby IF Fotboll": "Hammarby IF", "Hammarby Fotboll": "Hammarby IF", "IF Drott (Stockholm)": "IF Drott",
    "IF Gothia": "Kalmar FF", "IFK Malmö Fotboll": "IFK Malmö", "IFK Uppsala (fotboll)": "IFK Uppsala",
    "IK Sirius FK": "IK Sirius", "IK Sirius Fotboll": "IK Sirius", "Johanneshof IF": "Johanneshofs IF",
    "Johanneshofs IK": "Johanneshofs IF", "Köping IS": "Köpings IS", "Landskrona BOIS": "Landskrona BoIS",
    "Norrköpings GK (fotboll)": "Norrköpings GK", "Redbergslids IK Fotboll": "Redbergslids IK",
    "Sandvikens AIK FK": "Sandvikens AIK", "Sandvikens AIK Fotboll": "Sandvikens AIK", "Verdandi VOIF": "Verdandi VoIF",
    "Västerås IK Fotboll": "Västerås IK", "Västerås SK Fotboll": "Västerås SK",
}

# código do clube no ogol -> chave (todos os da Allsvenskan desde 1939/40)
OGOL: dict[str, str] = {
    "87042": "AFC Eskilstuna", "1101": "AIK", "4142": "Assyriska FF", "89686": "BK Derby", "5009": "BK Häcken",
    "385815": "Billingsfors IK", "88160": "Brynäs IF", "36558": "Dalkurd FF", "8657": "Degerfors IF",
    "djurgarden": "Djurgårdens IF", "2134": "IF Elfsborg", "2138": "Enköpings SK", "8654": "Falkenbergs FF", "7698": "GAIS",
    "2136": "GIF Sundsvall", "271399": "Gårda BK", "5275": "Gefle IF", "2133": "Halmstads BK", "2128": "Hammarby IF",
    "2130": "Helsingborgs IF", "396481": "Högadals IS", "8603": "IF Brommapojkarna", "88879": "IF Saab",
    "11333": "IFK Eskilstuna", "2131": "IFK Göteborg", "236753": "IFK Holmsund", "58507": "IFK Luleå", "9350": "IFK Malmö",
    "5214": "IFK Norrköping", "42692": "IFK Sundsvall", "7748": "IFK Värnamo", "10783": "IK Brage", "63257": "IS Halmia",
    "8656": "Jönköpings Södra IF", "4334": "Kalmar FF", "2135": "Landskrona BoIS", "8658": "Ljungskile SK",
    "61102": "Ludvika FfI", "malmo": "Malmö FF", "8431": "Mjällby AIF", "28753": "Motala AIF", "25406": "Norrby IF",
    "27985": "IK Oddevold", "42983": "Östersunds FK", "67162": "Reymersholms IK", "88161": "Råå IF",
    "242278": "Sandvikens AIK", "11334": "Sandvikens IF", "8655": "IK Sirius", "11335": "IK Sleipner", "26038": "Syrianska FC",
    "4335": "Trelleborgs FF", "8975": "Umeå FC", "65496": "Varbergs BoIS", "5011": "Västra Frölunda IF",
    "13319": "Västerås SK", "7835": "Åtvidabergs FF", "2132": "Örebro SK", "2129": "Örgryte IS", "2137": "Östers IF",
}
# nome normalizado (sem acento, minúsculas) -> chave, para o ogol, a RSSSF, a ESPN e o football-data. Os mais
# específicos primeiro
PADROES: list[tuple[str, str]] = [
    (r"^orgryte is 2$|^orgryte is \(lag 2\)", "Örgryte IS 2"), (r"^orgryte", "Örgryte IS"),
    (r"^(aik|aik solna|aik stockholm)$", "AIK"), (r"^djurgarden", "Djurgårdens IF"), (r"^hammarby", "Hammarby IF"),
    (r"^(ifk )?goteborg$|^ifk gothenburg", "IFK Göteborg"), (r"^malmo ff$|^malmo$", "Malmö FF"), (r"^ifk malmo", "IFK Malmö"),
    (r"^h[ae]lsingborg", "Helsingborgs IF"), (r"^(if )?elfsborg", "IF Elfsborg"), (r"^(ifk )?norrkoping", "IFK Norrköping"),
    (r"^(bk )?hacken", "BK Häcken"), (r"^halmstad", "Halmstads BK"), (r"^kalmar", "Kalmar FF"), (r"^orebro", "Örebro SK"),
    (r"^degerfors", "Degerfors IF"), (r"^mjallby", "Mjällby AIF"), (r"^(ik )?sirius", "IK Sirius"), (r"^atvidaberg", "Åtvidabergs FF"),
    (r"^landskrona", "Landskrona BoIS"), (r"^trelleborg", "Trelleborgs FF"), (r"^gefle", "Gefle IF"),
    (r"^(gif )?sundsvall$|^gif sundsvall", "GIF Sundsvall"), (r"^ifk sundsvall", "IFK Sundsvall"), (r"^(ik )?brage", "IK Brage"),
    (r"^vastra frolunda", "Västra Frölunda IF"), (r"^jonkopings? sodra|^jonkopings$|^j-sodra", "Jönköpings Södra IF"),
    (r"^(if )?brommapojkarna", "IF Brommapojkarna"), (r"^ostersund", "Östersunds FK"), (r"^osters", "Östers IF"),
    (r"^falkenberg", "Falkenbergs FF"), (r"^varberg", "Varbergs BoIS"), (r"^(ifk )?varnamo", "IFK Värnamo"),
    (r"^dalkurd", "Dalkurd FF"), (r"^(afc )?eskilstuna$|^afc", "AFC Eskilstuna"), (r"^ifk eskilstuna", "IFK Eskilstuna"),
    (r"^syrianska", "Syrianska FC"), (r"^assyriska", "Assyriska FF"), (r"^gais$", "GAIS"), (r"^(ik )?oddevold", "IK Oddevold"),
    (r"^ljungskile|^panos ljungskile", "Ljungskile SK"), (r"^umea", "Umeå FC"), (r"^enkoping", "Enköpings SK"),
    (r"^vasteras sk", "Västerås SK"), (r"^vasteras ik", "Västerås IK"), (r"^sandvikens aik", "Sandvikens AIK"),
    (r"^sandvikens if|^sandviken$", "Sandvikens IF"), (r"^(ik )?sleipner", "IK Sleipner"), (r"^(is )?halmia", "IS Halmia"),
    (r"^brynas", "Brynäs IF"), (r"^(bk )?derby", "BK Derby"), (r"^garda", "Gårda BK"), (r"^ifk lulea", "IFK Luleå"),
    (r"^ifk holmsund", "IFK Holmsund"), (r"^(if )?saab", "IF Saab"), (r"^hogadal", "Högadals IS"), (r"^raa", "Råå IF"),
    (r"^ludvika", "Ludvika FfI"), (r"^billingsfors", "Billingsfors IK"), (r"^norrby", "Norrby IF"), (r"^motala", "Motala AIF"),
    (r"^reymersholm", "Reymersholms IK"), (r"^redbergslid", "Redbergslids IK"), (r"^stattena", "Stattena IF"),
    (r"^hallstahammar", "Hallstahammars SK"), (r"^(ifk )?uddevalla", "IFK Uddevalla"), (r"^(ik )?city$|^eskilstuna city", "IK City"),
    (r"^westermalm", "Westermalms IF"), (r"^kiruna", "Kiruna FF"),
    # grafias da lista de campeões da RSSSF (copa)
    (r"^goteborgs? if$", "Göteborgs IF"), (r"^goteborgs? ff$", "Göteborgs FF"), (r"^fassberg", "Fässbergs IF"),
]
FAMILIAS: list[list[str]] = []


def _normal(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9()]", " ", unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_PADROES = [(re.compile(p), c) for p, c in PADROES]
_SIGLAS = {"fc", "ff", "if", "ik", "is", "sk", "bk", "aik", "fotboll", "fk"}


def link(alvo: str | None, nome: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip()
    if a == "Örgryte IS" and nome and "lag 2" in nome:   # o segundo time do Örgryte (finais de 1897 e 1901)
        return "Örgryte IS 2"
    if a in LINKS:
        return LINKS[a]
    return a if a in CLUBES else None


def esd(nome: str) -> str | None:
    n = _normal(nome)
    if n in _INDICE:
        return _INDICE[n]
    for p, c in _PADROES:
        if p.search(n):
            return c if c in CLUBES else None
    return None


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return OGOL.get(str(codigo))


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
