"""Correções e explicações da coleta do campeonato do Sudão do Sul, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação e formatos da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- ANULA_CLUBE: clube que saiu com os resultados anulados: temporada -> (clube, motivo).
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    # 2025/26, rodada 2: "Bentiu City SC (Bentiu)   awd Kator FC (Juba)   [awarded 2-0; originally 3-5, Kator fielded 6
    # foreign players]": o placar de campo vai para o lugar do "awd" (o 2-0 dado o leitor tira da nota)
    ("zsoed2026", 63): ("awd Kator", "3-5 Kator", "o placar de campo (\"originally 3-5\") no lugar do \"awd\"; o 2-0 dado "
                                                  "ao Bentiu City (o Kator escalou 6 estrangeiros) fica na nota"),
    # 2025/26, rodada 14: "Atlabara FC (Juba)   ann Kator FC (Juba)   [original score 1-2; awarded 2-0 to Atlabara on Feb
    # 25; award annulled May 14; replayed May 16]": o placar de campo vai para o lugar do "ann"; o jogo não vale (CORRIGE)
    ("zsoed2026", 222): ("ann Kator", "1-2 Kator", "o placar de campo (\"original score 1-2\") no lugar do \"ann\" (o jogo "
                                                   "foi anulado e jogado de novo em 16/5)"),
    # 2017, final: "[Salah Abubakhar (pen) 1-1, Sammy Abuhrajfai 73; Alex Lomoro 0-1; half-time 1-1]": o placar parcial
    # depois de cada nome e o intervalo impediam a leitura dos autores; saem (a ordem dos gols fica no relatório)
    ("zsoed2017", 124): ("Salah Abubakhar (pen) 1-1, Sammy Abuhrajfai 73; Alex Lomoro 0-1; half-time 1-1",
                         "Salah Abubakhar (pen), Sammy Abuhrajfai 73; Alex Lomoro",
                         "o placar parcial depois de cada autor (\"1-1\", \"0-1\") e o \"half-time 1-1\" impediam a leitura "
                         "dos autores (o Kator abriu o placar com Alex Lomoro, e o Al-Salam empatou de pênalti antes do "
                         "intervalo)"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # 2018: "apparently another match was played after the round robin; it is unclear whether this served to determine
    # the group winners ... or as a training match" (Merikh 3-0 Al-Gadesia, 19/10): fica de fora (decisão do Guilherme,
    # 24/12, opção A); a tabela do grupo A1 da página não o conta
    ("2018", "zsoed2018:61"): {"descartar": True, "motivo": "jogo extra de 19/10 depois do grupo A1 (Merikh 3-0 Al-Gadesia), "
                                                            "que a RSSSF não sabe se foi oficial ou treino: fica de fora "
                                                            "(decisão do Guilherme, 24/12); a tabela do grupo não o conta"},
    # 2025/26: o 1-2 de 23/01 foi dado 2-0 ao Atlabara em 25/02, a decisão foi anulada em 14/05 e o jogo foi repetido em
    # 16/05 (1-2 de novo): o primeiro não vale (a tabela conta 26 jogos de cada clube)
    ("2025/26", "zsoed2026:222"): {"esp": "anulado", "sem_oficial": True,
                                   "motivo": "jogo de 23/01 dado 2-0 ao Atlabara em 25/02, decisão anulada em 14/05 e jogo "
                                             "repetido em 16/05 (\"award annulled May 14; replayed May 16\"): vale a "
                                             "repetição"},
    # 2025/26: "Bentiu City SC (Bentiu)  2-5 Holy Family FC (Rumbek)    annulled May 14; replayed May 16]": o texto à
    # direita é o fim da nota do jogo de cima (Atlabara x Kator); o leitor marcava este jogo como anulado
    ("2025/26", "zsoed2026:224"): {"esp": "", "motivo": "o \"annulled May 14; replayed May 16\" à direita da linha é o fim "
                                                        "da nota do jogo de cima (Atlabara x Kator): este jogo vale"},
}
ANULA_CLUBE: dict[str, tuple[str, str] | list[tuple[str, str]]] = {}
TABELAS_FORA: dict[tuple[str, str], str] = {}
EXPLICACOES: dict[str, list[str]] = {
    "2013": ["O ogol tem a edição como \"2012/13\" (vencedor Atlabara), sem jogos."],
    "2014": ["O ogol tem a edição como \"2013/14\" (vencedor Al-Malakia), sem jogos."],
    "2015": ["Final Atlabara x Al-Ghazala: a RSSSF dá 3-1, na página (com os autores: Peter Osman 2 e Khamis; Natalie "
             "Michael) e na lista de campeões; o ogol e o texto do artigo da Wikipédia fr (\"en remportant la finale du "
             "championnat 1-0 contre le Al Ghazala FC\") dão 1-0. Fica a RSSSF (sem terceira fonte)."],
    "2017": ["Final (26/11): a ordem dos gols da página é Alex Lomoro (0-1), Salah Abubakhar de pênalti (1-1, antes do "
             "intervalo) e Sammy Abuhrajfai aos 73' (2-1); os placares parciais saíram da linha dos autores "
             "(CONSERTA_TEXTO).",
             "Kuch x Tahrir de Yambio (16/11): a página dá 1-3 e anota \"also reported 1-2\"; a tabela do grupo A fecha "
             "com o 1-3, que fica.",
             "O ogol chama o Al-Merikh de Abyei de \"Abyei City\", com o código do Abyei City de 2019; a RSSSF dá "
             "\"Merikh FC (Abyeil)\", e os dois ficam separados (sem nota da RSSSF que os ligue)."],
    "2018": ["Final Al-Merikh de Juba x Al-Hilal de Wau (23/10): 1-1 e 5-6 nos pênaltis na RSSSF (e 6-5 na lista de "
             "campeões, do lado do Al-Hilal); o ogol dá 6-7 nos pênaltis. Fica a RSSSF.",
             "Os grupos \"A-A\" e \"A-B\" da página viram A1 e A2 (o leitor comum só aceita grupo de uma ou duas letras); "
             "o desempate do A2 (Young Stars de Torit 4-2 Lizira Super Star, empatados em tudo) e a final do grupo A "
             "(Al-Merikh de Juba 2-2 Young Stars, 4-1 nos pênaltis) são fases à parte.",
             "A tabela do grupo A1 é a da página (\"Table (missing result Oct 17)\": Nile City x Al-Gadesia não tem "
             "resultado); a do grupo B não tem os gols de Salam de Kuajok x Zalan (\"lt\", 16/10)."],
    "2019": ["O ogol tem Tiger de Kuajok 0-0 Aweil United em 30/05, que a RSSSF dá sem resultado (\" - \"); a tabela do "
             "grupo B da RSSSF não conta o jogo (Tiger e Aweil United com 3 jogos), e ele fica de fora (o ogol põe 0-0 "
             "em jogos sem resultado, como na com-1).",
             "O ogol chama o Aweil United de \"Aweil Star\", com o código do Aweil Star de 2017; a RSSSF diz \"Aweil "
             "United FC (Aweil) [aka 22 Brothers FC]\", e o Aweil United fica separado do Aweil Star."],
    "2024": ["O ogol não tem a edição. A lista do artigo en \"South Sudan National League\" pula de 2023 para \"2024/25 "
             "(Not held)\"; a RSSSF (com os 24 jogos) e a Wikipédia fr dão o El-Merriekh de Bentiu (decisão do "
             "Guilherme, 24/12: a edição entra)."],
    "2025": ["O ogol tem a edição como \"2025/26\" (208255, vencedor Jamus), sem jogos; não tem a 2024 nem a 2025/26 de "
             "verdade. A tabela do artigo en \"2024–25 South Sudan Premier League\" (que cita a RSSSF) é igual à da RSSSF."],
    "2025/26": ["A lista do artigo en \"South Sudan National League\" dá o \"Super Stare FC Bor\" em 2025/26: é a National "
                "League de 2026, hoje a 2ª divisão (a RSSSF dá o Super Star de Bor subindo para a Premier League); na 1ª "
                "divisão, a RSSSF, o en \"South Sudan Premier League\" e o fr dão o El-Merriekh de Bentiu. A tabela do "
                "artigo en da temporada parou em 11/03/2026 (20 rodadas) e não é usada.",
                "Bentiu City x Kator (05/10): 3-5 em campo, dado 2-0 ao Bentiu City (o Kator escalou 6 estrangeiros); "
                "Koryom 0-3 Jamus (03/12): abandonado no 1º tempo com o Koryom com 6 jogadores, o placar valeu; Lion "
                "Hunters x Kator (18/03): abandonado pela chuva a 0-0 e jogado de novo em 19/03 (0-0)."],
}
