"""Correções e explicações da coleta da 1ª divisão das Bahamas, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo) ou lista delas.
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 1999/00: a final vem como "[Oct 22]", sem o ano, e saía em 1999; é 22/10/2000: a final é entre os campeões de 1999/2000
    # (o Cavalier ganhou a liga de New Providence 1999/2000, que em outubro de 1999 nem tinha começado)
    ("bahama00", 18): ("[Oct 22]", "[Oct 22, 2000]", "data sem o ano (a final é depois da liga de 1999/2000)"),
    # 2002/03: "asdet" (after sudden death extra time): a final foi decidida com gol de ouro na prorrogação
    ("bahama03", 13): ("[asdet]", "[aet; golden goal]", "sigla da prorrogação com gol de ouro"),
    # 2008/09: os autores dos gols vêm sem o ";" entre os dois lados ("Danny Lockhart 54, Duckerno Exlias 22, 30, ...": o 1-3
    # tem 1 gol do Baha Juniors e 3 do Sharks)
    ("bahama09", 40): ("Danny Lockhart 54, Duckerno", "Danny Lockhart 54; Duckerno", "falta o \";\" entre os autores dos dois lados"),
    # 2016/17: "[until Feb 9]" (os jogos de baixo foram até 9/02, sem data certa) era lido como autor dos gols do jogo de cima
    ("bahama2017", 160): ("[until Feb 9]", "[dates unknown; until Feb 9]", "nota de data lida como autores dos gols"),
    # 2020: "[tba]" (a data dos 3 jogos que não houve) era lido como autor dos gols do jogo de cima
    ("bahama2020", 88): ("[tba]", "[date unknown]", "nota de data lida como autores dos gols"),
    # 2023/24: a nota do W.O. de United x Inter U-17 continua na linha de baixo, ao lado do jogo seguinte, e virava nota dele
    ("bahama2024", 130): ("[awarded 3-0; abandoned at 0-0,", "[awarded 3-0; abandoned at 0-0, Inter U-17 walked off]",
                          "nota que continua na linha de baixo"),
    ("bahama2024", 131): ("  Inter U-17 walked off]", "", "nota que continua na linha de baixo"),
    # 2025/26: a campanha do Baha Juniors (rodadas 1 a 9, que valeram) vem numa 2ª linha, depois da nota da exclusão, e era lida
    # como um clube chamado "results rounds 10-16 annulled": os números sobem para a linha do clube, sem posição ("-.")
    ("bahama2026", 30): ("withdrew or excluded after round 16;", " 8   2  2  4  10-14   8  [withdrew or excluded after round 16; "
                         "results rounds 10-16 annulled]", "campanha de quem saiu numa 2ª linha"),
    ("bahama2026", 31): ("   results rounds 10-16 annulled   8   2  2  4  10-14   8", "", "campanha de quem saiu numa 2ª linha"),
    ("bahama2026", 195): ("withdrew or excluded after round 16;", " 8   2  2  4  10-14   8  [withdrew or excluded after round 16; "
                          "results rounds 10-16 annulled]", "campanha de quem saiu numa 2ª linha"),
    ("bahama2026", 196): ("   results rounds 10-16 annulled   8   2  2  4  10-14   8", "", "campanha de quem saiu numa 2ª linha"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2025/26: os W.O. do Baha Juniors nas rodadas 13 e 14 foram anulados com os outros jogos dele das rodadas 10 a 16
    # ("annulled; had been awarded 3-0"): o leitor ficava com o "awd" e dava os pontos ao adversário
    ("2025/26", "bahama2026:128"): {"esp": "anulado", "gm": None, "gv": None,
                                    "motivo": "W.O. anulado com os jogos do Baha Juniors das rodadas 10 a 16 (\"annulled; had been awarded 3-0\")"},
    ("2025/26", "bahama2026:132"): {"esp": "anulado", "gm": None, "gv": None,
                                    "motivo": "W.O. anulado com os jogos do Baha Juniors das rodadas 10 a 16 (\"annulled; had been awarded 0-3\")"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_FINAL = ("o título nacional saía de uma final entre o campeão da liga de New Providence (Nassau) e o da liga de Grand Bahama: a "
          "edição é só essa final; as duas ligas, que a página também traz, ficam de fora")
EXPLICACOES: dict[str, list[str]] = {
    "1991/92": [_FINAL + " (a página chama a final de \"Second annual BFA Bahama Cup National Championship\": a 1ª edição, "
                "1990/91, não está na lista da RSSSF)",
                "JS Johnson United é o United FC (a fonte da página é a história do United FC; clubes_bah.py)"],
    "1992/93": ["JS Johnson United é o United FC (clubes_bah.py)"],
    "1993/94": ["Britam United é o United FC (a lista: \"Britam United now apparently known as United FC\")"],
    "1994/95": ["Britam United é o United FC (a lista: \"Britam United now apparently known as United FC\")"],
    "1995/96": [_FINAL + " (sem data)",
                "o campeão jogou como Pub on the Mall Red Dogs, de Freeport (o Freeport RFC, o único clube de Grand Bahama campeão "
                "nacional: a lista)"],
    "1999/00": [_FINAL,
                "a página dá a final como \"[Oct 22]\", sem o ano: aqui 22/10/2000, porque é a final dos campeões de 1999/2000 (em "
                "outubro de 1999 a liga de New Providence nem tinha começado)",
                "o Abacom United é de Marsh Harbour (ilha de Abaco), mas jogava a liga de Grand Bahama"],
    "2000/01": [_FINAL + " (a final foi para a prorrogação)"],
    "2002/03": [_FINAL + " (2-1 com gol de ouro na prorrogação: \"asdet\")"],
    "2008/09": ["a 1ª temporada da BFA Senior League, a liga nacional que nasceu da fusão das ligas de New Providence e de Grand "
                "Bahama (\"formerly New Providence Football League\"); a liga juvenil de Grand Bahama, no fim da página, fica de "
                "fora"],
    "2009/10": ["a página tem 48 dos 72 jogos: em 13 diz só quem venceu (\"bt\"/\"lt\", às vezes com os placares possíveis), "
                "23 vêm sem resultado (\"-\") e United x Cavalier é empate sem placar (\"drw\", \"3-3 or 4-4\"), que entra como "
                "empate sem gols conhecidos; a "
                "classificação é a tabela final da página",
                "o Sharks FC desistiu depois do jogo com o IM Bears e os jogos que faltavam foram dados aos adversários (\"all "
                "their remaining matches were awarded 0-3 against them\")"],
    "2011": ["a lista e a página chamam de \"2011\" a temporada 2010/11 (página bahama2011)",
             "o Sharks FC desistiu antes de jogar (\"Sharks FC withdrew\")"],
    "2013": ["a temporada foi só no 1º semestre de 2013, com 7 rodadas em vez de 9 (\"due to time constraints\")",
             "VBS x Boca não foi jogado e foi dado como empate 0-0 (\"not played; awarded 0-0\"), como a tabela conta"],
    "2013/14": ["dois clubes chamados Lyford Cay: o Lyford Cay FC (Dragons) e a reserva, \"Lyford Cay\" (Warriors), aqui Lyford "
                "Cay Warriors",
                "a tabela de 23/03/2014 fecha com os jogos até lá; a tabela final (101 jogos) não fecha: depois de 23/03 a página "
                "não tem todos os jogos (dois \"unk\", BahaMar x Dynamos e Lyford Cay x Dynamos, e uns 4 que faltam) e o jogo "
                "abandonado COB x Lyford Cay FC (falta de luz, aos 76') não tem o destino na página; a classificação é a tabela "
                "final, na ordem dela (\"teams ranked on points per match ratio\": os jogos que faltavam não foram jogados)",
                "o Super Stars FC foi excluído por indisciplina, sem campanha na tabela"],
    "2014/15": ["a fase de grupos está completa; os playoffs não têm jogos na página (\"results not available\") e o Western "
                "Warriors foi noticiado campeão em 27/04/2015: a classificação junta os dois grupos por pontos, com o campeão no "
                "topo e sem vice",
                "a última rodada do grupo A tem os resultados deduzidos pela página (\"results inferred\")"],
    "2015/16": ["a página tem só 6 jogos (\"Known Results\") e a tabela final noticiada (\"Reported Final Table\", que soma saldo "
                "-5): a classificação é essa tabela"],
    "2016/17": ["a página avisa que a federação não publicou nada consistente (\"unable to report with any sort of "
                "consistency\"): a 1ª fase tem os jogos (em 2 só quem venceu; o empate sem placar COB x Baha Juniors, \"drw\", entra "
                "como empate sem gols conhecidos) e tabelas noticiadas com gols errados; a 2ª fase (Championship Division e Shield Division) tem só 5 jogos "
                "(um deles o empate sem placar Dynamos x Bears, \"drw\", que também entra) e as tabelas de 9/02/2017, que a página diz matematicamente impossíveis; o Western Warriors foi noticiado "
                "campeão em 26/03/2017",
                "a classificação é a ordem das tabelas de 9/02 da 2ª fase (Championship, depois Shield, que a página numera do 6º "
                "ao 10º), com o campeão no topo e sem vice; os números são os dos jogos que a página tem"],
    "2017/18": ["o Kickers FC desistiu e os jogos dele foram anulados (\"withdrew; results annulled\"): fica fora da "
                "classificação",
                "o College of the Bahamas FC passou a se chamar University of the Bahamas FC, e o Lyford Cay FC, Westside "
                "SC-Renegades FC (a página)"],
    "2018/19": ["duas divisões na fase regular (Oceanic e Atlantic), em que cada clube joga duas vezes com os da sua e uma com os "
                "da outra; depois semifinais, disputa do 3º lugar e final",
                "o Western Warriors (\"Titans\") e o Baha Juniors (\"Blue\") jogaram junto com as reservas, Western Warriors "
                "Gladiators e Baha Juniors Yellow, que aqui são outros clubes"],
    "2020": ["o Bahamas First Stars desistiu antes de jogar; 3 jogos da 6ª rodada ficaram sem data (\"tba\") e não foram "
             "jogados antes da parada"],
    "2022/23": ["o Seventeen FC é o Inter Nassau FC U-17 (2023/24: \"Seventeen FC were renamed Inter Nassau FC U-17\")"],
    "2024/25": ["a fase final em duas divisões, sem pontos levados da fase regular: a Division 1 (os 6 primeiros) decide o título "
                "e a Division 2 (os 6 últimos) a ordem do 7º ao 12º; a classificação é a ordem das duas tabelas, com os números "
                "da fase regular e da fase final somados",
                "o Western Warriors SC passou a se chamar Western Warriors Titans com a entrada da reserva, o Western Warriors "
                "Gladiators (outro clube)"],
    "2025/26": ["o Baha Juniors saiu depois da 16ª rodada: os jogos dele das rodadas 1 a 9 valeram e os das rodadas 10 a 16, "
                "anulados; os que faltavam não foram jogados (\"n/p\"); fica em 9º, sem posição na página, com a campanha das "
                "rodadas 1 a 9"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo) ou lista delas
_TODOS_2014 = ("a página: \"eventually all teams entered the 2013/14 top level except for VBS\"")
NAO_REBAIXADOS: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    "2013": [("Super Stars FC", _TODOS_2014), ("Cavalier FC", _TODOS_2014), ("Boca FC", _TODOS_2014),
             ("United FC", _TODOS_2014)],
}
