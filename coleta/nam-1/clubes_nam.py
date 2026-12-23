"""Identidade dos clubes da Namíbia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF; nomes genéricos ou repetidos em outro país levam a cidade
  ("Orlando Pirates de Windhoek", o da África do Sul é o "Orlando Pirates"; "Liverpool de Okahandja", "Chelsea de
  Grootfontein", "Benfica de Tsumeb", "Young Ones de Windhoek", "Young African de Gobabis", "Ramblers de Windhoek");
  sem cidade na página, o país: "Challengers (Namíbia)" (o lca-1 tem um "Challengers").
- Patrocínios que a RSSSF põe no nome ficam no mesmo clube: "MS Chief Santos" (Marathon Sugar), "Nashua Young Ones",
  "Namsea Orlando Pirates", "Tunacor Blue Waters", "HS Blue Waters", "OFC Life Fighters", "Fire Life Fighters", "NDF
  Hotflames", "Pupkewitz UNAM".
- Os que mudaram de nome são um só, pelas notas das páginas: United Africa Tigers = Tigers = Mukorob Pelagic Tigers =
  Pepsi Tigers = MP Tigers = B & S Tigers ("[*] new name for Mukorob Pelagic Tigers", 1999; a Wikipédia en: "United
  Africa Tigers"); Eleven Arrows = Black Arrows de 1993 e 1994 ("Eleven Arrows apparently played as Black Arrows");
  FC Ongos = Tura Magic ("Tura Magic were renamed FC Ongos", 2023/24); Julinho Athletic = Julinho Sporting ("Julinho
  Sporting FC were renamed Julinho Athletic FC after round 7", 2024/25); King Kauluma Palace = KK Palace; Eeshoke Chula
  Chula = Chula Chula; Liverpool de Okahandja = "Liverpool/SKW" de 2003/04 ("on May 17 Liverpool merged with Sport Klub
  Windhoek"; o SK Windhoek de 1990, 1991 e de 2006/07 em diante fica separado).
- Separados (franquia vendida, como no zim-1): o Bucks Buccaneers de 2024/25 em diante e o Civics ("Orlando Pirates
  purchased the premier league status of Civics but initially played as Civics before being renamed Bucks Buccaneers
  after round 7"; o Civics foi para a 2ª divisão). O "Civics" de 2024/25 (rodadas 1 a 7) é o Bucks Buccaneers. O
  Nampol dos anos 1990 e o Khomas NAMPOL de 2023/24 em diante também ficam separados (sem nota que os ligue).
- "Explorers Eleven Arrows" (só na lista de participantes de 1996) fica com o Eleven Arrows (o Explorer XI não aparece
  depois de 1990); pendência para a revisão.
- Nomes curtos da página de 1997/98 ("Pirates", "Stars", "Rollers", "Fighters", "Santos") e grafias com erro ("Yong
  Ones", "Life Lighters", "Tough & Go", "Oshakati C.") vão para o clube certo.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

WHK = ("Windhoek", "Khomas")
WVB = ("Walvis Bay", "Erongo")
SWA = ("Swakopmund", "Erongo")
TSU = ("Tsumeb", "Oshikoto")
OKA = ("Okahandja", "Otjozondjupa")
OTJ = ("Otjiwarongo", "Otjozondjupa")
GRO = ("Grootfontein", "Otjozondjupa")
OTA = ("Otavi", "Otjozondjupa")
OKK = ("Okakarara", "Otjozondjupa")
OUT = ("Outjo", "Kunene")
KHO = ("Khorixas", "Kunene")
OSH = ("Oshakati", "Oshana")
OND = ("Ondangwa", "Oshana")
RUN = ("Rundu", "Kavango East")
GOB = ("Gobabis", "Omaheke")
MAR = ("Mariental", "Hardap")
REH = ("Rehoboth", "Hardap")
KEE = ("Keetmanshoop", "Karas")
KAR = ("Karasburg", "Karas")
OSK = ("Oshikango", "Ohangwena")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {}
# país dos clubes que não são da Namíbia
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ---------------------------------------------------------------------------------------------------- Windhoek
    ("African Stars", r"african stars(?: windhoek)?$|stars$", WHK, 1900, 2100),
    ("Black Africa", r"black africa(?: fc| sc)?(?: windhoek)?$", WHK, 1900, 2100),
    ("Orlando Pirates de Windhoek", r"(?:namsea )?orlando pirates(?: fc| sc)?(?: windhoek)?$|pirates$", WHK, 1900, 2100),
    ("Ramblers de Windhoek", r"ramblers(?: fc)?(?: windhoek)?$", WHK, 1900, 2100),
    ("Civics", r"(?:fc )?civics(?: fc)?(?: windhoek)?$", WHK, 1900, 2023),
    ("Bucks Buccaneers", r"bucks buccaneers(?: fc)?$|(?:fc )?civics(?: fc)?(?: windhoek)?$", WHK, 2024, 2100),
    ("United Africa Tigers", r"(?:united )?africa tigers(?: fc)?(?: windhoek)?$|ua tigers$|tigers(?: fc)?(?: windhoek)?$|"
                             r"(?:(?:mukorob pelagic|pepsi|b s) |mp ?)tigers(?: windhoek)?$", WHK, 1900, 2100),
    ("Young Ones de Windhoek", r"(?:nashua )?yo?u?ng ones(?: fc)?(?: windhoek)?$", WHK, 1900, 2100),
    ("SK Windhoek", r"(?:sk|sport klub) windhoek(?: fc)?(?: windhoek)?$|skw$", WHK, 1900, 2100),
    ("Hotflames", r"(?:ndf )?hot ?flames(?: windhoek)?$", WHK, 1900, 2100),
    ("Hotspurs de Windhoek", r"hotspurs(?: fc)?(?: windhoek)?$", WHK, 1900, 2100),
    ("FC Ongos", r"(?:fc )?ongos(?: valley| sc)?$|tura magic(?: fc)?(?: windhoek)?$", WHK, 1900, 2100),
    ("UNAM", r"(?:pupkewitz )?unam(?: fc)?(?: windhoek)?$", WHK, 1900, 2100),
    ("Citizens de Windhoek", r"citizens(?: fc)?(?: windhoek)?$", WHK, 1900, 2100),
    ("Rebels de Windhoek", r"rebels(?: fc)?(?: khomasdal| windhoek)?$", WHK, 1900, 2100),
    ("Khomas NAMPOL", r"khomas nampol(?: fc)?(?: windhoek)?$", WHK, 1900, 2100),
    ("Nampol", r"nampol(?: fc)?$", WHK, 1900, 2000),
    ("Golden Rivers", r"golden rivers(?: windhoek)?$", WHK, 1900, 2100),
    ("Hungry Lions", r"hungry lions$", NADA, 1900, 2100),
    ("Sorrento Bucs", r"sorr?ento bucs$", NADA, 1900, 2100),
    ("Explorer XI", r"explorers? (?:xi|eleven)$", NADA, 1900, 2100),
    ("Challengers (Namíbia)", r"challengers$", NADA, 1900, 2100),   # (lca-1 tem um "Challengers"; sem cidade na página)
    # ---------------------------------------------------------------------------------------------------- Erongo
    ("Blue Waters", r"(?:tunacor |hs )?blue waters(?: fc)?(?: walvis bay| kuisebmund)?$", WVB, 1900, 2100),
    ("Eleven Arrows", r"eleven arrows(?: fc)?(?: walvis bay)?$|black arrows$|explorers eleven arrows$", WVB, 1900, 2100),
    ("Namib Woestyn", r"namib woestyn(?: walvis bay| kuisebmond)?$", WVB, 1900, 2100),
    ("Blue Boys de Swakopmund", r"(?:pc )?blue boys(?: fc)?(?: swakopmund)?$", SWA, 1900, 2100),
    # ------------------------------------------------------------------------------------------------------- Norte
    ("Chief Santos", r"(?:ms )?chief santos(?: fc)?(?: tsumeb)?$|santos$", TSU, 1900, 2100),
    ("Benfica de Tsumeb", r"benfica(?: fc)?(?: tsumeb)?$", TSU, 1900, 2100),
    # (o ogol chama o Okahandja United de 2018/19 de "Liverpool Okahandja", com o código do Liverpool; a RSSSF e a
    # Wikipédia dão o Okahandja United)
    ("Okahandja United", r"liverpool okahandja$", OKA, 2018, 2100),
    ("Liverpool de Okahandja", r"liverpool(?: skw)?(?: okahandja)?$|skw liverpool$", OKA, 1900, 2100),
    ("Okahandja United", r"okahandja united(?: fc)?(?: okahandja)?$", OKA, 1900, 2100),
    ("Life Fighters", r"(?:ofc |fire )?life [fl]ighters(?: fc)?(?: otjiwarongo)?$|fighters$", OTJ, 1900, 2100),
    ("Mighty Gunners", r"mighty gunners(?: fc)?(?: otjiwarongo)?$|gunners$", OTJ, 1900, 2100),
    ("Chelsea de Grootfontein", r"chelsea(?: fc)?(?: grootfontein)?$", GRO, 1900, 2100),
    ("Touch & Go", r"to?u[cg]h (?:and )?go(?: fc)?(?: otavi)?$", OTA, 1900, 2100),
    ("Okakarara Young Warriors", r"okakarara young warriors(?: fc)?$", OKK, 1900, 2100),
    ("Golden Bees", r"golden bees(?: fc)?(?: outjo)?$", OUT, 1900, 2100),
    ("Robber Chanties", r"robber chanties(?: fc)?(?: khorixas| outjo)?$", KHO, 1900, 2100),
    ("Oshakati City", r"oshakati(?: city| c)?(?: fc)?(?: oshakati)?$", OSH, 1900, 2100),
    ("Young Chiefs de Oshakati", r"young chiefs(?: fc)?(?: oshakati)?$", OSH, 1900, 2100),
    ("King Kauluma Palace", r"(?:king kauluma|kk) palace(?: fc)?(?: ondangwa)?$", OND, 1900, 2100),
    ("Eeshoke Chula Chula", r"(?:eeshoke )?chula chula(?: fc)?$", OSK, 1900, 2100),
    ("Cuca Tops", r"cuca tops(?: fc)?(?: rundu)?$", RUN, 1900, 2100),
    ("Rundu Chiefs", r"rundu chiefs(?: fc)?(?: rundu)?$", RUN, 1900, 2100),
    ("United Stars de Rundu", r"united stars(?: fc)?(?: rundu)?$", RUN, 1900, 2100),
    ("Julinho Athletic", r"julinho(?: sporting| athletic)?(?: fc)?(?: rundu)?$", RUN, 1900, 2100),
    # ------------------------------------------------------------------------------------------------------- Sul
    ("Desert Rollers", r"desert rollers(?: gobabis)?$|rollers$", GOB, 1900, 2100),
    ("My Dae Chiefs", r"m[ay]e? dae chiefs(?: gobabis)?$", GOB, 1900, 2100),
    ("Young African de Gobabis", r"young africans?(?: fc)?(?: gobabis)?$", GOB, 1900, 2100),
    ("Bee Bob Brothers", r"bee bob brothers(?: marienthal| mariental)?$", MAR, 1900, 2100),
    ("Friends de Rehoboth", r"friends(?: fc)?(?: rehoboth)?$", REH, 1900, 2100),
    ("Deportivo Alaves de Rehoboth", r"deportivo alaves(?: rehoboth)?$", REH, 1900, 2100),
    ("Flamingoes de Rehoboth", r"flamingoe?s(?: fc)?(?: rehoboth)?$", REH, 1900, 2100),
    ("Fedics United", r"fedics united(?: keetmanshoop)?$", KEE, 1900, 2100),
    ("Young Brazilians", r"young brazilians(?: fc)?(?: karasburg)?$", KAR, 1900, 2100),
]

CLUBES: dict[str, tuple[str, str]] = {nome: lugar for nome, _, lugar, _, _ in _DADOS}
REGRAS: list[tuple[str, str, int, int]] = [(rx, nome, a0, a1) for nome, rx, _, a0, a1 in _DADOS]


def _regra(k: str, ano: int) -> str | None:
    for rx, nome, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.match(rf"^(?:{rx})", k):
            return nome
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido). O parêntese do fim
    ("Black Africa (Windhoek)") vale primeiro como parte do nome; sem regra assim, sai."""
    if not nome:
        return None
    if nome.strip() in EXATOS:
        return EXATOS[nome.strip()] or None
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"\s*\(\?!?\)", "", nome)
    nome = re.sub(r"[*.]+$", "", nome).strip()
    if cidade:
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s+(FC|SC|C)$", "", nome)
    return _regra(chave(nome), ano)
