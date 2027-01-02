"""Correções e casos especiais da liga do Tajiquistão, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo que a fonte não marca: chave (temporada, mandante, visitante) -> {"gm", "gv" (o
  placar dado), "campo" (o de campo), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
- NOTA_CLUBE, CIDADE_EPOCA: notas de todas as linhas de um clube e a cidade de cada época (D-29 a 1), na observação da
  classificação (notas_clube junta as duas).
"""
from __future__ import annotations

_P2026 = ("a tabela da RSSSF numera o Parvoz (18 pontos) como 11º, acima do Sardor (17 pontos), numerado 10º e marcado para "
          "a repescagem (\"Relegation Playoff\", a vaga do 11º): as posições estão trocadas; a tabela da Wikipédia dá o "
          "Parvoz em 10º e o Sardor em 11º")
_M2017 = ("mando invertido na lista da RSSSF (8 clubes, 3 turnos: cada par joga duas vezes na casa de um e uma na do outro): "
          "o ogol (na mesma data) e a matriz de resultados da Wikipédia dão o outro mando, com o mesmo placar; com o da RSSSF "
          "o Istiqlol teria recebido o Vahsh 3 vezes e o Barki só 1 (6-0 em 8/3 na casa do Barki, 2-2 em 19/11 na do "
          "Istiqlol); a tabela não muda")
CONSERTA_TEXTO: dict = {
    ("2006", 1): ("Week 1 [Apr 23]", "Week 1",
                  "a \"Week 1 [Apr 23]\" da RSSSF lista 9 jogos, com o Saroykamar, o Hujand, o Dinamo, o Olimi Karimzod, o "
                  "Oriyono, o Parvoz e o TojikTelecom duas vezes: são jogos de mais de uma rodada sob a mesma data; os 9 "
                  "ficam sem a data"),
    ("2014", 1): ("[Oct 15\nRegar-TadAZ", "[Oct 15]\nRegar-TadAZ",
                  "a data \"[Oct 15\" da 12ª rodada sem o \"]\": a leitura tomava a linha seguinte (Regar-TadAZ 3-0 Vahsh) "
                  "como autores do jogo de cima e perdia o jogo; com ele, a tabela da RSSSF fecha"),
    ("2017", 1): ("Istiqlol     6-0 Barki        ", "Barki        0-6 Istiqlol     ", _M2017),
    ("2017", 2): ("Barki        2-2 Istiqlol     ", "Istiqlol     2-2 Barki        ", _M2017),
    ("2017", 3): ("Regar-TadAZ  0-0 Istiqlol     ", "Istiqlol     0-0 Regar-TadAZ  ", _M2017),
    ("2017", 4): ("Istiqlol     5-1 Vahsh        ", "Vahsh        1-5 Istiqlol     ", _M2017),
    ("2026", 1): ("11.Parvoz (Bobojon Ghafurov)", "10.Parvoz (Bobojon Ghafurov)", _P2026),
    ("2026", 2): ("10.Sardor (Tursunzoda)", "11.Sardor (Tursunzoda)", _P2026),
}
# os jogos dados que a página não lista um a um: temporada -> {"clube" (o que perdeu todos), "pro", "contra" (o placar
# dado, do lado dele), "nota" (o texto da RSSSF), "motivo"}
DADOS_SEM_LISTA: dict = {}
_DALERON = ("o ogol dá o mesmo código (314221) ao Daleron-Uroteppa de 2014 e 2015 e ao Istaravshan (2017), de 2019 em "
            "diante, e chama os dois de \"Istaravshan\"; a RSSSF (\"Daleron-Öroteppa Istaravshan\") e a Wikipédia (o artigo \"FK "
            "Daleron-Uroteppa\": formado pelos jogadores que saíram do FK Istaravshan, ficou com a vaga dele na liga) o "
            "separam (clubes_tjk.py)")
OGOL_CORRIGE: dict = {
    ("2014", "Istaravshan"): {"clube": "Daleron-Uroteppa", "motivo": _DALERON},
    ("2015", "Istaravshan"): {"clube": "Daleron-Uroteppa", "motivo": _DALERON},
}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
AWD_SEM_GOLS: set = set()
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
# o artilheiro pela lista da página (a soma dos gols com autor fica abaixo ou não há gols): temporada -> (jogador, clube,
# gols, fonte), ou a lista deles no empate. D-75: só com duas fontes que se conferem no nome e nos gols (RSSSF, Wikipédia en,
# Wikipédia ru; as duas Wikipédias contam como duas pela D-312, porque divergem em outras temporadas: 1997, 2001, 2015;
# TJK1-004, revisão de 02/01/2027). Ficam sem: 1993, 1994, 2013, 2017 e 2018 (só a Wikipédia ru), 1998 (a RSSSF dá 23 e
# a ru, 23 na lista e 25 no artigo) e 2015 (a ru dá 22 na lista e 7 no artigo; a en não tem). 2021 entra (RC5-672, D-324):
# a en e a lista da ru dão 18, o número da federação (D-253); a soma das súmulas do transfermarkt, com 362 de 368 gols, dá 19.
ARTILHEIRO: dict = {
    # 2020: a soma das súmulas do transfermarkt (263 de 278 gols) fica abaixo dos 95%, mas as três fontes dão o mesmo
    "2020": ("Ilkhomdzhon Barotov", "Istaravshan (2017)", 18,
             "lista \"Topscorers\" da RSSSF (\"18 Ilhom Barotov (Istaravşan)\") e Wikipédia (\"top_goalscorer = Ilhomjon "
             "Barotov (18 goals)\"), que se conferem; a soma dos gols das súmulas do transfermarkt (87 de 90 jogos) também "
             "dá 18"),
    "1992": ("Umed Alidodov", "Pamir Dushanbe", 11, "RSSSF (\"Top Scorers\": \"11 Umed Alidodov (Pamir)\") e Wikipédia en (\"top_goalscorer = Umed Alidodov (11)\"), que se conferem; a lista \"Лучшие бомбардиры всех сезонов\" da Wikipédia ru também dá 11"),
    "1995": ("Zokir Berdikulov", "Istaravshan", 42, "Wikipédia en (\"top_goalscorer = Zokir Berdikulov (42)\") e Wikipédia ru (\"лучший бомбардир\", \"Зокир Бердикулов (Истравшан)\", 42), que se conferem (D-312: as duas divergem em outras temporadas, como 1997 e 2001)"),
    "1996": ("Mukhiddin Izzatulloev", "Ravshan Kulob", 35, "Wikipédia en (\"top_goalscorer = Mukhiddin Izzatulloev (35)\") e Wikipédia ru (\"лучший бомбардир\", \"Мухиддин Иззатуллоев (Равшан)\", 35), que se conferem (D-312)"),
    "1997": ("Rustam Usmonov", "Vakhsh Bokhtar", 20, "RSSSF (\"Top Scorers\": \"20 - Usmanov (Vakhsh)\") e Wikipédia en (\"top_goalscorer = Rustam Usmonov (20)\"), que se conferem; a Wikipédia ru dá 21"),
    "1999": ("Oraz Nazarov", "Varzob Dushanbe", 27, "RSSSF (\"Top Scorers\": \"1. O.Nazarov (Varzob) 27\") e Wikipédia en (\"top_goalscorer = Oraz Nazarov (27)\"), que se conferem; a Wikipédia ru também dá 27"),
    "2000": ("Mansur Khakimov", "FK Khujand", 28, "RSSSF (\"Top Scorers\": \"1.M.Khakimov (FK Khujand) 28\") e Wikipédia en (\"top_goalscorer = Mansur Khakimov (28)\"), que se conferem; a Wikipédia ru também dá 28 (a soma dos gols com autor do pacote, 261 de 311, fica abaixo)"),
    "2001": ("Pirmurad Burhanov", "Regar-TadAZ", 19, "RSSSF (\"Top Scorers\": \"1.Burkhonov (Regar-TadAZ) 19\") e Wikipédia en (\"top_goalscorer = Pirmurad Burhanov (19)\"), que se conferem; a Wikipédia ru dá 20 no artigo da temporada e 19 na lista"),
    "2002": ("Dzhomikhon Mukhidinov", "FK Khujand", 29, "RSSSF (\"Top Scorers\": \"Muhiddinov (Khujand) 29\") e Wikipédia en (\"top_goalscorer = Dzhomikhon Mukhidinov (29)\"), que se conferem; a Wikipédia ru também dá 29"),
    "2003": ("Osim Boboev", "Regar-TadAZ", 38, "RSSSF (\"Top Scorers\": \"O. Boboyev (Regar-TadAZ) - 38 goals\") e Wikipédia en (\"top_goalscorer = Osim Boboev (38)\"), que se conferem; a Wikipédia ru também dá 38"),
    "2004": ("Sukhrob Khamidov", "Regar-TadAZ", 33, "RSSSF (\"Top Scorers\": \"1.Suhrob Hamidov (Regar-TadAZ) 33\") e Wikipédia en (\"top_goalscorer = Sukhrob Khamidov (33)\"), que se conferem; a Wikipédia ru também dá 33"),
    "2005": [("Ahtam Hamrokulov", "Vakhsh Bokhtar", 12, "RSSSF (\"Top Scorers\": \"1.Ahtam Hamrokulov (Vahsh) 12 / Nazir Rizomov (Vahsh) 12\") e Wikipédia en (\"top_goalscorer = Akhtam Khamrakulov (12) <br> Nazir Rizomov (12)\"), que se conferem; a Wikipédia ru dá só o Hamrokulov (12); o nome é o dos gols do pacote"),
             ("Nazir Rizomov", "Vakhsh Bokhtar", 12, "RSSSF (\"Top Scorers\": \"1.Ahtam Hamrokulov (Vahsh) 12 / Nazir Rizomov (Vahsh) 12\") e Wikipédia en (\"top_goalscorer = Akhtam Khamrakulov (12) <br> Nazir Rizomov (12)\"), que se conferem; o nome é o dos gols do pacote")],
    "2006": ("Fozil Sattorov", "TojikTelecom Qurghonteppa", 20, "RSSSF (\"Top Scorers\": \"1.Sattorov (TojikTelecom) 20\") e Wikipédia en (\"top_goalscorer = Fozil Sattorov (20)\"), que se conferem; a Wikipédia ru também dá 20"),
    "2007": ("Sukhrob Hamidov", "Hima Dushanbe", 21, "RSSSF (\"Topscorers\": \"21 Sukhrob Hamidov (Hima)\") e Wikipédia en (\"top_goalscorer = Sukhrob Khamidov (21)\"), que se conferem; a Wikipédia ru também dá 21; o nome é o dos gols do pacote"),
    "2008": ("Numonjon Hakimov", "Parvoz Bobojon Ghafurov", 30, "Wikipédia en (\"top_goalscorer = Numonjon Hakimov (30)\") e Wikipédia ru (\"лучший бомбардир\", \"Нумон Хакимов (Парвоз Бободжан Гафуров)\", 30), que se conferem (D-312); o \"Top scorer\" da RSSSF de 2008 é o da repescagem de acesso"),
    "2009": ("Numonjon Hakimov", "Vakhsh Bokhtar", 15, "Wikipédia en (\"top_goalscorer = Numonjon Hakimov (15)\") e Wikipédia ru (\"лучший бомбардир\", \"Нумон Хакимов (Вахш)\", 15), que se conferem (D-312)"),
    "2010": ("Yusuf Rabiev", "Istiqlol", 30, "RSSSF (\"Topscorer\": \"30 Yusuf Rabiev (Istiqlol)\") e Wikipédia en (\"top_goalscorer = Yusuf Rabiev (30)\"), que se conferem; a Wikipédia ru também dá 30"),
    "2011": ("Yusuf Rabiev", "Istiqlol", 32, "Wikipédia en (\"top_goalscorer = Yusuf Rabiev (32)\") e Wikipédia ru (\"лучший бомбардир\", \"Юсуф Рабиев (Истиклол)\", 32), que se conferem (D-312)"),
    "2012": ("Dilshod Vasiev", "Istiqlol", 24, "Wikipédia en (\"top_goalscorer = Dilshod Vasiev (24)\") e Wikipédia ru (\"лучший бомбардир\", \"Дилшод Васиев (Истиклол)\", 24), que se conferem (D-312)"),
    "2014": ("Dilshod Vasiev", "Istiqlol", 15, "Wikipédia en (\"top_goalscorer = Dilshod Vasiev (15)\") e Wikipédia ru (\"лучший бомбардир\", \"Дилшод Васиев («Истиклол»)\", 15), que se conferem (D-312)"),
    "2016": ("Manuchekhr Dzhalilov", "Istiqlol", 22, "Wikipédia en (\"top_goalscorer = Manuchekhr Dzhalilov (22)\") e Wikipédia ru (\"лучший бомбардир\", \"Манучехр Джалилов (Истиклол)\", 22, e a lista), que se conferem (D-312; TJK1-004)"),
    # 2021 (RC5-672, D-324): as duas Wikipédias batem (D-312) e o número é o da lista oficial, a da federação (fft.tj,
    # 05/12/2021, a referência da en), pela D-253; a soma das súmulas do transfermarkt (362 de 368 gols) dá 19
    "2021": ("Manuchekhr Dzhalilov", "Istiqlol", 18,
             "Wikipédia en (lista de artilheiros: \"Manuchekhr Dzhalilov, 18 (Istiklol)\", com a referência da federação, "
             "fft.tj, 05/12/2021) e Wikipédia ru (lista \"Лучшие бомбардиры всех сезонов\": \"Манучехр Джалилов\", "
             "«Истиклол», 18), que se conferem (D-312; D-253; D-324); a soma das súmulas do transfermarkt dá 19"),
    "2019": ("Sheriddin Boboev", "Istiqlol", 16, "Wikipédia en (\"top_goalscorer = Sheriddin Boboev (16)\") e a lista \"Лучшие бомбардиры всех сезонов\" da Wikipédia ru (\"Шериддин Бобоев\", «Истиклол», 16), que se conferem (D-312; a ru não tem o artigo da temporada)"),
}
# D-313 e regra comum (d) (revisão de 02/01/2027; TJK1-003): as grafias do mesmo jogador num nome só, nos gols e nos
# cartões. No mesmo clube e temporada: a letra trocada ou dobrada ("Kasirov"/"Kassirov", 2000); entre temporadas, só no
# mesmo clube em temporadas seguidas (a transliteração russa do transfermarkt, "Manuchekhr Dzhalilov", e a tajique da
# RSSSF, "Manuchehr Jalilov"): fica a grafia do transfermarkt (fonte com o id do jogador), senão a mais usada. Ficam
# separados, na dúvida: os nomes curtos sem prova ("Yuldashev"/"E.Yuldashev", "Hamidov"/"Suhrob Hamidov"), as
# iniciais diferentes ("Kh.Sharipov"/"S.Sharipov"), "Umedzhon" x "Umardzhon Sharipov" (Vakhsh 2021, os dois na mesma
# temporada), "Sunatullo Ismoilov" x "Sunatullo Ismoilov I" (Vakhsh 2025) e quem mudou de clube ou pulou uma temporada.
# O Kuiko do Parvoz de 2026 (três grafias da RSSSF: "Daniel Kuiko", "Duah D. Kuiko", "Duah Kuiko"): o mesmo jogador (o
# sobrenome raro, o mesmo clube e temporada; "Duah D." junta as duas formas).
# (temporada, clube, grafia da fonte) -> grafia que fica
GRAFIA_AUTOR: dict = {
    ("2026", "Parvoz Bobojon Ghafurov", "Daniel Kuiko"): "Duah D. Kuiko",
    ("2026", "Parvoz Bobojon Ghafurov", "Duah Kuiko"): "Duah D. Kuiko",
    ("2000", "Khuja Karim Gozimalik", "Kasirov"): "Kassirov",
    ("2000", "Lokomotiv Dushanbe", "Rakhmatulloyev"): "Rakhmatullayev",
    ("2000", "Regar-TadAZ", "Burkhonov"): "Burkhanov",
    ("2000", "Regar-TadAZ", "Sattarov"): "Sattorov",
    ("2000", "Regar-TadAZ", "Tukhgayev"): "Tukhtayev",
    ("2000", "Regar-TadAZ", "Turdiyev"): "Turdyyev",
    ("2000", "Regar-TadAZ", "Umarbayev"): "Umarboyev",
    ("2000", "Varzob Dushanbe", "Ergashev"): "Irgashev",
    ("2000", "Varzob Dushanbe", "Knietel"): "Knitel",
    ("2000", "Varzob Dushanbe", "Ryabiyev"): "Rabiyev",
    ("2001", "FK Khujand", "E.Yuldoshev"): "E.Yuldashev",
    ("2006", "Vakhsh Bokhtar", "Atkham Hamrokulov"): "Ahtam Hamrokulov",
    ("2007", "Vakhsh Bokhtar", "Atkham Hamrokulov"): "Ahtam Hamrokulov",
    ("2008", "Parvoz Bobojon Ghafurov", "Jomikhon Muhiddinov"): "Djomikhon Mukhiddinov",
    ("2022", "CSKA Pamir Dushanbe", "Asadbek Jurabekzoda"): "Asadbek Dzhurabekzoda",
    ("2022", "CSKA Pamir Dushanbe", "Izzatullo Röziyev"): "Izzatullo Ruziev",
    ("2022", "CSKA Pamir Dushanbe", "Komron Ibrohimov"): "Komron Ibrokhimov",
    ("2022", "CSKA Pamir Dushanbe", "Sharafjon Solehov"): "Sharafdzhon Solekhov",
    ("2022", "CSKA Pamir Dushanbe", "Xurshed Abdulloyev"): "Khurshed Abdulloev",
    ("2022", "CSKA Pamir Dushanbe", "Xurshed-Timur Jurayev"): "Khurshed-Timur Dzhuraev",
    ("2022", "Eskhata Khujand", "Dilshodjon Bozorov"): "Dilshod Bozorov",
    ("2022", "Eskhata Khujand", "Mubinjon Mu'minov"): "Mubindzhon Muminov",
    ("2022", "Eskhata Khujand", "Oybek Abdughafforov"): "Oybek Abdugafforov",
    ("2022", "Eskhata Khujand", "Rustam Saburov"): "Rustamdzhon Saburov",
    ("2022", "Eskhata Khujand", "Sanjar Rixsiboyev"): "Sanzhar Rikhsiboev",
    ("2022", "Eskhata Khujand", "Shahzod Abdurahimov"): "Shakhzod Abdurakhimov",
    ("2022", "FK Khujand", "Jahongir Ergashev"): "Jakhongir Ergashev",
    ("2022", "FK Khujand", "Tohir Malodöstov"): "Tokhir Malodustov",
    ("2022", "FK Khujand", "Xushnudbek Bozorov"): "Khushnud Bozorov",
    ("2022", "Fayzkand Hulbuk", "Dorobjon Ergashev"): "Dorobdzhon Ergashev",
    ("2022", "Fayzkand Hulbuk", "Shavkati Xotam"): "Shavkati Khotam",
    ("2022", "Istaravshan (2017)", "Huseyn Nurmatov"): "Khuseyn Nurmatov",
    ("2022", "Istaravshan (2017)", "Ja'far Ismoilov"): "Jafar Ismoilov",
    ("2022", "Istiqlol", "Alijon Karomatullozoda"): "Alidzhon Karomatullozoda",
    ("2022", "Istiqlol", "Manuchehr Jalilov"): "Manuchekhr Dzhalilov",
    ("2022", "Istiqlol", "Muhammadjon Rahimov"): "Mukhammadjon Rakhimov",
    ("2022", "Istiqlol", "Shervonii Mabatshoyev"): "Shervoni Mabatshoev",
    ("2022", "Ravshan Kulob", "Abdurahmon Nozimov"): "Abdurakhmon Nozimov",
    ("2022", "Ravshan Kulob", "Shodijon Murodov"): "Shodidzhon Murodov",
    ("2022", "Regar-TadAZ", "Firöz Karayev"): "Firuz Karaev",
    ("2022", "Regar-TadAZ", "Sherzod Mahamadiyev"): "Sherzod Makhamadiev",
    ("2022", "Vakhsh Bokhtar", "Muhammadjon Naskov"): "Mukhammad Naskov",
    ("2022", "Vakhsh Bokhtar", "Nuriddin Xamrokulov"): "Nuriddin Khamrokulov",
    ("2022", "Vakhsh Bokhtar", "Parviz Baki-Axunov"): "Parviz Baki-Akhunov",
    ("2022", "Vakhsh Bokhtar", "Tohirjon Taghoyzoda"): "Tokhirdzhon Tagoyzoda",
    ("2022", "Vakhsh Bokhtar", "Umarjon Sharipov"): "Umardzhon Sharipov",
    ("2025", "Barkchi Hisor", "Azizbek Daliyev"): "Azizbek Daliev",
    ("2025", "Barkchi Hisor", "Mehrubon Hamidov"): "Mekhrubon Khamidov",
    ("2025", "Barkchi Hisor", "Sherzod Rajabov"): "Sherzod Radzhabov",
    ("2025", "CSKA Pamir Dushanbe", "Abduxalil Boronov"): "Abdukhalil Boronov",
    ("2025", "CSKA Pamir Dushanbe", "Isroil Xolov"): "Isroil Kholov",
    ("2025", "CSKA Pamir Dushanbe", "Jonibek Sharipov"): "Dzhonibek Sharipov",
    ("2025", "CSKA Pamir Dushanbe", "Komron Ibrohimov"): "Komron Ibrokhimov",
    ("2025", "CSKA Pamir Dushanbe", "Komroni Mirzoxon"): "Komroni Mirzokhon",
    ("2025", "CSKA Pamir Dushanbe", "Muhammadiqbol Davlatov"): "Mukhammadikbol Davlatov",
    ("2025", "CSKA Pamir Dushanbe", "Shahboz Habibov"): "Shakhboz Khabibov",
    ("2025", "Eskhata Khujand", "Dilshodjon Karimov"): "Dilshodzhon Karimov",
    ("2025", "Eskhata Khujand", "Hojī Abdumanon"): "Khodzhi Abdumanon",
    ("2025", "Eskhata Khujand", "Ibrohim Eshonxonov"): "Ibrokhim Eshonkhonov",
    ("2025", "Eskhata Khujand", "Mubinjon Mūminov"): "Mubindzhon Muminov",
    ("2025", "Eskhata Khujand", "Sanjar Rixsiboyev"): "Sanzhar Rikhsiboev",
    ("2025", "FK Khujand", "Davronjon Ergashev"): "Davronzhon Ergashev",
    ("2025", "FK Khujand", "Firūz Qarayev"): "Firuz Karaev",
    ("2025", "FK Khujand", "Shuhratjon Shonazarov"): "Shukhratdzhon Shonazarov",
    ("2025", "Istaravshan (2017)", "Farhod Amiri"): "Farkhod Amiri",
    ("2025", "Istaravshan (2017)", "Ilhomjon Barotov"): "Ilkhomdzhon Barotov",
    ("2025", "Istaravshan (2017)", "Mirzohid Mirzamahmudov"): "Mirzokhid Mirzamakhmudov",
    ("2025", "Istiqlol", "Ahtam Nazarov"): "Akhtam Nazarov",
    ("2025", "Istiqlol", "Alisher Jalilov"): "Alisher Dzhalilov",
    ("2025", "Istiqlol", "Amirbek Jūraboyev"): "Amirbek Dzhuraboev",
    ("2025", "Istiqlol", "Ehson Panjshanbe"): "Ekhson Pandzhshanbe",
    ("2025", "Istiqlol", "Manuchehr Jalilov"): "Manuchekhr Dzhalilov",
    ("2025", "Istiqlol", "Sodiqjon Qurbonov"): "Sodikdzhon Kurbonov",
    ("2025", "Panjsher Balkh", "Ramazon Chillayev"): "Ramazon Chilaev",
    ("2025", "Ravshan Kulob", "Andrij Markovyč"): "Andriy Markovych",
    ("2025", "Ravshan Kulob", "Azizbek Haitov"): "Azizbek Khaitov",
    ("2025", "Ravshan Kulob", "Jamshed Maxsumov"): "Dzhamshed Maksumov",
    ("2025", "Ravshan Kulob", "Sorbon Ghiyosov"): "Sorbon Giyosov",
    ("2025", "Regar-TadAZ", "Baxtiyor Qalandarov"): "Bakhtiyor Kalandarov",
    ("2025", "Regar-TadAZ", "Sharafjon Solehov"): "Sharafdzhon Solekhov",
    ("2025", "Regar-TadAZ", "Sherzod Mahamadiyev"): "Sherzod Makhamadiev",
    ("2025", "Regar-TadAZ", "Shuhrat Elmurodov"): "Shukhrat Elmurodov",
    ("2025", "Vakhsh Bokhtar", "Nuriddin Hamroqulov"): "Nuriddin Khamrokulov",
    ("2025", "Vakhsh Bokhtar", "Tohir Taghoyzoda"): "Tohirjon Taghoyzoda",
    ("2026", "Barkchi Hisor", "Azizbek Daliyev"): "Azizbek Daliev",
    ("2026", "CSKA Pamir Dushanbe", "Abduxalil Boronov"): "Abdukhalil Boronov",
    ("2026", "CSKA Pamir Dushanbe", "Jonibek Sharipov"): "Dzhonibek Sharipov",
    ("2026", "CSKA Pamir Dushanbe", "Komron Ibrohimov"): "Komron Ibrokhimov",
    ("2026", "CSKA Pamir Dushanbe", "Komroni Mirzoxon"): "Komroni Mirzokhon",
    ("2026", "CSKA Pamir Dushanbe", "Muhammadiqbol Davlatov"): "Mukhammadikbol Davlatov",
    ("2026", "Eskhata Khujand", "Hojī Abdumanon"): "Khodzhi Abdumanon",
    ("2026", "Eskhata Khujand", "Mubinjon Mūminov"): "Mubindzhon Muminov",
    ("2026", "Eskhata Khujand", "Sanjar Rixsiboyev"): "Sanzhar Rikhsiboev",
    ("2026", "FK Khujand", "Davronjon Ergashev"): "Davronzhon Ergashev",
    ("2026", "Istiqlol", "Alisher Jalilov"): "Alisher Dzhalilov",
    ("2026", "Istiqlol", "Amirbek Jūraboyev"): "Amirbek Dzhuraboev",
    ("2026", "Istiqlol", "Ehson Panjshanbe"): "Ekhson Pandzhshanbe",
    ("2026", "Istiqlol", "Sodiqjon Qurbonov"): "Sodikdzhon Kurbonov",
    ("2026", "Ravshan Kulob", "Jamshed Maxsumov"): "Dzhamshed Maksumov",
    ("2026", "Regar-TadAZ", "Baxtiyor Qalandarov"): "Bakhtiyor Kalandarov",
    ("2026", "Regar-TadAZ", "Sherzod Mahamadiyev"): "Sherzod Makhamadiev",
    ("2026", "Vakhsh Bokhtar", "Nuriddin Hamroqulov"): "Nuriddin Khamrokulov",
}
# o vice trocado por outra fonte: temporada -> (vice, motivo)
VICE: dict = {}
TABELA_RSSSF: dict = {
    "1993": "a tabela da RSSSF dá 30 jogos ao Khulbuk Vose (o Hulbuk Vose), mas 7-6-15 somam 28, e a soma da tabela tem 2 "
            "vitórias a mais que derrotas (205 e 203): faltam 2 derrotas do Khulbuk, provavelmente dois jogos dados aos "
            "adversários; a Wikipédia dá 28 jogos com os mesmos números; fica a tabela da RSSSF como está",
    "2004": "a tabela da RSSSF conta o Uroteppa x Safarbek Karimov da 36ª rodada (derrota dada aos dois, \"Awarded 0-3 "
            "against both\") com 3 gols contra cada um; o jogo fica sem placar (D-229), e a tabela dos jogos dá 3 gols "
            "contra a menos ao Istaravshan (62 x 65) e ao Khuja Karim Gozimalik (176 x 179); fica a tabela da RSSSF",
    "2011": "os jogos do ogol não fecham a tabela da RSSSF (igual à da Wikipédia) em 3 clubes: Barkchi Hisor (o Energetik) "
            "79-63 nos jogos e 78-64 na tabela; Khayr Vahdat 16-3-21 e 59-63 x 17-3-20 e 61-59; CSKA Pamir 17-4-19 e 68-68 x "
            "16-4-20 e 65-69; a busca dos placares mostra que a tabela fecha com o CSKA Pamir 3-0 Khayr de 19/10 como 0-1 e "
            "mais um jogo do Khayr com o Energetik trocado (três combinações possíveis), mas não há outra fonte com os jogos "
            "(a RSSSF só tem a tabela, a Wikipédia não tem a matriz): ficam os placares do ogol",
    "2015": "a matriz da Wikipédia dá Daleron-Uroteppa 0-3 Khayr Vahdat (a RSSSF e o ogol, 3-0) e Khayr Vahdat 3-0 Barkchi "
            "Hisor (a RSSSF, 1-0); fica a RSSSF, que fecha a tabela",
    "2016": "a matriz da Wikipédia dá Khayr Vahdat 0-0 Hosilot Farkhor (a RSSSF e o ogol, 1-1); fica a RSSSF",
    "2017": "a tabela da Wikipédia dá ao Hosilot Farkhor 17-55 (a RSSSF, 16-52, que fecha com os jogos); o ogol dá Istiqlol "
            "5-4 CSKA Pamir em 25/11 (a RSSSF e a matriz da Wikipédia, 2-0): fica a RSSSF",
    "2019": "a RSSSF e o ogol dão os três jogos entre Istiqlol e Vakhsh (Khatlon) na casa do Istiqlol (3-1, 5-0 e 2-2); a "
            "matriz da Wikipédia põe o 2-2 na casa do Vakhsh: fica a RSSSF, com o ogol",
    "2018": "o ogol dá o outro mando, com o placar espelhado, em 5 jogos (Istiqlol x Regar-TadAZ em 1/4, Istiqlol x Kuktosh em "
            "4/4, Vakhsh x Istiqlol em 19/8, Istiqlol x CSKA Pamir e Kuktosh x Regar-TadAZ em 7/11); a lista da RSSSF e as "
            "matrizes da Wikipédia (3 turnos, em duas matrizes) têm os mesmos jogos de cada mando, menos um (a matriz dá "
            "Istiqlol 3-1 Vakhsh; a RSSSF, Vakhsh 0-1 Istiqlol): fica a RSSSF, que fecha a tabela",
    "2020": "o ogol tem 7 placares diferentes da RSSSF, quase todos trocados entre os jogos do mesmo par (Istiqlol 7-0 "
            "Dushanbe-83 em 8/4 e Dushanbe-83 1-2 Istiqlol em 4/10 no ogol estão nas datas trocadas); fica a RSSSF, que "
            "fecha a tabela e bate com a matriz da Wikipédia nos 90 jogos",
    "2022": "a tabela da fase regular da Wikipédia dá ao Ravshan Kulob 19-16 (a RSSSF, 20-17) e ao Ravshan Zafarobod 20-35 "
            "(a RSSSF, 19-34); a matriz dá Ravshan Kulob 3-0 Regar-TadAZ (a RSSSF, 2-0, com os dois autores); fica a RSSSF, "
            "que fecha as tabelas",
    "2024": "a tabela da Wikipédia dá ao Istiqlol 59-11 (a RSSSF, 62-11) e ao Eskhata 34-31 (a RSSSF, 34-34), e a matriz dá "
            "CSKA Pamir 5-0 Hosilot Farkhor (a RSSSF e o ogol, 1-1); fica a RSSSF, que fecha a tabela",
    "2025": "a matriz da Wikipédia dá Regar-TadAZ 2-1 FK Khujand (a RSSSF e o ogol, 1-0, com o autor do gol); fica a RSSSF",
    "2026": "a Wikipédia põe o Ravshan Kulob em 6º, o Vakhsh em 7º e o Barkchi em 8º (os três com 30 pontos); a RSSSF os "
            "ordena pelo confronto direto (Vakhsh 7, Barkchi 5, Ravshan 4 pontos entre eles): fica a ordem da RSSSF",
}
# refundação, dois clubes (D-29 a 2; como o Kokand 1912 do uzb-1, D-135 a, e o Pamir Dushanbe; decisão do Guilherme de
# 24/12/2026): a nota nos dois
_ISTARAVSHAN = ("o Istaravshan de hoje, o Istaravshan (2017), se diz o mesmo clube do Istaravshan de 1992 a 2013 (o artigo "
                "\"FC Istaravshan\"), mas o clube deixou de existir por falência no fim de 2013 e voltou em 2017 (Wikipédia "
                "ru: \"прекратил существование из-за банкротства\", \"В 2017 году клуб вновь вернулся\"; a vaga foi para o "
                "Daleron-Uroteppa): dois cadastros pela regra da refundação (D-29 a; decisão do Guilherme de 24/12/2026)")
_HULBUK = ("o Hulbuk de hoje, o Hulbuk (2005), se diz o mesmo clube do Hulbuk Vose de 1993 a 1999 (o artigo \"FC Hulbuk\"), "
           "mas o clube foi dissolvido no fim de 1999 e reativado em 2005 (Wikipédias en e tg: \"the club was dissolved. It "
           "was reactivated in 2005\"; footballfacts: \"Ликвидирован\" em 2000): dois cadastros pela regra da refundação "
           "(D-29 a; decisão do Guilherme de 24/12/2026)")
NOTA_CLUBE = {"Istaravshan": _ISTARAVSHAN, "Istaravshan (2017)": _ISTARAVSHAN, "Hulbuk Vose": _HULBUK,
              "Hulbuk (2005)": _HULBUK}
# D-29 a 1: cidade de cada época (o clubes.csv tem a última): clube -> [(de, até, cidade, prova)]
CIDADE_EPOCA = {
    "Saykhun Chkalovsk": [(1992, 1992, "Khujand", "RSSSF 1992: \"Saikhun Khodjent\"; Wikipédia ru \"Сайхун\": \"1992 — "
                                                  "«Сайхун» (Худжанд). 1993-1995 — «Сайхун» (Чкаловск)\"; o mesmo clube, "
                                                  "decisão do Guilherme de 24/12/2026")],
    # regra comum (g) de 02/01/2027: as outras mudanças de cidade do mesmo clube (clubes_tjk.py)
    "Parvoz Bobojon Ghafurov": [(2003, 2003, "Chkalovsk", "RSSSF 2003: \"Aviator Chkalovsk\"; RSSSF 2004: \"Aviator "
                                                         "relocated from Chkalovsk to neighboring Bobojon Gafurov early in "
                                                         "the season\"")],
    "Barkchi Hisor": [(2007, 2017, "Dushanbe", "RSSSF: \"Energetik Dushanbe\" (2007 a 2014), \"Barki Tajik Dushanbe\" "
                                                "(2015) e \"Barki (Dushanbe)\" (2016 e 2017); RSSSF 2018: o Barki mudou "
                                                "de Dushanbe para Hisor")],
}
# a conferência do rebaixamento (parecer da revisão de 30/12/2026): o leitor só via "relegat" na linha da tabela; aqui,
# por prova, quem entra ou sai da marca, conferido contra a temporada seguinte: (temporada, clube) -> (rebaixado, nota)
REBAIXAMENTO = {
    ("1995", "Shukhrat"): (False, "sem a marca de rebaixado: a RSSSF põe \"[relegated?]\" (com interrogação) e o clube "
                                  "acima da linha de corte, que fica entre o 14º e o 15º; a Wikipédia marca só o Saykhun "
                                  "(\"status_SC=R\"); o Shukhrat não está em 1996, mas nenhuma fonte prova a queda"),
    # D-319 (02/01/2027; TJK1-001): quem caiu no campo e ficou na 1ª divisão pela saída de outros fica com a marca e a nota
    ("1999", "Lokomotiv Dushanbe"): (True, "rebaixado no campo (RSSSF 1999: abaixo da linha de corte, \"Relegated\"); "
                                           "jogou a 1ª divisão de 2000 (RSSSF e Wikipédia de 2000, 10º) porque outros "
                                           "saíram (o Saddam Sarband, o Bofanda, o Hulbuk Vose e o Istaravshan não jogaram "
                                           "a de 2000) e a federação admitiu quem tinha dinheiro (RSSSF 2000: \"any club "
                                           "having appropriate funds will be admitted\"): fica com a marca (D-319)"),
    ("1999", "Vakhsh Bokhtar"): (True, "rebaixado no campo (RSSSF 1999: \"Nuri Vakhsh ... Relegated\", abaixo da linha de "
                                       "corte); jogou a 1ª divisão de 2000 (RSSSF e Wikipédia de 2000: Vakhsh Qorghonteppa, "
                                       "7º) porque outros saíram e a federação admitiu quem tinha dinheiro (RSSSF 2000: "
                                       "\"any club having appropriate funds will be admitted\"): fica com a marca (D-319)"),
    ("2008", "CSKA Pamir Dushanbe"): (True, "rebaixado no campo: o último, abaixo da linha de corte da RSSSF (e desistiu em "
                                            "novembro); ficou na 1ª divisão de 2009 pela saída de outros (RSSSF 2008: "
                                            "\"eventually CSKA Pomir remained at first level after Dinamo, TojikTelecom and "
                                            "Saroykamar withdrew or were excluded for 2009\"): fica com a marca (D-319)"),
    # TJK1-002: as saídas da liga que não são queda no campo (sem a marca, com a nota)
    ("1998", "Shodmon Hisor"): (False, "sem a marca de rebaixado: excluído da liga de 1999 por não pagar a taxa de "
                                       "inscrição (RSSSF 1999: \"Shodmon and SKA Pamir Dushanbe were excluded from the 1999 "
                                       "league for not paying their participation fees\")"),
    ("1998", "CSKA Pamir Dushanbe"): (False, "sem a marca de rebaixado: excluído da liga de 1999 por não pagar a taxa de "
                                             "inscrição (RSSSF 1999: \"Shodmon and SKA Pamir Dushanbe were excluded from the "
                                             "1999 league for not paying their participation fees\")"),
    **{("2003", _c): (False, "sem a marca de rebaixado: a liga foi reduzida a 10 clubes em 2004 e o clube saiu da 1ª "
                             "divisão, sem ser pela posição (RSSSF 2003: \"league reduced to 10 teams 2004; the clubs "
                             "marked * disappeared from the top level\")")
       for _c in ("Farrukh Hisor", "CSKA Pamir Dushanbe", "Poisk Dushanbe", "Dinamo Dushanbe", "Panjsher Balkh",
                  "Umed Dushanbe", "Hosilot Farkhor", "Oriyono Dushanbe")},
    **{("2008", _c): (False, "sem a marca de rebaixado: desistiu ou foi excluído da liga de 2009 (RSSSF 2008: \"Dinamo, "
                             "TojikTelecom and Saroykamar withdrew or were excluded for 2009\")")
       for _c in ("Dinamo Dushanbe", "TojikTelecom Qurghonteppa", "Saroykamar Panj")},
    ("2006", "Dinamo Dushanbe"): (True, "rebaixado pela RSSSF (\"Relegated\") e pela Wikipédia (\"status_DD=R\"); em 2007 o "
                                        "Dinamo fica na 1ª divisão pela fusão com o Oriyono (RSSSF 2007: \"Oriyono Dushanbe "
                                        "were renamed Dinamo Dushanbe\"; a Wikipédia \"Dynamo Dushanbe\": \"merged with "
                                        "Oriyono Dushanbe, keeping their name\")"),
    ("2009", "Guardia Dushanbe"): (True, "rebaixado: a Wikipédia de 2009 (\"relegated = Guardia Dushanbe\", "
                                         "\"status_GVA=R\") e a RSSSF de 2010, que põe o Guardia na Liga Avval (a 2ª "
                                         "divisão, 13º)"),
    ("2025", "Hulbuk (2005)"): (True, "rebaixado: perdeu a repescagem (\"Promotion/Relegation Playoff\") para o Sardor "
                                      "Tursunzoda (2-2 e 0-2 na prorrogação; RSSSF: \"Sardor (Tursunzoda) promoted, Hulbuk "
                                      "(Vose) relegated\"); em 2026 está na 2ª divisão"),
}


# D-75: a segunda fonte que confere o artilheiro da soma dos gols com autor (a RSSSF, jogo a jogo): temporada -> texto
ARTILHEIRO_CONFERE = {
    "2022": "confere com a Wikipédia (\"top_goalscorer = Manuchekhr Dzhalilov (16 goals)\" e a tabela \"Top scorers\"); "
            "a lista \"Top scorers\" da RSSSF, com 12, vem antes do grupo do título e do rebaixamento (só a fase regular)",
    "2025": "confere com a lista \"Top scorers\" da RSSSF (\"Paul Seun Komolafe (Xujand/Istiqlol) 12\") e a Wikipédia "
            "(\"top_goalscorer = Paul Komolafe (12)\")",
    "2026": "confere com a lista \"Top scorers\" da RSSSF (\"Muhammadjon Rahimov (Istiqlol) 12\") e a Wikipédia "
            "(\"top_goalscorer = Mukhammadzhon Rakhimov (12)\")",
    # 2023 e 2024: os gols com autor são os das súmulas do transfermarkt (pendência de 30/12/2026)
    "2023": "os gols com autor são os das súmulas do transfermarkt; confere com a Wikipédia (\"top_goalscorer = Alisher "
            "Dzhalilov (13 goals)\")",
    "2024": "os gols com autor são os das súmulas do transfermarkt; confere com a Wikipédia (\"top_goalscorer = "
            "Manuchekhr Dzhalilov (17)\")",
}
# (2021 vai pela lista, ARTILHEIRO: a soma das súmulas do transfermarkt dá 19 e as Wikipédias en e ru, 18; RC5-672, D-324)


def rebaixamento(tp: str, c: str, caiu: bool) -> tuple[bool, list[str]]:
    """A marca de rebaixado da linha, com a correção por prova (REBAIXAMENTO) e a nota dela."""
    if (tp, c) in REBAIXAMENTO:
        v, nota = REBAIXAMENTO[(tp, c)]
        return v, [nota]
    return bool(caiu), []


def notas_clube(tp: str, c: str) -> list[str]:
    """As notas de uma linha da classificação: a do clube (NOTA_CLUBE) e a cidade da época (CIDADE_EPOCA)."""
    a = int(tp[:4]) if tp[:4].isdigit() else 0
    notas = [NOTA_CLUBE[c]] if c in NOTA_CLUBE else []
    notas += [f"cidade do clube nesta temporada: {cid} ({prova})" for de, ate, cid, prova in CIDADE_EPOCA.get(c, [])
              if de <= a <= ate]
    return notas
