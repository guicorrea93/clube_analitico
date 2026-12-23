"""Correções e explicações da coleta do campeonato nacional da Guiné-Bissau, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo) ou lista deles.
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
_COLUNA = ("a nota \"annulled after exclusion\" na coluna da direita é a continuação da do jogo de cima ({q}), não deste; "
           "o jogo valeu (a tabela final o conta)")
CORRIGE: dict[tuple[str, str], dict] = {
    # 1976/77: "Ténis Clube  awd  Buba  [2-2 45' abd Buba; awarded]": o Buba abandonou; a vitória ficou com o Ténis Clube
    ("1976/77", "gbis77:370"): {"esp": "wo_m", "motivo": "abandonado com 2-2 aos 45' pelo Buba e dado ao Ténis Clube (\"2-2 "
                                                         "45' abd Buba; awarded\"), sem placar dado na página"},
    # 1979/80: "Sporting Bafatá  awd Benfica Bissau  [0-0 (?) awarded to Benfica Bissau]"
    ("1979/80", "gbis80:360"): {"esp": "wo_v", "motivo": "vitória dada ao Benfica de Bissau (\"0-0 (?) awarded to Benfica "
                                                         "Bissau\"), sem placar dado na página"},
    # 1979/80: "Benfica Bissau  2-1 Sporting Bissau  [abd 88'; result stood; later revoked]", repetido em 11/06 (1-0,
    # "[replay]"); e "EN Bissau  0-1 Desp. Gabú" escrito duas vezes na 24ª rodada (linhas 393 e 398)
    ("1979/80", "gbis80:390"): {"esp": "anulado", "motivo": "abandonado aos 88' e o resultado revogado (\"result stood; "
                                                            "later revoked\"); vale a repetição de 11/06 (1-0)"},
    ("1979/80", "gbis80:398"): {"descartar": True, "motivo": "a página escreve duas vezes o mesmo jogo na 24ª rodada "
                                                             "(\"EN Bissau 0-1 Desp. Gabú\", linhas 393 e 398): fica um"},
    # 1986/87, final: "Sporting Bafatá 1-1 Benfica Bissau  [3-2 aet]" (o 1-1 é o dos 90 minutos)
    ("1986/87", "gbis87:328"): {"gm": 3, "gv": 2, "motivo": "final decidida na prorrogação: 1-1 nos 90 minutos e 3-2 "
                                                           "no fim (\"[3-2 aet]\"); fica o placar final"},
    # 2000: "Flamengo  n/p Desportivo Farim  [*; 3-0; Awarded to Farim]" (o Flamengo não tinha estádio homologado)
    ("2000", "gbis00:109"): {"oficial": (0, 3), "motivo": "não jogado e dado ao Desportivo de Farim por 3-0 (\"3-0; "
                                                         "Awarded to Farim\"); a tabela conta a vitória"},
    # 2000: "Mavegro  awd Mansabá  [awd 3-0; Mansabá player inelegible; initially, 1-2]"
    ("2000", "gbis00:149"): {"oficial": (3, 0), "motivo": "dado ao Mavegro por 3-0 (jogador irregular do Mansabá; em campo, "
                                                         "1-2); a tabela conta a vitória do Mavegro"},
    # 2003/04: as notas em duas colunas ("[0-3 awarded; UDIB dns; / annulled after exclusion / UDIB]")
    ("2003/04", "gbis04:38"): {"esp": "", "motivo": _COLUNA.format(q="UDIB x Sporting, dado ao Sporting e anulado")},
    ("2003/04", "gbis04:53"): {"esp": "", "motivo": _COLUNA.format(q="UDIB x Benfica, dado ao Benfica e anulado")},
    ("2003/04", "gbis04:176"): {"esp": "", "motivo": _COLUNA.format(q="Estrela Negra de Bolama x Bijagós, dado ao "
                                                                       "Estrela Negra e anulado")},
    # 2005/06: "EN Bolama  n/p Flamengo  [3-0 awarded; Flamengo dns]"
    ("2005/06", "gbis06:144"): {"oficial": (3, 0), "motivo": "não jogado e dado ao Estrela Negra de Bolama por 3-0 (o "
                                                            "Flamengo não apareceu); a tabela conta a vitória"},
    # 2005/06: "Cantchungo  0-0 Mavegro  [awarded 0-3; Cantchungo fielded two ineligible players; originally 0-0; later
    # revoked]"
    ("2005/06", "gbis06:221"): {"oficial": None, "motivo": "a vitória dada ao Mavegro (0-3) foi revogada (\"later "
                                                          "revoked\"): vale o 0-0 de campo, como na tabela"},
    # 2008/09: "Os Balantas  abd FC Canchungo  [abd 60'; awarded 3-0 to Balantas; FC Canchungo deducted 3 points]"
    ("2008/09", "gbis09:35"): {"oficial": (3, 0), "motivo": "abandonado aos 60' e dado aos Balantas por 3-0 (o FC "
                                                           "Canchungo ainda perdeu 3 pontos)"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    "1993/94": ("Ajuda Sport Clube", "desclassificado em 08/05/1994 por faltar a dois jogos do campeonato e um da copa "
                                     "(a tabela final o põe com 0 jogos)"),
    "2003/04": [("UDIB", "excluída e rebaixada depois de dois W.O. seguidos (\"annulled after exclusion UDIB\"; a tabela "
                         "final não conta os jogos dela)"),
                ("Bijagós FC", "excluído e rebaixado depois de dois W.O. seguidos (os jogos dele, \"[annulled]\"; a tabela "
                               "final não os conta)")],
    "2010/11": ("FC Canchungo", "desclassificado (\"Canchungo abd at 72'; Canchungo disqualified\"); a tabela final o "
                                "põe como \"DISQUALIFIED\" e os outros com 16 jogos"),
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("1977/78", "gbis78:359"): "tabela do meio do campeonato (20 a 23 jogos por clube): não é a final",
    ("1979/80", "gbis80:429"): "tabela de 18/05 (26 jogos por clube, de 30): não é a final",
    ("1985/86", "gbis86:395"): "tabela do meio do campeonato (16 a 19 jogos por clube): não é a final",
    ("1985/86", "gbis86:542"): "tabela do meio do campeonato (21 a 26 jogos por clube): não é a final",
    ("1987/88", "gbis88:198"): "tabela do meio do campeonato (12 e 13 jogos por clube, de 18): não é a final",
    ("1986/87", "gbis87:151"): "tabela do grupo A depois da 7ª rodada: não é a final",
    ("1986/87", "gbis87:163"): "tabela do grupo B depois da 7ª rodada: não é a final",
    ("1986/87", "gbis87:244"): "tabela do grupo A depois da 12ª rodada: não é a final",
    ("1986/87", "gbis87:256"): "tabela do grupo B depois da 12ª rodada: não é a final",
}
_INV = "O ogol troca o mandante e o visitante (mesma data e mesmo placar) em {n}{q}; fica o mando da RSSSF."
_AMBOS = ("A tabela conta 0-3 contra os dois clubes no jogo dado como derrota aos dois ({q}); o pacote o guarda sem placar "
          "(resultado especial \"awd\"), e por isso cada um dos dois fica com 3 gols contra a menos na soma dos jogos.")
EXPLICACOES: dict[str, list[str]] = {
    "1977/78": ["Campeão: a lista da RSSSF (\"1978 - not awarded\") e a página da temporada (a anulação de 24/07) deixam a "
                "1977/78 sem campeão; a Wikipédia en e a pt dão o \"1978\" ao Benfica e o \"1979\" como \"title not "
                "given\", o contrário da RSSSF (decisão do Guilherme, opção A: fica a RSSSF, com a Wikipédia fr).",
                "Divergências que ficam (sem terceira fonte): a página dá só o vencedor em 15 jogos (\"bt\", \"lt\") e "
                "só o empate em 4 (\"drw\"), sem os gols; daí vêm as diferenças de gols de todas as linhas (68 gols a "
                "menos na soma dos jogos). Vitórias, empates e derrotas fecham, menos no Estrela Negra de Bissau e nos "
                "Balantas: a tabela tem uma vitória do Estrela Negra onde a página tem empate (o 2-2 de 20/05 entre os "
                "dois fecha com a tabela se tiver sido vitória do Estrela Negra)."],
    "1978/79": ["Campeão: o Benfica de Bissau, como a lista e a página da RSSSF (\"champions\" na tabela final) e a "
                "Wikipédia fr; a Wikipédia en e a pt dão esta temporada como \"title not given\" (trocam 1978 e 1979)."],
    "1979/80": ["Divergências que ficam (sem terceira fonte): faltam na página dois jogos que a tabela conta (Os Balantas "
                "de Mansôa x Ajuda Sport Clube, abandonado aos 70', e FC Quínara x FC Tombali, sem árbitros: \"-\" no "
                "lugar do placar); o Sporting de Bafatá x Benfica de Bissau foi dado ao Benfica sem placar; o resto são "
                "diferenças de gols, e o Mavegro tem na tabela uma derrota a mais e uma vitória a menos (com 6 gols de "
                "diferença) que os jogos da página."],
    "1981/82": [_AMBOS.format(q="Atlético de Bissorã x FC Quínara, \"0-3 awarded; both teams dns\""),
                "Divergências que ficam (sem terceira fonte): as outras linhas só diferem nos gols, de 1 a 3 por clube, "
                "com vitórias, empates e derrotas iguais; a soma dos gols pró e contra da tabela não fecha com a dos "
                "jogos em nenhum placar só."],
    "1982/83": [_AMBOS.format(q="Desportivo de Gabú x FC Tombali, \"0-3 awarded; both teams dns\"")],
    "1985/86": [_AMBOS.format(q="FC Canchungo x Estrela Negra de Bolama, \"0-3 awarded; both teams dns\", e FC Tombali x "
                               "Desportivo de Farim, \"0-3 awarded to both\""),
                "A tabela dá 3 gols pró a mais ao Nuno Tristão de Bula (44, os jogos somam 41) sem gols contra a mais em "
                "outro clube: a soma dos gols pró da tabela passa a dos gols contra (erro da tabela; os \"prováveis "
                "jogos da diferença\" acima não se confirmam)."],
    "1987/88": ["Divergências que ficam (sem terceira fonte): a página dá só o vencedor em 32 jogos (\"bt\", \"lt\") e só o "
                "empate em 5 (\"drw\"), sem os gols (\"Table (w/o some goals)\"); vitórias, empates e derrotas de todos "
                "os clubes fecham com a tabela, e só os gols ficam diferentes."],
    "2000": ["A tabela (\"w/o goals round 16\") dá 28 gols pró ao Sporting da Guiné-Bissau, e os jogos somam 26; a soma dos "
             "gols pró da tabela (216) passa a dos gols contra (214): erro da tabela, ou gols dos jogos sem placar (a "
             "página dá só o vencedor em 4 jogos e só o empate em 1)."],
    "2015": ["O ogol tem cinco jogos da 26ª rodada (02/08/2015, todos 0-0: FC Cuntum x Tigres de Fronteira, Lagartos de "
             "Bambadinca x UDIB, Portos de Bissau x Sporting de Bafatá, FC Canchungo x Estrela Negra de Bolama e Bijagós "
             "FC x Estrela Negra de Bissau) que a RSSSF dá como não disputados (\"-\" no lugar do placar; a tabela final "
             "dá 25 jogos a esses clubes): ficam de fora. O ogol põe às vezes a data prevista da rodada, semanas antes "
             "da data da RSSSF (\"data diferente no ogol\"): fica a da RSSSF."],
    "2020/21": [_INV.format(n="1 jogo", q=" (Portos de Bissau x Sporting da Guiné-Bissau, 09/04/2021)")],
    "2021/22": [_AMBOS.format(q="Os Balantas de Mansôa x Massaf SC de Cacine, \"awarded 0-3 against both\"")],
    "2025/26": [_INV.format(n="3 jogos", q=" (Portos de Bissau x Sporting da Guiné-Bissau, Massaf SC de Cacine x "
                                          "Desportivo de Gabú e FC Cuntum x FC Canchungo)")],
}
