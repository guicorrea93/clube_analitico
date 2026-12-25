"""Correções e explicações da coleta da 1ª divisão de Belize, edição a edição (entram no relatório).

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
    # 1998/99 e 2000/01: a final vem com o mesmo título do quadrangular ("Championship Playoff")
    ("belize99", 334): ("Championship Playoff", "Championship Final", "a final, com o título do quadrangular"),
    ("belize01", 331): ("Championship Playoff", "Championship Final", "a final, com o título do quadrangular"),
    # 1998/99: a frase do campeão ("Juventus win 3-2 on aggregate and are champions") era lida como jogo
    ("belize99", 343): ("win 3-2 on aggregate", "win 3 to 2 on aggregate", "frase lida como jogo"),
    # 2006: "ew Site Erei" (a letra do começo some na página)
    ("belize06a", 212): ("ew Site Erei", "New Site Erei", "erro de digitação"),
    # 1998/99: as datas das rodadas do 1º turno vêm entre parênteses ("Round 1 (Sep 6)") e saíam com o ano de 1999
    ("belize99", 43): ("(Sep 6)", "[Sep 6]", "data entre parênteses"),
    ("belize99", 50): ("(Sep 13)", "[Sep 13]", "data entre parênteses"),
    ("belize99", 71): ("(Oct 3)", "[Oct 3]", "data entre parênteses"),
    ("belize99", 78): ("(Oct 11)", "[Oct 11]", "data entre parênteses"),
    ("belize99", 85): ("(Oct 18)", "[Oct 18]", "data entre parênteses"),
    ("belize99", 92): ("(Oct 25)", "[Oct 25]", "data entre parênteses"),
    ("belize99", 99): ("(Nov 8)", "[Nov 8]", "data entre parênteses"),
    # 1998/99: a nota do fim do 2º turno ("[all awarded matches apparently had a 0-0 score ...]") era lida como nota do jogo de
    # cima (Acros 0-1 Belmopan), que virava "awarded" 0-0
    ("belize99", 207): ("[all awarded matches apparently had a 0-0 score for the goal difference]",
                        "NB: all forfeits apparently counted 0-0 for the goal difference", "nota lida como nota do jogo de cima"),
    # 1999/00 e 2000/01: a 1ª rodada do quadrangular final vem sem data e herdava a da última rodada da fase regular
    ("belize00", 210): ("Playoff First Round", "[date unknown]", "rodada sem data"),
    ("belize01", 260): ("Playoff First Round", "[date unknown]", "rodada sem data"),
    # 2007: "Pickstock Lake o/w Santels" (W.O. para o visitante): o leitor só conhece "w/o"
    ("belize07a", 227): ("o/w", "l-w", "W.O. para o visitante (\"o/w\")"),
    # 2019 Clausura: "Police United 3-2 Wagiya [possibly awarded 3-0]": a tabela conta o 3-2 de campo
    ("belize2019", 265): ("[possibly awarded 3-0]", "[possibly changed to 3-0]", "a tabela conta o placar de campo"),
    # 2009 Apertura: a campanha do Nizhee Corozal até desistir ("record at withdrawal") era lida como linha da tabela
    ("belize09a", 329): ("record at withdrawal", "(record at withdrawal:", "campanha de quem desistiu lida como linha da tabela"),
    ("belize09a", 429): ("record at withdrawal", "(record at withdrawal:", "campanha de quem desistiu lida como linha da tabela"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 1998/99: os pontos dados fora de campo ("awarded to Juventud; originally 3-2", "awarded to Acros; originally 2-2") e os W.O.
    # ("Southern U. w/o Real Verdes [Verdes dns]", "Juventus w/o Southern United [Juventus won by default]") vinham sem o lado; a
    # tabela conta esses jogos sem os gols ("all awarded matches apparently had a 0-0 score for the goal difference")
    ("1998/99", "belize99:44"): {"esp": "wo_v", "gm": None, "gv": None, "motivo": "pontos dados ao Juventud (\"awarded to Juventud; originally 3-2\")"},
    ("1998/99", "belize99:52"): {"esp": "wo_v", "gm": None, "gv": None, "motivo": "pontos dados ao Acros (\"awarded to Acros; originally 2-2\")"},
    ("1998/99", "belize99:198"): {"esp": "wo_m", "gm": None, "gv": None,
                                  "motivo": "W.O. para o Southern United (\"Verdes dns due to transport problems\")"},
    ("1998/99", "belize99:202"): {"esp": "wo_m", "gm": None, "gv": None,
                                  "motivo": "W.O. para o Juventus (\"Juventus won by default\")"},
    # 2005/06: o Juventus desistiu e os jogos que faltavam foram dados aos adversários ("Juventus withdrew, awarded to ...")
    ("2005/06", "belize06:133"): {"esp": "wo_v", "motivo": "o Juventus desistiu: pontos ao Mango Creek"},
    ("2005/06", "belize06:146"): {"esp": "wo_m", "motivo": "o Juventus desistiu: pontos ao New Site Erei"},
    ("2005/06", "belize06:159"): {"esp": "wo_m", "motivo": "o Juventus desistiu: pontos ao Calcutta Bulls"},
    ("2005/06", "belize06:172"): {"esp": "wo_m", "motivo": "o Juventus desistiu: pontos ao San Pedro Seahawks"},
    ("2005/06", "belize06:182"): {"esp": "wo_m", "motivo": "o Juventus desistiu: pontos ao Wagiya"},
    ("2005/06", "belize06:200"): {"esp": "wo_m", "motivo": "o Juventus desistiu: pontos ao Belmopan United"},
    ("2005/06", "belize06:222"): {"esp": "wo_m", "motivo": "o Juventus desistiu: pontos ao Mango Creek"},
    ("2005/06", "belize06:238"): {"esp": "wo_m", "motivo": "o Juventus desistiu: pontos ao New Site Erei"},
    # 2015 Apertura: o FC Belize foi excluído antes de jogar; o jogo marcado para ele (não jogado) sai
    ("2015 Apertura", "belize2016:54"): {"descartar": True, "motivo": "o FC Belize foi excluído antes de jogar (\"excluded "
                                                                       "before playing a match\"): o jogo marcado não conta"},
    # 2005: "Kremandala Lake awd Calcutta Bulls [awarded win to Bulls, originally 2-2]": o leitor comum agora lê a nota inteira
    # e guarda o 2-2 de campo; a tabela da página (belize05:15) conta o jogo como vitória do Bulls SEM gols (Bulls 13-10 e
    # Kremandala 9-20; com o 2-2 dariam 15-12 e 11-22): W.O. sem gols, o 2-2 fica na observação (a nota da página)
    ("2005", "belize05:141"): {"esp": "wo_v", "gm": None, "gv": None,
                               "motivo": "vitória dada ao Calcutta Bulls (\"awarded win to Bulls, originally 2-2\"); a tabela "
                                         "da página conta o jogo sem gols"},
    # 2009 Apertura: o jogo abandonado do Nizhee Corozal também foi anulado com os outros dele ("result stood; annulled")
    ("2009 Apertura", "belize09a:374"): {"esp": "anulado", "motivo": "o Nizhee Corozal desistiu e os jogos dele foram anulados "
                                                                    "(\"Verdes walked off at 1-0; result stood; annulled\")"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2022 Clausura", "belize2022:227"): "tabela das duas temporadas do FFB Top League juntas (\"Overall Table\", 20 jogos)",
}
EXPLICACOES: dict[str, list[str]] = {
    "1991": ["a 1ª temporada semiprofissional: a página tem só a semifinal e a final",
             "o La Victoria (hoje Nizhee Corozal, D-222) é campeão de 1991 (final com o Cemcol Milpros, 15/12/1991) e de "
             "1991/92 (final com o Yabra SC), como a RSSSF (belizechamp e belize91: duas finais, com adversários diferentes); a "
             "Wikipédia en (Belize Premier Football League) tem um título só, \"1991–92\"; ficam as duas edições da RSSSF "
             "(BLZ1-009; falta conferir no Amandala de dez/1991 e de 1992)"],
    "1991/92": ["o La Victoria campeão de 1991 e de 1991/92, como a RSSSF; a Wikipédia en conta um título só (\"1991–92\"): "
                "ver 1991 (BLZ1-009)"],
    "1997/98": ["a página tem só os jogos conhecidos do quadrangular e a final (\"Championship Decider\", melhor de três); a "
                "\"Belize League Cup 1998\", no fim da página, é uma copa e fica de fora"],
    "1998/99": ["o empate sem placar \"Southern U. drw Juventud (0-0?)\" entra como empate sem placar conhecido (\"emp\"; a "
                "conferência conta o empate sem gols), e a tabela da página fecha com os jogos",
                "a página avisa que a sua tabela tem erros nos gols (\"there is an obvious mistake in the goals against\"): fica a "
                "tabela calculada pela página (\"Overall Table\"), que fecha com os jogos",
                "\"La Victoria Dolphins\" é o San Pedro Dolphins, que mudou para Corozal; \"Midsouth FC\" é o Sagitún da 1ª "
                "rodada (as notas da página)"],
    "1999/00": ["o Belmopan Bandits tem dois jogos em 18/11/1999 na página (o adiado da 6ª rodada e o da 7ª): ficam as "
                "datas da página",
                "o quadrangular final (\"Playoffs\", 10 jogos por clube) dá 3 pontos à vitória no tempo normal, 2 na morte "
                "súbita e 1 nos pênaltis (a página); a final teve um 3º jogo (\"Playoff [Jun 18]\") depois de 2-0 e 0-2"],
    "2000/01": ["a linha do Sagitún na tabela tem 22 jogos e 12-6-3 (21 jogos): com os 45 pontos, são 13 vitórias, como nos "
                "jogos"],
    "2002/03": ["a BPFL (\"BPFL Regent Challenge Champions Cup\"), a liga dissidente, com os clubes da liga nacional; o "
                "torneio \"A\" da federação (campeão New Erei FC), no começo da página, fica de fora"],
    "2003": ["a página chama a temporada de \"2003/04\"; a lista, de \"2003\"",
             "Jacintoville United x San Pedro Sea Hawks (o adiado da 1ª rodada) e o returno da 8ª rodada saem os dois em "
             "31/08/2003 na página: ficam as datas da página",
             "a tabela da fase regular diverge dos jogos em um gol para Sagitún, Verdes e Griga United (nenhum jogo sozinho "
             "explica): ficam os jogos"],
    "2004": ["os jogos do Hankook Verdes, que saiu da BPFL no meio do torneio, foram anulados (\"their record is expunged\")"],
    "2005/06": ["o Juventus desistiu e os jogos que faltavam foram dados aos adversários, sem gols na tabela",
                "a linha do FC Belize na tabela tem 12 jogos e 6-5-2 (13 jogos): o 13º é o jogo entre os grupos com o San "
                "Pedro Seahawks (0-0)",
                "um jogo com o adversário em dúvida na página (\"San Pedro Seahawks (New Site Erei (?))\"): fica o nome que a "
                "página dá primeiro, que fecha com as tabelas"],
    "2006/07": ["a lista da RSSSF chama de \"2006\" (a BPFL de agosto a dezembro de 2006); aqui \"2006/07\", como a página "
                "(belize07), para não repetir o \"2006\" da National League"],
    "2009 Apertura": ["o Nizhee Corozal desistiu depois de 4 jogos, que foram anulados (a página: \"record at withdrawal\")"],
    "2010 Apertura": ["o vice \"Toledo Ambassadors\" é o Freedom Fighters (D-224 A): a página diz \"possibly new name for "
                      "Paradise Freedom Fighters\" (provável, não certo), e na Wikipédia en o nome redireciona para o Valley "
                      "Pride Freedom Fighters"],
    "2011 Clausura": ["campeonato abandonado: a Belize Premier Football League saiu da federação e os jogos que faltavam não "
                      "foram jogados (a página); sem campeão"],
    "2012 Clausura": ["a página tem só as tabelas finais das duas zonas e os jogos dos playoffs: a classificação é a das "
                      "tabelas, com o campeão e o vice da final no topo"],
    "2015 Apertura": ["o FC Belize foi excluído antes de jogar (\"excluded before playing a match\"): fica fora da edição"],
    "2018 Clausura": ["a 2ª semifinal Verdes 3-0 BDF foi anulada (erro do árbitro num pênalti) e jogada de novo (0-0); a "
                      "final que já tinha começado (Verdes 1-1 Belmopan Bandits) foi anulada e a de volta não foi jogada; a "
                      "final que vale é BDF x Belmopan Bandits (a página: \"Final (annulled)\" e \"Final\")"],
    "2019 Clausura": ["Police United 3-2 Wagiya \"possibly awarded 3-0\" (a página): fica o 3-2, que é o que a tabela conta"],
    "2020 Clausura": ["campeonato abandonado (pandemia de covid-19; \"no spring season champions declared\"): a classificação é "
                      "a tabela da parada (\"Table at abandonment\")"],
    "2021 Apertura": ["o FFB Top League, que substituiu a Premier League em 2021/22 (todos os jogos no estádio Isidoro Beaton, "
                      "em Belmopan): campeão o 1º da tabela, sem final"],
    "2022 Clausura": ["o FFB Top League (2º torneio de 2021/22): campeão o 1º da tabela, sem final; a tabela das duas "
                      "temporadas juntas (\"Overall Table\") fica fora da conferência"],
    "2026 Apertura": ["o Belmopan FC desistiu antes do torneio (\"apparently withdrew\"); Benque Viejo United x San Pedro Pirates "
                      "não foi jogado (\"remaining match declared void\"): os dois ficam com 11 jogos"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    # 2001/02: a liga foi reduzida a 8 clubes ("League to be reduced to 8 teams 2002/03"); 7º, 8º e 9º (Lazio, Acros e San
    # Pedro) foram ao "Relegation Tournament" com o La Costeña (campeão amador): o Lazio eliminou o Acros e perdeu a final
    # para o San Pedro, e "San Pedro qualified for 1st level 2002/03" (BLZ1-002; o Jacintoville, 10º, já vem da página)
    "2001/02": [("Lazio", "RSSSF belize02: perdeu a final do \"Relegation Tournament\" para o San Pedro (\"San Pedro qualified "
                          "for 1st level 2002/03\"; a liga foi reduzida a 8 clubes)"),
                ("Acros", "RSSSF belize02: eliminado pelo Lazio no \"Relegation Tournament\" (a liga foi reduzida a 8 clubes; "
                          "só o San Pedro ficou com a vaga)")],
    # 2003: a página da temporada SEGUINTE (belize04a): "Jacintoville United (Punta Gorda) Relegated 2003" (BLZ1-001)
    "2003": ("Jacintoville United", "RSSSF belize04a (página da temporada seguinte): \"Relegated 2003\""),
}
# observação de um jogo (divergência com outra fonte que não muda o jogo): (temporada, "página:linha") -> texto
_EN1617 = ("a Wikipédia en (2016–17 Premier League of Belize, matriz) dá o mando dos dois jogos do par trocado ({}); fica a "
           "RSSSF, que dá a data e a rodada (sem 3ª fonte; BLZ1-007)")
OBS_JOGO: dict[tuple[str, str], str] = {
    ("2016 Apertura", "belize2017:116"): _EN1617.format("Freedom Fighters 1-6 FC Belize e FC Belize 2-0 Freedom Fighters"),
    ("2016 Apertura", "belize2017:212"): _EN1617.format("Freedom Fighters 1-6 FC Belize e FC Belize 2-0 Freedom Fighters"),
    ("2017 Clausura", "belize2017:284"): _EN1617.format("Police United 1-1 Belmopan Bandits e Belmopan Bandits 0-0 Police United"),
    ("2017 Clausura", "belize2017:336"): _EN1617.format("Police United 1-1 Belmopan Bandits e Belmopan Bandits 0-0 Police United"),
}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
