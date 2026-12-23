"""Identidade dos clubes da 1ª divisão de São Vicente e Granadinas: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tabless/stvinchamp.html, em data/coleta/vin-1/rsssf/) e as páginas das temporadas (a cidade vem delas, entre parênteses;
sem cidade na página, fica vazia). Os nomes de patrocinador saem ("Nemwil", "Universal Mufflers", "Digicel", "JG & Sons",
"BESCO", "ECGC", "Metrocint General", "St Vincent Motors", "General Marine Agency", "Toni/Tony Store", "Pepsi"):
- Hope International = Nemwil Hope International = Nemwil = Hope (Kingstown); Avenues United = Avenues (Kingstown);
  Camdonia Chelsea = Chelsea (Lowmans); System 3 = System 3 FC = System 3 Sports Academy = St Vincent Motors S.3; Samba =
  Universal Mufflers Samba FC; Buccament Bay Warriors = Buccament Warriors; Jebelle = JeBelle = Je Belle = Digicel Jebelle(s)
  (Kingstown); Stingers = JG Stingers = JG & Sons Stingers; Hotspurs = Hot Spurs; Jugglers = Toni Store Jugglers = Tony Store
  Jugglers = Toni Store; Prospect United = Prospect; Greggs = Greiggs; Pride and Joy = Richland Park Pride and Joy; Cane End =
  Cane End United; Doves = Dove; K&R Strikers; Mespo United = ECGC Mespo United (Mesopotamia); Frenches;
- BESCO Pastures = Pastures United (2007/08: o mesmo clube, com o patrocinador depois); Predators = Predators of Fitz Hughes =
  North Leeward Predators (Fitz Hughes fica no North Leeward: a lista de campeões dá "North Leeward Predators"; o "North
  Leeward" de 2013/14 também); Parkside Rollers = Parkside Rollerz = Parkside Rovers (2013/14) = Parkside; Pepsi (Sion Hill,
  1998/99) = Sion Hill; Bequia United = Bequia, separado do United Force e do Zodiac (também de Bequia);
- a seleção sub-20 do país jogou o campeonato ("Under-20" em 2003/04 e 2005/06, "National U-20" em 2010/11): "SVG Under-20";
- homônimo de clube do banco leva o país: Hotspurs (São Vicente);
- Richmond Hill (só no ogol de 2014/15, "Richmond Hill FC", D-144): nenhum homônimo no banco (há Richmond, Richmond Athletic
  e Richmond City, da Nova Zelândia, com outro nome de exibição).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "VIN")   # noqa: E731
_P = " (São Vicente)"
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "Hope International": _N("Kingstown"), "Avenues United": _N("Kingstown"), "Camdonia Chelsea": _N("Lowmans"),
    "System 3": _N(), "Samba": _N(), "Buccament Bay Warriors": _N("Buccament"), "Jebelle": _N("Kingstown"), "Stingers": _N(),
    "Hotspurs" + _P: _N(), "Jugglers": _N(), "Prospect United": _N("Prospect"), "Greggs": _N("Greggs"), "Pride and Joy": _N("Richland Park"),
    "Cane End": _N("Cane End"), "Doves": _N(), "K&R Strikers": _N(), "Mespo United": _N("Mesopotamia"), "Frenches": _N("Frenches"),
    "BESCO Pastures": _N(), "North Leeward Predators": _N("Fitz Hughes"), "Parkside Rollers": _N(), "Sion Hill": _N("Sion Hill"),
    "Bequia United": _N("Bequia"), "United Force": _N("Bequia"), "Zodiac": _N("Bequia"), "SVG Under-20": _N(),
    "Awesome FC": _N(), "Largo Height": _N("Largo Height"), "Layou FC": _N("Layou"), "SV United": _N(), "Volcanoes": _N(),
    "Cowdrey Village": _N("Cowdrey Village"), "Rose Place": _N("Rose Place"), "Eagles": _N(), "Jappers": _N(),
    "Richmond Hill": _N("Richmond Hill"),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"(nemwil+ )?hope( international| intl| int l)?|nemwil+", "Hope International", 1950, 2100),
    (r"avenues( united)?( fc)?", "Avenues United", 1950, 2100), (r"c[ao]mdonia( chelsea)?( sc)?|chelsea", "Camdonia Chelsea", 1950, 2100),
    (r"(st vincent motors )?(system three|system 3|s 3)( fc| sports academy)?", "System 3", 1950, 2100),
    (r"(universal mufflers )?samba( fc)?", "Samba", 1950, 2100),
    (r"(metrocint general )?buccament( bay)?( warriors)?", "Buccament Bay Warriors", 1950, 2100),
    (r"(digicel )?je ?belles?( fc)?", "Jebelle", 1950, 2100), (r"(jg( sons)? )?stingers( fc)?", "Stingers", 1950, 2100),
    (r"hot ?spurs( fc)?", "Hotspurs" + _P, 1950, 2100), (r"(ton[iy]s? store )?jugglers|ton[iy]s? store", "Jugglers", 1950, 2100),
    (r"prospect( united)?", "Prospect United", 1950, 2100), (r"gre[i]?ggs( fc)?", "Greggs", 1950, 2100),
    (r"(richland park )?pride( and| )?( )?joy", "Pride and Joy", 1950, 2100), (r"cane end( united| fc)?", "Cane End", 1950, 2100),
    (r"doves?", "Doves", 1950, 2100), (r"k ?r strikers", "K&R Strikers", 1950, 2100),
    (r"(ecgc )?mespo( utd| united)?", "Mespo United", 1950, 2100), (r"(general marine agency )?frenches", "Frenches", 1950, 2100),
    (r"(besco )?pastures( united)?", "BESCO Pastures", 1950, 2100),
    (r"(north leeward )?predators( of fitz hughes| fc)?|north leeward", "North Leeward Predators", 1950, 2100),
    (r"park ?side( rollers| rollerz| rovers)?", "Parkside Rollers", 1950, 2100), (r"(pepsi )?sion hill|pepsi", "Sion Hill", 1950, 2100),
    (r"bequia( united)?", "Bequia United", 1950, 2100), (r"united force( fc)?", "United Force", 1950, 2100),
    (r"zodiac( fc)?", "Zodiac", 1950, 2100), (r"(national )?u(nder)? ?20", "SVG Under-20", 1950, 2100),
    (r"awesome( fc)?", "Awesome FC", 1950, 2100), (r"largo heights?", "Largo Height", 1950, 2100), (r"layou( fc)?", "Layou FC", 1950, 2100),
    (r"sv united( fc)?", "SV United", 1950, 2100), (r"volcanoes", "Volcanoes", 1950, 2100), (r"cowdrey village", "Cowdrey Village", 1950, 2100),
    (r"rose place", "Rose Place", 1950, 2100), (r"eagles", "Eagles", 1950, 2100), (r"jappers", "Jappers", 1950, 2100),
    (r"richmond hill( united)?", "Richmond Hill", 1950, 2100),
]

_LIXO = re.compile(r"\s*\([^)]*\)?|\[\[|\]\]")   # cidade entre parênteses: "Camdonia Chelsea SC (Lowmans)"


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
