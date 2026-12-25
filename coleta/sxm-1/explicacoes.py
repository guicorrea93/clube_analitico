"""Correções e explicações da coleta da 1ª divisão de Sint Maarten, edição a edição (entram no relatório).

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
    # 1975/76: a rodada em dois dias ("[Jan 24,25, 1976]"): os três jogos ficavam com 24/01, sem saber qual foi em cada dia
    ("stmaarten76", 19): ("[Jan 24,25, 1976]", "[date unknown]", "rodada em dois dias (24 e 25 de janeiro de 1976): o dia de "
                                                                 "cada jogo não é conhecido"),
    # 1975/76: a nota de Flamingo x Ennia quebra em três linhas abaixo do jogo e era lida como os autores dos gols: vai
    # inteira para a linha do jogo
    ("stmaarten76", 22): ("Flamingo        4-3 Ennia", "Flamingo        4-3 Ennia  [this match earned a special note as it "
                          "was the first time since weeks that a match was led by a referee AND two linesmen; the three "
                          "apparently had several disagreements]", "a nota inteira na linha do jogo (era lida como os autores "
                                                                    "dos gols)"),
    ("stmaarten76", 23): ("[this match earned a special note as it was the first time", "", "a nota vai para a linha do jogo"),
    ("stmaarten76", 24): ("since weeks that a match was led by a referee AND two", "", "a nota vai para a linha do jogo"),
    ("stmaarten76", 25): ("linesmen; the three apparently had several disagreements]", "", "a nota vai para a linha do jogo"),
    # 2018/19: Funmakers x United Super Stars, marcado para 4/11, foi adiado e jogado "em algum dia de dezembro": herdava o
    # 3/11 de cima
    ("stmaarten2019", 48): ("[Nov 4; apparently postponed and played sometime in Dec]", "[date unknown]",
                            "o jogo de 4/11 foi adiado e jogado \"sometime in Dec\": data desconhecida"),
    # 2018/19: rodadas em dois dias ("[Apr 6,7]", "[May 4,5]"): os jogos ficavam com o 1º dia
    ("stmaarten2019", 160): ("[Apr 6,7]", "[date unknown]", "rodada em dois dias (6 e 7 de abril): o dia de cada jogo não é "
                                                            "conhecido"),
    ("stmaarten2019", 189): ("[May 4,5]", "[date unknown]", "rodada em dois dias (4 e 5 de maio): o dia de cada jogo não é "
                                                            "conhecido"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2018/19: o Funmakers desistiu depois de 5 jogos e os resultados dele foram anulados ("later annulled")
    ("2018/19", "stmaarten2019:49"): {"esp": "anulado", "motivo": "o Funmakers desistiu e os resultados dele foram anulados "
                                                                   "(\"[by 3 goals; later annulled]\")"},
    # 2021/22: "C&D Connection n/p Reggae Lions [Reggae Lions could not field a team]": o jogo não houve e o Reggae Lions foi
    # excluído da liga (fora da tabela final)
    ("2021/22", "stmaarten2022:37"): {"descartar": True, "motivo": "não disputado (\"Reggae Lions could not field a team\"); o "
                                                                    "Reggae Lions foi excluído da liga e não está na tabela"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1975/76": ["a primeira liga oficial de Sint Maarten (fonte da página: o Amigoe di Curaçao); a página tem só os 3 jogos "
                "de uma rodada (24 e 25 de janeiro de 1976; o A.R.C. folgou), uma tabela de 14 de fevereiro e a \"Reported "
                "Final Table\" de 24 de fevereiro, as duas só com os jogos e os pontos: a classificação é a de 24 de fevereiro",
                "a NB da página: a soma dos pontos da tabela final tem 2 a menos do que os jogos dariam (talvez um jogo não "
                "disputado ou dado como derrota para os dois)",
                "o Flamingo era um clube de Saint-Martin, o lado francês da ilha (país SMN); o A.R.C. (Antillian Racing Club) "
                "e o Shell tinham jogado a liga de Saint-Martin em 1970; a Firgos-beker de 1976, na mesma página, é a copa e "
                "fica de fora"],
    "2001": ["campeão desconhecido (lista da RSSSF: \"not known\"): a edição fica sem campeão, sem vice e sem classificação; "
             "a SMSF League foi disputada por 7 clubes (a página: Victory Boys, United Warlords, Liberation Stars, Haitian "
             "United, Lucian United, Rebels e Organized Youth)",
             "a tabela da página (Sporting Club, ASC St-Louis, United Warlords e Victory Boys) é do \"Club Tournament Saint "
             "Martin/Sint Maarten\", um torneio misto com clubes do lado francês, e fica de fora"],
    "2002": ["a lista dá o Victory Boys com \"(?)\" (título não confirmado); a página da \"Unity Champions League 2002\" "
             "(stmaarten02, achada por sondagem: nenhuma página liga para ela) diz \"Champions: Victory Boys\" e traz um jogo "
             "sem placar (C&D FC Connection x Flames United SC, com a data \"Feb 29\", que não existe em 2002), que fica de "
             "fora",
             "o Victory Boys de Sint Maarten não é o de Curaçao (cuw-1)"],
    "2005": ["a lista dá o C&D com \"(?)\" e dá de novo o C&D em 2005/06: pode ser o mesmo título contado duas vezes (a "
             "RSSSF não tem página de 2005); as duas edições ficam, como na lista, até uma 3ª fonte decidir"],
    "2005/06": ["a página tem só a final (25 de fevereiro): C&D x NAGICO (National General Insurance Corporation), empate "
                "sem placar (\"drw\") e 3-1 nos pênaltis; a edição fica só com o campeão e o vice (o NAGICO), sem o jogo da final; a "
                "nota da página: o FC Para Boys ficou em 3º (e foi o campeão da copa)"],
    "2006/07": ["a página tem só os 8 participantes e o campeão (D&P Connection FC, de Philipsburg; não é o C&D Connection)",
                "o Jah Rebels de 2006/07 pode ser o campeão de Saint-Martin de 1997/98 (smn-1): a página não diz"],
    "2015": ["o campeão da lista (Flames United SC) não tem página na RSSSF; no ogol a edição é a \"2014/15\""],
    "2016/17": ["os 72 jogos (9 clubes em dois turnos) fecham com a tabela final da página; a NB da página: a SMSA dá outros "
                "gols para o Reggae Lions (45-16), o Flames United (43-17), o C&D Connection (33-25), o Funmakers (51-29) e "
                "o Young Strikers (32-25): fica a tabela da RSSSF, que fecha com os jogos",
                "a tabela final aparece duas vezes na página (no começo e no fim) e conta uma vez; a \"Halfway Table\" é "
                "parcial"],
    "2018/19": ["a página tem só parte dos jogos da fase regular (\"Available results and fixtures\"): muitos só com o "
                "vencedor (\"bt\"/\"lt\", vitória sem placar conhecido), os empates sem placar (\"drw\") entram como empate sem "
                "placar conhecido, "
                "\"ppd\" e os jogos sem resultado também; a classificação da fase regular (\"Final Standings\") vem sem os "
                "gols",
                "o Funmakers desistiu depois de 5 jogos e os resultados dele foram anulados (fora da tabela); o jogo que "
                "sobrou entre os dois times da parceria Veendam/Hot Spurs (A, \"aka Hot Spurs\", e B, \"aka Veendam\") foi "
                "anulado (\"declared void due to irrelevance\"), por isso os dois têm 17 jogos",
                "o título saiu do playoff dos 4 primeiros (semifinais só com o vencedor, a disputa do 3º lugar e a final "
                "C&D Connection 1-0 Soualiga, 29 de junho): a classificação vai pela fase alcançada (o campeão, o vice da "
                "final, o vencedor da disputa do 3º lugar) e, abaixo, pela tabela da fase regular, em que o Soualiga e o "
                "C&D terminaram empatados em 40 pontos",
                "a tabela dá 29 pontos ao Young Strikers (8 vitórias, 4 empates e 6 derrotas dão 28): fica como a página, "
                "com o ajuste de 1 ponto, sem explicação na página",
                "as tabelas de 11 de fevereiro, 4 de março e a sem data (com a nota \"missing goals one match between Mar 4 "
                "and 15\") são do meio do campeonato e não têm com o que ser conferidas"],
    "2020/21": ["os 90 jogos fecham com a tabela final; o Reggae Lions desistiu no 2º turno e os jogos que faltavam foram "
                "dados por 0-3 aos adversários (\"awarded\"); quatro jogos de campo tiveram o placar trocado pelo placar "
                "dado (Soualiga 9-0 Hottspurs e Reggae Lions 3-0 Hottspurs, dados ao Hottspurs por 0-3; Reggae Lions 5-3 "
                "Belvedere, dado ao Belvedere; SXM Crew 7-2 Reggae Lions, que ficou 3-0): a tabela conta o placar dado e o "
                "de campo fica na observação do jogo",
                "a League Cup e a Super Cup de 2021, na mesma página, ficam de fora"],
    "2021/22": ["o Reggae Lions foi excluído da liga depois de não ter time para o 1º jogo (C&D Connection n/p Reggae Lions): o "
                "jogo, não disputado, fica de fora, e os 42 jogos dos 7 clubes fecham com a tabela final",
                "a rodada 8 foi adiada e jogada no meio da semana depois das rodadas 9 a 11 (a página a põe depois da 9)"],
    "2022/23": ["só 4 clubes (o C&D Connection e o Flames United desistiram antes do começo); a página tem as rodadas 1 a 9 "
                "(as 3 e 5 a 8 só com o vencedor, \"bt\"/\"lt\"; o empate sem placar 758 Boyz x SCSA Eagles da rodada 6 fica "
                "de fora) e, das rodadas 10 a 12, só um resultado (Hott Spurs 1-7 SCSA Eagles); a classificação é a tabela "
                "de 11 de fevereiro (9 rodadas) e o campeão é o da página (\"Champions: SCSA Eagles\")",
                "a \"Reported Table\" da rodada 6 tem a nota \"total goal difference -1\" (erro da fonte da página)"],
    "2025/26": ["a página não tem os jogos: só a tabela de 14 de abril (7 clubes) e a \"Top Final Table\" com os 2 primeiros "
                "(18 jogos, sem os gols); a classificação é a \"Top Final Table\" e, abaixo, os outros clubes na ordem da "
                "tabela de 14 de abril"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
