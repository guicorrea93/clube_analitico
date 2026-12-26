"""Correções e casos especiais da liga do Catar, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (ano em que a temporada
  termina, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (ano em que a temporada termina, nome no ogol) ->
  {"clube": clube certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo: chave (ano em que a temporada termina, mandante, visitante) -> {"gm", "gv" (o
  placar dado), "campo" (o de campo, quando o ogol tem outro), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (ano em que a temporada termina, data no ogol,
  mandante e visitante no ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a
  mudar, só a observação com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por ano em que a temporada termina.
- DATA_QSL: temporadas em que a data (e a hora) de cada jogo vem do site da liga (qsl.qa), com o motivo.
- ARTILHEIRO_PUBLICADO: o artilheiro publicado pela RSSSF, nas temporadas até 2001/02 sem a soma dos gols com autor
  (menos de 95% dos gols com autor); de 2002/03 a 2005/06 vale a soma, e de 2008/09 em diante a lista oficial do qsl.qa
  (importar.artilheiro); o publicado diferente fica na observação (ARTILHEIRO_DIFERENTE).

D-228 (25/12/2026) não está aqui: a regra vale para todo jogo da RSSSF em rodada de vários dias (importar.d228).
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
    (2017, "2016-11-04", "Umm Salal", "Al-Kharaitiyat"): {
        "mandante": "Al-Kharaitiyat", "visitante": "Umm Salal", "gm": 0, "gv": 2, "data": "2016-11-03",
        "motivo": "o ogol dá o Umm Salal mandante nos dois jogos do par (04/11/2016 e 04/02/2017); a RSSSF (qat2017) dá "
                  "Al-Kharaitiyat 0-2 Umm Salal em 03/11/2016"},
}
TABELA_RSSSF = {
    2004: "Os jogos da RSSSF dão ao Al-Sadd 1 gol marcado a mais (39) e ao Al-Khor 1 gol sofrido a mais (26) do que a tabela "
          "da RSSSF e a da Wikipédia en (38 e 25): deve ser um dos dois Al-Sadd x Al-Khor (2-0 em 17/10/2003, com os "
          "autores, e 3-0 em 05/02/2004, sem eles; a RSSSF dá o Al-Sadd mandante nos dois). Sem outra fonte com os jogos, "
          "ficam os da RSSSF.",
}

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
                "autor (90% dos gols) dá o Franck Sitora com 12 e o Diop com 11"),
    "2001/02": (_R, [("Rashid Amran", "Al-Gharafa", 16)], _W + " (Rachid Amrane); a soma dos gols com autor (93% dos gols) "
                "dá o Omran Rachid com 9"),
}
# o publicado que difere do que fica (até 2005/06 fica a soma dos gols com autor, com ao menos 95% dos gols com autor;
# de 2008/09 em diante fica a lista oficial do qsl.qa, e a Wikipédia diferente vai aqui)
ARTILHEIRO_DIFERENTE: dict = {
    "2002/03": "a lista da RSSSF (qattops.html) e a Wikipédia en dão o Rachid Rouki (Al-Khor) com 15; na soma ele tem 10 "
               "(222 dos 226 gols com autor): a lista deve contar outro torneio (o \"Combined Tournament\" da 1ª e da 2ª "
               "divisão)",
    "2004/05": "a Wikipédia en dá o Sonny Anderson com 20 (na soma, 24)",
    "2005/06": "a Wikipédia en dá o Carlos Tenorio (Al-Sadd) com 21 (na soma, 16)",
    "2011/12": "a Wikipédia en dá o Adriano com 18",
    "2012/13": "a Wikipédia en dá o Sebastián Soria com 19",
}
