"""Identidade dos clubes da Somália: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Mogadishu City Club", "Dekedda", "Elman").
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (somachamp.html: "includes ...", "aka ...", "formerly
  called", "now called") e pelas notas das páginas ("were renamed", "returned to their former denomination", "reverted to
  their former name"), e pelas decisões do Guilherme (24/12/2026, opção A):
  Mogadishu City Club = Conis = Banaadir Telecom = Banaadir Sports Club = Banaadir SC = Muqdisho City Club, com o
  Mogadishu Municipality (Muqdisho) dos títulos de 1975/76, 1986 e 1989 ("10 Mogadishu City Club [includes Mogadishu
  Municipality, Banaadir Telecom; formerly called Conis]"; "Banaadir Telecom were renamed Banaadir Sports Club", 2012;
  "Banaadir SC were renamed Mogadishu City Club", 2019); Dekedda = Ports Authority = Dekedaha = Dekadaha = Ports FC ("aka
  Dekedaha Naadiga, Dekedda or Dekadda", "Dekedda were renamed Ports FC", 2012; "Ports FC returned to their former
  denomination Dekedda", 2013/14); Sahafi Hotel = SITT = SITT Daallo = Sahafi FC = Saxafi Hotel ("SITT were renamed
  Sahafi Hotel", 2012); LLPP Jeenyo = Lavori Publici = Jeenyo United = Jeenyo FC ("Lavori Publici [now called LLPP
  Jeenyo]"; "founded in 1947 as Lavori Publici"); Gasko = GASCO = Kesco = Gesco ("GASCO [aka Kesco, Gesco]", 2004/06);
  Badbaado = Muqdisho FC = FC Badbaado ("Badbaado were renamed Muqdisho FC", 2015/16; "[=Security]", 2004/06); Jazeera
  SC = Mogadishu United = KIGS SC ("promoted side Mogadishu United were renamed Jazeera SC", 2019; "Jazeera were renamed
  KIGS SC", 2023/24; "KIGS reverted to their former name Jazeera", 2024/25); Feynuus = Fanuus = Faynuus; Bariga Dhexe =
  Barige Dhexe; Savana = Savaana; Singjet = Signjet (a grafia da tabela de 2015/16).
- Madbacadda = National Printing Agency, o campeão de 1983 ("National Printing Agency [aka Madbacadda Qaranka]"): o
  Madbacadda FC promovido em 2016/17 tem o mesmo nome somali, o ogol o chama de "Madbacadda Qaranka" e a Wikipédia en liga
  o "Madbacada FC" ao artigo "National Printing Agency FC" (a RSSSF não diz que é o mesmo clube; fica a conferir).
- Separados: o Heegan e o Somali Police (decisão do Guilherme: a RSSSF só diz "may be related"); o Marine Club, campeão
  de 1984 ("aka Badda; related to Dekadaha?"), e o Dekedda (a contagem da RSSSF os separa); o Dalsan de 2003 ("[Horseed?]")
  e o Horseed; o Gaadiidka e o Autoparco da tutela da ONU (fora do escopo: "does not include titles as Autoparco"). O
  "Muqdisho FC" de 2015/16 é o Badbaado, não o Mogadishu City Club.
- Nomes do ogol: "Dekedaha", "LLPP Jeenyo" (o Jeenyo FC de 2018 em diante), "Mogadishu United" (2019 e 2023/24: o Jazeera
  SC), "Madbacadda Qaranka", "Gantalaaha FC", "FC Midnimo", "Gasco FC", "Savaana FC". Nomes da Wikipédia en: "Lavori
  Pubblici", "Mogadiscio Municipality", "Gaadiikdka" (2022 e 2025/26).
- Nomes de exibição com a cidade ou o país, para não confundir com clubes de outros países: Marine Club (Mogadíscio) e
  Alba (Somália), o campeão de 1995 (a RSSSF não dá a cidade).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

MOG = ("Mogadíscio", "Banaadir")
AFG = ("Afgooye", "Shabeellaha Hoose")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {}
# país dos clubes que não são da Somália
PAIS: dict[str, str] = {}

_S = r"(?: (?:fc|sc|football club|sports club|club))?"   # sufixos ("Elman FC", "Heegan Football Club", "Dekedda SC")

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # (o "Muqdisho FC" de 2015/16 é o Badbaado: antes do Mogadishu City Club)
    ("Badbaado", rf"(?:fc )?badbaado{_S}$|muqdisho fc$|security$", MOG, 1900, 2100),
    ("Mogadishu City Club", rf"(?:mogadishu|muqdisho|mogadiscio) (?:city|municipality){_S}$|mcc$|conis$|"
                            rf"(?:b|banaadir|benaadir) ?telecom{_S}$|banaadir{_S}$", MOG, 1900, 2100),
    ("Dekedda", rf"(?:fc )?(?:dekedda|dekedaha|dekadaha|dekadda){_S}$|ports?(?: authority)?{_S}$", MOG, 1900, 2100),
    ("Marine Club (Mogadíscio)", r"marine club$", MOG, 1900, 2100),
    ("Sahafi Hotel", rf"sitt(?: daallo)?{_S}$|(?:sahafi|saxafi)(?: hotel)?{_S}$", MOG, 1900, 2100),
    ("LLPP Jeenyo", rf"(?:llpp )?jeenyo(?: united)?{_S}$|lavori pub+lici$", MOG, 1900, 2100),
    ("Gasko", rf"(?:gasco|gasko|kesco|gesco){_S}$", MOG, 1900, 2100),
    ("Jazeera SC", rf"jazeera{_S}$|kigs{_S}$|mogadishu united{_S}$", MOG, 1900, 2100),
    ("Elman", rf"elman{_S}$", MOG, 1900, 2100),
    ("Horseed", rf"horse?ed{_S}$", MOG, 1900, 2100),
    ("Heegan", rf"heegan{_S}$", MOG, 1900, 2100),
    # (a Wikipédia en escreve "Gaadiikdka" em 2022 e 2025/26)
    ("Gaadiidka", rf"(?:gaadiidka|gaadiikdka){_S}$", MOG, 1900, 2100),
    ("Super Shell", rf"(?:super|s) ?shell{_S}$", MOG, 1900, 2100),
    ("Feynuus", rf"(?:feynuus|faynuus|fanuus){_S}$", MOG, 1900, 2100),
    ("Bariga Dhexe", rf"barig[ae] dhexe{_S}$", MOG, 1900, 2100),
    ("Dalsan", rf"dalsan{_S}$", MOG, 1900, 2100),
    ("Savana", rf"sava+na{_S}$", NADA, 1900, 2100),
    ("Singjet", rf"(?:singjet|signjet){_S}$", NADA, 1900, 2100),
    ("SomaliFruit", rf"somali ?fruit{_S}$", NADA, 1900, 2100),
    ("Midnimo", rf"(?:fc )?midnimo{_S}$", NADA, 1900, 2100),
    ("Raadsan", rf"raadsan{_S}$", NADA, 1900, 2100),
    ("Rajo", rf"rajo{_S}$", NADA, 1900, 2100),
    ("Waxool", rf"waxool{_S}$", NADA, 1900, 2100),
    ("Batroolka", rf"batroolka{_S}$", NADA, 1900, 2100),
    ("Madbacadda", rf"madbacad+a(?: qaranka)?{_S}$|national printing agency{_S}$", MOG, 1900, 2100),
    ("Geeska Afrika", rf"geeska afrika{_S}$", NADA, 1900, 2100),
    ("Gantaalaha Afgooye", rf"gant(?:aa|a)la+ha(?: afgooye)?{_S}$", AFG, 1900, 2100),
    ("Jubba FC", rf"jubba{_S}$", NADA, 1900, 2100),
    # campeões que só aparecem na lista (de 1967 a 1995)
    ("Somali Police", r"somali police$|booliska$", MOG, 1900, 2100),
    ("Hoga", r"hoga$|xoogga$", MOG, 1900, 2100),
    ("Wagad", r"wagad$", MOG, 1900, 2100),
    ("Morris Supplies", r"morris supplies$", MOG, 1900, 2100),
    ("Alba (Somália)", r"alba$", NADA, 1900, 2100),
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
    ("Elman FC (Mogadishu)") e as notas entre colchetes saem."""
    if not nome:
        return None
    if nome.strip() in EXATOS:
        return EXATOS[nome.strip()] or None
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"\s*\(\?!?\)", "", nome)
    nome = re.sub(r"[*.]+$", "", nome).strip()
    if cidade and (r := _regra(chave(f"{nome} {cidade}"), ano)):
        return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    return _regra(chave(nome), ano)
