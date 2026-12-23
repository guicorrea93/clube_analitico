"""Correções e explicações da coleta do campeonato do Zimbábue (e da Rodésia), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo). Vale sobre a linha
  crua da página (antes das outras trocas do ler_rsssf.linhas).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2002: "Lancashire  abd Sporting Lions  [awarded 0-2; abandoned at 1-1 in 74'; Lancashire staged sit-in protesting
    # penalty award against them]": o "abd" no lugar do placar fazia do jogo uma derrota para os dois; a tabela dá a
    # vitória ao Sporting Lions (10 vitórias, 38-49) e os 2 gols contra ao Lancashire (43-44)
    ("2002", "zimb02:509"): {"oficial": (0, 2), "motivo": "vitória de 2-0 dada ao Sporting Lions (\"awarded 0-2\"; o jogo "
                                                          "foi abandonado com 1-1 aos 74 minutos, com o Lancashire "
                                                          "sentado em campo em protesto contra um pênalti), como a "
                                                          "tabela final conta"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("1991", "zimb91:19"): "tabela de setembro de 1991 (13 ou 14 jogos de 22): não é a final",
    ("2000", "zimb00:486"): ("tabela calculada pela RSSSF com os jogos conhecidos (\"Table (based on known results)\"): "
                             "não é a final"),
}
_INV = "O ogol troca o mandante e o visitante (mesmo placar, data perto) em {n}{q}; fica o mando da RSSSF."
EXPLICACOES: dict[str, list[str]] = {
    "2008": ["O ogol chama o Eastern Lions de \"Bantu Rovers\" (o clube que comprou a vaga dele em 2009). Eastern Lions x "
             "Motor Action (07/12) fica sem par no ogol: o ogol dá o 3-0 dado ao Eastern Lions, e a RSSSF o placar de "
             "campo, 3-2 quando o Motor Action saiu de campo (com o 3-0 dado)."],
    "2009": [_INV.format(n="1 jogo", q=" (Dynamos de Harare x Highlanders de Bulawayo, 08/11)")],
    "2010": ["FC Victoria x Douglas Warriors não foi jogado (\"ANU\" no ogol, \"n/p\" na RSSSF). O ogol dá Dynamos x "
             "CAPS United (0-0) em 14/10, e a RSSSF em 14/11."],
    "2015": [_INV.format(n="3 jogos", q=" (os dois jogos de How Mine x Highlanders de Bulawayo e How Mine x Chicken Inn)")],
    "2017": ["Chapungu x Dynamos de Harare: abandonado em 18/06 com 0-4 aos 56 minutos (trave quebrada); os 34 minutos "
             "que faltavam foram jogados em 21/09 e o placar ficou 0-4 (a linha \"remaining 34'\"); o ogol dá o 0-4 em "
             "21/08."],
    "2024": ["ZPC Kariba x Highlanders de Bulawayo (18/05): 1-1 na RSSSF, 0-0 no ogol; fica a RSSSF (a tabela final "
             "fecha com o 1-1)."],
    "1966": ["Campeão: o St Pauls (de Musami), como a lista da RSSSF e a Wikipédia en, com o playoff na página "
             "(Bulawayo Rovers 2-2 St Pauls e St Pauls 3-2, 5-4 no agregado); as Wikipédias fr e pt dão o Dynamos, sem "
             "fonte (decisão do Guilherme, 23/12: fica a RSSSF)."],
    "1967": ["O State House Tornados é um clube próprio, como a lista da RSSSF (\"[defunct]\"); a Wikipédia en diz que "
             "ele virou o Chibuku Shumba (1967/68), que a RSSSF junta ao Black Aces (decisão do Guilherme, 23/12: fica "
             "a RSSSF)."],
    "1973": ["Vice: o Highlanders, que perdeu a final \"Champion of Champions\" (como as Wikipédias en e pt); o 2º da "
             "Castle League foi o Bulawayo Sables (decisão do Guilherme, 23/12). A linha do Metal Box é a da Castle "
             "League, sem os dois jogos da final."],
    "1975": ["O campeão Chibuku é o mesmo clube do Black Aces (\"Black Aces (Harare) [includes Chibuku]\"; \"Black Aces "
             "FC were a splinter club from the previous Chibuku FC which folded\"), como a RSSSF conta os títulos "
             "(decisão do Guilherme, 23/12)."],
}
