"""Identidade dos clubes da 1ª divisão da Jamaica: cada grafia -> nome de exibição único no mundo.

Regras (docs/coleta/plano-de-coleta.md, seção 2.2), decididas em 02/12/2026:
- nome pelo qual o clube é conhecido (Tivoli Gardens, Harbour View, Arnett Gardens, Waterhouse, Portmore United, Cavalier),
  com as grafias e abreviações das páginas ("Tivoli G", "Seba U", "J.D.F", "Wahdadah");
- o mesmo clube com outro nome na mesma cidade: Seba United = Montego Bay United (renomeado em 2011); Hazard United em
  Portmore (2001-2003) = Portmore United (renomeado em 2003);
- clube diferente por mudança de cidade (regra do plano; decisão do Guilherme em 02/12): o Hazard United de May Pen (até
  2000/01, campeão de 1992/93) é outro clube que o Hazard United / Portmore United de Portmore (2001/02 em diante); a RSSSF
  e o clube contam os 8 títulos juntos (divergência no relatório);
- o Village United aparece em Falmouth e, em 2010/11, em Montego Bay: tratado como o mesmo clube (só a página muda o lugar);
- nome que já existe no banco ou em outro pacote: a cidade ("Santos de Kingston", "Benfica de Lime Hall",
  "Waterside de Kingston").

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-concacaf"))
from rsssf_concacaf import chave  # noqa: E402

KI = ("Kingston", "Kingston")
_N = {  # nome de exibição -> (cidade, paróquia)
    "Tivoli Gardens": KI, "Harbour View": KI, "Arnett Gardens": KI, "Waterhouse": KI, "Boys' Town": KI, "Cavalier": KI,
    "Santos de Kingston": KI, "Jamaica Defence Force": KI, "Portmore United": ("Portmore", "Saint Catherine"),
    "Hazard United": ("May Pen", "Clarendon"), "Montego Bay United": ("Montego Bay", "Saint James"),
    "Reno": ("Savanna-la-Mar", "Westmoreland"), "Wadadah": ("Montego Bay", "Saint James"),
    "Violet Kickers": ("Montego Bay", "Saint James"), "Black Lions": ("Spanish Town", "Saint Catherine"),
    "Constant Spring": ("Constant Spring", "Saint Andrew"), "Thunderbolts": KI, "Galaxy United": ("May Pen", "Clarendon"),
    "Legend": ("Lucea", "Hanover"), "White Horses": ("White Horses", "Saint Thomas"), "Olympic Gardens": KI,
    "Brazil": ("Saint Ann's Bay", "Saint Ann"), "Mile Gully": ("Mile Gully", "Manchester"), "Black Stars": KI,
    "Waterside de Kingston": KI, "Real Mona": KI, "Bull Bay": ("Bull Bay", "Saint Andrew"), "Cooreville Gardens": KI,
    "Duhaney Park": KI, "Shortwood United": KI, "Whitfield Town": KI, "Rivoli United": ("Spanish Town", "Saint Catherine"),
    "Invaders United": ("Bunkers Hill", "Trelawny"), "Star Cosmos": ("Port Maria", "Saint Mary"),
    "Arlington United": ("Spanish Town", "Saint Catherine"), "Village United": ("Falmouth", "Trelawny"),
    "Naggo Head": ("Portmore", "Saint Catherine"), "August Town": KI, "Saint George's": ("Buff Bay", "Portland"),
    "Sporting Central Academy": ("Clarendon Park", "Clarendon"), "Meadhaven United": KI,
    "Humble Lion": ("Effortville", "Clarendon"), "Benfica de Lime Hall": ("Lime Hall", "Saint Ann"),
    "Highgate United": ("Highgate", "Saint Mary"), "Savannah": ("Savanna-la-Mar", "Westmoreland"), "Barbican": KI, "UWI": KI,
    "Jamalco": ("Halse Hall", "Clarendon"), "Maverley/Hughenden": KI, "Sandals South Coast": ("Whitehouse", "Westmoreland"),
    "Dunbeholden": ("Spanish Town", "Saint Catherine"), "Mount Pleasant": ("Drax Hall", "Saint Ann"), "Molynes United": KI,
    "Vere United": ("Hayes", "Clarendon"), "Chapelton Maroons": ("Chapelton", "Clarendon"),
    "Faulkland": ("Montego Bay", "Saint James"), "Treasure Beach": ("Treasure Beach", "Saint Elizabeth"),
    "Racing United": ("Spanish Town", "Saint Catherine"), "Spanish Town Police": ("Spanish Town", "Saint Catherine"),
    "Lime Hall Academy": ("Lime Hall", "Saint Ann"), "Tru Juice": KI, "Falmouth United": ("Falmouth", "Trelawny"),
}
CLUBES: dict[str, tuple[str, str, str]] = {k: (c, d, "JAM") for k, (c, d) in _N.items()}

REGRAS: list[tuple[str, str, int, int]] = [
    (r"tivoli( g(ardens)?)?", "Tivoli Gardens", 1970, 2100), (r"harbour( v(iew)?)?", "Harbour View", 1970, 2100),
    (r"arnett( g(ardens)?)?", "Arnett Gardens", 1970, 2100), (r"waterhouse", "Waterhouse", 1970, 2100),
    (r"boys'? ?town|boys town", "Boys' Town", 1970, 2100), (r"cavaliers?", "Cavalier", 1970, 2100),
    (r"santos", "Santos de Kingston", 1970, 1990), (r"j ?d ?f|jamaica d ?f|jamaica defence force", "Jamaica Defence Force", 1970, 2100),
    (r"hazards?( u(nited)?)?", "Hazard United", 1985, 2000), (r"hazards?( u(nited)?)?|portmore( u(nited)?)?", "Portmore United", 2001, 2100),
    (r"seba( u(nited|bited)?| utd)?|montego bay united", "Montego Bay United", 1980, 2100),
    (r"reno", "Reno", 1980, 2100), (r"wah?dadah", "Wadadah", 1980, 2100), (r"violet kickers", "Violet Kickers", 1985, 2000),
    (r"black lions", "Black Lions", 1985, 1995), (r"constant( spring)?", "Constant Spring", 1990, 2010),
    (r"thunderbolts", "Thunderbolts", 1975, 1985), (r"galaxy( united)?", "Galaxy United", 1995, 2005), (r"legend", "Legend", 1995, 2000),
    (r"white horses", "White Horses", 1995, 2000), (r"olympic( g(ardens)?)?", "Olympic Gardens", 1995, 2005),
    (r"brazil", "Brazil", 1995, 2000), (r"mile gully", "Mile Gully", 1995, 2000), (r"black s(tars)?", "Black Stars", 1995, 2000),
    (r"waterside", "Waterside de Kingston", 1995, 2000), (r"real mona", "Real Mona", 1995, 2005), (r"bull bay", "Bull Bay", 1995, 2005),
    (r"cooreville gardens", "Cooreville Gardens", 1995, 2005), (r"duhaney park", "Duhaney Park", 1995, 2005),
    (r"shortwood u(td|nited)?", "Shortwood United", 1995, 2005), (r"whitfield town", "Whitfield Town", 1995, 2005),
    (r"rivoli( u(nited)?)?", "Rivoli United", 2000, 2020), (r"invaders( united)?", "Invaders United", 2000, 2010),
    (r"star cosmos", "Star Cosmos", 2000, 2010), (r"arlington( united)?", "Arlington United", 2000, 2010),
    (r"village( u(nited)?)?", "Village United", 2000, 2015), (r"naggo'?s? head", "Naggo Head", 2000, 2010),
    (r"august town", "August Town", 2005, 2015), (r"(saint|st) georges?'?s?( sc)?|st georges", "Saint George's", 2005, 2015),
    (r"sporting central( academy)?", "Sporting Central Academy", 2005, 2015), (r"meadhaven united", "Meadhaven United", 2005, 2010),
    (r"humble lions?", "Humble Lion", 2005, 2100), (r"benfica", "Benfica de Lime Hall", 2005, 2015),
    (r"highgate united", "Highgate United", 2010, 2015), (r"savannah", "Savannah", 2010, 2015), (r"barbican", "Barbican", 2010, 2020),
    (r"uwi", "UWI", 2010, 2025), (r"jamalco", "Jamalco", 2015, 2020), (r"maverley ?/? ?hughenden", "Maverley/Hughenden", 2015, 2020),
    (r"sandals south coast", "Sandals South Coast", 2015, 2020), (r"dunbeholden", "Dunbeholden", 2015, 2100),
    (r"mount pleasant( fa)?", "Mount Pleasant", 2015, 2100), (r"molynes united", "Molynes United", 2015, 2100),
    (r"vere united", "Vere United", 2015, 2100), (r"chapelton maroons", "Chapelton Maroons", 2020, 2100),
    (r"faulkland", "Faulkland", 2020, 2100), (r"treasure beach", "Treasure Beach", 2020, 2100),
    (r"racing united", "Racing United", 2020, 2100), (r"spanish town police", "Spanish Town Police", 2020, 2100),
    (r"lime hall academy", "Lime Hall Academy", 2020, 2100), (r"tru ?-?juice", "Tru Juice", 2020, 2100),
    (r"falmouth united", "Falmouth United", 2020, 2100),
]
_LIXO = re.compile(r"\[\[|\]\]")


def _regra(k: str, ano: int) -> str | None:
    for kk in (k, re.sub(r" (f ?c|f ?a|s ?c)$", "", k)):
        for rx, exib, a0, a1 in REGRAS:
            if a0 <= ano <= a1 and re.fullmatch(f"(?:{rx})", kk):
                return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido)."""
    return _regra(chave(_LIXO.sub("", re.sub(r"\s*\([^)]*\)", "", nome.strip()))), ano)


assert all(e in CLUBES for _, e, _, _ in REGRAS), [e for _, e, _, _ in REGRAS if e not in CLUBES]
