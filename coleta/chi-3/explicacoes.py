"""Correções e explicações da coleta do 3º nível chileno (chi-3), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

# CHI3-008 (25/12/2026): 2024, o desempate do título (seção "Final" da página; tabela "Equipo 1 / Resultado / Equipo 2", que
# o leitor não lê)
_F24 = ("Wikipédia em espanhol (Segunda División Profesional de Chile 2024, seção \"Final\"; o Soccerway tem o jogo); o "
        "Deportes Melipilla ganhou nos pênaltis, mas foi desafiliado em 23/01/2025 pelo Tribunal da ANFP e perdeu o título "
        "e 3 pontos: campeão Deportes Concepción")
_F01 = "RSSSF chile01:1677 (\"Lota Schwager 2-1 1-3 2-0 Deportes Copiapó S.A.\", final de três jogos numa linha só)"
EXTRAS: dict[str, list[dict]] = {
    "2001": [{"mandante": "Deportes Copiapó", "visitante": "Lota Schwager", "gm": 3, "gv": 1, "fase": "Final", "data": "2001-12-18",
              "fonte_id": "rsssf:chile01:1677:2", "obs": "2º jogo da final; " + _F01},
             {"mandante": "Lota Schwager", "visitante": "Deportes Copiapó", "gm": 2, "gv": 0, "fase": "Final", "data": "2001-12-22",
              "fonte_id": "rsssf:chile01:1677:3", "obs": "3º jogo da final (o mando é o da ordem da linha); " + _F01}],
    "2024": [{"mandante": "Deportes Melipilla", "visitante": "Deportes Concepción", "gm": 0, "gv": 0, "pen_m": 4, "pen_v": 2,
              "fase": "Desempate do título", "data": "2024-10-31", "estadio": "Estadio El Teniente", "cidade": "Rancagua",
              "fonte_id": "wikipedia:es_2024:2271", "obs": "desempate do título; " + _F24}],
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
    # CHI3-014 (25/12/2026): no grupo Sul de 2000 o "Ferroviarios" sem o "(V)" é o de Victoria (o de Santiago joga o grupo
    # Norte; a tabela do grupo Sul, linha 1792, é a do "Ferrovarios (V)")
    **{("chile00", n): ("Ferroviarios    ", "Ferroviarios V  ", "grupo Sul de 2000: é o Ferroviarios de Victoria")
       for n in (1730, 1736, 1757, 1770, 1776)},
}
_SW = ("o Soccerway (int.soccerway.com, Segunda División {}) dá {}, e com ele as tabelas da própria página fecham: duas "
       "fontes contra o placar da página (CHI3-009, revisão de 23/12/2026)")
CORRIGE: dict[tuple[str, str], dict] = {
    ("2021", "wiki-es_2021:1649"): {"gm": 3, "gv": 3, "motivo": _SW.format(2021, "3-3 (a página: 1-1)")},
    ("2022", "wiki-es_2022:1043"): {"gm": 0, "gv": 3, "motivo": _SW.format(2022, "0-3 (a página: 3-0)")},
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
    # CHI3-009 (25/12/2026): as linhas que não fechavam em 2021 e 2022 eram dois placares da página (CORRIGE, pelo Soccerway)
    "2024": ["Deportes Melipilla: " + _G + ".",
             "CHI3-008: o desempate do título (Deportes Melipilla 0-0 Deportes Concepción, 4-2 nos pênaltis, 31/10/2024) entra "
             "à mão (EXTRAS), fora da campanha. O Melipilla foi desafiliado em 23/01/2025 (Tribunal da ANFP): perdeu o "
             "título e 3 pontos (o ajuste de -3: os 54 pontos da tabela da página, que dá 16V 6E 4D, sem nota); campeão "
             "Deportes Concepción."],
 "2025": ["Provincial Osorno, Trasandino e Deportes Rengo: " + _G + "."],
    "2026": ["CHI3-003 (25/12/2026): a classificação pelas tabelas da página (zonas Norte e Sur, liguillas do acesso e do "
             "descenso, D-02); a \"Promoción\" entre os 4ºs das zonas (General Velásquez x Trasandino, pela 7ª vaga da "
             "liguilla do acesso) é desempate, fora da campanha; vice Colchagua (ficha e historial da es)."],
}


# 25/12/2026 (parecer de 23/12, parte 2a): o que se soma ao relatório de cada edição
for _t, _x in {
    "1985 Apertura": ["D-201 A (Guilherme, 23/12/2026): 1985 com dois títulos, o Apertura (Deportes Laja, que subiu à Segunda "
                      "de 1986) e o Clausura (Ñublense), como a lista da RSSSF e a Wikipédia em espanhol.",
                      "CHI3-004 (25/12/2026): a classificação pelas tabelas da página (grupos Norte e Sur e a liguilla do "
                      "acesso); vice Soinca Bata (ficha da es); os dois jogos Campos de Batalla x Deportivo Peumo são o "
                      "desempate do rebaixamento (fora da campanha; o Peumo caiu)."],
    "1985 Clausura": ["D-201 A: o segundo título de 1985 (Ñublense; vice Soinca Bata)."],
    "1989": ["Grupo Norte da página: a ordem (orden_equipo) traz o Quintero Unido duas vezes e não traz o Estudiantes de "
             "Quilpué; a segunda vez é o Estudiantes (8º, 12 pontos), que caiu (ficha \"descendidos\")."],
    "1990": ["As liguillas do descenso estão sob o título \"Campeón\" da página (os grupos com o mesmo nível do título "
             "\"Liguillas de descenso\"): entram como grupo do rebaixamento."],
    "1991": ["As liguillas do descenso estão sob o título \"Campeón\" da página: entram como grupo do rebaixamento."],
    "1993": ["O \"Tricolor de Paine\" da ficha (\"descendidos\") é o Tricolor Municipal de Paine."],
    "2000": ["CHI3-014: o U.D. Ferroviarios de Victoria (grupo Sul) e o Ferroviarios de Santiago (grupo Norte) são clubes "
             "diferentes (RSSSF chile00: \"Ferroviarios - Santiago\", \"U.D. Ferroviarios - Victoria\")."],
    "2001": ["CHI3-014: o Ferroviarios do grupo Sul é o de Victoria (\"Ferroviarios (V)\")."],
}.items():
    EXPLICACOES.setdefault(_t, []).extend(_x)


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
