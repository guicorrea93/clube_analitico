"""Correções e explicações da coleta do campeonato nacional do Chade, edição a edição (entram no relatório).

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
    # 2016: "Zone de N'Djaména" (a única zona com jogos) virava o grupo "DE" no leitor comum ("Zone <sigla>"): sai
    ("tsja2016", 31): ("Zone de N Djaména", "", "a única zona com jogos; o título virava o grupo \"DE\""),
    # 2017: "Poule A" dentro da Zona 2 (a única poule da zona, com o play-off logo abaixo) virava o grupo "A": sai, e os
    # jogos ficam no grupo da Zona 2
    ("tsja2017", 135): ("Group A", "", "a \"Poule A\" é a única da Zona 2: os jogos ficam no grupo da zona"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2017, Zona 2: "Play off / Aslycod de Doba  bt  Sonacim FC (Pala)", sem data; o leitor comum dava a de 19/05, dos
    # jogos de cima
    ("2017", "tsja2017:146"): {"data": None, "motivo": "o play-off da Zona 2 não tem data na página (ficava com a de "
                                                       "19/05, dos jogos de cima)"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {
    # grupo B de 2020: a tabela ("Table:", não "Final Table:") vem depois da 4ª rodada; da 5ª, só o "Djarabé lt
    # Renaissance (N'Djaména)" tem resultado (os outros dois jogos sem resultado)
    ("2020", "tsja2020:93"): "tabela do grupo B depois da 4ª rodada (de 5): não é a final",
}
EXPLICACOES: dict[str, list[str]] = {
    "2014/15": ["\"Elect-Sport 1-0 champions Sarh\": o adversário é o AS Kokaga, o \"AS Kokaga (champions Sarh)\" da lista "
                "de participantes (clubes_cha.py).",
                "A Wikipédia en (artigo da temporada, \"source: FTFA\", atualizado em 15/06/2017) traz uma tabela com "
                "vitórias, empates, derrotas e gols, mas que não fecha: o Renaissance de N'Djaména com 25 jogos e 54 pontos "
                "(a RSSSF: 48), o AS Mirim e o FC Kebbi com 27 jogos e os mesmos números, o AS Wadi-Fira com 19, num "
                "campeonato de 22 rodadas; os pontos batem com a RSSSF em 7 dos 12 clubes. Fica a classificação da RSSSF, "
                "só com os pontos (decisão do Guilherme). O artigo também dá o Beadoum Monde (Gazelle, 28) como "
                "artilheiro: fica de fora (uma fonte só)."],
    "2017": ["O Gazelle de N'Djaména, 1º da Zona 1, foi excluído no início da fase final (\"Gazelle dns and excluded\", "
             "jogo n/p com o AS CotonTchad de N'Djaména): fica depois dos 11 clubes da fase final, com a campanha da Zona 1.",
             "Zona 2: o \"Play off\" Aslycod de Doba x Sonacim FC (\"bt\": o Lycod venceu, sem placar) entra no grupo da "
             "Zona 2; a Zona 2 classificou o AS CotonTchad de Moundou, o Lycod e o Abeilles du Mandoul (que não tem jogo "
             "na zona). Zona 3: só 3 jogos (o Eléphant de Zakouma também se classificou, sem jogo na zona)."],
    "2019": ["Na lista \"Top goalscorers\" da Wikipédia en o artilheiro é o Hassane Brahim (Elect-Sport, sem os gols) e no "
             "artigo da temporada o Goyam César (Avenir de Sarh, 10); a RSSSF diz \"Topscorer: Brahim Hassan (TP "
             "Elect-Sport)\", sem os gols: o artilheiro fica de fora (sem duas fontes com os gols)."],
    "2020": ["O ogol dá 0-0 em AS Mine de Faya x AS Santos de Moussoro (27/09), que a RSSSF dá como não jogado (\"n/p\"; a "
             "tabela conta 4 jogos de cada um), e em Espoir de Bongor x Or Noir de Doba e AS Mairie de Binder x Renaissance "
             "d'Abéché (06/10, 5ª rodada do grupo B), que a RSSSF lista sem resultado (\" - \"): os 0-0 do ogol parecem "
             "marcadores de jogo sem resultado; ficam os da RSSSF (os dois últimos fora do pacote).",
             "Djarabé de Moundou x Renaissance de N'Djaména (06/10): a RSSSF só diz que o Djarabé perdeu (\"lt\"); o ogol "
             "dá 0-1. Fica sem placar, como a RSSSF."],
    "2022": ["O ogol chama o Gazelle de Sarh de \"Gazelle FC\" (com o código do Gazelle de N'Djaména) e o Espoir de Guéra de "
             "\"Espoir De Bongor\" (com o código do Espoir de Bongor) nos 9 jogos deles no grupo A; os placares e as datas "
             "batem com a RSSSF (clubes_cha.py liga os dois nomes em 2022)."],
}
