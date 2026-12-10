"""Identidade dos clubes da RD Congo: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- nome pelo qual o clube é conhecido: TP Mazembe, AS Vita Club, DC Motema Pembe, FC Saint-Eloi Lupopo...;
- nome que já existe em outro país leva primeiro a cidade e, sem cidade que resolva, o país entre parênteses;
- o mesmo clube com outro nome, na mesma cidade, é um só, com o nome atual (como os totais de títulos da RSSSF):
  - TP Mazembe = TP Englebert (Lubumbashi); AS Vita Club = AS Victoria Club = AS V. Club (Kinshasa);
  - DC Motema Pembe = CS Imana = Daring Club (Kinshasa); o CS Imana de Matadi (2004 a 2006) é outro clube;
  - AS Dragons = AS Bilima = FC Bilima ("later renamed AS Dragons"; "AS Dragons/Bilima");
  - US Tshinkunku = Union Saint-Gilloise (Kananga, antes Luluabourg);
  - Tshipepele = FC Renaissance de Kananga ("Renaissance later renamed Tshipepele"); o FC Renaissance du Congo (Kinshasa,
    2016 em diante) é outro clube;
  - TS Malekesa = Sporting Malekesa = Sporting (Kisangani); CS Manika = Cercle Benfica / Manika Sport (Kolwezi);
  - AS Simba = FC Simba Kamikaze (Kolwezi); Lubumbashi Sport = FC Lubumbashi Sport;
  - FC Tshisekedi Kasalu = FC Tshikas (a abreviação, nos jogos de 2025/26);
  - o FC Renaissance du Congo e o OC Renaissance du Congo (Kinshasa) são dois clubes (os dois na liga em 2025/26);
- o AS V. Club e o AS Vita Club de Mbuji-Mayi (2004, 2007) são outro clube, separados pela cidade.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

KIN = ("Kinshasa", "Kinshasa")
LUB = ("Lubumbashi", "Alto Katanga")
MBU = ("Mbuji-Mayi", "Kasai Oriental")
KAN = ("Kananga", "Kasai Central")
KIS = ("Kisangani", "Tshopo")
BUK = ("Bukavu", "Kivu do Sul")
GOM = ("Goma", "Kivu do Norte")
MAT = ("Matadi", "Kongo Central")
MBA = ("Mbandaka", "Equateur")
KIN2 = ("Kindu", "Maniema")
KOL = ("Kolwezi", "Lualaba")
KIK = ("Kikwit", "Kwilu")
BEN = ("Beni", "Kivu do Norte")
BUN = ("Bunia", "Ituri")

# nome de exibição -> regex (sobre a chave do nome, sem a cidade do fim entre parênteses), cidade e região, anos
_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    ("AS Vita Club de Mbuji-Mayi", r"(as )?v(ita)? ?\.? ?club (m ?m|mbuji mayi)$", MBU, 1900, 2100),
    ("TP Mazembe", r"(t ?p )?(mazembe|englebert)( englebert)?( lubumbashi)?$", LUB, 1900, 2100),
    ("AS Vita Club", r"(as )?(v ?\.? ?[cv]lub|vita club|victoria club)( kinshasa)?$|vita$", KIN, 1900, 2100),
    ("CS Imana de Matadi", r"(cs )?imana( matadi)?$", MAT, 2004, 2006),
    ("DC Motema Pembe", r"(dc |daring club )?motema pemb[ae]( kinshasa)?$|dcmp$|daring( club)?$|(cs )?imana$", KIN, 1900,
     2100),
    ("FC Saint-Eloi Lupopo", r"((palmares )?fc |as )?(s(ain)?t\.?[ -]?eloi[ -]?)?lupopo( lubumbashi)?$|"
     r"(fc )?s(ain)?t\.?[ -]?eloi$", LUB, 1900, 2100),
    ("AS Dragons", r"(as |fc )?(dragons|bilima)( bilima| aka dragons)?( kinshasa)?$", KIN, 1900, 2100),
    ("SM Sanga Balende", r"(sm )?(s\.? ?|sanga )balende( mbuyi mayi| buyo mayi| mbuji mayi)?$", MBU, 1900, 2100),
    ("AS Bantous", r"(as )?bantous( mbuji mayi)?$", MBU, 1900, 2100),
    ("US Tshinkunku", r"((us|fc) )?tshinkunku$|union (s(ain)?t[ -]?gilloise|luluabourg)$|union$", KAN, 1900, 2100),
    ("Tshipepele", r"(inss |fc )?tshipepele$", KAN, 1900, 2100),
    ("Tshipepele", r"(fc )?renaissance( kananga)?$", KAN, 1900, 2000),
    ("SCOM Mikishi", r"scom mikishi( lubumbashi)?$", LUB, 1900, 2100),
    ("Lubumbashi Sport", r"(fc )?l[ua]m?u?bumbashi sp(ort)?( lussi sport| lubumbashi)?$|fc lumumbashi sp lussi sport$", LUB, 1900, 2100),
    ("OC Muungano", r"(oc |olympic club )?muungano( siv zaire bukavu| bukavu)?$", BUK, 1900, 2100),
    ("OC Bukavu Dawa", r"(oc )?bukavu dawa( bukavu)?$|bukavu$", BUK, 1900, 2100),
    ("DC Virunga", r"(dc |cs )?virunga( goma)?$", GOM, 1900, 2100),
    ("AS Kabasha", r"(as )?kabasha( goma)?$", GOM, 1900, 2100),
    ("AS Dauphin Noir", r"(as )?dauphin noir( goma)?$", GOM, 1900, 2100),
    ("AS Maniema Union", r"(as )?maniema( union)?( kindu)?$", KIN2, 1900, 2100),
    ("AS New Soger", r"(as )?new soger( lubumbashi)?$", LUB, 1900, 2100),
    ("TS Malekesa", r"((as )?ts |sporting )?malekesa( kisangani)?$|sporting$", KIS, 1900, 2100),
    ("AS Nika", r"(as )?nika( kisangani| kasongo)?$", KIS, 1900, 2100),
    ("CS Makiso", r"(cs )?makiso( kisangani)?$", KIS, 1900, 2100),
    ("TC Elima", r"(tc )?elima( matadi)?$", MAT, 1900, 2100),
    ("AS Veti Club", r"(as )?veti( club)?( matadi)?$", MAT, 1900, 2100),
    ("IC Onatra", r"(ic )?onatra( matadi)?$", MAT, 1900, 2100),
    ("SC Cilu", r"((sc|cs) )?cilu( lukala)?$", ("Lukala", "Kongo Central"), 1900, 2100),
    ("FC Makila Mabe", r"((fc|as) )?makila( mabe)?( kikwit)?$", KIK, 1900, 2100),
    ("AS Vutuka", r"(as )?vutuka( kikwit)?$", KIK, 1900, 2100),
    ("AS Anges Noirs", r"(as )?(les )?anges? noirs$", KIK, 1900, 2100),
    ("AS Ndoki ya Ndombe", r"(as )?ndoki (ya|a) n(dombe)?$", ("Bandundu", "Kwilu"), 1900, 2100),
    ("AS Ndombe", r"(as )?ndombe( bandundu)?$", ("Bandundu", "Kwilu"), 1900, 2100),
    ("CS Matiti Mabe", r"(cs )?matiti mabe$", ("Bandundu", "Kwilu"), 1900, 2100),
    ("TP Molunge", r"((tp|fc) )?molunge( mbandaka)?$", MBA, 1900, 2100),
    ("FC Lumière", r"(fc )?lumiere( mbandaka)?$", MBA, 1900, 2100),
    ("Céleste FC", r"celeste( fc)?( mbandaka)?$", MBA, 1900, 2100),
    ("AS Babeti ya Sika", r"(as )?babeti ya sika$", MBA, 1900, 2100),
    ("Standard de Mbandaka", r"standard( mbandaka)?$", MBA, 1900, 2100),
    ("AS Saint-Luc", r"((as|fc|sc) )?s(ain)?t\.?[ -]?luc( kananga)?$", KAN, 1900, 2100),
    ("AS Malole", r"(as )?malole( kananga)?$", KAN, 1900, 2100),
    ("AS Inter Forces", r"(as )?inter forces( de luluabourg)?$", KAN, 1900, 2100),
    ("AS Bakolo Mboka", r"(as )?bakolo mboka( tshikapa)?$", ("Tshikapa", "Kasai"), 1900, 2100),
    ("AC Dibumba", r"(ac )?dibumba( tshikapa)?$", ("Tshikapa", "Kasai"), 1900, 2100),
    ("OC Mbongo Sport", r"((oc|fc) )?mbongo( sports?)?( mbuji mayi)?$", MBU, 1900, 2100),
    ("AS Makinku", r"(as )?makinku( mwene ditu)?$", ("Mwene-Ditu", "Lomami"), 1900, 2100),
    ("RC Saint-Clément", r"(rc )?s(ain)?t[ -]?clement( mbuji mayi)?$", MBU, 1900, 2100),
    ("FC Océan Pacifique", r"(fc )?ocean pacifique( mbuji mayi)?$", MBU, 1900, 2100),
    ("FC Tshisekedi Kasalu", r"(fc )?(tshisekedi kasalu|tshikas)( mbuji mayi)?$", MBU, 1900, 2100),
    ("Union Sud-Kasaïenne", r"union sud kasa\w*( mbuji mayi)?$", MBU, 1900, 2100),
    ("Diables Rouges de Mbuji-Mayi", r"diables rouges mbuji mayi$", MBU, 1900, 2100),
    ("AC Rangers", r"(ac |academic club )?rangers( kinshasa)?$", KIN, 1900, 2100),
    ("FC MK Etanchéité", r"(fc )?mk( etancheite)?( kinshasa)?$", KIN, 1900, 2100),
    ("Les Aigles du Congo", r"(les )?aigles du congo( kinshasa)?$", KIN, 1900, 2100),
    ("JS Kinshasa", r"jsk$|jeunesse sportive de kinshasa$|js kinshasa$", KIN, 1900, 2100),
    ("Racing Club Kinshasa", r"rck( kinshasa)?$|racing( club)? kinshasa( kinshasa)?$", KIN, 1900, 2100),
    ("Shark XI", r"sharks? xi( fc)?( kinshasa)?$", KIN, 1900, 2100),
    ("Rojolu SC", r"rojolu( sc)?( kinshasa)?$", KIN, 1900, 2100),
    ("AC Kuya Sport", r"(ac )?kuya sport( kinshasa)?$", KIN, 1900, 2100),
    ("AF Anges Verts", r"(af )?anges verts( kinshasa)?$", KIN, 1900, 2100),
    ("FC New Jak", r"(fc )?new ja(c?k)( kinshasa)?$", KIN, 1900, 2100),
    ("SC Inter", r"(sc )?inter( kinshasa)?$", KIN, 1900, 2100),
    ("Canon Buromeca", r"(as )?canon buromeca$", KIN, 1900, 2100),
    ("Olympic Club Kinshasa", r"ock$|olympic club kinshasa( kinshasa)?$", KIN, 1900, 2100),
    ("FC Paulino", r"(fc )?paulino( kinshasa)?$", KIN, 1900, 2100),
    ("SC Utexafrica", r"(sc )?utexafrica( kinshasa)?$", KIN, 1900, 2100),
    ("OC Renaissance du Congo", r"(oc|olympique) renaissance( du congo)?( kinshasa)?$", KIN, 2001, 2100),
    ("FC Renaissance du Congo", r"(fc )?renaissance( du congo)?( kinshasa)?$", KIN, 2001, 2100),
    ("CS Don Bosco", r"(cs )?don bosco( lubumbashi)?$", LUB, 1900, 2100),
    ("JS Groupe Bazano", r"(js )?(groupe )?bazano( lubumbashi)?$", LUB, 1900, 2100),
    ("Ecofoot Katumbi", r"ecofoot katumbi( lubumbashi)?$", LUB, 1900, 2100),
    ("AS Simba", r"((as|fc) )?simba( kamikaze)?( kolwezi)?$", KOL, 1900, 2100),
    ("Blessing FC", r"blessing( fc)?( kolwezi)?$", KOL, 1900, 2100),
    ("CS Manika", r"(cs )?manika( kolwezi)?$|cercle benfica( aka manika sport)?( kolwezi)?$", KOL, 1900, 2100),
    ("Cercle Sportif de Kolwezi", r"cercle sportif( kolwezi)?$", KOL, 1900, 2100),
    ("AC Capaco", r"(ac )?capaco( sport)?( beni)?$", BEN, 1900, 2100),
    ("FC Mwangaza", r"(fc )?mwangaza( beni)?$", BEN, 1900, 2100),
    ("AS Nyuki", r"((as|fc) )?nyuki( butembo)?$", ("Butembo", "Kivu do Norte"), 1900, 2100),
    ("FC Mont Bleu", r"(fc )?mont[ -]bleu( bunia)?$", BUN, 1900, 2100),
    ("CS Eldorado", r"(cs )?eldorado( bunia)?$", BUN, 1900, 2100),
    ("AS Aigle Rouge", r"(as )?aigle rouge( isiro)?$", ("Isiro", "Haut-Uele"), 1900, 2100),
    ("AS Lokole", r"(as )?lokole( bumba)?$", ("Bumba", "Mongala"), 1900, 2100),
    ("AC Nkoy Bilombe", r"((ac|fc) )?nkoy( bilombe)?( kindu)?$", KIN2, 1900, 2100),
    ("AC Mbilingos", r"(ac )?mbilingos( kindu)?$", KIN2, 1900, 2100),
    ("AS Ndjadi", r"((as|fc) )?ndjadi( kindu)?$", KIN2, 1900, 2100),
    ("AC Dynamique", r"(ac )?dynamique( kindu)?$", KIN2, 1900, 2100),
    ("TP CIOD", r"tp ciod( de pangi)?$", ("Pangi", "Maniema"), 1900, 2100),
    ("FC Tanganyika", r"(fc )?tanganyika( kalemie)?$", ("Kalemie", "Tanganyika"), 1900, 2100),
    ("Etoile du Kivu", r"((fc )?umoja )?(fc )?etoile d[ue] kivu( bukavu| uvira)?$", BUK, 1900, 2100),
    ("FC Kivu Sport", r"(fc )?kivu sport$", BUK, 1900, 2100),
    ("AS Ibanda Sport", r"((as|fc) )?ibanda( sp(ort)?)?$", BUK, 1900, 2100),
    ("FC Ajax", r"(fc )?ajax$", BUK, 1900, 2100),
    ("JS Likasi", r"js( de)? likasi$", ("Likasi", "Alto Katanga"), 1900, 2100),
    ("FC Nord Sport", r"(fc )?nord sport( matadi)?$", MAT, 1900, 2100),
    ("AS Martin Pêcheur", r"(as )?martin pecheur$", KIN, 1900, 2100),
    ("US Panda B52", r"(us )?panda( b5 ?2?)?( likasi| jadotville)?$", ("Likasi", "Alto Katanga"), 1900, 2100),
    ("US Bilombe", r"(us )?bilombe$", KIN, 1900, 2100),
    ("US Socozaki", r"(us )?socozaki( butembo)?$", ("Butembo", "Kivu do Norte"), 1900, 2100),
    ("US Bankin", r"(us )?bankin$", KIN, 1900, 2100),
    ("AC Sodigraf", r"(ac )?sodigraf$", KIN, 1900, 2100),
    ("AS Mabuilu", r"(as )?mabuilu$", KIN, 1900, 2100),
    ("AC CMZ", r"ac c ?m ?z$", KIN, 1900, 2100),
    ("Olympic Bande Rouge", r"olympic bande rouge$", BUK, 1900, 2100),
    ("Union Sud-Kasaïenne", r"us mbuyi mayi$", MBU, 1900, 2100),
    ("FC Bemika", r"(fc )?bemika( kisangani)?$", KIS, 1900, 2100),
    ("Zaire Bank Kananga", r"zaire bank( kananga)?$", KAN, 1900, 2100),
    ("Maison Lukosa", r"maison lukosa( mbuyi mayi)?$", MBU, 1900, 2100),
    ("Sisa Bazaire", r"sisa bazaire( matadi)?$", MAT, 1900, 2100),
    ("Diables Rouges de Mbanza-Ngungu", r"diables rouges( thysville)?$", ("Mbanza-Ngungu", "Kongo Central"), 1900, 2100),
    ("Amical de Matadi", r"amical( matadi)?$", MAT, 1900, 2100),
    ("Bombardier de Kamina", r"bombardier( kamina)?$", ("Kamina", "Haut-Lomami"), 1900, 2100),
    ("Saint-Christophe de Likasi", r"st christophe( likasi)?$", ("Likasi", "Alto Katanga"), 1900, 2100),
    ("FC IRSAC", r"(fc )?irsac( goma)?$", GOM, 1900, 2100),
    ("Etoile du Congo", r"(fc )?(etoile du c(ongo)?|etoile)$", KIN, 1900, 2100),
    ("Air-Congo", r"air congo$", KIN, 1900, 2100),
    ("Bata-Sport", r"bata sport$", KIN, 1900, 2100),
    ("Saio ANC", r"(asosa|saio) anc$", KIN, 1900, 2100),
    ("Patronage", r"patronage$", KIN, 1900, 2100),
    ("Stanor", r"stanor$", KIS, 1900, 2100),
    ("Tour-Congo", r"tour congo$", KIN, 1900, 2100),
    ("UBA", r"uba$", KIN, 1900, 2100),
    ("AS Maïka", r"(as )?maika$", KIN, 1900, 2100),
    ("AS Momekano", r"(as )?momekano$", KIN, 1900, 2100),
    ("AS Sucrière", r"(as )?sucriere$", ("Kwilu-Ngongo", "Kongo Central"), 1900, 2100),
    ("ASBS", r"asbs$", KIN, 1900, 2100),
    ("Bongo Sport", r"bongo sport$", KIN, 1900, 2100),
    ("Gexkol", r"gexkol$", KOL, 1900, 2100),
    ("Mabela a Bana", r"mabela a bana$", KIN, 1900, 2100),
    ("Racing Club de Kinshasa (2000)", r"raci$", KIN, 2000, 2000),
    ("RC Etoile d'Or", r"rc etoile d ?or$", KIN, 1900, 2100),
    ("Singa Mwambe", r"singa mwambe$", KIN, 1900, 2100),
    ("AS Inga Sport", r"(as )?inga sport$", ("Inga", "Kongo Central"), 1900, 2100),
    ("CS Mokanda", r"(cs )?mokanda$", MBA, 1900, 2100),
    ("BCZ", r"banque commerciale zairoise$|bcz$", KIN, 1900, 2100),
    ("FC Scibe Zaïre", r"(fc )?scibe( zaire)?$", KIN, 1900, 2100),
]

CLUBES: dict[str, tuple[str, str]] = {nome: lugar for nome, _, lugar, _, _ in _DADOS}
REGRAS: list[tuple[str, str, int, int]] = [(rx, nome, a0, a1) for nome, rx, _, a0, a1 in _DADOS]


def _regra(k: str, ano: int) -> str | None:
    for rx, exib, a0, a1 in REGRAS:
        if a0 <= ano <= a1 and re.match(rx + r"(?:\b|$)", k):
            return exib
    return None


def clube(nome: str, ano: int, cidade: str | None = None) -> str | None:
    """Nome de exibição do clube para a grafia `nome` numa edição de `ano` (None: não reconhecido). O parêntese do fim
    ("AS V.Club (Mbuji-Mayi)", "FC Renaissance (Kananga)") vale primeiro como parte do nome; sem regra assim, sai."""
    if not nome:
        return None
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"[*]+$", "", nome).strip()
    if cidade:
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(re.sub(r"\s+(FC|SC)\b", "", nome)), ano)):
        return r
    nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
    nome = re.sub(r"\s+(FC|SC)$", "", nome)
    return _regra(chave(nome), ano)
