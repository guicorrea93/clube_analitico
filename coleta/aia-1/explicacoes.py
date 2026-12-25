"""Correções e explicações da coleta da 1ª divisão de Anguila, edição a edição (entram no relatório).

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
    # 2007/08: dois espaços no meio do nome ("Doc's United  FC"): o leitor lia "FC" como o mandante
    ("anguilla08", 15): ("Doc's United  FC", "Doc's United FC", "dois espaços no meio do nome"),
    # 2008/09: "Final Round [Mar 22]" é a última rodada da liga (a tabela final vem logo depois), não uma fase final
    ("anguilla09", 27): ("Final Round [Mar 22]", "Last Round [Mar 22]", "a última rodada da liga, com o título de fase final"),
    # 2006/07: a linha do clube que desistiu dá só o saldo ("GD -29"): sem os gols, a linha entra com J V E D e os pontos
    ("anguilla07", 22): ("-.Jam Boys(?)        6  0  0  6  GD -29  0", "7.Jam Boys(?)        6  0  0  6  0  [withdrew]",
                         "a linha do clube que desistiu, só com o saldo (\"GD -29\")"),
    ("anguilla07", 59): ("-.Jam Boys(?)        6  0  0  6  GD -29  0", "7.Jam Boys(?)        6  0  0  6  0  [withdrew]",
                         "a linha do clube que desistiu, só com o saldo (\"GD -29\")"),
    # 2021: a tabela da parada é a final (o campeão foi declarado por ela): entra na conferência (o leitor deixa de fora a
    # tabela "at abandonment")
    ("anguilla2021", 24): ("Table at abandonment:", "Table (final, season abandoned):", "a tabela da parada é a final"),
    ("anguilla2021", 169): ("Table at abandonment:", "Table (final, season abandoned):", "a tabela da parada é a final"),
    # 2022: a nota dos dois jogos abandonados quebra a linha e a 2ª parte ia para o jogo (ou a data) de baixo
    ("anguilla2022", 127): ("[abandoned at 0-11 at half-time;", "[abandoned at 0-11 at half-time; result apparently stood]",
                            "nota quebrada em duas linhas"),
    ("anguilla2022", 128): ("result apparently stood]", "", "nota quebrada em duas linhas"),
    ("anguilla2022", 142): ("[abandoned at 11-0 in 72';", "[abandoned at 11-0 in 72', result apparently stood]",
                            "nota quebrada em duas linhas"),
    ("anguilla2022", 143): ("result apparently stood]", "", "nota quebrada em duas linhas"),
    # 2026: a linha do Attackers tem 13 vitórias, 4 empates e 3 derrotas (20 jogos) em 18 jogos; os 41 pontos e os jogos da
    # página dão 2 empates
    ("anguilla2026", 24): ("18  13  4  3  64-16  41", "18  13  2  3  64-16  41",
                           "erro de digitação: 13 vitórias e 41 pontos em 18 jogos são 2 empates, como nos jogos"),
    ("anguilla2026", 234): ("18  13  4  3  64-16  41", "18  13  2  3  64-16  41",
                            "erro de digitação: 13 vitórias e 41 pontos em 18 jogos são 2 empates, como nos jogos"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2019", "anguilla2019:22"): ("tabela toda zerada de um campeonato abandonado sem nenhum placar na página (os números não são "
                                 "conhecidos: a WFR dá até um campeão)"),
}
EXPLICACOES: dict[str, list[str]] = {
    "1997/98": ["a 1ª temporada da lista da RSSSF; não há página da temporada"],
    "1998/99": ["a página: 3 pontos por vitória, 2 pelo empate com gols e 1 pelo 0-0 (\"score draws 2 points, no score draws "
                "1 point\")",
                "a classificação é a ordem final da página (\"Final Table\"), sem os números: o A.L.H.C.S. Spartans, sem "
                "posição, empatado com o Roaring Lions em pontos e saldo, fica em 4º; o J.T. Stars desistiu (\"dropped out\"); "
                "a tabela de pouco depois da metade (6 ou 7 jogos por clube) fica fora",
                "o \"Coca Cola Spartans International\" é o Spartans International; o A.L.H.C.S. Spartans (o time da escola "
                "Albena Lake-Hodge) é outro clube (clubes_aia.py)"],
    "2000/01": ["\"5-3-0 point system\" (a página): 5 pontos por vitória e 3 pelo empate",
                "o Caribbean All Stars tem 7 pontos na tabela, e a própria página duvida (\"[8 points?]\"): 1 vitória e 1 "
                "empate dão 8 (o ajuste de -1 na classificação)"],
    "2004": ["o título saiu da final da temporada (\"Season Final\", 05/12/2004, The Valley): Spartans International 1-0 Cool "
             "Runnings FC; o resto da temporada não está na página"],
    "2005/06": ["o título saiu da final mata-mata depois da fase regular (\"Knock-Out Final (for championship)\", 09/04/2006): "
                "Roaring Lions 1-0 Attackers; na fase regular o Roaring Lions foi 1º e o Spartans International 2º (\"Top "
                "Final Ranking Regular Season\"), sem os números",
                "participantes (7, a página): Spartans International, Roaring Lions, Kicks United, Jam Boyz, Full Monty, "
                "Attackers e Anguilla U-20 (a seleção sub-20); a classificação tem só o campeão e o vice da final",
                "a Soccerama, no fim da página, fica de fora"],
    "2006/07": ["a classificação é a tabela da página de 19/02/2007 (11 jogos por clube); os jogos conhecidos são só os das "
                "rodadas 8 a 11; Roaring Lions x Spartan (marcado para 25/02, sem placar) fica de fora",
                "o 7º clube (\"Jam Boys(?)\", \"probably Jam Boyz\") desistiu depois de 6 derrotas: a linha dele dá só o "
                "saldo (\"GD -29\") e entra sem os gols",
                "o Knock-Out Tournament, no fim da página, fica de fora"],
    "2007/08": ["a página tem 14 jogos e a tabela deles (\"based on known results\") e, à parte, o topo da tabela final "
                "(Attackers, Kicks United, Roaring Lions): a classificação é esse topo, e os outros 3 clubes entram depois, na "
                "ordem da tabela dos jogos conhecidos (que fecha com os 14 jogos)",
                "2 jogos com a data em dúvida na página (\"[Nov 7?]\", \"[Nov 24?]\") ficam sem data",
                "o artilheiro (Addi John, do Attackers) vem sem o número de gols e fica de fora; a Knock-out Competition fica "
                "de fora"],
    "2008/09": ["a página tem 7 jogos e o topo da tabela final com os pontos (Attackers 31, Kicks United 30, Spartan FC 21); "
                "\"Final Round [Mar 22]\" é a última rodada da liga, não uma fase final",
                "depois da 1ª rodada os jogos vêm só com a data: ficam sem rodada; um jogo com a data em dúvida (\"[Dec 6?]\") "
                "fica sem data",
                "\"Cup Winners 2008/09: Attackers FC\" é a copa e fica de fora"],
    "2009/10": ["a página tem 2 jogos (14/02/2010, com os autores dos gols) e o topo da tabela final (Roaring Lions, Kicks "
                "United, Attackers); os outros participantes (Doc's United, Strikers, Salsa Ballers e Spartan FC) não têm "
                "posição na página",
                "a Knock-out Cup e o torneio de bairros Orlando Johnson ficam de fora"],
    "2010/11": ["participantes (7, a página): Roaring Lions, Attackers, Doc's United, Spartans FC, Strikers, Salsa Ballers e "
                "Kicks United; só os 3 primeiros têm posição",
                "a página dá o artilheiro (\"Topscorer\": Glenville Allen, do Kicks United, 14 gols), mas é uma fonte só e ele "
                "fica fora do artilheiros.csv (D-75; revisão de 24/12, AIA1-002)",
                "a Soccerama 2010 e a final da Knock-out (Kicks United venceu o Roaring Lions, sem placar) ficam de fora"],
    "2011/12": ["participantes (7, a página): Spartans International, Attackers, Doc's United, Salsa Ballers, Strikers, Kicks "
                "United e Roaring Lions; a página tem só os jogos do Attackers nas 6 primeiras rodadas, sem placar"],
    "2012/13": ["a tabela final aparece duas vezes na página (no começo e no fim): conta uma vez",
                "as copas (Knockout Championship, President's Cup, Soccerama) ficam de fora"],
    "2013/14": ["participantes (6, a página): ALHCS Spartan, Attackers, Doc's United, Kicks United, Roaring Lions e Salsa "
                "Ballers"],
    "2014/15": ["as rodadas vêm fora de ordem na página (a 3ª antes da 2ª; Roaring Lions x Diamond, da 2ª, e Salsa Ballers x "
                "Kicks United, da 13ª, em 14/12/2014): ficam as datas da página",
                "Kicks United, Roaring Lions e Attackers empatam com 27 pontos: campeão o Kicks United, 1º da tabela e da lista"],
    "2015/16": ["o Kicks United (campeão de 2014/15) e o Roaring Lions desistiram antes do campeonato (a página)",
                "a AFA Knockout Cup, no fim da página, fica de fora"],
    "2016/17": ["a página tem só as 4 primeiras rodadas (16 jogos) e a tabela delas, que fecha com os jogos; o campeão "
                "(Roaring Lions, 1º dessa tabela) vem só declarado (\"Champions: Roaring Lions FC\"): a classificação é essa "
                "tabela, sem vice (o 2º depois de 4 rodadas não é o vice)",
                "o \"Police\" é o Enforcers (renomeado em 2017/18)"],
    "2018": ["a lista chama de \"2018\" a temporada que a página chama de 2017/18 (a liga foi de fevereiro a maio de 2018)",
             "Doc's United x ALHCS Spartans Int'l (\"unk\", placar desconhecido) fica de fora: a tabela dá 6 jogos aos dois",
             "o Police FC passou a se chamar Enforcers FC (\"Police FC were renamed Enforcers FC\")",
             "o \"ALHCS Spartan Int'l\" perde o apóstrofo na leitura (o leitor comum descartava o jogo): é o ALHCS Spartans",
             "4 jogos sem data na página (\"[dates?]\", \"[Apr 22?]\"); a Presidents Cup 2017 fica de fora"],
    "2019": ["a lista: \"apparently abandoned\", e a WFR dá o Kicks United como campeão, sem confirmação de fonte local; sem "
             "campeão",
             "a página tem só o calendário de umas rodadas, sem nenhum placar, e a tabela toda zerada: a classificação são os 9 "
             "participantes, na ordem da página, sem números (a tabela zerada fica fora: os jogos podem ter sido jogados)",
             "a lista chama de \"2019\" a temporada que a página chama de 2018/19; a Presidents Cup 2018 fica de fora"],
    "2020": ["o título saiu do playoff (semifinais, disputa do 3º lugar e final): Roaring Lions 3-0 Doc's United na final",
             "a tabela da fase regular aparece duas vezes na página: conta uma vez",
             "a Soccerama, a League Commissioner's Cup, a Digicel Champions League (os 5 primeiros, depois da liga) e o "
             "Knockout Tournament ficam de fora; o AFA Development Team (time da federação) jogou só esta temporada"],
    "2021": ["temporada abandonada pela covid-19 depois da 11ª rodada (a 4ª e uns jogos das rodadas 3, 5 e 6 não foram "
             "jogados) e playoff cancelado; o Roaring Lions foi declarado campeão em fevereiro de 2022 (a página): a "
             "classificação é a tabela da parada (\"Table at abandonment\"), que fecha com os 46 jogos (os clubes têm de 6 a "
             "10 jogos)",
             "o Preseason Tournament, no fim da página, fica de fora"],
    "2022": ["o título saiu do playoff (quartas, disputa do 5º lugar, semifinais, disputa do 3º lugar e final): Roaring Lions "
             "1-1 Attackers na final, 5-3 nos pênaltis; o Doc's United, 1º da fase regular, perdeu a semifinal nos pênaltis",
             "o Salsa Ballers não foi às quartas nem à disputa do 5º lugar (W.O.); o Kicks United, que venceu esta, fica em 5º",
             "Eagle Claw 0-11 Attackers e Attackers 11-0 West End Predators foram abandonados e o placar valeu (\"result "
             "apparently stood\"), como a tabela conta",
             "a AFL Champions League e a AFL Development League (depois da liga) e a President's Cup ficam de fora"],
    "2023": ["a tabela da metade (\"Halfway Table\") fica fora da conferência; a final aparece duas vezes na página"],
    "2024": ["Eagle Claw x Uprising de 03/05/2024 foi abandonado (\"abd\", sem placar) e jogado de novo em 10/07 (Eagle Claw "
             "2-10 Uprising): fica a repetição, como a tabela conta",
             "a página não divide os jogos em rodadas"],
    "2025": ["a tabela da metade (\"Halfway Table\") fica fora da conferência; a final aparece duas vezes na página"],
    "2026": ["a linha do Attackers na tabela tem 13 vitórias, 4 empates e 3 derrotas (20 jogos) em 18 jogos: os 41 pontos e "
             "os jogos da página dão 2 empates (corrigido)",
             "a Super Four (vencida pelo Roaring Lions) é pós-temporada e fica de fora: o campeão é o Attackers, 1º da tabela "
             "(a lista); a President's Cup fica de fora"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
