"""Correções e casos especiais da Philippines Football League (phi-1), com a prova de cada um.

- CONSERTA_TEXTO: o texto da página da RSSSF arrumado antes da leitura (notas partidas em duas linhas que se misturam
  com a data ou com o jogo de baixo, e a linha do clube que desistiu): chave (temporada, nº) -> (texto da página, texto
  corrigido, motivo). Nenhum muda placar ou número.
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube", "motivo"}.
- AWD: jogos decididos fora de campo que a fonte não marca: chave (temporada, mandante, visitante) -> {"gm", "gv",
  "campo", "motivo"}.
- JOGO_CORRIGE: jogos com placar, mando ou data errados numa fonte: chave (temporada, data, mandante, visitante) ->
  {campos que mudam, "motivo"}; sem campo a mudar, só a observação com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam, ou entre as fontes (explicadas), por temporada
  (a chave "temporada#assunto" para uma segunda nota).
- TEXTO_TEMPORADA: a nota da edição (formato, abandonos, desistências).
- CAMPEAO: o campeão da lista da RSSSF trocado: temporada -> (campeão, motivo) (nenhum na PFL).
- DIVERGENCIA: um jogo em que as fontes discordam sem prova para corrigir (fica a RSSSF): chave (temporada, data,
  mandante, visitante) -> a nota que vai na observação do jogo.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2018", 1): ("JPV               awd Davao Aguilas     [awarded 0-3; match not played due to\n"
                  "[Jun 10]                                 adverse weather and unplayable pitch]",
                  "JPV               awd Davao Aguilas     [awarded 0-3; match not played due to adverse weather and "
                  "unplayable pitch]\n[Jun 10]",
                  "a nota do JPV x Davao Aguilas (dado 0-3) continua na linha da data seguinte, \"[Jun 10]\", e o resto "
                  "da nota virava o título da rodada (os jogos de baixo perdiam o número da rodada)"),
    ("2022/23", 1): (" -.United City FC                 withdrew at halfway stage;\n"
                     "   record at withdrawal:          12   7  3  2  27-13  24",
                     " -.United City FC                 12   7  3  2  27-13  24  withdrew at halfway stage",
                     "a linha do United City (desistiu na metade; \"record at withdrawal: 12 7 3 2 27-13 24\") vem em duas "
                     "linhas, com os números na de baixo: fica numa linha só, com os mesmos números"),
    ("2024/25", 1): ("Loyola              awd Davao Aguilas       [awarded 0-3; cancelled for\n"
                     "Maharlika Taguig    1-4 Stallion Laguna      undisclosed reasons]",
                     "Loyola              awd Davao Aguilas       [awarded 0-3; cancelled for undisclosed reasons]\n"
                     "Maharlika Taguig    1-4 Stallion Laguna",
                     "a nota do Loyola x Davao Aguilas (dado 0-3) continua ao lado do jogo de baixo"),
}
OGOL_CORRIGE: dict = {}
AWD: dict = {}
JOGO_CORRIGE: dict = {}
AWD_SEM_GOLS: set = set()
CAMPEAO: dict = {}
# divergências de um jogo entre as fontes, sem correção (fica a RSSSF): (temporada, data, mandante, visitante) -> nota
DIVERGENCIA: dict = {
    ("2019", "2019-08-03", "United City", "Kaya-Iloilo"):
        "divergência: a matriz da Wikipédia dá 2-0; o ogol dá 1-0, como a RSSSF",
    ("2019", "2019-09-18", "Kaya-Iloilo", "United City"):
        "divergência: a matriz da Wikipédia dá 0-1 (o ogol não tem o jogo); com o 2-0 do jogo de 03/08 os gols do par "
        "somam o mesmo, então a tabela não decide; fica a RSSSF",
    ("2022/23", "2023-02-26", "Mendiola 1991", "Kaya-Iloilo"):
        "divergência: a matriz da Wikipédia dá o mando ao Kaya-Iloilo (Kaya-Iloilo 4-0 Mendiola 1991) e o 6-1 do returno ao "
        "Mendiola 1991 (Mendiola 1991 1-6 Kaya-Iloilo); o ogol não tem a temporada, e o transfermarkt (PFL1, 2022) põe "
        "o Kaya-Iloilo em casa nos dois jogos e os dois em 30/04/2023, o que não desempata (num campeonato de quatro "
        "turnos cada clube recebe duas vezes); fica a RSSSF (fechado por falta de prova, D-266; PHI1-002)",
    ("2022/23", "2023-04-30", "Kaya-Iloilo", "Mendiola 1991"):
        "divergência: a matriz da Wikipédia dá Mendiola 1991 1-6 Kaya-Iloilo (o mando ao contrário); o ogol não tem a "
        "temporada, e o transfermarkt põe o Kaya-Iloilo em casa nos dois jogos, o que não desempata; fica a RSSSF "
        "(fechado por falta de prova, D-266; PHI1-002)",
    ("2024/25", "2024-11-23", "Maharlika", "Cebu FC"):
        "divergência: o ogol e o transfermarkt (PFL1, 2024) dão o Cebu FC em casa (Cebu FC 1-0 Maharlika) e põem o Cebu "
        "em casa também no returno (16/03/2025, 3-0), o que não fecha num turno e returno; a RSSSF e a matriz da Wikipédia "
        "(\"match_MAH_DHC=0–1\", \"match_DHC_MAH=3–0\") dão o mando ao Maharlika: fica a RSSSF (PHI1-001)",
    ("2025/26", "2026-02-25", "Philippine Army", "Tuloy"):
        "divergência: o ogol dá o mando ao Tuloy (Tuloy 2-2 Philippine Army) e põe o Tuloy em casa nos dois jogos da fase "
        "regular; a RSSSF e a matriz da Wikipédia dão o mando ao Philippine Army",
}
TABELA_RSSSF: dict = {
    "2019": "a tabela da Wikipédia dá o Philippine Air Force com 18-85 nos gols; os jogos da RSSSF e a própria matriz da "
            "Wikipédia somam 18-86, como a tabela da RSSSF; os dois placares do United City x Kaya-Iloilo da matriz da "
            "Wikipédia (2-0 e 0-1) divergem da RSSSF (1-0 e 0-2; o ogol confirma o 1-0), com os mesmos gols no par",
    "2022/23": "a matriz da Wikipédia troca o mando dos dois jogos do returno entre o Mendiola 1991 e o Kaya-Iloilo (os "
               "placares são os mesmos, do lado de cada clube); sem o ogol (a edição dele está vazia), fica a RSSSF",
    "2024": "a matriz da Wikipédia diverge em 5 placares (Cebu FC 4-0 Loyola, Cebu FC 5-0 Philippine Air Force, "
            "Aguilas-UMak 5-0 Don Bosco Garelli United, Cebu FC 1-0 Aguilas-UMak e Philippine Army 0-1 Maharlika); o ogol "
            "dá os 105 jogos iguais à RSSSF, e a tabela da Wikipédia é igual à da RSSSF: os erros são da matriz",
    "2024/25": "a matriz da Wikipédia diverge em 2 placares (Philippine Youth National Team 2-1 Mendiola 1991 e One Taguig "
               "4-0 Philippine Youth National Team), que o ogol dá iguais à RSSSF; o ogol dá o Maharlika x Cebu FC de "
               "23/11/2024 com o mando trocado, e a RSSSF e a Wikipédia concordam: fica a RSSSF",
    "2025/26": "a matriz da Wikipédia diverge em 8 placares (Mendiola 1991 0-9 Cebu FC, Tuloy 1-6 Kaya-Iloilo, Don Bosco "
               "Garelli United 9-1 Philippine Army, Stallion Laguna 1-1 One Taguig, One Taguig 3-0 Don Bosco Garelli "
               "United, Philippine Army 1-7 Don Bosco Garelli United, One Taguig 2-1 Stallion Laguna e Stallion Laguna 2-2 "
               "Aguilas-UMak), que o ogol dá iguais à RSSSF; a tabela da Wikipédia dá o Mendiola 1991 com 21-109 no grupo "
               "de classificação, e os jogos (RSSSF e ogol) somam 21-110, como a RSSSF",
}
TEXTO_TEMPORADA = {
    "2017": "a primeira PFL, em quatro turnos (28 rodadas, 8 clubes) e a Final Series dos 4 primeiros (semifinais em ida e "
            "volta, disputa do 3º lugar e final, em dezembro); o campeão é o da final, o Ceres-Negros (hoje United City); "
            "o 1º da fase regular foi o Meralco Manila (hoje Loyola), que ficou em 3º; o ogol tem só a Final Series (5 jogos; "
            "falta a disputa do 3º lugar)",
    "2018": "cinco turnos (25 rodadas, 6 clubes) sem playoff; o Meralco Manila e o Ilocos United não entraram; o Global "
            "Cebu não foi a 5 jogos (dados 3-0 ao adversário) e o JPV Marikina x Davao Aguilas não foi jogado (campo sem "
            "condições; dado 0-3 ao JPV)",
    "2019": "quatro turnos (24 rodadas, 7 clubes); o Global Cebu (que se dizia Global Makati) não jogou 6 jogos (2 em junho "
            "e os 4 que faltavam depois da derrota de 25/09): a RSSSF presume a derrota por 0-3 nos seis (\"presumably awarded\"; não houve tabela "
            "oficial depois de agosto) e a tabela da RSSSF e a da Wikipédia contam os seis assim; a Philippine Premier "
            "League de 2019, que a substituiria e foi abandonada depois de dois jogos, não entra",
    "2020": "turno único em bolha no centro de treinamento da federação em Carmona (Cavite), de 28/10 a 09/11/2020, por "
            "causa da covid-19; o Mendiola x Stallion Laguna não foi jogado (tufão Ulysses) e foi dado como empate sem "
            "gols (\"awarded 0-0\"); 2021 não teve PFL",
    "2022/23": "quatro turnos com 7 clubes (agosto de 2022 a junho de 2023); o United City desistiu na metade (12 jogos; "
               "os resultados dele valem para os adversários, e os jogos que faltavam não foram jogados) e o Azkals "
               "Development Team saiu em 23/05/2023, com os 6 jogos que faltavam dados 0-3 contra ele; a RSSSF põe os "
               "dois fora da classificação (\"-.\")",
    "2024": "turno único com 15 clubes (abril a julho de 2024); os 5 últimos não foram readmitidos",
    "2024/25": "turno e returno com 10 clubes (setembro de 2024 a abril de 2025); o campeão é o 1º da fase regular; a "
               "Final Series dos 4 primeiros (abril e maio de 2025) vale uma vaga na Shopee Cup e é outra competição "
               "(RSSSF: \"the champions and the qualifiers for the AFC club competitions are determined in the regular "
               "season\"): não entra; o United City desistiu antes do começo",
    "2025/26": "turno e returno com 11 clubes (fase regular, 22 rodadas) e depois os 6 primeiros na Final Series e os 5 "
               "últimos no grupo de classificação, cada um em turno único, com os pontos da fase regular; o campeão é o "
               "1º da Final Series",
}
