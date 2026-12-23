"""Identidade dos clubes do Benin: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("Dragons de l'Ouémé", "Buffles du Borgou",
  "ASPAC", "Requins de l'Atlantique").
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (beninchamp.html: "Adjidja FC [includes Forces
  Armées du Dahomey]") e pelas notas das páginas ("were renamed", "changed name to", "new name for", "formerly"):
  Adjidja FC = Forces Armées du Dahomey (FAD) = Entente des Forces Armées ("Entente des Forces Armées FC were renamed
  Adjidja FC", 2019/20; "Ajijas" em 1982 e na Wikipédia); Mambas Noirs = Donjo FC ("on May 27 Donjo FC changed name to
  Mambas Noirs FC de Cotonou", 2005/06); Avrankou Omnisport = ASJA (Association Sportive de la Jeunesse d'Avrankou;
  "changed name", 2005/06); USC = Cheminots de l'Ocbn ("Cheminots de l'Ocbn FC were renamed USC", 2008/09); JA Kétou =
  JS Pobè até 2008/09 = JA Plateau ("JA Plateau are a new name for JS Pobè who were readmitted after being excluded
  2009/10", 2010/11) = JA Cotonou ("JA Plateau (Pobè) were relocated to Cotonou and renamed JA Cotonou", 2016; "JA
  Cotonou were renamed JA Kétou", 2021/22); Loto-Popo FC = Adjobi de Sakété = ESAE ("Adjobi de Sakété were renamed
  ESAE", 2016; "ESAE FC were renamed Loto-Popo FC", 2021); UAC = UNB ("UNB (Université National du Bénin FC) were
  renamed UAC", 2016; "aka Université d'Abomey Calavi", 2008/09); Aziza FC = Royal FC = UPI-ONM ("Royal FC changed name
  to UPIN ONM", 2014/15; "UPI-ONM FC were renamed Aziza FC", 2022/23); AS Takunnin = Entente FC ("Entente FC were renamed
  AS Takunnin", 2021); Damissa FC = AS Tado ("AS Tado were renamed Damissa FC", 2021); AS Sobemap = USS Kraké até 2020
  ("USS Kraké were renamed AS Sobemap", 2021; "US Kraké also known as USS Kraké", 2007; a Wikipédia fr: "SBMP Sports" /
  "SBMS Sports"); Djèffa FC = Zazira FC ("Zazira FC were renamed Djèffa FC", 2021); Coton Sport de Ouidah = Tanéka FC ("Tanéka
  FC were renamed Coton Sport FC", 2021/22); Aïnonvi FC = Eternel FC = OFMAS-SAD ("Eternel FC are to be renamed OFMAS-SAD
  FC", 2021/22; "OFMAS-SAD FC were renamed Aïnonvi FC", 2023/24); AS Elite Sport de Godomey = Etoiles Filantes
  Omnisports ("were renamed AS Elite Sport de Godomey in Oct 2025"); Energie FC = Energie Sport = SBEE ("Energie aka
  SBEE"); AS Oussou Saka = ASOS; Tonnerre d'Abomey = Tonnerre de Bohicon = Tonnerre FC; Dynamo de Parakou = Dynamo
  Unacob (o "Dynamo Unacob FC de Parakou (Malanville)" de 2004 a 2008/09); JA Missérété = JAM; Lions de l'Atakora =
  Lions de l'Atakory (o campeão de 1984) = Lions de Natitingou.
- Separados (sem nota que os ligue): o JS Pobè de 2018/19 em diante e o JS Pobè de 2003 a 2008/09 (que virou o JA
  Plateau); o USS Kraké de 2024/25 em diante (que veio da 2ª divisão e trocou de lugar com o Aïnonvi FC: "USS Kraké
  exchanged places with Aïnonvi FC") e o de antes (o AS Sobemap); o Cavaliers de Parakou (1998 a 2003) e o AS Cavaliers
  de Nikki (2021 em diante); o AS Porto-Novo (campeão em 1970, 1972 e 1973) e o AS Oussou Saka de Porto-Novo (a
  Wikipédia en liga os dois, a RSSSF e a fr não); o Entente FC (o AS Takunnin) e o Entente des Forces Armées (o Adjidja
  FC); o Dynamo de Parakou e o Dynamo d'Abomey.
- Nomes curtos que dependem do ano: "Dynamo" sozinho é o de Parakou até 2008/09 (o Dynamo Unacob) e o d'Abomey de 2016
  em diante; "Cavaliers" é o de Parakou até 2010 e o de Nikki depois; "JS Pobè" é o JA Kétou até 2009 e o outro clube
  depois; "USS Kraké" / "Kraké" é o AS Sobemap até 2023 e o USS Kraké novo de 2024 em diante.
- Nomes do ogol: "Tonnerre Abomey", "Énergie SBEE", "Réal Sports", "Tukunnin" (o AS Takunnin), "Centre Tanéka" (o
  Coton Sport de Ouidah em 2021), "JSO" (JS Ouidah), "JAK" (JA Kétou), "UPI-ONM FC" (o Aziza FC, ainda em 2023/24),
  "USSK" (o AS Sobemap em 2023/24 a 2025/26; o ogol dá o código do antigo "US Kraké" ao USS Kraké novo).
- Nomes que já existem em outros pacotes ganham a cidade ou o nome completo (comparados com data/coleta/*/pacote/
  clubes.csv em 23/12/2026): "AS Police Républicaine" (o nome de 2024/25; há o "AS Police" da mli-1), "Coton Sport de
  Ouidah" (o "Coton Sport" de Garoua é da cmr-1), "Abeilles de Parakou" (o "Abeilles" da cgo-1).

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

CTN = ("Cotonou", "Littoral")
PNV = ("Porto-Novo", "Ouémé")
PKU = ("Parakou", "Borgou")
ABO = ("Abomey", "Zou")
BOH = ("Bohicon", "Zou")
DJO = ("Djougou", "Donga")
NAT = ("Natitingou", "Atacora")
POB = ("Pobè", "Plateau")
KET = ("Kétou", "Plateau")
SAK = ("Sakété", "Plateau")
LOK = ("Lokossa", "Mono")
OUI = ("Ouidah", "Atlantique")
CAL = ("Abomey-Calavi", "Atlantique")
SAV = ("Savalou", "Collines")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {n: "" for n in ("XXX",)}
# país dos clubes que não são do Benin
PAIS: dict[str, str] = {}

_FC = r"(?: fc)?"

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ---------------------------------------------------------------------------------------------- campeões antigos
    ("Adjidja FC", r"adjidja(?: fc)?(?: cotonou)?$|ajijas?(?: cotonou)?$|(?:fad|forces armees du dahomey)(?: cotonou)?$|"
                   r"entente (?:des )?forces armees(?: fc)?$|efa$", CTN, 1900, 2100),
    ("AS Porto-Novo", r"(?:as|association sportive)(?: de)? porto novo$", PNV, 1900, 2100),
    ("AS Cotonou", r"(?:as|association sportive)(?: de)? cotonou$", CTN, 1900, 2100),
    ("Étoile Sportive de Porto-Novo", r"etoile(?: sportive)?(?: fc)?(?: de)?(?: porto novo)?$", PNV, 1900, 2100),
    ("Dragons de l'Ouémé", r"(?:as )?dragons?(?: fc)?(?: de l oueme)?(?: fc)?(?: porto novo)?$", PNV, 1900, 2100),
    ("Buffles du Borgou", r"buffles(?: fc)?(?: d[eu] borgou)?(?: fc)?(?: de parakou)?(?: borgou| parakou)?$", PKU, 1900, 2100),
    ("Requins de l'Atlantique", r"r[ée]quins(?: fc)?(?: de l atlantique)?(?: fc)?(?: cotonou| cot| kouhounou)?$", CTN, 1900, 2100),
    ("Lions de l'Atakora", r"lions(?: football club)?(?: fc)?(?: d ata[ck]o(?:ra|ry)| de l ata[ck]o(?:ra|ry)| de natitingou)?"
                           r"(?: natitingou)?$",
     NAT, 1900, 2100),
    ("Postel Sport", r"postels?(?: sport)?(?: fc)?(?: de cotonou)?(?: porto novo| kopuhounou| cotonou)?$", PNV, 1900, 2100),
    ("Toffa", r"toffa(?: cotonou)?$", CTN, 1900, 2100),
    ("Mogas 90", r"mogas(?: 90)?(?: de la sonacop)?(?: fc)?(?: porto novo)?$", PNV, 1900, 2100),
    ("Tonnerre d'Abomey", r"(?:as )?tonnerre(?: fc)?(?: d abomey| de bohicon| abomey| bohicon)?(?: fc)?$", BOH, 1900, 2100),
    ("ASPAC", r"aspac?(?: fc)?(?: cotonou)?$|(?:association sportive|as)(?: du?)? port autonome(?: de)? cotonou$", CTN, 1900, 2100),
    # JS Pobè (2003 a 2008/09) = JA Plateau = JA Cotonou = JA Kétou; o JS Pobè de 2018/19 em diante é outro clube
    ("JA Kétou", r"ja plateau(?: pobe)?$|jeunesse athletique du plateau(?: pobe)?$|ja cotonou$|ja ketou$|jak$", KET, 1900, 2100),
    ("JA Kétou", r"(?:js|jeunesse sportive)(?: de)? pobe(?: fc)?(?: jsp)?$|jsp(?: fc)?$", POB, 1900, 2009),
    ("JS Pobè", r"(?:js|jeunesse sportive)(?: de)? pobe(?: fc)?(?: jsp)?$|jsp(?: fc)?$", POB, 2010, 2100),
    ("Coton Sport de Ouidah", r"coton(?: sport)?(?: fc)?(?: de)?(?: ouidah)?$|(?:centre )?taneka(?: fc)?$", OUI, 1900, 2100),
    ("Dadjè FC", r"dadje(?: fc)?(?: aplahoue)?$", ("Aplahoué", "Couffo"), 1900, 2100),
    # USS Kraké até 2020 = AS Sobemap; o USS Kraké de 2024/25 em diante é outro clube
    ("AS Sobemap", r"(?:as )?sobemap(?: fc| sport)?$|sbm[ps] sports?$|ussk$|societe beninoise des manutentions portuaires.*$",
     ("Porto-Novo", "Ouémé"), 1900, 2100),
    ("AS Sobemap", r"(?:uss|us|union sportive(?: de)? seme)? ?(?:seme )?krake(?: seme krake)?$", ("Sèmè-Kraké", "Ouémé"), 1900, 2023),
    ("USS Kraké", r"(?:uss|us|union sportive(?: de)? seme)? ?(?:seme )?krake(?: seme krake)?$", ("Sèmè-Kraké", "Ouémé"), 2024, 2100),
    ("Loto-Popo FC", r"(?:fc )?loto(?: popo)?(?: fc)?(?: lokossa)?$|esae(?: fc)?(?: sakete)?$|adjobi(?: fc)?(?: de)?(?: sakete)?$",
     LOK, 1900, 2100),
    # ------------------------------------------------------------------------------------------ outros, de A a Z
    ("Abeilles de Parakou", r"abeilles(?: fc)?(?: parakou)?$", PKU, 1900, 2100),
    ("AS Cavaliers de Nikki", r"(?:as |us )?cavaliers?(?: fc)?(?: de)?(?: nikki)?$", ("Nikki", "Borgou"), 2011, 2100),
    ("Cavaliers de Parakou", r"(?:as )?cavaliers?(?: fc)?(?: de)?(?: parakou)?$", PKU, 1900, 2010),
    ("AS Elite Sport de Godomey", r"etoiles? filantes?(?: omnisports?)?(?: fc)?(?: calavi)?$|"
                                  r"(?:as )?elite sport(?: de)?(?: godomey)?$", CAL, 1900, 2100),
    ("AS Oussou Saka", r"(?:as|association sportive) oussou saka(?: fc)?(?: porto novo)?$|asos(?: fc)?$|oussou saka$",
     PNV, 1900, 2100),
    ("AS Police Républicaine", r"(?:as )?police(?: republicaine)?(?: fc)?$", PNV, 1900, 2100),
    ("AS Takunnin", r"(?:as )?t[au]kunnin(?: fc)?(?: de)?(?: kandi)?$|entente(?: fc)?$", ("Kandi", "Alibori"), 1900, 2100),
    ("ASACO", r"asaco(?: fc)?(?: de)?(?: cotonou| kouhounou)?$", CTN, 1900, 2100),
    ("ASVO", r"asvo(?: fc)?(?: adjohoun)?$|(?:association sportive|as) de la vallee de l oueme.*$", ("Adjohoun", "Ouémé"),
     1900, 2100),
    ("Aïnonvi FC", r"ainonvi(?: fc)?$|ofmas sad(?: fc)?$|eternel(?: fc)?(?: cotonou)?$", CTN, 1900, 2100),
    ("Akanké FC", r"akanke(?: fc)?$", NADA, 1900, 2100),
    ("Antilopes de Kouandé", r"antilopes(?: fc)?(?: de)?(?: kouande)?$", ("Kouandé", "Atacora"), 1900, 2100),
    ("Avrankou Omnisport", r"avrankou(?: omnisports?)?(?: fc)?$|asja(?: fc)?(?: d avrankou| avrankou)?$|"
                           r"association sportive de la jeunesse d avrankou.*$", ("Avrankou", "Ouémé"), 1900, 2100),
    ("Ayéma d'Adjarra", r"ayema(?: fc)?(?: d adjarra)?(?: fc)?$", ("Adjarra", "Ouémé"), 1900, 2100),
    ("Aziza FC", r"aziza(?: fc)?(?: cotonou)?$|upin? onm(?: fc)?(?: cotonou)?$|royal(?: fc)?(?: d abomey)?$|"
                 r"universite polytechnique internationale.*$", CTN, 1900, 2100),
    ("Bani Gansè FC", r"bani ganse(?: fc)?(?: banikoara)?$", ("Banikoara", "Alibori"), 1900, 2100),
    ("Béké FC", r"beke(?: fc)?(?: de)?(?: bembereke)?$", ("Bembéréké", "Borgou"), 1900, 2100),
    ("BOA de Sinendé", r"boa(?: de gnanro kperou)?(?: fc)?(?: sinende)?$", ("Sinendé", "Borgou"), 1900, 2100),
    ("CIFAS", r"cifas(?: benin)?$", NADA, 1900, 2100),
    ("Damissa FC", r"damissa(?: fc)?(?: dogbo)?$|(?:as )?tado$", ("Dogbo", "Couffo"), 1900, 2100),
    ("Djèffa FC", r"djeffa(?: fc)?(?: parakou)?$|zazira(?: fc)?$", PKU, 1900, 2100),
    ("Dynamique de Djougou", r"dynamique(?: fc)?(?: de)?(?: djougou)?$", DJO, 1900, 2100),
    ("Dynamo d'Abomey", r"dynamo(?: fc)?(?: d| de)? abomey(?: fc)?$", ABO, 1900, 2100),
    ("Dynamo de Parakou", r"dynamo(?: unacob)?(?: fc)?(?: de)? parakou(?: malanville)?$|dynamo unacob(?: fc)?(?: malanville)?$",
     PKU, 1900, 2100),
    ("Dynamo de Parakou", r"dynamo(?: fc)?$", PKU, 1900, 2010),
    ("Dynamo d'Abomey", r"dynamo(?: fc)?$", ABO, 2011, 2100),
    ("Energie FC", r"[eé]nergie(?: sport| fc| de la sbee fc| de la sbee| sbee)?(?: fc)?(?: cotonou)?$|sbee(?: fc)?$", CTN, 1900, 2100),
    ("Espoir de Savalou", r"espoir(?: fc)?(?: de)?(?: savalou)?(?: fc)?$", SAV, 1900, 2100),
    ("Hodio FC", r"hodio(?: fc)?(?: come)?$", ("Comè", "Mono"), 1900, 2100),
    ("JA Missérété", r"ja(?: akpo)? misserete$|jam(?: fc)?$|jeunesse athletique (?:d akpo |de )?misserete(?: fc)?(?: jam)?$",
     ("Missérété", "Ouémé"), 1900, 2100),
    ("JS Agonlin", r"jsa$|(?:js|jeunesse sportive)(?: d)? agonlin(?: fc)?$", ("Covè", "Zou"), 1900, 2100),
    ("JS Ouidah", r"(?:js|jeunesse sportive)(?: de)? ouidah$|jso$", OUI, 1900, 2100),
    ("Mambas Noirs", r"mambas(?: noirs)?(?: fc)?(?: de)?(?: cotonou)?$|donjo(?: fc)?$", CTN, 1900, 2100),
    ("Olympic de Porto-Novo", r"olympi(?:c|que)(?: de)? porto novo$", PNV, 1900, 2100),
    ("Panthères de Djougou", r"pant(?:h)?e?h?res(?: fc)?(?: de)?(?: djougou| djongou)?$", DJO, 1900, 2100),
    ("Réal Sport de Parakou", r"real sports?(?: de)?(?: parakou)?(?: fc)?$", PKU, 1900, 2100),
    ("Sitatunga FC", r"sitatunga(?: fc)?(?: calavi)?$", CAL, 1900, 2100),
    ("Soleil FC", r"soleil(?: fc)?(?: cotonou)?$", CTN, 1900, 2100),
    ("Tatapouranou", r"tatapouranou(?: de)?(?: ouassa pehunco)?$", ("Ouassa-Péhunco", "Atacora"), 1900, 2100),
    ("UAC", r"unb(?: fc)?(?: porto novo)?$|un benin$|universite(?: nationale)? d[eu]? benin(?: fc)?(?: unb)?$|uac(?: fc)?$|"
            r"universite d abomey calavi(?: fc)?$", CAL, 1900, 2100),
    ("US Baboni", r"(?:us )?baboni(?: fc)?(?: parakou)?$", PKU, 1900, 2100),
    ("USC", r"usc(?: cotonou)?$|cheminots(?: fc)?(?: de l ocbn)?(?: fc)?(?: cotonou)?$|union sportive de cotonou$",
     CTN, 1900, 2100),
    ("Variétés de Bohicon", r"varietes(?: fc)?(?: de)?(?: bohicon| abomey)?$", BOH, 1900, 2100),
    ("Vautours d'Ilacondji", r"vautours?(?: fc)?(?: d ilacondji)?$", NADA, 1900, 2100),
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
    ("Requins de l'Atlantique (Cotonou)", "Dynamo FC (Parakou)") vale primeiro como parte do nome; sem regra assim, sai.
    Os parênteses de zona ("(A)" a "(D)", 2021 a 2023/24) e de nota ("(awarded)") saem."""
    if not nome:
        return None
    if nome.strip() in EXATOS:
        return EXATOS[nome.strip()] or None
    # (o apóstrofo vira espaço, como na leitura da RSSSF: "Dragons de l'Ouémé" -> "dragons de l oueme"; o chave() o tiraria
    # e juntaria as palavras)
    nome = re.sub(r"['’`´]", " ", nome)
    nome = re.sub(r"(?i)\bfootball club\b", "FC", nome)   # ("Soleil Football Club", a Wikipédia fr)
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"\s*\(\?!?\)", "", nome)
    nome = re.sub(r"\s*\((?:[A-D]|awarded|to 3rd level)\)\s*$", "", nome)
    nome = re.sub(r"[*.]+$", "", nome).strip()
    if cidade and not re.fullmatch(r"[A-D]|awarded|to 3rd level", cidade):
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    return _regra(chave(nome), ano)
