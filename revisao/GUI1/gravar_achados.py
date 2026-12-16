"""Revisão GUI1 (16/12/2026): grava os achados da primeira revisão da gui-1 (coleta África, commit 529901ab) em
<SCRATCH>/RC6/achados_GUI1.csv. Uso (raiz): python -I revisao/GUI1/gravar_achados.py <SCRATCH>"""
import csv, os, sys

SCRATCH = sys.argv[1]
RS = 'https://www.rsssf.org/tablesg/'
FR = 'https://fr.wikipedia.org/wiki/Championnat_de_Guin%C3%A9e_de_football'
EN = 'https://en.wikipedia.org/wiki/Guin%C3%A9e_Championnat_National'
SW = 'https://www.soccerway.com/guinea/ligue-1-'
C = 'gui-1'
Q = 'coleta-africa'
IMP = 'coleta/gui-1/importar.py'
ED = 'coleta/gui-1/edicoes.py'
LR = 'coleta/gui-1/ler_rsssf.py'
EX = 'coleta/gui-1/explicacoes.py'
AU = 'coleta/gui-1/autores.py'
CL = 'coleta/gui-1/clubes_gui.py'
COM = 'coleta/comum-africa/rsssf_africa.py'

# (item, edição, clube, o_que_esta_no_painel, o_que_a_fonte_diz, fonte, gravidade, quem_corrige, situacao)
A = [
    # 001
    ('B rebaixados', '2004/05; 2008; 2015/16',
     'ASM Sangarédi; Gangan FC; CI Kamsar; Etoile de Guinée; CO Kakandé; AS Kaloum Star; Flamme Olympique',
     '7 rebaixados sem a marca: 2004/05 a classificação só tem os 6 da fase final (nenhum rebaixado); 2008 só os 3 '
     'primeiros (nenhum rebaixado); 2015/16 Flamme Olympique 12º sem marca. Os 7 não jogam a 1ª divisão no ano seguinte',
     'guinea05 l.241-244: "Relegated: Association Sportive des Mineurs [Sangarédi] / Gangan Football Club [Kindia] / Club '
     'Industriel de Kamsar / Etoile de Guinée [Conakry]"; guinea08 l.210: "Relegated: Club Olympique de Kankande and AS du '
     'Kaloum Star." (l.71: "-. AS Kaloum Star excluded"); guinea2016 l.308-313: "Relegation Playoff [Aug 3] Ashanti GB 2-0 '
     'Flamme Olympique / NB: Flamme Olympique relegated" (a fr 2016-2017 e a lista de participantes de 2016/17 não têm o '
     'Flamme). É o LBY1-001/CGO1-003 (o código só lê o "Relegated" da linha da tabela) | SUGESTÃO: 2004/05 pela D-74 A '
     '(fase final em 1º a 6º, depois os 12 eliminados da 1ª fase pela tabela da rodada 16, guinea05 l.181-205, sem números '
     'onde a página não dá) com os 4 "rebaixado"; 2008: CO Kakandé "rebaixado" em 13º (último da tabela de 3 de junho, '
     'l.183) e AS Kaloum Star "rebaixado" com a nota de excluído na 1ª rodada (D-38: fora da tabela, com a marca); 2015/16: '
     'Flamme Olympique "rebaixado" e o jogo da repescagem (Ashanti GB 2-0 Flamme Olympique, 03/08/2016) na fase '
     '"Desempate do rebaixamento", fora da tabela (plano 2.2); fonte: ' + RS + 'guinea05.html , ' + RS + 'guinea08.html , '
     + RS + 'guinea2016.html ; mexer em: ' + IMP + ' (SITUACAO_FIXA; parcial_class para 2004/05 e 2008) e ' + COM +
     ' (leitura do "Relegated: ..." e do "NB: X relegated", LBY1-001)',
     RS + 'guinea05.html', 'alta', Q, 'aberto'),
    # 002
    ('B classificação', '2007', 'Soumba FC; Sifo FC',
     'classificação de 4 linhas: 1 AS Kaloum Star 62, 2 Fello Star 57, 3 Soumba FC (rebaixado), 4 Sifo FC (rebaixado): o '
     'painel mostra os dois rebaixados em 3º e 4º',
     'guinea07 l.198-205: "Final Table: 1.AS Kaloum Star 62 Champions / 2.Fello Star 57 / . / 15.Soumba FC Relegated / '
     '16.Sifo FC Relegated" (16 clubes, l.33). A posição da página é 15 e 16; o código renumera (mesmo defeito do ZAM1-006) '
     '| SUGESTÃO: Soumba FC 15º e Sifo FC 16º (posição da página) e as posições 3 a 14 vazias, com os outros 12 clubes na '
     'lista "Jogaram nesta edição, fora da classificação final" (D-38); se o painel não aceitar buraco, só o 1º e o 2º na '
     'tabela e os dois rebaixados na lista com a marca; fonte: ' + RS + 'guinea07.html ; mexer em: ' + IMP +
     ' (parcial_class/podio: usar o r["pos"] de ler_rsssf.parcial em vez da ordem da lista)',
     RS + 'guinea07.html', 'alta', Q, 'aberto'),
    # 003
    ('A vice', '2001; 2002; 1980; 1982; 1983; 1965', 'Satellite FC de Conakry; AS Kaloum Star; Gbessia FC; Kakimbo FC; Horoya AC; Kindia',
     'sem vice em 2001 e 2002, embora o pacote tenha a Final (2001 Horoya AC 3-1 Satellite FC; 2002 Satellite FC 3-2 AS '
     'Kaloum Star); 1965, 1980, 1982 e 1983 sem vice e com a final só na observação',
     'guinea01 l.60-61: "Final [Sep 23 ...] Horoya 3-1 Satellite FC"; guinea05 l.341-342: "Satellite (founded only in '
     '2000) champions for the second time (first title in 2002; runners-up in 2001)"; guinea02 l.66-74: "Final [Nov 10] '
     'Satellite FC abd AS Kaloum Star / Replay final [Nov 24] Satellite FC 3-2 AS Kaloum Star / Satellite FC champions"; '
     'guineachamp.html: "1965 Conakry II 2-1 Kindia", "1980 AS Kaloum Star 1-0 Gbessia FC", "1982 AS Kaloum Star 2-1 '
     'Kakimbo FC", "1983 Hafia FC 1-1 3-3 1-0 Horoya AC" (o mesmo formato do "1968/69 ... 4-0 Kankan (Milo FC)", que o '
     'pacote gravou como vice) | SUGESTÃO: vice 2001 Satellite FC de Conakry e 2002 AS Kaloum Star (o perdedor da Final '
     'do pacote; 2º na classificação de SO_CAMPEAO); 1980, 1982, 1983 (e 1965) pela decisão GUI1-D2 (rec.: gravar o '
     'perdedor da final, com a final na observação; Gbessia FC e Kakimbo FC clubes novos; 1965 sem vice, com nota, porque '
     'o "Kindia" é a seleção do distrito); fonte: ' + RS + 'guinea01.html , ' + RS + 'guinea02.html , ' + RS +
     'guineachamp.html ; mexer em: ' + IMP + ' (vice das edições de SO_CAMPEAO pela fase "Final"; ' + LR +
     ' campeoes() para o adversário da final da lista)',
     RS + 'guineachamp.html', 'media', Q, 'aberto'),
    # 004
    ('C jogos', '2004/05', 'Horoya AC; Fello Star; AS Kaloum Star; Hafia FC',
     'fase final, rodada 9: só ASFAG x Satellite FC (empate sem placar); faltam 2 jogos',
     'guinea05 l.314-317: "Round 9 [Nov 10] Horoya AC 1t Fello Star / AS Kaloum 1t Hafia FC / ASFAG drw Satellite FC": '
     '"1t" é erro de digitação de "lt" (vitória do visitante): nas "Top table" antes e depois da rodada (l.310-312 e '
     'l.321-323) o Fello Star vai de 12 para 15 pontos e o AS Kaloum fica em 11 | SUGESTÃO: os 2 jogos, sem placar, '
     'vitória do visitante (Fello Star e Hafia FC), em 10/11/2005; fonte: ' + RS + 'guinea05.html ; mexer em: ' + EX +
     ' (CONSERTA_TEXTO[("guinea05", 315)] e [("guinea05", 316)]: "1t" -> "lt", com o motivo)',
     RS + 'guinea05.html', 'media', Q, 'aberto'),
    # 005
    ('C grupo', '2002; 2004/05', 'Satellite FC de Conakry; Horoya AC; UC Kankan; ASFAG; Etoile de Guinée; Friguiagbé FC; Milo FC de Kankan; CO Kakandé; CI Kamsar',
     '2002: os 12 jogos da 1ª fase do Satellite FC no grupo B; 2004/05: os 4 jogos da rodada 5 sob "[Feb ?]" (Horoya AC 2-1 '
     'UC Kankan, ASFAG 2-0 Etoile de Guinée, Friguiagbé FC 0-0 Milo FC de Kankan, CO Kakandé 1-0 CI Kamsar) no grupo A',
     'guinea02 l.18-23: "Round 1 / Group A / ... / Satellite Football Club bye"; os adversários dos "Results Satellite: '
     'First Stage" (l.43-57: Horoya, ASM Sangarédi, Hafia, Gangan, Niandan, Fello Star) são todos do grupo A; o leitor '
     'herdou o último "Group B" (l.37). guinea05 l.70-75: os 8 clubes são do grupo B (l.24-31) e a linha termina com '
     '"Satellite bye" (grupo B); a página não repete o "Group B" depois do "[Feb ?]" | SUGESTÃO: 2002 os 12 jogos no grupo '
     'A; 2004/05 os 4 jogos no grupo B; fonte: ' + RS + 'guinea02.html , ' + RS + 'guinea05.html ; mexer em: ' + EX +
     ' (CONSERTA_TEXTO: "Results Satellite:" -> grupo A; inserir "Group B" antes de guinea05 l.70) ou ' + LR +
     ' (GRUPO_PELA_TABELA)',
     RS + 'guinea02.html', 'media', Q, 'aberto'),
    # 006
    ('C datas', '1999/00; 2002; 2008; 2010/11', '',
     '~42 jogos com a data de outra rodada: 1999/00 os 18 "Other known results" em 28/11/1999 (até 5 jogos do mesmo '
     'clube no mesmo dia); 2002 os 17 jogos de "Results Satellite" (1ª fase e Super-Division) em 21/04/2002 (o Satellite '
     'com 17 jogos nesse dia); 2008 ASFAG 1-0 Fello Star e ASFAG 1-0 Hafia FC ("Round ?") em 16/04 e os 3 do "Round ? '
     '[Apr ?]" em 22/04; 2010/11 Hafia FC 0-0 Ashanti GB ("[Apr ??]") em 10/04 e AS Baté Nafadji 0-0 Ashanti GB ("[Jun '
     '??]") em 12/06. Lista: revisao/GUI1/datas_marcas.txt',
     'guinea00 l.26-38 e l.62-80 ("Round 1 [Nov 28]" e depois "Other known results:", sem data; l.12: "started Nov 28"); '
     'guinea02 l.32-64 ("[Apr 21]" da rodada 2 e depois "Results Satellite:", sem data); guinea08 l.118-125 e l.156-162; '
     'guinea2011 l.144-147 e l.226-231. É o LBY1-017/RC5-083 (data herdada) | SUGESTÃO: data vazia nesses jogos (só a da '
     'linha de data que vem antes de cada jogo dentro da mesma rodada); fonte: ' + RS + 'guinea00.html , ' + RS +
     'guinea02.html ; mexer em: ' + LR + ' (fim da data herdada em "Other known results", "Results ...", "Round ?" e '
     '"[Mmm ??]") e ' + COM + ' (o mesmo conserto do LBY1-017)',
     RS + 'guinea00.html', 'media', Q, 'aberto'),
    # 007
    ('D autores', '2006; 2008/09; 2009/10; 2010/11; 2019/20', 'Soumba FC; Atlético Coléah; Hafia FC; Espoir de Labé',
     '5 gols com o jogador "tba" (2006 Satellite FC 0-1 Soumba FC em 10/07 e Atlético Coléah 1-0 Satellite FC em 22/07; '
     '2008/09 Atlético Coléah 0-1 Hafia FC em 31/05, Hafia FC 1-0 Milo FC de Kankan em 28/05, Satellite FC 0-1 Espoir de '
     'Labé em 08/06) e 11 jogos com o texto dos gols "tba", "Apr ??" ou "Jun ??" (2006, 2008/09, 2009/10, 2010/11, '
     '2019/20). Os "tba" contam como artilheiro do clube no painel',
     'ex.: guinea06 l.272-275: "[Jul 10] / Sifo 1-0 Hafia / Satellite 0-1 Soumba / [tba]": o "[tba]" é a data do jogo de '
     'baixo, não autor do de cima; guinea2011 l.144-146: "[Apr 10] Espoir de Labé 1-1 Sankaran / [Apr ??]" | SUGESTÃO: '
     'tirar os 5 gols "tba" e o texto dos 11 jogos (o "[tba]"/"[Mmm ??]" é cabeçalho de data, sem dia); fonte: ' + RS +
     'guinea06.html , ' + RS + 'guinea09.html ; mexer em: ' + AU + ' (eh_autores: rejeitar "tba" e "Mmm ??") e ' + LR +
     ' (linhas de data entre colchetes não são texto de gols)',
     RS + 'guinea06.html', 'media', Q, 'aberto'),
    # 008
    ('C placar', '2017/18', 'Hafia FC; Fello Star',
     'Hafia FC 2-0 Fello Star (03/12/2017), "awd", observação "placar em campo 3-2; possibly later awarded 2-0"; com isso '
     'os jogos dão Hafia 43-21 e Fello Star 25-31, e a tabela 44-23 e 27-32',
     'guinea2018 l.134: "Hafia FC 3-2 Fello Star [possibly later awarded 2-0]" (a decisão não é certa); a tabela da RSSSF '
     '(l.50 e 55) e a da Wikipédia en 2017-18 (Hafia 44-23, Fello 27-32) contam o 3-2; o Soccerway confirma o returno '
     'Fello Star 0-2 Hafia (14/04/2018), o outro jogo que a coleta suspeitou. Com 3-2 as duas linhas fecham | SUGESTÃO: '
     'Hafia FC 3-2 Fello Star, sem "awd", com a nota "possibly later awarded 2-0" na observação (sai a divergência da '
     'conferência); fonte: ' + RS + 'guinea2018.html , https://en.wikipedia.org/wiki/2017%E2%80%9318_Guin%C3%A9e_Championnat_National , '
     + SW + '2017-2018/results/ ; mexer em: ' + EX + ' (CORRIGE[("2017/18", "guinea2018:134")])',
     RS + 'guinea2018.html', 'media', Q, 'aberto'),
    # 009
    ('C datas', '2022/23', 'Ashanti GB; ASM Sangarédi; Hafia FC; CI Kamsar; Horoya AC; Académie SOAR; Flamme Olympique; FC Séquence; Milo FC de Kankan; Fello Star; Satellite FC de Conakry; Wakriya AC; FC Renaissance de Conakry; AS Kaloum Star',
     'rodada 22 (7 jogos) em 26, 27 e 28/04/2023, entre a rodada 21 (05 a 20/05) e a 23 (31/05); a varredura acha o '
     'Wakriya AC com 2 jogos em 27/04',
     'guinea2023 l.331-339: "Round 22 / [Apr 26] / [Apr 27] / [Apr 28]" depois de "Round 21 [May 18] [May 19] [May 20]" e '
     'antes de "Round 23 [May 31]": "Apr" é erro de digitação; o Soccerway dá os 7 jogos em 26, 27 e 28/05/2023, com os '
     'mesmos placares | SUGESTÃO: 26/05, 27/05 e 28/05/2023; fonte: ' + SW + '2022-2023/results/ , ' + RS +
     'guinea2023.html ; mexer em: ' + EX + ' (CONSERTA_TEXTO das 3 linhas de data, "Apr" -> "May")',
     SW + '2022-2023/results/', 'media', Q, 'aberto'),
    # 010
    ('B classificação', '2006', 'UC Kankan; CO Kakandé; ASM Sangarédi; Sifo FC; Milo FC de Kankan; CI Kamsar; Horoya AC; ASFAG; Etoile de Guinée; Soumba FC; Baraka SSG; Simandou FC; Friguiagbé FC; Gangan FC',
     '7º a 20º (eliminados da 1ª fase) intercalados pela posição no grupo: 9 ASM Sangarédi 19, 10 Sifo FC 18, 11 Milo FC '
     '19; 14 ASFAG 15, 15 Etoile de Guinée 16; 16 Soumba FC 13, 17 Baraka SSG 16',
     'D-02 A: os eliminados na mesma fase "pelos pontos da campanha toda" (é o CIV1-019); tabelas guinea06 l.18-43 | '
     'SUGESTÃO: 7 UC Kankan 24, 8 CO Kakandé 22, 9 ASM Sangarédi 19, 10 Milo FC 19, 11 Sifo FC 18, 12 CI Kamsar 17, 13 '
     'Horoya AC 17, 14 Etoile de Guinée 16, 15 Baraka SSG 16, 16 ASFAG 15, 17 Soumba FC 13, 18 Simandou FC 12, 19 '
     'Friguiagbé FC 11, 20 Gangan FC 11 (desempate pelo saldo); fonte: ' + RS + 'guinea06.html ; mexer em: ' + IMP +
     ' (classificacao: ordem dos que só jogaram a 1ª fase, o conserto do CIV1-019 nas cópias do importar.py)',
     RS + 'guinea06.html', 'baixa', Q, 'aberto'),
    # 011
    ('C W.O.', '2003; 2004/05; 2006; 2007; 2008; 2009/10; 2011/12', '',
     '45 jogos com só o vencedor ("bt", "lt", "w-l", "l-w") gravados como "wo" (W.O.): 1 em 2003, 2 em 2004/05, 11 em '
     '2006, 1 em 2007, 1 em 2008, 22 em 2009/10, 7 em 2011/12; o relatório diz "W.O./pontos para o mandante"',
     'a RSSSF usa "bt"/"lt" para vitória com placar desconhecido (ex.: guinea2012 l.184 "AS Kaloum w-l Santoba [bt; also '
     'reported 1-1]"), não W.O. É o CIV1-014/CGO1-021 | SUGESTÃO: o resultado especial de "vitória sem placar" que o '
     'conserto do CIV1-014 criar (não "wo"); fonte: ' + RS + 'guinea2010.html ; mexer em: ' + COM + ' (so_vencedor) e '
     + IMP + ' (especial)',
     RS + 'guinea2010.html', 'baixa', Q, 'aberto'),
    # 012
    ('C rodada e fase', '1999/00; 2002; 2003; 2008', '',
     'rodada herdada: 2002 a Super-Division (5 jogos) e a Final com rodada 2; 2003 Fello Star 0-1 Satellite FC e Satellite '
     'FC 4-0 Etoile de Guinée com rodada 8; 2008 os jogos de "Round ?" com rodada 10 e 12 e o "[before May 11]" com '
     '11/05/2008; 1999/00 os dois grupos na fase "Fase única" (as outras edições de grupos usam "Primeira fase")',
     'guinea02 l.59-70 ("Super-Division", "Final [Nov 10]", sem rodada); guinea03 l.57-60 ("Round 8 [May 24,25]" vazio e '
     'depois "Other results Satellite:"); guinea08 l.121-125, l.159 e l.168 ("Round 18 [before May 11]"); guinea00 l.12 '
     '("played in two groups") | SUGESTÃO: rodada vazia nesses jogos; 2008 rodada 18 sem data; 1999/00 fase "Primeira '
     'fase"; fonte: ' + RS + 'guinea02.html ; mexer em: ' + LR + ' (rodada herdada, CGO1-023) e ' + IMP + ' (nome_fase)',
     RS + 'guinea02.html', 'baixa', Q, 'aberto'),
    # 013
    ('C jogos', '2013/14 a 2025/26', '',
     'diferenças com o Soccerway sem 3ª fonte: 4 placares (2014/15 AS Kaloum Star 2-0 CI Kamsar, SW 1-0; 2017/18 CI Kamsar '
     '2-3 Atlético Coléah, SW 1-2 = o "also reported" da página e a tabela da fr, mas a RSSSF e a en contam 2-3; 2018/19 '
     'Santoba FC 2-1 Gangan FC, SW 1-2; CI Kamsar 0-0 Fello Star, SW 0-1); 35 mandos invertidos (26 em 2018/19); 85 datas '
     'de 1 a 4 dias e 16 mais longe (ex.: 2016/17 Horoya AC 2-0 Satellite FC, 05/08 x SW 20/06; os 7 de 2022/23 estão no GUI1-009); 2018/19 Eléphant Coléah 1-1 AS Kaloum Star e ASFAG 1-0 Satellite FC sem data ("[dates?]", SW '
     '02/05/2019); 2025/26 Guinée Foot Elite 2-2 AS Kaloum Star ("remaining 23\'" no dia seguinte; SW 2-1)',
     'revisao/GUI1/sw_x_pacote.txt (1.321 jogos casados): as tabelas da RSSSF fecham com os placares da página (a '
     'conferência da coleta) | SUGESTÃO: nada sem 3ª fonte; nas 2 datas vazias de 2018/19, 02/05/2019 do Soccerway (a '
     'rodada 20 da página começa em 28/04) com a fonte no jogo; fonte: ' + SW + '2018-2019/results/ ; mexer em: ' + EX +
     ' (CORRIGE, só as datas)',
     SW + '2018-2019/results/', 'baixa', Q, 'aberto'),
    # 014
    ('A edições', '1965 a 2008', '',
     'num_clubes = 1 nas 30 edições só com o campeão (1965-1996, 1998-2003, 2004), 6 em 2004/05 (18 clubes), 4 em 2007 '
     '(16), 3 em 2008 (14); pontos_vitoria = 3 em 1993-1997, sem fonte (a ficha diz 2-1-0 até 1992 e 3-1-0 desde 1998)',
     'guinea05 l.122-145 (18 clubes), guinea07 l.15-33 (16), guinea08 l.15-29 (14), guinea98 (12), guinea00 (14), guinea02 '
     'l.15 (14), guinea03 l.37-55 (16); é o ZAM1-023 | SUGESTÃO: num_clubes pela lista de participantes ou tabelas da '
     'página onde houver, vazio onde não houver; pontos de 1993 a 1997 vazios ou com a nota "sem tabela"; fonte: ' + RS +
     'guinea07.html ; mexer em: ' + IMP + ' (num_clubes) e ' + ED + ' (sistema de 1993 a 1997)',
     RS + 'guinea07.html', 'baixa', Q, 'aberto'),
    # 015
    ('D artilheiros', '2014/15; 2016/17; 2020/21', 'Soumba FC; Hafia FC; CI Kamsar',
     'sem artilheiro em 2014/15, 2016/17 e 2020/21 (o pacote tem 5: 2007, 2010/11, 2013/14, 2015/16 e 2017/18)',
     'duas fontes que se conferem (D-75): a "Top goalscorers" da en (' + EN + ') e a infobox da fr de cada temporada: '
     '2014/15 Aboubacar Kilé Bangoura (Soumba FC) 13; 2016/17 Momo Yansané (Hafia FC) 14; 2020/21 Elhadj Bah (CI Kamsar) '
     '21. 2018/19 diverge (en Yakhouba Gnagna Barry 17, fr Yacouba Barry 16): fica fora. Ressalva: as duas Wikipédias '
     'podem copiar uma da outra | SUGESTÃO: incluir as 3, com a fonte "Wikipédia (en) e Wikipédia (fr)"; fonte: ' + EN +
     ' , ' + FR + '_2014-2015 , ' + FR + '_2016-2017 , ' + FR + '_2020-2021 ; mexer em: ' + IMP + ' (TOPS)',
     EN, 'baixa', Q, 'aberto'),
    # 016
    ('E clube', '2016/17 a 2024/25', 'Académie SOAR',
     'Académie SOAR com cidade Coyah (região Kindia) em todas as temporadas, sem observação',
     'en: "formerly known as CO Coyah ... located in Ratoma" e "changed its name ... in 2019"; fr: "anciennement Club '
     'olympique de Coyah", siège Ratoma (Conakry). D-29 a (1): mesmo clube, com a cidade de cada época na observação | '
     'SUGESTÃO: manter um clube só (certo) e pôr na observação "CO Coyah (Coyah) até 2018; Académie SOAR (Ratoma, '
     'Conakry) desde 2019"; fonte: https://en.wikipedia.org/wiki/Acad%C3%A9mie_SOAR , '
     'https://fr.wikipedia.org/wiki/Acad%C3%A9mie_SOAR ; mexer em: ' + CL,
     'https://en.wikipedia.org/wiki/Acad%C3%A9mie_SOAR', 'baixa', Q, 'aberto'),
    # 017
    ('E clube', '1965 a 2025/26', 'Hafia FC; Horoya AC',
     'Hafia FC (com Conakry II) e Horoya AC num cadastro cada, de 1965 a hoje',
     'guineachamp.html: "Hafia FC and Horoya AC were dissolved in 1980 and refounded in 1983"; pela D-29 a (2) refundação '
     '= outro clube. Mas a própria RSSSF conta os 11 títulos do Hafia juntos ("[includes Conakry II]"), a fr e a en também '
     '(16 com os de 1973-77), e o Hafia jogou a Copa dos Campeões da CAF de 1980, 1983 e 1984 com o mesmo nome (en) | '
     'SUGESTÃO: decisão GUI1-D3 (rec. A: um clube só, com a nota da dissolução de 1980-1983 na observação, como as 3 '
     'fontes contam); fonte: ' + RS + 'guineachamp.html , https://en.wikipedia.org/wiki/Hafia_FC ; mexer em: ' + CL +
     ' (só a observação)',
     RS + 'guineachamp.html', 'baixa', Q, 'aberto'),
    # 018
    ('F bandeira', 'todas', '',
     'país novo GUI (Guiné, CAF) no banco (pais_id 99); não há painel/bandeiras/gn.png',
     'as bandeiras dos países ficam em painel/bandeiras/<iso2>.png (ex.: ao.png); falta a da Guiné (gn). É o CGO1-028/'
     'ZAM1-027 | SUGESTÃO: incluir painel/bandeiras/gn.png antes de publicar; fonte: '
     'https://commons.wikimedia.org/wiki/File:Flag_of_Guinea.svg ; mexer em: painel/bandeiras/',
     'https://commons.wikimedia.org/wiki/File:Flag_of_Guinea.svg', 'baixa', 'banco-painel', 'aberto'),
    # 019
    ('A edições e títulos', '1965; 1968/69; 1970; 1973-1977; 1982', 'Hafia FC; AS Kaloum Star; Conakry 2e arrondissement',
     'campeões pela lista da RSSSF, com nota onde a Wikipédia diverge (1965, 1970, 1982; 1969 e 1973-77 sem edição)',
     'a fr e a en dão 1965, 1969 e 1970 ao AS Kaloum, 1973-1977 e 1982 ao Hafia FC; a RSSSF: "1973-77 not held", "1970 '
     'Conakry 2e arrondissement [resulted from split Conakry I]", 1982 "AS Kaloum Star 2-1 Kakimbo FC". As 50 outras '
     'edições batem com as duas Wikipédias. Ficar com a RSSSF, com aviso, é a D-44 A (Sudão), e a coleta fez a nota em '
     'cada edição; a "decisão do Guilherme, 16/12" que a coleta cita não está em decisoes-guilherme.md nem em '
     'pedidos-africa.md (só no COMECE-AQUI da coleta) | SUGESTÃO: nada a corrigir; registrar a decisão (GUI1-D1, '
     'agente principal); fonte: ' + RS + 'guineachamp.html , ' + FR + ' , ' + EN,
     RS + 'guineachamp.html', 'baixa', Q, 'nao-e-erro'),
    # 020
    ('A títulos', '2004; 2019/20', 'Fello Star; Horoya AC',
     '2004: edição sem jogos com o Fello Star campeão (vencedor da copa); 2019/20: Horoya AC campeão pela tabela do '
     'abandono',
     'guineachamp.html [*1] "no league was held in 2004, but Fello Star won the 2004 cup ... considered champions by the '
     'federation" e [*2] "league abandoned just after halfway stage; leaders Horoya AC ... considered champions by the '
     'federation". A fr e a en dão 2004 "annulé"/"not held" (a fr conta o Fello Star com 4 títulos, a RSSSF com 5); para '
     '2019/20 a fr diz que o presidente da LGFP anunciou "aucun titre ne sera décerné" (footrdc.com, 30/04/2020), mas o '
     'palmarès da fr e a en contam o Horoya. Sem registro da decisão citada pela coleta | SUGESTÃO: decisão GUI1-D1 (rec. '
     'A: como está, com a nota da federação nas duas e o aviso de que as Wikipédias não contam 2004); fonte: ' + RS +
     'guineachamp.html , ' + FR + ' ; mexer em: nada (só registrar)',
     RS + 'guineachamp.html', 'baixa', Q, 'aberto'),
    # 021
    ('E clubes', 'todas', 'Hafia FC; AS Kaloum Star; Conakry 2e arrondissement; Académie SOAR; Baraka SSG; AS Baraka Djoma; Atlético Coléah; Eléphant Coléah; Satellite FC de Conakry; UC Kankan',
     'identidades da coleta: Conakry II = Hafia FC; Conakry I = AS Kaloum Star; Conakry 2e arrondissement à parte; CO '
     'Coyah = Académie SOAR; Baraka SSG ≠ AS Baraka Djoma; Atlético Coléah ≠ Eléphant Coléah; "Satellite FC de Conakry"; '
     'o "Kankan" de 2008 = UC Kankan',
     'certas: guineachamp.html ("Conakry I to AS Kaloum Stars, Conakry II to Hafia FC"; "Conakry 2e arrondissement '
     '[resulted from split Conakry I]", contado à parte); guinea08 l.34-36 ("Until 1970 named Conakry I/II"; "AS Baraka '
     'Djoma SSG ... Born 2008 ... Merge between Baraka and Djoma": clube novo pela D-29 a (4)); en/fr ("formerly CO '
     'Coyah"); Atlético e Eléphant jogam juntos em 2017/18 (guinea2018 l.54 e 63); o Satellite de Conakry ("founded only '
     'in 2000") ≠ o "Satellite FC" da civ-1 (banco: país 11); 2008 tem Milo e "Université Club de Kankan" na lista (l.23-24). '
     'Nenhum dos 40 nomes colide com clube de outro país (D-35; revisao/GUI1/clubes_colisao.py) | SUGESTÃO: nada (ver '
     'GUI1-016 e GUI1-017); fonte: ' + RS + 'guinea08.html',
     RS + 'guinea08.html', 'baixa', Q, 'nao-e-erro'),
    # 022
    ('B conferência', '2008/09; 2009/10; 2012/13 a 2014/15; 2008', 'Espoir de Labé; AS Baté Nafadji; AS Kaloum Star',
     'os pontos da seção 7 do recado: 2008/09 Espoir de Labé 1 gol; 2009/10 AS Baté Nafadji 1 gol; mando repetido de '
     '2012/13 a 2014/15; os 6 CONSERTA_TEXTO; 2008 AS Kaloum Star excluído com os jogos anulados',
     'Espoir e Baté: sem 3ª fonte (o Soccerway começa em 2013/14; a fr copia a tabela da RSSSF), limite da fonte; mando '
     'repetido: está na página, e o Soccerway confirma o de 2013/14 (Ashanti GB x Horoya AC em casa do Ashanti nos dois: '
     '31/01 e 08/06/2014) e o de 2014/15 (Gangan FC x Santoba FC, 05/07/2015); os outros "mandos repetidos" da varredura '
     'são abandonados com o jogo refeito ou o resto jogado no dia seguinte; os 6 consertos conferem com o texto cru das '
     'páginas (guinea06 l.406 "abd ... [3-0 awarded]", l.147, guinea08 l.41-42, guinea09 l.122 "result stood", guinea2011 '
     'l.158 "[or 0-1?]"); 2008: guinea08 l.41, 52, 71, 217 | SUGESTÃO: nada; fonte: ' + SW + '2013-2014/results/',
     SW + '2013-2014/results/', 'baixa', Q, 'nao-e-erro'),
]

os.makedirs(os.path.join(SCRATCH, 'RC6'), exist_ok=True)
with open(os.path.join(SCRATCH, 'RC6', 'achados_GUI1.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte',
                'gravidade', 'quem_corrige', 'situacao'])
    for i, (item, ed, clube, painel, fonte_diz, fonte, grav, qc, sit) in enumerate(A, 1):
        w.writerow([f'GUI1-{i:03d}', C, item, ed, clube, painel, fonte_diz, fonte, grav, qc, sit])
print(len(A), 'achados')
