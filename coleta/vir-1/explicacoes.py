"""Correções e explicações da coleta da 1ª divisão das Ilhas Virgens Americanas, edição a edição (entram no relatório).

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
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2018/19: a nota das semifinais de volta ocupa duas linhas, ao lado dos dois jogos; o "Feb 14" da 2ª linha virava a data do
    # Helenites x Raymix (jogado em 3/2, "Second Legs [Feb 3]")
    ("usamaagd2019", 124): ("[both fielded an ineligible player; on",
                            "[both fielded an ineligible player; on Feb 14 it was decided the result stood]",
                            "nota quebrada em duas linhas"),
    ("usamaagd2019", 125): ("Feb 14 it was decided the result stood]", "", "2ª linha da nota do jogo de cima, lida como a data"),
    # 2004/05: o minuto com dúvida ("Terrance Jones 85?") ia inteiro para o campo do minuto
    ("usamaagd05", 22): ("Terrance Jones 85?]", "Terrance Jones 85]", "minuto com dúvida (\"85?\")"),
    # 2015/16: a final dá o placar parcial depois de cada gol ("Kurtly Peter 1-0") em vez do minuto, e o placar do intervalo
    # ("HT 1-1"): o leitor de autores não entende e o último virava parte do nome
    ("usamaagd2016", 39): ("[Kurtly Peter 1-0, Chad St. Croix 2-2; Derron Mcleod (pen) 1-1, Alanje Rogers 1-2,",
                           "[Kurtly Peter, Chad St. Croix; Derron Mcleod (pen), Alanje Rogers,",
                           "placar parcial no lugar do minuto"),
    ("usamaagd2016", 40): ("Clyford Hypolite 2-3; HT 1-1]", "Clyford Hypolite]", "placar parcial e do intervalo no lugar do minuto"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2008/09: "Skills w/o Helenites [Helenites dns]" na disputa do 3º lugar: W.O. para o Skills
    ("2008/09", "usamaagd09:33"): {"esp": "wo_m", "gm": None, "gv": None,
                                   "motivo": "W.O. para o Skills na disputa do 3º lugar (\"Helenites dns\")"},
    # 2018/19: "Helenites n/p Unique [moved to Jan 13 as part of round 10]" é o mesmo jogo de 13/01/2019 (Helenites 1-3 Unique,
    # "[moved from round 5]"): a linha da 5ª rodada sai
    ("2018/19", "usamaagd2019:59"): {"descartar": True, "motivo": "jogo adiado para 13/01/2019, onde a página dá o placar "
                                                                 "(Helenites 1-3 Unique): a linha da 5ª rodada não conta"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1997/98": ["a lista da RSSSF marca a temporada com \"?\" (\"presumably the first time an overall title was played for\"); "
                "a página da temporada tem só alguns jogos do St. John United na liga de Saint Thomas (\"MI Roc Masters probably "
                "won championship\", de Saint Thomas)"],
    "1999/00": ["a fase nacional (\"National Championship (Federation Cup)\") tem só as semifinais e a final, sem datas; o "
                "\"Championship Playoff\" Waitikubuli x UWS Upsetters (0-0 e 0-5), no alto da página, é o desempate da liga de "
                "Saint Thomas e fica de fora"],
    "2001/02": ["a disputa do 3º lugar (\"Third Place Match [Feb 24, 2002]\") está na página sem os clubes e sem o placar: "
                "Helenites e Rovers, os perdedores das semifinais, ficam empatados em 3º pela fase alcançada"],
    "2004/05": ["antes das semifinais houve uma rodada (\"Round 1 [Mar 13]\") com os mesmos 4 clubes; a página não explica o "
                "formato, e os jogos entram como 1ª fase",
                "Rovers 4-1 Positive Vibes vem com a dúvida \"[1-4?]\" na página (o Collister Fahie, autor do 1º gol, jogava no "
                "Positive Vibes, que fez os 2 gols dele na final): fica o 4-1 da página, com a dúvida na observação do jogo"],
    "2006/07": ["a disputa do 3º lugar é \"New Vibes bt Chelsea\": a página diz só quem venceu, sem o placar"],
    "2007/08": ["o \"Association's Cup\" foi jogado em turno único (\"played as single round robin\"), sem final: campeão o 1º "
                "da tabela (Positive Vibes, com o mesmo número de pontos do New Vibes e saldo melhor)"],
    "2013/14": ["a fase nacional foi só a final, em ida e volta, entre os campeões das ligas de Saint Croix e de Saint Thomas: "
                "1-0 para o Positive Vibes e 3-0 para o Helenites"],
    "2015/16": ["o Unique entrou no lugar do Rovers, 2º da liga de Saint Croix, em 11/02/2016 (\"for unknown reasons\")"],
    "2016/17": ["\"Positive Vibes Victory\" (\"Pos. Vibes Victory\", \"Positive Vibes V.\") aparece só nesta temporada, quando "
                "nem o Positive Vibes nem o Haitian Victory jogam a liga de Saint Thomas: pode ser a fusão dos dois, mas a "
                "página não diz, e o clube fica separado (clubes_vir.py)"],
    "2018/19": ["a Premier League de verdade, com 4 clubes de cada ilha (\"teams play those of same island twice and of other "
                "island once\"), e o mata-mata dos 4 primeiros; sem disputa do 3º lugar (a página põe Unique em 3º e Raymix em "
                "4º pelo saldo das semifinais)",
                "as duas semifinais de volta vêm com a nota \"both fielded an ineligible player; on Feb 14 it was decided the "
                "result stood\", em duas linhas, ao lado dos dois jogos: fica no UWS x Unique, e os placares valem",
                "a tabela da fase regular aparece duas vezes na página (no começo e depois dos jogos), igual"],
    "2019/20": ["campeonato abandonado (\"league suspended as of Mar 14 due to Covid-19 pandemic and eventually abandoned\"): "
                "26 jogos disputados; os adiados e os que não chegaram a ser jogados (\"n/p\") ficam como não disputados; a "
                "classificação é a tabela da parada, que fecha com os jogos"],
    "2022/23": ["o \"Association Club Championship\" voltou depois de 5 anos sem título nacional (furacão em 2017/18 e "
                "covid-19)"],
    "2024": ["a federação chamou o quadrangular de \"Premier League Championship\", mas o formato é o do antigo Association's "
             "Cup (a página), não o da Premier League de 2018/19 e 2019/20"],
    "2025": ["\"Premier League Championship\", com o formato do antigo Association's Cup; o CAPA (Champion Athletic Performance "
             "Academy) foi campeão da liga de Saint Croix"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
