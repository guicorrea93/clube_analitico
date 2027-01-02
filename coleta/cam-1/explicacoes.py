"""Correções e casos especiais da liga cambojana, com a prova de cada um.

- CONSERTA_TEXTO: erros de digitação e trechos fora do lugar da página da RSSSF, corrigidos antes da leitura: chave
  (temporada, nº) -> (texto da página, texto corrigido, motivo).
- OGOL_CORRIGE: clubes com o nome errado no calendário do ogol: chave (temporada, nome no ogol) -> {"clube": clube
  certo, "motivo": a prova}.
- AWD: jogos decididos fora de campo: chave (temporada, mandante, visitante) -> {"gm", "gv" (o placar dado), "campo"
  (o de campo, quando o ogol tem outro), "motivo"}.
- JOGO_CORRIGE: jogos do ogol com placar, mando ou data errados: chave (temporada, data no ogol, mandante e visitante no
  ogol) -> {"mandante", "visitante", "gm", "gv", "data" (os que mudam), "motivo"}; sem campo a mudar, só a observação
  com a divergência.
- TABELA_RSSSF: diferenças entre a tabela da RSSSF e os jogos que ficam (explicadas), por temporada (a chave
  "temporada/assunto" para uma segunda nota).
- TEXTO_TEMPORADA: o que a temporada tem de diferente (vai para a observação da edição).
- GRAFIA: a grafia única do mesmo jogador nos gols (D-313): chave (temporada, clube, grafia da página) -> a que fica.
"""
from __future__ import annotations

CONSERTA_TEXTO: dict = {
    ("2008", 1): ("Min At Trey 83", "Mit Attrey 83",
                  "Kirivong Sok Sen Chey 2-1 Moha Garuda (24/7): o autor do Kirivong é o Mit Attrey, que a mesma página dá "
                  "com dois gols do Kirivong na Hun Sen Cup de 2008 (\"Mit Attrey 35, 42\")"),
    ("2025/26", 1): (" 6.MoI Kampong Dewa                 30  11  7 12  41-46  41",
                     " 6.MoI Kampong Dewa                 30  11  7 12  41-46  40",
                     "a tabela final do grupo do título dá 41 pontos ao MOI Kompong Dewa com 11 vitórias e 7 empates (40), sem "
                     "nota de bônus; os jogos dão 40 (8-6-6 na fase regular, 30 pontos, como a tabela dela; 3-1-6 no grupo)"),
}
OGOL_CORRIGE: dict = {
    ("2010", "Chhlam Sakmut"): {"clube": "Wat Phnom", "motivo": "o ogol põe os 18 jogos do Wat Phnom (ex-Spark) de 2010 com o "
                                "nome e o código do Chhlam Sakmut, que só chega à liga em 2011: a RSSSF e a Wikipédia de 2010 "
                                "têm o Wat Phnom e não o Chhlam, e os 18 jogos batem em data e placar com os do Wat Phnom na "
                                "RSSSF"},
}
AWD: dict = {}
JOGO_CORRIGE: dict = {
    ("2011", "2011-08-04", "Phnom Penh Crown", "Nagaworld"): {
        "data": "2011-09-04",
        "motivo": "data 04/09/2011 (o ogol dá 04/08): é a 18ª rodada, a última, de 31/08 a 04/09, no próprio ogol; o "
                  "Soccerway (rodada 17, 04/09 às 15h) e o globalsportsarchive (rodada 18, 04/09) dão 04/09, com o mesmo placar "
                  "(3-3); em 04/08 o Phnom Penh Crown jogaria 2 dias antes do jogo de 06/08 (pendências de fonte, 26/12/2026)"},
}
AWD_SEM_GOLS: set = set()
# D-313 (RC5-654): as grafias do mesmo jogador no mesmo clube e na mesma temporada (só espaço e ponto) viram uma só, a
# mais usada (no empate, a sem o espaço a mais): (temporada, clube, grafia da página) -> a que fica. As iniciais ou o nome
# por extenso ficam separados ("N'Namdi Syvestrahiem" 2008, "O.N. Olatunde" 2009)
GRAFIA: dict = {
    ("2008", "Build Bright United", "N.S.Ahiem"): "N.S. Ahiem",
    ("2008", "Build Bright United", "N.S Ahiem"): "N.S. Ahiem",
    ("2008", "Phuchung Neak", "Chhun Kiri Vatharo"): "Chhun Kirivatharo",
    ("2009", "Khemara Keila", "Oladiji N.Olatunde"): "Oladiji N. Olatunde",
}
TABELA_RSSSF: dict = {
    "2005/mando": "a lista da RSSSF dá o mesmo clube como mandante nos dois jogos em 5 pares (a página tem parte dos jogos e não "
                  "diz o mando): fica como na RSSSF",
    "2008/mando": "a lista da RSSSF dá o mesmo clube como mandante nos dois jogos em 20 pares; sem outra fonte com os jogos (o "
                  "ogol e a Wikipédia de 2008 não têm): fica como na RSSSF, e o mando desses jogos não é confiável",
    "2009/mando": "a lista da RSSSF dá o mesmo clube como mandante nos dois turnos em 33 dos 45 pares; sem outra fonte com os "
                  "jogos (o ogol e a Wikipédia de 2009 não têm): fica como na RSSSF, e o mando não é confiável; o "
                  "globalsportsarchive (conferido em 26/12/2026) dá os mesmos 90 jogos, com o mesmo mando e a mesma data (cópia "
                  "da RSSSF: não decide)",
    "2011/mando": "o ogol (a única fonte com os jogos) dá o mesmo clube como mandante nos dois turnos em 20 dos 45 pares; a "
                  "Wikipédia de 2011 não tem a matriz de resultados: fica como no ogol, e o mando não é confiável; o Soccerway "
                  "e o globalsportsarchive (conferidos em 26/12/2026) dão os mesmos 90 jogos com o mesmo mando (os mesmos 20 "
                  "pares repetidos): não decidem",
    "2012": "o ogol dá Preah Khan Reach 4-3 Police Commissary na disputa do 3º lugar e a RSSSF e a Wikipédia, 4-2: fica o da "
            "RSSSF; a final no ogol vem com o mando trocado (Nagaworld 1-3 Boeung Ket, como na Wikipédia)",
    "2014": "o ogol dá 37 jogos com o mando trocado (o mesmo placar, invertido, no mesmo dia); a Wikipédia de 2014 não tem a "
            "matriz de resultados: fica o mando da RSSSF. O Soccerway (105 jogos, só o fim da temporada) e o "
            "globalsportsarchive (os 132) dão o mando do ogol (22 e 32 jogos trocados; conferidos em 26/12/2026); o Soccerway "
            "copia a base do ogol (em 2010 os dois chamam o Wat Phnom de \"Chhlam Sakmut\"), e os dois repetem o mandante em 7 "
            "e 9 pares; na RSSSF (com os 6 jogos do ogol) só 1 par repete: fica a RSSSF",
    "2015": "a tabela da Wikipédia tem 1 ou 2 gols de diferença em 4 clubes; a da RSSSF fecha com os jogos dela, e o ogol dá "
            "os mesmos 140 placares: fica a RSSSF",
    "2016": "a tabela da Wikipédia dá 15 gols pró ao Asia Euro United, e a matriz de resultados dela, 16, como a RSSSF",
    "2017": "a matriz de resultados da Wikipédia diverge em 7 jogos (um deles com o placar invertido, Kirivong Sok Sen Chey "
            "1-6 Angkor Tiger) e a tabela dela, em 5 clubes; a RSSSF e o ogol dão os mesmos 135 placares e a tabela da RSSSF "
            "fecha com eles: fica a RSSSF",
    "2018": "o ogol dá Nagaworld 0-1 Preah Khan Reach Svay Rieng (4/3); a RSSSF e a matriz da Wikipédia, 0-0",
    "2022": "o ogol dá Phnom Penh Crown 4-2 Visakha no Top-4 (29/10); a RSSSF e a matriz do Top-4 na Wikipédia, 4-3",
    "2023/24": "o ogol dá Royal Cambodian Armed Forces 2-2 ISI Dangkor Senchey (21/4); a RSSSF dá 3-2, que fecha a tabela "
               "final dela",
}
TEXTO_TEMPORADA: dict = {
    "2000": "10 clubes, com os nomes em khmer na RSSSF (Nokorbal Cheat = National Police, Kang Yothipoi Khemara Phumin = "
            "Royal Cambodian Armed Forces, Sala Vekvoeun Yothes = Military Training School, Nokorbal Krung Phnom Penh = "
            "Phnom Penh Police, Kangtorp Choeung Tek = Navy); os 4 primeiros no playoff; a RSSSF não tem os jogos da "
            "primeira fase (\"NB: total goal difference -3\": a tabela não fecha no saldo)",
    "2005": "a RSSSF tem só o topo da tabela depois da 17ª rodada (sem os gols; do 3º ao 5º, só os pontos) e parte dos "
            "jogos; os 4 primeiros no playoff; Siem Reap Province e Kandal Province rebaixados",
    "2006": "a liga parou em abril e voltou em 2 de setembro (\"a power struggle within the CFA which led to a temporary "
            "suspension by the AFC\") e foi encurtada para 9 rodadas, em vez de 18; a RSSSF tem os jogos e a tabela das 4 "
            "primeiras rodadas e a ordem dos 4 primeiros no fim (\"Top Final Table\"); semifinais e final",
    "2007": "tabela única em turno e returno (8 clubes, 14 rodadas); a RSSSF tem a tabela final só com os jogos, o saldo e "
            "os pontos e parte dos jogos (\"Phnom Penh Emp. 13-0 Baksey Chamkrong\", com os autores de 14 gols: \"14-0?\"; "
            "\"Baksey Chamkrong 0-10 Army\", com 11 autores: \"0-11?\")",
    "2008": "a RSSSF tem 75 dos 90 jogos com placar e 11 só com o resultado (\"bt\", \"lt\", \"drw\"), que entram com o "
            "resultado e sem gols (código comum a, 02/01/2027: vit_m, vit_v, emp; alguns placares sem o hífen, "
            "\"12\" é 1-2) e a tabela final com os gols dos jogos conhecidos (\"[*i] missing goals i matches\"; o saldo "
            "real entre parênteses); o Moha Garuda desistiu e os 4 jogos que faltavam viraram derrotas por 0-3 (não estão "
            "na lista: entram como jogos dados, 0-3, sem data, no mando contrário ao do outro jogo do par; RC5-652); Build Bright University = Build Bright United, Royal Cambodian Armed Forces = National Defense "
            "Ministry, Intry Kraham Post = Post-Tel",
    "2017": "playoff em escada: na 1ª rodada o 3º (Nagaworld) e o 4º (National Defense Ministry); o vencedor contra o 2º "
            "na semifinal e depois contra o 1º na final",
    "2020": "o National Defense Ministry voltou ao nome Royal Cambodian Armed Forces; Boeung Ket e Preah Khan Reach Svay "
            "Rieng empatados em 41 pontos no grupo do título, decidido pelo confronto direto",
    "2023/24": "fase regular em três turnos (10 clubes, 27 rodadas) e o Top-4 em turno único, com os pontos acumulados",
    "2022": "fase regular em três turnos (8 clubes, 21 rodadas) e o Top-4 em turno único, com os pontos acumulados; Phnom Penh Crown e Visakha empatados em 52 pontos, decidido pelo confronto direto (RSSSF, entre colchetes)",
    "2025/26": "o Ministry of Interior FA passou a se chamar MOI Kompong Dewa (nova direção; a sede em Sihanoukville)",
}
# D-259 (29/12/2026; aplicada em 30/12/2026): o jogo suspenso e completado depois, do minuto em que parou ("X abd Y
# [abandoned at 0-0 in 25']" e, no outro dia, "X 1-1 Y [remaining 65']"), é um jogo só, com o placar final, a data do
# início e a nota "suspenso em ... e completado em ..."; a ordem e o id seguem a data de antes (a do complemento). Chave
# (temporada, mandante, visitante, data de antes) -> (início, fim). Não entram o "[replay]" (2020, segunda fase, Asia Euro
# United x Soltilo Angkor) e o abandonado sem complemento na página (2008, Phnom Penh Empire x Kirivong Sok Sen Chey)
SUSPENSO: dict = {
    # "National Police Commissary abd Phnom Penh Crown [abandoned at 0-0 in 25' due to heavy rain]" (Aug 1)
    ("2015", "MOI Kompong Dewa", "Phnom Penh Crown", "2015-08-02"): ("2015-08-01", "2015-08-02"),
    # "Asia Euro United abd Boeung Ket [abandoned at 0-0 after 20' due to heavy rain]" (Aug 16)
    ("2020", "Asia Euro United", "Boeung Ket", "2020-08-17"): ("2020-08-16", "2020-08-17"),
}
# os rebaixados que a linha da tabela da RSSSF não marca e a nota de quem caiu e ficou (revisão de 30/12/2026, CAM1-001,
# CAM1-002 e CAM1-003): (temporada, clube) -> (marca rebaixado, nota com a prova)
REBAIXADO_NOTA: dict = {
    ("2011", "Prek Pra Keila"): (True, "rebaixado: a Wikipédia en (2011 Cambodian League, \"result9=R\", \"Relegation\"); "
                                       "não está na 1ª divisão de 2012 (RSSSF cambod2012: entram Boeung Ket e Western Phnom "
                                       "Penh); a RSSSF cambod2011 não marca"),
    ("2011", "Rithy Sen"): (True, "rebaixado: a Wikipédia en (2011 Cambodian League, \"result10=R\", \"Relegation\"); não "
                                  "está na 1ª divisão de 2012 (RSSSF cambod2012: entram Boeung Ket e Western Phnom Penh); a "
                                  "RSSSF cambod2011 não marca"),
    ("2019", "Kampong Cham"): (True, "rebaixado: RSSSF cambod2019, \"NB: eventually only Kampong Cham were relegated\"; a "
                                     "Wikipédia en dá \"Relegation to 2020 Cambodian Second League\"; não está na 1ª divisão "
                                     "de 2020"),
    ("2008", "Phuchung Neak"): (False, "caiu no campo (D-269) e ficou na 1ª divisão em 2009 pela desistência do Kampot FC, "
                                       "promovido (RSSSF cambod08: \"as Kampot withdrew, Phuchung Neak remain in CPL for "
                                       "2009\")"),
    ("2015", "Western Phnom Penh"): (False, "caiu no campo (D-269) e ficou na 1ª divisão em 2016 pela desistência do Build "
                                            "Bright United (RSSSF cambod2016: \"NB: Build Bright United withdrew\")"),
    # D-319 (02/01/2027): o salvo pela ampliação da liga, abaixo da linha de corte, fica sem a marca, com a nota
    ("2013", "Asia Euro United"): (False, "9º, abaixo da linha de corte da tabela da RSSSF (cambod2013), sem a marca de "
                                          "rebaixado: salvo pela ampliação da liga (\"Asia Euro University escaped "
                                          "relegation as top level was extended to 12 clubs\"; D-319)"),
    ("2016", "Asia Euro United"): (False, "10º e último, abaixo da linha de corte da tabela da RSSSF (cambod2016), sem a "
                                          "marca de rebaixado: salvo pela ampliação da liga (\"eventually no relegation "
                                          "as top level was extended to 12 clubs for 2017\"; D-319)"),
}
# o artilheiro publicado, só onde duas fontes dão o mesmo nome e os mesmos gols (D-75; revisão de 30/12/2026, CAM1-005):
# temporada -> ([(jogador, clube, gols)], fontes). A Wikipédia en dá o artilheiro de 2005 e de 2008 a 2025/26; a 2ª fonte:
# a RSSSF (só 2005, 2009 e 2014 têm "Topscorer") e o transfermarkt (torschuetzenliste KHM1; tabela só em 2020, 2022,
# 2023/24, 2024/25 e 2025/26, cópia em data/cache/tm-cam-1/). Não batem (ficam sem artilheiro): 2020 (en Privat Mbarga
# 16, transfermarkt 15), 2022 (en Marcus Haber 25, tm 24) e 2023/24 (en Marcus Haber 31, tm 29); os outros anos têm uma
# fonte só
ARTILHEIRO_FONTE: dict = {
    "2005": ([("Hok Sochivorn", "Phnom Penh Crown", 22)],
             "RSSSF cambod05 (\"Topscorer: 22 Hok Sochivorn (Hello United)\") e Wikipédia en (\"Hok Sochivorn (22 goals)\")"),
    # D-313 (RC5-654): o artilheiro com a grafia dos gols (a RSSSF dá "Justine Uch Prince" nos 20 gols com autor e na
    # lista; a Wikipédia en, "Justine Uche Prince")
    "2009": ([("Justine Uch Prince", "Wat Phnom", 21)],
             "RSSSF cambod09 (\"21 Justine Uch Prince (Spark FC)\") e Wikipédia en (\"Justine Uche Prince\", Spark FC, 21); "
             "a soma dos gols com autor dá 20 (296 de 321 gols com autor)"),
    "2014": ([("Dzarma Bata", "Preah Khan Reach Svay Rieng", 23)],
             "RSSSF cambod2014 (\"Topscorer: 23 Dzarma Bata (Svay Rieng)\") e Wikipédia en (\"Dzarma Bata (23 goals)\")"),
    "2024/25": ([("Andrés Nieto", "Phnom Penh Crown", 21), ("Ramon Tanque", "Visakha", 21)],
                "Wikipédia en (\"Top scorers\": Andres Nieto e Ramon Tanque, 21) e transfermarkt (KHM1 2024/25: Ramon "
                "Tanque e Andrés Nieto, 21)"),
    "2025/26": ([("Kwame Peprah", "Preah Khan Reach Svay Rieng", 24)],
                "Wikipédia en (\"Kwame Peprah (24 goals)\", PKR Svay Rieng) e transfermarkt (KHM1 2025/26: Kwame Peprah, "
                "Svay Rieng, 24)"),
}
