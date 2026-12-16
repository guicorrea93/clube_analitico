"""Correções e casos especiais da liga australiana, com a prova de cada um.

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
    ("1999/00", 1): ("Major Semifinal [Jun 4]", "Preliminary Final [Jun 4]",
                     "a RSSSF (aus00) chama de \"Major Semifinal\" o Wollongong x Carlton de 04/06/2000: o Wollongong tinha "
                     "perdido a semifinal maior para o Perth Glory (1-0 e 0-2) e o Carlton vencido a menor; é a Preliminary "
                     "Final"),
    ("1999/00", 2): ("Grand Final [Perth, Jun 11;", "Grand Final [Jun 11, Perth;",
                     "com a cidade antes da data (\"[Perth, Jun 11\"), a data da Grand Final não era lida e o jogo ficava "
                     "com a da Preliminary Final"),
    ("2002/03", 1): ('Round 25\n[Feb 12]\nSouth Melbourne     1-0 Brisbane Strikers\n[Feb 7]\nAdelaide Force      2-1 Wollongong Wolves  \nNewcastle United    1-2 Football Kingz      \nNorthern Spirit     2-1 Marconi Stallions  \n[Feb 8]\nPerth Glory         3-1 Melbourne Knights  \n[Feb 9]',
                     'Round 25\n[Mar 12]\nSouth Melbourne     1-0 Brisbane Strikers\n[Mar 7]\nAdelaide Force      2-1 Wollongong Wolves  \nNewcastle United    1-2 Football Kingz      \nNorthern Spirit     2-1 Marconi Stallions  \n[Mar 8]\nPerth Glory         3-1 Melbourne Knights  \n[Mar 9]',
                     "a RSSSF (aus03) dá a rodada 25 em fevereiro ([Feb 7], [Feb 8], [Feb 9], [Feb 12]), entre a rodada 24 "
                     "(28/02 a 02/03) e a 26: é março (com fevereiro, 5 clubes ficavam com 2 jogos no mesmo dia)"),
}
_LIONS = ("o ogol põe o \"Brisbane Roar\" na NSL de {t}, mas o Roar só nasceu em 2004 (A-League); a tabela da RSSSF tem o "
          "Brisbane Lions (o Queensland Lions de hoje, que segue existindo à parte do Roar)")
_FURY = ("o ogol põe o \"North Queensland Thunder\" na A-League de {t}; quem jogou foi o North Queensland Fury (2009-2011, "
         "tabela da RSSSF)")
OGOL_CORRIGE = {(t, "Brisbane Roar"): {"clube": "Brisbane Lions", "motivo": _LIONS.format(t=t)}
                for t in ("1977", "1978", "1979", "1980", "1981", "1982", "1983")}
OGOL_CORRIGE.update({(t, "North Queensland Thunder"): {"clube": "North Queensland Fury", "motivo": _FURY.format(t=t)}
                     for t in ("2009/10", "2010/11")})
OGOL_CORRIGE[("1983", "Sydney FC")] = {"clube": "Hakoah Sydney City East", "motivo": "o ogol põe o \"Sydney FC\" (de 2004) na NSL "
                                       "de 1983; a tabela da RSSSF tem o Sydney City (o Hakoah Sydney City East de hoje)"}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
TABELA_RSSSF = {
    "2000/01": "O Carlton desistiu depois da rodada 8 e o Eastern Pride (Falcons 2000) também saiu no meio da temporada; "
               "a RSSSF dá todos os jogos do Carlton como 3-0 para o adversário (\"all matches vs Carlton awarded 3-0 to "
               "opponents\") e tira o Carlton da tabela; os jogos ficam como \"awd\".",
}
