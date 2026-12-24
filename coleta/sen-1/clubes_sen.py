"""Identidade dos clubes do Senegal: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome de hoje ou o mais usado pela RSSSF recente ("ASC Jaraaf", "Casa Sports", "US Gorée");
- as páginas abreviam os nomes nas rodadas ("Port", "Rail", "Douane", "Diaraf", "Jne d'Arc", "GFC", "USO"): cada grafia
  na regra do clube;
- o mesmo clube com outro nome é um só (decisão D-29 a), pela lista de títulos e pelas notas das páginas da RSSSF:
  ASC Jaraaf = ASC Diaraf = Foyer France ("ASC Jaraaf (Dakar) [includes Foyer France]"); Sonacos = Suneor ("ASC SONACOS
  changed name to SUNEOR", 2006/07); Port Autonome = UCST Port Autonome; Guédiawaye FC = GFC
  ("Guédiawaye Football Club (Gfc)", 2006/07) = Grand Yoff FC ("Guédiawaye FC changed name to Grand Yoff FC", 2006/07);
  US Ouakam = ESO ("US = Union Sportive; club formerly known as ESO",
  2002/03: a Entente Sotrac-Ouakam, de 1995, voltou ao nome do Ouakam); CSS = Assur ("CSS were renamed Assur", 2013);
  ASC Police = ASF Police = AS Police; ASFA = AS Forces Armées;
- nomes que já existiam no banco levam a cidade: "AS Douanes de Dakar" e "ASC Police de Dakar" (os da Mauritânia estão
  na mtn-1);
- decisões da revisão (docs/revisao/decisoes-guilherme.md):
  - D-150 C (SEN1-D2): o Sonacos de 1992/93 em diante continua o SEIB Diourbel (RSSSF "Sonacos (Diourbel) [includes
    SEIB; now called Suneor]"; Wikipédia fr "1941-1991 : SEIB Diourbel; 1991-2006 : Sonacos; 2006- Suneor"): um clube
    "Sonacos", com "SEIB" como nome da época até 1990/91 (4 títulos); o SONACOS que jogou a 1988/89 ao lado do SEIB é
    outro clube, à parte ("Sonacos (1988)");
  - D-151 A (SEN1-D3): ASC Niayes (Pikine) = AS Pikine (Wikipédia fr: "En 2006 ... le club change de nom, est prend
    celui de l'AS Pikine"): um clube "AS Pikine", com "ASC Niayes" / "ASC Niayes-Pikine" como nome da época até 2006
    (o ETICS de Mboro, que em 2023 virou "Niayes FC", é outro clube);
  - D-152 A (SEN1-D4): Touré Kunda = Mbour Petite Côte ("merger between Touré Kunda and several other clubs in Mbour":
    o Touré Kunda absorveu clubes das divisões de baixo, ficou com a vaga e com a data de fundação): um clube "Mbour
    Petite Côte", com "Touré Kunda" como nome da época até 2013/14;
- ficaram separados (sem fonte que os junte): Espoir de Saint-Louis (campeão de 1967) e ASC La Linguère; Olympique de
  Thiès e US Rail; SOTRAC e US Ouakam (a fusão de 1995); Renaissance de Dakar e Renaissance Sportive de Yoff (os dois
  na mesma tabela de 2010/11); Stade de Mbour e Mbour Petite Côte; "Le Luqator de Mbour" (8º em 1984; a Wikipédia fr põe
  o Stade de Mbour nesse lugar, mas sem 2ª fonte não se junta: SEN1-019);

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

DKR = ("Dakar", "Dakar")
GOR = ("Gorée", "Dakar")
PIK = ("Pikine", "Dakar")
GUE = ("Guédiawaye", "Dakar")
RUF = ("Rufisque", "Dakar")
THI = ("Thiès", "Thiès")
MBO = ("Mbour", "Thiès")
TIV = ("Tivaouane", "Thiès")
MBR = ("Mboro", "Thiès")
SLO = ("Saint-Louis", "Saint-Louis")
RTL = ("Richard-Toll", "Saint-Louis")
ZIG = ("Ziguinchor", "Ziguinchor")
BIG = ("Bignona", "Ziguinchor")
KAO = ("Kaolack", "Kaolack")
LOU = ("Louga", "Louga")
DIO = ("Diourbel", "Diourbel")
FAT = ("Fatick", "Fatick")
TAM = ("Tambacounda", "Tambacounda")
NADA = ("", "")

_C = (r"(?: (?:dakar|goree|grand dakar|pikine|guediawaye|rufisque|thies|mbour|m bour|tivaouane|mboro|saint louis|"
      r"st louis|richard toll|ziguinchor|bignona|kaolack|louga|diourbel|djourbel|fatick|tambacounda|saly|"
      r"deni biram ndao|dahra djolof|yoff|dakar plateau))?")
# nome de exibição -> regex (sobre a chave do nome, com o parêntese da cidade quando há), cidade e região, anos
EXATOS: dict[str, str] = {}
# país dos clubes que não são do Senegal
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    ("ASC Jaraaf", r"(?:asc )?(?:jaraaf|jaaraf|diaraf)" + _C + r"$|foyer france(?: senegal)?" + _C + r"$", DKR, 1900, 2100),
    ("ASC Jeanne d'Arc", r"(?:asc |as )?(?:jeanne|jne|je) d ?arc" + _C + r"$", DKR, 1900, 2100),
    # (D-150 C: o SEIB é o Sonacos com o nome da época; o SONACOS de 1988/89, que jogou ao lado do SEIB, é outro clube)
    ("Sonacos", r"seib" + _C + r"$", DIO, 1900, 1991),
    ("Sonacos (1988)", r"(?:asc )?sonacos" + _C + r"$", DIO, 1988, 1988),
    ("Sonacos", r"(?:asc )?sonacos(?: bfp)?" + _C + r"$|(?:asc )?suneor" + _C + r"$", DIO, 1900, 2100),
    ("Port Autonome", r"(?:ucst )?port(?: autonome)?" + _C + r"$", DKR, 1900, 2100),
    ("AS Douanes de Dakar", r"(?:as |asc )?(?:des )?douanes?" + _C + r"$", DKR, 1900, 2100),
    ("US Gorée", r"(?:us |union sportive de )?goree" + _C + r"$", GOR, 1900, 2100),
    ("Casa Sports", r"casa sports?" + _C + r"$", ZIG, 1900, 2100),
    ("ASEC Ndiambour", r"(?:asec |asac |asc )?ndiamb(?:our|iour|ou)" + _C + r"$", LOU, 1900, 2100),
    ("ASC La Linguère", r"(?:asc )?(?:la )?lingu[eè]re" + _C + r"$", SLO, 1900, 2100),
    ("Espoir de Saint-Louis", r"espoir(?: de)?" + _C + r"$", SLO, 1900, 2100),
    ("Saint-Louisienne", r"saint louisienne$", SLO, 1900, 2100),
    ("Olympique de Thiès", r"olympique(?: thies)?$", THI, 1900, 1990),
    ("US Rail", r"(?:us )?rail" + _C + r"$", THI, 1900, 2100),
    ("ASFA", r"asfa" + _C + r"$|as forces armees$", DKR, 1900, 2100),
    ("ASC Police de Dakar", r"(?:asf |asc |as )?police" + _C + r"$", DKR, 1900, 2100),
    ("US Ouakam", r"(?:us )?ouakam" + _C + r"$|uso$|eso" + _C + r"$|entente sotrac ouakam$", DKR, 1900, 2100),
    ("SOTRAC", r"sotrac" + _C + r"$", DKR, 1900, 2100),
    ("Génération Foot", r"generation foot" + _C + r"$", ("Déni Biram Ndao", "Dakar"), 1900, 2100),
    ("Teungueth FC", r"teungueth(?: fc)?" + _C + r"$", RUF, 1900, 2100),
    ("Diambars", r"diambars(?: de saly)?" + _C + r"$", ("Saly", "Thiès"), 1900, 2100),
    ("AS Pikine", r"(?:as )?pikine$", PIK, 1900, 2100),
    # (D-151 A: o ASC Niayes é o AS Pikine com o nome de antes de 2006; o "Niayes FC" de 2023 é o ETICS, fora daqui)
    ("AS Pikine", r"(?:asc )?niay[eè]s(?: pikine)?" + _C + r"$", PIK, 1900, 2009),
    ("Guédiawaye FC", r"guediawaye(?: fc)?" + _C + r"$|gfc$", GUE, 1900, 2100),
    ("Guédiawaye FC", r"grand yoff(?: fc)?$", GUE, 2006, 2007),   # "Guédiawaye FC changed name to Grand Yoff FC"
    ("Dakar Sacré-Cœur", r"(?:dakar )?sacre c(?:oe|œ)?ur$", DKR, 1900, 2100),
    ("DUC", r"duc" + _C + r"$|dakar u(?:niversite )?c(?:lub)?(?: duc)?$", DKR, 1900, 2100),
    ("CSS Richard-Toll", r"css" + _C + r"$|css richard toll$|assur" + _C + r"$", RTL, 1900, 2100),
    ("Stade de Mbour", r"stade (?:de )?m ?bour" + _C + r"$|mbour$", MBO, 1900, 2100),
    # (D-152 A: o Touré Kunda é o Mbour Petite Côte com o nome de antes da fusão de 2014; o ogol já dá o nome de hoje em
    # 2010/11 e 2011/12)
    ("Mbour Petite Côte", r"mbour (?:pc|petite cote)$", MBO, 1900, 2100),
    ("Mbour Petite Côte", r"toure k(?:o)?unda" + _C + r"$", MBO, 1900, 2100),
    ("ASC HLM", r"(?:asc )?hlm" + _C + r"$", DKR, 1900, 2100),
    ("ASC Niary Tally", r"(?:asc |ngb )?niary tally" + _C + r"$", DKR, 1900, 2100),
    ("ASC Yeggo", r"(?:asc )?yeggo" + _C + r"$", DKR, 1900, 2100),
    ("ASC Saloum", r"(?:asc )?saloum" + _C + r"$", KAO, 1900, 2100),
    ("ASC Mbosse", r"(?:asc )?mbosse(?: kaolack)?" + _C + r"$", KAO, 1900, 2100),
    ("CNEPS Excellence", r"cneps(?: excellence)?" + _C + r"$", THI, 1900, 2100),
    ("ETICS de Mboro", r"etics(?: de)?(?: mboro)?" + _C + r"$", MBR, 1900, 2100),
    ("Dial Diop SC", r"dial ?diop(?: sc)?" + _C + r"$", DKR, 1900, 2100),
    ("Renaissance de Dakar", r"renaissance(?: s)?(?: de)?(?: dakar)?(?: plateau)?" + _C + r"$", DKR, 1900, 2100),
    ("RS Yoff", r"(?:renaissance sportive de |renaissance s |renaissance |rs )?yoff$", DKR, 1900, 2100),
    ("ASC Yakaar", r"(?:asc )?yakaar(?: de rufisque)?" + _C + r"$", RUF, 1900, 2100),
    ("ASC Xam-Xam", r"(?:asc )?xam ?xam" + _C + r"$", DKR, 1900, 2100),
    ("Thiès FC", r"thies(?: fc)?$", THI, 2000, 2100),
    ("Olympique de Ngor", r"olympique (?:de )?ngor$", DKR, 1900, 2100),
    ("AS Cambérène", r"(?:as |asc )?camberene$", DKR, 1900, 2100),
    ("Jamono Fatick", r"jamono(?: fatick)?$", FAT, 1900, 2100),
    ("Oslo FA", r"oslo(?: fa| academy)?$", DKR, 1900, 2100),
    ("Wally Daan", r"wally daan" + _C + r"$", THI, 1900, 2100),
    ("AJEL de Rufisque", r"ajel(?: de)?" + _C + r"$", RUF, 1900, 2100),
    ("ASC Khombole", r"(?:asc )?khombole$", THI, 1900, 2100),
    ("ASC Dahra", r"(?:asc )?dahra" + _C + r"$", LOU, 1900, 2100),
    ("ASC Diamono", r"(?:asc )?diamono" + _C + r"$", DIO, 1900, 2100),
    ("Espoirs de Bignona", r"(?:espoirs (?:de )?)?bignona$", BIG, 1900, 2100),
    ("ER Guet-Ndarou", r"(?:er )?guet ndarou(?: mool)?" + _C + r"$", SLO, 1900, 2100),
    ("SODEFITEX", r"sodefitex" + _C + r"$", TAM, 1900, 2100),
    ("SIDEC", r"sidec" + _C + r"$", DKR, 1900, 2100),
    ("Saltigue", r"saltigue$", RUF, 1900, 2100),   # "Saltigue (Rufisque)", sene89 (SEN1-019)
    ("Damels de Tivaouane", r"damels?" + _C + r"$", TIV, 1900, 2100),
    ("Racing de Dakar", r"racing de dakar$", DKR, 1900, 2100),
    ("Talba", r"talba$", NADA, 1900, 2100),
    ("Cassiop", r"cassiop$", NADA, 1900, 2100),
    ("Fatigue", r"fatigue$", NADA, 1900, 2100),
    ("Le Luqator de Mbour", r"le luqator m ?bour$", MBO, 1900, 2100),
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
    ("Casa Sports (Ziguinchor)") vale primeiro como parte do nome; sem regra assim, sai."""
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
