"""Correções e explicações da coleta do 3º nível uruguaio (uru-3), edição a edição (entram no relatório).

- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- EXTRAS: jogos que a página traz em texto corrido (à mão, com a fonte).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2009/10: o Basáñez foi desclassificado (todos os resultados anulados); a linha de baixo da tabela é o retrospecto dele
    # na hora da desclassificação, não um clube
    ("uru2010", 1451): ("record at disqualification:", "", "retrospecto do Basáñez desclassificado (não é linha da tabela)"),
    ("uru2010", 1669): ("record at disqualification:", "", "retrospecto do Basáñez desclassificado (não é linha da tabela)"),
    # (URU3-014, parte 3b) 2024, Los Halcones 1-2 Durazno: ";:" antes do 1º autor do Durazno (o nome saía ": Joaquín...")
    ("uru2024", 2141): (";: Joaquín", "; Joaquín", "erro de digitação da página: ';:' entre os autores dos dois clubes"),
    # (URU3-007, parte 3b) a Final Promoción de 2024 ficava sem data: "[Dec 30. Paladino (Montevideo)]", ponto no lugar da vírgula
    ("uru2024", 2423): ("[Dec 30. Paladino", "[Dec 30, Paladino", "erro de digitação da página: ponto no lugar da vírgula da data"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # URU3-019 (parte 3b, 25/12/2026): Huracán x Boston River de 11/10/2006 é um jogo só: abandonado aos 50' com 0-2 e, em
    # 01/11, "remaining 40' not played due to irrelevance; result stood" (uru3-06, linhas 65-68). Fica a linha do jogo, com o
    # placar que valeu; a linha de 01/11 (a decisão) sai
    ("2006", "uru3-06:65"): {"esp": "", "gm": 0, "gv": 2,
                             "nota": "abandonado aos 50 min com 0-2; os 40 min restantes não foram jogados (sem importância "
                                     "para a classificação) e o resultado ficou (RSSSF uru3-06, linhas 65 a 68)",
                             "motivo": "abandonado aos 50' com 0-2; o resultado ficou (uru3-06:68): um jogo só (URU3-019)"},
    ("2006", "uru3-06:68"): {"descartar": True, "motivo": "a mesma partida da linha 65 (o 'result stood' de 01/11): sai (URU3-019)"},
    # URU3-001 (parte 3b): os 3 jogos da Promotion Final de 1999 voltaram; o leitor junta aos autores as escalações e os
    # cartões vermelhos das linhas de baixo (uru3-99, linhas 276-286, 291 e 296-305): ficam só os autores da página
    ("1999", "uru3-99:275"): {"autores": "", "motivo": "0-0; o texto entre colchetes é a escalação, não autores (uru3-99:276)"},
    ("1999", "uru3-99:289"): {"autores": "20': Javier Méndez; 64': Jorge Grive",
                              "motivo": "autores da linha 290; a linha 291 é a dos cartões vermelhos"},
    ("1999", "uru3-99:294"): {"autores": "41': Eduardo Rodríguez", "motivo": "autor da linha 295; as linhas 296-305 são escalações"},
}
# URU3-013 (D-75, parte 3b): a lista "Topscorers" da página da RSSSF, quando é a da temporada inteira (o topo dela, como a
# página escreve): (jogador, clube, gols, onde). Vale com a coluna "Goleador" da Wikipédia em espanhol, que confere o nome.
# Ficam de fora as listas parciais (2006: só o Apertura; 2008/09: uma por torneio) e as que divergem da es (2002)
TOPS_RSSSF: dict[str, list[tuple[str, str, int, str]]] = {
    "1998": [("Andrés Bazzano", "CA Platense", 11, "uru98, linha 1262")],
    "2003": [("Daniel Martínez", "La Luz", 11, "uru3-03, linha 170")],
    "2004": [("Claudio Acosta", "Boston River", 10, "uru3-04, linha 236; inclui o playoff")],
    "2007": [("Martín Álvarez Camargo", "Parque del Plata", 10, "uru3-08, linha 199; lista de 03/12, depois do último jogo")],
}
# Regra da revisão de 25/12/2026: nada que mude campeão, vice ou títulos entra sem o ok do Guilherme. Edição com o conserto
# feito no código e o vice que espera o ok: temporada -> vice de antes (None: sem classificação). Vazio desde 26/12/2026: o
# Guilherme deu o ok às 7 da parte 3b (1994 Juventud de Las Piedras, 1999 Uruguay Montevideo, 2010/11 e 2020 Colón, 2011/12
# Canadian, 2023 Cooper, 2025 Huracán de Paso de la Arena). O mecanismo fica para a próxima pergunta.
ESPERA_OK: dict[str, str | None] = {}
# URU3-005, decisão do Guilherme de 25/12/2026: 2026 sem vice até sair a última rodada do Torneo Final (e o Segundo Ascenso)
SEM_VICE: dict[str, str] = {
    "2026": "vice em aberto (decisão do Guilherme de 25/12/2026): falta a última rodada do Torneo Final e o Segundo Ascenso "
            "(Deutscher FK, vencedor do Torneo Inicial, x o 2º do Torneo Final); hoje o 2º do Torneo Final é o Deportivo "
            "Colonia, com 34 pontos em 17 jogos (RSSSF uru2026), e a Wikipédia em espanhol já dá o Bella Italia (32 pontos em "
            "16 jogos) como promovido",
}
TABELAS_FORA: dict[tuple[str, str], str] = {
    # 2021: a Segunda Fase começa com os pontos e os gols da Primera Fase (os do Grupo A multiplicados por 10/9): a tabela
    # "at start" e a final dela somam as duas fases, com pontos ajustados, e não fecham com os jogos de uma fase só
    ("2021", "uru2021:1696"): "tabela de início da Segunda Fase (pontos e gols trazidos da Primera Fase, sem jogos)",
    ("2021", "uru2021:1785"): "tabela final da Segunda Fase com os pontos e os gols trazidos da Primera Fase (ajustados)",
}
EXPLICACOES: dict[str, list[str]] = {
    "1996": ["A página da RSSSF começa na 3ª rodada da 1ª fase: faltam as rodadas 1 e 2 (por isso a tabela da 1ª fase tem 1 "
             "ou 2 jogos a mais por clube)."],
    "2020": ["Platense: a página diz \"3 points deducted\" (uru2020, linha 1669), mas a tabela do Grupo A dá 2 pontos com 0 "
             "vitórias e 2 empates (0 x 3 + 2): a punição não aparece nos números, e fica de fora (URU3-011; a regra comum só "
             "aceita a punição que fecha com a tabela)."],
    "2021": ["Segunda Fase em turno único com os pontos e os gols trazidos da Primera Fase (os do Grupo A multiplicados por "
             "10/9): as tabelas dela somam as duas fases e ficam fora da conferência."],
    "2026": ["Torneo Inicial (três séries e mata-mata) e Torneo Final (turno único entre os 6 primeiros de cada série): a "
             "última rodada do Torneo Final e o Segundo Ascenso ainda sem resultado na página (D-30); os Repechajes foram "
             "cancelados."],
}
