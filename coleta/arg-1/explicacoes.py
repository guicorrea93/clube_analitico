"""Correções e explicações da coleta da 1ª divisão argentina, edição a edição (entram no relatório).

- EXTRAS: jogos que a página da RSSSF traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {
    # AR-018: jogos de 2016/17 que a página da RSSSF não tem (os 4 clubes ficavam com 28 jogos); da ESPN, hora local (UTC-3)
    "2016/17": [
        {"mandante": "Lanús", "visitante": "Atlético Tucumán", "gm": 1, "gv": 0, "data": "2016-11-19", "estadio": "Ciudad de Lanús",
         "cidade": "Lanús", "fonte_id": "espn:462770", "obs": "jogo que só a ESPN tem"},
        {"mandante": "Lanús", "visitante": "Gimnasia La Plata", "gm": 1, "gv": 0, "data": "2016-12-05", "estadio": "Ciudad de Lanús",
         "cidade": "Lanús", "fonte_id": "espn:462744", "obs": "jogo que só a ESPN tem"},
        {"mandante": "Tigre", "visitante": "Atlético Tucumán", "gm": 0, "gv": 0, "data": "2016-12-19",
         "estadio": "Monumental de Victoria (José Dellagiovanna)", "cidade": "Victoria", "fonte_id": "espn:462710",
         "obs": "jogo que só a ESPN tem"},
        {"mandante": "Tigre", "visitante": "Gimnasia La Plata", "gm": 0, "gv": 1, "data": "2017-03-18",
         "estadio": "Monumental de Victoria (José Dellagiovanna)", "cidade": "Victoria", "fonte_id": "espn:462684",
         "obs": "jogo que só a ESPN tem"},
    ],
    "1936 Copa de Oro": [
        {"mandante": "River Plate", "visitante": "San Lorenzo", "gm": 4, "gv": 2, "data": "1936-12-20", "fase": "Final",
         "estadio": "Estádio do Independiente", "cidade": "Avellaneda", "fonte_id": "rsssf:arg-oro36:9",
         "gols": [("River Plate", "Renato Cesarini", 39, "normal"), ("San Lorenzo", "Miguel Pantó", 55, "normal"),
                  ("River Plate", "Bernabé Ferreyra", 73, "normal"), ("River Plate", "Adolfo Pedernera", 76, "normal"),
                  ("San Lorenzo", "Rubén Cavadini", 81, "normal"), ("River Plate", "Renato Cesarini", 86, "normal")],
         "obs": "jogo único; o 2-1 de Bernabé Ferreyra desviou em Chividini; o 3-2 é de Cavadini (outras fontes: Canteli)"},
    ],
}

# erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo)
_UM_ESPACO = ("arg2017: um espaço só entre o visitante (coluna cheia) e o local do jogo; o jogo entra pela ESPN (\"jogo que só "
              "a ESPN tem\"): lida da página, a linha duplicaria o jogo")
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # AR-023: lista de W.O. "computados" depois de uma desistência, sem data na página: herdava a data de cima ("[dates?]" zera)
    ("arg20", 725): ("", "[dates?]", "os 36 W.O. dados ao fim do campeonato (Porteño, Sportivo Barracas...) não têm data na "
                                     "página; herdavam 09/01/1921"),
    ("arg1907", 126): ("", "[dates?]", "\"Barracas Athletic forfeited the championship. So, the following scorers were "
                                       "computed\": os 10 W.O. não têm data; herdavam 09/07/1907"),
    ("arg1895", 19): ("~29:~ 8", " 29:  8", "tabela final de 1895 com gols provisórios marcados com '~' (faltam 7 resultados): sem o '~' a linha é lida (AR-012)"),
    ("arg1895", 21): ("~20:~11", " 20: 11", "tabela final de 1895 com gols provisórios marcados com '~' (faltam 7 resultados): sem o '~' a linha é lida (AR-012)"),
    ("arg1895", 23): ("~12:~15", " 12: 15", "tabela final de 1895 com gols provisórios marcados com '~' (faltam 7 resultados): sem o '~' a linha é lida (AR-012)"),
    ("arg1895", 24): ("~ 6:~18", "  6: 18", "tabela final de 1895 com gols provisórios marcados com '~' (faltam 7 resultados): sem o '~' a linha é lida (AR-012)"),
    ("arg1895", 25): ("~10:~32", " 10: 32", "tabela final de 1895 com gols provisórios marcados com '~' (faltam 7 resultados): sem o '~' a linha é lida (AR-012)"),
    ("arg66", 396): ("0 6 Racing", "0:6 Racing", "placar sem os dois-pontos ('0 6'); 0-6 fecha com a tabela publicada"),
    ("arg49", 246): ("Estudiantes de La Plata Gimnasia", "Estudiantes de La Plata  Gimnasia",
                     "um espaço só entre o visitante e o local do jogo: era lido como 'Gimnasia 1-0 Gimnasia' (AR-016)"),
    ("arg98", 61): ("River Plate   1-3 Rosario", "River Plate   1-3 Rosario Central",
                    "'Rosario' sozinho não era reconhecido e o jogo caía (AR-014)"),
    # revisão de 23/12/2026, item 7 (linhas que o leitor comum não lia e agora avisa)
    ("arg03", 1075): ("38 10 10 17 44-57 40", "38 10 10 18 44-57 40",
                      "Unión com 10+10+17 = 37 jogos em 38; os 40 pontos (10×3+10) dão 18 derrotas"),
    ("arg91", 32): ("19   7   4   9    4  2  4   3  2  4", "19   7   4   8    4  2  4   3  2  4",
                    "Talleres com 7+4+9 = 20 jogos em 19; as colunas de casa (4-2-4) e fora (3-2-4) dão 8 derrotas"),
    ("arg91", 511): ("19   7   4   9    4  2  4   3  2  4", "19   7   4   8    4  2  4   3  2  4",
                     "a mesma tabela repetida na página (Talleres: 8 derrotas)"),
}
# linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o motivo (rsssf_sul.conferir_nao_lidas)
LINHAS_NAO_LIDAS: dict[str, str] = {
    "Club Atlético Lanús                    1-0      Club Atlético Tucumán Sociedad C. Ciudad de Lanús - Néstor Díaz "
    "Pérez, Remedios de Escalada, B": _UM_ESPACO,
    "Club Atlético Lanús                    1-0      C. de Gimnasia y Esgrima La Plata Ciudad de Lanús - Néstor Díaz "
    "Pérez, Remedios de Escalada, B": _UM_ESPACO,
    "Club Atlético Tigre Sociedad C.        0-0      Club Atlético Tucumán Sociedad C. Monumental de Victoria don José "
    "Dellagiovanna, Victoria, B": _UM_ESPACO,
    "Club Atlético Tigre Sociedad C.        0-1      C. de Gimnasia y Esgrima La Plata Monumental de Victoria don José "
    "Dellagiovanna, Victoria, B": _UM_ESPACO,
    "Comercio FBC                                CA Banfield                            originally 1:1, annulled due to "
    "championship reorganization. See October 8":
        "arg13: jogo anulado (1-1) pela reorganização do campeonato; a página não dá placar que valha",
    "7.Newell’s Old Boys           10    3   1   4     8: 11    7":
        "arghist (1959): V+E+D (3+1+4 = 8) diferente de J (10) e os pontos (7) não dizem qual número está errado",
    "19. Union (Santa Fe)                 19   4   5   9    4  1  4   0  5  5   21 28   13":
        "arg91: V+E+D (4+5+9 = 18) diferente de J (19); casa (4-1-4) e fora (0-5-5) dão 4-6-9 e 14 pontos, a tabela dá 13: "
        "não se sabe qual número está errado",
    "2. San Lorenzo de Almagro            3   0   2   0   5:  7    2 (Buenos Aires)":
        "arghist-ama1920s: V+E+D (0+2+0 = 2) diferente de J (3); os gols (5:7) pedem uma derrota, os pontos (2) não",
    "2. CA Huracán                        1   0   9   1   0-  2    0 (Relegated)":
        "arghist-pro2010s: linha quebrada na página (1 jogo, 0-9-1): fica fora da tabela",
}

# (temporada, "página:linha") -> {campo: valor, "motivo": texto}
CORRIGE: dict[tuple[str, str], dict] = {
    ("1923 Asociación", "arg23:820"): {"fase": "Desempate do título", "motivo": "desempate Boca x Huracán de 1924, sem título "
                                                                    "na página (AR-025)"},
    ("1923 Asociación", "arg23:824"): {"fase": "Desempate do título", "motivo": "desempate Boca x Huracán de 1924, sem título "
                                                                    "na página (AR-025)"},
    ("1923 Asociación", "arg23:828"): {"fase": "Desempate do título", "motivo": "desempate Boca x Huracán de 1924, sem título "
                                                                    "na página (AR-025)"},
    ("1923 Asociación", "arg23:832"): {"fase": "Desempate do título", "motivo": "desempate Boca x Huracán de 1924, sem título "
                                                                    "na página (AR-025)"},
    ("1987/88", "arg88:483"): {"esp": "awd", "gm": 0, "gv": 1, "motivo": "abandonado antes de começar; \"later awarded "
                                                                       "0-1\" (nota da página); vale na tabela (AR-003)"},
    ("1913 Federación", "arg13:447"): {"esp": "", "motivo": "Kimberley 3-1 Porteño é o jogo repetido em 15/08 (a nota fala do "
                                                            "primeiro, abandonado com 0-0 aos 75' e anulado); vale na tabela"},
    ("1936 Copa de Oro", "arg-oro36:17"): {"descartar": True, "motivo": "a linha do texto corrido vira o jogo escrito à mão "
                                                                       "(EXTRAS), com data, local e autores dos gols"},
    ("1989/90", "arg90:512"): {"gm": 0, "gv": 2, "esp": "awd",
                               "motivo": "Newell's 1-2 Boca suspenso aos 89' e não continuado: o resultado que valeu é 0-2 "
                                         "(historiadeboca; a tabela da RSSSF só fecha assim: Newell's 40-43, Boca 49-35) (QU-004)"},
    ("1976 Nacional", "arg76:1374"): {"fase": "Desempate do grupo", "motivo": "Boca x Quilmes de 14/12 desempata o grupo, "
                                                                              "antes das semifinais; não decide o título (AR-025)"},
    ("1976 Nacional", "arg76:2071"): {"fase": "Desempate do grupo", "motivo": "Talleres x Newell's de 14/12 desempata o grupo, "
                                                                              "antes das semifinais (AR-025)"},
    ("1965", "arg65:198"): {"esp": "abd", "motivo": "Independiente 2-2 Racing Club suspenso aos 68' e não continuado; a tabela "
                                                    "publicada não conta o jogo (33 jogos para os dois)"},
    ("1945", "arg45:154"): {"data": "1945-07-29", "motivo": "River Plate 1-0 Boca Juniors foi em 29/07/1945 (13ª rodada), como "
                                                         "dizem o historiadeboca, a lista de superclássicos da RSSSF "
                                                         "(bocariverpro.html) e a Wikipédia em espanhol; a página do ano diz "
                                                         "22/07 (QU-005)"},
    # QU-005 (23/12/2026): 3ª fonte = "Club Atlético Boca Juniors - All Results 1977-2001" da RSSSF (tablesb/bocajuniors-res.html,
    # Walter Duer, com Olé, Clarín, La Nación e a Memoria y Balance do clube), outro arquivo, de outro autor
    ("1977 Metropolitano", "arg77:731"): {"data": "1977-08-19", "motivo": "Boca Juniors 2-1 Vélez Sarsfield foi na sexta, "
                                                                          "19/08/1977 (antecipado: o Boca jogou a Copa Joan Gamper em Barcelona em 22 e 24/08), como "
                                                                          "dizem o historiadeboca, a lista de jogos do Boca da RSSSF (bocajuniors-res.html, de "
                                                                          "jornais) e a Wikipédia em espanhol da temporada; a página do ano põe o jogo na rodada de "
                                                                          "21/08 (QU-005)"},
    ("1989/90", "arg90:482"): {"data": "1990-03-25", "motivo": "Deportivo Mandiyú 2-2 Boca Juniors foi em 25/03/1990, adiado da "
                                                               "27ª rodada (18/03), como dizem o historiadeboca e a lista de jogos do "
                                                               "Boca da RSSSF (bocajuniors-res.html, de jornais: 21/03 Unión, 25/03 "
                                                               "Mandiyú, nenhum jogo em 18/03); a página do ano (e o ogol, o "
                                                               "footballdatabase e o worldfootball, que a seguem) põe 18/03 (QU-005)"},
    # QU-005 (29/12/2026, parte 4): critério único (data em que o jogo começou, importar.data_suspenso): os dois jogos que a
    # página não marca como suspensos levam a nota na observação (antes só no relatório). Chave "obs" lida no importar.py
    ("1945", "arg45:216"): {"obs": "suspenso em 09/09/1945 (aos 50', com 0-1, por falta de garantias) e completado em "
                                   "03/10/1945, com dois tempos de 20 minutos (Colussi, Guris e Kurhy, \"Fútbol Argentino: "
                                   "Crónicas y Estadísticas\"; o historiadeboca dá 03/10) (QU-005)",
                            "motivo": "Gimnasia La Plata 1-1 Boca Juniors: começou em 09/09/1945 e foi completado em 03/10/1945 "
                                      "(QU-005)"},
    ("1954", "arg54:320"): {"obs": "suspenso em 16/10/1954 (aos 35', pela chuva) e completado em 18/10/1954, com dois tempos de "
                                   "28 e 27 minutos (Colussi, Guris e Kurhy, \"Fútbol Argentino: Crónicas y Estadísticas\"; o "
                                   "historiadeboca dá 18/10) (QU-005)",
                            "motivo": "Ferro Carril Oeste 0-0 Boca Juniors: começou em 16/10/1954 e foi completado em 18/10/1954 "
                                      "(QU-005)"},
    # RC5-407 (parecer de 30/12/2026): "awd" sem gols com vencedor é "wo" (wo_m/wo_v aqui; o importar.py grava "wo"). 1929:
    # "X lost points" sem a lista "Both teams lost points": a tabela da página dá a vitória ao outro (com os gols do campo)
    ("1929", "arg29:156"): {"esp": "wo_v", "gm": 0, "gv": 0,
                            "motivo": "abandonado com 0-0 aos 75', o Estudiantes perdeu os pontos: a tabela da página dá a "
                                      "vitória ao El Porvenir (17 J, 7 V, 19-26; sem o jogo, 16 J, 6 V) (RC5-407)"},
    ("1929", "arg29:265"): {"esp": "wo_v", "gm": 1, "gv": 0,
                            "motivo": "abandonado com 1-0 aos 54', o Tigre perdeu os pontos: a tabela da página dá a vitória ao "
                                      "Lanús (17 J, 8 V, 31-17) e a derrota ao Tigre (5-5-7, 28-23), com os gols do campo "
                                      "(RC5-407)"},
    ("1929", "arg29:360"): {"esp": "wo_v", "gm": 1, "gv": 1,
                            "motivo": "abandonado com 1-1 aos 70', o Defensores de Belgrano perdeu os pontos: a tabela da página "
                                      "dá a vitória ao Barracas Central (16 J, 7 V, 16-30) e a derrota ao Defensores (4-4-8, "
                                      "12-18), com os gols do campo (RC5-407)"},
    # RC5-621 (02/01/2027; D-229, como os de 1929 acima): "Suspended at 10; not continued, Argentino del Sud lost points" era
    # um empate comum no pacote (Sportivo BA 17-6-12 40, Argentino del Sud 1-3-31 5); a Table da página (arg30:33 e 59) dá a
    # vitória ao Sportivo Buenos Aires
    ("1930", "arg30:622"): {"esp": "wo_v", "gm": 0, "gv": 0,
                            "motivo": "suspenso aos 10' com 0-0 e não continuado, o Argentino del Sud perdeu os pontos: a "
                                      "tabela da página dá a vitória ao Sportivo Buenos Aires (35 J, 18-5-12, 58-44, 41 "
                                      "pts) e a derrota ao Argentino del Sud (1-2-32, 14-100, 4 pts) (RC5-621)"},
    # RC5-407 (30/12/2026): a página escreve o jogo em duas linhas (o placar de campo com "awd" e, noutra data, a decisão
    # "[awarded]"); eram dois jogos no pacote. Fica um, na data em que foi jogado, com o resultado que valeu
    ("1968 Metropolitano", "arg68:204"): {
        "esp": "wo_v", "gm": 2, "gv": 0,
        "obs": "o Newell's escalou um jogador irregular; os pontos foram dados ao Lanús em 19/07/1968 (a página repete o "
               "jogo nessa data, \"lp-wp [awarded]\")",
        "motivo": "Newell's 2-0 Lanús em campo, jogador irregular: pontos para o Lanús; a tabela conta a vitória do Lanús "
                  "com os gols do campo (Newell's 26-22, Lanús 20-23) (RC5-407)"},
    ("1968 Metropolitano", "arg68:208"): {"descartar": True, "motivo": "a decisão (\"lp-wp [awarded]\", 19/07) do Newell's x "
                                                                     "Lanús de 16/06, que fica na linha do jogo (RC5-407)"},
    ("1976 Metropolitano", "arg76:55"): {
        "esp": "awd", "gm": 1, "gv": 0, "gols_texto": "",
        "obs": "resultado dado em 26/02/1976 (a página repete o jogo nessa data, \"1-0 [awarded]\"); em campo, 0-1, gol de "
               "Galletti",
        "motivo": "Atlanta 0-1 Estudiantes em campo; o resultado que valeu é 1-0 para o Atlanta (a linha \"[awarded]\" de "
                  "26/02, que a tabela conta) (RC5-407)"},
    ("1976 Metropolitano", "arg76:62"): {"descartar": True, "motivo": "a decisão (\"1-0 [awarded]\", 26/02) do Atlanta x "
                                                                    "Estudiantes de 18/02, que fica na linha do jogo (RC5-407)"},
    ("1976 Metropolitano", "arg76:679"): {
        "esp": "awd", "gm": 2, "gv": 0, "gols_texto": "",
        "obs": "resultado dado em 04/03/1976 (a página repete o jogo nessa data, \"2-0 [awarded]\"); em campo, 2-2, gols de "
               "M. Gutiérrez e Hita (Ferro) e Roselli e Durso (Vélez)",
        "motivo": "Ferro 2-2 Vélez em campo; o resultado que valeu é 2-0 para o Ferro (a linha \"[awarded]\" de 04/03, que "
                  "a tabela conta) (RC5-407)"},
    ("1976 Metropolitano", "arg76:682"): {"descartar": True, "motivo": "a decisão (\"2-0 [awarded]\", 04/03) do Ferro x Vélez "
                                                                     "de 15/02, que fica na linha do jogo (RC5-407)"},
}

# QU-005 (23/12/2026): os dois jogos que ficam com a data da RSSSF foram começados num dia e completados em outro; o
# historiadeboca dá a data em que terminaram. Fonte: Colussi, Guris e Kurhy, "Fútbol Argentino: Crónicas y Estadísticas",
# AFA 1ª División 1945 e 1954 (historical-lineups.com/wp-content/uploads/2019/11/1945.pdf e 1954.pdf)
_QU005 = ("{j}: começou em {r} (data da RSSSF, que fica) e {s}; o historiadeboca dá {h}, a data em que o jogo terminou "
          "(Colussi, Guris e Kurhy, \"Fútbol Argentino: Crónicas y Estadísticas\") (QU-005)")
EXPLICACOES: dict[str, list[str]] = {
    "1945": [_QU005.format(j="Gimnasia La Plata 1-1 Boca Juniors", r="09/09/1945",
                           s="foi suspenso aos 50' com 0-1, por falta de garantias; completado em 03/10/1945, com dois tempos "
                             "de 20 minutos", h="03/10/1945")],
    "1954": [_QU005.format(j="Ferro Carril Oeste 0-0 Boca Juniors", r="16/10/1954",
                           s="foi suspenso aos 35' pela chuva; completado em 18/10/1954, com dois tempos de 28 e 27 minutos",
                           h="18/10/1954")],
    "1908": ["Nacional de Buenos Aires: eliminado depois de 2 jogos, anulados (nota da página); fica no fim da classificação, "
             "fora da tabela publicada (AR-020)"],
    "1929": ["classificação com os números das tabelas dos grupos (com os pontos dados por W.O.: Tigre x Lanús, Defensores x "
             "Barracas Central, Quilmes x Sportivo Barracas) mais os desempates, o 3º lugar e a final (AR-020)"],
    "1965": ["Estudiantes e Racing empatam com 36 pontos: a tabela da RSSSF põe o Estudiantes em 5º, a Wikipédia em espanhol, o "
             "Racing; vale o saldo de gols, a regra da época (D-19): Racing 5º (AR-020, 04/12/2026)"],
    "1934 Liga": ["fusões temporárias de 1934 à parte dos clubes (D-25 h): os jogos de \"Atlanta/Argentinos Jrs\" ficam com o "
                  "Atlanta-Argentinos Juniors e os de \"Talleres/Lanús\" com a Unión Talleres-Lanús; a tabela da RSSSF põe a "
                  "campanha inteira (39 jogos) na linha do Argentinos Juniors, que fica com só os 14 jogos de antes da fusão"],
    "1893": ["Quilmes Club (1893) e Quilmes Rovers (1895) são clubes à parte do Quilmes atual: a ligação não tem prova (D-25 g)"],
    "2026 Apertura": ["edição de 2026 que já terminou, entra agora (D-01); o Clausura 2026 e a tabela anual entram quando acabarem"],
    "1975 Metropolitano": ["a tabela da Wikipédia em espanhol tem 1 gol a mais para River (contra), Huracán (contra), Estudiantes "
                           "(pró) e Banfield (pró): ela conta os gols de campo de Estudiantes 1-2 Huracán (abandonado aos 78', dado "
                           "0-2) e Banfield 1-2 River Plate (dado 0-2); a RSSSF e o pacote contam o placar dado (AR-019)"],
    "1926 Amateurs": ["a página arg26 põe cada linha num <PRE> próprio, sem quebra: o texto puro juntava os jogos e só 43 dos 325 "
                      "eram lidos; com a quebra por <PRE> (ler_rsssf.PRE_POR_LINHA) entram todos (AR-006, AR-034)"],
    "1919 Asociación": ["o campeonato começado em março foi anulado (clubes desfiliados ou expulsos) e recomeçado em setembro "
                        "com 6 clubes; só os jogos do recomeçado entram (12 não foram jogados) (AR-008)"],
    "1912 Asociación": ["a classificação é a tabela publicada, sem os clubes que saíram para a FAF no meio do campeonato "
                        "(os jogos deles ficam) (AR-010)"],
    "1891": ["a liga da época deu o título dividido entre Saint Andrew's e Caledonians (empatados); Saint Andrew's venceu o "
             "desempate pelas medalhas. A AFA cita só o Saint Andrew's, que fica como campeão no pacote"],
    "1936 Copa de Oro": ["jogo único entre os campeões da Copa de Honor (San Lorenzo) e da Copa Campeonato (River Plate), "
                         "lido à mão da página arg-oro36 da RSSSF (texto corrido)"],
}


# AR-023 (15/12/2026): datas repetidas que são as da página e ficam
EXPLICACOES["1929"].append("Muitos clubes com 2 jogos em 22/12/1929 e 29/12/1929: são os W.O. das desistências (\"[Dec 22]\" "
                           "antes de cada um, na página); fica a data da fonte (AR-023).")
EXPLICACOES["1926 Amateurs"].append("14 jogos em 31/10/1926: jogos atrasados de várias rodadas, cada um com a data na página "
                                    "(\"[Oct 31, Sun]\"); fica a data da fonte (AR-023).")


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS.update({
    "Comercio FBC                                CA Banfield                            originally 1:1, annulled due to championship reorganization. See October 8":
        "arg13:236: jogo anulado (1-1) pela reorganização do campeonato; a página não dá placar que valha",
    "7.Newell’s Old Boys           10    3   1   4     8: 11    7":
        "arg59:434: V+E+D (3+1+4 = 8) diferente de J (10) na própria página (erro de digitação da RSSSF, sem "
        "como saber qual número está errado): a linha fica fora da tabela",
    "19. Union (Santa Fe)                 19   4   5   9    4  1  4   0  5  5   21 28   13":
        "arg91:39: V+E+D (4+5+9 = 18) diferente de J (19) na própria página (erro de digitação da RSSSF, sem "
        "como saber qual número está errado): a linha fica fora da tabela",
    "2. San Lorenzo de Almagro            3   0   2   0   5:  7    2 (Buenos Aires)":
        "arghist-ama1920s:833: V+E+D (0+2+0 = 2) diferente de J (3) na própria página (erro de digitação da "
        "RSSSF, sem como saber qual número está errado): a linha fica fora da tabela",
    "2. CA Huracán                        1   0   9   1   0-  2    0 (Relegated)":
        "arghist-pro2010s:210: V+E+D (0+9+1 = 10) diferente de J (1) na própria página (erro de digitação da "
        "RSSSF, sem como saber qual número está errado): a linha fica fora da tabela",
})
