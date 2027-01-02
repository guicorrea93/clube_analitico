"""Correções com prova e explicações da liga de Mianmar (mya-1), usadas pelo ler_rsssf.py, pelo fontes.py e pelo
importar.py.

- CONSERTA_TEXTO: {(temporada, n): (texto da página, texto certo, motivo)}: erro de digitação na página da RSSSF, com a
  prova no motivo.
- OGOL_CORRIGE: {(temporada, nome no ogol): {"clube": nome de exibição}}: o nome do ogol que não é o clube da regra.
- AWD: {(temporada, mandante, visitante): {"gm", "gv", "motivo", "campo"}}: jogo decidido fora de campo que a fonte não
  marca.
- JOGO_CORRIGE: {(temporada, data, mandante, visitante): {campos novos, "motivo"}}: o jogo do ogol corrigido com prova.
- RETOMADA, AWD_SEM_GOLS, SEM_DATA_RODADA: casos do modelo (vazios aqui).
- VICE: {temporada: (vice, motivo)}: o vice que não é o 2º da tabela.
- TABELA_RSSSF: {temporada: texto}: o que não fecha na tabela da RSSSF, explicado.
- LINHAS_EXTRA: {temporada: [(pos, nome, jogos, v, e, d, gp, gc, pontos, obs)]}: a linha que a RSSSF dá sem os números.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2014", 1): ("2-1 Nay Pyi Taw          \nGFA                  0-1 Magwe",
                  "2-1 Nay Pyi Taw          \nMagwe                1-0 GFA",
                  "rodada 20 (14/09/2014): a RSSSF dá \"GFA 0-1 Magwe\", o mesmo mando e o mesmo placar do jogo da rodada 8 "
                  "(23/03); a caixa de jogo da Wikipédia e o ogol dão Magwe 1-0 GFA, e a tabela da RSSSF fecha igual"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
RETOMADA: dict = {}
AWD_SEM_GOLS: set = set()
SEM_DATA_RODADA: dict = {}
VICE: dict = {}
LISTA_WIKI: dict = {}
TABELA_RSSSF: dict = {
    "2007/08": "a tabela da RSSSF é incoerente e entra como publicada (decisão do Guilherme de 23/12/2026): os clubes têm "
               "de 9 a 13 jogos, o total de jogos é ímpar (151 participações), e a própria RSSSF avisa \"1 more win than "
               "loss; odd number of matches; total goal difference +1\"; o Ministry of Commerce aparece com 5 pontos a "
               "menos (\"[-5]\"); o campeão é o Finance and Revenue, como na lista de campeões",
}
LINHAS_EXTRA: dict = {
    "2004/05": [(16, "Padamya Naga", 15, None, None, None, None, None, None,
                 "a RSSSF dá a linha sem os números (\"Padamya Naga (= Ruby Dragon) ?\"); pela nota da página (\"12 more "
                 "wins than losses, overall goal difference 48\"), 12 derrotas a mais que vitórias e saldo de -48")],
}
# REBAIXAMENTO (parecer da revisão de 30/12/2026): o rebaixado que a tabela não marca (a linha de corte, a nota depois
# da tabela) e o que ela marca mas a temporada seguinte desfaz; temporada -> {clube: (rebaixado ou não, a prova)}
REBAIXAMENTO: dict = {
    "2002/03": {c: (False, "a tabela da RSSSF dá \"Relegated\", mas o clube está na Premier League de 2003/04, que passou "
                           "de 14 para 16 clubes (com o Malikha e o Mining, os 2 primeiros da First Division)")
                for c in ("Tatmadaw", "Ministry of Electric Power")},
    "2012": {c: (True, "rebaixado: abaixo da linha de corte da tabela da RSSSF (\"-----\" depois do 12º), e o clube está "
                       "na MNL-2 de 2013 (RSSSF myan2013: \"MNL-2 New Holland League 2013\")")
             for c in ("Mawyawadi", "Chin United")},
    # D-319 (02/01/2027): abaixo da linha de corte, ficaram na 1ª divisão pela desistência de outro clube: ficam com a
    # marca de rebaixado e a nota (só o salvo por ampliação da liga, como 2002/03, fica sem a marca)
    "2016": {"Southern Myanmar": (True, "11º, abaixo da linha de corte; ficou na 1ª divisão porque o Zeyar Shwe Myay "
                                        "desistiu da temporada de 2017 (RSSSF: \"as Zeyar Shwe Myay withdrew for the 2017 "
                                        "season, Southern Myanmar escaped relegation\"); com a marca pela D-319")},
    "2018": {"Chinland": (True, "11º, abaixo da linha de corte; ficou na 1ª divisão (como Chinland FC) porque o Royal "
                                "Thanlyin renunciou à promoção (RSSSF: \"GFA remained at top level (under new name Chinland "
                                "FC) because Royal ThanLyin renounced on promotion\"); com a marca pela D-319")},
    "2024/25": {"Rakhine United": (True, "11º, abaixo da linha de corte; ficou na 1ª divisão porque só um clube subiu "
                                         "(RSSSF: \"Rakhine United eventually reprieved from relegation as only Yarmanya "
                                         "United were promoted\"); com a marca pela D-319 (não é ampliação da liga nem "
                                         "rebaixamento revogado)")},
}
# o artilheiro da Wikipédia en ("Myanmar National League", Golden Boot, lida em 30/12/2026), a segunda fonte da soma
# dos gols com autor (D-75): temporada -> (jogador, gols)
ARTILHEIRO_WIKI: dict = {
    "2009/10": ("Soe Min Oo", 12), "2010": ("Jean-Roger Lappé-Lappé", 20), "2011": ("Charles Obi", 18),
    "2012": ("Saša Ranković", 20), "2013": ("César Augusto", 20), "2014": ("César Augusto", 26),
    "2015": ("César Augusto", 28), "2018": ("Joseph Mpande", 18), "2019": ("Win Naing Soe", 18),
    "2020": ("Raphael Success", 16), "2022": ("Yan Kyaw Htwe", 14), "2023": ("Bello", 13),
    "2024/25": ("Yan Kyaw Htwe", 13), "2025/26": ("Sa Aung Pyae Ko", 17),
}
# a nota de um jogo (pendência de fonte de 30/12/2026): (temporada, data, mandante, visitante) -> nota; o Soccerway é o
# feed de resultados das páginas, guardado em data/coleta/mya-1/soccerway/<ano>.json (2010, 2011 e 2016)
NOTA_JOGO: dict = {
    ("2010", "2010-09-11", "Shan United", "Zeyar Shwe Myay"): (
        "o Soccerway (M-League 2010) dá o mando trocado (Zeyar Shwe Myay 1-0 Shan United), o que desfaria o par com o Shan "
        "United em casa nos dois jogos; fica o mando da RSSSF e do ogol (nos outros 11 pares repetidos de 2010 o Soccerway "
        "dá o mesmo mando da lista)"),
    ("2016", "2016-08-13", "Ayeyawady United", "Zeyar Shwe Myay"): (
        "placar 3-1 da RSSSF, que fecha a tabela, e do Soccerway (M-League 2016, 21ª rodada, \"Ayeyawady 3-1 Zeyar Shwe "
        "Myay\"); o ogol e a Wikipédia en dão 2-1"),
}
# o artilheiro que a soma dos gols com autor não dá (os autores incompletos) e duas fontes independentes dão com o mesmo
# nome e os mesmos gols (D-75; MYA1-002, revisão de 02/01/2027): a Golden Boot da Wikipédia en (Myanmar National League)
# e a lista de artilheiros do transfermarkt (torschuetzenliste MYA1; saison_id 2016 = 2017, 2018 = 2019, 2025 = 2025/26,
# lida em 02/01/2027): temporada -> [(jogador, clube, gols, fonte)]
_TM = "transfermarkt (M League, torschuetzenliste saison_id {})"
ARTILHEIRO_CONFERE: dict = {
    "2017": [("Keith Martu Nah", "Ayeyawady United", 15,
              "Wikipédia en (Myanmar National League, Golden Boot: Keith Martu Nah e Christopher Chizoba, 15) e "
              + _TM.format(2016) + ": Keith Nah e Christopher Chizoba, 15"),
             ("Christopher Chizoba", "Shan United", 15,
              "Wikipédia en (Myanmar National League, Golden Boot: Keith Martu Nah e Christopher Chizoba, 15) e "
              + _TM.format(2016) + ": Keith Nah e Christopher Chizoba, 15")],
    "2019": [("Win Naing Soe", "Yadanarbon", 18,
              "Wikipédia en (Myanmar National League, Golden Boot: Win Naing Soe, 18) e " + _TM.format(2018) + ": Win Naing "
              "Soe, 18; a soma dos gols com autor das caixas de jogo da Wikipédia en (372 de 389) dá 14 (D-324: as duas "
              "listas independentes batem no número, caso 1)")],
    "2025/26": [("Sa Aung Pyae Ko", "Shan United", 17,
                 "Wikipédia en (Myanmar National League, Golden Boot: Sa Aung Pyae Ko, 17) e " + _TM.format(2025) + ": Sa "
                 "Aung Pyae Ko, 17")],
}
# o 1º da lista de artilheiros do transfermarkt (torschuetzenliste MYA1, lida em 02/01/2027; saison_id N = a temporada
# seguinte: 2017 = 2018, 2021 = 2022, 2024 = 2024/25), a 2ª fonte da soma dos gols com autor (as caixas de jogo da
# Wikipédia en; D-75): temporada -> [(jogador como a soma o escreve, como o transfermarkt escreve, gols)], os empatados
# todos. Fora 2020 e 2023 (a lista do transfermarkt está incompleta) e 2024/25 (a soma cobre menos de 95% dos gols).
# 2018 (D-324, caso 3, 02/01/2027): o transfermarkt dá Mpande e Sylla com 17 e a soma, Mpande com 18 (Sylla 17): o
# jogador confirmado pelas duas fontes fica com o número da soma (importar.py); o Sylla, só do transfermarkt, fica fora
ARTILHEIRO_TM: dict = {
    "2018": [("Joseph Mpande", "Joseph Mpande", 17), ("Sekou Sylla", "Sekou Sylla", 17)],
    "2022": [("Yan Kyaw Htwe", "Yan Kyaw Htwe", 14)],
}
# grafias do mesmo jogador no mesmo clube e na mesma temporada (regra comum de 02/01/2027, D-313; MYA1-001, a lista
# revisao/MYA1/grafias.txt conferida par a par): (temporada, clube) -> {grafia: outra grafia do mesmo jogador}. As que só
# diferem no apóstrofo, no hífen, no espaço e na letra dobrada a chave do importar.juntar_grafias_temporada já junta; aqui
# ficam a letra trocada, a ordem trocada dos nomes estrangeiros e o nome curto (o nome ou o sobrenome que, no clube e na
# temporada, só cabe num jogador). Fica o nome mais completo. Prova dos nomes curtos e das grafias: as caixas de jogo da
# Wikipédia escrevem o mesmo jogador de vários jeitos, e a soma junta bate com a Golden Boot da Wikipédia (2023 Bello 13)
# e com o transfermarkt (2017 Patrick Asare 10; 2024/25 Patrick Ella, o "Patrick Edubat" das caixas, 15). Ficam separados
# (outro nome, nome birmanês curto ou com a ordem trocada, marca de homônimo, sem prova): 2019 Ayeyawady Zaw Lin x Zaw
# Win; 2023 Ayeyawady "Thiha" x Aung Thiha; 2014 Manaw Myay "Kyaw Swar Lin I" x Kyaw Swar Lin; 2019 Southern Myanmar
# Shine Thura x Shine Thuya; 2024/25 Thitsar Arman Aung Pyae Sone x Pyae Sone Aung; 2022 Yangon United "Win Naing Tun P"
# x Win Naing Tun; 2013 Zwekapin Aung Kyaw Oo x Aung Kyaw Zin Oo; os homônimos numerados da Wikipédia (MYA1-003)
_P = "Patrick Edubat"
GRAFIAS: dict = {
    ("2013", "Ayeyawady United"): {"Leandro": "Leandro Duarte"},
    ("2015", "Ayeyawady United"): {"Sim": "Sim Woo Sub"},
    ("2016", "Ayeyawady United"): {"Christipher": "Christopher"},
    ("2018", "Ayeyawady United"): {"Edubat Patrick": _P, "Patrick": _P, "Yan Pai Soe": "Yan Paing Soe"},
    ("2019", "Ayeyawady United"): {"Keith": "Keith Martu Nah", "Rapheal Success": "Success"},
    ("2022", "Ayeyawady United"): {"Yarzar Aung": "Yazar Aung"},
    ("2023", "Ayeyawady United"): {"Aung Thi": "Aung Thiha", "Phyo Than Ko Ko": "Phyo Thant Ko KO",
                                   "Yar Zar Aung": "Yazar Aung"},
    ("2015", "Chin United"): {"Idoko Sunday Mathrew": "Idoko Sunday Mathew"},
    ("2016", "Chin United"): {"Sackie": "Sackie Doe", "Sakie Doe": "Sackie Doe"},
    ("2017", "Chin United"): {"N'Gnan": "N'Gnan Koffi Desmos A K", "N'gnan Koffi": "N'Gnan Koffi Desmos A K"},
    ("2014", "Chinland"): {"Tial Kulh Sam": "Tial Kulh Sum"},
    ("2017", "Chinland"): {"Emenuel": "Emmanuel", "Emmenuel": "Emmanuel", "Emanuel": "Emmanuel", "Mark": "Mark Sekyi"},
    ("2018", "Chinland"): {"Emmanuel": "Omololu Emmanuel", "Than Hteik Aung": "Than Htike Aung"},
    ("2019", "Chinland"): {"Babadunde Abiodun": "Babatunde Abiodun", "Babatunde": "Babatunde Abiodun",
                           "Emmanuel": "Emmanuel Ndueso", "Mung Teih Pau": "Mung Thein Pau"},
    ("2022", "Chinland"): {"Tan Toe Aung": "Than Toe Aung"},
    ("2023", "Chinland"): {"Hein Hte Phyo": "Hein Htet Phyo", "Hein Thet Phyo": "Hein Htet Phyo",
                           "Tha Toe Aung": "Than Toe Aung"},
    ("2024/25", "Dagon Port"): {"Michel": "Guy Michel", "Mogou": "Mogou Constantin", "Myo Set Paing": "Myo Sett Paing",
                                "Myo Satt Paing": "Myo Sett Paing"},
    ("2025/26", "Dagon Port"): {"Guy Micheal": "Guy Michel", "Micheal": "Guy Michel", "Michel": "Guy Michel",
                                "Moukailou": "Kekere Moukailou", "Phoe Thaut Kyar": "Phoe Thauk Kyar"},
    ("2019", "Dagon Star United"): {"Patrick": _P, "Traore": "Traore Alassane"},
    ("2024/25", "Dagon Star United"): {"Suam Lam Mang": "Suan Lam Mang"},
    ("2016", "Hantharwady United"): {"Ivan": "Ivan Carlos"},
    ("2017", "Hantharwady United"): {"Marcio Gomes": "Marcio Gomez", "Mercio Gomes": "Marcio Gomez"},
    ("2018", "Hantharwady United"): {"Joseph": "Joseph Mpande", "Kyaw Zaya": "Kyaw Zeya", "Sekyi Mark": "Mark Sekyi"},
    ("2019", "Hantharwady United"): {"Frederic Pooda": "Pooda Frederic", "Pooda": "Pooda Frederic"},
    ("2020", "Hantharwady United"): {"Emeka": "Francis Emeka"},
    ("2023", "ISPE"): {"Thei Zaw Thiha": "Thein Zaw Thiha"},
    ("2024/25", "ISPE"): {"Saw Sae Ka Paw": "Saw Sae Ka Paw Say", "Than Toe UAng": "Than Toe Aung"},
    ("2013", "Magwe"): {"Almedia": "Almeida"},
    ("2014", "Magwe"): {"Madengue": "Madengue Emmenuel"},
    ("2017", "Magwe"): {"Abdusalam": "Abdulsalam", "Adulsalam": "Abdulsalam", "Adusalam": "Abdulsalam"},
    ("2014", "Manaw Myay"): {"Assalé": "Molo Assalé"},
    ("2022", "Myawady"): {"Thet Pai Ko": "Thet Paing Ko"},
    ("2023", "Myawady"): {"Hein Zayr Min": "Hein Zayar Min", "Hein Zeyar Min": "Hein Zayar Min"},
    ("2015", "Nay Pyi Taw"): {"Soe Thu Rain Tun": "Soe Thurein Tun"},
    ("2015", "Rakhine United"): {"Marcio": "Marcio Santos", "Pyay Moe": "Pyae Moe"},
    ("2016", "Rakhine United"): {"Coutinho": "Andrey Coutinho"},
    ("2018", "Rakhine United"): {"Sunday": "Sunday Mathew", "Sunday Matew": "Sunday Mathew"},
    ("2019", "Rakhine United"): {"Abubaka": "Abubakar"},
    ("2023", "Rakhine United"): {"Traore": "Alassane Traore"},
    ("2024/25", "Rakhine United"): {"Addae": "Addae Joseph", "Joseph": "Addae Joseph"},
    ("2025/26", "Rakhine United"): {"Moustpha": "Moustapha", "Mustapha": "Moustapha"},
    ("2018", "Sagaing United"): {"Friday": "Barnas Friday"},
    ("2019", "Sagaing United"): {"Friday": "Akanmidu Friday", "Dornald Bissa": "Donald Bissa"},
    ("2020", "Sagaing United"): {"Friday": "Barnabas Friday", "Edubat Patick": _P, "Edubat Patrick": _P, "Patrick": _P,
                                 "Ella Patrick Edubat": _P},
    ("2024/25", "Sagaing United"): {"Edubat": _P, "Edubat Patrick": _P, "Patrick": _P},
    ("2025/26", "Sagaing United"): {"Edubat": _P, "Edubat Patrick": _P, "Patrick": _P, "Quansah": "Issac Quansah"},
    ("2013", "Shan United"): {"Song": "Song In-Houng"},
    ("2017", "Shan United"): {"Chiristopher Chizoba": "Christopher Chizoba", "Christopher": "Christopher Chizoba",
                              "Kim Heyon Woo": "Kim Hyeon Woo"},
    ("2018", "Shan United"): {"Christpher Chizoba": "Christopher Chizoba"},
    ("2023", "Shan United"): {"Bello": "Racheen Bello", "Bello R.": "Racheen Bello", "Lin Htt Soe": "Lin Htet Soe",
                              "Ya Yint Aung": "Ye Yint Aung"},
    ("2024/25", "Shan United"): {"Rintaro": "Efrain Rintaro", "Mark Serki": "Mark Sekyi"},
    ("2025/26", "Shan United"): {"Hamilton Jordan": "Jordan Hamilton", "Jordan Hmilton": "Jordan Hamilton"},
    ("2017", "Southern Myanmar"): {"Simeon": "Simeon Hristov", "Simeon Histov": "Simeon Hristov"},
    ("2018", "Southern Myanmar"): {"Alpha Barry": "Alpha Berry", "Berry": "Alpha Berry"},
    ("2024/25", "Thitsar Arman"): {"Augn Tun Tun": "Aung Tun Tun"},
    ("2025/26", "Thitsar Arman"): {"Pyae Soe Aung": "Pyae Sone Aung", "Pyae Sone ung": "Pyae Sone Aung",
                                   "Shine Wanna Aung": "Shine Wunna Aung"},
    ("2017", "Yadanarbon"): {"Partick Asare": "Patrick Asare", "Patrick Asre": "Patrick Asare", "Patrick": "Patrick Asare"},
    ("2023", "Yadanarbon"): {"Ent Maw Oo": "Eant Maw Oo", "Swam Htet": "Swan Htet"},
    ("2024/25", "Yadanarbon"): {"Ti Nyain Min": "Ti Nyein Min"},
    ("2013", "Yangon United"): {"Koné": "Adama Koné"},
    ("2014", "Yangon United"): {"Emerson": "Emerson Luiz"},
    ("2016", "Yangon United"): {"Davit Htan": "David Htan", "Marcel": "Marcelo"},
    ("2017", "Yangon United"): {"Emerson": "Emerson Reis Luiz"},
    ("2018", "Yangon United"): {"Sylla Sekou": "Sekou Sylla"},
    ("2019", "Yangon United"): {"Sylla Sekou": "Sekou Sylla"},
    ("2020", "Yangon United"): {"Barfo": "Ernest Barfo", "Emmanuel": "Emmanuel Uzochukwu", "Shori": "Shori Murata"},
    ("2023", "Yangon United"): {"Valencia": "José Adolfo Valencia", "Oakkar Naing": "Okkar Naing",
                                "Sylla Sekou": "Sekou Sylla"},
    ("2024/25", "Yangon United"): {"Oakkar Naing": "Okkar Naing", "Okkar Niang": "Okkar Naing"},
    ("2025/26", "Yangon United"): {"Blamo Weaah": "Blamo Weah", "Myo Satt Paing": "Myo Sett Paing"},
    ("2013", "Zeyar Shwe Myay"): {"Chukwazu": "Chukwuazu"},
    ("2014", "Zeyar Shwe Myay"): {"Chukwuazu": "Chukwuazu Basil"},
    ("2016", "Zeyar Shwe Myay"): {"Victor": "Victor Coto"},
    ("2015", "Zwekapin United"): {"Zivkovic": "Tihomir Zivkovic"},
    ("2017", "Zwekapin United"): {"Donal Bissa": "Donald Bissa"},
    ("2018", "Zwekapin United"): {"Matsumoto Ken": "Ken Matsumoto"},
    ("2019", "Zwekapin United"): {"Ken": "Ken Matsumoto", "Outching Yassan": "Yassan", "Yassaun": "Yassan"},
}
# a cidade da época do mesmo clube (D-29 a, regra (g) do recado de 02/01/2027): clube -> [(1º ano, último ano, cidade,
# prova)], na observação da classificação. O Kanbawza (hoje Shan United) jogou a Premier League de Rangum em Yangon e foi
# levado para Taunggyi na criação da MNL, em 2009 (clubes_mya.py)
CIDADE_EPOCA: dict = {
    "Shan United": [(1995, 2008, "Yangon", "o Kanbawza, fundado em Yangon em 2003 e levado para Taunggyi na criação da MNL "
                                           "(2009), com o mesmo dono; RSSSF myanfound: \"Shan United FC (Taunggyi) [founded "
                                           "as Kanbazwa FC (Taunggyi)]\"; Wikipédia en, Shan United F.C.: \"changed its home base "
                                           "from Yangon to Taunggyi\"")],
}
