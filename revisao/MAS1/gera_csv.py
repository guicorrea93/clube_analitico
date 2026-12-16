"""Revisão MAS1: escreve SCRATCH/RC6/achados_MAS1.csv (1ª revisão do mas-1, pacote do commit f3bef587, 16/12/2026).
Uso (raiz): python -I revisao/MAS1/gera_csv.py <caminho do csv>"""
import csv, sys

C = 'mas-1'
Q = 'coleta-asia'
R = []


def a(item, edicao, clube, painel, fonte_diz, fonte, grav, quem=Q, sit='aberto'):
    R.append([f'MAS1-{len(R) + 1:03d}', C, item, edicao, clube, painel, fonte_diz, fonte, grav, quem, sit])


RS = 'https://www.rsssf.org/tablesm/'
MSL = 'https://ms.wikipedia.org/wiki/Senarai_pemenang_Liga_Super'
DIM = 'https://malaysiafootball-dimos.blogspot.com/'
TM = 'https://www.transfermarkt.com/malaysia-super-league/gesamtspielplan/wettbewerb/MYS1/saison_id/'

# 001
a('B classificação (formato de tabela de 1995)', '1995', '15 clubes',
  'classificação de 1995 com os pontos = número de vitórias (Pahang 20, Selangor 15, Sarawak 15, Kedah 12, Sabah 13...) e V/E/D/GP/GC vazios; tabelas_publicadas igual; pontos_vitoria vazio',
  'a RSSSF dá a linha inteira sem traço entre os gols ("1.PAHANG (Pah) 28 20 5 3 46 23 65"); a ms dá o campeão 28 20 5 3 46 23 65 | SUGESTÃO: ler J V E D GP GC Pts: 65, 54, 54, 45, 44, 42, 40, 39, 36, 32, 30, 28, 26, 24, 23 (Pahang, Selangor, Sarawak, Kedah, Sabah, Johor FA, Perak, Terengganu, Brunei, Perlis, Negeri Sembilan, KL, Melaka, Penang, Kelantan); pontos_vitoria 3; fonte: ' + RS + 'malay95.html ; ' + MSL + ' ; mexer em: coleta/mas-1/ler_rsssf.py (regex de tabela com os gols separados por espaço; hoje cai na TABELA_CURTA e pega o V como pontos)',
  RS + 'malay95.html (Final Table)', 'alta')
# 002
a('B classificação (pontos por vitória de 1990)', '1990', '10 clubes',
  'tabela da Wikipédia com 3 pontos por vitória: Selangor 35 (campeão) abaixo do Singapore FA 36 em pontos; Perak 34, KL 26, Johor 27...; pontos_vitoria 3',
  'em 1990 a vitória valia 2: RSSSF "Final Standings" Selangor 25, Singapore 25, Perak 24, Johor 20, KL 19, Kedah 19, Pahang 18, Sabah 15, Perlis 11, Sarawak 5; a ms (Senarai pemenang) dá Selangor 18 10 5 3 37 18 25; o arquivo dimos dá a mesma tabela com 25/25/24 | SUGESTÃO: pontos = 2V+E (Johor 20 pela RSSSF e pelo dimos; V/E/D da Wikipédia dão 19: deixar 20 e o V/E/D com aviso), ordem da RSSSF (Johor 4º, KL 5º), pontos_vitoria 2; fonte: ' + RS + 'malay90.html ; ' + MSL + ' ; ' + DIM + '2011/10/liga-semi-pro-1990.html ; mexer em: coleta/mas-1/wiki.py (tabela(): pontos com o valor da época, não o 3 do Module:Sports table) e importar.py (pontos por vitória de 1990)',
  RS + 'malay90.html', 'alta')
# 003
a('B rebaixados sem marca (THA1-015 herdado)', '1988; 1989; 1990; 1992; 1997; 1999; 2003; 2004; 2011; 2012; 2015', '28 clubes',
  'situacao vazia para quem caiu: 1988 10º-17º (Negeri Sembilan, Terengganu, Perak, Melaka, Perlis, Sabah, Brunei, Air Force: divisão em duas em 1989); 1989 Penang, Kelantan; 1990 Perlis, Sarawak; 1992 Sabah (repescagem); 1997 Johor FA, Kelantan (torneio de classificação de 1998); 1999 Kedah; 2003 Johor Darul Ta\'zim (Johor FC), Melaka Telekom, Kelantan (play-off da Super League); 2004 Sarawak, Kedah; 2011 Sri Pahang, Perlis; 2012 Sarawak, Kedah, Sabah (repescagem); 2015 ATM (repescagem)',
  'RSSSF 1989/1990 "Relegated" nas Final Standings (a tabela veio da Wikipédia e a marca ficou para trás); dimos 1989 "Kelantan dan Pulau Pinang diturunkan"; Wikipédia en 1990 result9/10=R; RSSSF 1992 "Sabah 2-2 0-3 Kelantan" e en "Relegated"; RSSSF 1998 Qualifying Tournament (Johor 0-1 1-1 Olympic 2000; Penang x Kelantan); en 1999 "relegated = Kedah"; RSSSF 2003 "Super League play-off" 7º-10º (só o Sarawak ficou); ms 2004 "Diturunkan ke Liga Perdana" (Sarawak, Kedah); RSSSF 2011 linha de queda abaixo do 12º; RSSSF 2012 "NB: Sabah and Sarawak relegated... Kedah relegated"; RSSSF 2015 "Relegation Playoff" (ATM jogou a Premier League 2016) | SUGESTÃO: situacao "rebaixado" com a observação de cada caso (D-18: marcar o que a fonte chama de queda, com o motivo; 1988 "divisão da liga em duas em 1989"); fonte: ' + RS + 'malay89.html ; ' + RS + 'malay2012.html ; https://ms.wikipedia.org/wiki/Liga_Super_Malaysia_2004 ; mexer em: coleta/mas-1/importar.py (situacao: ler também "Relegation Playoff"/"play-off" + resultado, e as marcas da RSSSF quando a tabela vem da Wikipédia) e explicacoes.py (casos sem marca na fonte: 1988, 1997, 1999, 2004, 2011)',
  RS + 'malay89.html ; ' + RS + 'malay90.html ; ' + RS + 'malay92.html ; ' + RS + 'malay03.html ; ' + RS + 'malay2012.html ; ' + RS + 'malay2015.html', 'media')
# 004
a('B rebaixado readmitido', '2009', 'Sri Pahang',
  'Sri Pahang 13º de 2009 com situacao "rebaixado", e está na edição de 2010',
  'RSSSF malay09: "[*] Pahang later reprieved from relegation due to withdrawals of Kuala Muda and UPB-MyTeam for 2010"; ms 2010 tem o Pahang FA entre os 14 | SUGESTÃO: sem marca, observação "rebaixado em campo, readmitido pelas desistências do Kuala Muda Naza e do UPB-MyTeam" (D-18 d); fonte: ' + RS + 'malay09.html ; mexer em: coleta/mas-1/importar.py (situacao) / explicacoes.py',
  RS + 'malay09.html', 'media')
# 005
a('B classificação (pontos negativos)', '2020', 'PDRM',
  'PDRM 12º com 11 jogos, V/E/D e gols vazios, 0 pontos e sem ajuste',
  'RSSSF: "12.PDRM 11 0 2 9 5-29 -1 [-3] [P] Relegated"; ms 2020: "PDRM telah ditolak 3 mata oleh FAM atas sebab kelewatan membayar gaji"; os jogos do pacote dão 0-2-9, 5-29 | SUGESTÃO: 11 0 2 9 5 29, pontos -1, ajuste -3 (motivo: salários atrasados); fonte: ' + RS + 'malay2020.html ; https://ms.wikipedia.org/wiki/Liga_Super_Malaysia_2020 ; mexer em: coleta/mas-1/ler_rsssf.py (TABELA: pontos com sinal, -?\\d+)',
  RS + 'malay2020.html', 'media')
# 006
a('C placar (tabela de 2001 que não fecha)', '2001', 'Melaka United x Kelantan',
  '14/07/2001 Melaka United 1-1 Kelantan (RSSSF); por isso a tabela calculada difere da publicada (Kelantan 11-6-5 33-20 x 11-5-6 33-21; Melaka 5-5-12 24-38 x 6-4-12 25-38)',
  'Soccerway: 14/07/2001 Melaka United 2-1 Kelantan; com 2-1 as tabelas da RSSSF e da Wikipédia fecham para os dois | SUGESTÃO: 2-1, observação "a lista de jogos da RSSSF dá 1-1; tabela da RSSSF e Soccerway dão 2-1"; fonte: https://int.soccerway.com/malaysia/super-league-2001/results/ ; mexer em: coleta/mas-1/explicacoes.py (correção de placar com prova) e importar.py',
  'https://int.soccerway.com/malaysia/super-league-2001/results/', 'media')
# 007
a('C datas do ogol (THA1-009 herdado)', '2009; 2010; 2017; 2018; 2019', '15 jogos',
  'datas do ogol: 2009 Kelantan x Plus FC 03/01; 2010 rodada de 17/07 em 20/07 (Selangor x Penang, NS x Perak, KL x Kelantan, Plus x Kedah, Sri Pahang x Perlis, Terengganu x Johor FA, JDT x T-Team); 2017 Kelantan x Melaka 21/01, Kelantan x JDT 21/04, Kedah x JDT 04/11; 2018 PKNS x Kelantan 17/03; 2019 PKNP x Perak 30/04, PJ City x Perak 16/06, JDT x PJ City 10/07',
  'RSSSF e transfermarkt dão (Soccerway também em 2019): 26/05/2009; 17/07/2010 (os 7); 21/02, 12/04 e 28/10/2017; 09/03/2018; 27/04, 14/06 e 16/07/2019. Em 3 deles (Kedah x JDT 2017, PKNS x Kelantan 2018, PKNP x Perak 2019) a coleta trocou o placar do ogol pelo da RSSSF e deixou a data do ogol, que é de outro jogo | SUGESTÃO: a data das duas fontes (lista em revisao/MAS1/datas.txt, "PACOTE ERRADO"); fonte: ' + TM + '2016 (e 2008, 2009, 2017, 2018) ; ' + RS + 'malay2017.html ; mexer em: coleta/mas-1/importar.py (casamento ogol x RSSSF: quando o placar vem da RSSSF, a data também; data da RSSSF quando difere da do ogol por mais de 1 dia)',
  'revisao/MAS1/datas.txt ; ' + TM + '2018', 'media')
# 008
a('B classificação (gols da Wikipédia em 1993)', '1993', 'Perak',
  'Perak 3º com 9-7-2 e 3 gols pró (3-13)',
  'Wikipédia en 1993: gf_PER=3 (erro de digitação): a soma dos gols pró (241) fica 20 abaixo da dos gols contra (261); a RSSSF só tem os pontos | SUGESTÃO: 23-13 (o que fecha a soma), com aviso; fonte: https://en.wikipedia.org/wiki/1993_Liga_Semi-Pro_Divisyen_1 ; mexer em: coleta/mas-1/explicacoes.py (conserto da tabela da Wikipédia de 1993) e wiki.py',
  'https://en.wikipedia.org/wiki/1993_Liga_Semi-Pro_Divisyen_1', 'media')
# 009
a('E clube duplicado (decisão MAS1-D2)', '2023; 2024/25; 2025/26', 'Kelantan Darul Naim / Kelantan The Real Warriors',
  'dois cadastros: "Kelantan Darul Naim" (Kelantan United 2023, KDN 2024/25) e "Kelantan The Real Warriors" (2025/26), separados pela coleta',
  'o artigo en que a própria coleta baixou (data/coleta/mas-1/wikipedia/clubes/Kelantan_The_Real_Warriors_F.C..txt, igual ao Kelantan_Darul_Naim_F.C..txt) dá "founded 2016 as MPKB-BRI UBeS, 2017 Kelantan United, 2024 Kelantan Darul Naim, 2025 Kelantan The Real Warriors"; o transfermarkt usa o mesmo clube (verein 77911) para Kelantan United, Kelantan Darul Naim e Kelantan The Real Warriors; RSSSF 2025: "Kelantan United FC were renamed Kelantan Darul Naim FC" | SUGESTÃO: um clube só (troca de nome, D-29 a 3), nome de exibição "Kelantan The Real Warriors" com os nomes de época; fonte: https://en.wikipedia.org/wiki/Kelantan_The_Real_Warriors_F.C. ; https://www.transfermarkt.com/kelantan-united/startseite/verein/77911 ; mexer em: coleta/mas-1/clubes_mas.py (REGRAS: kelantan (united|darul naim|trw|the real warriors) -> um clube)',
  'https://en.wikipedia.org/wiki/Kelantan_The_Real_Warriors_F.C.', 'media')
# 010
a('E identidade (decisão MAS1-D1)', '1988', 'Royal Malaysian Air Force / ATM',
  '"Royal Malaysian Air Force" (1988, 17º) num cadastro à parte do ATM (Armed Forces, 1983-1987 e 2013-2015); a coleta deixou "a confirmar"',
  'o arquivo dimos chama o 17º de 1988 de "ATM" com os mesmos números (16 0 4 12 9-40 4); a RSSSF chama de "Air Force" também o time de 1992 que o dimos dá como ATM (Divisão 2: 14 2 6 6 13-25 10 nas duas), e o dimos dá o ATM em 1990 e 1991 (técnico Bill Asprey); o Royal Malaysian Air Force FC é clube filiado do ATM (Wikipédia en) | SUGESTÃO: juntar ao ATM com o nome de época "Air Force" (se o Guilherme aceitar); fonte: ' + DIM + '2011/09/piala-malaysia-1988.html ; ' + DIM + '2012/03/liga-semi-pro-1992.html ; ' + RS + 'malay92.html ; mexer em: coleta/mas-1/clubes_mas.py (REGRAS: ^air force$ -> ATM)',
  DIM + '2011/09/piala-malaysia-1988.html ; ' + RS + 'malay88.html', 'media')
# 011
a('D artilheiro', '2004', 'Indra Putra Mahayuddin / Frank Seator',
  'artilheiros de 2004 empatados: Frank Seator (Perak) 14 e Indra Putra Mahayuddin (Sri Pahang) 14',
  'um gol do Indra Putra está com a grafia "Indra Putra Mahayudin" (jogo 2004-0005, minuto 71), e a soma separa as grafias: são 15; a ms (Liga Super Malaysia, Penjaring Terbanyak) dá "2004 Indra Putra, Pahang, 15" | SUGESTÃO: 2004 Indra Putra Mahayuddin (Sri Pahang) 15, sozinho (duas fontes: soma dos autores da RSSSF e ms, D-75); fonte: https://ms.wikipedia.org/wiki/Liga_Super_Malaysia ; mexer em: coleta/mas-1/importar.py (normalizar o nome do autor antes de somar; ou um dicionário de grafias em explicacoes.py)',
  'https://ms.wikipedia.org/wiki/Liga_Super_Malaysia', 'media')
# 012
a('D gols contra como gols normais', '2003; 2004; 2005', '11 gols',
  '11 gols com tipo "normal" e " og" no nome do jogador (2003-0043 Azmil Azali og, 2003-0092, 2003-0107, 2003-0127, 2003-0138, 2004-0053, 2004-0055 (2), 2004-0060, 2005-0080, 2005-0081): contam para o jogador',
  'na RSSSF "og" é gol contra | SUGESTÃO: tipo "contra" e o nome sem " og"; fonte: ' + RS + 'malay03.html ; mexer em: coleta/mas-1/ler_rsssf.py (autores(): reconhecer " og" além do "(og)")',
  RS + 'malay03.html ; ' + RS + 'malay04.html', 'baixa')
# 013
a('B saídas sem nota (THA1-016)', '1986; 1994; 2002; 2005/06; 2006/07; 2007/08; 2009; 2010; 2011; 2015; 2017; 2022; 2023; 2024/25', '22 clubes',
  'clubes que saem da liga sem rebaixamento e sem observação',
  '1986 Sabah desistiu em 18/03/1986 com 12 jogos (resultados anulados: dimos); 1994 Singapore FA deixou a liga; 2002 NS Chempaka "pulled out" (RSSSF 2003); 2005/06 Selangor MPPJ "failed to register" (RSSSF 2006/07); 2006/07 Melaka United (13º e último, fora em 2007/08) e Melaka Telekom (não se inscreveu, RSSSF 2007/08); 2007/08 DPMM excluído (suspensão da federação do Brunei, RSSSF 2009); 2009 Kuala Muda Naza e UPB-MyTeam desistiram; 2010 Plus FC substituído pelo Harimau Muda A; 2011 Harimau Muda A substituído pelo Lions XII; 2015 Lions XII dissolvido; 2017 Felda United (licença negada) e T-Team (desistiu); 2022 Petaling Jaya City (desistiu), Melaka United e Sarawak United (licença negada); 2023 Kelantan FC (expulso); 2024/25 Perak e Kedah (expulsos por finanças) e Sri Pahang (desistiu) | SUGESTÃO: observação na classificação final de cada um; fonte: notas das tabelas da RSSSF (' + RS + 'malay2017.html , malay2022.html , malay2026.html ...) e ' + DIM + '2011/11/piala-malaysia-1986.html ; mexer em: coleta/mas-1/explicacoes.py / importar.py (observação a partir das notas "Withdrew", "Denied License", "expelled" da tabela)',
  RS + 'malay2022.html ; ' + RS + 'malay2026.html', 'baixa')
# 014
a('B classificação (ordem)', '2013', 'PKNS / Perak',
  'PKNS 7º com 28 pontos acima do Perak 8º com 29 (a varredura avisa "pontos fora de ordem")',
  'a RSSSF inverte os dois; a Wikipédia en 2013 dá Perak 7º (8-5-9, 29) e PKNS 8º (8-4-10, 28) | SUGESTÃO: Perak 7º, PKNS 8º; fonte: https://en.wikipedia.org/wiki/2013_Malaysia_Super_League ; mexer em: coleta/mas-1/explicacoes.py (ordem da tabela de 2013)',
  'https://en.wikipedia.org/wiki/2013_Malaysia_Super_League', 'baixa')
# 015
a('A edições (número de clubes e pontos por vitória)', '1982; 1986; 1987; 1991; 1995; 1999', '',
  'edicoes.csv: 1982 com num_clubes 3 (só os 3 primeiros são conhecidos); pontos_vitoria vazio em 1986, 1987, 1991, 1995 e 1999',
  'RSSSF 1986 "NB: 3 points/win"; dimos 1986-1988 com V/E/D que dão 3 por vitória; 1991 2 por vitória (ms e dimos: Johor 18 9 4 5 37-21 22); 1995 3 (MAS1-001); 1999 3 + 1 ponto da disputa de pênaltis; 1982: a RSSSF fala em 3 primeiros e nos classificados do 4º ao 8º (eram 16 ou 17 times) | SUGESTÃO: pontos_vitoria 3 (1986, 1987, 1995, 1999) e 2 (1991); 1982 num_clubes vazio (ou o número real) com a observação que já existe; fonte: ' + RS + 'malay86.html ; ' + MSL + ' ; mexer em: coleta/mas-1/importar.py (pontos por vitória de cada época, quando a tabela não tem V/E/D)',
  RS + 'malay86.html ; ' + MSL, 'baixa')
# 016
a('C hora (THA1-012 herdado)', '2009 a 2024/25', '1.747 jogos do ogol',
  'hora do ogol no horário de Brasília: 10:00 (709 jogos), 09:45 (388), 11:00, 09:15...; ex.: 24/02/2023 JDT x Terengganu às 10:00',
  'os jogos da noite na Malásia começam às 20:45-21:00 (UTC+8) = 09:45-10:00 em Brasília (UTC-3); o transfermarkt dá esse jogo às 2:00 PM no horário da Europa central (13:00 UTC = 21:00 em Kuala Lumpur = 10:00 em Brasília) | SUGESTÃO: somar 11 horas (horário local da Malásia), como na correção pedida para o tha-1 e o qat-1; fonte: ' + TM + '2022 ; mexer em: coleta/mas-1/baixar_ogol.py ou importar.py (hora do ogol -> UTC+8)',
  'https://www.ogol.com.br (calendário liga-malaia)', 'baixa')
# 017
a('C datas a 1 dia (RSSSF sozinha)', '2017; 2019', '3 jogos',
  'pacote com a data da RSSSF: 10/05/2017 Sarawak 1-1 Selangor e PKNS 4-4 Kedah; 19/04/2019 JDT 3-1 PKNS',
  'ogol e transfermarkt concordam em 09/05/2017 e 20/04/2019 | SUGESTÃO: conferir com uma 3ª fonte (Soccerway 2017, malaysianfootballleague.com) antes de trocar; fonte: ' + TM + '2016 ; ' + TM + '2018 ; mexer em: coleta/mas-1/importar.py (regra "data da RSSSF quando a do ogol é a do dia seguinte": aqui a do ogol é a do dia anterior)',
  TM + '2016 ; ' + TM + '2018', 'baixa')
# 018
a('C mando repetido (sem 2ª fonte)', '1997; 1998', 'Brunei FA e outros',
  'o mesmo mandante nos dois jogos do par: 1997 Brunei x Kelantan (03/05 e 09/08), Selangor x Perak (10/05 e 02/09); 1998 Brunei x Olympic 2000 (04/04 e 06/06), Brunei x Negeri Sembilan (09/05 e 21/07)',
  'a RSSSF dá assim; transfermarkt e Soccerway não cobrem 1997-1998 | SUGESTÃO: deixar e conferir quando houver fonte (arquivo da FAM, New Straits Times); fonte: ' + RS + 'malay97.html ; mexer em: nada por ora',
  RS + 'malay97.html ; ' + RS + 'malay98.html', 'baixa')
# 019
a('C jogos de 1989 x arquivo dimos', '1989', 'KL x Selangor; Sri Pahang x Johor FA',
  '01/07/1989 Kuala Lumpur 3-0 Selangor; 05/07/1989 Pahang 2-0 Johor (RSSSF, "Known Results")',
  'o dimos dá 01/07 Selangor 0-3 Kuala Lumpur (mando trocado) e 05/07 Pahang 2-1 Johor; os outros 23 dos 25 jogos batem (data, mando e placar) | SUGESTÃO: conferir com uma 3ª fonte; se o dimos entrar (MAS1-D3), os 72 jogos de 1989 vêm dele; fonte: ' + DIM + '2011/10/liga-semi-pro-1989.html ; mexer em: coleta/mas-1/explicacoes.py',
  DIM + '2011/10/liga-semi-pro-1989.html', 'baixa')
# 020
a('F bandeiras', '', 'Malásia, Singapura, Brunei',
  'painel/bandeiras/ sem my.png, sg.png e bn.png (países novos MAS, SGP e BRU do pacote)',
  'os países entram com o mas-1 (paises.csv) | SUGESTÃO: incluir as 3 bandeiras na carga; fonte: data/coleta/mas-1/pacote/paises.csv ; mexer em: painel/bandeiras/ (carga do agente 1)',
  'data/coleta/mas-1/pacote/paises.csv', 'baixa', quem='banco-painel')
# 021
a('D artilheiros que faltam (D-75)', '1994; 1995; 1997; 1999; 2005/06 a 2025/26', '',
  'artilheiros só em 2002-2005 (soma dos autores)',
  'RSSSF e ms concordam em 1997 (Laszlo Repasi, Perak, 19), 1999 (Azman Adnan, Penang, 13) e 2024/25 (Bergson, JDT, 32); a ms tem a lista de 1997 a 2025/26 e o transfermarkt a de cada temporada desde 2003; a RSSSF dá 1994 (Hashim Mustapha 25) e 1995 (Scott Ollerenshaw 22) | SUGESTÃO: entrar onde duas fontes se conferem (D-75): 1997, 1999, 2024/25 já; 2005/06 a 2023 com o transfermarkt (torschuetzenliste) + ms; fonte: https://ms.wikipedia.org/wiki/Liga_Super_Malaysia ; ' + RS + 'malay97.html ; mexer em: coleta/mas-1/importar.py (artilheiros de fonte, além da soma)',
  'https://ms.wikipedia.org/wiki/Liga_Super_Malaysia', 'baixa')
# 022
a('C edições sem jogos (fontes novas)', '1986 a 1992; 2011; 2012', '',
  'sem jogos em 1982-1988, 1990-1993, 2011 e 2012; 1989 com 25 de 72; 1987 e 1991 só com os pontos',
  'arquivo malaysiafootball-dimos (blog com resultado, data e estádio, citado pela Wikipédia en): 1986 138, 1987 143, 1988 143, 1989 72 da 1ª divisão, 1990 186, 1991 187, 1992 189 jogos (com as copas), e as tabelas completas de 1987 e 1991; os jogos refazem as tabelas da RSSSF em quase todos os clubes (revisao/MAS1/dimos.py); transfermarkt 2012 (saison_id 2011): 182 jogos, 8 dos 14 clubes fecham com a tabela da RSSSF; Soccerway 2011: 113 de 182 | SUGESTÃO: importar 1986-1992 do dimos (decisão MAS1-D3) e 2012 do transfermarkt, conferindo com as tabelas da RSSSF; 2011 com o Soccerway onde fechar; fonte: ' + DIM + '2011/10/liga-semi-pro-1990.html ; ' + TM + '2011 ; https://int.soccerway.com/malaysia/super-league-2011/results/ ; mexer em: coleta/mas-1/ (novo leitor do dimos e do transfermarkt)',
  DIM + '2007/10/malaysia-football-league-league.html', 'baixa')
# 023
a('C placares de 2005 x Wikipédia', '2005', '',
  'relatório da coleta: 28 placares diferentes da matriz da Wikipédia',
  'em 2005 cada par jogou 3 vezes (8 clubes, 84 jogos) e a matriz só tem 2 jogos por par; o transfermarkt bate os 84 (data, mando e placar) | não é erro; fonte: ' + TM + '2004',
  TM + '2004', 'baixa', sit='nao-e-erro')
# 024
a('C 2010: Johor FA x Johor FC', '2010', 'Johor FA / Johor Darul Ta\'zim',
  '47 placares e 26 mandos "diferentes" do transfermarkt, todos com um dos dois Johor',
  'o transfermarkt troca os dois Johor em 2010; com a troca, 170 dos 181 jogos batem em tudo e os outros 11 são datas (os 7 da rodada de 17/07, MAS1-007, e 4 a 1 dia); o pacote = RSSSF = matriz da Wikipédia | não é erro; fonte: ' + TM + '2009 ; ' + RS + 'malay2010.html',
  TM + '2009', 'baixa', sit='nao-e-erro')
# 025
a('E identidade do Johor (FA x JDT) e das privatizações', '', 'Johor FA; Johor Darul Ta\'zim; 37 clubes',
  'Johor FA (1983-2001, 2010; campeão de 1991) separado do Johor Darul Ta\'zim (= Johor FC, 2002 em diante); FA e FC privatizados juntos',
  'a ms liga o título de 1991 ao "Johor Darul Ta\'zim II FC" (Senarai pemenang); o Soccerway chama o Johor até 2001 de "Johor DT II"; o transfermarkt separa "Johor FA" (johor-darul-tazim-ii, verein 7013) do JDT (15817) e usa um id só para cada FA/FC privatizado (Selangor, Pahang, Penang, Kedah, Perak, Sabah, Terengganu, KL, Melaka FA/United, NS...); as honras do JDT (Wikipédia en) não têm 1991 | certo; fonte: ' + MSL + ' ; https://www.transfermarkt.com/johor-darul-tazim-ii/startseite/verein/7013',
  MSL, 'baixa', sit='nao-e-erro')
# 026
a('A campeões e vices', 'todas', '',
  '44 campeões e os vices conferidos',
  'campeões 44/44 contra a ms (Senarai pemenang Liga Super, 1982-2024/25; Liga Super Malaysia, 2025/26) e o índice do dimos; vices 2004-2025/26 21/22 contra a ms (em 2015 a ms troca o vice e o 3º; os 132 jogos do transfermarkt dão Pahang 44 x Selangor 39, como o pacote) e 1986-1992 7/7 contra as tabelas do dimos; 3º lugar 2004-2025/26 21/22 | certo; fonte: ' + MSL + ' ; https://ms.wikipedia.org/wiki/Liga_Super_Malaysia ; ' + DIM + '2007/10/malaysia-football-league-league.html',
  MSL, 'baixa', sit='nao-e-erro')
# 027
a('C data da 1ª rodada de 2003', '2003', '4 jogos',
  '25/03/2003 Pahang x Sarawak, Melaka Telekom x Sabah, Perak x Kedah, Johor FC x Melaka (transfermarkt: 09/02)',
  'a RSSSF diz "Round 1 [Feb 9] (also Charity Shield match) Penang 1-0 Selangor; [Mar 25]" para os outros 5: a rodada foi adiada; o transfermarkt põe a data da rodada | não é erro; fonte: ' + RS + 'malay03.html',
  RS + 'malay03.html', 'baixa', sit='nao-e-erro')

if __name__ == '__main__':
    with open(sys.argv[1], 'w', encoding='utf-8', newline='') as f:
        w = csv.writer(f)
        w.writerow('id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao'.split(','))
        w.writerows(R)
    from collections import Counter
    print(len(R), Counter((r[8], r[10]) for r in R))
