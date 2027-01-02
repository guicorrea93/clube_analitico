"""Correções e casos especiais da liga do Catar, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (ano em que a temporada
  termina, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (ano em que a temporada termina, nome no ogol) ->
  {"clube": clube certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo: chave (ano em que a temporada termina, mandante, visitante) -> {"gm", "gv" (o
  placar dado), "campo" (o de campo, quando o ogol tem outro), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando, data ou hora errados: chave (ano em que a temporada termina, data no
  ogol, mandante e visitante no ogol) -> {"mandante", "visitante", "gm", "gv", "data", "hora" (os que mudam), "motivo"};
  "data_ordem" guarda a data antiga só para a ordem dos jogos (o partida_id não muda); sem campo a mudar, só a observação
  com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por ano em que a temporada termina.
- DATA_QSL: temporadas em que a data (e a hora) de cada jogo vem do site da liga (qsl.qa), com o motivo.
- ARTILHEIRO_PUBLICADO: o artilheiro publicado pela RSSSF, nas temporadas até 2001/02 sem a soma dos gols com autor
  (menos de 95% dos gols com autor); de 2002/03 a 2005/06 vale a soma, e de 2008/09 em diante a lista oficial do qsl.qa
  (importar.artilheiro); o publicado diferente fica na observação (ARTILHEIRO_DIFERENTE).

D-228 (25/12/2026) não está aqui: a regra vale para todo jogo da RSSSF em rodada de vários dias (importar.d228).

Revisão de 26/12/2026 (QAT1): NOMES_JOGADOR (as grafias da RSSSF do mesmo jogador no mesmo clube, QAT1-005),
SEM_ARTILHEIRO (QAT1-004), ARTILHEIRO_IGUAL (QAT1-003), OBS_CLASSIFICACAO (QAT1-013); o rebaixado no playoff contra a
2ª divisão sai da linha "NB: X promoted, Y relegated" da página (fontes.rsssf_playoff, QAT1-001).
Revisão de 29/12/2026: RC5-342 (mais grafias do mesmo jogador no NOMES_JOGADOR, só com prova; o apelido entre aspas
simples vira parênteses em ler_rsssf.texto) e a data do Qatar SC x Al-Khor de 2010/11 pelo qsl.qa (JOGO_CORRIGE).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    (2011, 1): ("   Al-Ahli       22   4  3 15", "12.Al-Ahli       22   4  3 15",
                "a RSSSF (qat2011) deixa o Al-Ahli sem posição, empatado em pontos com o Al-Siliya (11º): os dois jogaram o "
                "desempate do rebaixamento (\"Playoff against Relegation\"); sem o número a linha não é lida"),
}
OGOL_CORRIGE: dict = {}

_WIKI = "a tabela de resultados da Wikipédia en ({t} Qatar Stars League)"
AWD = {
    (2026, "Al-Shamal", "Qatar SC"): {
        "gm": 3, "gv": 0, "campo": (0, 2),
        "motivo": "jogo marcado \"DA\" (decisão administrativa) no calendário do ogol; " + _WIKI.format(t="2025–26") +
                  " dá 3-0 com a nota \"Original match ended 0–2, but due to a regulatory violation by Qatar (fielding an "
                  "ineligible foreign player), Al-Shamal's protest was accepted and the result was overturned to a 3–0 "
                  "administrative win for Al-Shamal\" (Al Jazeera, 19/04/2026)"},
    (2026, "Qatar SC", "Al-Wakrah"): {
        "gm": 3, "gv": 0, "campo": (1, 4),
        "motivo": "jogo de 03/04/2026 marcado \"DA\" (decisão administrativa) no calendário do ogol; a tabela de resultados "
                  "da Wikipédia en (2025–26 Qatar Stars League) dá o 1-4 de campo, mas a tabela final da RSSSF e a da própria "
                  "Wikipédia (Qatar SC 9-5-8, 34-32; Al-Wakrah 7-6-9, 32-36) só fecham com 3-0 para o Qatar SC"},
}

# D-246 (26/12/2026): jogos da RSSSF com o dia marcado "?" na página ("[Jan 2?]"): fica o dia, com a nota. Chave (fim,
# data lida, mandante, visitante); nenhuma outra fonte tem 2000/01 (o ogol e o qsl.qa começam depois)
DATA_INCERTA = {
    (2001, "2001-01-02", "Al-Ahli de Doha", "Al-Rayyan"),
}
# D-259 (bloco de regras comuns, 30/12/2026): jogo suspenso e completado depois, do minuto em que parou, é um jogo só, com
# o placar final, a data do início e a nota. Chave (fim, data do ogol, mandante, visitante) -> (data do início, minuto em
# que parou). qat2022, Round 13: "Rayyan abd Wakra [abandoned at 1-0 in 45' after Ousmane Coulibaly (Wakra) suffered heart
# attack]" em 08/01 e "[Jan 10] Rayyan 3-0 Wakra [remaining 46']"; o ogol dá o 3-0 em 10/01/2022, 17:30 (a hora do recomeço)
SUSPENSO = {
    (2022, "2022-01-10", "Al-Rayyan", "Al-Wakrah"): ("2022-01-08", 45),
}
JOGO_CORRIGE = {
    (2010, "2009-09-25", "Al-Kharaitiyat", "Al-Sadd"): {
        "mandante": "Al-Sadd", "visitante": "Al-Kharaitiyat",
        "motivo": "o ogol dá o Al-Kharaitiyat mandante; a RSSSF (qat2010) e " + _WIKI.format(t="2009–10") + " dão Al-Sadd "
                  "1-1 Al-Kharaitiyat (o Al-Kharaitiyat 0-2 Al-Sadd é o do returno)"},
    (2011, "2010-09-20", "Al-Khor", "Qatar SC"): {
        "gm": 3,
        "motivo": "o ogol dá 2-5; " + _WIKI.format(t="2010–11") + " dá 3-5, e com ele o Al-Khor e o Qatar SC fecham com a "
                  "tabela da RSSSF (a RSSSF não tem os jogos desta temporada)"},
    (2012, "2012-02-18", "Al-Gharafa", "Al-Wakrah"): {
        "gm": 2,
        "motivo": "o ogol dá 3-1; " + _WIKI.format(t="2011–12") + " dá 2-1, e com ele o Al-Gharafa e o Al-Wakrah fecham "
                  "com a tabela da RSSSF (a RSSSF não tem os jogos desta temporada)"},
    (2012, "2011-10-30", "Umm Salal", "Al-Ahli de Doha"): {
        "mandante": "Al-Ahli de Doha", "visitante": "Umm Salal", "gm": 3, "gv": 1,
        "motivo": "o ogol dá Umm Salal 1-3 Al-Ahli (rodada 6) e Umm Salal 3-0 Al-Ahli (rodada 17), o Umm Salal mandante nos "
                  "dois; o transfermarkt (gesamtspielplan 2011), o qsl.qa (Week 6, Al Ahli 3 - 1 Umm Salal, 30/10/2011) e "
                  + _WIKI.format(t="2011–12") + " (AHL_UMM 3–1) dão o Al-Ahli mandante"},
    (2012, "2011-09-25", "Qatar SC", "El Jaish"): {
        "data": "2011-09-24",
        "motivo": "o ogol dá 25/09/2011; o transfermarkt e o qsl.qa (Week 2, 24/09/11 20:30) dão 24/09/2011 (o dia seguinte "
                  "nos jogos da noite)"},
    # revisão de 26/12/2026, QAT1-008: o ogol dá o Al-Sailiya mandante nos dois jogos do par; o qsl.qa (arquivo 2009/2010,
    # Week 8: "Al Kharaitiyat 1 - 1 Al Sailiya", 23/11/2009; Week 19: "Al Sailiya 0 - 0 Al Kharaitiyat", 20/02/2010) e a
    # matriz da Wikipédia en (match_KHA_SAI=1–1, match_SAI_KHA=0–0) dão o Al-Kharaitiyat mandante no 1-1; a RSSSF
    # (qat2010) dá o contrário nos dois ("Siliya 1-1 Khritiyat" em 23/11, "Khritiyat 0-0 Siliya" em 20/02)
    (2010, "2009-11-23", "Al-Sailiya", "Al-Kharaitiyat"): {
        "mandante": "Al-Kharaitiyat", "visitante": "Al-Sailiya",
        "motivo": "o ogol dá o Al-Sailiya mandante nos dois jogos do par (23/11/2009 e 20/02/2010); o site da liga (qsl.qa, "
                  "arquivo 2009/2010, Week 8: Al Kharaitiyat 1 - 1 Al Sailiya) e " + _WIKI.format(t="2009–10") + " (KHA_SAI "
                  "1–1, SAI_KHA 0–0) dão o Al-Kharaitiyat mandante no 1-1; a RSSSF (qat2010) dá o mando ao contrário nos dois "
                  "jogos"},
    # QAT1-011: as 23:00 de 2009/10 (Ramadã: o qsl.qa dá jogos às 21:00 e às 23:00 nas rodadas 1 e 2); onde o ogol e o
    # qsl.qa trocam a hora dos jogos do mesmo dia, fica a do site da liga (o transfermarkt não tem 2009/10)
    **{(2010, d, m, v): {"hora": h, "motivo": f"o ogol dá {o}; o site da liga (qsl.qa, arquivo 2009/2010, {w}) dá {h}"}
       for d, m, v, o, h, w in (
           ("2009-09-12", "Al-Gharafa", "Al-Khor", "21:00", "23:00", "Week 1"),
           ("2009-09-18", "Al-Khor", "Al-Sailiya", "21:00", "23:00", "Week 2"),
           ("2009-09-18", "Al-Sadd", "Al-Ahli de Doha", "23:00", "21:00", "Week 2"),
           ("2009-09-19", "Al-Kharaitiyat", "Al-Rayyan", "21:00", "23:00", "Week 2"),
           ("2009-09-19", "Qatar SC", "Al-Arabi de Doha", "23:00", "21:00", "Week 2"))},
    # QAT1-009: jogo adiado da 1ª rodada; o ogol dá a data da rodada
    (2011, "2010-09-15", "Al-Ahli de Doha", "Al-Gharafa"): {
        "data": "2010-11-14", "hora": "17:30", "data_ordem": "2010-09-15",
        "motivo": "jogo adiado da rodada 1: o ogol dá 15/09/2010, a data da rodada; o site da liga (qsl.qa, arquivo "
                  "2010/2011, Week 1: 2010-11-14 17:30 Al Ahli 1-7 Al Gharafa) e o transfermarkt (gesamtspielplan QSL 2010: "
                  "Sun 14/11/10 Al-Ahli SC 1:7 Al-Gharafa) dão 14/11/2010"},
    # revisão de 29/12/2026 (sem decisão, 2011-0077): sem 3ª fonte, fica a data do site da liga, com a do ogol na nota
    (2011, "2011-02-13", "Qatar SC", "Al-Khor"): {
        "data": "2011-03-13", "hora": "18:00", "data_ordem": "2011-02-13",
        "motivo": "o ogol dá 13/02/2011, a data da rodada 13; o site da liga (qsl.qa, arquivo 2010/2011, Week 13: "
                  "2011-03-13 18:00 Qatar SC 3-1 Al Khor, listado entre os jogos de 12/03 e de 18/03) dá 13/03/2011 (jogo "
                  "adiado?); sem 3ª fonte, fica a do site da liga"},
    (2017, "2016-11-04", "Umm Salal", "Al-Kharaitiyat"): {
        "mandante": "Al-Kharaitiyat", "visitante": "Umm Salal", "gm": 0, "gv": 2, "data": "2016-11-03",
        "motivo": "o ogol dá o Umm Salal mandante nos dois jogos do par (04/11/2016 e 04/02/2017); a RSSSF (qat2017) dá "
                  "Al-Kharaitiyat 0-2 Umm Salal em 03/11/2016"},
}
TABELA_RSSSF: dict = {}   # 2003/04 (o awd no jogo errado) saiu com a QAT1-002

DATA_QSL = {
    2011: "o ogol dá quase sempre uma data só para a rodada inteira (13 das 22 rodadas com todos os jogos no mesmo dia; o "
          "Al-Sadd x Al-Sailiya da rodada 13 no mesmo dia de dois jogos dos dois clubes na rodada 12); o site da liga "
          "(qsl.qa, arquivo da temporada 2010/2011, rodada a rodada) dá a data e a hora de cada jogo, com os 133 placares e "
          "mandos iguais aos do pacote. Entra a data do qsl.qa até 3 dias da do ogol (a mesma semana); com mais (jogo "
          "adiado), ou quando o qsl.qa põe o mesmo clube em dois jogos no mesmo dia, fica a do ogol, com a do qsl.qa na "
          "observação. Conferência em 2011/12 (já corrigida a data do Qatar SC x El Jaish): das 132 datas do qsl.qa, 128 "
          "iguais às do ogol e do transfermarkt; as outras 4 são de jogos adiados ou remarcados (o Al-Sadd 4-1 Al-Arabi de "
          "16/01/2012 e o Al-Duhail 0-1 Al-Sadd de 20/11/2011, confirmados pela Wikipédia en, \"2011–12 Al Sadd SC "
          "season\", com a ficha do Soccerway, aparecem no qsl.qa em 23/10 e 29/11/2011; o Al-Wakrah x Al-Kharaitiyat e o "
          "Al-Rayyan x Al-Gharafa da rodada 7, em 28 e 29/11); em 2011/12 o qsl.qa ainda dá o Al-Ahli mandante contra o "
          "Al-Arabi (12/01/2012; o ogol, o transfermarkt e a Wikipédia dão o Al-Arabi) e Al-Ahli 0-1 El Jaish (09/03/2012; "
          "o ogol, o transfermarkt e a tabela da RSSSF dão 0-2)",
}

# Artilheiros publicados (pendência de fonte de 25/12/2026). Até 2003/04: a lista da RSSSF (tablesq/qattops.html, de
# 2004) e as páginas das temporadas ("Topscorer(s):"), conferidas com a tabela "Top goalscorers" da Wikipédia en
# ("Qatar Stars League", que cita a própria lista da RSSSF e o qsl.qa). De 2008/09 em diante: a lista oficial do qsl.qa
# (arquivo de cada temporada, os 20 primeiros), conferida com a mesma tabela da Wikipédia. Os nomes como na fonte; os
# clubes com o nome de exibição (Al-Esteqlal = Qatar SC, Al-Ittihad = Al-Gharafa). "Wikipédia en igual": a tabela do
# artigo da liga e, de 1986/87 em diante, a caixa do artigo da temporada (data/cache/wiki-qat-1/en_<fim>.txt). Fora,
# por falta de duas fontes iguais: 1973/74, 1976/77 e 1977/78 ("unknown" na RSSSF; só a Wikipédia dá o Mansour Muftah);
# 1979/80 (a RSSSF dá 3 jogadores sem os gols, a Wikipédia 4 com 5 gols); 1991/92 (a lista da RSSSF e a tabela da
# Wikipédia dão o Mubarak Mustafa e o Rabah Madjer com 8; a página da RSSSF da temporada dá o Madjer com 12 e o artigo da
# temporada os dois com 12); 1993/94 (a lista da RSSSF e a tabela da Wikipédia dão o Ahmed Radhi, Al-Wakrah, com 12; o
# artigo da temporada dá o Marquinho Carioca, o Ahmed Daham e o Mahmoud Soufi com 9); 1997/98 (a RSSSF dá o Hussein
# Amouta, o Albouri La e o Claudio, Al-Arabi, com 10; a tabela da Wikipédia os mesmos com 10, o Cláudio no Al-Shamal, e o
# artigo da temporada com 11). De 2008/09 em diante o publicado vem do qsl.qa no importar (qsl_arquivo), sem estar aqui.
_R, _W = "RSSSF (qattops.html)", "Wikipédia en igual"
ARTILHEIRO_PUBLICADO: dict = {
    "1972/73": (_R, [("Awodh Hassan", "Qatar SC", 10)], _W),
    "1975/76": (_R, [("Jamal Al-Khatib", "Qatar SC", 8)], _W),
    "1978/79": (_R, [("Hassan Mattar", "Al-Sadd", 11)], _W),
    "1980/81": (_R, [("Hassan Mattar", "Al-Sadd", 9)], _W),
    "1981/82": (_R, [("Mansour Muftah", "Al-Rayyan", 19)], _W),
    "1982/83": (_R, [("Mansour Muftah", "Al-Rayyan", 10)], _W),
    "1983/84": (_R, [("Mansour Muftah", "Al-Rayyan", 7)], _W),
    "1984/85": (_R, [("Ahmed Yaqoub", "Al-Arabi de Doha", 7)], _W),
    "1985/86": (_R, [("Mansour Muftah", "Al-Rayyan", 22)], _W),
    "1986/87": (_R, [("Hassan Sabela", "Al-Ahli de Doha", 9)], _W),
    "1987/88": (_R, [("Hassan Jowhar", "Al-Sadd", 11)], _W + " (Hassan Jawhar)"),
    "1988/89": (_R, [("Farshad Pious", "Al-Ahli de Doha", 9)], _W),
    "1989/90": (_R, [("Marco Antonio", "Al-Arabi de Doha", 10)], _W + " (Marquinho Carioca)"),
    "1990/91": (_R, [("Mahmoud Soufi", "Al-Gharafa", 10), ("Adel Khamis", "Al-Gharafa", 10),
                     ("Hassan Sabela", "Al-Ahli de Doha", 10)], _W),
    "1992/93": (_R, [("Mubarak Mustafa", "Al-Arabi de Doha", 9)], _W),
    "1994/95": (_R, [("Mohammed Salem Al-Enazi", "Al-Rayyan", 9)], _W),
    "1995/96": (_R, [("Richard Owebukeri", "Al-Arabi de Doha", 16)], _W + " (Ricky Owubokiri); igual à página da "
                "temporada (qat96)"),
    "1996/97": (_R, [("Mubarak Mustafa", "Al-Arabi de Doha", 11), ("Albouri La", "Al-Ahli de Doha", 11)],
                _W + "; a página da temporada (qat97, de antes do fim, com 4 rodadas de jogos) dá Mubarak Mustafa 11 e "
                "Albouri Alah 10"),
    "1998/99": (_R, [("Fabrice Akwa", "Al-Wakrah", 11)], _W),
    "1999/00": (_R, [("Mohammed Salem Al-Enazi", "Al-Rayyan", 14)], _W + "; igual à página da temporada (qat00) e à soma "
                "dos gols com autor (14)"),
    "2000/01": (_R, [("Mamoun Diop", "Al-Wakrah", 14)], _W + "; igual à página da temporada (qat01); a soma dos gols com "
                "autor (90% dos gols) dá o Diop com 13 e o Franck Sitora com 12"),
    "2001/02": (_R, [("Rashid Amran", "Al-Gharafa", 16)], _W + " (Rachid Amrane); a soma dos gols com autor (93% dos gols) "
                "dá o mesmo jogador com 16 (Rachid Omran, em cinco grafias na RSSSF)"),
}
# o publicado que difere do que fica (até 2005/06 fica a soma dos gols com autor, com ao menos 95% dos gols com autor;
# de 2008/09 em diante fica a lista oficial do qsl.qa, e a Wikipédia diferente vai aqui)
ARTILHEIRO_DIFERENTE: dict = {
    "2004/05": "a Wikipédia en dá o Sonny Anderson com 20 (na soma, 24); D-253: fica o número da soma (ao menos 95% dos gols "
               "com autor)",
    "2011/12": "a Wikipédia en dá o Adriano com 18; D-253: fica o número da lista oficial (qsl.qa)",
    "2012/13": "a Wikipédia en dá o Sebastián Soria com 19; D-253: fica o número da lista oficial (qsl.qa)",
    "2021/22": "a Wikipédia en dá o Michael Olunga com 25 (artigo atualizado em 02/03/2022, antes do fim); D-253: fica o "
               "número da lista oficial (qsl.qa)",
}

# Revisão de 26/12/2026, QAT1-005: a RSSSF escreve o mesmo jogador de vários jeitos (qat97 a qat06); nos autores dos gols
# da RSSSF, a grafia do mesmo jogador no mesmo clube vira uma só (a mais frequente, ou a da lista de artilheiros da
# RSSSF). Só os pares de revisao/QAT1/variantes_nomes.txt que são claramente o mesmo jogador (uma letra, a ordem do nome
# e sobrenome do mesmo jogador ou o "Al-"/"El-"); ficam separados os nomes diferentes (Abdulaziz Karim x Hatim, Fahad x
# Saad x Sahan x Fehaid Al-Shammari, Ahmed x Mohamed Alaaeldin, Mohamed Yasser x Nasser, Hussain x Hassan Al-Murri,
# Fahad Al-Kawari x Al-Kaabi, Soud x Masoud Ghanem, Makai x Bakari Kouni, Hisham Zahed x Zayed, Saad Sattam x Sattam
# Al-Shemmari) e a RSSSF x o transfermarkt, de 2011/12 em diante (Meshal x Meshaal Abdullah, Othman Al-Assas x El Assas,
# Ali Mejbel x Majbel Fartous, Abdullah Al-Breik x Abdulla Al-Berik, Mohamed Salem Al-Mal): 6 a 10 anos depois, sem
# prova de que é o mesmo. Chave (clube, grafia) -> nome.
_GRAFIAS = {
    "Al-Ahli de Doha": {
        "Meshal Abdullah": ["Meshal Abdulla", "Meshel Abdullah", "Meshal Abdulllah"],
        "Abdullah Jassem": ["Abdulla Jasem", "Abdullah Jasem"],
        "Youssouf Mounif": ["Youssef Mounif"],
        "Rachid El-Daouodi": ["Rachid Al-Daouodi", "Rachid Daouodi"],
        "Younes Ali": ["Youses Ali"],
        "Albouri Lah": ["Albouki Lah"],
        "Ahmed Rahmeh": ["Ahmed Rahme"],
        # RC5-342: Caló (Carlos Pedro Silva Morais, Cabo Verde): o único "Carlos Pedro" do clube (a lista de estrangeiros
        # da RSSSF qat04: "'Calo' Carlos Pedro Silva Morais (Cape Verde)"; a Wikipédia en, "Caló (footballer)", dá o
        # Al-Ahli de 2002 a 2006); o mesmo nome do Al-Sailiya. "Kalou", "Jose Kalou" e "Jose Carlos Pedro (Kalou)" ficam:
        # o Al-Ahli de 2003/04 tinha dois cabo-verdianos ("Calo" e "José", qat04), sem prova de qual é o "Kalou"
        "Carlos Pedro (Calo)": ["Carlos Pedro", "Carlos Pedro Silva Morais (Calo)"],
    },
    "Al-Arabi de Doha": {
        "Sayyed Bashir": ["Sayyed Al-Bashir", "Sayed Bashir", "Sayyed A-Bashir", "Sayed Al-Baseeir", "Sayed Al-Basheer",
                          "Sayedna Al-Basheer"],
        "Messad Farhan": ["Massad Farhan", "Musad Farhan", "Massaad Farhan"],
        "Mubarak Mustafa": ["Mubarak Mustapha"],
        "Abdulaziz Karim": ["Abdulaziz Kareem"],
        "Naser Kameel": ["Naser Kamil"],
        "Mohamed Salem Al-Mal": ["Mohammed S. Al-Mal"],
        "Mohamed Al-Nassiri": ["Mohamed Al-Nasseri", "Mohammed El Nasiri"],
        "Salman Essa": ["Salman Eissa"],
        "Mohammed Armoumin": ["Mohammed Armoumen"],
        "Fabien Sipot": ["Fabian Sipot"],
    },
    "Al-Gharafa": {
        "Ala'a Hubail": ["Alaa Hubail"],
        "Rachid Omran": ["Omran Rachid", "Imran Rachid", "Rashid Omran", "Rasheed Omran"],
        "Osvaldo Martinez": ["Ozvaldo Martinez"],
        "Osvaldo": ["Ozvaldo"],
        "Kaba Diawara": ["Kapa Diawara"],
        "Mustafa Adam": ["Mustapha Adam", "Mustafa Adem", "Musatafa Adam", "Mostafa Adem"],
        "Fahad Al-Shemmari": ["Fahad Al-Shummeri"],
        "Fehaid Al-Shemmari": ["Fehaid Al-Shummeri"],
        "Saad Al-Shammari": ["Saad Al-Shummeri"],
        "Mujib Hamed": ["Moujib Hamed", "Mujeeb Hamed"],
        "Adel Jadooa": ["Adel Jadoua"],
        "Imad Mohamed": ["Emad Mohammed", "Emad Mohamed"],
        "Elgato": ["Elato"],
        "Djamel Belmadi": ["Djamal Belmadi"],
        "Bilal Mohamed": ["Bilal Mohammed"],
    },
    "Al-Khor": {
        "Rachid Rouki": ["Rachid Roki", "Rashid Rouki", "Rachid Roky", "Rachid Rouky"],
        "Hussein Al-Meri": ["Hussain Al-Merri", "Hussain Al-Murri"],
        "Abdullah Hassan": ["Abdulla Hassan"],
        "Hadi Al-Merri": ["Hadi Al-Murri"],
        "Qusai Munir": ["Qusai Mounir"],
        "Nabil Anwar": ["Nabil M. Anwar"],
        "Walid Mohyeddine": ["Walid Muhyeddin", "Walid Muhiddin", "Walid Muhiddine"],
        "Christiano": ["Christano"],
        "Rinaldo": ["Rimaldo"],
        "Ali Juma": ["Ali Jumaa"],
        "Mohamed Sayyed Adnan": ["Mohammed Sayyed Adnan"],
        # RC5-342: o Younis Mahmoud (Iraque) do Al-Khor de 2004 a 2006; a Wikipédia en dá 19 gols em 2004/05 (18 + 1)
        "Younes Mahmoud": ["Youmes Mahmood"],
    },
    "Al-Rayyan": {
        "Walid Jassem": ["Walid Jasem"],
        "Ali Benarbia": ["Ali Benarabia"],
        "Hussein Ali": ["Hussain Ali"],
        "Gilson Souza": ["Gilson Sousa"],
        "Ali Al-Meri": ["Ali Al-Merri", "Ali Al-Murri"],
        "Fahad Al-Shemmari": ["Fahad Al-Shummeri"],
        "Sahan Al-Shemmari": ["Sahan Al-Shummari"],
        "Abdulrahman Al-Kawari": ["Abdulrahman Al-Kowari"],
        "Alouma Bika": ["Alou Mabika"],
        # RC5-342: Ali Rahma Al-Marri, no Al-Rayyan de 2001 a 2007; a Wikipédia en e o national-football-teams dão 2 gols
        # em 2005/06 (1 + 1)
        "Ali Rahma": ["Ali Rhama", "Ali Rahmeh"],
        # RC5-342: o único Bouchaib do clube em 2003/04 (a lista de estrangeiros da RSSSF qat04: "Bouchaib El-Moubarki
        # (Morocco, from Al-Ahly (Jeddah))"; a lista de artilheiros da página: "Boushaib Lembarki (Al-Rayyan)"); a
        # Wikipédia en (Bouchaib El Moubarki) dá o Al-Rayyan em 2003/04 e de novo depois
        "Boushaib Lembarki": ["Bouchaib El-Moubarki"],
    },
    "Al-Sadd": {
        "Khalfan Ibrahim": ["Khalfan ibrahim"],
        "Carlos Tenorio": ["Carlos Tenerio"],
        "Abdulqader Keita": ["Abdelkader Keita", "Abdulkader Keita", "Abdelgader Keita", "Abbdulqader Keita"],
        "Abdullah Kouni": ["Abdulla Koni", "Abdullah Kooni", "Abdullah Koni"],
        "John Ottaka": ["John Otaka"],
        "Fahad Al-Kowari": ["Fahad Al-Kawari"],
        "Joseph Ogu": ["Joseph Oku"],
        "Mohamed Gholam": ["Mohammed Ghulam"],
        "Youssef Chippo": ["Youssouf Chippo"],
        "Bouchaib El-Mbarki": ["El-Mbarki Boshib", "El-Mbarki Bochoaib", "Boushaib Lembarki", "Bushaib El-Mbarki",
                               "Bou-Shouaib Mbarki", "Bu-Shieb El-Mbarki"],
        "Abdulnasser Al-Obaidly": ["Abdulnasser Al-Obaydli"],
    },
    "Al-Sailiya": {
        # RC5-342: o apelido entre aspas simples fica entre parênteses (ler_rsssf.texto); o "Carlos Pedro" de 2005/06 é o
        # mesmo gol do "Carlos Pedro 'Calo'" na 2ª linha de autores do jogo (qat06, rodada 1: "Carlos Pedro 41pen" e
        # "Carlos Pedro 'Calo' 41pen"); o "Aboubacer 'Titi' Camara" é o único Camara da lista de estrangeiros (qat04)
        "Carlos Pedro (Calo)": ["Carlos Pedro"],
        "Titi Camara": ["Aboubacer Camara (Titi)"],
    },
    "Al-Shamal": {
        "Doaij Nasser": ["Duaij Nasser"],
        "Hashem Redha": ["Hashim Redha"],
        "Qadar Moussa": ["Qadr Moussa"],
    },
    "Al-Wakrah": {
        "Mirghani Al-Zein": ["Meerghani Al-Zein", "Al-Mirghani Al-Zein"],
        "Mamoun Diop": ["Ma'amoun Diop"],
        "Ali Qassem": ["Ali Qassim", "Ali Qasseem"],
        "Soumah Osman": ["Soman Osman", "Sonah Osman", "Somah Osman", "Soumah Othman"],
        "Yousef Ashmi": ["Yousef Ashami"],
        "Hussein Al-Meri": ["Hussein Ali Al-Meri"],
        "Ibrahim Salmeen": ["Ibrahim Salmin"],
        "Jassem Al-Tamimi": ["Jasem Al-Tamimi"],
        "Jassem Saleh": ["Jasem Saleh"],
        "Ahmed Moussa": ["Ahmed Moosa"],
        "Ali Mejbel Fartous": ["Ali Fartoos", "Ali M. Fatoos"],
    },
    "Qatar SC": {
        "Sebastián Soria": ["Sebastián Súria", "Sebastian Suria"],
        "Imad Ali Al-Housni": ["Imad Ali Al-Husni"],
        "Yasser Nazmi": ["Yaser Nazmi"],
        "Jasem Al-Buainain": ["Jasem Abu Al-Ainain"],
        "Hossein Ammouta": ["Hossein Amouta"],
        "Moammar Abdulrabb": ["Moammar Abdurrabb", "Muammar Abdulrab", "Moammar Abdul-Rabb"],
        "Meshal Mubarak": ["Meshel Mubarak"],
        "Juma Moosa": ["Juma Mousa"],
        "Abdullah Ali": ["Abdulla Ali"],
        "Abdullah Al-Hamad": ["Abdulla Al-Hamad"],
        "Radhi Shnaishil": ["Radhi Shenaishil", "Radhi Shnaishel", "Radhi Shneishel"],
    },
}
NOMES_JOGADOR: dict = {(c, g): nome for c, d in _GRAFIAS.items() for nome, gs in d.items() for g in gs}
# QAT1-006: o apelido entre aspas fica entre parênteses ("Jose Carlos Pedro \x93Kalou\x94" e 'Jose Carlos Pedro "Kalou"'
# da RSSSF, qat05; "\x91Calo\x92 Carlos Pedro Silva Morais", qat04); ver importar.nome_jogador

# QAT1-004: sem artilheiro (D-75: duas fontes que se conferem, nome e número); a soma e a Wikipédia vão na observação
SEM_ARTILHEIRO = {
    "2005/06": "a Wikipédia en (2005–06 Qatar Stars League) dá o Carlos Tenorio (Al-Sadd) com 21 (na soma, 19)",
}
# QAT1-003: a soma dos gols com autor confere com a lista publicada (vai na fonte da linha do artilheiro)
ARTILHEIRO_IGUAL = {
    "2002/03": "igual à lista da RSSSF (qattops.html: Rachid Rouki, Al-Khor, 15) e à Wikipédia en (2002–03 Qatar Stars "
               "League: Rachid Rokki, 15)",
}
# QAT1-013: observação de linhas da classificação, chave (ano em que a temporada termina, clube)
_T96 = ("a tabela da RSSSF (qat96, a única com a temporada) tem 71 dos 72 jogos: dá 16 jogos ao Al-Gharafa (4-4-7) e ao "
        "Al-Ahli de Doha (4-2-9), que somam 15 (falta um jogo Al-Ittihad x Al-Ahli)")
OBS_CLASSIFICACAO = {
    (1996, "Al-Gharafa"): _T96,
    (1996, "Al-Ahli de Doha"): _T96,
    (1996, "Al-Khor"): "a tabela da RSSSF (qat96) dá ao Al-Taawon 12 pontos com 3-2-11 (11 pelas vitórias e empates): "
                       "erro da tabela ou bônus, sem outra fonte",
    # saída sem rebaixamento (revisão de 02/01/2027, conferência do rebaixamento)
    (2017, "El Jaish"): "não foi rebaixado: fundiu-se com o Lekhwiya (Al-Duhail) depois da temporada (RSSSF qat2017: "
                        "\"after the season, Lekhwiya and Al-Jaish merged into Al-Duhail\")",
    # D-319 (02/01/2027): o salvo pela ampliação da liga fica sem a marca de rebaixado, com a nota
    (2013, "Al-Sailiya"): "12º e último, abaixo da linha de corte da tabela da RSSSF (qat2013), sem a marca de rebaixado: "
                          "salvo pela ampliação da liga (\"Siliya eventually not relegated as top level was extended to "
                          "14 clubs\"; D-319)",
}
