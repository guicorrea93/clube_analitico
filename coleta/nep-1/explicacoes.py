"""Correções e casos especiais da liga do Nepal, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (temporada, nº) -> (texto
  da página, texto corrigido, motivo).
- JOGO_FORA: linhas de jogo da RSSSF que não entram (o mesmo jogo listado duas vezes): (temporada, data, mandante,
  visitante) -> motivo.
- JOGO_CORRIGE: jogos da RSSSF com placar, mando ou data a corrigir (ou só a divergência anotada): chave (temporada,
  data, mandante, visitante) -> {"gm", "gv", "data", "mandante", "visitante" (os que mudam), "motivo"}.
- CAMPO: temporadas em que o jogo dado ("awd") fica com o placar de campo (decisão do Guilherme), com a nota.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos ou as outras fontes que ficam (explicadas), por temporada.
- ARTILHEIRO: o artilheiro publicado (a lista "Topscorers" da RSSSF; o quadro de campeões do artigo da liga na Wikipédia),
  só onde duas fontes se conferem (D-75); SEM_ARTILHEIRO: os anos sem a 2ª fonte, com o motivo.
- NOTA_LINHA: a nota de uma linha da classificação: (temporada, clube) -> nota.
- NOME_JOGADOR: grafias do mesmo autor no mesmo clube e na mesma temporada: (temporada, clube, grafia) -> a grafia única.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2010", 1): ("[Santosh Nepali 2; Ganesh Lawoti 38; Top Bahadur Bista 68]",
                  "[Santosh Nepali 2; Ganesh Lawoti 38, Top Bahadur Bista 68]",
                  "Tribhuvan Army 1-2 APF (rodada 20): o segundo \";\" dos autores é vírgula; o 1-2 dá um gol ao Army e dois "
                  "ao APF, e o Ganesh Lawati e o Top Bahadur Bista marcaram pelo APF em outros jogos da página (rodada 3: "
                  "\"Ganesh Lawati 87\"; rodada 18: \"Top Bahadur Bista 90\")"),
}
JOGO_FORA: dict = {
    ("2010", "2010-04-29", "Friends Club", "New Road Team"):
        "a linha de 29/04 (\"2-3 [abandoned at 0-2 in 38' due to bad weather]\") é o começo do jogo que foi completado em "
        "30/04 (\"2-3 [remaining 52']\"): fica um jogo só, o de 30/04, com a data de 29/04",
}
JOGO_CORRIGE: dict = {
    ("2010", "2010-04-30", "Friends Club", "New Road Team"): {
        "data": "2010-04-29",
        # D-259 (regra comum, 30/12/2026): a nota começa com o texto padrão "suspenso em ... e completado em ..."
        "motivo": "suspenso em 29/04/2010 e completado em 30/04/2010: o jogo foi interrompido aos 38', com 0-2, pelo mau "
                  "tempo, e os 52 minutos restantes foram jogados em 30/04 (RSSSF: \"[remaining 52']\"); o 2-3 é o placar "
                  "final, e os autores são os da linha de 30/04"},
}
CAMPO: dict = {
    "2023": "o placar de campo (1-0 para o Three Star, em 10/06/2023), como a tabela final de 11/06/2023 da RSSSF, decisão do "
            "Guilherme de 23/12/2026; em 17/06/2025 o comitê de apelação da ANFA deu o jogo por 3-0 ao Jawalakhel (protesto "
            "do APF: o Three Star teria escalado dois estrangeiros com o visto e a permissão de trabalho vencidos), o que "
            "rebaixava o Three Star no lugar do APF; em 25/02/2026 o Tribunal Superior de Patan revogou a decisão e mandou "
            "julgar de novo (RSSSF: \"awd [awarded 3-0; originally 0-1]\")",
}
# as diferenças que ficam explicadas
TABELA_RSSSF: dict = {
    "1997": "a tabela da RSSSF (\"Kathmandu Martyr's Memorial League\", página 1996/97) não fecha nos pontos de dois clubes: o "
            "Three Star tem 8-3-0 e 24 pontos (seriam 27 com 3 por vitória) e o Friends Club 7-1-3 e 15 pontos (seriam 22); "
            "os outros 10 fecham com 3 por vitória, e as somas de vitórias, derrotas e gols batem; ficam os números da RSSSF, "
            "com a diferença em ajuste_pontos (a causa não é conhecida)",
    "2005/06": "a tabela da Wikipédia dá 46-46 de gols ao Friends Club (a RSSSF 27-46, que os 210 jogos da RSSSF confirmam; "
               "a soma dos gols pró da Wikipédia passa a soma dos gols contra em 19); fica a RSSSF",
    "2018/19": "o ogol tem os 91 jogos com os mesmos placares, mas dá aos jogos de cada rodada uma data só "
               "(62 datas diferentes: 60 com 1 ou 2 dias de diferença, e os 2 jogos da 1ª rodada jogados em 29 e 30/09 com a data do "
               "resto da rodada, 10/10); fica a data da RSSSF",
    "2019/20": "o ogol tem os 91 jogos com os mesmos placares, mas dá a todos os jogos de cada rodada a data do primeiro dela "
               "(66 datas diferentes, até 4 dias antes); fica a data da RSSSF",
    "2023": "o ogol dá outro placar em 3 jogos (Nepal Police 0-0 Tribhuvan Army, 21/04: ogol 1-0; Sankata 1-1 New Road "
            "Team, 10/06: ogol 0-0; Machhindra 3-1 Manang Marshyangdi, 10/06: ogol 0-1) e o resultado invertido em 3 "
            "(Three Star 1-0 Satdobato, 13/03; Friends 2-1 Jawalakhel, 14/03; APF 1-0 Tribhuvan Army, 15/03: o ogol dá a "
            "vitória ao outro clube); a matriz de resultados da Wikipédia confirma a RSSSF nos 6, e os placares da RSSSF "
            "fecham a tabela; em outros 18 jogos o ogol só põe o outro clube como mandante (todos os jogos no Dasharath; "
            "fica o mando da RSSSF); a matriz da Wikipédia dá Khumaltar 3-1 Tribhuvan Army no 1º turno (RSSSF e ogol "
            "Tribhuvan Army 2-3 Khumaltar, 15/04) e tem as duas casas de Khumaltar x Sankata do 2º turno diferentes "
            "(3-0 e 0-3; a RSSSF e o ogol 0-3, 04/06); a tabela da Wikipédia é a da decisão de 2025 (Jawalakhel 11-7-8, "
            "40-32; Three Star 6-11-9, 17-19); fica a RSSSF",
}
# D-75 (artilheiro só com duas fontes que se conferem), conferido em 30/12/2026: ficam os anos em que a RSSSF e a
# Wikipédia (o quadro de campeões do artigo da liga) batem, ou em que a Wikipédia bate com uma fonte de fora; os que não
# têm a 2ª fonte saem para SEM_ARTILHEIRO, com o motivo (vai na observação da edição)
ARTILHEIRO: dict = {
    "2003": [{"jogador": "Surendra Tamang", "clube": "Three Star Club", "gols": 15,
              "fonte": "RSSSF (nepal03: \"Surendra Tamang (3SC) 15\"; a Wikipédia também)"}],
    "2004": [{"jogador": "Basanta Thapa", "clube": "Manang Marshyangdi Club", "gols": 20,
              "fonte": "RSSSF (nepal04: \"Topscorers: Basanta Thapa (MMC) 20\", com a Super League; a Wikipédia também)"}],
    "2005/06": [{"jogador": "Junior Obagbemiro", "clube": "Brigade Boys Club", "gols": 27,
                 "fonte": "RSSSF (nepal05: \"Topscorers (Feb 19): 27 Obagbemiro Junior (Brigade Boys), Rishi Rai (RCT)\"; "
                          "a ANFA tirou o prêmio depois do 8-9 de 13/02, em que o Rishi Rai fez 8 gols; a Wikipédia dá os "
                          "dois com 27)"},
                {"jogador": "Rishi Rai", "clube": "Ranipokhari Corner Team", "gols": 27,
                 "fonte": "RSSSF (nepal05, empatado com o Obagbemiro; a Wikipédia também)"}],
    # D-324 (caso 3, D-253), 02/01/2027: a soma dos autores da RSSSF (357 de 357 gols, os 132 jogos; a página não tem a
    # lista de artilheiros) e a Wikipédia confirmam o jogador com números diferentes: fica o da soma
    "2010": [{"jogador": "Santosh Saukhala", "clube": "Three Star Club", "gols": 20,
              "fonte": "soma dos gols com autor (357 de 357; os autores da RSSSF, nepal2010, que não tem a lista de "
                       "artilheiros): Santosh Saukhala, 20; a Wikipédia (quadro de campeões do artigo da liga e "
                       "\"top_goalscorer\" do artigo da temporada) confirma o jogador (\"Santosh Sahukhala\") com 19; fica o "
                       "número da soma, que cobre todos os gols (D-253, D-324)"}],
    "2013/14": [{"jogador": "Karna Limbu", "clube": "Machhindra FC", "gols": 11,
                 "fonte": "Wikipédia (lista de campeões do artigo da liga) e goalnepalfootball.blogspot.com (\"Red Bull "
                          "Division League 2070 BS Summary\", 03/2014: \"Karna Limbu, Machhindra FC, 11\")"}],
    "2019/20": [{"jogador": "Aashish Lama", "clube": "APF FC", "gols": 9,
                 "fonte": "Wikipédia (lista de campeões do artigo da liga) e Kathmandu Post (21/12/2021: \"Lama, the "
                          "highest scorer of the last season with nine goals\")"}],
    # NEP1-002 (02/01/2027): os dois empatados com 7; o prêmio da ANFA ao Francois, por ter marcado em menos tempo, não é
    # o critério do artilheiro (como 2005/06)
    "2021/22": [{"jogador": "Jomoul Francois", "clube": "Friends Club", "gols": 7,
                 "fonte": "Wikipédia (lista de campeões do artigo da liga e \"Top goalscorers\" do artigo da temporada) e "
                          "ANFA (the-anfa.com/news-detail/1472: o prêmio ao Jamoul Anthony Francois, do Friends Club, "
                          "empatado com o Messouke Oloumou em 7, por ter marcado em menos tempo)"},
                {"jogador": "Messouke Oloumou", "clube": "New Road Team", "gols": 7,
                 "fonte": "Wikipédia (\"Top goalscorers\" do artigo da temporada: Messouke Oloumou, New Road Team, 7) e "
                          "ANFA (the-anfa.com/news-detail/1472: empatado com o Francois em 7; o prêmio foi ao Francois por "
                          "ter marcado em menos tempo)"}],
    "2023": [{"jogador": "Afeez Olawale Oladipo", "clube": "Machhindra FC", "gols": 23,
              "fonte": "Wikipédia (lista de campeões do artigo da liga) e gorkhalifootball.com (lista dos artilheiros de "
                       "2079 BS, Web Archive de 28/05/2024: \"Afeez Olawale Oladipo (Machhindra) - 23 goals\"); o Himalayan "
                       "Times da última rodada diz 26 gols"}],
}
# NEP1-001 (02/01/2027): a saída sem a marca (a regra da coleta: a marca só com prova direta)
NOTA_LINHA: dict = {
    ("2000", "Bansbari Club"): "a RSSSF não marca a queda (nepal00); em 2003 o Bansbari está na 2ª divisão (nepal03: "
                               "\"7.Bansbari Club ... Relegated\", da B para a C) e o Galaxian Club subiu da B em 2000 "
                               "(\"Promoted\"); 2001 e 2002 não tiveram liga: fica sem a marca",
}
# código comum (d), 02/01/2027: grafias do mesmo autor no mesmo clube e temporada (letra a mais, trocada ou dobrada;
# maiúscula; espaço). Ficam separados (na dúvida): as iniciais diferentes de 2000 (B./S. Tamang, K./B. Thapa, Su./U.
# Thapa...), os nomes curtos sem prova (Amatya / D.Amatya, Suwal / D.Suwal, Chet Narayan / ... Shrestha, Dev Narayan /
# Dev Narayan Chaudhary, Dilli Ram / ... Shrestha, Kumar Ghishin / Raj Kumar Ghishing, Kumar Bishwas / Ram Kumar Biswas,
# Suchg Hwan / Oh Suchg Hwan, Denish Shyan Mosavi / Shyam Mosavi, Jocelyn Morgan / ... Pierce)
NOME_JOGADOR: dict = {
    ("2000", "Jawalakhel Youth Club", "JB.dhimal"): "JB.Dhimal",
    ("2003", "Friends Club", "Pradip Dongol"): "Pradip Dangol",
    ("2003", "Manang Marshyangdi Club", "Basantha Gauchan"): "Basanta Gauchan",
    ("2003", "Manang Marshyangdi Club", "Basantha Thapa"): "Basanta Thapa",
    ("2003", "Nepal Police Club", "Dev Narayan Choudhary"): "Dev Narayan Chaudhary",
    ("2003", "Nepal Police Club", "Ramesh Budhatoki"): "Ramesh Budhathoki",
    ("2003", "Ranipokhari Corner Team", "Suk Bahadur Gurung"): "Sukh Bahadur Gurung",
    **{("2003", "Sankata Club", n): "Jebish Pandey" for n in ("Jebesh Pandey", "Jebesh Pandy", "Jebish Pandy")},
    ("2004", "Friends Club", "Rramesh Byanjankar"): "Ramesh Byanjankar",
    ("2004", "Mahabir Club", "Prakash Kari"): "Prakash Karki",
    ("2004", "Nepal Police Club", "Parbat Pandy"): "Parbat Pandey",
    ("2004", "Nepal Police Club", "Ramesh Budathoki"): "Ramesh Budhathoki",
    ("2004", "Three Star Club", "Vishan Gauchan"): "Bishan Gauchan",
    ("2004", "Three Star Club", "Santosh Sahukala"): "Santosh Sahukhala",
    ("2004", "Three Star Club", "Surandra Tamang"): "Surendra Tamang",
    ("2004", "Tribhuvan Army Club", "Hari Mahatto"): "Hari Mahato",
    ("2004", "Tribhuvan Army Club", "Ram Kumar Bishwas"): "Ram Kumar Biswas",
    ("2010", "APF FC", "Ganesh Lawoti"): "Ganesh Lawati",
    **{("2010", "Boys Union Club", n): "Tanka Basnet" for n in ("Tanka Bashnet", "Tanka Bashnyet")},
    ("2010", "Friends Club", "Pukar Gahadraj"): "Pukar Gahatraj",
    ("2010", "Manang Marshyangdi Club", "Lee Ji Hoon"): "Lee Jihon",
    ("2010", "Manang Marshyangdi Club", "Oh Suchg Hwang"): "Oh Suchg Hwan",
    ("2010", "Manang Marshyangdi Club", "Tashi Tshering"): "Tashi Tsering",
    ("2010", "Nepal Police Club", "Chettan Ghimire"): "Chetan Ghimire",
    ("2010", "Nepal Police Club", "Ju Manu Rai"): "Jumanu Rai",
    **{("2010", "New Road Team", n): "Shyam Mosavi" for n in ("Shayan Mosavi", "Shyan Mosavi", "Shyam Mosabi")},
    ("2010", "New Road Team", "Roshan Lamichane"): "Roshan Lamichhane",
    ("2010", "New Road Team", "Subash gurung"): "Subash Gurung",
    ("2010", "Sankata Club", "Nirajan Mall"): "Nirajan Malla",
    ("2010", "Three Star Club", "Bijaya Gurung"): "Bijay Gurung",
    **{("2010", "Three Star Club", n): "Santosh Saukhala" for n in ("Santosh Sahukhala", "Santosh Shaukhala")},
    ("2010", "Tribhuvan Army Club", "Hari Mahatto"): "Hari Mahato",
    ("2010", "Tribhuvan Army Club", "Ram Kumar Bishwas"): "Ram Kumar Biswas",
    ("2010", "Tribhuvan Army Club", "Shiva Choudhary"): "Shiva Chaudhary",
}
SEM_ARTILHEIRO: dict = {
    "2000": "a RSSSF (nepal00, \"Topscorers (incomplete)\") dá o Niranjan Rayamajhi com 23 e a Wikipédia com 15",
    "2006/07": "a Wikipédia dá o Anil Gurung com 31 no quadro da liga e com 32 no artigo do jogador; nenhuma outra fonte",
    "2011": "a Wikipédia dá o Ju Manu Rai com 21 no quadro da liga e com 20 no artigo da temporada; nenhuma outra fonte",
    "2012/13": "só a Wikipédia (Santosh Sahukhala, 17); o blog nepali-football (05/2013) o chama só de \"highest Nepali "
               "scorer\"",
    "2018/19": "só a Wikipédia (Afeez Olawale Oladipo, Bharat Khawas e Ranjit Dhimal, 7 cada); o national-football-teams "
               "dá 7 ao Bharat Khawas, mas não a lista",
}
