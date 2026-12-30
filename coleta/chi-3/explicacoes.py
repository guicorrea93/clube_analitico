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
    # CHI3-011 (parte 3b, 25/12/2026): 1995, o jogo do título entre os dois primeiros da liguilla final (General Velásquez e
    # Magallanes, os dois com 7 pontos), escrito em texto corrido na página
    "1995": [{"mandante": "Magallanes", "visitante": "General Velásquez", "gm": 3, "gv": 2, "fase": "Desempate do título",
              "fonte_id": "rsssf:chile95:511",
              "obs": "desempate do título entre os dois primeiros da liguilla final (7 pontos cada); RSSSF chile95:511 "
                     "(\"FINAL CHAMPIONSHIP PLAY-OFF: Magallanes 3 - General Velasquez 2\"), sem data nem local; o mando é o "
                     "da ordem da linha"}],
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
    # RC5-407 (30/12/2026; plano de coleta e D-229): "Juv. Puente Alto  awd Graneros Unido [awarded to J. Puente Alto]"
    # (chile08, Tercera A): com vencedor e sem placar oficial é "wo" (o "awd" sem gols é a derrota para os dois)
    ("2008", "chile08:2918"): {"esp": "wo_m", "motivo": "vitória dada ao Juventud Puente Alto (\"awarded to J. Puente Alto\", "
                                                        "chile08); com vencedor é \"wo\" (RC5-407)"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_G = "a tabela não bate com os jogos da própria página por 1 ou 2 gols ou um resultado (sem nota; sem outra fonte com os jogos)"
_TAB = "Sem os jogos nas fontes: a Wikipédia em espanhol (e a RSSSF de 1994 a 1996) só tem as tabelas."
EXPLICACOES: dict[str, list[str]] = {
    "1981": ["Grand Prix e General Velásquez: " + _G + "."],
    **{t: [_TAB] for t in ("1983", "1987", "1988", "1989", "1990", "1991", "1992", "1993", "1994", "1995", "1996")},
    "1997": ["Só as séries da primeira fase (ida e volta numa linha só) e a liguilla final (RSSSF); a primeira e a segunda "
             "fase só com as tabelas.",
             "CHI3-005 (parte 3b, 25/12/2026): a classificação tem os 28 clubes, pela D-02, com as tabelas da RSSSF (chile97:"
             "928-1038, que só dão os pontos): a liguilla final (a tabela da página), os outros seis das finais da segunda "
             "fase (ZONE 1 e 2: a posição no grupo, depois os pontos), e o resto pelos pontos das duas fases. Os números: só "
             "os pontos (as tabelas não dão jogos, vitórias nem gols), somados aos dos jogos (séries e liguilla). As tabelas "
             "da Wikipédia em espanhol (es_1997) não fecham com a RSSSF no Clausura (ex.: Trasandino 31 pontos x Deportes Los "
             "Andes 34 na RSSSF; a do grupo Sul do Apertura dá 13 jogos ao U. San Sebastián): ficam de fora. As \"First Phase "
             "Finals\" (as \"Semifinales\" da es) são mata-mata (fase \"Semifinal\")."],
    "1998": ["Só a final (RSSSF): as tabelas da página só dão jogos, pontos e saldo.",
             "CHI3-005 e CHI3-006 (parte 3b, 25/12/2026): a classificação tem os 29 clubes, pela D-02, com as tabelas da RSSSF "
             "(chile98:1004-1053, J, pontos e saldo): campeão e vice da final, os outros seis da liguilla final (a posição "
             "no grupo, depois os pontos) e o resto pelos pontos da primeira fase. Os números: J e pontos das tabelas mais os "
             "da final (V, E, D e gols ficam vazios: as tabelas não dão). Rebaixados: Luis Matte Larraín e Arturo Prat de "
             "Hualañé (ficha \"descendidos\" de es_1998; na es_1999 também, \"Descendidos a Cuarta División\", com o "
             "Juventud 2000 e o Malloco Atlético, que \"retornó a su asociación de origen\", e o Deportes San Bernardo; a "
             "RSSSF não marca queda). As tabelas da Wikipédia em espanhol (es_1998) não fecham com a RSSSF (Trasandino 21 "
             "jogos e 51 pontos x 27 e 70; Juventud 2000 13º e Arturo Prat 14º, ao contrário da RSSSF): ficam de fora.",
             "CHI3-005 (parte 3b): a final tem dois jogos (\"Barnechea - Deportes Colchagua 1-1 0-2\", chile98:1057, ida e "
             "volta numa linha só, que o leitor lia como um jogo de 0-2): Barnechea 1-1 Colchagua e Colchagua 2-0 Barnechea, "
             "o mando da Wikipédia em espanhol. Sem data: a RSSSF dá a final entre 29/11 e 08/12/1998 e a Wikipédia, 25/11 "
             "e 29/11/1998 (as fontes não fecham)."],
    "1999": ["A tabela da segunda fase do grupo Sul (RSSSF) é só de duas rodadas; os jogos dela entram inteiros."],
    "2001": ["As tabelas da segunda fase (RSSSF) têm jogos que a página não dá (ela traz só parte dos resultados). A final "
             "teve três jogos numa linha só (\"2-1 1-3 2-0\"): o 2º e o 3º entram à mão (EXTRAS)."],
    "2003": ["Iberia e Malleco Unido: " + _G + ".",
             "CHI3-013 (parte 3b, 25/12/2026): o Apertura é torneio preliminar (os quatro primeiros de cada zona ganham de 1 "
             "a 3 pontos de bônus para o Clausura, chile03:2471-2474) e o título sai da fase final do Clausura: as fases do "
             "Apertura (semifinais, finais) não contam como fase alcançada; a ordem é a da tabela da fase final do Clausura "
             "(chile03:3126) e depois a campanha. A Universidad Católica (reservas), semifinalista do Apertura, deixa de ficar "
             "acima de UNIACC e Constitución Unido, que jogaram a fase final."],
    "2006": ["Deportes Valdivia: " + _G + "."],
    "2007": ["Deportes Santa Cruz e Graneros Unido: " + _G + ".",
             "CHI3-006 (parte 3b, 25/12/2026): o \"Arturo Prat\" dos playoffs da zona Norte (chile07:3154-3199, com Alto "
             "Hospicio, Tocopilla e San Marcos) é a Universidad Arturo Prat de Iquique, 2ª do grupo Norte na mesma página; "
             "antes caía no Arturo Prat de Punta Arenas, um cadastro a mais na edição."],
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
    "1994": ["CHI3-011 (parte 3b, 25/12/2026): fases pela seção da página (a segunda fase com as liguillas do acesso dos "
             "grupos Centro-Norte e Sul-Colchagua, os grupos do rebaixamento e a liguilla final) e a classificação pela D-02: "
             "a liguilla final, as liguillas do acesso (a posição no grupo, depois os pontos), e embaixo os grupos do "
             "rebaixamento; os quatro que foram ao \"final play-off for relegation\" (sem tabela nem jogos na página: Iberia "
             "e Deportes Maipo ficaram, Juventud O'Higgins e Defensor de Casablanca caíram, chile94:847-856) no fim. A "
             "primeira fase só dá os pontos (fica fora dos números)."],
    "1995": ["CHI3-011 (parte 3b, 25/12/2026): fases pela seção da página e classificação pela D-02 (a liguilla final, as "
             "liguillas do acesso, os grupos do rebaixamento e, no fim, a liguilla final do rebaixamento, de onde caíram "
             "Unión Veterana e Deportes Maipo); o jogo do título (Magallanes 3-2 General Velásquez, entre os dois primeiros da "
             "liguilla final) entra como desempate do título (EXTRAS), fora da campanha. A primeira fase só dá os pontos."],
    "1996": ["CHI3-011 (parte 3b, 25/12/2026): fases pela seção da página (as três zonas da primeira fase, as liguillas do "
             "acesso Norte e Sul, os grupos do rebaixamento e a liguilla final) e classificação pela D-02, com os grupos do "
             "rebaixamento abaixo de todos os do acesso (o Curicó Unido, que a RSSSF marca com \"*\" na zona Norte, joga o "
             "\"P.O. Relegation Central\")."],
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


# CHI3-005 (parte 3b, 25/12/2026): as tabelas de 1998 com J, pontos e saldo continuam fora do leitor comum (e da
# conferência), mas a classificação final as lê à parte (importar.SO_PONTOS)
_SO_PONTOS_98 = " (a classificação final lê essas tabelas à parte: importar.SO_PONTOS, CHI3-005)"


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
for _k, _v in list(LINHAS_NAO_LIDAS.items()):
    if _v.startswith("chile98:"):
        LINHAS_NAO_LIDAS[_k] = _v + _SO_PONTOS_98

# parte 3b (25/12/2026): o que mais se soma ao relatório
EXPLICACOES["1996"].append("O Mulchén Unido abandonou na primeira fase (\"+ Quit the tournament\", chile96:1223 e 1227): fica "
                           "no fim da classificação (importar.ORDEM_FIM).")
EXPLICACOES["1997"].append("Rebaixados: Juventud O'Higgins (ficha da es_1997 e \"+ Relegated\" da RSSSF), Arsenal de Recoleta e "
                           "Deportes Rengo (\"+ Relegated\" da RSSSF e \"Descendidos a Cuarta División 1998\" da es_1998). O "
                           "Malleco Unido também tem o \"+\", mas a queda foi anulada (recesso do Quintero Unido, nota da "
                           "es_1998) e ele joga 1998: não marcado. O \"San Bernardo Unido\" das tabelas da RSSSF de 1997 e 1998 "
                           "é o Deportes San Bernardo (es_1996 a es_1998).")
