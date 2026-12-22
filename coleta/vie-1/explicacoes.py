"""Correções e casos especiais da liga vietnamita, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo: chave (temporada, mandante, visitante) -> {"gm", "gv" (o placar dado), "campo"
  (o de campo, quando o ogol tem outro), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("1999/00", 1): ("14.Vinh Long (Vinh Long)              13  0  4  9  7-23  4",
                     "   Vinh Long (Vinh Long): 13 jogos, 0-4-9, 7-23, 4 pontos",
                     "o retrospecto do Vĩnh Long antes da anulação (\"their playing record was\") vem como uma 14ª linha "
                     "logo depois da tabela final e entrava nela: vira texto"),
    ("2007", 1): ("[abandoned at 2-0 in 66'; result \n  [A Vy 15, Helio 59]                    apparently stood]",
                  "[abandoned at 2-0 in 66'; result stood]\n  [A Vy 15, Helio 59]",
                  "a nota do TMN.CSG 2-0 H.Thanh Hoa (abandonado aos 66 minutos, \"result apparently stood\") vem partida "
                  "em duas linhas, com os autores no meio: o jogo ficava de fora como abandonado"),
    ("2004", 1): ("Van Ngân 90}", "Van Ngân 90]",
                  "6ª rodada: o colchete dos autores do Đồng Tháp 2-0 Thể Công fechado com \"}\" engolia o título da 7ª "
                  "rodada, que ficava com a data da 6ª"),
    # as páginas de 2004 a 2006 (UTF-16) trazem "?" no lugar do "ỳ" de Huỳnh (o único nome vietnamita com "Hu?nh") e do
    # "ấ" de Tuấn
    ("2004", 2): ("Hu?nh", "Huỳnh", "\"?\" no lugar do \"ỳ\" (Huỳnh)"),
    ("2004", 3): ("Anh Tu?n", "Anh Tuấn", "\"?\" no lugar do \"ấ\" (Tuấn)"),
    ("2005", 1): ("Hu?nh", "Huỳnh", "\"?\" no lugar do \"ỳ\" (Huỳnh)"),
    ("2006", 1): ("Hu?nh", "Huỳnh", "\"?\" no lugar do \"ỳ\" (Huỳnh)"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
AWD_SEM_GOLS: set = set()
# rodadas da RSSSF com a data repetida de outra (fica sem a data): temporada -> {rodada: motivo}
SEM_DATA_RODADA: dict = {}
TABELA_RSSSF: dict = {
    "1999/00": "a RSSSF dá os dois jogos entre Đà Nẵng e Công An Hà Nội (1956) com o Đà Nẵng em casa (1-1 em 8/12 e 0-3 em "
               "19/3, \"earlier erroneously reported 3-0\"); os placares fecham a tabela, o mando de um deles deve estar "
               "trocado: fica como na RSSSF",
    "2003": "os jogos da RSSSF dão ao Ngân hàng Đông Á (o Công An TP Hồ Chí Minh) 23-25 nos gols, e a tabela dela, 22-24 "
            "(um empate por 1-1 na lista que seria 0-0 na tabela); sem outra fonte, ficam os jogos",
    "2008": "o Sông Lam Nghệ An perdeu 1 ponto e levou 3 gols a mais na tabela (RSSSF: \"1 point deducted and given 3 "
            "additional goals against\"): os jogos dão 46-35, a tabela 46-38; a tabela da Wikipédia de 2008 tem outros "
            "gols em 8 clubes (a da RSSSF fecha com os jogos)",
    "2009": "o ogol e a tabela da Wikipédia dão Đà Nẵng 2-0 Nam Định (2/8) e a RSSSF, 2-1, que fecha a tabela dela; o ogol "
            "dá Hải Phòng 1-2 Bình Dương (18ª rodada) e a RSSSF, 0-3, sem nota (talvez um jogo dado), que também fecha a "
            "tabela; ficam os jogos da RSSSF",
    "2012": "a RSSSF não tem os jogos; os do ogol (conferidos com a matriz da Wikipédia, que bate em todos) dão 1 gol a menos "
            "pró e contra ao Sông Lam Nghệ An, ao Hà Nội (1956), ao Kiên Giang e ao Khánh Hòa (1976) do que a tabela da "
            "RSSSF; a tabela da Wikipédia bate com os jogos no Sông Lam Nghệ An e no Khánh Hòa",
}
