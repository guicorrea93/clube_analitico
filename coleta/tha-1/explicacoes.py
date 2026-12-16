"""Correções e casos especiais da liga tailandesa, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (temporada, nº) -> (texto
  da página, texto corrigido, motivo).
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
JOGO_CORRIGE = {
    ("2020/21", "2020-02-15", "Suphanburi", "Sukhothai"): {
        "mandante": "Sukhothai", "visitante": "Suphanburi", "gm": 1, "gv": 0,
        "motivo": "o ogol dá o Suphanburi mandante nos dois jogos do par (15/02/2020 e 28/03/2021); a RSSSF (thai2020) dá "
                  "Sukhothai 1-0 Suphanburi em 15/02/2020"},
}
TABELA_RSSSF = {
    "1996/97": "A tabela da RSSSF não fecha (848 gols marcados e 857 sofridos; a própria RSSSF avisa: \"total GD -5 "
               "(mistake with RTAF?)\"), e a linha do Royal Thai Air Force (14-12-8, 60-50) é igual à do Royal Thai Army; a "
               "Wikipédia en dá ao Air Force 48-35 e ao Singha-Thamrongthai 26-101 (a RSSSF, 26-111), mas também não fecha "
               "(836 a 832). Fica a da RSSSF.",
    "2001/02": "A RSSSF não tem um dos dois BEC Tero Sasana x Bangkok Bank (só o Bangkok Bank 0-0 BEC Tero Sasana): 131 "
               "dos 132 jogos.",
}
