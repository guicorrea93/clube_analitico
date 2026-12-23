"""Identidade dos clubes de Serra Leoa: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("FC Kallon", "Bo Rangers", "Wilberforce
  Strikers").
- Os que mudaram de nome são um só, pela lista de campeões da RSSSF (sierchamp.html: "Kallon FC (includes Sierra
  Fisheries)") e pelas notas das páginas:
  FC Kallon = Sierra Fisheries ("Kallon FC (Sierra Fisheries)", "[ex- Sierra Fisheries]", 2000/01; "[formerly Sierra
  Fisheries]", 2005); Bo Rangers = Kakua Rangers (a mesma temporada chama o clube de Bo dos dois nomes: "Kakua Rangers
  0-1 Ports Authority" na 1ª rodada de 2000/01 e "Bo Rangers" na tabela; "8.Kakua Rangers [Bo]" nas tabelas de 2007/08 e
  "Bo Rangers" nos jogos; o mesmo em 2008/09 e 2009/10); Wilberforce Strikers = Central Parade = Cenegal FC ("Cenegal FC
  were renamed Central Parade FC", 2007/08; "Central Parade renamed Wilberforce Strikers at the halfway stage",
  2022/23); East End Tigers = Gem Stars ("Gem Stars were renamed East End Tigers", 2019); Freetonians SLIFA = Mount
  Aureol SLIFA ("Mount Aureol SLIFA were renamed Freetonians SLIFA", 2022/23); Bullom Stars = Lamboi ("Lamboi were
  renamed Bullom Stars", 2024/25); Mount Aureol = Mount Aureol Strikers = Mount Aureol Galaxy (a tabela e os jogos da
  mesma temporada, 2007/08 e 2008/09).
- Freetown City = Freetown United: a Wikipédia en ("Freetown City (includes Freetown United)", e o campeão de 1989 como
  Freetown City), a pesquisa de escopo e o ogol (que chama o Freetown City de 2021/22 a 2025/26 de "Freetown United" em
  parte dos jogos); a RSSSF não liga os dois (pendência no documentar.py).
- Nomes do ogol: "Kallon FC", "Bullom Stars FC", "Central Parade" (o Wilberforce Strikers, também depois da troca de
  nome), "Mount Aureol SLIFA" (o Freetonians SLIFA, também depois da troca), "Real Republicans Freetown".
- As seleções distritais de 1982 com o nome do clube que a página dá: "Port Loko District \"Bai Bureh Warriors\"" e
  "Kenema District \"Kamboi Eagles\"" (os mesmos clubes da tabela de 1990); "Bo District \"Kakua Warriors\"" fica como
  Kakua Warriors (a página não o liga ao Kakua Rangers).
- Separados (sem nota que os ligue): o Mount Aureol (1995/96 a 2008/09) e o Mount Aureol SLIFA (de 2021/22); o
  Kahunla Rangers de Kenema e o Bo Rangers; o Eastern Rangers (1995/96) e o Easton Rangers (os grupos de qualificação de
  2000/01, fora do escopo).
- Erros de digitação: "Kambul Eagles" (1995/96) é o Kamboi Eagles (o clube de Kenema que joga os anos de antes e de
  depois); "Gold Leopards" (1999/2000) é o Golf Leopards; "Napean Stars" é o Nepean Stars; "Ports Authroity" e "Port
  Authority" são o Ports Authority.
- Nomes com a cidade (nome igual ou genérico): Real Republicans de Freetown (o de Gana é o "Real Republicans" da
  gha-1), Ports Authority de Freetown (há o Gambia Ports Authority e o Nigerian Ports Authority); com o país: Young
  Professionals (Serra Leoa).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

FRE = ("Freetown", "Western Area")
NEW = ("Newton", "Western Area")
KOI = ("Koidu", "Eastern")
KEN = ("Kenema", "Eastern")
TON = ("Tongo", "Eastern")
BO = ("Bo", "Southern")
MAK = ("Makeni", "Northern")
MAG = ("Magburaka", "Northern")
PLK = ("Port Loko", "North West")
LUN = ("Lungi", "North West")
SUL = ("", "Southern")
LES = ("", "Eastern")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {}
# país dos clubes que não são de Serra Leoa
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ------------------------------------------------------------------------------------------------- Freetown
    ("East End Lions", r"east end lions$", FRE, 1900, 2100),
    ("Mighty Blackpool", r"(?:mighty )?blackpool$", FRE, 1900, 2100),
    ("FC Kallon", r"(?:fc )?kallon(?: fc)?$|sierra fisheries$", FRE, 1900, 2100),
    ("Ports Authority de Freetown", r"ports? auth\w*(?: fc)?$", FRE, 1900, 2100),
    ("Real Republicans de Freetown", r"real republicans?(?: freetown)?$", FRE, 1900, 2100),   # ("Real Republicans Freetown": ogol)
    ("Old Edwardians", r"old edwardians$", FRE, 1900, 2100),
    ("Freetown City", r"freetown (?:city|united)(?: council)?$", FRE, 1900, 2100),
    ("Wilberforce Strikers", r"wilberforce strikers$|central parade(?: fc)?$|cenegal(?: fc)?$", FRE, 1900, 2100),
    ("Freetonians SLIFA", r"(?:freetonians|mount aureol) slifa$", FRE, 1900, 2100),
    ("Mount Aureol", r"mount aureol(?: strikers| galaxy)?$", FRE, 1900, 2100),
    ("Golf Leopards", r"gol[fd] leopards$", FRE, 1900, 2100),
    ("Goderich United", r"goderich united$", FRE, 1900, 2100),
    ("Wellington People", r"wellington(?: people)?(?: fc)?$", FRE, 1900, 2100),
    ("Regent Olympic", r"regents? olympic(?: fc)?$", FRE, 1900, 2100),
    ("Kissy All Stars", r"kissy all stars$", FRE, 1900, 2100),
    ("FC Johansen", r"(?:fc )?johansen$", FRE, 1900, 2100),
    ("RSLAF", r"rslaf(?: fc)?$", FRE, 1900, 2100),
    ("Sierra Leone Police", r"sierra leone police(?: fc)?$", NADA, 1900, 2100),
    ("Bhantal", r"bhantal(?: fc)?$", FRE, 1900, 2100),
    ("Star Sport Academy", r"star sports?(?: academy)?$", FRE, 1900, 2100),
    ("Anti Drugs Strikers", r"anti drugs?(?: strikers| fc)?$", NEW, 1900, 2100),
    # ---------------------------------------------------------------------------------------------- Interior
    ("Diamond Stars", r"diamond stars$", KOI, 1900, 2100),
    ("Kamboi Eagles", r"kamb(?:oi|ul) eagles$|kenema district$", KEN, 1900, 2100),
    ("Kahunla Rangers", r"kahunla rangers$", KEN, 1900, 2100),
    ("East End Tigers", r"east end tigers$|gem stars(?: fc)?$", TON, 1900, 2100),
    ("Bo Rangers", r"bo rangers$|kakua rangers$", BO, 1900, 2100),
    ("Kakua Warriors", r"bo district$|kakua warriors$", BO, 1900, 2100),
    ("Nepean Stars", r"n[ae]pean stars$", BO, 1900, 2100),
    ("Wusum Stars", r"wusum stars$", MAK, 1900, 2100),
    ("Area Best", r"area best(?: fc)?$", MAK, 1900, 2100),
    ("Golden Dragons", r"golden dragons?$", MAG, 1900, 2100),
    ("Kholifa Stars", r"kholifa stars$", MAG, 1900, 2100),
    ("Bai Bureh Warriors", r"bai bureh warriors$|port loko district$", PLK, 1900, 2100),
    ("Bullom Stars", r"bullom stars$|lamboi$", LUN, 1900, 2100),
    ("Luawa", r"luawa(?: fc)?$", NADA, 1900, 2100),
    ("Abacha City", r"abacha city$", NADA, 1900, 2100),
    ("Kasila Stars", r"kasila stars$", SUL, 1900, 2100),
    ("Hydara Stars", r"hydara stars$", NADA, 1900, 2100),
    ("Tikonko Fisheries", r"tikonko fisheries$", NADA, 1900, 2100),
    ("Eastern Rangers", r"eastern rangers$", NADA, 1900, 2100),
    ("Young Professionals (Serra Leoa)", r"young professionals$", NADA, 1900, 2100),
    # (1981: os dois da disputa do 3º lugar, só com o nome da página)
    ("Maes", r"maes$", NADA, 1900, 2100),
    ("Kono", r"kono$", LES, 1900, 2100),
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
    ("East End Lions (Freetown)", "Gem Stars (Kono)") vale primeiro como parte do nome; sem regra assim, sai."""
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
