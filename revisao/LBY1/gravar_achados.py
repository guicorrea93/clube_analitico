"""Revisão LBY1 (16/12/2026): grava os achados da primeira revisão da lby-1 (coleta África, commit cc1fde25) em
<SCRATCH>/RC6/achados_LBY1.csv. Uso (raiz): python -I revisao/LBY1/gravar_achados.py <SCRATCH>"""
import csv, os, sys

SCRATCH = sys.argv[1]
RS = 'https://www.rsssf.org/tablesl/'
FR = 'https://fr.wikipedia.org/wiki/Championnat_de_Libye_de_football_'
SW = 'https://int.soccerway.com/libya/premier-league-'
AR = 'https://ar.wikipedia.org/wiki/%D8%A7%D9%84%D8%AF%D9%88%D8%B1%D9%8A_%D8%A7%D9%84%D9%84%D9%8A%D8%A8%D9%8A_%D8%A7%D9%84%D9%85%D9%85%D8%AA%D8%A7%D8%B2'
C = 'lby-1'
Q = 'coleta-africa'
IMP = 'coleta/lby-1/importar.py'

A = [
    # 001
    ('B rebaixados (faltam)', '1970/71; 1998/99; 2000; 2001/02; 2003/04; 2005/06; 2006/07; 2017/18',
     'Al-Dhahra; Al-Intilaq; Al-Wiffak de Benghazi; Al-Soukour; Al-Hyad; Al-Jadida; Al-Ahli de Benghazi; Al-Sawaed; '
     'Al-Charara; Al-Wahda de Trípoli; Al-Mustaqbal; Al-Majd de Trípoli; Al-Uruba; Al-Swihli; Al-Najma; Al-Tersana',
     '17 rebaixados sem a marca "rebaixado" (só caem os que a linha da tabela usada diz "Relegated"): 1970/71 Al-Dhahra; '
     '1998/99 Al-Intilaq, Al-Wiffak, Al-Soukour; 2000 Al-Hyad, Al-Jadida, Al-Ahli de Benghazi; 2001/02 Al-Sawaed; 2003/04 '
     'Al-Charara; 2005/06 Al-Wahda, Al-Mustaqbal, Al-Majd, Al-Uruba, Al-Swihli; 2006/07 Al-Charara; 2017/18 Al-Najma e '
     'Al-Tersana. Todos somem da edição seguinte. Só no banco (a tela não mostra a marca de rebaixado)',
     'RSSSF: lib71 l.26 "11 Al-Dhahra ... Relegated"; lib99 l.68-71 "Relegation Playoff ... 13.Al-Intilak Relegated, '
     '14.Al-Wiffak Relegated, 15.Al-Nasr Relegated, 16.Al-Soukour Relegated" + "The relegation of Al-Nasr (Benghazi) was '
     'apparently revoked"; lib00 l.201 "Relegated: Al-Hyad, Al-Jadida, Al-Ahly (Benghazi)"; lib02 l.29 "NB: apparently '
     'Al-Sawaed were relegated instead of Al-Swihli"; lib04 l.333-336 "Play Off [May 21] Al-Charara 1-1 Al-Shat [2-4 pen]" '
     '+ "Promoted: Al-Uruba, Al-Mustaqbal and Al-Shat"; lib06 l.499-510 (Promotion/Relegation: Wahda, Mustaqbal, Magd, '
     'Uruba, Swihli "Relegated"); lib07 l.28-29 "14.Al-Charara all matches annulled; record: ... Relegated"; lib2018 '
     'l.725-726 "3.Al-Najma Relegated, 4.Al-Tirsana Relegated". Wikipédia fr (Tableau d\'honneur, relégués) confirma 1970/71, '
     '1998/99 (Intilaq, Soukour, o "Wefaq"), 2001/02 (Sawa\'ed), 2003/04 (Charara) e 2017/18 (Tersana) | SUGESTÃO: '
     'marcar "rebaixado" nos 17 (1998/99 sem o Al-Nasr: revogado), com a fonte na observação; fonte: '
     f'{RS}lib99.html , {RS}lib00.html , {RS}lib06.html , {RS}lib2018.html , {FR}1998-1999 ; mexer em: {IMP} '
     '(SITUACAO_FIXA por edição; e situacao(): ler a linha "Relegated: ..." e as tabelas de "Relegation Playoff" / '
     '"Promotion/Relegation", não só a tabela usada na classificação)',
     f'{RS}lib99.html', 'alta'),
    # 002
    ('B rebaixados (a mais)', '2001/02; 2004/05; 2009/10; 2024/25',
     'Al-Swihli; Al-Ahli de Trípoli; Al-Tahaddi; Al-Najma; Al-Dhahra; Al-Wefaq de Ajdabiya',
     '8 marcas "rebaixado" em clubes que jogam a 1ª divisão na edição seguinte do próprio pacote: 2001/02 Al-Swihli (joga '
     '2002/03); 2004/05 Al-Ahli de Trípoli, Al-Swihli e Al-Tahaddi (jogam 2005/06; o Al-Ahli é o vice); 2009/10 Al-Najma e '
     'Al-Tahaddi (jogam 2010/11); 2024/25 Al-Dhahra e Al-Wefaq de Ajdabiya (jogam 2025/26; SITUACAO_FIXA põe o Dhahra '
     'de propósito). Só no banco (a tela não mostra a marca)',
     'RSSSF lib02 l.29 "apparently Al-Sawaed were relegated instead of Al-Swihli"; lib2010 l.402 "NB: later all relegated '
     'teams were reprieved and the top level extended to 16 clubs"; lib2025 l.39 "Al-Wefaq Ajdabiya apparently were later '
     'reprieved from relegation" e l.1023 "Al-Dahra apparently were later reprieved from relegation"; 2004/05: lib05 l.26-29 '
     '(e a fr) dizem "Relegated", mas os três estão na 1ª fase de 2005/06 (lib06 l.18-42, liga de 18) | SUGESTÃO: tirar a '
     'marca dos 8, com a observação "rebaixado em campo; ficou (perdão/aumento da liga)" (como o CIV1-002); 2001/02: a marca '
     f'passa ao Al-Sawaed (LBY1-001); fonte: {RS}lib2010.html , {RS}lib2025.html , {RS}lib06.html ; mexer em: {IMP} '
     '(SITUACAO_FIXA; tirar o Al-Dhahra de "2024/25")',
     f'{RS}lib2010.html', 'alta'),
    # 003
    ('B classificação (fase do rebaixamento)', '1998/99',
     'Al-Swihli; Al-Murooj; Al-Yarmouk; Al-Wahda de Trípoli; Al-Intilaq; Al-Wiffak de Benghazi; Al-Nasr de Benghazi; Al-Soukour',
     'posições 9 a 16 pela tabela da 1ª fase (9º Wahda 21, 10º Nasr 20, 11º Wiffak, 12º Yarmouk, 13º Swihli, 14º Murooj, '
     '15º Intilaq, 16º Soukour), com os números da 1ª fase e nenhum rebaixado; visível no site (Classificação 1998/99)',
     'RSSSF lib99 l.61-71: "Relegation Playoff" com a posição final de 9 a 16: 9.Al-Shawehly 14 8-4-2 14-6 28, 10.Al-Mourouj '
     '27, 11.Al-Yarmouk 26, 12.Al-Wahda 21, 13.Al-Intilak 17 Relegated, 14.Al-Wiffak 17 Relegated, 15.Al-Nasr 13 Relegated '
     '(revogado), 16.Al-Soukour 0 Relegated (a fase final, 1-8, já está certa) | SUGESTÃO: 9-16 pela tabela do "Relegation '
     'Playoff" (números e ordem da página, como a D-74), rebaixados Intilaq, Wiffak e Soukour; fonte: '
     f'{RS}lib99.html ; mexer em: {IMP} (TABELAS_CLASS["1998/99"] = ["lib99:54", "lib99:63"])',
     f'{RS}lib99.html', 'alta'),
    # 004
    ('B classificação (clubes da 2ª divisão)', '2005/06', 'Al-Soukour; Al-Harati',
     'Al-Soukour (2ª divisão) em 7º, acima de todos os clubes da 1ª divisão que não foram à Super Division; Al-Harati (2ª) em '
     '14º; os 10 clubes da 1ª no "Promotion/Relegation" pelos números da 1ª fase, misturados (15º Al-Madina, que ficou, abaixo '
     'do Harati, que caiu); visível no site (Classificação 2005/06)',
     'RSSSF lib06 l.489-510: "Promotion/Relegation" em dois grupos de 6 (5 da 1ª + 1 da 2ª): A) Rafik 20, Al-Soukour 19, '
     'Al-Hilal 18 | Al-Wahda 18, Al-Mustaqbal 11, Al-Magd 2 Relegated; B) Al-Charara 19, Al-Shat 17, Al-Madina 15 | Al-Uruba '
     '14, Al-Swihli 14, Al-Harati 5 Relegated. Plano de coleta 2.2: promoção contra outra divisão fica fora da tabela final '
     '(a coleta já faz isso em 2007/08) | SUGESTÃO: Al-Soukour e Al-Harati fora da classificação final (os jogos ficam na '
     'fase); 7º-11º os que ficaram (Rafik, Charara, Hilal, Shat, Madina), 12º-16º os que caíram no grupo (Wahda, Uruba, '
     'Swihli, Mustaqbal, Majd), 17º-18º os 9ºs da 1ª fase (Wifaq, Dhahra), por fase alcançada e pontos (D-02); fonte: '
     f'{RS}lib06.html ; mexer em: {IMP} (TABELAS_FIM/ORDEM_FINAL["2005/06"]) e coleta/lby-1/explicacoes.py (a explicação '
     'de 2005/06)', f'{RS}lib06.html', 'alta'),
    # 005
    ('C fases (playoff da CAF como final)', '2017/18', 'Al-Ittihad de Trípoli; Al-Tahaddi; Al-Ahli de Trípoli; Al-Ahli de Benghazi',
     'as "Semifinal" (16/11/2017) e "Final" (25/11/2017, Al-Ittihad 1-2 Al-Tahaddi) da edição são o playoff de vaga na CAF '
     'entre os líderes do 1º turno; no site a disputa termina em "Semifinal" e "Final" e a varredura acusa "Final = Al-Ittihad x '
     'Al-Tahaddi; campeão Al-Nasr" (o pódio está certo); edicoes.csv formato "... + mata-mata"',
     'RSSSF lib2018 l.661-671: "2018 CAF Competitions Playoff / NB: between the 4 group leaders at the half-way stage, to '
     'determine participation in the 2018 CAF club competitions; in knock-out format" | SUGESTÃO: tirar os 3 jogos da '
     'edição (não são do campeonato; plano 2.2) ou pô-los numa fase "Playoff da CAF" fora da classificação, com nota; formato '
     f'sem "mata-mata"; fonte: {RS}lib2018.html ; mexer em: coleta/lby-1/edicoes.py (trechos de 2017/18: FIM antes de '
     '"2018 CAF Competitions Playoff") ou coleta/lby-1/explicacoes.py (CORRIGE, descartar)', f'{RS}lib2018.html', 'media'),
    # 006
    ('B classificação (promoção contra a 2ª divisão)', '2003/04; 2009/10; 2021/22',
     'Al-Shat (2003/04); Al-Wahda de Trípoli (2009/10); Al-Thahra; Al-Wefaq de Ajdabiya (2021/22)',
     'clubes da 2ª divisão na classificação final pela repescagem: 2003/04 Al-Shat 15º (o play-off Al-Charara 1-1 Al-Shat, '
     '2-4 nos pênaltis, entrou como rodada 26 da "Fase única": 183 jogos); 2009/10 Al-Wahda 15º (2 jogos com o Al-Olympique, '
     'fase "Grupo do rebaixamento"); 2021/22 Al-Thahra 21º e Al-Wefaq de Ajdabiya 22º (4 jogos, fase "Grupo do rebaixamento"). '
     'A coleta tirou a repescagem igual de 2007/08 (e o NGA1-002, RC5-086)',
     f'RSSSF lib04 l.333-336 ("Play Off [May 21]" e "Promoted: ... Al-Shat"); lib2010 l.405-413 ("Promotion/Relegation '
     'Playoff ... Olympique remain at 1st, Wahda at 2nd level"); lib2022 l.535-545 ("Promotion/Relegation Playoff"). Plano de '
     'coleta 2.2 | SUGESTÃO: os 3 play-offs fora do pacote (como 2007/08), com a observação da edição; os 4 clubes saem da '
     f'tabela; 2003/04 volta a 182 jogos; fonte: {RS}lib04.html , {RS}lib2010.html , {RS}lib2022.html ; mexer em: '
     'coleta/lby-1/edicoes.py (FIM dos trechos de 2003/04, 2009/10, 2021/22) ou explicacoes.py (CORRIGE, descartar)',
     f'{RS}lib2022.html', 'media'),
    # 007
    ('C placar (resolvido pela matriz da página)', '1983/84', 'Al-Nasr de Benghazi; Al-Dhahra; Darnes',
     'Al-Nasr 3-1 Al-Dhahra (1984-04-20) e Al-Nasr 0-1 Darnes (1984-06-19): é o que faz o Dhahra e o Darnes não fecharem com '
     'a tabela do grupo A (a coleta escreveu "grupo B")',
     'RSSSF lib84 l.164-172, tabela de confrontos do grupo A (na mesma página): linha Al-Nasr: DHA "0-1", DAR "3-1"; com esses '
     'dois placares os 8 clubes fecham com a tabela final (l.152-161: Al-Dhahra 9-2-3 27-12, Darnes 1-2-11 7-23); os outros '
     '54 jogos do grupo batem com a matriz (revisao/LBY1/matriz_1984.py) | SUGESTÃO: Al-Nasr 0-1 Al-Dhahra (20/04) e Al-Nasr '
     '3-1 Darnes (19/06), com a observação "placar da tabela de confrontos da página (a lista de jogos troca os dois)"; '
     f'fonte: {RS}lib84.html ; mexer em: coleta/lby-1/explicacoes.py (CORRIGE 1983/84 e a EXPLICACOES de 1983/84)',
     f'{RS}lib84.html', 'media'),
    # 008
    ('C jogos que faltam (2025/26)', '2025/26',
     'Al-Soukour; Al-Ittihad de Gharyan; Al-Ittihad de Trípoli; Al-Ahli de Trípoli; Al-Madina de Trípoli',
     '5 jogos sem placar no ogol ("ANU"/"DA") ficaram fora (Al-Soukour com 12 de 16 jogos) e 4 clubes não fecham com a tabela; '
     'Al-Ahli de Trípoli 0-1 Al-Madina de Trípoli (14/05/2026, Fase final grupo 1)',
     'Soccerway (feed da página de resultados 2025-2026): Al-Ittihad Gharyan 0-2 Al-Ittihad (26/04/2026), Al-Hilal 2-1 '
     'Al-Suqoor (24/04), Al-Suqoor 1-2 Al-Anwar (19/04), Al-Sadaqa 2-2 Al-Suqoor (14/04), Al-Suqoor 1-1 Military Union '
     '(09/04); com os 5 os 7 clubes fecham com a tabela da RSSSF (lib2026 l.47 e l.63: Soukour 16 1-3-12 13-35, Ittihad 16 '
     '13-3-0 35-9, Gharyan, Askari, Hilal, Sadaqa, Anwar); e Al-Madina 0-1 Al-Ahli Tripoli (14/05, mando da Madina), o placar '
     'que a coleta deduziu da tabela (Ahli 5 3-2-0 4-1, Madina 5 1-1-3 5-9). Nos outros 101 jogos casados o Soccerway bate '
     f'99 placares com o ogol | SUGESTÃO: importar os 5 jogos do Soccerway (fonte escrita no jogo) e corrigir o Ahli x '
     f'Madina para Al-Madina 0-1 Al-Ahli de Trípoli; fonte: {SW}2025-2026/results/ ; mexer em: coleta/lby-1/explicacoes.py '
     '(CORRIGE 2025/26) ou outras_fontes.py (jogos do Soccerway onde o ogol não dá placar)',
     f'{SW}2025-2026/results/', 'media'),
    # 009
    ('C grupos (2025/26)', '2025/26', 'Al-Ittihad de Trípoli; Al-Majd de Trípoli; Al-Olympique; Al-Tersana; '
     'Al-Ittihad de Misrata; Al-Shabab Al-Ghar; Al-Ittihad de Gharyan; Abe Al-Ashhar; Al-Shomooa',
     'grupo 1 da 1ª fase com 125 jogos e 19 clubes: 35 jogos do grupo 2 (9 clubes, que têm 7-8 jogos no "1" e 8 no "2") estão '
     'como grupo 1; visível no site (Jogos 2025/26, "Grupo 1")',
     'RSSSF lib2026 l.22-55: grupo 1 com 10 clubes (Ahli Tripoli, Swihli, Madina, ... 18 jogos cada) e grupo 2 com 9 '
     '(Ittihad Tripoli, Olympique, Ittihad Misrata, ... 16 jogos cada) | SUGESTÃO: grupo de cada jogo pela tabela da RSSSF '
     f'(os dois clubes no mesmo grupo), não pela fase do ogol; fonte: {RS}lib2026.html ; mexer em: coleta/lby-1/edicoes.py '
     '(Edicao.ogol_fases de 2025/26) ou importar.py (GRUPO_PELA_TABELA, como na civ-1)', f'{RS}lib2026.html', 'media'),
    # 010
    ('C grupos (2013/14)', '2013/14', '16 clubes da 1ª fase',
     'os 112 jogos da 1ª fase estão todos no grupo "B" e a fase é "liga" (fases.csv: Primeira fase, liga)',
     'RSSSF lib2014 l.17-41: "Group A" (Al-Ahli Tripoli, Madina, Hilal, Swihli, Nasr, Akhdar, Khaleej Surt, Tirsana) e '
     '"Group B" (Ittihad, Ahli Benghazi, Wahda, Darnes, Najma, Olympique, Tahaddi, Shat), 8 clubes cada; as rodadas misturam '
     'os grupos | SUGESTÃO: fase "grupos", 2 grupos, grupo de cada jogo pela tabela (GRUPO_PELA_TABELA, como na civ-1 2016 e '
     f'2021); fonte: {RS}lib2014.html ; mexer em: coleta/lby-1/importar.py / edicoes.py (2013/14)', f'{RS}lib2014.html', 'media'),
    # 011
    ('B classificação (tabela não lida)', '1970/71', 'Al-Tahaddi; Al-Afriqi; Al-Dhahra; Al-Charara; Al-Swihli; Al-Shabab Al-Arabe',
     'classificação "calculada com os jogos" (a conferência diz "sem tabela para conferir"): 8º Al-Afriqi e 9º Al-Tahaddi '
     '(os dois 17 pts); Al-Dhahra sem rebaixado; nada sobre os três que desistiram',
     'RSSSF lib71 l.13-29: "Final Table" no formato "  1 Al-Ahli Tripoli  20 11 7 2 32 16 29" (sem ponto e sem traço): 8 '
     'Al-Tahaddi 23-24, 9 Al-Africy 23-27, 11 Al-Dhahra Relegated, 12 Al-Charara / 13 Al-Swihli / 14 Al-Shabab Al-Arabe '
     '"Withdrew"; a Wikipédia fr 1970-1971 dá os quatro como relégués | SUGESTÃO: ler a tabela (ordem e números da '
     'página): Tahaddi 8º, Afriqi 9º, Dhahra rebaixado; nota da edição com os três que desistiram; fonte: '
     f'{RS}lib71.html , {FR}1970-1971 ; mexer em: coleta/comum-africa/rsssf_africa.py linha_tabela() (posição sem ponto e '
     'gols sem traço; conferir as outras ligas) ou coleta/lby-1/ler_rsssf.py', f'{RS}lib71.html', 'media'),
    # 012
    ('E clube (mesmo clube com outro nome)', '2008/09', 'Al-Amen Al-Aam = Al-Shurta',
     'Al-Amen Al-Aam (2008/09, rebaixado) num cadastro à parte do Al-Shurta (= Ittihad Al-Shurta = Polic, 1968/69 a 1991/92)',
     'RSSSF lib09 l.56-57: "Ittihad Al-Shurta (Police Unit) were renamed Ittihad Al-Amen Al-\'Aam (Public Security Unit) '
     'before the season"; lib08 l.490 "Promoted: ... Ittihad Al-Shurta"; Wikipédia fr 2008-2009 (tabela e relégués: '
     '"Ittihad Al-Shourta"); Wikipédia ar (اتحاد الشرطة: antigos nomes البوليس، الشرطة، الأمن العام; 8 temporadas = 7 + '
     '2008/09) | SUGESTÃO: juntar ao Al-Shurta, com o nome da época "Al-Amen Al-Aam" na observação (D-29 a, troca só de '
     f'nome na mesma cidade); fonte: {RS}lib09.html , {FR}2008-2009 , {AR} ; mexer em: coleta/lby-1/clubes_lby.py (REGRAS: '
     '"amen" na regra do Al-Shurta). Pergunta D-LBY1-1 a', f'{RS}lib09.html', 'media'),
    # 013
    ('E clube (identidade)', '2001/02', 'Al-Tahra = Al-Dhahra?',
     'Al-Tahra (2001/02, 11º) num cadastro à parte; Al-Dhahra (Trípoli) aparece em 2002/03 sem ter subido',
     'RSSSF lib02 l.21 "11.Al-Tahra ... [Tarhurah?]" e lib03 l.24 "13.Al-Dhahra ... Relegated [Tarhurah?]" (a mesma nota); '
     'lib02 "Promoted: Al-Wahda and Al-Soukour" (14 = 16 - 4 rebaixados + 2: o 11º de 2001/02 continua em 2002/03); lib04 '
     'l.504 "Al-Dhahra (relegated)" na 2ª divisão, ao lado do "Thahrat Bani Walid" (outro clube); Wikipédia fr 2001-2002: a '
     'linha "11. Al Dhahra Tripoli 30 9 8 13 28-43 35"; Wikipédia ar: نادي الظهرة 16 temporadas = 14 do Dhahra + Tahra + '
     f'Thahra | SUGESTÃO: juntar o Al-Tahra de 2001/02 ao Al-Dhahra; fonte: {RS}lib02.html , {RS}lib03.html , '
     f'{FR}2001-2002 ; mexer em: coleta/lby-1/clubes_lby.py (REGRAS: "tahra" de 2001 na regra do Al-Dhahra). Pergunta '
     'D-LBY1-1 b', f'{FR}2001-2002', 'media'),
    # 014
    ('E clube (identidade)', '1982/83; 1998/99; 2021/22', 'Al-Bashaer; Al-Wiffak de Benghazi; Al-Thahra',
     'três casos que a coleta deixou separados: Al-Bashaer (1982/83) x Al-Bashayer (Misrata, 2023/24-2024/25); Al-Wiffak de '
     'Benghazi (1998/99) x Al-Wifaq de Sabratha; Al-Thahra (2021/22, repescagem) x Al-Dhahra',
     'Al-Bashaer: a Wikipédia ar dá "نادي البشائر مصراتة" com 3 temporadas (= 1982/83 + 2023/24 + 2024/25; a RSSSF de 1982/83 '
     'não diz a cidade). Wiffak: RSSSF lib99 l.38 "Al-Wiffak (Benghazi)"; a Wikipédia fr 1998-1999 liga a linha a "Wefaq '
     'Sabratha"; a lista da 2ª divisão de 2000 (lib00 l.217-226) tem "Al Wifak (promoted)" e "Al Wefaq", e o Wifak de 2001/02 '
     'é o de Sabratha. Thahra: o Soccerway dá ao clube da repescagem de 2021/22 o mesmo cadastro (id rqlCn7iB, "Al Dahra") do '
     'Al-Dahra Tripoli de 2024/25 e 2025/26; a RSSSF escreve "Al-Thahra" (lib2022 l.541) e tem um "Thahrat Bani Walid" na 2ª '
     'divisão (lib04, lib05, lib09) | SUGESTÃO: Bashaer = Bashayer (juntar, com a cidade Misrata); Wiffak e Thahra separados '
     f'até uma fonte com a cidade; fonte: {AR} , {FR}1998-1999 , {SW}2021-2022/results/ ; mexer em: coleta/lby-1/clubes_lby.py '
     '(REGRAS). Pergunta D-LBY1-1 c, d, e', f'{AR}', 'baixa'),
    # 015
    ('C jogos (2010/11 sem jogos)', '2010/11', '16 clubes',
     '2010/11 só com a tabela no abandono (RSSSF), sem jogos',
     'Soccerway 2010-2011: 104 jogos (24/10/2010 a 04/02/2011, até a rodada 15); Wikipédia fr 2010-2011: tabela de confrontos '
     'com 125 células, que batem com o Soccerway em 102 dos 104 jogos (revisao/LBY1/fr_2011.py); a fr põe resultados a mais '
     '(Al-Hilal com 23 jogos), então a base seria o Soccerway, conferido com a tabela da RSSSF (lib2011 l.17-32) | SUGESTÃO: '
     'importar os jogos do Soccerway com "jogos incompletos" onde faltar e a fonte escrita no jogo (como a D-78 na civ-1); '
     f'fonte: {SW}2010-2011/results/ , {FR}2010-2011 ; mexer em: coleta/lby-1/outras_fontes.py / edicoes.py (2010/11). '
     'Pergunta D-LBY1-2', f'{SW}2010-2011/results/', 'baixa'),
    # 016
    ('B ordem dos eliminados (D-02; como o CIV1-019)', '1983/84; 1984/85; 2000; 2017/18; 2021; 2021/22; 2022/23; 2024/25',
     'vários',
     'eliminados de grupos diferentes intercalados pela posição no grupo, não pelos pontos: 1983/84 6º Swihli 15 < 7º Madina '
     '18, 8º Afriqi 15 < 9º Hilal 16, 12º Kudos 6 < 13º Shabab 9; 1984/85 4º Madina 18 < 5º Nasr 19 (+2); 2000 10º Akhdar 9 < '
     '11º Murooj 12; 2017/18 12º Wahda 16 < 13º Khaleej 17; 2021 6º Olympique 33 < 7º Nasr 49 (+6); 2021/22 8º Hilal 22 < 9º '
     'Misrata 26 (+4); 2022/23 12º Asarya 16 < 13º Sadaqa 23, 14º Khums 15 < 15º Soukour 20; 2024/25 9º Tahaddi 2 < 10º Madina '
     '12 (+2, e o 25º Bashayer, rebaixado, acima do 26º Khaleej, que ficou)',
     'D-02 A: "depois os eliminados por fase alcançada e, dentro da mesma fase, pelos pontos da campanha toda"; lista em '
     'revisao/LBY1/varredura.txt ("pontos fora de ordem") | SUGESTÃO: dentro da mesma fase, pontos, saldo e gols pró; é o '
     f'CIV1-019 (mesmo código); fonte: docs/revisao/decisoes-guilherme.md (D-02, D-74); mexer em: {IMP} (classificacao: '
     'chave do sort de "resto", (-nivel, pos, -pts ...) -> (-nivel, -pts, -saldo, -gp))', 'docs/revisao/decisoes-guilherme.md (D-02)', 'baixa'),
    # 017
    ('C data (título de mata-mata sem data)', '2000', 'Al-Ahli de Trípoli; Al-Hilal de Benghazi',
     'final Al-Ahli de Trípoli 1-0 Al-Hilal com a data 2000-05-12, herdada do cabeçalho "Round 9 [May 12]" (os dois clubes '
     'ficam com 2 jogos no mesmo dia)',
     'RSSSF lib00 l.160 "Round 9 [May 12]" e l.204 "Championship Final" (sem data) | SUGESTÃO: sem data; o leitor deixa sem '
     'data "Final"/"Semifinals" sozinhos (RC5-083/TAN1-001) mas não "Championship Final"; fonte: '
     f'{RS}lib00.html ; mexer em: coleta/comum-africa/rsssf_africa.py (_MATA_SEM_DATA: aceitar o prefixo "Championship"; '
     'vale para as outras ligas)', f'{RS}lib00.html', 'baixa'),
    # 018
    ('C observação (nota em duas colunas; RC5-122)', '2022/23; 2024/25',
     'Al-Ahli de Benghazi x Abu Salim; Al-Ittihad de Trípoli x Al-Ahli de Trípoli; Al-Ittihad de Trípoli x Al-Akhdar',
     'observações com o resto da outra coluna: 2022/23 (13/07) "awarded 0-2, Ahly B dns]   [in Monastir" e "awarded 0-2, '
     'Ittihad dns]  [in Radès"; 2024/25 (25/07) "Stadio Città di Meda, Meda]           result apparently stood"',
     'RSSSF lib2023 e lib2025 (nota em duas colunas: o local fica na coluna da direita) | SUGESTÃO: "awarded 0-2, Ahly B dns; '
     'in Monastir" etc. (o local na cidade/estádio do jogo); é o mesmo defeito do RC5-122 (leitor comum); fonte: '
     f'{RS}lib2023.html ; mexer em: coleta/comum-africa/rsssf_africa.py (continuação de nota em duas colunas)',
     f'{RS}lib2023.html', 'baixa'),
    # 019
    ('D artilheiros (duas fontes)', '2003/04; 2007/08; 2008/09; 2009/10', '',
     'nenhum artilheiro no pacote (artilheiros.csv vazio)',
     'Wikipédia en (artigos de temporada que a coleta guardou, top_goalscorer) e Wikipédia fr (infobox "meilleur buteur") dão o '
     'mesmo: 2003/04 Ahmed Sa\'ad 14; 2007/08 Abdelhameed al-Zaidani 21; 2008/09 Samir Al-Wahaj 19; 2009/10 Rasheed al-Deasy 15 '
     '(a fr provavelmente copia a en: linhagem só) | SUGESTÃO: pela D-75 (duas fontes que se conferem) os 4 poderiam entrar; '
     f'decidir se fr+en contam como duas; fonte: {FR}2007-2008 e data/coleta/lby-1/wikipedia/en_2007-08.txt ; mexer em: '
     f'{IMP} (TOPS)', f'{FR}2007-2008', 'baixa'),
    # 020
    ('C placar/mando (fontes divergentes, sem 3ª)', '2018/19; 2021; 2021/22; 2022/23; 2003/04', 'vários',
     '4 placares e 10 mandos diferentes do Soccerway: 2021 Abu Salim 2-3 Al-Madina (SW 1-3); 2021/22 Al-Ahli de Benghazi 2-1 '
     'Al-Akhdar (SW 1-2) e Al-Mahalla 2-1 Al-Khums (SW 2-0); 2022/23 Al-Swihli 2-1 Al-Olympique (ogol e SW 2-0; a RSSSF diz '
     '"also reported 2-0"); 2018/19 9 jogos com o mando invertido no SW (ex.: Al-Tahaddi 0-0 Al-Nasr 06/04/2019); 2003/04 a '
     'matriz da fr dá o mando invertido em 64 jogos (32 pares, os dois turnos)',
     f'Soccerway {SW}2021-2022/results/ (e 2020-2021, 2022-2023, 2018-2019); revisao/LBY1/sw_x_pacote.txt; '
     f'{FR}2003-2004 | SUGESTÃO: manter a RSSSF (as tabelas fecham; D-13) e pôr na observação "Soccerway: X" nos 4 placares; '
     'mando: manter até uma 3ª fonte; mexer em: coleta/lby-1/explicacoes.py (EXPLICACOES/observação)',
     f'{SW}2021-2022/results/', 'baixa'),
    # 021
    ('E país (bandeira)', '', 'Líbia (LBY)',
     'o seletor do site mostra a Líbia sem bandeira (quadro vazio): não há painel/bandeiras/ly.png',
     'COMPS em painel/index.html: "lby-1" sem "band"; pasta painel/bandeiras sem ly.png (o recado da coleta pede "conferir a '
     'bandeira") | SUGESTÃO: baixar a bandeira da Líbia (ly.png) como as outras; mexer em: painel/bandeiras/ e o gerador do '
     'COMPS', 'https://clubeanalitico.pages.dev/?c=lby-1#campeonato/resumo/2017%2F18', 'baixa'),
    # 022
    ('A decisão sem registro (1978/79 e escopo)', '1978/79', 'Darnes',
     '1978/79 sem campeão, com a nota "a Wikipédia en dá o Darnes campeão after a vote by the LFF ... (decisão do Guilherme, '
     '16/12/2026, como a D-44)"; o escopo "aprovado pelo Guilherme em 16/12"; nenhum dos dois está em '
     'docs/revisao/decisoes-guilherme.md (só no COMECE-AQUI da coleta África)',
     f'RSSSF {RS}libchamp.html ("not finished"); Wikipédia fr (palmarès: "1979 Championnat non terminé"); Wikipédia ar (seção '
     '"التوقف و الإلغاء": "أول إلغاء للبطولة كان موسم 1978-1979 حين كان نادي دارنس متصدرا", cancelado com o Darnes na '
     'frente; a tabela de títulos da ar conta 1979 para o Darnes) | Está de acordo com a D-44 (lista da RSSSF, nota para a '
     'outra contagem) e a D-31 (sem campeão, sem vice): não é erro. SUGESTÃO: registrar as duas decisões de 16/12 em '
     'decisoes-guilherme.md (agente principal)', f'{FR}1978-1979', 'baixa'),
]

os.makedirs(os.path.join(SCRATCH, 'RC6'), exist_ok=True)
with open(os.path.join(SCRATCH, 'RC6', 'achados_LBY1.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte',
                'gravidade', 'quem_corrige', 'situacao'])
    for i, (item, ed, clube, painel, fonte_diz, fonte, grav) in enumerate(A, 1):
        qc = 'banco-painel' if item.startswith('E país') else Q
        sit = 'nao-e-erro' if item.startswith('A decisão sem registro') else 'aberto'
        w.writerow([f'LBY1-{i:03d}', C, item, ed, clube, painel, fonte_diz, fonte, grav, qc, sit])
print(len(A), 'achados')
