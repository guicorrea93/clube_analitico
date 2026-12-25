"""Correções e decisões da coleta de Tonga (tga-1), sempre com o motivo.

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

CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("tonga2022", 117): (" bt ", " 9-1 ", "a final sem placar na RSSSF (\"bt\" = venceu) ganha o 9-1 do Oceania Football "
                                          "Center (ver CORRIGE)"),
}

CORRIGE: dict[tuple, tuple[dict, str] | None] = {
    ("plataforma", 2697596570): ({"especial": "awd"},
                                 "provável placar dado: a RSSSF diz que o Fasi moe Afi desistiu antes de jogar, e a plataforma "
                                 "da federação dá os outros jogos dele como W.O. (\"WBD\") ou sem placar"),
    ("tonga90", 19): ({"especial": "wo_m", "nota": ""},
                      "\"awarded to Houmakelikao; 'Atenisi fielded 2 unregistered players\": vitória dada ao Houmakelikao (o "
                      "'Atenisi usou 2 jogadores sem registro); em campo, 2-4"),
    ("tonga90", 27): ({"especial": "wo_m"}, "\"w/o\": W.O. a favor do Muniao"),
    ("tonga03", 41): ({"nota": "a RSSSF tem dúvida do placar (talvez 3-0 ou 4-0)"}, "nota da página traduzida"),
    ("tonga03", 51): ({"nota": "placar deduzido pela RSSSF"}, "nota da página (\"inferred\") traduzida"),
    ("tonga09", 17): ({"nota": "a 1ª derrota do Marist"}, "nota da página traduzida"),
    ("tonga2011", 84): ({"gols_texto": "Lafaele Moala 28, Kilifi Uele 87; Kaneti Felela 65pen",
                         "nota": "o minuto do pênalti do Marist é aproximado na RSSSF (\"~65\")"},
                        "o \"~\" do minuto aproximado entrava no nome do autor"),
    ("tonga2013", 33): ({"nota": "outra fonte dá 2-1 (RSSSF)"}, "nota da página traduzida"),
    ("tonga2014", 22): ({"nota": "a RSSSF estranha o adversário (talvez seja o Ahi 'o Ulakai, que é o próprio 'Ahau); data entre 26 "
                                 "e 27/10 (a página dá só o intervalo)"},
                        "nota da página traduzida"),
    ("tonga2021", 174): ({"nota": "outra fonte dá 9-0 (RSSSF)"}, "nota da página traduzida"),
    ("tonga03", 47): None,   # "Hala Pili 1-0 Vaikasila [?]": nenhum dos dois está na tabela (jogo de outra divisão)
    ("tonga03", 63): None,   # "Fuekafa 2-1 Sia Heu Lupe [?]": nenhum dos dois está na tabela (jogo de outra divisão)
    ("tonga2021", 207): ({"data": None},
                         "W.O. do Fahefa (que desistiu da liga): o jogo não foi disputado; a data da página (13/11) é a do bloco "
                         "da rodada, o mesmo dia em que o Navutoka jogou com o Popua (7-3)"),
    ("tonga2022", 117): ({"gm": 9, "gv": 1},
                         "a RSSSF só diz que o Veitongo venceu (\"bt\"); o placar, 9-1, é do Oceania Football Center "
                         "(10/02/2023: \"hammered Navutoka in the final match of the national league\"), sem a data"),
}

TERCEIROS: dict[str, tuple[str, str]] = {
    "1998": ("Ma'ufanga", "RSSSF (tonga98): \"Top of Final Table\", 3º lugar, sem os números"),
    "2009": ("Manuka", "RSSSF (tonga09): \"Final Table\", 3º lugar, sem os números"),
}

VICES: dict[str, tuple[str, str]] = {
    "1975": ("Navutoka", "RSSSF (tonga75): \"Top Final Table\", 2º lugar, sem os números"),
    "1980/81": ("Veitongo", "RSSSF (tonga81): \"Runner-up (senior division): Veitongo\""),
    "1990": ("Navutoka", "RSSSF (tonga90): \"Runner-up: Navutoka\""),
    "1998": ("Vaolongolongo", "RSSSF (tonga98): \"Top of Final Table\", 2º lugar, sem os números"),
    "2009": ("Lotoha'apai United", "RSSSF (tonga09): \"Final Table\", 2º lugar, sem os números"),
    "2021": ("Folaha", "perdeu a final para o Veitongo (\"Folaha lt Veitongo\", sem placar na RSSSF)"),
}

ORDEM_FINAL: dict[str, tuple[list[str], str]] = {
    "2009": (["Marist (Tonga)", "Lotoha'apai United", "Manuka", "Ngele'ia", "'Ahau"],
             "ordem final pela RSSSF (\"Final Table\", sem os números)"),
    "2022": (["Veitongo", "Navutoka", "Folaha", "Lotoha'apai United", "Nukuhetulu", "Lavengatonga", "Fasi moe Afi"],
             "classificação final pela RSSSF (\"Final Ranking\", sem os números); o Popua, excluído depois de 3 W.O. seguidos, fica em "
             "último, como nas outras ligas (a \"Final Ranking\" da RSSSF tem só os 7 outros)"),
    "2023": (["Navutoka", "Veitongo", "Nukuhetulu", "Folaha", "Lavengatonga", "Lotoha'apai United", "Marist (Tonga)"],
             "ordem da fase regular pela RSSSF (\"Final Ranking\", sem os números, salvo os do Navutoka: 14 jogos, 14 "
             "vitórias, 42 pontos)"),
}

SITUACOES: dict[tuple[str, str], tuple[str, str]] = {}

TABELAS_FORA: dict[tuple[str, int], str] = {}

EXPLICACOES: dict[str, str] = {}

# conferência dos jogos da RSSSF com os do ogol: nenhuma (o ogol só tem o campeão de Tonga, sem jogos nem tabela)
OGOL: dict[str, str] = {}

# conferência das tabelas sem jogos com outras fontes
OUTRAS_FONTES: dict[str, str] = {}
