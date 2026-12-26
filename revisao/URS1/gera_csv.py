"""Gera SCRATCH/RC6/achados_URS1.csv e achados_RUS1.csv (1ª revisão da urs-1 e da rus-1, 25/12/2026).
Uso: python -I revisao/URS1/gera_csv.py <pasta SCRATCH/RC6>"""
import csv, sys, os
CAB = ['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade',
       'quem_corrige', 'situacao']
RU = 'https://ru.wikipedia.org/wiki/'
URS = [
    ('URS1-001', 'E clubes (identidade)', '1964', 'Volga Gorky',
     'O Volga de Gorky de 1964 (14º, rebaixado) usa a chave "Volga Nizhny Novgorod", a mesma do rus-1 (o clube de 1998 a 2016, '
     'Premier Liga 2011/12 a 2013/14): o histórico do clube junta os dois.',
     'O artigo en do Volga diz que o time de 1963 (fusão do Torpedo e do Raketa) "was disbanded in 1984. In 1998, a new club called '
     'FC Elektronika Nizhny Novgorod was founded ... In 2004 it was renamed to Volga"; a Wikipédia ru tem dois artigos ("Волга '
     '(футбольный клуб, Горький)", 1963-1984, e "Волга (футбольный клуб, Нижний Новгород)", 1998-2016) | SUGESTÃO: chave própria '
     'para o Volga soviético (ex.: "Volga Gorky", cidade Nizhny Novgorod, RUS), separado do Volga do rus-1 (D-29 a 2: refundação = '
     'outro clube; caso Pas Hamedan); depende da URS1-D1; fonte: ' + RU + 'Волга_(футбольный_клуб,_Горький) e '
     'https://en.wikipedia.org/wiki/FC_Volga_Nizhny_Novgorod ("History"); mexer em: coleta/comum-europa/clubes_urs.py (LINKS: '
     '"FC Volga Nizhny Novgorod" -> chave nova só no urs-1; PADROES "volga gorkiy")',
     RU + 'Волга_(футбольный_клуб,_Горький)', 'media', 'coleta-europa', 'aberto'),
    ('URS1-002', 'E clubes (identidade)', '1951', 'Spartak Tbilisi',
     'O Spartak Tbilisi de 1951 (14º, rebaixado) usa a chave "Spartaki Tbilisi" do geo-1, o clube de 2002 a 2008 (que em 2003/04 '
     'jogou como Spartaki-Lazika Zugdidi).',
     'Wikipédia ru "Спартак (футбольный клуб, Тбилиси)": "основан 1946, 2002"; "1948—1980-е (расформирован) — «Спартак»"; '
     '"2002—2003 — «Спартак»"; Wikipédia en "FC Spartaki Tbilisi": founded = 1946, 2002 | SUGESTÃO: chave própria para o Spartak '
     'Tbilisi soviético (ex.: "Spartak Tbilisi (1946)"), separado do Spartaki do geo-1 (D-29 a 2; caso Pas Hamedan); depende da '
     'URS1-D1; fonte: ' + RU + 'Спартак_(футбольный_клуб,_Тбилиси); mexer em: coleta/comum-europa/clubes_urs.py (LINKS do '
     '"FC Spartaki Tbilisi" e PADROES "spartak tbilisi")',
     RU + 'Спартак_(футбольный_клуб,_Тбилиси)', 'media', 'coleta-europa', 'aberto'),
    ('URS1-003', 'B classificação', '1980', 'Ararat Yerevan; SKA Rostov-on-Don; Dinamo Minsk',
     '8º Dinamo Minsk, 9º Ararat Yerevan, 10º SKA Rostov-on-Don (todos com 32 pontos; "Wikipédia (ordem oficial)").',
     'A RSSSF (su80, a base da própria coleta) e a Wikipédia ru dão 8º Ararat (11-11-12 39-43, 32 com -1), 9º SKA (11-10-13 '
     '41-47, 32), 10º Dinamo Minsk (11-12-11 41-42, 32 com -2); só a Wikipédia en (modelo ordenado) põe o Minsk em 8º | SUGESTÃO: '
     'ordem 8º Ararat, 9º SKA, 10º Dinamo Minsk (2 fontes contra 1); fonte: https://www.rsssf.org/tabless/su80.html e '
     + RU + 'Чемпионат_СССР_по_футболу_1980_(высшая_лига) ("Итоговая таблица"); mexer em: coleta/urs-1/importar.py (a escolha '
     'de fonte_ordem: quando a ordem da Wikipédia en e a da RSSSF divergem, um dicionário ORDEM_OFICIAL, como no cro-1)',
     RU + 'Чемпионат_СССР_по_футболу_1980_(высшая_лига)', 'alta', 'coleta-europa', 'aberto'),
    ('URS1-004', 'D artilheiros', '1967; 1968', 'Berador Abduraimov; Givi Gavasheli',
     '1967: Mikhail Mustygin (Dinamo Minsk) 19 e Berador Abduraimov (Pakhtakor) 22 (dois artilheiros com gols diferentes); 1968: '
     'sem artilheiro.',
     'RSSSF ussrtops: "1967 Mikhail Mustygin Dinamo Minsk 19"; "1968 Georgii(Givi) Gavasheli Dinamo Tbilisi / Berador Abduraimov '
     'Pakhtakor Tashkent 22"; a Wikipédia ru (lista de campeões) dá em 1968 Abduraimov (Pakhtakor) e Gavasheli (Dinamo Tbilisi), '
     '22. O leitor exige 2 espaços entre o jogador e o clube; "Gavasheli Dinamo" tem um só, a linha de 1968 cai e o Abduraimov vai '
     'para 1967 | SUGESTÃO: 1967 só Mustygin (Dinamo Minsk) 19; 1968 Givi Gavasheli (Dinamo Tbilisi) e Berador Abduraimov '
     '(Pakhtakor) 22; fonte: https://www.rsssf.org/tablesu/ussrtops.html e ' + RU + 'Чемпионат_СССР_по_футболу; mexer em: '
     'coleta/urs-1/importar.py, artilheiros() (ler por colunas fixas, não por "\\s{2,}"; o mesmo defeito do rus-1, RUS1-006)',
     'https://www.rsssf.org/tablesu/ussrtops.html', 'media', 'coleta-europa', 'aberto'),
    ('URS1-005', 'D artilheiros', '1938', 'Makar Goncharenko',
     'Aleksandr Ponomarev (Rotor Volgograd) 19.',
     'A Wikipédia en ("1938 Soviet Top League": top_goalscorer "(20) Makar Honcharenko (Dynamo K.)") e a Wikipédia ru (página da '
     'temporada: "лучший бомбардир = Макар Гончаренко («Динамо» Киев)", "20 мячей"; lista de campeões: idem) dão Goncharenko, 20; '
     'só a RSSSF dá Ponomarev 19 | SUGESTÃO: Makar Goncharenko (Dynamo Kyiv) 20 (D-75: duas fontes); fonte: '
     'https://en.wikipedia.org/wiki/1938_Soviet_Top_League e ' + RU + 'Чемпионат_СССР_по_футболу_1938_(группа_«А»); mexer em: '
     'coleta/urs-1/importar.py (um dicionário de artilheiro corrigido, como o ARTILHEIRO_CERTO do swe-1)',
     'https://en.wikipedia.org/wiki/1938_Soviet_Top_League', 'media', 'coleta-europa', 'aberto'),
    ('URS1-006', 'E clubes (nomes de época, D-03)', 'todas', 'todos',
     'O clubes.csv não tem nenhum "epoca:" (0 de 64 clubes): as 54 edições mostram o nome de hoje (o campeão de 1984 aparece como '
     '"Zenit Saint Petersburg", o de 1972 como "Zorya Luhansk", o de 1983 e 1988 como "Dnipro"; o CDKA/CDSA como "CSKA Moscow"; o '
     'Traktor Stalingrad como "Rotor Volgograd"; o Krylia Sovetov Kuibyshev como "Krylia Sovetov Samara"; o SKA Odessa como "SC '
     'Odesa"; o Dinamo Yerevan e o Spartak Yerevan como "Ararat Yerevan"...).',
     'A D-03 (nome da época nas telas de edição) usa o "epoca:<nome>:<temporadas>" do nomes_fonte (o rus-1 e o ukr-1 já têm, 13 '
     'clubes cada); os nomes de cada temporada já estão no nomes_fonte do urs-1 ("wikipedia:Traktor Stalingrad:1938-1947", '
     '"wikipedia:Zenit Leningrad:...") | SUGESTÃO: gerar EPOCAS no clubes_urs.py a partir dos nomes da Wikipédia de cada '
     'temporada (Leningrado, Kuibyshev, Stalingrado, Gorky, Voroshilovgrad, Dnepropetrovsk, Kishinev, Alma-Ata...), como no '
     'clubes_rus.py; fonte: as tabelas da Wikipédia já baixadas (data/coleta/urs-1/wikipedia/); mexer em: '
     'coleta/comum-europa/clubes_urs.py (EPOCAS) e coleta/urs-1/importar.py (escrever "epoca:" no nomes_fonte)',
     'docs/revisao/decisoes-guilherme.md (D-03)', 'media', 'coleta-europa', 'aberto'),
    ('URS1-007', 'E clubes (nome de exibição)', '1951; 1954', 'Torpedo Gorky',
     'Nome de exibição "Torpedo NN Nizhny Novgorod" (o "NN" já é Nizhny Novgorod).',
     'O título do artigo en é "FC Torpedo NN Nizhny Novgorod"; a Wikipédia ru chama o clube de "Торпедо-Виктория"; nas tabelas de '
     '1951 e 1954 é "Torpedo Gorky" | SUGESTÃO: exibição "Torpedo Nizhny Novgorod" (com "Torpedo Gorky" como nome de época, '
     'URS1-006); fonte: ' + RU + 'Торпедо-Виктория; mexer em: coleta/comum-europa/clubes_urs.py (EXIBICAO)',
     RU + 'Торпедо-Виктория', 'baixa', 'coleta-europa', 'aberto'),
    ('URS1-008', 'C jogos (fonte nova)', '1952; 1953', 'CSKA Moscow (CDSA); MVO Moscow',
     'Os jogos anulados do CDSA (1952, 3) e do MVO (1953, 6) não estão no pacote ("não estão nas fontes").',
     'A Wikipédia ru lista os 9 jogos anulados, com data, placar e autores: 1952 "Аннулированные матчи ЦДСА": 05/08 Dinamo Moskva '
     '0-1 CDSA, 09/08 CDSA 3-2 Dinamo Tbilisi, 13/08 CDSA 4-2 Krylia Sovetov (links do cska-games.ru); 1953 "Аннулированные матчи '
     'МВО": 19/04 Krylia Sovetov 1-1 MVO, 25/04 MVO 1-0 Torpedo (em Kiev), 03/05 MVO 0-1 Dinamo Kiev, 09/05 Spartak 1-0 MVO, 18/05 '
     'MVO 4-3 Dinamo Tbilisi, 21/05 MVO 0-0 Lokomotiv Kharkov (6 jogos 2-2-2 6-6; a RSSSF dá 6-5) | SUGESTÃO: entrar os 9 como n/p '
     '(sem placar, o de campo na observação), como o escopo pedia e como os do Lokomotiv Tbilisi de 1940; fonte: '
     + RU + 'Чемпионат_СССР_по_футболу_1952_(класс_«А») e ' + RU + 'Чемпионат_СССР_по_футболу_1953_(класс_«А»); mexer em: '
     'coleta/urs-1/importar.py (RETIRADOS: os jogos anulados de uma lista manual)',
     RU + 'Чемпионат_СССР_по_футболу_1952_(класс_«А»)', 'baixa', 'coleta-europa', 'aberto'),
    ('URS1-009', 'D gols (autor)', '1962', 'Zimbru Chișinău',
     'Pakhtakor 2-1 Moldova (10/11/1962): o gol do Moldova (48\') está no gols.csv com o jogador vazio, e conta entre os 31.249 '
     '"com autor".',
     'RSSSF su62: "[Hamid Rahmatullayev 23, Stanislav Semyonov 57 - ? 48]" (autor desconhecido) | SUGESTÃO: não gravar o gol sem '
     'nome (ou marcar o autor como desconhecido, fora da contagem "com autor"); fonte: https://www.rsssf.org/tabless/su62.html; '
     'mexer em: coleta/urs-1/rsssf_urs.py (leitura dos autores: "?" = sem autor)',
     'https://www.rsssf.org/tabless/su62.html', 'baixa', 'coleta-europa', 'aberto'),
    ('URS1-010', 'F textos', '1946; 1947; 1976 primavera', '',
     '7 observações de jogo em inglês: "RSSSF: Played in Tbilisi" (2), "Played in Moskva" (2), "Played in Alma-Ata", "Played in '
     'Sukhumi" (1946-1947) e "RSSSF: Original score 1-0 (Anatoliy Marchenko 20) annuled due to fielding the uneligible player by '
     'Dinamo K" (1976 primavera, Dynamo Kyiv x Dinamo Tbilisi).',
     'As observações do projeto são em português | SUGESTÃO: "jogo em Tbilisi" etc. e "placar original 1-0 (Marchenko 20\') '
     'anulado: o Dínamo de Kiev escalou jogador irregular"; mexer em: coleta/urs-1/importar.py (tradução das notas da RSSSF; '
     'MANUAL do notas_wiki.py)',
     'data/coleta/urs-1/pacote/partidas.csv', 'baixa', 'coleta-europa', 'aberto'),
    ('URS1-011', 'C jogos (mando e data)', '1937-1991', '',
     'Pacote (RSSSF + matriz en, e o ogol desde 1970) com o mando ou a data diferente da Wikipédia ru em 19 + 15 jogos: mando em '
     '1937 Elektrosila x Dinamo Leningrad (18/09), 1939 CDKA x Dinamo Tbilisi (18/11), 1940 Krylia Sovetov x Lokomotiv (20/09), '
     '1947 Dinamo Minsk x CDKA (08/05) e x Dinamo Leningrad (13/05, "Played in Moskva"), 1953 Žalgiris x Dinamo (10/07), 1963 '
     'Lokomotiv x Torpedo Kutaisi (19/05 e 23/10), 1965 Spartak x Shakhtar (16/11), 1968 Kəpəz x Neftçi (01/04), 1970 CSKA x '
     'Dinamo (05 e 06/12, desempate), 1972 Spartak x Zorya (18/11), 1982 Torpedo x Dinamo (07/04 e 08/08), 1986 Torpedo Kutaisi x '
     'Dinamo (01/11), 1988 Dynamo Kyiv x Neftçi (04/07 e 19/11), 1991 CSKA x Lokomotiv (23/03 e 27/09); data com 2 dias ou mais em '
     '1945 (2 jogos, 14/06 x ru 16/06), 1955 Dinamo Tbilisi x Spartak (05/10 x ru 20/11), 1955 (2), 1958, 1961, 1962 Ararat x '
     'Dynamo Kyiv (08/09 x 03/09), 1964, 1972 Zenit x Spartak (17/06 x ru 17/07), 1982, 1991.',
     'Nos 9 de 1970 a 1991, a Wikipédia ru concorda com o ogol (que a coleta deixou de lado por 2 x 1): fica 2 x 2; antes de 1970, '
     'ru contra RSSSF + matriz en. Lista em revisao/URS1/comparar_jogos_ru.txt | SUGESTÃO: conferir com uma 3ª fonte jogo a jogo '
     '(protocolos do fc-dynamo.ru e do cska-games.ru, citados pela ru); 1972 Zenit x Spartak: 17/07/1972 (ogol e ru contra a '
     'RSSSF); fonte: as páginas da ru de cada temporada; mexer em: coleta/urs-1/importar.py (CORRIGE_MANDO/datas)',
     RU + 'Чемпионат_СССР_по_футболу_1972_(высшая_лига)', 'baixa', 'coleta-europa', 'aberto'),
    ('URS1-012', 'E clubes (identidade)', '1938; 1939', 'Dynamo Odesa',
     'O Dinamo Odessa de 1938 e 1939 fica à parte ("Dynamo Odesa"), fora do Chornomorets Odesa.',
     'A Wikipédia ru liga o «Динамо» Одесса de 1938-1939 ao artigo do Chornomorets ("С 1936 по 1939 гг. команда называлась «Динамо» '
     '(Одесса)"; o clube conta a história desde 26/03/1936); a Wikipédia en tem um artigo à parte ("FC Dynamo Odesa", "widely '
     'believed ... predecessors of FC Chornomorets", dissolvido em 1940 e refeito depois da guerra) | SUGESTÃO: decisão do '
     'Guilherme (URS1-D2); fonte: ' + RU + 'Черноморец_(футбольный_клуб,_Одесса) e https://en.wikipedia.org/wiki/FC_Dynamo_Odesa; '
     'mexer em: coleta/comum-europa/clubes_urs.py (só se juntar)',
     RU + 'Черноморец_(футбольный_клуб,_Одесса)', 'baixa', 'coleta-europa', 'aberto'),
    ('URS1-013', 'A edições e títulos', 'todas', '',
     '54 edições; campeão, vice, 3º, nº de clubes e total de gols de cada uma.',
     'Iguais à tabela de medalhistas da Wikipédia ru ("Чемпионат СССР по футболу") nas 54 (campeão, vice e 3º 54/54; clubes 54/54; '
     'gols 54/54; jogos 52/54, as 2 diferenças são os jogos anulados de 1940 e 1990, n/p no pacote) e às tabelas finais da ru: 42 '
     'temporadas iguais linha a linha na leitura automática, as 4 de duas fases (1960, 1961, 1962, 1969) iguais grupo a grupo '
     '(conferidas à mão) e as outras 8 iguais fora do URS1-003 (1980), dos desistentes sem linha no pacote (1940, 1952, 1953, '
     '1990) e da identidade do URS1-012 (1938, 1939); limite de empates de 1978 a 1988 e pênaltis de 1973 iguais; '
     'rebaixados iguais nas 54 (as linhas vermelhas da ru sem queda são os salvos pelo aumento da liga)',
     RU + 'Чемпионат_СССР_по_футболу', 'baixa', 'coleta-europa', 'nao-e-erro'),
    ('URS1-014', 'C jogos (placar)', '1951', 'Torpedo Moscow; VVS Moscow',
     'Torpedo 2-0 VVS (22/05) e VVS 2-1 Torpedo (30/08), da RSSSF.',
     'A lista de jogos da Wikipédia ru dá 2-3 e 0-2, como a matriz en; mas as tabelas da ru e da en fecham com os placares da RSSSF '
     '(as duas iguais ao pacote) | SUGESTÃO: nenhuma (fica a RSSSF)',
     RU + 'Чемпионат_СССР_по_футболу_1951_(класс_«А»)', 'baixa', 'coleta-europa', 'nao-e-erro'),
    ('URS1-015', 'E clubes (identidade)', '1989-1991', 'Pamir Dushanbe',
     'O Pamir soviético usa a chave "Pamir Dushanbe" do tjk-1 (1992-1995), embora a Wikipédia en e a ru liguem o nome ao CSKA Pamir.',
     'É o mesmo clube que jogou o campeonato do Tajiquistão de 1992 a 1995; o tjk-1 separa o CSKA Pamir com prova (RSSSF 1996: '
     '"does not exist anymore"), decisão já registrada em coleta/tjk-1/clubes_tjk.py | SUGESTÃO: nenhuma (coerente com o tjk-1)',
     RU + 'СКА-Памир', 'baixa', 'coleta-europa', 'nao-e-erro'),
]
RUSL = [
    ('RUS1-001', 'B classificação', '2006', 'Spartak Nalchik; Krylia Sovetov Samara',
     '9º Krylia Sovetov Samara 38 pontos, 10º Spartak Nalchik 41 pontos (um clube com menos pontos à frente; "Wikipédia (ordem '
     'oficial)").',
     'A RSSSF (rus06: "9.Spartak Nalchik 30 11 8 11 33-32 41", "10.Krylya Sovetov Samara 30 10 8 12 37-35 38") e a Wikipédia ru '
     '(9 «Спартак-Нальчик», 10 «Крылья Советов») dão o Nalchik em 9º; a tabela en, que a coleta já viu com erro nos números do '
     'Rubin e do Nalchik, ficou com a ordem velha | SUGESTÃO: 9º Spartak Nalchik, 10º Krylia Sovetov Samara; fonte: '
     'https://www.rsssf.org/tablesr/rus06.html e ' + RU + 'Чемпионат_России_по_футболу_2006 ("Турнирная таблица"); mexer em: '
     'coleta/rus-1/importar.py (fonte_ordem: com a tabela da Wikipédia corrigida, a ordem tem de sair dos pontos; ou um '
     'ORDEM_OFICIAL)',
     'https://www.rsssf.org/tablesr/rus06.html', 'alta', 'coleta-europa', 'aberto'),
    ('RUS1-002', 'B classificação', '1993; 2001', 'CSKA Moscow; KAMAZ; Spartak Vladikavkaz; Rostov',
     '1993: 9º KAMAZ, 10º CSKA (30 pontos); 2001: 11º Rostov, 12º Spartak Vladikavkaz (Alania) (32 pontos) - a ordem da Wikipédia '
     'en.',
     'A RSSSF e a Wikipédia ru dão 1993: 9º CSKA, 10º KAMAZ (mini-tabela do confronto direto: CSKA 5 pts 8-3, KAMAZ 5 pts 4-3); '
     '2001: 11º Alania, 12º Rostselmash (mini-tabela Rotor 9, Alania 6, Rostselmash 3) | SUGESTÃO: 1993 9º CSKA Moscow, 10º KAMAZ; '
     '2001 11º Spartak Vladikavkaz, 12º Rostov; fonte: https://www.rsssf.org/tablesr/rus93.html, '
     'https://www.rsssf.org/tablesr/rus01.html e ' + RU + 'Чемпионат_России_по_футболу_1993; mexer em: coleta/rus-1/importar.py '
     '(fonte_ordem: com a RSSSF e a ru contra a en, seguir a RSSSF; ou ORDEM_OFICIAL)',
     'https://www.rsssf.org/tablesr/rus93.html', 'alta', 'coleta-europa', 'aberto'),
    ('RUS1-003', 'B classificação (D-74)', '1992', 'todos',
     'Os 20 clubes com os números de todos os jogos (26 ou 30) e os pontos da tabela final, acertados por ajuste_pontos de -2 a -20 '
     '(ex.: Spartak 26 j 18-7-1 62-19, 24 pts, ajuste -19; Presnya -20), que o painel mostra como punição.',
     'A tabela publicada do grupo do título (RSSSF rus92 e Wikipédia ru "Турнир за 1—8 места") é de 14 jogos (Spartak 14 10-4-0 '
     '36-12 24); a do grupo de rebaixamento, de 22 jogos. A D-74 A manda a tabela publicada da última fase, como o urs-1 faz em '
     '1960-1969 | SUGESTÃO: números da tabela do grupo final (14 e 22 jogos) e ajuste 0; fonte: '
     'https://www.rsssf.org/tablesr/rus92.html; mexer em: coleta/rus-1/importar.py (classificação de 1992, a regra "levar" do '
     'urs-1)',
     'https://www.rsssf.org/tablesr/rus92.html', 'media', 'coleta-europa', 'aberto'),
    ('RUS1-004', 'C datas', '1992-2006', '',
     'As 314 datas do ogol a um dia das da RSSSF (até 2006) ficaram com o ogol, "sem 3ª fonte".',
     'O transfermarkt (fonte nova: gesamtspielplan RU1) dá a data da RSSSF: nas temporadas conferidas, 6 em 1995, 14 em 1998 e 64 '
     'em 2003 diferem do pacote em um dia (a coleta contou 6, 15 e 63 diferenças ogol x RSSSF), e os exemplos do relatório batem '
     'com a RSSSF (2003 CSKA x Rubin: TM 16/03, RSSSF 16/03, pacote 15/03; 1998 Rotor x Shinnik: TM 04/04, RSSSF 04/04, pacote '
     '05/04) | SUGESTÃO: baixar o calendário do transfermarkt de 1992 a 2006 (15 páginas, saison_id = ano - 1) e, quando ele bate '
     'com a RSSSF, ficar com essa data; fonte: https://www.transfermarkt.com/premier-liga/gesamtspielplan/wettbewerb/RU1/saison_id/2002; '
     'mexer em: coleta/rus-1/baixar.py (tm) e coleta/rus-1/importar.py (regra de datas até 2006)',
     'https://www.transfermarkt.com/premier-liga/gesamtspielplan/wettbewerb/RU1/saison_id/2002', 'media', 'coleta-europa', 'aberto'),
    ('RUS1-005', 'C datas (ano)', '1999', 'Spartak Moscow; Krylia Sovetov Samara',
     'Spartak Moscow 3-0 Krylia Sovetov (29ª rodada) em 2000-04-07, na temporada de 1999 ("data da RSSSF (o jogo remarcado); o '
     'ogol dá 1999-10-30").',
     'O transfermarkt dá 07/04/1999 (o jogo da 29ª rodada antecipado); a data de 2000 está fora da temporada (a varredura acusa) | '
     'SUGESTÃO: 1999-04-07; fonte: https://www.transfermarkt.com/premier-liga/gesamtspielplan/wettbewerb/RU1/saison_id/1998; '
     'mexer em: coleta/rus-1/importar.py (data da RSSSF do jogo remarcado: o ano numa temporada de ano civil)',
     'https://www.transfermarkt.com/premier-liga/gesamtspielplan/wettbewerb/RU1/saison_id/1998', 'media', 'coleta-europa', 'aberto'),
    ('RUS1-006', 'D artilheiros', '2004', 'Aleksandr Kerzhakov',
     '2004 sem artilheiro.',
     'RSSSF rustops: "2004 Aleksandr Kerzhakov Zenit 18 30"; Wikipédia ru 2004: "лучший бомбардир Александр Кержаков", 18; o '
     'leitor exige 2 espaços entre o jogador e o clube, e "Kerzhakov Zenit" tem um só | SUGESTÃO: 2004 Aleksandr Kerzhakov (Zenit '
     'Saint Petersburg) 18; fonte: https://www.rsssf.org/tablesr/rustops.html e ' + RU + 'Чемпионат_России_по_футболу_2004; mexer '
     'em: coleta/rus-1/importar.py, artilheiros() (colunas fixas; o mesmo defeito do urs-1, URS1-004)',
     'https://www.rsssf.org/tablesr/rustops.html', 'media', 'coleta-europa', 'aberto'),
    ('RUS1-007', 'E clubes (identidade)', '2020/21', 'Rotor Volgograd',
     'O Rotor de 2020/21 usa a mesma chave do Rotor de 1992 a 2004 e do soviético (Traktor/Torpedo Stalingrado).',
     'A Wikipédia ru: o Rotor foi liquidado várias vezes e "возрождался на базе команд «Ротор-2», «Волгоград»"; o de 2020/21 é o '
     '"Ротор-Волгоград", criado em maio de 2016 depois de o ГАУ ВО ФК «Ротор» ser liquidado em 2015; o footballfacts separa '
     '"«Баррикады», «Ротор» (1923—2012)" do "«Волгоград», «Ротор»" | SUGESTÃO: decisão do Guilherme (RUS1-D2); pela D-29 a 2 e '
     'pelo caso Pas Hamedan, o de 2020/21 seria outro clube; fonte: ' + RU + 'Ротор_(футбольный_клуб) (seções "Перезагрузка" e '
     '"История"); mexer em: coleta/comum-europa/clubes_rus.py (chave própria por temporada, como o POR_TEMPORADA do urs-1)',
     RU + 'Ротор_(футбольный_клуб)', 'media', 'coleta-europa', 'aberto'),
    ('RUS1-008', 'E clubes (identidade)', '2001-2009', 'Torpedo-ZIL Moscow; FC Moscow',
     'Torpedo-ZIL (2001 a 2003) e FC Moscow (2004 a 2009) em dois cadastros (PE-43, aprovado em 24/12 pela identidade 1).',
     'Prova nova: a Wikipédia ru tem um artigo só ("Москва (футбольный клуб)", 1997-2010: "Торпедо-ЗИЛ" -> "Торпедо-Металлург" -> '
     '"Москва") e liga o Torpedo-ZIL de 2001-2002 e o Torpedo-Metallurg de 2003 a ele; o próprio artigo en do Torpedo-ZIL diz '
     '"dissolved 2004 (became FC Moscow)"; a manchete do Sport-Express citada pela en: "Торпедо-Металлург меняет название на '
     '«Москву»" | SUGESTÃO: decisão do Guilherme (RUS1-D1); pela D-29 a 3 (troca de nome na mesma cidade) seria um clube só; '
     'fonte: ' + RU + 'Москва_(футбольный_клуб); mexer em: coleta/comum-europa/clubes_rus.py (FAMILIAS)',
     RU + 'Москва_(футбольный_клуб)', 'baixa', 'coleta-europa', 'aberto'),
    ('RUS1-009', 'C jogos (mando e data)', '1992; 2010', 'Lokomotiv Moscow; Anzhi; Spartak Vladikavkaz; Amkar; CSKA; Ural; Tekstilshchik',
     '2010: Lokomotiv 2-1 Anzhi (10/07) e Anzhi 0-1 Lokomotiv (31/10), pelo CORRIGE_MANDO (RSSSF + matriz en); Spartak '
     'Vladikavkaz x Amkar e Anzhi x CSKA em 28/03/2010; 1992: Uralmash x Tekstilshchik em 12/08.',
     'O transfermarkt dá Anzhi 1-2 Lokomotiv em 10/07 e Lokomotiv 1-0 Anzhi em 31/10, como o ogol e a ESPN; a matriz da Wikipédia '
     'ru fica com a RSSSF (Lokomotiv 2-1, Anzhi 0-1): 3 x 3. O TM dá 26/03/2010 aos dois jogos de 28/03 e 05/08/1992 ao de 12/08 | '
     'SUGESTÃO: uma 4ª fonte (premierliga.ru, Sport-Express) antes de mexer; fonte: '
     'https://www.transfermarkt.com/premier-liga/gesamtspielplan/wettbewerb/RU1/saison_id/2009; mexer em: '
     'coleta/rus-1/importar.py (CORRIGE_MANDO 1205831)',
     'https://www.transfermarkt.com/premier-liga/gesamtspielplan/wettbewerb/RU1/saison_id/2009', 'baixa', 'coleta-europa', 'aberto'),
    ('RUS1-010', 'A edições e títulos', 'todas', '',
     '34 edições; campeão, vice, 3º e rebaixados.',
     'Campeão, vice e 3º iguais à tabela "Призёры" da Wikipédia ru nas 34; tabelas da ru (1993 a 2025/26): 528 de 534 linhas '
     'iguais (as 6 diferenças são o RUS1-001 e o RUS1-002); rebaixados iguais às marcas da ru em todas (as outras marcas são '
     'desistências, licença e dissolução, já tratadas pela D-18); 2011/12 com as 352 rodadas e datas iguais ao transfermarkt; '
     'continuidade com o urs-1 conferida (Spartak, CSKA, Dinamo, Lokomotiv, Torpedo Moscou, Zenit, Krylia Sovetov, Rotor, '
     'Shinnik, Ural, Fakel, Kuban e Spartak Vladikavkaz com a mesma chave; o Volga, não: URS1-001)',
     RU + 'Чемпионат_России_по_футболу', 'baixa', 'coleta-europa', 'nao-e-erro'),
    ('RUS1-011', 'D artilheiros', '1992', 'Veli Kasumov',
     'Veli Kasumov (Dynamo Moscow) 16.',
     'A Wikipédia ru põe Yuri Matveev (Uralmash) 20 na infobox, mas a en diz "Gasimov was the official top scorer as Matveyev and '
     'Garin did not play in the Championship Round", como a RSSSF | SUGESTÃO: nenhuma (D-75: RSSSF e en)',
     RU + 'Чемпионат_России_по_футболу_1992', 'baixa', 'coleta-europa', 'nao-e-erro'),
]
pasta = sys.argv[1]
for nome, lst, slug in (('achados_URS1.csv', URS, 'urs-1'), ('achados_RUS1.csv', RUSL, 'rus-1')):
    with open(os.path.join(pasta, nome), 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow(CAB)
        for (i, item, ed, clube, painel, fonte_diz, fonte, grav, quem, sit) in lst:
            w.writerow([i, slug, item, ed, clube, painel, fonte_diz, fonte, grav, quem, sit])
    print(nome, len(lst))
