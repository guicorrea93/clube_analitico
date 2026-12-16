"""Correções e explicações da coleta da 1ª divisão de Antígua e Barbuda, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
- REBAIXADOS_OUTRAS_FONTES: rebaixado que a página não marca: temporada -> (nome, fonte).
- NAO_REBAIXADOS: rebaixamento que a página marca e depois desfaz: temporada -> (nome, motivo).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2004/05: a 2ª linha dos autores do Villa x English Harbour, com o placar parcial ("Arnold James 4-3 (pen), Everton
    # Gonsalves 5-3;"), era lida como jogo
    ("antig05", 72): ("Arnold James 4-3 (pen), Everton Gonsalves 5-3;", "Arnold James (pen), Everton Gonsalves;",
                      "linha de autores lida como jogo"),
    # 2004/05: o jogo de abertura ("Opening Match (from Round 5)") é o Empire x Hoppers da 5ª rodada, que a página repete lá
    ("antig05", 31): ("Empire          0-3 Hoppers", "(Empire v Hoppers: the Round 5 match, listed there)", "jogo repetido"),
    # 1998/99: dois jogos sem data depois dos de 24/10 (Bassa x Sap, Parham x Liberta) herdavam a data de cima (a linha é vazia)
    ("antig99", 33): ("", "[date unknown]", "jogos sem data"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("1998/99", "antig99:40"): "tabela de 20/11/1998, com 6 das 18 rodadas: não é a classificação (a página dá o campeão, o "
                               "vice, os rebaixados e os promovidos)",
}
EXPLICACOES: dict[str, list[str]] = {
    "1974/75": ["só a tabela final da página (antig74), com os nomes dos patrocinadores (Instrade Empire, National Supastars, "
                "Seejay Hoppers...); 2 pontos por vitória"],
    "1997/98": ["a página começa na 11ª rodada: só parte dos jogos; a classificação é a tabela final da página, que só tem "
                "os números de parte dos clubes (o English Harbour, 2º, só com os pontos)"],
    "1998/99": ["\"Partial Results\": só parte dos jogos e uma tabela de 20/11 (6 das 18 rodadas, fora da classificação); "
                "campeão Empire e vice Parham (\"Runners-up\" da página); rebaixados Attackers e Glanvilles"],
    "2000/01": ["a página tem 104 dos 132 jogos (a tabela final, de 22 jogos por clube, é a classificação)"],
    "2001/02": ["a página tem 90 dos 132 jogos (a tabela final, de 22 jogos por clube, é a classificação)"],
    "1999/00": ["1ª fase em dois grupos de cinco, com jogos entre os grupos (\"inter-group\"); a página dá algumas rodadas sem "
                "os gols (\"[*i] w/o goals rd i\": vitórias \"bt\"/\"lt\" e empates \"drw\"): os empates sem placar ficam de "
                "fora, e as tabelas dos grupos, que os contam, divergem (Empire, Jennings United, English Harbour e Parham)",
                "2ª fase (\"Second Stage\") entre os quatro primeiros e três finais (a 1ª abandonada duas vezes, por falta de "
                "luz; o 3-0 dado ao English Harbour foi revogado), com o Empire campeão"],
    "2002/03": ["Freemansville x English Harbour e Bassa x Villa Lions \"drw\" (empates sem placar): ficam de fora, e a "
                "tabela, que os conta, diverge dos quatro clubes em um empate"],
    "2004/05": ["o jogo de abertura (Empire 0-3 Hoppers) é o da 5ª rodada, que a página repete: entra uma vez",
                "Villa Lions e SAP divergem da tabela em um gol (a página não diz qual placar está errado)"],
    "2005/06": ["a tabela diverge dos jogos nos gols de Empire, Parham, Villa Lions e Hoppers (\"missing goals Dec 30\" e "
                "placares da página que não fecham com a tabela)"],
    "2011/12": ["só a tabela final da página (antig2012), sem os jogos"],
    "2019/20": ["abandonado em 2020 (pandemia de covid-19) com 16 rodadas jogadas, sem campeão; a classificação é a \"Table at "
                "abandonment\""],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
