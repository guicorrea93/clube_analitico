# Fontes avaliadas — grupo EUC (gdr-1, tch-1, cze-1, pol-1), 03/12/2026

### 90minut.pl (Polônia)
- endereço: http://www.90minut.pl/strona.php?id=archiwum_sezony (índice) -> http://www.90minut.pl/archsezon.php?id_sezon=N -> liga/0/ligaNNN.html ou liga/1/ligaNNNNN.html (ex.: 1975/76 = liga/0/liga598.html; 1928 = liga/1/liga11134.html)
- cobre: liga polonesa desde 1927 (1929 e 1949 não aparecem no índice): placar, dia e mês, hora, público, parte dos autores dos gols, tabela; também 2ª divisão, Copa, ligas regionais
- como baixar: em lote (uma página por temporada); HTML ISO-8859-2; leitor em revisao/EUC/pol90.py
- amostra: placares 2.435 de 2.444 em 11 temporadas (1928, 1935, 1948, 1955, 1966/67, 1975/76, 1985/86, 1994/95, 2006/07, 2015/16, 2022/23); nas 9 diferenças a RSSSF e as tabelas ficam com o banco (90minut troca o mando em 1928 e 1948, e um placar em 1985/86). Datas: iguais ao banco de 2006/07 em diante; antes, domingo no 90minut x sábado no banco (POL1-003)
- serve a: coleta-europa; buscar: datas/hora/público de 1927 a 1962 (hoje "limite de fonte"), autores dos gols, conferir datas do ogol 1962/63-2005/06; base para a pol-2 (fase 3)

### transfermarkt — gesamtspielplan (DDR-Oberliga e Tchéquia)
- endereço: https://www.transfermarkt.com/ddr-oberliga/gesamtspielplan/wettbewerb/DDR/saison_id/1975 ; https://www.transfermarkt.com/chance-liga/gesamtspielplan/wettbewerb/TS1/saison_id/1995
- cobre: rodada, data, placar de todos os jogos (DDR 1949/50 a 1989/90; Tchéquia desde 1993/94); a ficha de cada jogo tem autores e às vezes público. Não tem a Polônia antiga (PL1 só recente) nem a Tchecoslováquia
- como baixar: em lote (uma página por temporada); leitor em revisao/EUC/tm.py
- amostra: DDR 1.364 placares em 7 temporadas (1949/50, 1952/53, 1958, 1967/68, 1975/76, 1976/77, 1985/86), 1.361 iguais (2 diferentes em 1958: a Wikipédia alemã confirma o banco; 1949/50 Erfurt x Stendal 3-4 no TM x 0-0 no banco, sem terceira fonte); datas 1967/68 e 1985/86 182/182. Atenção: em 1952/53 o TM troca a ordem dos turnos (a de wiki confirma a RSSSF) e a temporada 1990/91 não carrega. Tchéquia: 2.400 placares, 2.398 iguais (os 2 diferentes: a RSSSF confirma o banco)
- serve a: coleta-europa; buscar: datas da RDA nas rodadas com erro de leitura (GDR1-001); datas da Tchéquia 1993/94-2005/06 (CZE1-002, junto com a RSSSF)

### Wikipédia alemã — temporadas da DDR-Oberliga e da liga tchecoslovaca (Kreuztabelle)
- endereço: https://de.wikipedia.org/wiki/DDR-Fußball-Oberliga_1975/76 ; https://de.wikipedia.org/wiki/Tschechoslowakische_Fußballmeisterschaft_1975/76 (cita csfotbal.cz e eu-football.info)
- cobre: tabela final com punições ("Abzug"), matriz de resultados, artilheiros; DDR todas as temporadas; Tchecoslováquia 1925/26-1938/39, 1945/46-1947/48, 1957/58-1992/93 (+ páginas "Saison 1948...1956")
- como baixar: em lote (API parse, wikitext); comparador em revisao/EUC/de_kreuz.py
- amostra: DDR 1951/52, 1955, 1963/64, 1980/81, 1990/91: 976 de 977 placares; Tchecoslováquia 1928/29, 1929/30, 1935/36, 1946/47, 1954, 1957/58, 1960/61, 1965/66, 1969/70, 1975/76, 1984/85, 1989/90, 1991/92: 2.287 de 2.289 (os 2 são as inversões da coleta, TCH1-004)
- serve a: coleta-europa; buscar: punições reais da RDA (GDR1-002), terceira fonte para os placares tchecoslovacos (a única fonte jogo a jogo da coleta era a matriz em inglês)

### Wikipédia alemã — listas
- endereço: https://de.wikipedia.org/wiki/Liste_der_deutschen_Fußballmeister (Ostzonen e Oberliga-Meister: 1º a 4º); https://de.wikipedia.org/wiki/Liste_der_Torschützenkönige_der_DDR-Oberliga
- cobre: campeão, vice, 3º e 4º da RDA (1948-1991); artilheiros
- como baixar: em lote; scripts revisao/EUC/de_ddr_medalhas.py e de_artilheiros.py
- amostra: 43 de 43 temporadas (1º a 4º) iguais; artilheiros 41 de 42
- serve a: coleta-europa; buscar: segunda fonte de títulos e artilheiros da RDA

### Wikipédia tcheca
- endereço: https://cs.wikipedia.org/wiki/Fotbalová_liga_Československa (vencedores e 2º 1925-1993, artilheiros); https://cs.wikipedia.org/wiki/1._česká_fotbalová_liga (1º, 2º, 3º e artilheiros desde 1993/94); temporadas "1. československá fotbalová liga AAAA/AAAA" (tabela e texto, sem matriz)
- cobre: campeões, vices, 3ºs, artilheiros, desempates (1961/62)
- como baixar: em lote (API)
- amostra: Tchecoslováquia 67 de 67 (campeão e vice); Tchéquia 33 de 33 (1º a 3º); artilheiros tchecos 31 de 33 (TCH1-002, CZE1-004)
- serve a: coleta-europa; buscar: artilheiros da Tchecoslováquia (hoje nenhum), desempates

### Wikipédia polonesa
- endereço: https://pl.wikipedia.org/wiki/Mistrzostwa_Polski_w_piłce_nożnej_mężczyzn (1º, 2º, 3º, artilheiro e gols de 1921 a 2025/26); temporadas "I liga polska w piłce nożnej (AAAA)"
- cobre: medalhistas, artilheiros, classificação final dos anos com grupos (1952), notas sobre 1951 e 1927
- como baixar: em lote (API)
- amostra: 98 campeões e vices iguais (1951: vice só na pl); 3ºs iguais menos 1922, 1923 e 1952 (POL1-001, POL1-007); artilheiros 94 de 98
- serve a: coleta-europa; buscar: ordem oficial nos anos de grupos, medalhas divididas

### RSSSF — páginas já baixadas pela coleta (usar mais)
- endereço: https://www.rsssf.org/tablest/tsjeAA.html (Tchéquia), https://www.rsssf.org/tablesd/ddrAA.html (RDA), https://www.rsssf.org/tablesc/csfr92.html e csfr93.html (Tchecoslováquia 1991/92 e 1992/93, matriz)
- cobre: datas exatas da Tchéquia ("[Jul 28]"), jogos dados fora de campo ("awd"), desempates da RDA depois da tabela final
- como baixar: já está em data/coleta/<slug>/rsssf/
- amostra: Tchéquia 1995/96 R1 bate com o transfermarkt; os 4 desempates da RDA e os 4 "awd" tchecos não entraram no pacote
- serve a: coleta-europa; buscar: GDR1-003, CZE1-002, CZE1-003

### Descartadas / não abriram
- eu-football.info (citada pela de wiki): resposta vazia por curl.
- csfotbal.cz (citada pela de wiki): tempo esgotado na conexão.
- footballdatabase.eu: não usado (limite de 50 páginas/dia dividido).
- worldfootball/weltfussball: bloqueado (403), não tentado.
