"""Correções e explicações da coleta da 1ª divisão boliviana, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}

_20_AGOSTO = ("o 20 de Agosto (Beni) é o único dos 16 clubes que falta na rodada; \"2 de Agosto\" e \"10 de Agosto\" não "
              "existem no campeonato de 1977")
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # BOL1-012: "Adbiel" é erro de digitação da página (nos outros gols dos mesmos jogadores, "Abdiel")
    ("bol2024", 570): ("Adbiel Armando Ayarza", "Abdiel Armando Ayarza", "erro de digitação (Abdiel nos outros 3 gols dele)"),
    ("bol2025", 372): ("Adbiel Arroyo", "Abdiel Arroyo", "erro de digitação (Abdiel no outro gol dele)"),
    ("bol77", 72): ("2 de Agosto ", "20 de Agosto", _20_AGOSTO),
    ("bol77", 84): ("10 de Agosto", "20 de Agosto", _20_AGOSTO),
    ("bol2024", 325): ("Final", "Apertura Final", "a final do Apertura 2024 (o título do ano veio do Clausura): o título "
                                                  "\"Final\" sozinho é lido como a final do ano"),
}

CORRIGE: dict[tuple[str, str], dict] = {
    ('1983', 'wiki-es_1983:241'): {'fase': 'Desempate do 2º lugar', 'motivo': '"Partido de desempate por el Segundo Lugar" da 1ª fase, não do título (BOL1-003, BOL1-004)'},
    ('1983', 'wiki-es_1983:475'): {'fase': 'Desempate do rebaixamento', 'motivo': '"Sistema de Descenso - Partido de desempate": o Independiente caiu (BOL1-003, BOL1-004)'},
    ('1987', 'wiki-es_1987:324'): {'fase': 'Final', 'motivo': 'a final do título (Bolívar x Oriente), não uma fase de liga (BOL1-003, BOL1-004)'},
    ('1987', 'wiki-es_1987:337'): {'fase': 'Final', 'motivo': 'a final do título (Bolívar x Oriente), não uma fase de liga (BOL1-003, BOL1-004)'},
    ('1987', 'wiki-es_1987:351'): {'fase': 'Final', 'motivo': 'a final do título (Bolívar x Oriente), não uma fase de liga (BOL1-003, BOL1-004)'},
    ('1989', 'wiki-es_1989:410'): {'fase': 'Final', 'motivo': 'o jogo do título (The Strongest 1-0 Oriente, 04/03/1990) (BOL1-003, BOL1-004)'},
    ('1989', 'wiki-es_1989:368'): {'fase': 'Semifinal', 'motivo': 'Oriente x Bolívar: classificou o finalista, não decidiu o título (BOL1-003, BOL1-004)'},
    ('1989', 'wiki-es_1989:381'): {'fase': 'Semifinal', 'motivo': 'Oriente x Bolívar: classificou o finalista, não decidiu o título (BOL1-003, BOL1-004)'},
    ('1989', 'wiki-es_1989:394'): {'fase': 'Semifinal', 'motivo': 'Oriente x Bolívar: classificou o finalista, não decidiu o título (BOL1-003, BOL1-004)'},
    ('1991', 'wiki-es_1991:962'): {'fase': 'Final do Apertura', 'motivo': 'final do Apertura (Bolívar x San José, set/1991), não a do título (BOL1-003, BOL1-004)'},
    ('1991', 'wiki-es_1991:975'): {'fase': 'Final do Apertura', 'motivo': 'final do Apertura (Bolívar x San José, set/1991), não a do título (BOL1-003, BOL1-004)'},
    ('1991', 'wiki-es_1991:988'): {'fase': 'Final do Apertura', 'motivo': 'final do Apertura (Bolívar x San José, set/1991), não a do título (BOL1-003, BOL1-004)'},
    ('1992', 'bol92:98'): {'fase': 'Final do Octogonal', 'motivo': '"Final" do octogonal (Bolívar x Wilstermann); a do título é a "Second Round Final" (BOL1-003, BOL1-004)'},
    ('1995', 'bol95:271'): {'fase': 'Final do Apertura', 'motivo': '"Apertura Final" (Guabirá x San José), não a do título (BOL1-003, BOL1-004)'},
    ('1995', 'bol95:276'): {'fase': 'Final do Apertura', 'motivo': '"Apertura Final" (Guabirá x San José), não a do título (BOL1-003, BOL1-004)'},
    ('1995', 'bol95:281'): {'fase': 'Final do Apertura', 'motivo': '"Apertura Final" (Guabirá x San José), não a do título (BOL1-003, BOL1-004)'},
    # RC5-407 (29/12/2026): "Mariscal Braun  awd  Blooming" sem placar, com a nota "the referee ... awarded Mariscal Braun a
    # walkover": tem vencedor e não tem placar oficial, então é W.O. ("wo") do Mariscal Braun, não "awd" (que sem gols é a
    # derrota para os dois)
    ("2002", "bol02:732"): {"esp": "wo_m", "motivo": "W.O. dado ao Mariscal Braun pelo árbitro (o Blooming mandou o time "
                                                     "juvenil sem documentos); com vencedor é \"wo\" (RC5-407)"},
    ("2003 Apertura", "bol03:230"): {"descartar": True, "motivo": "jogo interrompido por temporal no intervalo (1-2) e completado "
                                                                  "depois (linha 233, \"[remaining 45']\", 2-3): fica a segunda"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_VICE = "a lista de campeões da RSSSF dá o vice {r} e a da Wikipédia em inglês, o {w}; fica o da RSSSF (fonte de base{x})"
EXPLICACOES: dict[str, list[str]] = {
    "1961": [_VICE.format(r="Aurora", w="The Strongest", x="")],
    "1963": [_VICE.format(r="Deportivo Municipal", w="Jorge Wilstermann", x="; a Wikipédia em espanhol também dá o "
                          "Wilstermann: 2 fontes contra 1, mantido até uma 3ª fonte (D-55 b, 04/12/2026)")],
    "1964": [_VICE.format(r="Aurora", w="Deportivo Municipal", x="")],
    "1968": ["vice Litoral de Cochabamba (D-55 a, 04/12/2026): o Guabirá, empatado em pontos, se recusou a jogar o "
             "desempate e em 17/01/1969 a FBF decretou o Litoral subcampeão (Wikipédia em espanhol, 'El subcampeonato'); a "
             "lista e a tabela da RSSSF põem o Guabirá em 2º"],
    "1950": ["os jogos vêm da Wikipédia em espanhol e a tabela é da RSSSF: os gols de quatro clubes diferem em um ou dois"],
    "1953": ["os jogos vêm da Wikipédia em espanhol e a tabela é da RSSSF: os gols do Ferroviario diferem (a Wikipédia tem "
             "um placar diferente num jogo dele)"],
}


# BOL1-013 (23/12/2026): os 60 jogos ligados à ESPN com placar diferente do da RSSSF. Em todos, a tabela publicada da fase
# fecha para os dois clubes com o placar da RSSSF e não fecha com o da ESPN; de 2007 a 2011/12, a Wikipédia em espanhol
# (páginas "Primera División de Bolivia <ano>") também dá o placar da RSSSF em todos.
def _espn(jogos: str, es: str) -> str:
    return (f"placar da RSSSF x ESPN (BOL1-013, conferido 23/12/2026): {jogos}. Fica a RSSSF: a tabela publicada da fase "
            f"fecha para os dois clubes com o placar da RSSSF e não fecha com o da ESPN; {es}")


_ES = "a Wikipédia em espanhol ({}) também dá o placar da RSSSF"
_SEM_ES = "a Wikipédia em espanhol não tem página da temporada com os jogos"
_NAO_ES = "Wikipédia em espanhol não consultada (a tabela basta)"
EXPLICACOES.update({
    "2006 Apertura": [_espn("Blooming 4-0 Destroyers (12/03/2006; ESPN 3-0); La Paz FC 2-1 Blooming (17/05/2006; ESPN 1-1)",
                            _SEM_ES)],
    "2007 Clausura": [_espn("Real Mamoré 3-2 San José (28/10/2007; ESPN 3-1)", _ES.format("Primera División de Bolivia 2007"))],
    "2008 Apertura": [_espn("Real Potosí 1-2 La Paz FC (09/03/2008; ESPN 1-3); San José 2-1 Universitario de Sucre (29/03/2008; "
                            "ESPN 1-1); Real Potosí 2-2 Aurora (01/05/2008; ESPN 0-0); San José 2-1 Oriente Petrolero (10/05/2008; "
                            "ESPN 0-1); Jorge Wilstermann 2-2 La Paz FC (10/05/2008; ESPN 0-0)",
                            _ES.format("Primera División de Bolivia 2008"))],
    "2009 Apertura": [_espn("Blooming 3-5 La Paz FC (15/02/2009; ESPN 2-5); Aurora 4-1 San José (08/03/2009; ESPN 3-1)",
                            _ES.format("Primera División de Bolivia 2009") + "; a página \"Torneo Apertura 2009 (Bolivia)\" da "
                            "mesma Wikipédia dá os placares da ESPN; a tabela dessa página é parcial (Aurora com 20 jogos, "
                            "La Paz FC 10-4-8) e não decide: o Blooming (23-32) fecha com o 2-5, o San José (53-35) com o 4-1")],
    "2010 Apertura": [_espn("The Strongest 2-1 Aurora (07/03/2010; ESPN 3-1); Real Mamoré 1-2 Oriente Petrolero (07/03/2010; "
                            "ESPN 1-3); Oriente Petrolero 3-1 Jorge Wilstermann (31/03/2010; ESPN 3-0); Guabirá 1-2 Real Mamoré "
                            "(25/04/2010; ESPN 1-3); Universitario de Sucre 4-1 Guabirá (02/05/2010; ESPN 3-1)",
                            _ES.format("Primera División de Bolivia 2010"))],
    "2010 Clausura": [_espn("Aurora 2-1 Universitario de Sucre (12/09/2010; ESPN 2-0); San José 2-1 Universitario de Sucre "
                            "(03/10/2010; ESPN 0-0); Aurora 2-1 The Strongest (03/10/2010; ESPN 1-1); Real Potosí 1-3 San José "
                            "(03/11/2010; ESPN 2-3); The Strongest 1-0 Guabirá (14/11/2010; ESPN 2-0); Real Potosí 2-3 The "
                            "Strongest (21/11/2010; ESPN 1-3)", _ES.format("Primera División de Bolivia 2010"))],
    "2011/12 Adecuación": [_espn("San José 2-1 Universitario de Sucre (23/01/2011; ESPN 2-0); Real Mamoré 1-2 Real Potosí "
                                 "(30/01/2011; ESPN 0-2); Aurora 3-1 Nacional Potosí (06/02/2011; ESPN 2-1); Real Mamoré 1-1 "
                                 "Aurora (24/02/2011; ESPN 0-0); The Strongest 1-0 Nacional Potosí (09/04/2011; ESPN 0-0); "
                                 "Blooming 4-1 Universitario de Sucre (10/04/2011; ESPN 0-0); Oriente Petrolero 2-0 Aurora "
                                 "(08/05/2011; ESPN 1-0); Aurora 3-0 Real Mamoré (12/05/2011; ESPN 2-0); Oriente Petrolero 3-1 "
                                 "Real Mamoré (29/05/2011; ESPN 4-1); San José 5-0 Guabirá (29/05/2011; ESPN 4-0)",
                                 _ES.format("Primera División de Bolivia 2011-12"))],
    "2011/12 Apertura": [_espn("Real Mamoré 1-4 Oriente Petrolero (28/08/2011; ESPN 0-4); Bolívar 3-1 The Strongest "
                               "(29/10/2011; ESPN 5-1)", _ES.format("Primera División de Bolivia 2011-12"))],
    "2011/12 Clausura": [_espn("Nacional Potosí 1-0 The Strongest (29/01/2012; ESPN 2-0); San José 1-0 Real Potosí (05/02/2012; "
                               "ESPN 2-0); San José 3-0 Real Mamoré (08/03/2012; ESPN 3-1); San José 2-2 Oriente Petrolero "
                               "(18/03/2012; ESPN 0-0); Oriente Petrolero 4-0 La Paz FC (11/04/2012; ESPN 3-0); La Paz FC 1-3 The "
                               "Strongest (15/04/2012; ESPN 1-4); Universitario de Sucre 3-0 Bolívar (10/05/2012; ESPN 1-0); "
                               "Guabirá 0-2 Universitario de Sucre (13/05/2012; ESPN 0-1)",
                               _ES.format("Primera División de Bolivia 2011-12"))],
    "2013/14 Apertura": [_espn("Real Potosí 4-1 Aurora (24/11/2013; ESPN 3-1)", _NAO_ES)],
    "2013/14 Clausura": [_espn("Oriente Petrolero 0-1 Universitario de Sucre (31/01/2014; ESPN 0-0); The Strongest 1-0 Nacional "
                               "Potosí (22/01/2014; ESPN 0-0); The Strongest 1-1 Sport Boys Warnes (04/04/2014; ESPN 0-0)", _NAO_ES)],
    "2014/15 Apertura": [_espn("San José 1-0 Nacional Potosí (17/09/2014; ESPN 0-0); Universitario de Pando 1-2 San José "
                               "(21/09/2014; ESPN 0-0); Sport Boys Warnes 5-0 Bolívar (21/09/2014; ESPN 0-0); Real Potosí 1-0 Jorge "
                               "Wilstermann (21/09/2014; ESPN 0-0)", _NAO_ES)],
    "2014/15 Clausura": [_espn("The Strongest 1-0 San José (13/02/2015; ESPN 0-1); Jorge Wilstermann 2-0 Real Potosí (04/04/2015; "
                               "ESPN 0-0); Bolívar 3-0 Universitario de Sucre (11/04/2015; ESPN 2-0)", _NAO_ES)],
    "2015/16 Clausura": [_espn("Universitario de Sucre 2-1 Oriente Petrolero (10/04/2016; ESPN 2-0); The Strongest 2-1 Nacional "
                               "Potosí (28/04/2016; ESPN 2-2)", _NAO_ES)],
    "2016/17 Clausura": [_espn("Jorge Wilstermann 1-0 San José (27/08/2017; ESPN 0-0); Universitario de Sucre 2-0 Sport Boys "
                               "Warnes (11/11/2017; ESPN 0-0)", _NAO_ES)],
    "2018 Clausura": [_espn("The Strongest 4-2 San José (22/07/2018; ESPN 3-3)", _NAO_ES)],
    "2022 Clausura": [_espn("Real Tomayapo 0-3 Always Ready (05/10/2022; ESPN 0-0)", _NAO_ES),
                      "Abandonado e sem campeão: sem vice (D-31; RC5-406, 29/12/2026). O Always Ready, 2º da tabela, ficava "
                      "marcado como vice na classificação final; a marca saiu (a edição já não tinha vice)."],
    "2023": [_espn("Bolívar 3-1 Royal Pari (11/02/2023; ESPN 3-0)", _NAO_ES)],
    "2024": [_espn("Universitario de Vinto 2-1 Always Ready (06/04/2024; ESPN 1-1)", _NAO_ES)],
})


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS: dict[str, str] = {
    "1. J.Wilstermann Cochabamba    24 14  5  6  47-23  33":
        "?: V+E+D (14+5+6 = 25) diferente de J (24) na própria página (erro de digitação da RSSSF, sem como "
        "saber qual número está errado): a linha fica fora da tabela",
    "4. Jorge Wilstermann Cochabamba6  0 2 4 3-8  2":
        "?: V+E+D (2+4+3 = 9) diferente de J (0) na própria página (erro de digitação da RSSSF, sem como "
        "saber qual número está errado): a linha fica fora da tabela",
}
