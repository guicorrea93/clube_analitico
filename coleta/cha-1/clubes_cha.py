"""Identidade dos clubes do Chade: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição leva a cidade, no modelo "<clube> de <cidade>" das ligas francófonas ("Renaissance de N'Djaména",
  "Gazelle de Sarh"): o Chade tem muitos clubes homônimos de cidades diferentes, que a RSSSF distingue pela cidade entre
  parênteses (decisão do Guilherme, 24/12/2026, opção A: separados). Ficam sem a cidade só os nomes que não se repetem e
  não são genéricos ("Tourbillon FC", "AS PSI", "Postel 2000", "Yal Club", "FC Kebbi", "FC Amboko", "FC Onape").
- Homônimos separados:
  Renaissance FC de N'Djaména, de Abéché e de Moussoro (2019: "Renaissance (Moussoro)"); AS CotonTchad (o "Ascot" de
  N'Djaména) e AS Coton Tchad de Moundou ("Ascot (Moundou)", "AS Coton/Tchad (Moundou)", o "Cotontchad Moundou" do
  ogol); Gazelle de N'Djaména e de Sarh (2022); Aiglons de N'Djaména e de Hadjer-Lamis (2025/26: "Aiglons FC (ND)" e
  "(HL)"); Foullah Edifice de N'Djaména e de Moussoro (2025/26: o de N'Djaména jogava a liga regional enquanto o de
  Moussoro estava na liga nacional); Elect-Sport de N'Djaména e de Bongor (2023); AS Santé de Abéché e de Amdjarass
  (2022); AS Mairie de Moussoro (2009/10), de Binder (2020) e de Pala (2023); Espoir de Bongor (2020, 2025/26) e Espoir
  de Guéra (2022).
- Grafias de um clube só (a mesma cidade e a mesma zona, com a grafia variando de uma página a outra): "AS Lycot Doba"
  (2014/15), "Aslycod de Doba" e "AS Lycod de Doba" (2017, 2018); "FC Wadi-Fira" e "AS Wadi-Fira (Biltine)"; "FC AS
  Mirim (Mongo)", "AS Mirim Mongo" e "AS Mirim de Mongo"; "Eléphant de Zakouma d'Am-Timan" (2017 a 2019) e "Eléphant
  Zakouma du Salamat" (2023, 2025/26; Am-Timan é a capital do Salamat); "Scorpion de Faya (Bourkou)" (2019) e "Scorpion
  FC (Borkou)" (2025/26; Faya é a capital do Borkou); "Abeilles FC du Mandoul" e "Les Abeilles du Mandoul"; "AS
  Commune (Kélo)" = "AS Mairie" de Kélo ("AS Commune aka AS Mairie", 2019); o "Tout-puissant Elect Sports" da lista =
  "TP Elect-Sport FC"; o "AS Coton Chad" da lista = "AS CotonTchad".
- Nomes curtos que dependem do ano: "AS Coton Tchad" (e "AS Coton/Tchad") é o de Moundou em 2017 (a tabela da fase final
  tem os dois: "AS CotonTchad" e "AS Coton/Tchad") e o de N'Djaména nos outros anos; "Renaissance", "Gazelle",
  "Foullah Edifice", "Aiglons" e "Elect-Sport" sozinhos são os de N'Djaména; "Espoir FC" (2025/26) é o de Bongor; "AS
  Santé" (2025/26) é o de Abéché; "champions Sarh" (2014/15, "Elect-Sport 1-0 champions Sarh") é o AS Kokaga ("AS
  Kokaga (champions Sarh)" na lista de participantes).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

NDJ = ("N'Djaména", "N'Djaména")
ABE = ("Abéché", "Ouaddaï")
MSS = ("Moussoro", "Barh-El-Gazel")
MDU = ("Moundou", "Logone Occidental")
SAR = ("Sarh", "Moyen-Chari")
BON = ("Bongor", "Mayo-Kebbi Est")
PAL = ("Pala", "Mayo-Kebbi Ouest")
DOB = ("Doba", "Logone Oriental")
MON = ("Mongo", "Guéra")
FAY = ("Faya", "Borkou")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {}
# país dos clubes que não são do Chade
PAIS: dict[str, str] = {}

_ND = r"(?: (?:de )?(?:n ?dj?(?:amena)?|nd))?"   # "(N'Djaména)", "(N'Dj. )", "(ND)", "de N'Djamena"

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ------------------------------------------------------------------------------------------------- N'Djaména
    ("Renaissance d'Abéché", r"renaissance(?: fc)?(?: de| d)? ?abech[ee]$", ABE, 1900, 2100),
    ("Renaissance de Moussoro", r"renaissance(?: fc)?(?: de)? moussoro$", MSS, 1900, 2100),
    ("Renaissance de N'Djaména", rf"(?:as )?renaissance(?: football club| fc)?{_ND}$", NDJ, 1900, 2100),
    ("Elect-Sport de Bongor", r"elect ?sport(?: fc)?(?: de)? bongor$", BON, 1900, 2100),
    ("Elect-Sport de N'Djaména", rf"(?:tout ?puissa[i]?nt |tp )?elect ?sports?(?: football club| fc)?{_ND}$",
     NDJ, 1900, 2100),
    ("Gazelle de Sarh", r"gazelle(?: fc)?(?: de)? sarh$", SAR, 1900, 2100),
    # (2022: o ogol chama o Gazelle de Sarh de "Gazelle FC", com o código do de N'Djaména, e o Espoir de Guéra de "Espoir
    # De Bongor", com o código do de Bongor; a RSSSF desse ano não tem nenhum dos dois de outro jeito)
    ("Gazelle de Sarh", r"gazelle$", SAR, 2022, 2022),
    ("Espoir de Guéra", r"espoir(?: de)? bongor$", MON, 2022, 2022),
    ("Gazelle de N'Djaména", rf"gazelle(?: football club| fc)?{_ND}$", NDJ, 1900, 2100),
    ("Tourbillon FC", rf"(?:fc )?tourbillon(?: fc)?{_ND}$", NDJ, 1900, 2100),
    ("AS CotonTchad de Moundou", r"(?:as )?coton ?(?:tchad|chad)(?: de)? moundou$|ascot moundou$", MDU, 1900, 2100),
    # (2017: "AS Coton/Tchad" é o de Moundou; o de N'Djaména é o "AS CotonTchad")
    ("AS CotonTchad de Moundou", r"as coton tchad$", MDU, 2017, 2017),
    ("AS CotonTchad de N'Djaména", rf"(?:as )?coton ?(?:tchad|chad){_ND}$|ascot{_ND}$|"
                                   r"association sportive de la coton tchad(?: ascot)?$", NDJ, 1900, 2100),
    ("Foullah Edifice de Moussoro", r"foullah edifice(?: fc)?(?: de)? moussoro$", MSS, 1900, 2100),
    # (2025/26: "Foullah Edifice" nos jogos é o de Moussoro, o da tabela; o de N'Djaména jogava a liga regional)
    ("Foullah Edifice de Moussoro", r"foullah edifice(?: fc)?$", MSS, 2025, 2025),
    ("Foullah Edifice de N'Djaména", rf"foullah edifice(?: fc)?{_ND}$", NDJ, 1900, 2100),
    ("Aiglons de Hadjer-Lamis", r"aiglons?(?: football club| fc)?(?: de)? (?:hadjer ?lamis|hl|massakory)$", ("Massakory", "Hadjer-Lamis"), 1900, 2100),
    ("Aiglons de N'Djaména", rf"aiglons?(?: football club| fc)?{_ND}$", NDJ, 1900, 2100),
    ("AS PSI", rf"(?:as )?psi{_ND}$|association sportive du psi$", NDJ, 1900, 2100),
    ("Postel 2000", rf"postel 2000(?: fc)?{_ND}$", NDJ, 1900, 2100),
    ("Yal Club", rf"yal club{_ND}$", NDJ, 1900, 2100),
    # -------------------------------------------------------------------------------------------- Abéché e o Leste
    ("AS Santé d'Amdjarass", r"as sante(?: de| d)? ?amdjarass$", ("Amdjarass", "Ennedi-Est"), 1900, 2100),
    ("AS Santé d'Abéché", r"as sante(?: de| d)? ?abeche$", ABE, 1900, 2100),
    ("AS Santé d'Abéché", r"as sante$", ABE, 2025, 2025),   # (2025/26: "AS Santé", o de Abéché da tabela)
    ("Aigle d'Abéché", r"aigle(?: fc)?(?: de| d)? ?abeche$", ABE, 1900, 2100),
    ("Ouaddaï FC", r"ouaddai(?: fc)?(?: abeche)?$", ABE, 1900, 2100),
    ("AS Wadi-Fira", r"(?:as |fc )?wadi fira(?: biltine)?$", ("Biltine", "Wadi Fira"), 1900, 2100),
    ("Eléphant de Zakouma", r"(?:as )?elephant(?: de)?(?: zakouma)?(?: d ?am timan| du salamat)?$",
     ("Am-Timan", "Salamat"), 1900, 2100),
    ("AS Mirim de Mongo", r"(?:fc )?(?:as )?mirim(?: de)?(?: mongo)?$", MON, 1900, 2100),
    ("Espoir de Guéra", r"espoir(?: fc)?(?: de| du)? guera$", MON, 1900, 2100),
    # ------------------------------------------------------------------------------------------- Kanem, Barh-El-Gazel
    ("AS Mairie de Moussoro", r"as mairie(?: de)? moussoro$", MSS, 1900, 2100),
    ("AS Santos de Moussoro", r"(?:as )?santos(?: de)? moussoro$", MSS, 1900, 2100),
    ("AS Draib de Moussoro", r"(?:as )?draib(?: de)?(?: moussoro)?$", MSS, 1900, 2100),
    ("Olympique de Mao", r"olympique(?: de)? mao(?: mao)?$", ("Mao", "Kanem"), 1900, 2100),
    # ------------------------------------------------------------------------------------------------ Borkou (Norte)
    ("AS Mine de Faya", r"(?:as )?mine(?: de)? faya$", FAY, 1900, 2100),
    ("Scorpion de Faya", r"scorpion(?: fc)?(?: de)?(?: faya)?(?: b[o]?u?rkou)?$", FAY, 1900, 2100),
    ("Sahel de Borkou", r"sahel(?: fc)?(?: de)? borkou$", FAY, 1900, 2100),
    # ------------------------------------------------------------------------------------------------------ o Sul
    ("ASLAD de Moundou", r"aslad(?: de)?(?: moundou)?$", MDU, 1900, 2100),
    ("Educat de Moundou", r"educat?(?: fc)?(?: de)?(?: moundou)?$", MDU, 1900, 2100),
    ("Djarabé de Moundou", r"djarabe(?: fc)?(?: de)?(?: moundou)?$", MDU, 1900, 2100),
    ("Université de Moundou", r"universite(?: de)? moundou(?: fc)?(?: moundou)?$|udm(?: fc)?$", MDU, 1900, 2100),
    ("AS Clando de Bébédjia", r"(?:as )?clando(?: de)?(?: bebedjia)?$", ("Bébédjia", "Logone Oriental"), 1900, 2100),
    ("AS Lycod de Doba", r"(?:as ?)?lyco[dt](?: de)?(?: doba)?$", DOB, 1900, 2100),
    ("Or Noir de Doba", r"or noir(?: fc)?(?: de)?(?: doba)?$", DOB, 1900, 2100),
    ("FC Onape", r"(?:fc )?onape(?: doba)?$", DOB, 1900, 2100),
    ("AS Kokaga", r"(?:as )?kokaga(?: sarh)?$|champions sarh$", SAR, 1900, 2100),
    ("Avenir de Sarh", r"avenir(?: fc)?(?: de)?(?: sarh)?$", SAR, 1900, 2100),
    ("BEAC de Sarh", r"beac(?: de)?(?: sarh)?$", SAR, 1900, 2100),
    ("Abeilles du Mandoul", r"(?:les )?abeilles(?: fc)?(?: du)?(?: mandoul)?$", ("", "Mandoul"), 1900, 2100),
    ("FC Amboko", r"(?:fc )?amboko(?: gore)?$", ("Goré", "Logone Oriental"), 1900, 2100),
    ("FC Kebbi", r"(?:fc )?kebbi(?: fc)?(?: bongor)?$", BON, 1900, 2100),
    ("Espoir de Bongor", r"espoir(?: fc)?(?: de)?(?: bongor)?$", BON, 1900, 2100),
    ("Expérience de Bongor", r"experience(?: fc)?(?: de)?(?: bongor)?$", BON, 1900, 2100),
    ("AS Commune de Kélo", r"(?:as )?commune(?: de)?(?: kelo)?$", ("Kélo", "Tandjilé"), 1900, 2100),
    ("AS Mairie de Binder", r"(?:as )?mairie(?: de)? binder$", ("Binder", "Mayo-Kebbi Ouest"), 1900, 2100),
    ("AS Mairie de Pala", r"(?:as )?mairie(?: de)? pala$", PAL, 1900, 2100),
    ("Boule d'Or de Pala", r"boule d ?or(?: de)?(?: pala)?$", PAL, 1900, 2100),
    ("Sonacim FC", r"sonacim(?: fc)?(?: pala)?$", PAL, 1900, 2100),
    ("Eland de Derby", r"(?:cs |club sportif )?e?land? de derby(?: fc)?(?: pala)?$", PAL, 1900, 2100),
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
    ("Renaissance FC (Abéché)", "Aiglons FC (HL)") vale primeiro como parte do nome; sem regra assim, sai."""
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
