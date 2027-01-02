"""Correções e casos especiais da liga da Síria, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo que a RSSSF não marca: chave (temporada, mandante, visitante) -> {"gm", "gv" (o
  placar dado), "campo" (o de campo), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
- WIKI_CORRIGE: casas da matriz de resultados da Wikipédia com o clube trocado (2010/11, os jogos da liga vêm dela).
- ARTILHEIRO_RSSSF: o artilheiro publicado na página da RSSSF de cada temporada.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("1999/00", 1): ("Horriya     awd Jabala      [abandoned at 0-1 in 88' due to crowd trouble; \n"
                     "  [Ousama Al-Basha (19')]    score awarded as 0-1]",
                     "Horriya     awd Jabala      [awarded 0-1; abandoned at 0-1 in 88' due to crowd trouble]\n"
                     "  [Ousama Al-Basha (19')]",
                     "3ª rodada: o jogo abandonado aos 88 minutos com 0-1 tem a nota continuada na coluna da direita da "
                     "linha de baixo (\"score awarded as 0-1\"); fica dado 0-1 ao Jabala, como a tabela da RSSSF conta"),
    ("2004/05", 1): ("Abdulfattah Al-Agha 76}", "Abdulfattah Al-Agha 76]",
                     "1ª rodada, Al-Ittihad 5-0 Al-Horriya: a lista dos autores fecha com \"}\" no lugar de \"]\" (sem a "
                     "troca, a leitura dos autores seguia pelas linhas de baixo)"),
    ("2008/09", 1): ("Hottin     awd Ittihad    [abandoned at 0-3; result stood]",
                     "Hottin     0-3 Ittihad    [abandoned at 0-3; result stood]",
                     "10ª rodada: o jogo abandonado com 0-3 vem com \"awd\" e sem o \"awarded\"; a nota diz que o resultado "
                     "ficou (\"result stood\"): fica 0-3"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
# temporadas retomadas no ano seguinte: temporada -> (primeira rodada da retomada, motivo)
RETOMADA: dict = {}
# o ano da data da RSSSF errado pela janela da temporada (a página dá só o dia e o mês): (temporada, data lida,
# mandante, visitante) -> (data certa, a prova)
DATA_CORRIGE: dict = {
    ("2010/11", "2010-09-24", "Al-Jaish de Damasco", "Al-Shorta de Damasco"): (
        "2011-09-24", "a final pela vaga na Copa da AFC é de setembro de 2011, depois do cancelamento da liga (a RSSSF dá "
                      "\"First Leg [Sep 24]\" sem o ano; a Wikipédia en: \"24 September 2011\")"),
    ("2010/11", "2010-09-26", "Al-Shorta de Damasco", "Al-Jaish de Damasco"): (
        "2011-09-26", "a final pela vaga na Copa da AFC é de setembro de 2011, depois do cancelamento da liga (a RSSSF dá "
                      "\"Second Leg [Sep 26]\" sem o ano; a Wikipédia en: \"26 September 2011\")"),
}
AWD_SEM_GOLS: set = set()
# a nota do intervalo da rodada que a página escreve com um dia que não existe (D-228; SYR1-004, revisão de 02/01/2027):
# (temporada, intervalo da página) -> nota. 1998/99, 17ª rodada "[Feb 31-Mar 2]": o intervalo que a página garante é o
# entre as rodadas vizinhas (a 16ª em 18 e 19/02, a 18ª em 4 e 5/03)
NOTA_INTERVALO: dict = {
    ("1998/99", "Feb 31-Mar 2"): "data entre 20/02 e 03/03 (a página escreve [Feb 31-Mar 2], dia que não existe; a 16ª "
                                 "rodada foi em 18 e 19/02 e a 18ª em 4 e 5/03)",
}
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
# o vice da lista de campeões trocado por outra fonte: temporada -> (vice, motivo)
VICE: dict = {}
# o artilheiro publicado na página da RSSSF ("Topscorer: Nidal Kdaymati (Teshrin) 15 goals"; "Topscorers: 1.Haytham
# Kajjo (Al-Jihad) 22"): temporada -> [(jogador, clube, gols)]. Vale sobre a soma dos gols com autor (em 2000/01 a soma
# dá 19 ao Kajjo; a página não tem os autores de todos os jogos dele). O de 1974/75 ("15 Fawez Shaharli") fica de fora,
# sem o clube.
ARTILHEIRO_RSSSF: dict = {
    "1987/88": [("Mahmoud Al-Sayed", "Al-Ittihad de Alepo", 12)],
    "1988/89": [("Nidal Kdaymati", "Teshrin", 15)],
    "1989/90": [("Abdulhalim Birini", "Homs Al-Fidaa", 13)],
    "1990/91": [("Osman Bawarshi", "Al-Wahda de Damasco", 12)],
    "1991/92": [("Mohamed Afash", "Al-Ittihad de Alepo", 19)],
    "1995/96": [("Momen Khalaf", "Al-Foutoua", 16)],
    "1996/97": [("Aref Agha", "Hottin", 24)],
    "1998/99": [("Haytham Kajjo", "Al-Jihad", 18)],
    "1999/00": [("Aref Al-Agha", "Hottin", 21)],
    "2000/01": [("Haytham Kajjo", "Al-Jihad", 22)],
    "2003/04": [("Rajaa Rafe", "Al-Ahli de Damasco", 24)],
}
# a 2ª fonte do artilheiro da RSSSF (D-75; SYR1-003, revisão de 02/01/2027): a "List of Syrian Premier League top
# scorers" da Wikipédia en (lida em 02/01/2027; cópia em data/coleta/syr-1/wikipedia/en_list_top_scorers.txt), que vem de
# outra linhagem (aljazeraclub.com) e diverge da RSSSF em 5 temporadas: temporada -> (jogador e clube como a Wikipédia
# escreve, gols). Fica o artilheiro só onde os gols batem; nos outros, a observação da edição dá as duas
ARTILHEIRO_WIKI_RSSSF: dict = {
    "1987/88": ("Mahmoud al-Sayed (Al-Ittihad)", 11),
    "1988/89": ("Nidal Qdemati (Tishreen)", 15),
    "1989/90": ("Abdulhalim Berini (Al-Wathba)", 13),
    "1990/91": ("Othman Bawarshi (Al-Wahda)", 11),
    "1991/92": ("Mohammad Nasser Afash (Al-Ittihad)", 19),
    "1995/96": ("Mo'men Khalaf (Al-Fotuwa)", 17),
    "1996/97": ("Aref Al Agha (Hutteen)", 25),
    "1998/99": ("Haytham Kajjo (Al-Jihad)", 18),
    "1999/00": ("Aref Al Agha (Hutteen)", 21),
    "2000/01": ("Haytham Kajjo (Al-Jihad)", 22),
    "2003/04": ("Raja Rafe (Al-Majd)", 21),
}
# casas da matriz de resultados da Wikipédia com o clube trocado: (temporada, mandante, visitante na matriz) ->
# (mandante, visitante certos, motivo)
WIKI_CORRIGE: dict = {
    ("2010/11", "Al-Shorta de Damasco", "Al-Nawair"): (
        "Al-Shorta de Damasco", "Al-Taliya",
        "a matriz dá ao Al-Nawair 16 jogos (com um 1-3 fora contra o Al-Shorta) e ao Al-Taliya 14, e as tabelas da RSSSF e "
        "da Wikipédia dão 15 a cada um: com o 3-1 do Al-Shorta contra o Al-Taliya, as duas fecham (Al-Nawair 4-8-3, "
        "16-15; Al-Taliya 3-5-7, 12-21); os dois são de Hama e o Al-Nawair já tem o 1-1 com o Al-Shorta em casa"),
}
TABELA_RSSSF: dict = {
    "1979/80": "quadrangular final: a RSSSF dá 8 pontos ao Al-Horriya com 2 vitórias, 2 empates e 2 derrotas (seriam 6; os "
               "jogos da tabela de confrontos fecham as vitórias, os empates e os gols); fica o número da RSSSF, sem "
               "explicação (a ordem não muda)",
}
# REBAIXAMENTO (parecer da revisão de 30/12/2026): o rebaixado que a tabela não marca (a nota depois da tabela) e o que
# ela marca mas a página desfaz; temporada -> {clube: (rebaixado ou não, a prova)}. O clube que não está na
# classificação (1994/95: só os 3 primeiros; os excluídos e os desistentes, fora da tabela) entra no fim, sem os números e
# sem a posição (regra (e) do recado de 02/01/2027: nenhum número inventado; SYR1-001, SYR1-002).
REBAIXAMENTO: dict = {
    "1974/75": {"Al-Nidal": (True, "rebaixado na repescagem (RSSSF: \"Promotion/Relegation Playoff\"; \"NB: Al-Qadisiya "
                                   "promoted, Al-Nidal relegated\"); não está na liga de 1975/76")},
    # SYR1-002: a liga tinha 12 clubes ("League extended from 12 to 14 clubs"); os dois ficam sem a posição, no fim
    "1994/95": {"Homs Al-Fidaa": (True, "rebaixado; posição não conhecida (a RSSSF só dá o campeão e o rebaixamento: "
                                        "\"Relegated: Al Wathba and Al Jazira\"; a liga tinha 12 clubes); não está na liga "
                                        "de 1995/96"),
                "Al-Jazira de Hasaka": (True, "rebaixado; posição não conhecida (a RSSSF só dá o campeão e o rebaixamento: "
                                              "\"Relegated: Al Wathba and Al Jazira\"; a liga tinha 12 clubes); não está "
                                              "na liga de 1995/96")},
    "1997/98": {c: (True, "rebaixado (a Wikipédia ar, artigo da temporada: \"الهابط: نادي الشعلة، نادي اليقظة\"; a RSSSF não "
                          "marca, mas dá \"Promoted: Al-Shorta (Aleppo) and Al-Wahda (Damascus)\" e os dois não estão na liga "
                          "de 1998/99)") for c in ("Al-Yaqaza", "Al-Shoulah")},
    "1998/99": {"Al-Shorta de Alepo": (True, "rebaixado (RSSSF, depois da tabela: \"Relegated: Al-Shourta (Aleppo) and "
                                             "Al-Mayadin\"; \"NB: relegation is decided taking into account the points "
                                             "in the youth league as well\"); não está na liga de 1999/00"),
                "Al-Mayadin": (True, "rebaixado (RSSSF, depois da tabela: \"Relegated: Al-Shourta (Aleppo) and "
                                     "Al-Mayadin\"); não está na liga de 1999/00")},
    # SYR1-001: os dois excluídos depois da 21ª rodada, com os jogos anulados, foram rebaixados (D-18)
    "2001/02": {"Al-Jihad": (True, "excluído depois da 21ª rodada e rebaixado; jogos anulados (RSSSF: \"were excluded from "
                                   "the championship and their matches annulled after round 21\"; \"both teams are "
                                   "relegated and all their matches declared void\"; na exclusão: 21 jogos, 8-8-5, 30-24, "
                                   "32 pontos, \"Relegated\"); sem os números (os jogos anulados ficam fora)"),
                "Teshrin": (True, "excluído depois da 21ª rodada e rebaixado; jogos anulados (RSSSF: \"were excluded from "
                                  "the championship and their matches annulled after round 21\"; \"both teams are "
                                  "relegated and all their matches declared void\"; na exclusão: 21 jogos, 3-8-10, 22-38, "
                                  "17 pontos, \"Relegated\"); sem os números (os jogos anulados ficam fora)")},
    "2002/03": {"Al-Shorta de Damasco": (True, "rebaixado (a Wikipédia ar, artigo da temporada: \"الهابط: نادي الشرطة\"; a "
                                               "RSSSF não marca, mas o clube é o último da tabela e não está na liga de "
                                               "2003/04)")},
    # D-319 (02/01/2027): rebaixados em campo que ficaram pela desistência de outros ficam com a marca e a nota
    "2011/12": {c: (True, "rebaixado em campo (\"Relegated\" na tabela da fase do rebaixamento); ficou na 1ª divisão "
                          "porque outros não entraram em 2013 (RSSSF: \"NB: Hottin, Nwa'ir and Teshrin remained at top level "
                          "while Foutoua and Horriya do not enter the 2013 season due to the civil war in the country\"); "
                          "com a marca pela D-319")
                for c in ("Hottin", "Al-Nawair", "Teshrin")},
    # SYR1-001: o Umayya desistiu do grupo 1 e foi rebaixado (RSSSF: "-.Umayya withdrew Relegated")
    "2015/16": {"Umayya": (True, "desistiu (grupo 1 da primeira fase) e foi rebaixado (RSSSF: \"-.Umayya withdrew "
                                 "Relegated\"); sem os números (os jogos dele não estão na página)")},
}
# grafias do mesmo jogador no mesmo clube e na mesma temporada com uma letra trocada, a mais ou a menos (regra comum de
# 02/01/2027, D-313; SYR1-008, a lista revisao/SYR1/grafias.txt conferida par a par): (temporada, clube) -> {grafia: outra
# grafia do mesmo jogador}. As diferenças só de apóstrofo, "Al-", hífen, espaço, letra dobrada e "Ahmad"/"Ahmed" a
# chave do importar.juntar_grafias_temporada já junta. Ficam separados (outro nome ou sem prova): 2003/04 Al-Foutoua
# Amer x Maher Al-Dlimi; 2004/05 Al-Foutoua Ahmed x Mahmoud Al-Khaled; 2002/03 Al-Horriya "Mohannad Sheikh" x "Mohannad
# Sheikh Deeb"; 1998/99 Al-Ittihad Mohamed Hammo x Mohamed Hammoud; 2000/01 Al-Shorta de Alepo Ahmed x Amer Al-Ali;
# 1999/00 Al-Mouhafaza Mohamed Za'al x Mohamed Zaghal; 1998/99 Al-Wahda "Jamal Mao" x "Jamal Maoud"; 2004/05 Jabala
# "David" x "David Kabore"; 1998/99 Teshrin "Al-Youssouf" x "Mohamed Al-Youssouf"; Umayya Samer Hamada x Samer Hammadi
# (os dois nomes em 2001/02, 2002/03 e 2003/04); 2003/04 Umayya Saeed x Samer Al-Yaziji
GRAFIAS: dict = {
    ("1998/99", "Al-Horriya"): {"Mahmoud Rahin": "Mahmoud Rahim"},
    ("1998/99", "Al-Jaish de Damasco"): {"Maher Melki": "Maher Malki", "Yamen Shibli": "Yamen Shebli"},
    ("1998/99", "Al-Jihad"): {"Abdulghani Albulrazzaq": "Abdulghani Abdulrazzaq", "Jomarad Moussa": "Jomrad Moussa"},
    ("1998/99", "Al-Shorta de Alepo"): {"Wahid Owayyes": "Wahid Oways"},
    ("1998/99", "Al-Wahda de Damasco"): {"Mahmoud Mahmakli": "Mahmoud Mahmalji"},
    ("1998/99", "Teshrin"): {"Ussama Zouzou": "Oussama Zouzou"},
    ("1999/00", "Al-Ahli de Damasco"): {"Ammar Anraout": "Ammar Arnaout"},
    ("1999/00", "Al-Ittihad de Alepo"): {"Ali Sheikh-Dib": "Ali Sheikh-Deeb"},
    ("1999/00", "Al-Jaish de Damasco"): {"Nouhad Hajj-Moustapha": "Nouhad Hajj-Mustapha"},
    ("1999/00", "Al-Jihad"): {"MGhanem Shabo": "Ghanem Shabo", "Qazzafi Esmat": "Qazzafi Ismat"},
    ("1999/00", "Al-Karama"): {"Ahmad Ghreir": "Ahmad Gharir", "Hossam Janiat": "Hossam Janian"},
    ("1999/00", "Al-Wahda de Damasco"): {"Assa'ad Zahalik": "Assa'ad Zahaliq"},
    ("1999/00", "Homs Al-Fidaa"): {"Ayyad Mondo": "Ayyad Mando"},
    ("1999/00", "Hottin"): {"Afi Taha": "Ali Taha"},
    ("1999/00", "Teshrin"): {"Fouad Rimawi": "Fouad Rihawi", "Salam Baraka": "Salem Baraka"},
    ("2000/01", "Al-Ittihad de Alepo"): {"Mohamed Shaikhali": "Mohamed Sheikhali",
                                         "Youssouf Sheikh Al-Ashrah": "Youssouf Sheikh Al-Ashra"},
    ("2000/01", "Al-Jaish de Damasco"): {"Massa'ab Mohamed": "Mossa'ab Mohamed"},
    ("2000/01", "Al-Jihad"): {"Hytham Kajjo": "Haytham Kajjo"},
    ("2000/01", "Al-Shorta de Alepo"): {"Mohamed Bou-Dakka": "Mohamed Bou-Daqqa"},
    ("2000/01", "Al-Shorta de Damasco"): {"Khaled Akla": "Khaled Aqla", "Samer Bestanli": "Samer Bastanli"},
    ("2000/01", "Al-Yaqaza"): {"Ahmed Jada'ane": "Ahmed Jada'an"},
    ("2000/01", "Homs Al-Fidaa"): {"Ayyad Mado": "Ayyad Mando", "Fouad Al-Masry": "Fouad Al-Masri",
                                   "Nader Jokhdar": "Nader Jokhadar"},
    ("2000/01", "Hottin"): {"Salim Jablawi": "Salim Jabalawi"},
    ("2001/02", "Al-Ahli de Damasco"): {"Raja Fafe'e": "Raja Rafe'e", "Raja Nafe'e": "Raja Rafe'e"},
    ("2002/03", "Al-Ahli de Damasco"): {"Mahmoud Majmalji": "Mahmoud Mahmalji", "Raja Nafe'e": "Raja Rafe'e",
                                        "Samer Awadh": "Samer Awad"},
    ("2002/03", "Al-Karama"): {"Adbulqader Al-Rifayi": "Abdulqader Al-Rifayi"},
    ("2002/03", "Al-Yaqaza"): {"Mohammd Al-Hamad": "Mohamed Al-Hamad"},
    ("2002/03", "Qardaha"): {"Ammar Shemail": "Ammar Shemali", "Samer Ouyoun Al-Sood": "Samer Ouyoun Al-Soud"},
    ("2003/04", "Al-Foutoua"): {"Ahmed Al-Khala": "Ahmed Al-Khaled", "Saeed Anzoun": "Saeed Zanzoun"},
    ("2003/04", "Al-Horriya"): {"Firas Al-Tit": "Firas Al-Teet"},
    ("2003/04", "Al-Jihad"): {"Mouqaffaq Al-Hussein": "Mouwaffaq Al-Hussein", "Qazzadi Ismat": "Qazzafi Ismat"},
    ("2004/05", "Al-Ahli de Damasco"): {"Adulhadi Hariri": "Abdulhadi Hariri", "Samer Awad": "Samer Awadh"},
    ("2004/05", "Al-Foutoua"): {"Ali Shaeikh-Deeb": "Ali Sheikh-Deeb", "Ali Sheikh-Dib": "Ali Sheikh-Deeb"},
    ("2004/05", "Al-Ittihad de Alepo"): {"Abdulqader Jubayli": "Abdulqader Jbeili", "Madio Konate": "Madio Konati"},
    ("2004/05", "Al-Jaish de Damasco"): {"Mohamed Zayno": "Mohamed Zeyno", "Mohamed Zeino": "Mohamed Zeyno"},
    ("2004/05", "Al-Shorta de Damasco"): {"Yazen Al-Sayyed": "Yazan Al-Sayyed"},
    ("2004/05", "Al-Taliya"): {"Firas Qasoush": "Firas Qashoush"},
    ("2004/05", "Hottin"): {"Salim Abalawi": "Salim Jabalawi"},
    ("2004/05", "Qardaha"): {"Idriss Darwsihe": "Idriss Darwishe", "Ilia Mihai": "Ilie Mihai"},
    ("2004/05", "Umayya"): {"Riyadh Shaqra": "Riyad Shaqra"},
}
# a cidade da época do mesmo clube (D-29 a, regra (g) do recado de 02/01/2027): clube -> [(1º ano, último ano, cidade,
# prova)], na observação da classificação. A RSSSF põe o Al-Jazira em Damasco em 2009/10 e 2010/11 (o mesmo clube de
# Al-Hasakah: a Wikipédia en liga o "Al-Jazeera" dessas temporadas ao Al-Jazeera SC de Al-Hasakah; clubes_syr.py)
CIDADE_EPOCA: dict = {
    "Al-Jazira de Hasaka": [(2009, 2010, "Damasco", "RSSSF syr2010 e syr2011: \"Al-Jazira ... [Damascus]\"")],
}
