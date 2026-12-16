"""Correções e explicações da coleta da 1ª divisão da República Dominicana, edição a edição (entram no relatório).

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
    # 2007: dois-pontos no lugar do ponto e vírgula entre os lados
    ("domrep07a", 106): ("Carlos Minaya 80: Francisco", "Carlos Minaya 80; Francisco", "dois-pontos no lugar do ponto e vírgula"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2005", "domrep06:44"): "tabela da Zona Norte depois da 2ª rodada",
    ("2005", "domrep06:53"): "tabela da Zona Sur depois da 2ª rodada",
}
_BT = ("vitória sem placar (\"bt\", \"beat\"): entra como vitória do primeiro clube, sem placar conhecido (como no sur-1)")
EXPLICACOES: dict[str, list[str]] = {
    "1994": ["campeão e vice pela lista da RSSSF (\"Bancredicard bt Baninter\": a final, sem placar)"],
    "2005": ["Campeonato Nacional (XXXVI Torneo Nacional): sem Liga Mayor em 2005, a competição mais alta do ano (nota da "
             "lista da RSSSF); 1ª fase por zonas (Norte e Sur), quartas, semifinais, 3º lugar e final",
             "a página não tem todos os jogos da Zona Sur (\"Sporting and Bayaguana apparently have various matches in "
             "hand\") e as tabelas finais só têm os pontos: as tabelas depois da 2ª rodada ficam fora da conferência",
             f"semifinais Jarabacoa bt Sporting e Bayaguana bt La Romana: {_BT}"],
    "2006": ["Campeonato Nacional (XXXVII Torneo Nacional): sem Liga Mayor em 2006, a competição mais alta do ano; a página "
             "tem só três rodadas e algumas datas da 1ª fase (por zona, sem tabelas) e o mata-mata; a classificação é o "
             "campeão (La Vega) e o vice da final (San Cristóbal)",
             "\"Under-17\" (Zona Este) é a seleção sub-17 da República Dominicana"],
    "2007": ["Moca x Jarabacoa \"drw\" (empate sem placar): fica de fora (os empates sem placar não entram), e a tabela "
             "publicada, que conta o jogo, diverge do Moca FC e do Jarabacoa FC em um empate",
             f"Casa España bt Dep. Pantoja e Barcelona bt Jarabacoa: {_BT}",
             "campeão Barcelona FC, vice Deportivo Pantoja (\"Runners-Up\" da página e a tabela)"],
    "2010": ["\"remaining matches not played due to irrelevance\": os jogos que faltavam não foram jogados (n/p)"],
    "2019": ["Apertura e Clausura são fases da edição; a Gran Final entre os campeões dos dois (Atlético Pantoja x Cibao FC) "
             "decide o título; a Tabla Anual fica fora do trecho"],
    "2025/26": ["Atlético San Cristóbal excluído pela FIFA (manipulação de resultados) no meio da temporada: os jogos que "
                "faltavam foram dados aos adversários (3-0)"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
