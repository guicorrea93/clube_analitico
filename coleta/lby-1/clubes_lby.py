"""Identidade dos clubes líbios: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome mais usado (transliteração da RSSSF recente), com a cidade quando o nome se repete em outro
  país ou na própria Líbia ("Al-Ahli de Trípoli", "Al-Ahli de Benghazi", "Al-Ittihad de Trípoli", "Al-Ittihad de
  Misrata", "Al-Hilal de Benghazi", "Al-Nasr de Benghazi", "Al-Wahda de Trípoli");
- as páginas abreviam e mudam a grafia ("Ahly B", "Ahly T", "Al-Ahli Bengh.", "Socour", "Suqoor", "Sokour", "Sweahly",
  "Swehly", "Shawehly", "Tersana", "Tirsana", "Murooj", "Moroug", "Mourouje", "Afriki", "Afriqi", "Africy", "Agdar",
  "Akdhar", "Olomby", "Olympic"): cada grafia na regra do clube;
- o mesmo clube com outro nome é um só (decisão D-29 a): Al-Shurta = Ittihad Al-Shurta = Polic = Al-Amen Al-Aam (o clube
  da polícia de Trípoli; 2008/09, D-87 a); Al-Tahra (2001/02) = Al-Dhahra (D-87 b); Al-Bashaer (1982/83) = Al-Bashayer de
  Misrata (D-87 c); o Al-Wiffak de Benghazi (1998/99) fica separado do Al-Wifaq de Sabratha (D-87 d); Al-Ittihad Al-Askari = Ittihad Askari = Al-Ittihad Military; That Al-Remal = Al-Remal; Al-Shabab Al-Arabe =
  Al-Shabab (1974/75 a 1987); VPG Rafik = Rafik de Sorman;
- "Al-Ahli" sozinho (1998/99 a 2006/07) é o de Trípoli ou o de Benghazi conforme a edição: vai no Edicao.nomes.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

TRI = ("Trípoli", "Trípoli")
BEN = ("Benghazi", "Benghazi")
MIS = ("Misrata", "Misrata")
DER = ("Derna", "Derna")
BAY = ("Al-Bayda", "Jabal al-Akhdar")
TOB = ("Tobruk", "Butnan")
SAB = ("Sabha", "Sabha")
ZAW = ("Zawiya", "Zawiya")
MAR = ("Al-Marj", "Marj")
SOR = ("Sorman", "Zawiya")
AJD = ("Ajdabiya", "Al-Wahat")
SRT = ("Sirte", "Sirte")
SBR = ("Sabratha", "Zawiya")
GHA = ("Gharyan", "Jabal al-Gharbi")
SHA = ("Shahat", "Jabal al-Akhdar")
ABY = ("Al-Abyar", "Marj")
KHU = ("Al-Khums", "Murqub")
BWL = ("Bani Walid", "Misrata")
NADA = ("", "")

_A = r"(?:(?:al|el|as|ash|at|ad|an|ar|a) )?"          # artigo ("Al-", "As-", "Ash-")
_F = r"(?: (?:sc|fc|club))?"                          # "SC", "FC"
# nome de exibição -> regex (sobre a chave do nome, com o parêntese da cidade quando há), cidade e região, anos
_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # --- os dois Al-Ahli, os Al-Ittihad e os clubes de nome repetido (o mais específico primeiro)
    ("Ahli Sabha", r"ahl[iy] sabha$", SAB, 1900, 2100),
    ("Hilal Sabha", r"hilal sabha$", SAB, 1900, 2100),
    ("Al-Nahda de Sabha", _A + r"nah(?:d|dh|th)a(?: sabha)?$", SAB, 2000, 2100),
    ("Al-Ahli de Benghazi", _A + r"ahl[iy]" + _F + r" (?:b|bengh|benghazi|bengazi)$", BEN, 1900, 2100),
    ("Al-Ahli de Trípoli", _A + r"ahl[iy]" + _F + r" (?:t|tr|tripoli)$", TRI, 1900, 2100),
    ("Al-Ittihad Al-Askari", _A + r"ittihad (?:al )?(?:askari|military)" + _F + "$|military union" + _F + "$", TRI, 1900, 2100),
    # (2008/09: "Ittihad Al-Shurta (Police Unit) were renamed Ittihad Al-Amen Al-'Aam (Public Security Unit) before the
    # season", lib09: troca só de nome, D-87 a / LBY1-012)
    ("Al-Shurta", _A + r"(?:ittihad (?:al )?)?(?:shurta|shorta)(?: tripoli)?$|polic[e]?$|"
     + _A + r"(?:ittihad (?:al )?)?amen(?: al aam)?$", TRI, 1900, 2100),
    ("Al-Ittihad de Misrata", _A + r"ittihad" + _F + r" (?:misrata|misurata)$", MIS, 1900, 2100),
    ("Al-Ittihad de Gharyan", _A + r"ittihad" + _F + r" (?:gharyan|gheryan)$|ittihad gheryan$", GHA, 1900, 2100),
    ("Ittihad Tawergha", r"ittihad tawergha$", MIS, 1900, 2100),
    ("Al-Ittihad de Trípoli", _A + r"ittihad" + _F + r"(?: tripoli)?$", TRI, 1900, 2100),
    ("Al-Nasr de Benghazi", _A + r"nasr" + _F + r"(?: benghazi)?$|nasr al$", BEN, 1900, 2100),
    ("Al-Hilal de Benghazi", _A + r"hill?al" + _F + r"(?: benghazi)?$", BEN, 1900, 2100),
    ("Al-Wahda de Trípoli", _A + r"(?:wahda|wehda)" + _F + r"(?: tripoli)?$", TRI, 1900, 2100),
    ("Al-Madina de Trípoli", _A + r"(?:madina|medina)" + _F + r"(?: tripoli)?$", TRI, 1900, 2100),
    ("Al-Tahaddi", _A + r"tahadd?[iy]" + _F + r"(?: ?benghazi)?$", BEN, 1900, 2100),
    ("Al-Wefaq de Ajdabiya", _A + r"wefaq ajdabiya$", AJD, 1900, 2100),
    ("Al-Wiffak de Benghazi", _A + r"wiffak(?: benghazi)?$", BEN, 1900, 2100),
    ("Al-Wifaq de Sabratha", _A + r"wifak(?: sabrata)?$", SBR, 1900, 2100),
    # --- os outros
    ("Al-Akhdar", _A + r"(?:akhdara?|akdhar|agdar)" + _F + r"(?: (?:al bayda|darnah|benghazi))?$", BAY, 1900, 2100),
    ("Al-Afriqi", _A + r"(?:africy|afriki|afriqi|afreeki)(?: derna)?$", DER, 1900, 2100),
    ("Darnes", r"darnes" + _F + r"(?: derna)?$", DER, 1900, 2100),
    ("Al-Swihli", _A + r"(?:swihl[iy]|sweahly|swehly|shawehly|shawely|as?swehly|sowaihili)" + _F + r"(?: (?:misrata|misurata))?$", MIS, 1900, 2100),
    ("Al-Olympique", _A + r"(?:olympique|olympic|olomby)" + _F + r"(?: (?:az zwiyah|azzaweya|tripoli))?$", ZAW, 1900, 2100),
    ("Al-Soukour", _A + r"(?:soukour|sokour|socour|suqoor|soukour)" + _F + r"(?: tobruk)?$", TOB, 1900, 2100),
    ("Al-Mahalla", _A + r"(?:mahalah?|mahalla|mahalia)" + _F + r"(?: tripoli)?$", TRI, 1900, 2100),
    ("Al-Dhahra", _A + r"(?:dhahra|dahra)" + _F + r"(?: tripoli)?$", TRI, 1900, 2100),
    # 2001/02: o "Al-Tahra [Tarhurah?]" (11º) é o Al-Dhahra, que continua em 2002/03 com a mesma nota (lib03) sem ter
    # subido; a Wikipédia fr dá a linha como "Al Dhahra Tripoli" (D-87 b / LBY1-013)
    ("Al-Dhahra", _A + r"tahra(?: tarhurah)?$", TRI, 2001, 2001),
    ("Al-Shat", r"(?:(?:al |ash |as )?(?:shat|shaat)|aschat)" + _F + r"(?: tripoli)?$", TRI, 1900, 2100),
    ("Al-Tersana", _A + r"(?:tersanah?|tirsana)" + _F + r"(?: ?tripoli)?$", TRI, 1900, 2100),
    ("Al-Murooj", _A + r"(?:murooj|mourouje?|moroug)" + _F + r"(?: al marj)?$", MAR, 1900, 2100),
    ("Al-Najma", r"(?:(?:al |an )?najma|annajma)(?: sc)?(?: benghazi)?$", BEN, 1900, 2100),
    ("Al-Charara", _A + r"(?:charara|sharrara)(?: sabha)?$", SAB, 1900, 2100),
    ("Al-Qurthabia", _A + r"(?:korthabea|qurthabia)$", BEN, 1900, 2100),
    ("Al-Sadaqa", _A + r"(?:sadaqa|saddaqa)" + _F + r"(?: shahat)?$", SHA, 1900, 2100),
    ("Rafik de Sorman", r"(?:al )?(?:vpg )?(?:rafik|rafiq|rafeeq)(?: sorman)?$", SOR, 1900, 2100),
    ("Al-Majd de Trípoli", _A + r"(?:majd|magd)(?: scc)?(?: tripoli)?$", TRI, 1900, 2100),
    ("Al-Intilaq", _A + r"(?:intilaa?q|intilak)$", NADA, 1900, 2100),
    ("Al-Yarmouk", _A + r"yarmouk$", NADA, 1900, 2100),
    ("Al-Ta'awon", _A + r"ta awon" + _F + r"(?: ajdabiya)?$", AJD, 1900, 2100),
    ("Khaleej Surt", r"khaleej (?:surt|sart|sirte)" + _F + "$", SRT, 1900, 2100),
    ("Ngom Ajdabiya", r"ngom ajdabiya" + _F + "$", AJD, 1900, 2100),
    ("Shabab Al-Jabal", r"shabaa?b al jabal" + _F + "$", SHA, 1900, 2100),
    ("Al-Shabab Al-Ghar", _A + r"shabab al ghar" + _F + "$", NADA, 1900, 2100),
    ("Al-Shabab Al-Arabe", _A + r"shabab(?: al arabe)?$", TRI, 1900, 2100),
    ("Al-Remal", r"(?:that )?" + _A + r"remal$", NADA, 1900, 2100),
    ("Al-Anwar", _A + r"anwar" + _F + r"(?: (?:al )?abyar)?$", ABY, 1900, 2100),
    ("Al-Khums", _A + r"khums" + _F + "$", KHU, 1900, 2100),
    ("Abu Salim", r"abu salim" + _F + r"(?: tripoli)?$", TRI, 1900, 2100),
    ("Asarya", r"asar[iy]a" + _F + "$", NADA, 1900, 2100),
    # (o Al-Bashaer de 1982/83 é o Al-Bashayer de Misrata: a Wikipédia ar conta 3 temporadas do "نادي البشائر مصراتة",
    # D-87 c / LBY1-014)
    ("Al-Bashayer", _A + r"bashayer(?: misrata)?$|" + _A + r"bashaer(?: club)?$", MIS, 1900, 2100),
    ("Al-Kudos", _A + r"kudos$", NADA, 1900, 2100),
    ("Al-Tayaran", _A + r"tayaran$", TRI, 1900, 2100),
    ("Al-Soahel", _A + r"soahel$", NADA, 1900, 2100),
    ("Al-Nahda", _A + r"nah(?:d|dh|th)a$", NADA, 1900, 2100),
    ("Al-Harati", _A + r"harati$", NADA, 1900, 2100),
    ("Al-Hyad", _A + r"hyad$", NADA, 1900, 2100),
    ("Al-Jadida", _A + r"jadida(?: benghazi)?$", BEN, 1900, 2100),
    ("Al-Jazeera", _A + r"jazeera$", NADA, 1900, 2100),
    ("Al-Uruba", _A + r"uruba$", NADA, 1900, 2100),
    ("Al-Mustaqbal", _A + r"mustaqbal$", NADA, 1900, 2100),
    ("Al-Sawaed", _A + r"sawaed$", NADA, 1900, 2100),
    ("Al-Thahra", _A + r"t?hahra$", NADA, 1900, 2100),
    ("Abe Al-Ashhar", r"abe al ashhar$|abelashhar" + _F + "$", NADA, 1900, 2100),
    ("Al-Andalus", _A + r"andalus$", NADA, 1900, 2100),
    ("Al-Ansar Al-Bayda", _A + r"ansar(?: al bayda)?" + _F + "$", BAY, 1900, 2100),
    ("Al-Borouq", _A + r"borouq$", NADA, 1900, 2100),
    ("Branes", _A + r"branes$", NADA, 1900, 2100),
    ("Al-Malaab Al-Libby", _A + r"malaab al lib(?:by|ye|y)$", NADA, 1900, 2100),
    ("Al-Mahdia", _A + r"mahdia$", NADA, 1900, 2100),
    ("Al-Qadisiyah de Bani Walid", _A + r"qadisiyah(?: bani walid)?$", BWL, 1900, 2100),
    ("As-Sabah", r"(?:(?:as |al )?sabah|assabah)" + _F + "$", NADA, 1900, 2100),
    ("Al-Shomooa", _A + r"shomooa$", NADA, 1900, 2100),
    ("Al-Watan", _A + r"watan$", NADA, 1900, 2100),
]

CLUBES: dict[str, tuple[str, str]] = {nome: lugar for nome, _, lugar, _, _ in _DADOS}
REGRAS: list[tuple[str, str, int, int]] = [(rx, nome, a0, a1) for nome, rx, _, a0, a1 in _DADOS]


def _regra(k: str, ano: int) -> str | None:
    for rx, nome, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.match(rf"^(?:{rx})", k):
            return nome
    return None


# grafias exatas do ogol: os dois Al-Ahli se distinguem só pela grafia ("Al-Ahli SC" é o al-ahly-tripoli do ogol; "Al-Ahly
# SC", o de Benghazi); "Al-Ahli" sozinho, da RSSSF, vai no Edicao.nomes
EXATOS = {"Al-Ahli SC": "Al-Ahli de Trípoli", "Al-Ahly SC": "Al-Ahli de Benghazi"}


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido). O parêntese do fim
    ("Al-Ahli (Benghazi)") vale primeiro como parte do nome; sem regra assim, sai."""
    if not nome:
        return None
    if nome.strip() in EXATOS:
        return EXATOS[nome.strip()]
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"[*.]+$", "", nome).strip()
    if cidade:
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s+(FC|SC|C)$", "", nome)
    return _regra(chave(nome), ano)
