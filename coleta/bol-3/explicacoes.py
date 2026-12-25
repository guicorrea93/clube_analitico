"""Correções e explicações da coleta do 3º nível boliviano (bol-3, Copa Bolivia), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2015, Serie A: a Wikipédia dá 1-3; as duas tabelas publicadas (RSSSF e a da própria página: Guaraní 3º com 13 pontos,
    # Ramiro Castillo 5º com 6) só fecham com 3-1
    ("2015", "wiki-es_2015:174"): {"gm": 3, "gv": 1, "motivo": "placar invertido na Wikipédia (1-3): as tabelas da RSSSF e da "
                                   "própria página só fecham com Guaraní 3-1 Ramiro Castillo"},
    # BOL3-005 (23/12/2026): a Wikipédia põe as rodadas 4 e 5 do Kivón e do 23 de Marzo no mesmo dia (07/10); os outros jogos
    # da rodada 4 são de 06/10
    ("2015", "wiki-es_2015:554"): {"data": "2015-10-06",
                                   "obs": "data: a Wikipédia em espanhol dá 07/10/2015, o mesmo dia da rodada 5 dos dois clubes; "
                                          "os outros jogos da rodada 4 são de 06/10 (sem 3ª fonte)",
                                   "motivo": "a Wikipédia dá o jogo da rodada 4 em 07/10, o dia da rodada 5 dos dois clubes; os "
                                             "outros jogos da rodada 4 são de 06/10 (BOL3-005)"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2012": ["Jogos da Wikipédia em espanhol (a RSSSF não tem a Copa Bolivia de 2012): dois grupos, "
             "semifinais, 3º lugar e final; as rodadas da fase final só em negrito na página.",
             "Enrique Happ e Emilio Alave: 1 gol de diferença entre a tabela e os jogos (o jogo entre os dois, provavelmente; "
             "a página não diz qual)."],
    "2013": ["Jogos da RSSSF (grupos em Tarija e Guayaramerín, semifinais, 3º lugar e final)."],
    "2014": ["Grupos da Wikipédia em espanhol (a RSSSF só tem as tabelas); 3º lugar e final da RSSSF.",
             "A tabela da Serie B da Wikipédia tem erros (Atlético Bermejo 5 vitórias, 10-1; Ramiro Castillo 14 gols "
             "sofridos); a da RSSSF fecha com os jogos, menos o Stormers (1 gol a mais pró e contra nos jogos)."],
    "2015": ["Grupos da Wikipédia em espanhol (a RSSSF só tem as tabelas). O 3º lugar e a final foram cancelados: os dois "
             "primeiros de cada série subiram à Nacional B e o Royal Pari foi declarado campeão pelo saldo de gols.",
             "A tabela da Serie B da Wikipédia dá 13 gols sofridos ao Deportivo Tiluchi; a da RSSSF (11) fecha com os jogos.",
             "D-208 A (23/12/2026): o campeão declarado fica, com a nota do cancelamento na edição."],
    "2016": ["Só as tabelas dos grupos (nem a RSSSF nem a Wikipédia têm os jogos): os números delas entram na campanha. O 3º "
             "lugar e a final foram cancelados: o Destroyers foi declarado campeão pela campanha melhor que a do Always Ready.",
             "D-208 A (23/12/2026): o campeão declarado fica, com a nota do cancelamento na edição. Jogos: o jornal Los "
             "Tiempos tem alguns (BOL3-006), não procurados ainda."],
}
