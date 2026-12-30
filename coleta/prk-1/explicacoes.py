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

# artilheiros da liga pelo artigo da liga na Wikipédia em inglês ("Top goalscorers"; a RSSSF não tem): temporada ->
# (jogador, clube, gols ou None). O 2023/24 ("Pak Kwang-chon, + 9", só a primeira fase) fica de fora
ARTILHEIRO: dict = {
    "2017/18": ("An Il-bom", "April 25", 19),
    "2018/19": ("Rim Chol-min", "April 25", 21),
    "2021/22": ("Choe Ju-song", "Amnokgang", None),
    "2022/23": ("Pak Kwang-chon", "Ryomyong", 22),
    "2024/25": ("Pak Kwang-chon", "Ryomyong", None),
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
    "2009": "a página da RSSSF de 2009 só tem as copas; a Wikipédia diz que o Chadongcha e o Wolmido caíram",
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
            "serve para conferir",
    "2014": "a RSSSF só tem os três primeiros (o Hwaebul com 11 jogos, 7 vitórias, 3 empates, 1 derrota e 24 pontos, "
            "sem os gols) e 16 resultados soltos (\"Championship\"), sem as datas; 4 deles são os mesmos (com o mesmo "
            "placar) dos do Pochonbo Torch Prize da mesma página, e não há como saber quais são da liga: ficam de fora "
            "(a tabela da Wikipédia é a soma desses 16). Decisão do Guilherme (23/12/2026): o campeão é o Hwaebul, da "
            "liga (o ogol põe na edição \"2013/14\" o mesmo campeão)",
    "2015": "turno único de 12 clubes, de 20 de setembro ao fim de outubro (Wikipédia); só o campeão e o vice são "
            "conhecidos",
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
