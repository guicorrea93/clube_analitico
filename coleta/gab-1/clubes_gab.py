"""Identidade dos clubes do Gabão: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF ("FC 105", "Mangasport", "Stade Mandji", "O'Mbilia Nzami").
- Os que mudaram de nome são um só, pelas notas da lista de campeões da RSSSF (gabchamp.html) e das páginas de
  temporada:
  FC 105 = ASMO / AS Militaire Omnisports = Football Canon 105 ("Army club FC 105 were temporarily known as ASMO"; "On
  this season FC 105 plays under name of ASMO", 1989/90 a 1993); JAC = AS OPRAG ("At the end of the season AS OPRAG
  changed name to Jeunesse Athletic Club", 1987/88; a lista: "JAC ... were also known at times as AS Douanes and AS
  Oprag"); Mbilinga FC = Shellsport FC = Shell FC ("Mbilinga was the team of the Shell Oil Company and were known as
  Shell FC until 1992"; 1991/92: "Shellsport Mbilinga FC"; 1993: "Shellsport desappeared from it name"); O'Mbilia Nzami =
  USM ("USM (Union Sportive Mbila Nzambi), now known as OM (O'Mbilia Nzami)"); Delta Téléstar = Delta Sports FC = Delta
  FC = AS OPT ("AS OPT (aka Delta FC)", 1986/87; "Promoted: Delta FC (sponsored by Gabon Télécom)", 2003; "Delta
  Téléstar Gabon Télécom FC is the team from Société Gabonaise des Télécommunications", 2006) = En Avant Estuaire FC
  ("Téléstar were supposedly forcibly relegated by FIFA decision but reappeared 2009/10 as En Avant Estuaire FC",
  2008/09); Stade Mandji = Royal FC ("On Jan 20 Royal FC changed name to Stade Mandji", 2005); Sogéa FC = Faucons FC
  ("Sogéa FC renamed Faucons FC", 2013/14); AS Pélican = Lambaréné AC ("AS Pélican were renamed Lambaréné AC",
  2022/23); JS Libreville = Ndella Energie ("Jeunesse Sportive de Libreville is the new name of promoted Ndella
  Energie", 2002); Vautour Club Mangoungou = V. Club = Vautour Club (Libreville) (o mesmo nome, da mesma cidade: Mangoungou é
  um bairro de Libreville).
- Separados (sem nota que os ligue): o AS Douanes de 1989/90 e 1990/91 e o JAC (os dois jogam a liga de 1989/90 e a de
  1990/91); o ASCM (AS des Commerçants de Mounana, de Moanda, 2007/08 a 2008/09) e o CF Mounana (Centre de Formation de
  Mounana, de Libreville, na 2ª divisão em 2007/08 e na 1ª de 2009/10 em diante); o Stade Mandji e o Olympique de Mandji
  (2015 a 2018); o POG FC (2013/14 e 2015) e o Port-Gentil FC (2016/17); o US Oyem e o Oyem AC (2018 em diante); o
  Royal FC de 2005 (o Stade Mandji) e o Royal SC de Mouila (2010/11); o Franceville FC (2006/07) e os outros clubes de
  Franceville.
- Nomes curtos que dependem do ano: "Delta" é o Delta Téléstar; "Oyem" sozinho (2012/13 a 2015) é o US Oyem; "OM"
  (2012/13) é o O'Mbilia Nzami; "Royal" (2005) é o Stade Mandji; "Mounana" sozinho (2012/13 em diante) é o CF Mounana.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

LBV = ("Libreville", "Estuaire")
OWE = ("Owendo", "Estuaire")
AKA = ("Akanda", "Estuaire")
POG = ("Port-Gentil", "Ogooué-Maritime")
FCV = ("Franceville", "Haut-Ogooué")
MOA = ("Moanda", "Haut-Ogooué")
BAK = ("Bakoumba", "Haut-Ogooué")
BON = ("Bongoville", "Haut-Ogooué")
OYE = ("Oyem", "Woleu-Ntem")
BIT = ("Bitam", "Woleu-Ntem")
MIT = ("Mitzic", "Woleu-Ntem")
LAM = ("Lambaréné", "Moyen-Ogooué")
MOU = ("Mouila", "Ngounié")
FOU = ("Fougamou", "Ngounié")
TCH = ("Tchibanga", "Nyanga")
MAY = ("Mayumba", "Nyanga")
LAS = ("Lastoursville", "Ogooué-Lolo")
KOU = ("Koulamoutou", "Ogooué-Lolo")
MAK = ("Makokou", "Ogooué-Ivindo")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {n: "" for n in ("[?]", "?")}
# país dos clubes que não são do Gabão
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ------------------------------------------------------------------------------------------- Libreville (Estuaire)
    ("FC 105", r"(?:fc|f|football canon|f canon|football club|as militaire omnisports|asmo)(?: fc)? 105(?: libreville)?$|"
               r"asmo(?: fc 105| football canon 105)?(?: libreville)?$|as militaire omnisports(?: fc 105)?(?: libreville)?$|"
               r"(?:football )?canon 105(?: libreville)?$", LBV, 1900, 2100),
    ("O'Mbilia Nzami", r"(?:union sportive )?o ?mbilia ?n ?zami(?: librev(?:ille)?)?$|o ?mbilanziami$|om$|"
                       r"usm(?: libreville)?$|union sportive mbila ?n ?zambi$|union sportive mbilanzambi$|"
                       r"us mbilanzambi$|union sportive mbila n ?ziami$", LBV, 1900, 2100),
    ("Anges ABC", r"anges(?: abc)?(?: libreville)?$", LBV, 1900, 2100),
    ("CSB", r"csb(?: libreville)?$|cercle sporti[fv] batav[ée]a(?: libreville)?$", LBV, 1900, 2100),
    ("CAP Owendo", r"capo(?: libreville)?$|cap owendo$", OWE, 1900, 2100),
    ("Vautour Club Mangoungou", r"(?:v|vc|vautour)(?: club)?(?: mangoungou)?(?: libreville)?$|mangoungou$|"
                                r"ao vautour(?: libreville)?$", LBV, 1900, 2100),
    ("Ndzimba FC", r"n?d?zimba(?: fc)?(?: libreville)?$", LBV, 1900, 2100),
    ("JS Libreville", r"ndella(?: energie)?(?: libreville)?$", LBV, 1900, 2100),   # (o Ndella Energie, até 2001)
    ("Locomotive FC", r"locomotive(?: fc)?(?: libreville)?$", LBV, 1900, 2100),
    ("OS Libreville", r"osl(?: libreville)?$|olympique sportif(?: de)? libreville$", LBV, 1900, 2100),
    ("AC Ayina", r"acal(?: libreville)?$|athletic club ayina(?: de)?(?: libreville)?$", LBV, 1900, 2100),
    ("Delta Téléstar", r"delta(?: sports?)?(?: fc)?(?: libreville)?$|(?:delta )?t[ée]l[ée]stars?(?: gabon t[ée]l[ée]com)?(?: fc)?"
                       r"(?: libreville)?$|gabon telecom(?: fc)?$|as opt$|en avant estuaire(?: fc)?$", LBV, 1900, 2100),
    # (a página não dá a cidade; "AS Douanes" já é o da Mauritânia, mtn-1, e o do Níger, nig-1: o país vai no nome)
    ("AS Douanes (Gabão)", r"(?:as )?douanes$", NADA, 1900, 2100),
    ("Stade d'Akébé", r"(?:cs )?(?:stade )?(?:d ?)?akebe(?: libreville)?$", LBV, 1900, 2100),
    ("AS Scolaire", r"(?:as )?scolaire(?: libreville)?$", LBV, 1900, 2100),
    ("TP Akwembé", r"(?:tp|tout puissant) akwembe(?: libreville)?$|akwembe$", LBV, 1900, 2100),
    ("Cercle Mbéri Sportif", r"(?:ao )?(?:cercle|cs) mb\W?e?ri?e?(?: sportif)?(?: libreville)?$|(?:ao )?cms$", LBV, 1900, 2100),
    ("JS Libreville", r"(?:js|jsl|jeunesse sportive)(?: de)?(?: libreville)?$", LBV, 1900, 2100),
    ("Sogéa FC", r"sogea(?: fc)?(?: libreville)?$|faucons(?: fc)?(?: libreville)?$", LBV, 1900, 2100),
    ("Missile FC", r"missiles?(?: fc)?(?: libreville)?$", LBV, 1900, 2100),
    ("CF Mounana", r"(?:cf )?mounana(?: libreville)?$|centre de formation de mounana$", LBV, 2009, 2100),
    ("Sapins FC", r"(?:fc )?sapins(?: fc)?(?: libreville)?$", LBV, 1900, 2100),
    ("Akanda FC", r"akanda(?: fc)?(?: libreville)?$", AKA, 1900, 2100),
    ("CS Bendjé", r"(?:cs|centre sportif)(?: de)? bendje$|bendje$", POG, 1900, 2100),
    # ----------------------------------------------------------------------------------- Port-Gentil (Ogooué-Maritime)
    ("AS Sogara", r"(?:as )?sogara(?: port gentil)?$", POG, 1900, 2100),
    ("Pétrosport", r"petro ?sport(?: port gentil)?$", POG, 1900, 2100),
    ("JAC", r"jac$|jeunesse athletic club(?: port gentil| libreville)?$|(?:as )?oprag(?: port gentil)?$", POG, 1900, 2100),
    ("Mbilinga FC", r"(?:shellsport )?mbilinga(?: fc)?(?: libreville| port gentil)?$|shell(?:sport)?(?: fc)?(?: port gentil)?$",
     POG, 1900, 2100),
    ("US Raponda", r"(?:us )?raponda(?: port gentil)?$", POG, 1900, 2100),
    ("Aigles Verts", r"aigles verts(?: port gentil)?$", POG, 1900, 2100),
    ("Stade Mandji", r"(?:as )?stade mandji(?: port gentil| pt gentil)?$|royal(?: fc)?$", POG, 1900, 2100),
    ("Olympique de Mandji", r"olymp(?:ique)?(?: de)? mandji(?: port gentil)?$", POG, 1900, 2100),
    ("AS Solidarité", r"(?:as )?solidarite(?: port gentil)?$", POG, 1900, 2100),
    ("POG FC", r"pog(?: fc)?(?: port gentil)?$", POG, 1900, 2100),
    ("Port-Gentil FC", r"port gentil(?: fc)?(?: port gentil)?$", POG, 1900, 2100),
    # --------------------------------------------------------------------------------------------------- Haut-Ogooué
    ("Mangasport", r"(?:as )?manga ?s?port(?: moanda| libreville)?$", MOA, 1900, 2100),
    ("AS Commerçants de Mounana", r"ascm$|as des commercants de mounana$|association sportive des commercants de mounana$",
     MOA, 1900, 2100),
    ("Télésport", r"telesport(?: bakoumba)?$", BAK, 1900, 2100),
    ("ENSP", r"ensp(?: franceville)?$", FCV, 1900, 2100),
    ("Franceville FC", r"franceville(?: football club| fc)?$", FCV, 1900, 2100),
    ("Racing Club de Masuku", r"racing club de masuku$|rc masuku$", FCV, 1900, 2100),
    ("Nguen'Asuku FC", r"nguen ?asuku(?: fc)?(?: franceville)?$", FCV, 1900, 2100),
    ("Ogooué FC", r"ogooue(?: fc)?(?: franceville)?$", FCV, 1900, 2100),
    ("AC Bongoville", r"(?:ac )?bongoville(?: bongoville)?$", BON, 1900, 2100),
    # ---------------------------------------------------------------------------------------------------- Woleu-Ntem
    ("US Bitam", r"(?:us|union sportive)(?: de)? bitam(?: bitam)?$|bitam$|usb$", BIT, 1900, 2100),
    ("US Oyem", r"(?:us|union sportive)(?: d ?| )oyem(?: oyem| uso)?$|uso(?: oyem)?$", OYE, 1900, 2100),
    ("US Oyem", r"oyem$", OYE, 2012, 2015),
    ("Oyem AC", r"oyem (?:ac|athletic club)(?: oyem)?$", OYE, 1900, 2100),
    ("FC Doumayekou", r"(?:fc )?doumayekou(?: oyem)?$", OYE, 1900, 2100),
    ("FC 120", r"fc 120(?: oyem)?$", OYE, 1900, 2100),
    ("AS Mitzic", r"(?:as|association sportive)(?: de)? mitzic$|mitzic$", MIT, 1900, 2100),
    # -------------------------------------------------------------------------------------------------- Moyen-Ogooué
    ("AO Evizo", r"(?:ao|a olympique) evizo(?: lambarene)?$|evizo$", LAM, 1900, 2100),
    ("Ntsa Igali", r"n(?:ts|st)a igali(?: lambarene)?$", LAM, 1900, 2100),
    ("AS Pélican", r"(?:as )?pelican(?: lambarene)?$|lambarene(?: ac)?$", LAM, 1900, 2100),
    ("Stade Migovéen", r"(?:stade )?migoveen(?: lambarene)?$", LAM, 1900, 2100),
    ("Adouma FC", r"adouma(?: fc)?(?: lambarene)?$", LAM, 1900, 2100),
    # ------------------------------------------------------------------------------------------------ Ngounié e Nyanga
    ("Stade Mbombey", r"(?:stade )?mbombe[yt](?: mouila| de la ngounie)?$", MOU, 1900, 2100),
    ("Variété Athletic Club", r"vac$|variete athletic club(?: de)?(?: mouila)?$", MOU, 1900, 2100),
    ("Royal SC Mouila", r"royal sc(?: de)? mouila$", MOU, 1900, 2100),
    ("AS Dikaki", r"(?:as )?dikaki(?: fougamou)?$", FOU, 1900, 2100),
    ("Munadji 76", r"munadj?i(?: 76)?(?: tchibanga)?$", TCH, 1900, 2100),
    ("AS Surprise", r"(?:as )?surprise(?: tchibanga)?$", TCH, 1900, 2100),
    ("Stade Nynois", r"stade nynois(?: tchibanga)?$", TCH, 1900, 2100),
    ("Océan Club", r"ocean club(?: mayoumba| mayumba| nyanga)?$", MAY, 1900, 2100),
    # ----------------------------------------------------------------------------------- Ogooué-Lolo e Ogooué-Ivindo
    ("Wongosport", r"wongo ?s?port(?: lastoursville| libreville)?$", LAS, 1900, 2100),
    ("Lozo Sport", r"lozo sport(?: fc)?(?: lastourville| lastoursville)?$", LAS, 1900, 2100),
    ("Bouenguidi Sport", r"bouenguidi(?: sport| fc)?(?: koulamoutou)?$", KOU, 1900, 2100),
    ("Aigles de Bélinga", r"aigles?(?: de)? belinga(?: makokou)?$|aigles belinga$|belinga$", MAK, 1900, 2100),
    # ----------------------------------------------------------------------------------------------- cidade não sabida
    ("AS Lowe", r"as lowe$", NADA, 1900, 2100),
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
    ("FC 105 (Libreville)", "Aigles (Bélinga)") vale primeiro como parte do nome; sem regra assim, sai."""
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
