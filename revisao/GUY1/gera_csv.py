"""Revisão GUY1: grava os achados da 1ª revisão da guy-1 (16/12/2026, pacote do commit e3514d61) em <SCRATCH>/RC6/achados_GUY1.csv.
Uso (raiz): python -I revisao/GUY1/gera_csv.py <SCRATCH>"""
import csv, os, sys

S = sys.argv[1]
RS = 'https://www.rsssf.org/tablesg/'
WEL = 'https://en.wikipedia.org/wiki/GFF_Elite_League'
WNSL = 'https://en.wikipedia.org/wiki/GFF_National_Super_League'
A = []


def a(item, edicao, clube, painel, fonte_diz, fonte, grav, quem='coleta-concacaf', sit='aberto'):
    A.append([item, edicao, clube, painel, fonte_diz, fonte, grav, quem, sit])


a('E clubes', '1992; 1994/95; 1998 | 2009/10; 2010; 2012', 'Pouderoyen / Seawall United',
  'dois cadastros: "Pouderoyen" (West Demerara; 1992, 1994/95, 1998) e "Seawall United" (West Demerara, sem cidade; 2009/10, 2010 e '
  '2012, rebaixado em 2012)',
  'RSSSF guyana2010, nota da tabela da Super League 2009: "[*] Seawall FC were formerly called Pouderoyen FC". Pela D-29 a (3), troca '
  'de nome na mesma região = mesmo clube | SUGESTÃO: um cadastro só ("Seawall United", com "Pouderoyen" como nome de época até 1998 '
  'e a nota da RSSSF na observação), se o Guilherme confirmar (GUY1-D1); fonte: ' + RS + 'guyana2010.html ; mexer em: '
  'coleta/guy-1/clubes_guy.py (REGRAS: "pouderoyen" -> o mesmo nome de exibição; CLUBES)',
  RS + 'guyana2010.html', 'media')

a('E clubes', '1992; 1998 (e 1994/95, sem jogos)', 'YSM Beacons',
  'o clube de Bartica tem o nome "YSM Beacons" (1992 "Beacons (Bartica)"; 1998 NBIC "YSM Beacons"); o de Georgetown é "Beacon FC" '
  '(1995/96 e 2000/01)',
  '"YSM Beacon" é o nome antigo do clube de GEORGETOWN: o Guyana Chronicle (aniversário de 31 anos do Beacon FC) conta que "In the '
  'beginning it was called YSM Beacon, but in 1992 the YSM, meaning Young Socialist Movement, was taken off" e que subiu em 1986 para a '
  '1ª divisão da liga de Georgetown; a própria RSSSF tem "YSM Beacons" na 1ª divisão de Georgetown em 1991 e 1992 (guyana91, guyana92). '
  'Os dois Beacons existem (RSSSF 1996/97: "Beacon (Georgetown)" e "Beacon (Bartica)"; 2000/01 os dois; Stabroek 2023: Beacons campeão '
  'de Bartica). Em 1992 a RSSSF diz "Beacons (Bartica)" (certo no de Bartica); no NBIC 1998/99 a página só diz "YSM Beacons" e a da '
  'Kashif & Shanghai do mesmo ano "YSM Beacon (Bartica)": o "YSM" aponta para o de Georgetown | SUGESTÃO: o clube de Bartica com '
  'nome próprio ("Beacons (Bartica)"; "YSM" fica com o Beacon FC); 1998: decisão do Guilherme (GUY1-D2; rec.: Bartica, que é o que '
  'a página do mesmo ano diz, com a dúvida na observação); fonte: https://guyanachronicle.com/?p=202438 ; ' + RS + 'guyana91.html ; '
  + RS + 'guyana97.html ; mexer em: coleta/guy-1/clubes_guy.py (REGRAS dos Beacons, CLUBES e a função clube())',
  'https://guyanachronicle.com/?p=202438 ; ' + RS + 'guyana92.html ; ' + RS + 'guyana99.html', 'media')

a('C jogos (decididos fora de campo)', '1995/96', 'Uitvlugt; Pele FC; Cougars',
  'Uitvlugt x Pele FC (21/01/1996) e Cougars x Uitvlugt (19/02/1996) como "abd" (abandonado, sem valer); Uitvlugt 1-3 Pele FC '
  '(11/02/1996) com a nota "jogo repetido (o primeiro foi suspenso)"',
  'RSSSF guyana96: "Uitvlugt awd Pele [abandoned at 0-2 in 84\' due to Uitvlugt / players refusing to play with a new ball; / awarded '
  'to Pele]" e "Cougars abd Uitvlugt [abandoned at 1-2 in 89\'; Cougars players / walked off; awarded to Uitvlugt]": os dois foram '
  'DADOS a um lado; a decisão está na 2ª e 3ª linha da nota, que o leitor comum não junta (só junta linha que começa por "["). Com o 1º '
  'jogo como "suspenso", _continuados() marcou o jogo de 11/02 como repetição, o que a página não diz | SUGESTÃO: os dois como W.O. '
  '(wo_v: Pele FC; wo_v: Uitvlugt, sem gols) e sem a nota de "jogo repetido" no de 11/02; no código, juntar à nota as linhas de '
  'continuação (indentadas, sem "[") antes de oficial()/_continuados(); fonte: ' + RS + 'guyana96.html ; mexer em: '
  'coleta/comum-concacaf/rsssf_concacaf.py (leitura da nota de várias linhas; _continuados) e coleta/guy-1/ler_rsssf.py (_dado_a). '
  'Código comum: conferir nas outras ligas da CONCACAF depois do conserto (comparar pacotes)',
  RS + 'guyana96.html', 'media')

a('C jogos (notas)', '2000/01; 2019', 'Topp XX x Beacon FC; Milerock x Santos; Guyana Defence Force x Victoria Kings',
  '2000/01 Topp XX x Beacon FC (26/10/2000) awd sem gols com a nota cortada "abd at 2-1 in 70\'; Beacon walked off;"; 2000/01 Milerock x '
  'Santos (05/12/2000) "n/p" (não jogado); 2019 GDF 2-1 Victoria Kings (05/04/2019) com a nota cortada "abandoned at 2-1 at half-time;"',
  'RSSSF guyana01: "[abd at 2-1 in 70\'; Beacon walked off; / awarded to Beacon due to ineligible / player Topp XX; on appeal awarded '
  'loss / to both teams]" (o awd sem gols já é a "derrota para os dois" do plano 2.2: certo; só a nota está cortada); "Milerock n/p '
  'Santos [Santos dns]" (o Santos não compareceu: W.O. para o Milerock); guyana2019: "[abandoned at 2-1 at half-time; Victoria Kings '
  'withdrew after discovering their dressing room had been ransacked and money stolen]" (o 2-1 vale na tabela) | SUGESTÃO: nota '
  'inteira nos três; 2000/01 Milerock x Santos como wo_m (a classificação é a tabela publicada, não muda); fonte: ' + RS + 'guyana01.html ; '
  + RS + 'guyana2019.html ; mexer em: mesma leitura de nota de várias linhas do achado anterior (rsssf_concacaf.py); "dns" com n/p -> W.O. '
  'em coleta/guy-1/ler_rsssf.py',
  RS + 'guyana01.html ; ' + RS + 'guyana2019.html', 'baixa')

a('B fases / F aba Resumo', '2015/16', '',
  'fases.csv: "Finale" (o League Finale, 14 rodadas, 56 jogos, turno e returno entre os 8) como tipo mata_mata, formato ida_volta; a '
  '"Como foi a disputa" do painel diz mata-mata de ida e volta',
  'RSSSF guyana2015 e Wikipédia en 2015-16: o League Finale é fase de liga ("Regular Stage", tabela de 14 jogos), como o Genesis; a '
  'causa é eh_mata() (conferir.py), que toma tudo o que começa por "Final" como mata-mata ("Finale".startswith("Final")). Pela D-02 a '
  '"última fase de liga" da edição é o Finale | SUGESTÃO: Finale tipo liga, pontos_corridos (a ordem da classificação final não muda: '
  'é a da tabela acumulada da RSSSF); fonte: ' + RS + 'guyana2015.html ; https://en.wikipedia.org/wiki/2015%E2%80%9316_GFF_Elite_League ; '
  'mexer em: coleta/guy-1/conferir.py (eh_mata: "Final" só como palavra inteira ou lista fechada) e conferir se outra liga copiada tem '
  'fase que comece por "Final..." e não seja final',
  RS + 'guyana2015.html', 'media')

a('B fases / F aba Resumo', '1992; 1998; 1994/95; 1995/96', '',
  '1992 e 1998: o "Round 1" está como "Primeira fase", liga, pontos corridos (formato "pontos corridos + mata-mata"); 1994/95 e 1995/96: '
  'a 1ª fase sem os grupos A e B',
  'RSSSF guyana92: Champion of Champions 1992 é mata-mata do começo ao fim ("Round 1", quartas com "bye", semifinal, final); guyana99: '
  'NBIC 1998/99 "play for the title in two-legged knock-out system" (Round 1 com "First Legs/Second Legs"); guyana95 e guyana96: '
  '"Group A" e "Group B" nas tabelas da 1ª fase | SUGESTÃO: 1992 "Primeira fase" mata_mata jogo_unico e formato "mata-mata"; 1998 '
  '"Primeira fase" mata_mata ida_volta e formato "mata-mata"; 1994/95 e 1995/96 com os grupos (Georgetown/Bartica x Linden etc., pelas '
  'tabelas parciais da página) ou nota de que eram dois grupos; fonte: ' + RS + 'guyana92.html ; ' + RS + 'guyana99.html ; mexer em: '
  'coleta/guy-1/ler_rsssf.py (fases de cada edição: "Round 1" como mata-mata em 1992 e 1998) e importar.py (tipo da fase)',
  RS + 'guyana92.html ; ' + RS + 'guyana99.html', 'media')

a('D artilheiros', '2000/01; 2019 (e 2016/17, 2017/18, 2023, 2024, 2025)', '',
  'artilheiros.csv vazio (a ficha diz "artilheiros: não deu")',
  'Duas fontes se conferem (D-75) em 2000/01: RSSSF guyana01 "Top Scorers: 16 Matthew Pollard (Netrockers)" e Wikipédia en (GFF '
  'National Super League, "Best scorers 2000-01 Matthew Pollard Netrockers 16"); e em 2019: RSSSF guyana2019 "Topscorers: 9 Delon '
  'Lanferman (Den Amstel)" e Wikipédia en (GFF Elite League, "2019 Delon Lanferman Den Amstel 9"). Só a Wikipédia en: 2016/17 Sherwin '
  'Caesar (GDF) 10, 2017/18 Delon Lanferman (Den Amstel) 19, 2023 Nicholas McArthur (Police) 17, 2024 Neron Barrow (Slingerz) 18, 2025 '
  'Neron Barrow (GDF) 36 | SUGESTÃO: TOPS com 2000/01 e 2019; as outras só com uma 2ª fonte (Stabroek/Kaieteur do fim de cada '
  'temporada); fonte: ' + RS + 'guyana01.html ; ' + RS + 'guyana2019.html ; ' + WNSL + ' ; ' + WEL + ' ; mexer em: coleta/guy-1/importar.py (TOPS, TOPS_FONTE)',
  RS + 'guyana01.html ; ' + RS + 'guyana2019.html ; ' + WEL, 'media')

a('B rebaixados', '2010; 2016/17', 'Topp XX; Liquid Gold',
  'sem marca de rebaixado: 2010 Topp XX (9º) e Liquid Gold (10º); 2016/17 Topp XX (5º de 6)',
  'A Wikipédia en marca como rebaixados: 2010 GFF National Super League ("relegated = Bakewell Topp XX, Liquid Gold"); 2016-17 GFF Elite '
  'League (Topp XX e Monedderlust "R"). A RSSSF não marca: na tabela de 2010 não há "Relegated", e guyana2018 diz "Topp XX and '
  'Monedderlust FC were replaced by ..." (2017/18). Nenhum dos dois joga a edição seguinte | SUGESTÃO: sem marca (uma fonte contra a '
  'outra), com a nota na observação da edição ("a Wikipédia en dá Topp XX e Liquid Gold como rebaixados"); marcar só com 3ª fonte '
  '(Stabroek/Kaieteur); fonte: https://en.wikipedia.org/wiki/2010_GFF_National_Super_League ; '
  'https://en.wikipedia.org/wiki/2016%E2%80%9317_GFF_Elite_League ; ' + RS + 'guyana2018.html ; mexer em: coleta/guy-1/explicacoes.py (EXPLICACOES de 2010 e 2016/17)',
  'https://en.wikipedia.org/wiki/2010_GFF_National_Super_League ; ' + RS + 'guyana2018.html', 'baixa')

a('B classificação (ajuste)', '2000/01', 'Paradise; Victoria Kings; Camptown',
  'Paradise com ajuste -1 e a observação "punição/bônus de pontos (tabela publicada)" (aparece como punição no painel)',
  'RSSSF guyana01, tabela final: "11.Paradise FC 22 7 2 13 22-52 22 (?)": a própria página põe dúvida nos 22 pontos (a conta dá 23), sem '
  'falar de punição; Victoria Kings e Camptown com "[15 2 5 47?]" (outra campanha possível) | SUGESTÃO: observação "pontos da tabela '
  'com (?) na RSSSF; a conta V/E/D dá 23" no lugar de "punição", e a dúvida de Victoria Kings e Camptown na observação da edição; '
  'fonte: ' + RS + 'guyana01.html ; mexer em: coleta/guy-1/explicacoes.py e importar.py (texto do ajuste)',
  RS + 'guyana01.html', 'baixa')

a('B classificação', '1991/92; 1994/95; 1995/96', '',
  '1991/92 só o Santos na classificação (o Pele FC jogou); 1994/95 e 1995/96 só campeão e vice (8 e 7 clubes com jogos fora da tabela). '
  'O recado de fim de coleta diz "0 clubes fora da classificação"',
  'RSSSF guyana95: semifinais completas (Topp XX 1-0 Thomas United, Western Tigers 3-0 Pele); a D-37 manda pódio só com campeão e '
  'vice em tabela parcial, então a classificação curta está certa, mas o painel vai mostrar os clubes com jogos fora da tabela | '
  'SUGESTÃO: manter (D-37) e escrever no recado/observação "N clubes com jogos fora da classificação (tabela parcial)"; fonte: '
  + RS + 'guyana95.html ; mexer em: coleta/guy-1/explicacoes.py (observação das 3 edições) e o texto do recado em docs/coleta/pedidos-concacaf.md',
  RS + 'guyana95.html ; ' + RS + 'guyana96.html', 'baixa')

a('A edições (nome)', '2009/10', '',
  'temporada "2009/10" (ano_fim 2009) com nome_oficial "GFF Super League 2009/10"',
  'RSSSF guyana2010: "Guyana Football Federation Super League 2009" (jogos de agosto a 29/11/2009); Stabroek News 01/12/2009 "Alpha '
  'United hammer GDF to take Super League title" (a final de 29/11/2009). O rótulo 2009/10 é o da lista de campeões (pode ficar) | '
  'SUGESTÃO: nome_oficial "GFF Super League 2009"; fonte: ' + RS + 'guyana2010.html ; '
  'https://stabroeknews.com/2009/12/01/sports/alpha-united-hammer-gdf-to-take-super-league-title ; mexer em: coleta/guy-1/edicoes.py',
  RS + 'guyana2010.html', 'baixa')

a('E clubes (cidade)', '2012 a 2025', 'Den Amstel',
  'clubes.csv: Den Amstel com cidade "Pouderoyen" (a constante WD de clubes_guy.py)',
  'Den Amstel é uma vila da costa oeste do Demerara, não Pouderoyen; a Wikipédia en (GFF Elite League, "2023 teams") dá "Uitvlugt" como '
  'local e a de 2013-14 "Uitvlugt Community Centre Ground" | SUGESTÃO: cidade "Den Amstel" (ou Uitvlugt, onde joga), região Essequibo '
  'Islands-West Demerara; fonte: ' + WEL + ' ; mexer em: coleta/guy-1/clubes_guy.py (CLUBES["Den Amstel"])',
  WEL, 'baixa')

a('A ficha / relatório', '2012/13; 2013/14', '',
  'ficha (seção 3): "Edições com menos jogos que o esperado: 2012/13 (90 de 87), 2013/14 (121 de 120)"; seção 1: "último commit do '
  'pacote: 055f5f73"',
  'São jogos A MAIS (3 "não jogados" em 2012/13 e o jogo recusado de 2013/14), o mesmo texto do DOM1-015 (documentar.py); o pacote '
  'atual é do e3514d61 | SUGESTÃO: "com mais jogos que o esperado" (ou "jogos não disputados incluídos"); regerar a ficha depois do '
  'próximo commit; fonte: data/coleta/guy-1/pacote/conferencia.csv ; mexer em: coleta/comum-concacaf/documentar.py',
  'coleta/comum-concacaf/documentacao/guy-1.md', 'baixa')

a('F site (publicação)', '2012/13; 2016/17; 2017/18; 2024; 2025', '',
  'a guy-1 está no site desde 16/12 (commit da747571, "Sueco e Guianense no painel"), antes da 1ª revisão; o site ainda tem 390 jogos '
  '(387 com placar e 3 não disputados) com o grupo "Final Table" ("GRUPO FINAL TABLE" na aba Jogos de 2012/13, 2016/17, 2017/18, 2024 '
  'e 2025)',
  'Regra do Guilherme de 16/12 (decisoes-guilherme.md, "Respostas do Guilherme (16/12/2026)"): liga nova só no site depois da 1ª '
  'revisão e dos altos consertados. O banco local já tem o pacote do e3514d61 (sem o grupo falso) e painel/dados/guy-1.js local também '
  '(regerado, sem commit); https://clubeanalitico.pages.dev/dados/guy-1.js ainda tem "Final Table" | SUGESTÃO: decidir com o Guilherme '
  'se a guy-1 sai da LIBERADAS até os consertos (não há alto aberto); na próxima publicação, subir o painel/dados/guy-1.js regerado; '
  'fonte: https://clubeanalitico.pages.dev/?c=guy-1#campeonato/jogos/2012%2F13 ; mexer em: gerar_dashboard_v2.py (LIBERADAS) e '
  'painel/dados/guy-1.js (publicar)',
  'https://clubeanalitico.pages.dev/dados/guy-1.js', 'media', 'banco-painel')

a('F escudos e bandeira', '', '',
  'Guiana sem bandeira no seletor (band ""); 0 dos 45 clubes da Guiana com escudo no banco',
  'O recado da coleta pede a bandeira da Guiana (não há em painel/bandeiras/) e os escudos dos 18 clubes com nome do ogol '
  '(baixar_escudos.py --ogol) | SUGESTÃO: baixar a bandeira gy.png e os 18 escudos; fonte: https://clubeanalitico.pages.dev/?c=guy-1#historia ; '
  'mexer em: painel/bandeiras/, baixar_escudos.py',
  'https://clubeanalitico.pages.dev/?c=guy-1#historia', 'baixa', 'banco-painel')

# --- nao-e-erro ---
a('C grupo falso (e3514d61)', '2012/13; 2016/17; 2017/18; 2024; 2025', '',
  'e3514d61 mudou só a coluna grupo: 390 jogos ("Final Table" -> vazio) e as 140 linhas de tabelas_publicadas.csv',
  'Comparado arquivo a arquivo com 055f5f73 (revisao/GUY1/pacote_banco_site.py e git show): classificação, edições, fases, gols e clubes '
  'iguais; nenhum grupo de verdade perdido (a guy-1 não tem grupos nos jogos); o banco local = pacote atual (1.036 jogos, 163 linhas, '
  '469 gols com autor) | SUGESTÃO: nada (falta só publicar, GUY1-014); fonte: git show e3514d61 -- data/coleta/guy-1',
  'git e3514d61', 'baixa', sit='nao-e-erro')

a('B rebaixados (código comum)', 'todas', '',
  '15 rebaixados em 8 edições (2012, 2012/13, 2013/14, 2016/17, 2017/18, 2023, 2024, 2025)',
  'Os defeitos abertos de rebaixados_do_ano() (RC5-107 a 110, 114: frase negada e leitura além da edição) e de d02() (RC5-111, 113: '
  'grupo "Desempate") não aparecem na guy-1: os 15 têm "Relegated" na linha da tabela (ou "Victoria Kings relegated" em 2023); "both '
  'remain at former level" (2024 Ann\'s Grove, 2025 Fruta Conquerors, no playoff) não marcou; nenhum marcado joga a edição seguinte; '
  'não há fase "Desempate". NIVEL_FASE (DOM1-002): as fases do Genesis e do Finale não estão nele, mas a ordem de 2015/16 é a da tabela '
  'acumulada da RSSSF (Fruta 3º e Pele 4º, semifinalistas nos dois torneios) | SUGESTÃO: nada; fonte: ' + RS + 'guyana2024.html ; '
  + RS + 'guyana2025.html ; ' + RS + 'guyana2015.html',
  RS + 'guyana2023.html', 'baixa', sit='nao-e-erro')

a('B ajuste de pontos', '2013/14', '',
  'ajuste +1 a +4 nos clubes que ganharam empates nos pênaltis (Rosignol +4, Santos +3, GDF +1...); a tela mostra "(+n)"',
  'RSSSF guyana2013: empates "vencidos/perdidos nos pênaltis" ("3/2"), ponto extra ao vencedor; conferidos Rosignol (4 vitórias nos '
  'pênaltis: WT 2-2 0-3, Mahaica 1-1 1-4, Santos 1-1 5-4, Milerock 2-2 9-8) e Santos (3), como HON1-005 | SUGESTÃO: nada; fonte: '
  + RS + 'guyana2013.html',
  RS + 'guyana2013.html', 'baixa', sit='nao-e-erro')

a('C jogos (ogol)', '2016/17 a 2025', '',
  '366 jogos casados com o ogol (fonte que a coleta baixou e só usou para os escudos): 364 placares iguais; 23 mandos diferentes (2025) e '
  '1 placar (2024-05-30 Buxton United 1-2 Monedderlust; ogol 0-0)',
  'O ogol de 2025 tem 28 pares com o mesmo mando duas vezes (inverte a 2ª volta): o pacote/RSSSF é o coerente; o 1-2 de 2024 fecha com '
  'a tabela publicada (conferencia.csv) e o ogol dá 0-0 também a jogos sem resultado. Datas: 2017/18 90 de 90 iguais; 2023-2025 o ogol '
  'grava o dia seguinte; 2019 o ogol usa a data da rodada | SUGESTÃO: nada (lista em revisao/GUY1/comparar_ogol_6dias.txt); fonte: '
  'https://www.ogol.com.br/jogo/2024-05-30-buxton-united-monedderlust-fc/10081749',
  'data/cache/ogol-guy-1/', 'baixa', sit='nao-e-erro')

a('B rebaixados', '2019', "Victoria Kings; Ann's Grove United",
  'sem marca de rebaixado',
  'A Wikipédia en 2019 GFF Elite League marca os dois como "Relegated to Regional leagues", mas a RSSSF não marca e os dois jogam a '
  'edição seguinte (2023, depois do hiato de 2020-22) | SUGESTÃO: nada; fonte: https://en.wikipedia.org/wiki/2019_GFF_Elite_League ; '
  + RS + 'guyana2023.html',
  RS + 'guyana2019.html', 'baixa', sit='nao-e-erro')

a('E clubes / A títulos (opção A)', '1977/78 a 2025', '',
  'Conquerors = Fruta Conquerors, GDF, Police = Guyana Police Force, Topp XX = Bakewell Topp XX, Victoria Kings = Real Victoria Kings; '
  '1996 e 1997 só o campeão; 1998 = NBIC 1998/99; dois Beacons',
  'Pela D-29 a (3): a RSSSF dá os nomes completos nas tabelas (2000/01 "Fruta Conquerors FC (Georgetown)", "Real Victoria Kings FC", '
  '"Bakewell Topp XX FC (Linden)") e a Wikipédia en liga os mesmos artigos (Fruta Conquerors FC, Police F.C. (Guyana), Topp XX FC, '
  'Victoria Kings FC). 1996/97: as páginas guyana97/98 trazem a Carib Brewery League das seleções regionais ("contested by the '
  'regional associations"), certo; 1998 Santos 0-0 Conquerors (4-2 pen) em 24/01/1999, igual à lista e à Wikipédia en (1998: Santos, '
  'vice Fruta Conquerors). Os dois Beacons existem (guyana97: "Beacon (Georgetown)" e "Beacon (Bartica)"; guyana01: os dois na lista '
  'da fase final), mas o nome do de Bartica está errado (GUY1-002) | SUGESTÃO: nada além do GUY1-002; fonte: ' + RS + 'guyana01.html ; ' + WNSL,
  RS + 'guyanachamp.html ; ' + WNSL, 'baixa', sit='nao-e-erro')

os.makedirs(os.path.join(S, 'RC6'), exist_ok=True)
with open(os.path.join(S, 'RC6', 'achados_GUY1.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade',
                'quem_corrige', 'situacao'])
    for i, r in enumerate(A, 1):
        w.writerow([f'GUY1-{i:03d}', 'guy-1'] + r)
from collections import Counter
print(len(A), Counter((r[6], r[8]) for r in A))
