"""Correções e explicações da coleta da 1ª divisão do Suriname, edição a edição (entram no relatório).

- EXTRAS: jogos que a página traz em texto corrido (o leitor não pega) e entram à mão, com a fonte.
- CONSERTA_TEXTO: erros de digitação da página da RSSSF: (página, linha) -> (trecho, troca, motivo).
- CORRIGE: jogo lido -> correção, com o motivo. Chave: (temporada, "página:linha").
- TABELAS_FORA: tabelas da página que não são da edição: (temporada, "página:linha") -> motivo.
- EXPLICACOES: o que o relatório diz de cada edição (divergências que ficam, decisões).
"""
from __future__ import annotations

EXTRAS: dict[str, list[dict]] = {}
_CRUZ61 = ("tabela de confrontos do primeiro turno de 1961, em triângulo e sem o mando de campo (não dá para dizer quem "
           "jogou em casa): fica fora da leitura; a edição fica incompleta")
_TRANSVAAL26 = ("Transvaal 2025/26: 8 V, 6 E, 10 D (a página dá 8-5-10, que soma 23 jogos; os 24 jogos do pacote e os 30 "
               "pontos dão 8-6-10; SUR1-002)")
_NOTA55 = ("1955/56: nota partida em linhas ao lado de outras (das datas e de outro jogo): junta na linha do jogo e a data e o "
           "jogo de baixo ficam limpos (RC5-069)")
CONSERTA_TEXTO: dict[tuple[str, int], tuple[str, str, str]] = {
    ("suri55", 101): ("[annulled after protest Voorwaarts, but replay",
                      "[annulled after protest Voorwaarts; replayed Feb 3, 1956, as it was relevant for first place]", _NOTA55),
    ("suri55", 102): ("[Jun 12]                                 only if relevant for first or last place, which", "[Jun 12]", _NOTA55),
    ("suri55", 103): ("Transvaal          eventually was the case; replay Feb 3, 1956]", "Transvaal", _NOTA55),
    ("suri55", 123): ("[as Billiton showed with 9 players only,", "[as Billiton showed with 9 players only, Robinhood also played with 9]",
                      _NOTA55),
    ("suri55", 124): ("[Aug 14]                                 Robinhood also played with 9]", "[Aug 14]", _NOTA55),
    ("suri2026", 33): ("24   8  5 10  31-32", "24   8  6 10  31-32", _TRANSVAAL26),
    ("suri2026", 354): ("24   8  5 10  31-32", "24   8  6 10  31-32", _TRANSVAAL26),
    ("suri61", 39): ('Cross-Table First Half Season:', "", _CRUZ61),
    ("suri61", 41): ('Cor DeS Leo MVV NAK Rob Son Tra Voo', "", _CRUZ61),
    ("suri61", 42): ('Coronie Boys xxx 4-2 2-2 6-1 1-1 3-2 0-0 0-0 3-2', "", _CRUZ61),
    ("suri61", 43): ('De Ster          xxx 1-1 1-4 3-5 1-3 1-4 1-5 1-3', "", _CRUZ61),
    ("suri61", 44): ('Leo Victor           xxx 3-2 3-2 3-0 2-3 1-1 3-1', "", _CRUZ61),
    ("suri61", 45): ('M.V.V.                   xxx 1-1 1-0 2-1 0-1 2-3', "", _CRUZ61),
    ("suri61", 46): ('N.A.K.S.                     xxx 0-0 1-3 1-3 2-2', "", _CRUZ61),
    ("suri61", 47): ('Robinhood                        xxx 2-0 0-2 2-2', "", _CRUZ61),
    ("suri61", 48): ('Sonny Boys                           xxx 0-2 3-4', "", _CRUZ61),
    ("suri61", 49): ('Transvaal                                xxx 0-2', "", _CRUZ61),
    ("suri61", 50): ('Voorwaarts                                   xxx', "", _CRUZ61),
    # 2004/05: na tabela final (repetida no fim da página), o Randjiet Boys com 7 + 4 + 12 = 23 jogos em 26; os 25 pontos
    # (7 vitórias e 4 empates) e os 26 jogos dão 15 derrotas
    ("suri05", 26): ("11. Randjiet Boys     26  7  4 12 28-46 25", "11. Randjiet Boys     26  7  4 15 28-46 25",
                     "erro de digitação na tabela final: 12 derrotas em vez de 15 (26 jogos, 7 vitórias, 4 empates, 25 pontos)"),
    ("suri05", 508): ("11. Randjiet Boys     26  7  4 12 28-46 25", "11. Randjiet Boys     26  7  4 15 28-46 25",
                      "o mesmo erro na tabela repetida no fim da página"),
    # 1963/64: a frase no título da tabela ("includes match Jun 16 as 1-0 and match Aug 25 as 1-1") era lida como jogo
    ("suri63", 158): ("Reported Table (Dec 16; includes match Jun 16 as 1-0 and match Aug 25 as 1-1):", "Reported Table (Dec 16):",
                      "a frase do título da tabela («as 1-0», «as 1-1») era lida como jogo; a tabela é parcial (fica fora da conferência)"),
    # 2001/02: Voorwaarts x Inter Moengotapoe abandonado com 1-0 e completado depois (1-0): um jogo só, com a nota
    ("suri01", 134): ("Voorwaarts  1-0  Inter Moengotapoe abandoned at", "",
                      "Voorwaarts x Inter Moengotapoe, abandonado com 1-0 na rodada 11, teve o resto jogado depois (também 1-0): "
                      "fica um jogo só, o da linha 137"),
    ("suri01", 137): ("Voorwaarts        - Inter Moengotapoe 1-0 (rest of cancelled match,",
                      "Voorwaarts  1-0  Inter Moengotapoe  [abandoned at 1-0, rest of the match played later; Inter 3 points deducted]",
                      "a nota do jogo, em duas linhas, vai para colchetes ao lado do jogo"),
    ("suri01", 138): ("Inter 3 points deducted)", "", "a segunda linha da nota foi para a linha 137"),
    # 2009/10: a nota do jogo Inter Moengotapoe x WBC (linhas 174 a 177) continua ao lado dos jogos de baixo; o leitor tomava
    # Jai Hanuman 0-4 Robinhood por anulado
    ("suri2010", 176): ("was annulled and WBC 3 points deducted;", "",
                        "continuação da nota do jogo Inter Moengotapoe x WBC (o resultado deste foi anulado e depois mantido na "
                        "apelação): o leitor tomava Jai Hanuman 0-4 Robinhood por anulado"),
    ("suri2010", 177): ("result reinstated after appeal]", "", "continuação da nota do jogo Inter Moengotapoe x WBC"),
}
CORRIGE: dict[tuple[str, str], dict] = {
    # RC5-201: "Cup Tournament 1992 / Known result [Feb 9, 1992] / Robinhood drw Santos [7-8 pen]" vem depois da tabela da liga
    # de 1991/92: é jogo da copa (o Santos foi promovido e não jogou a liga); entrou quando o comum passou a ler o "drw"
    ("1991/92", "suri91:39"): {"descartar": True, "motivo": "jogo da Cup Tournament 1992, não da liga (RC5-201)"},
    # RC5-117: "Ajax awd Transvaal [annulled; awarded 5-0, Transvaal dns]": o Transvaal desistiu e todos os resultados dele
    # foram anulados ("-.Transvaal withdrew; all results annulled"); o 5-0 dado ao Ajax também (a tabela final não o conta)
    # (RC5-161: sem o placar dado, gm_of/gv_of, a observação não diz "decidido fora de campo" de uma decisão desfeita)
    ("1926", "suri26:54"): {"esp": "anulado", "gm_of": None, "gv_of": None,
                            "motivo": "o 5-0 dado ao Ajax foi anulado com os outros resultados do Transvaal, que "
                                      "desistiu («all results annulled»): fica fora da soma"},
    ("1958", "suri58:17"): {"descartar": True, "motivo": "amistoso: a liga começou com dois amistosos entre os campeões e vices "
                                                         "da 1ª e da 2ª divisão de 1957/58 (Voorwaarts x Robinhood)"},
    ("1958", "suri58:18"): {"descartar": True, "motivo": "amistoso de abertura entre clubes da 2ª divisão (Coronie Boys x Rio Boys)"},
    ("1946", "suri46:17"): {"descartar": True, "motivo": "jogo de homenagem (\"Erewedstrijd\") do M.V.V. contra a seleção da "
                                                         "S.V.B. (\"S.V.B. XI\"): não é da liga"},
    ("1950/51", "suri51:134"): {"descartar": True, "motivo": "jogo de homenagem (\"Erewedstrijd\") do Transvaal contra a seleção "
                                                             "da S.V.B. (\"S.V.B. XI\"): não é da liga"},
    ("1985/86", "suri85:54"): {"descartar": True, "motivo": "a página não sabe quem foi o adversário do Robinhood (\"Santos or "
                                                            "S.N.L.\")"},
    ("1985/86", "suri85:56"): {"descartar": True, "motivo": "a página não sabe quem foi o adversário do Robinhood (\"S.N.L. or "
                                                            "Santos\")"},
    ("2004/05", "suri05:433"): {"descartar": True, "motivo": "Young Rhythm 0-2 Leo Victor aparece duas vezes na rodada 21 (29 e 30 "
                                                             "de abril); a tabela conta um jogo só"},
}
_PERIODO = "tabela de um período (o campeonato de 2025/26 teve três, de nove rodadas cada); a classificação é a soma, na tabela final"
TABELAS_FORA: dict[tuple[str, str], str] = {
    ("2025/26", "suri2026:128"): _PERIODO, ("2025/26", "suri2026:226"): _PERIODO, ("2025/26", "suri2026:332"): _PERIODO,
}
EXPLICACOES: dict[str, list[str]] = {
    "1926": ["o empate Blauw-Wit x M.V.V. de 7 de novembro não tem placar na página (\"drw\"): entra como empate sem placar "
             "conhecido (a tabela o conta; revisão de 24/12)",
             "Excelsior e Transvaal desistiram e tiveram todos os resultados anulados (o 5-0 dado ao Ajax sobre o Transvaal "
             "também): ficam no fim, sem números e sem a marca de rebaixado, pois foram readmitidos em abril de 1927 (RC5-117)"],
    "1932": ["Cicerone e Transvaal com dois gols de diferença entre os jogos e a tabela: a página dá Transvaal 1-5 Cicerone e a "
             "tabela conta o jogo como 1-3"],
    "1935": ["a vitória do Cicerone sobre o M.V.V. não tem placar na página (\"bt\"): entra como vitória sem placar conhecido; "
             "a página avisa que faltam os gols de um jogo do Cicerone e de um do M.V.V."],
    "1950/51": ["P.V.V. sem a marca de rebaixado: perdeu a repescagem para o Xerxes, que subiu, mas a página diz que «P.V.V. "
                "remained at the top level» (joga 1952; RC5-114)"],
    "1955/56": ["Robinhood com a linha da Top Final Table (8 J, 6-1-1, 39-8, 13 pts) e não a da tabela de 05/06; Billiton "
                "rebaixado pela frase «Billiton S.C., N.A.K.S. and P.V.V. relegated» (RC5-118)"],
    "1956": ["sem vice: a lista da RSSSF só dá o campeão e a única tabela é a do meio do campeonato («at halfway stage»), que "
             "fica como ordem dos 6, com essa observação (RC5-116)"],
    "1962": ["Coronie Boys com a punição de 2 pontos da página («walking off with 15 minutes left to play»): 15 pts, 4º, e o "
             "Voorwaarts 3º, como na tabela de 03/12 (RC5-119); o último jogo, Leo Victor x Coronie Boys (09/12), não tem resultado"],
    "1976/77": ["Robinhood com a linha da Top Final Table (18 J, 15-1-2, 60-9, 31 pts); os outros na ordem da tabela de 21/03, só "
                "com jogos e pontos (RC5-115)"],
    "1977/78": ["os 4 do Championship Playoff pela tabela final dele (Voorwaarts, Transvaal, Robinhood, M.V.V.); os outros 6 pelas "
                "tabelas de 10/01 dos dois grupos da 1ª fase, por pontos; Coronie Boys e Paloeloe rebaixados (RC5-115)"],
    "2006/07": ["Walking Bout Company e Jai Hanuman com um gol a mais para cada lado na tabela do que nos dois jogos entre eles "
                "(1-0 e 3-1 na página)"],
}

# linha da classificação que o leitor de tabelas não lê inteira (ponto negativo): (temporada, clube) -> números da página
# (RC5-065: suri61 " 9.De Ster  16  0  1 15  16-72  -1  [-2]  Relegated")
CLASSIFICACAO_CORRIGE: dict[tuple[str, str], dict] = {
    ("1961", "De Ster"): {"j": 16, "v": 0, "e": 1, "d": 15, "gp": 16, "gc": 72, "pts": -1, "ajuste": -2,
                          "obs": "[-2] Relegated", "fonte": "RSSSF (suri61, tabela final)"},
}

# rebaixado que a frase da página dá e o leitor comum não pega: (temporada, clube) -> fonte. "NB: Billiton S.C., N.A.K.S.
# and P.V.V. relegated" (suri55 l.179): a lista com vírgula antes do "and" só marca os dois últimos (RC5-118)
REBAIXADOS_OUTRAS_FONTES: dict[tuple[str, str], str] = {
    ("1955/56", "Billiton"): "RSSSF suri55 («NB: Billiton S.C., N.A.K.S. and P.V.V. relegated; no clubs promoted»)",
    ("1955/56", "N.A.K.S."): "RSSSF suri55 («NB: Billiton S.C., N.A.K.S. and P.V.V. relegated; no clubs promoted»)",
    ("1955/56", "P.V.V."): "RSSSF suri55 («NB: Billiton S.C., N.A.K.S. and P.V.V. relegated; no clubs promoted»)",
    # revisão de 24/12: na mudança para a Suriname Major League de 2024 ficaram só 10 clubes; o leitor comum marca só o Santos
    # (pela nota da repescagem); a página dá os quatro ("SNL, Slee Junior, Santos and Sunny Point ... were effectively relegated")
    ("2023", "S.N.L."): "RSSSF suri2023 («SNL, Slee Junior, Santos and Sunny Point (who had won promotion) were effectively relegated»)",
    ("2023", "Slee Junior"): "RSSSF suri2023 («SNL, Slee Junior, Santos and Sunny Point (who had won promotion) were effectively relegated»)",
}

# rebaixamento que a página marca (frase, linha da tabela ou repescagem) e depois desfaz: (temporada, clube) -> motivo.
# A marca sai da coluna situação e o motivo vai para a observação da linha.
_READMITIDOS26 = ("rebaixados pela desistência e readmitidos em abr/1927, por sugestão do campeão Ajax (suri26: «Excelsior and "
                  "Transvaal were relegated because of their withdrawals, but readmitted in Apr 1927»; os dois jogam 1928)")
NAO_REBAIXADOS: dict[tuple[str, str], str] = {
    ("1926", "Excelsior de Paramaribo"): _READMITIDOS26,   # RC5-117
    ("1926", "Transvaal de Paramaribo"): _READMITIDOS26,
    # RC5-114: perdeu a repescagem (1ª partida 5-4 para o Xerxes; a 2ª sem resultado), mas ficou na 1ª divisão
    ("1950/51", "P.V.V."): ("foi à repescagem com o Xerxes, que subiu, mas ficou na 1ª divisão (suri51: «Xerxes were promoted but "
                            "P.V.V. remained at the top level»; joga 1952)"),
    # revisão de 24/12: a tabela de 28/07 marca "-.M.V.V. withdrew Relegated", mas o campeonato foi anulado e "no relegation
    # took place, and M.V.V. were allowed to enter the Hoofdklasse in 1961" (suri60 l.64-70)
    ("1960", "M.V.V. de Paramaribo"): ("o campeonato de 1960 foi anulado e não houve rebaixamento; o M.V.V., que tinha desistido, "
                                       "voltou à 1ª divisão em 1961 (suri60: «no relegation took place, and M.V.V. were allowed "
                                       "to enter the Hoofdklasse in 1961»)"),
}

# edição só com parte dos jogos em que a página não diz quem foi o vice (a lista surichamp só dá o campeão e a única tabela
# é a do meio do campeonato): fica sem vice, e a ordem da tabela leva esta observação (RC5-116)
ORDEM_DO_MEIO: dict[str, str] = {
    "1956": "ordem do meio do campeonato (tabela «at halfway stage» da suri56); a página não diz quem foi o vice",
}
