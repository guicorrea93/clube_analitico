"""Correções e explicações da coleta do campeonato nacional da Etiópia, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 1996, final: "[Getnet Motbainor 18' 24', Tsegaye Bati 88']": o minuto com o apóstrofo e sem vírgula entre os dois
    # gols do mesmo jogador; o separador de autores não lia a linha
    ("ethi96", 19): ("Getnet Motbainor 18' 24', Tsegaye Bati 88'", "Getnet Motbainor 18, 24, Tsegaye Bati 88",
                     "minutos com apóstrofo e sem vírgula entre os dois gols do Getnet Motbainor"),
    # 2006/07: "[tba]" é a data ("to be announced") do jogo de baixo, não jogado ("Trans Ethiopia  -  Awassa City"); era
    # lido como autor do gol do jogo de cima (St. George 2-1 Defence)
    ("ethi07", 156): ("[tba]", "", "\"[tba]\" é a data a definir do jogo de baixo, não o autor do gol do jogo de cima"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2006/07: "[Jun ?]" / "Air Force  -  Tikur Abay" / "[Air Force scored at least 2 goals]" / "Air Force 7-0 Metahara
    # Sugar": o cabeçalho sem dia não valia (a linha de baixo não é jogo) e o jogo herdava a data de 20/05
    ("2006/07", "ethi07:285"): {"data": None, "motivo": "jogo de junho sem dia (\"[Jun ?]\"); ficava com a data de 20/05 "
                                                       "dos jogos de cima"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    # 2024/25: "Wolkite City  n/p Defence  [award of 0-3 annulled, Wolkite forfeited and were excluded after round 2]" e,
    # na tabela, "-.Wolkite City  excluded after two no-shows"
    "2024/25": ("Wolkite City", "excluído depois de faltar aos dois primeiros jogos (\"excluded after two no-shows\"); os "
                                "0-3 dados foram anulados e os outros jogos não foram jogados"),
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    **{("2000/01", f"ethi01:{n}"): "pedaço da tabela final, partida pela linha do Wonji Sugar, que não soma (7 + 6 + 10 = "
                                   "23 jogos, não 26); a classificação é a tabela inteira, lida como classificação da página"
       for n in (16, 29, 309, 322)},
    ("2005/06", "ethi06:59"): "tabela depois da 5ª rodada (\"Table:\" logo depois da rodada 5): não é a final",
}
_INV = "O ogol troca o mandante e o visitante (mesma data e mesmo placar) em {n}{q}; fica o mando da RSSSF."
_DATAS = ("O ogol dá a data marcada da rodada, e não a do jogo adiado ou antecipado, em {n} jogos (as \"datas diferentes\" "
          "abaixo, de 4 dias a alguns meses): fica a data da RSSSF.")
_WIKI = ("A tabela do artigo da temporada na Wikipédia en (3ª fonte) difere da RSSSF em {n} linhas ({q}); a da RSSSF fecha "
         "com a soma dos jogos e fica.")
EXPLICACOES: dict[str, list[str]] = {
    "1996": ["Final: os autores dos gols vêm com o minuto e o apóstrofo (\"Getnet Motbainor 18' 24'\"); a linha foi "
             "ajustada para ser lida (ver CONSERTA_TEXTO)."],
    "1999/00": ["A tabela publicada não fecha consigo mesma (381 gols pró e 383 contra; a soma dos jogos dá 378): as cinco "
                "linhas que não fecham com os jogos (Ethiopian Coffee com 2 gols pró a mais; Dire Dawa Railway, Trans "
                "Ethiopia e Dire Dawa Textiles com 1 ou 2 gols contra a mais; Adama City com 1 gol pró a mais) não têm "
                "terceira fonte (não há artigo da temporada na Wikipédia nem jogos no ogol); os placares ficam como a RSSSF "
                "os dá."],
    "2001/02": ["Divergência que fica (sem terceira fonte): o Muger Cement tem na tabela 1 gol pró a menos e 1 contra a mais "
                "que nos jogos, e o Ethiopia Medhin o contrário; nenhum dos dois jogos entre eles (3-3 e 1-0 para o Muger) "
                "explica a diferença sem mudar o resultado."],
    "2004/05": ["A pesquisa dava a temporada como incompleta; a página traz os 182 jogos, e a soma fecha com a tabela final."],
    "2006/07": ["O jogo Air Force 7-0 Metahara Sugar (de junho, sem dia) vem depois da tabela da interrupção, que conta 18 "
                "jogos dos dois clubes: por isso as linhas do Air Force e do Metehara Sugar não fecham (19 jogos na soma). A "
                "classificação é a tabela da interrupção; o jogo fica no pacote.",
                "O \"[tba]\" de 6/2 é a data a definir do jogo Trans Ethiopia x Awassa City (sem resultado), e não o autor "
                "do gol do St. George 2-1 Defence de cima (ver CONSERTA_TEXTO)."],
    "2009/10": [_WIKI.format(n=2, q="Sidama Coffee e Harar Beer com 33 jogos, um a menos")],
    "2010/11": ["A tabela do artigo da temporada na Wikipédia en (3ª fonte) difere da RSSSF em 6 linhas (Mekelakeya, Adama "
                "City, Harar Beer, Trans Ethiopia, Nyala e Fincha Sugar: 1 ou 2 gols, ou um empate no lugar de uma "
                "vitória ou derrota); sem os jogos, fica a tabela da RSSSF."],
    "2011/12": ["A tabela do artigo da temporada na Wikipédia en (3ª fonte) difere da RSSSF em 10 das 14 linhas (gols e, em "
                "5 clubes, vitórias, empates ou derrotas); sem os jogos, fica a tabela da RSSSF, cujos pontos fecham com as "
                "vitórias e os empates de cada linha."],
    "2012/13": [_WIKI.format(n=6, q="1 ou 2 gols; o Ethiopia Medhin com 27 jogos")],
    "2013/14": [_WIKI.format(n=1, q="o Commercial Bank of Ethiopia com 16 gols pró e 23 contra; a RSSSF: 27 e 25")],
    "2016/17": [_INV.format(n="2 jogos", q=" (Dedebit x Ethiopian Coffee e Ethiopian Coffee x Ethio Electric)"),
                "O ogol chama o Jimma Aba Coffee (o Jimma Aba Bunna, promovido em 2015/16) de \"Jimma Aba Jifar\", com o "
                "código 229511, o do Jimma Aba Jifar de 2017/18 em diante (o Jimma City, promovido no fim de 2016/17 e "
                "renomeado depois do acesso): os 30 jogos dele foram casados pela regra de clubes_eth.py.",
                "Commercial Bank of Ethiopia x Dire Dawa City: a RSSSF dá 0-0 e o ogol 1-1; a soma dos jogos da RSSSF fecha "
                "com a tabela dela, e fica o 0-0."],
    "2017/18": [_DATAS.format(n=53)],
    "2018/19": [_DATAS.format(n=36)],
    "2019/20": [_WIKI.format(n=16, q="a tabela da Wikipédia é de depois da 12ª rodada; a da RSSSF, da interrupção, depois "
                                     "da 17ª")],
    "2021/22": [_INV.format(n="1 jogo", q=" (Addis Ababa City x Arba Minch City, que o ogol põe em 25/10 e a RSSSF em "
                                          "24/10)"),
                _DATAS.format(n=36)],
    "2022/23": [_INV.format(n="1 jogo", q=" (Mekelakeya x Wolkite City, que o ogol põe em 13/12 e a RSSSF em 12/12)"),
                "Em 4 jogos de junho e julho o ogol troca o Ethio Electric pelo Ethiopia Medhin (na RSSSF: Ethio Electric "
                "1-2 Hawassa City, Fasil Kenema 0-0 Ethiopia Medhin, Sidama Coffee 1-2 Ethio Electric e Ethiopia Medhin 0-2 "
                "Hadiya Hossana): a soma dos jogos da RSSSF fecha com a tabela dela e com a da Wikipédia en; ficam os da "
                "RSSSF."],
    "2023/24": ["Mekelakeya x Shashemene City: a RSSSF dá 2-2 e o ogol 0-0; a soma dos jogos da RSSSF fecha com a tabela "
                "dela, e fica o 2-2."],
    "2024/25": ["Em 2 jogos de janeiro o ogol dá outro adversário: Welwalo Adigrat University 0-2 \"Wolkite City\" (na "
                "RSSSF, 0-2 Welayta Dicha, em 15/01; o Wolkite já tinha sido excluído) e Ethiopia Medhin 2-0 \"Bahir Dar "
                "City\" (na RSSSF, 2-0 Hawassa City, em 16/01); a soma dos jogos da RSSSF fecha com a tabela dela e com a "
                "da Wikipédia en; ficam os da RSSSF."],
    "2025/26": [_INV.format(n="2 jogos", q=" (os dois Mekelakeya x Negele Arsii)")],
}
