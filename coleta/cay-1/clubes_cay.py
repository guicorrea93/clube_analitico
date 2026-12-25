"""Identidade dos clubes da 1ª divisão das Ilhas Cayman: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesc/caymanchamp.html, em data/coleta/cay-1/rsssf/) e as notas de troca de nome das páginas das temporadas (caymanAA.html
e caymanAAAA.html). Os erros de digitação das páginas ("Scholars Internatioal", "Nisssan United", "Bodden Toewn", "Nortn
Side", "Slite", "Strikes", "Weast Bay United", "McApline", "Inkeepers") vão para o clube certo:
- Scholars International (West Bay) = Western Scholars (até 1981/82: "Western Scholars were renamed Scholars International
  after the season") = Scholars FC = Scholars (West Bay) = Scholars International FC/SC (a lista soma os 21 títulos);
- By-Rite Stars (George Town) = By-Rite Stars 'A' (1973/74) = Benfica (1974/75 e 1975/76: "By-Rite Stars were renamed
  Benfica"); o By-Rite Stars 'B' (1973/74, o 2º time do clube na mesma liga) fica à parte;
- Hadsphaltic Eagles = Royal Eagles (1970/71) = Eagles United ("Royal Eagles renamed Eagles United at end of September",
  1971/72); o Hadsphaltic Mets (1970/71) é outro clube; o Barclays Eagles e o West Bay Eagles (os dois em 1981/82) e o
  Barclays (campeão de 1975/76) ficam à parte;
- West Bay Lions = Lions = Fiat Lions (1972/73: "West Bay Lions played as Fiat Lions during this season") = Republic Lions
  (1980/81: "Republic Lions formerly known as (West Bay) Lions") = Lions 'A' (1973/74); o Lions 'B' (1973/74, "West Bay
  Lions 'B'") fica à parte;
- McAlpine = Clan McAlpine (George Town; "Clan McAlpine FC were new entrants", 1974/75);
- Cayman National Bank = CNB = CNB FC = Cayman National Bank SC (em setembro de 1997, "CNB and West Bay United merged into
  Cayman National Bank Sports Club": fica a linha do CNB, com o nome; o West Bay United, até 1996/97, fica à parte);
- Strikers FC (George Town) = PC Strikers = PC Warriors (1980/81: "PC Warriors aka PC Strikers") = SR Strikers (1985/86 e
  1987) = RC Strikers (1992/93 a 1994/95) = Strikers (a lista conta os 5 títulos do "Strikers FC" com os de PC Strikers,
  1983/84, e SR Strikers, 1987); em 1996/97 o Strikers e o Yobbo Rangers se fundiram no George Town SC ("Strikers and
  Yobbo Rangers merged into George Town SC"), que fica à parte (a lista conta os títulos dele à parte); o Commodity
  Strikers (1978/79) fica à parte, por falta de fonte que o ligue;
- Innkeepers = Holiday Inn Strikers (1978/79: "Innkeepers were renamed Holiday Inn Strikers for this season") = DJ Lions
  (1987: "Innkeepers were renamed DJ Lions"); não é o Strikers FC;
- George Town SC = George Town FC (1996/97) = George Town = GTSC;
- Western Union FC (George Town) = Western Union = Western U = Money Express (2005/06: "former Western Union") = WD United
  (2006/07: "Money Express were renamed WD United; they were expelled on Mar 16"); antes, como Island Air, só jogou a 2ª
  divisão ("Island Air were renamed Western Union FC in January 1999");
- East End United = East End FC (2004/05: "former East End FC") = East End = East End U/UFC/SC = PC East End (1996/97);
- Nissan United = Bodden Town Nissan (1983/84; presumido pelo patrocinador, o Nissan United aparece no ano seguinte);
  Bodden Town FC = Bodden Town = Bodden Town Reunited (1992/93) fica à parte;
- Cayman Turtle Farm = Mariculture (1978/79: "Mariculture later renamed Cayman Turtle Farm");
- Roma United = Roma = Roma FC = Roma United SC; Tigers FC = Tigers = Savannah Tigers (2017/18); Elite SC = Elite = Elite FC;
  Future SC = Future = Future FC; Sunset FC = Sunset = Sunset United (FC); North Side SC = North Side = Northside = North
  Side FC; Academy SC = Academy = Academy FC; Cayman Athletic SC = Cayman Athletic(s); Latinos FC = Latinos; FC
  International = International; Naya Sporting = Naya (FC); Alliance FC = Alliance; Cayman Brac FC = Cayman Brac; Police
  = RCI Police (Royal Cayman Islands Police); Ramoon's Rangers = Ramoon Rangers; Roper's Rovers = Rope's Rovers; Her
  Majesty's Prison = HM Prison; Traffic United; West Bay Dodgers = Dodgers; Kiwanis (North Side);
- separados por falta de fonte que os ligue: Cable & Wireless (1971/72), Aliens and Exiles (1972/73) e Cable & Wireless
  Exiles (1978/79); The Aliens (1971/72);
- homônimo de clube do banco ou de outro pacote leva o país: Juventus, Saprissa, Celtic, Ajax, Boca Juniors, Police (do
  banco), Strikers FC (aia-1), Barclays (ken-1), Cable & Wireless (brb-1), e também Leeds United e Honduras (Ilhas Cayman).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "CAY")   # noqa: E731
_P = " (Ilhas Cayman)"
# cidades: George Town para Academy SC, Roma United e Sunset FC pela Wikipédia en (Clubs) e para o 345 FC pela es
# (CAY1-009, revisão de 24/12)
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "Scholars International": _N("West Bay"), "By-Rite Stars": _N("George Town"), "By-Rite Stars B": _N("George Town"),
    "Hadsphaltic Eagles": _N(), "Hadsphaltic Mets": _N(), "West Bay Lions": _N("West Bay"), "West Bay Lions B": _N("West Bay"),
    "McAlpine": _N("George Town"), "Cayman National Bank": _N("George Town"), "West Bay United": _N("West Bay"),
    "Strikers FC" + _P: _N("George Town"), "Commodity Strikers": _N(), "Innkeepers": _N(), "George Town SC": _N("George Town"),
    "Western Union FC": _N("George Town"), "East End United": _N("East End"), "Nissan United": _N("Bodden Town"),
    "Bodden Town FC": _N("Bodden Town"), "Cayman Turtle Farm": _N(), "Roma United": _N("George Town"), "Tigers FC": _N("Savannah"),
    "Elite SC": _N("West Bay"), "Future SC": _N("West Bay"), "Sunset FC": _N("George Town"), "North Side SC": _N("North Side"),
    "Academy SC": _N("George Town"), "Cayman Athletic SC": _N(), "Latinos FC": _N("George Town"), "FC International": _N("George Town"),
    "Naya Sporting": _N(), "Alliance FC": _N(), "Cayman Brac FC": _N("Cayman Brac"), "345 FC": _N("George Town"),
    "Police" + _P: _N("George Town"), "Ramoon's Rangers": _N(), "Roper's Rovers": _N(), "Her Majesty's Prison": _N(),
    "Traffic United": _N(), "West Bay Dodgers": _N("West Bay"), "Kiwanis": _N("North Side"), "Cable & Wireless" + _P: _N(),
    "Aliens and Exiles": _N(), "Cable & Wireless Exiles": _N(), "The Aliens": _N(), "Juventus" + _P: _N(),
    "Saprissa" + _P: _N(), "Celtic" + _P: _N(), "Ajax" + _P: _N(), "Boca Juniors" + _P: _N(), "Leeds United" + _P: _N(),
    "Scotia": _N(), "Barclays" + _P: _N("George Town"), "Barclays Eagles": _N(), "West Bay Eagles": _N("West Bay"),
    "Woods United": _N("Spot Bay"), "George Town Wanderers": _N("George Town"), "The Braves": _N(), "The Cosmos": _N(),
    "C.I. High School": _N(), "Pearls": _N(), "Interpool": _N(), "Panthers": _N(), "MOM Rangers": _N(),
    "West Indian FC": _N(), "NETFA": _N(), "Furtherland Farmers": _N(), "Prudential": _N(), "Cayprod": _N(),
    "Fosters FC": _N(), "House of Dreads": _N(), "Honduras" + _P: _N(), "Yobbo Rangers": _N("George Town"),
    "Soweto United": _N(), "Quarry Products Pacers": _N(), "Hurlstone FC": _N(),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"(western )?scholars( intern\w*| fc| international (fc|sc))?( west bay)?", "Scholars International", 1950, 2100),
    (r"by rite stars b", "By-Rite Stars B", 1950, 2100),
    (r"by rite stars( a)?( george town)?|benfica", "By-Rite Stars", 1950, 2100),
    (r"(royal |hadsphaltic )?eagles( united)?", "Hadsphaltic Eagles", 1950, 2100),
    (r"hadsphaltic mets", "Hadsphaltic Mets", 1950, 2100),
    (r"(west bay )?lions b", "West Bay Lions B", 1950, 2100),
    (r"(west bay |fiat |republic )?lions( a)?", "West Bay Lions", 1950, 2100),
    (r"(clan )?mc ?a(lp|pl)ine( fc)?( george town)?", "McAlpine", 1950, 2100),
    (r"cayman national bank( sc)?( george town)?|cnb( fc)?", "Cayman National Bank", 1950, 2100),
    (r"wea?st bay united", "West Bay United", 1950, 2100),
    (r"(pc |sr |rc )?strike(r)?s( fc)?( george town)?|pc warriors", "Strikers FC" + _P, 1950, 2100),
    (r"commodity strikers", "Commodity Strikers", 1950, 2100),
    (r"inn?keepers|holiday inn strikers|dj lions", "Innkeepers", 1950, 2100),
    (r"george town( sc| fc)?|gtsc", "George Town SC", 1950, 2100),
    (r"western u(nion)?( fc)?( george town)?|money express|wd united", "Western Union FC", 1950, 2100),
    (r"(pc )?east end( fc| u| ufc| sc| united( fc)?)?", "East End United", 1950, 2100),
    (r"nis+an un\w*ed|bodden town nissan", "Nissan United", 1950, 2100),
    (r"bodden to\w*n( fc| reunited| united)?", "Bodden Town FC", 1950, 2100),
    (r"mariculture|cayman turtle farm", "Cayman Turtle Farm", 1950, 2100),
    (r"roma( fc| united( sc)?)?", "Roma United", 1950, 2100),
    (r"(savannah )?tigers( fc)?", "Tigers FC", 1950, 2100),
    (r"[es]lite( sc| fc)?( west bay)?", "Elite SC", 1950, 2100),
    (r"future( sc| fc)?( west bay)?", "Future SC", 1950, 2100),
    (r"sunset( fc| united( fc)?)?", "Sunset FC", 1950, 2100),
    (r"nort[hn] ?si(de|te)( sc| fc)?", "North Side SC", 1950, 2100),
    (r"academy( sc| fc)?", "Academy SC", 1950, 2100),
    (r"cayman athletics?( sc)?", "Cayman Athletic SC", 1950, 2100),
    (r"latinos( fc)?( george town)?", "Latinos FC", 1950, 2100),
    (r"(fc )?inter\w*a\w*l( george town)?", "FC International", 1950, 2100),
    (r"naya( fc| sporting)?", "Naya Sporting", 1950, 2100),
    (r"alliance( fc)?", "Alliance FC", 1950, 2100),
    (r"cayman brac( fc)?", "Cayman Brac FC", 1950, 2100),
    (r"345( fc)?", "345 FC", 1950, 2100),
    (r"(rci )?police", "Police" + _P, 1950, 2100),
    (r"ramoons? rangers", "Ramoon's Rangers", 1950, 2100),
    (r"rope(r)?s rovers", "Roper's Rovers", 1950, 2100),
    (r"her majestys prison|hm prison", "Her Majesty's Prison", 1950, 2100),
    (r"traffic un\w*ed", "Traffic United", 1950, 2100),
    (r"(west bay )?dodgers", "West Bay Dodgers", 1950, 2100),
    (r"kiwanis( north side)?", "Kiwanis", 1950, 2100),
    (r"cable (and )?wireless", "Cable & Wireless" + _P, 1950, 2100),
    (r"aliens and exiles", "Aliens and Exiles", 1950, 2100),
    (r"(c ?(and )?w|cable ?(and )?wireless) exiles", "Cable & Wireless Exiles", 1950, 2100),
    (r"(the )?aliens", "The Aliens", 1950, 2100),
    (r"juventus", "Juventus" + _P, 1950, 2100), (r"saprissa", "Saprissa" + _P, 1950, 2100),
    (r"celtic", "Celtic" + _P, 1950, 2100), (r"ajax", "Ajax" + _P, 1950, 2100),
    (r"boca juniors", "Boca Juniors" + _P, 1950, 2100), (r"leeds united", "Leeds United" + _P, 1950, 2100),
    (r"scotia", "Scotia", 1950, 2100), (r"barclays( george town)?", "Barclays" + _P, 1950, 2100),
    (r"barclays eagles", "Barclays Eagles", 1950, 2100), (r"west bay eagles", "West Bay Eagles", 1950, 2100),
    (r"woods united( spot bay( cayman brac)?)?", "Woods United", 1950, 2100),
    (r"george town wanderers", "George Town Wanderers", 1950, 2100), (r"(the )?braves", "The Braves", 1950, 2100),
    (r"(the )?cosmos", "The Cosmos", 1950, 2100), (r"c ?i high school", "C.I. High School", 1950, 2100),
    (r"pearls", "Pearls", 1950, 2100), (r"interpool", "Interpool", 1950, 2100), (r"panthers", "Panthers", 1950, 2100),
    (r"mom rangers", "MOM Rangers", 1950, 2100), (r"west indian( fc)?", "West Indian FC", 1950, 2100),
    (r"netfa", "NETFA", 1950, 2100), (r"furtherland farmers", "Furtherland Farmers", 1950, 2100),
    (r"prudential", "Prudential", 1950, 2100), (r"cayprod", "Cayprod", 1950, 2100), (r"fosters( fc)?", "Fosters FC", 1950, 2100),
    (r"house of dreads?", "House of Dreads", 1950, 2100), (r"honduras", "Honduras" + _P, 1950, 2100),
    (r"yobbo rangers", "Yobbo Rangers", 1950, 2100), (r"soweto united( fc)?", "Soweto United", 1950, 2100),
    (r"quarry products pacers", "Quarry Products Pacers", 1950, 2100), (r"hurlstone( fc)?", "Hurlstone FC", 1950, 2100),
]

_LIXO = re.compile(r"\s*\((?!George Town|West Bay|Spot Bay|North Side)[^)]*\)?|\[\[|\]\]|^-\.")   # dúvida entre parênteses; "-." de clube sem posição


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
