"""Identidade dos clubes da República Centro-Africana: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de
exibição.

- Todos os clubes da liga são de Bangui ("NB 1: all clubs are located in Bangui", na lista de campeões da RSSSF). Os
  homônimos do interior que jogam o Championnat National e as zonas (o Tempête Mocaf de Sibut e o de Bangassou, o SCAF de
  Bouar, o Olympique Réal de Bambari) ficam de fora com essas competições.
- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Olympique Réal de Bangui", "AS Tempête Mocaf",
  "DFC8"); os nomes genéricos levam a cidade ("Red Star de Bangui", "FC FDS (Bangui)", "CA Bangui" e "ASCOM Bangui":
  há um ASCOM no pacote do mar-1).
- Os que mudaram de nome são um só, pela RSSSF e pela decisão do Guilherme (24/12/2026, opção A):
  Olympique Réal de Bangui = Réal Olympique Castel ("Réal Olympique Castel apparently is now called Olympique Réal, aka
  Olympic", lista de campeões; a contagem dos 13 títulos já depende disso); Stade Centrafricain = SCAF Tocages ("Stade
  Centrafricain (aka SCAF Tocages)"); Sporting Club de Bangui = Publique Sportive Mouara = Sporting Moura ("Publique
  Sportive Mouara renamed later to Sporting Moura de Bangui, now called Sporting Club de Bangui", cafr94); FC FDS =
  FACA = Armée Centrafricaine FC = FCDS ("FACA = Forces Armées CA; aka FC de la Défense et Sécurité (FCDS)", cafr2020 e
  cafr2021; "Armée Centrafricaine FC [aka FC Force de Défense et de Sécurité]", cafr2013); Anges de Fatima = ASDR Fatima
  ("ASDR Fatima = AS Diables Rouges Fatima (A=Anges)"; os "Diables Rouges" de 1984); Espoir Club de Bégoua = ECB
  ("ECB = Espérance Club Bégoua", cafr2020; "Espoir Club de Bégoua" nas tabelas da mesma página).
- Separados: o Castel Foot e o Olympique Réal (os dois na tabela de 2004); o Espérance do 5e Arrondissement (EFC5) e o
  Espoir Club de Bégoua (ECB, as duas siglas na mesma tabela de 2019/20); o FC SOS de Gbangouma e o SOS Pius Njawe
  (sem nota que os ligue); o FCDN de 2001 ("Forces Centrafricaines de Défense Nationale") e o FC FDS (sem nota).
- A conferir: o "Abeilles du Stade Centrafricain" do playoff de 1999 entrou como o Stade Centrafricain (o nome diz "du
  Stade Centrafricain"; nenhuma nota).
- Nomes do ogol: "AS Tempête Mocaf", "DFC8", "Réal Comboni" (o ogol põe o Réal Comboni na fase final de 2003, onde a
  RSSSF tem o Olympique Réal: fica a RSSSF).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

BGI = ("Bangui", "Bangui")
NADA = ("", "")

# grafias que não são clube: o adversário desconhecido ("DFC6 bt N.N.", 2019/20) fica de fora
EXATOS: dict[str, str] = {n: "" for n in ("N.N.", "N.N")}
# país dos clubes que não são da República Centro-Africana
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    ("Olympique Réal de Bangui", r"(?:real olympique castel|olympi(?:que|c)(?: real)?(?: de)?(?: bangui)?|orb|"
                                 r"olympic real de bangui orb)$", BGI, 1900, 2100),
    ("AS Tempête Mocaf", r"(?:as )?tempete(?: mocaf)?(?: de bangui)?$", BGI, 1900, 2100),
    ("Anges de Fatima", r"(?:les )?anges(?: sdr)?(?: de)?(?: fatima)?$|asdr fatima$|fatima$|diables rouges(?: fatima)?$|"
                        r"anges fatima$", BGI, 1900, 2100),
    ("Stade Centrafricain", r"(?:stade centrafricain|scaf)(?: tocages)?(?: scaf)?(?: de bangui)?$|"
                            r"stade centralafricain(?: tocages)?$|abeilles du stade centrafricain$", BGI, 1900, 2100),
    ("Stade Centrafricain", r"abeilles$", BGI, 1999, 1999),   # (o playoff de 1999: "Abeilles du Stade Centrafricain")
    ("DFC8", r"(?:dfc ?8|dcf8|dfc6|dfc|diplomates?(?: fc| football club)?(?: du)?(?: 8(?:eme|e)?(?: arrondissement)?)?"
             r"(?: dfc 8)?|diplomate football club du 8eme arrondissement dfc 8|"
             r"diplomates football club du 8eme arrondissement|dfc 8e arrondissement)$", BGI, 1900, 2100),
    ("TP USCA", r"(?:tp |tout puissant )?(?:usca|union sportive centrafricaine)(?: de)?(?: bangui)?(?: usca)?(?: foot)?$|"
                r"us centrafricaine$|union sportive centrafricaine de bangui usca$", BGI, 1900, 2100),
    ("US Cattin", r"(?:us|union sportive) cattin$", BGI, 1900, 2100),
    ("Sporting Club de Bangui", r"(?:publique sportive|sportive|sporting) mou?a?ra$|publique sportive de maroua$|"
                                r"sporting club(?: de)?(?: bangui)?(?: scb)?$|scb$|sc bangui$|sporting mouara$",
     BGI, 1900, 2100),
    ("FC FDS (Bangui)", r"faca(?: fc)?$|forces armees(?: ca| centrafricaines?)$|fc fds(?: bangui)?$|fcds$|"
                        r"(?:fc )?armee(?: centrafricaine)?(?: fc)?$|"
                        r"fc (?:de la )?force(?:s)? de(?: la)? defense et (?:de )?securite$|"
                        r"football club force de la defense et de securite$", BGI, 1900, 2100),
    ("FCDN", r"fcdn$", BGI, 1900, 2100),
    ("Red Star de Bangui", r"red ?star(?: fc)?(?: de)?(?: bangui)?$", BGI, 1900, 2100),
    ("ASOPT", r"asopt$|aspot$|association sportive des postes et telecommunications$", BGI, 1900, 2100),
    ("AS Pétroca", r"(?:as )?petroca$", BGI, 1900, 2100),
    ("ASCOM Bangui", r"ascom$|association sportive des commercants(?: ascom)?$", BGI, 1900, 2100),
    ("AC Voie Navigable", r"acvn$|ac voie navigable(?: acvn)?$|athletic club voie fluviale(?: acvn)?$", BGI, 1900, 2100),
    ("Avia Sport", r"avia ?sport$", BGI, 1900, 2100),
    ("ASP Socatel", r"(?:asp )?socatel$", BGI, 1900, 2100),
    ("Castel Foot", r"castel ?foot$|castel fooot$", BGI, 1900, 2100),
    ("Espérance du 5e Arrondissement", r"esperance(?: fc| football club| club)?(?: du| de)?(?: 5(?:eme|e)?)?"
                                       r"(?: a?r+ondissement)?(?: esp 5)?$|efc5$|esp 5$", BGI, 1900, 2100),
    ("Espoir Club de Bégoua", r"ecb$|espoir(?: club)?(?: de)? beg?u?oua$|ec begoua$|esperance club begoua$",
     BGI, 1900, 2100),
    ("CS Plateau", r"(?:cs|cercle sportif)(?: du)? plateau$|plateau$", BGI, 1900, 2100),
    ("Sica Sport", r"sica ?sports?$", BGI, 1900, 2100),
    ("Mpoko Sport", r"m ?poko sports?$", BGI, 1900, 2100),
    ("AS Kpéténé Star", r"(?:as )?(?:kpetene|pketene) ?star(?: fc)?$|kpetene$", BGI, 1900, 2100),
    ("Asset de Gobongo", r"as?set(?: de)?(?: g[ao]bongo)?$", BGI, 1900, 2100),
    ("Anégrée Freese", r"ann?egree(?: freese| freeze| fc)?$", BGI, 1900, 2100),
    ("Réal Comboni", r"(?:real )?comboni(?: fc)?$", BGI, 1900, 2100),
    ("FC SOS de Gbangouma", r"(?:fc )?sos(?: de)?(?: gbangouma)?$", BGI, 1900, 2100),
    ("SOS Pius Njawe", r"sos pius njawe(?: fc)?$", BGI, 1900, 2100),
    ("AS Gbangré", r"(?:as )?gbangre(?: sport)?$|asg5$", BGI, 1900, 2100),
    ("RC3", r"rc3$|racing club du 3eme arrondissement$", BGI, 1900, 2100),
    ("UFC Bangui", r"ufc(?: bangui)?$|ufcb$|universite(?: football club| fc)?(?: de)?(?: bangui)?$", BGI, 1900, 2100),
    ("JS Boeing", r"jsb$|js boeing$|jeunesse sportive de boeing$", BGI, 1900, 2100),
    ("CA Bangui", r"cab$|club athletique bangui$", BGI, 1900, 2100),
    ("EFDY", r"efdy$|ecole de foot djimi yanibada$", BGI, 1900, 2100),
    ("AS CNSS", r"(?:as )?cnss$", BGI, 1900, 2100),
    ("AS Tongolo", r"(?:as |fc )?tongolo$", BGI, 1900, 2100),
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
    ("Stade Centrafricain (SCAF)", "Olympic Réal de Bangui (ORB)") vale primeiro como parte do nome; sem regra assim,
    sai."""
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
