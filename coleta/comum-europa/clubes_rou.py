"""Cadastro dos clubes romenos (rou-1).

Chave: o nome de exibição no painel, o nome romeno de hoje sem a sigla (FC, CS, AFC...) quando ela não faz parte do nome
de uso ("Dinamo București", "Rapid București", "Universitatea Craiova"; mas "FCSB", "FC Botoșani", "FC Voluntari"). Os
nomes da época (CCA, Steaua, Juventus București, Flamura Roșie...) ficam em nomes_fonte e nas entradas "epoca:".

Identidade (Guilherme, 16/12/2026, identidade 1): pelo alvo do link da Wikipédia (em inglês) e pela lista de campeões dela:
  - FCSB = ASA, CSCA, CCA, Steaua e FCSB (os artigos "FC Steaua București", "CCA București", "CSA Steaua București
    (football)", "CSCA București" e "FCSB" juntos), os 28 títulos de 1951 a 2025;
  - Craiova: "Universitatea Craiova" (CS Universitatea Craiova) até 1990/91 e desde 2013/14; "FC U Craiova 1948" (FC
    Universitatea Craiova, FCU 1948) de 1991/92 a 2011/12 e desde 2021/22. Os links de 1991/92 a 2011/12 para qualquer um
    dos dois artigos vão para o FC U Craiova 1948 (a Wikipédia de cada temporada mistura os dois);
  - Farul: "Farul Constanța" (o antigo, até 2008/09; o link "FCV Farul Constanța" das temporadas até 2008/09 vai para ele)
    e "FCV Farul Constanța" (o Viitorul Constanța de 2012/13 a 2020/21, que absorveu o Farul em 2021);
  - Oțelul (FC e ASC) juntos; Petrolul com o Juventus București (1925/26-1946/47) e os nomes dos anos 1950; Prahova com o
    United Ploiești; Jiul com o UCAS Petroșani; CSM Reșița com o UD Reșița e o FCM Reșița; Progresul com o Național;
    Astra Ploiești = Astra Giurgiu; Politehnica Iași (2010) com o CSMS / CSM Politehnica Iași;
  - "Unirea Tricolor București" é o alvo do link do Dinamo Orașul Stalin (1951-1956) e do Dinamo Cluj (1957/58): os dois
    são o "Dinamo Brașov" (o clube se mudou para Cluj em 1957: "Dinamo Brasov becomes Dinamo Cluj", RSSSF);
  - os Politehnica Timișoara de 2002 a 2011 (Politehnica AEK, FCU Politehnica) juntos com o FC Politehnica Timișoara: a
    Wikipédia liga as mesmas temporadas ora a um artigo, ora ao outro (2002/03: "Poli AEK Timișoara" com o link do FC
    Politehnica); o ACS Poli Timișoara (desde 2012) fica separado;
  - o FC Vaslui e o "CS Sporting Vaslui" (link de 2007/08 e 2008/09) juntos; o FC Gloria Buzău e o SCM Gloria Buzău
    juntos (a Wikipédia usa os dois artigos para o mesmo time, às vezes na mesma temporada).
Clubes de nome parecido e artigo diferente ficam separados: Colțea București (1914-1921) e Colțea Brașov (campeão de
1927/28); Crișana Oradea (1932-1938) e o CA Oradea; Târgu Mureș (CS, ASA de 1962 e ASA 2013); o Ferar Cluj (1946/47) e o
CFR Cluj (a RSSSF diz que um virou o outro; a Wikipédia tem um artigo para cada).

Nas fontes sem link: OGOL (código do ogol -> chave), PADROES (nome normalizado -> chave) e a regra da temporada
(por_temporada) para os clubes que dividem um código no ogol ou um nome nas outras fontes. FAMILIAS: os mesmos grupos,
para o importador escolher o membro que está nas tabelas da temporada.
Cidade e país de hoje (os clubes de Cernăuți e Chișinău, que eram da Romênia, ficam em Chernivtsi, UKR, e Chișinău, MDA).
"""
from __future__ import annotations

import re
import unicodedata

B, CJ = "Bucareste", "Cluj-Napoca"
CLUBES: dict[str, list] = {
    # Bucareste
    "FCSB": [B, "ROU"], "Dinamo București": [B, "ROU"], "Rapid București": [B, "ROU"], "Progresul București": [B, "ROU"],
    "Sportul Studențesc": [B, "ROU"], "Victoria București": [B, "ROU"], "Viitorul București": [B, "ROU"],
    "Rocar București": [B, "ROU"], "Metaloglobus București": [B, "ROU"], "Carmen București": [B, "ROU"],
    "Faur București": [B, "ROU"], "Maccabi București": [B, "ROU"], "Unirea Tricolor București": [B, "ROU"],
    "Venus București": [B, "ROU"], "Colentina București": [B, "ROU"], "Colțea București": [B, "ROU"],
    "Olympia București": [B, "ROU"], "Bukarester FC": [B, "ROU"], "Cercul Atletic București": [B, "ROU"],
    "Uniunea Sportivă București": [B, "ROU"], "Româno-Americană București": [B, "ROU"],
    "Educația Fizică București": [B, "ROU"], "Excelsior București": [B, "ROU"], "SC Juventus București": [B, "ROU"],
    # Ploiești, Giurgiu
    "Petrolul Ploiești": ["Ploiești", "ROU"], "Prahova Ploiești": ["Ploiești", "ROU"], "FC Ploiești": ["Ploiești", "ROU"],
    "Astra Giurgiu": ["Giurgiu", "ROU"],
    # Cluj
    "Universitatea Cluj": [CJ, "ROU"], "CFR Cluj": [CJ, "ROU"], "Victoria Cluj": [CJ, "ROU"], "Dermata Cluj": [CJ, "ROU"],
    "Ferar Cluj": [CJ, "ROU"],
    # Craiova
    "Universitatea Craiova": ["Craiova", "ROU"], "FC U Craiova 1948": ["Craiova", "ROU"], "FC Craiova": ["Craiova", "ROU"],
    "Electroputere Craiova": ["Craiova", "ROU"], "Extensiv Craiova": ["Craiova", "ROU"], "Oltenia Craiova": ["Craiova", "ROU"],
    "Craiu Iovan Craiova": ["Craiova", "ROU"], "Generala Craiova": ["Craiova", "ROU"],
    # Timișoara, Arad, Reșița, Lugoj
    "Politehnica Timișoara": ["Timișoara", "ROU"], "ACS Poli Timișoara": ["Timișoara", "ROU"],
    "Ripensia Timișoara": ["Timișoara", "ROU"], "Chinezul Timișoara": ["Timișoara", "ROU"], "CAM Timișoara": ["Timișoara", "ROU"],
    "CFR Timișoara": ["Timișoara", "ROU"], "UM Timișoara": ["Timișoara", "ROU"], "Banatul Timișoara": ["Timișoara", "ROU"],
    "TMTE Timișoara": ["Timișoara", "ROU"],
    "UTA Arad": ["Arad", "ROU"], "Gloria Arad": ["Arad", "ROU"], "Vagonul Arad": ["Arad", "ROU"], "AMTE Arad": ["Arad", "ROU"],
    "ATE Arad": ["Arad", "ROU"], "CSM Reșița": ["Reșița", "ROU"], "CSM Lugoj": ["Lugoj", "ROU"],
    # Oradea, Satu Mare, Baia Mare, Bistrița
    "CA Oradea": ["Oradea", "ROU"], "Crișana Oradea": ["Oradea", "ROU"], "Bihor Oradea": ["Oradea", "ROU"],
    "Stăruința Oradea": ["Oradea", "ROU"], "Înțelegerea Oradea": ["Oradea", "ROU"], "Olimpia Satu Mare": ["Satu Mare", "ROU"],
    "FCM Baia Mare": ["Baia Mare", "ROU"], "Phoenix Baia Mare": ["Baia Mare", "ROU"], "Gloria Bistrița": ["Bistrița", "ROU"],
    # Transilvânia
    "FC Brașov": ["Brașov", "ROU"], "Brașovia Brașov": ["Brașov", "ROU"], "Colțea Brașov": ["Brașov", "ROU"],
    "CFR Brașov": ["Brașov", "ROU"], "Corona Brașov": ["Brașov", "ROU"], "Dinamo Brașov": ["Brașov", "ROU"],
    "FC Hermannstadt": ["Sibiu", "ROU"], "Inter Sibiu": ["Sibiu", "ROU"], "Voința Sibiu": ["Sibiu", "ROU"],
    "Șoimii Sibiu": ["Sibiu", "ROU"], "HTV Sibiu": ["Sibiu", "ROU"], "NSE Sibiu": ["Sibiu", "ROU"],
    "CS Târgu Mureș": ["Târgu Mureș", "ROU"], "ASA Târgu Mureș": ["Târgu Mureș", "ROU"],
    "ASA 2013 Târgu Mureș": ["Târgu Mureș", "ROU"], "Mureșul Târgu Mureș": ["Târgu Mureș", "ROU"],
    "MTK Târgu Mureș": ["Târgu Mureș", "ROU"], "Avântul Reghin": ["Reghin", "ROU"], "Gaz Metan Mediaș": ["Mediaș", "ROU"],
    "Jiul Petroșani": ["Petroșani", "ROU"], "Minerul Lupeni": ["Lupeni", "ROU"], "Jiul Lupeni": ["Lupeni", "ROU"],
    "Corvinul Hunedoara": ["Hunedoara", "ROU"], "Aurul Brad": ["Brad", "ROU"], "Unirea Alba Iulia": ["Alba Iulia", "ROU"],
    "CSM Câmpia Turzii": ["Câmpia Turzii", "ROU"], "Sepsi OSK": ["Sfântu Gheorghe", "ROU"],
    "Csíkszereda Miercurea Ciuc": ["Miercurea Ciuc", "ROU"],
    # Muntênia e Oltênia
    "Argeș Pitești": ["Pitești", "ROU"], "CS Mioveni": ["Mioveni", "ROU"], "Internațional Curtea de Argeș": ["Curtea de Argeș", "ROU"],
    "FCM Târgoviște": ["Târgoviște", "ROU"], "Chindia Târgoviște": ["Târgoviște", "ROU"], "Flacăra Moreni": ["Moreni", "ROU"],
    "Chimia Râmnicu Vâlcea": ["Râmnicu Vâlcea", "ROU"], "Olt Scornicești": ["Scornicești", "ROU"],
    "Oltul Slatina": ["Slatina", "ROU"], "Pandurii Târgu Jiu": ["Târgu Jiu", "ROU"], "Turnu Severin": ["Drobeta-Turnu Severin", "ROU"],
    "Unirea Urziceni": ["Urziceni", "ROU"], "Unirea Slobozia": ["Slobozia", "ROU"], "Dunărea Călărași": ["Călărași", "ROU"],
    "Gloria Buzău": ["Buzău", "ROU"], "Concordia Chiajna": ["Chiajna", "ROU"], "Academica Clinceni": ["Clinceni", "ROU"],
    "FC Voluntari": ["Voluntari", "ROU"], "Victoria Brănești": ["Brănești", "ROU"], "CS Otopeni": ["Otopeni", "ROU"],
    # Moldávia, Dobruja e o leste
    "Oțelul Galați": ["Galați", "ROU"], "Dunărea Galați": ["Galați", "ROU"], "Siderurgistul Galați": ["Galați", "ROU"],
    "Politehnica Galați": ["Galați", "ROU"], "Gloria CFR Galați": ["Galați", "ROU"], "DVA Galați": ["Galați", "ROU"],
    "Dacia Unirea Brăila": ["Brăila", "ROU"], "Farul Constanța": ["Constanța", "ROU"], "FCV Farul Constanța": ["Constanța", "ROU"],
    "Săgeata Năvodari": ["Năvodari", "ROU"], "FCM Bacău": ["Bacău", "ROU"], "FC Onești": ["Onești", "ROU"],
    "Ceahlăul Piatra Neamț": ["Piatra Neamț", "ROU"], "Politehnica Iași": ["Iași", "ROU"], "Politehnica Iași (2010)": ["Iași", "ROU"],
    "Concordia Iași": ["Iași", "ROU"], "Victoria Iași": ["Iași", "ROU"], "FC Vaslui": ["Vaslui", "ROU"],
    "FC Botoșani": ["Botoșani", "ROU"], "CSM Suceava": ["Suceava", "ROU"], "Foresta Suceava": ["Suceava", "ROU"],
    "Foresta Fălticeni": ["Fălticeni", "ROU"], "CA Câmpulung Moldovenesc": ["Câmpulung Moldovenesc", "ROU"],
    # Cernăuți e Chișinău (Romênia na época)
    "Dragoș Vodă Cernăuți": ["Chernivtsi", "UKR"], "Hakoah Cernăuți": ["Chernivtsi", "UKR"], "Jahn Cernăuți": ["Chernivtsi", "UKR"],
    "Maccabi Cernăuți": ["Chernivtsi", "UKR"], "Polonia Cernăuți": ["Chernivtsi", "UKR"],
    "Fulgerul Chișinău": ["Chișinău", "MDA"], "Mihai Viteazul Chișinău": ["Chișinău", "MDA"],
}

# alvo do link da Wikipédia -> chave (quando não é a própria chave)
LINKS = {
    "FC Steaua București": "FCSB", "CCA București": "FCSB", "CSA Steaua București (football)": "FCSB", "CSCA București": "FCSB",
    "FC Dinamo București": "Dinamo București", "FC Rapid București": "Rapid București",
    "AS Progresul București": "Progresul București", "FC Progresul București": "Progresul București",
    "FC Naţional București": "Progresul București", "FC Național București": "Progresul București",
    "FC Sportul Studențesc București": "Sportul Studențesc", "AFC Rocar București": "Rocar București",
    "FC Metaloglobus București": "Metaloglobus București", "FC Carmen București": "Carmen București",
    "AS Venus București": "Venus București", "Colentina A.C. București": "Colentina București",
    "Româno-Americană București": "Româno-Americană București",
    "FC Petrolul Ploiești": "Petrolul Ploiești", "United Ploiești": "Prahova Ploiești",
    "FC Astra Giurgiu": "Astra Giurgiu", "FC Astra Ploiești": "Astra Giurgiu",
    "FC Universitatea Cluj": "Universitatea Cluj", "CFM Universitatea Cluj": "Universitatea Cluj",
    "CS Universitatea Craiova": "Universitatea Craiova", "FC Universitatea Craiova": "FC U Craiova 1948",
    "FCU 1948 Craiova": "FC U Craiova 1948", "FC Caracal (2004)": "Electroputere Craiova", "FC Extensiv Craiova": "Extensiv Craiova",
    "FC Politehnica Timișoara": "Politehnica Timișoara", "FC Politehnica AEK Timișoara": "Politehnica Timișoara",
    "FCU Politehnica Timișoara": "Politehnica Timișoara",
    "FC Ripensia Timișoara": "Ripensia Timișoara", "FC CFR Timișoara": "CFR Timișoara", "CSP UM Timișoara": "UM Timișoara",
    "FC UTA Arad": "UTA Arad", "CS Gloria Arad": "Gloria Arad",
    "CSM Școlar Reșița": "CSM Reșița", "FCM Reșița": "CSM Reșița",
    "Club Atletic Oradea": "CA Oradea", "FC Bihor Oradea (1958)": "Bihor Oradea", "FC Olimpia Satu Mare": "Olimpia Satu Mare",
    "AF Gloria Bistrița": "Gloria Bistrița", "ACF Gloria Bistrița": "Gloria Bistrița",
    "FC Brașov (1936)": "FC Brașov", "AS CFR Brașov": "CFR Brașov", "ASC Corona 2010 Brașov (football team)": "Corona Brașov",
    "FC Inter Sibiu": "Inter Sibiu", "CSU Voința Sibiu": "Voința Sibiu",
    "ASA Târgu Mureș (1962)": "ASA Târgu Mureș", "CSM Avântul Reghin": "Avântul Reghin", "CS Gaz Metan Mediaș": "Gaz Metan Mediaș",
    "CSM Jiul Petroșani": "Jiul Petroșani", "CS Jiul Petroşani": "Jiul Petroșani", "CS Jiul Petroșani": "Jiul Petroșani",
    "CS Minerul Lupeni": "Minerul Lupeni", "FC Corvinul Hunedoara": "Corvinul Hunedoara", "CSA Aurul Brad": "Aurul Brad",
    "FC Unirea Alba Iulia": "Unirea Alba Iulia", "ACS Sepsi OSK Sfântu Gheorghe": "Sepsi OSK",
    "Sepsi OSK Sfântu Gheorghe": "Sepsi OSK", "FK Csíkszereda Miercurea Ciuc": "Csíkszereda Miercurea Ciuc",
    "FC Argeș Pitești": "Argeș Pitești", "CS Dacia Mioveni": "CS Mioveni",
    "FC Internațional Curtea de Argeș": "Internațional Curtea de Argeș", "CS Târgoviște": "FCM Târgoviște",
    "AFC Chindia Târgoviște": "Chindia Târgoviște", "CSM Flacăra Moreni": "Flacăra Moreni", "FC Olt Scornicești": "Olt Scornicești",
    "CS Pandurii Târgu Jiu": "Pandurii Târgu Jiu", "CS Turnu Severin": "Turnu Severin", "FC Unirea Urziceni": "Unirea Urziceni",
    "AFC Unirea Slobozia": "Unirea Slobozia", "FC Dunărea Călărași": "Dunărea Călărași",
    "FC Gloria Buzău": "Gloria Buzău", "SCM Gloria Buzău": "Gloria Buzău", "CS Concordia Chiajna": "Concordia Chiajna",
    "FC Academica Clinceni": "Academica Clinceni", "FC Victoria Brănești": "Victoria Brănești",
    "FC Oțelul Galați": "Oțelul Galați", "ASC Oțelul Galați": "Oțelul Galați", "FCM Dunărea Galați": "Dunărea Galați",
    "Gloria CFR Galaţi": "Gloria CFR Galați", "ACS Dacia Unirea Brăila": "Dacia Unirea Brăila",
    "FC Farul Constanța": "Farul Constanța", "FC Viitorul Constanța": "FCV Farul Constanța",
    "AFC Săgeata Năvodari": "Săgeata Năvodari", "CSM Ceahlăul Piatra Neamț": "Ceahlăul Piatra Neamț",
    "FC Ceahlăul Piatra Neamț": "Ceahlăul Piatra Neamț", "FC Politehnica Iași (1945)": "Politehnica Iași",
    "FC Politehnica Iași (2010)": "Politehnica Iași (2010)", "CS Municipal Studențesc Iași": "Politehnica Iași (2010)",
    "CSM Studențesc Iași": "Politehnica Iași (2010)", "CSM Politehnica Iași": "Politehnica Iași (2010)",
    "CS Sporting Vaslui": "FC Vaslui", "ACS Foresta Suceava": "Foresta Suceava",
}

# código do clube no ogol -> chave (todos os da 1ª divisão desde 1946/47); os códigos que o ogol usa para mais de um clube
# passam pela regra da temporada (por_temporada)
OGOL: dict[str, str] = {
    "10133": "Rocar București", "10173": "Gaz Metan Mediaș", "10184": "CS Târgu Mureș", "10185": "Minerul Lupeni",
    "10322": "Astra Giurgiu", "10323": "Inter Sibiu", "10368": "Chimia Râmnicu Vâlcea", "10403": "Electroputere Craiova",
    "10428": "Internațional Curtea de Argeș", "105571": "Csíkszereda Miercurea Ciuc", "105595": "Metaloglobus București",
    "105609": "FCM Bacău", "105610": "Olimpia Satu Mare", "105614": "Săgeata Năvodari", "10800": "Extensiv Craiova",
    "10804": "Victoria București", "1093": "Dinamo București", "17219": "Academica Clinceni", "17565": "Concordia Chiajna",
    "2078": "Unirea Alba Iulia", "2079": "Oțelul Galați", "2080": "Politehnica Iași", "2081": "Progresul București",
    "2082": "Farul Constanța", "2083": "FC Brașov", "2084": "FCM Bacău", "2085": "Gloria Bistrița", "2086": "Argeș Pitești",
    "2087": "Bihor Oradea", "2088": "Ceahlăul Piatra Neamț", "2089": "Petrolul Ploiești", "214835": "FC Hermannstadt",
    "226660": "Unirea Tricolor București", "231126": "Flacăra Moreni", "231770": "SC Juventus București",
    "236906": "Carmen București", "242603": "Politehnica Iași (2010)", "255064": "Gloria Buzău", "25513": "Unirea Alba Iulia",
    "263457": "CA Oradea", "268581": "UM Timișoara", "268999": "Siderurgistul Galați", "269000": "Viitorul București",
    "269329": "Ferar Cluj", "269331": "FC Craiova", "269334": "Dermata Cluj", "269335": "FC Ploiești", "269336": "Faur București",
    "269619": "Dinamo Brașov", "269698": "Dinamo Brașov", "269699": "CA Câmpulung Moldovenesc", "269700": "Maccabi București",
    "27316": "Avântul Reghin", "27930": "Dunărea Galați", "29921": "FCM Târgoviște", "29923": "Dacia Unirea Brăila",
    "39055": "CFR Timișoara", "4287": "Sportul Studențesc", "4353": "Politehnica Timișoara", "44027": "Maccabi București",
    "44761": "Șoimii Sibiu", "45327": "Victoria Brănești", "47700": "FCV Farul Constanța", "56778": "Voința Sibiu",
    "5919": "Jiul Petroșani", "5920": "Pandurii Târgu Jiu", "5921": "FC Vaslui", "65504": "Turnu Severin",
    "65506": "Chindia Târgoviște", "67612": "Vagonul Arad", "74061": "CSM Câmpia Turzii", "74063": "FCM Bacău",
    "74067": "Foresta Suceava", "75680": "Unirea Slobozia", "75681": "Corona Brașov", "77086": "FC Onești", "7883": "UTA Arad",
    "7884": "Unirea Urziceni", "8226": "CA Oradea", "82802": "Olt Scornicești", "83608": "Dunărea Călărași",
    "85263": "Politehnica Timișoara", "85585": "Universitatea Craiova", "86452": "Prahova Ploiești", "8908": "CSM Reșița",
    "9519": "FCM Baia Mare", "9591": "CS Mioveni", "9592": "Universitatea Cluj", "9765": "CS Otopeni",
    "9767": "Corvinul Hunedoara", "cfr-cluj": "CFR Cluj", "fc-botosani": "FC Botoșani",
    "fc-universitatea-1948": "FC U Craiova 1948", "rapid-bucuresti": "Rapid București", "sepsi-osk": "Sepsi OSK",
    "steaua-bucareste-": "FCSB", "voluntari": "FC Voluntari",
}

# nome normalizado (sem acento, minúsculas, "tirgu" -> "targu") -> chave, para o ogol, a RSSSF e o football-data. Os mais
# específicos primeiro
PADROES: list[tuple[str, str]] = [
    # Craiova
    (r"craiova 1948|^fcu (1948 )?craiova|universitatea 1948", "FC U Craiova 1948"),
    (r"^(cs |fc )?(u|univ|universitatea|stiinta) craiova", "Universitatea Craiova"), (r"electroputere", "Electroputere Craiova"),
    (r"extensiv", "Extensiv Craiova"), (r"^craiu iovan", "Craiu Iovan Craiova"), (r"^generala", "Generala Craiova"),
    (r"^oltenia craiova", "Oltenia Craiova"), (r"^fc craiova$", "FC Craiova"),
    # Bucareste
    (r"^(fc)?sb$|^fcsb|^(fc |csa )?steaua|^cca|^csca|^asa bucuresti", "FCSB"),
    (r"^dinamo (orasul )?stalin|^dinamo brasov|^cs dinamo brasov|^dinamo cluj", "Dinamo Brașov"),
    (r"^dinamo bacau|^(fcm |sc )?bacau|^selena bacau|^aerostar", "FCM Bacău"), (r"^dinamo pitesti|^(fc )?arges", "Argeș Pitești"),
    (r"^(fc )?din(amo)?\.? bucuresti|^dinamo$", "Dinamo București"),
    (r"suceava", "CSM Suceava"),
    (r"rapid|^cfr bucuresti|^locomotiva bucuresti|^locomotiva grivita", "Rapid București"),
    (r"^progresul (fb |vulcan )?bucuresti|^progresul$|^(fc )?national( bucuresti)?$", "Progresul București"),
    (r"^sportul", "Sportul Studențesc"), (r"^rocar", "Rocar București"), (r"^victoria bucuresti", "Victoria București"),
    (r"^viitorul bucuresti", "Viitorul București"), (r"^metaloglobus", "Metaloglobus București"), (r"^carmen", "Carmen București"),
    (r"^faur|^metalochimic", "Faur București"), (r"^maccabi bucuresti|^ciocanul", "Maccabi București"),
    (r"^(unirea )?tricolor bucuresti|^unirea tricolor", "Unirea Tricolor București"), (r"^(as )?venus", "Venus București"),
    (r"^colentina", "Colentina București"), (r"^coltea brasov|^cs coltea brasov", "Colțea Brașov"),
    (r"^(cs )?coltea( bucuresti)?$", "Colțea București"), (r"^olympia", "Olympia București"), (r"^bukarester", "Bukarester FC"),
    (r"^cercul", "Cercul Atletic București"), (r"^uniunea sportiva", "Uniunea Sportivă București"),
    (r"^romano.?americana", "Româno-Americană București"), (r"^educatia fizica", "Educația Fizică București"),
    (r"^excelsior", "Excelsior București"), (r"^daco.?getica|^(sc )?juventus colentina", "SC Juventus București"),
    # Ploiești
    (r"^(fc )?petrolul|^juventus( bucuresti)?$|^distributia|^partizanul bucuresti|^flacara (bucuresti|ploiesti)|^energia ploiesti",
     "Petrolul Ploiești"),
    (r"^prahova|^united", "Prahova Ploiești"), (r"^(fc )?ploiesti$|^tricolor ploiesti", "FC Ploiești"), (r"^astra", "Astra Giurgiu"),
    # Cluj
    (r"^(fc |cfm )?(u\.?|universitatea|stiinta|csu) cluj", "Universitatea Cluj"), (r"^cfr (1907 )?cluj", "CFR Cluj"),
    (r"^victoria cluj|^romania cluj", "Victoria Cluj"), (r"^ferar", "Ferar Cluj"), (r"^dermata", "Dermata Cluj"),
    # Timișoara, Arad, Reșița
    (r"^acs poli|^asu poli", "ACS Poli Timișoara"), (r"aek|^fcu poli", "Politehnica Timișoara"),
    (r"^(fc )?poli(tehnica)? timisoara|^stiinta timisoara|^csu timisoara|^(fc )?timisoara$", "Politehnica Timișoara"),
    (r"^ripensia", "Ripensia Timișoara"), (r"^chinezul", "Chinezul Timișoara"), (r"^(cam|rgm) timisoara", "CAM Timișoara"),
    (r"^(fc )?cfr timisoara|^locomotiva timisoara", "CFR Timișoara"), (r"^(csp )?umt? timisoara", "UM Timișoara"),
    (r"^banatul", "Banatul Timișoara"), (r"^tmte", "TMTE Timișoara"),
    (r"^(fc )?uta|^ut arad|^ita? arad|^flamura rosie", "UTA Arad"), (r"^gloria (cfr )?arad", "Gloria Arad"),
    (r"^amefa? arad|^vagonul", "Vagonul Arad"), (r"^amte arad", "AMTE Arad"), (r"^ate arad", "ATE Arad"),
    (r"resita", "CSM Reșița"), (r"lugoj|^vulturii", "CSM Lugoj"),
    # Oradea, Satu Mare, Baia Mare, Bistrița
    (r"^crisana", "Crișana Oradea"), (r"^progresul oradea|^ic(o)? oradea|^libertatea oradea|^(club atletic|ca) oradea", "CA Oradea"),
    (r"^(fc )?bihor|^(asa )?crisul|^fc oradea", "Bihor Oradea"), (r"^staruinta", "Stăruința Oradea"),
    (r"^intelegerea", "Înțelegerea Oradea"), (r"^olimpia( cfr)? satu mare", "Olimpia Satu Mare"),
    (r"^phoenix|^carpati baia mare", "Phoenix Baia Mare"), (r"^(fcm |fc |minerul )?baia mare|^maramures", "FCM Baia Mare"),
    (r"bistrita", "Gloria Bistrița"),
    # Transilvânia
    (r"^brasovia", "Brașovia Brașov"), (r"^(fc |fcm )?brasov$|^steagul rosu", "FC Brașov"), (r"^(as )?cfr brasov", "CFR Brașov"),
    (r"^corona", "Corona Brașov"), (r"hermannstadt", "FC Hermannstadt"), (r"^(fc )?inter sibiu", "Inter Sibiu"),
    (r"^vointa sibiu", "Voința Sibiu"), (r"^soimii|^cfr sibiu|^locomotiva sibiu", "Șoimii Sibiu"), (r"^htv", "HTV Sibiu"),
    (r"^nse", "NSE Sibiu"), (r"^as(a| armata) targu mures", "ASA Târgu Mureș"),
    (r"^(locomotiva|rata|dermagant|energia).*targu mures|^cs targu mures", "CS Târgu Mureș"),
    (r"^asa 2013|^targu mures$", "ASA 2013 Târgu Mureș"), (r"^muresul", "Mureșul Târgu Mureș"), (r"^mtk", "MTK Târgu Mureș"),
    (r"reghin", "Avântul Reghin"), (r"^gaz metan|^csm medias", "Gaz Metan Mediaș"), (r"^jiul lupeni", "Jiul Lupeni"),
    (r"^(csm |cs )?jiul|^(minerul|flacara|partizanul) petrosani|^ucas", "Jiul Petroșani"), (r"^minerul lupeni", "Minerul Lupeni"),
    (r"^corvinul|^metalul hunedoara", "Corvinul Hunedoara"), (r"^aurul brad|^mica brad", "Aurul Brad"),
    (r"alba iulia|^apulum", "Unirea Alba Iulia"), (r"campia turzii|^seso", "CSM Câmpia Turzii"), (r"^sepsi", "Sepsi OSK"),
    (r"csikszereda", "Csíkszereda Miercurea Ciuc"),
    # Muntênia e Oltênia
    (r"mioveni", "CS Mioveni"), (r"curtea de arges|^international$", "Internațional Curtea de Argeș"),
    (r"^chindia", "Chindia Târgoviște"), (r"^(fcm |cs |metalul )?targoviste", "FCM Târgoviște"), (r"moreni", "Flacăra Moreni"),
    (r"ramnicu valcea", "Chimia Râmnicu Vâlcea"), (r"scornicesti", "Olt Scornicești"), (r"^oltul", "Oltul Slatina"),
    (r"^pandurii", "Pandurii Târgu Jiu"), (r"turnu severin", "Turnu Severin"), (r"urziceni", "Unirea Urziceni"),
    (r"slobozia", "Unirea Slobozia"), (r"calarasi", "Dunărea Călărași"), (r"buzau|^asociatia sportiva f", "Gloria Buzău"),
    (r"^concordia( chiajna)?$", "Concordia Chiajna"), (r"clinceni", "Academica Clinceni"), (r"voluntari", "FC Voluntari"),
    (r"branesti", "Victoria Brănești"), (r"otopeni", "CS Otopeni"),
    # Moldávia, Dobruja
    (r"^(fc )?otelul", "Oțelul Galați"), (r"^(fcm )?dunarea galati|^fcm galati|^fc galati|^csu galati", "Dunărea Galați"),
    (r"^siderurgistul", "Siderurgistul Galați"), (r"^politehnica galati", "Politehnica Galați"),
    (r"^gloria cfr galati", "Gloria CFR Galați"), (r"^dva galati", "DVA Galați"), (r"braila", "Dacia Unirea Brăila"),
    (r"^viitorul( constanta)?$", "FCV Farul Constanța"), (r"^(fcv )?farul|^fc constanta|^locomotiva constanta", "Farul Constanța"),
    (r"navodari", "Săgeata Năvodari"), (r"onesti", "FC Onești"), (r"ceahlaul", "Ceahlăul Piatra Neamț"),
    (r"^(fc |csm )?poli(tehnica)? iasi|^csms iasi|^csm (politehnica|studentesc) iasi", "Politehnica Iași"),
    (r"^concordia iasi", "Concordia Iași"), (r"^victoria iasi", "Victoria Iași"), (r"vaslui", "FC Vaslui"),
    (r"botosani", "FC Botoșani"), (r"^foresta", "Foresta Suceava"), (r"campulung", "CA Câmpulung Moldovenesc"),
    # Cernăuți e Chișinău
    (r"^dragos", "Dragoș Vodă Cernăuți"), (r"^hakoah", "Hakoah Cernăuți"), (r"^ma?cc?abi", "Maccabi Cernăuți"),
    (r"^jahn", "Jahn Cernăuți"), (r"^polonia", "Polonia Cernăuți"), (r"^fulgerul", "Fulgerul Chișinău"),
    (r"^mihai", "Mihai Viteazul Chișinău"),
]
FAMILIAS: list[list[str]] = [
    ["Universitatea Craiova", "FC U Craiova 1948"], ["Farul Constanța", "FCV Farul Constanța"],
    ["CS Târgu Mureș", "ASA Târgu Mureș", "ASA 2013 Târgu Mureș"],
    ["Politehnica Timișoara", "ACS Poli Timișoara"],
    ["Politehnica Iași", "Politehnica Iași (2010)"], ["FCM Târgoviște", "Chindia Târgoviște"],
    ["CSM Suceava", "Foresta Suceava", "Foresta Fălticeni"], ["SC Juventus București", "Petrolul Ploiești"],
    ["Crișana Oradea", "CA Oradea"],
]


def _ano(t: str) -> int:
    return int(str(t)[:4])


def por_temporada(c: str | None, t: str | None) -> str | None:
    """A chave certa na temporada t, para os clubes que dividem um código no ogol ou um nome nas fontes sem link."""
    if c is None or t is None:
        return c
    a = _ano(t)
    if c in ("Universitatea Craiova", "FC U Craiova 1948") and a <= 2011:
        return "FC U Craiova 1948" if a >= 1991 else "Universitatea Craiova"
    if c in ("Farul Constanța", "FCV Farul Constanța"):
        return "Farul Constanța" if a <= 2008 else "FCV Farul Constanța"
    if c in ("CS Târgu Mureș", "ASA Târgu Mureș", "ASA 2013 Târgu Mureș"):
        return "CS Târgu Mureș" if a <= 1960 else "ASA Târgu Mureș" if a <= 2004 else "ASA 2013 Târgu Mureș"
    if c == "Politehnica Timișoara" and a >= 2012:
        return "ACS Poli Timișoara"
    if c in ("Politehnica Iași", "Politehnica Iași (2010)"):
        return "Politehnica Iași" if a <= 2009 else "Politehnica Iași (2010)"
    if c in ("FCM Târgoviște", "Chindia Târgoviște"):
        return "FCM Târgoviște" if a <= 2009 else "Chindia Târgoviște"
    if c in ("CSM Suceava", "Foresta Suceava", "Foresta Fălticeni"):
        return "CSM Suceava" if a <= 1990 else "Foresta Suceava" if a <= 1999 else "Foresta Fălticeni"
    if c in ("SC Juventus București", "Petrolul Ploiești"):
        return "Petrolul Ploiești" if a <= 1990 else c
    if c == "Crișana Oradea" and a >= 1946:
        return "CA Oradea"
    if c == "FC Brașov" and a <= 1956:   # o ogol dá ao Dinamo Orașul Stalin (1954-1956) o código do FC Brașov
        return "Dinamo Brașov"
    return c


def _normal(s: str) -> str:
    s = re.sub(r"\s+", " ", re.sub(r"[^a-z0-9()]", " ", unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore")
                                   .decode().lower())).strip()
    return re.sub(r"\btirgu\b", "targu", s)


_INDICE = {_normal(k): k for k in CLUBES}
_PADROES = [(re.compile(p), c) for p, c in PADROES]


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip()
    c = LINKS.get(a, a if a in CLUBES else None)
    if c == "Unirea Tricolor București" and temporada and 1950 <= _ano(temporada) <= 1958:
        c = "Dinamo Brașov"   # o Dinamo Orașul Stalin (1951-1956) e o Dinamo Cluj (1957/58)
    return por_temporada(c, temporada)


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    c = _INDICE.get(n)
    # sem as siglas do tipo de clube na frente ("FC", "CS", "AFC", "SC FC") e o "SA" / a cidade entre parênteses no fim
    n2 = re.sub(r"\s*\(.*?\)$|\s+sa$", "", re.sub(r"^(?:(?:fc|cs|afc|acs|sc|csm|as|asc|fcm|fcv|cfm|acf|af|scm|fk|csa|csu)\s+)+",
                                                   "", n))
    for x in (n, n2):
        if c is None:
            c = _INDICE.get(x) or next((y for p, y in _PADROES if p.search(x)), None)
            c = c if c in CLUBES else None
    if c == "Petrolul Ploiești" and n.startswith("juventus") and temporada and _ano(temporada) >= 1990:
        c = "SC Juventus București"
    return por_temporada(c, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return por_temporada(OGOL.get(str(codigo)), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
