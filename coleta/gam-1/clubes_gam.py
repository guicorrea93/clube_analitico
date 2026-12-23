"""Identidade dos clubes da Gâmbia: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Real de Banjul", "Gambia Ports Authority",
  "Gambia Armed Forces"); nomes genéricos levam a cidade ("Banjul Hawks", "Starlight Banjul", "Young Africans de
  Banjul", o Young Africans da tan-1 é outro; "Fortune de Farato", "Falcons de Abuko", "Elite United de Banjul", "NPE de
  Sukuta", "Interior de Serrekunda").
- Um clube só, pela lista de títulos da RSSSF (gambchamp.html) e pelas notas das páginas:
  - Gambia Ports Authority = GPA = Ports = Ports Authority: a nota [+] da lista ("around 1988/89, the club ceased to exist
    ... in 1996(?), Falcons FC ... were transformed to GPA FC") conta os 6 títulos juntos (decisão do Guilherme,
    23/12/2026); o Falcons FC (Abuko) da 1ª divisão de 2021/22 em diante é outro clube;
  - Adonis = Arrance ("called Arrance until 1967"; 1967/68: "Adonis FC (changed name from Arrance FC)");
  - Real de Banjul = Real = Benson and Hedges (1967/68: "Real FC (formerly Benson and Hedges)");
  - Starlight Banjul = Starlight Gunners = SL Gunners = Starlight/Gunners;
  - Africell = Sait Matty (2009: "on Apr 8 Africell-Sait Matty FC changed name to Africell FC"; o nome de exibição é o
    último);
  - Banjul Hawks = Hawks; Gambia Armed Forces = Armed Forces = GAF; Samger = Cherno Samba Academy ("Cherno Samba Academy
    (SAMGER FC)", 2006); Sea View = Seaview; Bakau Katchikally Milan = BK Milan; Today Makes Tomorrow = TMT; Medina United
    Academy = Medina United Football Academy; Flamenins = Flamemins (a grafia das páginas de 2002 e 2003);
    White Phantoms = Phantoms (1974/75); NPE de Sukuta = Sukuta Tigers ("Sukuta Tigers (promoted) [aka NPE Sukuta]",
    1997/98); Latdior = SK Jaiteh ("Latdior FC (Bakau) [aka SK Jaiteh FC]", 1999/00).
- Separados (sem nota que os ligue): o Mass Sosseh e o Joggifans de 1994/95 (os dois estão na tabela; a nota da página,
  "Bombada FC, Joggifans FC changed its name to Mass Sosseh FC", ela mesma diz "appears to make little sense") e o Bombada
  de Brikama de 2014/15 em diante.
- Nomes do ogol: "Gambia Ports Auth", "Dutch Lions" (o Gambian Dutch Lions) e "Sporting Real FC" (o Elite United de
  2021/22: os 19 jogos que o ogol tem batem em data e placar com os do Elite United na RSSSF).
- Os parênteses com a cidade ("Wallidan (Banjul)", "Steve Biko (Bakau)", "Fortune (Farato)") saem; o Wallidan aparece
  como "(Bakau)" de 2018/19 em diante, é o mesmo clube.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

BJL = ("Banjul", "Banjul")
BAK = ("Bakau", "Kanifing")
SKD = ("Serrekunda", "Kanifing")
KAN = ("Kanifing", "Kanifing")
MAN = ("Manjai", "Kanifing")
TAL = ("Tallinding", "Kanifing")
JES = ("Jeshwang", "Kanifing")
BRK = ("Brikama", "West Coast")
SUK = ("Sukuta", "West Coast")
FAR = ("Farato", "West Coast")
ABU = ("Abuko", "West Coast")
WEL = ("Wellingara", "West Coast")
LAM = ("Lamin", "West Coast")
FRB = ("Faraba", "West Coast")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {}
# país dos clubes que não são da Gâmbia
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ---------------------------------------------------------------------------------------------------- Banjul
    ("Wallidan", r"wallidan(?: fc)?(?: banjul| bakau)?$", BJL, 1900, 2100),
    ("Real de Banjul", r"real(?: de)?(?: banjul)?(?: fc)?$|benson and hedges$", BJL, 1900, 2100),
    ("Gambia Ports Authority", r"(?:gambia )?ports?(?: auth(?:ority)?)?(?: fc)?(?: banjul)?$|gpa(?: fc)?$", BJL, 1900, 2100),
    ("Banjul Hawks", r"(?:banjul )?hawks(?: fc)?(?: banjul)?$|hakws$", BJL, 1900, 2100),
    ("Gambia Armed Forces", r"(?:gambia )?armed forces(?: fc)?(?: banjul)?$|gaf(?: fc)?$", BJL, 1900, 2100),
    ("Starlight Banjul", r"(?:starlight(?: gunners)?|sl gunners|starlight g)(?: fc)?(?: banjul)?$|"
                         r"starlight gunners fc$", BJL, 1900, 2100),
    ("Gamtel", r"gamtel(?: fc)?(?: banjul)?$", BJL, 1900, 2100),
    ("Mass Sosseh", r"mass sosseh(?: fc)?(?: banjul)?$", BJL, 1900, 2100),
    ("Flamenins", r"flame[nm]ins(?: fc)?(?: banjul)?$|flamines$", BJL, 1900, 2100),
    ("Augustinians", r"augustinians(?: fc)?(?: banjul| bathurst)?$", BJL, 1900, 2100),
    ("Adonis", r"adonis(?: fc)?(?: banjul| bathurst)?$|arrance(?: fc)?$", BJL, 1900, 2100),
    ("White Phantoms", r"(?:white )?phantoms(?: fc)?$", BJL, 1900, 2100),
    ("Young Africans de Banjul", r"young africans?(?: fc)?(?: banjul)?$", BJL, 1900, 2100),
    ("Banjul United", r"banjul united(?: fc)?$|banjul utd$", BJL, 1900, 2100),
    ("Elite United de Banjul", r"elite united(?: fc)?(?: banjul)?$", BJL, 1900, 2100),
    # (o ogol chama o Elite United de 2021/22 de "Sporting Real FC": os 19 jogos batem em data e placar)
    ("Elite United de Banjul", r"sporting real(?: fc)?$", BJL, 2021, 2021),
    ("Waa Banjul", r"waa banjul(?: fc)?$", BJL, 1900, 2100),
    # ---------------------------------------------------------------------------------------- Kanifing (KMC)
    ("Steve Biko", r"(?:steve )?biko(?: fc)?(?: bakau)?$", BAK, 1900, 2100),
    ("Africell", r"sait matty(?: fc)?(?: bakau)?$|africell(?: sait matty)?(?: fc)?$", BAK, 1900, 2100),
    ("Bakau United", r"bakau u(?:nited|td)?(?: fc)?(?: bakau)?$", BAK, 1900, 2100),
    ("Sea View", r"sea ?view(?: fc)?(?: fajara bakau)?$", BAK, 1900, 2100),
    ("Latdior", r"lat ?dior(?: fc)?(?: bakau)?$|sk jaiteh(?: fc)?$", BAK, 1900, 2100),
    ("Bakau Katchikally Milan", r"bakau katchikally milan(?: bakau)?$|bk milan$", BAK, 1900, 2100),
    ("Kaira Silo", r"(?:fc )?kair[ao] silo(?: fc)?(?: jeshwang they| jeshwang)?$", JES, 1900, 2100),
    ("Tallinding United", r"tallinding(?: united)?(?: fc)?$", TAL, 1900, 2100),
    ("Samger", r"samger(?: fc)?(?: kanifing)?$|cherno samba academy(?: samger fc)?$", KAN, 1900, 2100),
    ("Interior de Serrekunda", r"interior(?: fc)?(?: serrekunda west| serrekunda)?$", SKD, 1900, 2100),
    ("Serekunda United", r"ser+ekunda united(?: fc)?$", SKD, 1900, 2100),
    ("Marimoo", r"marimoo(?: fc)?(?: manjai)?$", MAN, 1900, 2100),
    ("Team Rhino", r"team ?rhino(?: fc)?(?: manjai)?$", MAN, 1900, 2100),
    # ------------------------------------------------------------------------------------------------- West Coast
    ("Brikama United", r"brikama united(?: fc)?$|brikama utd$", BRK, 1900, 2100),
    ("Bombada", r"bombada(?: fc)?(?: brikama)?$", BRK, 1900, 2100),
    ("Saraba", r"saraba(?: fc)?(?: brikama)?$", BRK, 1900, 2100),
    ("NPE de Sukuta", r"npe(?: sukuta)?$|sukuta tigers$", SUK, 1900, 2100),
    ("Fortune de Farato", r"fortune(?: fc)?(?: farato)?$", FAR, 1900, 2100),
    ("Falcons de Abuko", r"falcons(?: fc)?(?: abuko)?$", ABU, 2000, 2100),
    ("PSV Wellingara", r"psv wellingara(?: fc)?$", WEL, 1900, 2100),
    ("Medina United Academy", r"medina united(?: football)?(?: academy)?(?: fc)?(?: lamin village)?$", LAM, 1900, 2100),
    ("Gambian Dutch Lions", r"(?:the )?(?:gambian )?dutch lions(?: fc)?(?: faraba)?$", FRB, 1900, 2100),
    # --------------------------------------------------------------------------------------------- outras regiões
    ("BST Galaxy", r"bst galaxy(?: fc)?(?: jarra)?$", ("Jarra", "Lower River"), 1900, 2100),
    ("Hart Academy", r"hart academy(?: fc)?(?: soma)?$", ("Soma", "Lower River"), 1900, 2100),
    ("Today Makes Tomorrow", r"today makes tomorrow(?: fc)?$|tmt(?: fc)?$", NADA, 1900, 2100),
    ("Greater Tomorrow", r"greater tomorrow(?: football academy| fa)?(?: fc)?$", NADA, 1900, 2100),
    ("Joggifans", r"joggifans(?: fc)?$", NADA, 1900, 2100),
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
    ("Wallidan (Banjul)", "Fortune (Farato)") vale primeiro como parte do nome; sem regra assim, sai."""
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
