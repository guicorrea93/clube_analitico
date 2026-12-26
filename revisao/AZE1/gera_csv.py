"""Revisão AZE1 (25/12/2026): grava os achados da 1ª revisão da aze-1 em <SCRATCH>/RC6/achados_AZE1.csv.
Uso (raiz): python -I revisao/AZE1/gera_csv.py <pasta_RC6_do_SCRATCH>"""
import csv, sys

S = sys.argv[1]
H = 'id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao'.split(',')
RU = 'https://ru.wikipedia.org/wiki/Чемпионат_Азербайджана_по_футболу_'
RS = 'https://www.rsssf.org/tablesa/'
TM = 'https://www.transfermarkt.com/premyer-liqasi/gesamtspielplan/wettbewerb/AZ1/saison_id/'
L = [
    ('AZE1-001', 'B rebaixados', '1996/97; 1999/00; 2004/05', 'Fərid Bakı; Xəzər Sumqayıt; Karat Bakı; Şəmkir',
     'pacote (e banco local): rebaixados que só não estão na temporada seguinte, fora da zona de queda: 1996/97 Fərid Bakı '
     '(7º de 16); 1999/00 Xəzər Sumqayıt (9º de 12); 2004/05 Karat Bakı (10º de 18) e Şəmkir (13º). Em 2004/05 o MOİK '
     '(15º) não está marcado. A ficha diz "rebaixados sem o motivo nas fontes: Fərid Bakı e Xəzər Sumqayıt"',
     'RSSSF azer97: "Relegated" só o 15º e o 16º ("Relegation Playoffs" o 13º e o 14º); en 1999-2000: só o 12º (MOİK) com R; '
     'RSSSF azer05: "Relegated" o 15º MOİK, 16º Adliyyə, 17º Bakılı e 18º Şəfa; Wikipédia ru 2004/05 pinta o 15º e o 18º. '
     'D-18: quem sai da liga por outro motivo não caiu | SUGESTÃO: Fərid (1996/97), Xəzər Sumqayıt (1999/00), Karat e '
     'Şəmkir (2004/05) sem "rebaixado", com "não está na seguinte: saiu da liga (motivo não achado)"; fonte: ' + RS +
     'azer05.html ; mexer em: coleta/aze-1/importar.py (NAO_CAIU / rebaixados: a regra "ausente = rebaixado" só dentro da '
     'zona de queda)',
     RS + 'azer97.html ; ' + RS + 'azer05.html ; ' + RU + '2004/2005 ; https://en.wikipedia.org/wiki/1999–2000_Azerbaijan_Top_League',
     'alta', 'coleta-europa', 'aberto'),
    ('AZE1-002', 'B classificação (ordem)', '1996/97; 2012/13', 'ANS Pivani Bakı; Viləş Masallı; MOİK Bakı; Şəmkir; Rəvan Bakı; Xəzər Lənkəran',
     'pacote: 1996/97 9º MOİK (27 pts), 10º Şəmkir (26), 11º ANS Pivani (Bakı Fəhləsi, 37), 12º Viləş (33): a ordem da tabela '
     'en, com 37 pontos no 11º lugar (a varredura acusa "pontos fora de ordem"); 2012/13 8º Xəzər Lənkəran e 9º Rəvan (40 '
     'pontos cada), também a ordem da en',
     'RSSSF azer97 e Wikipédia ru 1996/97: 9º Bakı Fəhləsi 37, 10º Viləş 33, 11º MOİK 27, 12º Şəmkir 26. RSSSF azer2013 e '
     'ru 2012/13: 8º Rəvan, 9º Xəzər Lənkəran | SUGESTÃO: a ordem da RSSSF e da ru nas duas temporadas; fonte: ' + RS +
     'azer97.html ; mexer em: coleta/aze-1/importar.py (ordem oficial: a tabela da en não pode vencer as outras duas)',
     RS + 'azer97.html ; ' + RU + '1996/1997 ; ' + RS + 'azer2013.html ; ' + RU + '2012/2013', 'alta', 'coleta-europa',
     'aberto'),
    ('AZE1-003', 'B classificação (D-74)', '1995/96; 1998/99; 2009/10', '37 linhas',
     'pacote (e banco): nas temporadas com fase final, J/V/E/D/GP/GC somam todas as fases (30, 36/32/30 ou 32 jogos) e os '
     'pontos são os da tabela publicada do grupo final, com a diferença em ajuste_pontos (ex.: 1998/99 Kəpəz 36 j, 26-5-5, '
     '94-24, 25 pts; 2009/10 Şamaxı 32 j, 47-27, 29 pts). ULTIMA_FASE está vazio no importador',
     'D-74 A (tabela publicada da última fase): en/RSSSF 1998/99 Kəpəz 10 j, 8-1-1, 17-7, 25; 2009/10 Şamaxı 20 j (en, com o '
     'confronto direto levado) ou 10 j (RSSSF), 29 pts; 1995/96 Neftçi 20 j (en) ou 10 j (RSSSF), 36 pts. A arm-1 e o '
     'CRO1-001 já seguem a D-74 | SUGESTÃO: ULTIMA_FASE de 1995/96, 1998/99 e 2009/10 com os números da tabela do grupo '
     'final e os pontos levados em ajuste_pontos positivo (lista em revisao/AZE1/classif_x_publicada.txt); fonte: '
     'https://en.wikipedia.org/wiki/1998–99_Azerbaijan_Top_League ; mexer em: coleta/aze-1/importar.py (ULTIMA_FASE)',
     'https://en.wikipedia.org/wiki/1998–99_Azerbaijan_Top_League ; ' + RS + 'azer99.html ; '
     'https://en.wikipedia.org/wiki/2009–10_Azerbaijan_Premier_League', 'alta', 'coleta-europa', 'aberto'),
    ('AZE1-004', 'B classificação (números)', '1992', '18 clubes',
     'pacote: 1992 com números diferentes das tabelas finais publicadas em 18 clubes: 7 clubes do grupo B com 36 jogos e '
     '+4 em ajuste_pontos sem explicação na linha (os 2 W.O. contra o Nicat Maştağa fora dos jogos); 6 do grupo A com 6 '
     'gols a mais (os dois 3-0 de W.O. contra o Nicat contados como gols, ex.: Viləş Masallı 60-41); Xəzər Sumqayıt 94-24, '
     'Energetik Əli-Bayramlı 34-86',
     'Wikipédia en 1992 (grupos finais, 36 e 38 jogos, como a RSSSF): Avey Ağstafa 38 j 20-2-16 49-54 42; Viləş 38 j 54-41; '
     'Xəzər Sumqayıt 100-24; Energetik Əli-Bayramlı 28-91. A 1ª fase do pacote bate com a en e com a ru (12+13 clubes) | '
     'SUGESTÃO: a tabela publicada dos grupos finais (D-74) para os 25 clubes, com os W.O. do Nicat sem gols (D-59) e a '
     'nota "inclui 2 vitórias por W.O." quando for o caso; fonte: https://en.wikipedia.org/wiki/1992_Azerbaijan_Top_League ; '
     'mexer em: coleta/aze-1/importar.py (RETIRADO_WO e ULTIMA_FASE de 1992)',
     'https://en.wikipedia.org/wiki/1992_Azerbaijan_Top_League ; ' + RS + 'azer92.html', 'media', 'coleta-europa', 'aberto'),
    ('AZE1-005', 'B classificação (pontos)', '1993/94', 'İnşaatçı Bakı',
     'pacote: İnşaatçı Bakı 10º com 28 j, 8-10-10, 19-28, 26 pts (os 2 jogos com o Viləş Masallı ficaram n/p); a varredura '
     'acusa "10º İnşaatçı 26 < 11º ABN 27"',
     'Wikipédia en: 30 j, 9-10-11, 25-28, 28 pts; RSSSF: 30 j, 9-10-11, 18-25, 28 pts: as tabelas dão ao İnşaatçı uma '
     'vitória e uma derrota nos dois W.O. ("rated with 2–0 points") | SUGESTÃO: os números da tabela publicada (28 pts) e os '
     'dois jogos como W.O. (um para cada lado) com a observação de que o mando de cada um não é certo; fonte: '
     'https://en.wikipedia.org/wiki/1993–94_Azerbaijan_Top_League ; mexer em: coleta/aze-1/importar.py (resolver_wo)',
     'https://en.wikipedia.org/wiki/1993–94_Azerbaijan_Top_League ; ' + RS + 'azer94.html', 'media', 'coleta-europa', 'aberto'),
    ('AZE1-006', 'C jogos (W.O.)', '1992 a 2000/01; 2014/15', '147 jogos + 1',
     'pacote (e banco): 147 jogos com a nota "nota da matriz da Wikipédia: Walkover." ou "Match rated as walkover ..." '
     'gravados como jogo normal, sem resultado_especial: 1992 41, 1993 13, 1994/95 20, 1995/96 2, 1996/97 9, 1997/98 26, '
     '1998/99 19, 1999/00 2, 2000/01 15 (ex.: 2000/01 Araz-Naxçıvan 3-0 Şahdağ Qusar, depois da desistência do Şahdağ). E '
     '2014/15 Sumqayıt 3-0 Qarabağ (10/08/2014) sem awd',
     'a nota é da própria matriz; RSSSF azer01: "Shahdagh withdrew after the winter break; all remaining matches were awarded '
     '0-3". 2014/15: a matriz en tem "[[Walkover|3–0]]" (resultado técnico; em campo 0-3, pelo ogol e pelo transfermarkt). '
     'D-59: W.O. sem gols, vitória awd | SUGESTÃO: resultado_especial awd nos 148, com o placar de campo de 2014/15 (0-3) na '
     'observação; fonte: https://en.wikipedia.org/wiki/2014–15_Azerbaijan_Premier_League ; mexer em: '
     'coleta/aze-1/importar.py (notas da matriz e o link [[Walkover|...]]) e coleta/comum-europa/notas_wiki.py',
     RS + 'azer01.html ; https://en.wikipedia.org/wiki/2014–15_Azerbaijan_Premier_League ; ' + TM + '2014', 'media',
     'coleta-europa', 'aberto'),
    ('AZE1-007', 'C jogos (desempate)', '2000/01', 'Şəmkir; Neftçi Bakı',
     'pacote: sem o jogo extra pelo título de 2000/01 (Şəmkir e Neftçi empatados com 51 pontos); a 2004/05 tem a fase '
     '"Desempate da final"',
     'RSSSF azer01: "Championship Playoff [Sumgayit, May 15] Shamkir 1-0 Neftchi [Arif Asadov 21og]"; Wikipédia ru '
     '2000/01: «золотой матч» em 15/05/2001 em Sumqayıt, 1-0, gol contra de Arif Asadov aos 21 | SUGESTÃO: fase "Desempate" '
     'com Şəmkir 1-0 Neftçi Bakı em 15/05/2001 (gol contra de Arif Asadov, 21 min), fora da tabela (plano 2.2); fonte: ' + RS +
     'azer01.html ; mexer em: coleta/aze-1/importar.py (como o jogo extra de 2004/05)',
     RS + 'azer01.html ; ' + RU + '2000/2001', 'media', 'coleta-europa', 'aberto'),
    ('AZE1-008', 'C jogos (data e rodada)', '2023/24; 2024/25', 'Qarabağ; Kəpəz; Şamaxı; Zirə',
     'pacote (ogol): 2023/24 Kəpəz 1-2 Qarabağ em 25/01/2024 (R20) e Qarabağ 7-1 Kəpəz em 27/01/2024 (R12): dois jogos do '
     'par em 3 dias; 2024/25 Şamaxı 0-1 Qarabağ em 17/01/2025 (R36) e Qarabağ 3-2 Şamaxı em 24/05/2025 (R19); 2024/25 Zirə '
     '0-1 Şamaxı em 25/08/2024 (R12) e Şamaxı 0-2 Zirə em 02/11/2024 (R4)',
     'transfermarkt: Qarabağ 7-1 Kəpəz em 04/11/2023 (R12) e Kəpəz 1-2 Qarabağ em 27/01/2024 (R20); Qarabağ 3-2 Şamaxı em '
     '17/01/2025 (R19) e Şamaxı 0-1 Qarabağ em 24/05/2025 (R36); Zirə x Şamaxı com os dois jogos em 02/11/2024 (erro dele '
     'num dos dois). É o defeito do ogol que a arm-1 já corrige ("repete o resultado e o mando do outro jogo do par e troca '
     'as rodadas") | SUGESTÃO: as datas do transfermarkt nos 4 primeiros; Zirə x Şamaxı só com a RSSSF (azer2025); fonte: '
     + TM + '2023 ; mexer em: coleta/aze-1/importar.py (correções do ogol, pelo voto da RSSSF como na arm-1)',
     TM + '2023 ; ' + TM + '2024', 'media', 'coleta-europa', 'aberto'),
    ('AZE1-009', 'D artilheiros', '1994/95; 1995/96; 2000/01; 2018/19; 2019/20', 'vários',
     'pacote (RSSSF): 1994/95 Nazim Aliyev 26; 1995/96 Fazil Parvarov e Rovshan Ahmadov 23; 2000/01 Pasha Aliyev 12; 2018/19 '
     '"Mahir Madatov" e 2019/20 "Mahir Emreli" (o mesmo jogador, que mudou de nome); 2019/20 quatro com 7',
     'Wikipédia ru (tabela de campeões e artilheiros): 1994/95 Aliyev 27; 1995/96 também Nazim Aliyev (Neftçi/Qarabağ) com '
     '23; 2000/01 Pasha Aliyev 13; 2018/19 Mahir Emreli; 2019/20 Joseph-Monrose e Emreli. D-75: artilheiro só com 2 fontes '
     '| SUGESTÃO: uma grafia só para Emreli; conferir os outros com uma 3ª fonte antes de mudar; mexer em: '
     'coleta/aze-1/importar.py (artilheiros)',
     'https://ru.wikipedia.org/wiki/Чемпионат_Азербайджана_по_футболу', 'baixa', 'coleta-europa', 'aberto'),
    ('AZE1-010', 'F banco local', '1992 a 2025/26', '',
     'banco local (db/futebol.db): aze-1 = pacote em edições (33), jogos (5.937) e classificação (409), mas com a hora '
     'antiga em 2.467 jogos e 9 observações diferentes (carga anterior ao PE-T1, 3890fc58); a aze-1 não está no site',
     'pacote 3890fc58: a hora local do país (PE-T1, pedidos-europa 24/12) | SUGESTÃO: recarregar a aze-1 inteira; mexer em: '
     'carga do banco (agente 1)',
     'revisao/AZE1/pacote_banco_site.py', 'baixa', 'banco-painel', 'aberto'),
    ('AZE1-011', 'A edições e títulos', '1992 a 2025/26', '',
     'pacote: 33 campeões, 33 vices e os 3ºs',
     'Wikipédia ru (Чемпионат Азербайджана по футболу, tabela de medalhistas): os 33 campeões e vices iguais; 3ºs iguais '
     'em 32 (1993: a ru põe o Turan em 3º; o pacote, o Kəpəz, os dois eliminados nas semifinais, sem jogo de 3º lugar: D-02) '
     '| conferido',
     'https://ru.wikipedia.org/wiki/Чемпионат_Азербайджана_по_футболу', 'baixa', 'coleta-europa', 'nao-e-erro'),
    ('AZE1-012', 'E clubes (continuidade e nomes)', '1992 a 2025/26', 'Neftçi Bakı; Kəpəz; Şamaxı; FK Bakı; Şüvəlan',
     'pacote: Neftçi Bakı e Kəpəz com as chaves da urs-1; Şamaxı (Xəzər Universiteti, İnter, Keşla), FK Bakı (Dinamo), '
     'Şüvəlan (Olimpik, AZAL) com os nomes de época; nenhum nome igual a clube de outro país no banco nem nos pacotes',
     'urs-1 (pacote): "Neftçi Bakı" e "Kəpəz" (Dinamo Kirovabad 1968); ru 2004/05: "Динамо сменило название на ФК Баку", '
     '"Хазар Университети ... на Интер" (troca de nome na mesma cidade, D-29 a 3) | conferido',
     RU + '2004/2005', 'baixa', 'coleta-europa', 'nao-e-erro'),
    ('AZE1-013', 'C jogos (placar)', '2009/10', 'Qarabağ; Xəzər Lənkəran',
     'pacote: 30/10/2009 Qarabağ 1-0 Xəzər Lənkəran; o confronto direto (Qarabağ 7 pts, 4-3) põe o Qarabağ em 3º',
     'transfermarkt: 0-1. Mas a ordem final (Qarabağ 3º, Xəzər 4º) é a da en, da RSSSF e da ru (bronze do Qarabağ), o que só '
     'acontece com o 1-0 | conferido: o pacote está certo; o transfermarkt erra',
     TM + '2009', 'baixa', 'coleta-europa', 'nao-e-erro'),
    ('AZE1-014', 'C jogos (data)', '2023/24; 2017/18', '15 jogos',
     'pacote (ogol): 2023/24 dez jogos com a data de quinta-feira, antes da rodada: 18/08/2023 Sabah x Neftçi; 14/09/2023 '
     'Kəpəz x Səbail, Araz-Naxçıvan x Neftçi, Turan x Qəbələ; 09/11/2023 Neftçi x Sumqayıt, Turan x Sabah, Zirə x Qəbələ; '
     '07/12/2023 Zirə x Araz-Naxçıvan, Sabah x Səbail, Neftçi x Turan; 2017/18 cinco jogos em 16-18/03/2018 (Şamaxı x '
     'Qəbələ, Zirə x Səbail, Neftçi x Qarabağ, Sumqayıt x Kəpəz) e 18/04/2018 (Sumqayıt x Şamaxı)',
     'RSSSF azer2024 (rodada a rodada) e transfermarkt concordam: 20/08, 16/09, 16/09, 17/09, 11/11, 11/11, 12/11, 09/12, '
     '10/12, 10/12/2023 (ex.: "Round 13 [Nov 11] Neftçi 1-2 Sumqayıt", "Round 16 [Dec 10] Neftçi 3-2 Turan"). 2017/18: o '
     'transfermarkt dá 13-15/03 e 15/04/2018 (sem a 3ª fonte conferida) | SUGESTÃO: as datas da RSSSF e do transfermarkt '
     'nos 10 de 2023/24; 2017/18 só depois de conferir a RSSSF azer2018; fonte: ' + RS + 'azer2024.html ; mexer em: '
     'coleta/aze-1/importar.py (correções de data do ogol, como o item e do recado)',
     RS + 'azer2024.html ; ' + TM + '2023 ; ' + TM + '2017', 'media', 'coleta-europa', 'aberto'),
]
w = csv.writer(open(S + '/achados_AZE1.csv', 'w', encoding='utf-8', newline=''))
w.writerow(H)
for r in L:
    w.writerow([r[0], 'aze-1'] + list(r[1:]))
print(len(L), 'achados')
