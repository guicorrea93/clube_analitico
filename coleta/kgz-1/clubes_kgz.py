"""Identidade dos clubes da liga do Quirguistão (Top Liga / Premier League / Jogorku Liga): cada grafia de cada fonte
(RSSSF, ogol, Wikipédia, lista de campeões) aponta para um clube.

Nome de exibição: o nome do clube na grafia inglesa da Wikipédia (Dordoi, Alay, Abdysh-Ata, Neftchi), sem o "FC"/"FK"
(menos quando o nome é o da cidade: FC Jalal-Abad, FC Talas, FC Uzgen, FC Nookat, FC Toktogul), com a cidade quando o
nome sozinho é genérico ou já existe em outro país (Neftchi Kochkor-Ata: há o Neftchi Fergana do uzb-1; Energetik
Kara-Kul; Lokomotiv Jalal-Abad; Metallurg Kadamjay; Rotor Bishkek; Dinamo Bishkek; Asia Talas: há o Asia Euro United).
As grafias mudam de fonte para fonte: a RSSSF usa a transliteração russa até 2021 (Abdysh-Ata, Zhashtyk, Dordoy,
Kadamjay/Kadanjay) e o quirguiz em letras latinas de 2022 em diante (Abdış-Ata, Bişkek, Oş, Neftçi, KırgızAltın, Özgön);
as páginas abreviam os nomes nas rodadas ("Dinamo A-B", "Dinamo J-A", "Din-Man-SKIF", "Jashtyk AA"). A chave tira os
diacríticos (o "ı" vira "i"), a cidade entre parênteses e o "FC"/"FK".

Identidade (regra D-29 a: troca de nome na mesma cidade é o mesmo clube; a compra ou a transferência da vaga e a
refundação geram outro clube; a fusão só continua um clube quando o novo fica com a história dele). Do agente, pelos
artigos dos clubes na Wikipédia em inglês (data/coleta/kgz-1/wikipedia/clubes/, consulta de 23/12/2026: o "Name
history" de cada um e a contagem de temporadas na 1ª divisão do artigo da liga), pelas notas de troca de nome das
páginas da RSSSF ("Name changes before or during season", "renamed", "merged into") e pela contagem de títulos da
lista de campeões da RSSSF (kyrgchamp.html: "Dordoy Bishkek [includes Dordoy-Dinamo Naryn]", "Alga Bishkek [includes
SKA-PVO Bishkek]", "CAG-Dinamo Bishkek [includes Dinamo, CAG-Dinamo-MVD]", "Alga-RIIF Bishkek [split of Alga Bishkek;
rejoined in 1994]"):
- troca de nome, o mesmo clube:
  - Alga Bishkek = Alga-RIIF (1993, o time principal) = Alga-PVO (1996 e 1997) = SKA-PVO (1998 a 2003) = SKA-Shoro
    (2004) = Shoro-SKA (2005): o artigo "FC Alga Bishkek" (fundado em 1947 como Zenit Frunze) e a RSSSF ("includes
    SKA-PVO"); o Aviator-AAL de 2007 ("reformed as FC Aviator AAL") teve os jogos anulados e não entra. O Alga-RIIF de
    1993 é o Alga (decisão do Guilherme de 24/12/2026): a "История футбольных клубов" (lena-dvorkina.narod.ru,
    Kyrgyz.html, cópia do Archive de 2016) põe o título de 1993 na linha do clube de 1947 ("1993 Высшая лига (17) 1
    «Алга-РИИФ»") e diz "1994 — команды «Алга-РИИФ» и «Алга» вновь объединились"; a Wikipédia ru: "первая команда в
    том году называлась «Алга»-РИИФ"; o "Alga Bishkek" 5º de 1993 era o segundo time (o Alga (1993), abaixo). A volta
    de 2010 é outro clube (refundação, abaixo);
  - Dordoi Bishkek = Dordoy-Zhashtyk-SKIF (1998, jogos anulados) = Dordoy/Dordoi Naryn (1999 a 2003) = Dordoy-Dinamo
    Naryn (2004 a 2010; mandava os jogos em Bishkek) = Dordoy (Bishkek), de 2011 em diante (o artigo "FC Dordoi Bishkek":
    "1997: Founded as FC Dordoi Naryn ... 2004: Renamed FC Dordoi-Dynamo Naryn"; a RSSSF: 13 títulos);
  - Dinamo Bishkek = Dinamo-Oil (1996) = CAG-Dinamo-MVD (1998: "Dinamo Bishkek TO CAG-Dinamo-MVD") = CAG-Dinamo (1999)
    = Erkin Farm (2001) = Dinamo/Erkin Farm (2002) = Dinamo-Polyot (2003, com o Polyot) = Dinamo MVD (2012): o artigo
    "FC Dinamo MVD Bishkek" tem a linha toda e a Wikipédia conta 10 temporadas (1995 a 2003 e 2012); a RSSSF dá ao
    Erkin Farm a nota "actually, a completely new team was created" (o elenco novo; o clube, o mesmo). Confirmado em
    24/12/2026 pela "История футбольных клубов" (lena-dvorkina.narod.ru, Kyrgyz.html, cópia do Archive de 2016): o
    clube «Динамо-Полет» (Бишкек) 1995-2003 tem os nomes Dinamo, Dinamo-Oil, CAG-Dinamo-MVD, «Эркин Фарм» (2001) e
    Dinamo-Polet, e os títulos de 1997 a 1999 (a mesma fonte põe o «Динамо МВД» de 2012 num bloco à parte);
  - Alay Osh = Alai Osh (1992 a 1995) = Alay (de 2003 em diante): o artigo "FC Alay" (fundado em 1960) e a contagem de
    28 temporadas da Wikipédia (sem as do Dinamo-Alay, que ela conta para o Dinamo-UVD);
  - Dinamo-UVD Osh = Dinamo Osh (1995) = Dinamo-Alay Osh (1996 a 2001, a fusão com o Alai Osh, que fica com a história
    do Dinamo: o artigo "FC Dinamo-UVD Osh", "1993: Founded as FC Dinamo Osh. 1996: Merged with Alay Osh") = Dinamo UVD
    (2002 e 2003); a RSSSF de 1994 diz "Alay-Osh-Pirim renamed into Dinamo Osh", mas o Dinamo Osh é outro clube:
    confirmado em 24/12/2026 pela "История футбольных клубов" (lena-dvorkina.narod.ru, Kyrgyz.html, cópia do Archive de
    2016), que dá ao «Динамо-УВД» (Ош) jogos no campeonato desde 1993 e põe o «Алай-Ошпирим» (Гульча) de 1994 na linha
    do Alai Gulcha, que volta a se chamar «Алай» (Гульча) em 1995 (o mesmo ano do Dinamo Osh na 1ª divisão);
  - SKA-Alay Osh = Alai Gulcha (1992) = Alai Gulchu (1993) = Alai-Oshpirim Gulcha (1994) = Alai Gulcha (1995) = Alay
    Gul'cha (1996 e 1997) = SKA-Alay (1998): o artigo "FC SKA-Alay Osh";
  - Kyrgyzaltyn = KVT Khimik Kara-Balta (1992 a 1996) = KVT Dinamo (1997 a 2000) = Bakay (2001) = Jayil Baatyr (2003 a
    2005) = Khimik (2010) = Kara-Balta (2012, 2016 a 2023) = Kyrgyzaltyn (2024: "Kyrgyzaltyn Kara-Balta"; 2025 e 2026:
    "KırgızAltın"): o "Name history" do artigo "FC Kyrgyzaltyn";
  - FC Jalal-Abad = Kokart Dzhalalabad (1992 a 1995) = Jalal-Abad ("Kogart-Petrofak", 1996) = Dinamo Jalal-Abad (1997 e
    1999) = Jalal-Abad (1998) = Dinamo KPK Jalal-Abad (2000 e 2001; "Dinamo UVD" nas rodadas de 2000) = FK Jalal-Abad
    (2002) = Doma Ata (2003) = Kambar-Ata (2009): o artigo "FC Dzhalal-Abad" (fundado em 1969 como Stroitel);
  - Shakhtyor Kyzyl-Kiya = Semetei/Semetey Kyzyl-Kiya (1992 a 2000; Semetey-Dinamo em 1997) = FK Kyzyl-Kyya (2002) =
    Shakhtyor (2006): o artigo "FC Shakhtyor Kyzyl-Kiya";
  - Rotor Bishkek = Selmashevets Bishkek (1992 e 1993; "Selmashevets Bishkek and Instrumentalschik Bishkek merged into
    Rotor Bishkek", 1994: o artigo "FC Rotor Bishkek" continua o Selmashevets);
  - RUOR-Guardia Bishkek = AiK Issyk-Ata/AiK Bishkek (1995 a 1997) = National Guard-AiK / National Guard (1998) = SKNG
    Guardia (1999 e 2000) = RUOR Guardia / Guardia RUOR (2002 a 2005): o artigo "FC RUOR-Guardia Bishkek";
  - Orto-Nur Sokuluk = SKA Dostuk Sokuluk (1992 e 1993) = Dinamo Sokuluk (1998) = Orto Nur (2003);
  - Ak-Maral Tokmak = Spartak Tokmak (1992 e 1993; "Spartak Tokmak became Ak-Maral Tokmak");
  - Kant-Oil Kant = Han-Tengri Kant (1993; "Han-Tengri Kant became Kant-Oil Kant"; "Kant-Oli" é erro de digitação de
    1995);
  - Dinamo-Manas-SKIF Bishkek = Shumkar-SKIF (1993 e 1994) = Shumkar (1995) = Shumkar-Dastan (1996) = Dinamo-Manas-SKIF
    (2000);
  - Zhashtyk-Ak-Altyn Kara-Suu = Ak-Altyn Kara-Suu (1994 e 1995) = Zhashtyk-Ak-Altyn / Jashtyk Ak Altyn / Jashtik-Ak-
    Altin (de 1998 em diante): o artigo do clube ("1993: Founded as FC Aka-Atyn Kara-Suu ... 1998: Renamed FC Zhashtyk-
    Ak-Altyn Kara-Suu after merger with FC Zhashtyk Osh"; a fusão fica com a história do Ak-Altyn); o Zhashtyk Osh de 1997
    fica à parte;
  - Neftchi Kochkor-Ata = Neftchi-KRS (1998) = Neftchi KPK (2003);
  - FC Talas = Manas-Dinamo Talas (2000 a 2002) = Manas Ordo Talas (2003): o artigo "FC Talas"; o Namys-APK Talas de
    1992 é outro clube (o mesmo artigo manda ver "FC Namys-APK Talas");
  - Issyk-Kul Karakol = Ysyk-Kol Karakol (1993) = Issyk-Kul (2000) = Kol Tor (2003) = Isik-Köl (2011);
  - FC Uzgen = Kara-Shoro Ozgon (2002 e 2003) = Dostuk Özgön (2006) = FC Özgön (2025 e 2026): o artigo "FC Uzgen";
  - Sher Bishkek = Sher-Ak-Dan (2006); Abdysh-Ata-99 = Abdish-Ata-FShM (2007) = Abdish-Ata-91 (2008), o 2º time do
    Abdysh-Ata; Polyot Bishkek = Sverdlovsky ROVD SK (1998); Dordoi-Plaza = Plaza (2009; confirmado em 24/12/2026 pela
    Wikipédia em russo, "Дордой-Плаза": "2007-2008 — Дордой-Плаза. 2009 — Плаза", "в 2009 году клуб был переименован в
    «Плазу»"); Ak-Bula Aravan =
    Druzhba (2002: "Druzhba renamed Ak Bula Aravan during the season");
  - Kaganat = Akademija Osh (2018) = Akademija-Lider (2019): o artigo "FC Kaganat" ("founded in 2018 ... Akademija Osh
    was split into two clubs, FC Kaganat and FC Lider"); o Lider-Çempion de 2020 fica à parte;
  - KG United = FC-96 (2013, a seleção sub-17 de 1996) = Manas (de maio de 2013 a 2014, "representing Talas region"):
    o artigo "KG United"; FC-95 = Issyk-Kol (de maio de 2013: "FC-95 were renamed Issyk-Kol (representing Issyk-Kol
    region)"), a seleção de base de 1995, que não é o Issyk-Kul Karakol.
- refundação, outro clube (D-29 a 2; como o Kokand 1912 do uzb-1, D-135 a; decisão do Guilherme de 24/12/2026); o clube
  de depois se diz o mesmo, e a nota vai na classificação dos dois (explicacoes.NOTA_CLUBE):
  - Alga Bishkek (1992 a 2005) ≠ Alga (2010), de 2010 em diante: o clube foi dissolvido em 2006 e recriado em 2010 ("История
    футбольных клубов": "2006 — ... футбольный клуб был расформирован ... 2010 — футбольный клуб воссоздан"; Wikipédia
    ru: "После сезона 2005 года он прекратил существование ... В начале 2010 года клуб был возрождён под старым
    названием «Алга»"; en: "folded ... In 2010 the club was again reformed");
  - Ala-Too Naryn (1992) ≠ Ala-Too (2012), de 2012 a 2016: "disbanding at the end of the season ... revived in 2012 as a
    farm club to Dordoi Bishkek" (Wikipédia en) e "был расформирован ... В 2012 году «Ала-Тоо» снова был возрождён, на
    этот раз фактически как фарм-клуб «Дордоя»" (Wikipédia ru); o ogol chama o time de 2012 e 2013 de "FK Plaza".
- separados:
  - Alga (1993) ≠ Alga Bishkek: o segundo time do Alga em 1993, 5º ("Alga Bishkek split into Alga and Alga-RIIF"; a
    "История футбольных клубов" o põe num bloco à parte, «Алга» (1993), "создана в результате разделения команды
    «Алга»"; decisão do Guilherme de 24/12/2026);
  - Metallurg Kadamjay (1996) ≠ Semetey ("Metallurg ... is completely new club, but ... 90% of its players are former
    players of Semetey");
  - Lokomotiv Jalal-Abad (2007, fundado em 2007) ≠ FC Jalal-Abad; Zhashtyk Osh (1997) ≠ Zhashtyk-Ak-Altyn;
  - OshMU (OşMU-Aldiyer Kurşab, 2023 e 2024; OşMU (Oş), 2025 e 2026) ≠ Aldiyer Kurshab (1998, 2014 e 2016): a Universidade
    Estadual de Osh comprou o Aldiyer em 2022 e o levou para Osh (o artigo "FC OshSU-Aldier": fundado em 2022);
  - Shoro Bishkek (2003 e 2004; "merged to SKA-Shoro Bishkek in summer 2004") ≠ Alga; Muras-Sport (2006, o 2º time do
    Dordoy-Dinamo) ≠ Dordoi; Kant-77 (2007 a 2009) ≠ Kant-Oil; Bars (fundado em 2024, Karakol) ≠ Issyk-Kul; Muras United
    (2023), Talant (2020), Nur-Batken, Ilbirs (2018), AsiaGoal, Bishkek City, Asia Talas, FC Toktogul: clubes novos.
- seleções de base: Kyrgyzstan U-21 (2004 e 2005), Kyrgyzstan U-17 (2006), FC-95 (2012 e 2013) e KG United (2013 a 2015).
"""
from __future__ import annotations

import re
import unicodedata

# nome de exibição -> (cidade, região, país)
CLUBES: dict[str, tuple[str, str, str]] = {
    "Abdysh-Ata Kant": ("Kant", "Chuy", "KGZ"),
    "Abdysh-Ata-99": ("Kant", "Chuy", "KGZ"),
    "Ak-Bula Aravan": ("Aravan", "Osh", "KGZ"),
    "Ak-Bura Osh": ("Osh", "Osh", "KGZ"),
    "Ak-Maral Tokmak": ("Tokmok", "Chuy", "KGZ"),
    "Ak-Zhol Aravan": ("Aravan", "Osh", "KGZ"),
    "Al Fagir Aravan": ("Aravan", "Osh", "KGZ"),
    "Ala-Too (2012)": ("Naryn", "Naryn", "KGZ"),
    "Ala-Too Naryn": ("Naryn", "Naryn", "KGZ"),
    "Alay Osh": ("Osh", "Osh", "KGZ"),
    "Aldiyer Kurshab": ("Kurshab", "Osh", "KGZ"),
    "Alga (1993)": ("Bishkek", "Bishkek", "KGZ"),
    "Alga (2010)": ("Bishkek", "Bishkek", "KGZ"),
    "Alga Bishkek": ("Bishkek", "Bishkek", "KGZ"),
    "Asia Talas": ("Talas", "Talas", "KGZ"),
    "AsiaGoal": ("Bishkek", "Bishkek", "KGZ"),
    "Ata-Spor": ("Sokuluk", "Chuy", "KGZ"),
    "Bars Issyk-Kul": ("Karakol", "Issyk-Kul", "KGZ"),
    "Bazar-Korgon-Babur": ("Bazar-Korgon", "Jalal-Abad", "KGZ"),
    "Bishkek City": ("Bishkek", "Bishkek", "KGZ"),
    "Dinamo Ala-Buka": ("Ala-Buka", "Jalal-Abad", "KGZ"),
    "Dinamo Alamedin": ("Alamedin", "Chuy", "KGZ"),
    "Dinamo Aravan": ("Aravan", "Osh", "KGZ"),
    "Dinamo Bishkek": ("Bishkek", "Bishkek", "KGZ"),
    "Dinamo Kant": ("Kant", "Chuy", "KGZ"),
    "Dinamo-Manas-SKIF Bishkek": ("Bishkek", "Bishkek", "KGZ"),
    "Dinamo-UVD Osh": ("Osh", "Osh", "KGZ"),
    "Dordoi Bishkek": ("Bishkek", "Bishkek", "KGZ"),
    "Dordoi-Plaza": ("Bishkek", "Bishkek", "KGZ"),
    "Ekolog Bishkek": ("Bishkek", "Bishkek", "KGZ"),
    "Energetik Kara-Kul": ("Kara-Kul", "Jalal-Abad", "KGZ"),
    "FC Jalal-Abad": ("Jalal-Abad", "Jalal-Abad", "KGZ"),
    "FC Nookat": ("Nookat", "Osh", "KGZ"),
    "FC Talas": ("Talas", "Talas", "KGZ"),
    "FC Toktogul": ("Toktogul", "Jalal-Abad", "KGZ"),
    "FC Uzgen": ("Uzgen", "Osh", "KGZ"),
    "FC-95": ("Bishkek", "Bishkek", "KGZ"),
    "Ilbirs": ("Bishkek", "Bishkek", "KGZ"),
    "Instrumentalshchik Bishkek": ("Bishkek", "Bishkek", "KGZ"),
    "Issyk-Kul Karakol": ("Karakol", "Issyk-Kul", "KGZ"),
    "KG United": ("Bishkek", "Bishkek", "KGZ"),
    "Kaganat": ("Osh", "Osh", "KGZ"),
    "Kant-77": ("Kant", "Chuy", "KGZ"),
    "Kant-Oil Kant": ("Kant", "Chuy", "KGZ"),
    "Kelechek Osh": ("Osh", "Osh", "KGZ"),
    "Khimik Suzak": ("Suzak", "Jalal-Abad", "KGZ"),
    "Kyrgyzaltyn": ("Kara-Balta", "Chuy", "KGZ"),
    "Kyrgyzstan U-17": ("Bishkek", "Bishkek", "KGZ"),
    "Kyrgyzstan U-21": ("Bishkek", "Bishkek", "KGZ"),
    "Lider-Chempion": ("Issyk-Kul", "Issyk-Kul", "KGZ"),
    "Lokomotiv Jalal-Abad": ("Jalal-Abad", "Jalal-Abad", "KGZ"),
    "Maksat Belovodskoye": ("Belovodskoye", "Chuy", "KGZ"),
    "Metallurg Kadamjay": ("Kadamjay", "Batken", "KGZ"),
    "Muras United": ("Manas", "Jalal-Abad", "KGZ"),
    "Muras-Sport": ("Bishkek", "Bishkek", "KGZ"),
    "Namys-APK Talas": ("Talas", "Talas", "KGZ"),
    "Neftchi Kochkor-Ata": ("Kochkor-Ata", "Jalal-Abad", "KGZ"),
    "Nur-Batken": ("Batken", "Batken", "KGZ"),
    "Olimpia-85 Bishkek": ("Bishkek", "Bishkek", "KGZ"),
    "Orto-Nur Sokuluk": ("Sokuluk", "Chuy", "KGZ"),
    "OshMU": ("Osh", "Osh", "KGZ"),
    "Polyot Bishkek": ("Bishkek", "Bishkek", "KGZ"),
    "RUOR-Guardia Bishkek": ("Bishkek", "Bishkek", "KGZ"),
    "Rotor Bishkek": ("Bishkek", "Bishkek", "KGZ"),
    "SKA-Alay Osh": ("Gulcha", "Osh", "KGZ"),
    "Shakhtyor Kyzyl-Kiya": ("Kyzyl-Kiya", "Batken", "KGZ"),
    "Shakhtyor Tash-Kumyr": ("Tash-Kumyr", "Jalal-Abad", "KGZ"),
    "Sher Bishkek": ("Bishkek", "Bishkek", "KGZ"),
    "Shoro Bishkek": ("Bishkek", "Bishkek", "KGZ"),
    "Svetotekhnika Mailuu-Suu": ("Mailuu-Suu", "Jalal-Abad", "KGZ"),
    "Talant": ("Besh-Kungoy", "Chuy", "KGZ"),
    "Uchkun Kara-Suu": ("Kara-Suu", "Osh", "KGZ"),
    "Zhashtyk Osh": ("Osh", "Osh", "KGZ"),
    "Zhashtyk-Ak-Altyn Kara-Suu": ("Kara-Suu", "Osh", "KGZ"),
}

CID = r"(?: (?:bishkek|biskek|osh|os|kant|kara balta|karabalta|naryn|narin|karakol|talas|jalal abad|jalalabad|" \
      r"dzhalalabad|dzhalal abad|kara suu|karasuu|kara su|kochkor ata|kochkorata|kockor ata|sokuluk|tokmak|tokmok|" \
      r"kyzyl kiya|kizil kiya|kyzyl kyya|kurshab|kursab|manas|aravan|ozgon|uzgen|besh kungoy|bes kungoy|" \
      r"batken|toktogul|kadamjay|kadanjay))?"

# chave normalizada (sem diacrítico, minúscula, sem a cidade entre parênteses e sem "FC"/"FK"; ., -, /, ' viram
# espaço) -> clube; as que dependem da temporada ficam em _pela_temporada
REGRAS: list[tuple[str, str]] = [
    (rf"^(alga|alga pvo|ska pvo|ska shoro|shoro ska|aviator aal){CID}$", "Alga Bishkek"),
    (rf"^alga riif{CID}$", "Alga Bishkek"),   # o time principal de 1993 (decisão de 24/12/2026)
    (rf"^(dordoy|dordoi|dordoy din|dordoy dinamo|dordoi dinamo|dordoi dynamo|dordoy zhashtyk skif){CID}$", "Dordoi Bishkek"),
    (rf"^(dinamo|dinamo b|dinamo oil|cag dinamo mvd|cag dinamo|erkin farm|dinamo ef|dinamo erkin farm|dinamo polyot|"
     rf"dinamo mvd|dynamo oil)( bishkek)?$", "Dinamo Bishkek"),
    (rf"^(alai|alay){CID}$", "Alay Osh"),
    (rf"^(dinamo osh|dinamo alay|dynamo alai|dinamo alai|dinamo uvd){CID}$", "Dinamo-UVD Osh"),
    (rf"^(alai gulcha|alai gulchu|alai oshpirim gulcha|alay gul cha|alay gulcha|ska alay)( osh| gulcha)?$", "SKA-Alay Osh"),
    (rf"^(kvt khimik|kvt dinamo|bakay|jayil baatyr|khimik|kara balta|kyrgyzaltyn|kirgizaltin){CID}$", "Kyrgyzaltyn"),
    (rf"^(kokart|kogart petrofak|jalal abad|dinamo ja|dinamo j a|dinamo jalal abad|dinamo kpk|dinamo kpk jalal abad|"
     rf"doma ata|kambar ata|dzhalal abad){CID}$", "FC Jalal-Abad"),
    (rf"^(semetei|semetey|semetey dinamo|kyzyl kyya|shakhtyor kizil kiya|shakhtyor kyzyl kiya|shakhtyor){CID}$",
     "Shakhtyor Kyzyl-Kiya"),
    (rf"^(selmashevets|rotor){CID}$", "Rotor Bishkek"),
    (rf"^(instrumentalschik|instrumentalshchik){CID}$", "Instrumentalshchik Bishkek"),
    (rf"^(aik|aik issyk ata|national guard aik|national guard|skng guardia|guardia|ruor guardia|guardia ruor|ruor){CID}$",
     "RUOR-Guardia Bishkek"),
    (rf"^(ska dostuk|dinamo s|dinamo sokuluk|orto nur){CID}$", "Orto-Nur Sokuluk"),
    (rf"^(spartak|ak maral){CID}$", "Ak-Maral Tokmak"),
    (rf"^(han tengri|kant oil|kant oli){CID}$", "Kant-Oil Kant"),
    (rf"^(shumkar skif|shumkar|shumkar dastan|dinamo manas skif|din man skif){CID}$", "Dinamo-Manas-SKIF Bishkek"),
    (rf"^zhashtyk osh$", "Zhashtyk Osh"),
    (rf"^(ak altyn|aka atyn|zhashtyk ak altyn|zhashtyk aa|jashtyk ak altyn|jashtyk aa|jashtyk|jashtik ak altin|"
     rf"jashtik ak al|jashtik|zhashtyk|zhashtik ak altin){CID}$", "Zhashtyk-Ak-Altyn Kara-Suu"),
    (rf"^(neftchi|neftci|neftchi krs|neftchi kpk){CID}$", "Neftchi Kochkor-Ata"),
    (rf"^(manas dinamo|manas ordo){CID}$", "FC Talas"),
    (rf"^namys apk{CID}$", "Namys-APK Talas"),
    (rf"^(ysyk kol|issyk kul|kol tor|isik kol){CID}$", "Issyk-Kul Karakol"),
    (rf"^(kara shoro|dostuk|ozgon|uzgen){CID}$", "FC Uzgen"),
    (rf"^(sher|sher ak dan){CID}$", "Sher Bishkek"),
    (rf"^(abdysh ata|abdish ata|abdush ata|abdis ata){CID}$", "Abdysh-Ata Kant"),
    (rf"^(abdish ata fshm|abdish ata fhsm|abdish ata 91){CID}$", "Abdysh-Ata-99"),
    (rf"^(polyot|sverdlovsky rovd sk){CID}$", "Polyot Bishkek"),
    (rf"^(dordoy plaza|dordoi plaza|plaza){CID}$", "Dordoi-Plaza"),
    (rf"^(ak bula|druzhba){CID}$", "Ak-Bula Aravan"),
    (rf"^(akademija|akademija osh|akademija lider|kaganat){CID}$", "Kaganat"),
    (rf"^(lider cempion|lider chempion)( ysyq kol| issyk kul)?$", "Lider-Chempion"),
    (rf"^(96|kg united){CID}$", "KG United"),
    (rf"^95{CID}$", "FC-95"),
    (rf"^ala too{CID}$", "Ala-Too Naryn"),
    (rf"^metallurg{CID}$", "Metallurg Kadamjay"),
    (rf"^lokomotiv{CID}$", "Lokomotiv Jalal-Abad"),
    (rf"^shakhtyor (tash|task) (kumyr|kimyr|komur){CID}$", "Shakhtyor Tash-Kumyr"),
    (rf"^maksat{CID}( belovodskoye)?$", "Maksat Belovodskoye"),
    (rf"^uchkun{CID}$", "Uchkun Kara-Suu"),
    (rf"^khimik suzak$", "Khimik Suzak"),
    (rf"^(energetik)( kara kul)?$", "Energetik Kara-Kul"),
    (rf"^(dinamo a b|dinamo ala buka|ala buka){CID}$", "Dinamo Ala-Buka"),
    (rf"^(dinamo a|dinamo alamedin){CID}$", "Dinamo Alamedin"),
    (rf"^(dinamo k|dinamo kant){CID}$", "Dinamo Kant"),
    (rf"^(dinamo ar|dinamo aravan){CID}$", "Dinamo Aravan"),
    (rf"^nookat{CID}$", "FC Nookat"),
    (rf"^(aldiyer|aldier){CID}$", "Aldiyer Kurshab"),
    (rf"^(osmu|osmu aldiyer|oshmu|oshmu aldier|oshsu aldier|osh su aldier|oshsu){CID}( kursab| kurshab)?$", "OshMU"),
    (rf"^(svetotekhnika)( mayli say)?$", "Svetotekhnika Mailuu-Suu"),
    (rf"^bazar korgon babur$", "Bazar-Korgon-Babur"),
    (rf"^ekolog{CID}$", "Ekolog Bishkek"),
    (rf"^(olimpia|olimpia 85){CID}$", "Olimpia-85 Bishkek"),
    (rf"^shoro{CID}$", "Shoro Bishkek"),
    (rf"^kelechek{CID}$", "Kelechek Osh"),
    (rf"^(team kyrgyzstan u 21|kyrgyzstan|kyrgyzstan u 21|kyrgyzstan u21)$", "Kyrgyzstan U-21"),
    (rf"^(team kyrgyzstan u 17|kyrgyz u 17|kyrgyzstan u 17)$", "Kyrgyzstan U-17"),
    (rf"^al fagir{CID}$", "Al Fagir Aravan"),
    (rf"^(ak zhol|ak jol){CID}$", "Ak-Zhol Aravan"),
    (rf"^ak bura{CID}$", "Ak-Bura Osh"),
    (rf"^muras sport{CID}$", "Muras-Sport"),
    (rf"^(kant 77|kant77){CID}$", "Kant-77"),
    (r"^kant$", "Kant-77"),
    (rf"^(ata spor|ataspor){CID}$", "Ata-Spor"),
    (rf"^ilbirs{CID}$", "Ilbirs"),
    (rf"^talant{CID}$", "Talant"),
    (rf"^(nur|nur batken){CID}$", "Nur-Batken"),
    (rf"^muras united{CID}$", "Muras United"),
    (rf"^(asiagoal|asia goal){CID}$", "AsiaGoal"),
    (rf"^(bars|bars issyk kul|bars karakol){CID}$", "Bars Issyk-Kul"),
    (rf"^bishkek city$", "Bishkek City"),
    (rf"^(asia|asia talas){CID}$", "Asia Talas"),
    (rf"^toktogul$", "FC Toktogul"),
]


def chave(nome: str) -> str:
    s = nome.replace("ı", "i").replace("İ", "I")
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().lower().strip()
    s = re.sub(r"\s*\([^)]*\)\s*", " ", s)   # a cidade entre parênteses ("Dordoy (Bishkek)")
    s = re.sub(r"[.\-/,'`]", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    s = re.sub(r"^(fk|fc|sk)\s+", "", s)
    s = re.sub(r"\s+(fk|fc)$", "", s)
    return s


def _pela_temporada(k: str, tp: str | None) -> str | None:
    tp = tp or ""
    ano = int(tp[:4]) if tp[:4].isdigit() else 0
    if k in ("issyk kol", "issyk kul") and ano == 2013:   # o FC-95 com o nome novo (de maio de 2013)
        return "FC-95"
    if k in ("manas",) and ano in (2013, 2014):   # o FC-96 com o nome novo (o KG United)
        return "KG United"
    if k == "plaza" and ano in (2012, 2013):   # o ogol chama o Ala-Too (Naryn) de 2012 e 2013 de "FK Plaza" (código 71493)
        return "Ala-Too (2012)"
    if k in ("alga", "alga bishkek") and ano == 1993:   # o "Alga Bishkek" 5º de 1993: o segundo time (o Alga-RIIF é o Alga)
        return "Alga (1993)"
    if k == "dinamo uvd" and ano == 2000:   # as rodadas de 2000 chamam o Dinamo KPK Jalal-Abad de "Dinamo UVD"
        return "FC Jalal-Abad"
    if k == "zhashtyk" and ano == 1997:   # o Zhashtyk Osh; de 1998 em diante, "Zhashtyk" é o Zhashtyk-Ak-Altyn
        return "Zhashtyk Osh"
    if k in ("alai", "alay") and ano in (1996, 1997):   # "Alai"/"Alay" nas rodadas de 1996 e 1997: o Alay Gul'cha
        return "SKA-Alay Osh"
    if k == "alai gulcha" and ano == 1995:
        return "SKA-Alay Osh"
    if k in ("dinamo",) and ano == 2003:   # "Dinamo" nas rodadas do grupo final de 2003: o Dinamo UVD Osh
        return "Dinamo-UVD Osh"
    return None


# refundação (decisão do Guilherme de 24/12/2026): clube de antes -> (1º ano do refundado, refundado)
REFUNDADO = {"Alga Bishkek": (2010, "Alga (2010)"), "Ala-Too Naryn": (2012, "Ala-Too (2012)")}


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
