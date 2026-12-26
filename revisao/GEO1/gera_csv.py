"""Revisão GEO1 (1ª revisão da geo-1, 25/12/2026): grava SCRATCH/RC6/achados_GEO1.csv.
Uso (raiz): python -I revisao/GEO1/gera_csv.py <SCRATCH>"""
import csv, sys

SCRATCH = sys.argv[1]
CAB = 'id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao'.split(',')
RU = 'https://ru.wikipedia.org/wiki/Чемпионат_Грузии_по_футболу_'
TM = 'https://www.transfermarkt.com/erovnuli-liga/gesamtspielplan/wettbewerb/GE1N/saison_id/'
RS = 'https://www.rsssf.org/tablesg/'
IMP = 'coleta/geo-1/importar.py'
L = []


def a(item, ed, clube, painel, fonte_diz, sug, fonte, grav, quem='coleta-europa', sit='aberto'):
    L.append([item, ed, clube, painel, (fonte_diz + (' | SUGESTÃO: ' + sug if sug else '')), fonte, grav, quem, sit])


a('C datas (jogos fora do fim de semana)', '2018; 2019; 2025', 'vários',
  '10 jogos com a data do ogol (a da rodada): 2018 Kolkheti 3-1 Locomotive 22/04, Locomotive 1-3 Dila 29/04, Samtredia 0-0 Rustavi '
  '29/04, Iberia 1999 5-0 Kolkheti 13/05, Iberia 1999 2-1 Rustavi 27/05, Sioni 2-2 Dila 27/05, Torpedo 1-1 Dinamo Tbilisi 27/05; 2019 '
  'Dinamo Tbilisi 5-0 Dila 31/08; 2025 Gagra 1-2 Torpedo 24/04 (rodada 1), Dinamo Batumi 1-4 Dinamo Tbilisi 02/08',
  'RSSSF (rodada a rodada) e transfermarkt de acordo: 2018 20/04, 26/04, 26/04, 11/05, 24/05, 25/05, 25/05; 2019 29/08; 2025 01/03 '
  '(Round 1 [Mar 1] "Gagra GU 1-2 Torpedo"; o pacote põe o jogo em 24/04, que é o dia do Torpedo 2-1 Gagra da 10ª, que ele dá em 25/04) e '
  '04/08. Lista: revisao/GEO1/comparar_tm.txt (linhas "data:")',
  'as datas da RSSSF; no código, conferir a data de cada jogo do ogol com a da rodada da RSSSF e ficar com a da RSSSF quando passa de '
  '1 dia; fonte: ' + RS + 'geor2018.html , geor2019.html , geor2025.html ; mexer em: ' + IMP + ', casar_rsssf (~l.1022) também nas '
  'temporadas do ogol', RS + 'geor2018.html ; ' + RS + 'geor2025.html ; ' + TM + '2017 ; ' + TM + '2024', 'media')
a('B classificação (D-02)', '2016', 'Dila Gori; Locomotive Tbilisi; todos',
  '7º Kolkheti 18, 8º Locomotive 15, 9º Dila 17, 10º Shukura 12, 11º Sioni 11, 12º Guria 11 ("pela posição no grupo, depois pontos"); '
  'números só da fase de grupos (12 jogos), sem a final, o playoff de 3º e as barragens',
  'D-02 (Guilherme, 22/11): depois do campeão e do vice e da última fase, os eliminados por fase alcançada e, na mesma fase, pelos pontos '
  'da campanha toda; números = soma de todos os jogos da edição. Os clubes do 7º ao 14º não passaram da fase de grupos (as barragens são '
  '"Desempate", fora da tabela pelo plano 2.2): Dila (17) fica à frente do Locomotive (15). Nenhuma fonte publica a ordem do 7º para baixo '
  '(a Wikipédia ru e a RSSSF só têm os dois grupos); 1º a 6º e rebaixados certos',
  '2016: 8º Dila Gori, 9º Locomotive Tbilisi; números de cada clube = soma de todos os jogos da edição (Samtredia, Chikhura 14 jogos; '
  'semifinalistas do 3º lugar 14-15...); fonte: D-02 (docs/revisao/decisoes-guilherme.md) e ' + RU + '2016 ; mexer em: ' + IMP +
  ', ordem_playoffs (o desempate "posição no grupo")', RU + '2016 ; ' + RS + 'geor2016a.html', 'media')
a('C mando (1990 a 1993/94)', '1990; 1991; 1991/92; 1992/93; 1993/94', 'vários',
  'mando da matriz da Wikipédia en (globalsportsarchive) em todos os jogos; a ficha diz que a RSSSF põe 433 no campo do outro clube e que '
  '"não há outra fonte jogo a jogo para decidir"',
  'a Wikipédia ru tem a matriz (tabela de classificação com as colunas 1..N, linha = mandante, a convenção que bate 238/238 e 240/240 em '
  '1994/95 e 1995/96): ela põe no campo do outro clube 70 de 272 jogos lidos em 1990, 85 de 190 em 1991, 180 de 380 em 1991/92 (o mesmo '
  'número da RSSSF), 76 de 182 em 1992/93 e 46 de 328 em 1993/94 (também o número da RSSSF). É uma 3ª opinião (revisao/GEO1/ruwiki_matriz.txt)',
  'aplicar a regra "2 fontes contra 1" da própria coleta ao mando de 1990 a 1993/94: quando a matriz da RSSSF e a da Wikipédia ru dão o '
  'mesmo mando contra a da Wikipédia en, fica o delas (as tabelas não mudam); fonte: ' + RU + '1991/1992 ; ' + RS + 'geor92.html ; mexer em: ' +
  IMP + ', casar_cruzada (mando invertido) com a matriz ru como 3º voto', RU + '1990 ; ' + RU + '1991/1992 ; ' + RU + '1993/1994', 'media')
a('E nome da época (D-03)', 'vários', 'Dinamo Batumi; Torpedo Kutaisi; Dinamo Tbilisi; Samtredia; Tskhinvali; Chiatura; Mtskheta',
  'sem nome de época: Batumi / FC Batumi (Dinamo Batumi, 1990 a 1992/93), FC Kutaisi (Torpedo, 1990 a 1991/92), Iberia-Dinamo (1991/92), '
  'Sanavardo (1990-1991), Lokomotivi (1992/93) e Iberia Samtredia (1998/99-2000/01), Liakhvi (1990) e Spartaki Tskhinvali (2007/08 a '
  '2014/15), Magharoeli Chiatura (1993/94, 1997/98), Mtskheta-Urioni (2003/04)',
  'os nomes estão nas tabelas da Wikipédia e da RSSSF (nomes_fonte do clubes.csv); epocas() descarta o nome que contém a chave ou está '
  'contido nela ("if w <= k or k <= w: continue"), e "Sanavardo Samtredia", "Spartaki Tskhinvali" ou "Batumi" somem. A mesma função está '
  'no kaz-1 (KAZ1-019)',
  'epocas(): descartar só o nome igual à chave (ou à chave sem a cidade); fonte: data/coleta/geo-1/pacote/clubes.csv ; mexer em: ' + IMP +
  ', epocas() (~l.3551)', 'data/coleta/geo-1/pacote/clubes.csv (nomes_fonte)', 'baixa')
a('D autores (nome com lixo)', '2000/01', 'Torpedo Kutaisi', 'gol de "Imedadze (" aos 42 min em Torpedo Kutaisi 2-0 Dinamo Batumi (06/09/2000)',
  'nos outros 13 gols o nome é "Imedadze" (RSSSF geor01.html)', '"Imedadze"; mexer em: ' + IMP + ', autores_rsssf (limpar parêntese solto)',
  RS + 'geor01.html', 'baixa')
a('E identidade (fusão ou troca de nome)', '1995/96; 1996/97', 'Shevardeni-1906 Tbilisi; TSU Tbilisi',
  'dois cadastros: Shevardeni-1906 Tbilisi (1990 a 1995/96, vice de 1992/93) e TSU Tbilisi (1996/97 a 2000/01); o Shevardeni "não caiu: '
  'fundiu-se com o Universiteti" em 1995/96',
  'RSSSF (geor97.html, como diz a observação do TSU no clubes.csv): o Shevardeni 1906 foi renomeado TSU Tbilisi na pausa de inverno de '
  '1996/97 (o "Shevardeni 1906" da 1ª metade de 1996/97 já é o TSU, RSSSF_APELIDOS_T); Wikipédia en 1995/96: "merged with Universiteti '
  'Tbilisi and from the following season played as TSU Tbilisi"; a Wikipédia ru tem artigos separados ("Шевардени-1906" e "ТГУ")',
  'pergunta GEO1-D1 (recomendação: como está); mexer em: coleta/comum-europa/clubes_geo.py', RS + 'geor97.html ; ' + RU + '1996/1997', 'media')
a('E identidade (troca de nome)', '2002/03; 2003/04; 2006/07', 'Merani Tbilisi; Tbilisi',
  'um cadastro "Merani Tbilisi" com o Merani-91 / Merani-Olimpi (1996/97 a 2002/03) e o Merani de 2006/07-2007/08; o FC Tbilisi '
  '(2003/04 a 2005/06) à parte',
  'RSSSF (geor04.html): "Merani-Olimpi Tbilisi changed name to FC Tbilisi"; a Wikipédia ru liga o "Мерани-Олимпи" de 2002/03 ao artigo '
  '"Тбилиси (футбольный клуб)" e o Merani de 2006/07 e 2007/08 a outro, "Мерани (футбольный клуб, Тбилиси)". Pela D-29 a (3), troca só '
  'de nome = mesmo clube',
  'pergunta GEO1-D2 (recomendação A: o Merani-91/Merani-Olimpi junto com o FC Tbilisi; o Merani de 2006/07-2007/08 num cadastro à '
  'parte); mexer em: coleta/comum-europa/clubes_geo.py (LINKS/PADROES) e ' + IMP + ', NAO_REBAIXADOS[("2002/03", "Merani Tbilisi")]',
  RS + 'geor04.html ; ' + RU + '2002/2003 ; ' + RU + '2006/2007', 'media')
# conferido e certo
a('A campeões, vices e 3º', '1990 a 2026', '', 'campeão, vice e 3º das 38 edições',
  'iguais à Wikipédia ru ("Все призёры", 38 de 38 nas três posições: 1990, a primavera de 1991, 1991/92 a 2015/16, o outono de 2016 e '
  '2017 a 2026)', '', 'https://ru.wikipedia.org/wiki/Чемпионат_Грузии_по_футболу', 'baixa', sit='nao-e-erro')
a('B classificação e rebaixados', '1990 a 2019', '', 'classificação final e rebaixados',
  'Wikipédia ru (páginas de temporada): posições e pontos iguais nas 31 edições de 1990 a 2019 (inclusive as fases: 1993/94, 1999/00 a '
  '2003/04 com a metade dos pontos, 2011/12 a 2013/14; 2016 no GEO1-002), fora diferenças de 1 a 3 gols ou da punição em 8 edições em que '
  'a RSSSF e a Wikipédia en concordam com o pacote (1990 e 1992/93: a ru fecha com os jogos em 3 clubes em que as outras duas não fecham; '
  '2009/10 e 2018: a ru não desconta as punições); os rebaixados batem com as '
  'seções "Изменения"/"покинули" de cada temporada (com as barragens fora do escopo e as desistências da D-18). As escolhas que a coleta '
  'pediu para olhar estão certas: Kakheti 1-2 Sioni em 2005/06 (a tabela ru dá Kakheti 33 gols e Sioni 17 sofridos) e o Kolkheti com 32 '
  'pts no grupo do título de 2011/12 (ru 8-8-12 25-39 32)', '', RU + '2005/2006 ; ' + RU + '2011/2012 ; revisao/GEO1/ruwiki_tabelas.txt',
  'baixa', sit='nao-e-erro')
a('C placares (amostra)', '2017 a 2026', '', '1.710 jogos',
  'transfermarkt (fonte nova): 1.710 de 1.710 casados, 0 placar e 0 mando diferentes; datas: 1.694 iguais, 6 com 1 dia e os 10 do GEO1-001. '
  'O TM não tem a Umaglesi Liga antes de 2017', '', TM + '2016 a ' + TM + '2025 ; revisao/GEO1/comparar_tm.txt', 'baixa', sit='nao-e-erro')
a('E continuidade com a urs-1', '1990 a 2026', 'Dinamo Tbilisi; Torpedo Kutaisi; Guria Lanchkhuti; Locomotive Tbilisi; Spartaki Tbilisi',
  'chaves dos clubes georgianos', 'mesmas chaves da urs-1 (data/coleta/urs-1/pacote/clubes.csv): Dinamo Tbilisi (com o Iberia de 1990-1991 como nome da época), Torpedo '
  'Kutaisi, Guria Lanchkhuti, Locomotive Tbilisi e Spartaki Tbilisi; nenhum nome da geo-1 colide com clube de outro país do banco ou dos '
  'pacotes (revisao/GEO1/identidade.txt)', '', 'data/coleta/urs-1/pacote/clubes.csv ; revisao/GEO1/identidade.txt', 'baixa', sit='nao-e-erro')

with open(f'{SCRATCH}/RC6/achados_GEO1.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(CAB)
    for i, l in enumerate(L, 1):
        w.writerow([f'GEO1-{i:03d}', 'geo-1'] + l)
print(len(L), 'linhas')
