"""Correções e explicações da coleta do campeonato nacional da Eritreia, edição a edição (entram no relatório).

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
    # 2018/19: "Round 10? [results reported Jun 5]": a rodada é incerta e a data é a da notícia, não a dos jogos
    ("erit2019", 27): ("Round 10? [results reported Jun 5]", "",
                       "a rodada é incerta (\"Round 10?\") e a data é a da notícia (\"results reported Jun 5\"), não a "
                       "dos jogos: os 5 jogos ficam sem rodada e sem data"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 1996/97, 6ª rodada: "Food Factory  1-1  AWET  [abd]": o leitor comum não marca o "abd" da nota; a tabela não conta o
    # jogo (o Food Factory e o Awet com 3 jogos)
    ("1996/97", "erit97:40"): {"esp": "abd", "motivo": "abandonado (\"[abd]\" na página) com 1-1; a tabela não conta o jogo "
                                                       "(o Food Factory e o Awet com 3 jogos)"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    # 2008: a linha 6 da tabela final ("6.Al-Tahrir  22   9  4  8  32-23   31": 9+4+8 = 21) não soma, e o leitor comum a
    # recusa: a tabela se partia em duas (as linhas 1 a 5 e 7 a 12); ela vai inteira como a classificação (edicoes.parcial)
    ("2008", "erit08:57"): "pedaço da tabela final (linhas 1 a 5): a tabela inteira é a classificação (a linha do "
                           "Al-Tahrir não soma: 22 jogos, 9+4+8 = 21)",
    ("2008", "erit08:63"): "pedaço da tabela final (linhas 7 a 12): a tabela inteira é a classificação (a linha do "
                           "Al-Tahrir não soma: 22 jogos, 9+4+8 = 21)",
}
EXPLICACOES: dict[str, list[str]] = {
    "1995/96": ["A tabela da página é a soma dos jogos que ela traz (as rodadas que faltam não entram): os 45 jogos fecham "
                "com 8 das 9 linhas; o Awet tem 11 gols pró na tabela e 9 nos jogos (sem terceira fonte para dizer qual "
                "placar)."],
    "1996/97": ["A tabela da página é a soma dos 14 jogos com placar (sem o Food Factory x Awet abandonado e sem o "
                "\"Brewery - Dahlak\" sem resultado): fecha em todas as linhas."],
    "2008": ["A linha do Mdlaw Megbi (\"8.Megbie 22 8 5 9 27-29 28\") dá 29 pontos pelos resultados e a tabela diz 28, sem "
             "nota de punição: fica como a página traz (ajuste de -1 no pacote)."],
    "2012": ["A data do jogo vem com interrogação na página (\"Known results [Nov 11?]\")."],
    "2018/19": ["Os 5 jogos da \"Round 10?\" saíram na notícia de 5 de junho de 2019 (\"results reported Jun 5\"): ficam "
                "sem rodada e sem data (ver CONSERTA_TEXTO)."],
    "2004/05": ["Divergências que ficam (sem terceira fonte: o ogol não tem a liga, e a Wikipédia não tem a temporada): "
                "a própria tabela final da RSSSF não fecha consigo mesma (516 gols pró e 515 contra), e os 182 jogos somam "
                "518 gols. Seis linhas diferem só nos gols (as vitórias, os empates e as derrotas batem em todas): Adulis "
                "(tabela 44-26, jogos 45-29), Mdlaw Megbi, Hintsa, Kinfi, Asmara e Eretro German (um gol cada). Para o "
                "Kinfi e o Eretro German e para o Asmara e o Hintsa há dois jogos candidatos cada (abaixo): nenhum é "
                "corrigido. A fonte da página é o Tesfa FC."],
}
