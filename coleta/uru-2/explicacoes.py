"""Correções e explicações da coleta da 2ª divisão uruguaia (uru-2), edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}
CORRIGE: dict[tuple[str, str], dict] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_GOL = "diferença de 1 gol num jogo entre os dois clubes: placar da página x tabela da página (a RSSSF não diz qual vale)"
EXPLICACOES: dict[str, list[str]] = {
    "1953": ["Vice Progreso, 2º do triangular de desempate (Miramar 3, Progreso 2, Sud América 1; os três empataram com 18 na "
             "fase de pontos), pela RSSSF; a Wikipédia em espanhol (temporada e lista \"Títulos de Liga por año\") dá o Sud "
             "América em 2º. Até a revisão de 03/12 o vice era o Sud América, sem o desempate (RC5-035, 11/12/2026)."],
    "1943": [f"Progreso e Fénix: {_GOL}."],
    "1945": ["A página da RSSSF traz 55 dos 56 jogos (falta um do Progreso; o Bella Vista e o San Carlos também ficam com um "
             "a menos). A Wikipédia em espanhol não tem os jogos de 1945."],
    "1960": ["Central Español x Canillitas: a tabela da Wikipédia dá a vitória ao Canillitas num jogo que os resultados da "
             "própria página dão ao Central Español (única fonte com os jogos)."],
    "1970": ["A tabela da Wikipédia não bate com os resultados da própria página em 4 linhas (Danubio, Colón: gols; Progreso "
             "e Rentistas: um jogo trocado entre os dois); única fonte com os jogos."],
    "1984": [f"River Plate e Racing: {_GOL}."],
    "1986": ["Villa Teresa: a tabela da fase final conta 21 jogos e os jogos lidos dão 22 (o desempate pelo 4º lugar, "
             "\"Fourth Place Playoff\", entra como fase de desempate)."],
    "1992": [f"Rampla Juniors e Villa Teresa: {_GOL}."],
    "1995": ["Rentistas x Platense: a tabela da página conta uma vitória do Rentistas que os jogos lidos dão como empate "
             "(provável jogo decidido fora de campo sem nota na página)."],
    "2011/12": ["Progreso x Miramar Misiones: a página traz 23 jogos de cada um e a tabela 24 (falta um jogo entre os dois "
                "na página; pela tabela, vitória do Miramar por 5-0)."],
    "2012/13": [f"Rampla Juniors: na tabela da Wikipédia, {_GOL}; a tabela da RSSSF fecha."],
    "2015/16": ["Segunda fase: a tabela da página (uru2016:1003) dá 20-21 jogos ao Rampla Juniors e ao Cerro Largo e os "
                "jogos lidos 22-23 (o \"Playoff First Place Serie B\" e o \"First Phase Playoff\" entram como desempate); "
                "Deportivo Maldonado: 1 gol na tabela da Wikipédia."],
}


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS: dict[str, str] = {
    "9.Basañez                24  8  5 13 26-34 29":
        "uru97:407: V+E+D (8+5+13 = 26) diferente de J (24) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
}
