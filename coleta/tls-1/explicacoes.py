"""Correções e casos especiais da Primeira Divisão de Timor-Leste (tls-1), com a prova de cada um.

- CONSERTA_TEXTO: o texto da página da RSSSF arrumado antes da leitura (notas partidas em duas linhas, data com o mês
  trocado): chave (temporada, nº) -> (texto da página, texto corrigido, motivo). Nenhum muda placar ou número.
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube", "motivo"}
  (nenhum).
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam, ou entre as fontes (explicadas), por temporada
  (a chave "temporada#assunto" para uma segunda nota).
- TEXTO_TEMPORADA: a nota da edição (formato, desistências, o que ficou de fora).
- CAMPEAO: o campeão da lista da RSSSF trocado: temporada -> (campeão, motivo) (nenhum).
- DIVERGENCIA: um jogo em que as fontes discordam sem prova para corrigir (fica a RSSSF): chave (temporada, data,
  mandante, visitante) -> a nota que vai na observação do jogo.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2023", 1): ("Benfica Laulara     awd Karketu             [awarded 0-5, Benfica dns; Benfica\n"
                  "[Apr 23]                                     had 3 points deducted]",
                  "Benfica Laulara     awd Karketu             [awarded 0-5, Benfica dns; Benfica had 3 points deducted]\n"
                  "[Apr 23]",
                  "a nota do Benfica Laulara x Karketu Dili (dado 0-5) continua na linha da data seguinte, \"[Apr 23]\""),
    ("2026", 1): ("[Jan 21]\nDIT                 1-2 Emmanuel",
                  "[Jun 21]\nDIT                 1-2 Emmanuel",
                  "a data da 3ª rodada vem como \"[Jan 21]\" entre \"[Jun 20]\" e \"[Jun 27]\"; a temporada foi de maio a "
                  "julho de 2026, e o ogol dá o DIT x Emmanuel (1-2) em 21/06/2026"),
}
OGOL_CORRIGE: dict = {}
CAMPEAO: dict = {}
DIVERGENCIA: dict = {
    ("2017", "2017-07-01", "Boavista Timor-Leste", "Cacusan"):
        "divergência: a matriz da Wikipédia dá o mando ao Cacusan (Cacusan 2-3 Carsae); a RSSSF e o ogol dão o Carsae "
        "em casa, como no 1-1 de 04/03 (o mesmo mando nos dois jogos do par); a Wikipédia de dá também Cacusan 2:3 "
        "Carsae em 01/07 (Maliana), citando a postagem da LFA, e a fr (matriz) dá Carsae 3-2 Cacusan e Cacusan 1-1 "
        "Carsae; as fontes não fecham; fica a RSSSF (a confirmar)",
    ("2026", "2026-06-27", "Emmanuel", "Aitana"):
        "divergência: o ogol e o transfermarkt dão o mando ao Aitana (Aitana 1-1 Emmanuel, em 27/06); a RSSSF e a "
        "Wikipédia pt (o \"footballbox\" do jogo, com o relatório da LFTL no Facebook) dão o mando ao Emmanuel; o "
        "artigo da temporada na Wikipédia en não tem a matriz de resultados; fica a RSSSF (a confirmar; procurado de novo "
        "em 02/01/2027)",
}
TABELA_RSSSF: dict = {
    "2016": "a tabela da Wikipédia dá a Académica de Dili com 18-17 nos gols e o Ponta Leste com 16-18; os jogos da RSSSF, "
            "que o ogol dá iguais (56 de 56), somam 17-16 e 17-19, como a tabela da RSSSF; a matriz de resultados da "
            "Wikipédia tem só 24 dos 56 placares (os 24 iguais à RSSSF)",
    "2018": "a matriz da Wikipédia troca o mando dos dois jogos entre a Académica de Dili e o Ponta Leste (Académica 1-5 "
            "Ponta Leste e Ponta Leste 1-2 Académica); a RSSSF e o ogol dão Académica 2-1 Ponta Leste (07/06) e Ponta Leste "
            "5-1 Académica (26/07), e a tabela da Wikipédia é igual à da RSSSF: o erro é da matriz",
    "2017": "a RSSSF e o ogol dão o Carsae (hoje Boavista Timor-Leste) em casa nos dois jogos contra o Cacusan (1-1 em "
            "04/03 e 3-2 em 01/07), e a matriz da Wikipédia dá o segundo como Cacusan 2-3 Carsae; com o mando da "
            "Wikipédia, cada clube teria 7 jogos em casa (com o da RSSSF, o Carsae tem 8 e o Cacusan 6); sem prova, fica "
            "a RSSSF (a confirmar; os jogos eram em campo neutro: a Wikipédia de dá Maliana e Baucau); a Wikipédia de "
            "concorda com a en (Carsae 1:1 Cacusan em 04/03 e Cacusan 2:3 Carsae em 01/07), e a fr põe o mando ao "
            "contrário nos dois jogos (Cacusan 1-1 Carsae e Carsae 3-2 Cacusan) (procurado em 30/12/2026)",
    "2019": "a matriz da Wikipédia dá Ponta Leste 3-1 Karketu Dili; a RSSSF e o ogol dão 1-2 (10/08), e a tabela da "
            "Wikipédia é igual à da RSSSF: o erro é da matriz",
    "2025": "a matriz da Wikipédia dá AS Marca 1-2 Porto Taibesse (o mando ao contrário); a RSSSF e o ogol dão Porto "
            "Taibesse 2-1 AS Marca (06/07); o ogol dá o mando ao contrário em dois jogos (Ponta Leste 0-2 Académica de Dili, "
            "14/06, e Benfica Laulara 0-1 Assalam, 15/06), e a RSSSF e a matriz da Wikipédia concordam: fica a RSSSF; a "
            "matriz não tem o Porto Taibesse 2-1 Ponta Leste (12/07)",
}
TEXTO_TEMPORADA = {
    "2016": "a primeira Primeira Divisaun da Liga Futebol Amadora (LFA), em turno e returno com 8 clubes, de fevereiro "
            "a julho de 2016, todos os jogos no Estádio Municipal de Dili; a Faze Apuramentu (dezembro de 2015 a janeiro "
            "de 2016: 21 clubes em 4 grupos, os 2 primeiros de cada grupo para a Primeira Divisaun e os outros para a "
            "Segunda) fica de fora (é a qualificação, como a repescagem); a RSSSF chama a temporada de \"2015/16\"; o "
            "campeão ficou no saldo e nos gols pró (Benfica Laulara 21 pontos, +4, 22 gols; Karketu Dili 21 pontos, +4, "
            "18 gols)",
    "2017": "turno e returno com 8 clubes (fevereiro a setembro de 2017)",
    "2018": "turno e returno com 8 clubes (março a julho de 2018); o Carsae passou a se chamar Boavista FC Timor-Leste",
    "2019": "turno e returno com 8 clubes (abril a setembro de 2019); o Boavista x Lalenok United de 11/08 foi "
            "abandonado aos 68' (1-1) e os 22' que faltavam foram jogados em 14/08 (2-1, o placar final); em 15/08/2020 "
            "a LFA passou a se chamar Liga Futebol Timor-Leste (LFTL)",
    "2021": "turno único com 7 clubes (novembro e dezembro de 2021), todos os jogos no Estádio Municipal de Dili; o "
            "Boavista Timor-Leste desistiu antes do começo (RSSSF: \"withdrew\"), e o clube de cada rodada sem jogo "
            "folgou; 2020 não teve liga (a Copa FFTL, uma copa, no lugar)",
    "2023": "turno único com 9 clubes (fevereiro a abril de 2023); o Lalenok United desistiu antes do começo (RSSSF: "
            "\"withdrew\"); o Benfica Laulara não foi ao jogo da última rodada contra o Karketu Dili (dado 0-5), perdeu "
            "3 pontos e foi rebaixado como punição a mais, mas o rebaixamento foi revogado depois (o ogol também dá o 0-5); 2022 não teve "
            "liga; o artigo da temporada na Wikipédia en não existe; o da Wikipédia de (\"Liga Futebol Amadora Primeira Divisão 2023\") dá os 36 jogos com a data e o placar iguais aos do pacote (o Benfica Laulara x Karketu Dili em nota: o não comparecimento), conferido em 30/12/2026",
    "2025": "turno único com 10 clubes (maio a agosto de 2025); o desempate dos clubes com os mesmos pontos é o confronto "
            "direto (RSSSF: os números entre colchetes da tabela); a Atlético Ultramar/Coração passou a se chamar "
            "Coração FC; 2024 não teve liga (a Copa FFTL no lugar)",
    "2026": "turno único com 10 clubes (maio a julho de 2026); o Aitana x Porto Taibesse de 23/05 foi interrompido no "
            "intervalo pela chuva (0-0) e o 2º tempo foi jogado em 24/05 (0-0, o placar final); o Porto Taibesse e o Coração "
            "empataram nos pontos (10) e no confronto direto (2-2; RSSSF: \"[2-2]\"), e o Porto Taibesse ficou à frente "
            "pelo saldo",
}
# a nota do jogo abandonado e completado depois (o resto do jogo, noutro dia): (temporada, mandante, visitante) -> nota
COMPLETADO = {
    ("2019", "Boavista Timor-Leste", "Lalenok United"):
        "abandonado em 11/08/2019 aos 68', com 1-1 (RSSSF: \"abandoned at 1-1 in 68'\"); os 22' que faltavam foram "
        "jogados em 14/08 (RSSSF: \"[remaining 22']\"); o placar é o final",
    ("2026", "Aitana", "Porto Taibesse"):
        "interrompido no intervalo em 23/05/2026, com 0-0, pela chuva (RSSSF: \"abandoned at 0-0 at half-time due to "
        "heavy rain\"); o 2º tempo foi jogado em 24/05 (RSSSF: \"[second half]\"); o placar é o final, e o ogol dá o jogo "
        "em 24/05",
}
