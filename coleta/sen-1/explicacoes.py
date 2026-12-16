"""Correções e explicações da coleta da 1ª divisão do Senegal, edição a edição (entram no relatório).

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
    ("sene08", 514): ("Doaunes", "Douanes",
                      "final do título (AS Douanes 2-1 Casa Sport): \"Doaunes\" é erro de digitação (a escalação de baixo: "
                      "\"AS Douanes\"); sem a troca a final ficava de fora"),
    ("sene96", 224): ("13  3  6  5   3-7  15", "13  3  6  4   3-7  15",
                      "ETICS na tabela do grupo B: 13 jogos, mas 3 vitórias, 6 empates e 5 derrotas somam 14; os 15 pontos "
                      "fecham com 3 vitórias e 6 empates: as derrotas são 4 (sem a troca a linha não era lida)"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    "1992/93": ("Dial Diop SC", "desclassificado depois de dois W.O. (\"All matches that Dial Diop took part were "
                                "annulled\")"),
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2006/07": ["9 jogos com derrota por 0-2 para os dois clubes (\"both 0-2 awarded\", os dois não foram): entram sem "
                "placar, como derrota dos dois; a tabela da página conta os 2 gols sofridos de cada lado, e por isso os "
                "gols sofridos de ASC Jeanne d'Arc, ASC HLM, ASC Jaraaf, US Gorée, DUC, Renaissance de Dakar e ASC Yakaar "
                "ficam abaixo da tabela; 8 clubes foram excluídos de todas as competições nacionais (ficam na "
                "classificação dos grupos) e jogaram o \"Tournoi du CCPC\", fora do pacote"],
    "2010/11": ["os jogos vêm do ogol (a página da RSSSF só traz a tabela final); diferenças de 1 gol entre as duas fontes "
                "em vários clubes (a tabela da Wikipédia confirma ora uma, ora a outra)"],
    "2011/12": ["os jogos vêm do ogol (a página da RSSSF só traz as tabelas): os 12 jogos da fase final (\"Championship "
                "Playoff\") estão nas rodadas 1 a 6 do ogol, depois do fim dos grupos (20/05/2012), e vão para a fase "
                "final pela data; o ogol dá o nome de hoje (\"Mbour Petite Cote\") ao Touré Kunda"],
}
