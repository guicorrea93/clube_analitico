"""Identidade dos clubes da 1ª divisão da Guiana: cada grafia -> nome de exibição único no mundo.

Regras (docs/agentes-internacionais-COMECE-AQUI.md, seção 4), decididas em 16/12/2026 com a lista de campeões da RSSSF
(tablesg/guyanachamp.html, em data/coleta/guy-1/rsssf/) e as tabelas das páginas de temporada, que dão o nome completo:
- o mesmo clube com outro nome: Conquerors = Fruta Conquerors (tabela de 2000/01: "Fruta Conquerors FC (Georgetown)"); GDF =
  Guyana Defence Force; Police = Police FC = Guyana Police Force FC; Topp XX = Bakewell Topp XX (Linden); Victoria Kings =
  Real Victoria Kings; Den Amstel = Den Amstel Porknockers; Uitvlugt = Uitvlugt FC = Uitvlugt Warriors; Seawall = Seawall
  United = Pouderoyen (o nome até 1998; RSSSF guyana2010, nota da tabela da Super League 2009: "[*] Seawall FC were formerly
  called Pouderoyen FC"; D-99 A, GUY1-001); BVTU = BV/Triumph United; Golden Star = Golden Stars; Liquid Goal = Liquid Gold (erro de digitação); GFC =
  Georgetown FC; Paradise = Paradise FC;
- dois "Beacons": o de Bartica ("Beacons (Bartica)": assim em 1992 e "Beacons" de Bartica na Carib League 1994/95) e o de
  Georgetown (Beacon FC: "Beacons" entre os clubes de Georgetown na Carib League 1995/96; "Beacon FC (Georgetown)" e "Beacon G."
  em 2000/01). "YSM Beacon" é o nome antigo do Beacon FC de Georgetown, que tirou o "YSM" em 1992 (Guyana Chronicle, 31 anos do
  Beacon FC; RSSSF guyana91/92: "YSM Beacons" na liga de Georgetown). O "YSM Beacons" do NBIC 1998/99 fica com o de Bartica (a
  página da Kashif & Shanghai do mesmo ano diz "YSM Beacon (Bartica)"), com a dúvida na observação da edição (D-100 A, GUY1-002);
- homônimo de clube do banco leva o país: Arsenal (Guiana) (de New Amsterdam, Berbice), Botafogo (Guiana) (de Linden), Santos
  (Guiana) (de Georgetown) e Western Tigers (Guiana) (de Georgetown).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

GT = ("Georgetown", "Demerara-Mahaica")
LIN = ("Linden", "Upper Demerara-Berbice")
WD = ("Pouderoyen", "Essequibo Islands-West Demerara")
_N = lambda c, p: (c, p, "GUY")   # noqa: E731
CLUBES: dict[str, tuple[str, str, str]] = {
    "Pele FC": _N(*GT), "Santos (Guiana)": _N(*GT), "Topp XX": _N(*LIN), "Western Tigers (Guiana)": _N(*GT),
    "Milerock": _N(*LIN), "Omai Gold Seekers": _N("Omai", "Potaro-Siparuni"), "Fruta Conquerors": _N(*GT),
    "Alpha United": _N(*GT), "Guyana Defence Force": _N(*GT), "Slingerz FC": _N("Vergenoegen", "Essequibo Islands-West Demerara"),
    "Thomas United": _N(*GT), "Camptown": _N(*GT), "Eagles United": _N(*LIN), "Cougars": _N("Corriverton", "East Berbice-Corentyne"),
    "Monedderlust": _N("Mon Repos", "East Berbice-Corentyne"), "Uitvlugt": _N("Uitvlugt", "Essequibo Islands-West Demerara"),
    "Golden Star": _N(None, "Demerara-Mahaica"), "Beacons (Bartica)": _N("Bartica", "Cuyuni-Mazaruni"), "Beacon FC": _N(*GT),
    "Botafogo (Guiana)": _N(*LIN), "Arsenal (Guiana)": _N("New Amsterdam", "East Berbice-Corentyne"),
    "BV/Triumph United": _N("Beterverwagting", "Demerara-Mahaica"), "MSC Lions": _N(*LIN), "Netrockers": _N(*LIN),
    "Victoria Kings": _N("Victoria", "Demerara-Mahaica"), "Paradise": _N(None, None), "Georgetown FC": _N(*GT),
    "Rosignol United": _N("Rosignol", "Mahaica-Berbice"), "Wolves United": _N("Bartica", "Cuyuni-Mazaruni"),
    "Buxton United": _N("Buxton", "Demerara-Mahaica"), "Liquid Gold": _N("Bartica", "Cuyuni-Mazaruni"),
    # Seawall United: a cidade é a do Pouderoyen, o nome antigo do clube (D-99); Den Amstel: a vila da costa oeste do Demerara
    # (GUY1-012; a Wikipédia en dá o campo em Uitvlugt)
    "Seawall United": _N(*WD), "Amelia's Ward United": _N(*LIN), "Den Amstel": _N("Den Amstel", "Essequibo Islands-West Demerara"),
    "Grove Hi-Tech": _N("Grove", "Demerara-Mahaica"), "Mahaica Determinators": _N("Mahaica", "Demerara-Mahaica"),
    "New Amsterdam United": _N("New Amsterdam", "East Berbice-Corentyne"), "Riddim Squad": _N(*GT), "Silver Shattas": _N(*LIN),
    "Winners Connection": _N(*LIN), "Young Achievers": _N(None, "Essequibo Islands-West Demerara"),
    "Ann's Grove United": _N("Ann's Grove", "Demerara-Mahaica"), "Guyana Police Force": _N(*GT),
    "Mainstay Goldstar": _N("Mainstay", "Pomeroon-Supenaam"),
}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"pele( fc)?", "Pele FC", 1970, 2100), (r"santos( fc)?", "Santos (Guiana)", 1980, 2100),
    (r"(bakewell )?topp xx( fc)?", "Topp XX", 1980, 2100), (r"(bk )?western tigers( fc)?|western t", "Western Tigers (Guiana)", 1980, 2100),
    (r"mile?rock( fc)?|miletock", "Milerock", 1980, 2100), (r"omai gold seekers", "Omai Gold Seekers", 1996, 1996),
    (r"(fruta )?conquerors( fc)?", "Fruta Conquerors", 1980, 2100), (r"alpha united", "Alpha United", 2000, 2100),
    (r"gdf|guyana defence force( fc)?", "Guyana Defence Force", 1980, 2100), (r"slingerz( fc)?", "Slingerz FC", 2010, 2100),
    (r"thomas united", "Thomas United", 1980, 2100), (r"camptown( fc| dragons)?", "Camptown", 1980, 2100),
    (r"eagles united", "Eagles United", 1980, 2100), (r"cougars", "Cougars", 1980, 2100),
    (r"monedderlust( fc)?", "Monedderlust", 1980, 2100), (r"pouderoyen( fc)?", "Seawall United", 1980, 2100),
    (r"uitvlugt( fc| warriors)?", "Uitvlugt", 1980, 2100), (r"golden stars?", "Golden Star", 1980, 2100),
    (r"(ysm )?beacons", "Beacons (Bartica)", 1980, 1994), (r"beacons", "Beacon FC", 1995, 1996),
    (r"ysm beacons?", "Beacons (Bartica)", 1996, 2100), (r"beacon( fc| g)?", "Beacon FC", 1996, 2100),
    (r"botafogo", "Botafogo (Guiana)", 1980, 2100), (r"arsenal", "Arsenal (Guiana)", 1980, 2100),
    (r"bv triumph united|bvtu", "BV/Triumph United", 1980, 2100), (r"msc lions", "MSC Lions", 1980, 2100),
    (r"net ?rockers( fc)?", "Netrockers", 1980, 2100), (r"(real )?victoria kings( fc)?", "Victoria Kings", 1980, 2100),
    (r"paradise( fc)?", "Paradise", 1980, 2100), (r"gfc|georgetown fc", "Georgetown FC", 1980, 2100),
    (r"rosignol united", "Rosignol United", 1980, 2100), (r"wolves united", "Wolves United", 1980, 2100),
    (r"buxton united", "Buxton United", 2000, 2100), (r"liquid go(ld|al)", "Liquid Gold", 2000, 2100),
    (r"seawall( united)?", "Seawall United", 2000, 2100), (r"amelia ?s ward( united)?", "Amelia's Ward United", 1980, 2100),
    (r"den amstel( porknockers)?", "Den Amstel", 1980, 2100), (r"grove hi ?tech?", "Grove Hi-Tech", 2000, 2100),
    (r"mahaica determinators", "Mahaica Determinators", 2000, 2100), (r"new amsterdam united", "New Amsterdam United", 2000, 2100),
    (r"riddim squad", "Riddim Squad", 2000, 2100), (r"silver shattas", "Silver Shattas", 2000, 2100),
    (r"winners connection", "Winners Connection", 2000, 2100), (r"young achievers", "Young Achievers", 2000, 2100),
    (r"ann ?s grove united", "Ann's Grove United", 2000, 2100),
    (r"police( fc)?|guyana police force( fc)?", "Guyana Police Force", 1980, 2100),
    (r"mainstay goldstar( fc)?", "Mainstay Goldstar", 2000, 2100),
]

_LIXO = re.compile(r"\s*\([^)]*\)?|\[\[|\]\]")   # cidade entre parênteses: "Santos (Georgetown)", "Pele (Georgetown"


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    # "Beacon (Georgetown)" e "Beacon (Bartica)": a cidade entre parênteses é que diz o clube
    if m := re.match(r"^\s*(?:YSM )?Beacons?\s*\((Georgetown|Bartica)", nome):
        return "Beacon FC" if m.group(1) == "Georgetown" else "Beacons (Bartica)"
    return _regra(chave(_LIXO.sub("", nome.strip())), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
