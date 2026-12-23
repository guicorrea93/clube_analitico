"""Identidade dos clubes da 1ª divisão de Antígua e Barbuda: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tablesa/antigchamp.html, em data/coleta/atg-1/rsssf/), a contagem de títulos e as notas dela e as tabelas das páginas (a
cidade vem delas, entre colchetes ou parênteses; sem cidade na página, fica vazia):
- como a RSSSF conta: Parham FC = Parham = J and J Construction ("Parham FC (includes J and J Construction)"); Pan Am Jets =
  Arsenal ("Arsenal renamed Pan Am Jets between 1962 and 1965"); o Liberta FC dos títulos de 1984/85 e 1986/87 é outro clube,
  separado do Liberta (Black Hawks) de hoje, fundado em 1991 ("apparently not related"): Liberta até 1990, Liberta Black Hawks
  de 1991 em diante; Empire = Realto Sports Club (o nome até 1962);
- pelas páginas: Goldsmitty = Smitty ("Goldsmitty were renamed Smitty", antig2011) = Celtics (2012/13: "Promoted: Celtics
  (formerly Goldsmitty and Smitty)", antig2012; o ogol: "Goldsmitty Celtic"; D-137 A, ATG1-002); Jennings Grenades
  (2013/14) = Grenades (Grenades FC, St. John's), separado do Jennings United; Potters = Potters Tigers; Villa Lions = FC
  Villa Lions = "Villa" = Aston Villa (St. John's: "[*] Villa Lions were renamed Aston Villa", antig2017; a Wikipédia en,
  "Football Club Aston Villa or Villa Lions ... founded in 1968 ... as the Villa Lions"; o ogol: "Aston Villa Lions"; D-138
  a A, ATG1-003), com o Aston Villa de 1974/75 no mesmo clube (D-138 b A: a en dá o clube de 1968; nenhuma fonte cita o de
  1974/75, a dúvida vai na observação da edição); Lion Hill = Lion Hill Spliff; Sap = SAP (Bolans); English H = English Harbour;
- cidades das páginas e da en (ATG1-016): Swamp (Old Road), West Ham (Point: "West Ham (from Point)", antig05), Aston Villa
  (St. John's);
- 1974/75 (antig74, nomes com o patrocinador): Instrade Empire = Empire, National Supastars = Supa Stars, Seejay Hoppers =
  Hoppers, Club Caribbee Five Islands = Five Islands; os outros (Joe MiRe's United, Rolce Jets, Brother B's Pares Village, La
  Valbonne Antejets, Benjies Freeman's Village) com o nome da página, sem o patrocinador que não dá para separar;
- homônimo de clube do banco leva o país: Aston Villa, Police e West Ham (Antígua).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

_N = lambda c=None: (c, c, "ATG")   # noqa: E731
_P = " (Antígua)"
CLUBES: dict[str, tuple[str | None, str | None, str]] = {
    "Empire": _N("Gray's Farm"), "Hoppers": _N("Green Bay"), "Bassa": _N("All Saints"), "SAP": _N("Bolans"),
    "Parham FC": _N("Parham"), "Lion Hill Spliff": _N("St. John's"),
    "English Harbour": _N("English Harbour"), "Old Road": _N("Old Road"), "Freemansville": _N("Freemansville"),
    "All Saints United": _N("All Saints"), "Potters Tigers": _N("Potters"), "Willikies": _N("Willikies"),
    "Sea View Farm": _N("Sea View Farm"), "Liberta Black Hawks": _N("Liberta"), "Liberta FC": _N("Liberta"),
    "Smitty": _N("St. John's"), "Bullets": _N("Pigotts"), "Police" + _P: _N("St. John's"), "Wadadli": _N("St. John's"),
    "Glanvilles": _N("Glanvilles"), "Attackers": _N("All Saints"), "Grenades": _N("St. John's"), "Jennings United": _N("Jennings"),
    "Aston Villa" + _P: _N("St. John's"), "Five Islands": _N("Five Islands"), "Supa Stars": _N(), "Pan Am Jets": _N(), "Atomic": _N(),
    "Attacking Saints": _N(), "Blue Jays": _N(), "Fort Road": _N(), "Future Stars": _N(), "Garden Stars": _N(),
    "Green City": _N(), "John Hughes": _N(), "Ottos Rangers": _N(), "Swamp": _N("Old Road"), "Swetes": _N("Swetes"), "Tryum": _N(),
    "Urlings": _N("Urlings"), "West Ham" + _P: _N("Point"),
    # 1974/75 (antig74)
    "Joe MiRe's United": _N(), "Rolce Jets": _N(), "Brother B's Pares Village": _N("Pares Village"),
    "La Valbonne Antejets": _N(), "Benjies Freeman's Village": _N("Freemansville"),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"(instrade )?empire( fc)?|realto( sports club)?", "Empire", 1950, 2100),
    (r"(seejay )?hoppers( fc)?", "Hoppers", 1950, 2100), (r"bassa( fc)?", "Bassa", 1950, 2100),
    (r"sap( fc)?", "SAP", 1950, 2100), (r"parham( fc)?|j and j construction|j j construction", "Parham FC", 1950, 2100),
    (r"(fc )?villa lions( fc)?|villa|aston villa( lions)?( fc)?", "Aston Villa" + _P, 1950, 2100), (r"lion hill( spliff)?( fc)?", "Lion Hill Spliff", 1950, 2100),
    (r"english h(arbour)?( fc)?", "English Harbour", 1950, 2100), (r"old road( fc)?", "Old Road", 1950, 2100),
    (r"freemansville( fc)?", "Freemansville", 1950, 2100), (r"all saints united", "All Saints United", 1950, 2100),
    (r"potters( tigers)?", "Potters Tigers", 1950, 2100), (r"willikies", "Willikies", 1950, 2100),
    (r"sea view farm", "Sea View Farm", 1950, 2100),
    (r"liberta( fc)?", "Liberta FC", 1950, 1990), (r"liberta( black hawks| blackhawks)?( sc| fc)?", "Liberta Black Hawks", 1991, 2100),
    (r"(gold)?smitty( celtic)?|celtics", "Smitty", 1950, 2100), (r"bullets( fc)?", "Bullets", 1950, 2100), (r"police( fc)?", "Police" + _P, 1950, 2100),
    (r"wadadli", "Wadadli", 1950, 2100), (r"glanvilles( fc)?", "Glanvilles", 1950, 2100), (r"attackers", "Attackers", 1950, 2100),
    (r"(jennings )?grenades( fc)?", "Grenades", 1950, 2100), (r"jennings( united)?( fc)?", "Jennings United", 1950, 2100),
    (r"(club caribbee )?five islands", "Five Islands", 1950, 2100),
    (r"(national )?supa ?stars", "Supa Stars", 1950, 2100), (r"pan am jets|arsenal", "Pan Am Jets", 1950, 2100),
    (r"atomic", "Atomic", 1950, 2100), (r"attacking saints", "Attacking Saints", 1950, 2100), (r"blue jays", "Blue Jays", 1950, 2100),
    (r"fort road", "Fort Road", 1950, 2100), (r"future stars", "Future Stars", 1950, 2100),
    (r"garden stars", "Garden Stars", 1950, 2100), (r"green city", "Green City", 1950, 2100),
    (r"john hughes", "John Hughes", 1950, 2100), (r"ottos rangers", "Ottos Rangers", 1950, 2100), (r"swamp", "Swamp", 1950, 2100),
    (r"swetes", "Swetes", 1950, 2100), (r"tryum( fc)?", "Tryum", 1950, 2100), (r"urlings", "Urlings", 1950, 2100),
    (r"west ham", "West Ham" + _P, 1950, 2100),
    (r"joe mires united", "Joe MiRe's United", 1970, 1980), (r"rolce jets", "Rolce Jets", 1970, 1980),
    (r"brother bs pares village", "Brother B's Pares Village", 1970, 1980),
    (r"la valbonne antejets", "La Valbonne Antejets", 1970, 1980),
    (r"benjies freemans village", "Benjies Freeman's Village", 1970, 1980),
]

_LIXO = re.compile(r"\s*\([^)]*\)?|\[\[|\]\]")   # cidade entre parênteses: "Empire (Gray's Farm)", "FC Villa Lions (St. J.)"


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
