"""Correções e casos especiais da liga malaia, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo: chave (temporada, mandante, visitante) -> {"gm", "gv" (o placar dado), "campo"
  (o de campo, quando o ogol tem outro), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada.
"""
from __future__ import annotations

CONSERTA_TEXTO = {
    ("1998", 1): ("Semifinals [Mar 25 and 29]\nJohor       0-1 1-1 Olympic 2000\nPenang      4-2 0-1 Kelantan\n", "",
                  "o torneio de classificação para a liga de 1998 (\"Qualifying Tournament 1998\") vem antes da tabela na "
                  "página da RSSSF (malay98): os jogos dele não são da liga"),
    ("1998", 2): ("12.Olympic 2000   22", "12.Olympic-2000   22",
                  "o \"2000\" do nome do Olympic 2000 (a seleção olímpica) era lido como o número de jogos"),
    ("1982", 1): (" 1.Penang  [champions]", " 1.Penang",
                  "a nota \"[champions]\" na linha do Penang (malay82) impedia a leitura da linha"),
    ("1988", 1): (" 7.Johor             16   6  8  2  32-14  36", " 7.Johor             16   6  8  2  32-14  26",
                  "a RSSSF (malay88) dá 36 pontos ao Johor, mas 6 vitórias e 8 empates dão 26, e a linha está entre o "
                  "Sarawak (27) e o Selangor (25): erro de digitação"),
}
_OGOL_2019 = ("na edição de 2019 do ogol (132 jogos) faltam, ante a tabela da RSSSF (malay2019), o PKNS FC e o Petaling "
              "Jaya City, e sobram \"Selangor 2\" e \"PJ Rangers\", com os mesmos jogos")
_OGOL_PBAPP = ("na edição de {t} do ogol falta, ante a tabela da RSSSF (malay{t}), o Penang FC, e sobra \"PBAPP FC\" (clube "
               "da 2ª divisão), com os jogos do Penang")
OGOL_CORRIGE = {
    ("2019", "Selangor 2"): {"clube": "PKNS", "motivo": _OGOL_2019},
    ("2019", "PJ Rangers"): {"clube": "Petaling Jaya City", "motivo": _OGOL_2019},
    ("2021", "PBAPP FC"): {"clube": "Penang", "motivo": _OGOL_PBAPP.format(t="2021")},
    ("2022", "PBAPP FC"): {"clube": "Penang", "motivo": _OGOL_PBAPP.format(t="2022")},
    ("2022", "Sarawak FA"): {"clube": "Sarawak United", "motivo": "na edição de 2022 do ogol falta, ante a tabela da RSSSF "
                             "(malay2022), o Sarawak United, e sobra \"Sarawak FA\", desfeito em 2021, com os jogos dele"},
}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
TABELA_RSSSF: dict = {}
