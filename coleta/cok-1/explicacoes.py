"""Correções e decisões da coleta das Ilhas Cook (cok-1), sempre com o motivo.

- CONSERTA_TEXTO: (página, linha) -> (trecho, troca, motivo): erro de digitação da página corrigido antes da leitura;
- CORRIGE: (página, linha[, mandante, visitante]) -> ({campo: valor}, motivo), ou None para descartar o jogo;
- TERCEIROS: temporada -> (3º colocado, motivo), quando a disputa do 3º lugar não tem placar na página;
- TABELAS_FORA: (página, linha) das tabelas que não são da edição (ou que não servem de conferência);
- EXPLICACOES: temporada -> texto das divergências que ficam (erro da própria página).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {}

CORRIGE: dict[tuple, tuple[dict, str] | None] = {
    ("cook2012", 62): ({"gm": 1, "gv": 5, "especial": "wo_m", "gols_contam": True},
                      "1-5 em campo, mas a vitória foi dada ao Arorangi (o Nikao usou jogador irregular); a tabela conta a "
                      "vitória para o Arorangi e os gols de campo"),
    ("cook2013", 48): ({}, "abandonado aos 20' (chuva forte) e jogado de novo"),
}

TERCEIROS: dict[str, tuple[str, str]] = {}

TABELAS_FORA: dict[tuple[str, int], str] = {
    ("cook03", 51): "tabela de 07/11/2002, antes do fim da liga (não dá a classificação final)",
    ("cook06a", 62): "tabela de 2006 \"based on known results\" (faltam jogos; não dá a classificação final)",
    ("cook08", 42): "tabela do começo de 2008 (\"probably missing round 2\"; não dá a classificação final)",
}

EXPLICACOES: dict[str, str] = {
    "2026": "8 jogos estão na página só como vitória ou derrota, sem placar (\"bt\", \"lt\"), e ficam de fora dos jogos; a "
            "tabela é a \"Reported Final Table\" (oficial), que os conta, e a própria página avisa que o saldo total dá +1 "
            "(pelos resultados conhecidos, o Avatiu sofreu 25 gols, e não 24)",
}
