"""Identidade dos clubes do Djibuti: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente, sem o patrocinador da vez ("AS Ali
  Sabieh/Djibouti Télécom", "AS Arta/Solar7", "FC Dikhil"). Os nomes genéricos levam "de Djibouti" (o nome da capital em
  francês, como nas páginas: "Horizon Djibouti", "Société Immobilière de Djibouti"), para não confundir com os clubes dos
  outros países: AS Port de Djibouti, Gendarmerie Nationale de Djibouti, Garde Républicaine de Djibouti, Force Nationale
  de Police de Djibouti, Aéroport de Djibouti, Total de Djibouti, Garde Côtes de Djibouti, Sheraton Hôtel de Djibouti e
  Q5 de Djibouti.
- Os que mudaram de nome são um só, pelas notas da lista de campeões (djichamp.html) e das páginas, e pelas decisões do
  Guilherme (24/12/2026, opção A):
  AS Arta/Solar7 = CDE (AS Compagnie Djibouti-Ethiopie, Chemin de Fer Djibouto-Ethiopien, CDE/Colas, AS CDE-Colas/
  OILIBYA, AS CDE/Arta, Arta/SIHD em 2016/17: "AS CDE/Arta were renamed Arta/SIHD", 2016/17; decisão A);
  Force Nationale de Police = Force Nationale Securité (FNS) = Police Nationale (a lista: "Force Nationale de Police
  [includes Force Nationale Securité]"; 2005/06: "FNP (Police Nationale)"; 2020/21: "Police Nationale enter (for the
  first time in 15 years)"; decisão A);
  AS Ali Sabieh/Djibouti Télécom = ASAS = Djibouti Télécom (2006/07: "ASAS = AS Ali Sabieh"; 2008/09: "AS Ali Sabieh =
  Association Sportive d'Ali-Sabieh Djibouti Telecom");
  Société Immobilière de Djibouti (SID) = Poste de Djibouti (2004/05: "On Nov 11, Poste de Djibouti changed name to
  Société Immobilière de Djibouti (Kartileh)");
  Garde Républicaine = Guelleh Batal (2008/09: "Guelleh Batal = Guelleh Batal de la Garde Républicaine (founded Nov
  2005)"; depois Guelleh Batal/SID, CF Garde Républicaine/SID e CF Garde Républicaine/SIAF);
  Total = Jeunesse Espoir (2001/02 e 2002/03: "Jeunesse Espoir changed name to Total");
  AS Espérance Sportive Djibouti = Bahache/Université de Djibouti = AES Djib./Université de Djibouti (2019/20: "AS
  Espérance Sportive Djibouti formerly also known as Université de Djibouti");
  ACS Hayableh = Académie CS/CNSS (2023/24: "ACS Hayableh/CNSS were renamed Académie Club Sportif/CNSS");
  Institut Saoudien = Institut/ETP (2019/20: "promoted side Institut Saoudien were renamed Institut/Entreprise Travaux
  Public");
  Fratacci = FC Barwaqo ("Barwako" num jogo de 2001/02; 2001/02: "new name for promoted club FC Barwaqo");
  ETS Bilal = M2I Bilal (2001/02: os dois nomes na mesma temporada, um na lista dos participantes e o outro nos jogos e
  nas tabelas);
  SDC Group = Hôpital de Balbala (SDC Group/Hôpital de Balbala, 2014/15 a 2016/17; a Wikipédia en liga o SDC Group ao
  artigo "SDC Group/Hôpital Balbala FC");
  FC Kartileh = Al-Gamil (2003/04 o "Al-Gamil" está no lugar do Kartileh; 2007/08: "Kartileh-Al Gamil" na copa; 2004/05:
  "Al Gamil (?)" num jogo, com o Kartileh na lista de jogos) = Kartileh DjibSat (2008/09) = "Kartileh FC (aka Sheraton
  Hôtel (?))" (2007/08);
  EAD = EAD/FC Balbala (2012/13) = EAD/PK 12 (2019/20, 2021/22).
- Separados (sem nota que os ligue): o FC Arta (FC Arta/SIHD, desde 2024/25, ao lado do AS Arta/Solar7; decisão A) e o
  AS Arta/Solar7; o FC Kartileh (até 2010/11) e o AS Kartileh/UCIG (2017/18 e 2018/19; na 3ª divisão de 2010/11 o "AS
  Kartileh" e o "Kartileh/CDC Q7 BIS" jogavam ao lado do Kartileh da 1ª); o Fratacci (2001/02) e o AS Barwaqo/CCO
  (2020/21); o OCDE (1991) e o CDE; o ONED (1991) e o ONEAD (2010/11, 2011/12); o Sheraton Hôtel (2005/06) e o FC
  Kartileh; a Coordination Associations Balbala (2002/03, "CAB", "Balbala") e o EAD/FC Balbala (2012/13); a Garde
  Républicaine da copa de 2002/03 (outro clube, antes da Guelleh Batal, de 2005) não está no pacote.
- Nomes curtos que dependem do ano: "Arta" é o AS Arta/Solar7 (o FC Arta vem sempre como "FC Arta"); "Kartileh" é o FC
  Kartileh até 2010/11 e o AS Kartileh/UCIG de 2017/18 em diante; "Balbala" é a CAB (2002/03) e "FC Balbala" o EAD
  (2012/13); "Poste" é o SID (até 2004/05).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

DJI = ("Djibouti", "Djibouti")
BAL = ("Balbala", "Djibouti")
ALI = ("Ali Sabieh", "Ali Sabieh")
ART = ("Arta", "Arta")
DIK = ("Dikhil", "Dikhil")
TAD = ("Tadjourah", "Tadjourah")
OBO = ("Obock", "Obock")
KAR = ("Kartileh", "Djibouti")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {}
# país dos clubes que não são do Djibuti
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ------------------------------------------------------------------------------------------- campeões
    ("AS Ali Sabieh/Djibouti Télécom",
     r"(?:as |ass |asas |association sportive )?(?:d )?ali sabieh(?: assajog)?(?: djibouti telecom| djib telecom)?$|"
     r"(?:asas |as )?(?:djibouti|djib) telecom$|asas(?: djibouti telecom| djib telecom)?$|ass dali sabieh$", ALI, 1900, 2100),
    ("Garde Républicaine de Djibouti",
     r"(?:cf )?(?:guelleh batal|garde republicaine|gr)(?: de la garde republicaine| garde republicaine| sid| siaf)*$",
     DJI, 2005, 2100),
    ("Société Immobilière de Djibouti",
     r"(?:fc )?(?:sid|societe immobiliere(?: de)? djibouti)(?: kartileh| sid)?$", KAR, 2005, 2013),
    ("Société Immobilière de Djibouti", r"poste(?: de)?(?: djibouti)?$", KAR, 2000, 2005),
    ("FC Arta", r"fc arta(?: sihd)?$", ART, 2024, 2100),
    ("AS Arta/Solar7",
     r"(?:as )?arta(?: solar ?7| solar| sihd)?$|(?:as )?cde(?: chemin de fer djibouto ethiopien)?(?: colas)?(?: oilibya| arta)?$|"
     r"chemin de fer(?: cde)?(?: djibouto ethiopien)?$|(?:as )?compagnie djibouti ethiopie$", ART, 1900, 2100),
    ("AS Port de Djibouti", r"(?:as )?port(?: taco| djibouti| dmp)?$", DJI, 1900, 2100),
    ("Force Nationale de Police de Djibouti",
     r"fnp(?: police nationale)?$|(?:as )?force nationale? (?:de )?police$|(?:as )?police(?: nationale?)?$|"
     r"force nationale securite$|fns$|pn$", DJI, 1900, 2100),
    ("Gendarmerie Nationale de Djibouti", r"(?:cf |as )?gendarmerie(?: nationale)?$", DJI, 1900, 2100),
    ("AS Boreh", r"(?:as |association sportive )?bor+eh$", DJI, 1900, 2100),
    ("Aéroport de Djibouti", r"(?:as )?aeroport(?: djibouti)?$", DJI, 1900, 2100),
    ("AS Etablissements Merill", r"(?:as )?(?:etablissements )?m[ae]rill$", DJI, 1900, 2100),
    ("Forces Armées Djiboutiennes", r"fad$|forces armees djiboutiennes$", DJI, 1900, 2100),
    # ------------------------------------------------------------------------------------------- os outros
    ("Total de Djibouti", r"total$|jeunesse espoir(?: de)?(?: djibouti)?(?: sport)?$", DJI, 1900, 2100),
    ("ETS Bilal", r"(?:ets |m2i |m21 )?bilal$", DJI, 1900, 2100),
    ("Osman Darar", r"(?:entreprise |ent )?osman darar(?: arta| d arta)?$", ART, 1900, 2100),
    ("Fratacci", r"(?:fc )?fratt?acci(?: balbala)?(?: barwaqo)?$|barwa[kq]o$", BAL, 1900, 2010),
    ("AS Barwaqo", r"(?:as )?barwaqo(?: cco)?$", NADA, 2011, 2100),
    ("FC Kartileh", r"(?:fc )?kh?artileh(?: fc| djibsat)?$|al ?gamil$", KAR, 1900, 2012),
    ("AS Kartileh", r"(?:as )?kartileh(?: 2)?(?: ucig)?$", KAR, 2013, 2100),
    ("Coordination Associations Balbala", r"coordination associations balbala$|cab$|balbala$", BAL, 2002, 2003),
    ("EAD", r"ead(?: fc balbala| pk 12)?$|fc balbala$", BAL, 2004, 2100),
    ("Office National du Tourisme", r"(?:colas )?office national du tourisme$|ont$", DJI, 1900, 2100),
    ("FC Dikhil", r"(?:fc )?dikhil(?: sgdt| aid)?$|kamaj dikhil$", DIK, 1900, 2100),
    ("AS Tadjourah", r"(?:as )?tadjourah$", TAD, 1900, 2100),
    ("ETS Abdi", r"(?:ets|etablissements?) abdi$", DJI, 1900, 2100),
    ("Sheraton Hôtel de Djibouti", r"sheraton(?: hotel)?$", DJI, 1900, 2100),
    # (o ogol chama o Horizon Djibouti de 2013/14 de "Onead", com o código do ONEAD: os 18 jogos dele, com as datas e os
    # placares da RSSSF; o ONEAD não jogou a 1ª divisão de 2013/14)
    ("Horizon Djibouti", r"onead$", DJI, 2013, 2013),
    ("ONEAD", r"onead(?: g4 security)?$", DJI, 1900, 2100),
    ("ONED", r"oned$", DJI, 1900, 2100),
    ("APEJAS", r"apejas$", DJI, 1900, 2100),
    ("Arhiba", r"arhiba$", DJI, 1900, 2100),
    ("Horizon Djibouti", r"horizon(?: djibouti)?$", DJI, 1900, 2100),
    ("SDC Group", r"sdc group(?: hopital(?: de)? balbala)?$|hopital(?: de)? balbala(?: fukuzawa)?$", BAL, 1900, 2100),
    ("AS Jeunes Jago", r"(?:as |ass )?(?:jeunes )?jago(?: mairie djibouti| sapeurs pompiers)?$", DJI, 1900, 2100),
    ("SDVK", r"sdvk(?: i| 1)?$", DJI, 1900, 2100),
    ("Cité Stade", r"cite(?: du)? stade$", DJI, 1900, 2100),
    ("AS Espérance Sportive Djibouti",
     r"(?:as )?esperance sportive(?: de)? djibouti$|aes djib universite de djibouti$|aes djibouti$|"
     r"bahache(?: universite de djibouti| ud)?$|universite(?: de djibouti)?$|(?:as )?esd$|esperance de djibouti$", DJI,
     1900, 2100),
    ("ACS Hayableh", r"(?:acs )?hayab?le[hy](?: cnss)?$|academie (?:cs|club sportif)(?: cnss)?$", DJI, 1900, 2100),
    ("Institut Saoudien", r"institut(?: saoudien)?(?: etp)?$|etp$", DJI, 1900, 2100),
    ("Q5 de Djibouti", r"q5(?: nourie transit)?$", DJI, 1900, 2100),
    ("Garde Côtes de Djibouti", r"garde cotes$", NADA, 1900, 2100),
    ("CDC Q7", r"cdc q7$", DJI, 1900, 2100),
    ("FC Obock", r"(?:fc )?obock$", OBO, 1900, 2100),
    ("STID", r"stid$", NADA, 1900, 2100),
    ("OCDE", r"ocde$", NADA, 1900, 2100),
    ("Wang", r"wang$", NADA, 1900, 2100),
    ("Shell Djibouti", r"shell(?: djibouti)?$", DJI, 1900, 2100),
    ("Fine", r"fine$", NADA, 1900, 2100),
    ("Ougoul", r"ougoul$", NADA, 1900, 2100),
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
    ("FC Société Immobilière de Djibouti (Kartileh)", "Chemin de Fer (CDE)") vale primeiro como parte do nome; sem regra
    assim, sai."""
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
