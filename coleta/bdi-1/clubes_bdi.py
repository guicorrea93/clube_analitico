"""Identidade dos clubes do Burundi: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Vital'ô", "Inter Star", "Aigle Noir de
  Makamba"); os nomes genéricos levam a cidade ("Inter FC de Bujumbura", "Olympic Star de Muyinga", "Royal FC de
  Muramvya", "Santos de Cibitoke"), porque há clubes com o mesmo nome em outros países (Aigle Noir no Haiti, Royal FC
  em Burkina Faso, Espoir FC no Níger, Santos em vários).
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (buruchamp.html) e pelas notas das páginas
  ("renamed", "merged into", "full name"), e pela decisão do Guilherme (23/12/2026, opção A):
  Vital'ô = TP Bata (1971; "[*V] Vital'ô were founded as Rwanda Sport FC in 1957, changed name to ALTECO from 1962 to
  1965, to Tout Puissant Bata from 1966 to 1970 ..."; a lista: "21 Vital'ô [includes TP Bata 1971]"); Maniema
  Fantastique = Maniema = Maniema FC ("7 Maniema (Fantastique)"); LLB S4A = LLB Académic = Académic ("[*] full name
  Lydia Ludic Burundi Académic", 2009; "LLB Académic were renamed LL S4A FC (Lydia Ludic Burundi Sport 4 Africa)",
  2014/15; a lista: "LLB S4A FC [includes LLB Académic]") = LLB Amasipiri ("LLBS4 Africa were renamed LLB Amasipiri",
  2022/23); Athlético Olympique = Atlético = Athlético Academy ("Athlético Olympique remained at the top level (as
  Athlético Academy)", 2019/20) = Athlético New Oil ("Athlético Academy and New Oil FC merged into Athlético New Oil
  FC", 2021/22; a Wikipédia en liga o Athlético New Oil ao artigo do Atlético Olympic); Bujumbura City = Les Guêpiers
  du Lac ("Les Guêpiers du Lac were apparently renamed Bujumbura City", 2014/15); Magara Star = Nyanza United ("Nyanza
  United were renamed Magara Star", 2016/17); Ngozi City (Muremera) = Olympic Muremera ("Olympic Muremera apparently
  relocated and were renamed Ngozi City FC", 2016/17); BG Green Maze = BG Green Farmers (2025/26); Flambeau de l'Est
  (o "Ubumwe Academy FC" de 2022/23); BS Dynamik = Burundi Sports Dynamic (o campeão de 1972: a Wikipédia en liga os
  dois ao mesmo artigo, "Burundi Sport Dynamik New Look").
- Separados: Inter FC e Inter Star; o Espoir de 1969 (Bujumbura) e o Espoir de Gatumba (Mutimbuzi, 2010 a 2013/14); o
  Le Messager de Ngozi e o de Bujumbura (os dois na mesma liga de 2014/15 a 2017/18); o Ngozi City de 2016/17 a
  2018/19 (o ex-Olympic Muremera) e o de 2024/25 em diante ("promoted side Lumière (Ngozi) were renamed Ngozi City");
  o Flambeau de l'Est (Ruyigi) e o Flambeau du Centre (Gitega); o Etoile de l'Est (Ruyigi, 2008) e o Flambeau de
  l'Est; a Académie Tchité e o LLB Académic; Les Jeunes Athlétiques ("possibly a new name for Académie Tchité FC", sem
  certeza) e a Académie Tchité; Magara Star e Magara Young Boys.
- Nomes do ogol: "AO Bujumbura" (o Athlético Olympique), "Sports Dynamic" (o BS Dynamik), "Le Messager Ngosi", "Royal De
  Muramvya", "Académie Deira", "Green Farmers" (o BG Green Maze), "Bumamuru FC", "Vital´O FC".

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

BUJ = ("Bujumbura", "Bujumbura Mairie")
GIT = ("Gitega", "Gitega")
NGO = ("Ngozi", "Ngozi")
MUY = ("Muyinga", "Muyinga")
MAK = ("Makamba", "Makamba")
RUY = ("Ruyigi", "Ruyigi")
RUM = ("Rumonge", "Rumonge")
CIB = ("Cibitoke", "Cibitoke")
KAY = ("Kayanza", "Kayanza")
MUR = ("Muramvya", "Muramvya")
BUB = ("Bubanza", "Bubanza")
GAT = ("Gatumba", "Bujumbura Rural")
KAN = ("Kanyosha", "Bujumbura Rural")
NYA = ("Nyanza-Lac", "Makamba")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {}
# país dos clubes que não são do Burundi
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ------------------------------------------------------------------------------------------------- Bujumbura
    ("Vital'ô", r"(?:tp |tout puissant )?bata$|vital ?o(?: fc)?$", BUJ, 1900, 2100),
    ("Inter Star", r"(?:as )?inter ?stars?(?: fc)?$", BUJ, 1900, 2100),
    ("Inter FC de Bujumbura", r"inter(?: fc)?$", BUJ, 1900, 2100),
    ("Maniema Fantastique", r"maniema(?: fc| fantastique(?: express)?)?$", BUJ, 1900, 2100),
    ("Prince Louis", r"prince louis(?: football club| fc)?(?: bwagasore| rwagasore)?$", BUJ, 1900, 2100),
    ("Athlético Olympique", r"(?:athl?|atl)etico(?: olympi+(?:c|que)(?: fc)?| academy| new oil(?: fc)?)?$|"
                            r"olympic athl?etico$|ao bujumbura$", BUJ, 1900, 2100),
    ("LLB S4A", r"(?:llb )?academic$|llb (?:s4a(?: fc)?|amasipiri(?: fc)?)$|amasipiri(?: never give up)?$", BUJ, 1900, 2100),
    ("Académie Tchité", r"acad[ei]mi?[ce] tchite(?: fc)?$", BUJ, 1900, 2100),
    ("Muzinga", r"muzinga(?: fc)?$", BUJ, 1900, 2100),
    ("Stella Matutina", r"stella matutina(?: fc)?$", BUJ, 1900, 2100),
    ("Espoir de Bujumbura", r"espoir$", BUJ, 1900, 1990),
    ("BS Dynamik", r"(?:burundi )?(?:bs |sports? )dynami[ck](?: new look)?$|burundi sports dynamic$", BUJ, 1900, 2100),
    ("Bujumbura City", r"bujumbura city(?: fc)?$|les guepiers du lac$", BUJ, 1900, 2100),
    ("Le Messager de Bujumbura", r"(?:le )?messager (?:b ?bura|bujumbura)$", BUJ, 1900, 2100),
    ("Le Messager de Ngozi", r"(?:le )?messager(?: fc)?(?: de)? ngo[sz]i$|le messager$", NGO, 1900, 2100),
    ("Flamengo de Ngagara", r"flam[ei]ngo(?: de ngagara)?$", BUJ, 1900, 2100),
    ("Union Sporting de Bujumbura", r"union sporting$", BUJ, 1900, 2100),
    ("Les Jeunes Athlétiques", r"(?:les )?jeunes athletiques$", BUJ, 1900, 2100),
    ("Les Lierres", r"les lierres(?: fc)?$", BUJ, 1900, 2100),
    ("Rukinzo", r"rukinzo(?: fc)?$", BUJ, 1900, 2100),
    ("Kamenge", r"kamenge(?: fc)?$", BUJ, 1900, 2100),
    ("Alsafa Onze Africain", r"alsafa onze africains?$", BUJ, 1900, 2100),
    ("Nile Olympic", r"nile olympic$", BUJ, 1900, 2100),
    ("Telaviv", r"telaviv(?: fc)?$", BUJ, 1900, 2100),
    ("Deira Academy", r"deira academy(?: fc)?$|academie deira$", BUJ, 1900, 2100),
    ("Elite de Bujumbura", r"elite(?: fc)?$", BUJ, 1900, 2100),
    ("Africa Sport de Bujumbura", r"africa sports?$", BUJ, 1900, 2100),
    ("Renaissance de Bujumbura", r"renaissance$", BUJ, 1900, 2100),
    ("FC Barcelone de Bujumbura", r"(?:fc )?barcelon[ea]$", BUJ, 1900, 2100),
    ("Rumuri", r"(?:universitaire )?rumuri$", BUJ, 1900, 2100),
    ("Burundi Direct", r"burundi direct$", BUJ, 1900, 2100),
    ("FC Touba de Bujumbura", r"(?:fc )?touba$", BUJ, 1900, 2100),
    ("Lorenzia", r"lorenzia$", BUJ, 1900, 2100),
    ("Brother's Men", r"brother ?s men$", BUJ, 1900, 2100),
    ("Chanic", r"chanic$", BUJ, 1900, 2100),
    ("Arabica", r"(?:fc )?arabica$", BUJ, 1900, 2100),
    # ----------------------------------------------------------------------------------------------- Bujumbura Rural
    ("Espoir de Gatumba", r"espoir(?: de gatumba)?$", GAT, 1991, 2100),
    ("Delta Star de Gatumba", r"delta(?: star)?(?: de)?(?: gatumba)?$", GAT, 1900, 2100),
    ("Volontaires de Kanyosha", r"volontaires?(?: de)?(?: kanyosha)?$", KAN, 1900, 2100),
    # --------------------------------------------------------------------------------------------------- interior
    ("Aigle Noir de Makamba", r"aigle noir(?: cs| fc)?(?: de)?(?: makamba)?$", MAK, 1900, 2100),
    ("Flambeau de l'Est", r"flambeau de l ?est$", RUY, 1900, 2100),
    ("Flambeau du Centre", r"flambeau du centre(?: fc)?$", GIT, 1900, 2100),
    ("Etoile de l'Est de Ruyigi", r"etoile de l ?est$", RUY, 1900, 2100),
    ("Tigre Noir de Ruyigi", r"tigre noir(?: fc)?(?: ruyigi)?$", RUY, 1900, 2100),
    ("Musongati", r"musongati(?: fc)?$", GIT, 1900, 2100),
    ("Zèbres de Gitega", r"zebres?(?: de)?(?: gitega)?$", GIT, 1900, 2100),
    ("Garage Express", r"garage express(?: fc)?$", GIT, 1900, 2100),
    ("Olympic Star de Muyinga", r"olympi(?:c|que) star$", MUY, 1900, 2100),
    ("Ngozi City (Muremera)", r"olympic muremera$|ngozi city(?: fc)?$", NGO, 1900, 2020),
    ("Ngozi City", r"ngozi city(?: fc)?$|lumiere(?: fc)?$", NGO, 2021, 2100),
    ("AS Freedom de Muremera", r"(?:as )?freedom$", ("Muremera", "Ngozi"), 1900, 2100),
    ("Kayanza United", r"kayanza united$", KAY, 1900, 2100),
    ("Top Junior", r"top junior(?: fc)?$", KAY, 1900, 2100),
    ("Royal FC de Muramvya", r"royal(?: fc| de muramvya)?$", MUR, 1900, 2100),
    ("Royal Vision 2026", r"royal vision(?: 2026)?$", NADA, 1900, 2100),
    ("Wazee de Rumonge", r"wazee(?: fc)?$", RUM, 1900, 2100),
    ("Les Crocos de Rumonge", r"(?:les )?crocos(?: fc)?$", RUM, 1900, 2100),
    ("Les Eléphants de Bubanza", r"(?:les )?elephants(?: fc)?$", BUB, 1900, 2100),
    ("Bumamuru", r"bumamuru(?: standard)?(?: fc)?$", CIB, 1900, 2100),
    ("Rusizi de Cibitoke", r"rusizi(?: fc)?$", CIB, 1900, 2100),
    ("Santos de Cibitoke", r"santos$", CIB, 1900, 2100),
    ("Magara Star", r"magara star$|nyanza united$|abawigeze(?: fc)?$", NYA, 1900, 2100),
    ("Magara Young Boys", r"magara young boys$", ("Buganda", "Cibitoke"), 1900, 2100),
    ("Moso Sugar", r"moso sugar(?: company)?$", ("Butemba", ""), 1900, 2100),
    ("BG Green Maze", r"(?:bg )?green (?:maze|farmers)(?: fc)?$", NADA, 1900, 2100),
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
    ("Le Messager (Ngozi)", "Espoir (Mutimbuzi)") vale primeiro como parte do nome; sem regra assim, sai."""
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
    nome = re.sub(r"\s+(FC|SC|C|CS)$", "", nome)
    return _regra(chave(nome), ano)
