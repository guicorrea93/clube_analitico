"""Correções e explicações da coleta da 1ª divisão de Uganda, edição a edição (entram no relatório).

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
    # 1986, Buikwe: "28  8 15 15  28-44  21" (8+15+15 = 38 jogos); com 2 pontos por vitória, 21 pontos são 8 vitórias e
    # 5 empates, e 8+5+15 = 28
    ("oeghist", 941): ("28   8 15 15", "28   8  5 15", "a linha do Buikwe traz 15 empates (8+15+15 = 38 jogos); os "
                                                       "21 pontos (2 por vitória) e os 28 jogos dão 5 empates"),
}
CORRIGE: dict[tuple[str, str], dict] = {}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {
    "2000": ("State House", "desistiu com todos os resultados cancelados (\"State House FC (Kampala) withdrew and all "
                            "their results were cancelled\"; a campanha até ali: 25 jogos, 19 pontos)"),
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "1972": ["A página só traz o topo da classificação na interrupção (\"Standings at abandonment\": 1. Army, 2. Lint "
             "Marketing Board); o Army é o Simba FC (\"Army renamed Simba FC\", 1975). Sem campeão (decisão do "
             "Guilherme, 22/12/2026)."],
    "1973": ["A página só traz o líder na interrupção (Army, o Simba FC). O artilheiro da Wikipédia (Joy Ssebuliba, Lint, "
             "17) não entra: a temporada não terminou. Sem campeão (decisão do Guilherme, 22/12/2026)."],
    "1986": ["A linha do Buikwe foi consertada (15 empates para 5; ver CONSERTA_TEXTO): sem isso ela não era lida."],
    "1988": ["O site da FUFA dá a mesma tabela para 1988 e 1989 (a RSSSF a põe em 1989); para 1988 só o campeão (SC "
             "Villa) e o 2º (Express)."],
    "2002/03": ["Os jogos do Akol FC no returno foram anulados (\"all matches Akol in 2nd half of season annulled\"): "
                "ficam no pacote como anulados, com o placar original na observação; a tabela não os conta."],
    "2006": ["Faltam 3 jogos na página (as linhas do URA, Express, Victors, Kinyara e KB Lions contam um ou dois jogos a "
             "mais); a classificação é a tabela."],
    "2006/07": ["Falta 1 jogo na página (Kanoni Mukono United x Mbale Heroes; as duas linhas contam 32 jogos); a "
                "classificação é a tabela."],
    "2009/10": ["A tabela tira 3 gols por jogo em que o clube não foi (\"3 points and 3 goals deducted for no show\"): "
                "o SC Villa (6), o Arua Central (6) e o Boroboro Tigers (3); por isso os gols pró da tabela são menores "
                "que os dos jogos. Falta 1 jogo na página (Victors x Iganga)."],
}
