"""Correções e explicações da coleta da 1ª divisão da Mauritânia, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("maur2010", 62): ("[annulation revoked]", "[result reinstated]",
                       "ASC SNIM 1-1 FC Nouadhibou (rodada 1): a anulação foi revogada (\"annulation revoked\"), o jogo vale "
                       "(a tabela conta 22 jogos dos dois); sem a troca o leitor o lia como anulado"),
    ("maur06", 161): ("(Nouakchott)10", "(Nouakchott) 10",
                      "ASC Mauritel na tabela do grupo B da 1ª fase: o nome colado no número de jogos (\"(Nouakchott)10\") "
                      "não era lido como linha de tabela, e a tabela se partia"),
    ("maur04", 18): ("24 (+18) 52 Champions (15-7-2-38-20)", "24 15  7  2  38-20  52 Champions",
                     "FC Ksar na tabela \"on Oct 5\": a campanha vem entre parênteses depois dos pontos (vitórias, empates, "
                     "derrotas, gols pró e contra); vai para as colunas da tabela (sem a troca o \"15-7\" era lido como os "
                     "gols)"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2003": ["1ª fase em dois grupos e fase final de seis clubes; muitos jogos da 1ª fase sem resultado na página (\"---\") "
             "e as tabelas dos grupos são de antes do fim dela (a do Delta FC fecha com os seus seis primeiros jogos, sem "
             "a vitória da rodada 13 sobre o ASC SNIM): a classificação abre com a tabela final da fase final e segue com "
             "os grupos, pela posição; rebaixados pela página: ASC Gendrim e AS Armée Nationale"],
    "2004": ["a tabela com os números (\"based on known results\") é a dos resultados que a página conhece, sem alguns "
             "jogos decididos fora de campo e só com o vencedor: fica de fora da conferência (jogos incompletos)"],
    "2005": ["ASAC Concorde: 1 gol sofrido a mais nos jogos que na tabela (\"Table (w/o some goals)\": a página avisa que "
             "faltam gols); sem terceira fonte"],
    "2005/06": ["ASAC Concorde: 2 gols marcados a menos nos jogos que na tabela da 1ª fase (\"Tables (w/o some goals)\"; "
                "alguns jogos só com o vencedor); sem terceira fonte"],
}
