"""Correções e explicações da coleta da 1ª divisão da Nicarágua, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte) ou [(nome, fonte), ...].
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
- ABAIXO_DA_LINHA: clube que a tabela da página põe abaixo da linha ("-.Clube"): vai para o fim: temporada -> [(nome, nota)].
- OBS_JOGO: observação de um jogo (divergência com outra fonte que não muda o jogo): (temporada, "página:linha") -> texto.
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2003 Apertura, rodada de 23/11: a nota do W.O. do Bluefields quebra a linha e o "awarded 0-3]" cai no jogo de baixo
    # (Masachapa 0-3 Walter Ferretti, jogado): a nota volta para o jogo dela
    ("nica04", 175): ("[in San Marcos; Bluefields dns;", "[awarded 0-3; in San Marcos; Bluefields dns]",
                      "nota do W.O. quebrada em duas linhas"),
    ("nica04", 176): ("  awarded 0-3]", "", "pedaço da nota do jogo de cima"),
    # 2008/09: a 2ª linha da nota do Hexagonal ("NB: played as single round robin, with top-4 qualifying for / semifinals")
    # parece o título da semifinal; os jogos do Hexagonal iam para a semifinal
    ("nica09", 490): ("semifinals", "semifinals (end of note)", "2ª linha de nota lida como título de fase"),
    # 2015/16, Real Madriz 2-1 Jalapa: a vírgula está antes do minuto ("Aldrin Lopez, 25  Ulises Pozo 88")
    ("nica2016", 437): ("Aldrin Lopez, 25  Ulises Pozo 88", "Aldrin Lopez 25, Ulises Pozo 88", "vírgula fora do lugar nos autores"),
    # 1997/98: os jogos adiados vêm sem data embaixo de rodadas com data; não herdam a data de cima (Walter Ferretti e
    # Masachapa com dois jogos no mesmo dia)
    ("nica98", 23): ("Postponed Matches", "Postponed Matches [date unknown]", "jogos adiados sem data"),
    ("nica98", 79): ("", "[date unknown]", "2º par dos jogos remarcados, sem data (o Walter Ferretti já jogou em 28/04)"),
    ("nica98", 85): ("", "[date unknown]", "jogo sem data depois do de 10/05 (o Masachapa já jogou em 10/05)"),
    # 2005/06, rodada 15: a nota do América x Real Estelí (n/p) está em quatro linhas, ao lado de outros jogos e da data
    # "[Nov 16]" do jogo remarcado: a nota volta inteira para o jogo dela, e a data fica sozinha
    ("nica06", 154): ("[not played due to colour clash and",
                      "[not played due to colour clash and Estelí having no away kit; awarded 3-0 to América by match "
                      "referee but ordered to be replayed by FA]", "nota quebrada em quatro linhas"),
    ("nica06", 155): ("Estelí having no away kit; awarded", "", "pedaço da nota do jogo de cima"),
    ("nica06", 156): ("3-0 to América by match referee but", "", "pedaço da nota do jogo de cima"),
    ("nica06", 157): ("ordered to be replayed by FA]", "", "pedaço da nota do jogo de cima"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 1989: a final da página ("América bt Walter Ferretti") é a mesma linha de nica90 (a final de 1990); a lista de campeões
    # dá o Diriangén campeão de 1989: a linha sai
    ("1989", "nica89:21"): {"descartar": True, "motivo": "final repetida da página de 1990; campeão de 1989 pela lista: Diriangén"},
    # 2005/06: o América x Real Estelí de 30/10 não foi jogado e a federação mandou jogar de novo (16/11, Real Estelí 1-0)
    ("2005/06", "nica06:154"): {"descartar": True, "motivo": "não jogado em 30/10 (choque de uniformes); a federação mandou "
                                                              "jogar de novo, e o jogo de 16/11 é o que vale"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("1998/99", "nica99:18"): "tabela depois da 25ª rodada (a página a repete na linha 216; as rodadas 26 e 27 vêm depois)",
    ("1998/99", "nica99:218"): "tabela depois da 25ª rodada (as rodadas 26 e 27 vêm depois, linha 238)",
}
_BT = ("vitória sem placar (\"bt\", \"beat\"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)")
EXPLICACOES: dict[str, list[str]] = {
    "1988": [f"final América bt Diriangén: {_BT}"],
    "1989": ["a página nica89 põe na final \"América bt Walter Ferretti\", a mesma linha da página de 1990; a lista de campeões "
             "da RSSSF dá o Diriangén campeão de 1989: vale a lista, e a final de nica89 sai (CORRIGE)",
             "Diriangén 3-2 América: o único resultado conhecido do Hexagonal (\"Known Result\")"],
    "1990": [f"final América bt Walter Ferretti: {_BT}", "do Hexagonal só os dois resultados conhecidos"],
    "1995/96": ["nicacup96: da fase de liga só um jogo (San Marcos 1-0 Diriangén, 07/01/1996); semifinais e final"],
    "1997/98": ["a classificação é a tabela publicada (27 rodadas, sem os gols); a ordem do Hexagonal fica no campeão e no vice "
                "da lista (Walter Ferretti campeão, Masachapa vice)",
                "os jogos adiados e remarcados da página que vêm sem data ficam sem data (não herdam a da rodada de cima)"],
    "1998/99": ["a tabela da página é a da 25ª rodada (as rodadas 26 e 27 vêm depois, e três jogos ficaram sem placar: "
                "\"Chinandega - Jalapa\", \"San Marcos - Barrio Cuba\", \"Matagalpa - Jalapa\"); a classificação é calculada "
                "(D-02: fase alcançada e todos os jogos)",
                "\"FC Carazo (San Marcos)\" da tabela é o San Marcos dos jogos (San Marcos FC)"],
    "1999/00": ["Chinandega: a tabela marca \"Relegated\", mas a página diz \"Chinandega's relegation apparently revoked\" (jogou "
                "2000/01): não conta como rebaixado",
                "disputa do 3º lugar \"San Marcos w/o Estelí [Estelí dns]\": W.O. para o San Marcos (entra na conta dos dois "
                "clubes); o San Marcos fica em 3º e o Real Estelí em 4º"],
    "2005/06": ["América x Real Estelí de 30/10/2005 (Apertura, rodada 15): não jogado por choque de uniformes; o árbitro deu "
                "3-0 ao América, mas a federação mandou jogar de novo: vale o jogo de 16/11 (Real Estelí 1-0), e o de 30/10 sai",
                "título decidido na \"Overall Championship Final\" entre o campeão do Apertura (Diriangén) e o do Clausura (Real "
                "Estelí): Diriangén pelo gol fora"],
    "2006/07": ["a página não traz final entre os campeões: a final do Clausura (Real Estelí x Real Madriz) é seguida de "
                "\"Champions: Real Estelí\"; campeão e vice pela lista",
                "Scorpión rebaixado à força (\"NB: Scorpión forcibly relegated to third level\"): fica no fim, abaixo do "
                "Bluefields, como na tabela acumulada (\"-.Scorpión\", abaixo da linha; NCA1-003)"],
    "2026 Apertura": ["San Marcos x Matagalpa de 24/10/2026: a RSSSF dá W.O. 0-3 (\"awarded 0-3; originally 0-0\"), e a tabela "
                      "da Liga Primera de 03/12 (na Wikipédia es) conta o 0-0 de campo; fica a RSSSF, com a divergência na "
                      "observação do jogo (a ordem final não muda; NCA1-004)"],
    "2026 Clausura": ["Real Madriz rebaixado pela La Prensa (26/04/2026) e pela Wikipédia es: a página nica2026 não traz nota "
                      "de rebaixamento (NCA1-002)"],
    "2007/08": ["Real Estelí ganhou o Apertura e o Clausura: campeão sem final"],
    "2008/09": ["Real Estelí ganhou o Apertura e o Clausura: campeão sem final"],
    "2009/10": ["a \"Grand Final\" (Real Estelí x Walter Ferretti) vem depois da tabela acumulada na página: entra como a final da "
                "temporada"],
    "2011/12": ["Real Estelí ganhou o Apertura e o Clausura: campeão sem final; a página só tem as tabelas e as finais, e a "
                "classificação é a tabela acumulada (o vice é o 2º dela, o Managua FC, e não o Diriangén, que perdeu a final "
                "do Clausura: a lista da RSSSF não dá vice)"],
    "2012/13": ["Real Estelí ganhou o Apertura e o Clausura: campeão sem final"],
    "2013/14": ["Real Estelí ganhou o Apertura e o Clausura: campeão sem final; a lista da RSSSF não dá vice, e a classificação "
                "é a calculada (D-02): o Walter Ferretti (finalista do Apertura) fica à frente do Diriangén (finalista do "
                "Clausura) pelos pontos"],
    "2016/17": ["Real Estelí ganhou o Apertura e o Clausura: campeão sem final"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    # a página nica2026 não tem tabela anual nem nota de rebaixamento (NCA1-002)
    "2026 Clausura": ("Real Madriz", "La Prensa, 26/04/2026 (\"el Real Madriz descendió una temporada después de haber "
                                     "regresado a la máxima categoría\"); Wikipédia es, Torneo Apertura 2026 (Nicaragua): "
                                     "\"Descendidos a Segunda División: 10.° Real Madriz\"; não joga o 2026 Apertura"),
}
# clube que a página põe abaixo da linha da tabela ("-.Clube ... Relegated"): vai para o fim da classificação (NCA1-003)
ABAIXO_DA_LINHA: dict[str, list[tuple[str, str]]] = {
    "2006/07": [("Scorpión", "rebaixado à força ao 3º nível por não comparecer a 2 jogos (19/11 e 25/03); a tabela acumulada "
                             "da nica07 o põe abaixo da linha (\"-.Scorpión ... Relegated\"), depois do Bluefields")],
}
# observação de um jogo (divergência com outra fonte que não muda o jogo): (temporada, "página:linha") -> texto
OBS_JOGO: dict[tuple[str, str], str] = {
    # NCA1-004: a RSSSF dá W.O. ("awarded 0-3; originally 0-0"); fica a RSSSF (a ordem final não muda)
    ("2026 Apertura", "nica2027:172"): "a Liga Primera (tabela de 03/12/2026, na Wikipédia es) conta 0-0, o placar de campo",
}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {
    "1999/00": ("Chinandega", "RSSSF nica00: \"Chinandega's relegation apparently revoked\" (jogou a 1ª divisão de 2000/01)"),
}
