"""Identidade dos clubes do Congo (Brazzaville): cada grafia de cada fonte (RSSSF, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome mais usado (a RSSSF recente), com a cidade quando o nome se repete no país ou em outro
  ("Inter Club de Brazzaville", "Inter Club de Dolisie", "AS Cheminots de Pointe-Noire", "AS Cheminots de Dolisie",
  "CARA" (Brazzaville) e "CARA de Djambala", "AS Police de Brazzaville");
- as páginas abreviam e mudam a grafia ("Etoile", "Diables", "Patronage", "Inter", "SMO", "JSB", "ASP", "EPB", "SUCO",
  "V. Club", "Mancha"): cada grafia na regra do clube; "Inter Club B/D/N" (2009) = de Brazzaville, Dolisie, Nkayi;
- o mesmo clube com outro nome é um só (decisão D-29 a): V.Club Mokanda = Victoria Club Mokanda = Vita Club Mokanda ("[includes
  Victoria Club]" na lista); CS La Mancha = Manchester ("Cercle Sportif La Mancha (aka Manchester)"); Tongo FC = Tongo FC
  Jambon = FC Jambon; AS Ponténégrine = ASP; JS Bougainvillées = JSB; Saint Michel de Ouenzé = SMO; Union Sport Mbingui =
  Union Sport = US Mbingui; AS Jeunesse Unie de Kintélé = AS JUK; Arc-en-Ciel Morandzambé = ACM;
- AS Kondzo = FC Kondzo (decisão D-103) e TP Zala = Arc-en-Ciel Morandzambé ("renamed", kong2010), nome de época no
  nomes_fonte; o "Abeilles [Lékana]" de 2003 é o Abeilles de Lékana (D-104 a);
- ficaram separados (sem fonte que os junte): Elecsport de Bouansa (1985 a 1991) e Elecsport de Nkayi (2003, 2005)
  (decisão D-104 b); Olympic de Nkayi, de Pokola, de Mouyondzi e Olympic Vision;
- "Olympic" e "CARA" sozinhos em 2002 e 2003: vão no Edicao.nomes.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

BZV = ("Brazzaville", "Brazzaville")
PNR = ("Pointe-Noire", "Pointe-Noire")
DOL = ("Dolisie", "Niari")
NKY = ("Nkayi", "Bouenza")
OYO = ("Oyo", "Cuvette")
OWA = ("Owando", "Cuvette")
EWO = ("Ewo", "Cuvette-Ouest")
OUE = ("Ouesso", "Sangha")
IMP = ("Impfondo", "Likouala")
SIB = ("Sibiti", "Lékoumou")
DJA = ("Djambala", "Plateaux")
KIN = ("Kinkala", "Pool")
MAD = ("Madingou", "Bouenza")
NADA = ("", "")

_A = r"(?:(?:as|ac|fc|cs|us|js|club|cf|tp|la|les?) )?"     # sigla do começo ("AS", "FC", "CS")
_C = r"(?: (?:de |d )?(?:brazzaville|pointe ?noire|dolisie|nkayi|oyo))?"   # cidade do fim (opcional)
# nome de exibição -> regex (sobre a chave do nome, com o parêntese da cidade quando há), cidade e região, anos
_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # --- os de nome repetido (o mais específico primeiro)
    ("AS Cheminots de Dolisie", r"(?:as )?cheminots? (?:de )?dolisie$", DOL, 1900, 2100),
    ("AS Cheminots de Pointe-Noire", r"(?:as )?cheminots?(?: (?:de )?pointe ?noire)?$", PNR, 1900, 2100),
    ("Inter Club de Dolisie", r"inter(?: ?club)?(?: de)? (?:dolisie|d)$", DOL, 1900, 2100),
    ("Inter Club de Nkayi", r"inter(?: ?club)?(?: de)? (?:nkayi|n)$", NKY, 1900, 2100),
    ("Inter Club d'Ewo", r"inter(?: ?club)? d (?:ewo|evo)(?: evo)?$", EWO, 1900, 2100),
    ("Inter Club d'Owando", r"inter(?: ?club)? d owando$", OWA, 1900, 2100),
    ("Inter Club de Gamboma", r"inter(?: ?club)? de gamboma$", ("Gamboma", "Plateaux"), 1900, 2100),
    ("Inter Club de Kinkala", r"inter(?: ?club)? de kinkala$", KIN, 1900, 2100),
    ("Inter Club de Ouesso", r"inter(?: ?club)? (?:de )?ouesso$", OUE, 1900, 2100),
    ("Inter Club de Pointe-Noire", r"inter(?: ?club)? (?:de )?pointe ?noire$", PNR, 1900, 2100),
    ("Inter Club de Brazzaville", r"inter(?: ?club)?(?: (?:de )?(?:brazzaville|b))?$", BZV, 1900, 2100),
    ("CARA de Djambala", r"cara (?:lekana )?(?:de )?djambala$", DJA, 1900, 2100),
    ("CARA", r"cara(?: (?:de )?brazzaville)?$|club athletique renaissance aiglon(?: (?:de )?brazzaville)?$", BZV, 1900, 2100),
    ("Etoile d'Impfondo", r"etoile d impfondo$", IMP, 1900, 2100),
    ("Etoile d'Owando", r"etoile d owando$", OWA, 1900, 2100),
    ("Etoile du Congo de Brazzaville", r"(?:fc )?etoile(?: du congo)?" + _C + "$", BZV, 1900, 2100),
    ("Patronage d'Impfondo", r"patronage d(?:e)? impfondo$", IMP, 1900, 2100),
    ("Patronage Sainte-Anne", r"patronage(?: s(?:ainte)? ?anne)?" + _C + "$", BZV, 1900, 2100),
    ("Espérance du Pool", r"diables noires esperance du pool$", ("", "Pool"), 1900, 2100),
    ("Diables Noirs", r"(?:csm )?diables(?: noirs)?" + _C + "$", BZV, 1900, 2100),
    ("Saint Michel de Loukoléla", r"saint michel de loukolela$", ("Loukoléla", "Cuvette"), 1900, 2100),
    ("Saint-Michel de Madingou", r"saint michel de madingou$", MAD, 1900, 2100),
    ("Saint Michel de Ouenzé", r"(?:saint|st) michel (?:de |d ?)ouenze(?: smo)?" + _C + "$|smo$", BZV, 1900, 2100),
    ("Olympic de Nkayi", r"olympi(?:c|que)(?: de)? nkayi$", NKY, 1900, 2100),
    ("Olympic de Pokola", r"olympi(?:c|que)(?: de)? pok[ao]la(?: ouesso)?$", ("Pokola", "Sangha"), 1900, 2100),
    ("Olympic de Mouyondzi", r"olympic de mouyondzi$", ("Mouyondzi", "Bouenza"), 1900, 2100),
    ("Olympic Vision", r"olympic vision$", NADA, 1900, 2100),
    ("AS Police de Brazzaville", r"(?:as )?police" + _C + "$", BZV, 1900, 2100),
    # --- os outros
    ("V.Club Mokanda", r"(?:v|victoria|vita) ?club(?: ?mokanda)?" + _C + "$", PNR, 1900, 2100),
    ("CS La Mancha", r"(?:cs |cf )?(?:la )?mancha" + _C + "$|cercle sportif la mancha(?: aka manchester)?$|manchester" + _C + "$",
     PNR, 1900, 2100),
    ("Tongo FC", r"tongo(?: fc)?(?: jambon)?$|(?:fc )?jambon$", BZV, 1900, 2100),
    ("AS Ponténégrine", r"(?:as )?pontenegrine(?: asp)?" + _C + "$|as ?p(?: de pointe ?noire)?$", PNR, 1900, 2100),
    ("JS Bougainvillées", r"(?:js )?(?:jeunesse sportive )?(?:les )?bougainvillees?(?: jsb)?" + _C + "$|jsb(?: de pointe ?noire)?$",
     PNR, 1900, 2100),
    ("Union Sport Mbingui", r"(?:union|us)(?: sport)?(?: mbingui)?(?: brazzaville)?$", BZV, 1900, 2100),
    ("AS Jeunesse Unie de Kintélé", r"(?:as )?(?:jeunesse unie de kintele|juk)$", ("Kintélé", "Pool"), 1900, 2100),
    # (TP Zala = Arc-en-Ciel Morandzambé: "[*] TP Zala were renamed Arc-en-Ciel Morandzambé", kong2010; troca só de nome,
    # D-29 a, CGO1-014; "TP Zala" fica como nome de época no nomes_fonte)
    ("Arc-en-Ciel Morandzambé", r"arc en ciel morandzambe(?: acm)?$|acm$|(?:tp|tout puissant) zala(?: de brazzaville)?$", BZV,
     1900, 2100),
    ("AC Léopards de Dolisie", r"(?:ac )?leopards?(?: (?:de )?dolisie)?$", DOL, 1900, 2100),
    ("AS Otohô", r"(?:as )?otoho(?: d oyo)?$", OYO, 1900, 2100),
    # (o "Abeilles ... [Lékana]" de 2003, dos Plateaux, é outro clube: decisão D-104 a, CGO1-016; vai pelo Edicao.nomes)
    ("Abeilles de Lékana", r"abeilles (?:de )?lekana$", ("Lékana", "Plateaux"), 1900, 2100),
    ("Abeilles", r"(?:fc )?abeilles(?: fc)?" + _C + "$", PNR, 1900, 2100),
    ("Kotoko Mfoa", r"kotoko(?: de)?(?: mfoa)?" + _C + "$", BZV, 1900, 2100),
    ("Telesport", r"telesport" + _C + "$", BZV, 1900, 2100),
    ("US Comirail", r"(?:us )?comirail(?: makabana)?$", ("Makabana", "Niari"), 1900, 2100),
    ("AS Mif", r"(?:as )?mif(?: mfouati)?$", ("Mfouati", "Bouenza"), 1900, 2100),
    ("Petrosport", r"petrosport" + _C + "$", PNR, 1900, 2100),
    ("Unisport", r"unisport$", NADA, 1900, 2100),
    ("Elecsport de Bouansa", r"elecsport bouansa$", ("Bouansa", "Bouenza"), 1900, 2100),
    ("Elecsport de Nkayi", r"elec ?sport(?: de)?(?: nkayi)?$", NKY, 1900, 2100),
    ("EPB", r"e ?p ?b(?: pointe ?noire)?$", PNR, 1900, 2100),
    ("AS Kronembourg", r"(?:as )?kronembourg" + _C + "$", PNR, 1900, 2100),
    ("CS Kahounga", r"(?:cs )?kahounga$", NADA, 1900, 2100),
    ("SUCO Nkayi", r"(?:as )?suco(?: nkayi)?$", NKY, 1900, 2100),
    ("AS Mbako", r"(?:as )?mbako" + _C + "$", BZV, 1900, 2100),
    ("Munisport", r"munisport(?: atlantic)?" + _C + "$", PNR, 1900, 2100),
    ("Pigeon Vert", r"pigeon vert(?: de)?" + _C + "$", PNR, 1900, 2100),
    ("Socobois", r"socobois(?: de)?" + _C + "$", DOL, 1900, 2100),
    ("Régie Financière de Sibiti", r"regie fin(?:anciere)?(?: de)?(?: sibiti)?$", SIB, 1900, 2100),
    ("Tout Puissant Mystère", r"(?:tp|tout puissant) mystere(?: de brazzaville)?$", BZV, 1900, 2100),
    ("Club 57", r"club 57" + _C + "$", BZV, 1900, 2100),
    ("FAC Sport de Makabana", r"fac sport(?: de makabana)?$", ("Makabana", "Niari"), 1900, 2100),
    ("FC Bilombé", r"(?:fc )?bilombe" + _C + "$", PNR, 1900, 2100),
    ("US Saint-Pierre", r"(?:us )?saint pierre" + _C + "$", PNR, 1900, 2100),
    ("Nico-Nicoyé", r"nico nicoye" + _C + "$", PNR, 1900, 2100),
    ("JS Talangaï", r"(?:js|jeunesse sportive de) talangai$", BZV, 1900, 2100),
    ("JS Poto-Poto", r"(?:js )?poto poto$", BZV, 1900, 2100),
    # (AS Kondzo = FC Kondzo: a RSSSF usa os dois nomes na mesma temporada, decisão D-103 A, CGO1-015; "AS Kondzo" fica
    # como nome de época)
    ("FC Kondzo", r"(?:as |fc )?kondzo$", BZV, 1900, 2100),
    ("Carpillon de Sibiti", r"carpillon(?: de sibiti| lekoumou)?$", SIB, 1900, 2100),
    ("Ajax de Ouenzé", r"ajax de ouenze" + _C + "$", BZV, 1900, 2100),
    ("ASDP d'Oyo", r"asdp d oyo$", OYO, 1900, 2100),
    ("ASICO Sport de Dolisie", r"asico sport de dolisie$", DOL, 1900, 2100),
    ("Avenir FC", r"avenir(?: fc)?$", NADA, 1900, 2100),
    ("Bana Nouvelle Génération", r"bana nouvelle generation$|bng$", BZV, 1900, 2100),
    ("US Bantou de Dolisie", r"(?:us )?bantou(?: de dolisie)?$", DOL, 1900, 2100),
    ("FC Cuvette", r"fc cuvette$", NADA, 1900, 2100),
    ("Club des Jeunes", r"club des jeunes$", NADA, 1900, 2100),
    ("Engouali d'Ewo", r"engouali(?: d ewo)?$", EWO, 1900, 2100),
    ("Epéna de la Likouala", r"epena(?: de la likouala)?$", ("Epéna", "Likouala"), 1900, 2100),
    ("Ismaël de Nkayi", r"ismael de nkayi$", NKY, 1900, 2100),
    ("Jeunes Fauves de Dolisie", r"jeunes fauves(?: de dolisie)?$", DOL, 1900, 2100),
    # ("14. ASJB [Pool]" do Final Ranking de 2002 = "4.Jeunesse de Boko ... [region Pool]" do grupo C, CGO1-008)
    ("Jeunesse de Boko", r"jeunesse de boko$|asjb$", ("Boko", "Pool"), 1900, 2100),
    ("AS Kimbonguéla de Kinkala", r"(?:as )?kimbonguela(?: de kinkala)?$", KIN, 1900, 2100),
    ("Kouilou Football Académie", r"kouilou football academie$", PNR, 1900, 2100),
    ("AS Nabemba de Ouesso", r"(?:as )?nabemba(?: de ouesso)?$", OUE, 1900, 2100),
    ("FC Nathaly's", r"(?:fc )?nathaly s$", NADA, 1900, 2100),
    ("AS Penarol", r"(?:as )?penarol$", NADA, 1900, 2100),
    ("FC Racine", r"(?:fc )?racine$", NADA, 1900, 2100),
    ("Racing Club de Brazzaville", r"racing club de brazzaville$", BZV, 1900, 2100),
    ("RCST de Dolisie", r"rcst(?: de dolisie)?$", DOL, 1900, 2100),
    ("ACJM de Pointe-Noire", r"acjm(?: de pointe ?noire)?$", PNR, 1900, 2100),
    ("Sonad'Eau de Dolisie", r"sonad eau(?: de dolisie)?$", DOL, 1900, 2100),
    ("Tsakapélé", r"tsakapele$", NADA, 1900, 2100),
    ("AS Vegas", r"(?:as )?vegas" + _C + "$", BZV, 1900, 2100),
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
    ("Inter Club (Pointe Noire)") vale primeiro como parte do nome; sem regra assim, sai."""
    if not nome:
        return None
    nome = re.sub(r"\s*\[[^\]]*\]?", " ", nome)
    nome = re.sub(r"[*.]+$", "", nome).strip()
    if cidade:
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)?\s*$", "", nome)
    nome = re.sub(r"\s+(FC|SC|C)$", "", nome)
    return _regra(chave(nome), ano)
