"""Correções e casos especiais da liga iraquiana, com a prova de cada um.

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

CONSERTA_TEXTO: dict = {}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
AWD_SEM_GOLS: set = set()
TABELA_RSSSF = {
    "1977/78": "a RSSSF põe dois jogos do Salahaddin no mesmo dia (25/10/1977, rodada 4); sem outra fonte, fica assim",
    "1991/92": "a RSSSF avisa que na lista de jogos o mando nem sempre segue a ordem dos times; os jogos da lista ficam a 22 "
               "pontos de erro da tabela da RSSSF (8 clubes) e a matriz de resultados da Wikipédia, a 96: ficam os da lista",
    "1993/94": "a tabela da RSSSF junta o Babil e a seleção sub-19 numa linha só (\"Babil/Iraq U-19\"); os jogos separam os dois",
    "2002/03": "a RSSSF põe dois jogos do Al-Zawraa no mesmo dia (21/03/2003, rodadas 28 e 29); sem outra fonte, fica assim",
}
