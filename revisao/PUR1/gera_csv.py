"""Revisão PUR1 (copiado do formato de revisao/GUY1/gera_csv.py em 16/12/2026): grava os achados da 1ª revisão da pur-1
(pacote do commit 2fd710ea) em <SCRATCH>/RC6/achados_PUR1.csv.
Uso (raiz): python -I revisao/PUR1/gera_csv.py <SCRATCH>"""
import csv, os, sys

S = sys.argv[1]
RS = 'https://www.rsssf.org/tablesp/'
WLIST = 'https://en.wikipedia.org/wiki/List_of_Puerto_Rican_football_champions'
WESL = 'https://es.wikipedia.org/wiki/Liga_de_f%C3%BAtbol_de_Puerto_Rico'
FB = 'https://futbolboricua.co/historia-clubes-pr/'
FBRSJ = 'https://futbolboricua.co/se-redescubre-el-edicto-real-del-real-san-juan/'
WEN2010 = 'https://en.wikipedia.org/wiki/2010_Puerto_Rico_Soccer_League_season'
WES2010 = 'https://es.wikipedia.org/wiki/Temporada_2010_de_la_PRSL'
WGUAY = 'https://en.wikipedia.org/wiki/Guayama_FC'
WBAY = 'https://en.wikipedia.org/wiki/Bayam%C3%B3n_FC'
WDB = 'https://en.wikipedia.org/wiki/Don_Bosco_FC_(Puerto_Rico)'
W2324 = 'https://en.wikipedia.org/wiki/2023%E2%80%9324_Liga_Puerto_Rico_season'
W2425 = 'https://en.wikipedia.org/wiki/2024%E2%80%9325_Liga_Puerto_Rico_Pro_season'
W2014 = 'https://en.wikipedia.org/wiki/2014_Liga_Nacional_de_F%C3%BAtbol_de_Puerto_Rico'
W2011 = 'https://en.wikipedia.org/wiki/2011_Puerto_Rico_Soccer_League_season'
W2016 = 'https://en.wikipedia.org/wiki/2016_Puerto_Rico_Soccer_League_season'
W2627 = 'https://en.wikipedia.org/wiki/2026%E2%80%9327_Liga_Puerto_Rico_Pro_season'
TMA = 'https://www.transfermarkt.com/liga-puerto-rico-apertura/gesamtspielplan/wettbewerb/PRA1/saison_id/'
TMC = 'https://www.transfermarkt.com/liga-puerto-rico-clausura/gesamtspielplan/wettbewerb/PRC1/saison_id/'
A = []


def a(item, edicao, clube, painel, fonte_diz, fonte, grav, quem='coleta-concacaf', sit='aberto'):
    A.append([item, edicao, clube, painel, fonte_diz, fonte, grav, quem, sit])


# 001
a('A edições', '2010', 'River Plate Ponce / Puerto Rico Islanders',
  'edição 2010 só com o campeão (River Plate Ponce), sem vice, sem jogos e sem classificação; observação: "a página p-rico2010 é da '
  'Supercopa DirecTV"',
  'A Wikipédia en e a es dizem que a temporada 2010 da Puerto Rico Soccer League FOI a Supercopa DirecTV 2010 ("The 2010 Puerto Rico '
  'Soccer League season (officially known as the SúperCopa DirecTV 2010 for sponsorship reasons)"; es: "la temporada 2010 de la PRSL '
  '(por razones de patrocinio conocida oficialmente como la Supercopa DirecTV 2010)"); a lista en dá 2010 River Plate 3-0 no agregado '
  'sobre o Puerto Rico Islanders. A p-rico2010 da RSSSF (já baixada pela coleta) tem os 31 jogos: grupos A e B (4 clubes, ida e volta, '
  '12 jogos cada, com as tabelas), semifinais de ida e volta, 3º lugar (Sevilla 4-1 Mayagüez) e a final River Plate 1-0 e 2-0 '
  'Islanders (09 e 12/12/2010) | SUGESTÃO: importar a p-rico2010 como a edição 2010 (fases Primeira fase com grupos A e B, Semifinal '
  'ida e volta, Disputa do 3º lugar, Final ida e volta), vice Puerto Rico Islanders (clube novo, PUR), se o Guilherme aprovar '
  '(PUR1-D1); fonte: ' + RS + 'p-rico2010.html ; ' + WEN2010 + ' ; mexer em: coleta/pur-1/edicoes.py (tirar o EDICOES.insert de '
  '2010 com _SO_CAMPEAO e pôr ("2010", 2010, 2010, "p-rico2010", r"Supercopa DirecTV", 10) em _PAGINAS) e coleta/pur-1/ler_rsssf.py '
  '(FASES: "Group Stage", "Knockout Stage", "Third Place Match" já existem; conferir os grupos "Grupo A"/"Grupo B")',
  RS + 'p-rico2010.html ; ' + WEN2010 + ' ; ' + WES2010 + ' ; ' + WLIST, 'media')

# 002
a('A edições', '1982; 1990 (e 1994)', 'Brujos de Guayama / Guayama Cruz Azul (e Rafael Santiago)',
  'sem edição de 1982 (a lista da RSSSF diz "1982 not known") e de 1990 (a lista da RSSSF pula de 1989 para 1991, sem linha)',
  'O futbolboricua.co (fonte que a própria lista da RSSSF cita, com fotos e recortes do El Nuevo Día/El Vocero) dá, na história do '
  'Guayama FC: "1982 – Brujos de Guayama" e "1990 – Guayama Cruz Azul". A lista da Wikipédia en dá 1982 "Guayama FC (3)" e 1990 '
  '"Cruz Azul (Guayama) (1)"; a es dá "1990-91 Cruz Azul (Guayama)". 1994: a en e a es dão um 2º campeão, "Rafael Santiago" (en 1994 '
  'junto com o Don Bosco; es "1993-94"), que o futbolboricua NÃO tem (lá 1994 = Don Bosco) | SUGESTÃO: edições 1982 (Brujos de Guayama) '
  'e 1990 (Guayama Cruz Azul) só com o campeão e a observação da fonte, se o Guilherme aprovar (PUR1-D2; muda o escopo A, que segue a '
  'lista da RSSSF); 1994 fica como está, com a nota de que a Wikipédia dá também o Rafael Santiago; fonte: ' + FB + ' ; ' + WLIST + ' ; '
  'mexer em: coleta/pur-1/edicoes.py (_ANOS e o campeão de cada ano; hoje o campeão vem da lista em ler_rsssf.campeoes) e '
  'coleta/pur-1/explicacoes.py (EXPLICACOES de 1982, 1990 e 1994)',
  FB + ' ; ' + WLIST + ' ; ' + WESL + ' ; ' + RS + 'p-ricochamp.html', 'media')

# 003
a('E clubes', '1915; 1920 | 1922; 1926; 1936', 'San Juan FC (1915–1920) / Real San Juan FC',
  'dois cadastros: "San Juan FC (1915–1920)" (campeão de 1915 e 1920) e "Real San Juan FC" (campeão de 1922, 1926 e 1936)',
  'É o mesmo clube com o título de "Real": o futbolboricua publicou o edito do Palácio Real de Madrid de 20/01/1921 que concede o título '
  'Real à "Sociedad Deportiva San Juan Foot-Ball Club" ("El San Juan FC, previo a la otorgación del título Real, fue uno de los '
  'principales clubes ... de 1910-1919"); a história dos clubes do mesmo site lista "1915 – San Juan FC, 1920 – San Juan FC, 1922 – '
  'Real San Juan FC, 1926, 1936" num clube só. Pela D-29 a (3), troca só de nome na mesma cidade = mesmo clube | SUGESTÃO: um cadastro '
  '"Real San Juan FC" com "San Juan FC" como nome de época até 1920 (D-03), 5 títulos, se o Guilherme confirmar (PUR1-D3); fonte: '
  + FBRSJ + ' ; ' + FB + ' ; mexer em: coleta/pur-1/clubes_pur.py (REGRAS de "san juan fc" 1910-1920 -> "Real San Juan FC"; CLUBES)',
  FBRSJ + ' ; ' + FB, 'media')

# 004
a('E clubes', '1964; 1976; 1977; 1983; 1985; 1987 (e 1971; 1974; 1991)', 'Interguayamés FC / Atlético Guayamés / Brujos de Guayama / Guayama FC',
  'quatro cadastros de Guayama: Interguayamés FC (1964), Atlético Guayamés (1976, 1977), Brujos de Guayama (1983, 1985, 1987) e Guayama '
  'FC (1971, 1974, 1991 e 2012 em diante)',
  'O futbolboricua põe todos esses títulos na história do Guayama FC ("Guayama FC: 1964 – Interguayamés FC, 1971 – Guayama FC, 1974 – '
  'Guayama FC, 1976 – Atlético Guayamés*, 1977 – Atlético Guayamés, 1982 – Brujos de Guayama, 1983, 1985, 1987 – Brujos de Guayama, '
  '1990 – Guayama Cruz Azul, 1991 – Guayama"; "*a fonte principal chama o clube de 1976 de Brujos de Guayama"); a Wikipédia en do '
  'Guayama FC (fundado em 18/10/1959, apelido "Los Brujos") diz o mesmo: "won their first league title in the 1963/64 season under the '
  'name of Interguayames FC ... 1971, 1974, 1976, 1977, ... 1982, 1983, 1985, 1987, and 1991". (A en erra 1981, que é da Academia '
  'Quintana em todas as fontes.) Pela D-29 a (3), troca de nome na mesma cidade = mesmo clube | SUGESTÃO: um cadastro "Guayama FC" '
  'com os nomes de época (D-03) Interguayamés FC (1964), Atlético Guayamés (1976-1977) e Brujos de Guayama (1983-1987), 9 títulos (11 '
  'com o PUR1-002), se o Guilherme confirmar (PUR1-D4); fonte: ' + FB + ' ; ' + WGUAY + ' ; mexer em: coleta/pur-1/clubes_pur.py '
  '(REGRAS: "interguayames", "atletico guayames", "brujos de guayama" -> "Guayama FC"; CLUBES)',
  FB + ' ; ' + WGUAY, 'media')

# 005
a('E clubes', '2005 | 2009 em diante', 'Vaqueros de Bayamón / Bayamón FC',
  'dois cadastros: "Vaqueros de Bayamón" (Campeonato Nacional 2005) e "Bayamón FC" (2009 em diante); a regra de clubes_pur.py diz '
  '"clubes diferentes: Vaqueros de Bayamón (2005) ... Bayamón FC (2009)", sem prova',
  'A Wikipédia en do Bayamón FC: "Bayamón FC was formed on May 15, 1999. They began to play in the Liga Mayor de Fútbol Nacional ... '
  'champions in the years 2000 and 2002 ... The team was inactive from 2006 to 2008"; os campeões da Liga Mayor de 2000 e 2002 são os '
  '"Vaqueros (Bayamón)" na lista da RSSSF; o futbolboricua lista no Bayamón FC "2000 (Liga Mayor) Vaqueros Bayamón, 2002 – Liga Mayor, '
  '2009 – PRSL, 2012 – Liga Nacional ... 2021 – Liga Puerto Rico"; e a Federação chama o Bayamón FC de "los Vaqueros del Bayamón FC" '
  '(2019, citado na en). Mesmo clube, mesma cidade, nome de época | SUGESTÃO: juntar "Vaqueros de Bayamón" ao "Bayamón FC" (nome de '
  'época "Vaqueros de Bayamón" em 2005), se o Guilherme confirmar (PUR1-D5); o Bayamón-Lincoln (até 2002, TNS, paralelo aos Vaqueros '
  'da Liga Mayor) segue à parte; fonte: ' + WBAY + ' ; ' + FB + ' ; mexer em: coleta/pur-1/clubes_pur.py (REGRAS de "vaqueros")',
  WBAY + ' ; ' + FB + ' ; ' + RS + 'p-ricochamp.html', 'media')

# 006
a('E clubes', '2023 Apertura', 'Guaynabo FC / Guaynabo Gol',
  'o "Guaynabo" do Apertura 2023 (7º, 1-0-6, 5-40; 7 jogos) está no cadastro "Guaynabo FC" (o de 2024 Clausura e 2026)',
  'A Wikipédia en da temporada 2023-24 lista no Apertura 2023 o "Guaynabo Gol SC" (Guaynabo; na tabela "name_GFC=Guaynabo Gol SC"; '
  '"Apertura Changes: Joining ... Guaynabo Gol SC") e só no Clausura 2024 o "Guaynabo FC" (outro artigo); o ogol (cache da coleta, '
  'data/cache/ogol-pur-1/179502.json) dá os 7 jogos ao "Guaynabo Gol" (id 239667), todos com o placar do pacote (ex.: 02/09/2023 '
  'Metropolitan FA 9-0 Guaynabo Gol). Só a tabela da RSSSF escreve "Guaynabo FC" | SUGESTÃO: os 7 jogos e a linha do Apertura 2023 '
  'no "Guaynabo Gol" (que já tem 2018/19, 2021 e 2022), se o Guilherme confirmar (PUR1-D6); fonte: ' + W2324 + ' ; '
  'https://www.ogol.com.br/jogo/2023-09-02-metropolitan-fa-guaynabo-gol/9745577 ; mexer em: coleta/pur-1/clubes_pur.py (REGRAS: '
  '"guaynabo" em 2023 Apertura -> "Guaynabo Gol"; hoje cai no "Guaynabo FC")',
  W2324 + ' ; https://www.ogol.com.br/jogo/2023-09-02-metropolitan-fa-guaynabo-gol/9745577 ; ' + RS + 'p-rico2023a.html', 'media')

# 007
a('A vice', '1998/99', 'Academia Quintana',
  'sem vice (vice vazio; classificação só com o campeão Nacional de Carolina); pontos por vitória = 2',
  'A p-rico99 traz "Top of Final Table: 1.Nacional (Carolina) 36 Champions, 2.Academia Quintana (Hato Rey) 33" e o "Remainder of '
  'Table after 13 rounds" (3º a 9º só com os pontos). Com 9 clubes em turno e returno são 16 jogos por clube: 36 pontos só cabem com 3 '
  'por vitória (com 2, o máximo seria 32; o Sporting tem 25 em 13 rodadas) | SUGESTÃO: vice Academia Quintana (2º da tabela final); '
  'pontos_vitoria 3 em 1998/99 (2 só em 1999/00, como a tabela de 1999/00 mostra); a classificação pode levar o 1º e o 2º com os '
  'pontos da tabela final e, se o Guilherme quiser, os outros 7 pela tabela de 13 rodadas como "classificação parcial" (D-38); fonte: '
  + RS + 'p-rico99.html (linhas 65-78 do texto) ; mexer em: coleta/pur-1/ler_rsssf.py (VICES_PAGINA["1998/99"]) e '
  'coleta/pur-1/edicoes.py (Edicao.pontos_vitoria: 3 se ano_inicio == 1998)',
  RS + 'p-rico99.html', 'media')

# 008
a('B classificação', '2016', '(14 clubes)',
  'classificação só com 2 linhas (Metropolitan FA campeão, Bayamón FC vice, sem números); num_clubes 14; as tabelas do Apertura (14 '
  'clubes) e do Clausura (11) estão só em tabelas_publicadas; 5 clubes (Atlético Fajardo, Ballista FC, CD Barbosa, Leal Arecibo FC, '
  'Yabuco Isabela FC) ficam no clubes.csv sem nenhuma linha de jogo ou de classificação',
  'A p-rico2016 tem as duas tabelas completas ("Reported Final Table" do Apertura e "Final Table" do Clausura) e a final; o recado da '
  'coleta diz "2016 com o Apertura e o Clausura como fases e a final", mas o fases.csv só tem a Final. A Wikipédia en (2016 PRSL) tem as '
  'mesmas tabelas (no Clausura difere em 2 linhas: Mayagüez 5-0-5 24-27 e Ballista 0-1-8 8-37; a RSSSF dá 6-0-4 30-30 e 0-1-9 8-40) | '
  'SUGESTÃO: classificação com os 14, pela D-02/D-74: campeão e vice no topo e os outros pela soma das duas tabelas publicadas (pontos, '
  'saldo, gols), com fonte "tabelas publicadas do Apertura e do Clausura" e a nota de que a do Apertura não fecha ("one more win than '
  'loss"); fonte: ' + RS + 'p-rico2016.html ; ' + W2016 + ' ; mexer em: coleta/pur-1/importar.py (classificacao(): a edição com '
  'torneios=True e sem jogos de liga hoje fica só com campeão e vice)',
  RS + 'p-rico2016.html ; ' + W2016, 'media')

# 009
a('B classificação', '2000/01 (e 1999/00)', '(9 clubes)',
  '2000/01: gols pró e contra da classificação, linha a linha, IGUAIS aos de 1999/00 (55-8, 31-19, 30-21, 21-24, 20-30, 25-26, 28-25, '
  '28-25, 21-30), só V-E-D e pontos mudam',
  'É a tabela da RSSSF, que avisa "NB: goal differences obviously incorrect for bottom 3 clubs" (p-rico01); a coluna de gols de 2000/01 '
  'repete a de 1999/00 posição a posição (p-rico00), sinal de cópia na página. A de 1999/00 também não fecha (gols pró 276 x contra '
  '286; "NB: 18 more losses than wins, overall GD -10") | SUGESTÃO: 2000/01 com gols pró e contra vazios na classificação e a nota '
  '"a página da RSSSF repete os gols de 1999/00 e avisa que estão errados"; 1999/00 fica com a nota da página; fonte: ' + RS +
  'p-rico01.html ; ' + RS + 'p-rico00.html ; mexer em: coleta/pur-1/explicacoes.py (EXPLICACOES de 2000/01 e 1999/00) e '
  'coleta/pur-1/importar.py (classificação pela tabela publicada: deixar gp/gc vazios em 2000/01)',
  RS + 'p-rico01.html ; ' + RS + 'p-rico00.html', 'media')

# 010
a('C jogos', '2005', '(Grupo 1 e Grupo 2)',
  'Campeonato Nacional 2005: os 15 jogos da 1ª fase sem grupo (grupo vazio nos jogos e nas tabelas publicadas: os 8 clubes numa '
  'tabela só); os 4 jogos das "Rounds 1-2" do Grupo 2 (Gigantes 3-1 Atléticos, Fraigcomar 5-0 Vaqueros, Atléticos 5-1 Vaqueros, '
  'Fraigcomar bt Gigantes) com rodada 4; a rodada 1 do Grupo 1 com a data 23/10/2005, que a página marca "[Oct 23; inferred]"',
  'A p-rico05 (National League Championship 2005) separa "Grupo 1" (Quintana, Huracanes, Magic, Mayagüez) e "Grupo 2" (Fraigcomar, '
  'Gigantes, Atléticos de Levittown, Vaqueros), cada um com a sua tabela, e escreve "Rounds 1-2 [inferred]" (sem rodada nem data) e '
  '"Round 1 [Oct 23; inferred]" | SUGESTÃO: grupo "Grupo 1"/"Grupo 2" nos 15 jogos e nas 8 linhas de tabelas_publicadas; rodada vazia '
  '(ou "1-2") nos 4 jogos do Grupo 2; data da rodada 1 do Grupo 1 vazia, como a coleta fez com o Grupo 2 ("data inferida" não é data); '
  'fonte: ' + RS + 'p-rico05.html (linhas 175-230) ; mexer em: coleta/pur-1/ler_rsssf.py (_GRUPO/COM_GRUPO e o tabelas_texto: o '
  '"Grupo 1" não virou grupo) e coleta/pur-1/explicacoes.py (CONSERTA_TEXTO: "Round 1 [Oct 23; inferred]" -> "[date unknown]")',
  RS + 'p-rico05.html', 'media')

# 011
a('C jogos', '2025 Apertura', 'DS Edusoccer x San Juan FC',
  '10/08/2025 DS Edusoccer 2-2 San Juan FC e 04/10/2025 San Juan FC 2-3 DS Edusoccer (o mando como na RSSSF)',
  'O transfermarkt (fonte nova, PRA1 2025) dá os dois mandos ao contrário (10/08 San Juan FC x DS Edusoccer; 04/10 DS Edusoccer x San '
  'Juan FC); o ogol também dá o de 04/10 ao Edusoccer (https://www.ogol.com.br/jogo/2025-10-04-edusoccer-san-juan-fc/11550926). Placar '
  'igual nas três fontes. Mais um só no transfermarkt: 13/09/2025 Guayama FC 0-2 DS Edusoccer (tm: Edusoccer em casa) | SUGESTÃO: '
  'trocar o mando dos dois jogos Edusoccer x San Juan FC (duas fontes no de 04/10); o de 13/09 fica (uma fonte só); lista em '
  'revisao/PUR1/comparar_tm.txt; fonte: ' + TMA + '2025 ; mexer em: coleta/pur-1/explicacoes.py (CONSERTA_TEXTO da p-rico2026, '
  'linhas dos dois jogos)',
  TMA + '2025 ; https://www.ogol.com.br/jogo/2025-10-04-edusoccer-san-juan-fc/11550926 ; ' + RS + 'p-rico2026.html', 'media')

# 012
a('B fases', '2011; 2023 Clausura', '(fases)',
  '2011: "Match Against Fourth Place" (River Plate 4-1 Mayagüez) e "Match Against Third Place" (Leones 2-1 River Plate) na "Primeira '
  'fase" (liga); 2023 Clausura: o "Round 1" dos playoffs (Puerto Rico Sol 5-1 Caguas Sporting, Don Bosco 3-2 Mayagüez, 20/05/2023) '
  'na fase "Fase final" do tipo liga',
  'Nas duas páginas são jogos de mata-mata: 2011 "Knockout Stage" (playoff de Page: 3º x 4º, vencedor x 2º, final com o 1º); 2023 '
  '"Playoff Stage: Round 1" (3º x 6º e 4º x 5º; os vencedores vão à semifinal com o 1º e o 2º). Mesmo tipo de defeito do GUY1-006 '
  '(mata-mata como liga); a ordem da classificação não muda | SUGESTÃO: fase "Repescagem" (mata_mata, jogo_unico) nos dois jogos de '
  '2011 (ou "Quartas de final" e "Semifinal") e "Quartas de final" (mata_mata, jogo_unico) nos dois de 2023 Clausura; fonte: ' + RS +
  'p-rico2011.html ; ' + RS + 'p-rico2023.html (linhas 166-177) ; mexer em: coleta/pur-1/ler_rsssf.py (FASES: "Match Against (Third|'
  'Fourth) Place"; o "Round 1" depois de "Playoff Stage" vira "Fase final", que eh_mata() não trata como mata-mata)',
  RS + 'p-rico2011.html ; ' + RS + 'p-rico2023.html', 'baixa')

# 013
a('F textos', '(relatório e ficha)', '',
  'docs/coleta/pur-1.md diz no topo "Pontos: 3 por vitória" (a ficha e o edicoes.csv dizem 2 até 1999/00); a ficha (seção 3) diz '
  '"Edições com menos jogos que o esperado: 2013 (79 de 78)", que é jogo a mais (o Leones de Maunabo x Guayama não jogado de '
  '06/09/2013 conta como jogo)',
  'Mesmo defeito do DOM1-015 e do GUY1-013 no documentar.py; o "3 por vitória" é texto fixo do relatorio() | SUGESTÃO: no relatório, '
  '"Pontos: 2 por vitória até 1999/00 (e 1998/99 com 3, PUR1-007), 3 depois"; na ficha, separar "menos" de "mais" jogos; fonte: '
  'data/coleta/pur-1/pacote/edicoes.csv ; mexer em: coleta/pur-1/importar.py (relatorio(), linha "**Pontos:** 3 por vitória.") e '
  'coleta/comum-concacaf/documentar.py (lista "incompletas")',
  'docs/coleta/pur-1.md ; coleta/comum-concacaf/documentacao/pur-1.md', 'baixa')

# 014
a('A edições', '2024; 2025', '',
  'edições "2024" (set-dez/2024, 10 clubes, final Quintana 2-1 Metropolitan) e "2025" (fev-jun/2025, só a liga) com nome_oficial '
  '"Campeonato de Porto Rico 2024" e "Campeonato de Porto Rico 2025", sem Apertura/Clausura, entre "2024 Clausura" e "2025 Apertura"',
  'São o Apertura 2024 e o Clausura 2025 da temporada 2024-25: Wikipédia en (lista e temporada 2024-25: "2024 Apertura ... Academia '
  'Quintana", "2025 Clausura ... Metropolitan FA", "No playoff tournament was played, Metropolitan FA was named champions of the Clausura '
  'season"), futbolboricua ("Apertura 2024 LPR", "Clausura 2025") e transfermarkt (PRA1 24/25 e PRC1 24/25). A lista da RSSSF escreve '
  'só "2024" e "2025" | SUGESTÃO: temporada e nome_oficial "2024 Apertura" e "2025 Clausura", como as vizinhas; fonte: ' + W2425 + ' ; '
  + FB + ' ; mexer em: coleta/pur-1/edicoes.py (_PAGINAS: "2024" -> "2024 Apertura", "2025" -> "2025 Clausura")',
  W2425 + ' ; ' + FB + ' ; ' + TMA + '2024 ; ' + TMC + '2024', 'baixa')

# 015
a('E clubes', '1959', 'Millionarios FC',
  'nome "Millionarios FC" (campeão de 1959)',
  'A grafia "Millionarios" é só da lista da RSSSF (e da Wikipédia en, que a copia); a tabela da própria RSSSF (p-rico58: "Millonarios '
  'FC") e o futbolboricua ("Millonarios FC 1959", foto de 1957) escrevem Millonarios. O clubes_pur.py já junta as duas grafias | '
  'SUGESTÃO: nome de exibição "Millonarios FC"; fonte: ' + FB + ' ; ' + RS + 'p-rico58.html ; mexer em: coleta/pur-1/clubes_pur.py '
  '(CLUBES/REGRAS de "millonarios")',
  FB + ' ; ' + RS + 'p-rico58.html', 'baixa')

# 016
a('E clubes', '(cadastro)', 'Don Bosco (Porto Rico)',
  'cidade "Bayamón"',
  'A Wikipédia en: "based in the Cantera community of San Juan", estádio Parque de Fútbol San Juan Bosco (San Juan); a RSSSF 2007 escreve '
  '"Don Bosco (San Juan)" | SUGESTÃO: cidade e região San Juan; fonte: ' + WDB + ' ; ' + RS + 'p-rico07.html ; mexer em: '
  'coleta/pur-1/clubes_pur.py (CLUBES["Don Bosco (Porto Rico)"]: _N("Bayamón") -> SJ)',
  WDB + ' ; ' + RS + 'p-rico07.html', 'baixa')

# 017
a('E clubes', '2001/02', 'Leones de Maunabo',
  'o "Maunabo" do Torneo Nacional 2001/02 ("Club de Fútbol (Maunabo)", 4º) está no cadastro "Leones de Maunabo"',
  'A tabela da p-rico02 dá "Club de Fútbol (Maunabo)"; os Leones (Maunabo) são da Liga Mayor dissidente (campeões de 1997; tabela de '
  '1998 em p-rico98) e voltam em 2005 (grupo 3) e 2013. Nenhuma fonte liga o CF Maunabo da liga oficial aos Leones da dissidente; pela '
  'regra do Pas Hamedan (sem prova de continuidade, separado) | SUGESTÃO: cadastro próprio "CF Maunabo" em 2001/02, se o Guilherme '
  'concordar (PUR1-D7); fonte: ' + RS + 'p-rico02.html ; ' + RS + 'p-rico98.html ; mexer em: coleta/pur-1/clubes_pur.py (REGRAS de '
  '"maunabo" 2001-2002)',
  RS + 'p-rico02.html ; ' + RS + 'p-rico98.html', 'baixa')

# 018
a('C jogos', '2026 Apertura', 'Caguas Sporting FC x Academia Quintana',
  '28/10/2026 Caguas Sporting FC 5-0 Academia Quintana, decidido fora de campo ("awarded 5-0, originally 2-3")',
  'O transfermarkt (PRA1 26/27) dá 3-0; a Wikipédia en (2026-27) dá o placar de campo 2-3. A tabela da RSSSF conta o 5-0 (Caguas 35-17) '
  '| SUGESTÃO: manter o 5-0 da página (a tabela fecha com ele) e pôr na observação que o transfermarkt dá 3-0; conferir quando a FPF '
  'publicar; fonte: ' + TMA + '2026 ; ' + W2627 + ' ; mexer em: coleta/pur-1/explicacoes.py (EXPLICACOES de "2026 Apertura")',
  TMA + '2026 ; ' + W2627 + ' ; ' + RS + 'p-rico2026b.html', 'baixa')

# 019
a('E clubes', '2014', 'Leones FC (Ponce)',
  'o "FC Leones" de 2014 (7º) no Leones FC (Ponce)',
  'A RSSSF dá "FC Leones (Ponce)" na tabela; a Wikipédia en (2014 Liga Nacional) liga o mesmo time ao "Maunabo Leones" (Leones de '
  'Maunabo), com os mesmos números (4-3-4, 23-18). Sem 3ª fonte | SUGESTÃO: manter (a RSSSF dá a cidade) e pôr a dúvida na observação de '
  '2014; fonte: ' + RS + 'p-rico2014.html ; ' + W2014 + ' ; mexer em: coleta/pur-1/explicacoes.py (EXPLICACOES de 2014)',
  RS + 'p-rico2014.html ; ' + W2014, 'baixa')

# 020
a('A títulos', '88 edições', '',
  'campeões das 88 edições e vices de 1999/00 em diante',
  'Campeões 88 de 88 iguais à lista da Wikipédia en (TNS 1911-2001/02, Campeonato Nacional 2005-2007, PRSL/Liga Nacional 2008-2016, '
  'Liga Puerto Rico 2018/19 ao Clausura 2026) e, até onde lista, ao futbolboricua; o Apertura 2026 (Quintana 3-1 Metropolitan) igual à '
  'en 2026-27. Vices: 23 de 23 iguais à en (2005-2009, 2011-2016, 12 da Liga Puerto Rico); 1999/00, 2000/01 e 2001/02 são o 2º da tabela '
  '(só a RSSSF). A LMFN de 2006 e 2007 como Campeonato Nacional está certa: lista da RSSSF, en e es dão Fraigcomar 4-1 Quintana e 2-1 '
  'Atléticos; a RSSSF marca a Liga Premier desses anos como "2nd level" (o futbolboricua chama os títulos do Fraigcomar de "Liga '
  'Premier", mas lista o River Plate de 2007 à parte). 2019/20 abandonado (Covid) fica fora, como o escopo por título | SUGESTÃO: '
  'nada; fonte: ' + WLIST + ' ; ' + FB,
  WLIST + ' ; ' + FB + ' ; ' + RS + 'p-ricochamp.html', 'baixa', sit='nao-e-erro')

# 021
a('E clubes', '(identidades da opção A)', 'Roosevelt FC; Guayama FC; Don Bosco; Fraigcomar; Leones; Nacional de Carolina; Academia Quintana',
  'Roosevelt FC (1967-1973) = Roosevelt (1998/99-2001/02); Guayama FC (1971, 1974, 1991) = Guayama FC (2012+); Don Bosco (1963-1994) = '
  'Don Bosco (2018/19+); Atléticos Fraigcomar (1998/99) = Fraigcomar; dois Leones; Nacional de Carolina à parte dos Gigantes',
  'Julgadas pela D-29 a: o futbolboricua põe num clube só o Roosevelt FC (1967, 1968, 1972, 1973 e a Liga de Fútbol del Norte 2024), o '
  'Guayama FC (1971, 1974, 1991; a en: fundado em 1959) e o Don Bosco FC (1963 Apertura, 1969, 1970, 1994 e 2023; a en: "founded in San '
  'Juan in 1952 ... most recent title ... 1994", na Liga Puerto Rico 2018-19); a RSSSF dá "Club Fraigcomar (Rio Piedras)" em 1999/2000 e '
  '"Fraigcomar (Río Piedras)" em 2005; Leones de Maunabo e Leones de Ponce FC separados no futbolboricua; o Nacional de Carolina (TNS) e '
  'os Gigantes (Liga Mayor) jogaram em paralelo de 1998 a 2001 (p-rico00), separados está certo; Real Quintana (Liga Mayor 2005, fora) = '
  'Academia Quintana (en, es, futbolboricua). Homônimos com o país certos | SUGESTÃO: nada; fonte: ' + FB + ' ; ' + WDB + ' ; ' + WGUAY,
  FB + ' ; ' + WDB + ' ; ' + WGUAY + ' ; ' + RS + 'p-rico00.html', 'baixa', sit='nao-e-erro')

# 022
a('B código comum', '(todas)', '',
  'pur-1 com o código comum da CONCACAF (rebaixados_do_ano, d02, NIVEL_FASE, rsssf_concacaf.py, eh_mata)',
  'Os defeitos abertos não aparecem em casos concretos: rebaixados_do_ano() (RC5-107 a 110, 114): 0 rebaixados e nenhuma frase de queda '
  'nos trechos da liga (os "Relegated" das páginas são da Liga Mayor, fora); d02() (RC5-111, 113): nenhuma fase "Desempate"; NIVEL_FASE '
  '(DOM1-002): Apertura e Clausura são edições, não fases; nota de várias linhas (GUY1-003): nenhuma nos trechos da liga (as de p-rico02, '
  'p-rico06 e p-rico07 são da Liga Mayor e da Liga Premier); "Finale" (GUY1-005): não há. O parecido que aparece é o mata-mata lido como '
  'liga (PUR1-012). Consertos da coleta conferidos: 2001/02 "Sporting 5-1 Quintana" -> 1-5 (a tabela dá o Quintana sem derrota, 13-1-0, '
  '75-12); W.O. de 2013, 2014, 2015, 2018/19 e 2025 Apertura com a nota da página (o 3-0 dado ao Taurinos em 2025 também no '
  'transfermarkt); 2005 rodadas sem data | SUGESTÃO: nada além do PUR1-012; fonte: ' + RS + 'p-rico02.html',
  RS + 'p-rico02.html ; ' + RS + 'p-rico2013.html ; ' + RS + 'p-rico2014.html', 'baixa', sit='nao-e-erro')

# 023
a('C jogos', '2013; 2018/19; 2022 Apertura a 2026 Apertura', '',
  'placares e datas',
  'Transfermarkt (fonte nova; PRA1 e PRC1 de 24/25 a 26/27): 407 jogos casados, 405 placares iguais (2024-10-06 Metropolitan 4-1 '
  'Fraigcomar, tm 4-0, mas o ogol e a tabela ficam com o pacote; o 5-0 dado de 2026, PUR1-018); datas iguais ou +1 dia (fuso). Ogol '
  '(cache da coleta, 2022 Apertura, 2023 Apertura, 2024, 2025 Apertura): 189 casados, 186 iguais (Fraigcomar x Caguas 2024 invertido no '
  'ogol; San Juan 1-6 PR Surf fecha com a tabela; o 3-0 dado ao Taurinos); os 7 jogos do Guaynabo são o PUR1-006. Wikipédia en '
  '(football boxes): 104 casados, 103 iguais (o outro é o placar de campo do 5-0 dado), mais 6 de 2013 com placar igual e data só da '
  'rodada | SUGESTÃO: nada; saídas em revisao/PUR1/comparar_tm.txt, comparar_ogol (rodar) e wiki_jogos.txt; fonte: ' + TMA + '2025',
  TMA + '2024 ; ' + TMA + '2025 ; ' + TMA + '2026 ; ' + TMC + '2024 ; ' + TMC + '2025', 'baixa', sit='nao-e-erro')

# 024
a('B classificação', '2011; 2013; 2014; 2015; 2016; 2022 Apertura a 2024 Clausura', '',
  'tabelas publicadas (as da RSSSF) da pur-1',
  'Wikipédia en (Sports table das temporadas): 86 linhas, 76 iguais. As 10 diferentes: 2011 River Plate, PR United e Huracán (a en '
  'conta os 2 jogos do Huracán que a RSSSF diz "declared void"; o pacote segue a RSSSF, certo); 2014 PR United 23 gols pró na en x 20 '
  'na RSSSF (a en bate com os jogos; já explicado pela coleta); 2016 Clausura Mayagüez e Ballista (no PUR1-008) | SUGESTÃO: nada; saída '
  'em revisao/PUR1/wiki_tabelas.txt; fonte: ' + W2011 + ' ; ' + W2014,
  W2011 + ' ; ' + W2014 + ' ; ' + W2016 + ' ; ' + W2324, 'baixa', sit='nao-e-erro')

# 025
a('D artilheiros', '(todas)', '',
  'artilheiros.csv vazio',
  'Nenhuma temporada tem duas fontes que se conferem (D-75): 2001/02 Wilfredo Rivera (Quintana) 21 só na RSSSF (p-rico02); 2018/19 '
  'Josep Becerra (Bayamón) 32 só na Wikipédia en (cita a ligapuertorico.com, cujo arquivo no web.archive é da 2019/20); 2024 Apertura e '
  '2025 Apertura só o "Top Scorer" da en, sem gols. Autores de gols só onde a RSSSF dá (223; 2007, 2008, 2009, 2014, 2022) | SUGESTÃO: '
  'nada; fonte: ' + RS + 'p-rico02.html ; https://en.wikipedia.org/wiki/2018%E2%80%9319_Liga_Puerto_Rico_season',
  RS + 'p-rico02.html ; https://en.wikipedia.org/wiki/2018%E2%80%9319_Liga_Puerto_Rico_season', 'baixa', sit='nao-e-erro')

os.makedirs(os.path.join(S, 'RC6'), exist_ok=True)
with open(os.path.join(S, 'RC6', 'achados_PUR1.csv'), 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f)
    w.writerow(['id', 'competicao', 'item', 'edicao', 'clube', 'o_que_esta_no_painel', 'o_que_a_fonte_diz', 'fonte', 'gravidade',
                'quem_corrige', 'situacao'])
    for i, r in enumerate(A, 1):
        w.writerow([f'PUR1-{i:03d}', 'pur-1'] + r)
from collections import Counter
print(len(A), Counter((r[6], r[8]) for r in A))
