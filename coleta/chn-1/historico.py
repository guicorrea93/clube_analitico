"""Edições de 1951 a 1993 da liga chinesa (parte 2 do escopo de 16/12/2026), no formato das de 1994 em diante
(importar.edicao), para o importar.py.

- Classificação: as tabelas de colocação de cada ano, na ordem (CLASSIFICACAO: os títulos da RSSSF, pelo começo; o
  grupo final e os grupos de colocação dos torneios de 1960 a 1977, a "Final Placings" de 1956, a classificação agregada
  de 1988); sem configuração, a tabela do campeonato (o ano de tabela única). O time que não concorria à colocação ("-.",
  a seleção em 1958, 1960 e 1973) fica fora da classificação, com a observação. Sem tabela de colocação (1953, 1976,
  1983), a classificação fica só com o campeão, o vice e o 3º da lista de campeões da Wikipédia (1953) ou vazia.
- Jogos: os que a RSSSF tem na seção do campeonato (poucos até 1989: finais, desempates, jogos de colocação; 1993 quase
  todos), na fase "Campeonato" com o grupo do título acima deles (a fase "Liga" nos anos de tabela única). Pendência de
  fonte de 25/12/2026: entram também os jogos dos quadros de resultados do zuqiuziliao.cn (Web Archive;
  ler_zuqiuziliao.py) que fecham time a time com uma tabela da RSSSF (turno único em sede, sem mando nem data); os de
  ida e volta (1978, 1989, 1991, 1992) ficam fora (o quadro não diz o mando).
- D-228: os jogos dos torneios em que a página só dá o intervalo ficam sem data, com a nota "data entre X e Y"
  (INTERVALO; nos do zuqiuziliao, o intervalo do título da página).
- 1963: o 11º e o 12º (Shanghai e Bayi, sem ordem entre os dois) entram sem os números (COLOCADOS).
- Bloco de regras comuns de 30/12/2026 (D-74, D-263): a classificação é a numeração da página; o time que a página
  numera na fase final sem a ter jogado (1973 Hubei 8º, 1977 Tianjin 6º, "did not participate") entra na posição da
  página, sem os números (COLOCADOS).
- D-310 (02/01/2027): em 1961 os 19 clubes dos torneios de cidade entram abaixo dos 9 do grupo final, pela fase
  alcançada e pela D-263, com os números da campanha toda (_torneios_1961); RC5-614: o texto da edição diz 9 times.
- Tabelas publicadas: todas as do campeonato (grupos das cidades-sede, grupos finais e de colocação), com o título.
- Revisão de 26/12/2026 (parecer 2): rebaixados (REBAIXADO, RC5-301; NOTA_LINHA), pódio e 2 placares de 1953 (PODIO e
  JOGO_CORRIGE, D-249), o jogo dado de 1993 (RC5-304), 1993 começando em 1992 (ANO_INICIO), pontos 3-2-1 em 1957 e
  1958 (PONTOS_321), os ids vagos dos 3 jogos repetidos de 1962 (IDS_VAGOS) e os jogos novos no fim da temporada ("fim").
- Revisão de 29/12/2026: rebaixados de 1963, 1964, 1977 e 1984 (REBAIXADO, RC5-337 a RC5-340: a 1ª divisão do ano
  seguinte pela frase da RSSSF e a do zuqiuziliao) e o texto das notas de 1982 e 1991 (RC5-341).
- Pontos: os da tabela (vitória valendo 2 até 1993, menos 1957 e 1958, 3-2-1; de 1981 a 1985 os empates eram decididos na prorrogação ou nos
  pênaltis, sem empate na tabela; bônus por jogador na seleção e, em 1973 e 1985, por gol de cabeça; meio ponto em 1988).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
import ler_hist  # noqa: E402
import ler_zuqiuziliao  # noqa: E402
from clubes_chn import clube  # noqa: E402

# ano -> os títulos (pelo começo) das tabelas que formam a classificação final, na ordem
CLASSIFICACAO = {
    "1956": ["Final Placings"],
    "1960": ["Final Group", "Positions 7-15", "Positions 16-23"],
    "1961": ["Final Group"],
    "1962": ["Final Group", "Positions 12-20", "Positions 21-28"],
    "1963": ["Positions 1-4", "Positions 5-10", "Positions 13-21", "Positions 22-25"],
    "1973": ["Final Round", "Positions 9-20", "Positions 21-32", "Positions 33-39"],
    "1974": ["Championship Group", "Positions 11-23", "Positions 25-28", "Positions 29-32", "Positions 33-36",
             "Positions 37-40", "Positions 41-42"],
    "1977": ["Championship Group", "Positions 7-12", "Positions 13-18", "Positions 19-22", "Positions 23-28",
             "Positions 29-32", "Positions 33-40"],
    "1988": ["Final (Aggregate) Ranking", "Places 13-21"],
    "1993": ["Final Table"],
}
SEM_CLASSIFICACAO = {"1953", "1976", "1983"}   # sem tabela de colocação (1953: só o pódio da Wikipédia)
# D-228 (25/12/2026): a página só dá o intervalo do torneio, e os jogos ficam sem data, com a nota. 1953: "Held in
# Shanghai, February 25-March 5" (RSSSF chinahist; zuqiuziliao 1953a: "1953年2月25日-3月5日 上海"); 1955: os desempates
# vieram depois do turno único da segunda fase, "Wuhan (2nd Round, May 20-June 8)" (RSSSF; zuqiuziliao 1955a: "第二阶段
# （1955年5月20日-6月8日 武汉）", "于六月八日闭幕"); 1956: "Held in Xi'an, April 1-15" (RSSSF)
INTERVALO = {"1953": "data entre 25/02 e 05/03", "1955": "data entre 20/05 e 08/06", "1956": "data entre 01 e 15/04"}
# 1963: o 11º e o 12º (revisão de 25/12/2026, pendência de fonte): o Shanghai e o Bayi (August 1st) não jogaram a fase
# de colocação e ficam com o 11º e o 12º, sem ordem entre os dois; vão nessa ordem, a da RSSSF, sem os números
COLOCADOS = {
    "1963": [(11, "Shanghai", "11º ou 12º, sem ordem entre os dois (RSSSF chinahist: \"Shanghai and August 1st considered "
                              "to have finished 11th and 12th\"; zuqiuziliao 1963a: \"上海队、八一队名次均保留在前12名以内\"); "
                              "não jogou a segunda fase (compromisso internacional)"),
             (12, "August 1st", "11º ou 12º, sem ordem entre os dois (RSSSF chinahist: \"Shanghai and August 1st considered "
                                "to have finished 11th and 12th\"; zuqiuziliao 1963a: \"上海队、八一队名次均保留在前12名以内\"); "
                                "jogou a fase final sem concorrer à colocação")],
    # bloco de regras comuns (30/12/2026; D-74, D-263): a página numera na fase final o time classificado que não a
    # jogou ("8.Hubei did not participate"; "6.Tianjin did not participate"); a linha não tem números e ficava fora,
    # deixando o buraco na classificação: entra na posição da página
    "1973": [(8, "Hubei", "8º pela classificação da RSSSF (chinahist, Final Round: \"8.Hubei did not participate\"): "
                          "classificado para a fase final pelo grupo de Wuhan, não a jogou")],
    "1977": [(6, "Tianjin", "6º pela classificação da RSSSF (chinahist, Final Round, Championship Group: \"6.Tianjin did "
                            "not participate\"): classificado para o grupo do título pelo Group 1 das semifinais, não "
                            "o jogou")],
}
# a fonte da linha de COLOCADOS (1963 tem a frase também no zuqiuziliao)
COLOCADOS_FONTE = {"1963": "RSSSF (chinahist) e zuqiuziliao (Web Archive)"}
TEXTO = {
    "1951": "times de região e de indústria (Nordeste, Leste, Norte, Centro-Sul, Noroeste, Sudoeste, Exército e "
            "Ferrovias), em Tianjin, num turno só",
    "1953": "dois grupos de 4 em Xangai e a final (Exército 2-0 Nordeste); sem tabela de colocação: o campeão é o da lista "
            "de campeões da Wikipédia e o vice (East China) e o 3º (North East China) os do zuqiuziliao 1953a, pela "
            "decisão D-249 (a RSSSF e a lista en dão o North East China vice)",
    "1955": "o Central Sports Institute e o Dalian Shipyards terminaram empatados e decidiram o título em jogo extra "
            "(1-1 e, na repetição, 2-0)",
    "1956": "dois grupos de 5 em Xi'an e jogos de colocação; a classificação é a \"Final Placings\" da RSSSF (só a ordem)",
    # D-310 (02/01/2027) e RC5-614 (o grupo final tem 9 times, não 8)
    "1961": "torneios em Changchun, Changsha e Xangai e o grupo final em Pequim e Tianjin (9 times); a classificação é "
            "a do grupo final e, abaixo, os 19 dos torneios de cidade (D-310, D-263): primeiro os eliminados no grupo do "
            "título de cada torneio, depois os do grupo de consolação; dentro de cada torneio, a posição da página; entre "
            "os torneios, os pontos por jogo da campanha toda (os grupos têm tamanhos diferentes), depois o saldo e os "
            "gols pró por jogo (ordem calculada: a página dá só a posição dentro de cada torneio); não havia 2ª divisão "
            "(RSSSF chinahist: \"Division 2: Not played\"), sem rebaixados; o Beijing Sports Institute B (seleção B) e o "
            "Hunan (anfitrião) jogaram sem concorrer à colocação (\"did not play for position\") e o Locomotive e o "
            "Shandong desistiram: ficam fora da classificação",
    "1966": "campeonato parado na primeira fase pela Revolução Cultural: a classificação é a tabela no momento da "
            "suspensão",
    "1976": "campeonato não terminado: só a primeira fase (quatro grupos), sem classificação",
    "1982": "todos os jogos decididos na prorrogação ou nos pênaltis; os gols pró e contra da tabela são só os dos 90 "
            "minutos (RSSSF chinahist: \"All matches decided after extra time or penalties\", \"Goals for and against "
            "only for 90 minutes\")",
    "1983": "sem campeão nacional (Jogos Nacionais): grupo norte (Tianjin) e grupo sul (Guangdong), sem classificação",
    "1987": "a 1ª divisão dividida em Jia A e Jia B: o pacote tem a Jia A (o campeão sai dela)",
    "1988": "primeira fase com os 20 times da Jia A e da Jia B de 1987 e a China B; os 12 primeiros em dois grupos de 6; a "
            "classificação é a agregada da RSSSF (12 primeiros) e a ordem do 13º ao 21º",
    "1989": "a 1ª divisão dividida em Jia A e Jia B: o pacote tem a Jia A (a China B, a seleção B, campeã)",
    "1993": "campeonato profissional experimental na província de Guangdong (de 31/12/1992 a 28/02/1993; RSSSF china93): "
            "dois grupos de 4 e a segunda fase com o grupo do título e o de consolação; o empate era decidido nos pênaltis",
}
# 1993 começou em 31/12/1992 (RSSSF china93, 1ª rodada "[Dec 31]"; revisão de 26/12/2026, RC5-311)
ANO_INICIO = {"1993": 1992}
# pontos 3-2-1 (vitória 3, empate 2, derrota 1) em 1957 e 1958 (RSSSF chinahist: "NB: 3-2-1 points system"; Beijing 1957:
# 8-3-0 = 30; revisão de 26/12/2026, RC5-309)
PONTOS_321 = {
    "1957": "pontos 3-2-1: vitória 3, empate 2, derrota 1 (RSSSF chinahist: \"NB: 3-2-1 points system\"); a ordem é pela "
            "média de pontos por jogo (RSSSF: \"Beijing and August 1st only played second round. Positions decided on "
            "points average\")",
    "1958": "pontos 3-2-1: vitória 3, empate 2, derrota 1 (RSSSF chinahist: \"NB: 3-2-1 points system\")",
}
# D-249 (decisão do Guilherme; revisão de 26/12/2026, RC5-305): 1953, East China vice e North East China 3º, pelo
# zuqiuziliao 1953a (fonte K. Dalglish) e pela Wikipédia zh 上海足球队 (o time do Leste "之后参加全国比赛，两届均获得亚军",
# vice em 1951 e 1953, citando o livro 上海足球运动半世纪 1949-1999); a RSSSF chinahist e a lista en dão o North East vice
PODIO = {"1953": ("East China", "North East China",
                  "zuqiuziliao 1953a (\"华东队获亚军，东北队列第三\") e Wikipédia zh 上海足球队; decisão D-249")}
# (temporada, mandante e visitante da RSSSF, placar da RSSSF) -> o jogo certo (D-249)
JOGO_CORRIGE = {
    ("1953", "North East China", "East China", 1, 0): {
        "mandante": "East China", "visitante": "North East China", "gm": 1, "gv": 0,
        "motivo": "vencedor do zuqiuziliao 1953a (\"华东 - 东北 1:0（林耀清）（华东队获亚军，东北队列第三）\"), pela decisão "
                  "D-249; a RSSSF chinahist dá North East China 1-0 East China"},
    ("1953", "East China", "Locomotive", 2, 0): {
        "gm": 2, "gv": 1,
        "motivo": "placar do zuqiuziliao 1953a (\"华东 - 铁路 2:1\"), pela decisão D-249; a RSSSF chinahist dá 2-0"},
}
# 1962: os 3 jogos que saíram (repetidos: o resultado levado de um quadro do zuqiuziliao contado duas vezes, pelo nome do
# time que muda entre os quadros; revisão de 26/12/2026, RC5-303); os números ficam vagos, e os outros jogos ficam com o
# mesmo id
IDS_VAGOS = {"1962": [135, 149, 162]}

# Revisão de 26/12/2026 (parecer 2), RC5-301: os rebaixados de 1951 a 1993. A RSSSF chinahist marca a zona de queda com a
# linha tracejada da tabela final, e a temporada seguinte confirma (nenhum dos de baixo está na 1ª divisão do ano
# seguinte); 1957 pela frase da RSSSF; 1988 a 1992 pela RSSSF e pela Wikipédia zh 中国足球甲级A组联赛. Sem queda: 1986 (RSSSF:
# "No relegation from 1st to 2nd level"), 1987 (zh: "没有降级制度") e 1993 (zh: "成绩对之后毫无影响").
_LINHA = "rebaixado (RSSSF chinahist: abaixo da linha tracejada da tabela final; não está na 1ª divisão de {})"
_1988 = ("rebaixado: a Jia A de 1989 ficou com os 8 primeiros (RSSSF chinahist: linha tracejada depois do 8º da "
         "classificação agregada; Wikipédia zh 中国足球甲级A组联赛: \"获得1988年最后一届甲级联赛前八名的球队参加\")")
_1988_B = _1988[:-1] + "; e abaixo da 2ª linha tracejada da RSSSF, depois do 18º)"
# Revisão de 29/12/2026 (RC5-337 a RC5-341): 1963, 1964, 1977 e 1984, a 1ª divisão do ano seguinte decidida pela
# colocação (ou pela China Cup de 1984), com a frase da RSSSF e a do zuqiuziliao (Web Archive); notas de 1982 e 1991
_1963 = ("rebaixado: a 1ª divisão de 1964 ficou com os 9 primeiros, o Shanghai, o August 1st e o Beijing Sports Institute "
         "(RSSSF chinahist: \"top-9 plus Shanghai, August 1st and Beijing Sports Institute form new first division for "
         "1964\"; zuqiuziliao 1963a: \"1964年实际参加甲级联赛的队伍为1963年的前9名及上海队、八一队、北京体院队\")")
_1964 = ("rebaixado: um dos 2 últimos (zuqiuziliao 1964a: \"排名最后的两支球队降为次年乙级队\"); na Division 2 de 1965 "
         "(RSSSF chinahist; subiram o Nanjing Army Unit e o Jilin)")
_1977 = ("rebaixado: a 1ª divisão de 1978 ficou com os 16 primeiros (RSSSF chinahist: \"NB: top-16 to first division "
         "1978\"; zuqiuziliao 1977a: \"打进前16名的为1978年的甲级队，其余为乙级队\")")
_1977_JOV = _1977[:-1] + "; time de juventude, dos 4 primeiros do campeonato nacional de juventude, que o zuqiuziliao " \
                         "1977a inclui: \"其中包括全国青年联赛前四名\"; não está na Division 2 de 1978 da RSSSF)"
_1984 = ("rebaixado: a China Cup de 1984 decidiu a 1ª divisão de 1985 (RSSSF chinahist: \"NB: group winners qualified for "
         "first level 1985 along with first 12 teams\"; zuqiuziliao 1984a: \"凡获前16名者，定为1985年甲级队\"); ")
_1982 = ("rebaixado (RSSSF chinahist: abaixo da linha tracejada da tabela final); não está na 1ª divisão de 1983, que teve "
         "campeonato sem campeão nacional (\"No Overall Champion because of National Games\"): ")
REBAIXADO = {
    "1963": dict.fromkeys(["Beijing Sports Teachers", "Nanjing Army Unit", "Bayi Youth", "Yanbian Funde", "Sichuan Youth",
                           "Shaanxi", "Wuhan Optics Valley", "Heilongjiang", "Guangzhou FC", "Liaoning B",
                           "Shenyang Army Unit", "Shanghai Yangpu", "Sichuan First City", "Guangdong Meixian"], _1963),
    "1964": dict.fromkeys(["Shenyang Youth", "Shanghai Youth"], _1964),
    "1977": {**dict.fromkeys(["Xinjiang", "Yanbian Funde", "Jiangxi", "Kunming Army Unit", "Sichuan First City", "Anhui",
                              "Heilongjiang", "Air Force de Beijing", "Shanxi", "Guangxi", "Gansu", "Hunan", "Qinghai",
                              "Nanjing Army Unit", "Inner Mongolia", "Henan FC", "Chengdu Army Unit", "Tibet", "Guizhou",
                              "Ningxia"], _1977[:-1] + "; na Division 2 de 1978 da RSSSF)"),
             **dict.fromkeys(["Liaoning Youth", "Guangdong Youth A", "Guangdong Youth B", "Beijing Youth"], _1977_JOV)},
    "1984": {"Sichuan First City": _1984 + "perdeu o Group 1 das posições 13-16 para o Nanjing Army Unit",
             "Kunming Army Unit": _1984 + "perdeu o Group 4 das posições 13-16 para o Tianjin Youth",
             "Anhui": _1984 + "não jogou a fase das posições 13-16 (RSSSF: \"unclear why Anhui and Fujian did not enter "
                              "this stage\")"},
    "1957":{"Wuhan Sports Institute": "rebaixado (RSSSF chinahist: \"Wuhan Sports Institute relegated.\"; não está na "
                                       "1ª divisão de 1958)"},
    "1978": dict.fromkeys(["Fujian", "Jiangsu FC", "Shaanxi", "Yunnan"], _LINHA.format(1979)),
    "1979": dict.fromkeys(["Air Force de Beijing", "Sichuan First City", "Yanbian Funde", "Wuhan Optics Valley"],
                          _LINHA.format(1980)),
    "1980": dict.fromkeys(["Shanghai Shenhua", "Qinghai", "Fujian", "Shaanxi"], _LINHA.format(1981)),
    "1981": dict.fromkeys(["Wuhan Optics Valley", "Nanjing Army Unit", "Guangxi", "Hebei"], _LINHA.format(1982)),
    "1982": {"Guangzhou FC": _1982 + "na Division 2 de 1983 (2º)",   # RC5-341
             **dict.fromkeys(["Air Force de Beijing", "Guangzhou Army Unit"],
                             _1982 + "na Division 2 de 1983, que não jogou (RSSSF: \"Air Force and Guangzhou Army Unit "
                                     "did not play\")")},
    "1985": dict.fromkeys(["Beijing Army Unit", "Hebei", "Nanjing Army Unit", "Yanbian Funde"], _LINHA.format(1986)),
    "1988": {**dict.fromkeys(["Beijing Guoan", "Dalian Shide", "Tianjin B", "Henan FC", "Shenyang Army Unit",
                              "Jiangsu FC", "Wuhan Optics Valley", "Guangzhou City", "Beijing Army Unit", "Hunan"], _1988),
             **dict.fromkeys(["Sichuan First City", "Yanbian Funde", "Shaanxi"], _1988_B)},
    "1989": dict.fromkeys(["Shandong Taishan", "Guangzhou FC"],
                          "rebaixado para a Jia B (Wikipédia zh 中国足球甲级A组联赛, 1989: \"最后两名降入B组\"; RSSSF "
                          "chinahist: abaixo da linha tracejada; não está na Jia A de 1990)"),
    "1990": dict.fromkeys(["Guangdong Hongyuan", "Henan FC"],
                          "rebaixado para a Jia B (RSSSF china90: \"Relegated\"; não está na Jia A de 1991)"),
    "1991": {"Tianjin Jinmen Tiger": "rebaixado: último, saiu da Jia A (Wikipédia zh 中国足球甲级A组联赛, 1990: \"赛制同前一年\", "
                                     "a queda dos dois últimos de 1989); não jogou a liga de 1992 e voltou na Jia B de 1993 "
                                     "(RSSSF china91: \"China Olympic XI and Tianjin did not participate in 1992\"; china92: "
                                     "\"promoted to new Jia B 1993, in which also Tianjin and Tianjin B were included\")"},
    "1992": {"Guangzhou City": "rebaixado para a Jia B: último (Wikipédia zh 中国足球甲级A组联赛, 1993: \"92年的甲A第八名降组的沈阳"
                               "...则参加了甲B联赛\")"},
}
# caiu em campo e ficou na liga sem ser pela desistência ou exclusão de outro (1992: a queda não valeu, anfitrião do
# torneio de 1993): sem a marca de rebaixado, com a nota (D-319); saiu sem ser pelo rebaixamento: com a nota
NOTA_LINHA = {
    ("1992", "Guangdong Hongyuan"): "7º, em tese rebaixado (Wikipédia zh 中国足球甲级A组联赛, 1993: \"理论上已经降组的92年甲A第七名"
                                    "广东队\"), ficou como anfitrião do campeonato experimental de 1993, em Guangdong, e "
                                    "jogou a Jia A de 1994: a queda não valeu, não foi pela desistência de outro (D-319)",
    ("1991", "China Olympic XI"): "saiu da liga sem ser pelo rebaixamento: a seleção olímpica não jogou a Jia A de 1992 "
                                  "(RSSSF china91: \"China Olympic XI and Tianjin did not participate in 1992\")",
    # D-310: dos 19 dos torneios de cidade de 1961, só o Tianjin B não está na liga de 1962
    ("1961", "Tianjin B"): "não caiu: não havia 2ª divisão em 1961 (RSSSF chinahist: \"Division 2: Not played\"); não "
                           "está na liga de 1962 (o motivo não está nas fontes)",
}


# D-310 (02/01/2027, AS22-D2): em 1961 os 19 clubes dos torneios de cidade (Changchun, Changsha e Xangai) que não foram
# ao grupo final entram abaixo dos 9 dele, pela fase alcançada e pela D-263: primeiro os eliminados no grupo do título
# de cada torneio, depois os do grupo de consolação; dentro de cada torneio fica a posição da página (D-74: "4.", "7."...);
# entre os torneios, os pontos por jogo da campanha toda (D-02 A, D-295; os grupos têm tamanhos diferentes, D-247), depois
# o saldo e os gols pró por jogo. A campanha é a 1ª fase mais o grupo do título (ou de consolação), com o resultado levado
# de uma fase para a outra (o par que já se enfrentou não jogou de novo: zuqiuziliao 1961a, "在第一阶段已相遇的队不再比赛")
# contado uma vez: os placares saem dos quadros do zuqiuziliao, que fecham time a time com as tabelas da RSSSF (sem os
# jogos do Locomotive e do Shandong, que desistiram e que a RSSSF não conta). Os nomes do zuqiuziliao -> os da RSSSF:
ZQ_1961 = {"八一": "August 1st", "陕西": "Shaanxi", "上海工人": "Shanghai Workers", "北京体师": "Beijing Sports T.",
           "火车头": "Locomotive", "吉林": "Jilin", "河北青年": "Hebei Youth", "四川": "Sichuan",
           "广州前卫": "Guangzhou Qianwei", "黑龙江": "Heilongjiang", "北京青年": "Beijing Youth",
           "上海青年": "Shanghai Youth", "广东": "Guangdong", "一机": "1st Ministry M.Bdg.",
           "北京体院二队": "Beijing Sp.Inst. B", "湖南": "Hunan", "辽宁": "Liaoning", "南京部队": "Nanjing Army Unit",
           "上海杨浦": "Shanghai Yangpu", "天津二队": "Tianjin B", "八一青年": "August 1st Youth", "天津": "Tianjin",
           "湖北": "Hubei", "化工": "Chemicals", "四川青年": "Sichuan Youth", "江苏": "Jiangsu", "山东": "Shandong",
           "沈阳部队": "Shenyang Army Unit", "上海": "Shanghai", "辽宁青年": "Liaoning Youth",
           "广东青年": "Guangdong Youth", "北京工人": "Beijing Workers"}
TORNEIOS_1961 = [("Changchun", "Changchun"), ("Changsha", "Changsha"), ("Shanghai", "Xangai")]


def _torneios_1961(p: dict, tp: str, primeira: int) -> list[dict]:
    """As linhas dos 19 clubes dos torneios de cidade de 1961 (D-310), a partir da posição `primeira`."""
    grupos: dict[str, dict] = {}
    for x in p["tabelas"]:
        if x["jogos"] is not None:
            grupos.setdefault(x["grupo"], {})[x["nome"]] = x
    fora = {x["nome"] for x in p["tabelas"] if x.get("desistiu")}
    res: dict[str, dict] = {}   # grupo da RSSSF -> {(time, adversário): (gols pró, gols contra)}
    for b in ler_zuqiuziliao.blocos(ler_zuqiuziliao.linhas(int(tp))):
        nomes = [ZQ_1961[n] for n in b["nomes"]]
        g = [k for k, v in grupos.items() if set(v) == set(nomes) - fora]
        if len(g) != 1:
            raise SystemExit(f"1961: quadro do zuqiuziliao sem tabela da RSSSF ({nomes})")
        jg = {(a, c): b["celulas"][i][k][0] for i, a in enumerate(nomes) for k, c in enumerate(nomes)
              if i != k and a not in fora and c not in fora}
        for a, x in grupos[g[0]].items():   # o quadro fecha com a tabela da RSSSF, time a time
            js = [v for (m, _), v in jg.items() if m == a]
            t = (len(js), sum(u > w for u, w in js), sum(u == w for u, w in js), sum(u < w for u, w in js),
                 sum(u for u, _ in js), sum(w for _, w in js))
            if t != (x["jogos"], x["v"], x["e"], x["d"], x["gp"], x["gc"]):
                raise SystemExit(f"1961: o quadro do zuqiuziliao não fecha com a RSSSF ({g[0]}, {a}: {t})")
        res[g[0]] = jg
    faixas = []
    for fase, rotulo in (("Championship Group", "grupo do título"), ("Consolation Group", "grupo de consolação")):
        listas = []
        for cid, cid_pt in TORNEIOS_1961:
            seg = f"{fase} ({cid})"
            lista_ = []
            for a, x in sorted(grupos[seg].items(), key=lambda kv: kv[1]["pos"] or 99):
                if x["pos"] is None or a in grupos["Final Group"]:
                    continue   # o que não concorria à colocação ("-.") e os que foram ao grupo final
                g1 = next(g for g in (f"Group 1 ({cid})", f"Group 2 ({cid})") if a in grupos[g])
                camp = {c: v for (m, c), v in res[g1].items() if m == a}
                for (m, c), v in res[seg].items():
                    if m == a:
                        if c in camp and camp[c] != v:
                            raise SystemExit(f"1961: resultado levado diferente ({a} x {c})")
                        camp[c] = v
                js = list(camp.values())
                n, v_ = len(js), sum(u > w for u, w in js)
                e_ = sum(u == w for u, w in js)
                gp, gc = sum(u for u, _ in js), sum(w for _, w in js)
                lista_.append({"clube": _c(a, tp), "jogos": n, "vitorias": v_, "empates": e_, "derrotas": n - v_ - e_,
                               "gols_pro": gp, "gols_contra": gc, "pontos": 2 * v_ + e_,
                               "chave": ((2 * v_ + e_) / n, (gp - gc) / n, gp / n),
                               "nota": f"{rotulo} ({cid_pt}), {x['pos']}º do torneio de {cid_pt}; números da campanha "
                                       f"toda: a 1ª fase ({g1.split(' (')[0].replace('Group', 'grupo')}) e o "
                                       f"{rotulo}, com o resultado levado de "
                                       "uma fase para a outra contado uma vez (D-310)",
                               "fonte": f"RSSSF (chinahist: {g1.split(' (')[0]} e {seg}) e zuqiuziliao (1961a)"})
            listas.append(lista_)
        while any(listas):   # a posição da página dentro de cada torneio; entre os torneios, a campanha por jogo
            k = max((i for i, l in enumerate(listas) if l), key=lambda i: listas[i][0]["chave"])
            faixas.append(listas[k].pop(0))
    linhas_ = []
    for pos, x in enumerate(faixas, primeira):
        linhas_.append({"posicao": pos, "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["vitorias"],
                        "empates": x["empates"], "derrotas": x["derrotas"], "gols_pro": x["gols_pro"],
                        "gols_contra": x["gols_contra"], "pontos": x["pontos"], "ajuste_pontos": "", "situacao": "",
                        "fonte": x["fonte"],
                        "observacao": "; ".join(o for o in (x["nota"], NOTA_LINHA.get((tp, x["clube"]), "")) if o)})
    return linhas_


def _c(nome: str, tp: str) -> str:
    c = clube(nome, tp)
    if c is None:
        raise SystemExit(f"clube sem regra (1951-1993): {nome!r} ({tp}; acrescente em clubes_chn)")
    return c


def _novo(m, v, gm, gv, data, **extra) -> dict:
    j = {"mandante": m, "visitante": v, "gm": gm, "gv": gv, "pm": None, "pv": None, "prorrogacao": False, "data": data,
         "hora": None, "rodada": None, "fase": "Campeonato", "grupo": "", "estadio": None, "publico": None,
         "fonte": "RSSSF", "fonte_id": "", "autores": "", "obs_fonte": "", "perna": None, "gols": [], "cartoes": [],
         "obs": [], "awd": False, "wo": False, "campo": None}
    j.update(extra)
    return j


def _pontos(x: dict) -> tuple[int | None, str]:
    """Os pontos da tabela; com meio ponto (1988: bônus de 0,5 por jogador na seleção) ficam vazios, com o valor na
    observação (o banco só guarda pontos inteiros)."""
    p = x["pontos"]
    if isinstance(p, float) and not p.is_integer():
        return None, f"pontos na tabela: {str(p).replace('.', ',')} (com o bônus de meio ponto)"
    return (int(p) if p is not None else None), ""


def _limpo(titulo: str) -> str:
    return re.sub(r"\s*\(.*$", "", titulo).strip(" :")


def edicao_hist(of: dict) -> dict:
    tp = of["temporada"]
    a = int(tp)
    if tp in PODIO:   # D-249: o vice e o 3º
        of = dict(of, vice=PODIO[tp][0], terceiro=PODIO[tp][1])
    fonte_id = "chinahist" if a < 1990 else f"china{a % 100:02d}"
    r = {"of": of, "tp": tp, "jogos": [], "clf": [], "pub": [], "fases": [], "difs": [], "obs": [], "conf": {},
         "fonte_jogos": "nenhuma", "fonte_tabela": "RSSSF", "pv": 2, "esperados": None, "esperados_total": None,
         "formato": "", "n": 0, "fl": "Campeonato", "ano_inicio": ANO_INICIO.get(tp),
         "ids_vagos": IDS_VAGOS.get(tp, [])}
    if tp in TEXTO:
        r["obs"].append(TEXTO[tp])
    if tp in PONTOS_321:   # RC5-309
        r["pv"] = 3
        r["obs"].append(PONTOS_321[tp])
    if of.get("sem_campeao"):
        r["obs"].append("sem campeão: " + of["sem_campeao"])
    p = ler_hist.secao(tp)
    tabs = [dict(x, clube=_c(x["nome"], tp)) for x in p["tabelas"] if not x.get("nao_jogou") or x.get("desistiu")]
    titulos = list(dict.fromkeys(x["titulo"] for x in tabs))
    unica = len(titulos) == 1 and tp not in CLASSIFICACAO
    fase = "Liga" if unica else "Campeonato"
    r["fl"] = fase
    # classificação
    if tp in SEM_CLASSIFICACAO:
        escolhidas = []
    elif tp in CLASSIFICACAO:
        escolhidas = [x for pref in CLASSIFICACAO[tp] for x in tabs
                      if x["titulo"].startswith(pref) or x["etapa"].startswith(pref)]
        vistos, uniq = set(), []
        for x in escolhidas:   # o mesmo time em dois títulos que começam igual: fica o primeiro
            if x["clube"] not in vistos:
                vistos.add(x["clube"])
                uniq.append(x)
        escolhidas = uniq
    else:
        escolhidas = list(tabs)
    fora = [x for x in escolhidas if x["pos"] is None]
    colocados = {_c(n, tp) for _, n, _ in COLOCADOS.get(tp, [])}
    for x in fora:
        if x["clube"] not in colocados:
            r["obs"].append(f"{x['clube']} (\"{x['nome']}\") jogou sem concorrer à colocação e fica fora da classificação")
    escolhidas = [x for x in escolhidas if x["pos"] is not None]
    camp = of["campeao"]
    for i, x in enumerate(escolhidas, 1):
        cai = REBAIXADO.get(tp, {}).get(x["clube"], "")   # RC5-301
        caiu = re.search(r"(?i)relegat", x.get("obs") or "") or cai
        pts, nota = _pontos(x)
        r["clf"].append({"posicao": x["pos"], "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"],
                         "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"],
                         "pontos": pts, "ajuste_pontos": "",
                         "situacao": "campeao" if camp and x["clube"] == camp else "rebaixado" if caiu else "",
                         "fonte": f"RSSSF ({fonte_id}: {x['grupo'][:40]})",
                         "observacao": "; ".join(o for o in (x.get("obs") or "", nota,
                                                            "desistiu" if x.get("desistiu") else "", cai,
                                                            NOTA_LINHA.get((tp, x["clube"]), "")) if o)})
    for pos, nome, nota in COLOCADOS.get(tp, []):   # colocação sem tabela (1963: o 11º e o 12º; 1973 e 1977)
        r["clf"].append({"posicao": pos, "clube": _c(nome, tp), "situacao": "", "ajuste_pontos": "",
                         "fonte": COLOCADOS_FONTE.get(tp, f"RSSSF ({fonte_id})"), "observacao": nota})
    r["clf"].sort(key=lambda x: x["posicao"])
    if tp == "1961":   # D-310: os 19 dos torneios de cidade, abaixo dos 9 do grupo final
        r["clf"] += _torneios_1961(p, tp, len(r["clf"]) + 1)
    if not r["clf"] and tp == "1953":   # o pódio da Wikipédia
        for pos, c in enumerate((of["campeao"], of.get("vice"), of.get("terceiro")), 1):
            if c:
                r["clf"].append({"posicao": pos, "clube": c, "situacao": "campeao" if pos == 1 else "",
                                 "fonte": "Wikipédia (lista de campeões: campeão, vice e 3º)" if tp not in PODIO or
                                 pos == 1 else PODIO[tp][2], "observacao": ""})
        r["fonte_tabela"] = "Wikipédia"
    if r["clf"] and camp and r["clf"][0]["clube"] != camp:
        r["obs"].append(f"o 1º da classificação ({r['clf'][0]['clube']}) não é o campeão da lista ({camp})")
    r["n"] = len({x["clube"] for x in tabs}) or len(r["clf"])
    # tabelas publicadas: todas as do campeonato
    r["pub"] = [{"fase": fase, "grupo": "" if unica else x["grupo"][:60], "posicao": x["pos"],
                 "nome_fonte": x["nome"], "clube": x["clube"], "jogos": x["jogos"], "vitorias": x["v"],
                 "empates": x["e"], "derrotas": x["d"], "gols_pro": x["gp"], "gols_contra": x["gc"],
                 "pontos": _pontos(x)[0], "fonte": f"RSSSF ({fonte_id}: {x['grupo'][:40]})"}
                for x in tabs if x["pos"] is not None and x["jogos"] is not None]
    # jogos
    for j in p["jogos"]:
        m, v = _c(j["mandante"], tp), _c(j["visitante"], tp)
        pen = re.search(r"(\d+)\s*-\s*(\d+)\s*(?:pen|p\b)", j["obs"])
        gm, gv, obs = j["gm"], j["gv"], []
        k = JOGO_CORRIGE.get((tp, m, v, gm, gv))
        if k:   # D-249
            m, v, gm, gv = k.get("mandante", m), k.get("visitante", v), k["gm"], k["gv"]
            obs.append(k["motivo"])
        if j.get("awd"):   # RC5-304: jogo dado ("awd"), no fim da temporada (os ids dos outros não mudam)
            obs.append(f"W.O.: o {v} não se apresentou")
        r["jogos"].append(_novo(m, v, gm, gv, j["data"], fase=fase, grupo="" if unica else j["grupo"][:60], obs=obs,
                                awd=bool(j.get("awd")), fim=bool(j.get("awd") or j.get("numeral")),
                                fonte_id=fonte_id, obs_fonte=j["obs"],
                                pm=int(pen.group(1)) if pen else None, pv=int(pen.group(2)) if pen else None,
                                prorrogacao=bool(re.search(r"(?i)\baet\b|extra time", j["obs"]))))
        if tp in INTERVALO and not j["data"]:   # D-228
            r["jogos"][-1]["obs"].append(INTERVALO[tp] + " (a página dá só o intervalo)")
    if r["jogos"]:
        r["fonte_jogos"] = "RSSSF"
    # os jogos dos quadros de resultados do zuqiuziliao que fecham com uma tabela da RSSSF (pendência de fonte de
    # 25/12/2026; ler_zuqiuziliao.py), depois dos da RSSSF (os ids dos jogos que já existiam não mudam)
    if a <= 1992:
        zq = ler_zuqiuziliao.quadros(a, p["tabelas"])
        ja = {(j["grupo"], frozenset((j["mandante"], j["visitante"]))) for j in r["jogos"]}
        novos = 0
        for x in zq["jogos"]:
            m, v = _c(x["mandante"], tp), _c(x["visitante"], tp)
            g = "" if unica else x["grupo"][:60]
            if (g, frozenset((m, v))) in ja:
                continue
            obs = ["quadro de resultados do zuqiuziliao (Web Archive, " + f"{a}a.htm), que fecha com a tabela da RSSSF; "
                   "torneio em sede, sem mando: o primeiro time é o da linha do quadro"]
            if x.get("levado"):   # o par já tinha jogado na fase de onde o quadro leva os resultados (quadro que não entrou)
                obs.append("resultado da fase anterior, levado para esta tabela (o par não jogou de novo)")
            if zq["intervalo"]:
                obs.append(zq["intervalo"] + " (a página dá só o intervalo)")   # D-228
            # o jogo que a regra antiga pulava como levado (RC5-302) entra no fim da temporada: os ids dos outros não mudam
            r["jogos"].append(_novo(m, v, x["gm"], x["gv"], None, fase=fase, grupo=g, fonte="zuqiuziliao",
                                    fonte_id=f"zuqiuziliao:{a}a", obs=obs, fim=bool(x.get("placar_repetido"))))
            novos += 1
        if novos:
            r["fonte_jogos"] = "RSSSF e zuqiuziliao" if r["fonte_jogos"] == "RSSSF" else "zuqiuziliao"
            grupos = sorted({x["titulo"] for x in zq["jogos"]})
            r["obs"].append(f"{novos} jogos dos quadros de resultados do zuqiuziliao (Web Archive), que fecham time a time "
                            f"com {len(grupos)} tabela(s) da RSSSF; torneio em sede, sem mando nem data")
    tem = bool(r["clf"] or r["jogos"] or r["pub"])
    if tem:
        ng = len({x["grupo"] for x in r["jogos"]} | {x["grupo"] for x in r["pub"]})
        r["fases"] = [(fase, "liga" if unica else "grupos", "pontos_corridos", "" if unica else ng)]
    r["formato"] = (f"pontos corridos, {r['n']} clubes" if unica else
                    f"torneio em fases, {r['n']} clubes") + (" (só a tabela)" if not r["jogos"] else " (jogos em parte)")
    return r
