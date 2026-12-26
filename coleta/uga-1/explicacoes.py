"""Correções e explicações da coleta da 1ª divisão de Uganda, edição a edição (entram no relatório).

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
    # 1986, Buikwe: "28  8 15 15  28-44  21" (8+15+15 = 38 jogos); com 2 pontos por vitória, 21 pontos são 8 vitórias e
    # 5 empates, e 8+5+15 = 28
    ("oeghist", 941): ("28   8 15 15", "28   8  5 15", "a linha do Buikwe traz 15 empates (8+15+15 = 38 jogos); os "
                                                       "21 pontos (2 por vitória) e os 28 jogos dão 5 empates"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2004, 11/08: "Moyo  awd Mityana  [annulled; was awarded 2-0 as Mityana dns]": a vitória dada foi anulada; a linha do
    # Moyo na tabela (15 jogos, 0-0-15, 9-41) não conta o jogo
    ("2004", "oeg04:358"): {"esp": "anulado", "gm": None, "gv": None,
                            "motivo": "a vitória dada ao Moyo (2-0, \"Mityana dns\") foi anulada (\"annulled; was awarded "
                                      "2-0\"); a tabela não conta o jogo (Moyo: 15 jogos, 0-0-15, 9-41)"},
    # 2006/07, 12/07: "Heroes  n/p Mukono  [awarded 0-2, Heroes obtained a court order blocking the stadium]": não houve
    # jogo, mas o resultado foi dado ao Kanoni Mukono United; as linhas dos dois na tabela contam o 0-2
    ("2006/07", "oeg07:473"): {"oficial": (0, 2),
                               "motivo": "jogo não disputado (o Mbale Heroes conseguiu na justiça o bloqueio do estádio) e "
                                         "dado ao Kanoni Mukono United por 0-2 (\"awarded 0-2, Heroes obtained a court "
                                         "order\"); a tabela conta o 0-2 nas linhas dos dois"},
    # 2009/10, 26/02: "Iganga  abd Victors  [awarded 3-0; abandoned at 1-0, Victors walked off]": abandonado no 1-0 e dado
    # ao Iganga; a tabela conta o 3-0 (Iganga: 34 jogos, 25 gols pró; Victors: 30 gols contra)
    ("2009/10", "oeg2010:440"): {"oficial": (3, 0),
                                 "motivo": "jogo abandonado no 1-0 (o Victors saiu de campo) e dado ao Iganga Town Council "
                                           "por 3-0 (\"awarded 3-0; abandoned at 1-0, Victors walked off\"); a tabela "
                                           "conta o 3-0 nas linhas dos dois"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    "2000": ("State House", "desistiu com todos os resultados cancelados (\"State House FC (Kampala) withdrew and all "
                            "their results were cancelled\"; a campanha até ali: 25 jogos, 19 pontos)"),
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1972": ["A página só traz o topo da classificação na interrupção (\"Standings at abandonment\": 1. Army, 2. Lint "
             "Marketing Board); o Army é o Simba FC (\"Army renamed Simba FC\", 1975). Sem campeão (decisão do "
             "Guilherme, 22/12/2026)."],
    "1973": ["A página só traz o líder na interrupção (Army, o Simba FC). O artilheiro da Wikipédia (Joy Ssebuliba, Lint, "
             "17) não entra: a temporada não terminou. Sem campeão (decisão do Guilherme, 22/12/2026)."],
    "1986": ["A linha do Buikwe foi consertada (15 empates para 5; ver CONSERTA_TEXTO): sem isso ela não era lida."],
    "1988": ["O site da FUFA dá a mesma tabela para 1988 e 1989 (a RSSSF a põe em 1989); para 1988 só o campeão (SC "
             "Villa) e o 2º (Express)."],
    "2000": ["As marcas de data sem dia na linha de baixo do jogo (\"Feb/Mar\", \"Mar\", \"Apr\") saem da coluna dos "
             "autores (não são autores). Os jogos que faltam na página não têm outra fonte (pesquisa de 25/12/2026)."],
    "2001": ["Duas linhas de data sem dia na linha de baixo do jogo (\"[Mar/Apr ?]\", depois de Iganga x Police, e "
             "\"[tba]\", depois de Military Police x SC Villa) eram lidas como autores de gol e saíram (e o \"Apr\" de "
             "SCOUL x Mbale Heroes, da coluna dos autores).",
             "O artilheiro (Hassan Mubiru, Express, 27) tem a 2ª fonte no Kawowo (\"The legends: Uganda Super League top "
             "scorers since league inception\", 16/04/2012, cópia do Internet Archive); a Wikipédia dá 24.",
             "Os jogos que faltam na página não têm outra fonte (pesquisa de 25/12/2026)."],
    "2002": ["A pesquisa de 25/12/2026 não achou fonte segura para os jogos que faltam na página (entre eles 7 jogos sem "
             "placar conhecido): nada entra."],
    "2002/03": ["Os jogos do Akol FC no returno foram anulados (\"all matches Akol in 2nd half of season annulled\"): "
                "ficam no pacote como anulados, com o placar original na observação; a tabela não os conta.",
                "Os jogos que faltam na página não têm outra fonte (pesquisa de 25/12/2026)."],
    "2004": ["Moyo Town Council x Mityana UTODA (11/08) foi anulado (\"annulled; was awarded 2-0 as Mityana dns\"; ver "
             "CORRIGE): com isso a linha do Moyo fecha com a tabela (15 jogos, 0-0-15, 9-41).",
             "As linhas do Mityana UTODA, Mbale Heroes, Ruhinda FC e Old Timers FC ainda não fecham com a tabela (faltam "
             "2 jogos na página e algum placar difere); a pesquisa de 25/12/2026 não achou fonte que feche: fica a tabela.",
             "Os artilheiros (David Kiwanuka, URA, e Robert Ssentongo, Simba, 10; a lista da RSSSF é de 11 de outubro) têm "
             "a 2ª fonte no Kawowo (16/04/2012, cópia do Internet Archive); a Wikipédia dá Osborn Mundia (Kinyara), 13."],
    "2006": ["Os 3 últimos jogos da página (Express 0-1 URA, 12/08; Victors 2-0 KB Lions, dado, 13/08; KB Lions 0-2 "
             "Kinyara, dado, sem data) ficavam de fora: a linha do Express x URA traz na coluna da direita o fim da nota "
             "do jogo de cima (\"Tusker Cup]\") e o leitor tomava o \"Cup\" pelo título da copa. O leitor foi consertado "
             "(ler_rsssf.fim_padrao) e a soma dos jogos fecha com a tabela."],
    "2006/07": ["Mbale Heroes x Kanoni Mukono United (12/07) não foi disputado (o Heroes conseguiu na justiça o bloqueio "
                "do estádio) e foi dado ao Kanoni Mukono United por 0-2 (ver CORRIGE): a soma dos jogos fecha com a "
                "tabela."],
    "2007/08": ["Os artilheiros (Bruno Olobo, Simba, e Brian Omwony, KCC, 15) têm a 2ª fonte no Kawowo (16/04/2012, "
                "cópia do Internet Archive); a Wikipédia dá os mesmos 15 gols, mas o Olobo no Police."],
    "2009/10": ["A tabela tira 3 gols por jogo em que o clube não foi (\"3 points and 3 goals deducted for no show\"): "
                "o SC Villa (6), o Arua Central (6) e o Boroboro Tigers (3); por isso os gols pró da tabela são menores "
                "que os dos jogos.",
                "Iganga Town Council x Victors (26/02) foi abandonado no 1-0 (o Victors saiu de campo) e dado ao Iganga por "
                "3-0 (ver CORRIGE): as linhas dos dois fecham com a tabela."],
    "2014/15": ["A tabela soma 3 gols contra ao URA FC e ao Kiira Young pelo jogo da rodada 18 a que não foram (\"3 "
                "points deducted and 3 goals against added for failure to honour fixtures in round 18\"): por isso os "
                "gols contra da tabela são maiores que os dos jogos."],
    "2017/18": ["A tabela tira 2 gols pró do SC Villa (violência da torcida na rodada 3) e 1 do Kirinya-Jinja, hoje "
                "Busoga United (ofensas da comissão técnica ao árbitro na rodada 8) (\"2 points and 2 goals deducted\", "
                "\"1 point and 1 goal deducted\"): por isso os gols pró da tabela são menores que os dos jogos."],
    "2019/20": ["A tabela tira 3 gols pró do Uganda Police FC (33 para 30; não foi ao jogo da rodada 1) e 6 do Proline FC "
                "(24 para 18; não foi ao da rodada 3) (\"3 points and 3 goals scored deducted for no show\"): por isso "
                "os gols pró da tabela são menores que os dos jogos."],
    "2021/22": ["A tabela tira 2 gols pró do Onduparaka FC pelo jogo abandonado da rodada 13 (\"2 points and 2 goals "
                "scored deducted\"): por isso os gols pró da tabela são menores que os dos jogos."],
    "2022/23": ["A tabela tira gols pró por confusão da torcida (\"points and goals deducted\"): 2 do Onduparaka FC (antes "
                "da temporada, pelo jogo de 06/05/2022 contra o Arua Hill), 2 do SC Villa (rodada 7) e 3 do Busoga "
                "United (rodada 8): por isso os gols pró da tabela são menores que os dos jogos."],
    "2025/26": ["A tabela tira 3 gols pró do Buhimba United Saints (16 para 13; não foi ao jogo da rodada 28: \"3 points "
                "and 3 goals deducted because of their no show\"): por isso os gols pró da tabela são menores que os dos "
                "jogos."],
}
