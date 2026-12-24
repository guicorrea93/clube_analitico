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
    # 1999, rodada 24: o ASC Niayes não joga na rodada da página e o Ndiambour joga duas vezes; com o Niayes, as linhas dos
    # dois fecham com a tabela da RSSSF (sene99, linha 14) e a da Wikipédia fr (SEN1-006)
    ("sene99", 239): ("Ndiambour 0-2", "Niayes    0-2",
                      "rodada 24 (05/09/1999): \"Ndiambour 0-2 Gorée\" é o ASC Niayes (o Ndiambour joga a outra linha da "
                      "rodada, Sonacos 3-0 Ndiambour, e o Niayes ficava sem jogo); com o Niayes, Ndiambour (26 13-7-6 "
                      "27-15) e Niayes (26 7-12-7 19-21) fecham com as tabelas da RSSSF e da Wikipédia fr"),
    # 2009, rodada 10 do grupo B: a rodada é de 11 a 14/07 e o último cabeçalho diz "[Jun 13]" (a rodada 7 é a de 13/06)
    ("sene09", 267): ("[Jun 13]", "[Jul 13]",
                      "rodada 10 do grupo B (11 a 14/07/2009): \"[Jun 13]\" é erro de digitação de Jul 13 (o ASC Jeanne "
                      "d'Arc já joga em 13/06, na rodada 7); sem 3ª fonte (SEN1-008)"),
    # 2013, rodada 24: a página repete o mando da rodada 7 (l.130); o ogol (jogo 10227243) e o Soccerway dão o Jaraaf em casa
    ("sene2013", 354): ("Niary Tally          2-1 Jaraaf", "Jaraaf               1-2 Niary Tally",
                        "rodada 24 (10/07/2013): a página repete o mando da rodada 7 (Niary Tally 1-2 Jaraaf, 24/02); o "
                        "ogol (jogo 10227243) e o Soccerway dão ASC Jaraaf 1-2 Niary Tally (SEN1-009)"),
    # 2008: "[date? - between Aug 12 and 22]" é a data desconhecida do jogo de baixo; o leitor comum o lia como autores do
    # jogo de cima (Gorée 0-0 Stade Mbour) e o de baixo ficava com 31/07; a nota volta no CORRIGE (SEN1-007)
    ("sene08", 228): ("[date? - between Aug 12 and 22]", "[date?]",
                      "cabeçalho de data desconhecida (\"date? - between Aug 12 and 22\") do Guédiawaye x CNEPS: o texto "
                      "ia para os autores do jogo de cima e a data de cima ficava no de baixo; o \"entre 12 e 22/08\" vai "
                      "na observação do jogo"),
    # 2002/03, rodada 26: a nota do Douanes x Port corre na coluna da direita, ao lado de 5 jogos; o leitor comum só junta
    # as 4 primeiras linhas, e o fim dela ia para o Sonacos x HLM e o Jeanne d'Arc x Rail (SEN1-013): a nota inteira vai
    # para a linha do jogo, e a coluna da direita sai das outras
    ("sene03", 309): ("originally", "originally 1-1; Port contested the eligibility of René Charles Ndiaye, formerly known "
                                    "as Jean René Charles Ndiaye; as the license showing that name is unavailable, "
                                    "Douanes will appeal]",
                      "nota do AS Douanes x Port Autonome em duas colunas: inteira na linha do jogo"),
    ("sene03", 310): ("1-1; Port contested the eligibility", "", "resto da nota do Douanes x Port (vai na linha do jogo)"),
    ("sene03", 311): ("of René Charles Ndiaye, formerly", "", "resto da nota do Douanes x Port (vai na linha do jogo)"),
    ("sene03", 312): ("known as Jean René Charles Ndiaye;", "", "resto da nota do Douanes x Port (vai na linha do jogo)"),
    ("sene03", 313): ("as the license showing that name is", "", "resto da nota do Douanes x Port (vai na linha do jogo)"),
    ("sene03", 314): ("unavailable, Douanes will appeal]", "", "resto da nota do Douanes x Port (vai na linha do jogo)"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 1993/94: a página não dá a data da final ("Championship Final", sem data); ela herdava a da 1ª rodada (19/12/1993)
    ("1993/94", "sene94:69"): {"data": None, "motivo": "a página não dá a data da final (\"Championship Final\", sem "
                                                       "data); ficava com a da 1ª rodada, 19/12/1993 (SEN1-007)"},
    ("2008", "sene08:229"): {"nota": "1-2?; data desconhecida, entre 12 e 22/08/2008 (a página: \"date? - between Aug 12 "
                                     "and 22\")",
                             "motivo": "data desconhecida (\"date? - between Aug 12 and 22\"): sem data, com a nota (SEN1-007)"},
    # 2025/26: "initially awarded 0-2; on appeal the original result stood": vale o placar de campo (SEN1-005)
    ("2025/26", "sene2026:102"): {"oficial": None,
                                  "motivo": "\"initially awarded 0-2; on appeal the original result stood\": vale o 1-2 de "
                                            "campo (a tabela da página fecha com ele: Guédiawaye 29 gols pró, Sonacos 39 "
                                            "contra); SEN1-005"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    "1992/93": ("Dial Diop SC", "desclassificado depois de dois W.O. (\"All matches that Dial Diop took part were "
                                "annulled\")"),
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2013": ["com o Touré Kunda no mesmo clube do Mbour Petite Côte (D-152 A), os jogos dele casam com o ogol (que já usa o "
             "nome de hoje); o placar diferente do DUC x Mbour Petite Côte (RSSSF 1-0, ogol 2-1) fica com a RSSSF, cuja "
             "tabela final fecha com os jogos"],
    "2006/07": ["9 jogos com derrota por 0-2 para os dois clubes (\"both 0-2 awarded\", os dois não foram): entram sem "
                "placar, como derrota dos dois; a tabela da página conta os 2 gols sofridos de cada lado, e por isso os "
                "gols sofridos de ASC Jeanne d'Arc, ASC HLM, ASC Jaraaf, US Gorée, DUC, Renaissance de Dakar e ASC Yakaar "
                "ficam abaixo da tabela; 8 clubes foram excluídos de todas as competições nacionais (ficam na "
                "classificação dos grupos) e jogaram o \"Tournoi du CCPC\", fora do pacote"],
    "2010/11": ["os jogos vêm do ogol (a página da RSSSF só traz a tabela final); diferenças de 1 gol entre as duas fontes "
                "em vários clubes (a tabela da Wikipédia confirma ora uma, ora a outra)"],
    "2011/12": ["os jogos vêm do ogol (a página da RSSSF só traz as tabelas): os 12 jogos da fase final (\"Championship "
                "Playoff\") estão nas rodadas 1 a 6 do ogol, depois do fim dos grupos (20/05/2012), e vão para a fase "
                "final pela data; o ogol dá o nome de hoje (\"Mbour Petite Cote\") ao Touré Kunda, que é o mesmo clube (D-152 A)"],
}
