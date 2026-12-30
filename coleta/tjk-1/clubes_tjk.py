"""Identidade dos clubes da liga do Tajiquistão (Higher League, Ligai Olii): cada grafia de cada fonte (RSSSF, ogol,
Wikipédia, lista de campeões) aponta para um clube.

Nome de exibição: o nome do clube na grafia inglesa da Wikipédia (Istiqlol, FK Khujand, Ravshan Kulob, Regar-TadAZ),
sem patrocinador e sem o "FK"/"FC" (menos no FK Khujand e no FK Danghara, em que o nome é o da cidade), com a cidade
quando o nome sozinho é genérico ou já existe em outro país ou no banco (Pakhtakor Proletarsk: há o Pakhtakor do
Uzbequistão; Dinamo Dushanbe, CSKA Dushanbe, Lokomotiv Dushanbe, Energetik: há outros em outros países; Zarafshon
Panjakent: há o Zarafshon Navoiy do uzb-1). As grafias mudam de época para época: a RSSSF usa a transliteração russa até
os anos 2000 (Kurgan-Tyube, Khodjent, Kulyab, Ura-Tyube, Pyanjsher), a tajique latina depois (Qurghonteppa, Hujand,
Kulob, Istaravshan) e, de 2020 em diante, letras tajiques (Xujand, Xuçand, Kölob, Kūlob, Duşanbe, Barqcī); o ogol
escreve "Istiklol", "Khosilot Farkhor", "CSKA Pomir". A chave tira os diacríticos, a cidade entre parênteses e o
"FK"/"FC".

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/tjk-1/wikipedia/clubes/, consulta de 23/12/2026), pelas notas das
páginas da RSSSF ("Name changes before or during season", "renamed", "reverted to"), pelo artigo ligado a cada linha das
tabelas da Wikipédia (casado com a tabela da RSSSF pelos números) e pelo código do clube no ogol:
- troca de nome, o mesmo clube:
  - Vakhsh Bokhtar = Vakhsh Kurgan-Tyube = Stroitel Kurgan-Tyube (1993: "Vakhsh Kurgan-Tyube became Stroitel"; 1994:
    "Stroitel Kurgan-Tyube became Vakhsh") = Nuri Vakhsh (1999; a Wikipédia liga a linha ao Vakhsh) = Vahsh
    Qurghonteppa = Khatlon/Xatlon Bokhtar (de 2018 a 2023: o artigo "Vakhsh Bokhtar", "formerly known as Khatlon Bokhtar",
    renomeado FC Khatlon em 6/2/2018; a cidade de Qurghonteppa passou a se chamar Bokhtar em 2018) = Vahsh/Vaxsh Boxtar
    (de 2024 em diante); ≠ "SKA Hatlon Farhor" (2003, de Farkhor);
  - FK Khujand = Khodjent = Hojent (1994) = Mekhnat Hojent (1995: "Hojent became Mekhnat Hojent") = Khojent (1996:
    "Mekhnat Khojent reverted to Khojent") = FC Khudjand = FK Hujand = FC Xujand/FK Xuçand;
  - Regar-TadAZ = Regar Tursunzade (1995: "Regar Tursunzade became Regar-Tadaz Tursunzade");
  - Shodmon Hisor = Shodmon Ghissar = F.Saidov Ghissar (1995: "Shodmon Ghissar became F.Saidov"; 1996: "F.Saidov
    Ghissar reverted to Shodmon Ghissar");
  - Hosilot Farkhor = Khosilot Parkhar (Пархар é o nome russo de Farkhor) = Parkhar (1995: "Khosilot Parkhar became
    Parkhar") = Farkhor Farkhor (1997) = SKA Hatlon Farhor (2003) = Hosilot/Khosilot Farxor: as tabelas da Wikipédia ligam
    todas essas linhas ao artigo "Khosilot Farkhor" (o "Hosilot Farkhor", "a professional football club from Farkhor");
  - Ravshan Kulob = Ravshan Kulyab/Kolob (1992 a 2000) = Ansol Kolob (2002) = Olymp/Olimp-Ansol Kulob (2003 e 2004): o
    artigo "Ravshan Kulob" ("formed in 1965 as FK Ansol Kulob ... renamed FK Olimp-Ansol Kulob in 2003, before changing
    to its current name in 2005"), e as tabelas da Wikipédia de 2002 a 2005 ligam o "Ansol Kulob" ao Ravshan;
    ≠ Ravshan Zafarobod (2022, outro clube, de Zafarobod);
  - Istaravshan = Istravshan Ura-Tyube (1992 a 1999) = Istravshan Uroteppa (2003) = FK Uroteppa (2004: "Istravshan
    Uroteppa renamed FK Uroteppa") = Istaravshan (2012 e 2013): o artigo "FC Istaravshan" dá os nomes em sequência
    ("1992–1995: Istaravshan; 1999: Istaravshan; 2004: Uroteppa; 2009–: Istaravshan"); a volta de 2017 é outro clube
    (refundação, abaixo); ≠ Daleron-Uroteppa (2014 e 2015: "formed of the players who left FK Istaravshan", que "were
    awarded their place in the Tajik League" quando o Istaravshan fechou; vaga transferida, outro clube);
  - Panjsher Balkh = SKA-Panjsher/"SKA Pyanjsher" (1997; nos jogos de 1997, também só "SKA") = Panjsher/Pyanjsher
    Kolkhozabad = Pandzhsher (Dzhaloliddin Balkh) = Panjsher (Balx): Kolkhozabad passou a se chamar Jaloliddin Balkhi
    (Balkh); o artigo "FC Panjshir" ("made their debut in the Tajik League under the name SKA-Panjsher. From 1998 to 2003
    the club used the name Panjsher");
  - Hulbuk Vose = Khulbuk Vose (1993 a 1996) = Ranjbar Vose/Vosse (1997 a 1999): o artigo "FC Hulbuk" ("founded in the
    town of Vose in 1992 ... In 1997, the club changed its name to Randzhbar Vose"); o FC Hulbuk de 2025 é outro clube
    (refundação, abaixo); ≠ Fayzkand Hulbuk (de 2020 a 2023, outro clube);
  - Varzob Dushanbe = BDA Dushanbe (2002 a 2004): o artigo "Varzob Dushanbe" ("Formed in 1996 as Varzob Dushanbe, the
    club changed to their current name [BDA] in 2001"), e as tabelas da Wikipédia de 2002 a 2004 ligam o BDA a ele;
  - Parvoz Bobojon Ghafurov = Aviator Chkalovsk (2003) = Aviator Bobojon Gafurov (2004: "Aviator relocated from Chkalovsk
    to neighboring Bobojon Gafurov early in the season") = Parvoz (de 2005 em diante): o artigo "Parvoz Bobojon Ghafurov"
    ("founded in 2001 as Aviator Chkalovsk ... Aviator moved to Ghafurov, were renamed Parvoz"); a mudança para a cidade
    vizinha foi no meio da temporada, sem venda da vaga;
  - Barkchi Hisor = Energetik Dushanbe (de 2007 a 2014) = Barki Tajik Dushanbe (2015 a 2017) = Barki (Gusar/Hisor, 2018)
    = Barqchi Hisor (de 2024 em diante): o artigo "Barkchi Hisor" ("Prior to the 2015 Tajik Season, Energetik Dushanbe
    were renamed Barqi Tojik Hisor"), e as tabelas da Wikipédia de 2009 e de 2015 a 2018 ligam as linhas aos dois
    artigos, que são o mesmo; a mudança para Hisor (a 20 km de Dushanbe) veio com a troca de nome, sem venda da vaga;
  - CSKA Pamir Dushanbe = SKA Pamir Dushanbe (de 1998 a 2006; nos jogos de 1998, também "Pamir") = CSKA Pomir (2007 a
    2009) = SSKA Pomir/Pamir (2010 e 2011) = KMVA Pomir (2012 a 2019) = KMVA (de 2020 em diante): o artigo "CSKA Pamir
    Dushanbe" ("Sometime in 1997 the club was recreated under aegis of the Ministry of Defense") e as tabelas da Wikipédia;
  - Dinamo Dushanbe = o Dinamo campeão de 1996 ("a completely new club based on the Department of the Interior", RSSSF
    1996) = o Dinamo de 2003, 2006, 2007 e 2008: o artigo "Dynamo Dushanbe" ("In 2007, Dynamo Dushanbe merged with
    Oriyono Dushanbe, keeping their name"; a fusão fica com o nome e a história do Dinamo); ≠ Oriyono Dushanbe (Oriyon,
    2003 e 2006; a RSSSF de 2007 diz "Oriyono Dushanbe were renamed Dinamo Dushanbe", mas em 2006 os dois jogaram a
    liga, e o artigo fala em fusão);
  - Sitora Dushanbe = "Khitora Dushanbe" (1992: a Wikipédia liga a linha ao Sitora; Ситора);
  - Saddam Sarband = Saddam Fayzali (1996) = Saddam-Faizali Sarband (1997) = Saddam Sarband (1998) = Saddam Surband
    Kurgan-Tyube (1999): o mesmo nome, Sarband fica ao lado de Qurghonteppa; a Wikipédia liga as linhas de 1997 a 1999
    ao mesmo artigo ("Saddam-Faizali Sarband");
  - Bofanda Dushanbe = Bofanda (1996) = Pofanda Dushanbe (1997; nos jogos de 1997, "Bofanda");
  - Bokhtar Panj = Bokhtar Pyandzh (1993) = Bokhtar (1996) = Bokhtar Pyanj (1997) = Bakhtiyer Pyanj (1998: a 1ª rodada da
    RSSSF dá "Bokhtar Pyanj" e a tabela "Bakhtiyer Pyanj", o mesmo clube; Pyandzh = Pyanj = Panj);
  - Khuja Karim Gozimalik = Khoja Karimov Gazimalik (1998) = Khuja Karim Gazimalik/Gozimalik (1999 a 2002) = Safarbek
    Karim Gozimalik (2003) = Safarbek Karimov Gozimalik (2004: "Safarbek Karimov is owned by the President of Tajikistan
    Football Federation Huja Karimov"); confirmado em 24/12/2026 pela "История футбольных клубов"
    (lena-dvorkina.narod.ru, Tajik.html, cópia do Archive de 13/08/2016): um clube só, «Сафарбек Каримов» (Гозималик)
    1998-2004, com o nome «Худжа Каримов» de 1998 a 2002 e «Сафарбек Каримов» em 2003 e 2004;
  - Umed Dushanbe = Samar-Umed Dushanbe (2003); confirmado em 24/12/2026 pela Wikipédia em tajique ("Самар-Умед"):
    "Соли 2003 номи худро ба «Самар-Умед» Душанбе иваз кард" (em 2003 trocou o nome para Samar-Umed);
  - Hima Dushanbe = HIMA Dushanbe; Saroykamar Panj = FK Saroy-Kamar; Guardia Dushanbe = Gvardia (Wikipédia 2009);
    Khayr Vahdat = Xayr Vahdat; Kuktosh Rudaki = Köktosh (Rödaki) = Kuktoş (Rudaki); Eskhata Khujand = Esxata Xujand;
    Dushanbe-83 = Duşanbe-83 (2020) = Duşanbe (2021).
- mudança de cidade, o mesmo clube (D-29 a 1, com a cidade de cada época na observação da classificação,
  explicacoes.CIDADE_EPOCA):
  - Saykhun Chkalovsk = Saikhun Khodjent (1992, em Khujand) = Saykhun Chkalovsk (1993 a 1995, na vizinha Chkalovsk):
    decisão do Guilherme de 24/12/2026, pela Wikipédia ru ("Сайхун (футбольный клуб)": "Клуб основан не позднее 1992
    года, в котором представлял Худжанд ... В 1993-1995 годах представлял соседний Чкаловск"; "1992 — «Сайхун»
    (Худжанд). 1993-1995 — «Сайхун» (Чкаловск)") e pela "История футбольных клубов" (Tajik.html), que traz um clube
    só, «Сайхун» (Чкаловск) 1992-1995 ("1992 — по данным rsssf команда представляла Худжанд").
- refundação, outro clube (D-29 a 2; como o Kokand 1912 do uzb-1, D-135 a, e o Pamir Dushanbe, abaixo; decisão do
  Guilherme de 24/12/2026); o clube de hoje se diz o mesmo, e a nota vai na classificação dos dois
  (explicacoes.NOTA_CLUBE):
  - Istaravshan (1992 a 2013) ≠ Istaravshan (2017), de 2019 em diante: a Wikipédia ru ("Истаравшан (футбольный
    клуб)") diz "в конце 2013 года прекратил существование из-за банкротства. Место «Истаравшана» в чемпионате
    Таджикистана было передано землякам из «Далерон-Уротеппа» ... В 2017 году клуб вновь вернулся" (deixou de existir
    por falência, a vaga foi para o Daleron e o clube voltou em 2017); o artigo en: "was folded in 2013, but has since
    reformed";
  - Hulbuk Vose (1993 a 1999) ≠ Hulbuk (2005), o FC Hulbuk de 2025: as Wikipédias en ("FC Hulbuk": "at the end of the
    1999 season, the club was dissolved. It was reactivated in 2005 under its historical name") e tg ("Ҳулбук": "Пас аз
    анҷоми мавсими соли 1999, бошгоҳ барҳам дода шуд ... соли 2005 ... дубора фаъол шуд"; "2000: барҳам хурда буд")
    e o footballfacts do Ranjbar ("Ликвидирован" em 2000).
- separados:
  - Pamir Dushanbe (1992 a 1995, campeão em 1992 e 1995) ≠ CSKA Pamir Dushanbe: a RSSSF de 1996 diz que o Pamir "does not
    exist anymore, all players moved to Uzbekistan", e o artigo do CSKA Pamir diz que o clube "was dissolved" e "was
    recreated" em 1997 pelo Ministério da Defesa (refundação, outro clube pela D-29 a); a lista de campeões da RSSSF conta
    os 2 títulos do "Pomir Dushanbe" à parte; a Wikipédia dá os 2 títulos ao CSKA Pamir. Confirmado separado em
    24/12/2026 pela "История футбольных клубов" (lena-dvorkina.narod.ru, Tajik.html, cópia do Archive de 13/08/2016):
    "1996 — футбольный клуб расформирован, ведущие игроки переехали в Узбекистан; 1998 — футбольный клуб воссоздан при
    спонсорстве Министерства обороны под названием ФК «СКА ПВО Памир»" (dissolvido e recriado: refundação, como o
    Kokand 1912). As Wikipédias em russo e em tajique contam a mesma linha sem a palavra "dissolvido" ("на грани
    распада", à beira do fim), mas sem fonte na seção; os 2 títulos ficam com o Pamir Dushanbe;
  - CSKA Dushanbe (SKA Dushanbe 1995 e 1996, "former D2"; CSKA Dushanbe de 2004 a 2006) ≠ CSKA Pamir Dushanbe: em 2005 e
    2006 os dois jogaram a liga; o artigo "CSKA Dushanbe" diz que ele "was merged into CSKA Pamir Dushanbe" depois de 2006
    (a fusão ficou com a história do CSKA Pamir); as tabelas da Wikipédia ligam o "SKA Dushanbe" de 1995 e 1996 ao CSKA
    Dushanbe;
  - Lokomotiv Dushanbe (1999 e 2000) ≠ Lokomotiv-Pamir (2020): o artigo "FC Lokomotiv-Pamir" diz que o Lokomotiv "were
    revived in early 1999 before again being disbanded at the end of 2000 ... were refounded again in 2008, before
    merging with Pamir in 2017 to become Lokomotiv-Pamir" (refundação e fusão com outro nome: outro clube);
  - Dushanbe-83 ≠ Eskhata Khujand: o artigo do Eskhata diz "formerly known as FC Dushanbe-83", mas em 2021 os dois
    jogaram a liga (a RSSSF tem "Duşanbe (Duşanbe)" e "Esxata (Xuçand)" na mesma tabela);
  - Pakhtakor Proletarsk (1992 a 1996) ≠ Pakhtakor Dushanbe (1994 a 1996) ≠ Pakhtakor Kabadian (1997; nos jogos de 1997,
    só "Pakhtakor"); Farrukh Hisor (2002 e 2003) ≠ Shodmon Hisor, sem fonte que ligue os dois;
  - Daleron-Uroteppa ≠ Istaravshan; Fayzkand Hulbuk ≠ Hulbuk Vose; Ravshan Zafarobod ≠ Ravshan Kulob; Sardor Tursunzoda
    (2026) ≠ Regar-TadAZ; Saroykamar Panj ≠ Bokhtar Panj.
"""
from __future__ import annotations

import re
import unicodedata

DRS = "Distritos de Subordinação Republicana"
# nome de exibição -> (cidade, região, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Anicon Tursunzoda": ("Tursunzoda", DRS, "TJK"),
    "Barkchi Hisor": ("Hisor", DRS, "TJK"),
    "Bofanda Dushanbe": ("Dushanbe", "Dushanbe", "TJK"),
    "Bokhtar Panj": ("Panj", "Khatlon", "TJK"),
    "CSKA Dushanbe": ("Dushanbe", "Dushanbe", "TJK"),
    "CSKA Pamir Dushanbe": ("Dushanbe", "Dushanbe", "TJK"),
    "Chashma Shaartuz": ("Shahrtuz", "Khatlon", "TJK"),
    "Daleron-Uroteppa": ("Istaravshan", "Sughd", "TJK"),
    "Dinamo Dushanbe": ("Dushanbe", "Dushanbe", "TJK"),
    "Dushanbe-83": ("Dushanbe", "Dushanbe", "TJK"),
    "Eskhata Khujand": ("Khujand", "Sughd", "TJK"),
    "FK Danghara": ("Danghara", "Khatlon", "TJK"),
    "FK Khujand": ("Khujand", "Sughd", "TJK"),
    "Farrukh Hisor": ("Hisor", DRS, "TJK"),
    "Fayzkand Hulbuk": ("Hulbuk", "Khatlon", "TJK"),
    "Guardia Dushanbe": ("Dushanbe", "Dushanbe", "TJK"),
    "Hima Dushanbe": ("Dushanbe", "Dushanbe", "TJK"),
    "Hosilot Farkhor": ("Farkhor", "Khatlon", "TJK"),
    "Hulbuk (2005)": ("Vose", "Khatlon", "TJK"),
    "Hulbuk Vose": ("Vose", "Khatlon", "TJK"),
    "Istaravshan": ("Istaravshan", "Sughd", "TJK"),
    "Istaravshan (2017)": ("Istaravshan", "Sughd", "TJK"),
    "Istiqlol": ("Dushanbe", "Dushanbe", "TJK"),
    "Javonon": ("", "", "TJK"),
    "Kand Kanibadam": ("Konibodom", "Sughd", "TJK"),
    "Khayr Vahdat": ("Vahdat", DRS, "TJK"),
    "Khuja Karim Gozimalik": ("Gozimalik", "Khatlon", "TJK"),
    "Kuktosh Rudaki": ("Rudaki", DRS, "TJK"),
    "Lokomotiv Dushanbe": ("Dushanbe", "Dushanbe", "TJK"),
    "Lokomotiv-Pamir": ("Dushanbe", "Dushanbe", "TJK"),
    "Olimi Karimzod Mastchoh": ("Mastchoh", "Sughd", "TJK"),
    "Oriyono Dushanbe": ("Dushanbe", "Dushanbe", "TJK"),
    "Orzu Shahrinav": ("Shahrinav", DRS, "TJK"),
    "Pakhtakor Dushanbe": ("Dushanbe", "Dushanbe", "TJK"),
    "Pakhtakor Kabadian": ("Kabodiyon", "Khatlon", "TJK"),
    "Pakhtakor Proletarsk": ("Proletarsk (Jabbor Rasulov)", "Sughd", "TJK"),
    "Pamir Dushanbe": ("Dushanbe", "Dushanbe", "TJK"),
    "Panjsher Balkh": ("Balkh (Kolkhozabad)", "Khatlon", "TJK"),
    "Parvoz Bobojon Ghafurov": ("Bobojon Ghafurov", "Sughd", "TJK"),
    "Poisk Dushanbe": ("Dushanbe", "Dushanbe", "TJK"),
    "Ravshan Kulob": ("Kulob", "Khatlon", "TJK"),
    "Ravshan Zafarobod": ("Zafarobod", "Sughd", "TJK"),
    "Regar-TadAZ": ("Tursunzoda", DRS, "TJK"),
    "Saddam Sarband": ("Sarband", "Khatlon", "TJK"),
    "Sardor Tursunzoda": ("Tursunzoda", DRS, "TJK"),
    "Saroykamar Panj": ("Panj", "Khatlon", "TJK"),
    "Saykhun Chkalovsk": ("Chkalovsk (Buston)", "Sughd", "TJK"),
    "Shodmon Hisor": ("Hisor", DRS, "TJK"),
    "Shukhrat": ("", "", "TJK"),
    "Sitora Dushanbe": ("Dushanbe", "Dushanbe", "TJK"),
    "Sokhibkor Dushanbe": ("Dushanbe", "Dushanbe", "TJK"),
    "Spitamen Navkat": ("Navkat", "Sughd", "TJK"),
    "TojikTelecom Qurghonteppa": ("Bokhtar (Qurghonteppa)", "Khatlon", "TJK"),
    "Umed Dushanbe": ("Dushanbe", "Dushanbe", "TJK"),
    "Vakhsh Bokhtar": ("Bokhtar (Qurghonteppa)", "Khatlon", "TJK"),
    "Varzob Dushanbe": ("Dushanbe", "Dushanbe", "TJK"),
    "Zarafshon Panjakent": ("Panjakent", "Sughd", "TJK"),
}

# o sufixo da cidade que as fontes põem depois do nome
CID = (r"(?: (?:dushanbe|dusanbe|tursunzade|tursun zade|tursunzoda|kurgan tyube|qorghonteppa|qurghonteppa|boxtar|"
       r"bokhtar|kulyab|kolob|kulob|kolob|khodjent|hujand|xujand|xucand|khujand|ghissar|gissar|hisor|ura tyube|uroteppa|"
       r"istaravshan|istaravsan|vose|vosse|kolkhozabad|kolhozabad|dzhaloliddin balkh|balx|balkh|parkhar|farkhor|farxor|"
       r"farhor|sarband|surband|gazimalik|gozimalik|pyanj|pyandzh|panj|chkalovsk|bobojon gafurov|bobojon ghafurov|"
       r"vahdat|rudaki|rodaki|hulbuk|zafarobod|panjakent|pendjikent|navkat|mastchoh|kanibadam|shaartuz|shakhrinau|"
       r"proletarsk|kabadian|danghara|dangara|hisar|bobojon|balch))*")

# chave normalizada (sem diacrítico, minúscula, sem a cidade entre parênteses e sem "FK"/"FC"; ., -, /, ' viram
# espaço) -> clube; as que dependem da temporada ficam em _pela_temporada
REGRAS: list[tuple[str, str]] = [
    (rf"^(istiqlol|istiklol){CID}$", "Istiqlol"),
    (rf"^regar( tadaz)?{CID}$", "Regar-TadAZ"),
    (rf"^(vakhsh|vahsh|vaxsh|nuri vakhsh|stroitel|khatlon|xatlon){CID}$", "Vakhsh Bokhtar"),
    (rf"^ravshan (zafarobod|zaf){CID}$", "Ravshan Zafarobod"),
    (rf"^(ravshan|ravsan|rabshan|ansol|olymp ansol|olimp ansol)( kol)?{CID}$", "Ravshan Kulob"),
    (rf"^(khujand|khudjand|khodjent|khojent|hojent|mekhnat hojent|hujand|xujand|xucand){CID}$", "FK Khujand"),
    (rf"^(ska pamir|ska pomir|cska pomir|cska pamir|sska pomir|sska pamir|kmva pomir|kmva|csk pomir|cska pomir|"
     rf"zska){CID}$", "CSKA Pamir Dushanbe"),   # "ZSKA Dushanbe": o transfermarkt
    (rf"^cska{CID}$", "CSKA Dushanbe"),
    (rf"^(ska panjsher|ska pyanjsher|ska panjshir|panjsher|pyanjsher|pyanjshar|pandzhsher|panjshir){CID}$", "Panjsher Balkh"),
    (rf"^(khosilot|hosilot|parkhar|farkhor|ska hatlon){CID}$", "Hosilot Farkhor"),
    (rf"^(istravshan|isravshan|istaravshan|istaravsan|uroteppa){CID}$", "Istaravshan"),
    (rf"^daleron( (uroteppa|oroteppa))?{CID}$", "Daleron-Uroteppa"),
    (rf"^(shodmon|f saidov){CID}$", "Shodmon Hisor"),
    (rf"^(farrukh|farruh){CID}$", "Farrukh Hisor"),
    (rf"^(khulbuk|ranjbar|hulbuk){CID}$", "Hulbuk Vose"),
    (rf"^(fayzkand|fajzkand){CID}$", "Fayzkand Hulbuk"),
    (rf"^(varzob|bda){CID}$", "Varzob Dushanbe"),
    (rf"^(aviator|parvoz){CID}$", "Parvoz Bobojon Ghafurov"),
    (rf"^(energetik|barki tajik|barki|barqci|barqchi|barkchi|barki tojik){CID}$", "Barkchi Hisor"),
    (rf"^(dinamo|dynamo){CID}$", "Dinamo Dushanbe"),
    (rf"^(oriyon|oriyono|orieno){CID}$", "Oriyono Dushanbe"),
    (rf"^(sitora|khitora){CID}$", "Sitora Dushanbe"),
    (rf"^sokhibkor{CID}$", "Sokhibkor Dushanbe"),
    (rf"^saikhun{CID}$", "Saykhun Chkalovsk"),   # 1992, em Khujand (decisão de 24/12/2026)
    (rf"^saykhun{CID}$", "Saykhun Chkalovsk"),
    (rf"^pakhtakor proletarsk$", "Pakhtakor Proletarsk"),
    (rf"^pakhtakor dushanbe$", "Pakhtakor Dushanbe"),
    (rf"^pakhtakor kabadian$", "Pakhtakor Kabadian"),
    (rf"^(saddam|saddam fayzali|saddam faizali){CID}$", "Saddam Sarband"),
    (rf"^(bofanda|pofanda){CID}$", "Bofanda Dushanbe"),
    (rf"^(bokhtar|bakhtiyer){CID}$", "Bokhtar Panj"),
    (rf"^(khoja karimov|khuja karimov|khoja karim|khuja karim|safarbek karim|safarbek karimov|safarbek|s karim|"
     rf"saf karimov){CID}$", "Khuja Karim Gozimalik"),
    (rf"^(umed|samar umed){CID}$", "Umed Dushanbe"),
    (rf"^poisk{CID}$", "Poisk Dushanbe"),
    (rf"^anicon{CID}$", "Anicon Tursunzoda"),
    (rf"^(danghara|dangara){CID}$", "FK Danghara"),
    (rf"^hima{CID}$", "Hima Dushanbe"),
    (rf"^(saroykamar|saroy kamar|sarojkamar){CID}$", "Saroykamar Panj"),
    (rf"^(olimi karimzod|olimi karimz|olimi karmiz){CID}$", "Olimi Karimzod Mastchoh"),
    (rf"^(tojiktelecom|tojik telecom|tajik telecom){CID}$", "TojikTelecom Qurghonteppa"),
    (rf"^(guardia|gvardia){CID}$", "Guardia Dushanbe"),
    (rf"^spitamen{CID}$", "Spitamen Navkat"),
    (rf"^(xayr|khayr){CID}$", "Khayr Vahdat"),
    (rf"^zarafshon{CID}$", "Zarafshon Panjakent"),
    (rf"^(kuktosh|koktosh|kuktos){CID}$", "Kuktosh Rudaki"),
    (rf"^(dusanbe 83|dushanbe 83){CID}$", "Dushanbe-83"),
    (rf"^lokomotiv (pomir|pamir){CID}$", "Lokomotiv-Pamir"),
    (rf"^(esxata|eskhata){CID}$", "Eskhata Khujand"),
    (rf"^sardor{CID}$", "Sardor Tursunzoda"),
    (r"^kand kanibadam$", "Kand Kanibadam"),
    (r"^chashma shaartuz$", "Chashma Shaartuz"),
    (r"^orzu shakhrinau$", "Orzu Shahrinav"),
    (r"^shukhrat$", "Shukhrat"),
    (r"^(javonon|dzhavonon)$", "Javonon"),
]


def chave(nome: str) -> str:
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\s*\([^)]*\)?\s*", " ", s)   # a cidade entre parênteses ("Istiqlol (Dushanbe)")
    s = re.sub(r"[.\-/,'`]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"^(fk|fc)\s+", "", s)
    s = re.sub(r"\s+(fk|fc)$", "", s)
    return s


def _pela_temporada(k: str, tp: str | None) -> str | None:
    tp = tp or ""
    if k in ("pamir", "pamir dushanbe", "pomir", "pomir dushanbe"):
        # de 1992 a 1995 o Pamir campeão; em 1998 o SKA Pamir (a 1ª rodada da RSSSF chama de "Pamir Dushanbe")
        return "Pamir Dushanbe" if tp < "1997" or not tp else "CSKA Pamir Dushanbe"
    if k in ("ska", "ska dushanbe"):
        # 1995 e 1996: o SKA Dushanbe (o CSKA Dushanbe); 1997: o SKA-Panjsher
        return "Panjsher Balkh" if tp == "1997" else "CSKA Dushanbe"
    if k == "cska":   # o CSKA Dushanbe até 2006; depois, o CSKA Pamir (a Wikipédia de 2014 e 2015 chama de "CSKA")
        return "CSKA Dushanbe" if tp <= "2006" else "CSKA Pamir Dushanbe"
    if k == "pakhtakor":
        return "Pakhtakor Kabadian" if tp == "1997" else None
    if k in ("lokomotiv", "lokomotiv dushanbe", "lokomotive dushanbe"):
        return "Lokomotiv-Pamir" if tp >= "2008" else "Lokomotiv Dushanbe"
    # 2021: o Dushanbe-83 sem o "83" (e "FС Dushanbe", com o С cirílico, no transfermarkt)
    if k in ("dusanbe", "dushanbe", "f dushanbe"):
        return "Dushanbe-83"
    return None


# refundação (decisão do Guilherme de 24/12/2026): clube de antes -> (1º ano do refundado, refundado)
REFUNDADO = {"Istaravshan": (2017, "Istaravshan (2017)"), "Hulbuk Vose": (2005, "Hulbuk (2005)")}


def clube(nome: str, tp: str | None = None) -> str | None:
    """Nome de exibição da grafia `nome` na temporada `tp`."""
    k = chave(nome)
    c = _pela_temporada(k, tp)
    if c:
        return c
    for rx, c in REGRAS:
        if re.search(rx, k):
            ano = int(tp[:4]) if tp and tp[:4].isdigit() else 0
            if c in REFUNDADO and ano >= REFUNDADO[c][0]:
                return REFUNDADO[c][1]
            return c
    return None
