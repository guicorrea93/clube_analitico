"""Identidade dos clubes de Seicheles: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o da lista de campeões da RSSSF (seychamp.html) ou o mais usado pelas tabelas recentes da RSSSF
  ("Saint Michel United", "Côte d'Or FC", "Saint Louis Suns United"); nome genérico ou que já existe em outro país leva a
  cidade ("Red Star de Anse-aux-Pins", "The Lions de Cascade", "Santos de Baie Sainte Anne") ou, sem cidade conhecida,
  o país ("Rovers (Seicheles)", "Falcons (Seicheles)").
- Separados, como na lista da RSSSF e na decisão do Guilherme (24/12, opção A): o Saint Louis (até 2006), o Sunshine e o
  Saint Louis Suns United ("Saint Louis and Sunshine merged into Saint Louis Suns United before the start of the 2007
  season"); o Mont Fleuri dos títulos de 1982 e 1984 (time de distrito; também 1988 e 1990), o Foresters (Mont Fleuri) e
  o Mont Fleuri FC de 2022/23; o time de distrito de Anse-aux-Pins (1988 e 1990) e os dois clubes em que ele se partiu no
  fim de 1993 (o Red Star e o Saint Michel United, nota da lista).
- Um só, pelas notas das páginas: Super Magic Brothers = Seychelles Marketing Board = SMB ("Seychelles Marketing Board
  were renamed Super Magic Brothers", 2009); Red Star Defence Forces = RSDF = Red Star DF = Defence Forces FC ("after
  promotion, SPDF merged with third level Red Star into RSDF (Red Star Defence Forces)", 2016; "Red Star Defence Forces
  were renamed Defence Forces FC", 2022/23) — separado do Red Star de Anse-aux-Pins (1994 a 2007), porque a nota fala de
  um Red Star da 3ª divisão; Saint John Bosco = Bosco FC (Pointe La Rue; "Saint John Bosco promoted", 2019/20, e "Bosco
  FC (Pointe La Rue)" em 2020/21); Light Stars = Lightstars (Grande Anse); Saint Michel United = Saint Michel FC (o mesmo
  clube de Anse-aux-Pins: a página troca o nome em 2017); Ascot = Ascot United; Rivière Anglaise = English River ("[aka
  English River]", 1999); Northern Dynamo = Northern Dynamos; Baie Sainte Anne 96ers = BSA 96ers = Ste Anne 96ers.
- Os times de distrito da era da regionalização (1982 a 1992) com o mesmo nome de um clube depois de 1993 (Saint Louis,
  Plaisance, Bel Air, Beau Vallon, Rivière Anglaise, Anse Royale) são o mesmo: a lista da RSSSF conta os títulos do Saint
  Louis de 1979 a 1994 juntos. O Mont Fleuri é a exceção (decisão do Guilherme).
- Nomes do ogol: "Saint Louis FC" de 2010 em diante é o Saint Louis Suns United; "Red Star Anse" de 2017 em diante é o
  Red Star Defence Forces; "Saint Michel" e "Saint John Bosco" (o Bosco FC de 2021/22).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

# (cidade ou distrito, ilha)
VIC = ("Victoria", "Mahé")
AAP = ("Anse-aux-Pins", "Mahé")
LPA = ("La Passe", "La Digue")
ARE = ("Anse Réunion", "La Digue")
PRA = ("", "Praslin")
NADA = ("", "")


def _m(lugar: str) -> tuple[str, str]:
    return (lugar, "Mahé")


# grafias que não são clube: ficam de fora (o adversário sem nome de 1999, "St Louis  2-0 [?]")
EXATOS: dict[str, str] = {n: "" for n in ("[?]", "?", "[unknown]")}
# país dos clubes que não são de Seicheles
PAIS: dict[str, str] = {}

_SAINT = r"(?:saint|st)"

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ------------------------------------------------------------------------------------------------ Victoria
    ("Saint Louis FC", rf"{_SAINT} louis(?: fc)?(?: victoria)?$", VIC, 1900, 2006),
    ("Saint Louis Suns United", rf"{_SAINT} louis suns(?: u| united)?(?: fc)?(?: victoria)?$|{_SAINT} louis(?: fc)?$",
     VIC, 2007, 2100),
    ("Sunshine SC", r"sunshine(?: sc)?(?: victoria)?$", VIC, 1900, 2006),
    ("Super Magic Brothers", r"super magic brothers(?: victoria)?$|smb$|seychelles marketing board(?: victoria)?$",
     VIC, 1900, 2100),
    ("Ascot United", r"ascot(?: united)?(?: fc)?(?: victoria)?$", VIC, 1900, 2100),
    ("Victoria City", r"victoria city$", VIC, 1900, 2100),
    ("Mont Fleuri", r"mont fleuri(?: victoria)?$", VIC, 1900, 1993),
    # ---------------------------------------------------------------------------------------------- Anse-aux-Pins
    ("Saint Michel United", rf"{_SAINT} michel(?: united)?(?: fc)?(?: anse aux pins)?$", AAP, 1994, 2100),
    ("Red Star de Anse-aux-Pins", r"red star(?: fc)?(?: anse aux pins)?$", AAP, 1994, 2010),
    ("Anse-aux-Pins", r"anse aux pins$", AAP, 1900, 1993),
    # ------------------------------------------------------------------------------------------------ resto de Mahé
    ("Red Star Defence Forces", r"red star (?:df|defence forces)$|rsdf$|defence forces(?: fc)?$|red star anse$",
     NADA, 2011, 2100),
    # (a Wikipédia fr de 2022/23 em diante: "Foresters Mont Fleuri FC", "Foresters MFFC")
    ("Foresters", r"foresters(?: fc)?(?: mont fleuri)?(?: fc| football club)?$|foresters mffc$", _m("Mont Fleuri"),
     1994, 2100),
    ("Mont Fleuri FC", r"mont fleuri(?: fc)?$", _m("Mont Fleuri"), 1994, 2100),
    ("Northern Dynamo", r"northern dynamos?(?: fc)?(?: glacis)?$", _m("Glacis"), 1900, 2100),
    ("Plaisance FC", r"plaisance(?: fc)?(?: plaisance)?$", _m("Plaisance"), 1900, 2100),
    ("The Lions de Cascade", r"(?:the )?lions?(?: fc)?(?: cascade)?$", _m("Cascade"), 1900, 2100),
    ("LMS United", r"lms united(?: fc)?(?: cascade)?$", _m("Cascade"), 1900, 2100),
    ("Saint Francis de Baie Lazare", rf"{_SAINT} francis(?: fc)?(?: baie lazare)?$", _m("Baie Lazare"), 1900, 2100),
    ("Saint Roch United", rf"{_SAINT} roch(?: united)?(?: fc)?(?: bel ombre)?$", _m("Bel Ombre"), 1900, 2100),
    ("Saint John Bosco", rf"(?:{_SAINT} john )?bosco(?: fc)?(?: pointe la rue)?$", _m("Pointe La Rue"), 1900, 2100),
    ("PTL Bazar Brothers", r"(?:ptl )?bazar brothers(?: pointe la rue)?$", _m("Pointe La Rue"), 1900, 2100),
    ("Real Maldives de Anse Etoile", r"real maldives(?: fc)?(?: anse etoile)?$", _m("Anse Etoile"), 1900, 2100),
    ("Au Cap", r"au cap(?: fc)?$", _m("Au Cap"), 1900, 2100),
    ("Bel Air", r"bel air(?: fc)?$", _m("Bel Air"), 1900, 2100),
    ("Anse Royale", r"anse royale(?: fc| su)?(?: anse royale)?$", _m("Anse Royale"), 1900, 2100),
    ("Western Tigers de Anse Boileau", r"western tigers(?: fc)?(?: anse boileau)?$", _m("Anse Boileau"), 1900, 2100),
    ("Quincy FC", r"quincy(?: fc)?$", NADA, 1900, 2100),
    ("Glacis", r"glacis(?: fc)?$", _m("Glacis"), 1900, 2100),
    ("Port Glaud", r"port glaud$", _m("Port Glaud"), 1900, 2100),
    ("Beau Vallon", r"beau vallon(?: fc)?$", _m("Beau Vallon"), 1900, 2100),
    ("Mont Buxton", r"mont buxton$", _m("Mont Buxton"), 1900, 2100),
    ("Rivière Anglaise", r"riviere anglaise$|riv anglaise$|english river$", _m("Rivière Anglaise"), 1900, 2100),
    ("Bel Ombre", r"bel ombre$", _m("Bel Ombre"), 1900, 2100),
    ("Grand Anse", r"grand anse$", ("Grand Anse", ""), 1900, 2100),
    ("Rovers (Seicheles)", r"rovers$", NADA, 1900, 2100),
    ("Falcons (Seicheles)", r"falcons$", NADA, 1900, 2100),
    # ----------------------------------------------------------------------------------------------------- La Digue
    ("La Passe FC", r"la passe(?: fc)?(?: la passe)?$", LPA, 1900, 2100),
    ("Anse Réunion FC", r"anse r[eu]+nion(?: fc)?(?: anse reunion)?$|anse reunion$", ARE, 1900, 2100),
    # ------------------------------------------------------------------------------------------------------ Praslin
    ("Côte d'Or FC", r"cote d ?or(?: fc)?(?: praslin)?$", PRA, 1900, 2100),
    ("Light Stars", r"light ?stars?(?: fc)?(?: grande? anse)?$", ("Grande Anse", "Praslin"), 1900, 2100),
    ("Revengers", r"revengers(?: fc)?(?: praslin)?$", PRA, 1900, 2100),
    ("Santos de Baie Sainte Anne", r"santos(?: fc)?(?: baie sainte anne)?$", ("Baie Sainte Anne", "Praslin"), 1900, 2100),
    ("Baie Sainte Anne 96ers", r"(?:baie )?(?:sainte|ste) anne(?: 96(?:ers)?)?(?: praslin)?$|bsa 96ers$",
     ("Baie Sainte Anne", "Praslin"), 1900, 2100),
    ("Survivors", r"survivors(?: praslin island| praslin)?$", PRA, 1900, 2100),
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
    ("Saint Louis (Victoria)", "Côte d'Or (Praslin)") vale primeiro como parte do nome; sem regra assim, sai."""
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
