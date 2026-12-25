"""Correções e explicações da coleta da 1ª divisão da Guiana Francesa, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
- NOTAS_CLASSIFICACAO: nota de uma linha da classificação: (temporada, clube) -> nota.
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2003/04, rodadas 1 e 3: a nota do jogo quebra na linha de baixo, ao lado de outro jogo: vai inteira para a linha do jogo
    ("frguy04", 30): ("[reported 1-0 but apparently", "[reported 1-0 but apparently awarded win for St.-Georges]",
                      "a nota inteira na linha do jogo (ela quebrava ao lado do jogo de baixo)"),
    ("frguy04", 31): ("awarded win for St.-Georges]", "", "o jogo sem a nota do jogo de cima"),
    ("frguy04", 32): ("[originally 1-2; temporarily awarded", "[originally 1-2; temporarily awarded win for Iracoubo but "
                      "later replayed]", "a nota inteira na linha do jogo (ela quebrava ao lado do jogo de baixo)"),
    ("frguy04", 33): ("win for Iracoubo but later replayed]", "", "o jogo sem a nota do jogo de cima"),
    ("frguy04", 52): ("[originally 0-0; temporarily awarded", "[originally 0-0; temporarily awarded win for Le Geldar but "
                      "later replayed]", "a nota inteira na linha do jogo (ela quebrava ao lado do jogo de baixo)"),
    ("frguy04", 53): ("win for Le Geldar but later replayed]", "", "o jogo sem a nota do jogo de cima"),
    # 2003/04: "[replay?]" é o título do jogo refeito de baixo (Iracoubo x Matoury); o leitor o punha como nota do jogo de cima
    ("frguy04", 35): ("[replay?]", "", "título do jogo refeito de baixo, que ia como nota de Remire x Sinnamary"),
    # 2004/05: "[later]" e "[Sep 10?, replay]" não são datas: os dois jogos herdavam o 14/05 da rodada 18 (o refeito de
    # Iracoubo x Sinnamary ficava no mesmo dia do jogo anulado)
    ("frguy05", 165): ("[later]", "[date unknown]", "\"later\": jogo adiado, sem data na página"),
    ("frguy05", 167): ("[Sep 10?, replay]", "[date unknown]", "data com interrogação (\"Sep 10?\") do jogo refeito"),
    # 2010/11: "[Apr 21, replay]" ia como nota do jogo de cima, e o jogo refeito (Remire x Geldar) herdava o 9 de abril
    ("frguy2011", 204): ("[Apr 21, replay]", "[Apr 21]", "a data do jogo refeito (a nota \"replay\" ia para o jogo de cima)"),
    # 2021/22: "[tba]" (a marcar): os jogos de baixo, sem resultado, não são lidos; a marca não herda data
    ("frguy2022", 212): ("[tba]", "[date unknown]", "\"tba\": jogo a marcar"),
    ("frguy2022", 261): ("[tba]", "[date unknown]", "\"tba\": jogo a marcar"),
    ("frguy2022", 269): ("[tba]", "[date unknown]", "\"tba\": jogo a marcar"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2003/04, rodada 1: "Club Colonial awd St.-Georges [reported 1-0 but apparently / awarded win for St.-Georges]" (a nota
    # quebra na linha de baixo, ao lado de outro jogo); a tabela: "[*1] w/o goals awarded match round 1"
    ("2003/04", "frguy04:30"): {"esp": "wo_v", "gm": None, "gv": None,
                                "motivo": "vitória dada ao AJ Saint-Georges (\"reported 1-0 but apparently awarded win for "
                                          "St.-Georges\"), sem gols na tabela (\"w/o goals awarded match round 1\")"},
    # 2003/04: Iracoubo x Matoury (1-2) foi dado ao Iracoubo e depois jogado de novo ("temporarily awarded win for Iracoubo but
    # later replayed"): o 1º jogo fica anulado, vale o 0-2 do jogo refeito (Matoury x Le Geldar, da rodada 3, já vem com "ann")
    ("2003/04", "frguy04:32"): {"esp": "anulado", "gm": None, "gv": None,
                                "motivo": "resultado anulado e jogo refeito (\"temporarily awarded win for Iracoubo but later "
                                          "replayed\"): vale o 0-2 do jogo refeito"},
    # derrota dada aos dois clubes ("awarded loss to both"): a tabela conta as duas derrotas, com os gols da nota
    ("2014/15", "frguy2015:211"): {"esp": "awd", "gm": None, "gv": None, "ambos": (0, 3, 0, 3),
                                   "motivo": "derrota dada aos dois clubes (\"awarded loss to both; 0-3 against Grand Santi and "
                                             "1-4 against Matoury; originally 1-2\"): a tabela conta 0-3 para os dois (\"4 more "
                                             "losses than wins\")"},
    ("2014/15", "frguy2015:270"): {"esp": "awd", "gm": None, "gv": None, "ambos": (1, 2, 0, 4),
                                   "motivo": "derrota dada aos dois clubes (\"awarded loss to both; 0-4 against Sinnamary and "
                                             "1-2 against Kourou\"), como a tabela conta"},
    ("2022/23", "frguy2023:336"): {"esp": "awd", "gm": None, "gv": None, "ambos": (0, 0, 0, 5),
                                   "motivo": "o jogo refeito (5-0) valeu para o AJ Saint-Georges, que perdeu, e foi dado como "
                                             "derrota por 0-0 ao Agouado (\"awarded 0-0 loss to Agouado; result stood for "
                                             "St.-Georges\"): a tabela conta as duas derrotas"},
    ("2022/23", "frguy2023:353"): {"esp": "awd", "gm": None, "gv": None, "ambos": (0, 0, 0, 0),
                                   "motivo": "derrota por 0-0 dada aos dois clubes (\"awarded 0-0 loss against both\"), como a "
                                             "tabela conta"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {
}
EXPLICACOES: dict[str, list[str]] = {
    "1981/82": ["a página tem só a tabela final, com os jogos e os pontos (sem vitórias, empates, derrotas e gols), e os jogos "
                "das duas últimas rodadas (21 e 22), sem data; a pontuação não se sabe (o campeão fez 56 pontos em 22 jogos); "
                "o \"Transit\" é o Transit Macouria e o \"KC Kourou\" fica à parte (não se sabe qual clube de Kourou é)"],
    "1985/86": ["a classificação é a tabela da página, só com os pontos, que a própria página não sabe se é a final (\"Table "
                "(unclear whether final)\", da fonte [Par 88]); o topo da tabela final (\"Top Final Table\": Sport Guyanais e "
                "Geldar) bate com ela; o AS Sinnamary, o Mana SMA, o AS Matoury, o AC Macouria e o FC Montsinery ficam à parte "
                "(sem fonte que os ligue a outro clube)"],
    "1988/89": ["a página tem só os seis primeiros da tabela final (\"Top Final Table\"), com os jogos e os pontos; a "
                "\"Première Division\" da mesma página (campeão US Sinnamary) é a 2ª divisão e fica fora"],
    "1990/91": ["a página tem só a tabela final, com os jogos e os pontos; o \"Maroni\" e o \"Saint-Laurent\" ficam como na "
                "página (não se sabe o nome completo)"],
    "1992/93": ["a página tem só a tabela final, completa; pela conta dela a pontuação era de 3 por vitória, 2 por empate e 1 "
                "por derrota; o ED Matoury e o Régina ficam à parte"],
    "1996/97": ["a página não tem datas; faltam quatro jogos da 14ª rodada (Spatial x Mana, Montjoly x Club Colonial e Matoury x "
                "Sinnamary adiados; Saint-Georges x Kouroucien sem resultado); a tabela final, só com os pontos, põe o Geldar "
                "em 1º (67), mas a própria página diz que ela não está certa (\"apparently the above table is not correct, as "
                "Sinnamary won the championship\"): o Sinnamary, campeão pela lista, fica em 1º e o Geldar em 2º; a conta dos "
                "jogos da página com 4-2-1 dá os pontos da tabela de 7 dos 12 clubes (os outros 5 têm jogos faltando)"],
    "1997/98": ["a tabela da página não é a final (18 a 21 jogos por clube; \"Champions: probably ASJ Mana\") e fecha com os "
                "jogos da página; as rodadas 17 a 21 não têm data; o ASJ Mana é o AS Jahouvey da lista (o AS Javouhey, D-219)"],
    "1998/99": ["faltam a 21ª rodada (\"missing\") e dois jogos adiados (\"ppd\"); a tabela é a dos jogos conhecidos (fecha "
                "com eles, menos os gols sofridos do Red Star: 46 na tabela, 43 nos jogos) e traz entre colchetes o que seriam "
                "os pontos finais (\"[69?]\"), que dão a ordem da página; dois jogos \"played later\" ficam sem data"],
    "1999/00": ["dois jogos da 12ª rodada não têm resultado (SC Kouroucien x ASJ Mana; Iracoubo x Club Colonial, \"[home "
                "win?]\") e ficam de fora: a tabela também não os conta (21 jogos para os quatro clubes), e entre colchetes "
                "traz os pontos da France Football; dois jogos adiados da 19ª rodada estão em 7 de maio, o mesmo dia da 20ª "
                "(Sinnamary, Agouado, Balata e Matoury com dois jogos no dia): fica como a página"],
    "2000/01": ["a página tem só a tabela final, com os jogos e os pontos, sem os resultados; pontuação 4-2-1 presumida (a das "
                "páginas de antes e de depois)"],
    "2002/03": ["Kouroucien x Cosma Foot (21ª rodada) vem só como empate (\"drw\"), sem placar: entra como empate sem placar "
                "conhecido, e a tabela conta o empate sem gols (\"w/o goals\"); Olympique x Sinnamary e Saint-Elie x Olympique vêm só com o "
                "vencedor (\"lt\", \"bt\"), sem placar; os gols do Sinnamary na tabela (43-26) têm um a mais pró e contra que os "
                "jogos (42-25), e a página não diz em qual jogo; quatro clubes caíram"],
    "2003/04": ["Club Colonial x Saint-Georges (rodada 1) foi dado ao Saint-Georges, sem gols na tabela; Iracoubo x Matoury e "
                "Matoury x Geldar foram dados a um lado e depois jogados de novo: ficam anulados, e valem os jogos refeitos; "
                "várias rodadas em dois dias (\"[Jan 17,18]\") e jogos \"played later\" ficam sem data"],
    "2004/05": ["Iracoubo x Sinnamary (18ª rodada, 1-3) foi anulado e jogado de novo (3-1, em setembro?): por isso só um clube "
                "caiu, e a liga seguinte teve 11 clubes; Agouado x Matoury foi abandonado aos 48' (campo impraticável) e jogado "
                "de novo"],
    "2005/06": ["a tabela dá ao Cosma Foot 8 vitórias, 6 empates e 6 derrotas (50 pontos); os jogos da página dão 7, 8 e 5, com "
                "os mesmos gols, e os adversários fecham: a página não diz em qual jogo está a diferença; depois da temporada a "
                "1ª divisão passou a 12 clubes, e o Iracoubo e o Saint-Georges escaparam do rebaixamento"],
    "2006/07": ["a tabela traz entre parênteses gols de outra fonte (\"differently reported goal records\"): ficam os da "
                "tabela, que fecham com os jogos; o Club Colonial passou a se chamar CSCC (Club Sportif et Culturel de "
                "Cayenne)"],
    "2008/09": ["a tabela dá um gol a mais ao Cosma Foot e um sofrido a mais ao AS Oyapock que os dois jogos entre eles na "
                "página (Oyapock 1-3 Cosma e Cosma 3-0 Oyapock); a página não sabe por que o Saint-Georges e o Oyapock ficaram "
                "na 1ª divisão e o Iracoubo caiu: fica o rebaixamento que a tabela marca (o Iracoubo)"],
    "2009/10": ["a tabela marca o Cosma Foot e o Olympique como rebaixados, mas a página diz que no fim caiu o AS Oyapock no "
                "lugar do Olympique (\"eventually Oyapock were relegated instead of Olympique\")"],
    "2013/14": ["o ASC Agouado ficou em último por não manter as categorias de base (\"ranked last for failing to maintain "
                "enough youth teams\"); o AJ Saint-Georges perdeu a repescagem com o SC Kouroucien, da 2ª divisão (fica fora), e "
                "caiu"],
    "2014/15": ["dois jogos foram dados como derrota aos dois clubes (\"awarded loss to both\"): Grand Santi x Matoury e Kourou "
                "FC x Sinnamary; a tabela conta as duas derrotas (\"4 more losses than wins\"); o Kourou FC ficou em último "
                "por não manter as categorias de base"],
    "2015/16": ["a tabela de cima da página marca o EF Iracoubo como rebaixado, e a de baixo, o Cosma Foot; a nota diz que o "
                "Cosma ficou e o Iracoubo caiu (\"it is unclear why Cosma Foot remained at the top level and EF Iracoubo were "
                "relegated\"): fica assim"],
    "2016/17": ["a repescagem foi cancelada e a 1ª divisão de 2017/18 passou a 13 clubes (\"unforeseen 2-month interruption of "
                "league\")"],
    "2021/22": ["dois grupos (A e B); o campeonato foi abandonado (\"league appears to have been abandoned\"); os jogos sem "
                "resultado (a marcar, \"tba\", ou sob protesto) ficam de fora; Geldar x Agouado não foi jogado (\"n/p\")"],
    "2022/23": ["dois grupos (A e B) e o playoff do título entre os primeiros (AS Etoile Matoury 3-0 ASC Le Geldar); dois jogos "
                "do grupo B foram dados como derrota aos dois clubes (\"awarded losses against both\"), como a tabela conta"],
    "2024/25": ["as 10 últimas rodadas foram canceladas: a tabela é a de 16 rodadas; o AJ Saint-Georges e o USC Montsinery foram "
                "excluídos (\"Excluded\") e ficam no fim; o SC Kouroucien perdeu a repescagem com o Cosma Foot, da 2ª divisão "
                "(fica fora), e caiu",
                "os jogos são os 112 das rodadas 1 a 16 do ogol (data/cache/ogol-guf-1/189053.json; D-220, GUF1-002), com o placar "
                "de campo; a RSSSF não tem os jogos, e a classificação continua a tabela dela (frguy2025), com os pontos tirados e "
                "os jogos dados pela liga; ficam de fora as rodadas 17 a 26 (\"ANU\" no ogol), inclusive 3 jogos da 20ª rodada "
                "que o ogol traz com placar em 23/06/2025, depois do cancelamento (a tabela da RSSSF dá 16 jogos a todos); "
                "a soma dos jogos dá a tabela da RSSSF em vitórias, empates e derrotas em 9 dos 14 clubes; as diferenças "
                "maiores são do SC Kouroucien (-13 pontos na tabela) e do USC Montsinery (-4), punidos pela liga"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {
    # GUF1-001: a página só tem o campeão; o US Macouria não joga 2002/03 e volta em 2003/04 ("Promoted: ASC Remire and US
    # Macouria", frguy03): entra no fim, sem números (D-38, D-134)
    "2001/02": ("US Macouria", "a página da temporada (frguy02: \"Relegated: US Macouria\")"),
    "2009/10": ("AS Oyapock", "a nota da página (\"eventually Oyapock were relegated instead of Olympique\")"),
}
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {
    "2009/10": ("Olympique Cayenne", "a nota da página (\"eventually Oyapock were relegated instead of Olympique\")"),
    "2015/16": ("Cosma Foot", "a nota da página (\"it is unclear why Cosma Foot remained at the top level and EF Iracoubo were "
                              "relegated\")"),
}
# o Olympique de Cayenne é dado como rebaixado pela tabela de 2010/11 e de 2011/12 ("Relegated") e joga a 1ª divisão seguinte:
# a marca fica (é a da página), com a nota da página da temporada seguinte (revisão de 24/12)
NOTAS_CLASSIFICACAO: dict[tuple[str, str], str] = {
    ("2010/11", "Olympique de Cayenne"): "rebaixado pela tabela, mas jogou a 1ª divisão de 2011/12 (frguy2012: \"it is not "
                                         "clear why Olympique played DH instead of Sinnamary\")",
    ("2011/12", "Olympique de Cayenne"): "rebaixado pela tabela, mas jogou a 1ª divisão de 2012/13 (frguy2013: \"it is not "
                                         "clear why Olympique play DH instead of ASCJ Originaires\")",
}
