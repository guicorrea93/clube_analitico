"""Correções e explicações da coleta da 1ª divisão de Barbados, edição a edição (entram no relatório).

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
    # 2007: a linha de uma nota ("Tudor Bridge fielded a suspended player in a 1-1 draw with") era lida como jogo
    ("barb07", 314): ("in a 1-1 draw with", "in a 1 to 1 draw with", "nota lida como jogo"),
    # 2000 ("Postponed matches [May]") e 2004 ("Inferred Results [dates and home/away unknown; ...]"): os jogos sem data herdavam
    # a data de cima (o título do bloco não é lido como data)
    ("barb00", 105): ("Postponed matches [May]", "[date unknown]", "jogos sem data (maio de 2000)"),
    ("barb04", 105): ("Inferred Results [dates and home/away unknown; between Apr 10 and May 2]", "[date unknown]",
                      "jogos sem data nem mando (entre 10/04 e 02/05/2004)"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1964": ["só a ordem e os pontos da tabela da página (\"reportedly\")"],
    "1998": ["a página só conta as duas fases (sem os jogos) e dá o topo da 2ª fase"],
    "2001": ["a seleção sub-21 do país jogou a 1ª divisão (\"Under 21\"; em 2002 \"Barbados U-21\")"],
    "2000": ["os jogos adiados para maio (\"Postponed matches [May]\") ficam sem data"],
    "2004": ["os \"Inferred Results\" (entre 10/04 e 02/05/2004) ficam sem data e com o mando da página, que não é certo",
             "dois jogos com o adversário em dúvida na página (\"Ellerton (or Eden Stars?)\", \"Eden Stars (or Ellerton?)\"): "
             "fica o nome que a página dá primeiro"],
    "2019": ["Weymouth Wales x Empire de 07/05/2019 (1-1) é um jogo a mais na página: a tabela da zona não o conta e diverge "
             "dos dois em um empate"],
    "2020": ["campeonato abandonado (pandemia de covid-19), sem campeão; a classificação é a tabela da parada"],
}
REBAIXADOS_OUTRAS_FONTES: dict[str, tuple[str, str]] = {}
# rebaixamento que a página marca na tabela e depois desfaz: temporada -> (nome, motivo)
NAO_REBAIXADOS: dict[str, tuple[str, str]] = {}
