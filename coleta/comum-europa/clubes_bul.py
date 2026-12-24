"""Cadastro dos clubes búlgaros (bul-1).

Chave: o nome de exibição no painel, o nome do artigo da Wikipédia sem a sigla (FC, PFC, OFC, POFC, SK) e com a cidade
("Levski Sofia", "Botev Plovdiv"); os nomes que não dizem o clube ficam com o nome de sempre ("Litex Lovech", artigo FC
Lovech; "Tundzha Yambol", artigo FC Yambol). Os clubes de Skopje usam as chaves do clubes_yug.py, que são as mesmas do
mkd-1 (24/12/2026): o "Makedonia Skopje" das tabelas é o "Gragjanski Skopje" (artigo Gragjanski Skopje) e o FK Vardar é o
"Vardar". Os refundados mantêm o que os
separa: "Etar Veliko Tarnovo" (até 2003), "Etar 1924 Veliko Tarnovo" (2012/13) e "SFC Etar Veliko Tarnovo" (desde
2013); "Chernomorets Burgas" (o antigo) e "PSFC Chernomorets Burgas" (de 2005); "Naftex Burgas" (o Neftochimic dos
anos 1990 e 2000), "Neftochimic 1986" e "Neftochimic Burgas"; "Pirin Blagoevgrad" e "Pirin 1922 Blagoevgrad"; "CSKA
Sofia" e "CSKA 1948".

Identidade (Guilherme, 22/12/2026, identidade 1): um clube por artigo da Wikipédia (em inglês), seguindo os
redirecionamentos (consulta de 22/12/2026): o CSKA Sofia com o Septemvri pri CDV, o CDNA e o CFKA Sredets; o Levski Sofia
com o Levski-Spartak e o Vitosha; o Botev Plovdiv com o Trakia; o Lokomotiv Plovdiv com o Sportklub, o Levski Plovdiv e o
Slavia Plovdiv; o Lokomotiv Sofia com o ZhSK; o Dunav Ruse com o Levski Ruse e o Rakovski Ruse dos anos 1920 (o Rakovski
Ruse dos anos 1990, outro artigo, fica separado); o Spartak Varna com o Shipchenski sokol; o Cherno More (o TV 45, de
1945) separado do Vladislav e do Ticha, que têm artigo cada um. Nos links vermelhos (sem artigo), o mesmo nome que outra
temporada liga a um artigo é aquele clube ("Sportklub Plovdiv", "Orel-Chegan 30 Vratsa", "Chardafon Gabrovo", "Georgi
Drazhev Yambol", "ZhSK Stara Zagora", "SP 39 Pleven", "Maria Luisa Lom", "Panayot Volov Shumen"); os outros, um clube
cada.

Deriva de link (o mesmo clube com dois alvos): o Vladislav e o Ticha ligados ao Cherno More antes de 1945 (1934, 1937,
1943); o Chernomorets Burgas de 1971/72 ligado ao PSFC (de 2005); o de 2000/01 ligado ao FC Chernomorets 1919 Burgas (o
mesmo clube de 1999/00 e 2001/02: o mesmo código no ogol e o mesmo nome na RSSSF); o Vidima-Rakovski ligado ao FC
Sevlievo e ao PFC Vidima-Rakovski Sevlievo na mesma temporada (2007/08, 2010/11, 2011/12); o Pirin de 2007/08 a
2010/11 (o Pirin 1922, que subiu em 2005/06) ligado ao OFC, ao FC, ao PFC e ao PFC (1931) Pirin Blagoevgrad, às vezes
na mesma temporada.

Nas fontes sem link: OGOL (código do ogol -> chave) e PADROES (nome normalizado -> chave; a RSSSF escreve "Levski
(Sofia)", "CSKA Septemvriysko zname (Sofia)", "Trakia (Plovdiv)").
"""
from __future__ import annotations

import re
import unicodedata

CLUBES: dict[str, list] = {
    "AS 23 Sofia": ["Sofia", "BUL"], "Akademik Sofia": ["Sofia", "BUL"], "Akademik Svishtov": ["Svishtov", "BUL"],
    "Akademik Varna": ["Varna", "BUL"], "Angel Kanchev Tryavna": ["Tryavna", "BUL"], "Angel Kanchev-Levski Ruse": ["Ruse", "BUL"],
    "Arda Kardzhali": ["Kardzhali", "BUL"], "Asenovets Sliven": ["Sliven", "BUL"], "BP 25 Plovdiv": ["Plovdiv", "BUL"],
    "Bdin Vidin": ["Vidin", "BUL"], "Belasitsa Petrich": ["Petrich", "BUL"], "Belite Orli Pleven": ["Pleven", "BUL"],
    "Belomorets Kavala": ["Kavala", "GRE"], "Beroe Stara Zagora": ["Stara Zagora", "BUL"], "Borislav Kyustendil": ["Kyustendil", "BUL"],
    "Borislav Parvomay": ["Parvomay", "BUL"], "Borislav Stara Zagora": ["Stara Zagora", "BUL"], "Botev Plovdiv": ["Plovdiv", "BUL"],
    "Botev Sofia": ["Sofia", "BUL"], "Botev Vratsa": ["Vratsa", "BUL"], "Botev Yambol": ["Yambol", "BUL"],
    "Bulgaria Haskovo": ["Haskovo", "BUL"], "CSKA 1948": ["Sofia", "BUL"], "CSKA Sofia": ["Sofia", "BUL"],
    "Chavdar Byala Slatina": ["Byala Slatina", "BUL"], "Chegan Burgas": ["Burgas", "BUL"], "Cherno More Varna": ["Varna", "BUL"],
    "Chernolomets Popovo": ["Popovo", "BUL"], "Chernomorets Burgas": ["Burgas", "BUL"], "Chernomorets Burgas Sofia": ["Sofia", "BUL"],
    "Cherveno Zname Sofia": ["Sofia", "BUL"], "Chirpan": ["Chirpan", "BUL"], "DFV Kazanlak": ["Kazanlak", "BUL"],
    "Dimitrovgrad": ["Dimitrovgrad", "BUL"], "Dobrudzha Dobrich": ["Dobrich", "BUL"], "Dorostol Silistra": ["Silistra", "BUL"],
    "Dunav Lom": ["Lom", "BUL"], "Dunav Ruse": ["Ruse", "BUL"], "Etar 1924 Veliko Tarnovo": ["Veliko Tarnovo", "BUL"],
    "Etar Veliko Tarnovo": ["Veliko Tarnovo", "BUL"], "FK 13 Sofia": ["Sofia", "BUL"], "Gotse Delchev Prilep": ["Prilep", "MKD"],
    "Hadzhi Slavchev Pavlikeni": ["Pavlikeni", "BUL"], "Han Omurtag Shumen": ["Shumen", "BUL"], "Haskovo": ["Haskovo", "BUL"],
    "Hebar Pazardzhik": ["Pazardzhik", "BUL"], "Himik Dimitrovgrad": ["Dimitrovgrad", "BUL"], "Kaliakra Kavarna": ["Kavarna", "BUL"],
    "Knyaginya Maria Luisa Lom": ["Lom", "BUL"], "Knyaz Kiril Preslavski Sofia": ["Sofia", "BUL"], "Knyaz Simeon Tarnovski Pavlikeni": ["Pavlikeni", "BUL"],
    "Krumovgrad": ["Krumovgrad", "BUL"], "Levski Dupnitsa": ["Dupnitsa", "BUL"], "Levski Gorna Oryahovitsa": ["Gorna Oryahovitsa", "BUL"],
    "Levski Lom": ["Lom", "BUL"], "Levski Pleven": ["Pleven", "BUL"], "Levski Sofia": ["Sofia", "BUL"],
    "Levski Svilengrad": ["Svilengrad", "BUL"], "Litex Lovech": ["Lovech", "BUL"], "Lokomotiv Gorna Oryahovitsa": ["Gorna Oryahovitsa", "BUL"],
    "Lokomotiv Mezdra": ["Mezdra", "BUL"], "Lokomotiv Pernik": ["Pernik", "BUL"], "Lokomotiv Plovdiv": ["Plovdiv", "BUL"],
    "Lokomotiv Ruse": ["Ruse", "BUL"], "Lokomotiv Sofia": ["Sofia", "BUL"], "Lokomotiv Stara Zagora": ["Stara Zagora", "BUL"],
    "Ludogorets Razgrad": ["Razgrad", "BUL"], "Lyubimets": ["Lyubimets", "BUL"], "Makedonia Bitola": ["Bitola", "MKD"],
    "Gragjanski Skopje": ["Skopje", "MKD"], "Marek Dupnitsa": ["Dupnitsa", "BUL"], "Maritsa Plovdiv": ["Plovdiv", "BUL"],
    "Metalurg Pernik": ["Pernik", "BUL"], "Minyor Pernik": ["Pernik", "BUL"], "Montana": ["Montana", "BUL"],
    "Naftex Burgas": ["Burgas", "BUL"], "Napredak Ruse": ["Ruse", "BUL"], "Neftochimic 1986": ["Burgas", "BUL"],
    "Neftochimic Burgas": ["Burgas", "BUL"], "Nesebar": ["Nesebar", "BUL"], "Olimpik Galata": ["Galata", "BUL"],
    "PSFC Chernomorets Burgas": ["Burgas", "BUL"], "Pavlikeni": ["Pavlikeni", "BUL"], "Petar Parchevich Plovdiv": ["Plovdiv", "BUL"],
    "Pirin 1922 Blagoevgrad": ["Blagoevgrad", "BUL"], "Pirin Blagoevgrad": ["Blagoevgrad", "BUL"], "Pirin Gotse Delchev": ["Gotse Delchev", "BUL"],
    "Pobeda 26 Pleven": ["Pleven", "BUL"], "Pobeda Varna": ["Varna", "BUL"], "Rakovski Ruse": ["Ruse", "BUL"],
    "Republikanets Lom": ["Lom", "BUL"], "Rilski Sportist Samokov": ["Samokov", "BUL"], "Rodopa Smolyan": ["Smolyan", "BUL"],
    "Rozova Dolina Kazanlak": ["Kazanlak", "BUL"], "SFC Etar Veliko Tarnovo": ["Veliko Tarnovo", "BUL"], "SP 45 Plovdiv": ["Plovdiv", "BUL"],
    "Septemvri Sofia": ["Sofia", "BUL"], "Shipka Plovdiv": ["Plovdiv", "BUL"], "Shipka Sofia": ["Sofia", "BUL"],
    "Slava Yambol": ["Yambol", "BUL"], "Slavia Burgas": ["Burgas", "BUL"], "Slavia Sofia": ["Sofia", "BUL"],
    "Sliven": ["Sliven", "BUL"], "Sokol Plovdiv": ["Plovdiv", "BUL"], "Sokol Shumen": ["Shumen", "BUL"],
    "Spartak Pleven": ["Pleven", "BUL"], "Spartak Plovdiv": ["Plovdiv", "BUL"], "Spartak Sofia": ["Sofia", "BUL"],
    "Spartak Varna": ["Varna", "BUL"], "Sportist Sofia": ["Sofia", "BUL"], "Sportist Svoge": ["Svoge", "BUL"],
    "Sportist Vidin": ["Vidin", "BUL"], "Sportklub Sofia": ["Sofia", "BUL"], "Stroitel Sofia": ["Sofia", "BUL"],
    "Strumska Slava Radomir": ["Radomir", "BUL"], "Svetkavitsa Targovishte": ["Targovishte", "BUL"], "Svetoslav Stara Zagora": ["Stara Zagora", "BUL"],
    "Ticha Varna": ["Varna", "BUL"], "Torpedo Pleven": ["Pleven", "BUL"], "Trayana Stara Zagora": ["Stara Zagora", "BUL"],
    "Tsar Krum Byala Slatina": ["Byala Slatina", "BUL"], "Tsarsko Selo Sofia": ["Sofia", "BUL"], "Tundzha Yambol": ["Yambol", "BUL"],
    "Urli Harmanli": ["Harmanli", "BUL"], "VSO Sofia": ["Sofia", "BUL"], "VVS Sofia": ["Sofia", "BUL"],
    "Vardar": ["Skopje", "MKD"], "Velbazhd Kyustendil": ["Kyustendil", "BUL"], "Vereya": ["Stara Zagora", "BUL"],
    "Vidima-Rakovski Sevlievo": ["Sevlievo", "BUL"], "Vihren Sandanski": ["Sandanski", "BUL"], "Viktoria 23 Vidin": ["Vidin", "BUL"],
    "Vitosha Bistritsa": ["Bistritsa", "BUL"], "Vladislav Varna": ["Varna", "BUL"], "Volov Shumen": ["Shumen", "BUL"],
    "Yantra Gabrovo": ["Gabrovo", "BUL"], "Zavod 12 Sofia": ["Sofia", "BUL"], "ZhSK Skopje": ["Skopje", "MKD"],
}

# alvo do link da Wikipédia (como está nas tabelas e nos confrontos das temporadas) -> chave
LINKS = {
    "AS 23 Sofia": "AS 23 Sofia", "Angel Kanchev Tryavna": "Angel Kanchev Tryavna",
    "Angel Kanchev-Levski Ruse": "Angel Kanchev-Levski Ruse", "Asenovets Sliven": "Asenovets Sliven",
    "BP 25 Plovdiv": "BP 25 Plovdiv", "Bdin Vidin": "Bdin Vidin",
    "Belomorets Kavala": "Belomorets Kavala", "Borislav Borisovgrad": "Borislav Parvomay",
    "Borislav Kyustendil": "Borislav Kyustendil", "Borislav Stara Zagora": "Borislav Stara Zagora",
    "Botev Pazardzhik": "Hebar Pazardzhik", "Botev Plovdiv": "Botev Plovdiv",
    "Botev Sofia": "Botev Sofia", "Botev Yambol": "Botev Yambol",
    "Bulgaria Haskovo": "Bulgaria Haskovo", "Bulgaria national football team": "VSO Sofia",
    "Cerveno Zname Sofia": "Cherveno Zname Sofia", "Chardafon Gabrovo": "Yantra Gabrovo",
    "Chegan Burgas": "Chegan Burgas", "DFV Kazanlak": "DFV Kazanlak",
    "Dunav Ruse": "Dunav Ruse", "F.C. Etar": "Etar Veliko Tarnovo",
    "FC 13 Sofia": "FK 13 Sofia", "FC Akademik Varna": "Akademik Varna",
    "FC Arda Kardzhali": "Arda Kardzhali", "FC Bdin": "Bdin Vidin",
    "FC Bdin Vidin": "Bdin Vidin", "FC Borislav Parvomay": "Borislav Parvomay",
    "FC Botev Vratsa": "Botev Vratsa", "FC CSKA 1948 Sofia": "CSKA 1948",
    "FC Chernolomets 04": "Chernolomets Popovo", "FC Chernomorets 1919 Burgas": "Chernomorets Burgas",
    "FC Chernomorets Burgas": "Chernomorets Burgas", "FC Chirpan": "Chirpan",
    "FC Conegliano German": "Chernomorets Burgas Sofia", "FC Dimitrovgrad": "Dimitrovgrad",
    "FC Dobrudzha Dobrich": "Dobrudzha Dobrich", "FC Dorostol 2003": "Dorostol Silistra",
    "FC Dunav Ruse": "Dunav Ruse", "FC Etar (Veliko Tarnovo)": "Etar Veliko Tarnovo",
    "FC Etar (Veliko_Tarnovo)": "Etar Veliko Tarnovo", "FC Etar 1924 Veliko Tarnovo": "Etar 1924 Veliko Tarnovo",
    "FC Haskovo": "Haskovo", "FC Hebar Pazardzhik": "Hebar Pazardzhik",
    "FC Kaliakra Kavarna": "Kaliakra Kavarna", "FC Krumovgrad": "Krumovgrad",
    "FC Levski Lom": "Dunav Lom", "FC Levski Ruse": "Dunav Ruse",
    "FC Lokomotiv 1929 Sofia": "Lokomotiv Sofia", "FC Lokomotiv Gorna Oryahovitsa": "Lokomotiv Gorna Oryahovitsa",
    "FC Lokomotiv Mezdra": "Lokomotiv Mezdra", "FC Lokomotiv Ruse": "Lokomotiv Ruse",
    "FC Lyubimets": "Lyubimets", "FC Marek Dupnitsa": "Marek Dupnitsa",
    "FC Maritsa Plovdiv": "Maritsa Plovdiv", "FC Metalurg Pernik": "Metalurg Pernik",
    "FC Minyor Pernik": "Minyor Pernik", "FC Montana": "Montana",
    "FC Olimpik Galata": "Olimpik Galata", "FC Pavlikeni": "Pavlikeni",
    "FC Pirin Blagoevgrad": "Pirin Blagoevgrad", "FC Pirin Gotse Delchev": "Pirin Gotse Delchev",
    "FC Rakovski Ruse": "Rakovski Ruse", "FC Rilski Sportist Samokov": "Rilski Sportist Samokov",
    "FC Rodopa Smolyan": "Rodopa Smolyan", "FC Rozova Dolina": "Rozova Dolina Kazanlak",
    "FC Rozova Dolina Kazanlak": "Rozova Dolina Kazanlak", "FC Septemvri Sofia": "Septemvri Sofia",
    "FC Sevlievo": "Vidima-Rakovski Sevlievo", "FC Shipka Sofia": "Shipka Sofia",
    "FC Spartak Plovdiv": "Spartak Plovdiv", "FC Spartak Varna": "Spartak Varna",
    "FC Sportist Svoge": "Sportist Svoge", "FC Strumska slava": "Strumska Slava Radomir",
    "FC Tsarsko Selo Sofia": "Tsarsko Selo Sofia", "FC Tundzha": "Tundzha Yambol",
    "FC Velbazhd Kyustendil": "Velbazhd Kyustendil", "FC Vereya": "Vereya",
    "FC Vihren Sandanski": "Vihren Sandanski", "FC Vitosha Bistritsa": "Vitosha Bistritsa",
    "FC Volov Shumen": "Volov Shumen", "FC Yantra": "Yantra Gabrovo",
    "FC Yantra Gabrovo": "Yantra Gabrovo", "FC Zavod 12 Sofia": "Zavod 12 Sofia",
    "FK 13 Sofia": "FK 13 Sofia", "FK Vardar": "Vardar",
    "Galata,_Lovech_Province": "Olimpik Galata", "Georgi Drazhev Yambol": "Tundzha Yambol",
    "Gotse Delchev Prilep": "Gotse Delchev Prilep", "Hadzhi Slavchev Pavlikeni": "Hadzhi Slavchev Pavlikeni",
    "Han Omurtag Shumen": "Han Omurtag Shumen", "Himik Dimitrovgrad": "Himik Dimitrovgrad",
    "Knyaginya Maria Luisa Lom": "Knyaginya Maria Luisa Lom", "Knyaz Kiril Preslavski Sofia": "Knyaz Kiril Preslavski Sofia",
    "Knyaz Simeon Tarnovski Pavlikeni": "Knyaz Simeon Tarnovski Pavlikeni", "Levski Burgas": "Chernomorets Burgas",
    "Levski Dupnitsa": "Levski Dupnitsa", "Levski Gorna Oryahovitsa": "Levski Gorna Oryahovitsa",
    "Levski Lom": "Levski Lom", "Levski Pleven": "Levski Pleven",
    "Levski Plovdiv": "Lokomotiv Plovdiv", "Levski Ruse": "Dunav Ruse",
    "Levski Svilengrad": "Levski Svilengrad", "Lokomotiv Pernik": "Lokomotiv Pernik",
    "Lokomotiv Ruse": "Lokomotiv Ruse", "Lyubimetz 2007": "Lyubimets",
    "Makedonia Bitolya": "Makedonia Bitola", "Makedonia Skopie": "Gragjanski Skopje",
    "Maria Luisa Lom": "Dunav Lom", "Minyor Pernik": "Minyor Pernik",
    "Napredak Ruse": "Napredak Ruse", "OFC Akademik Svishtov": "Akademik Svishtov",
    "OFC Belasitsa Petrich": "Belasitsa Petrich", "OFC Nesebar": "Nesebar",
    "OFC Pirin Blagoevgrad": "Pirin Blagoevgrad", "OFC Sliven 2000": "Sliven",
    "OFC Spartak Pleven": "Spartak Pleven", "OFC Vihren Sandanski": "Vihren Sandanski",
    "Orel-Chegan 30 Vratsa": "Botev Vratsa", "PFC Akademik Sofia": "Akademik Sofia",
    "PFC Akademik Svishtov": "Akademik Svishtov", "PFC Belasitsa Petrich": "Belasitsa Petrich",
    "PFC Belite orli Pleven": "Belite Orli Pleven", "PFC Beroe Stara Zagora": "Beroe Stara Zagora",
    "PFC Botev Plovdiv": "Botev Plovdiv", "PFC CSKA Sofia": "CSKA Sofia",
    "PFC Chavdar Byala Slatina": "Chavdar Byala Slatina", "PFC Cherno More Varna": "Cherno More Varna",
    "PFC Chernomorets Burgas": "PSFC Chernomorets Burgas", "PFC Dobrudzha Dobrich": "Dobrudzha Dobrich",
    "PFC Haskovo": "Haskovo", "PFC Hebar Pazardzhik": "Hebar Pazardzhik",
    "PFC Kaliakra Kavarna": "Kaliakra Kavarna", "PFC Levski Sofia": "Levski Sofia",
    "PFC Litex Lovech": "Litex Lovech", "PFC Lokomotiv Mezdra": "Lokomotiv Mezdra",
    "PFC Lokomotiv Plovdiv": "Lokomotiv Plovdiv", "PFC Lokomotiv Sofia": "Lokomotiv Sofia",
    "PFC Lokomotiv Stara Zagora": "Lokomotiv Stara Zagora", "PFC Ludogorets Razgrad": "Ludogorets Razgrad",
    "PFC Marek Dupnitsa": "Marek Dupnitsa", "PFC Minyor Pernik": "Minyor Pernik",
    "PFC Montana": "Montana", "PFC Naftex Burgas": "Naftex Burgas",
    "PFC Neftochimic Burgas": "Neftochimic Burgas", "PFC Neftochimic Burgas (2009–2014)": "Neftochimic 1986",
    "PFC Panayot Volov": "Volov Shumen", "PFC Pirin Blagoevgrad": "Pirin 1922 Blagoevgrad",
    "PFC Pirin Gotse Delchev": "Pirin Gotse Delchev", "PFC Rilski Sportist Samokov": "Rilski Sportist Samokov",
    "PFC Rodopa Smolyan": "Rodopa Smolyan", "PFC Septemvri Sofia": "Septemvri Sofia",
    "PFC Shumen 2010": "Volov Shumen", "PFC Slavia Sofia": "Slavia Sofia",
    "PFC Spartak 1918": "Spartak Varna", "PFC Spartak Pleven": "Spartak Pleven",
    "PFC Spartak Plovdiv": "Spartak Plovdiv", "PFC Svetkavitsa": "Svetkavitsa Targovishte",
    "PFC Velbazhd Kyustendil": "Velbazhd Kyustendil", "PFC Vidima-Rakovski Sevlievo": "Vidima-Rakovski Sevlievo",
    "PFK Svetkavitsa 1922": "Svetkavitsa Targovishte", "POFC Botev Vratsa": "Botev Vratsa",
    "PSFC Chernomorets Burgas": "PSFC Chernomorets Burgas", "Panayot Volov Shumen": "Volov Shumen",
    "Petar Parchevich Plovdiv": "Petar Parchevich Plovdiv", "Pobeda 26 Pleven": "Pobeda 26 Pleven",
    "Pobeda Varna": "Pobeda Varna", "Rakovski Ruse": "Dunav Ruse",
    "Republikanets Lom": "Republikanets Lom", "SC Vladislav Varna": "Vladislav Varna",
    "SFC Etar Veliko Tarnovo": "SFC Etar Veliko Tarnovo", "SP 39 Pleven": "Spartak Pleven",
    "SP 45 Plovdiv": "SP 45 Plovdiv", "Shipka Plovdiv": "Shipka Plovdiv",
    "Slava Yambol": "Slava Yambol", "Slavia Burgas": "Slavia Burgas",
    "Slavia Plovdiv": "Lokomotiv Plovdiv", "Sokol Plovdiv": "Sokol Plovdiv",
    "Sokol Shumen": "Sokol Shumen", "Spartak Sofia": "Spartak Sofia",
    "Sportist Sofia": "Sportist Sofia", "Sportist Vidin": "Sportist Vidin",
    "Sportklub Plovdiv": "Lokomotiv Plovdiv", "Sportklub Sofia": "Sportklub Sofia",
    "Stroitel Sofia": "Stroitel Sofia", "Svetoslav Stara Zagora": "Svetoslav Stara Zagora",
    "Ticha Varna": "Ticha Varna", "Torpedo Pleven": "Torpedo Pleven",
    "Trayana Stara Zagora": "Trayana Stara Zagora", "Tsar Krum Byala Slatina": "Tsar Krum Byala Slatina",
    "Urli Harmanli": "Urli Harmanli", "VVS Sofia": "VVS Sofia",
    "Velbazhd Kyustendil": "Velbazhd Kyustendil", "Viktoria 23 Vidin": "Viktoria 23 Vidin",
    "Zavod 12 Sofia": "Zavod 12 Sofia", "ZhSK Skopie": "ZhSK Skopje",
    "ZhSK Stara Zagora": "Lokomotiv Stara Zagora",
}
LINKS["PFC Pirin Blagoevgrad (1931)"] = "Pirin Blagoevgrad"   # (nas matrizes de 2008/09 a 2010/11)

# código do ogol -> chave (preenchido pelos calendários; desde 1999/00)
OGOL: dict[str, str] = {
    "10825": "Akademik Sofia", "209666": "Arda Kardzhali", "1825": "Belasitsa Petrich", "4262": "Beroe Stara Zagora",
    "1827": "Botev Plovdiv", "10830": "Botev Vratsa", "216100": "CSKA 1948", "cska-sofia": "CSKA Sofia",
    "1824": "Cherno More Varna", "31697": "Chernomorets Burgas Sofia", "66576": "Vereya", "10772": "Volov Shumen",
    "13295": "Haskovo", "44229": "Kaliakra Kavarna", "264108": "Krumovgrad", "1040": "Levski Sofia", "1039": "Litex Lovech",
    "13301": "Lokomotiv Mezdra", "1815": "Lokomotiv Plovdiv", "1818": "Lokomotiv Sofia", "ludogorets-razgrad": "Ludogorets Razgrad",
    "36016": "Lyubimets", "13292": "Minyor Pernik", "13326": "Montana", "4263": "Nesebar", "13296": "Pirin Gotse Delchev",
    "109166": "Septemvri Sofia", "1816": "Slavia Sofia", "12927": "Spartak Pleven", "1821": "Spartak Varna",
    "85904": "Vitosha Bistritsa", "12926": "Dobrudzha Dobrich", "10828": "Dunav Ruse", "13338": "Sportist Svoge",
    "255077": "Velbazhd Kyustendil", "13322": "Velbazhd Kyustendil", "13290": "Hebar Pazardzhik",
    "8497": "Lokomotiv Gorna Oryahovitsa", "1817": "Marek Dupnitsa", "1819": "Naftex Burgas", "9513": "Sliven",
    "4264": "Pirin 1922 Blagoevgrad", "5922": "Pirin Blagoevgrad", "7880": "Rilski Sportist Samokov", "1822": "Rodopa Smolyan",
    "27808": "Svetkavitsa Targovishte", "113076": "Tsarsko Selo Sofia", "1820": "Vidima-Rakovski Sevlievo",
    "5838": "Vihren Sandanski",
    # o ogol junta os refundados num código: a regra da temporada (por_temporada) e a família (as tabelas da temporada)
    # separam
    "255075": "Chernomorets Burgas", "1823": "Chernomorets Burgas", "8496": "SFC Etar Veliko Tarnovo",
    "60478": "Neftochimic Burgas",
}

# nome normalizado (o da RSSSF com a cidade: "levski sofia") -> chave, para a RSSSF e o ogol sem código
PADROES: list[tuple[str, str]] = [
    (r"^(cska|cdna|cdnv|cdv|septemvri pri cd\w*|cfka|sredets)\b(?!.*1948)", "CSKA Sofia"),
    (r"^(levski spartak|vitosha|levski)( sofia)?$|^fc vitosha|^psk levski", "Levski Sofia"),
    (r"^trakia|^botev( plovdiv)?$", "Botev Plovdiv"),
    (r"^(zhsk|lokomotiv)( sofia)?$|^zhsk slavia", "Lokomotiv Sofia"),
    (r"^(zhsk )?spartak varna$|^shipchenski sokol", "Spartak Varna"),
    (r"^cherno more|^tv 45|^tvp", "Cherno More Varna"),
    (r"^(litex|lex|lovech|lovetch|osam)( lovech| lovetch)?$", "Litex Lovech"),
    (r"^slavia( 45)?( sofia)?$", "Slavia Sofia"),
    (r"^slavia chengelov", "Lokomotiv Plovdiv"),
    (r"^akademik( sofia)?$", "Akademik Sofia"),
    (r"^(beroe|beroya)( stara zagora)?$", "Beroe Stara Zagora"),
    (r"^etar( veliko tarnovo| tarnovo)?$", "Etar Veliko Tarnovo"),
    (r"^ludogorets", "Ludogorets Razgrad"),
    (r"^nef(to|te)c?h?[ie]mi[ck]|^naftex", "Neftochimic Burgas"),
    (r"^lokomotiv gorna", "Lokomotiv Gorna Oryahovitsa"),
    (r"^vihren", "Vihren Sandanski"),
    (r"^olymp?i[ck]( beroe)?( galata)?$", "Olimpik Galata"),
    (r"^liteks", "Litex Lovech"),
    (r"^(velbazhd|levski kyustendil|fk kyustendil)|kjustendil$|kiustendil$", "Velbazhd Kyustendil"),
    (r"^(ac|as) 23", "AS 23 Sofia"),
    (r"^sportklub( sofia)?$", "Sportklub Sofia"),
    (r"^ticha", "Ticha Varna"),
    (r"^krakra", "Minyor Pernik"),
    (r"^belite orl", "Belite Orli Pleven"),
    (r"^vladislav", "Vladislav Varna"),
]

# os refundados: o ogol junta cada grupo num código; o membro que está nas tabelas da Wikipédia da temporada
FAMILIAS: list[list[str]] = [
    ["Chernomorets Burgas", "PSFC Chernomorets Burgas"],
    ["Pirin Blagoevgrad", "Pirin 1922 Blagoevgrad"],
    ["Etar Veliko Tarnovo", "Etar 1924 Veliko Tarnovo", "SFC Etar Veliko Tarnovo"],
    ["Naftex Burgas", "Neftochimic 1986", "Neftochimic Burgas"],
]


def por_temporada(c: str | None, t: str | None) -> str | None:
    """Os nomes sem o que separa os refundados (Etar, Chernomorets, Neftochimic) pela temporada."""
    if c is None or t is None:
        return c
    a = int(str(t)[:4])
    if c in ("Etar Veliko Tarnovo", "Etar 1924 Veliko Tarnovo", "SFC Etar Veliko Tarnovo"):
        return "Etar Veliko Tarnovo" if a <= 2003 else "Etar 1924 Veliko Tarnovo" if a == 2012 else "SFC Etar Veliko Tarnovo"
    if c in ("Chernomorets Burgas", "PSFC Chernomorets Burgas"):
        return "PSFC Chernomorets Burgas" if a >= 2005 else "Chernomorets Burgas"
    if c in ("Naftex Burgas", "Neftochimic Burgas") and a <= 2008:
        return "Naftex Burgas"
    return c


def _normal(s: str) -> str:
    s = re.sub(r"['’`ʼ.]", "", s or "")
    s = re.sub(r"\s*\((.*?)\)", r" \1", s)   # "Levski (Sofia)" -> "Levski Sofia"
    return re.sub(r"\s+", " ", re.sub(r"[^a-z0-9]", " ", unicodedata.normalize("NFKD", s).encode("ascii", "ignore")
                                       .decode().lower())).strip()


_INDICE = {_normal(k): k for k in CLUBES}
_INDICE.update({_normal(a): c for a, c in LINKS.items() if _normal(a) not in _INDICE})
_PADROES = [(re.compile(p), c) for p, c in PADROES]


def link(alvo: str | None, nome: str | None = None, temporada: str | None = None) -> str | None:
    if not alvo:
        return None
    a = alvo.strip()
    c = LINKS.get(a, a if a in CLUBES else None)
    n = _normal(nome or "")
    ano = int(str(temporada)[:4]) if temporada else None
    if c == "Cherno More Varna" and ano and ano < 1945 and re.match(r"^(vladislav|ticha)", n):
        return "Vladislav Varna" if n.startswith("vladislav") else "Ticha Varna"   # deriva: 1934, 1937, 1943
    if c == "PSFC Chernomorets Burgas" and ano and ano < 2005:
        return "Chernomorets Burgas"   # deriva: 1971/72
    if c in ("Pirin Blagoevgrad", "Pirin 1922 Blagoevgrad") and ano and 2006 <= ano <= 2010:
        return "Pirin 1922 Blagoevgrad"   # deriva: 2007/08 a 2010/11, o mesmo time com três artigos
    return c


def esd(nome: str, temporada: str | None = None) -> str | None:
    n = _normal(nome)
    c = None
    for x in (n, re.sub(r"^(?:fc|pfc|ofc|pofc|sk|psfc|fk)\s+", "", n)):
        c = c or _INDICE.get(x)
        if c is None:   # "sliven sliven", "montana montana": a cidade repetida
            p = x.split()
            if len(p) % 2 == 0 and p[:len(p) // 2] == p[len(p) // 2:]:
                c = _INDICE.get(" ".join(p[:len(p) // 2]))
        if c is None:
            c = next((y for pp, y in _PADROES if pp.search(x)), None)
    return por_temporada(c if c in CLUBES else None, temporada)


def ogol(codigo: str, temporada: str | None = None) -> str | None:
    return por_temporada(OGOL.get(str(codigo)), temporada)


def familia(chave: str) -> list[str]:
    return next((f for f in FAMILIAS if chave in f), [chave])


def exibicao(chave_clube: str) -> str:
    return chave_clube
