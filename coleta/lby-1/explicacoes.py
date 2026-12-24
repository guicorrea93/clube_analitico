"""Correções e explicações da coleta da 1ª divisão da Líbia, edição a edição (entram no relatório).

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
    ("lib92", 195): ("Al-Nasr Al-  at Khums", "Al-Nasr  at Al-Khums",
                     "a coluna do local (\"Al-Khums\") vem partida e o \"Al-\" ficou junto do nome do visitante"),
    ("lib92", 207): ("Al-Nasr Derna", "Al-Nasr  at Derna",
                     "a coluna do local (\"Derna\") vem colada ao nome do visitante, com um espaço só"),
}
_MATRIZ_84 = "placar da tabela de confrontos da página (a lista de jogos troca os placares de Al-Nasr x Al-Dhahra e Al-Nasr x Darnes)"
CORRIGE: dict[tuple[str, str], dict] = {
    ("1987", "lib87:202"): {"descartar": True, "motivo": "a liga foi em turno único (17 jogos): o Al-Shabab 0-0 Al-Nasr de "
                                                         "26/06 já está na rodada 4 (adiado para 26/06) e a página o repete "
                                                         "na rodada 14"},
    # 1983/84 (LBY1-007): a tabela de confrontos do grupo A (lib84 l.167-175) dá Al-Nasr 0-1 Al-Dhahra e Al-Nasr 3-1
    # Darnes; com os dois placares os 8 clubes fecham com a tabela do grupo
    ("1983/84", "lib84:141"): {"gm": 0, "gv": 1, "nota": _MATRIZ_84,
                               "motivo": "a lista de jogos dá 3-1; a tabela de confrontos da página dá 0-1 (com ela o "
                                         "grupo A fecha com a tabela)"},
    ("1983/84", "lib84:149"): {"gm": 3, "gv": 1, "nota": _MATRIZ_84,
                               "motivo": "a lista de jogos dá 0-1; a tabela de confrontos da página dá 3-1 (com ela o "
                                         "grupo A fecha com a tabela)"},
    # 2000 (LBY1-017): a "Championship Final" não tem data nem rodada (herdava o "Round 9 [May 12]" de cima)
    ("2000", "lib00:209"): {"data": None, "rodada": None,
                            "motivo": "a \"Championship Final\" não tem data na página (herdava a data e a rodada do "
                                      "\"Round 9 [May 12]\")"},
    # 2022/23 e 2024/25 (LBY1-018): nota em duas colunas na página (o local vem na coluna da direita)
    ("2022/23", "lib2023:531"): {"nota": "awarded 0-2, Ittihad dns; in Radès",
                                 "motivo": "a nota da página vem em duas colunas (\"[awarded 0-2, Ittihad dns]  [in Radès]\")"},
    ("2022/23", "lib2023:532"): {"nota": "awarded 0-2, Ahly B dns; in Monastir",
                                 "motivo": "a nota da página vem em duas colunas (\"[awarded 0-2, Ahly B dns]   [in Monastir]\")"},
    ("2024/25", "lib2025:939"): {"nota": "Arena Civica, Milano; abandoned at 2-0 just before half-time; result apparently stood",
                                 "motivo": "a nota da página continua na linha de baixo, depois do local do outro jogo"},
    ("2024/25", "lib2025:940"): {"nota": "Stadio Città di Meda, Meda",
                                 "motivo": "o fim da nota da linha de cima (\"result apparently stood]\") estava junto do local"},
    # 2025/26 (LBY1-008): o ogol dá Al-Ahli de Trípoli 0-1 Al-Madina de Trípoli em 14/05; o Soccerway dá Al-Madina 0-1
    # Al-Ahli Tripoli (jogo jBefTNoD), o placar que fecha as duas linhas da tabela da fase final (Al-Ahli 3-2-0 4-1,
    # Al-Madina 1-1-3 5-9)
    ("2025/26", "ogol:12214308"): {"inverte": True, "gm": 0, "gv": 1,
                                   "nota": "placar e mando do Soccerway (jogo jBefTNoD); o ogol dá Al-Ahli de Trípoli 0-1 Al-Madina",
                                   "motivo": "o ogol dá Al-Ahli 0-1 Al-Madina; o Soccerway dá Al-Madina 0-1 Al-Ahli, que fecha "
                                             "os dois clubes com a tabela da fase final"},
}
# o que outra fonte diz de um jogo, sem mudar o placar da RSSSF (as tabelas fecham com ele; D-13): (temporada,
# "página:linha") -> observação (LBY1-020; o mando diferente do Soccerway em 2018/19 e o da Wikipédia fr em 2003/04
# ficam como estão, sem terceira fonte)
OBS_JOGO: dict[tuple[str, str], str] = {
    ("2021", "lib2021:602"): "Soccerway: 1-3",
    ("2021/22", "lib2022:454"): "Soccerway: 2-0",
    ("2021/22", "lib2022:523"): "Soccerway: 1-2",
    ("2022/23", "lib2023:447"): "Soccerway e ogol: 2-0",
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_SO_TABELA = ("sem terceira fonte de jogos (o ogol não tem a edição; a tabela da Wikipédia en confirma a da RSSSF): os "
              "placares ficam os da página")
EXPLICACOES: dict[str, list[str]] = {
    "1968/69": ["Darnes e Al-Wahda não fecham com a tabela: a da Wikipédia en fecha com os jogos para o Al-Wahda (erro de "
                "digitação da tabela da RSSSF) e dá um terceiro número para o Darnes; o Al-Wahda 4-1 Darnes de 10/01 "
                "explicaria a diferença com 4-3, mas só a tabela indica isso: o placar fica o da página. A página também "
                "põe o Al-Ahli de Trípoli em dois jogos em 18/10 (rodada 3)"],
    "1983/84": ["dois placares do Al-Nasr de Benghazi vêm da tabela de confrontos do grupo A, na própria página (l.167-175): "
                "Al-Nasr 0-1 Al-Dhahra (20/04) e Al-Nasr 3-1 Darnes (19/06); a lista de jogos troca os dois placares, e com "
                "os da tabela de confrontos os 8 clubes do grupo fecham com a tabela final (os outros 54 jogos do grupo "
                "batem com ela)"],
    "1992/93": ["os jogos vêm da tabela de confrontos da página (\"Cross-Table\", sem datas; 10 células em branco), que não "
                "fecha com a tabela final em 19 dos 19 clubes (gols e um ou dois resultados por clube): a própria página "
                "avisa \"2 more losses than wins; total goal difference +3\" na tabela. Sem outra fonte dos jogos, fica a "
                "tabela de confrontos; a classificação é a tabela final, e o desempate do título (Al-Ahli 2-0 Al-Ittihad, "
                "02/08/1993) vem da página"],
    "2002/03": ["Al-Tersana e Al-Dhahra não fecham com a tabela por um gol sofrido (30 x 31 e 70 x 69); " + _SO_TABELA],
    "2003/04": ["Al-Akhdar não fecha com a tabela por um gol (26-28 x 25-27); " + _SO_TABELA + ". Quatro jogos de setembro "
                "e o da volta têm o mesmo mandante na página (mando não conferível)"],
    "2005/06": ["o grupo de acesso e rebaixamento (\"Promotion/Relegation\") juntou os 4º a 8º de cada grupo da 1ª fase com "
                "dois clubes da 2ª divisão (Al-Soukour e Al-Harati): os jogos ficam na fase (decidem o rebaixamento), mas os "
                "dois clubes ficam fora da classificação final (plano de coleta 2.2; o Al-Soukour subiu, o Al-Harati não). "
                "A classificação: a Super Division (1º a 6º), os que ficaram pelo grupo de acesso e rebaixamento (7º a 11º, "
                "pelos pontos do grupo), os cinco que caíram nele (12º a 16º) e os 9ºs da 1ª fase (17º e 18º), como a D-02"],
    "2010/11": ["os 104 jogos vêm do Soccerway (decisão D-88): todas as rodadas de 3 a 15 (a 14ª com 7 jogos) e um jogo da "
                "1ª; faltam 15 dos 119 jogos da tabela no abandono da RSSSF, que fica a classificação (sem campeão). A soma "
                "dos 104 jogos cabe na tabela em todos os 16 clubes (nenhum número passa do da tabela; faltam 1 ou 2 jogos "
                "por clube). Na revisão de 16/12, a tabela de confrontos da Wikipédia fr bateu com o Soccerway em 102 dos "
                "104 jogos"],
    "2025/26": ["os jogos vêm do ogol (a página da RSSSF só traz as tabelas e a final); o ogol não dá placar a 5 jogos "
                "(\"ANU\" em 4 jogos do Al-Soukour, \"DA\" em Al-Ittihad de Gharyan x Al-Ittihad de Trípoli), que vêm do "
                "Soccerway (LBY1-008: com eles os 7 clubes fecham com a tabela); o Al-Ahli de Trípoli x Al-Madina de 14/05 "
                "fica com o placar e o mando do Soccerway (Al-Madina 0-1 Al-Ahli, o que fecha a tabela da fase final). O "
                "grupo de cada jogo da 1ª fase vem das tabelas da RSSSF (as fases \"1\" e \"2\" do ogol misturavam os grupos "
                "1 e 2, LBY1-009). O ogol ainda difere da tabela em alguns placares (os prováveis estão abaixo); sem "
                "terceira fonte, ficam os do ogol"],
}
