"""Identidade dos clubes da 1ª divisão de Granada: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tablesg/grenadachamp.html, em data/coleta/grn-1/rsssf/) e as páginas das temporadas (a cidade vem da lista e das páginas;
sem cidade, fica vazia). Os nomes de patrocinador saem ("Anchor", "Capital Bank", "Cape Bank", "Carib", "ASOMS", "Andall",
"Demerara Mutual Life", "Cable Vision", "VanSigns", "Dano", "Sunshine Flour", "Campari", "Beacon", "D'Sports"):
- Queens Park Rangers = QPR = Queens Park Rangers FC 1969 (River Road); Hurricanes FC = Hurricane (FC, SC) = Hurricanes SC
  (Victoria); Paradise FC = Paradise FC International (Grenville); GBSS = Grenada Boys Secondary School = Grenada Boys =
  "Demerara" (1999) (St. George's); SAFL = St. Andrew's Football League = St. Andrews FL = Cablevision (Grenville: o campeão
  de 1999 da lista, "St. Andrews Football League", é este clube); St. John's Sports = St Johns Sport(s) (Gouyave); Fontenoy
  United = Fontenoy U; Eagles Super Strikers = Superstrikers; Happy Hill SC; Springs; Carenage FC = Carenage (o campeão de
  1986; "earlier known as Carenage United"); Morne Jaloux; FC Camerhogne; TAMCC = T.A. Marryshow Community College; New
  Hampshire United = Hampshire United; South Stars = South Star; St. David's United;
- 1986 (grenada86): os nomes da tabela, como a fonte dá ("table and team names as given by source");
- homônimo de clube do banco leva o país: Boca Juniors, Police e Shamrock (Granada); Honved (Granada), pelo Honvéd da
  Hungria, e Hard Rock (Granada), pelo Hardrock FC da zim-1 (nome único da D-35; GRN1-008, GRN1-009).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "GRN")   # noqa: E731
_P = " (Granada)"
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "Queens Park Rangers": _N("River Road"), "Hurricanes FC": _N("Victoria"), "Paradise FC": _N("Grenville"),
    "GBSS": _N("St. George's"), "SAFL": _N("Grenville"), "St. John's Sports": _N("Gouyave"), "Fontenoy United": _N("Fontenoy"),
    "Hard Rock" + _P: _N("Plains"), "Eagles Super Strikers": _N(), "Happy Hill SC": _N("Happy Hill"), "Springs": _N(),
    "Carenage FC": _N("St. George's"), "Morne Jaloux": _N("Morne Jaloux"), "FC Camerhogne": _N(), "TAMCC": _N("St. George's"),
    "New Hampshire United": _N(), "South Stars": _N(), "St. David's United": _N("St. David's"), "Mount Rich SC": _N("Mount Rich"),
    "SAB Spartans": _N(), "Chantimelle FC": _N("Chantimelle"), "Ball Dogs": _N(), "Boca Juniors" + _P: _N(), "Five Stars": _N(),
    "Gouyave FC": _N("Gouyave"), "North Stars": _N(), "Shamrock" + _P: _N(), "Sunsetters": _N(), "Willis Youths": _N(), "Police" + _P: _N(),
    "Green Street": _N(), "Seven Seas Rock City": _N(),
    # 1986 (grenada86)
    "Honved" + _P: _N(), "Uprising Roots": _N(), "Ball Wizzards": _N(),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"(anchor )?(queen ?s park rangers|qpr)( sc| fc( 1969)?)?", "Queens Park Rangers", 1950, 2100),
    (r"(capital bank |cape bank |carib )?hurricanes?( fc| sc)?", "Hurricanes FC", 1950, 2100),
    (r"(asoms |andall )?paradise( fc)?( international)?", "Paradise FC", 1950, 2100),
    (r"(demerara mutual life )?gbss|grenada boys( secondary school)?|demerara", "GBSS", 1950, 2100),
    (r"(cable ?vision )?(s a f l|safl|st andrew ?s (fl|football league))|cable ?vision", "SAFL", 1950, 2100),
    (r"(vansigns )?st john ?s? sports?", "St. John's Sports", 1950, 2100), (r"fontenoy( u| united)?", "Fontenoy United", 1950, 2100),
    (r"hard rock( fc)?", "Hard Rock" + _P, 1950, 2100),
    (r"(dano )?eagles? super ?strikers( fc)?|superstrikers", "Eagles Super Strikers", 1950, 2100),
    (r"(sunshine flour )?happy hill( sc)?", "Happy Hill SC", 1950, 2100), (r"(campari )?springs", "Springs", 1950, 2100),
    (r"(beacon )?carenage( fc| united)?", "Carenage FC", 1950, 2100), (r"(d ?sports )?morne jaloux", "Morne Jaloux", 1950, 2100),
    (r"(fc )?camerhogne", "FC Camerhogne", 1950, 2100), (r"tamcc|t a marryshow comm( unity)? college", "TAMCC", 1950, 2100),
    (r"(new )?hampshire united", "New Hampshire United", 1950, 2100), (r"south stars?", "South Stars", 1950, 2100),
    (r"st davids( united fc| united)?", "St. David's United", 1950, 2100), (r"mount rich( sc)?", "Mount Rich SC", 1950, 2100),
    (r"sab spartans( sc)?", "SAB Spartans", 1950, 2100), (r"chantimelle( fc)?", "Chantimelle FC", 1950, 2100),
    (r"ball dogs", "Ball Dogs", 1950, 2100), (r"boca juniors", "Boca Juniors" + _P, 1950, 2100), (r"five stars", "Five Stars", 1950, 2100),
    (r"gouyave( fc)?", "Gouyave FC", 1950, 2100), (r"north stars", "North Stars", 1950, 2100), (r"shamrock", "Shamrock" + _P, 1950, 2100),
    (r"sunsetters", "Sunsetters", 1950, 2100), (r"willis youths", "Willis Youths", 1950, 2100), (r"police( sc)?", "Police" + _P, 1950, 2100),
    (r"green street", "Green Street", 1950, 2100), (r"seven seas rock city", "Seven Seas Rock City", 1950, 2100),
    (r"honved", "Honved" + _P, 1980, 1990), (r"uprising roots", "Uprising Roots", 1980, 1990), (r"ball wizzards", "Ball Wizzards", 1980, 1990),
]

_LIXO = re.compile(r"\s*\([^)]*\)?|\[\[|\]\]|^-\.")   # cidade entre parênteses; "-." de clube sem posição na tabela


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
