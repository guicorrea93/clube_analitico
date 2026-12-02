"""Identidade dos clubes malianos: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome curto mais usado, com a sigla do clube ("AS Réal", "Djoliba AC", "CO Bamako");
- as páginas abreviam ("Réal", "Stade", "COB", "CSK", "ESD", "Tata"): cada abreviação na regra do clube;
- "Stade Malien" é o de Bamako; o de Sikasso é "Stade Malien de Sikasso" ("SM Sikasso", "Stade Sikasso");
- o mesmo clube com outro nome, na mesma cidade, é um só, com o nome atual:
  - ASKO = AS Korofina (Bamako) ("Association Sportive de Korofina [aka ASKO]");
  - Centre Salif Keita = JS Centre Salif Kéïta = CSK (Bamako);
  - Cercle Olympique = Club Olympique = COB (Bamako);
  - ES Darsalam = Etoile Sportive Darsalam = ESD (Bamako).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

BKO = ("Bamako", "Bamako")
KKR = ("Koulikoro", "Koulikoro")
SIK = ("Sikasso", "Sikasso")
SEG = ("Ségou", "Ségou")
MOP = ("Mopti", "Mopti")
KAY = ("Kayes", "Kayes")

# nome de exibição -> regex (sobre a chave do nome, sem a cidade do fim entre parênteses), cidade e região, anos
_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    ("Stade Malien de Sikasso", r"(as )?(stade malien|stade|sm) sikasso$", SIK, 1900, 2100),
    ("Stade Malien", r"(stade malien|stade|sm)( bamako)?$", BKO, 1900, 2100),
    ("Djoliba AC", r"djoliba( ac| athl[eé]tic club)?( bamako)?$", BKO, 1900, 2100),
    ("AS Réal", r"(as )?r[eé]al( bamako)?$", BKO, 1900, 2100),
    ("AS Korofina", r"asko$|(as )?(de )?korofina( bamako)?$", BKO, 1900, 2100),
    ("Centre Salif Keita", r"(js )?(centre salif ke[iï]ta|centre s[ae]tif keita|csk)( bamako)?$", BKO, 1900, 2100),
    ("CO Bamako", r"(cercle|club)( olympique)?( bamako)?$|olympique$|co bamako$|cob$", BKO, 1900, 2100),
    ("ES Darsalam", r"(es |etoile sportive )?darsalam$|esd$", BKO, 1900, 2100),
    ("AS Bamako", r"(as )?bamako$", BKO, 1900, 2100),
    ("USFAS", r"usfas( bamako)?$", BKO, 1900, 2100),
    ("AS Commune II", r"(as )?commune( ii)?$", BKO, 1900, 2100),
    ("AS Mandé", r"(as )?mand[eé]( bamako)?$", BKO, 1900, 2100),
    ("AS Police", r"(as )?police$", BKO, 1900, 2100),
    ("Onze Créateurs", r"onze cr[eé]ateurs( de niar[eé]la)?$", BKO, 1900, 2100),
    ("Jeanne d'Arc FC", r"jeanne d ?arc( fc)?( bamako)?$", BKO, 1900, 2100),
    ("AS Black Stars", r"(as )?black stars( de badalabougou)?$", BKO, 1900, 2100),
    ("AS Olympique de Messira", r"(as )?o(lympique de )?messira$|aso messira$|asom$", BKO, 1900, 2100),
    ("Lafia Club", r"lafia club( de bamako)?$", BKO, 1900, 2100),
    ("Yeelen Olympique", r"yeelen( olympique)?$", BKO, 1900, 2100),
    ("Afrique Football Elite", r"afe$|afrique football elite$", BKO, 1900, 2100),
    ("FC Diarra", r"(fc )?diarra( de la commune 4)?$", BKO, 1900, 2100),
    ("Derby Académie", r"derby acad[eé]mie$", BKO, 1900, 2100),
    ("AS Nianan", r"(as )?nianan(( de)? koulikoro)?$", KKR, 1900, 2100),
    ("Mamahira AC", r"mamahira( ac)?( de)?( kati)?$", ("Kati", "Koulikoro"), 1900, 2100),
    ("CS Duguwolofila", r"(cs )?duguwolofila( de banamba)?$", ("Banamba", "Koulikoro"), 1900, 2100),
    ("AS Moribabougou", r"(as )?moribabougou$", KKR, 1900, 2100),
    ("US Bougouba", r"(us )?bougouba$", KKR, 1900, 2100),
    ("AS Baoulé", r"(as )?(baoul[eé]|bauole)( dioila)?$", ("Dioïla", "Koulikoro"), 1900, 2100),
    ("FC Mali Coura", r"(fc )?mali coura$", ("Samanyana", "Koulikoro"), 1900, 2100),
    ("Etoiles du Mandé", r"etoiles du mand[eé]$", ("Kolokani", "Koulikoro"), 1900, 2100),
    ("AS Tata National", r"(as )?tata( national)?$", SIK, 1900, 2100),
    ("AS Douanes de Sikasso", r"(as )?douanes( de sikasso)?$", SIK, 1900, 2100),
    ("US Bougouni", r"(us )?bougouni$", ("Bougouni", "Sikasso"), 1900, 2100),
    ("Etoile Filante", r"(etoile )?filante$", ("Koutiala", "Sikasso"), 1900, 2100),
    ("AS Biton", r"(as )?biton$", SEG, 1900, 2100),
    ("AS Bakaridjan", r"(as )?bakar(a)?idjan( de barou[eé]li)?$", ("Baraouéli", "Ségou"), 1900, 2100),
    ("Office du Niger Sports", r"office du niger sports$", SEG, 1900, 2100),
    ("Renaissance de Ségou", r"renaissance$", SEG, 1900, 2100),
    ("Débo Club", r"d[eé]bo( club)?$", MOP, 1900, 2100),
    ("AS Sabana", r"(as )?sabana( mopti)?$", MOP, 1900, 2100),
    ("CAS Sévaré", r"cass$|cas de sevare$|centre d ?animation sportif de s[eé]var[eé]$", ("Sévaré", "Mopti"), 1900, 2100),
    ("ATS Koro", r"ats koro$|arsenal de talents sportif koro$", ("Koro", "Mopti"), 1900, 2100),
    ("Binga FC", r"binga( fc)?$", ("Goundam", "Tombouctou"), 1900, 2100),
    ("AS Sigui", r"(as )?sigui(( de)? kayes)?$", KAY, 1900, 2100),
    ("USC Kita", r"(usc )?kita$", ("Kita", "Kayes"), 1900, 2100),
    ("AS Avenir de Tombouctou", r"(as )?avenir( de tombouctou)?$", ("Tombouctou", "Tombouctou"), 1900, 2100),
    ("Al-Farouk", r"(al )?farouk$", ("Tombouctou", "Tombouctou"), 1900, 2100),
    ("Sonni AC", r"sonni( ac)?$", ("Gao", "Gao"), 1900, 2100),
    ("Atar Club", r"atar( club)?$", ("Kidal", "Kidal"), 1900, 2100),
    ("Elwidj FC", r"elwidj( fc)?$", ("Aguel Hoc", "Kidal"), 1900, 2100),
    ("AS Performance", r"(as )?performance$", ("Kabala", "Koulikoro"), 1900, 2100),
    ("AS Firhoun", r"(as )?firhoun$", ("Gao", "Gao"), 1900, 2100),
]

CLUBES: dict[str, tuple[str, str]] = {nome: lugar for nome, _, lugar, _, _ in _DADOS}
REGRAS: list[tuple[str, str, int, int]] = [(rx, nome, a0, a1) for nome, rx, _, a0, a1 in _DADOS]


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.match(rx + r"(?:\b|$)", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido). O parêntese do fim
    ("Stade Malien (Sikasso)") vale primeiro como parte do nome; sem regra assim, sai."""
    if not nome:
        return None
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"[*]+$", "", nome).strip()
    if cidade:
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s+(FC|SC)$", "", nome)
    return _regra(chave(nome), ano)
