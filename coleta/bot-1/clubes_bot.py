"""Identidade dos clubes de Botswana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome de hoje ou o mais usado pela RSSSF recente ("Township Rollers", "Gaborone United", "BDF XI");
- as páginas abreviam os nomes nas rodadas ("Rollers", "GU", "Chiefs", "Fighters", "Gunners", "Nico U"): cada grafia na
  regra do clube;
- o mesmo clube com outro nome é um só (decisão D-29 a), pelas notas das páginas da RSSSF:
  Extension Gunners = LCS Gunners = Lobtrans Gunners ("Extension Gunners were renamed Lobtrans Gunners", 2005;
  "Lobtrans Gunners changed name to Extension Gunners", 2007/08); Gilport Lions = BMC ("Botswana Meat Commission changed
  name to Gilport Lions", 2015/16); Police XI = Wonder Sporting ("Wonder Sporting were renamed Police XI on Jan 29",
  2013/14); Molepolole City Stars = Sharps Shooting Stars (2019/20); MR Highlanders = BR Highlanders ("renamed
  Mahalapye Railway Highlanders", 2019/20); Security Systems = Tsholofelo Rolling Boys (2016/17); Union Flamengo Santos =
  Uniao Flamengo Santos = Gabane Santos ("Gabane Santos were renamed Flamengo Santos", 2004/05; "Uniao Flamengo Santos
  were renamed Union Flamengo Santos", 2021/22); Mochudi Centre Chiefs = Centre Chiefs = Pitse Centre Chiefs ("Pitse
  Centre Chiefs later became Mochudi Centre Chiefs", 1994); Notwane FC = Notwane PG = PG Notwane; Motlakase Power Dynamos =
  Motlakase (2009/10);
- nome que já existia no banco leva a cidade: "Black Lions de Gaborone" (o Black Lions da Jamaica está na jam-1);
- ficaram separados (sem fonte que os junte): Orapa Wanderers e Orapa United (a página de 2012/13: "Orapa United are a
  2012 merger of Orapa Bucs, Orapa Wanderers, Orapa Swallows ..."; fusão = clube novo); Boteti Young Fighters e Mokgosi
  Young Fighters; Masitaoka FC (que vendeu a vaga ao Mochudi Centre Chiefs em 2024/25); Copper Chiefs e W/Chiefs (1988).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

GAB = ("Gaborone", "South-East")
FRA = ("Francistown", "North-East")
LOB = ("Lobatse", "South-East")
OTS = ("Otse", "South-East")
RAM = ("Ramotswa", "South-East")
TLO = ("Tlokweng", "South-East")
MOC = ("Mochudi", "Kgatleng")
MOG = ("Mogoditshane", "Kweneng")
MOL = ("Molepolole", "Kweneng")
GBN = ("Gabane", "Kweneng")
MMK = ("Mmankgodi", "Kweneng")
SPK = ("Selebi Phikwe", "Central")
SER = ("Serowe", "Central")
PAL = ("Palapye", "Central")
MAH = ("Mahalapye", "Central")
ORA = ("Orapa", "Central")
SOW = ("Sowa", "Central")
JWA = ("Jwaneng", "Southern")
KAN = ("Kanye", "Southern")
MAU = ("Maun", "North-West")
NADA = ("", "")

_C = (r"(?: (?:gaborone|francistown|lobatse|otse|ramotswa|tlokweng|mochudi|mogoditshane|molepolole|gabane|mmankgodi|"
      r"selebi phikwe|selibe phikwe|selibe philewe|serowe|palapye|mahalapye|orapa|sowa|jwaneng|kanye|maun|matebeleng|"
      r"mokgosi|francistown))?")
# nome de exibição -> regex (sobre a chave do nome, com o parêntese da cidade quando há), cidade e região, anos
EXATOS: dict[str, str] = {"lost": ""}
# país dos clubes que não são de Botswana
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    ("Township Rollers", r"(?:township )?rollers" + _C + r"$", GAB, 1900, 2100),
    ("Gaborone United", r"gaberones? united" + _C + r"$|gaborone u(?:nited|td)?" + _C + r"$|gu$", GAB, 1900, 2100),
    ("BDF XI", r"bdf(?: xi)?" + _C + r"$|botswana d ?f xi$|botswana defence force(?: xi)?" + _C + r"$", MOG, 1900, 2100),
    ("Extension Gunners", r"(?:lcs |lobatse |lobatse cs |lobtrans |extension )*gunners" + _C + r"$", LOB, 1900, 2100),
    ("Mochudi Centre Chiefs", r"(?:mochud[io] |pitse )?cent(?:re|er) chiefs" + _C + r"$|chiefs$", MOC, 1900, 2100),
    ("Notwane FC", r"(?:pg |fc )?notwane(?: pg| fc)?" + _C + r"$", GAB, 1900, 2100),
    ("Mogoditshane Fighters", r"(?:mogoditshane )?fighters" + _C + r"$", MOG, 1900, 2100),
    ("Police XI", r"(?:a s )?police(?: xi)?" + _C + r"$|wonder sporting$", GAB, 1900, 2100),
    ("Prisons XI", r"prisons(?: xi)?" + _C + r"$", GAB, 1900, 2100),
    ("Gilport Lions", r"gilport lions" + _C + r"$|bmc(?: ?fc)?" + _C + r"$|botswana meat commission" + _C + r"$", LOB, 1900, 2100),
    ("TAFIC", r"(?:gf )?tafic(?: gf| fc)?" + _C + r"(?: francistown)?$", FRA, 1900, 2100),
    ("TASC", r"tasc" + _C + r"$|tatitown s ?c$", FRA, 1900, 2100),
    ("Nico United", r"nico(?: u(?:nited)?)?" + _C + r"$", SPK, 1900, 2100),
    ("FC Satmos", r"(?:fc )?satmos" + _C + r"$", SPK, 1900, 2100),
    ("Jwaneng Comets", r"(?:jwaneng )?comets(?: fc)?" + _C + r"$", JWA, 1900, 2100),
    ("Jwaneng Galaxy", r"jwaneng galaxy" + _C + r"$", JWA, 1900, 2100),
    ("ECCO City Greens", r"ecco(?: city)?(?: greens?)?" + _C + r"$", FRA, 1900, 2100),
    ("Union Flamengo Santos", r"(?:uniao |union )?flam[ei]ngo santos" + _C + r"$|uf santos$|(?:gabane )?santos$", GBN, 1900, 2100),
    ("Orapa Wanderers", r"orapa(?: w(?:anderers)?)?$", ORA, 1900, 2011),
    ("Orapa United", r"orapa united" + _C + r"$", ORA, 1900, 2100),
    ("Boteti Young Fighters", r"boteti young fighters" + _C + r"$", ORA, 1900, 2100),
    ("Mokgosi Young Fighters", r"(?:mokgosi )?young fighters" + _C + r"$", RAM, 1900, 2100),
    ("Miscellaneous", r"miscellaneous" + _C + r"$", SER, 1900, 2100),
    ("Green Lovers", r"green lovers" + _C + r"$", SER, 1900, 2100),
    ("Motlakase Power Dynamos", r"motlakase(?: power dynamos)?" + _C + r"$", PAL, 1900, 2100),
    ("Morupule Wanderers", r"morupule wanderers" + _C + r"$", PAL, 1900, 2100),
    ("MR Highlanders", r"(?:[bm]r )?highlanders(?: fc)?" + _C + r"$|mahalapye railway highlanders$", MAH, 1900, 2100),
    ("Mahalapye Hotspurs", r"mahalapye hotspurs(?: united)?" + _C + r"$", MAH, 1900, 2100),
    ("Santa Green", r"santa green(?: fc)?" + _C + r"$", MAH, 1900, 2100),
    ("Security Systems", r"security systems(?: xi)?" + _C + r"$|tsholofelo rolling boys$", OTS, 1900, 2100),
    ("Molepolole City Stars", r"molepolole city stars" + _C + r"$|sharps shooting stars" + _C + r"$", MOL, 1900, 2100),
    ("Masitaoka FC", r"masitaoka(?: fc)?" + _C + r"$", MOL, 1900, 2100),
    ("Sankoyo Bush Bucks", r"sankoyo bush bucks" + _C + r"$", MAU, 1900, 2100),
    ("Black Forest", r"black forest" + _C + r"$", MMK, 1900, 2100),
    ("Black Lions de Gaborone", r"black lions" + _C + r"$", GAB, 1900, 2100),
    ("Black Peril", r"black peril" + _C + r"$", TLO, 1900, 2100),
    ("Naughty Boys", r"naughty boys" + _C + r"$", TLO, 1900, 2100),
    ("Killer Giants", r"killer giants(?: ramotswa)?$", RAM, 1900, 2100),
    ("Letlapeng", r"letlapeng(?: ramotswa)?$", RAM, 1900, 2100),
    ("Great North Tigers", r"great north tigers" + _C + r"$|gnt$", FRA, 1900, 2100),
    ("Eleven Angels", r"eleven angels" + _C + r"$", FRA, 1900, 2100),
    ("Calendar Stars", r"calendar stars" + _C + r"$", FRA, 1900, 2100),
    ("Mosquito", r"mosquito" + _C + r"$", SPK, 1900, 2100),
    ("Holy Ghost FC", r"holy ghost(?: fc)?" + _C + r"$", GAB, 1900, 2100),
    ("Sua Flamingoes", r"sua flamingoes(?: sowa)?$", SOW, 1900, 2100),
    ("Matebele FC", r"matebele(?: fc)?" + _C + r"$", ("Matebeleng", "Central"), 1900, 2100),
    ("Chadibe FC", r"chadibe(?: fc)?$", ("Chadibe", "Central"), 1900, 2100),
    ("VTM FC", r"vtm(?: fc)?$", GAB, 1900, 2100),   # Wikipédia en, 2023-24 Botswana Premier League: "VTM FC | Gaborone"
    ("Copper Chiefs", r"copper chiefs$", SPK, 1900, 2100),
    ("W/Chiefs", r"w chiefs$", NADA, 1900, 2100),
    ("Kanye Swallows", r"kanye swallows$", KAN, 1900, 2100),
]

CLUBES: dict[str, tuple[str, str]] = {nome: lugar for nome, _, lugar, _, _ in _DADOS}
# observação do cadastro (clubes.csv; BOT1-015, BOT1-016)
OBS_CLUBE: dict[str, str] = {
    "Police XI": "fusão com o Wonder Sporting em 28/01/2014 (o Wonder Sporting, que subiu da 1ª divisão sul, jogou a "
                 "2013/14 com esse nome até a fusão; RSSSF bots2014: \"Wonder Sporting were renamed Police XI on Jan 29\"); "
                 "um cadastro só (D-29)",
    "W/Chiefs": "nome como na RSSSF (bots88); cidade desconhecida",
}
REGRAS: list[tuple[str, str, int, int]] = [(rx, nome, a0, a1) for nome, rx, _, a0, a1 in _DADOS]


def _regra(k: str, ano: int) -> str | None:
    for rx, nome, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.match(rf"^(?:{rx})", k):
            return nome
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido). O parêntese do fim
    ("Township Rollers (Gaborone)") vale primeiro como parte do nome; sem regra assim, sai."""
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
