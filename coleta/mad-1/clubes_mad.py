"""Identidade dos clubes de Madagascar: cada grafia de cada fonte (RSSSF, ogol, Wikipédia) -> um nome de exibição.

- O nome de exibição é o de hoje ou o mais usado pela RSSSF recente ("AS Adema", "CNaPS Sport", "ASSM Elgeco Plus").
  Nomes que se repetem em outras regiões ou em outros países levam a cidade ("AS Jirama de Fianarantsoa", "Racing Club
  de Antananarivo", "3FB Toliara", "JSA Antalaha").
- Os que mudaram de nome são um só, pela lista de títulos da RSSSF (madagchamp.html) e pelas notas das páginas
  ("renamed", "aka", "formerly"):
  ASSM Elgeco Plus = AS Saint-Michel = AS St.-Michel Elgeco Plus ("[includes AS Saint-Michel]", decisão do Guilherme,
  23/12); Disciples FC = CS-DFC ("CS-DFC were renamed Disciples FC", 2021/22); FC Rouge = Inate FC Rouge = Inate FC
  ("Inate FC Rouge were apparently renamed FC Rouge", 2024/25); Tanora Heranton'i Manakara FC = Tiavo Tem = THEM FC
  ("Tiavo Tem were renamed Tanora Heranton i Manakara FC", 2014); ASA Diana = ASA Nosy Be ("ASA Nosy Be were renamed
  ASA Diana", 2022/23); FC Maeva = Maharavo Maeva FC = MMFC ("[aka MMFC]", 2015); FC2A = FC Amboasary Atsimo ("aka FC2A
  Amboasary"); ASJ Ambodifotaka = ASJ Sainte-Marie ("[aka ASJ Sainte Marie]", 2008); DCF Tôlanaro = DCF Fort Dauphin
  ("formerly Fort Dauphin", 2019); AS Fortior = AS Fortior de la Côte Est (Toamasina); Fortior Club de la Côte Ouest =
  FCO (Mahajanga); AS Corps Enseignant = AS Corps Enseignement (Toliara); BFV = FC BFV/SG; Fosa Juniors FC = Fosa
  Juniors Elite FC = SOM-Fosa Juniors FC; RFM Mahasolo = RFM/AS Andry = AS Andry (Tsiroanomandidy, Bongolava); AS BAS =
  USA BAS (Tsiroanomandidy); AS JET Mada = RTS-Jet Mada (Itasy); Terrible de la Côte Ouest = TCO (Boeny); JS Antalaha
  (o "Antalaha" campeão de 1973) = JSA Antalaha; JOS Nosy Be = Jos Nosy-Bé (Hell-Ville); Olympique de Menabe = FC Grand
  Olympique (os jogos de 2011 e 2013 põem um nome e as tabelas o outro); ASJF Capricorne = AS JFC Capricorne (a
  Wikipédia en: "ASJFC Capricorne", Atsimo-Andrefana).
- Separados (fusão, que faz um clube novo, como na decisão do Guilherme de 23/12 sobre a CNaPS): CNaPS Sport e Disciples
  FC ("CNaPS Sports and Disciples FC merged into CS-DFC", 2021: a CS-DFC, renomeada Disciples FC, segue a Disciples FC);
  AS Adema e A Dato FC ("AS Adema merged with Dato FC into A Dato FC", 2021); FCA Ilakaka e Mama FCA ("FCA Ilakaka
  merged with Mama FC into Mama FCA"); AS JET Mada e AS JET-Kintana FC ("AS JET-Mada and Kintana FC merged into AS
  JET-Kintana FC", 2021); AS Avenir Sainte-Anne (fusão do FC Avenir du Sud com a AS Sainte-Anne, 2024/25). Sem nota que
  os ligue: os Jirama de cada cidade (Fianarantsoa, Antsirabe, Mahajanga, Sava); COSFAP (campeão de 1988) e COSFA; AJSM
  de Mangarivotra (Mahajanga, 2004) e AJSM de Maintirano (Melaky, 2010 em diante); JSA Antalaha e JSA de Ihorombe; ASA de
  Marovoay (2003) e ASA Diana; PRESCOI de Marovoay (Boeny) e FC Prescoi (Haute Matsiatra); Lions de Transfoot (2003) e
  Léopards Transfoot (2004); RTS Soavinandriana (2005, 2006) e RTS-Jet Mada; HZAM Amparafaravola e HZAM 3FB; FC2A e FCC
  Amboasary Atsimo; os 3FB de cada cidade. O ogol (2017 em diante) e a Wikipédia fr chamam a COSFA de "COSFAP": essa
  grafia, de 2000 em diante, é a COSFA.
- Nomes do ogol: "CNaPS Sport" de 2021/22 em diante é a Disciples FC (o ogol usa a página do clube antigo para o da
  fusão); "AS Stando Disciples" (2021, 2021/22) também; "ASED Diana" (2024) é a ASA Diana (mesmos jogos); "Dato FC" é a
  A Dato FC; "Zanakala FC", "Jet Kintana", "Port Bergé", "Tsaramandroso Form", "TGBC".
- Nomes genéricos levam a cidade ou, sem ela, o país (regra da casa; outros agentes da África coletam ao mesmo tempo):
  "FC Lazio de Antananarivo", "FC Tigre de Morondava", "FC Transport de Tôlanaro", "US Fonctionnaires de Antananarivo",
  "BTM Antananarivo", "FC Black Star (Madagascar)", "FC Léopard (Madagascar)".
- Grafias curtas que dependem do trecho da página (o mesmo "FC Jirama" é o de Mahajanga num grupo e o de Antsirabe em
  outro, 2003): explicacoes.TROCA_FAIXA.

REGRAS: (regex sobre a chave do nome, nome de exibição, primeiro ano, último ano), a primeira que casa vale. O ano é o
ano_inicio da temporada.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "comum-africa"))
from rsssf_africa import chave  # noqa: E402

TNR = ("Antananarivo", "Analamanga")
TMS = ("Toamasina", "Atsinanana")
MJN = ("Mahajanga", "Boeny")
FNR = ("Fianarantsoa", "Haute Matsiatra")
TLR = ("Toliara", "Atsimo-Andrefana")
DIE = ("Antsiranana", "Diana")
NSB = ("Nosy Be", "Diana")
ABJ = ("Ambanja", "Diana")
ATB = ("Antsirabe", "Vakinankaratra")
ATL = ("Antalaha", "Sava")
SMB = ("Sambava", "Sava")
MOR = ("Morondava", "Menabe")
MTR = ("Maintirano", "Melaky")
AMB = ("Ambositra", "Amoron'i Mania")
AVB = ("Ambovombe", "Androy")
FTD = ("Tôlanaro", "Anosy")
MNK = ("Manakara", "Vatovavy-Fitovinany")
VGD = ("Vangaindrano", "Atsimo-Atsinanana")
TSR = ("Tsiroanomandidy", "Bongolava")
ITA = ("", "Itasy")
ATS = ("Antsohihy", "Sofia")
ATZ = ("Ambatondrazaka", "Alaotra-Mangoro")
MVT = ("Maevatanana", "Betsiboka")
IHO = ("Ihosy", "Ihorombe")
ILK = ("Ilakaka", "Ihorombe")
MRV = ("Marovoay", "Boeny")
NADA = ("", "")

# grafias que não são clube (notas lidas como nome): ficam de fora
EXATOS: dict[str, str] = {n: "" for n in ("record at withdrawal:",)}
# país dos clubes que não são de Madagascar
PAIS: dict[str, str] = {}

_DADOS: list[tuple[str, str, tuple[str, str], int, int]] = [
    # ----------------------------------------------------------------------------------------- Analamanga (Antananarivo)
    ("AS Adema", r"(?:as )?adema(?: antananarivo| analamanga)?$", TNR, 1900, 2100),
    ("A Dato FC", r"a dato(?: fc)?$|dato fc$", ("Farafangana", "Atsimo-Atsinanana"), 1900, 2100),
    ("Domoina Soavina Atsimondrano", r"dsa(?: antanarivo| antananarivo)?$|domoina soavina(?: d)? atsimondrano$", TNR,
     1900, 2100),
    ("Stade Olympique de l'Emyrne", r"soe$|stade olympique(?: de)?(?: l)? emyrne$", TNR, 1900, 2100),
    ("US Ambohidratrimo", r"usa(?: ambohidratrimo)?$|union sportive ambohidratrimo$|us ambohidratrimo$", TNR, 1900, 2100),
    ("USJF/Ravinala", r"usjf(?: ravinala)?(?: analamanga)?$", TNR, 1900, 2100),
    ("USCA Foot", r"usca ?foot(?: analamanga)?$", TNR, 1900, 2100),
    ("Ajesaia", r"ajesaia(?: analamanga| bongolava)?$|ajsa inter arrondissement$", TNR, 1900, 2100),
    ("Japan Actuel's FC", r"(?:fanilo )?japan actuels?(?: s)?(?: fc)?$|fc japan(?: actuel)?$", TNR, 1900, 2100),
    ("ASSM Elgeco Plus", r"(?:assm |as st michel |as saint michel )?elgeco plus$|(?:association sportive|as) saint michel$|as st michel$",
     TNR, 1900, 2100),
    ("COSFA", r"cosfa$", TNR, 1900, 2100),
    # (o ogol, de 2017 em diante, e a Wikipédia fr chamam a COSFA de "COSFAP"; o campeão de 1988 da RSSSF, o COSFAP, fica
    # separado: a RSSSF não liga os dois)
    ("COSFA", r"cosfap(?: antananarivo)?$", TNR, 2000, 2100),
    ("COSPN", r"cospn(?: analamanga)?$|co police nationale$", TNR, 1900, 2100),
    ("CFFA", r"cffa$|cff(?: d)? andoharanofotsy$|centre de formation(?: de football)?(?: d)? andoharanofotsy$",
     ("Andoharanofotsy", "Analamanga"), 1900, 2100),
    ("Tana FC Formation", r"tana(?: fc)? formation$", TNR, 1900, 2100),
    ("FC Lazio de Antananarivo", r"(?:fc )?lazio$", TNR, 1900, 2100),
    ("Iarivo FC", r"iarivo(?: fc)?$", TNR, 1900, 2100),
    ("Five FC", r"five(?: fc)?$", TNR, 1900, 2100),
    ("AS FTM", r"(?:as )?ftm(?: antanarivo| antananarivo)?$", TNR, 1900, 2100),
    ("FC BFV", r"(?:fc )?b[fv][fv](?: sg)?(?: antanarivo| antananarivo)?$|(?:fc )?banky fampa[nd]*rosoana(?: ny)? varotra$", TNR, 1900, 2100),
    ("AS Avenir Sainte-Anne", r"(?:as )?avenir sainte anne$", TNR, 1900, 2100),
    ("Antimo Record", r"antimo record$", TNR, 1900, 2100),
    ("TGBC Académie Football", r"tgbc(?: academie football)?$", TNR, 1900, 2100),
    ("Racing Club de Antananarivo", r"racing club antananarivo$", TNR, 1900, 2100),
    ("Racing Club de Antananarivo", r"racing club$", TNR, 1900, 1966),
    ("US Fonctionnaires de Antananarivo", r"us fonctionnaires(?: antananarivo)?$", TNR, 1900, 2100),
    ("Dinamo Fima", r"dinamo fima(?: antananarivo)?$", TNR, 1900, 2100),
    ("BTM Antananarivo", r"btm(?: antananarivo)?$|bankin ny tantsaha mpamokatra$", TNR, 1900, 2100),
    ("COSFAP", r"cosfap(?: antananarivo)?$", TNR, 1900, 2100),
    ("Tanambao FC", r"tana[mn]b[ao][ao](?: fc)?(?: pmu)?(?: antananarivo)?$", TNR, 1900, 2100),
    # ------------------------------------------------------------------------------------------------------- Itasy
    # (o ogol chama a Disciples FC de "CNaPS Sport" de 2021/22 em diante: usa a página do clube antigo para o clube da
    # fusão; a RSSSF não usa o nome CNaPS depois de 2019/20)
    ("Disciples FC", r"cnaps sports?$", ("Betafo", "Vakinankaratra"), 2021, 2100),
    ("CNaPS Sport", r"cnaps sports?(?: itasy| miarinarivo)?$", ("Miarinarivo", "Itasy"), 1900, 2100),
    ("Disciples FC", r"(?:as stando )?disciples(?: fc)?(?: betafo)?$|cs dfc$", ("Betafo", "Vakinankaratra"), 1900, 2100),
    ("AS JET Mada", r"(?:as |rts )?jet mada$", ITA, 1900, 2100),
    ("AS JET-Kintana FC", r"(?:as )?jet kintana(?: fc)?$", ITA, 1900, 2100),
    ("ASFI EFA", r"asfi efa$", ITA, 1900, 2100),
    ("RTS Soavinandriana", r"rts soavinandriana$", ("Soavinandriana", "Itasy"), 1900, 2100),
    ("EFFI PMU Itasy", r"effi pmu(?: itasy)?$", ITA, 1900, 2100),
    ("COSMI Itasy", r"cosmi(?: itasy)?$", ITA, 1900, 2100),
    ("RDN Arivonimamo", r"rdn arivonimamo$", ("Arivonimamo", "Itasy"), 1900, 2100),
    # ------------------------------------------------------------------------------------------------- Vakinankaratra
    ("Académie Ny Antsika", r"a[ck]a?dem(?:ie|ia) ny antsika(?: livak| vakinankaratra)?$", ATB, 1900, 2100),
    ("FC Vakinankaratra", r"fc vakinankaratra$", ATB, 1900, 2100),
    ("FC Rouge", r"(?:inate )?fc rouge$|inate fc$", ATB, 1900, 2100),
    ("FC Jirama de Antsirabe", r"(?:fc )?jirama(?: de)? (?:antsirabe|a)$", ATB, 1900, 2100),
    ("Cottonline FC", r"cottonline(?: fc)?(?: antsirabe)?(?: vakinankaratra)?$", ATB, 1900, 2100),
    ("FC Tiko", r"fc tiko(?: antsirabe| vakinankaratra)?$", ATB, 1900, 2100),
    ("FC Fax 2A", r"fc fax 2a$", ATB, 1900, 2100),
    # ------------------------------------------------------------------------------------------------------ Bongolava
    ("AS Andry", r"(?:rfm |rf )?(?:mahasolo )?(?:as )?andry(?: tsiroanomandidy)?$|rfm mahasolo$", TSR, 1900, 2100),
    ("AS BAS", r"(?:as |usa )?bas(?: tsiroano(?:ma)?mandidy| bongolava)?$", TSR, 1900, 2100),
    ("STK Bongolava", r"stk(?: bongolava)?$", TSR, 1900, 2100),
    # --------------------------------------------------------------------------------------- Atsinanana (Toamasina)
    ("AS Fortior", r"(?:as |association sportive )?fortior(?: de)?(?: toamasina| la cote est)?$", TMS, 1900, 2100),
    ("Ecoredipharm", r"eco ?r[eé]dipharm(?: tamatave| toamasina)?$", TMS, 1900, 2100),
    ("FCE de Toamasina", r"fce(?: tamatave| toamasina)?$", TMS, 1900, 2100),
    ("MMM Toamasina", r"mmm toamasina$", TMS, 1900, 2100),
    ("Lions de Transfoot", r"lions(?: de)? transfoot(?: brickaville tamatave)?$", ("Brickaville", "Atsinanana"), 1900,
     2100),
    ("Léopards Transfoot", r"leopards transfoot$", ("Brickaville", "Atsinanana"), 1900, 2100),
    ("Top Sport", r"top sport$", TMS, 1900, 2100),
    ("Ma-Soci Soma", r"ma soci soma$", TMS, 1900, 2100),
    ("FC Faniry", r"fc faniry(?: toamasina)?$", TMS, 1900, 2100),
    ("Fifafifi", r"fifafifi(?: tfc)?$", TMS, 1900, 2100),
    ("ASCOMI Mahanoro", r"asco[i]?mi mahanoro$", ("Mahanoro", "Atsinanana"), 1900, 2100),
    ("Tia Kitra", r"tia kitra$", TMS, 1900, 2100),
    ("Toamasina FC", r"toamasina fc$", TMS, 1900, 2100),
    # ---------------------------------------------------------------------------------------------- Boeny (Mahajanga)
    ("Fortior Club de la Côte Ouest", r"fco(?: mahajanga)?$|fortior club(?: de la)? cote ouest(?: mahajanga)?$", MJN, 1900,
     2100),
    ("Fosa Juniors FC", r"(?:som )?fosa juniors(?: elite)?(?: fc)?(?: mahajanga)?$", MJN, 1900, 2100),
    ("ASCUM", r"ascum(?: boeny| mahajanga)?$", MJN, 1900, 2100),
    ("FC Jirama de Mahajanga", r"(?:fc |as )?jirama(?: de)? (?:mahajanga|majunga|m)$", MJN, 1900, 2100),
    ("AS Sotema", r"as sotema(?: mahajanga)?$", MJN, 1900, 2100),
    ("Club S Namakia", r"club s(?: namakia)?$", ("Namakia", "Boeny"), 1900, 2100),
    ("SAF/FJKM", r"saf fjkm(?: mahajanga)?$", MJN, 1900, 2100),
    ("AJSM de Mangarivotra", r"ajsm$", MJN, 1900, 2005),
    ("FC Boeny", r"fc boeny(?: mahajanga)?$", MJN, 1900, 2100),
    ("Terrible de la Côte Ouest", r"terrible(?: de la)? cote ouest$|tco(?: boeny)?$", MJN, 1900, 2100),
    ("PRESCOI de Marovoay", r"(?:fc )?prescoi marovoay$", MRV, 1900, 2100),
    ("ASA de Marovoay", r"asa(?: marovoay)?$", MRV, 1900, 2005),
    ("St Paul Marovoay", r"st paul marovoay$", MRV, 1900, 2100),
    ("Racing Soma Beach", r"racing soma beach$", MJN, 1900, 2100),
    ("Tsaramandroso Formation FC", r"tsaramandroso form(?:ation)?(?: fc)?$", ("Tsaramandroso", "Boeny"), 1900, 2100),
    # ---------------------------------------------------------------------------------------------------- Betsiboka
    ("FC Maeva", r"(?:maharavo )?(?:fc )?maeva(?: fc)?(?: betsiboka| boeny)?$|mmfc$", MVT, 1900, 2100),
    ("Air Force de Betsiboka", r"air force(?: de)? betsiboka$", MVT, 1900, 2100),
    ("Espoir Manerinerina", r"espoir manerinerina$", ("Manerinerina", "Betsiboka"), 1900, 2100),
    ("3FB Betsiboka", r"3fb betsiboka$", MVT, 1900, 2100),
    ("Mama FCA", r"mama fca$", MVT, 1900, 2100),
    # -------------------------------------------------------------------------------------------------------- Melaky
    ("MTM Maintirano", r"mtm(?: maintirano| melaky)?$", MTR, 1900, 2100),
    ("AJSM de Maintirano", r"ajs ?m?(?: maintirano| melaky)?$", MTR, 2006, 2100),
    ("FC Bemaraha", r"fc bemaraha(?: melaky)?$", MTR, 1900, 2100),
    ("FC Briamdat", r"fc briamdat$", MTR, 1900, 2100),
    # ------------------------------------------------------------------------------------------- Haute Matsiatra
    ("AS Jirama de Fianarantsoa", r"(?:as |fc )?jirama(?: de)?(?: fianarantsoa| ampasambazaha| f)?$", FNR, 1900, 2100),
    ("Akon'Ambatomena", r"akon ambatomena$", FNR, 1900, 2100),
    ("Fomela Club", r"(?:fc )?fomela(?: club)?(?: ambalavao)?$", ("Ambalavao", "Haute Matsiatra"), 1900, 2100),
    ("Zanak'Ala FC", r"zanak ?ala(?: fc)?$", FNR, 1900, 2100),
    ("ASF Fianarantsoa", r"asf(?: fianarantsoa)?$", FNR, 1900, 2100),
    ("Fitarikandro", r"fitarikandro(?: soa firegnina)?(?: fianarantsoa)?$|fs firegnina$", FNR, 1900, 2100),
    ("FSF Fianarantsoa", r"fsf(?: fianarantsoa)?$", FNR, 1900, 2100),
    ("AS St François Xavier", r"as (?:st|saint) francois xavier$|as sfx$", FNR, 1900, 2100),
    ("FC Prescoi", r"fc prescoi$", FNR, 2014, 2100),
    ("SUCA Ambalavao", r"suca(?: ambalavao)?$", ("Ambalavao", "Haute Matsiatra"), 1900, 2100),
    # ---------------------------------------------------------------------------------------------- Amoron'i Mania
    ("Espoir Afoma", r"(?:ee |eef |espoir )?afoma(?: ambositra)?$", AMB, 1900, 2100),
    ("FC Mania Ambositra", r"fc mania(?: ambositra)?$", AMB, 1900, 2100),
    ("FC Ivato Ambositra", r"fc ivato(?: ambositra)?$", AMB, 1900, 2100),
    ("Jofama FC", r"jofama(?: fc)?(?: ambositra)?$", AMB, 1900, 2100),
    ("ASAM", r"asam$", AMB, 1900, 2100),
    ("ASSFM", r"assfm$", AMB, 1900, 2100),
    ("AS Top Dom", r"(?:as )?top dom$", AMB, 1900, 2100),
    ("FC AZ", r"fc az$", AMB, 1900, 2100),
    ("FC Cousin", r"fc cousin$", AMB, 1900, 2100),
    ("SFF-FC", r"sff(?: fc)?$", AMB, 1900, 2100),
    ("Cotramad", r"cotramad(?: d)?(?: amoron i mania?)?$", AMB, 1900, 2100),
    ("3FB Fandriana", r"3fb fandriana$", ("Fandriana", "Amoron'i Mania"), 1900, 2100),
    ("ACFM Fandriana", r"acfm fandriana$", ("Fandriana", "Amoron'i Mania"), 1900, 2100),
    # ------------------------------------------------------------------------------------------- Atsimo-Andrefana
    ("3FB Toliara", r"3fb toliara$", TLR, 1900, 2100),
    ("AS Corps Enseignant", r"(?:as )?corps enseign(?:ant|ement)(?: toliara)?$", TLR, 1900, 2100),
    ("ASUT Toliara", r"asut(?: toliara)?$", TLR, 1900, 2100),
    ("Aigles de Sakaraha", r"aigles?(?: de)?(?: sakaraha)?$", ("Sakaraha", "Atsimo-Andrefana"), 1900, 2100),
    ("ASJF Capricorne", r"asjfc? capricorne$|as jfc capricorne$", TLR, 1900, 2100),
    ("Requins de Mahavatse", r"requins(?: de)?(?: mahavatse)?$", TLR, 1900, 2100),
    ("AS BMT", r"as bmt$", TLR, 1900, 2100),
    ("FC Fagnany", r"fc fagnany$", TLR, 1900, 2100),
    ("AS Somasud", r"as somasud(?: toliara)?$", TLR, 1900, 2100),
    ("FC Fobar", r"fc fobar(?: toliara)?$", TLR, 1900, 2100),
    # ------------------------------------------------------------------------------------------------- Ihorombe
    ("FCA Ilakaka", r"fca? ilakaka(?: ihorombe)?$", ILK, 1900, 2100),
    ("FC Ihosy", r"fc ihosy$", IHO, 1900, 2100),
    ("JSA de Ihorombe", r"jsa$", IHO, 2017, 2017),
    ("FC Manjaka", r"fc manjaka$", IHO, 1900, 2100),
    ("AS Comato", r"as comato$", IHO, 1900, 2100),
    ("FC Avenir Ihorombe", r"fc avenir ihorombe$", IHO, 1900, 2100),
    ("COSRM 21", r"cosrm 21$|bazarico cosr?o?m ?21$", IHO, 1900, 2100),
    # ----------------------------------------------------------------------------------------- Diana (Antsiranana)
    ("Racing Club de Nosy Be", r"racing(?: club)? nosy be$|racing club(?: nosy be)?$", NSB, 1960, 2100),
    ("JOS Nosy Be", r"jos nosy be(?: hell ville)?$", NSB, 1900, 2100),
    ("Dallas Nosy Be", r"dallas nosy be$", NSB, 1900, 2100),
    ("ASA Diana", r"asa(?: diana| nosy be)?$|ased diana$", NSB, 2006, 2100),
    ("Kohinoor Sporting Club", r"kohinoor(?: sporting club| sc)?$", DIE, 1900, 2100),
    ("AS Spoutnik", r"(?:as )?spoutnik(?: diana)?$", DIE, 1900, 2100),
    ("Cosmos SECREN", r"cosmos(?: secren)?$", DIE, 1900, 2100),
    ("Pêche et Froid de l'Océan Indien", r"pfoi$|peche et froid(?: de)?(?: l)? ocean indien$", DIE, 1900, 2100),
    ("Amazone FC", r"(?:fc )?amazone(?: fc| ambilombe)?$", DIE, 1900, 2100),
    ("FC Metal", r"fc metal$", DIE, 1900, 2100),
    ("JSMS Ambanja", r"jsms(?: ambanja)?$", ABJ, 1900, 2100),
    ("USSK Ambanja", r"ussk(?: ambanja)?$", ABJ, 1900, 2100),
    ("KFCA", r"kfca(?: diana)?$", DIE, 1900, 2100),
    ("Olympique Sporting de la Basse Sambirano", r"ol(?:ympique)? sp(?:orting)?(?: de la)? basse sambirano$", ABJ,
     1900, 2100),
    # ---------------------------------------------------------------------------------------------------------- Sava
    ("JSA Antalaha", r"jsa antalaha$|antalaha$|js antalaha$", ATL, 1900, 2100),
    ("Lazan'Antalaha", r"lazan antalaha$", ATL, 1900, 2100),
    ("3FA Antalaha", r"3fa antalaha$", ATL, 1900, 2100),
    ("Herin'i Sambava", r"herin(?: i)? sambava$", SMB, 1900, 2100),
    ("BFV Sambava", r"bfv sambava$", SMB, 1900, 2100),
    ("FC Jirama de Sava", r"fc jirama sava$", SMB, 1900, 2100),
    ("FC Joël", r"a?fc joel(?: sava)?$", SMB, 1900, 2100),
    ("RDC Sava", r"rdc$", ("", "Sava"), 1900, 2100),
    ("FC Iharana", r"fc iharana$", ("Vohémar", "Sava"), 1900, 2100),
    ("Jaolahin'i Iharana", r"jaolahin i iharana$", ("Vohémar", "Sava"), 1900, 2100),
    ("FC Vohémar", r"fc vohemar$", ("Vohémar", "Sava"), 1900, 2100),
    # --------------------------------------------------------------------------------------------------------- Sofia
    ("Varatraza", r"varatraza(?: d)?(?: antsohihy)?$", ATS, 1900, 2100),
    ("Herita Antsohihy", r"herita(?: antsohihy)?$", ATS, 1900, 2100),
    ("TAM Port Bergé", r"(?:tam )?port berger?$", ("Port-Bergé", "Sofia"), 1900, 2100),
    ("Fitamy Mampikony", r"fitamy mampikony$", ("Mampikony", "Sofia"), 1900, 2100),
    ("FC Bemiray", r"fc bemiray$", ATS, 1900, 2100),
    ("Andona Mahay Miray", r"andona mahay miray$", ATS, 1900, 2100),
    ("FC Clinique Zanatany", r"(?:fc )?clinique zanatany(?: bealanana)?$", ("Bealanana", "Sofia"), 1900, 2100),
    # -------------------------------------------------------------------------------------------- Alaotra-Mangoro
    ("Voromaherin'Alaotra", r"voromaherin(?: alaotra| ambatondrazaka)$", ATZ, 1900, 2100),
    ("HZAM Amparafaravola", r"hzam amparafaravola$", ("Amparafaravola", "Alaotra-Mangoro"), 1900, 2100),
    ("HZAM 3FB", r"hzam 3fb$", ("", "Alaotra-Mangoro"), 1900, 2100),
    ("ASMA Amparafaravola", r"asma amparafaravola$", ("Amparafaravola", "Alaotra-Mangoro"), 1900, 2100),
    ("3FB Ambatondrazaka", r"3fb ambatondrazaka$", ATZ, 1900, 2100),
    ("Ajesafa OTIV", r"ajesafa otiv$", ("", "Alaotra-Mangoro"), 1900, 2100),
    ("FC Otiv", r"fc otiv$", ("", "Alaotra-Mangoro"), 1900, 2100),
    ("FCA Alaotra Mangoro", r"fca$", ("", "Alaotra-Mangoro"), 2018, 2018),
    ("AS Fanalamanga", r"as fanalamanga$", ("Moramanga", "Alaotra-Mangoro"), 1900, 2100),
    # ----------------------------------------------------------------------------------------------- Analanjirofo
    ("FC Espérance Vavatenina", r"fc esperance vavatenina$", ("Vavatenina", "Analanjirofo"), 1900, 2100),
    ("ASJ Sainte-Marie", r"asj ambodin?fotaka$|a[sj][sj] sainte marie$", ("Sainte-Marie", "Analanjirofo"), 1900, 2100),
    ("Club Mananara", r"club m(?:ananara)?$", ("Mananara", "Analanjirofo"), 1900, 2100),
    ("AS Mananara", r"as mananara$", ("Mananara", "Analanjirofo"), 1900, 2100),
    ("FCMM Mananara", r"fcmm mananara$", ("Mananara", "Analanjirofo"), 1900, 2100),
    ("AS Demerdre", r"as demerdre$", ("", "Analanjirofo"), 1900, 2100),
    ("ASKAM", r"askam$", ("", "Analanjirofo"), 1900, 2100),
    ("FC Fitama", r"fc fitama$", ("Mananara", "Analanjirofo"), 1900, 2100),
    ("FC Léopard (Madagascar)", r"fc leopard$", ("", "Analanjirofo"), 1900, 2100),
    ("STF", r"stf$", ("", "Analanjirofo"), 1900, 2100),
    ("TMM", r"tmm$", ("", "Analanjirofo"), 1900, 2100),
    ("FCFM", r"fcfm$", ("", "Analanjirofo"), 1900, 2100),
    ("USERJ Fénérive Est", r"userj fenerive est$", ("Fénérive Est", "Analanjirofo"), 1900, 2100),
    ("Hery Fenerive Mitambatra", r"hery fenerive mitambatra$", ("Fénérive Est", "Analanjirofo"), 1900, 2100),
    # --------------------------------------------------------------------------------------------------- Menabe
    # (os jogos de 2011 e 2013 põem o "Olympique du Menabe" / "Olympique Menabe" e as tabelas o "FC Grand Olympique
    # (Menabe)", na mesma linha: um clube só)
    ("Olympique de Menabe", r"olympique(?: de| du)? menabe$|fc grand olympique(?: menabe)?$", MOR, 1900, 2100),
    ("FC Tigre de Morondava", r"fc tigre(?: morondava)?$", MOR, 1900, 2100),
    ("TAM Morondava", r"(?:fc )?tam morondava$", MOR, 1900, 2100),
    ("FC Scorpions Morondava", r"fc scorpions morondava$", MOR, 1900, 2100),
    ("SC Menabe", r"sc menabe$", MOR, 1900, 2100),
    ("FC 3M", r"fc 3m$", MOR, 1900, 2100),
    ("FC Malaimbandy", r"fc malai?m?bandy$", ("Malaimbandy", "Menabe"), 1900, 2100),
    ("FC Olympique Belo/Na", r"fc olympique belo na$", ("Belo-sur-Tsiribihina", "Menabe"), 1900, 2100),
    ("FC Grand Sud Est", r"fc grand sud est$", MOR, 1900, 2100),
    ("Sporting de Miandrivazo", r"sporting(?: de)? miandrivazo$", ("Miandrivazo", "Menabe"), 1900, 2100),
    # ------------------------------------------------------------------------------------------------------ Androy
    ("AS Espoir Ambovombe", r"(?:as )?espoir(?: ambovombe)?$|as ambovombe$", AVB, 1900, 2100),
    ("AS Rohondroho", r"as ro[n]?hondroho$", AVB, 1900, 2100),
    ("AS Scorpions Bekily", r"as scorpions bekily$", ("Bekily", "Androy"), 1900, 2100),
    ("ECAR Mangarivotra", r"ecar mangarivotra$", AVB, 1900, 2100),
    ("FC Real Tsihombe", r"fc real tsihombey?$", ("Tsihombe", "Androy"), 1900, 2100),
    # ------------------------------------------------------------------------------------------------------- Anosy
    ("Fils d'Eléphant", r"fils(?: d)? elephant(?: fort dauphin)?$", FTD, 1900, 2100),
    ("DCF Tôlanaro", r"dcf (?:fort dauphin|tolanaro)$", FTD, 1900, 2100),
    ("FC Fort Dauphin", r"fc fort dauphin$", FTD, 1900, 2100),
    ("FC2A Amboasary Atsimo", r"fc2a(?: amboasary(?: atsimo)?)?$|fc amboasary atsimo$|fc2a amboasary sud$", ("Amboasary Atsimo", "Anosy"),
     1900, 2100),
    ("FCC Amboasary Atsimo", r"fcc amboasary atsimo$", ("Amboasary Atsimo", "Anosy"), 1900, 2100),
    ("FC Betroka", r"fc betroka$", ("Betroka", "Anosy"), 1900, 2100),
    ("FC Clik", r"fc clik$", FTD, 1900, 2100),
    ("FC Transport de Tôlanaro", r"(?:fc )?transport$", FTD, 1900, 2100),
    ("FC Angele", r"fc angele$", FTD, 1900, 2100),
    # ------------------------------------------------------------------------------------------- Atsimo-Atsinanana
    ("PFV Vangaindrano", r"pfv vangaindrano$", VGD, 1900, 2100),
    ("VKT Vangaindrano", r"v[kt][kt] vangaindrano$", VGD, 1900, 2100),
    ("TMT Vangaindrano", r"tmt vangaindrano$", VGD, 1900, 2100),
    ("FCCM Vangaindrano", r"fccm vangaindrano$", VGD, 1900, 2100),
    ("Faneva Vangaindrano", r"faneva vangaindrano$", VGD, 1900, 2100),
    ("FC Imango", r"fc imango$", ("", "Atsimo-Atsinanana"), 1900, 2100),
    ("AS Atafa", r"as atafa$", ("", "Atsimo-Atsinanana"), 1900, 2100),
    ("AS Fitafa", r"as fitafa$", ("", "Atsimo-Atsinanana"), 1900, 2100),
    ("ATSKA", r"atska$", ("", "Atsimo-Atsinanana"), 1900, 2100),
    ("FC Jocker", r"fc jocker$", ("", "Atsimo-Atsinanana"), 1900, 2100),
    ("FC Mamy JO", r"fc mamy jo$", ("", "Atsimo-Atsinanana"), 1900, 2100),
    ("FC Menagnara", r"fc menagnara$", ("", "Atsimo-Atsinanana"), 1900, 2100),
    ("Rabaza FC", r"rabaza(?: fc)?$", ("", "Atsimo-Atsinanana"), 1900, 2100),
    # ---------------------------------------------------------------------------------------- Vatovavy-Fitovinany
    ("Tanora Heranton'i Manakara FC", r"tanora heranton i manakara(?: fc)?$|tanora manakara(?: fc)?$|tiavo tem$|them fc$", MNK, 1900, 2100),
    ("VFM Manakara", r"vfm(?: manakara)?$", MNK, 1900, 2100),
    ("FC Real Vatovavy Fitovinany", r"fc real vatovavy fitovinany$", ("", "Vatovavy-Fitovinany"), 1900, 2100),
    ("FC JEM Manakara", r"(?:fc )?je?m?(?: manakara| vatovavy fitovinany)$|fc jem$", MNK, 1900, 2100),
    ("JS Mananjary", r"js mananjary$", ("Mananjary", "Vatovavy-Fitovinany"), 1900, 2100),
    ("Ascoma Manakara", r"ascoma manakara$", MNK, 1900, 2100),
    ("MMM Vohipeno", r"mmm vohipeno$", ("Vohipeno", "Vatovavy-Fitovinany"), 1900, 2100),
    ("3FB Vohipeno", r"3fb vohipeno$", ("Vohipeno", "Vatovavy-Fitovinany"), 1900, 2100),
    ("FC Black Star (Madagascar)", r"fc black star$", ("", "Vatovavy-Fitovinany"), 1900, 2100),
    ("FC Zanaboay", r"fc zanaboay$", ("", ""), 1900, 2100),
    ("FC Rainizafy", r"fc rainizafy$", ("", ""), 1900, 2100),   # (campeão de 1994; a RSSSF não dá a cidade)
    ("FC Motul", r"fc motul(?: bea?lanana| beleanana)?$", ("Bealanana", "Sofia"), 1900, 2100),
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
    ("AS Fortior (Toamasina)", "CNaPS Sport (Itasy)") vale primeiro como parte do nome; sem regra assim, sai."""
    if not nome:
        return None
    if nome.strip() in EXATOS:
        return EXATOS[nome.strip()] or None
    nome = re.sub(r"\s*\[[^\]]*\]", " ", nome)
    nome = re.sub(r"\s*\(\?!?\)", "", nome)
    nome = re.sub(r"[*.]+$", "", nome).strip()
    # o apóstrofo vira espaço, como no texto da RSSSF lido (ler_rsssf.linhas): "Akon'Ambatomena", "Stade olympique de
    # l'Emyrne" (Wikipédia, ogol)
    nome = re.sub(r"(?<=[A-Za-z])['’](?=[A-Za-z])", " ", nome)
    if cidade:
        if (r := _regra(chave(f"{nome} {cidade}"), ano)):
            return r
    if "(" in nome and (r := _regra(chave(nome), ano)):
        return r
    for _ in range(3):   # "AS Jirama (Fianarantsoa) (H.Matsiatra)": os parênteses do fim saem um por um
        nome = re.sub(r"\s*\([^)]*\)\s*$", "", nome)
        if (r := _regra(chave(nome), ano)):
            return r
    # (a região colada no nome: "Uscafoot Analamanga", "Cottonline Antsirabe Vakinankaratra", "Akon'Ambatomena Haute
    # Matsiatra")
    sem_reg = re.sub(r"\s+(Analamanga|Haute Matsiatra|Vakinankaratra|Atsinanana|Boeny|Sava|Itasy|Diana|Melaky|Menabe|"
                     r"Ihorombe|Bongolava|Sofia|Androy|Anosy|Analanjirofo|Alaotra Mangoro|Atsimo Andrefana|"
                     r"Atsimo Atsinanana|Amoron.i Mania|Vatovavy Fitovinany|Betsiboka)$", "", nome)
    if sem_reg != nome and (r := _regra(chave(sem_reg), ano)):
        return r
    nome = re.sub(r"\s+(FC|SC|C)$", "", nome)
    return _regra(chave(nome), ano)
