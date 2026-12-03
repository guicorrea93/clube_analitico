# Fontes avaliadas — grupo EUD (nor-1, den-1, sui-1, aut-1), 03/12/2026

### RSSSF Norge (rsssf.no)
- endereço: http://www.rsssf.no/1975/First.html (1963-1990) ; http://www.rsssf.no/2025/Premier.html (1991-2025)
- cobre: Noruega 1ª divisão 1963-2025: todos os jogos com data (dia/mês) por rodada, tabela final, play-off de rebaixamento, notas de jogos decididos pela NFF; não tem 1937/38-1961/62 (Hovedserien)
- como baixar: em lote (uma página por temporada); texto em <pre>
- amostra: 10.474 jogos de 1963 a 2025: 10.458 placares iguais ao pacote; 825 linhas de tabela, 5 diferentes (1996 por decisão da NFF, 1973 ordem de empatados); datas: 10.199 iguais, 192 com 1 dia, 68 com 2+ dias
- serve a: coleta-europa; buscar: jogos decididos pela NFF (notas "(*)"), datas, mando (1971), rebaixados do play-off. Atenção: linhas sem hífen ("Ranheim  Stabæk 4-1", 2018) e times com nome curto nos jogos e longo na tabela

### transfermarkt (gesamtspielplan)
- endereço: https://www.transfermarkt.com/bundesliga/gesamtspielplan/wettbewerb/A1/saison_id/1975 (A1 Áustria, C1 Suíça, DK1 Dinamarca, NO1 Noruega; ano civil = ano anterior)
- cobre: data, rodada e placar. Áustria desde 1974/75; Suíça desde ~1934/35 (completo de 1938/39 em diante); Dinamarca desde 1991 (há temporadas incompletas, ex. 1995, 1997/98); Noruega completo desde ~1986. Só a fase regular nas ligas com grupos finais
- como baixar: em lote (uma página por temporada); HTML
- amostra: aut 7 temporadas, 1.280/1.283; sui 16 temporadas, todos os placares da fase regular iguais; den 6 temporadas, todos os da fase regular; nor 6 temporadas, todos. Em 1952/53-1958/59 (Suíça) repete as datas impossíveis do ogol: mesma linhagem nas temporadas antigas, não serve de 3ª fonte para data ali
- serve a: coleta-europa; buscar: datas de jogos adiados (o ogol grava a data marcada), dias impossíveis

### haslund.info
- endereço: https://www.haslund.info/10_danmark/30_danmarksturneringen/1965/division_1.asp (temporadas de outono-primavera: 1945_1946/...)
- cobre: Dinamarca, 1. division: tabela final e tabela cruzada com DATA e placar de todos os jogos; marca os jogos dados fora de campo ("UHT"); temporadas desde 1912/13 (páginas por ano)
- como baixar: em lote (uma página por temporada); HTML simples
- amostra: 8 temporadas (1945/46-1988): 731 de 733 placares iguais (os 2 são jogos anulados pela DBU); 102 linhas de tabela, 5 diferentes (as dos jogos anulados)
- serve a: coleta-europa; buscar: datas de 1945/46 a 1990 (o pacote não tem nenhuma), jogos anulados, tabelas antigas. A coleta achou que não dava para baixar em lote: dá, uma página por temporada

### Wikipédia em dinamarquês — Danmarksmesterskab (fodbold) e Topscorere i Danmarksturneringen i fodbold
- endereço: https://da.wikipedia.org/wiki/Danmarksmesterskab_(fodbold) ; https://da.wikipedia.org/wiki/Topscorere_i_Danmarksturneringen_i_fodbold
- cobre: campeão, vice e 3º de todas as temporadas (1912/13-2025/26); artilheiros desde 1931/32; artigos de temporada com notas de jogos anulados
- como baixar: em lote (API wikitext)
- amostra: 112 campeões e 112 vices iguais; 98 terceiros (2 só de nome); artilheiros: 46 iguais em 71, o resto explica o DEN1-002/003
- serve a: coleta-europa; buscar: artilheiros que faltam (11 temporadas), clube certo dos artilheiros

### Wikipédia em alemão — Österreichischer Meister (Fußball) e Liste der Fußball-Torschützenkönige (Österreich)
- endereço: https://de.wikipedia.org/wiki/%C3%96sterreichischer_Meister_(Fu%C3%9Fball) ; https://de.wikipedia.org/wiki/Liste_der_Fu%C3%9Fball-Torsch%C3%BCtzenk%C3%B6nige_(%C3%96sterreich)
- cobre: campeão e vice da Áustria (vice desde 1919/20), Gauliga incluída; contagem de títulos por clube em várias regras; artilheiros desde 1911/12
- como baixar: em lote (API)
- amostra: 114 campeões iguais (6 só pelo nome das SpG), 106 vices iguais (3 SpG); artilheiros 93 em 105 iguais (o resto é nome de clube, menos 1969/70 e 1996/97)
- serve a: coleta-europa; buscar: artilheiros 1911/12-1919/20; contagem oficial por clube (Innsbruck 10, RB Salzburg 17)

### Wikipédia em alemão — Liste der Fussball-Torschützenkönige (Schweiz)
- endereço: https://de.wikipedia.org/wiki/Liste_der_Fussball-Torsch%C3%BCtzenk%C3%B6nige_(Schweiz)
- cobre: 3 primeiros artilheiros desde 1933/34
- como baixar: em lote (API)
- amostra: 77 em 93 iguais; 15 diferem em 1 gol (SUI1-006)
- serve a: coleta-europa; buscar: 3ª opinião dos artilheiros

### Wikipédia em italiano — Albo d'oro del campionato svizzero; Eliteserien; temporadas suíças antigas
- endereço: https://it.wikipedia.org/wiki/Albo_d%27oro_del_campionato_svizzero_di_calcio ; https://it.wikipedia.org/wiki/Eliteserien ; https://it.wikipedia.org/wiki/Serie_A_1920-1921
- cobre: campeão, 2º e 3º da Suíça (todas); campeões e artilheiros da Noruega; algumas temporadas suíças antigas com tabela cruzada ("Tabellone") e calendário com data
- como baixar: em lote (API); os nomes vêm em predefinições {{Calcio X}}
- amostra: Suíça 127 campeões iguais, vices 9 diferenças (7 de nome, 2 de 2º lugar dividido); 1937/38 dá o Zürich em 3º sem ele estar na liga (erro da it); Noruega 80 campeões iguais; 1920/21 suíço 85 de 98 iguais (o resto é mando trocado entre it e RSSSF)
- serve a: coleta-europa; buscar: 2º e 3º da Suíça; pouco útil para jogos

### Wikipédia em norueguês — Eliteserien i fotball for menn; Tippeligaen 1996
- endereço: https://no.wikipedia.org/wiki/Eliteserien_i_fotball_for_menn ; https://no.wikipedia.org/wiki/Tippeligaen_1996
- cobre: medalhas por clube (a tabela mistura critérios), notas de temporada (decisão da NFF de 1996)
- como baixar: em lote (API)
- amostra: medalhas desde 1963 quase iguais (diferenças por desatualização da própria tabela)
- serve a: coleta-europa; buscar: notas de temporada

### fr.wikipedia — FC Cantonal Neuchâtel
- endereço: https://fr.wikipedia.org/wiki/FC_Cantonal_Neuch%C3%A2tel
- cobre: fundação do Cantonal (fusão de FC Neuchâtel e FC Vignoble em 1906)
- serve a: coleta-europa; buscar: identidade do Neuchâtel Xamax (SUI1-007)

### RSSSF (páginas de temporada já guardadas pela coleta, usadas só para conferir jogos)
- endereço: https://www.rsssf.org/tableso/oost56.html ; https://www.rsssf.org/tabless/zwit05.html
- cobre: Áustria: jogos com data só em algumas temporadas (1955/56, 1960/61, 1965/66, 1985/86...); Suíça: notas de jogo adiado ("ppd from Mar 2")
- amostra: Áustria 566 jogos de 3 temporadas, todos iguais menos os 12 do CL4-023
- serve a: coleta-europa; buscar: jogos adiados, datas das rodadas

### Testadas e descartadas
- austriasoccer.at: responde, mas os links antigos (dataold/nat/194041_1.html) caíram depois da mudança de 2022; precisa navegar pelo menu (candidata para a Áustria antes de 1955).
- fussballoesterreich.at e fotball.no: 403.
- weltfussball / worldfootball: bloqueiam (não testado de novo).
