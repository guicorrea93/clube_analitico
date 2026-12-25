"""Identidade dos clubes da 1ª divisão de Bermudas: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 22/12/2026 com a lista de campeões da RSSSF
(tablesb/bermchamp.html, em data/coleta/ber-1/rsssf/: "Pembroke Hamilton Club (now called PHC Zebras)", "Dandy Town SC (aka
Dandy Town Hornets)", "North Village Community Club (aka North Village Rams; earlier North Village Red Devils)", "Somerset
Cricket Club (aka Somerset Trojans)", "Boulevard Community Club (now Boulevard Blazers)") e as páginas das temporadas (as
abreviações das rodadas: "PHC", "Zebras", "Hornets", "Dandy", "N Village", "NVill", "Red Devils", "Trojans", "Blazers",
"Boulevard", "Vasco", "Eagles", "Cougars", "Colts", "Rangers", "Hotels"):
- PHC Zebras = Pembroke Hamilton Club; Dandy Town Hornets = Dandy Town SC; North Village Community Club = North Village Rams =
  Red Devils = NVCC; Somerset Trojans = Somerset Cricket Club (Somerset CC); Boulevard Blazers = Boulevard Community Club;
  Vasco da Gama = Vasco Volcanoes; Young Men's Social Club = YMSC = YMSC Bluebirds; St. David's = St Davids Islanders = Saint
  David's Warriors; St. George's Colts = Saint George's Colts = St G Colts; Hotels International; Wolves SC; Warwick =
  Warwick Bombers = Bombers; Wellington Rovers = Rovers (1973/74) = "Wellington Rangers" (1963/64, a grafia de um jogo);
  National SC = Nationals; Casuals SC; Police RC; Pembroke Juniors SC; BAA = BAA Wanderers; St. George's Colts = "St George's
  Cricket Club" (o vice de 1969/70 na lista; BER1-006);
- D-211 A (24/12/2026): West End Rovers (1963/64) = Somerset Trojans (o Somerset Cricket Club nasceu em 1964 da fusão do West
  End Rovers com o Somerset Colts, da 2ª divisão, e ficou com a vaga e a história do Rovers: Wikipédia en, Somerset Trojans;
  RSSSF bermfound);
- D-212 A (24/12/2026): Devonshire Recreation Club = Devonshire RC = Devonshire Cougars (o clube social dos Cougars, antes
  Devonshire Lions: Wikipédia en, Devonshire Cougars, "full_name = Devonshire Recreation Club Inc"; Royal Gazette 15/03/2007,
  "Devonshire Recreation Club's Cougars"; RSSSF bermfound);
- separados: Devonshire Colts e Devonshire Cougars (a lista conta os dois); nas rodadas, "Colts" sozinho é o Devonshire Colts
  (o St. George's Colts aparece com o nome todo) e "Devonshire" (1995/96, o único da temporada) também; "Rangers" sozinho é
  o Southampton Rangers (1974/75 a 2004/05; o Ireland Rangers aparece com o nome todo).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "BER")   # noqa: E731
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "PHC Zebras": _N("Pembroke"), "Dandy Town Hornets": _N("Pembroke"), "North Village Community Club": _N("Pembroke"),
    "Somerset Trojans": _N("Somerset"), "Boulevard Blazers": _N("Pembroke"), "Vasco da Gama (Bermudas)": _N(),
    "Young Men's Social Club": _N(), "St. David's": _N("St. David's"), "St. George's Colts": _N("St. George's"),
    "Hotels International": _N(), "Wolves SC": _N(), "Warwick": _N("Warwick"), "Wellington Rovers": _N(), "National SC": _N(),
    "Casuals SC": _N(), "Police RC": _N(), "Pembroke Juniors": _N("Pembroke"), "BAA": _N(),
    "Devonshire Colts": _N("Devonshire"), "Devonshire Cougars": _N("Devonshire"), "Southampton Rangers": _N("Southampton"),
    "Ireland Rangers": _N(), "Somerset Eagles": _N("Somerset"), "Hamilton Parish": _N("Hamilton Parish"), "Robin Hood FC": _N(),
    "Paget Lions": _N("Paget"), "X'roads Warriors": _N(), "Flanagan's Onions": _N(), "Dock Hill Rangers": _N(),
    "Academicals": _N(), "Bombardiers": _N(), "Hamilton International": _N(),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"phc( zebras)?|zebras|pembroke( |-)?hamilton( club)?", "PHC Zebras", 1950, 2100),
    (r"dandy( town)?( hornets)?( sc)?|hornets", "Dandy Town Hornets", 1950, 2100),
    (r"n(orth)? ?vill(age)?( community club| cc| rams| red devils)?|nvcc|red devils", "North Village Community Club", 1950, 2100),
    (r"somerset( cricket club| cc| trojans( cc)?)|trojans", "Somerset Trojans", 1950, 2100),
    (r"boulevard( b| bl| blazers| community club)?|blazers?", "Boulevard Blazers", 1950, 2100),
    (r"vasco( da gama)?( fc| volcanoes)?", "Vasco da Gama (Bermudas)", 1950, 2100),
    (r"young men ?s social club|ymsc( bluebirds)?", "Young Men's Social Club", 1950, 2100),
    (r"(st|saint) davids?( islanders| warriors)?|st david", "St. David's", 1950, 2100),
    (r"(st|saint) (g|georges?)( colts| cricket club| cc)?", "St. George's Colts", 1950, 2100),
    (r"hotels( international)?( fc)?", "Hotels International", 1950, 2100), (r"wol(ve)?s( sc)?|wolvs", "Wolves SC", 1950, 2100),
    (r"warwick( bombers| united)?|bombers", "Warwick", 1950, 2100),
    (r"wellington (rovers|rangers)|rovers", "Wellington Rovers", 1950, 2100), (r"national( sc)?|nationals", "National SC", 1950, 2100),
    (r"casuals( sc| sports club)?", "Casuals SC", 1950, 2100), (r"police( rc)?", "Police RC", 1950, 2100),
    (r"pembroke juniors( sc)?", "Pembroke Juniors", 1950, 2100), (r"baa( wanderers)?", "BAA", 1950, 2100),
    (r"devonshire (rc|recreation club)", "Devonshire Cougars", 1950, 2100),   # D-212
    (r"dev(onshire)?\.? ?cougars|cougars", "Devonshire Cougars", 1950, 2100),
    (r"d(ev(onshire)?)? ?colts( fc)?|colts|devonshire", "Devonshire Colts", 1950, 2100),
    (r"southh?ampton( r| rangers)?( sc)?|rangers", "Southampton Rangers", 1950, 2100),
    (r"ireland rangers", "Ireland Rangers", 1950, 2100), (r"(somerset )?eagles", "Somerset Eagles", 1950, 2100),
    (r"hamilton parish", "Hamilton Parish", 1950, 2100), (r"robin hood( fc)?", "Robin Hood FC", 1950, 2100),
    (r"paget lions", "Paget Lions", 1950, 2100), (r"x ?roads warriors", "X'roads Warriors", 1950, 2100),
    (r"flanagan ?s onions", "Flanagan's Onions", 1950, 2100), (r"dock hill rangers", "Dock Hill Rangers", 1950, 2100),
    (r"west end rovers", "Somerset Trojans", 1950, 1964),   # D-211
    (r"academicals", "Academicals", 1950, 2100),
    (r"bombardiers", "Bombardiers", 1950, 2100), (r"hamilton international", "Hamilton International", 1950, 2100),
]

_LIXO = re.compile(r"\s*\([^)]*\)?|\[\[|\]\]")


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
