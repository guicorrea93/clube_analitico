"""Identidade dos clubes marfinenses: cada grafia de cada fonte (RSSSF, Wikipédia) -> um nome de exibição.

- o nome de exibição é o nome mais usado no país, com a sigla ("ASEC Mimosas", "Africa Sports", "Stade d'Abidjan", "SOA");
- as páginas abreviam ("ASEC", "Africa", "Stade", "Stella", "JCA", "AFAD", "ASI", "Sabé", "Séwé"): cada abreviação na regra
  do clube; o nome da cidade sozinho é o clube da cidade na 1ª divisão do ano ("Bouaké", "Daloa", "Man", "Bouna");
- o mesmo clube com outro nome é um só, com o nome atual (decisão D-29 a):
  - USC Bassam = Onze Frères de Bassam (campeão de 1960 e 1961: "Onze Frères (Bassam) [now USC Bassam]") = US Bassam;
  - Séwé Sport = San Pedro Séwé Sports (o "San Pedro" de 1991 a 2003); o FC San-Pédro (2015/16 em diante) é outro clube;
  - AS Indenié = ASI d'Abengourou ("ASI", "Abengourou"); o "ASI Abengourou Issia-Wazzi" de 1991 e 1993 entra como o AS
    Indenié (o Issia Wazi aparece separado de 1995 em diante);
  - AS Denguélé = Denguélé d'Odienné; Sabé Sports = Sabé SC de Bouna; Réveil Club de Daloa = RC Daloa;
  - o "Bassam" de 1997 é o JS Bassam (rebaixado), outro clube (D-76);
  - Alliance Bouaké = SC Renaissance Alliance de Bouaké = Gonfreville Alliance de Bouaké (vice de 1976, D-77 a);
    ASC Bouaké = AS Bouaké ("Bouaké" sozinho até 2013, também o 6º de 1981, D-77 b); o Bouaké FC
    (2014 em diante) é outro clube;
  - SC Gagnoa = Sporting Club de Gagnoa (= o "ASC Gagnoa" de 1998);
  - SOA = Société Omnisports de l'Armée (em Abidjan nos anos 1990, depois em Yamoussoukro: o mesmo clube);
  - Racing Club d'Abidjan = RCA; Jeunesse Club d'Abidjan = JCA = JCAT; AFAD Djékanou = Académie de Football Amadou Diallo;
  - US Tchologo = Guerry FC ("Guerry FC were renamed US Tchologo").

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

ABJ = ("Abidjan", "Abidjan")
YAM = ("Yamoussoukro", "Yamoussoukro")
BKE = ("Bouaké", "Vallée du Bandama")
GBS = ("Grand-Bassam", "Comoé")
ABG = ("Abengourou", "Comoé")
SPE = ("San-Pédro", "Bas-Sassandra")
GAG = ("Gagnoa", "Gôh-Djiboua")
DAL = ("Daloa", "Sassandra-Marahoué")

# nome de exibição -> regex (sobre a chave do nome, sem a cidade do fim entre parênteses), cidade e região, anos
_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    ("ASEC Mimosas", r"asec( mimosas?)?( abidjan)?$", ABJ, 1900, 2100),
    ("Africa Sports", r"africa( sports?)?( national)?( abidjan)?$", ABJ, 1900, 2100),
    ("Stade d'Abidjan", r"stade( d ?abidjan| abidjan)?$", ABJ, 1900, 2100),
    ("Stella Club d'Adjamé", r"stella( club)?( d ?adjame| abidjan)?$|sc d adjame$", ABJ, 1900, 2100),
    ("SOA", r"soa( fc)?$|so ?armee$|so de l ?armee$|societe omnisports? de l ?armee$", YAM, 1900, 2100),
    ("Séwé Sport", r"sewe( sports?)?( de san pedro)?$|san pedro sewe sports?$", SPE, 1900, 2100),
    ("Séwé Sport", r"san[ -]pedro$", SPE, 1900, 2014),   # "San Pedro" até 2014 é o Séwé
    ("FC San-Pédro", r"(fc )?san[ -]pedro( fc)?$", SPE, 1900, 2100),
    ("AS Tanda", r"(as )?tanda$", ("Tanda", "Zanzan"), 1900, 2100),
    ("Racing Club d'Abidjan", r"racing club( d ?abidjan| abidjan)?$|rca$|rc abidjan$", ABJ, 1900, 2100),
    ("SC Gagnoa", r"(a?sc |as |sporting club de |sporting de |sporting |sp )?gagnoa$", GAG, 1900, 2100),
    ("AS Indenié", r"asi( abengourou)?( issia ?wazzi)?$|(as )?indenie( d ?abengourou| abengourou)?$|abengourou$", ABG, 1900, 2100),
    ("Issia Wazi", r"issia( wazi| wazy)?( fc)?$|wazi$", ("Issia", "Sassandra-Marahoué"), 1900, 2100),
    # 1997: o "Bassam" rebaixado da 1ª fase é o JS Bassam; o USC Bassam estava na 2ª divisão e subiu para 1998 (decisão
    # D-76 / D-CIV1-1 do Guilherme; Wikipédia fr 1997: "Relégués: ... JS Bassam", "Promus: USC Bassam ...")
    ("JS Bassam", r"(js )?bassam$", GBS, 1997, 1997),
    ("USC Bassam", r"(us|usc) bassam$|bassam$|onze freres( de bassam)?$", GBS, 1900, 2100),
    ("AFAD Djékanou", r"afad( djekanou)?$|acad\.? ?f\.? amadou diallo$|djekanou$|academie de foot(ball)? amadou diallo$",
     ("Djékanou", "Lacs"), 1900, 2100),
    ("Jeunesse Club d'Abidjan", r"jeunesse club( d ?abidjan)?$|jeunesse( d ?abidjan)?$|jc abidjan$|jcat?$", ABJ, 1900, 2100),
    ("CO Korhogo", r"(co |co de )?korhogo$", ("Korhogo", "Savanes"), 1900, 2100),
    ("CO Bouaflé", r"(co |co de )?bouafle$", ("Bouaflé", "Sassandra-Marahoué"), 1900, 2100),
    # "Gonfreville Alliance de Bouaké" (vice de 1976 na lista da RSSSF) é o mesmo clube, com o nome da época (decisão D-77 a /
    # D-CIV1-2 do Guilherme: troca de nome na mesma cidade, D-29 a)
    ("Alliance Bouaké", r"alliance( bouake)?$|sc renaissance alliance bouake$|renaissance alliance( bouake)?$|"
                        r"gonfreville( alliance( de)? bouake)?$", BKE, 1900, 2100),
    ("ASC Bouaké", r"(as |asc )?bouake$", BKE, 1900, 2013),
    ("Bouaké FC", r"bouake( fc)?$", BKE, 2014, 2100),
    ("AS Denguélé", r"(as )?dengu[eé]l[eé]( sports?)?( d ?odienne| odienne)?$", ("Odienné", "Denguélé"), 1900, 2100),
    ("Sabé Sports", r"sab[eé]( sc| sports)?( de)?( bouna)?$|bouna$", ("Bouna", "Zanzan"), 1900, 2100),
    ("Satellite FC", r"satellite( fc)?( du plateau)?$", ABJ, 1900, 2100),
    ("Réveil Club de Daloa", r"(rc |reveil( club)?( de)? |reveille club )?daloa$|rc daloa$|reveil$", DAL, 1900, 2100),
    ("RFC Daoukro", r"(rfc )?daoukro$", ("Daoukro", "Lacs"), 1900, 2100),
    ("Rio Sports d'Anyama", r"rio( sports?)?( d ?anyama| anyama)?$|(rio )?anyama( rio sports)?$", ("Anyama", "Abidjan"), 1900, 2100),
    ("Toumodi FC", r"(fc )?toumodi( fc)?$", ("Toumodi", "Lacs"), 1900, 2100),
    ("FC Man", r"(fc )?man( fc)?$", ("Man", "Montagnes"), 1900, 2100),
    ("ES Bingerville", r"(es |entente sportive de )?bingerville$", ("Bingerville", "Abidjan"), 1900, 2100),
    ("EF Yéo Martial", r"efym$|(ef|ecole de football) yeo martial$", ABJ, 1900, 2100),
    ("ASC Ouragahio", r"(asc )?ouragahio$", ("Ouragahio", "Gôh-Djiboua"), 1900, 2100),
    ("Lakota FC", r"lakota( fc)?$", ("Lakota", "Gôh-Djiboua"), 1900, 2100),
    ("Lagoké FC", r"lagoke( fc)?$", DAL, 1900, 2100),
    ("FC Hiré", r"(fc )?hire( fc)?$", ("Hiré", "Gôh-Djiboua"), 1900, 2100),
    ("FC Adzopé", r"(fc )?adzope$", ("Adzopé", "Lagunes"), 1900, 2100),
    ("FC Moossou", r"(fc )?moossou$", GBS, 1900, 2100),
    ("Yopougon FC", r"yopougon( fc)?$", ABJ, 1900, 2100),
    ("Williamsville AC", r"wac$|williamsville( athletic club| ac)?$", ABJ, 1900, 2100),
    ("LYS Sassandra", r"lys( sassandra| fc)?$|limane yacouba sylla( fc)?( sassandra)?$", ("Sassandra", "Bas-Sassandra"), 1900, 2100),
    ("SOL FC", r"sol( fc)?$", ABJ, 1900, 2100),
    ("ES Bafing", r"(es |esperance s?|as esperance )bafing$|bafing$", ("Touba", "Woroba"), 1900, 2100),
    ("Mouna FC", r"mouna( fc)?$", ("Agbaou", "Gôh-Djiboua"), 1900, 2100),
    ("Zoman FC", r"zoman( fc)?$", ABJ, 1900, 2100),
    ("OS Abobo", r"osa$|(fc )?olympic sports?( d ?abobo)?$", ABJ, 1900, 2100),
    ("Inova SCA", r"isca$|inova( sca| sporting club association)?$", ABJ, 1900, 2100),
    ("US Tchologo", r"(us )?tchologo$|guerry( fc)?$", GAG, 1900, 2100),
    ("ES Agboville", r"(es |entente sportive d ?)agboville$", ("Agboville", "Lagunes"), 1900, 2100),
    ("AS Oumé", r"(as )?oume( abidjan)?$", ("Oumé", "Gôh-Djiboua"), 1900, 2100),
    # anos 1960 a 1990
    ("Sacraboutou Sports", r"(sacraboutou( sports)?( bondoukou)?|bondoukou)$", ("Bondoukou", "Zanzan"), 1900, 2100),
    ("Socraff Dabou", r"(socraff )?dabou$", ("Dabou", "Lagunes"), 1900, 2100),
    ("AS EECI", r"(as )?eeci$", ABJ, 1900, 2100),
    ("USY Yamoussoukro", r"usy( yamoussoukro)?$|yamoussoukro$", YAM, 1900, 2000),
    ("Abidjan Université Club", r"(auc )?abidjan universite club$|auc$", ABJ, 1900, 2100),
    ("Djibetade Tabou", r"djibetade( tabou)?$", ("Tabou", "Bas-Sassandra"), 1900, 2100),   # 1993 (só na lista de participantes)
    ("Unisport de Bouaké", r"unisport( de)?( bouake)?$", BKE, 1900, 2100),
    ("AS Dibo", r"(as )?dibo$", ("", ""), 1900, 2100),
    ("Touba", r"touba$", ("Touba", "Woroba"), 1900, 2100),
    ("Lazer", r"lazer$", ("", ""), 1900, 2100),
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
    ("Issia Wazi FC (Issia)") vale primeiro como parte do nome; sem regra assim, sai."""
    if not nome:
        return None
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"[*]+$", "", nome).strip()
    if cidade:
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s+(FC|SC|C)$", "", nome)
    return _regra(chave(nome), ano)
