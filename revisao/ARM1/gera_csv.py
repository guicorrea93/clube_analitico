"""Revisão ARM1 (25/12/2026): grava os achados da 1ª revisão da arm-1 em <SCRATCH>/RC6/achados_ARM1.csv.
Uso (raiz): python -I revisao/ARM1/gera_csv.py <pasta_RC6_do_SCRATCH>"""
import csv, sys

S = sys.argv[1]
H = 'id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao'.split(',')
RU = 'https://ru.wikipedia.org/wiki/Чемпионат_Армении_по_футболу_'
TM = 'https://www.transfermarkt.com/premier-league/gesamtspielplan/wettbewerb/ARM1/saison_id/'
L = [
    ('ARM1-001', 'E clubes (identidade)', '1992 a 1998; 1999 a 2010; 2001 a 2025/26', 'Pyunik; Kilikia',
     'pacote: um cadastro "Pyunik" junta o Homenetmen/AOSS e o Pyunik [I] (1992 a 1998) com o Pyunik [II] (desde 2001, o '
     'ex-Armenicum): 16 títulos, inclusive 1992 (dividido), 1995/96 e 1996/97. O Kilikia de 1999 a 2010 fica à parte. A '
     'docstring de coleta/comum-europa/clubes_arm.py diz "decisão do Guilherme, 22/12/2026", sem registro em '
     'decisoes-guilherme.md nem em pedidos-europa.md',
     'RSSSF arme98: "Pyunik become Kilikia"; Wikipédia ru (Пюник): "в 1999-м расформирован. В 2001 году был воссоздан на '
     'базе ... «Арменикум»"; ru (Киликия): AOSS 1992-1995, Pyunik 1995-1999, Kilikia desde 1999; a tabela de clubes da página '
     'ru da liga dá ao "Киликия (АОСС и «Пюник»)" 3 títulos (1992, 1995/96, 1996/97). A en e a federação contam 16 títulos '
     'para o Pyunik | SUGESTÃO: decisão do Guilherme (ARM1-D1); recomendação: como está, com nota no Pyunik e no Kilikia; '
     'fonte: https://ru.wikipedia.org/wiki/Киликия_(футбольный_клуб) ; mexer em: coleta/comum-europa/clubes_arm.py '
     '(LINKS, OBSERVACAO e a docstring) e o registro da decisão',
     'https://ru.wikipedia.org/wiki/Пюник_(футбольный_клуб) ; https://www.rsssf.org/tablesa/arme98.html ; '
     'https://en.wikipedia.org/wiki/FC_Pyunik', 'alta', 'coleta-europa', 'aberto'),
    ('ARM1-002', 'E clubes (identidade)', '1992; 1999 a 2010', 'Kilikia',
     'pacote: o Kilikia de 1992 (12º; fundido com o Malatia no começo de 1993) está no mesmo cadastro do Kilikia de 1999 a '
     '2010, só pelo link da Wikipédia',
     'Wikipédia en, Kilikia FC: "In early 1994, the two clubs were separated and disbanded" e "Kilikia F.C. was revived in '
     '1997". Dissolução e refundação = outro clube (D-29 a 2; caso Pas Hamedan; Kokand, 16/12) | SUGESTÃO: "Kilikia (1992)" '
     'à parte, com nota (decisão ARM1-D2 b); fonte: https://en.wikipedia.org/wiki/Kilikia_FC ; mexer em: '
     'coleta/comum-europa/clubes_arm.py (LINKS por temporada: o link de 1992 para uma chave nova)',
     'https://en.wikipedia.org/wiki/Kilikia_FC', 'media', 'coleta-europa', 'aberto'),
    ('ARM1-003', 'E clubes (identidade)', 'vários', 'Lori; Impuls; BKMA Yerevan; Araks Ararat',
     'pacote: clubes dissolvidos e "revividos" anos depois num cadastro só, porque a Wikipédia en usa um artigo: Lori '
     'Vanadzor (1992-2002) e Lori (2018/19-2020/21); Impuls (1992-1994) e Impuls (2010-2012/13); BKMA/CSKA Yerevan (1996/97, '
     'falido) e BKMA (desde 2021/22); Araks Ararat (1993-2000) e o Araks de 2003',
     'en Lori FC: "After retiring from professional football in 2002, the club was revived in 2017"; en Impuls FC: "In 1994, '
     'the club was dissolved ... In 2009, Impuls FC was revived"; en FC BKMA Yerevan: "In 2019, BKMA was revived"; en Araks '
     'Ararat FC: dissolvido em 2001, "resurrected a year later for the 2002 season". D-29 a (2): refundação = outro clube; '
     'Kokand (16/12) e Pas Hamedan: sem prova de continuidade, separado | SUGESTÃO: decisão ARM1-D2 a; recomendação: '
     'separar, com a nota "o clube atual se diz o mesmo"; mexer em: coleta/comum-europa/clubes_arm.py (LINKS por temporada) '
     'e coleta/arm-1/importar.py (RSSSF_APELIDOS_T)',
     'https://en.wikipedia.org/wiki/Lori_FC ; https://en.wikipedia.org/wiki/Impuls_FC ; '
     'https://en.wikipedia.org/wiki/FC_BKMA_Yerevan ; https://en.wikipedia.org/wiki/Araks_Ararat_FC', 'media',
     'coleta-europa', 'aberto'),
    ('ARM1-004', 'B rebaixados', '1995', 'Yerazank; Urartu',
     'pacote: 1995 (primavera sem campeão) com Yerazank (6º do grupo 1) e Urartu (Banants, 6º do grupo 2) rebaixados, pela '
     'RSSSF ("Relegated")',
     'Wikipédia ru 1995: "«Еразанк» (Ереван) и «Котайк»-2 (Абовян), ставшие последними в своих группах, сохранили места в '
     'Высшей лиге"; ru 1995/96: o Yerazank "снят с чемпионата" (desistiu) e "«Котайк»-2 переименован в ФК «Ереван»"; klisf '
     '(projeto Futebol da Armênia): o 6º do grupo 2 é o "Котайк-2", "ранее выступала под наименованием «Бананц»". RSSSF '
     'arme95: "Relegated" e "Promoted: FC Yerevan and Karabagh Yerevan" | SUGESTÃO: decisão ARM1-D3; fonte: ' + RU + '1995 ; '
     'mexer em: coleta/arm-1/importar.py (rebaixados e não caíram de 1995)',
     RU + '1995 ; ' + RU + '1995/1996 ; https://web.archive.org/web/20100828231327/http://www.klisf.info/tourns/arm/1995/10.htm ; '
     'https://www.rsssf.org/tablesa/arme95.html', 'media', 'coleta-europa', 'aberto'),
    ('ARM1-005', 'C jogos (placar)', '2011', 'Shirak; Gandzasar Kapan',
     'pacote: 02/10/2011 Shirak 1-0 Gandzasar Kapan (ogol); a classificação fica com os números dos jogos: Gandzasar 31-16 e '
     'Shirak 25-42',
     'transfermarkt: 02/10/2011 Shirak 3-0 Gandzasar. Com 3-0, os dois fecham com as tabelas da Wikipédia en, da RSSSF e da '
     'ru (Gandzasar 31-18; Shirak 27-42); é a única diferença da arm-1 entre a classificação e as duas tabelas publicadas '
     '| SUGESTÃO: Shirak 3-0 Gandzasar Kapan em 02/10/2011; fonte: ' + TM + '2011 ; mexer em: coleta/arm-1/importar.py '
     '(correções do ogol, como os placares de 2012/13)',
     TM + '2011 ; https://www.rsssf.org/tablesa/arme2011.html', 'media', 'coleta-europa', 'aberto'),
    ('ARM1-006', 'C jogos (W.O.)', '1992; 1993; 1994; 1996/97', 'vários',
     'pacote: 26 jogos com a nota "nota da matriz da Wikipédia: Match awarded." gravados como jogo normal (3-0 sem '
     'resultado_especial): 1992 10, 1993 8, 1994 6, 1996/97 2 (ex.: 1992 Akhtamar 3-0 Lori; 1993 Araks Ararat 3-0 Kotayk; '
     '1996/97 Shirak 3-0 BKMA Yerevan)',
     'a própria nota diz que o resultado foi dado fora de campo; na matriz ru são "+:-" (W.O.). D-59: W.O. sem gols, vitória '
     'awd | SUGESTÃO: resultado_especial awd nos 26 (os jogos com a nota "Match awarded." sem resultado_especial); mexer '
     'em: coleta/arm-1/importar.py (leitura das notas da matriz) e coleta/comum-europa/notas_wiki.py; o mesmo nas outras '
     'ligas da coleta: geo-1 21, bul-1 18, alb-1 7, kaz-1 4, isr-1 3, kvx-1 2',
     RU + '1992 ; https://en.wikipedia.org/wiki/1992_Armenian_Premier_League', 'media', 'coleta-europa', 'aberto'),
    ('ARM1-007', 'D artilheiros', '1998; 2000; 2003', 'Aram Hakobyan',
     'pacote: artilheiro "Aram Hakobyan" em 1998 (Dvin, 20), 2000 (Araks Ararat, 21) e 2003 (Urartu/Banants, 45), pela '
     'RSSSF (armetops)',
     'Wikipédia ru das temporadas: "Ара Акопян" (Ara Hakobyan, nascido em 1980) em 1998, 2000 e 2003; o Aram (1979) só em '
     '2006 (25). Wikipédia en, Ara Hakobyan: clubes Dvin, Tsement/Araks e Banants, "Armenian Premier League Record For Most '
     'Goals Scored in a Season: 45 goals (2003)" | SUGESTÃO: Ara Hakobyan em 1998, 2000 e 2003 (o Aram fica em 2006); '
     'fonte: https://en.wikipedia.org/wiki/Ara_Hakobyan ; mexer em: coleta/arm-1/importar.py (correção de artilheiro, como '
     'o CORRIGE_ARTILHEIRO do cro-1)',
     'https://en.wikipedia.org/wiki/Ara_Hakobyan ; ' + RU + '2003', 'media', 'coleta-europa', 'aberto'),
    ('ARM1-008', 'D artilheiros', '2023/24; 2025/26', 'Noah; Urartu',
     'pacote: 2023/24 Artur Miranyan (Noah) 23; 2025/26 Bruno Michel (Urartu) 17 (RSSSF)',
     'Wikipédia ru: 2023/24 Miranyan 22; 2025/26 "Бруно Мишель Сантана" 19. D-75: artilheiro só com 2 fontes | SUGESTÃO: '
     'conferir com uma 3ª fonte (premierleague.ffa.am ou o transfermarkt) antes de manter; mexer em: '
     'coleta/arm-1/importar.py (artilheiros)',
     RU + '2023/2024 ; ' + RU + '2025/2026', 'baixa', 'coleta-europa', 'aberto'),
    ('ARM1-009', 'C jogos (data)', '2011', 'Pyunik; Impuls',
     'pacote: 18/09/2011 Pyunik 2-2 Impuls (rodada 22; data do ogol, placar da matriz; o ogol dá 1-0 nessa data)',
     'transfermarkt: Pyunik 2-2 Impuls em 14/10/2011 (rodada 22). O 1-0 do ogol em 18/09 parece um jogo não terminado e '
     'repetido | SUGESTÃO: data 14/10/2011, com o 18/09 na observação; fonte: ' + TM + '2011 ; mexer em: '
     'coleta/arm-1/importar.py (correções do ogol)',
     TM + '2011', 'baixa', 'coleta-europa', 'aberto'),
    ('ARM1-010', 'C jogos (data)', '2009; 2015/16; 2016/17; 2018/19', 'vários',
     'pacote (ogol): 2009 Urartu x Mika 17/06; 2015/16 Urartu x Ulisses 25/11/2015 e Urartu x Alashkert 15/03/2016; 2016/17 '
     'Pyunik x Shirak 24/05/2017; 2018/19 Ararat Yerevan x Urartu 08/11/2018',
     'transfermarkt: 19/06/2009; 21/11/2015; 12/03/2016; 06/05/2017; 31/10/2018 (5 de 2.311 datas com mais de 1 dia de '
     'diferença; 2.280 iguais) | SUGESTÃO: confirmar numa 3ª fonte (RSSSF rodada a rodada) antes de trocar; mexer em: '
     'coleta/arm-1/importar.py (correções do ogol)',
     TM + '2015', 'baixa', 'coleta-europa', 'aberto'),
    ('ARM1-011', 'C jogos (placar/mando)', '1995; 1997; 1998', 'vários',
     'pacote (matriz en, com a RSSSF como 3º placar): 1997 Ararat 3-1 Dvin e Dvin 2-2 Ararat; 1998 Ararat 2-1 Pyunik e '
     'Pyunik 0-4 Ararat; Araks 2-0 Dvin e Dvin 1-3 Araks; 1995 5 placares (ex.: Yerazank 0-0 Zangezour)',
     'matriz da Wikipédia ru: 1997 Ararat 2-2 Dvin e Dvin 1-3 Ararat; 1998 Ararat 4-0 Pyunik e Pyunik 1-2 Ararat; Araks 3-1 '
     'Dvin e Dvin 0-2 Araks (o mando dos dois jogos trocado); 1995 Yerazank 2-3 Zangezour. Nestes anos as tabelas publicadas '
     'não fecham com nenhuma matriz (1ª fase de 1998: en/RSSSF somam 198 gols, ru 221, pacote 218) | SUGESTÃO: conferir '
     'jogo a jogo pela RSSSF rodada a rodada (arme97, arme98) e trocar só com 2 fontes; lista em '
     'revisao/ARM1/comparar_ru_matriz.txt; mexer em: coleta/arm-1/importar.py (casar_rsssf)',
     RU + '1997 ; ' + RU + '1998', 'baixa', 'coleta-europa', 'aberto'),
    ('ARM1-012', 'E clubes (nome da época)', '1992 a 2018/19', 'Pyunik; Urartu; Araks Ararat; Noah; outros',
     'pacote: nenhuma entrada "epoca:" no clubes.csv; o painel mostraria "Pyunik" no título de 1992 (Homenetmen), "Urartu" '
     'nos vices de 2003, 2006, 2007, 2010 e 2017/18 e no título de 2013/14 (Banants), "Araks Ararat" no título de 1998 '
     '(Tsement), "Noah" em 2018/19 (Artsakh), "Ulisses" em 2001-2005 (Dinamo-2000, Dinamo-Zenit), "Lernayin Artsakh" '
     '(Karabakh Yerevan), "Erebuni-Homenmen" (Homenmen, ASS-SKIF), "Arabkir" (KanAZ), "Lernagorts Kapan" (Syunik, 1992)',
     'D-03 e avisos-do-painel.md, seção 4 (entrada epoca:<nome>:<temporadas>); a aze-1 da mesma coleta já tem 21 | '
     'SUGESTÃO: entradas epoca: no clubes.csv a partir dos nomes de nomes_fonte; mexer em: coleta/comum-europa/clubes_arm.py '
     'e coleta/arm-1/importar.py (como o clubes_aze.py)',
     'docs/revisao/avisos-do-painel.md (seção 4)', 'baixa', 'coleta-europa', 'aberto'),
    ('ARM1-013', 'A edições e títulos', '1992 a 2025/26', '',
     'pacote: 34 campeões (1992 dividido), 33 vices (1992 e 1995 sem) e os terceiros',
     'Wikipédia ru (Чемпионат Армении по футболу, tabela de medalhistas): os 34 campeões, os vices e os 3ºs iguais, com os '
     'nomes de época (АОСС = Pyunik, Бананц = Urartu, Цемент = Araks Ararat); 1995 "неофициальный" | conferido',
     'https://ru.wikipedia.org/wiki/Чемпионат_Армении_по_футболу', 'baixa', 'coleta-europa', 'nao-e-erro'),
    ('ARM1-014', 'E clubes (continuidade)', '1992 a 2025/26', 'Ararat Yerevan; Ararat-Armenia; Shirak; Lernagorts Kapan',
     'pacote: Ararat Yerevan com a mesma chave da urs-1; Ararat-Armenia à parte; Shirak um clube só; o Lernagorts-Ararat de '
     '2004 e 2005 (o "Ararat Yerevan" da RSSSF) no Lernagorts Kapan',
     'urs-1 (pacote): "Ararat Yerevan" (ARM, Yerevan); en Ararat-Armenia: fundado em 2017, sem ligação com o Ararat; en '
     'Shirak SC: fundado em 1958, sem refundação; en Ararat Yerevan: 2004 e 2005 na First League; en Lernagorts Kapan: '
     '"played under the name Lernagorts-Ararat Kapan ... after a partnership agreement" | conferido',
     'https://en.wikipedia.org/wiki/FC_Ararat_Yerevan ; https://en.wikipedia.org/wiki/FC_Lernagorts_Kapan ; '
     'https://en.wikipedia.org/wiki/Shirak_SC', 'baixa', 'coleta-europa', 'nao-e-erro'),
    ('ARM1-015', 'B classificação', '2001; 2006; 1995/96', 'Spartak Yerevan; Urartu; Ararat Yerevan',
     'pacote: 2001 Spartak 57-13; 2006 Urartu 67-26; 1995/96 Ararat 4º e Tsement (Araks) 5º, empatados com 39',
     'Wikipédia ru: 2001 Spartak 57-19; 2006 Бананц 68-26; 1995/96 Tsement 4º. A ru erra: com os números dela os gols pró '
     'não batem com os contra (2001: 468 x 474); a ordem de 1995/96 é a da en e da RSSSF | conferido: o pacote está certo',
     RU + '2001 ; ' + RU + '2006', 'baixa', 'coleta-europa', 'nao-e-erro'),
]
w = csv.writer(open(S + '/achados_ARM1.csv', 'w', encoding='utf-8', newline=''))
w.writerow(H)
for r in L:
    w.writerow([r[0], 'arm-1'] + list(r[1:]))
print(len(L), 'achados')
