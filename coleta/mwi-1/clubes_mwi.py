"""Identidade dos clubes do Malawi: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Nyasa Big Bullets", "Mighty Wanderers", "Mighty
  Tigers"). Os nomes mudam muito por patrocínio; os que mudaram de nome são um só, pela lista de títulos da RSSSF
  (malawchamp.html: "Bullets [includes Bata/Total Big/Bakili/Nyasa Big Bullets]", "Mighty Wanderers [includes Limbe
  Leaf/Telecom/MTL/Be Forward Wanderers]") e pelas notas das páginas ("renamed", "become", "formerly", "aka"):
  Nyasa Big Bullets = Bata Bullets = Total Big Bullets = Bakili Bullets = Big Bullets = Bullets FC; Mighty Wanderers =
  Limbe Leaf Wanderers = Telecom Wanderers = MTL Wanderers ("Telecom Wanderers become MTL Wanderers", 2000/01; "MTL
  Wanderers were renamed Mighty Wanderers", 2011/12) = Be Forward Wanderers = Mighty Mukuru Wanderers (2022); MDC United
  = Berec Power Pack ("Berec Power Pack were renamed MDC United", 1986; decisão do Guilherme, 23/12: um clube só);
  Michiru Castles = ACT Stars ("ACT Stars were renamed Michiru Castles for 2001/02"); Dwangwa United = DWASCO ("DWASCO
  were renamed Dwangwa United FC", 2005); Nchalo United = Illovo ("Nchalo United [formerly Illovo]", 2005); Eagle
  Strikers = Nkhata Bay Police (2007); Blackpool = Isaac Bullets (2008); Blantyre United = ESCOM Reserves (2010);
  Civil Service United = EPAC United = Pakeeza ("Pakeeza changed name to EPAC United", 2009; "EPAC United were renamed
  Civil Service United in an apparent attempt to reestablish relegated CIVO United", 2017); Mzuzu United = Super Eagles
  (2013/14); FISD Wizards = Surestream Academy (2015) = Wizards; Mzuzu University = Mzuni ("[aka Mzuni]", 2002/03) =
  Mzuzu Warriors (2020/21); Mlatho Mponela = Mponela United ("last played top level 2013/14 as Mponela United");
  Mzuzu City Hammers = Ekwendeni Hammers (2024); Creck Sporting = Kawinga FC (2024).
- Sem nota da RSSSF, pela 2ª fonte: Mighty Tigers = ADMARC Tigers = Tigers FC = Azam Tigers (a Wikipédia en liga o
  campeão de 1989, "ADMARC Tigers", ao artigo "Tigers FC (Blantyre)", e o artigo de 1986 liga o ADMARC Tigers ao "Mighty
  Tigers FC"); ESCOM United = Super ESCOM = Escom (a lista da RSSSF conta dois títulos do "ESCOM United"; "(Super) ESCOM
  = Electricity Supply Corporation of Malawi Limited"); Michiru Castles = Hardware Stars (o artigo da Wikipédia en de
  1986 liga o Hardware Stars ao "Michiru Castles FC"; a RSSSF de 2007: "Michiru Castles had previously played at the
  top level from 1992 to 2003 without interruption", o Hardware Stars até 1996/97 e o ACT Stars de 1997/98 em diante).
- Nomes com a cidade (nome genérico ou que já existe em outro país): Blackpool de Lunzu (eng-1, skn-1, zim-1), Red
  Lions de Zomba (lbr-1: "Red Lions FC"), Blue Eagles de Lilongwe, University FC de Blantyre (cmr-1), Civil Service
  United de Lilongwe.
- Separados: o CIVO United (1986 a 2016, caiu em 2016) e o Civil Service United (o EPAC United renomeado em 2017); o
  Blantyre United (o ESCOM Reserves) e o ESCOM United; o Max Bullets (2016) e o Nyasa Big Bullets; o Ekwendeni Medicals
  (2008) e o Mzuzu City Hammers (ex-Ekwendeni Hammers); o Mzuzu Central Hospital (2006) e o Mzuzu United; o University
  FC (Blantyre) e o Mzuzu University.
- Nomes do ogol: "Civil Sporting Club" (o Civil Service United), "Ekwendi Hammers", "Masters Security", "Big Bullets",
  "Tigers FC" (2017 a 2024: o Azam Tigers e o Mighty Tigers), "TN Stars FC", "DWASCO" (2018 e 2019: o Dwangwa United),
  "Creck".
- Nomes curtos e abreviações das páginas de 1999/00 a 2006 ("Bata B.", "Telecom W.", "Tel. Wanderers", "ADMARC T.",
  "Silver Str", "Strikers", "Gola U.", "Sammy's U.", "Moyale B."); "Bullets" é sempre o Nyasa Big Bullets e
  "Wanderers" o Mighty Wanderers; "Strikers" sozinho (1999/00) é o Silver Strikers.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

SUL, CEN, NOR = "Região Sul", "Região Central", "Região Norte"
BLA = ("Blantyre", SUL)
LIL = ("Lilongwe", CEN)
ZOM = ("Zomba", SUL)
MZU = ("Mzuzu", NOR)
SAL = ("Salima", CEN)
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {}
# país dos clubes que não são do Malawi
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ---------------------------------------------------------------------------------------------------- Blantyre
    ("Nyasa Big Bullets", r"(?:fcb nyasa |nyasa |bata |total |bakili )?(?:big )?bullets(?: fc)?$|bata b$", BLA,
     1900, 2100),
    ("Max Bullets", r"max bullets$", NADA, 1900, 2100),
    ("Mighty Wanderers", r"(?:limbe leaf |telecom |tel |mtl |be forward |mighty mukuru |mighty )?wanderers$|"
                         r"telecom (?:w|wand)$", BLA, 1900, 2100),
    ("Mighty Tigers", r"(?:admarc |asmarc |azam |mighty )?tigers(?: fc)?$|admarc t$|asmarc t$", BLA, 1900, 2100),
    ("ESCOM United", r"(?:super )?escom(?: united| utd)?$", BLA, 1900, 2100),
    ("Blantyre United", r"blantyre united$", BLA, 1900, 2100),
    ("Michiru Castles", r"michiru(?: castles)?$|act stars$|hardware stars$", BLA, 1900, 2100),
    ("University FC de Blantyre", r"university(?: fc)?$|ufc$", BLA, 1900, 2100),
    ("Sammy's United", r"sammy ?s (?:u|united)$", BLA, 1900, 2100),
    ("Chilomoni Rangers", r"chilom[io]ni r(?:angers)?$", BLA, 1900, 2100),
    ("Spearhead", r"spearhead$", ("", SUL), 1900, 2100),
    ("Blackpool de Lunzu", r"blackpool(?: fc)?$", ("Lunzu", SUL), 1900, 2100),
    ("FISD Wizards", r"(?:fisd )?wizards$|surestream academy$", ("Chilomoni", SUL), 1900, 2100),
    ("Ntopwa", r"ntopwa(?: fc)?$", ("Bangwe", SUL), 1900, 2100),
    ("Bangwe All Stars", r"bangwe all stars$", ("Bangwe", SUL), 1900, 2100),
    # -------------------------------------------------------------------------------------------- resto da Região Sul
    ("Red Lions de Zomba", r"red lions$", ZOM, 1900, 2100),
    ("Cobbe Barracks", r"cobbe barr(?:acks|caks)$", ZOM, 1900, 2100),   # ("Cobbe Barrcaks", 2006)
    ("Zomba United", r"zomba united$", ZOM, 1900, 2100),
    ("Envirom", r"envirom$", ZOM, 1900, 2100),
    ("Nchalo United", r"nchalo u(?:nited)?$|illovo(?: fc)?$", ("Nchalo", SUL), 1900, 2100),
    ("Sucoma", r"sucoma$", ("Chikwawa", SUL), 1900, 2100),
    ("Chikwawa United", r"chikwawa united$", ("Chikwawa", SUL), 1900, 2100),
    ("Bvumbwe Research", r"bvumbwe research$", ("Bvumbwe", SUL), 1900, 2100),
    ("FOMO", r"fomo(?: fc)?$", ("Mulanje", SUL), 1900, 2100),
    ("WTC United", r"wtc united$", NADA, 1900, 2100),
    # ------------------------------------------------------------------------------------------------- Lilongwe
    ("Silver Strikers", r"silver(?: strikers| str)?(?: fc)?$|strikers$", LIL, 1900, 2100),
    ("CIVO United", r"civo(?: united| club| u)?(?: fc)?$", LIL, 1900, 2100),
    ("Civil Service United de Lilongwe", r"civil(?: service)?(?: united)?$|civil sporting club$|epac united$|"
                                         r"pakeeza(?: blue stars)?$",
     LIL, 1900, 2100),
    ("MDC United", r"mdc u(?:nited|td)$|berec power pack$", LIL, 1900, 2100),
    ("MITCO", r"mitco(?: fc)?$", LIL, 1900, 2100),
    ("Blue Eagles de Lilongwe", r"blue eagles$", LIL, 1900, 2100),
    ("Eagle Beaks", r"eagles? beaks$", LIL, 1900, 2100),
    ("Kamuzu Barracks", r"kamuzu barracks$", LIL, 1900, 2100),
    ("Apollo United", r"apollo(?: united)?(?: fc)?$", LIL, 1900, 2100),
    ("Master Security Rangers", r"masters? security(?: rangers)?$", LIL, 1900, 2100),
    # ---------------------------------------------------------------------------------------- resto da Região Central
    ("MAFCO", r"mafco(?: fc| salima)?$", SAL, 1900, 2100),
    ("Airborne Rangers", r"airborne rangers$", SAL, 1900, 2100),
    ("Dwangwa United", r"dwasco$|dwang?w?a(?: u| united)$", ("Dwangwa", CEN), 1900, 2100),
    ("Dedza Young Soccer", r"dedza young soccer$", ("Dedza", CEN), 1900, 2100),
    ("Dedza Dynamos", r"dedza dynamos(?: salima sugar)?$", ("Dedza", CEN), 1900, 2100),
    ("Mlatho Mponela", r"mlatho mponela$|mponela united$", ("Mponela", CEN), 1900, 2100),
    ("Thomas Nyirenda Stars", r"(?:thomas nyirenda|tn) stars(?: fc)?$", ("Kasungu", CEN), 1900, 2100),
    ("Extreme FC", r"extreme(?: fc)?$", ("Mchinji", CEN), 1900, 2100),
    ("Creck Sporting", r"creck(?: sporting| sc)?$|kawinga(?: fc)?$", ("", CEN), 1900, 2100),
    ("Gola United", r"gola(?: u| united)?$", ("Gola", CEN), 1900, 2100),
    # ----------------------------------------------------------------------------------------------- Região Norte
    ("Moyale Barracks", r"moyale(?: b| barracks)?$", MZU, 1900, 2100),
    ("Mzuzu University", r"mzuzu university$|mzuni$|mzuzu warriors$", MZU, 1900, 2100),
    ("Mzuzu Central Hospital", r"mzuzu (?:central hospital|hospital|central)$", MZU, 1900, 2100),
    ("Mzuzu United", r"mzuzu united$|super eagles$", MZU, 1900, 2100),
    ("Mzuzu City Hammers", r"mzuzu city hammers$|ekwend[e]?n?i hammers$", MZU, 1900, 2100),
    ("MZADD Rangers", r"mzadd rangers$", MZU, 1900, 2100),
    ("Eagle Strikers", r"eagle strikers$", MZU, 1900, 2100),
    ("Juke Box", r"juke box$", MZU, 1900, 2100),
    ("Ekwendeni Medicals", r"ekwendeni medicals$", ("Ekwendeni", NOR), 1900, 2100),
    ("Embangweni United", r"embangweni united$", ("Embangweni", NOR), 1900, 2100),
    ("Nkhata Bay United", r"nkhata bay united$", ("Nkhata Bay", NOR), 1900, 2100),
    ("KRADD Eagles", r"kradd eagles$", ("Karonga", NOR), 1900, 2100),
    ("Karonga United", r"karonga united$", ("Karonga", NOR), 1900, 2100),
    ("Songwe Border United", r"songwe border united(?: fc)?$", ("Karonga", NOR), 1900, 2100),
    ("Chitipa United", r"chitipa united$", ("Chitipa", NOR), 1900, 2100),
    ("Rumphi United", r"rumphi united$", ("Rumphi", NOR), 1900, 2100),
    ("Kabwafu United", r"kabwafu united$", ("", NOR), 1900, 2100),
    ("Baka City", r"baka city$", ("", NOR), 1900, 2100),
    # ------------------------------------------------------------------------------------------- região não dita
    ("Sable Farming", r"sable farming$", NADA, 1900, 2100),
    ("Ekhaya", r"ekhaya(?: fc)?$", NADA, 1900, 2100),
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
    ("Red Lions (Zomba)", "Bullets FC (Blantyre)") vale primeiro como parte do nome; sem regra assim, sai."""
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
    return _regra(chave(nome), ano)
