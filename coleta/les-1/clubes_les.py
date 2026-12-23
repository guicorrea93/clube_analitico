"""Identidade dos clubes do Lesoto: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Matlama", "Lioli", "Bantu de Mafeteng").
- Um clube só em cada caso, pela lista de títulos da RSSSF (lesochamp.html) e pelas notas das páginas (decisão do
  Guilherme, 23/12, opção A):
  Lesotho Defence Force = LDF = RLDF = LPF ("Lesotho Defence Forces [LDF; formerly Royal Lesotho Defence Forces, Lesotho
  Paramilitary Forces]"; "LDF = (Royal) Lesotho Defence Force", 2001/02); Lesotho Correctional Services = LCS = LPS
  ("Lesotho Correctional Services [LCS; includes Lesotho Prisons Service]"; "LCS (Maseru) [aka LPS]", 2004/05);
  Maseru Brothers = Maseru United = "Maseru Utd. Brothers" ("Maseru Brothers [includes Maseru United]").
- Trocas de nome das notas das páginas: Sundawana = Mpharane Celtics ("Mpharane Celtics were renamed Sundawana",
  2014/15); Likila United = Qalo FC ("Qalo FC were renamed Likila United", 2014/15).
- Juntados sem nota explícita (a revisão confere): Lesotho Mounted Police Service = LMPS (Maseru) = RLMP (1988 a 1993;
  o "Royal" saiu, como no RLDF = LDF); Roma Rovers = NUL Rovers = Rovers (Roma) = Maseru Rovers (1988 a 1993; a RSSSF
  escreve "Rovers (Roma, Maseru)", e em 1999 o "NUL Rovers (Roma)" da tabela é o "Roma Rovers" de um jogo); Mazenod
  Swallows = Swallows = Maseru Swallows (1988 e 1989; "Swallows (Mazenod, Maseru)" e "Swallows FC Maseru"); Butha-Buthe
  Warriors = BB Warriors = Botha Bothe Warriors; Mphatlalatsane (Maseru até 2008/09, Leribe de 2009/10 em diante);
  Maseru Naughty Boys = Naughty Boys (2022/23 e 2023/24).
- Separados: o LMPS de Mafeteng (2006/07, "LMPS (Mafeteng)", "Mafeteng LMPS") e o de Maseru; o Police (Maseru), campeão
  de 1972, e o LMPS (a lista da RSSSF conta o Police à parte; a Wikipédia en liga o "Police FC" ao LMPS); o Maseru FC
  (1975) e o Maseru Brothers.
- Nomes genéricos levam a cidade ("Arsenal de Maseru", "Bantu de Mafeteng", "Roaring Lions de Maputsoe", "Joy de
  Hlotse", "Galaxy de Hlotse", "School Boys de Maseru", "Ambassadors de Maseru") ou o país, quando a cidade não é
  conhecida ("Chelsea (Lesoto)"): Arsenal, Chelsea, Roaring Lions, Naughty Boys, Bantu Rovers e Galaxy já existem em
  outros pacotes.
- Nomes do ogol: "LDF FC", "LCS", "LMPS FC", "Bantu FC", "Kick4life FC", "Sky Battalion FC"; o "Arsenal Maseru" de
  2023/24 e 2024/25 é o ACE Maseru da RSSSF, e o "Likila United" de 2023/24 é o Limkokwing University (os jogos batem).
- Grafias que não são clube: "Leribe" (1999, "Leribe 1-1 Linare") e "Teyateyaneng" (2006/07, "Teyateyaneng 1-2 Lioli"),
  a cidade no lugar do adversário (EXATOS: os jogos ficam de fora).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

MAS = ("Maseru", "Maseru")
ROM = ("Roma", "Maseru")
MAZ = ("Mazenod", "Maseru")
MOR = ("Morija", "Maseru")
MTS = ("Matsieng", "Maseru")
MAF = ("Mafeteng", "Mafeteng")
HLO = ("Hlotse", "Leribe")
MPT = ("Maputsoe", "Leribe")
TEY = ("Teyateyaneng", "Berea")
MOH = ("Mohale's Hoek", "Mohale's Hoek")
MPH = ("Mpharane", "Mohale's Hoek")
QUT = ("Quthing", "Quthing")
BBT = ("Butha-Buthe", "Butha-Buthe")
MOK = ("Mokhotlong", "Mokhotlong")
NADA = ("", "")

# grafias que não são clube: a cidade no lugar do adversário (1999 e 2006/07); os jogos ficam de fora
EXATOS: dict[str, str] = {n: "" for n in ("Leribe", "Teyateyaneng")}
# país dos clubes que não são do Lesoto (nenhum)
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ------------------------------------------------------------------------------------- forças armadas e polícia
    ("Lesotho Defence Force", r"(?:royal )?lesotho (?:defen[cs]e|paramilitary) forces?(?: football club| fc)?$|"
                              r"(?:r ?)?ldf(?: fc)?$|lpf$", MAS, 1900, 2100),
    ("Lesotho Correctional Services", r"lesotho (?:correctional services?|prisons? services?(?: s)?)(?: fc)?$|"
                                      r"lcs(?: fc)?$|lps$|lcd$", MAS, 1900, 2100),
    ("LMPS de Mafeteng", r"(?:mafeteng (?:lmps|mpls)|lmps(?: fc)? mafeteng)$", MAF, 1900, 2100),
    ("Lesotho Mounted Police Service", r"(?:royal )?lesotho mounted police services?(?: fc)?$|(?:maseru )?lmps(?: fc)?"
                                       r"(?: maseru)?$|rlmp$", MAS, 1900, 2100),
    ("Police de Maseru", r"police(?: fc)?(?: maseru)?$", MAS, 1900, 2100),
    # ----------------------------------------------------------------------------------------------------- Maseru
    ("Matlama", r"matlama(?: fc)?(?: maseru)?$", MAS, 1900, 2100),
    # (o ogol chama o ACE Maseru de "Arsenal Maseru", com o código do Arsenal, em 2023/24 e 2024/25, e o Limkokwing
    # University de "Likila United", com o código do Likila, em 2023/24: os jogos, as datas e os placares batem)
    ("ACE Maseru", r"arsenal maseru$", MAS, 2023, 2024),
    ("Limkokwing University", r"likila united$", MAS, 2023, 2023),
    ("Arsenal de Maseru", r"arsenal(?: fc)?(?: maseru)?$", MAS, 1900, 2100),
    ("Maseru Brothers", r"maseru (?:utd |united )?brothers$|maseru united$", MAS, 1900, 2100),
    ("Maseru FC", r"maseru(?: fc)?$", MAS, 1900, 2100),
    ("Likhopo", r"(?:fc )?likhopo(?: fc)?(?: maseru)?$", MAS, 1900, 2100),
    ("Lerotholi Polytechnic", r"lerotholi(?: pol[iy]technics?)?(?: fc)?(?: maseru)?$", MAS, 1900, 2100),
    ("Lifefo", r"lif[eo]fo(?: fc)?(?: maseru)?$", MAS, 1900, 2100),
    ("School Boys de Maseru", r"school boys(?: maseru)?$", MAS, 1900, 2100),
    ("Ambassadors de Maseru", r"ambassadors(?: fc)?(?: maseru)?$", MAS, 1900, 2100),
    ("Maseru Naughty Boys", r"(?:maseru )?naughty boys(?: fc)?$", MAS, 1900, 2100),
    ("Mazenod Swallows", r"(?:mazenod |maseru )?swallows(?: fc)?(?: mazenod)?(?: maseru)?$", MAZ, 1900, 2100),
    ("Roma Rovers", r"(?:nul |roma |maseru )?rovers(?: fc)?(?: roma)?(?: maseru)?$", ROM, 1900, 2100),
    ("Manonyane", r"manonyane(?: fc)?(?: roma)?$", ROM, 1900, 2100),
    ("Roma Boys", r"roma boys$", ROM, 1900, 2100),
    ("Lijabatho", r"lijabatho(?: fc)?(?: morija)?$", MOR, 1900, 2100),
    ("Mabeoana", r"mabeoana(?: fc)?(?: matsieng)?$", MTS, 1900, 2100),
    ("FC Kick 4 Life", r"(?:fc )?kick ?4 ?life(?: fc)?(?: maseru)?$", MAS, 1900, 2100),
    ("Sefothafotha", r"sefotha ?fotha(?: fc)?(?: maseru)?$", MAS, 1900, 2100),
    ("Qoaling Highlanders", r"qoaling highlanders$", MAS, 1900, 2100),
    ("Sekamaneng Young Stars", r"sekamaneng (?:y|young) stars(?: fc)?$", MAS, 1900, 2100),
    ("Limkokwing University", r"limko?kwing univ(?:ersity)?(?: fc)?$|lu$", MAS, 1900, 2100),
    ("ACE Maseru", r"ace(?: maseru)?$", MAS, 1900, 2100),
    ("Maradona Juniors", r"maradona j(?:uniors| rs)$", MAS, 1900, 2100),
    ("Chelsea (Lesoto)", r"chelsea(?: fc)?$", NADA, 1900, 2100),
    ("Uba Stars", r"uba stars$", NADA, 1900, 2100),
    ("Sky Battalion", r"sky batt?all?ion(?: fc)?$", NADA, 1900, 2100),
    ("Maduma", r"maduma(?: fc)?$", NADA, 1900, 2100),
    ("Melele", r"melele(?: fc)?$", NADA, 1900, 2100),
    ("Machokha", r"machokha(?: fc)?$", NADA, 1900, 2100),
    ("Members", r"members(?: fc)?$", NADA, 1900, 2100),
    ("Maroala", r"maroala(?: fc)?$", NADA, 1900, 2100),
    # ---------------------------------------------------------------------------------------------- o resto do país
    ("Bantu de Mafeteng", r"bantu(?: united| fc| rovers)?(?: mafeteng)?$", MAF, 1900, 2100),
    ("Linare", r"linare(?: fc)?(?: leribe| hlotse)?$", HLO, 1900, 2100),
    ("Joy de Hlotse", r"joy(?: fc)?(?: leribe| hlotse)?$", HLO, 1900, 2100),
    ("Galaxy de Hlotse", r"galaxy(?: fc)?(?: hlotse)?$", HLO, 1900, 2100),
    ("CCX", r"ccx(?: fc)?(?: hlotse)?$", HLO, 1900, 2100),
    ("Mphatlalatsane", r"mphatlalatsa(?:ne)?(?: fc)?(?: leribe| maseru)?$", HLO, 1900, 2100),
    ("Roaring Lions de Maputsoe", r"roaring lions(?: maputsoe)?$", MPT, 1900, 2100),
    ("Nyenye Rovers", r"nyenye rovers(?: maputsoe)?$", MPT, 1900, 2100),
    ("Lioli", r"lioli(?: fc)?(?: teyateyaneng| teyateyenang)?$", TEY, 1900, 2100),
    ("Majantja", r"ma(?:j|ch|tj)antj?a(?: fc)?(?: mohale s hoek| quthing)?$", MOH, 1900, 2100),
    ("Sundawana", r"sundawana(?: mpharane)?$|mpharane celtics$", MPH, 1900, 2100),
    ("Liphakoe", r"liphakoe(?: fc)?(?: quthing)?$", QUT, 1900, 2100),
    ("Quthing Flowers", r"quthing flowers?$", QUT, 1900, 2100),
    ("Butha-Buthe Warriors", r"(?:bb |botha bothe |butha buthe )?warriors(?: butha buthe)?$", BBT, 1900, 2100),
    ("Butha-Buthe Fast XI", r"(?:bb|buthe buthe|butha buthe) fast xi$", BBT, 1900, 2100),
    ("Butha-Buthe Roses", r"(?:bb|botha bothe|butha buthe) roses$", BBT, 1900, 2100),
    ("Likila United", r"likila united$|qalo(?: fc)?(?: butha buthe)?$", BBT, 1900, 2100),
    ("Lifofane", r"lifofane(?: fc)?(?: botha bothe| butha buthe)?$", BBT, 1900, 2100),
    ("Mzamane", r"mzamane(?: mokhotlong)?$", MOK, 1900, 2100),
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
    ("LMPS (Mafeteng)", "Rovers (Roma, Maseru)") vale primeiro como parte do nome; sem regra assim, sai."""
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
