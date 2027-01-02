"""Correções e casos especiais da liga do Quirguistão, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- CORTE: trechos da página que não entram (temporada -> marcas do começo; o trecho vai até a próxima linha em branco
  tripla).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo que a fonte não marca: chave (temporada, mandante, visitante) -> {"gm", "gv" (o
  placar dado), "campo" (o de campo), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
- NOTA_CLUBE, OBS_LINHA: notas de todas as linhas de um clube e de uma linha da classificação (notas_clube junta as duas).
- REBAIXADO e NAO_REBAIXADO (revisão do rebaixamento, 30/12/2026): temporada -> {clube: nota com a prova}; o
  importar.py (rebaixamento) marca ou desmarca o "rebaixado" da classificação final.
- MANDO_OGOL (pendências de fonte, 30/12/2026): (temporada, data, mandante, visitante na RSSSF) -> o jogo no ogol; o
  mando do ogol onde a lista da RSSSF repete o mando do par (parte2.py, 2013).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("1996", 1): ("METALLURG - AIK  1:0 (55' Farhat Haitbaev)", "Metallurg - AiK  1:0 (Farhat Haitbaev'55)",
                  "o jogo de ouro do título com o minuto antes do nome e os clubes em maiúsculas: no formato das outras "
                  "linhas"),
    ("1998", 1): ("Dinamo S             awd Dinamo A              [awarded, bad conditions for referees' work]",
                  "Dinamo S             awd Dinamo A              [awarded 0-3, bad conditions for referees' work]",
                  "o jogo dado sem o placar: a tabela da Zona Norte só fecha com a vitória do Dinamo Alamedin (o Dinamo "
                  "Sokuluk fica com 1 vitória, 1 empate e 8-41, e o Alamedin com 4 vitórias e 19-24, como na tabela)"),
    ("2007", 1): ("Lokomotiv         awd Aviator-AAL            [awarded 0-0 win to Lokomotiv;\n"
                  "[Jun 27]                                      abandoned at 2-2 in 89' as\n"
                  "Zhashtik-Ak-Altin 2-2 Abdish-Ata              Aviator walked off; annulled]",
                  "Lokomotiv         awd Aviator-AAL            [awarded 0-0 win to Lokomotiv; abandoned at 2-2 in 89' "
                  "as Aviator walked off; annulled]\n[Jun 27]\nZhashtik-Ak-Altin 2-2 Abdish-Ata",
                  "a nota do jogo anulado do Aviator-AAL continua na coluna da direita das duas linhas de baixo, e a "
                  "leitura levava junto o Zhashtik-Ak-Altin 2-2 Abdish-Ata de 27/6 (com ele, os 144 jogos)"),
    ("2003", 1): ("Ak Bula 0-3 RUOR    [awraded]", "Ak Bula 0-3 RUOR    [awarded]",
                  "\"awraded\" no lugar de \"awarded\" (o jogo dado, como os outros da fase final com placar 3-0)"),
    ("2008", 1): ('Championship Playoff ("Golden Match") [stadion Spartak, Bishkek; Oct 26]',
                  'Golden Match [Oct 26]',
                  "o título do jogo de ouro do título (no estádio Spartak, em Bishkek) passa da largura que a leitura "
                  "aceita para título"),
}
CORTE: dict = {}
# os jogos dados que a página não lista um a um: temporada -> {"jogos": [(mandante, visitante, gm, gv)], "nota" (o texto
# da RSSSF), "motivo"}
DADOS_SEM_LISTA: dict = {
    "2005": {"jogos": [("Abdysh-Ata Kant", "Al Fagir Aravan", 3, 0), ("Kyrgyzstan U-21", "Al Fagir Aravan", 3, 0),
                       ("Al Fagir Aravan", "Zhashtyk-Ak-Altyn Kara-Suu", 0, 3), ("RUOR-Guardia Bishkek", "Al Fagir Aravan", 3, 0),
                       ("Dordoi Bishkek", "Al Fagir Aravan", 3, 0), ("Al Fagir Aravan", "Dordoi Bishkek", 0, 3),
                       ("Alga Bishkek", "Al Fagir Aravan", 3, 0), ("Al Fagir Aravan", "Alga Bishkek", 0, 3),
                       ("Alay Osh", "Al Fagir Aravan", 3, 0), ("Al Fagir Aravan", "Alay Osh", 0, 3)],
             "nota": "Al Fagir Aravan withdrew after playing 4 matches and started playing at the second level; their "
                     "remaining matches of the first quarter of the season were awarded 0-3 defeats against them.",
             "motivo": "jogo do 1º e do 2º turnos dado 0-3 contra o Al Fagir, que desistiu depois de 4 jogos (RSSSF: "
                       "\"their remaining matches of the first quarter of the season were awarded 0-3 defeats against "
                       "them\"); a página não lista esses jogos: os 10 que faltam nos dois turnos, sem a data (com eles a "
                       "tabela do Al Fagir fecha: 14 jogos, 1 vitória, 4-38)"},
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
AWD_SEM_GOLS: set = set()
# as tabelas de confrontos em que a tabela final não conta os gols dos W.O. ("+:-"): temporada -> os títulos (o bloco da
# página) delas; o jogo fica sem placar, com o vencedor (nas outras, 1992 a 1994, 1996 e a segunda fase de 1995, as
# tabelas contam 3-0: os gols dos W.O. fecham a conta)
WO_SEM_GOLS: dict = {"1995": {"Zone A", "Zone B"}}
# o W.O. da tabela de confrontos que foi a derrota dos dois: chave (temporada, mandante, visitante) -> motivo; o jogo fica
# sem placar e a tabela conta a derrota e os 3 gols contra para os dois
DERROTA_DUPLA: dict = {
    ("1994", "FC Jalal-Abad", "Uchkun Kara-Suu"): (
        "a RSSSF: \"two were apparently awarded against both teams\"; a tabela de confrontos dá \"-:+\" (W.O. para o "
        "Uchkun), mas a tabela final dá ao Uchkun 3 vitórias e 10-59, que só fecham com a derrota dele também neste jogo; a "
        "outra derrota dupla da nota não aparece nos números"),
}
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
# D-75 (KGZ1-004, recado da revisão de 02/01/2027): o artilheiro só com duas fontes que batem no nome e nos gols.
# A soma dos gols com autor (os autores são os da RSSSF) só entra com a 2ª fonte que confere: temporada -> texto
_RU = "a lista \"Лучшие бомбардиры всех сезонов\" da Wikipédia ru (artigo Чемпионат Кыргызстана по футболу)"
ARTILHEIRO_CONFERE = {
    "2006": f"confere com {_RU}: Вячеслав Прянишников (Абдыш-Ата), 24 (a lista \"Top scorers\" da RSSSF dá 17)",
    "2008": f"confere com {_RU} (Хуршид Лутфуллаев e Дэвид Тетте, 13) e com a lista \"Top scorers\" da RSSSF",
    "2022": f"confere com {_RU}: Эммануель Ягр, Эльдар Молдожунусов e Атай Джумашев, 14",
    "2025": f"confere com {_RU}: Ричард Ромарио (ОшГУ-Алдиер), 19",
    "2026": "confere com a lista de artilheiros do transfermarkt (torschuetzenliste, KG1L, saison_id 2025: Mykola Agapov, "
            "Asia Talas, 20)",
}
# o artilheiro pelas listas, onde a soma não cobre a temporada: temporada -> (jogador, clube, gols, fonte); só com duas
# fontes que batem no nome e no número: a lista da RSSSF e a da Wikipédia ru, ou as Wikipédias en e ru (D-312: batem
# nestas temporadas e divergem em outras, como 2009, Kretov 15 na en e 21 na ru). Ficam sem artilheiro: 1993 (só a ru;
# 38 na lista e 39 no artigo da temporada), 1998 (a RSSSF dá 9, Kamyshov; a ru, 23, Gaizitdinov), 2003 (a RSSSF dá
# Kornilov 32; a ru, 39), 2009, 2016 (a ru dá 21 na lista e 20 no artigo), 2017, 2019 e 2024 (só a ru dá o número)
_R = lambda rs, ru: f"lista \"Top scorers\" da RSSSF ({rs}) e {_RU} ({ru})"
_W = lambda en, ru: f"Wikipédia en, artigo da temporada (\"top_goalscorer = {en}\") e {_RU} ({ru}); D-312"
ARTILHEIRO: dict = {
    "1992": ("Igor Sergeev", "Orto-Nur Sokuluk", 26, _R("Igor Sergeev(SKA Dostuk) 26", "Игорь Сергеев, 26") +
             "; a Wikipédia en também dá \"Igor Sergeyev\""),
    "1994": ("Aleksandr Merzlikin", "Kant-Oil Kant", 25, _R("Aleksandr Merzlikin(Kant-Oil) 25", "Александр Мерзликин, 25")),
    "1995": ("Aleksandr Merzlikin", "Kant-Oil Kant", 27, _R("Aleksandr Merzlikin (Kant-Oil) 27", "Александр Мерзликин, 27")),
    "1996": ("Aleksandr Merzlikin", "RUOR-Guardia Bishkek", 17, _R("Aleksandr Merzlikin(AIK) 17",
                                                                   "Александр Мерзликин, АиК, 17")),
    "1997": ("Farkhat Khaitbayev", "Kyrgyzaltyn", 17, _R("17 - Farkhat Khaitbayev (KVT Dinamo)",
                                                         "Фархат Хаитбаев, КВТ-Динамо, 17")),
    "1999": ("Ismail Malikov", "Zhashtyk-Ak-Altyn Kara-Suu", 16, _R("1. Malikov (Zhashtyk Ak Altyn) 16",
                                                                     "Исмаил Маликов, 16")),
    "2000": ("Valery Berezovskiy", "Alga Bishkek", 32, _R("1.Valery Berezovskiy (SKA-PVO) 32",
                                                          "Валерий Березовский, СКА-ПВО, 32")),
    "2001": ("Nurlan Razhabaliyev", "Zhashtyk-Ak-Altyn Kara-Suu", 28, _R("1.Razhabaliyev (Zhashtyk) 28",
                                                                          "Нурлан Ражабалиев, 28")),
    "2002": ("Yevgeny Boldygin", "Zhashtyk-Ak-Altyn Kara-Suu", 19, _R("1.Boldygin (Zhashtyk) 19", "Евгений Болдыгин, 19") +
             "; a Wikipédia en também dá \"Yevgeny Boldygin\""),
    "2004": ("Zamirbek Jumagulov", "Dordoi Bishkek", 28, _R("1.Zamirbek Jumagulov (Dordoy-Dinamo) 28",
                                                            "Замирбек Жумагулов, 28")),
    "2005": ("Yevgeny Boldygin", "Zhashtyk-Ak-Altyn Kara-Suu", 23, _R("1.Yevgeniy Boldygin (Jashtyk AA) 23",
                                                                      "Евгений Болдыгин, 23")),
    "2007": ("Almazbek Mirzaliev", "Abdysh-Ata Kant", 21, _R("21 A.Mirzaliev (Abdish-Ata)", "Алмазбек Мирзалиев, 21")),
    "2010": ("Talaybek Djumatayev", "Neftchi Kochkor-Ata", 15, _W("Talaybek Djumatayev (15)", "Таалай Джуматаев, Нефтчи, 15")),
    "2011": ("Vladimir Verevkin", "Alga (2010)", 12, _W("Vladimir Verevkin (12)", "Владимир Верёвкин, Алга, 12")),
    "2012": ("Kayumzhan Sharipov", "Dordoi Bishkek", 17, _R("17 Kayumzhan Sharipov (Dordoy)", "Каюмжан Шарипов, 17") +
             "; a Wikipédia en também dá \"Kayumjan Sharipov (17)\""),
    "2013": ("Almazbek Mirzaliev", "Abdysh-Ata Kant", 20, _W("Almazbek Mirzaliev (20)", "Алмазбек Мирзалиев, 20")),
    "2014": ("Kaleemullah", "Dordoi Bishkek", 18, _W("Kaleemullah (18)", "Калимулла Хан, Дордой, 18")),
    "2015": ("Alia Sylla", "Alay Osh", 17, _W("Alia Sylla (17)", "Алиа Силла, Алай, 17")),
    "2018": ("Joel Kojo", "Alay Osh", 26, _W("Joel Kojo (26)", "Джоэл Коджо, Алай, 26")),
    "2020": ("Mirlan Murzaev", "Dordoi Bishkek", 10, _W("Mirlan Murzaev (10)", "Мирлан Мурзаев, Дордой, 10")),
    "2021": ("Mirbek Akhmataliev", "Abdysh-Ata Kant", 17, _W("Mirbek Akhmataliev (17 goals)",
                                                             "Мирбек Ахматалиев, Абдыш-Ата, 17")),
    "2023": ("Danin Talovic", "Dordoi Bishkek", 14, _W("Danin Talovic (14 goal)", "Данин Талович, Дордой, 14")),
}
# a data do jogo corrigida ou só com a nota (KGZ1-005, recado da revisão de 02/01/2027): (temporada, data, mandante,
# visitante) -> (data nova ou None, nota); a ordem dos jogos e os ids não mudam (a data de antes fica em "data_ordem")
_TM_2020 = ("data da RSSSF (\"Round 14 [Oct 8]\"), do ogol e da Wikipédia ru (a temporada vai de 6 de março a 8 de "
            "outubro); o transfermarkt dá 06/10")
DATA_JOGO: dict = {
    ("2013", "2013-09-21", "Abdysh-Ata Kant", "Alga (2010)"): (
        None, "sem data: a RSSSF põe os dois jogos do Abdysh-Ata (com o Alay e com o Alga) sob \"[Sep 21]\", e um clube não "
              "joga duas vezes no dia; este fica sem data (pelo turno, seria o da rodada de 17/09, com o Dordoy x Alay), "
              "entre 11/09 (o começo da segunda fase, Wikipédia ru) e 27/10 (o jogo da volta do par); o ogol e o "
              "transfermarkt não têm o jogo"),
    ("2020", "2020-10-08", "Kaganat", "Abdysh-Ata Kant"): ("2020-10-08", _TM_2020),
    ("2020", "2020-10-08", "Neftchi Kochkor-Ata", "Alga (2010)"): ("2020-10-08", _TM_2020),
    ("2020", "2020-10-08", "Dordoi Bishkek", "Kyrgyzaltyn"): ("2020-10-08", _TM_2020),
    ("2020", "2020-10-08", "Alay Osh", "Ilbirs"): ("2020-10-08", _TM_2020),
}
# o vice trocado por outra fonte: temporada -> (vice, motivo)
VICE: dict = {}
TABELA_RSSSF: dict = {
    "1994": "a tabela da Wikipédia traz os \"real goals\" da RSSSF (sem os gols dos W.O.); fica a tabela principal da RSSSF, "
            "que conta 3-0 nos W.O. e fecha com os jogos",
    "1995": "na Zona B, a tabela de confrontos dá uma vitória a mais ao Alai Gulcha (o SKA-Alay) e uma a menos ao Dinamo Osh "
            "(1 gol de diferença para cada um): um dos dois jogos do par (Alai Gulcha 3-2 Dinamo Osh, Dinamo Osh 0-1 Alai "
            "Gulcha) deve ter o placar invertido, sem dizer qual; ficam os confrontos",
    "1996": "a tabela de confrontos não fecha com a tabela final em 5 clubes (SKA-Alay, Rotor e Alga com uma vitória a "
            "mais, Neftchi com duas a menos e Dinamo-Manas-SKIF com uma a menos, e os gols de 2 a 5): casas trocadas, sem "
            "dizer quais; sem outra fonte (a Wikipédia só tem a tabela), ficam os confrontos",
    "1998": "na Zona Sul, os jogos dão ao Energetik uma vitória a menos, ao Aldiyer uma a mais e ao Svetotekhnika um empate "
            "no lugar de uma vitória, com os mesmos gols: resultados de jogos dados que a página não diz; ficam os jogos",
    "2003": "na Zona Sul, a tabela conta o Alay 0-0 Neftchi KPK como vitória do Alay por 3-0 (o Alay com 8 vitórias e 20-17, "
            "o Neftchi com 1 empate e 41 gols contra), provavelmente um jogo dado que a página não marca; na Zona Norte, "
            "1 gol de diferença no Issyk-Kul (o Kol Tor), no Orto-Nur e no FC Talas (o Manas Ordo); ficam os jogos",
    "2010": "o ogol troca os placares dos dois jogos entre o Abdysh-Ata e o Alga (5-0 em casa e 0-3 fora; a RSSSF dá 3-0 e "
            "0-5, que fecham a tabela); a tabela da Wikipédia dá 43 gols pró ao Dordoy, e a da RSSSF 49 (que fecha)",
    "2011": "a tabela da Wikipédia conta os 10 jogos restantes do Isik-Köl, que desistiu, como vitórias por 3-0 dos "
            "adversários (20 jogos por clube); a RSSSF só conta os jogos disputados (\"their record remained valid\"): fica a "
            "RSSSF",
    "2017": "o ogol inverte os placares dos dois Kyrgyzaltyn (Kara-Balta) x Alga (1-2 e 1-2; a RSSSF dá 2-1 e 2-1, que "
            "fecham a tabela); a tabela da Wikipédia dá 15 gols contra ao Dordoy, e a da RSSSF 18",
    "2020": "a matriz da Wikipédia dá Abdysh-Ata 1-5 Neftchi em 1/10 e a tabela dela os números desse placar; a RSSSF e o "
            "ogol dão 0-0, que fecha a tabela da RSSSF",
    "2021": "a tabela da Wikipédia tem outros números no Abdysh-Ata e no Alay; fica a da RSSSF, que fecha com os jogos",
    "2023": "a tabela da Wikipédia tem 1 gol de diferença no Ilbirs e no OshMU; fica a da RSSSF, que fecha com os jogos",
    "2024": "a tabela da Wikipédia tem 1 gol a mais pró e contra no OshMU e no Kyrgyzaltyn; fica a da RSSSF, que fecha "
            "com os jogos",
    "2025": "a matriz de resultados da Wikipédia tem 24 casas com o placar invertido ou de outro jogo; a RSSSF e o ogol "
            "concordam em todos os 177 jogos casados",
    "2026": "o Abdış-Ata x Bars de 9/5 (2-1 em campo) foi dado ao Bars sem gols (RSSSF: \"Awarded 0-0 win to Bars, Abdış-Ata "
            "fielded a suspended player\"), e a tabela da RSSSF conta a vitória sem os gols; a da Wikipédia conta 3-0; o "
            "ogol dá os dois Talant x Asia Talas com o mando trocado (o mesmo resultado)",
}
# refundação, dois clubes (D-29 a 2; como o Kokand 1912 do uzb-1, D-135 a; decisão do Guilherme de 24/12/2026): a nota
# nos dois
_ALGA = ("o Alga de hoje, o Alga (2010), se diz o mesmo clube do Alga Bishkek (fundado em 1947; Wikipédias en e ru), mas "
         "o clube foi dissolvido em 2006 e recriado em 2010 (\"История футбольных клубов\": \"расформирован\", "
         "\"воссоздан\"; Wikipédia ru: \"прекратил существование\", \"был возрождён\"): dois cadastros pela regra da "
         "refundação (D-29 a; decisão do Guilherme de 24/12/2026)")
_ALA_TOO = ("o Ala-Too (2012) se dizia o mesmo clube do Ala-Too Naryn de 1992, mas o clube foi dissolvido depois de 1992 e "
            "\"revived in 2012 as a farm club to Dordoi Bishkek\" (Wikipédias en e ru): dois cadastros pela regra da "
            "refundação (D-29 a; decisão do Guilherme de 24/12/2026)")
NOTA_CLUBE = {
    "Alga Bishkek": _ALGA, "Alga (2010)": _ALGA,
    "Ala-Too Naryn": _ALA_TOO, "Ala-Too (2012)": _ALA_TOO,
    "Alga (1993)": "o segundo time do Alga em 1993 (RSSSF: \"Alga Bishkek split in Alga and Alga-RIIF\"; a \"История "
                   "футбольных клубов\" o põe num bloco à parte, «Алга» (1993)); o time principal, o Alga-RIIF, é o Alga "
                   "Bishkek (decisão do Guilherme de 24/12/2026)",
}
OBS_LINHA = {
    ("1993", "Alga Bishkek"): "com o nome Alga-RIIF, o time principal do Alga (\"История футбольных клубов\": \"1993 "
                              "Высшая лига (17) 1 «Алга-РИИФ»\" na linha do clube; Wikipédia ru: \"первая команда в том "
                              "году называлась «Алга»-РИИФ\"); a RSSSF conta o título à parte (decisão do Guilherme de "
                              "24/12/2026)",
}


# D-29 a 1 (KGZ1-007, recado da revisão de 02/01/2027): a cidade de cada época (o clubes.csv tem a de hoje): clube ->
# [(de, até, texto)]
CIDADE_EPOCA = {
    "Dordoi Bishkek": [
        (1999, 2003, "Naryn (Dordoy Naryn; o artigo \"FC Dordoi Bishkek\": \"1997: Founded as FC Dordoi Naryn\")"),
        (2004, 2010, "Naryn (Dordoy-Dinamo Naryn; RSSSF kyrg04: \"Dordoy-Dinamo relocated to Bishkek and play their home "
                     "games there, though officially they are from Naryn because they are financed by Naryn Region "
                     "governor\")"),
    ],
}


def notas_clube(tp: str, c: str) -> list[str]:
    """As notas de uma linha da classificação: a da linha (OBS_LINHA), a do clube (NOTA_CLUBE) e a cidade da época
    (CIDADE_EPOCA)."""
    a = int(tp[:4])
    return [n for n in (OBS_LINHA.get((tp, c)), NOTA_CLUBE.get(c)) if n] + \
        [f"cidade do clube nesta temporada: {t}" for de, ate, t in CIDADE_EPOCA.get(c, []) if de <= a <= ate]

# Revisão do rebaixamento (30/12/2026): o importar.py só marcava quem tinha "Relegated" na linha da tabela; ficavam de
# fora quem perdeu a repescagem e o rebaixado que só a Wikipédia dá. Fica rebaixado só quem a página prova, conferido
# contra a 1ª divisão do ano seguinte. Ficam como estão: 1993 ("No teams promoted"), 1997 ("No relegation this
# season"), 2004 ("Promotion/relegation is based on the financial criteria"), os que desistiram (a maioria dos que
# somem de um ano para outro), o FC-95 de 2013 e o Manas de 2014 (só a Wikipédia dá "relegated"; em 2013 o último, o
# FC-96/Manas, ficou, e o Manas de 2014 está na liga de 2015) e o Kyrgyzaltyn de 2022 (a Wikipédia dá o Kara-Balta
# rebaixado, mas o Kyrgyzaltyn está na liga de 2023).
REBAIXADO: dict = {
    "1995": {"Ak-Maral Tokmak": "rebaixado: 5º da Zona A, jogou a repescagem (\"Promotion/relegation play-off\", zona "
                                "norte) e ficou em 6º; só o Rotor, o Dinamo e o KVT Khimik ficaram (RSSSF kyrg95: "
                                "\"Promoted for 1996 First Division: Rotor, Dinamo and KVT Khimik\"); não está na liga de "
                                "1996"},
    "2009": {"Ata-Spor": "rebaixado: o último (Wikipédia, artigo da temporada: \"relegated = Ata Spor\", \"R\" no 9º; a "
                         "RSSSF kyrg09 não marca; não está na liga de 2010)"},
}
# recado da revisão de 02/01/2027: KGZ1-001 (2003, o torneio de acesso e descenso da Zona A) e KGZ1-003 (1999, D-319:
# quem caiu e ficou na 1ª divisão fica com a marca e a nota; só o salvo por ampliação ou por queda revogada fica sem)
_ZONA_A_2003 = ("rebaixado: jogou o torneio de acesso e descenso da Zona A (\"Zone A Promotion/Relegation Tournament\") "
                "e não ficou na 1ª divisão de 2004 (RSSSF kyrg03: \"Abdysh Ata Kant and Jayil Baatyr Kara-Balta apparently "
                "remained at top level, no other teams qualified for the 2004 top level\")")
REBAIXADO["2003"] = {"Orto-Nur Sokuluk": _ZONA_A_2003 + "; 8º do torneio, com 0 pontos",
                     "Olimpia-85 Bishkek": _ZONA_A_2003 + "; 5º do torneio",
                     "Dinamo Bishkek": _ZONA_A_2003 + "; 4º do torneio, como Dinamo-Polyot Bishkek"}
REBAIXADO["1999"] = {"FC Jalal-Abad": "rebaixado: a RSSSF (kyrg99) dá o Dinamo Jalal-Abad \"Expelled and Relegated\"; "
                                      "jogou a 1ª divisão de 2000 como Dinamo KPK Jalal-Abad (9º; a Wikipédia usa o mesmo "
                                      "código, DJA): caiu e ficou, a marca fica (D-319)"}
_SAIU_2003 = "não está na 1ª divisão de 2004; a RSSSF não diz por quê (sem a marca de rebaixado)"
NAO_REBAIXADO: dict = {
    # KGZ1-002: tirados da liga depois da temporada (não é queda no campo)
    "1992": {"Namys-APK Talas": "tirado da liga depois da temporada (RSSSF kyrg92: \"After the season, Ala-Too and "
                                "Namys-APK were removed from the league\"); sem a marca de rebaixado",
             "Ala-Too Naryn": "tirado da liga depois da temporada (RSSSF kyrg92: \"After the season, Ala-Too and "
                              "Namys-APK were removed from the league\"); sem a marca de rebaixado"},
    # KGZ1-001: os outros que saem em 2003 sem explicação (a liga de 2004 tem 10 clubes)
    "2003": {c: _SAIU_2003 for c in ("Issyk-Kul Karakol", "FC Talas", "Kelechek Osh", "FC Uzgen", "Dinamo-UVD Osh",
                                     "Ak-Bula Aravan")},
}

# Pendências de fonte (30/12/2026): o mando dos pares de 2013 (primeira fase, parte2.py) em que a lista da RSSSF põe o
# mesmo clube em casa nos dois jogos; o calendário do ogol de 2013 (edição 58418) dá o 1º jogo com o mando virado e o 2º
# como a RSSSF. Chave (temporada, data, mandante e visitante na RSSSF) -> o jogo no ogol
MANDO_OGOL: dict = {
    ("2013", "2013-05-18", "Alga (2010)", "FC-95"): "FC 95 0-4 FC Alga, 18/05/2013",
    ("2013", "2013-05-22", "Dordoi Bishkek", "Ala-Too (2012)"): "FK Plaza 1-1 Dordoi Bishkek, 22/05/2013",
    ("2013", "2013-06-07", "Ala-Too (2012)", "FC-95"): "FC 95 1-2 FK Plaza, 07/06/2013",
    ("2013", "2013-06-11", "Abdysh-Ata Kant", "KG United"): "FC 96 0-12 Abdish-Ata Kant, 11/06/2013",
}

# RC5-671 (recado 3 da revisão de 02/01/2027; D-313, regra comum d): as grafias a uma letra do mesmo jogador no mesmo
# clube e temporada (letra trocada, a mais ou a menos; e/o do "ё", i/y, j/y, sh/zh na transliteração), aplicadas depois
# da junção automática (importar.grafias). Fica a grafia mais usada; no empate, a da temporada vizinha no mesmo clube ou
# a sem erro de digitação. Ficam separados, na dúvida: as iniciais diferentes ("A.Mamatov"/"K.Mamatov", "S.Kutsov"/
# "V.Kutsov", "A./M./U.Mirzaliyev", "Khas./Khus.Khamdamov" e os outros) e o sobrenome sozinho quando há dois com ele no
# clube; "Baymakov"/"Baymanov" (Dinamo Alamedin 1998, um gol cada: dois sobrenomes que existem); "Mamanov"/"Mamatov"
# (Zhashtyk 2001: o Mamatov é do Zhashtyk de 1999 e 2000, antes do Mamanov); "Kulatov"/"Kuvatov" (Kant-77 2007, dois
# sobrenomes que existem); "Dzhumabaev"/"Dzhumataev" (Sher 2007, sobrenomes diferentes); "Joldashev" x "Yuldashev"
# (Neftchi 2007: Жолдошев e Юлдашев, sobrenomes diferentes; cada um junta as suas grafias); "Arlen"/"Arsen
# Şarşenbekov" (AsiaGoal 2025, prenomes diferentes). (temporada, clube, grafia) -> grafia que fica
GRAFIA_UMA_LETRA: dict = {
    ("1997", "Alga Bishkek", "Khodkovsky"): "Kholkovsky",
    ("1998", "Alga Bishkek", "Pelipas"): "Pilipas",
    ("1998", "Dinamo Bishkek", "Krochmal"): "Krokhmal",
    ("1998", "FC Nookat", "Begishov"): "Begishev",
    ("1998", "FC Nookat", "Sharmatov"): "Shermatov",
    ("1998", "Polyot Bishkek", "Kamyshev"): "Kamyshov",
    ("1998", "Polyot Bishkek", "Kamyshyov"): "Kamyshov",
    ("1998", "Polyot Bishkek", "Zhaldoshev"): "Zholdoshev",
    ("1998", "SKA-Alay Osh", "Bagybay uulu"): "Bargybay uulu",
    ("1998", "Zhashtyk-Ak-Altyn Kara-Suu", "Bal'dygin"): "Boldygin",
    ("1999", "Shakhtyor Kyzyl-Kiya", "Batyrov"): "Batirov",
    ("1999", "Shakhtyor Kyzyl-Kiya", "Datirov"): "Batirov",
    ("2000", "Alga Bishkek", "Berezovsky"): "Berezovskiy",
    ("2000", "Alga Bishkek", "Kholkovskiy"): "Kholkovsky",
    ("2000", "Dinamo-UVD Osh", "Gaizitdinov"): "Gayzitdinov",
    ("2000", "FC Talas", "Aitbayev"): "Aytbayev",
    ("2001", "Dinamo-UVD Osh", "Bargybay"): "Bargybai",   # (2002, o mesmo clube: "Bargybai")
    ("2002", "Ak-Bula Aravan", "Kurbonov"): "Kurbanov",
    ("2004", "RUOR-Guardia Bishkek", "Chikichev"): "Chikishev",
    ("2007", "Abdysh-Ata Kant", "Esenkul uulu"): "Esenkil uulu",
    ("2007", "Abdysh-Ata-99", "Pozilov"): "Pazilov",
    ("2007", "Alay Osh", "Balmatov"): "Bajmatov",
    ("2007", "Alay Osh", "Baymatov"): "Bajmatov",
    ("2007", "Alay Osh", "Elibaev"): "Elebaev",
    ("2007", "Dordoi Bishkek", "Izhenbaev"): "Ishenbaev",
    ("2007", "Dordoi Bishkek", "Krashov"): "Krasnov",   # (a página dá "Andrey Krasnov" no Dordoy; "Krashov" uma vez)
    ("2007", "Dordoi Bishkek", "Mirlan Mirzaev"): "Mirlan Murzaev",
    ("2007", "Lokomotiv Jalal-Abad", "Manas uuly"): "Manas uulu",
    ("2007", "Lokomotiv Jalal-Abad", "Turkulov"): "Turakulov",
    ("2007", "Neftchi Kochkor-Ata", "Jorldashev"): "Joldashev",
    ("2007", "Neftchi Kochkor-Ata", "Juldashev"): "Yuldashev",
    ("2007", "Neftchi Kochkor-Ata", "Juldazhev"): "Yuldashev",
    ("2007", "Sher Bishkek", "Dzhumataev"): "T.Zhumataev",   # (a página dá "Zhumataev" e "T.Zhumataev" no Sher)
    ("2007", "Sher Bishkek", "Esengulov"): "Esenkulov",
    ("2022", "Abdysh-Ata Kant", "Mirbek Ahmetaliyev"): "Mirbek Ahmataliyev",
    ("2022", "Nur-Batken", "Shohjahon Satihonov"): "Şohjahon Satihonov",
}
