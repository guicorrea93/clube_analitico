"""Correções e decisões da coleta da Samoa Americana (asa-1), sempre com o motivo.

- CONSERTA_TEXTO: (página, linha) -> (trecho, troca, motivo): erro de digitação da página corrigido antes da leitura;
- CORRIGE: (página, linha[, mandante, visitante]) -> ({campo: valor}, motivo), ou None para descartar o jogo;
- TERCEIROS: temporada -> (3º colocado, motivo), quando a disputa do 3º lugar não tem placar na página;
- VICES: temporada -> (vice, motivo), quando a página dá o vice sem jogos nem tabela;
- ORDEM_FINAL: temporada -> (clubes, motivo), a ordem final de uma fase sem a tabela final;
- SITUACOES: (temporada, clube) -> (situação, motivo), quando a tabela não diz (rebaixado no playoff);
- TABELAS_FORA: (página, linha) das tabelas que não são da edição (ou que não servem de conferência);
- EXPLICACOES: temporada -> texto das divergências que ficam (erro da própria página).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}

CORRIGE: dict[tuple, tuple[dict, str] | None] = {
    # datas da plataforma de resultados da federação (Comet) (revisão de 23/12/2026, ASA1-003): a rodada 11 de 2023, que a RSSSF dá com "?", pela plataforma; nos
    # outros, fica a data da RSSSF e a da plataforma vai na observação
    ("amsamoa2023", 121): ({"data": "2023-10-10", "nota": ""}, "data da plataforma de resultados da federação (Comet); a RSSSF dá \"Oct 9?\""),
    ("amsamoa2023", 122): ({"data": "2023-10-10", "nota": ""}, "data da plataforma de resultados da federação (Comet); a RSSSF dá \"Oct 9?\""),
    ("amsamoa2021", 151): ({}, "data da RSSSF; a plataforma de resultados da federação (Comet) dá 06/12/2021"),
    ("amsamoa2021", 170): ({}, "data da RSSSF; a plataforma de resultados da federação (Comet) dá 16/10/2021"),
    ("amsamoa2023", 54): ({}, "data da RSSSF; a plataforma de resultados da federação (Comet) dá 19/08/2023"),
    ("amsamoa2023", 55): ({}, "data da RSSSF; a plataforma de resultados da federação (Comet) dá 19/08/2023"),
    ("amsamoa2024", 81): ({}, "data da RSSSF; a plataforma de resultados da federação (Comet) dá 31/08/2024"),
    ("amsamoa00", 24): ({"data": "2000-03-25", "nota": ""}, "a data está no fim da linha (\"[Mar 25]\"), onde o leitor não pega"),
    ("amsamoa08", 82): ({"nota": "awarded 3-0; originally awarded 0-0 loss against both"},
                        "a nota continua na linha de baixo, ao lado do jogo seguinte"),
    ("amsamoa08", 83): ({"nota": ""}, "o fim da nota do jogo de cima (\"loss against both]\") está nesta linha"),
    ("amsamoa08", 129): ({"gm": 2, "gv": 3, "nota": "awarded 3-0; abandoned at 2-3 in 85', Peace Brothers had 6 players left"},
                         "abandonado aos 85' com 2-3 (o Peace Brothers ficou com 6 jogadores) e dado 3-0 ao FC SKBC; a nota "
                         "continua na linha de baixo"),
    ("amsamoa08", 130): ({"nota": ""}, "o fim da nota do jogo de cima (\"Peace Brothers had 6 players left]\") está nesta linha"),
    ("amsamoa2010", 144): ({"gm": None, "gv": None}, "\"3-0 [awarded 3-0, forfeit Tafuna]\": W.O. do Tafuna Jets B, não placar "
                           "de campo"),
    ("amsamoa2019", 46): ({"nota": "Black Roses showed with 9 players"},
                          "a nota continua na linha de baixo (o resto é do troféu de desafio)"),
    ("amsamoa2012", 120): ({"especial": "derrota_ambos"}, "W.O. dos dois (\"double forfeit\"): derrota para os dois, como a "
                           "tabela conta (\"2 more losses than wins due to double forfeit round 14\")"),
    ("amsamoa2017", 57): None,   # "Rounds 4-8 missing, apart from one result:": título lido como jogo
    ("amsamoa2024", 149): ({"especial": "derrota_ambos", "gm_of": None, "gv_of": None},
                           "\"awarded 0-0 loss to both; both dns\": derrota para os dois, como a tabela conta (\"four more losses "
                           "than wins as two matches were awarded a 0-0 loss against both\")"),
    ("amsamoa2024", 225): ({"especial": "derrota_ambos", "gm_of": None, "gv_of": None},
                           "\"apparently awarded 0-0 loss to both\": derrota para os dois, como a tabela conta (\"four more "
                           "losses than wins as two matches were awarded a 0-0 loss against both\")"),
}

TERCEIROS: dict[str, tuple[str, str]] = {}

VICES: dict[str, tuple[str, str]] = {
    "2002": ("Utulei Youth", "RSSSF (amsamoa02): \"runners-up: Utulei, 8 points behind\""),
}

ORDEM_FINAL: dict[str, tuple[list[str], str]] = {
    "2016": (["Green Bay", "Ilaoa & To'omata", "Black Roses", "Royal Puma", "PanSa"],
             "posição final do grupo inferior pela RSSSF (\"Final Standings\", sem os números: o grupo não terminou)"),
}

SITUACOES: dict[tuple[str, str], tuple[str, str]] = {
    ("2013", "Black Roses"): ("rebaixado", "perdeu o playoff de rebaixamento para o Vaiala Tongan, 3-1 (RSSSF: \"Vaiala Tongan "
                                           "promoted, Black Roses relegated\")"),
}

TABELAS_FORA: dict[tuple[str, int], str] = {
    ("amsamoa2016", 186): "tabela do grupo inferior depois da 3ª rodada (falta o Green Bay 3-2 Ilaoa & To'omata, da 5ª)",
}

EXPLICACOES: dict[str, str] = {}

# conferência dos jogos da RSSSF com os do ogol (mesmo par de clubes, a data mais próxima); valem sempre os da RSSSF
OGOL: dict[str, str] = {
    "2009": "35 jogos iguais (o ogol tem também as 2 rodadas canceladas, sem placar)",
    "2013": "28 placares iguais, mas em 12 o ogol inverte o mando, e as datas vêm de 1 a 6 dias diferentes (quase sempre a "
            "sexta-feira antes); ficam o mando e a data da RSSSF",
    "2014": "15 iguais; em 5 o ogol tem outro placar (3-0, 1-0, 0-4, 0-3 e 0-1, como de W.O.); ficam os da RSSSF, que fecham "
            "com a tabela da própria página",
    "2018": "62 iguais; em 8 o ogol tem 1-0 ou 0-0 (placar de preenchimento); ficam os da RSSSF, que fecham com a tabela",
    "2021": "90 jogos iguais",
    "2022": "110 jogos iguais",
    "2023": "75 jogos iguais (o ogol põe as datas em 2022)",
}

# conferência das tabelas sem jogos com outras fontes
OUTRAS_FONTES: dict[str, str] = {
    "2011": "as tabelas dos dois grupos são iguais às do artigo \"2011 FFAS Senior League\" da Wikipédia em inglês (que cita a "
            "RSSSF)",
    "2025": "a tabela do Sofascore (torneio 21134, \"FFAS Senior League\" 2025) é igual em posição, jogos, saldo e pontos nas 11 "
            "linhas; ele não dá vitórias, empates, derrotas nem os gols pró e contra",
}
