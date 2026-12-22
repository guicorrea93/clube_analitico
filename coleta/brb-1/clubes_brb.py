"""Identidade dos clubes da 1ª divisão de Barbados: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesb/barbchamp.html, em data/coleta/brb-1/rsssf/) e as páginas das temporadas (a cidade vem delas e da lista; sem cidade,
fica vazia). Os nomes de patrocinador saem ("Bayer", "Budg-Buy", "PCW", "Spice", "World of Nature", "CBC"):
- como a RSSSF conta: Weymouth Wales = New South Wales (até 1972) = Pan-Am Wales (1973 a 1976) = Wales ("New South Wales
  renamed Pan-Am Wales 1973 and Weymouth Wales 1977");
- pelas páginas: Barbados Defence Force = BDF (Paragon); Pride of Gall Hill = Gall Hill; Brittons Hill = Brittons Hill United
  = Budg-Buy (Brittons Hill, 1999); Youth Milan = Milan; University of the West Indies = UWI = UWI Blackbirds (Cave Hill);
  Ellerton = Ellerton United; Haynesville United; Ivy Rovers = Ivy (separado do Benfica, também de Ivy: em 2002 "Benfica are
  not relegated while Ivy Rovers ... are promoted"); St. John Sonnets = Sonnets; St. Andrew Lions; Barbados Soccer Academy;
  Oxley United; Beverley Hills = Beverly Hills = Beverley; Deacons FC; Harrison College = "College" (1966); Lodge School =
  Lodge;
- a seleção sub-21 do país jogou a 1ª divisão em 2001 e 2002 ("Under 21", "Barbados U-21"): "Barbados U-21";
- homônimo de clube do banco leva o país: Benfica, Paradise, Empire, Everton, Rangers, Cosmos e Carlton (Barbados).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "BRB")   # noqa: E731
_P = " (Barbados)"
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "Weymouth Wales": _N("Bridgetown"), "Barbados Defence Force": _N("Paragon"), "Pride of Gall Hill": _N("Gall Hill"),
    "Brittons Hill": _N("Valery"), "Youth Milan": _N("Checker Hall"), "University of the West Indies": _N("Cave Hill"),
    "Ellerton": _N("Ellerton"), "Haynesville United": _N("Haynesville"), "Ivy Rovers": _N("Ivy"), "Benfica" + _P: _N("Ivy"),
    "St. John Sonnets": _N(), "St. Andrew Lions": _N(), "Barbados Soccer Academy": _N(), "Oxley United": _N("Oxley"),
    "Beverley Hills": _N(), "Deacons FC": _N(), "Harrison College": _N("Bridgetown"), "Lodge School": _N(),
    "Barbados U-21": _N(), "Notre Dame SC": _N("Bayville"), "Paradise" + _P: _N("Dover"), "Pinelands": _N("Pinelands"),
    "Empire" + _P: _N("Bank Hall"), "Everton" + _P: _N("Bridgetown"), "Spartan": _N("Bridgetown"), "Rovers (Barbados)": _N("Kensington"),
    "Carlton" + _P: _N(), "Pickwick Rovers": _N(), "Rangers" + _P: _N(), "Combermere": _N(), "Blackspurs": _N(), "Foundation": _N(),
    "Cable & Wireless": _N(), "Coleridge & Parry": _N(), "Bagatelle": _N(), "Belfield": _N(), "Cosmos" + _P: _N(),
    "Dayrells Road": _N(), "Eden Stars": _N(), "Haggatt Hall": _N(), "Kickstart Rush": _N(), "Maxwell": _N(),
    "Porey Springs": _N(), "Rendezvous": _N(), "Silver Sands": _N(), "Spooners Hill": _N(), "Technico": _N(),
    "Tudor Bridge": _N(), "Waterford Compton": _N(), "Wotton": _N(), "Clarke's Hill": _N("Clarke's Hill"),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"(weymouth |new south |pan am )?wales", "Weymouth Wales", 1950, 2100),
    (r"barbados defence force( bdf)?|bdf", "Barbados Defence Force", 1950, 2100),
    (r"(bayer )?(pride of )?gall hill", "Pride of Gall Hill", 1950, 2100),
    (r"(budg buy )?brittons hill( united)?( fc)?|budg buy", "Brittons Hill", 1950, 2100),
    (r"(youth )?milan", "Youth Milan", 1950, 2100),
    (r"university of the west indies( fc)?|uwi( blackbirds)?", "University of the West Indies", 1950, 2100),
    (r"ellerton( united)?", "Ellerton", 1950, 2100), (r"haynesville( united)?", "Haynesville United", 1950, 2100),
    (r"ivy( rovers)?", "Ivy Rovers", 1950, 2100), (r"(cbc )?benfica", "Benfica" + _P, 1950, 2100),
    (r"(saint |st )?(john ?s? )?sonnets", "St. John Sonnets", 1950, 2100), (r"(saint|st) andrew lions", "St. Andrew Lions", 1950, 2100),
    (r"barbados soccer acad(emy)?", "Barbados Soccer Academy", 1950, 2100), (r"oxley( u| united)?", "Oxley United", 1950, 2100),
    (r"beverl(e)?y( hills)?", "Beverley Hills", 1950, 2100), (r"deacons( fc)?", "Deacons FC", 1950, 2100),
    (r"harrison c(i)?ollege|college", "Harrison College", 1950, 2100), (r"lodge( school)?", "Lodge School", 1950, 2100),
    (r"(barbados )?u(nder)? ?21", "Barbados U-21", 1950, 2100), (r"notre dame( sc)?", "Notre Dame SC", 1950, 2100),
    (r"(spice )?paradise", "Paradise" + _P, 1950, 2100), (r"(pcw )?pinelands", "Pinelands", 1950, 2100),
    (r"(world of nature )?empire", "Empire" + _P, 1950, 2100), (r"everton", "Everton" + _P, 1950, 2100),
    (r"spartan", "Spartan", 1930, 2100), (r"(kensington )?rovers", "Rovers (Barbados)", 1930, 1945),
    (r"carlton", "Carlton" + _P, 1950, 2100), (r"pickwick rovers", "Pickwick Rovers", 1950, 2100),
    (r"rangers", "Rangers" + _P, 1950, 2100), (r"combermere", "Combermere", 1950, 2100), (r"blackspurs", "Blackspurs", 1950, 2100),
    (r"foundation", "Foundation", 1950, 2100), (r"cable wireless", "Cable & Wireless", 1950, 2100),
    (r"coleridge parry", "Coleridge & Parry", 1950, 2100), (r"bagatelle", "Bagatelle", 1950, 2100),
    (r"belfield", "Belfield", 1950, 2100), (r"cosmos", "Cosmos" + _P, 1950, 2100), (r"dayrells road", "Dayrells Road", 1950, 2100),
    (r"eden stars", "Eden Stars", 1950, 2100), (r"haggatt hall", "Haggatt Hall", 1950, 2100),
    (r"kickstart rush", "Kickstart Rush", 1950, 2100), (r"maxwell", "Maxwell", 1950, 2100), (r"porey springs", "Porey Springs", 1950, 2100),
    (r"rendezvous", "Rendezvous", 1950, 2100), (r"silver sands", "Silver Sands", 1950, 2100),
    (r"spooners hill", "Spooners Hill", 1950, 2100), (r"technico", "Technico", 1950, 2100), (r"tudor bridge", "Tudor Bridge", 1950, 2100),
    (r"waterford compton", "Waterford Compton", 1950, 2100), (r"wotton", "Wotton", 1950, 2100),
    (r"(mike ?s trading )?clarke?s hill", "Clarke's Hill", 1950, 2100),   # 1999: "Mike's Trading (Clarke's Hill)"
]

_LIXO = re.compile(r"\s*\([^)]*\)?|\[\[|\]\]|^-\.")   # cidade ou dúvida entre parênteses; "-." de clube sem posição na tabela


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
