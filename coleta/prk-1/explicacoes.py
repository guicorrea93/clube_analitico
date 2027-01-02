"""Correções e casos especiais da liga da Coreia do Norte, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (temporada, nº) -> (texto
  da página, texto corrigido, motivo).
- EDICOES_EXTRA: as edições do escopo que a lista de campeões da RSSSF não tem (2017, 2024/25, 2025/26).
- FORA_DA_LISTA: as temporadas da lista da RSSSF que não entram (nenhuma: o 2020/21 a lista já dá como "apparently not
  contested").
- JOGO_FORA: jogos da página da RSSSF que não entram (reportados por engano): chave (temporada, mandante, visitante,
  gm, gv) -> motivo.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada.
- NOTAS: o que a edição tem de especial (vai na observação da edição e no relatório).
- JOGOS_KCNA: jogos que a RSSSF dá soltos e que um boletim da KCNA prova serem da liga (pendências de fonte, 30/12/2026):
  temporada -> lista de (mandante, visitante, gm, gv, data, linha da página da RSSSF, nota).
- NUMEROS_CAMPEAO: os números do campeão que só a KCNA dá: temporada -> (jogos, v, e, d, nota).
- REBAIXADO: quem caiu, com a prova (conferência do rebaixamento, 30/12/2026): (temporada, clube) -> nota.
- REBAIXADO_FORA: os rebaixados conhecidos das edições sem a tabela (só o campeão ou o pódio), sem posição e sem
  números (regra comum (e), 02/01/2027).

Fonte nova das pendências de fonte (30/12/2026): o blog "Chollima Football Fans" (calciocorea.altervista.org), que
reproduz os boletins da KCNA de 2010 a meados de 2016 (as páginas "Results of Premier Soccer Matches in DPRK" de
outubro de 2013, "Premier League Football Matches under Way in DPRK" de 17/10/2014, "Premier League Football
Matches Come to End" de 03/11/2014 e "Concluso il Campionato" de 30/10/2015). O blog não tem nada depois de 2016.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {}

EDICOES_EXTRA: dict = {
    "2017": {"campeao": "April 25", "vice": "Hwaebul",
             "fonte": "Wikipédia (artigo da temporada e da liga, fonte The Pyongyang Times/Naenara) e ogol (edição "
                      "\"2017\"); a lista da RSSSF não tem a edição"},
    "2024/25": {"campeao": "April 25", "vice": "Sobaeksu", "terceiro": "Ryomyong",
                "fonte": "Wikipédia (artigo da temporada: \"The April 25 team won the men's premier football league, "
                         "followed by the Sobaeksu team and the Ryomyong team\", fonte KCNA de novembro de 2025) e ogol "
                         "(edição \"2025\"); a lista da RSSSF deixa a temporada em branco"},
    "2025/26": {"campeao": "Ryomyong",
                "fonte": "Wikipédia (artigo da temporada e da liga, fonte The Pyongyang Times de 22/11/2026) e ogol "
                         "(edição \"2026\"); a RSSSF não tem a temporada"},
}
FORA_DA_LISTA: set = set()

# o pódio das páginas de temporada da RSSSF onde a lista de campeões erra: em 2021/22 e 2022/23 a lista troca o 3º
# (Amnokgang e Kigwancha); as páginas nkor2022 ("Top Final Table: 1.April 25, 2.Ryomyong, 3.Kigwancha") e nkor2023
# ("3.Amnokgang") e o artigo do Amnokgang na Wikipédia (bronze em 2022/23) dão o contrário
PODIO_PAGINA = {"2021/22", "2022/23", "2023/24"}

# artilheiros: só onde duas fontes se conferem (D-75; conferência de 30/12/2026): temporada -> (jogador, clube, gols ou
# None, fonte). O 2021/22 é o da Wikipédia (artigo da liga, "Top goalscorers") e o do SPN (spnews.co.kr, 29/10/2022:
# "최고득점자상은 압록강팀의 최주성선수"). Os outros da Wikipédia ficam de fora (ARTILHEIRO_FORA), sem segunda fonte
ARTILHEIRO: dict = {
    "2021/22": ("Choe Ju-song", "Amnokgang", None,
                "Wikipédia (artigo da liga, \"Top goalscorers\") e SPN (spnews.co.kr, 29/10/2022, prêmio de artilheiro); "
                "sem o número de gols"),
}
ARTILHEIRO_FORA: dict = {
    "2017/18": "o artilheiro da Wikipédia (An Il-bom, April 25, 19 gols) fica de fora: fonte única (D-75)",
    "2018/19": "o artilheiro da Wikipédia (Rim Chol-min, April 25, 21 gols) fica de fora: fonte única (D-75)",
    "2022/23": "o artilheiro da Wikipédia (Pak Kwang-chon, Ryomyong, 22 gols) fica de fora: fonte única (D-75)",
    "2023/24": "o artilheiro fica de fora: a Wikipédia dá o Pak Kwang-chon com \"+ 9\" e a RSSSF o Kwon Hyok Jun "
               "(Amnokgang) e o Pak Kwang Chon (Ryomyong) com 5 gols cada, sem dizer de qual fase (D-75)",
    "2024/25": "o artilheiro da Wikipédia (Pak Kwang-chon, Ryomyong, sem o número; fonte KCNA que não se abre) fica de "
               "fora: fonte única (D-75)",
}

JOGO_FORA: dict = {
    ("2017/18", "Ryomyong", "Wolmido", 3, 0):
        "a RSSSF põe o jogo na \"Round 25 [Jul 15 - apparently reported erroneously]\"; o Ryomyong x Wolmido em casa é o "
        "2-0 de setembro/outubro (a matriz de resultados da Wikipédia também dá 2-0; o Wolmido x Ryomyong foi o 1-2 da "
        "12ª rodada): fica de fora",
}

TABELA_RSSSF: dict = {
    "2012": "as tabelas dos grupos da Wikipédia (\"update 1 November 2012\", fonte KCTV) são a soma dos resultados "
            "conhecidos, menos os gols pró do Maebong (12; os 8 jogos dão 17) e do Rimyongsu (13; os jogos dão 18): "
            "os gols contra de todos e os pró dos outros 15 clubes fecham com os jogos, então os dois números são erro "
            "de digitação da tabela. A classificação usa a soma dos jogos; tabelas_publicadas fica com o número da "
            "Wikipédia",
    "2013": "o Pyongyang City x Myohyangsan da 9ª rodada é 2-0 na RSSSF e 2-1 na Wikipédia; fica o da RSSSF, que fecha "
            "a tabela dela (Myohyangsan com 5 gols pró nos 8 jogos conhecidos)",
    "2017/18": "a tabela final da RSSSF não fecha (ela mesma avisa \"total goal difference -1\" e põe \"[31-18?]\" no "
               "Kigwancha); com os jogos que ficam, o Kigwancha tem 1 gol contra a menos (17), o Wolmido 1 gol pró a "
               "menos (24) e o Sobaeksu 1 gol contra a menos (27). Os três vêm da tabela, não dos jogos: a matriz de "
               "resultados da Wikipédia, completa, dá os mesmos números do Kigwancha e do Wolmido; o Sobaeksu x "
               "Ryomyong da 8ª rodada é 0-1 na RSSSF e 0-2 na matriz (fica o da RSSSF; com o 0-2 o Ryomyong passaria a "
               "47 gols pró, um a mais que a tabela)",
}

NOTAS: dict = {
    "1995": "a RSSSF e a Wikipédia só têm a tabela final (8 clubes, 28 jogos cada, sem os jogos)",
    "1996": "a RSSSF só tem os três primeiros, com os jogos e os pontos (\"Locomotive won the championship on goal "
            "difference (1 better than Rimyongsu's)\")",
    "2002": "\"Autumn Soccer Round-Robin Competition 2002\", do fim de julho a meados de setembro: a RSSSF só tem a ordem "
            "dos três primeiros; também jogaram o Pyongyang City, o Wolmido e a North Hwanghae Provincial College of "
            "Physical Education",
    "2005": "a RSSSF tem só a \"second phase\" (\"Regional Football Games\", de 2 de maio a 25 de junho), com o April 25, "
            "o Amnokgang e o Pyongyang City nos três primeiros; o título do ano é do Pyongyang City (lista da RSSSF, "
            "Wikipédia e ogol)",
    "2006": "a RSSSF só tem o campeão e o 3º (Kigwancha); o Kyonggongopsong \"reportedly finished 6th\"",
    "2007": "decisão do Guilherme (23/12/2026): campeão o Pyongyang City, como a lista da RSSSF, a Wikipédia e o ogol (a "
            "final do \"technical innovation contest of the A class teams\", de fevereiro a março: Pyongyang 2-0 "
            "Amnokgang). A página da RSSSF de 2007 traz também uma fase final de 19 de maio, com 6 clubes, e diz "
            "\"Champions: Amnokgang Sports Group\"",
    "2009": "a página da RSSSF de 2009 só tem as copas; o Chadongcha e o Wolmido caíram (Wikipédia; as linhas deles "
            "ficam sem posição e sem números, regra comum (e))",
    "2010": "a liga teve seis \"rounds\" (torneios) ao longo do ano; a lista da RSSSF dá o pódio do 4º (April 25, "
            "Sobaeksu, Amnokgang; junho e julho). Os 20 resultados conhecidos do 3º (maio, parte do Pochonbo Torch "
            "Prize) ficam de fora",
    "2011": "a liga teve seis \"rounds\" e um quadrangular final dos 4 primeiros em novembro (a tabela da RSSSF e da "
            "Wikipédia, sem os jogos). A \"Final Ranking\" da página da RSSSF e o artigo da liga na Wikipédia põem o "
            "Kigwancha em 2º; a lista de campeões da RSSSF segue o quadrangular (Sobaeksu 2º, Amnokgang 3º)",
    "2012": "12º Festival Esportivo do Povo, em outubro: dois grupos (8 e 9 clubes), semifinais, 3º lugar e final, pela "
            "Wikipédia (a página da RSSSF de 2012 só tem os outros torneios do ano: Mangyongdae Prize, Pochonbo Torch "
            "Prize e o Technical Innovation Contest de junho e julho, ganho pelo Rimyongsu). As tabelas dos grupos são "
            "as dos resultados conhecidos (13 e 15 jogos), sem as datas",
    "2013": "turno único de 10 clubes, de 2 a 27 de outubro, no Estádio Kim Il Sung: a RSSSF tem 38 dos 45 jogos (\"38 of "
            "45 results available\"). Os 7 que faltam ficam de fora: Mangyongbong x Kigwancha, Wolmido x Kyonggongopsong "
            "e Mangyongbong x Rimyongsu sem resultado conhecido, e quatro com o vencedor provável (\"Hwaebul probably "
            "won\" contra o April 25, \"April 25 probably won\" contra o Pyongyang City; a Wikipédia também dá a vitória "
            "do Amnokgang sobre o Myohyangsan e do Hwaebul sobre o Kigwancha). A classificação é a tabela dos jogos "
            "conhecidos, com os três primeiros da \"Top Final Table\" em cima (o April 25 terminou com 9 jogos, 5 "
            "vitórias, 3 empates, 1 derrota e 18 pontos). A tabela da Wikipédia conta os vencedores prováveis e não "
            "serve para conferir. Os boletins da KCNA de outubro de 2013 (reproduzidos no blog Chollima Football Fans, "
            "calciocorea.altervista.org) dão 31 dos 38 jogos, com os mesmos placares e as mesmas datas da RSSSF (o "
            "Pyongyang City x Myohyangsan é 2-0, como na RSSSF), e o mesmo fim (April 25 com 5 vitórias, 3 empates e "
            "1 derrota em 9 jogos; Mangyongbong 2º, Hwaebul 3º); não têm os dias 4, 10, 11 e 14, então não dão os 7 "
            "que faltam",
    "2014": "a RSSSF só tem os três primeiros (o Hwaebul com 11 jogos, 7 vitórias, 3 empates, 1 derrota e 24 pontos, "
            "sem os gols) e 16 resultados soltos (\"Championship\"), sem as datas; 4 deles são os mesmos (com o mesmo "
            "placar) dos do Pochonbo Torch Prize da mesma página, e não há como saber quais são da liga: ficam de fora "
            "(a tabela da Wikipédia é a soma desses 16). Decisão do Guilherme (23/12/2026): o campeão é o Hwaebul, da "
            "liga (o ogol põe na edição \"2013/14\" o mesmo campeão). Dois desses resultados são da liga pelo boletim "
            "da KCNA de 17/10/2014 (\"Premier league football matches for the DPRK Championships, started on September "
            "20 ... The match between Sonbong Team and April 25 Team ended 2:1 on September 26 and the match between "
            "Kigwancha Team and Amnokgang Team 3:2 on September 30\"; blog Chollima Football Fans) e entram; a KCNA "
            "de 03/11/2014 confirma o Hwaebul campeão com 7 vitórias, 3 empates e 1 derrota e o April 25 2º",
    "2015": "turno único de 12 clubes, de 20 de setembro ao fim de outubro (Wikipédia); só o campeão e o vice são "
            "conhecidos. Os números do campeão (11 jogos, 10 vitórias e 1 empate, sem os gols) são do boletim da KCNA "
            "do fim da liga, reproduzido no blog Chollima Football Fans (\"Concluso il Campionato\", 30/10/2015: \"I "
            "tornei sono stati vinti ... del 25 Aprile (10 vittorie e 1 pareggio per i maschi ...). Secondi ... "
            "l'Hwaebul\")",
    "2016": "a liga foi decidida em mata-mata (quartas, semifinais e final); a Wikipédia tem só dois resultados das "
            "quartas (25/10/2016: Kigwancha 2-1 Hwaebul e Amnokgang 3-1 Sobaeksu) e diz que o Kigwancha ganhou do April "
            "25 na final, sem o placar: os jogos ficam de fora",
    "2017": "a última Highest Class Football League (março a outubro de 2017), antes da Premier League de 2017/18 "
            "(dezembro de 2017 a outubro de 2018): decisão do Guilherme (23/12/2026), a edição entra com o April 25 "
            "campeão e o Hwaebul vice, pela Wikipédia e pelo ogol (a lista da RSSSF não a tem)",
    "2017/18": "primeira DPRK Premier League, em ida e volta, de dezembro de 2017 a outubro de 2018. Jogos: os da RSSSF "
               "(as datas da página são os dois dias do fim de semana, \"[Dec 2,3]\", ou um intervalo, \"[Sep 1-16]\": "
               "o jogo fica sem a data, com \"data entre ...\" na observação);o mando dos jogos que a lista da RSSSF dá com o mesmo clube em casa nos dois "
               "turnos, e os jogos que ela não tem, pela matriz de resultados da Wikipédia (completa, sem as datas)",
    "2018/19": "152 dos 156 jogos (\"remaining matches apparently not played due to irrelevance\"); a RSSSF diz que o "
               "Kigwancha \"reportedly finished runners-up although published results suggest they cannot have "
               "finished higher than fourth\": fica a ordem da tabela (Ryomyong vice, como a lista de campeões)",
    "2019/20": "a liga parou depois de 6 rodadas (\"break until March 2020, but league was not resumed due to Covid-19 "
               "pandemic\"); o Amnokgang x Sonbong da 5ª rodada não foi jogado (\"[not played]\"; a Wikipédia o conta "
               "como empate)",
    "2021/22": "a RSSSF só tem os três primeiros (o April 25 com 22 jogos, 18 vitórias, 1 empate, 3 derrotas, 61 gols pró "
               "e 55 pontos) e os outros participantes",
    "2022/23": "a RSSSF só tem os três primeiros e dois jogos da 1ª rodada (ficam de fora); a liga passou a ter três "
               "fases (\"stages\"), sem o detalhe conhecido",
    "2023/24": "a RSSSF só tem os quatro primeiros e três jogos da 1ª rodada (ficam de fora)",
    "2024/25": "só os três primeiros (Wikipédia); a RSSSF tem 2 jogos e a tabela de abril, sem o campeão",
    "2025/26": "só o campeão (Wikipédia e ogol); os 9 resultados soltos da Wikipédia ficam de fora",
}

JOGOS_KCNA: dict = {
    "2014": [
        ("Sonbong", "April 25", 2, 1, "2014-09-26", "Sonbong           2-1 April 25",
         "RSSSF (\"Championship\", [Sep 26]) e KCNA de 17/10/2014 (\"The match between Sonbong Team and April 25 Team "
         "ended 2:1 on September 26\"), que prova ser da liga (\"Premier league football matches for the DPRK "
         "Championships, started on September 20\")"),
        ("Kigwancha", "Amnokgang", 3, 2, "2014-09-30", "Kigwancha         3-2 Amnokgang",
         "RSSSF (\"Championship\", [Sep 30]) e KCNA de 17/10/2014 (\"the match between Kigwancha Team and Amnokgang "
         "Team 3:2 on September 30\"), que prova ser da liga"),
    ],
}

NUMEROS_CAMPEAO: dict = {
    "2015": (11, 10, 1, 0, "números do boletim da KCNA de 30/10/2015 (blog Chollima Football Fans, \"Concluso il "
                           "Campionato\"), sem os gols e os pontos"),
}

REBAIXADO: dict = {
    ("2018/19", "Kalmaegi"):
        "rebaixado pela Wikipédia (artigo da temporada: \"despite Kyŏnggong'ŏpsong finishing bottom of the table, they "
        "remained in the top flight, while the second-to-last Kalmaegi were relegated for unknown reasons\"; e o de "
        "2019/20: \"Kalmaegi were relegated from the previous season\"); a RSSSF de 2019/20 confirma que o Kalmaegi "
        "não joga (\"Kalmaegi do not enter this season; the reasons for this are not known\"), e o Kyonggongopsong, "
        "último, joga",
    ("2013", "Myohyangsan"):
        "rebaixado pela Wikipédia (infobox do artigo da temporada, 2013 DPR Korea Football League: \"relegated = "
        "Myohyangsan\"), a mesma prova, de uma fonte só, do Kalmaegi de 2018/19 (PRK1-001); a RSSSF não marca "
        "rebaixados nas tabelas desta liga; o Myohyangsan não está entre os 12 da Wikipédia de 2014 e volta em 2015 (os 12 "
        "do artigo de 2015)",
}

# rebaixados conhecidos das edições só com o campeão ou o pódio (regra comum (e), PRK1-002): a linha sem posição e
# sem números, com a marca e a nota: temporada -> [(clube, nome na fonte, fonte "Wikipédia"/"RSSSF", nota)]
_WIKI = "rebaixado: Wikipédia (infobox do artigo da temporada, \"relegated = {n}\"{x})"
REBAIXADO_FORA: dict = {
    "2009": [("Chadongcha", "Chadongch'a", "wikipedia",
              _WIKI.format(n="Chadongch'a, Wŏlmido", x="; o texto: \"Chadongch'a and Wŏlmido were relegated to the 2nd "
                                                        "level\"")),
             ("Wolmido", "Wŏlmido", "wikipedia",
              _WIKI.format(n="Chadongch'a, Wŏlmido", x="; o texto: \"Chadongch'a and Wŏlmido were relegated to the 2nd "
                                                        "level\""))],
    "2014": [("Ryongaksan", "Ryong'aksan", "wikipedia", _WIKI.format(n="Ryong'aksan", x=""))],
    "2015": [("Chobyong", "Chobyŏng", "wikipedia", _WIKI.format(n="Chobyŏng", x=""))],
    "2021/22": [("Jebi", "Jebi", "rsssf",
                 "rebaixado: RSSSF (nkor2022: \"NB: Jebi were apparently relegated and Ponghwasan promoted\"); o Jebi "
                 "volta em 2023/24 (nkor2023: \"Ponghwasan were apparently relegated and Jebi promoted\")")],
    "2022/23": [("Ponghwasan", "Ponghwasan", "rsssf",
                 "rebaixado: RSSSF (nkor2023: \"NB: Ponghwasan were apparently relegated and Jebi promoted\")")],
    "2023/24": [("Kyonggongopsong", "Kyonggongopsong", "wikipedia",
                 _WIKI.format(n="Kyonggongopsong", x="; o artigo de 2024-25: \"In the previous 2023–24 edition, "
                                                     "Kyonggongopsong was relegated\"; volta em 2025/26"))],
    "2024/25": [("Paekkumsan", "Paekkumsan", "wikipedia",
                 _WIKI.format(n="Paekkumsan", x="; o artigo de 2025-26: \"In the previous 2024–25 edition, Paekkumsan "
                                                "was relegated\""))],
}
