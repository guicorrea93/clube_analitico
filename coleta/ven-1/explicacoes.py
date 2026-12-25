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


# revisão de 23/12/2026, item 7: linhas com placar (ou de tabela) que o leitor comum não lê e ficam fora, com o
# motivo (rsssf_sul.conferir_nao_lidas: o importador para em qualquer outra). Os motivos "FALTA NA COLETA" são
# jogos da página que ainda não entram: pendência para a próxima rodada
LINHAS_NAO_LIDAS: dict[str, str] = {
    "6.Deportivo Italia FC        34 12 13  8 40-30 50  [Caracas]":
        "venez08:901: V+E+D (12+13+8 = 33) diferente de J (34) na própria página (erro de digitação da RSSSF, "
        "sem como saber qual número está errado): a linha fica fora da tabela",
    "6.Deportivo La Guaira          37  14  9 11  58-38  54        [La Guaira]":
        "venez2019:800: V+E+D (14+9+11 = 34) diferente de J (37) na própria página (erro de digitação da "
        "RSSSF, sem como saber qual número está errado): a linha fica fora da tabela",
    "Deportivo Español   drw Deportivo Venezuela":
        "venez46:34: empate sem placar na página (\"drw\"): fica fora, como os outros \"drw\" da coleta",
    "1.Caracas                 10   6  1/0  3 18- 8  20  Winners Copa Venezuela":
        "venez95:174: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Trujillanos             10   6  0/0  4 13- 9  18":
        "venez95:175: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Tachira                 10   5  0/1  4 10-12  16":
        "venez95:176: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Lara                    10   3  3/0  4 10-14  15":
        "venez95:177: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "5.Minerven                10   3  0/2  5 14-15  11":
        "venez95:178: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "6.Maritimo                10   2  1/2  5 13-20  10":
        "venez95:179: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Caracas                  4   3  0/1  0  9- 4  10  Qualified":
        "venez95:22: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Marinos                  4   1  2/0  1  6- 6   7":
        "venez95:23: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Anzoategui               4   0  0/1  3  1- 6   1":
        "venez95:24: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Trujillanos              6   5  0/0  1 21- 8  15  Qualified":
        "venez95:27: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.San Cristobal            6   4  0/0  2 12- 6  12":
        "venez95:28: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Maracaibo                6   2  1/0  3  4- 9   8":
        "venez95:29: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Universidad de Los Andes 6   0  0/1  5  5-19   1":
        "venez95:30: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Minerven                 6   4  0/2  0 13- 3  14  Qualified":
        "venez95:33: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Monagas                  6   3  2/0  1  4- 2  13":
        "venez95:34: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Mineros                  6   3  0/0  3  9- 9   9":
        "venez95:35: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Industriales             6   0  0/0  6  2-14   0":
        "venez95:36: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Tachira                  6   5  1/0  0 16- 3  17  Qualified":
        "venez95:39: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.El Vigia                 6   1  1/2  2  6-10   7":
        "venez95:40: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Unicol                   6   2  0/0  4  6-10   6":
        "venez95:41: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Estudiantes              6   1  1/1  3  3- 8   6":
        "venez95:42: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Maritimo                 6   4  1/1  0 14- 7  15  Qualified":
        "venez95:45: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Italia                   6   2  2/1  1 10- 9  11":
        "venez95:46: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Valencia                 6   0  2/2  2  4- 7   6":
        "venez95:47: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Dep Tuy                  6   1  0/1  4  8-13   4":
        "venez95:48: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "1.Lara                     6   3  2/1  0 17- 5  14  Qualified":
        "venez95:51: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "2.Zamora                   6   4  0/1  1  9- 7  13":
        "venez95:52: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "3.Llaneros                 6   1  2/1  2 11- 6   8":
        "venez95:53: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
    "4.Saman                    6   0  0/1  5  2-21   1":
        "venez95:54: tabela com os empates divididos (\"1/1\": empates com vitória/derrota nos pênaltis), "
        "formato que o leitor não lê; a tabela fica fora da conferência",
}
