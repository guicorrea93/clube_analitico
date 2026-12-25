"""Correções e explicações da coleta da 1ª divisão de Bermudas, edição a edição (entram no relatório).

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
# 1974/75: as "Final Standings" dão os jogos e os pontos de todos, a campanha de três (YMSC, PHC, BAA) e os gols de cinco
# (Hotels, Trojans, YMSC, PHC, BAA): para a ordem da página entrar inteira (a tabela só com pontos, classificacao_comum), as
# cinco linhas ficam só com os jogos e os pontos aqui, e os números que a página dá voltam à classificação por
# CLASSIF_CORRIGE (BER1-010)
_SO_PONTOS = "linha da tabela só com os jogos e os pontos, como as outras (os números voltam por CLASSIF_CORRIGE)"
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("berm75", 18): ("18            39-25  24", "18                   24", _SO_PONTOS),
    ("berm75", 19): ("18            43-30  24", "18                   24", _SO_PONTOS),
    ("berm75", 23): ("18   8  3  7  30-28  19", "18                   19", _SO_PONTOS),
    ("berm75", 24): ("18   5  8  5  32-22  18", "18                   18", _SO_PONTOS),
    ("berm75", 27): ("18   0  0 18  11-67   0", "18                    0", _SO_PONTOS),
    # 2000/01: a data do jogo de desempate ("[Dec 21?, replay]", com o fim da nota de cima na mesma linha) não era lida, e o
    # jogo herdava a data do abandonado (15/12)
    ("berm01", 64): ("[Dec 21?, replay]                      failure]", "[date unknown]", "data com \"?\" e nota na mesma linha"),
    # 2013/14: "Round 31" é a 13ª rodada e "Roud 18" a 18ª (erros de digitação da página; BER1-017)
    ("berm2014", 146): ("Round 31", "Round 13", "erro de digitação da página (é a 13ª rodada)"),
    ("berm2014", 194): ("Roud 18", "Round 18", "erro de digitação da página"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 1974/75: "YMSC 1-1 1-1 PHC" (berm75 l.46) repete os dois jogos de "PHC 1-1 1-1 YMSC" (l.34): a página lista os resultados
    # do PHC e depois os do YMSC (BER1-009)
    ("1974/75", "berm75:46"): {"descartar": True, "motivo": "repete os dois jogos PHC x YMSC da lista do PHC (l.34)"},
}
# observação a mais em jogos: (temporada, "página:linha") -> texto
_YMSC = ("a página põe o YMSC x Devonshire Cougars duas vezes (l.42 e l.47) e não tem o YMSC x Devonshire Colts: um dos pares "
         "é provavelmente contra o Devonshire Colts (BER1-009)")
OBS_JOGO: dict[tuple[str, str], str] = {
    ("1974/75", "berm75:42"): _YMSC, ("1974/75", "berm75:47"): _YMSC,
    # 1995/96: o Somerset Eagles duas vezes na rodada 14 e o St. George's Colts nenhuma (BER1-018)
    ("1995/96", "berm96:125"): "a página põe o Somerset Eagles duas vezes na rodada 14 (Trojans-Eagles e Eagles-N Village) e "
                               "não tem o St. George's Colts: provavelmente é St. George's Colts x North Village",
    ("1995/96", "berm96:124"): "a página põe o Somerset Eagles duas vezes na rodada 14 (ver o Somerset Eagles x North Village)",
    # 2019/20: "Round 18 [not played on Mar 22]": a rodada não foi jogada e os jogos foram dados 0-0 em 27/05/2020 (BER1-014)
    **{("2019/20", f"berm2020:{_n}"): "não jogado; 0-0 dado em 27/05/2020 (a última rodada foi cancelada na pandemia)"
       for _n in range(199, 204)},
    # 2003/04: "Shannon Burgess ?pen": pênalti sem o minuto (BER1-022)
    ("2003/04", "berm04:68"): "gol de pênalti do Shannon Burgess sem o minuto (a página: \"?pen\")",
}
# linha da classificação consertada à mão: (temporada, clube) -> campos e a nota (BER1-008)
CLASSIF_CORRIGE: dict[tuple[str, str], dict] = {
    ("2007/08", "PHC Zebras"): {"v": 9, "e": 3, "d": 2, "ajuste": 0,
                                "nota": "a tabela da página dá 10-2-2, que não fecha com os 30 pontos; V-E-D dos 14 jogos da "
                                        "página (9-3-2)"},
    ("2007/08", "North Village Community Club"): {"v": 8, "e": 5, "d": 1, "ajuste": 0,
                                                  "nota": "a tabela da página dá 7-6-1, que não fecha com os 29 pontos; V-E-D "
                                                          "dos 14 jogos da página (8-5-1)"},
    # 1974/75: os números que a página dá nas "Final Standings" (berm75 l.18, 19, 23, 24 e 27; BER1-010)
    ("1974/75", "Hotels International"): {"gp": 39, "gc": 25},
    ("1974/75", "Somerset Trojans"): {"gp": 43, "gc": 30},
    ("1974/75", "Young Men's Social Club"): {"v": 8, "e": 3, "d": 7, "gp": 30, "gc": 28, "ajuste": 0},
    ("1974/75", "PHC Zebras"): {"v": 5, "e": 8, "d": 5, "gp": 32, "gc": 22, "ajuste": 0},
    ("1974/75", "BAA"): {"v": 0, "e": 0, "d": 18, "gp": 11, "gc": 67, "ajuste": 0},
}
# nota da linha da classificação (identidade do clube): (temporada, clube) -> nota
NOTA_CLASSIF: dict[tuple[str, str], str] = {
    ("1963/64", "Somerset Trojans"): "West End Rovers; fundiu-se com o Somerset Colts em 1964 (Somerset Cricket Club) (D-211)",
    ("1964/65", "Devonshire Cougars"): "Devonshire Recreation Club (Devonshire Lions) nos anos 1960 (D-212)",
    ("1978/79", "Devonshire Cougars"): "Devonshire Recreation Club na lista da RSSSF (D-212)",
}
# 1997/98: a página só dá a nota do fim ("won by Vasco Volcanoes ahead of Hornets and Blazers; relegated: Hotels International
# and PHC Zebras"): o 3º pela nota e os outros que jogaram no fim, sem posição (BER1-003)
TERCEIROS: dict[str, tuple[str, str]] = {
    "1997/98": ("Blazers", "RSSSF (berm98, nota: \"league was won by Vasco Volcanoes ahead of Hornets and Blazers\")"),
}
JOGARAM_SEM_POSICAO: dict[str, str] = {
    "1997/98": "jogou a edição; a página só dá os três primeiros e os rebaixados (nota de berm98)",
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("1997/98", "berm98:14"): "tabela depois da 9ª rodada: não é a classificação (a lista dá o campeão e o vice)",
    ("1997/98", "berm98:91"): "a mesma tabela da 9ª rodada, repetida no fim da seção: não é a classificação",
}
EXPLICACOES: dict[str, list[str]] = {
    "1963/64": ["a página tem a tabela final e parte dos jogos (a tabela é a classificação)"],
    "1995/96": ["os jogos vêm como \"Southampton-Vasco 1-3\" (os nomes ligados por hífen): lidos como jogo; a tabela diverge "
                "dos jogos em 4 clubes (placares da página que não fecham com ela)"],
    "1996/97": ["a Dudley Eve Cup (os 4 primeiros depois de 9 rodadas), na mesma seção da página, fica de fora"],
    "2000/01": ["jogos sem placar na página (\"drw\", \"bt\", \"lt\"): os empates sem placar (\"drw\") entram como empate "
                "sem placar conhecido (revisão de 24/12, BER1-011); a tabela diverge nos gols"],
    "2001/02": ["placares que não fecham com a tabela (a página marca alguns com \"?\") e jogos que faltam: a tabela diverge "
                "nos gols de 8 clubes"],
    "2007/08": ["PHC Zebras x North Village: a tabela dá uma vitória a mais ao PHC e um empate a mais ao North Village do que "
                "os jogos da página; os pontos publicados (30 e 29) são os dos jogos: na classificação, V-E-D dos jogos (PHC "
                "9-3-2, North Village 8-5-1), sem ajuste de pontos (BER1-008)"],
    "1974/75": ["\"YMSC 1-1 1-1 PHC\" repete os dois jogos PHC x YMSC da lista do PHC: sai (BER1-009); o YMSC x Devonshire "
                "Cougars aparece duas vezes e o YMSC x Devonshire Colts nenhuma (fica, com a observação)",
                "a classificação com os números que a página dá (jogos e pontos de todos; campanha de YMSC, PHC e BAA e gols de "
                "Hotels, Trojans, YMSC, PHC e BAA) (BER1-010)"],
    "1997/98": ["a página tem só a tabela da 9ª rodada e a nota do fim: 1 Vasco, 2 Dandy Town Hornets e 3 Boulevard Blazers pela "
                "nota; Hotels International e PHC Zebras rebaixados; os outros que jogaram entram no fim, sem posição (BER1-003)"],
    "1998/99": ["a página tem a tabela e 4 jogos; a grade dos resultados conhecidos (\"home/away not sure\") fica de fora",
                "a tabela é parcial (16 e 17 jogos): a ordem final do 8º ao 10º não é conhecida; rebaixados Devonshire Cougars "
                "(campeão da First Division de 1999/00, berm00) e Hamilton Parish (abaixo da linha de corte, na First Division "
                "de 1999/00); o Somerset Trojans (9º, 7 pontos tirados) fica na 1ª (BER1-002)"],
    "1999/00": ["Southampton Rangers não rebaixado: ficou na 1ª divisão com a saída do Vasco (\"Vasco later pulled out for "
                "2000/01, giving Southampton Rangers a place in the league\", berm00; berm01) (BER1-004)"],
    "2006/07": ["o \"9.PHC ... Relegated\" do fim da página é da Commercial League (3º nível): o PHC Zebras da Premier fica sem a "
                "marca (BER1-001, FIM_REBAIXADOS do ler_rsssf.py)"],
    "2010/11": ["a página tem os 90 jogos (os 9 do St. David's em casa, \"Saint David's\", entram desde a revisão de 24/12; "
                "BER1-005)"],
    "2020/21": ["campeonato abandonado (pandemia de covid-19), sem campeão; a classificação é a tabela da parada (\"Table at "
                "abandonment\", conferida com os jogos; BER1-021)"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    # BER1-002: 8º na tabela parcial (acima da linha de corte), mas jogou a 2ª divisão em 1999/00 e subiu
    "1998/99": ("Devonshire Cougars", "jogou a 2ª divisão em 1999/00 (RSSSF berm00: \"1.Devonshire Cougars ... Promoted\" na "
                                      "First Division; bermlowchamp 1999/00)"),
}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    "1999/00": ("Southampton Rangers", "ficou na 1ª divisão com a saída do Vasco (RSSSF berm00: \"Vasco later pulled out for "
                                       "2000/01, giving Southampton Rangers a place in the league\"; berm01) (BER1-004)"),
    "2000/01": ("Devonshire Colts", "o \"Relegated\" da página (berm01, linha 348) é do Devonshire Colts da 2ª divisão (First "
                                    "Division), não do 3º colocado da Premier Division"),
}
