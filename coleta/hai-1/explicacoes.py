"""Correções e explicações da coleta da 1ª divisão do Haiti, edição a edição (entram no relatório).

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
EXPLICACOES: dict[str, list[str]] = {
    "2003 Ouverture": ["a rodada 9 foi adiada e os jogos dela não estão na página (a tabela publicada os conta): Cavaly, AS "
                       "Capoise, Violette e Valencia com um ou dois jogos a menos"],
    "2003 Clôture": ["jogos adiados que a página não completa (\"FICA ppd Baltimore\"): Zénith, Cavaly, Baltimore e FICA com "
                     "um jogo a menos ou um resultado diferente da tabela"],
    "2005/06 Fermeture": ["a página avisa que os oito jogos dados como derrota 0-3 ao Dynamite valem com os gols descartados "
                          "nos desempates: Don Bosco e Victory com um gol de diferença entre os jogos e a tabela"],
}
