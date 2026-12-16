"""Correções e explicações da coleta da 1ª divisão da Líbia, edição a edição (entram no relatório).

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
    ("lib92", 195): ("Al-Nasr Al-  at Khums", "Al-Nasr  at Al-Khums",
                     "a coluna do local (\"Al-Khums\") vem partida e o \"Al-\" ficou junto do nome do visitante"),
    ("lib92", 207): ("Al-Nasr Derna", "Al-Nasr  at Derna",
                     "a coluna do local (\"Derna\") vem colada ao nome do visitante, com um espaço só"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    ("1987", "lib87:202"): {"descartar": True, "motivo": "a liga foi em turno único (17 jogos): o Al-Shabab 0-0 Al-Nasr de "
                                                         "26/06 já está na rodada 4 (adiado para 26/06) e a página o repete "
                                                         "na rodada 14"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_SO_TABELA = ("sem terceira fonte de jogos (o ogol não tem a edição; a tabela da Wikipédia en confirma a da RSSSF): os "
              "placares ficam os da página")
EXPLICACOES: dict[str, list[str]] = {
    "1968/69": ["Darnes e Al-Wahda não fecham com a tabela: a da Wikipédia en fecha com os jogos para o Al-Wahda (erro de "
                "digitação da tabela da RSSSF) e dá um terceiro número para o Darnes; o Al-Wahda 4-1 Darnes de 10/01 "
                "explicaria a diferença com 4-3, mas só a tabela indica isso: o placar fica o da página. A página também "
                "põe o Al-Ahli de Trípoli em dois jogos em 18/10 (rodada 3)"],
    "1983/84": ["Al-Dhahra e Darnes não fecham com a tabela do grupo B (uma vitória e 3 gols trocados), mas os dois jogos "
                "entre eles (3-0 e 0-3 para o Al-Dhahra) não explicam a diferença; " + _SO_TABELA],
    "1992/93": ["os jogos vêm da tabela de confrontos da página (\"Cross-Table\", sem datas; 10 células em branco), que não "
                "fecha com a tabela final em 19 dos 19 clubes (gols e um ou dois resultados por clube): a própria página "
                "avisa \"2 more losses than wins; total goal difference +3\" na tabela. Sem outra fonte dos jogos, fica a "
                "tabela de confrontos; a classificação é a tabela final, e o desempate do título (Al-Ahli 2-0 Al-Ittihad, "
                "02/08/1993) vem da página"],
    "2002/03": ["Al-Tersana e Al-Dhahra não fecham com a tabela por um gol sofrido (30 x 31 e 70 x 69); " + _SO_TABELA],
    "2003/04": ["Al-Akhdar não fecha com a tabela por um gol (26-28 x 25-27); " + _SO_TABELA + ". Quatro jogos de setembro "
                "e o da volta têm o mesmo mandante na página (mando não conferível)"],
    "2005/06": ["o grupo de acesso e rebaixamento (\"Promotion/Relegation\") juntou os 4º a 8º de cada grupo da 1ª fase com "
                "dois clubes da 2ª divisão (Al-Soukour e Al-Harati); os jogos ficam (decidem o rebaixamento) e os dois clubes "
                "entram na classificação, depois dos clubes da 1ª fase"],
    "2025/26": ["os jogos vêm do ogol (a página da RSSSF só traz as tabelas e a final); o ogol não dá placar a 5 jogos "
                "(\"ANU\" em 4 jogos do Al-Soukour, \"DA\" em Al-Ittihad de Gharyan x Al-Ittihad de Trípoli), que a tabela "
                "conta, e difere da tabela em alguns placares (os prováveis estão abaixo); sem terceira fonte, ficam os do "
                "ogol"],
}
