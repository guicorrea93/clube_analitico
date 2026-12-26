"""Identidade dos clubes de Burkina Faso: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("ASFA-Yennenga", "Rail Club du Kadiogo", "US
  Forces Armées"). As páginas usam muito as siglas ("EFO", "ASFA/Y", "USFA", "RCK", "RCB", "ASFB", "USCO", "JCB").
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (burkfchamp.html: "[includes Jeanne d'Arc]",
  "[includes ASFAN and USFAN]"; decisão do Guilherme, 23/12/2026) e pelas notas das páginas:
  ASFA-Yennenga = Jeanne d'Arc ("Founded in 1947 as Jeanne d'Arc. Later renamed to ASFA-Yennenga", 2007/08); US Forces
  Armées = ASFAN = USFAN = AS Forces Armées ("Older names ASFAV, ASFAN, ASFAP and USFAN", 2007/08); Rail Club du Kadiogo
  = ASRAN ("Founded in 1967 as ASFRAN. In 1989 was renamed to RC Kadiogo", 2007/08: o "ASRAN (Ouagadougou)" de 1988/89
  é o clube da Régie Abidjan-Niger, a ferrovia, de Ouagadougou; a página de 1988/89 diz que o ASRAN não entrou em
  1989/90 e dá o Rail Club Kadiogo como promovido); Bouloumpoukou FC = BPS ("BPS later known as BPFC", 1989/90); US
  Comoé = USM Banfora ("USCO  Union Sportive des Miniers de Banfora", 2002); AS Koupèla = AS Kouritenga ("AS Koupèla
  aka AS Kourittenga", 2009/10); Commune FC = CF Ouagadougou ("CFO"); Majestic SC de Pô = Majestic SC (Saponé) (o mesmo
  nome, em temporadas seguidas; a página não diz da mudança).
- Identidades conferidas na pesquisa de fontes de 25/12/2026: confirmadas o Majestic SC de Pô = o de Saponé (Burkina24,
  11/12/2017) e o AS Kouritenga = AS Koupèla; com confiança média, ASFA-Yennenga = Jeanne d'Arc e USFA = ASFAN.
- Siglas que dependem do ano: "JCB" é o JC Boulkiende (Koudougou) em 1997/98 (a tabela da poule B) e o Jeunesse Club de
  Bobo-Dioulasso nos outros anos (o de 1997/98 pode ser o Jeunesse Club: fica para a revisão, ver explicacoes.py); o "USC Ouagadougou" de 1998/99 (sigla USCO nos jogos) é o US Comoé (os 12 de 2000 são
  os de 1998/99 sem o Boulgou, rebaixado, e com o USO, promovido; em 2000 a tabela dá "US de la Comoé (Banfora)
  [USCO]"); o "Bongo Sports (Bobo-Dioulasso)" de 1997/98 é o Bobo Sport (não há outro clube com o nome; a copa da mesma
  página: "Bobo Sports (Dioulasso)"); "UFSA" (1997/98) é o USFA digitado errado; "ASFA" sozinho, entre parênteses
  ("AS Forces Armees Ouagadougou (ASFA)", 1990/91), é o USFA (o ASFA-Yennenga é a linha de cima).
- Nomes com a cidade (o mesmo nome já está em outro pacote): AS Douanes de Ouagadougou (há AS Douanes no gab-1, no
  mtn-1 e no nig-1) e AS Police de Ouagadougou (no mli-1 e no nig-1); Étoile Filante de Ouagadougou é o nome oficial (o
  Étoile Filante de Lomé é do Togo).
- Separados (sem nota que os ligue): o Stade Yatenga (até 1996) e o US Yatenga ("Merger between Stade Yatenga and a
  smaller team", 2007/08: clube novo, de 1997/98 em diante); o Espoirs de Sanmatenga (1988/89 e 1989/90) e o Sanmatenga
  FC (o "SFC Kaya" de 1991/92 e de 2004/05 em diante); o Olympic du Nahouri (Pô) e o Majestic SC.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

OUA = ("Ouagadougou", "Centre")
BOB = ("Bobo-Dioulasso", "Hauts-Bassins")
BAN = ("Banfora", "Cascades")
NIA = ("Niangoloko", "Cascades")
KDG = ("Koudougou", "Centre-Ouest")
OHG = ("Ouahigouya", "Nord")
TEN = ("Tenkodogo", "Centre-Est")
KPL = ("Koupèla", "Centre-Est")
KAY = ("Kaya", "Centre-Nord")
TOU = ("Tougan", "Boucle du Mouhoun")
BOR = ("Boromo", "Boucle du Mouhoun")
DED = ("Dédougou", "Boucle du Mouhoun")
PO = ("Pô", "Centre-Sud")
SAP = ("Saponé", "Centre-Sud")
FAD = ("Fada N'Gourma", "Est")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {}
# país dos clubes que não são de Burkina Faso
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # -------------------------------------------------------------------------------------------------- Ouagadougou
    # (o US Forces Armées antes do ASFA-Yennenga: "AS Forces Armees Ouagadougou (ASFA)", 1990/91)
    ("US Forces Armées", r"(?:as|us|union sportive)(?: des)? forces? arm(?:ee|e)s?(?: nationale?s?)?(?: ouagadougou)?"
                         r"(?: asfa?n?| usfa)?$|usfan?(?: ouagadougou)?$|ufsa$|asfan$", OUA, 1900, 2100),
    ("US Forces Armées", r"association sportive forces arme national(?: asfan)?$", OUA, 1900, 2100),
    ("ASFA-Yennenga", r"asfa ?(?:y|yennenga)(?: ouagadougou)?$|as(?: du)? faso yennenga(?: ouagadougou)?$|"
                      r"jeanne d ?arc$", OUA, 1900, 2100),
    ("Étoile Filante de Ouagadougou", r"etoile filante(?: de)?(?: ouagadougou)?(?: efo)?$|efo$|ef ouagadougou$", OUA,
     1900, 2100),
    ("Rail Club du Kadiogo", r"(?:rail club|rc)(?: du)? kadiogo(?: ouagadougou)?(?: rck)?$|rck$|asran(?: ouagadougou)?$",
     OUA, 1900, 2100),
    ("US Ouagadougou", r"(?:us|union sportive)(?: de)? ouagadougou(?: uso)?$|uso(?: ouagadougou)?$|union sportive uso$",
     OUA, 1900, 2100),
    # (o ogol chama o US Ouagadougou de "Ouagadougou" na 2014/15)
    ("US Ouagadougou", r"ouagadougou$", OUA, 2014, 2014),
    ("Santos FC", r"(?:fc )?santos(?: fc)?(?: ouagadougou)?$", OUA, 1900, 2100),
    ("AS Sonabel", r"(?:as|association sportive)(?: de la)? sonabel(?: ouagadougou)?$|sonabel$", OUA, 1900, 2100),
    ("Commune FC", r"commune(?: fc| football club)?(?: ouagadougou)?$|cfo$|cf ouagadougou$", OUA, 1900, 2100),
    ("Canon du Sud", r"canon du sud(?: ouagadougou)?$", OUA, 1900, 2100),
    ("KOZAF", r"kozaf(?: ouagadougou)?$|centre kozaf$", OUA, 1900, 2100),
    ("AS Police de Ouagadougou", r"(?:as )?police(?: ouagadougou)?$", OUA, 1900, 2100),
    ("Salitas FC", r"salitas(?: fc)?(?: ouagadougou)?$", OUA, 1900, 2100),
    ("AS Douanes de Ouagadougou", r"(?:as )?douanes?(?: ouagadougou)?$", OUA, 1900, 2100),
    ("Léopards Saint-Camille", r"leopards(?: (?:de )?saint camille)?(?: ouagadougou)?$", OUA, 1900, 2100),
    ("Réal du Faso", r"real du faso(?: ouagadougou)?$", OUA, 1900, 2100),
    ("CFFEB", r"cffeb(?: ouagadougou)?$|cf espoirs de burkina$", OUA, 1900, 2100),
    # ---------------------------------------------------------------------------------------------- Bobo-Dioulasso
    ("ASF Bobo-Dioulasso", r"asfb(?: bobo dioulasso)?$|asf bobo(?: dioulasso)?$|as fonctionnaires?(?: de)? bobo ?"
                           r"(?:dioulasso|diolasso)?(?: asfb)?$|(?:as|association sportive) des fonctionnaires(?: de)?"
                           r"(?: bobo dioulasso)?$", BOB, 1900, 2100),
    ("RC Bobo-Dioulasso", r"(?:racing club|rc)(?: de)?(?: bobo ?(?:dioulasso|diolasso)?)?(?: bobo)?(?: dioulas)?"
                          r"(?: rcb)?$|rcb$", BOB, 1900, 2100),
    ("USFRAN", r"usfran(?: bobo dioulasso)?$|us fran$|usfr abidjan niger$", BOB, 1900, 2100),
    ("Silures", r"silures(?: bobo dioulasso)?$", BOB, 1900, 2100),
    ("Bobo Sport", r"bobo s(?:ports?)?(?: bobo dioulasso)?$|bongo(?: sports)?(?: bobo dioulasso)?$", BOB, 1900, 2100),
    ("JC Boulkiende", r"jcb$|jc boulkiende(?: koudougou)?$", KDG, 1997, 1997),
    ("Jeunesse Club de Bobo-Dioulasso", r"jeunesse club(?: de)?(?: bobo dioulasso)?(?: jcb)?$|jcb(?: bobo dioulasso)?$",
     BOB, 1900, 2100),
    ("US Cheminots", r"us cheminots(?: bobo dioulasso)?(?: uscb)?$|uscb$", BOB, 1900, 2100),
    ("Kiko FC", r"kiko(?: fc)?(?: bobo dioulasso)?(?: kfc)?$", BOB, 1900, 2100),
    ("AS Maya", r"(?:as )?maya(?: bobo dioulasso)?$", BOB, 1900, 2100),
    ("AJEB", r"ajeb(?: de)?(?: bobo dioulasso)?$", BOB, 1900, 2100),
    ("Rahimo FC", r"rahimo(?: fc)?(?: bobo dioulasso)?$", BOB, 1900, 2100),
    ("Royal FC", r"royal(?: fc)?(?: bobo dioulasso)?$", BOB, 1900, 2100),
    ("Vitesse FC", r"vitesse(?: fc)?(?: bobo dioulasso)?$", BOB, 1900, 2100),
    # ------------------------------------------------------------------------------------------------- outras cidades
    ("US Comoé", r"(?:us|union sportive)(?: de la)? comoe(?: banfora)?$|usco(?: banfora)?$|usm banfora(?: usmb)?$|"
                 r"usc ouagadougou$", BAN, 1900, 2100),
    ("Sporting des Cascades", r"sp(?:orting)?(?: f(?:ootball)?)?(?: des)? cascades(?: niangoloko| de tenakourou)?$|"
                              r"sfc tenakourou$", NIA, 1900, 2100),
    ("ASEC Koudougou", r"asec(?: k| koudougou)?(?: koudougou)?$|aseck(?: koudougou)?$|as des employes et commercants"
                       r"(?: de)? koudougou$", KDG, 1900, 2100),
    ("Bouloumpoukou FC", r"(?:bps )?bouloum ?poukou(?: sport)?(?: fc)?(?: koudougou)?$|bpfc$|bps(?: koudougou)?$", KDG,
     1900, 2100),
    ("Stade Yatenga", r"stade yatenga(?: ouahigouya)?$", OHG, 1900, 1996),
    ("US Yatenga", r"(?:us|union sportive)(?: du)? yatenga(?: ouahigouya)?$|usy$", OHG, 1900, 2100),
    ("Obri Sports", r"obri sports?(?: ouahigou?r?ya)?$", OHG, 1900, 2100),
    ("Boulgou FC", r"(?:fc )?boulgou(?: fc)?(?: tenkodogo)?$", TEN, 1900, 2100),
    ("AS Koupèla", r"(?:as )?koupela(?: koupela)?$|as kouritt?enga(?: koupela)?$", KPL, 1900, 2100),
    ("Espoirs de Sanmatenga", r"espoirs?(?: de)? sanmatenga(?: kaya)?$", KAY, 1900, 2100),
    ("Sanmatenga FC", r"sanmatenga(?: fc)?(?: kaya)?$|sfc kaya$", KAY, 1900, 2100),
    ("Sourou Sport", r"sourou sport(?: tougan)?$", TOU, 1900, 2100),
    ("Sama Sport", r"sama sport(?: boromo)?$", BOR, 1900, 2100),
    ("Bankuy Sport", r"bankuy sport(?: de)?(?: dedougou)?$", DED, 1900, 2100),
    ("Olympic du Nahouri", r"olympi(?:c|que)(?: du)?(?: nahouri)?(?: po)?$", PO, 1900, 2100),
    ("Majestic SC", r"majestic(?: sc| fc)?(?: de)?(?: po| sapone)?$", SAP, 1900, 2100),
    ("Nalambou FC", r"(?:fc )?nalambou(?: fc)?(?: fada n ?gourma)?$", FAD, 1900, 2100),
    ("Manga", r"manga$", NADA, 1900, 2100),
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
    ("Etoile Filante (Ouagadougou)", "Etoile Filante Ouagadougou (EFO)") vale primeiro como parte do nome; sem regra
    assim, sai (também o parêntese cortado, "Racing Club Bobo (Bobo-Dioulas", 2011/12)."""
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
    nome = re.sub(r"\s*\([^)]*\)?\s*$", "", nome)
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s+(FC|SC)$", "", nome)
    return _regra(chave(nome), ano)
