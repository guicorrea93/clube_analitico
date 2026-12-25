"""Correções e explicações da coleta da 1ª divisão das Ilhas Virgens Britânicas, edição a edição (entram no relatório).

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
_NOTA2 = "nota em duas linhas: o resto grudava no jogo de baixo"
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2009/10: a nota do W.O. em duas linhas ("[Wolues could not field" / "a team]") grudava no jogo de baixo
    ("brmaagd09", 89): ("[Wolues could not field", "[Wolues could not field a team]", _NOTA2),
    ("brmaagd09", 90): ("            a team]", "", _NOTA2),
    # 2009/10: "Sugar Boys o/w St Lucian Stars [Sugar Boys dns]" (W.O. para o visitante): o leitor só conhece "w/o"
    ("brmaagd09", 130): ("o/w", "l-w", "W.O. para o visitante (\"o/w\")"),
    # 2010/11: notas em duas linhas
    ("brmaagd2011", 93): ("[abandoned at 2-5; match", "[abandoned at 2-5; match apparently annulled]", _NOTA2),
    ("brmaagd2011", 94): ("apparently annulled]", "", _NOTA2),
    ("brmaagd2011", 107): ("[awarded 0-3; abandoned at 0-3", "[awarded 0-3; abandoned at 0-3 in 85' due to mass brawl]", _NOTA2),
    ("brmaagd2011", 108): ("                              in 85' due to mass brawl]", "", _NOTA2),
    # 2012/13: o resto da nota da semifinal ("Ball Stars fielded ineligible players") caía na linha dos autores dos gols
    ("brmaagd2013", 189): ("[awarded 3-0; originally 2-3,", "[awarded 3-0; originally 2-3, Ball Stars fielded ineligible players]", _NOTA2),
    ("brmaagd2013", 190): ("              Ball Stars fielded ineligible players]", "", _NOTA2),
    # 2022/23 e 2023/24: notas em duas ou três linhas
    ("brmaagd2023", 263): ("[abandoned at 1-0, Panthers had insufficiently",
                           "[abandoned at 1-0, Panthers had insufficiently many players left; result stood]", _NOTA2),
    ("brmaagd2023", 264): ("                 many players left; result stood]", "", _NOTA2),
    ("brmaagd2024", 84): ("[abandoned at 1-1 in 83' due to mass",
                          "[abandoned at 1-1 in 83' due to mass brawl; result stood but both clubs had three points deducted]", _NOTA2),
    ("brmaagd2024", 85): ("                                             brawl; result stood but both clubs", "", _NOTA2),
    ("brmaagd2024", 86): ("               had three points deducted]", "", _NOTA2),
    ("brmaagd2024", 161): ("[abandoned at 0-7 at half-time;", "[abandoned at 0-7 at half-time; result stood]", _NOTA2),
    ("brmaagd2024", 162): ("                                             result stood]", "", _NOTA2),
    ("brmaagd2024", 169): ("[abandoned at 7-0 at half-time;", "[abandoned at 7-0 at half-time; result stood]", _NOTA2),
    ("brmaagd2024", 170): ("          result stood]", "", _NOTA2),
    # 2019/20: "Noel Maxwell 3-1(?), 88, 89": o "(?)" atrapalhava os autores (o nome ficava "Noel Maxwell 3-1")
    ("brmaagd2020", 242): ("Noel Maxwell 3-1(?)", "Noel Maxwell 3-1", "dúvida da página no placar parcial do gol"),
    # 2025/26: "[awarded 0-3}" (chave no lugar do colchete)
    ("brmaagd2026", 262): ("[awarded 0-3}", "[awarded 0-3]", "erro de digitação"),
}
# 2019/20: a liga parou em março de 2020 (covid-19) e voltou em 26/07/2020; as datas de julho a dezembro saíam com o ano de
# 2019 (o começo da temporada)
for _n, _d in [(161, "Jul 26"), (170, "Aug 9"), (178, "Aug 16"), (187, "Oct 17"), (193, "Oct 18"), (202, "Oct 24"), (206, "Oct 25"),
               (213, "Oct 31"), (218, "Nov 1"), (224, "Nov 7"), (227, "Nov 8"), (236, "Nov 14"), (240, "Nov 15"), (251, "Nov 21"),
               (253, "Nov 22"), (259, "Nov 28"), (262, "Nov 29"), (271, "Dec 5"), (273, "Dec 6"), (278, "Dec 13")]:
    CONSERTA_TEXTO[("brmaagd2020", _n)] = (f"[{_d}]", f"[{_d}, 2020]", "a volta depois da parada da covid-19 é de 2020")

CORRIGE: dict[tuple[str, str], dict] = {
    # 2009/10: "Islanders w/o Hairoun Stars [Hairoun Stars dns]" (semifinal) vinha sem o lado
    ("2009/10", "brmaagd09:129"): {"esp": "wo_m", "gm": None, "gv": None, "motivo": "W.O. para o Islanders (\"Hairoun Stars dns\")"},
    # 2011/12: "Islanders awd Haitian Stars [Stars did not field a squad in time]" vinha sem o lado
    ("2011/12", "brmaagd2012:94"): {"esp": "wo_m", "gm": None, "gv": None,
                                    "motivo": "W.O. para o Islanders (\"Stars did not field a squad in time\")"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2009/10": ["a 1ª liga com 3 clubes de Tortola e 5 de Virgin Gorda (a fase regular toda em Virgin Gorda, as semifinais e a "
                "final no A.O. Shirley Ground, em Road Town, Tortola); a página tem parte dos jogos da fase regular (6 sem "
                "placar, \"-\") e a tabela \"based on known results\", que fecha com eles",
                "três jogos \"n/p\" (em dois deles um clube não tinha time, \"could not field a team\") ficam como não jogados, "
                "como na tabela da página",
                "as duas semifinais foram W.O. (Hairoun Stars e Sugar Boys não compareceram); a classificação é pela fase "
                "alcançada (campeão, finalista, semifinalistas) e, dentro dela, a ordem da tabela; a \"Top Final Table\" da "
                "página (Islanders, Sugar Boys, St Lucian Stars, Hairoun Stars) dá só os nomes dos quatro primeiros"],
    "2010/11": ["VG United x VG Ballstars, abandonado com 2-5, foi anulado (\"apparently declared void\"): os dois ficam com "
                "15 jogos, como na tabela",
                "One Love United x Islanders (08/01/2011), abandonado aos 85' com 0-3 por briga generalizada, foi dado ao "
                "Islanders por 3-0; os outros W.O. da página vêm com o placar dado (\"awarded 3-0\")"],
    "2011/12": ["a página começa na 8ª rodada; dos jogos de depois, 5 vêm sem placar (\"-\") e vários sem data certa (\"[Mar "
                "?]\", \"[Apr ?]\", \"[May ?]\"): ficam sem data; a tabela final (19/05/2012) não tem os gols e é a "
                "classificação (4 jogos dados por W.O., contados nas derrotas, diz a página)",
                "a Heineken Challenge Cup, logo depois na página (os 4 primeiros da liga), é uma copa e fica de fora: o título "
                "é o da tabela (\"Champions: Islanders\")"],
    "2012/13": ["dois grupos de 6 e mata-mata (semifinais, disputa do 3º lugar e final); a classificação é pela fase "
                "alcançada e, depois, pelos pontos; os três últimos de cada grupo foram rebaixados (a página)",
                "o St Lucian Stars desistiu depois de 5 jogos (\"pulled out of the league due to lack of players\") e os jogos "
                "que faltavam foram anulados (\"n/p\"); Haitian Stars x VG United (\"unk\", \"possibly not played due to "
                "irrelevance\") fica de fora: a tabela dá 9 jogos aos dois",
                "o Sugar Boys perdeu 6 pontos por abandonar a final da Terry Evans Cup (a tabela: \"[-6]\")",
                "a semifinal Ball Stars 3-2 One Love foi dada ao One Love por 3-0: o Ball Stars usou quatro jogadores das Ilhas "
                "Virgens Americanas"],
    "2013/14": ["a \"Premier League 2014\" (6 clubes); a tabela da página é \"based on known results\", com o placar de 1 jogo "
                "da 5ª rodada faltando; 4 jogos vêm sem placar (\"-\") e 2 só com o vencedor (One Love \"lt\" Islanders, Sugar "
                "Boyz \"bt\" Wolues: vitória sem placar); a classificação é a tabela da página (o Rebels rebaixado)",
                "ficam de fora a First Division 2014 e o \"Marlon A. Penn Tournament 2014\" (9 por lado, fevereiro de 2014), "
                "que estão na mesma página e não são o título da lista"],
    "2014/15": ["torneio de 9 por lado (\"Honourable Marlon A. Penn Nine a Side Tournament\"), que a lista põe no BVI "
                "Championship: a página tem 8 jogos dos grupos, as tabelas depois de 2 rodadas, 2 jogos sem placar, 2 W.O. e "
                "a final (Ballstars 0-1 Islanders); a classificação é pela fase alcançada e a ordem das tabelas dos grupos"],
    "2015/16": ["torneio de 9 por lado (\"Nine a Side Tournament\"), que a lista põe no BVI Championship: as tabelas dos grupos "
                "da página são da metade da fase; dos jogos de depois, 2 vêm sem placar e Ballstarz \"drw\" Sugar Boys "
                "(empate sem placar) entra como empate sem gols conhecidos; as semifinais, a disputa do 3º lugar e a final estão completas; a "
                "classificação é pela fase alcançada",
                "a Virgin Gorda Football League 2015, no fim da página, é a liga local e fica de fora"],
    "2016/17": ["Panthers x Sugar Boys de 19/11/2016 não foi jogado (\"n/p\") e foi remarcado para 22/01/2017: fica o jogo "
                "remarcado",
                "a President's Cup (os 4 primeiros depois da liga, \"not for league title\") fica de fora"],
    "2018": ["a lista e a página chamam de \"2018\" (fevereiro a agosto de 2018; a Wikipédia: 2017-18)",
             "One Love United x Islanders (\"reported 1-2 but apparently declared void\") foi anulado e não foi jogado de novo: "
             "os dois ficam com 15 jogos, como na tabela",
             "a President's Cup (os 4 primeiros depois da liga, \"not for league title\") fica de fora"],
    "2019/20": ["a liga parou de 19/03 a 25/07/2020 (covid-19) e acabou em 13/12/2020; o FC Sea Argo desistiu na parada, "
                "depois de 10 jogos (4 W.O. e 6 derrotas), e os resultados dele valem para os adversários (a página): ele fica "
                "em último na classificação, fora da tabela da página",
                "a Presidents Cup de janeiro de 2021 (os 4 primeiros de 2019/20, na página de 2021) fica de fora"],
    "2021": ["a lista e a página chamam de \"2021\" (o \"Super Six\" de fevereiro a setembro de 2021; a Wikipédia: 2020-21): "
             "fase regular de 10 clubes, Super Six dos 6 primeiros (turno único) e final em melhor de três entre os 2 "
             "primeiros da Super Six (o 3º jogo não foi preciso)",
             "na Super Six o empate vai aos pênaltis: a tabela dá \"vencidos/perdidos\" nos pênaltis (\"1 1/0 2\"), que aqui "
             "entram como empates; o vencedor dos pênaltis leva 3 pontos e o perdedor nenhum (os pontos da tabela)",
             "VG United x Panthers da Super Six não foi jogado (\"not refixtured due to irrelevance\")"],
    "2022/23": ["o One Caribbean foi excluído na metade (\"excluded at halfway stage\", 10 jogos); os resultados dele valem "
                "para os adversários (a tabela da página fecha com eles): fica em último na classificação",
                "Rebels x VG United, abandonado com 4-2, foi jogado de novo (2-4): fica o jogo novo"],
    "2023/24": ["Sugar Boys e VG United perderam 3 pontos cada pela briga de 03/12/2023 (o jogo entre eles, abandonado aos "
                "83' com 1-1, valeu); quatro jogos abandonados também valeram com o placar da hora (\"result stood\")"],
    "2025/26": ["o Positive desistiu ou foi excluído depois da 15ª rodada, e todos os jogos que faltavam foram dados aos "
                "adversários por 3-0 (a página)",
                "a BVIFA SuperCup (os 4 primeiros depois da liga) e a Presidents Cup de 2026 ficam de fora"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
