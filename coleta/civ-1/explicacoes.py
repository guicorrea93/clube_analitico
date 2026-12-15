"""Correções e explicações da coleta da 1ª divisão da Costa do Marfim, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
CORRIGE: dict[tuple[str, str], dict] = {
    ("2002", "ivo02:232"): {"esp": "wo_v", "gm": None, "gv": None,
                            "motivo": "\"awarded to Daloa; originally 3-1\" sem placar: vitória do Daloa sem gols, como a tabela "
                                      "conta (\"[*14] w/o goals awarded match round 14\")"},
    ("2006", "ivo06:71"): {"oficial": (0, 3), "motivo": "\"n/p\" na página, mas com \"awarded 0-3; Africa forfait\": o 0-3 dado "
                                                      "vale (a tabela conta o jogo)"},
}
ANULA_CLUBE: dict[str, tuple[str, str]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_REGRA_05 = ("W.O. com dois placares (regra da federação marfinense): o vencedor fica com o placar dado a ele (\"awarded "
             "2-0 to the winners\") e a tabela conta 0-5 contra o perdedor (\"and 0-5 against the losers\"). O jogo fica "
             "com o placar do vencedor e a observação diz os 0-5; a conferência conta os 5 gols sofridos do perdedor")
EXPLICACOES: dict[str, list[str]] = {
    **{t: [_REGRA_05] for t in ("1998", "2003", "2004", "2008", "2009", "2012/13")},
    "2015/16": [_REGRA_05 + " (cinco jogos com 3-0 e 0-5). A tabela da Wikipédia conta 0-3 para o perdedor"],
    "1997": ["as tabelas dos dois grupos da 1ª fase só têm pontos e saldo: os clubes que não foram à \"Super Division\" "
             "ficam na ordem calculada com os jogos, e os rebaixados (Daloa, Oumé, Bassam e Lazer) vêm da página"],
    "1999": ["as listas dos dois grupos da 1ª fase só têm a ordem e os pontos: os clubes que não foram à \"Super "
             "Division\" ficam na ordem calculada com os jogos, e os seis rebaixados vêm da página (\"[relegated]\")",
             "na \"Super Division\" os autores dos gols vêm sem colchetes, numa coluna à direita do placar",
             "USC Bassam e CO Korhogo não fecham com a tabela da \"Super Division\": com o Korhogo 4-1 Bassam da última "
             "rodada invertido (1-4) as duas linhas fechariam, mas só a tabela indica isso (não há outra fonte); o placar "
             "fica o da página"],
    "2000": ["o Alliance Bouaké não fecha com a tabela do grupo A: a própria página avisa que \"other tables suggest 1st "
             "round match SOA vs Alliance finished 0-4 instead of 4-4\" (o jogo traz \"[0-4?]\"), mas nem com 0-4 a linha "
             "fecha; o placar fica o da página (4-4)"],
    "2003": ["ASEC Mimosas e SOA não fecham com a tabela por um gol: com o ASEC 8-1 SOA ou o SOA 1-3 ASEC sem o gol do "
             "SOA (8-0 ou 0-3) as duas linhas fechariam; só a tabela indica isso e não diz qual dos dois jogos, então o "
             "placar fica o da página"],
    "2005": ["Stade d'Abidjan e Stella Club d'Adjamé não fecham com a tabela (uma vitória e 3 gols trocados entre eles), "
             "mas nenhum dos dois jogos entre eles (1-1 e 1-0) explica a diferença sozinho; sem outra fonte, os placares "
             "ficam os da página"],
    "2006": ["o Africa Sports x Stella Club d'Adjamé não foi jogado: 0-3 dado ao Stella e \"5 goals deducted\" do Africa; a "
             "tabela tira os 5 gols marcados do Africa (19 em vez dos 24 dos jogos), o que nenhum placar mostra"],
}
