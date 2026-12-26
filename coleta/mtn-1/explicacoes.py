"""Correções e explicações da coleta da 1ª divisão da Mauritânia, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha"). "inverte": mando e placar
  trocados; "obs": vai para a observação da partida; "descartar": o jogo sai.
- NOTA_JOGO: nota que vai para a observação da partida, sem mudar o jogo.
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("maur2010", 62): ("[annulation revoked]", "[result reinstated]",
                       "ASC SNIM 1-1 FC Nouadhibou (rodada 1): a anulação foi revogada (\"annulation revoked\"), o jogo vale "
                       "(a tabela conta 22 jogos dos dois); sem a troca o leitor o lia como anulado"),
    ("maur06", 161): ("(Nouakchott)10", "(Nouakchott) 10",
                      "ASC Mauritel na tabela do grupo B da 1ª fase: o nome colado no número de jogos (\"(Nouakchott)10\") "
                      "não era lido como linha de tabela, e a tabela se partia"),
    ("maur04", 18): ("24 (+18) 52 Champions (15-7-2-38-20)", "24 15  7  2  38-20  52 Champions",
                     "FC Ksar na tabela \"on Oct 5\": a campanha vem entre parênteses depois dos pontos (vitórias, empates, "
                     "derrotas, gols pró e contra); vai para as colunas da tabela (sem a troca o \"15-7\" era lido como os "
                     "gols)"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # (MTN1-006) o mesmo jogo listado duas vezes: na rodada 18 ("Round 18 [Jul 2] SNIM 0-0 Mauritel", l.255-257) e nos
    # "Moved Matches [Jul 2]" da rodada 16 (l.240-242), com o mesmo mando, a mesma data e o mesmo placar; fica o da rodada
    # 18, a rodada a que a página o atribui (os "Moved Matches" são os jogos de outras rodadas jogados no dia da 16ª)
    ("2004", "maur04:242"): {"descartar": True,
                             "motivo": "o SNIM 0-0 Mauritel de 02/07/2004 está duas vezes na página (\"Moved Matches\" da "
                                       "rodada 16, l.242, e rodada 18, l.257): fica o da rodada 18 (MTN1-006)"},
    # (MTN1-007) jogos adiados do FC Nouadhibou, jogados depois da parada da covid-19 ("[Sep 15]" e "[Sep 20]" no fim das
    # rodadas 7 e 8, cujos outros jogos são de outubro e novembro de 2019): setembro de 2020, como o Soccerway
    ("2019/20", "maur2020:125"): {"data": "2020-09-15",
                                  "motivo": "jogo adiado da rodada 7 (\"[Sep 15]\" depois dos jogos de 23 e 24/10/2019), "
                                            "jogado depois da parada da covid-19: 15/09/2020, como o Soccerway e o calendário da "
                                            "FFRIM (MTN1-007, RC5-220)"},
    ("2019/20", "maur2020:137"): {"data": "2020-09-20",
                                  "motivo": "jogo adiado da rodada 8 (\"[Sep 20]\" depois dos jogos de 02 e 03/11/2019), "
                                            "jogado depois da parada da covid-19: 20/09/2020, como o Soccerway e o calendário da "
                                            "FFRIM (MTN1-007, RC5-220)"},
    # (MTN1-008) três fontes contra a RSSSF: ogol 2-2, Soccerway 2-2 (Round 27) e a tabela da Wikipédia fr 2024-2025
    # (Pompiers 31-30, Nzidane 31-42, um gol a mais para cada um que a tabela da RSSSF, 30-29 e 30-41)
    ("2024/25", "maur2025:410"): {"gm": 2, "gv": 2,
                                  "obs": "RSSSF 1-1; 2-2 no ogol, no Soccerway e na tabela da Wikipédia fr",
                                  "motivo": "placar 2-2 (ogol, Soccerway e a tabela da Wikipédia fr 2024-2025); a RSSSF dá "
                                            "1-1 (MTN1-008)"},
    # (MTN1-010) mesmo mandante nos dois turnos; o Soccerway dá o jogo do 2º turno com o mando contrário ao do 1º (o
    # ogol copia o mando da RSSSF): o mando e o placar invertidos
    ("2009", "maur09:195"): {"inverte": True,
                             "motivo": "mando invertido: o Tevragh-Zeïne já era o mandante no 1º turno (18/04/2009); o "
                                       "Soccerway dá Chemal 1-0 Tevragh-Zeïne em 09/05/2009 (MTN1-010)"},
    ("2017/18", "maur2018:335"): {"inverte": True,
                                  "motivo": "mando invertido: o Concorde já era o mandante no 1º turno (20/11/2017); o "
                                            "Soccerway dá Chemal 1-0 Concorde em 14/04/2018 (MTN1-010)"},
    ("2018/19", "maur2019:222"): {"inverte": True,
                                  "motivo": "mando invertido: o Police já era o mandante no 1º turno (28/09/2018); o "
                                            "Soccerway dá Armée 1-2 Police em 27/01/2019 (MTN1-010)"},
    ("2018/19", "maur2019:228"): {"inverte": True,
                                  "motivo": "mando invertido: o King's já era o mandante no 1º turno (30/09/2018); o "
                                            "Soccerway dá Garde 1-1 King's em 27/01/2019 (MTN1-010)"},
    ("2018/19", "maur2019:229"): {"inverte": True,
                                  "motivo": "mando invertido: o Chemal já era o mandante no 1º turno (29/09/2018); o "
                                            "Soccerway dá Tevragh-Zeïne 2-2 Chemal em 27/01/2019 (MTN1-010)"},
    # (MTN1-011) 3ª fonte (pesquisa de 25/12): o canal FFRIM TV e o Essirage dão 2-0 ("خسر نادي الكديه من الشرطة بثنائية
    # نظيفة"), como o Soccerway
    ("2015/16", "maur2016:343"): {"gm": 2, "gv": 0,
                                  "obs": "RSSSF 2-1; 2-0 no Soccerway, no canal da federação (FFRIM TV) e no Essirage",
                                  "motivo": "placar 2-0 (FFRIM TV \"AS POLICE 2-0 ASC KEDIA 23em journée\", Essirage e "
                                            "Soccerway); a RSSSF dá 2-1 (MTN1-011)"},
    # (MTN1-011) mando invertido, confirmado pela federação (calendário da FFRIM, no Wayback ou no ffrim.org, e o FFRIM TV)
    # (RC5-220) 3ª fonte do MTN1-010: o calendário da FFRIM dá "J8 02/11/2019 J.A.H.E. 0 - 0 Police" (o Police é o
    # mandante no 2º turno, 11/09/2020, pelo Soccerway e pela FFRIM)
    ("2019/20", "maur2020:132"): {"inverte": True,
                                  "motivo": "mando invertido: o calendário da FFRIM dá J.A.H.E. 0-0 Police em 02/11/2019 "
                                            "(J8), e o Police é o mandante no 2º turno (MTN1-010, RC5-220)"},
    ("2015/16", "maur2016:167"): {"inverte": True,
                                  "motivo": "mando invertido: o calendário da FFRIM e o FFRIM TV dão Garde 3-0 Toujounine "
                                            "em 20/12/2015, como o Soccerway (MTN1-011)"},
    ("2015/16", "maur2016:189"): {"inverte": True,
                                  "motivo": "mando invertido: o calendário da FFRIM e o FFRIM TV dão Garde 2-1 Concorde "
                                            "em 03/01/2016, como o Soccerway (MTN1-011)"},
    ("2017/18", "maur2018:208"): {"inverte": True,
                                  "motivo": "mando invertido: o site da FFRIM e o Maurifoot dão Teïssir 2-8 Tevragh-Zeïne "
                                            "em 19/12/2017, como o Soccerway (MTN1-011)"},
    ("2017/18", "maur2018:271"): {"inverte": True,
                                  "motivo": "mando invertido: o site da FFRIM e o FFRIM TV dão Chemal (Tidjikja) 2-0 Garde "
                                            "em 24/02/2018, como o Soccerway (MTN1-011)"},
    ("2017/18", "maur2018:401"): {"inverte": True,
                                  "motivo": "mando invertido: o site da FFRIM dá Concorde 2-1 Teïssir em 10/06/2018, como o "
                                            "Soccerway (MTN1-011)"},
}
# nota de jogo (vai para a observação da partida), sem mudar o jogo: (temporada, "página:linha") -> nota
NOTA_JOGO: dict[tuple[str, str], str] = {
    # (RC5-221) depois das inversões do MTN1-011, pares com o mesmo mandante nos dois turnos: a federação confirmou um
    # dos dois jogos; o outro fica como a RSSSF, com a nota
    ("2015/16", "maur2016:189"): "mesmo mandante nos dois turnos: o calendário da FFRIM dá o Garde em casa neste (1º turno)",
    ("2015/16", "maur2016:357"): "mesmo mandante nos dois turnos: o calendário da FFRIM dá o Garde em casa no 1º turno; o "
                                 "Soccerway dá o ASAC Concorde como mandante deste; sem 3ª fonte",
    ("2015/16", "maur2016:167"): "mesmo mandante nos dois turnos: o calendário da FFRIM dá o Garde em casa neste (1º turno), e "
                                 "o Soccerway, nos dois",
    ("2015/16", "maur2016:334"): "mesmo mandante nos dois turnos: o Soccerway também dá o Garde em casa nos dois",
    ("2017/18", "maur2018:96"): "mesmo mandante nos dois turnos: o calendário da FFRIM dá o Chemal em casa no 2º turno; este "
                                "(1º turno) não foi conferido",
    ("2017/18", "maur2018:271"): "mesmo mandante nos dois turnos: o calendário da FFRIM dá o Chemal em casa neste (2º turno)",
    ("2017/18", "maur2018:208"): "mesmo mandante nos dois turnos: o calendário da FFRIM dá o Teïssir em casa neste (1º "
                                 "turno), e o Soccerway, nos dois",
    ("2017/18", "maur2018:384"): "mesmo mandante nos dois turnos: o Soccerway também dá o Teïssir em casa nos dois",
    ("2017/18", "maur2018:218"): "mesmo mandante nos dois turnos: o Soccerway também dá o Concorde em casa nos dois",
    ("2017/18", "maur2018:401"): "mesmo mandante nos dois turnos: o calendário da FFRIM dá o Concorde em casa neste (2º "
                                 "turno), e o Soccerway, nos dois",
    # (MTN1-009) RSSSF e ogol 1-0; Soccerway 0-0 e a tabela da Wikipédia fr 2025-2026 só fecha com 0-0: duas contra duas
    ("2025/26", "maur2026:205"): "Soccerway e Wikipédia fr: 0-0 (fica o 1-0 da RSSSF e do ogol, sem 5ª fonte)",
    # (MTN1-010) mesmo mandante nos dois turnos; o Soccerway confirma o mando do 2º turno: o invertido deve ser o do 1º
    ("2019/20", "maur2020:153"): "mando provavelmente invertido: o FC Nouadhibou é o mandante também no 2º turno "
                                 "(28/09/2020, confirmado pelo Soccerway); sem 3ª fonte para este",
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2003": ["1ª fase em dois grupos e fase final de seis clubes; muitos jogos da 1ª fase sem resultado na página (\"---\") "
             "e as tabelas dos grupos são de antes do fim dela (a do Delta FC fecha com os seus seis primeiros jogos, sem "
             "a vitória da rodada 13 sobre o ASC SNIM): a classificação abre com a tabela final da fase final e segue com "
             "os grupos, pelos pontos (D-02 A: os eliminados na mesma fase pelos pontos, depois saldo e gols pró; "
             "MTN1-012); rebaixados pela página (\"Relegated: A: ASC Gendrim; B: ASC Armée\"): só o AS Armée Nationale "
             "fica com a marca; o ASC Gendrim joga a 1ª divisão de 2004 e fica sem ela, com a nota (D-140 A; MTN1-003); o "
             "ASC Kédia não joga a 2004 (sem fonte do motivo), sem marca"],
    "2004": ["a tabela com os números (\"based on known results\") é a dos resultados que a página conhece, sem alguns "
             "jogos decididos fora de campo e só com o vencedor: fica de fora da conferência (jogos incompletos)",
             "o ASC Gendrim e o Terrouzi FC desistiram (\"[forfeit] Relegated\", sem números na tabela \"on Oct 5\"): "
             "entram em 13º e 14º, sem números, rebaixados (MTN1-002)"],
    "2019/20": ["dois jogos adiados do FC Nouadhibou (rodadas 7 e 8) foram jogados em setembro de 2020, depois da parada "
                "da covid-19: as datas vão pelo CORRIGE (MTN1-007)"],
    "2020/21": ["o FC Sahel (8º) foi excluído ou desistiu (\"AS Garde Nationale apparently remained at the top level due "
                "to the exclusion or withdrawal of FC Sahel\"): rebaixado, fora de campo; o AS Garde Nationale (13º) "
                "ficou na 1ª divisão (MTN1-002)"],
    "2024/25": ["FC Nzidane x AS Pompiers (rodada 27): 2-2, como o ogol, o Soccerway e a tabela da Wikipédia fr (a RSSSF dá "
                "1-1); a classificação fica com os números dos jogos nesses dois clubes, um gol a mais para cada um que a "
                "tabela da RSSSF (Pompiers 31-30, Nzidane 31-42; pontos e posições iguais) (MTN1-008)"],
    "2025/26": ["Kaédi FC 1-0 Nouakchott King's (rodada 13): RSSSF e ogol 1-0; o Soccerway e a tabela da Wikipédia fr "
                "dão 0-0: fica o da RSSSF, com a nota no jogo, até uma 5ª fonte (MTN1-009)"],
    "2005": ["ASAC Concorde: 1 gol sofrido a mais nos jogos que na tabela (\"Table (w/o some goals)\": a página avisa que "
             "faltam gols); sem terceira fonte"],
    "2005/06": ["ASAC Concorde: 2 gols marcados a menos nos jogos que na tabela da 1ª fase (\"Tables (w/o some goals)\"; "
                "alguns jogos só com o vencedor); sem terceira fonte"],
}
