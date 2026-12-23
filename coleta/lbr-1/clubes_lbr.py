"""Identidade dos clubes da Libéria: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("LISCR FC", "Barrack Young Controllers", "LPRC
  Oilers", "Mighty Barrolle"); os genéricos e os que já existem em outro pacote levam a cidade ("Young Eagles de Monrovia", "Cedar United de
  Monrovia": há um Cedar United na dma-1) ou, sem cidade nas fontes, o país ("Exodus FC (Libéria)": há um Exodus FC na
  dma-1; "Liverpool (Libéria)", "Olympic FC (Libéria)", "Alliance FC (Libéria)", "St Anthony FC (Libéria)").
- Cidade: a das listas da RSSSF ("Bame Monrovia", "Lamco Enforcers Yakepa", "Nimba United (Sanniquellie)", "[Harbel]"
  ao lado do Mighty Blue Angels em 2007, "USA FC Invaders (Gardnersville)", "Fatu FC (Kakata)") e a da tabela de clubes
  da Wikipédia en (2024/25: Bea Mountain em Robertsport, Heaven Eleven em Yekepa, Watanga e FC Kallon-Liberia em
  Paynesville, Discoveries em Gardnersville, Shaita em Careysburg); sem fonte, fica em branco.
- Os que mudaram de nome são um só, pelas notas da RSSSF:
  LISCR FC = Barcelona ("known as Barcelona until 2001", lista de campeões; "Barcelona were renamed LISCR", 2002); Nimba
  United = Adorence FC ("known as Adorence FC until 2010"; "Adorence FC were renamed Nimba United", 2010/11); Shoes FC =
  BUSA (Bosco United Sports Association; "Shoes FC formerly Mighty BUSA", 2004); Red Lions FC = Fatu FC ("Fatu FC were
  renamed Red Lions FC during the season", 2013/14); Ganta Black Stars = International Black Star ("Ganta Black Stars were
  formerly known as International Black Star", 2013/14); Borough FC = Global Pharma FC ("Global Pharma FC were renamed
  Borough FC", 2025/26); FC Fassell = FC Kallon-Liberia = Muscat FC ("Muscat FC were renamed FC Kallon-Liberia", 2023/24;
  "FC Kallon-Liberia were renamed FC Fassell", 2024/25); MC Breweries = Monrovia Club Breweries = Monrovia Breweries
  International (1994, 1998/99; o mesmo lugar na 1ª divisão em 2000/01, "MC=Monrovia C.") = "Club Beer" (o apelido, na
  tabela de 2010/11); Coca Cola Marines = Coca Cola Baccus Marine = Baccus Marine; LEC Current = Liberia Electricity
  Company Current; Lamco Enforcers = Enforcers (1992); Mark Professionals = Mark Pros; USA Invaders = USA FC = United
  Soccer Ambassadors ("USA FC Invaders (Gardnersville)", 2007); FC AK Liberia = FC Azziz Kara; Monrovia Black Star =
  Black Star(s) até 2012 (o campeão de 2008; "L. Black Star" na tabela de 2010/11).
- Unidos sem nota explícita (pendência para a revisão): Roots FC (2005 a 2008) = UMC Roots (2009 a 2012): o Roots FC é
  um dos 16 inscritos de 2008 e o UMC Roots aparece entre os 17 de 2009 sem ter subido; Jubilee FC = PYC Jubilee (o PYC
  Jubilee sobe em 2008, joga a de 2009, e o "Jubilee" segue de 2010/11 em diante).
- Separados: o FC Fassell de Sanniquellie (2012 a 2019, "FC Fassell (Sanniquellie)", 2013/14) e o FC Fassell de hoje (o
  ex-Muscat FC, campeão de 2024/25): os dois se enfrentam na copa de 2019/20 ("Muscat FC 0-0 FC Fassell") e jogam a 2ª
  divisão de 2020/21; o de Sanniquellie desiste em 2021/22 ("FC Fassell withdrew"); o Ganta Black Stars e o Monrovia
  Black Star; o Nimba United, o Nimba FC e o Nimba Kwado; o Mark Professionals e o Junior Professional.
- Nomes do ogol: "BYC FC", "BEA Mountain", "Nimba Utd", "Nimba Kwadoe", "Elwa United"; em 2019 o "Nimba Kwadoe" do
  ogol é o Nimba FC da RSSSF (o Nimba Kwado jogava a 2ª divisão e subiu no fim do ano).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

MON = ("Monrovia", "Montserrado")
PAY = ("Paynesville", "Montserrado")
GAR = ("Gardnersville", "Montserrado")
CAR = ("Careysburg", "Montserrado")
YEK = ("Yekepa", "Nimba")
SAN = ("Sanniquellie", "Nimba")
GAN = ("Ganta", "Nimba")
KAK = ("Kakata", "Margibi")
HAR = ("Harbel", "Margibi")
ROB = ("Robertsport", "Grand Cape Mount")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome) e os adversários sem nome na página: ficam de fora
EXATOS: dict[str, str] = {n: "" for n in ("[?]", "?", "")}
# país dos clubes que não são da Libéria
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ------------------------------------------------------------------------------------------------- os grandes
    ("Invincible Eleven", r"(?:inv(?:incible|icible)?|i) (?:eleven|xi)$", MON, 1900, 2100),
    ("Mighty Barrolle", r"(?:mighty )?barr?oll?e$", MON, 1900, 2100),
    ("LPRC Oilers", r"(?:lprc|liberia petroleum refining company(?: lprc)?)(?: oilers?)?$|oilers?$", MON, 1900, 2100),
    ("LISCR FC", r"(?:liscr|liberia(?:n international)? ship(?:ping)?(?: and)? corporate registry(?: liscr)?)(?: fc)?$",
     MON, 1900, 2100),
    ("LISCR FC", r"barcelona$", MON, 1900, 2001),
    ("NPA Anchors", r"(?:npa|national port authority(?: npa)?)(?: anchors)?(?: fc)?$", MON, 1900, 2100),
    ("Saint Joseph Warriors", r"(?:st|saint) ?joseph(?: s)? warriors$|warriors$", MON, 1900, 2100),
    ("Barrack Young Controllers", r"(?:barracks?|b) (?:young|yg) controllers(?: fc)?$|byc(?: fc)?$", MON, 1900, 2100),
    ("MC Breweries", r"(?:mc|m c|m|monrovia)(?: club)? breweries(?: international)?$|club beer$", MON, 1900, 2100),
    ("Monrovia Black Star", r"(?:monrovia |l |liberia )?black stars?(?: fc)?$", MON, 1900, 2012),
    ("Ganta Black Stars", r"(?:ganta|international) black stars?(?: fc)?$", GAN, 1900, 2100),
    ("Ganta Black Stars", r"black stars?(?: fc)?$", GAN, 2013, 2100),
    ("Junior Professional", r"junior professionals?$", MON, 1900, 2100),
    ("Mark Professionals", r"mark pro(?:fessional)?s?$|professionals$", NADA, 1900, 2100),
    ("Watanga FC", r"watanga(?: fc)?$", PAY, 1900, 2100),
    ("Mighty Blue Angels", r"(?:mighty blue|m blue|mb) angels?$", HAR, 1900, 2100),
    ("Nimba United", r"nimba (?:united|utd)(?: fc)?$|adorence(?: fc)?$", SAN, 1900, 2100),
    # (o ogol chama o Nimba FC de 2019 de "Nimba Kwadoe": o Nimba Kwado só subiu no fim de 2019, pelo play-off da 2ª
    # divisão, "Nimba Kwado promoted")
    ("Nimba FC", r"nimba kwadoe$", NADA, 2019, 2019),
    ("Nimba FC", r"nimba(?: fc)?$", NADA, 1900, 2100),
    ("Nimba Kwado", r"nimba kwadoe?(?: fc)?$", NADA, 1900, 2100),
    ("FC Fassell de Sanniquellie", r"(?:fc )?fassell$", SAN, 1900, 2021),
    ("FC Fassell", r"(?:fc )?fassell$|(?:fc )?kallon(?: liberia)?$|muscat(?: fc)?$", PAY, 2022, 2100),
    # ----------------------------------------------------------------------------------------- de 2002 em diante
    ("Shoes FC", r"shoes(?: fc)?$|(?:mighty )?busa(?: fc)?$|bosco united(?: sports association)?$", NADA, 1900, 2100),
    ("Alliance FC (Libéria)", r"alliance(?: fc)?$", NADA, 1900, 2100),
    ("Olympic FC (Libéria)", r"olympics?(?: fc)?$", NADA, 1900, 2100),
    ("Bassa Defenders", r"bassa defenders?$", NADA, 1900, 2100),
    ("ROZA FC", r"roza(?: fc)?$", NADA, 1900, 2100),
    ("St Anthony FC (Libéria)", r"(?:st|saint) anthony(?: fc)?$", NADA, 1900, 2100),
    ("EU Liberia United", r"eu liberia united$", NADA, 1900, 2100),
    ("Exodus FC (Libéria)", r"(?:fc )?exodus(?: fc)?$", NADA, 1900, 2100),
    ("Roots FC", r"(?:umc )?roots(?: fc)?$", NADA, 1900, 2100),
    ("Gedi & Sons", r"gedi (?:and )?sons?(?: fc)?$", NADA, 1900, 2100),
    ("FC AK Liberia", r"fc (?:ak(?: liberia)?|azziz kara)$|football club azziz kara$", NADA, 1900, 2100),
    ("USA Invaders", r"usa(?: fc)?(?: invaders)?(?: fc)?$|united soccer ambassadors?(?: football club| fc)?$", GAR,
     1900, 2100),
    ("Jasmine Rangers", r"jasmi(?:n|ne|e)(?: rangers?)?$", NADA, 1900, 2100),
    ("Devereux FC", r"devere?a?ux(?: fc)?$", NADA, 1900, 2100),
    ("Jubilee FC", r"(?:pyc )?jubilee(?: fc)?$", NADA, 1900, 2100),
    ("Tony FC", r"tony(?: fc)?$", NADA, 1900, 2100),
    ("Green Pastures", r"green pastures?(?: fc)?$", NADA, 1900, 2100),
    ("Red Lions FC", r"(?:fatu|red lions)(?: fc)?(?: kakata)?$", KAK, 1900, 2100),
    ("Keitrace FC", r"keitrace(?: fc)?$", NADA, 1900, 2100),
    ("Aries FC", r"aries(?: fc)?$", NADA, 1900, 2100),
    ("ELWA United", r"elwa united$", NADA, 1900, 2100),
    ("Mighty Dragons", r"mighty dragons$", NADA, 1900, 2100),
    ("Holder FC", r"holders?(?: fc)?$", NADA, 1900, 2100),
    ("Small Town FC", r"small town(?: international| fc)?$", NADA, 1900, 2100),
    ("Bea Mountain", r"(?:fc )?bea mountain(?: fc)?$", ROB, 1900, 2100),
    ("Freeport FC", r"freeport(?: fc)?$", MON, 1900, 2100),
    ("Heaven Eleven", r"heaven eleven(?: fc)?$", YEK, 1900, 2100),
    ("Sandi FC", r"sandi(?: fc)?$", NADA, 1900, 2100),
    ("Cece United", r"cece united(?: fc)?$", NADA, 1900, 2100),
    ("Paynesville FC", r"paynesville(?: fc)?$", PAY, 1900, 2100),
    ("Global Pharma", r"global pharma(?: fc)?$|borough(?: fc)?$", MON, 1900, 2100),
    ("Discoveries SA", r"discoveries(?: sa| sports academy)?(?: fc)?$", GAR, 1900, 2100),
    ("Shaita FC", r"shaita(?: fc)?$", CAR, 1900, 2100),
    ("Black Man Warrior", r"black man warriors?(?: fc)?$", MON, 1900, 2100),
    ("Down Town FC", r"down ?town(?: fc)?$", NADA, 1900, 2100),
    ("Gardnersville FC", r"gardnersville(?: fc)?$", GAR, 1900, 2100),
    ("Wologizi FC", r"wologi[sz]i(?: fc)?$", NADA, 1900, 2100),
    # ------------------------------------------------------------------------------------------ até 2000/01
    ("Bame", r"(?:great )?bame$", MON, 1900, 2100),
    ("Bong Range United", r"bong range united(?: bonguine)?$", NADA, 1900, 2100),
    ("Cedar United de Monrovia", r"cedar unite[dr]$", MON, 1900, 2100),
    ("Defence Invaders", r"defen[cs]e invaders$", MON, 1900, 2100),
    ("Young Eagles de Monrovia", r"young eagles$", MON, 1900, 2100),
    ("Young Survivors (Libéria)", r"young survivors$", NADA, 1900, 2100),
    ("Fulani", r"fulani(?: fc)?$", MON, 1900, 2100),
    ("Lamco Enforcers", r"(?:lamco )?enforcers(?: yakepa| yekepa)?$", YEK, 1900, 2100),
    ("Roosters", r"roosters$", MON, 1900, 2100),
    ("Sinkor United", r"sinkor united$", MON, 1900, 2100),
    ("Sparrow (Libéria)", r"sparrows?$", NADA, 1900, 2100),
    ("Liverpool (Libéria)", r"liverpool$", NADA, 1900, 2100),
    ("FDA Foresters", r"(?:fda )?foresters$", NADA, 1900, 2100),
    ("LPMC Planters", r"lpmc planters$", NADA, 1900, 2100),
    ("Coca Cola Marines", r"(?:coca cola )?(?:baccus )?marines?$", NADA, 1900, 2100),
    ("Dekontee Star", r"dekont?ee? stars?$", NADA, 1900, 2100),
    ("LEC Current", r"lec current$|liberia electric(?:i)?ty company current$", NADA, 1900, 2100),
    ("MSG Kalum", r"msg kalum$", NADA, 1900, 2100),
    ("Mande Jula", r"mande j[ua]l[al]a?$", NADA, 1900, 2100),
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
    ("Fatu FC (Kakata)", "FC Fassell (Sanniquellie)") e a cidade sem parêntese das listas de participantes ("Bame
    Monrovia", "Lamco Enforcers Yakepa", 1984 e 1986) saem quando o nome inteiro não casa."""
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
    if (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s+(Monrovia|Yakepa|Bonguine)$", "", nome)
    nome = re.sub(r"\s+(FC|SC)$", "", nome)
    return _regra(chave(nome), ano)
