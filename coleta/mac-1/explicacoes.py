"""Correções e casos especiais da liga de Macau, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação da página da RSSSF, corrigidos antes da leitura: chave (temporada, nº) -> (texto
  da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube", "motivo"}.
- JOGO_CORRIGE: jogos da RSSSF com o placar ou o mando errados: chave (temporada, data, mandante, visitante) -> {"gm",
  "gv", "mandante", "visitante" (os que mudam), "motivo"}.
- WO_SEM_GOLS: os W.O. que a RSSSF dá só com o vencedor ("lt", "bt") e que a tabela conta sem os gols: chave
  (temporada, mandante, visitante) -> motivo.
- DATA_CAIXA: as rodadas com a data errada na RSSSF e certa nas caixas de jogo da Wikipédia.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
- VICE: o vice que não sai da tabela: temporada -> (vice, motivo).
- PUNICAO: os pontos tirados ou dados na tabela, com o motivo: (temporada, clube) -> motivo.
- ARTILHEIROS: os artilheiros que a página da RSSSF dá (temporada -> [(jogador, clube, gols)]), só onde a lista da
  Wikipédia em inglês (Liga de Elite, "Top Goalscorers") confere (D-75); SEM_ARTILHEIRO: os que não conferem, com o
  motivo. A soma dos gols com autor não dá artilheiro (D-75: uma fonte só).
- REBAIXADO: a marca de rebaixado que muda em relação à coluna da tabela da RSSSF (só com prova): (temporada, clube) ->
  (rebaixado?, nota).
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2007/08", 1): ("Heng Tai      0-4 Vong Chiu 42, Cheang Kin Man 77]\n  [Iu Hok Man 20, 39, Sin Ka Iu \n",
                     "Heng Tai      0-4 Vong Chiu\n  [Iu Hok Man 20, 39, Sin Ka Iu 42, Cheang Kin Man 77]\n",
                     "o fim da linha dos autores do Heng Tai 0-4 Vong Chiu (11ª rodada, 05/04/2008) foi parar na linha "
                     "do jogo (\"Heng Tai 0-4 Vong Chiu 42, Cheang Kin Man 77]\" e, embaixo, \"[Iu Hok Man 20, 39, Sin Ka "
                     "Iu\"): juntos, são os 4 gols do Vong Chiu"),
}
_TROCA_2022 = ("o ogol de 2022 troca o Benfica de Macau e o CFB Macau em todos os jogos (o \"CFB Macau 6-0 Casa de "
               "Portugal\" de 15/01 é o \"Benfica 6-0 Casa de Portugal\" da RSSSF); a RSSSF e a matriz de resultados da "
               "Wikipédia (72 de 72 casas iguais) dão os jogos com os clubes no lugar")
OGOL_CORRIGE: dict = {
    ("2022", "CFB Macau"): {"clube": "Benfica de Macau", "motivo": _TROCA_2022},
    ("2022", "Benfica de Macau"): {"clube": "CFB Macau", "motivo": _TROCA_2022},
}
_MANDO_2024 = ("o mando dos dois jogos do Benfica de Macau com o Must IPO (Chao Pak Kei) no grupo do título está trocado na "
               "RSSSF (\"Chao Pak Kei 3-4 Benfica\" em 16/06 e \"Benfica 0-0 Chao Pak Kei\" em 27/07): o ogol (\"Benfica de "
               "Macau 4-3 Must IPO\" em 16/06 e \"Must IPO 0-0 Benfica de Macau\" em 27/07) e a matriz do grupo do título na "
               "Wikipédia (Benfica 4-3 na linha do Benfica; 0-0 na do Must IPO, fonte Soccerway) dão o Benfica como mandante "
               "em 16/06; o placar de cada data é o mesmo nas três fontes, e a tabela não muda")
JOGO_CORRIGE: dict = {
    ("2024", "2024-06-16", "Must IPO", "Benfica de Macau"): {"mandante": "Benfica de Macau", "visitante": "Must IPO", "gm": 4,
                                                             "gv": 3, "motivo": _MANDO_2024},
    ("2024", "2024-07-27", "Benfica de Macau", "Must IPO"): {"mandante": "Must IPO", "visitante": "Benfica de Macau", "gm": 0,
                                                             "gv": 0, "motivo": _MANDO_2024},
}
WO_SEM_GOLS: dict = {
    ("2006", "Kin Chong", "Vá Luen"): "W.O. (a RSSSF: \"Kin Chong lt Vá Luen\" na 16ª rodada e \"[*16] w/o goals rd 16\" "
                                      "na tabela, que conta a vitória do Vá Luen sem os gols)",
    ("2006", "MFA Development", "Vá Luen"): "W.O. (a RSSSF: \"Macao U-18 lt Vá Luen\" na 17ª rodada e \"[*17] w/o goals rd "
                                            "17\" na tabela, que conta a vitória do Vá Luen sem os gols)",
    ("2006", "Heng Tai", "Kuan Tai"): "W.O. (a RSSSF: \"Heng Tai bt Kuan Tai\" na 17ª rodada e \"[*17] w/o goals rd 17\" "
                                      "na tabela, que conta a vitória do Heng Tai sem os gols)",
}
# rodadas em que a data da RSSSF está errada e vale a da caixa de jogo da Wikipédia (o mesmo jogo, com o mesmo placar):
# temporada -> (da rodada, até a rodada, motivo)
DATA_CAIXA: dict = {
    "2016": (10, 10, "a RSSSF dá \"[Mar 20]\" aos 5 jogos da 10ª rodada, o mesmo dia da 9ª; o ogol e as caixas de jogo da "
                     "Wikipédia dão de 25 a 27/03/2016"),
}
TABELA_RSSSF: dict = {
    "2006": "a tabela da RSSSF dá à Polícia de Segurança Pública 37 gols contra e à seleção sub-18 (MFA Development) 23 gols "
            "pró, um a mais que os jogos dela (os dois jogos do par: Polícia 2-0 sub-18 na 2ª rodada e sub-18 2-4 Polícia "
            "na 11ª): um dos dois placares tem um gol a menos na lista, sem como saber qual (não há outra fonte de 2006: o "
            "ogol começa em 2007/08 e a Wikipédia em 2009); ficam os jogos da RSSSF, e a tabela dela fica em "
            "tabelas_publicadas",
    "2009": "a matriz de resultados da Wikipédia dá Hong Lok 3-4 Hoi Fan (a RSSSF e o ogol, 1-3 em 11/01) e Ka I 4-3 Vong "
            "Chiu (a RSSSF e o ogol, 2-1 em 28/02); a tabela da Wikipédia é igual à da RSSSF, que fecha com os jogos dela: "
            "erros da matriz",
    "2010": "o Ka I 3-0 Kuan Tai da 1ª rodada foi dado (\"awarded 3-0, originally 1-1\"); a matriz e a tabela da Wikipédia "
            "contam o 1-1 de campo (o Ka I com 7-2-0 e o Kuan Tai com 0-5-4); fica o placar dado, que fecha a tabela da "
            "RSSSF",
    "2017": "a tabela da Wikipédia dá ao Benfica de Macau 6 gols contra (7 na RSSSF) e à Polícia de Segurança Pública 16-49 "
            "(11-42 na RSSSF); a tabela da RSSSF fecha com os jogos dela, e o ogol dá os mesmos placares em 89 de 90 jogos: "
            "erros da Wikipédia",
    "2018": "a caixa de jogo da Wikipédia de 05/05 dá Chao Pak Kei (Must IPO) 2-2 Hang Sai; a RSSSF e o ogol dão 10-0, que "
            "fecha a tabela da RSSSF e a da Wikipédia: erro da caixa",
    "2020": "a matriz de resultados da Wikipédia dá Hang Sai 3-1 Sporting de Macau, e a tabela dela segue a matriz (Sporting "
            "4-1-4, Hang Sai 4-0-5); a RSSSF e o ogol dão 1-3 (21/11/2020), que fecha a tabela da RSSSF: fica a RSSSF",
    "ogol": "o ogol dá outro placar em alguns jogos (2015, 2016, 2019 e 2026; os da RSSSF fecham a tabela dela e, de 2015 a "
            "2019, batem com as caixas de jogo ou a matriz da Wikipédia), o mando trocado em outros (2010, 2011, 2019 e "
            "2024, contra a matriz da Wikipédia) e não tem alguns jogos: ficam os da RSSSF",
}
VICE: dict = {
    "2003/04": ("Polícia de Segurança Pública",
                "a Wikipédia em português (\"2004 Monte Carlo || Polícia\"); a RSSSF só tem a tabela de 14/03/2004, com a "
                "Polícia em 2º, 7 pontos atrás do Monte Carlo, a 4 rodadas do fim (a confirmar)"),
}
PUNICAO: dict = {
    ("2000/01", "Polícia de Segurança Pública"): "a RSSSF dá 20 pontos para 6-5-3 (23), sem nota; a mesma página diz que os "
                                                 "saldos dados da Polícia são outros (\"actual goal differences given: PSP "
                                                 "32-22 (cause confusion not clear)\"); fica o número da RSSSF (a ordem não "
                                                 "muda)",
    ("2024", "Sporting de Macau"): "a RSSSF dá 9 pontos para 3-3-11 (12), sem nota; os jogos dão 12 (2 na fase regular e 10 "
                                   "no grupo do rebaixamento) e a tabela da Wikipédia não tem ajuste; fica o número da RSSSF, "
                                   "a confirmar (pode ser erro de digitação; a ordem não muda)",
}
# conferido em 30/12/2026 com a lista "Top Goalscorers" do artigo Liga de Elite da Wikipédia en (en_liga_de_elite.txt)
ARTILHEIROS: dict = {
    "2001/02": [("Beto", "Monte Carlo", 19)],   # Wikipédia: "2001 | Beto | Monte Carlo | 19"
    "2021": [("Carlos Leonel Gois Fernandes", "Benfica de Macau", 35)],   # Wikipédia: "2021 | Carlos Leonel | Benfica | 35"
}
SEM_ARTILHEIRO: dict = {
    "2005": "a RSSSF (macao05) dá o Ka Li Man (Polícia) com 20 e a Wikipédia en (Liga de Elite, \"Top Goalscorers\") o "
            "Cheang Chon Man (Polícia) com 20; nada prova que sejam a mesma pessoa",
}
REBAIXADO: dict = {
    ("2005", "Kuan Tai"): (False, "a RSSSF (macao05) o dá como \"Relegated\", mas \"Kuan Tai later spared relegation due to "
                                  "extension top level to 10 clubs\" (jogou a liga de 2006)"),
    ("2007/08", "MFA Development"): (False, "a RSSSF (macao08) dá o Macao U-21 como \"Relegated\", mas \"Macao U-21 "
                                            "eventually were not relegated as Monte Carlo and Vá Luen were excluded from "
                                            "the league 2009\" (jogou a liga de 2009, como Macao U-23)"),
}
