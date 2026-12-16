"""Correções e casos especiais da liga chinesa, com a prova de cada um.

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
OGOL_CORRIGE = {
    ("2004", "Beijing Hongdeng"): {"clube": "Beijing Guoan",
                                   "motivo": "o ogol põe o \"Beijing Hongdeng\" na Super League de 2004; quem jogou foi o "
                                             "Beijing Guoan (\"Beijing Hyundai Cars\" na tabela da RSSSF, china04), que falta "
                                             "na edição do ogol"},
}
AWD: dict = {}
# clube excluído com todos os jogos dados contra ele: temporada -> (clube, placar dado a favor do adversário, motivo)
AWD_CLUBE = {
    "2008": ("Wuhan Optics Valley", 3,
             "o Wuhan Guanggu foi excluído da liga depois de brigar com a federação por uma suspensão de 8 jogos do Li "
             "Weifeng; todos os jogos dele, os jogados e os que faltavam, foram dados por 0-3 (RSSSF, china08: \"all their "
             "matches (both those played and those till scheduled) are awarded 0-3 against them\"; tabela 0-0-30, 0-90)"),
}
JOGO_CORRIGE = {
    ("2022", "2022-12-23", "Shanghai Shenhua", "Cangzhou Mighty Lions"): {
        "mandante": "Cangzhou Mighty Lions", "visitante": "Shanghai Shenhua", "gm": 0, "gv": 3,
        "motivo": "o ogol inverte o mando (Shanghai Shenhua 3-0 Cangzhou); a RSSSF (china2022) e a matriz da Wikipédia dão "
                  "Cangzhou 0-3 Shanghai Shenhua, e o Shenhua 1-2 Cangzhou é o outro jogo do par"},
}
# temporadas em que a tabela da RSSSF conta os jogos dados sem os gols (a conferência conta esses jogos sem gols)
AWD_SEM_GOLS: set = set()
TABELA_RSSSF: dict = {}
