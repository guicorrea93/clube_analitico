"""Correções e explicações da coleta da 1ª divisão de Turks e Caicos, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}

_SEM_GC = ("a tabela não traz os gols sofridos de quem teve jogo sem placar (\"goals against not listed\"): ficam os gols dos "
           "resultados conhecidos, que a página dá entre colchetes")
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 1999: "[Nar 28]"
    ("turkscaicos99", 34): ("[Nar 28]", "[Mar 28]", "erro de digitação na data"),
    # 2001 (Micro Soccer League): as linhas da tabela dos clubes com jogo sem placar ("bt"/"lt") trazem os gols pró com os da
    # vitória sem placar e nenhum gol sofrido ("17-   21   [*3,*9] [13- 5]"); a página dá entre colchetes os gols dos
    # resultados conhecidos, que são os dos jogos daqui
    **{("turkscaicos01", n): (a, b, _SEM_GC) for k in (0, 83) for n, a, b in (
        (43 + k, "17-   21   [*3,*9] [13- 5]", "13- 5  21   [*3,*9]"),
        (44 + k, "20-   17   [*1,*3] [16- 7]", "16- 7  17   [*1,*3]"),
        (46 + k, "12-   13   [*1,*3] [11- 8]", "11- 8  13   [*1,*3]"),
        (47 + k, " 9-   13   [*3,*9] [ 6- 9]", " 6- 9  13   [*3,*9]"),
        (50 + k, " 5-    6   [*3]    [ 5-18]", " 5-18   6   [*3]"),
        (51 + k, " 1-    4   [*3]    [ 1-20]", " 1-20   4   [*3]"))},
    # 2002/03: a nota do jogo anulado continua na linha da data do jogo de baixo ("[Mar 1]   annulled]"), que não era lida
    # como data; e a data do jogo repetido ("[Mar 3, replay]") virava nota do jogo de cima
    ("turkscaicos03", 98): ("apparently", "apparently annulled]", "nota que continua na linha de baixo"),
    ("turkscaicos03", 99): ("annulled]", "", "nota que continua na linha de baixo"),
    ("turkscaicos03", 101): ("[Mar 3, replay]", "[Mar 3]", "data do jogo repetido lida como nota do jogo de cima"),
    # 2016: os 4 jogos dados ao adversário depois que o Grand Turk United desistiu (por volta de 19/05) vêm sem data e herdavam
    # a do jogo de cima (17/05)
    ("turkscaicos2016", 106): ("four fixtures were awarded 0-3 losses against them:", "[date unknown]", "jogos sem data"),
    # 2019: a 1ª rodada do playoff ("Round 1": 3º x 6º e 4º x 5º, os vencedores vão às semifinais) é mata-mata
    ("turkscaicos2019", 130): ("Round 1", "Quarterfinals", "1ª rodada do mata-mata (os vencedores vão às semifinais)"),
    # 2019/20: a nota do jogo abandonado ("result stood") continua na linha de baixo
    ("turkscaicos2020", 65): ("Beaches walked off;", "Beaches walked off; result stood]", "nota que continua na linha de baixo"),
    ("turkscaicos2020", 66): ("result stood]", "", "nota que continua na linha de baixo"),
    # 2021/22: a nota do W.O. ("Beaches could not field a team") continua na linha do jogo de baixo
    ("turkscaicos2021", 200): ("Beaches could not", "Beaches could not field a team]", "nota que continua na linha de baixo"),
    ("turkscaicos2021", 201): ("field a team]", "", "nota que continua na linha de baixo"),
    # 2021/22: os autores da final vêm com o placar parcial de cada gol, e o 2º gol do Jeff Beljour só com o placar ("Jeff
    # Beljour 0-1, 2-4"), e no fim o placar do intervalo e do tempo normal ("half-time: 0-2, full-time: 2-2"), que o leitor
    # dos autores não aceita: o nome vai também no 2º gol e o placar do intervalo sai (fica no relatório)
    ("turkscaicos2021", 227): ("Jeff Beljour 0-1, 2-4,", "Jeff Beljour 0-1, Jeff Beljour 2-4,", "autores da final"),
    ("turkscaicos2021", 228): ("; half-time: 0-2, full-time: 2-2]", "]", "autores da final"),
    # 2022/23: a nota do jogo anulado continua na linha da data do jogo de baixo ("[Dec 11]   Blue Hills forfeited]")
    ("turkscaicos2023", 67): ("earlier awarded 3-0,", "earlier awarded 3-0, Blue Hills forfeited]", "nota que continua na linha de baixo"),
    ("turkscaicos2023", 68): ("Blue Hills forfeited]", "", "nota que continua na linha de baixo"),
    ("turkscaicos2023", 55): ("earlier awarded 0-3,", "earlier awarded 0-3, Blue Hills forfeited]", "nota que continua na linha de baixo"),
    ("turkscaicos2023", 56): ("Blue Hills forfeited]", "", "nota que continua na linha de baixo"),
    ("turkscaicos2023", 62): ("earlier awarded 0-3,", "earlier awarded 0-3, Blue Hills forfeited]", "nota que continua na linha de baixo"),
    ("turkscaicos2023", 63): ("Blue Hills forfeited]", "", "nota que continua na linha de baixo"),
    # 2017, 2018, 2019 e 2025/26: a nota do W.O. continua na linha de baixo (a da data ou a do jogo seguinte)
    ("turkscaicos2017", 126): ("Small World United showed", "Small World United showed with insufficiently many players]",
                               "nota que continua na linha de baixo"),
    ("turkscaicos2017", 127): ("with insufficiently many players]", "", "nota que continua na linha de baixo"),
    ("turkscaicos2018", 90): ("Full Physic could not", "Full Physic could not field a team]", "nota que continua na linha de baixo"),
    ("turkscaicos2018", 91): ("field a team]", "", "nota que continua na linha de baixo"),
    ("turkscaicos2019", 140): ("Cheshire Hall could not", "Cheshire Hall could not field a team]", "nota que continua na linha de baixo"),
    ("turkscaicos2019", 141): ("field a team]", "", "nota que continua na linha de baixo"),
    ("turkscaicos2026", 155): ("Teachers could not", "Teachers could not field a team]", "nota que continua na linha de baixo"),
    ("turkscaicos2026", 156): ("field a team]", "", "nota que continua na linha de baixo"),
}

_BLUE = ("o Blue Hills desistiu do Apertura e todos os jogos dele foram anulados (\"withdrew; all results annulled\"); antes, "
         "o jogo tinha sido dado ao adversário")
CORRIGE: dict[tuple[str, str], dict] = {
    # 2002: jogos dados fora de campo ("[awarded]") com o placar 3-0 do tribunal
    ("2002", "turkscaicos02:60"): {"esp": "awd", "gm_of": 0, "gv_of": 3, "gm": None, "gv": None,
                                   "motivo": "jogo dado fora de campo (\"awarded\"): 0-3 para o Catholic Church"},
    ("2002", "turkscaicos02:72"): {"esp": "awd", "gm_of": 3, "gv_of": 0, "gm": None, "gv": None,
                                   "motivo": "jogo dado fora de campo (\"awarded\"): 3-0 para o Beaches"},
    ("2002", "turkscaicos02:93"): {"esp": "awd", "gm_of": 3, "gv_of": 0, "gm": None, "gv": None,
                                   "motivo": "jogo dado fora de campo (\"awarded\"): 3-0 para o SWA Sharks (\"Parrot Cay "
                                             "apparently withdrawn\")"},
    # 2022/23: os jogos do Blue Hills que tinham sido dados ao adversário também foram anulados
    ("2022/23", "turkscaicos2023:55"): {"esp": "anulado", "motivo": _BLUE},
    ("2022/23", "turkscaicos2023:62"): {"esp": "anulado", "motivo": _BLUE},
    ("2022/23", "turkscaicos2023:67"): {"esp": "anulado", "motivo": _BLUE},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1999": ["a primeira liga (\"National Western Union Football League\"); o Tropic All Stars era um time só de haitianos (a "
             "página)"],
    "2000": ["a página tem 9 dos 12 jogos; os outros 3 (Beaches x Sans Complex, Masters x Beaches, Provo x Sans Complex) só "
             "com um placar provável entre colchetes (\"[7-0?]\", \"[8-2?]\", \"[3-3?]\"), que fica de fora; a própria página "
             "avisa que a tabela final não fecha com os resultados conhecidos (\"final table cannot be made to fit\"): a "
             "classificação é a tabela da página",
             "a copa de 2000 (\"Cup 2000\", campeão Masters), no fim da página, fica de fora"],
    "2001": ["a Micro Soccer League (jogos de menos de 30 minutos, \"matches apparently last less than 30 minutes\"): fase de "
             "liga e mata-mata dos 8 primeiros; o SWA Sharks foi campeão no mata-mata com mais derrotas que vitórias (a página); "
             "o KPMG Provo 7 Championship, no começo da página, fica de fora",
             "os jogos da 3ª rodada vêm marcados como deduzidos (\"[inferred]\"), e 5 jogos só dizem quem venceu (\"bt\"/\"lt\"): "
             "entram como vitória sem placar",
             "o empate sem placar \"Allegro drw Atlas [0-3?]\" (1ª rodada) fica de fora: a tabela da página tem um jogo e um "
             "empate a mais para os dois",
             "a tabela não traz os gols sofridos de quem teve vitória sem placar (\"goals against not listed\") e conta nos "
             "gols pró os dessas vitórias: ficam os gols dos resultados conhecidos, que a página dá entre colchetes",
             "Coxco e Allegro dividiram o 3º lugar (\"both teams share third place\", 0-0 na disputa): o Coxco fica em 3º pela "
             "fase de liga"],
    "2002": ["o Men's Summer Tournament (2 grupos de 4 e mata-mata); a final (Beaches x Barefoot) foi abandonada em 2-2 aos 86' "
             "e o Beaches declarado campeão (\"Beaches declared champions\"); o Barefoot fica como vice",
             "a disputa do 5º ao 8º lugar (\"Semifinals places 5-8\" e \"Sixth Place Match\") entra como fase; o Parrot Cay "
             "\"apparently withdrawn\""],
    "2002/03": ["a tabela tira do RMC Master Hammer os pontos e os gols do 9-0 sobre o SWA Sharks de 25/01/2003 (\"points and "
                "goals not awarded to Master Hammer\"), mas conta o jogo para o SWA Sharks: os gols pró do Master Hammer na "
                "tabela são 9 a menos que nos jogos, e os pontos dele ficam com o ajuste de -3 da tabela; fica o placar de campo",
                "Caribbean All Stars x SWA Sharks de 01/02/2003 (2-0) foi anulado (\"apparently annulled\") e jogado de novo em "
                "03/03 (1-0)",
                "a copa (\"Turks and Caicos Islands Cup 2002/03\"), no fim da página, fica de fora"],
    "2003/04": ["PWC Athletic (KPMG United) x Caribbean All Stars de 05/05/2004 foi abandonado e não conta na tabela",
                "a Fidelity Cup, no fim da página, fica de fora"],
    "2004/05": ["os dois últimos jogos (KPMG x Caribbean All Stars e Cost Right x Provopool) vêm sem placar: a página não sabe "
                "se foram jogados (\"uncertain whether final two matches were played\"); a tabela não os conta"],
    "2005/06": ["os resultados das últimas rodadas não são conhecidos (\"remaining results not known; Cost Right FC won "
                "league\"): a classificação é a tabela da página, que fecha com os 25 jogos conhecidos",
                "a FA Cup, no fim da página, fica de fora"],
    "2006/07": ["PWC Athletic x Provo Haitian Stars (24/03/2007) vem sem placar e a tabela não o conta; dois jogos vêm como "
                "\"awarded?\" (3-0 contra o Cost Right): ficam como na página, que os conta como 3-0",
                "a President's (League) Cup, no fim da página, fica de fora"],
    "2007/08": ["a página tem só a tabela final"],
    "2008/09": ["a President's Cup 2009, no fim da página, fica de fora"],
    "2009/10": ["\"AFC Academy\" é o Academy Eagles (a lista de campeões) e \"AFC National\" é outro clube; a President's Cup, "
                "no fim da página, fica de fora"],
    "2014/15": ["o Trailblazers se fundiu com o Flamingo (que não chegou a jogar) depois da 1ª rodada, no Mango Reef "
                "Trailblazers, que desistiu depois de mais um jogo: todos os resultados dele foram anulados e os jogos que "
                "faltavam não foram disputados; Cheshire Hall 7-1 SWA Sharks foi anulado (jogadores irregulares do Cheshire "
                "Hall) e jogado de novo (5-5)",
                "as rodadas da página não seguem a ordem das datas (\"the originally fixtured rounds have no chronological "
                "meaning anymore\"): valem as datas"],
    "2016": ["o Grand Turk United desistiu por volta de 19/05/2016 e os 4 jogos que faltavam foram dados aos adversários por "
             "3-0, sem data na página"],
    "2017": ["fase regular em turno único; os 4 primeiros jogaram uma liga (\"Champions Playoff\") e os 2 primeiros dela a "
             "final (Beaches 4-4 Academy, 7-6 nos pênaltis); os 3 últimos jogaram o \"Plate Playoff\" e a final dele (o 5º "
             "lugar)",
             "Beaches x Academy do Champions Playoff não foi jogado (\"not played due to irrelevance\") e foi dado como 0-0, "
             "como a tabela conta"],
    "2018": ["o time principal da Academy passou a se chamar Academy Jaguars (aqui Academy Eagles, como a lista de campeões) e "
             "o time júnior, novo na liga, Academy Eagles (aqui \"Academy Eagles (2018)\")"],
    "2019": ["fase regular, 1ª rodada do playoff (3º x 6º e 4º x 5º), semifinais e final"],
    "2019/20": ["Apertura, Clausura e um playoff entre os 2 primeiros de cada torneio; o Clausura foi suspenso depois de 2 "
                "rodadas e abandonado (covid-19), o playoff cancelado e o SWA Sharks declarado campeão como vencedor do "
                "Apertura (\"declared champions as Apertura winners\")",
                "Beaches x Academy Jaguars (Apertura) foi abandonado em 3-4 aos 69' (o Beaches saiu de campo) e o placar ficou"],
    "2021/22": ["a final da PPL (Blue Hills, vencedor do Apertura, x SWA Sharks, do Clausura) terminou 2-2 no tempo normal "
                "(0-2 no intervalo) e o SWA Sharks ganhou na prorrogação (4-2)"],
    "2022/23": ["o Blue Hills desistiu no meio do Apertura e todos os jogos dele foram anulados: fica fora da edição; a tabela "
                "da página já não conta esses jogos",
                "a final da PPL foi cancelada: o SWA Sharks ganhou o Apertura e o Clausura",
                "Academy Eagles x Beaches (Clausura) não foi jogado (\"not refixtured due to irrelevance\")"],
    "2023/24": ["a final da PPL foi cancelada: o Academy Eagles ganhou o Apertura e o Clausura; o Flamingo saiu antes do "
                "Clausura (\"withdrew or excluded\")"],
    "2024/25": ["a final da PPL terminou 3-3 na prorrogação e o SWA Sharks ganhou nos pênaltis (5-4)"],
    "2012": ["HAB FC x SWA Sharks FC e SWA Sharks FC x HAB FC, os dois em 7/4 e os dois W.O. do HAB, existem: a página marcou os "
             "dois jogos para o mesmo dia, em dois tempos de 45 minutos (\"both matches ... were to be played at Apr 7 over one "
             "half of 45 minutes each\"); ficam os dois, com a observação, e a exceção na trava do jogo em dobro (DOBROS_OK; "
             "TCA1-002)"],
}
# observação de um jogo, além das que o importar.py escreve: (temporada, "página:linha") -> texto
_HAB_SWA = ("os dois jogos entre HAB e SWA Sharks foram marcados para 7/4, em dois tempos de 45 minutos, por causa de adiamentos; "
            "o HAB não teve time e perdeu os dois (a página: \"both matches between HAB and SWA Sharks FC were to be played at Apr "
            "7 over one half of 45 minutes each ... HAB could not field a team and forfeited both fixtures\"; TCA1-002)")
OBS_JOGO: dict[tuple[str, str], str] = {("2012", "turkscaicos2012:71"): _HAB_SWA, ("2012", "turkscaicos2012:72"): _HAB_SWA}
# jogo em dobro que existe de verdade (testar_carga.py): [(temporada, data, mandante, visitante, motivo)]
DOBROS_OK: list[tuple[str, str, str, str, str]] = [
    ("2012", "2012-04-07", "HAB FC", "SWA Sharks FC", "os dois jogos do turno e returno no mesmo dia, dois W.O. do HAB (TCA1-002)"),
]
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
