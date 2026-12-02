"""Correções e decisões da coleta de Vanuatu (van-1), sempre com o motivo.

- CONSERTA_TEXTO: (página, linha) -> (trecho, troca, motivo): erro de digitação da página corrigido antes da leitura;
- CORRIGE: (página, linha[, mandante, visitante]) -> ({campo: valor}, motivo), ou None para descartar o jogo;
- TERCEIROS: temporada -> (3º colocado, motivo), quando a disputa do 3º lugar não tem placar na página;
- TABELAS_FORA: (página, linha) das tabelas que não são da edição (ou que não servem de conferência);
- EXPLICACOES: temporada -> texto das divergências que ficam (erro da própria página).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("vanuatu2015", 94): ("Final Table (Jul 18):", "Final Table:", "a data ao lado da tabela final do grupo fazia o leitor "
                                                                  "tomá-la por tabela do meio da fase"),
    ("vanuatu2017", 116): ("Final Table (Jul 18):", "Final Table:", "data errada (copiada do grupo B de 2015) ao lado da "
                                                                   "tabela final do grupo C; o leitor a tomava por tabela do meio da fase"),
}

CORRIGE: dict[tuple, tuple[dict, str] | None] = {
    ("vanuatu2017", 184): ({"data": "2017-02-17"}, "a decisão do título geral da edição de 2016 (VFF TVL Cup) foi jogada em "
                                                   "17/02/2017, como diz a página (\"[Feb 17, 2017; ...]\")"),
}

TERCEIROS: dict[str, tuple[str, str]] = {}

TABELAS_FORA: dict[tuple[str, int], str] = {}

EXPLICACOES: dict[str, str] = {
    "2013": "um jogo da 1ª rodada do grupo A está na página só como vitória, sem placar (\"Santos FC bt Green Perrut FC "
            "[inferred]\"); a tabela o conta (\"missing goals rd 1\") e ele fica de fora dos jogos",
}
