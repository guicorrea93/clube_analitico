"""Correções e explicações da coleta da 1ª divisão de Barbados, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
- NOTAS_JOGO: observação de um jogo lido: (temporada, "página:linha") -> texto (entra na observação do jogo).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # BRB1-013: os dois autores sem o ";" entre os lados; a própria página da temporada os separa (barb2010.html, linha 111: Karl
    # Cole pelo Paradise; linha 113: Carlos Ward pelo Silver Sands)
    ("barb2010", 65): ("[Karl Cole 51, Carlos Ward 90+2]", "[Karl Cole 51; Carlos Ward 90+2]", "autores de cada lado (BRB1-013)"),
    # 2007: a linha de uma nota ("Tudor Bridge fielded a suspended player in a 1-1 draw with") era lida como jogo
    ("barb07", 314): ("in a 1-1 draw with", "in a 1 to 1 draw with", "nota lida como jogo"),
    # 2000 ("Postponed matches [May]") e 2004 ("Inferred Results [dates and home/away unknown; ...]"): os jogos sem data herdavam
    # a data de cima (o título do bloco não é lido como data)
    ("barb00", 105): ("Postponed matches [May]", "[date unknown]", "jogos sem data (maio de 2000)"),
    ("barb04", 105): ("Inferred Results [dates and home/away unknown; between Apr 10 and May 2]", "[date unknown]",
                      "jogos sem data nem mando (entre 10/04 e 02/05/2004)"),
    # 2016: a "Final Table" põe o Brittons Hill (20 pontos) acima do Notre Dame (21); a soma dos jogos (pacote e ogol) e a
    # Wikipedia en (2016 Barbados Premier Division: team6=NOT, team7=BRI) dão o Notre Dame em 6º (BRB1-010)
    ("barb2016", 29): ("6.Brittons Hill                 18   5  5  8  25-32  20", "6.Notre Dame                    18   6  3  9  27-43  21",
                       "ordem da tabela contradiz os pontos (Notre Dame 6º com 21, Brittons Hill 7º com 20)"),
    ("barb2016", 30): ("7.Notre Dame                    18   6  3  9  27-43  21", "7.Brittons Hill                 18   5  5  8  25-32  20",
                       "ordem da tabela contradiz os pontos (Notre Dame 6º com 21, Brittons Hill 7º com 20)"),
    ("barb2016", 222): ("6.Brittons Hill                 18   5  5  8  25-32  20", "6.Notre Dame                    18   6  3  9  27-43  21",
                        "a mesma tabela repetida no fim da 1ª divisão"),
    ("barb2016", 223): ("7.Notre Dame                    18   6  3  9  27-43  21", "7.Brittons Hill                 18   5  5  8  25-32  20",
                        "a mesma tabela repetida no fim da 1ª divisão"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2018: a página repete o mando do Weymouth Wales 6-1 Silver Sands nas rodadas 2 e 10; o ogol dá o 2º jogo como Silver
    # Sands 1-6 Weymouth Wales em 20/05/2018 (jogo 5892654; BRB1-020)
    ("2018", "barb2018:155"): {"m": "Silver Sands", "v": "Weymouth Wales", "gm": 1, "gv": 6,
                               "obs": "mando trocado pelo ogol (a página repete o mando do jogo da rodada 2: Weymouth Wales 6-1 "
                                      "Silver Sands)",
                               "motivo": "mando repetido na página; o ogol dá Silver Sands 1-6 Weymouth Wales (BRB1-020)"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    # 2019: a tabela do começo da página ("Tables:") é anterior ao último jogo (Weymouth Wales 1-1 Empire, 07/05/2019); a
    # "Final Tables" conta esse jogo e fecha com os jogos (BRB1-019)
    ("2019", "barb2019:29"): "tabela anterior ao último jogo (07/05/2019); a \"Final Tables\" fecha com os jogos",
    ("2019", "barb2019:41"): "tabela anterior ao último jogo (07/05/2019); a \"Final Tables\" fecha com os jogos",
}
EXPLICACOES: dict[str, list[str]] = {
    "1998": ["a página só conta as duas fases (sem os jogos) e dá o topo da 2ª fase"],
    "1999": ["a página não dá a tabela final: o topo (Notre Dame 27, Youth Milan 26, Paradise 24) é o \"Top of table\" depois "
             "dos jogos de 16/05, o resto na ordem da \"Table (mid-April)\" (D-213, BRB1-003); faltam na conta os jogos de 23 e "
             "30/05",
             "os \"bt\"/\"lt\" com \"[on pen]\" são empates decididos nos pênaltis (2 pontos para quem ganha, 1 para quem perde), "
             "não vitórias: entram como empate sem placar (BRB1-012)"],
    "2001": ["a seleção sub-21 do país jogou a 1ª divisão (\"Under 21\"; em 2002 \"Barbados U-21\")",
             "empates decididos nos pênaltis (2 pontos para quem ganha, 1 para quem perde): a \"Final Table\" dá os empates "
             "ganhos/perdidos nos pênaltis (\"13  2/ 0  1\"); os 72 jogos estão na página e fecham com ela (BRB1-001)",
             "Pinelands rebaixado: abaixo da linha de corte da \"Final Table\" e fora da 1ª de 2002, quando sobe o BDF "
             "(\"Promoted: BDF\")"],
    "1951": ["a ordem é a da \"Final Table\" da página: os três primeiros empatam em 10 pontos e o desempate é o goal average "
             "(gols pró/contra: Spartan 20/9, Notre Dame 13/7, Carlton 19/12; BRB1-004)"],
    "1964": ["só a ordem e os pontos da tabela da página (\"reportedly\"; BRB1-005): Pickwick Rovers rebaixado (\"[relegated]\"); "
             "a página diz que os times de escola parecem não cair"],
    "2016": ["a \"Final Table\" põe o Brittons Hill (20 pontos) acima do Notre Dame (21): a ordem é corrigida pela soma dos "
             "jogos e pela Wikipedia en (BRB1-010)"],
    "2018": ["Rendezvous com -5 pontos: 12 pontos de punição (\"NB: Rendezvous 12 points deducted\"; BRB1-009)"],
    "2000": ["os jogos adiados para maio (\"Postponed matches [May]\") ficam sem data"],
    "2004": ["os \"Inferred Results\" (entre 10/04 e 02/05/2004) ficam sem data e com o mando da página, que não é certo "
             "(observação em cada jogo; BRB1-023)",
             "dois jogos com o adversário em dúvida na página (\"Ellerton (or Eden Stars?)\", \"Eden Stars (or Ellerton?)\"): "
             "fica o nome que a página dá primeiro"],
    "2019": ["a tabela do começo da página (\"Tables:\") é anterior ao último jogo (Weymouth Wales 1-1 Empire, 07/05/2019): a "
             "\"Final Tables\" conta esse jogo e fecha com os jogos (BRB1-019)",
             "a temporada começou em 21/10/2018 (Wikipedia en e ogol): os jogos de outubro a dezembro são de 2018 (BRB1-007)"],
    "2020": ["campeonato abandonado (pandemia de covid-19), sem campeão; a classificação é a \"Table at abandonment\" da "
             "página (BRB1-021)"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    # 2001: abaixo da linha de corte da "Final Table" e fora da 1ª divisão de 2002, quando sobe o BDF (BRB1-001)
    "2001": ("Pinelands", "abaixo da linha de corte da \"Final Table\" (barb01) e fora da 1ª divisão de 2002, quando sobe o BDF "
                          "(\"Promoted: BDF\", barb01)"),
}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
# observação de jogos lidos: (temporada, "página:linha") -> texto
_INFERIDO = "resultado deduzido pela página (\"Inferred Results\"); data entre 10/04 e 02/05/2004 e mando desconhecidos"
NOTAS_JOGO: dict[tuple[str, str], str] = {
    **{("2004", f"barb04:{k}"): _INFERIDO for k in range(106, 111)},
    ("2004", "barb04:111"): _INFERIDO + "; adversário em dúvida na página: Ellerton ou Eden Stars (BRB1-023)",
    ("2004", "barb04:112"): _INFERIDO + "; adversário em dúvida na página: Eden Stars ou Ellerton (BRB1-023)",
}
