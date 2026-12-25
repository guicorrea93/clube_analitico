"""Correções e explicações da coleta do 3º nível chileno (chi-3), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

_F01 = "RSSSF chile01:1677 (\"Lota Schwager 2-1 1-3 2-0 Deportes Copiapó S.A.\", final de três jogos numa linha só)"
EXTRAS: dict[str, list[dict]] = {
    "2001": [{"mandante": "Deportes Copiapó", "visitante": "Lota Schwager", "gm": 3, "gv": 1, "fase": "Final", "data": "2001-12-18",
              "fonte_id": "rsssf:chile01:1677:2", "obs": "2º jogo da final; " + _F01},
             {"mandante": "Lota Schwager", "visitante": "Deportes Copiapó", "gm": 2, "gv": 0, "fase": "Final", "data": "2001-12-22",
              "fonte_id": "rsssf:chile01:1677:3", "obs": "3º jogo da final (o mando é o da ordem da linha); " + _F01}],
}
_I = "índice da seção (links para as fases), não é título de fase"
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("chile2010", 2220): ("Playoff Tercera A |", "", _I), ("chile2010", 2221): ("North Group | South Group |", "", _I),
    ("chile2010", 2222): ("Championship Group | Relegation Group", "", _I),
    ("chile2011", 1517): ("North Group | South Group |", "", _I),
    # final de três jogos numa linha só: fica o 1º jogo; o 2º e o 3º entram em EXTRAS
    ("chile01", 1677): ("2-1 1-3 2-0 Deportes Copiapó S.A.", "2-1 Deportes Copiapó S.A.   [1-3, 2-0: os outros dois jogos]",
                        "final de três jogos numa linha só (o leitor não lê); o 2º e o 3º jogos entram em EXTRAS"),
    ("chile99", 1984): ("(not played, awarded 0-0 to Temuco)", "[not played; win awarded to UDE Temuco]",
                        "jogo não disputado com os pontos para o UDE Temuco: a nota vira a forma que o leitor entende"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    ("2014/15", "wiki-es_2014-15:2908"): {"descartar": True, "motivo": "a seção \"Partido decisivo\" repete o jogo da última "
                                          "rodada (Deportes Puerto Montt 4-0 San Antonio Unido, já na rodada 32)"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_G = "a tabela não bate com os jogos da própria página por 1 ou 2 gols ou um resultado (sem nota; sem outra fonte com os jogos)"
_TAB = "Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas."
EXPLICACOES: dict[str, list[str]] = {
    "1981": ["Grand Prix e General Velásquez: " + _G + "."],
    **{t: [_TAB] for t in ("1983", "1987", "1988", "1989", "1990", "1991", "1992", "1993", "1994", "1995", "1996")},
    "1997": ["Só as séries da primeira fase (ida e volta numa linha só) e a liguilla final (RSSSF); a primeira e a segunda "
             "fase só com as tabelas."],
    "1998": ["Só a final (RSSSF): as tabelas da página só dão jogos e pontos."],
    "1999": ["A tabela da segunda fase do grupo Sul (RSSSF) é só de duas rodadas; os jogos dela entram inteiros."],
    "2001": ["As tabelas da segunda fase (RSSSF) têm jogos que a página não dá (ela traz só parte dos resultados). A final "
             "teve três jogos numa linha só (\"2-1 1-3 2-0\"): o 2º e o 3º entram à mão (EXTRAS)."],
    "2003": ["Iberia e Malleco Unido: " + _G + "."], "2006": ["Deportes Valdivia: " + _G + "."],
    "2007": ["Deportes Santa Cruz e Graneros Unido: " + _G + "."],
    "2008": ["Deportes Valdivia, Iberia e o grupo 2 (Juventud Puente Alto, Municipal Ñuñoa, Peñalolén, Graneros Unido): " + _G +
             "; a tabela do grupo 2 tem um ou dois jogos que a página não dá."],
    "2009": ["O \"Playoff Tercera A\" do começo (clubes da Tercera B pela vaga que sobrou) e o playoff contra a Tercera B do "
             "fim são desempates (fora da campanha)."],
    "2010": ["O \"Playoff Tercera A\" do começo (Provincial Talagante x Deportes Santa Cruz, da Tercera B, pela vaga) é "
             "desempate (fora da campanha)."],
    "2012": ["A página da Wikipédia em espanhol traz os jogos numa matriz que o leitor não lê (comentários no meio das "
             "células): ficam as tabelas da Fase Nacional e dos pentagonais."],
    # 2013 Transición: a explicação de antes ("a tabela da página dá um ou dois jogos a mais que a página traz") saiu em 24/12/2026
    # (CHI3-002): os 3 jogos que faltavam estavam dentro de {{Enlace roto}} e o leitor comum (wikipedia_jogos_sul) os lê;
    # as 5 tabelas fecham
    "2014/15": ["Deportes Puerto Montt e San Antonio Unido: a seção \"Partido decisivo\" repetia o jogo da última rodada "
                "(sai)."],
    "2021": ["Lautaro de Buin e General Velásquez: " + _G + "."], "2022": ["General Velásquez e Deportes Limache: " + _G + "."],
    "2024": ["Deportes Melipilla: " + _G + "."], "2025": ["Provincial Osorno, Trasandino e Deportes Rengo: " + _G + "."],
    "2026": ["A página da Liga de Segunda 2026 traz as tabelas das zonas e das liguillas e só os jogos da promoção."],
}


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS: dict[str, str] = {
    "8.Iván Mayo            22  9  9  7  23-26  21  (Villa Alemana)":
        "chile82:1585: V+E+D (9+9+7 = 25) diferente de J (22) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "8. San Antonio Unido           27      35       -1":
        "chile98:1014: tabela só com J, pontos e saldo (chile98): formato que o leitor não lê; fica fora da "
        "conferência",
    "10. Deportes Maipo              27      27      -29":
        "chile98:1016: tabela só com J, pontos e saldo (chile98): formato que o leitor não lê; fica fora da "
        "conferência",
    "11. Unión Municipal             27      26      -22":
        "chile98:1017: tabela só com J, pontos e saldo (chile98): formato que o leitor não lê; fica fora da "
        "conferência",
    "12. Ferroviarios                27      25      -20":
        "chile98:1018: tabela só com J, pontos e saldo (chile98): formato que o leitor não lê; fica fora da "
        "conferência",
    "13. San Bernardo Unido          27      21      -49":
        "chile98:1019: tabela só com J, pontos e saldo (chile98): formato que o leitor não lê; fica fora da "
        "conferência",
    "14. Malloco Atlético            27       6      -52":
        "chile98:1020: tabela só com J, pontos e saldo (chile98): formato que o leitor não lê; fica fora da "
        "conferência",
    "15. Luis Matte Larraín          27       6      -85":
        "chile98:1021: tabela só com J, pontos e saldo (chile98): formato que o leitor não lê; fica fora da "
        "conferência",
    "9. Constitución                26      25      -19":
        "chile98:1032: tabela só com J, pontos e saldo (chile98): formato que o leitor não lê; fica fora da "
        "conferência",
    "10. Curics Unido                26      24      -25":
        "chile98:1033: tabela só com J, pontos e saldo (chile98): formato que o leitor não lê; fica fora da "
        "conferência",
    "11. Unión Comercial             26      20      -26":
        "chile98:1034: tabela só com J, pontos e saldo (chile98): formato que o leitor não lê; fica fora da "
        "conferência",
    "12. Regional Valdivia           26      19      -43":
        "chile98:1035: tabela só com J, pontos e saldo (chile98): formato que o leitor não lê; fica fora da "
        "conferência",
    "13. Arturo Prat                 26      14      -41":
        "chile98:1036: tabela só com J, pontos e saldo (chile98): formato que o leitor não lê; fica fora da "
        "conferência",
    "14. Juventud 2000               26      14      -48":
        "chile98:1037: tabela só com J, pontos e saldo (chile98): formato que o leitor não lê; fica fora da "
        "conferência",
    "4. Unión La Calera              6       1      -10":
        "chile98:1047: tabela só com J, pontos e saldo (chile98): formato que o leitor não lê; fica fora da "
        "conferência",
    "3. Iberia                       6       7       -4":
        "chile98:1052: tabela só com J, pontos e saldo (chile98): formato que o leitor não lê; fica fora da "
        "conferência",
    "4. Deportes Talcahuano          6       5       -1":
        "chile98:1053: tabela só com J, pontos e saldo (chile98): formato que o leitor não lê; fica fora da "
        "conferência",
}
