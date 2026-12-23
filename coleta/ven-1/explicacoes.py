"""Correções e explicações da coleta da 1ª divisão venezuelana, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ('venez66', 21): ('22-50  25', '22-50  15', 'erro de digitação: 5 vitórias e 5 empates dão 15 pontos (2 por vitória), e com 25 o Litoral seria 4º, não 8º (VEN1-012)'),
    ('venez66', 148): ('22-50  25', '22-50  15', 'erro de digitação: 5 vitórias e 5 empates dão 15 pontos (2 por vitória), e com 25 o Litoral seria 4º, não 8º (VEN1-012)'),
}
CORRIGE: dict[tuple[str, str], dict] = {
    ("1940", "venez40:64"): {"descartar": True, "motivo": "quarto Deportivo Español x Loyola num turno triplo (as rodadas 11-15 "
                                                         "listam 16 jogos para 15); sem ele a tabela final fecha com os jogos"},
    ("2010/11", "espn:311428"): {"gm": 3, "gv": 0, "motivo": "a ESPN dá 15-0; a tabela final da RSSSF só fecha com 3-0 (gols "
                                                             "pró do El Vigía e contra do Caroní)"},
    ("2010/11", "espn:311418"): {"gm_of": 0, "gv_of": 3, "motivo": "a ESPN dá 0-0 e a RSSSF lista o jogo sem placar; a tabela final "
                                                                   "da RSSSF conta vitória do Mineros por 3-0 (provável W.O.)"},
}
TABELAS_FORA: dict[tuple[str, str], str] = {}
_VICE = "a lista de campeões da RSSSF dá o vice {r} e a da Wikipédia em inglês, o {w}; fica o da RSSSF (fonte de base)"
_ZULIA = ("o Atlético Zulia (Maracaibo) é o Unicol (Lagunillas) renomeado, como dizem as páginas da RSSSF de 1995/96 e "
          "1996/97, a Wikipédia em espanhol e a ForoVinotinto (decisão C1 do Guilherme, 24/11/2026); a nota da lista de campeões "
          "da RSSSF (\"ULA relocated and renamed Atlético Zulia\") não se sustenta: a ULA jogou o Torneo de Promoción de 1997")
EXPLICACOES: dict[str, list[str]] = {
    "1986": ["fase final: a Wikipédia em espanhol dá Marítimo 3-1 Estudiantes de Mérida na rodada de 13/04; a RSSSF dá Marítimo "
             "0-0 Estudiantes (30/04) e Estudiantes 2-1 Marítimo (31/05), sem jogo em 13/04. Fica a RSSSF: uma das duas tabelas da "
             "página (venez86) fecha com os jogos dela (VEN1-009)"],
    "1973": ["os 8 W.O. do Aragua FC (abandonou o campeonato) estão todos em 02/11/1973: é a data que a página escreve em "
             "cada um (\"02.11 ... (Forfeit)\"), provavelmente a da decisão; fica a da fonte (VEN1-010)"],
    "1966": ["a lista de campeões da RSSSF dá o vice Deportivo Galicia; a tabela da própria página, a Wikipédia em espanhol e a em "
             "inglês dão o Deportivo Portugués, que fica em 2º (VEN1-005, 04/12/2026)"],
    "1969": ["vice Valencia FC pelas três listas (RSSSF, Wikipédia em inglês e Anexo da Wikipédia em espanhol); a tabela da "
             "página (venez69) põe o Deportivo Italia em 2º: os dois com 40 pontos e saldo +23, o Valencia com mais gols (59 x "
             "55), o Italia na frente pelo goal average (RC5-029, 11/12/2026: a regra do VEN1-005 vale só onde a lista é a única)"],
    "2020": ["três fases (RC5-030, 11/12/2026): o Torneo Apertura, anulado pela pandemia em maio (os 54 jogos ficam, como na "
             "RSSSF, que dá a tabela do abandono; contam na campanha do ano), a fase de grupos do recomeço (Grupo A em Carabobo, "
             "Grupo B em Barinas), o jogo do 3º lugar e a final (La Guaira 2-0 Táchira). Na revisão de 03/12 os grupos e a final "
             "tinham virado \"Apertura\" e \"Final do Apertura\" (o título do torneio não fechava)."],
    "1975": [_VICE.format(r="Deportivo Galicia", w="Estudiantes de Mérida")],
    "1984": ["Petroleros del Zulia x Universidad de Los Andes (15/08) está como \"awd\" sem placar: a tabela conta derrota "
             "por 0-1 para os dois clubes"],
    "1992/93": ["falta um Unión Deportiva Lara x Atlético Zamora (a página só lista o de 13/12, 0-0); pela tabela final, o "
                "Zamora venceu o que falta por 1-0"],
    "1994/95": ["5 jogos do Apertura (Copa Venezuela) estão na página como \"drw\" (empate sem placar, decidido nos pênaltis) "
                "e ficam de fora; \"bt\" / \"lt\" (venceu / perdeu sem placar) entram como W.O."],
    "1996/97": [_ZULIA],
    "1997/98": [_ZULIA + "; o título do Apertura e o do ano ficam com o Atlético Zulia"],
    "1998/99": ["o Internacional de Lara entra como Trujillanos (\"Trujillanos were relocated and renamed Internacional de "
                "Lara\", RSSSF); no ano seguinte o Internacional foi para El Vigía e virou El Vigía FC, e o Trujillanos voltou"],
    "2000/01": ["a 1ª fase foi a Copa Venezuela 2000 (Apertura, com final Caracas x Táchira) e a 2ª, o Torneo Nacional 2001, "
                "que deu o título; o \"Monagas\" da 1ª fase é o Atlético Monagas e o do Torneo Nacional, o Monagas SC (que "
                "comprou a vaga do El Vigía; \"different from Atlético Monagas\", RSSSF)"],
    "2010/11": ["o Clausura 2011 tem 82 jogos sem placar na RSSSF: 81 vêm da ESPN; o Caroní x Zulia não está em nenhuma das "
                "duas (pela tabela final, o Zulia venceu por 3-0)"],
    "2011/12": ["a página da RSSSF só tem as tabelas: os jogos vêm da ESPN, que não tem dois do Apertura (Mineros x Zamora, "
                "2-1 para o Mineros pela tabela, e Carabobo x Aragua, 1-1 pela tabela)"],
    "2015": ["o Torneo de Adecuación 2015 conta como título na RSSSF (Zamora); a Wikipédia em inglês não o conta como "
             "temporada"],
    # VEN1-007 (23/12/2026): artilheiros com 3ª fonte
    "1991/92": ["artilheiro Andreas Vogler (Caracas FC) com 22 gols, como a lista da RSSSF (veneztops) e a lista oficial da "
                "Liga FUTVE (https://ligafutve.org/goleadores-por-temporada/); a página do ano na RSSSF (venez92, \"Topscorer: "
                "Andreas Vogler (Caracas; GER) 25 goals\") e o Anexo da Wikipédia em espanhol dão 25. Duas fontes contra duas: "
                "fica a base (VEN1-007, conferido 23/12/2026)"],
    "1995/96": ["artilheiro José Luis Dolgetta (Caracas FC) com 22 gols, como a lista da RSSSF (veneztops) e a lista oficial da "
                "Liga FUTVE (https://ligafutve.org/goleadores-por-temporada/); a página do ano na RSSSF (venez96, \"Topscorers "
                "(whole season)\") e o Anexo da Wikipédia em espanhol dão 24, provavelmente com mais uma fase. Duas fontes contra "
                "duas: fica a base (VEN1-007, conferido 23/12/2026)"],
    "2022": ["artilheiro Kevin Viveros (Carabobo FC) com 21 gols, como a Wikipédia em inglês e a Liga FUTVE (estatísticas da "
             "temporada 2022 e lista de goleadores por temporada, https://ligafutve.org/goleadores-por-temporada/); o Anexo da "
             "Wikipédia em espanhol (Viveros e Juan Camilo Zapata, 18) e a StatsCrew (18 em 28 jogos) contam só a primeira "
             "fase (VEN1-007, conferido 23/12/2026)"],
    "2023": ["artilheiro Luifer Hernández (Academia Puerto Cabello) com 17 gols, como a lista oficial da Liga FUTVE "
             "(https://ligafutve.org/goleadores-por-temporada/), o Anexo da Wikipédia em espanhol e a StatsCrew (25 jogos, 17 "
             "gols: https://www.statscrew.com/worldfootball/stats/p-hernalui001); a Wikipédia em inglês dá 18 (fonte citada: "
             "Soccerway), que era o número do pacote até 23/12/2026 (VEN1-007)"],
}
