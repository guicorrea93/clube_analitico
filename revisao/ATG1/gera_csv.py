"""Revisão ATG1 (16/12/2026): grava os achados da 1ª revisão da atg-1 (pacote do commit a73b43a4) no CSV do scratchpad.
Uso (raiz): python -I revisao/ATG1/gera_csv.py <caminho do achados_ATG1.csv>"""
import csv, sys

R = 'https://www.rsssf.org/tablesa/'
EN = 'https://en.wikipedia.org/wiki/'
A = []


def a(item, edicao, clube, painel, fonte_diz, fonte, grav, quem='coleta-concacaf', sit='aberto'):
    A.append([f'ATG1-{len(A) + 1:03d}', 'atg-1', item, edicao, clube, painel, fonte_diz, fonte, grav, quem, sit])


a('B rebaixados', '1997/98; 1998/99; 1999/00; 2002/03; 2022/23',
  'Swamp, Hoppers; Attackers, Glanvilles; Liberta Black Hawks; Freemansville, Villa Lions, Liberta Black Hawks, Lion Hill Spliff; Liberta Black Hawks',
  'faltam 10 rebaixados: em 1997/98 e 1998/99 os clubes nem estão na classificação; em 1999/00, 2002/03 e 2022/23 estão sem a marca. Os 53 marcados batem com a página. Defeito herdado do CUB1-002/LBY1-001: a marca só vem do "Relegated" na linha da tabela',
  'antig98 linhas 55-56: "9.Swamp ... 17 Relegated", "10.Hoppers ... 8 Relegated"; antig99: "Relegated: Attackers, Glanvilles"; antig00: "[Bassa and Liberta relegated; ...]" (o Bassa voltou pela "Qualifying Playoff 2000" da antig01; o Liberta não, e não joga 2000/01); antig03: os 4 abaixo da linha (7º a 10º) caem, a antig02 diz "both in 2001/02 and 2002/03, 4 teams will be relegated" (a 1ª de 2003/04 tem 8 clubes), e o "Promotion/Relegation Playoff" só manteve o Bassa (6º); antig2023: "the bottom-2 are relegated" e o Liberta é o 16º (só o Five Islands, 15º, tem "Relegated" na linha) | SUGESTÃO: marcar os 10 como rebaixado; em 1997/98 e 1998/99 pôr as linhas (ATG1-004); no 1999/00 o Bassa sem marca, com a nota "rebaixado, voltou pela Qualifying Playoff de 2000"; fonte: as páginas citadas; mexer em: coleta/atg-1/importar.py, REBAIXADOS_OUTRAS_FONTES (aceitar lista de clubes por temporada), e no código comum a leitura das frases "Relegated: X, Y", "[X and Y relegated" e "the bottom-N are relegated" (o mesmo conserto do CUB1-002/LBY1-001)',
  f'{R}antig98.html ; {R}antig99.html ; {R}antig00.html ; {R}antig01.html ; {R}antig02.html ; {R}antig03.html ; {R}antig2023.html', 'alta')
a('E clubes (identidade)', '2009/10 a 2012/13', 'Celtics / Smitty',
  'Celtics (2012/13) é um clube à parte do Smitty (Goldsmitty em 2009/10, Smitty em 2010/11). O recado de fim de coleta diz que "a RSSSF não liga os dois"',
  'antig2012 (2011/12, linha 31 do texto): "Promoted: Celtics (formerly Goldsmitty and Smitty), Fort Road"; o ogol chama o clube de "Goldsmitty Celtic" de 2009/10 a 2012/13 (cache data/cache/ogol-atg-1/14917, 34102, 54795.json); a Wikipédia en de 2011-12 o chama de "A&R Smitty FC" | SUGESTÃO: um clube só (D-29 a, troca só de nome), com os nomes de época Goldsmitty (2009/10), Smitty (2010/11) e Celtics (2012/13); decisão ATG1-D1; fonte: antig2012; mexer em: coleta/atg-1/clubes_atg.py, REGRAS (r"celtics" -> "Smitty") e o nome de época no clubes.csv',
  f'{R}antig2012.html ; https://www.ogol.com.br/jogo/2012-11-26-old-road-parham-fc/2758036', 'media')
a('E clubes (identidade)', '1974/75; 1983/84 a 2010/11; 2018/19 a 2025/26', 'Villa Lions / Aston Villa (Antígua)',
  'Villa Lions (títulos de 1983/84 e 1985/86, até 2010/11) e Aston Villa (Antígua) (2018/19 em diante) são dois clubes; o Aston Villa de 1974/75 está junto do de 2018/19',
  'antig2017 (First Division 2016/17, nota da tabela): "[*] Villa Lions were renamed Aston Villa"; Wikipédia en "F.C. Aston Villa (Antigua and Barbuda)": "Football Club Aston Villa or Villa Lions ... founded in 1968 ... as the Villa Lions", títulos 1983-84 e 1985-86; a lista de campeões da en liga os títulos do Villa Lions ao F.C. Aston Villa; o ogol chama o clube atual de "Aston Villa Lions" | SUGESTÃO: juntar Villa Lions e Aston Villa (Antígua) num clube só (D-29 a, troca de nome na mesma cidade, St. John\'s), com os nomes de época; o Aston Villa de 1974/75 fica com ele (a en dá o clube como de 1968), com a dúvida na observação; decisão ATG1-D2 (a e b); fonte: antig2017 e a en; mexer em: coleta/atg-1/clubes_atg.py (REGRAS de "villa lions|villa" e "aston villa"; o sufixo "(Antígua)" segue valendo pelo homônimo inglês)',
  f'{R}antig2017.html ; {EN}F.C._Aston_Villa_(Antigua_and_Barbuda) ; {EN}Antigua_and_Barbuda_Premier_Division', 'media')
a('B classificação', '1997/98', 'Swamp, Hoppers, English Harbour, Parham FC',
  'a classificação tem só 4 linhas (Empire, English Harbour sem números, SAP e Bassa); Swamp e Hoppers, que jogaram, ficam fora; o English Harbour, 2º, está sem jogos e pontos',
  'antig98 linhas 44-56: "2.English Harbour (English Harbour) 18 ... 29"; "Parham (Parham) ... 22" (5º ou 6º, faixa sem número); "9.Swamp (Old Road) 18 ... 17 Relegated"; "10.Hoppers 16 ... 8 Relegated"; Liberta, Glanvilles e Old Road sem números | SUGESTÃO: English Harbour com J=18 e 29 pts; Swamp 9º (18 J, 17 pts) e Hoppers 10º (16 J, 8 pts), rebaixados (ATG1-001); os outros 4 na lista "Jogaram nesta edição, fora da classificação final" (D-38); 1998/99: Attackers e Glanvilles como linhas sem números, rebaixados; fonte: antig98, antig99; mexer em: coleta/atg-1/ler_rsssf.py (leitor de tabela: linha com só J e pts) ou coleta/atg-1/importar.py (linhas à mão para 1997/98 e 1998/99)',
  f'{R}antig98.html ; {R}antig99.html', 'media')
a('B classificação', '1999/00', 'Empire, English Harbour, Jennings United, Parham FC',
  'os 4 da 2ª fase têm os números da soma dos jogos do pacote, sem os 7 empates "drw" (ATG1-006) e sem a vitória do Parham por W.O. (ATG1-007): Empire 17 J 14-3-0 45 pts; English Harbour 16 J 8-2-6 26; Jennings 15 J 5-5-5 20; Parham 14 J 4-4-6 16. A ordem não muda',
  'antig00: tabelas da 1ª fase (Empire 13 J 9-4-0, English Harbour 13 6-4-3, Jennings 13 4-6-3, Parham 13 5-5-3) + tabela da 2ª fase (3 jogos) + as 2 finais jogadas | SUGESTÃO: Empire 18 J 14-4-0 34-9 46 pts; English Harbour 18 J 8-4-6 16-23 28; Jennings United 16 J 5-6-5 16-16 21; Parham FC 16 J 5-5-6 21-12 20 (D-02: números de todos os jogos, com os "drw" e o W.O.); fonte: antig00; mexer em: coleta/atg-1/importar.py (classificação de 1999/00) depois do ATG1-006 e do ATG1-007',
  f'{R}antig00.html', 'media')
a('C jogos (empates "drw")', '1999/00; 2000/01; 2001/02; 2002/03', '15 jogos',
  'os empates sem placar ("drw") ficam fora do pacote: 7 em 1999/00, 5 em 2000/01, 1 em 2001/02 e 2 em 2002/03. O recado de fim de coleta só cita 1999/00 e 2002/03. As vitórias sem placar ("bt"/"lt") entram como W.O. com o vencedor na observação; os empates não. Defeito conhecido da CONCACAF (empates "drw" fora do pacote)',
  'antig00: Parham drw Liberta, Lion Hill drw Liberta, Lion Hill drw English Harbour, Empire drw English Harbour, Liberta drw Jennings, Sap drw Liberta, Liberta drw Lion Hill; antig01: Jennings drw Old Road, Sap drw Villa Lions, English Harbour drw Police, Old Road drw Police, Bullets drw Parham; antig02: Bullets drw Hoppers; antig03: Freemansville drw English Harbour, Bassa drw Villa Lions | SUGESTÃO: entrar com os 15 jogos sem gols, como os "bt"/"lt", com a observação "empate sem placar conhecido (a página diz só drw)" (o site os mostra em cinza, D-36); a classificação de 1999/00 muda (ATG1-005); fonte: as páginas citadas; mexer em: coleta/atg-1/ler_rsssf.py / rsssf_concacaf.py (leitura de "drw")',
  f'{R}antig00.html ; {R}antig01.html ; {R}antig02.html ; {R}antig03.html', 'media')
a('C jogos (W.O.)', '1998/99; 1999/00', 'Parham FC x Liberta Black Hawks',
  'dois W.O. do Parham sobre o Liberta sem placar e sem vencedor ("awd" sem gols): 1998/99 (sem data) e 1999/00 (06/11/1999)',
  'antig99: "Parham awd Liberta [awraded 2-0 to Parham, originally draw]"; antig00: "Parham awd Liberta [players of Liberta were mostly in dressing room at time of kick-off ...]", e a tabela do grupo B dá ao Parham 5 vitórias (o pacote tem 4) | SUGESTÃO: 1998/99 Parham 2-0 Liberta (awd); 1999/00 vitória do Parham por W.O. (como os "bt": vencedor na observação, ou 3-0 se a regra da coleta for essa); fonte: antig99, antig00; mexer em: coleta/atg-1/ler_rsssf.py / importar.py (placar do "awarded X-Y to")',
  f'{R}antig99.html ; {R}antig00.html', 'media')
a('C jogos (notas e datas)', '1998/99; 1999/00; 2004/05; 2005/06; 2006/07; 2008/09; 2010/11; 2014/15; 2016/17', '14 jogos',
  'nota de várias linhas lida errado (GUY1-003 herdado, rsssf_concacaf.py): (a) 5 jogos com a continuação da nota do jogo de cima: 1998/99 Old Road 3-2 Attackers ("Harbour for ineligible player Liberta]"), 1999/00 English Harbour 3-2 SAP ("room at time of kick-off, claiming to have"), 2006/07 SAP 1-2 Villa Lions ("Parham coach]"), 2014/15 SAP 1-0 Parham ("fielded suspended player]"), 2016/17 Glanvilles 0-2 Grenades ("Liberta fielded suspended player]"); (b) 8 notas cortadas: 2004/05 English Harbour x Hoppers, 2005/06 Parham x Villa Lions, 2006/07 Freemansville x Parham, 2008/09 Old Road x Empire e SAP x Bassa, 2010/11 All Saints 3-4 Empire, 2014/15 Grenades x Five Islands (com "Jan 25]" no meio), 2016/17 Tryum x Liberta; (c) em 2014/15 a linha "[Jan 25]" virou nota e 3 jogos ficaram com 24/01: Ottos Rangers 3-0 Old Road, Hoppers 3-0 Urlings, SAP 1-0 Parham',
  'antig2015: "Grenades awd Five Islands [awarded 0-3; originally 3-0, Grenades / [Jan 25] fielded suspended player]" e, depois, Ottos Rangers 3-0 Old Road, Hoppers awd Urlings, SAP 1-0 Parham; o ogol dá 25/01/2015 para Ottos x Old Road e Hoppers x Urlings; antig2011: "abandoned at 3-4 in injury time after All Saints walked off; result apparently stood" | SUGESTÃO: datas 2015-01-25 nos 3 jogos de 2014/15; tirar a nota alheia dos 5 jogos e completar as 8 notas; fonte: as páginas citadas e https://www.ogol.com.br/jogo/2015-01-25-hoppers-fc-urlings-golden-stars/4302057 ; mexer em: coleta/comum-concacaf/rsssf_concacaf.py (continuação da nota em coluna, mesmo conserto do GUY1-003)',
  f'{R}antig99.html ; {R}antig00.html ; {R}antig07.html ; {R}antig09.html ; {R}antig2011.html ; {R}antig2015.html ; {R}antig2017.html', 'media')
a('C jogos (edição sem jogos)', '2011/12', '90 jogos',
  'a edição tem só a tabela final (a RSSSF não dá os jogos)',
  'o ogol, que a coleta baixou e só usou para os escudos (data/cache/ogol-atg-1/40804.json), tem os 90 jogos de 2011/12 (15/10/2011 a 22/02/2012); a soma deles dá a tabela da RSSSF em 7 dos 10 clubes, e os outros 3 diferem em 1 gol (All Saints 34-22 x 33-21, Willikies 22-31 x 22-32, Empire 13-23 x 13-22: um placar). Nas temporadas em que os dois cobrem, o ogol deu 1.524 de 1.558 placares iguais | SUGESTÃO: importar os 90 jogos do ogol com fonte "ogol", mantendo a tabela da RSSSF como classificação e a diferença de 1 gol na observação (como a D-78 da civ-1); decisão ATG1-D3; fonte: https://www.ogol.com.br/ (edição 2011/12 da Premier Division); mexer em: coleta/atg-1/edicoes.py (2011/12) e coleta/atg-1/outras_fontes.py',
  'data/cache/ogol-atg-1/40804.json ; ' + f'{R}antig2012.html', 'media')
a('A vices, 3º e rebaixados (edições só com o campeão)', '1983; 1983/84; 1984/85; 1985/86; 1994/95', 'Empire; Tryum',
  'as edições têm só o campeão',
  'antigchamp [*4]: "Empire finished runners-up 1983, losing out to Lion Hill Spliff on goal difference"; [*5]: Empire "were first relegated in 1984 but immediately returned after winning promotion in 1985" (fim de 1983/84); antig85: "Tryum FC finished third in their first ever top flight season"; antig86: "Tryum FC finished ninth (from 10) and were relegated"; antig95: "Tryum FC were relegated in spite of winning their first three matches" | SUGESTÃO: vice de 1983 = Empire; 3º de 1984/85 = Tryum; rebaixados sem números: Empire (1983/84), Tryum (1985/86, 9º) e Tryum (1994/95); fonte: as páginas citadas; mexer em: coleta/atg-1/importar.py (VICES e uma tabela de linhas sem campanha para as edições só com o campeão)',
  f'{R}antigchamp.html ; {R}antig85.html ; {R}antig86.html ; {R}antig95.html', 'media')
a('D artilheiros', '2000/01; 2001/02; 2002/03; 2004/05; 2006/07; 2008/09; 2024/25', '7 artilheiros',
  'o pacote não tem nenhum artilheiro',
  'as duas fontes se conferem (D-75) em 7 temporadas: 2000/01 Conrad Whyte (Empire) 21; 2001/02 Conrad Whyte (Empire) 26; 2002/03 Rackley Thomas (SAP) 20; 2004/05 Peter Byers (SAP) 18; 2006/07 Ranjae Christian (Bassa) 15; 2008/09 Stefan Smith (Old Road) 17 ("Stephan" na RSSSF); 2024/25 Raheem Deterville (All Saints United) 19 ("Raheim" na RSSSF). Só a en: 2009/10, 2012/13, 2013/14, 2016/17, 2017/18, 2019/20, 2022/23, 2023/24, 2025/26 | SUGESTÃO: gravar os 7 no artilheiros.csv (grafia da en; a da RSSSF na observação); fonte: as páginas da RSSSF (linha "Topscorer") e a seção "Top goalscorers" da en; mexer em: coleta/atg-1/importar.py (TOPS e TOPS_FONTE)',
  f'{R}antig01.html ; {R}antig02.html ; {R}antig03.html ; {R}antig05.html ; {R}antig07.html ; {R}antig09.html ; {R}antig2025.html ; {EN}Antigua_and_Barbuda_Premier_Division#Top_goalscorers', 'media')
a('C fases', '2022/23; 2023/24; 2024/25', '—',
  'a fase regular e a fase final ("Final Stage", em grupos que levam a campanha da fase regular) estão juntas numa "Fase única", sem grupo; o recado diz que há duas fases. A classificação (a "Overall Final Table") está certa (D-74 A)',
  'antig2023, antig2024, antig2025: "Regular Stage | Final Stage"; a Final Stage tem os grupos A a D (2022/23, rodadas 16-18), A a C (2023/24, 15-18) e 1 e 2 (2024/25, 14-20) | SUGESTÃO: fase "Fase final" (liga, com os grupos) para os jogos depois da fase regular; a classificação continua a tabela geral; fonte: as páginas citadas; mexer em: coleta/atg-1/ler_rsssf.py (FASES: "Final Stage" -> "Fase final"; o cabeçalho "Regular Stage | Final Stage" e o "Group A" sob a Final Stage)',
  f'{R}antig2023.html ; {R}antig2024.html ; {R}antig2025.html', 'baixa')
a('C datas (intervalo)', '1997/98; 2001/02', '12 jogos',
  'jogos de cabeçalho com intervalo de datas ficam com o 1º dia: 5 jogos de "Round 11 [Nov 26-30]" em 26/11/1997 e 7 de "Round 18? [Jan 4-7]" em 04/01/2002 (Hoppers, Jennings e Old Road com 2 jogos no mesmo dia). Em 1997/98 os 12 jogos depois da "Round 12" (que a página não numera) ficam todos na rodada 12',
  'antig98 linha 10: "Round 11 [Nov 26-30]"; antig02 linha 160: "Round 18? [Jan 4-7]" | SUGESTÃO: data vazia com a observação "entre 26 e 30/11/1997" / "entre 4 e 7/1/2002" (ou a data só onde a página dá o dia); rodada vazia nos jogos sem rodada; fonte: as páginas citadas; mexer em: coleta/comum-concacaf/rsssf_concacaf.py (leitor de datas: intervalo "a-b") e coleta/atg-1/ler_rsssf.py (rodada)',
  f'{R}antig98.html ; {R}antig02.html', 'baixa')
a('B tabelas publicadas', '1997/98', '—',
  'a tabela publicada de 1997/98 está no grupo "Parham          Ppd English Harbour": a linha do jogo adiado foi lida como cabeçalho de grupo (e o jogo adiado some)',
  'antig98 linha 22: "Parham Ppd English Harbour" (jogo da rodada 12, adiado) | SUGESTÃO: grupo vazio na tabela publicada; o jogo como "não disputado" (n/p) ou fora; fonte: antig98; mexer em: coleta/atg-1/ler_rsssf.py (_GRUPO / tabelas_texto: não aceitar linha de jogo como grupo; ler "Ppd")',
  f'{R}antig98.html', 'baixa')
a('E nomes de época', '1962; 1989/90', 'Pan Am Jets; Parham FC',
  'o campeão de 1962 aparece como Pan Am Jets e o de 1989/90 como Parham FC; o clubes.csv não guarda os nomes da lista ("Arsenal", "J and J Construction") e rotula como "wikipedia" os nomes que vêm da lista da RSSSF (Atomic, Pan Am Jets, Liberta FC, Supa Stars)',
  'antigchamp: "1962 Arsenal [*1]" ("Arsenal renamed Pan Am Jets between 1962 and 1965"); "1989/90 J and J Construction (Parham)"; a en também dá "J&J Construction" em 1989-90 | SUGESTÃO: nomes de época rsssf:Arsenal:1962 e rsssf:J and J Construction:1989 (D-03 B), e o rótulo "rsssf" para a lista; fonte: antigchamp; mexer em: coleta/atg-1/importar.py, linha 387 (so_tabela[...] f"wikipedia:{r[\'clube\']}": usar o nome da lista e "rsssf")',
  f'{R}antigchamp.html ; {EN}Antigua_and_Barbuda_Premier_Division', 'baixa')
a('E clubes (cidade)', '1997/98; 2005/06; 2018/19 a 2025/26', 'Swamp; West Ham (Antígua); Aston Villa (Antígua)',
  'cidade vazia em clubes que as fontes localizam',
  'antig98: "9.Swamp (Old Road)"; antig05: "West Ham (Point)" e "West Ham (from Point) are promoted to top level after a 20-year ..."; Wikipédia en: F.C. Aston Villa "based in St. John\'s" | SUGESTÃO: Swamp = Old Road; West Ham (Antígua) = Point; Aston Villa = St. John\'s (ou junto do Villa Lions, ATG1-003); fonte: as páginas citadas; mexer em: coleta/atg-1/clubes_atg.py (CLUBES)',
  f'{R}antig98.html ; {R}antig05.html ; {EN}F.C._Aston_Villa_(Antigua_and_Barbuda)', 'baixa')
a('F textos da ficha e do relatório', '—', '—',
  'ficha (coleta/comum-concacaf/documentacao/atg-1.md): "No banco: ainda não; último commit do pacote: nenhum" (o banco já tem a carga; commit a73b43a4); "Edições com menos jogos que o esperado" lista edições com jogos a mais (2005/06 91 de 90 etc., como DOM1-015); "Pontos por vitória: 1961 a 1989/90: 2" e o relatório diz "3 por vitória (2 na tabela de 1974/75)"; "Fases e grupos ... só 1999/00", e 2022/23 a 2024/25 têm duas fases; 2019/20 "sem tabela para conferir", mas a página tem a "Table at abandonment" (a classificação, com fonte "calculada", é igual a ela)',
  'pacote data/coleta/atg-1/pacote/ e o banco local (pacote = banco) | SUGESTÃO: regerar a ficha depois da carga; "jogos a mais/menos"; pontos por vitória "desconhecido" nas edições só com o campeão; fonte da classificação de 2019/20 = "RSSSF (antig2020, Table at abandonment)"; mexer em: coleta/comum-concacaf/documentar.py e coleta/atg-1/importar.py (relatorio, edicoes)',
  f'{R}antig2020.html', 'baixa')
a('E escudos e bandeira', '—', '—',
  'a bandeira de Antígua e Barbuda não está em painel/bandeiras/ (falta ag.png) e o banco tem 0 escudos para os 48 clubes; 29 já estão em data/escudos/ (folha de contato conferida: todos parecem certos; o do Freemansville é o "Scorpions", nome atual)',
  'pedido do recado de fim de coleta (item 4) | SUGESTÃO: baixar a bandeira e carregar os escudos (baixar_escudos.py --ogol) na carga para o site; Celtics e Aston Villa ficam com o escudo do clube juntado se o ATG1-D1 e o ATG1-D2 forem A; fonte: https://www.ogol.com.br/ ; mexer em: painel/bandeiras/ e baixar_escudos.py',
  'revisao/ATG1/folha_escudos.py', 'baixa', quem='banco-painel')
a('B rebaixados (2000/01)', '2000/01', 'Police (Antígua); Lion Hill Spliff',
  'sem marca de rebaixado, pela nota da página',
  'antig01: "[*] after the season, the relegation of Police and Lion Hill was annulled; they remain at the 1st level"; mas a 1ª de 2001/02 (antig02) não tem os dois, e a antig02 diz "Promoted: Liberta and Lion Hill" (o Lion Hill subiu da 2ª em 2002) | SUGESTÃO: manter sem a marca e pôr a contradição na observação da edição (frase negada não marca, RC5-108); decisão ATG1-D4; fonte: antig01, antig02; mexer em: coleta/atg-1/explicacoes.py / importar.py (observação de 2000/01)',
  f'{R}antig01.html ; {R}antig02.html', 'baixa')
a('C placar (2014/15)', '2014/15', 'SAP x Urlings',
  'SAP 4-2 Urlings (20/12/2014), como a RSSSF, cuja tabela fecha com esse placar',
  'o ogol dá 3-2 e a tabela da Wikipédia en de 2014-15 também (SAP 31-18, Urlings 12-53; a RSSSF dá 32-18 e 12-54) | SUGESTÃO: procurar uma 3ª fonte (Antigua Observer de dezembro de 2014); sem ela, manter 4-2 com a divergência na observação; fonte: https://www.ogol.com.br/jogo/2014-12-20-sap-fc-urlings-golden-stars/4302029 ; ' + EN + '2014%E2%80%9315_Antigua_and_Barbuda_Premier_Division ; mexer em: coleta/atg-1/explicacoes.py (observação do jogo)',
  'https://www.ogol.com.br/jogo/2014-12-20-sap-fc-urlings-golden-stars/4302029', 'baixa')
# não é erro
a('A campeões e vices', 'todas', '—',
  '52 campeões (1961 a 2025/26) e 2019/20 sem campeão; vices de 2007/08 a 2025/26',
  'Wikipédia en (lista de campeões): 49 de 49 iguais (a en começa em 1969 e não tem 1961, 1962 e 1967, que só a RSSSF dá: antig61 e a lista); campeão e vice de 2007/08 a 2025/26 (18 edições com título) iguais ao 1º e ao 2º da soma dos jogos do ogol; 2019/20 sem campeão nem vice (D-31) e com a "Table at abandonment" (10 de 10 linhas iguais)',
  f'{EN}Antigua_and_Barbuda_Premier_Division ; data/cache/ogol-atg-1/ ; revisao/ATG1/ogol_tabelas.txt', 'baixa', sit='nao-e-erro')
a('C jogos (ogol, TNT)', '2007/08 a 2025/26', '—',
  '1.558 jogos casados com o ogol (mesmo par de clubes, ±1 dia)',
  '1.524 de 1.558 placares iguais. As 34 diferenças: 3 W.O./tribunal (o ogol dá o placar de campo), 19 em 2024/25 (a soma do ogol não fecha com nenhum dos 14 clubes; o TNT Sports, fonte nova, dá os 6 jogos da rodada 20 iguais ao pacote, e o Willikies 1-2 Green City contra o 2-1 do ogol), 7 em 2023/24 e 2 em 2022/23 (em todas a tabela da RSSSF fecha com o pacote), 2 Old Road x Parham (2012/13 e 2014/15; em 2014/15 a tabela da en fica com a RSSSF) e o SAP x Urlings (ATG1-020). Mandos: 70 trocados e 260 pares com o mesmo mando repetido; o ogol também repete (40 em 2007/08): "All games are played at the Antigua Recreation Ground" (Wikipédia en 2011-12), o mando é nominal. Datas: o ogol erra o dia nas temporadas antigas (2009/10 todas -1; 2018/19 todas no sábado) e não serve para conferir data; de 2019/20 em diante 478 de 620 iguais, 134 com +1 dia (jogo noturno) e 8 com -1',
  'revisao/ATG1/comparar_ogol.txt ; https://www.tntsports.co.uk/football/antigua-premier-league/2024-2025/calendar-result.shtml ; ' + EN + '2011%E2%80%9312_Antigua_and_Barbuda_Premier_Division', 'baixa', sit='nao-e-erro')
a('B classificação (Wikipédia en)', '2010/11; 2011/12; 2014/15 a 2019/20; 2025/26', '—',
  'classificações finais do pacote',
  '87 de 92 linhas iguais às tabelas das páginas de temporada da en; as 5 diferentes: 2 de 1 gol em 2011/12 (edição sem jogos), 2 do SAP x Urlings de 2014/15 (ATG1-020) e o Ottos Rangers 2025/26 sem os empates na en. De 2022/23 a 2024/25 a en não tem página',
  'revisao/ATG1/wiki_tabelas.txt', 'baixa', sit='nao-e-erro')
a('E clubes (identidades certas)', 'várias', '—',
  'Parham FC = J and J Construction; Pan Am Jets = Arsenal; Liberta FC (1984/85, 1986/87) separado do Liberta Black Hawks; Goldsmitty = Smitty; Jennings Grenades = Grenades, separado do Jennings United; Rolce Jets, La Valbonne Antejets e Benjies Freeman\'s Village separados',
  'Parham: lista da RSSSF ("includes J and J Construction") e en (J&J Construction ligado ao Parham FC); Arsenal: "Arsenal renamed Pan Am Jets" (troca de nome, D-29 a); Liberta: RSSSF [*7] e en "Liberta Sports Club ... founded in 1991", "first league championship" em 2018-19; Goldsmitty: antig2011 "Goldsmitty were renamed Smitty"; Grenades x Jennings United: os dois jogam no mesmo ano (2000/01 e 2008/09, em divisões diferentes; o "Grenades FC" do ogol em 2008/09 é o Jennings United da RSSSF, erro do ogol); os de 1974/75: nenhuma fonte liga (regra do Pas Hamedan: sem prova, separado)',
  f'{R}antigchamp.html ; {R}antig2011.html ; {R}antig01.html ; {R}antig09.html ; {EN}Liberta_F.C.', 'baixa', sit='nao-e-erro')
a('B código comum (CONCACAF)', 'todas', '—',
  'defeitos conhecidos da CONCACAF',
  'não herdados em caso concreto: rebaixados_do_ano() (RC5-107 a 110, 114): nenhum marcado joga a 1ª no ano seguinte, e as frases negadas de 2000/01 ("relegation ... annulled") e das repescagens ("all clubs remain at former level", 2009/10 a 2025/26) não marcaram; d02() (RC5-111, 113): não há fase "Desempate"; NIVEL_FASE (DOM1-002, CUB1-003): só 1999/00 tem fases, e a ordem pela D-02 está certa (Parham 4º com 16 abaixo do SAP 5º com 17 é a fase alcançada); "Finale" (GUY1-005) e mata-mata lido como liga (GUY1-006, PUR1-012): não aparecem. Herdados: marca de rebaixado só pela linha (CUB1-002 -> ATG1-001), nota de várias linhas (GUY1-003 -> ATG1-008), empates "drw" fora (ATG1-006), intervalo de datas (ATG1-013)',
  'revisao/ATG1/varredura.txt', 'baixa', sit='nao-e-erro')

w = csv.writer(open(sys.argv[1], 'w', encoding='utf-8', newline=''))
w.writerow('id,competicao,item,edicao,clube,o_que_esta_no_painel,o_que_a_fonte_diz,fonte,gravidade,quem_corrige,situacao'.split(','))
w.writerows(A)
for r in A:
    print(r[0], r[8], r[10], r[2])
