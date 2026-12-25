"""Correções e explicações da coleta da 1ª divisão da República Dominicana, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha"). {"inverter": True}: mando trocado na
  página (conferir.preparar troca mandante e visitante, placar, pênaltis e autores).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2007: dois-pontos no lugar do ponto e vírgula entre os lados
    ("domrep07a", 106): ("Carlos Minaya 80: Francisco", "Carlos Minaya 80; Francisco", "dois-pontos no lugar do ponto e vírgula"),
    # DOM1-009: chave no lugar do colchete na data (o leitor não reconhecia a data: o jogo ficava sem ela ou com a de cima);
    # transfermarkt: 16/09/2018 e 05/05/2024; Wikipédia es 2024: "5 de mayo"
    ("domrep2018", 317): ("{Sep 16]", "[Sep 16]", "chave no lugar do colchete na data"),
    ("domrep2018", 321): ("{Sep 18]", "[Sep 18]", "chave no lugar do colchete na data"),
    ("domrep2024", 117): ("{May 5]", "[May 5]", "chave no lugar do colchete na data"),
}
# DOM1-008: mando trocado na página da RSSSF; "inverter": troca mandante e visitante (com o placar, os pênaltis e os autores
# dos gols). Provas: o transfermarkt (gesamtspielplan da DOM1/DO1P) inverte os 11; a Wikipédia es da temporada inverte 9
# (com o estádio do mandante); "mesmo mando duas vezes" = a própria página fica com o mesmo mando nos dois turnos da fase.
# (2018-09-26, Universidad O&M 0-1 Atlético San Francisco, na liguilla de turno único: só o transfermarkt inverte; fica o da
# RSSSF até uma 2ª fonte)
_TM_WIKI = "o transfermarkt e a Wikipédia (es) dão o mando ao outro clube"
_TM_REP = "o transfermarkt dá o mando ao outro clube, e a página fica com o mesmo mando nos dois turnos"
_TM_WIKI_REP = _TM_WIKI + ", e a página fica com o mesmo mando nos dois turnos"
CORRIGE: dict[tuple[str, str], dict] = {
    ("2015", "domrep2015:51"): {"inverter": True, "motivo": _TM_WIKI + " (Moca x Bauger no Estadio Bragaña García, casa do Moca)"},
    ("2015", "domrep2015:149"): {"inverter": True, "motivo": _TM_WIKI},
    ("2016", "domrep2016:136"): {"inverter": True, "motivo": _TM_WIKI_REP},
    ("2016", "domrep2016:154"): {"inverter": True, "motivo": _TM_WIKI_REP},
    ("2018", "domrep2018:56"): {"inverter": True, "motivo": _TM_REP},
    ("2018", "domrep2018:117"): {"inverter": True, "motivo": _TM_REP},
    ("2023", "domrep2023:69"): {"inverter": True, "motivo": _TM_WIKI_REP},
    ("2023", "domrep2023:262"): {"inverter": True, "motivo": _TM_WIKI_REP},
    ("2023", "domrep2023:268"): {"inverter": True, "motivo": _TM_WIKI},
    ("2023", "domrep2023:301"): {"inverter": True, "motivo": _TM_WIKI},
    ("2024", "domrep2024:40"): {"inverter": True, "motivo": _TM_WIKI_REP},
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2005", "domrep06:44"): "tabela da Zona Norte depois da 2ª rodada",
    ("2005", "domrep06:53"): "tabela da Zona Sur depois da 2ª rodada",
}
_BT = ("vitória sem placar (\"bt\", \"beat\"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)")
EXPLICACOES: dict[str, list[str]] = {
    # DOM1-012: a lista e a contagem de 13 títulos do Moca batem (Wikipédia es, "Moca FC"); a Wikipédia en dá 1975 e 1984
    # como "Unknown"
    "1975": ["campeão Moca FC pela lista da RSSSF; a mesma página da RSSSF também diz que o Moca foi 3º em 1975 (\"Moca, "
             "who finished 4th in 1972, 2nd in 1973 and 3rd in 1975\"); a Wikipédia es (Moca FC) conta o título de 1975 nos "
             "13 do clube, e a en dá 1975 como \"Unknown\""],
    "1984": ["campeão Moca FC pela lista da RSSSF e pela Wikipédia es (Moca FC, 13 títulos); a Wikipédia en dá 1984 como "
             "\"Unknown\""],
    "2001/02": ["vice Moca FC só pela Wikipédia es (Primera División de República Dominicana, tabela de campeões da Liga "
                "Mayor: \"2001-02 | Baninter Jarabacoa FC | Moca FC\"); a RSSSF não dá o vice (DOM1-010)"],
    "2004/05": ["vice Moca FC só pela Wikipédia es (Primera División de República Dominicana, tabela de campeões da Liga "
                "Mayor: \"2004-05 | Deportivo Pantoja | Moca FC\"); a RSSSF não dá o vice (DOM1-010)"],
    "1994":["campeão e vice pela lista da RSSSF (\"Bancredicard bt Baninter\": a final, sem placar)"],
    "2005": ["Campeonato Nacional (XXXVI Torneo Nacional): sem Liga Mayor em 2005, a competição mais alta do ano (nota da "
             "lista da RSSSF); 1ª fase por zonas (Norte e Sur), quartas, semifinais, 3º lugar e final",
             "a página não tem todos os jogos da Zona Sur (\"Sporting and Bayaguana apparently have various matches in "
             "hand\") e as tabelas finais só têm os pontos: as tabelas depois da 2ª rodada ficam fora da conferência",
             f"semifinais Jarabacoa bt Sporting e Bayaguana bt La Romana: {_BT}; a página dá só o intervalo "
             "(\"Semifinals [Dec 10,11]\"): os dois ficam sem data, com \"data entre ...\" na observação (RC5-156)",
             "Domingo Savio x Salcedo \"drw\" (5ª rodada, 02/10): empate sem placar conhecido"],
    "2006": ["Campeonato Nacional (XXXVII Torneo Nacional): sem Liga Mayor em 2006, a competição mais alta do ano; a página "
             "tem só três rodadas e algumas datas da 1ª fase (por zona, sem tabelas) e o mata-mata; a classificação é o "
             "campeão (La Vega) e o vice da final (San Cristóbal)",
             "\"Under-17\" (Zona Este) é a seleção sub-17 da República Dominicana",
             "equipes das províncias (D-84, DOM1-007): nenhuma se liga a clube; San Cristóbal, La Romana, Puerto Plata, "
             "Bayaguana, Salcedo e Castillo, que têm o nome de um clube de outro ano, ficam em cadastros \"(seleção "
             "provincial)\"",
             "campeão: a RSSSF (lista e página) dá \"La Vega\", a Wikipédia es \"La Vega (selección provincial)\"; a Wikipédia en "
             "dá o título ao Domingo Savio (La Vega): fica o da RSSSF"],
    "2007": ["Moca x Jarabacoa \"drw\" (21/06): entra como empate sem placar conhecido (o leitor comum, revisão de 24/12), e "
             "a tabela publicada, que conta o jogo, fecha com os jogos",
             f"Casa España bt Dep. Pantoja e Barcelona bt Jarabacoa: {_BT}",
             "campeão Barcelona FC, vice Deportivo Pantoja (\"Runners-Up\" da página e a tabela)"],
    "2010": ["\"remaining matches not played due to irrelevance\": os jogos que faltavam não foram jogados (n/p)"],
    "2019": ["Apertura e Clausura são fases da edição; a Gran Final entre os campeões dos dois (Atlético Pantoja x Cibao FC) "
             "decide o título; a Tabla Anual fica fora do trecho",
             "classificação pela D-02 (DOM1-002): campeão, vice, o finalista do Clausura (Atlético San Cristóbal), os "
             "semifinalistas do Apertura e do Clausura (pelos pontos de todos os jogos) e os que não passaram da fase de liga",
             "Moca FC com 1 ponto a menos (DOM1-003): a tabela do Clausura dá \"13 [-1]\" e \"NB: Moca 1 point deducted for "
             "incidents at semifinal Apertura\" (a Tabla Anual também: 29 [-1]); a punição vai para a classificação final"],
    "2025/26": ["Atlético San Cristóbal excluído pela FIFA (manipulação de resultados) no meio da temporada: os jogos que "
                "faltavam foram dados aos adversários (3-0); rebaixado à LDF Expansión (DOM1-004)"],
}
# DOM1-004: a página de 2025/26 não marca o rebaixamento (só a exclusão)
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {
    "2025/26": ("Atlético San Cristóbal",
                "excluído pela FIFA (manipulação de resultados) e rebaixado à LDF Expansión (RSSSF domrep2025: \"excluded by "
                "FIFA for match fixing\"; domrep2027: \"Atlético San Cristóbal expelled\"; Wikipédia en, Liga Dominicana de "
                "Fútbol: \"relegated to the LDF Expansión during the 2025-26 season\")"),
}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
